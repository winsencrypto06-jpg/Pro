"""CPU engine for the integrated ProStickman skill."""

import argparse
import json
import shutil
import subprocess
import sys
import time
import unittest
from pathlib import Path

import engine
import qcproof
import store
import voice as sound
from integrity import (
    DEMO,
    HERE,
    atomic,
    carry_timeline,
    digest,
    fatal,
    frame,
    identity,
    lock,
    prepare,
    read,
    tree,
    timeline_valid,
    upstream,
    valid_frames,
)
from regression import compare, quality


def review(preview, key, approval):
    if not approval:
        fatal("Production locked: human preview and quality approval required")
    state = read(preview / "manifest.json")
    q = state.get("quality", {})
    report = preview / q.get("file", "")
    if (
        state["key"] != key
        or state["frames"] != 480
        or len(valid_frames(preview, state)) != 480
        or digest(preview / "video.mp4") != state["video"]
        or not report.is_file()
        or digest(report) != q["sha256"]
        or read(report).get("input_sha256") != identity(key)
        or read(report).get("checkpoint_sha256") != qcproof.fingerprint(state)
        or not timeline_valid(state)
        or {f.name for f in preview.glob("f_*.png")}
        != {frame(preview, i).name for i in range(480)}
        or report.parent.parent != preview
        or report.parent.is_symlink()
        or report.is_symlink()
        or not qcproof.bound(report.parent, read(report))
        or read(report)["automatic"] is not True
        or read(report)["video"] != state["video"]
    ):
        fatal("Preview or quality gate is invalid")
    data = read(approval)
    if (
        data.get("preview_sha256") != state["video"]
        or data.get("quality_sha256") != q["sha256"]
        or data.get("input_sha256") != identity(key)
        or not all(
            data.get(k) is True
            for k in ("user_approved", "visual", "rick", "voice", "storyboard")
        )
    ):
        fatal("Missing or stale approval")


def reusable_prefix(previous, current, before, after):
    """Only for face-only changes to the exact supplied station setup.
    No user scripts, external assets or arbitrary rigs. Invalidate the suffix as
    well as one preceding plan tick, even if the expression later reverts.
    """

    def stable(key):
        return {k: v for k, v in key.items() if k not in ("source", "bake")}

    if stable(previous) != stable(current):
        return 0
    demo = {k[len(DEMO) :]: v for k, v in upstream().items() if k.startswith(DEMO)}

    def visual_files(key):
        return {
            name: sha
            for name, sha in key["source"].items()
            if name not in ("voice/voice.wav", "voice/voice.mp3")
        }

    # The stock kit never reads VO for a range. Words, plan, scripts and all
    # visual inputs still must be the exact built-in reference episode.
    if (
        visual_files(previous) == demo
        and visual_files(current) == demo
        and previous["bake"] == current["bake"]
        and previous["source"] != current["source"]
    ):
        return previous["length"] * 60 // previous["fps"]
    if previous["source"] != demo or previous["fps"] != 30:
        return 0
    if dict(current["source"], **{"film.json": demo["film.json"]}) != demo:
        return 0
    a, b = [read(p / "film.json") for p in (before, after)]
    for config in (a, b):
        for act in config["acts"]:
            act.pop("face", None)
    if (
        a != b
        or previous["bake"]["camera_baked.json"] != current["bake"]["camera_baked.json"]
    ):
        return 0
    x, y = [read(p / "out/plan/performance_baked.json") for p in (before, after)]
    if set(x) != set(y):
        return 0

    def expand(runs):
        return [r["state"] for r in runs for _ in range(r["f0"], r["f1"] + 1)]

    tick = previous["length"]
    for who in x:
        for i, (u, v) in enumerate(zip(expand(x[who]), expand(y[who]), strict=True)):
            if u != v:
                if dict(u, face=None) != dict(v, face=None):
                    return 0
                tick = min(tick, i)
    return max(0, (tick - 1) * 2)


def inherit(work, folder, ep, key, n):
    if (folder / "manifest.json").exists():
        return
    for path in work.glob("runs/*/manifest.json"):
        state = read(path)
        if state["frames"] != n:
            continue
        old = state["key"]
        if old["source"].get("film.json") != upstream()[DEMO + "film.json"]:
            continue
        parent = (
            work
            / "inputs"
            / identity({k: old[k] for k in ("engine", "source", "runtime")})
        )
        before = parent / "episode"
        if (
            not (parent / "snapshot.json").is_file()
            or tree(before) != read(parent / "snapshot.json")["files"]
        ):
            continue
        limit = reusable_prefix(old, key, before, ep)
        if limit <= 0:
            continue
        folder.mkdir(parents=True, exist_ok=True)
        done = {}
        for i, sha in valid_frames(path.parent, state).items():
            if int(i) < limit:
                dest = frame(folder, int(i))
                shutil.copyfile(frame(path.parent, int(i)), dest)
                done[i] = sha
        atomic(
            folder / "manifest.json",
            dict(
                key=key,
                frames=n,
                done=done,
                captions={i: state.get("captions", {}).get(i) for i in done},
                inherited=len(done),
                timeline=carry_timeline(state, done),
            ),
        )
        print(f"Reused {len(done)} verified frames before the first visual change")
        return


