"""Bounded CPU scheduling. Only this parent can publish frames and manifests."""

import json
import os
import shutil
import signal
import subprocess
import tempfile
import time
from pathlib import Path

from doctor import resources
import voice as sound
from integrity import (
    HERE,
    atomic,
    digest,
    fatal,
    frame,
    read,
    tree,
    valid_frames,
    validate,
)

GIB = 1024**3


def capacity():
    r = resources()
    available = r["available_host_ram_bytes"]
    if r["cgroup_memory_current_bytes"]:
        available = min(
            available,
            r["usable_ram_upper_bound_bytes"] - int(r["cgroup_memory_current_bytes"]),
        )
    return min(
        4,
        max(1, int((r["effective_cpu_upper_bound"] or 1) // 2)),
        max(0, (available - GIB) // (3 * GIB)),
    )


def budget(folder, size):
    if capacity() < 1 or shutil.disk_usage(folder).free < GIB + size[0] * size[1] * 12:
        raise OSError("Insufficient memory or disk headroom. Checkpoint retained")


def schedule(missing, parallel, independent):
    if not missing:
        return []
    if not independent:
        # Unknown simulation: reconstruct all state from zero, including any valid gaps.
        return [(list(range(missing[-1] + 1)), missing[0])]
    parts = min(parallel, len(missing))
    return [
        (missing[i * len(missing) // parts : (i + 1) * len(missing) // parts], 0)
        for i in range(parts)
    ]


def stop(p):
    if p.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True
        )
    else:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    p.wait(timeout=12)


class Worker:
    def __init__(self, root, ep, folder, job, cache, log):
        self.folder = folder
        self.last = time.monotonic()
        self.events = folder / "events.jsonl"
        self.events.touch()
        self.pos = 0
        self.log = log
        self.todo = list(job["indices"])
        self.fps = job["fps"]
        self.first = job["first"] if job["warm"] else 0
        self.cached = cache.is_dir()
        self.cache = folder / "puppets"
        if self.cached:
            shutil.copytree(cache, self.cache)
        job.update(cached=self.cached, dir=str(folder), events=str(self.events))
        atomic(folder / "job.json", job)
        kit = root / "templates/threejs_film"
        command = [
            "node",
            "--require",
            str(HERE / "worker.cjs"),
            str(kit / "render_gpu.mjs"),
            str(ep / "film.json"),
            "--software",
            "--animatic",
            "--fps",
            "60",
            "--scale",
            str(job["size"][0] / 1080),
            "--seed",
            str(job["seed"]),
            "--grab",
            job["capture"],
            "--cache",
            str(self.cache),
        ]
        env = dict(
            os.environ,
            TURBO_JOB=str(folder / "job.json"),
            TMPDIR=str(folder),
            TMP=str(folder),
            TEMP=str(folder),
        )
        with log.open("w") as stream:
            self.proc = subprocess.Popen(
                command,
                env=env,
                stdout=stream,
                stderr=subprocess.STDOUT,
                start_new_session=os.name != "nt",
            )

    def poll(self):
        with self.events.open("rb") as f:
            f.seek(self.pos)
            while line := f.readline():
                if not line.endswith(b"\n"):
                    break
                self.pos = f.tell()
                self.last = time.monotonic()
                event = json.loads(line)
                if event["kind"] in ("frame", "warm"):
                    if not self.todo or self.todo.pop(0) != event["g"]:
                        fatal("Unexpected or repeated frame ID")
                    g = event["g"]
                    if (
                        type(g) is not int
                        or type(event.get("f")) not in (float, int)
                        or event.get("f") != g * self.fps / 60
                        or (g < self.first) != (event["kind"] == "warm")
                    ):
                        fatal("Invalid frame evaluation or subframe time")
                yield event


def empty_work():
    return dict(
        evaluations=0,
        warmups=0,
        captures=0,
        writes=0,
        draw_ms=0.0,
        capture_ms=0.0,
        write_ms=0.0,
    )


def account(state, event):
    if event["kind"] not in ("frame", "warm"):
        return
    stats = state.setdefault("work", empty_work())
    stats["evaluations"] += 1
    stats["warmups" if event["kind"] == "warm" else "captures"] += 1
    for k in ("draw", "capture", "write"):
        stats[k + "_ms"] += event.get(k, 0)


def run_group(root, ep, folder, state, count, independent, timeout, cache):
    missing = [i for i in range(state["frames"]) if str(i) not in state["done"]]
    if not missing:
        return
    started = time.monotonic()
    key = state["key"]
    if key["shm"] and (
        not os.access("/dev/shm", os.W_OK)
        or shutil.disk_usage("/dev/shm").free < 2 * GIB * count
    ):
        fatal("Insufficient shared memory for this run")
    workers = []
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        try:
            for i, (indices, first) in enumerate(schedule(missing, count, independent)):
                sub = Path(temp) / str(i)
                sub.mkdir()
                job = {
                    k: key[k]
                    for k in (
                        "size",
                        "fps",
                        "length",
                        "seed",
                        "lazy",
                        "capture",
                        "graph",
                        "shm",
                    )
                }
                job.update(
                    indices=indices,
                    warm=not independent,
                    first=first,
                    timeout=timeout * 1000,
                )
                log = folder / f"worker-{time.time_ns()}-{i}.log"
                workers.append(Worker(root, ep, sub, job, cache, log))
            with (folder / "events.jsonl").open("a") as out:
                while workers:
                    for w in workers[:]:
                        code = w.proc.poll()
                        for event in w.poll():
                            print(
                                json.dumps(dict(event, worker=w.log.name)),
                                file=out,
                                flush=True,
                            )
                            account(state, event)
                            if event["kind"] != "frame":
                                continue
                            index = event["g"]
                            tmp = w.folder / f"{index}.png"
                            sha = validate(tmp, key["size"])
                            if str(index) in state["done"]:
                                if sha != state["done"][str(index)]:
                                    fatal(
                                        "Replayed frame differs. Refusing mixed state"
                                    )
                                continue
                            with tmp.open("rb+") as f:
                                os.fsync(f.fileno())
                            os.replace(tmp, frame(folder, index))
                            state["work"]["writes"] += 1
                            state["done"][str(index)] = sha
                            state.setdefault("timeline", {})[str(index)] = event["f"]
                            state.setdefault("captions", {})[str(index)] = event.get(
                                "caption"
                            )
                            atomic(folder / "manifest.json", state)
                            n = len(state["done"])
                            rate = (len(missing) - state["frames"] + n) / (
                                time.monotonic() - started
                            )
                            print(
                                f"{n}/{state['frames']} frame {index} • {rate:.3f} fps • ETA {(state['frames'] - n) / rate:.1f}s",
                                flush=True,
                            )
                        if code is not None:
                            if code or w.todo:
                                raise ChildProcessError(
                                    f"{w.log.name}: exit {code}, missing {len(w.todo)}"
                                )
                            if not w.cached and not cache.exists():
                                atomic(w.cache / "integrity.json", tree(w.cache))
                                w.cache.rename(cache)
                            workers.remove(w)
                        elif time.monotonic() - w.last > timeout:
                            raise TimeoutError(w.log.name)
                    if len(workers) > 1 and capacity() < len(workers):
                        raise ChildProcessError("Resource pressure")
                    budget(folder, key["size"])
                    time.sleep(0.2)
        finally:
            for w in workers:
                stop(w.proc)


def render_frames(
    root, ep, folder, key, n, count, independent, timeout, cache, force=()
):
    folder.mkdir(parents=True, exist_ok=True)
    budget(folder, key["size"])
    manifest = folder / "manifest.json"
    if cache.exists():
        data = tree(cache)
        data.pop("integrity.json", None)
        if data != read(cache / "integrity.json"):
            fatal("Puppet cache damaged")
    state = read(manifest) if manifest.exists() else dict(key=key, frames=n, done={})
    if key != state["key"] or n != state["frames"]:
        fatal("Checkpoint inputs differ")
    state["done"] = valid_frames(folder, state)
    for i in force:
        state["done"].pop(str(i), None)
    state.pop("audio", None)
    state.pop("video", None)
    state.pop("quality", None)
    state["work"] = empty_work()
    atomic(manifest, state)
    start = len(state["done"])
    try:
        run_group(root, ep, folder, state, count, independent, timeout, cache)
    except (ChildProcessError, TimeoutError) as exc:
        if len(state["done"]) == n:
            raise
        print(f"{exc}. Retrying once with one worker", flush=True)
        budget(folder, key["size"])
        run_group(root, ep, folder, state, 1, independent, timeout, cache)
    if len(valid_frames(folder, state)) != n:
        fatal("Incomplete or damaged sequence")
    return state, start


def encode(folder, state, voice=None):
    n = state["frames"]
    if {f.name for f in folder.glob("f_*.png")} != {
        frame(folder, i).name for i in range(n)
    }:
        fatal("PNG sequence is missing frames or has extras")
    dest = folder / "video.mp4"
    cmd = [
        "ffmpeg",
        "-nostdin",
        "-v",
        "error",
        "-framerate",
        "60",
        "-start_number",
        "0",
        "-i",
        str(folder / "f_%05d.png"),
    ]
    if voice:
        src = sound.before(voice, n)
        cmd += [
            "-i",
            str(voice),
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:a",
            "aac",
            "-af",
            "apad",
            "-shortest",
        ]
    else:
        cmd += ["-frames:v", str(n)]
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        result = Path(tmp) / "video.mp4"
        subprocess.run(
            cmd
            + [
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-crf",
                "20",
                "-r",
                "60",
                str(result),
            ],
            timeout=1800,
            check=True,
        )
        probe_video(result, n, state["key"]["size"])
        if voice:
            state["audio"] = sound.verify(src, voice, result, n)
        os.replace(result, dest)
    state["video"] = digest(dest)
    atomic(folder / "manifest.json", state)


def probe_video(path, n, size):
    from fractions import Fraction

    info = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height,codec_name,pix_fmt,avg_frame_rate,time_base,duration_ts:frame=pts",
                "-of",
                "json",
                str(path),
            ],
            text=True,
        )
    )
    (stream,) = info["streams"]
    base = Fraction(stream["time_base"])
    if (
        [stream["width"], stream["height"]] != size
        or Fraction(stream["avg_frame_rate"]) != 60
        or stream["codec_name"] != "h264"
        or stream["pix_fmt"] != "yuv420p"
        or base * stream["duration_ts"] != Fraction(n, 60)
        or [base * f["pts"] * 60 for f in info["frames"]] != list(range(n))
    ):
        fatal("Incorrect encoded video stream")
    return stream