def count_stale(measured):
    return measured.get("workers", 1) not in range(1, engine.capacity() + 1)


def command(args):
    root = args.root.resolve()
    if root != HERE.parent:
        fatal("Use the engine shipped with this skill")
    film = args.film.resolve()
    work = args.work.resolve()
    if args.command == "render" and not args.approval:
        fatal("Production locked: human preview and quality approval required")
    if work.is_relative_to(film.parent) or work.is_relative_to(root):
        fatal("Work directory must be separate")
    with lock(work):
        started = time.monotonic()
        size = [args.width, args.width * 16 // 9]
        opts = dict(
            size=size,
            seed=args.seed,
            capture=args.capture,
            lazy=args.lazy,
            graph=args.graph,
            shm=args.shm,
            output_fps=60,
        )
        key, ep, demo = prepare(root, film, work, opts)
        total = key["length"] * 60 // key["fps"]
        production = args.command == "render"
        n = total if production else args.frames
        if not production and (n > 480 or n >= total or n < 1):
            fatal("Previews must be shorter than the source and at most 480 frames")
        if production:
            if (
                args.width != 1080
                or args.lazy
                or args.graph != "off"
                or args.capture != "screenshot"
            ):
                fatal("Production requires 1080x1920 and locked screenshot path")
            if read(ep / "film.json").get("captions") is False:
                fatal("Locked production requires captions")
            review(work / "runs" / identity([key, 480]), key, args.approval)
            if total <= 480:
                fatal("This workflow requires a longer source")
        folder = work / "runs" / identity([key, n])
        print("Run:", folder, flush=True)
        if production and args.range:
            fatal("Production cannot be forced with --range")
        if args.command in ("pack", "unpack"):
            if args.command == "pack":
                if args.archive.resolve().is_relative_to(
                    root
                ) or args.archive.resolve().is_relative_to(film.parent):
                    fatal("Keep the archive outside the source")
                result = store.pack(folder, args.archive, key, n)
            else:
                result = store.unpack(folder, args.archive, key, n, args.sha256)
            print(json.dumps(result))
            return 0
        if args.command == "resume" and not (folder / "manifest.json").exists():
            fatal("No matching checkpoint. Check inputs, runtime, size, seed and count")
        if args.command == "quality-check":
            if not (folder / "manifest.json").exists():
                fatal("No matching preview")
            stamp = read(folder / "manifest.json")
            if stamp.get("key") != key or stamp.get("frames") != n:
                fatal("QC checkpoint does not match active inputs")
            result = quality(root, ep, folder, args.reference)
            print(json.dumps(result, indent=2))
            return int(not result["automatic"])
        if (args.lazy or args.graph != "off" or args.capture == "cdp") and not demo:
            fatal("Experiment requires the exact demo")
        # Only enable random-access chunks for the fingerprinted demo preview.
        independent = (
            demo
            and not production
            and args.width == 540
            and args.seed == 8371
            and not args.lazy
            and args.graph == "off"
            and args.capture == "screenshot"
        )
        timing = work / ("tuning-" + identity([key, engine.capacity()]) + ".json")
        measured = read(timing) if timing.exists() else {}
        workers = measured.get("workers", 1)
        if args.command == "benchmark":
            if n > 60 or not independent:
                fatal(
                    "Worker experiments are limited to 60 frames of the verified demo"
                )
            results = {}
            for count in range(1, engine.capacity() + 1):
                sample = work / "bench" / f"{time.time_ns()}-{count}"
                run = execute(
                    args, root, ep, sample, key, n, count, True, [], time.monotonic()
                )
                if count == 1:
                    baseline = sample
                else:
                    check = compare(baseline, sample, sample / "diff", n, size)
                    if not check["passed"]:
                        print(f"Rejected {count} workers")
                        continue
                results[count] = run["total"]
            if not results:
                fatal("Insufficient memory")
            best = min(results, key=results.get)
            atomic(timing, dict(workers=best, seconds=results, frames=n))
            print(read(timing))
            return 0
        if args.command == "rerender":
            inherit(work, folder, ep, key, n)
        force = []
        if args.range:
            if args.command != "rerender":
                fatal("--range is for rerender only")
            a, b = map(int, args.range.split("-"))
            if not 0 <= a <= b < n:
                fatal("Range outside preview")
            force = list(range(a, b + 1))
        if (
            not independent
            or args.single
            or not measured.get("frames")
            or count_stale(measured)
        ):
            workers = 1
        execute(
            args,
            root,
            ep,
            folder,
            key,
            n,
            min(workers, engine.capacity()),
            independent,
            force,
            started,
        )
    return 0


def digest_if_present(path):
    return digest(path) if path.is_file() and not path.is_symlink() else None


def execute(args, root, ep, folder, key, n, count, independent, force, started):
    if count < 1:
        fatal("Insufficient capacity")
    # Only the stock local package is allowed. Its rig and motion modules
    # depend on the kit and adapter, never on characters selected by a film.
    cache = args.work.resolve() / "rig" / identity([key["engine"], key["runtime"]])
    cache.parent.mkdir(parents=True, exist_ok=True)
    voice = sound.source(ep) if args.command == "render" else sound.for_preview(ep, n)
    if voice:
        sound.before(voice, n)
    # An exact warm hit needs no browser, frame rewrite or transcode.
    if not force and (folder / "manifest.json").is_file():
        saved = read(folder / "manifest.json")
        if (
            saved["key"] == key
            and saved["frames"] == n
            and len(valid_frames(folder, saved)) == n
            and saved.get("video")
            and digest_if_present(folder / "video.mp4") == saved["video"]
        ):
            engine.probe_video(folder / "video.mp4", n, key["size"])
            if voice:
                sound.verify(sound.before(voice, n), voice, folder / "video.mp4", n)
            elif sound.tracks(folder / "video.mp4"):
                fatal("Unexpected audio in cached preview")
            stats = dict(
                total=time.monotonic() - started,
                workers=0,
                cache_hits=n,
                work=engine.empty_work(),
                frames=n,
                sha256=saved["video"],
                encode_verify=0,
            )
            atomic(folder / f"stats-{time.time_ns()}.json", stats)
            print(json.dumps(stats))
            return stats
    state, hits = engine.render_frames(
        root, ep, folder, key, n, count, independent, args.timeout, cache, force
    )
    rendered = time.monotonic()
    if tree(ep) != read(ep.parent / "snapshot.json")["files"]:
        fatal("Project changed during rendering")
    engine.encode(folder, state, voice)
    ended = time.monotonic()
    stats = dict(
        total=ended - started,
        setup_and_render=rendered - started,
        work=state.get("work", {}),
        encode_verify=ended - rendered,
        workers=count,
        cache_hits=hits,
        frames=n,
        sha256=state["video"],
    )
    atomic(folder / f"stats-{time.time_ns()}.json", stats)
    print(json.dumps(stats), flush=True)
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    import bake

    bake.arguments(sub.add_parser("bake-materials"))
    sub.add_parser("selftest")
    for name in ("inspect", "doctor"):
        sub.add_parser(name, add_help=False)
    c = sub.add_parser("compare")
    for name in ("a", "b", "out"):
        c.add_argument(name, type=Path)
    c.add_argument("--frames", type=int, required=True)
    c.add_argument(
        "--window",
        action="store_true",
        help="Compare a prefix only, allowing later frames",
    )
    c.add_argument("--width", type=int, choices=[540, 1080], required=True)
    for name in (
        "benchmark",
        "profile",
        "render-preview",
        "render",
        "resume",
        "rerender",
        "quality-check",
        "pack",
        "unpack",
    ):
        p = sub.add_parser(name)
        if name in ("pack", "unpack"):
            p.add_argument("--archive", required=True, type=Path)
        if name == "unpack":
            p.add_argument("--sha256", required=True)
        p.add_argument("--root", type=Path, default=HERE.parent, help=argparse.SUPPRESS)
        p.add_argument("--film", type=Path, required=True)
        p.add_argument("--work", type=Path, required=True)
        p.add_argument("--width", type=int, choices=[540, 1080], default=1080)
        p.add_argument("--seed", type=int, default=8371, choices=None)
        p.add_argument(
            "--frames", type=int, default=6 if name in ("benchmark", "profile") else 480
        )
        p.add_argument("--timeout", type=int, default=180)
        p.add_argument("--single", action="store_true")
        p.add_argument(
            "--capture", choices=["screenshot", "canvas", "cdp"], default="screenshot"
        )
        p.add_argument("--graph", choices=["off", "mask", "static"], default="off")
        p.add_argument(
            "--shm",
            action="store_true",
            help="Use Linux shared memory for Chromium buffers",
        )
        p.add_argument("--lazy", action="store_true")
        p.add_argument("--range")
        p.add_argument("--reference", type=Path)
        p.add_argument("--approval", type=Path)
    if sys.argv[1:2] in (["doctor"], ["inspect"]):
        import preflight

        return preflight.main()
    args = parser.parse_args()
    if args.command == "bake-materials":
        print(
            json.dumps(
                bake.materials(
                    **{k: v for k, v in vars(args).items() if k != "command"}
                )
            )
        )
        return 0
    if args.command == "selftest":
        suite = unittest.defaultTestLoader.discover(str(HERE))
        return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
    if args.command == "compare":
        r = compare(
            args.a,
            args.b,
            args.out,
            args.frames,
            [args.width, args.width * 16 // 9],
            window=args.window,
        )
        print({k: v for k, v in r.items() if k != "rows"})
        return int(not r["passed"])
    if args.timeout < 5 or not 1 <= args.seed <= 4294967295:
        fatal("Invalid timeout or seed")
    return command(args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (
        ValueError,
        OSError,
        KeyError,
        subprocess.SubprocessError,
        TimeoutError,
    ) as exc:
        sys.exit(f"Stopped: {exc}")
