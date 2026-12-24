import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import psutil


def timed(cmd, d, env):
    t = time.monotonic()
    with (d / "log").open("w") as log:
        p = subprocess.Popen(cmd, env=env, stdout=log, stderr=subprocess.STDOUT)
        proc = psutil.Process(p.pid)
        samples = {}
        peak = 0
        times = {}
        while p.poll() is None:
            ram = 0
            for c in [proc, *proc.children(recursive=True)]:
                try:
                    with c.oneshot():
                        ram += c.memory_info().rss
                        cpu = c.cpu_times()
                        io = c.io_counters()
                        samples[c.pid] = (
                            cpu.user + cpu.system,
                            io.read_bytes,
                            io.write_bytes,
                        )
                except psutil.Error:
                    pass
            peak = max(peak, ram)
            if "setup" not in times and "WebGL renderer:" in (d / "log").read_text():
                times["setup"] = time.monotonic() - t
            for f in (d / "tmp").glob("*/f_*.png"):
                if f.name not in times:
                    times[f.name] = time.monotonic() - t
            time.sleep(0.2)
        duration = time.monotonic() - t
        cpu, r, w = map(sum, zip(*samples.values()))
        stats = dict(
            seconds=duration,
            cpu_s=cpu,
            mean_cores=cpu / duration,
            peak_tree_rss=peak,
            read=r,
            written=w,
            exit=p.returncode,
            observed_s=times,
        )
        if (d / "encode.start").exists():
            stats["encode_and_close"] = time.monotonic() - float(
                (d / "encode.start").read_text()
            )
        (d / "stats.json").write_text(json.dumps(stats, indent=2))
        print(d, duration, p.returncode, flush=True)
        if p.returncode:
            raise SystemExit(p.returncode)


if __name__ == "__main__":
    name, scale, a, b, grab = sys.argv[1:6]
    ep = Path(sys.argv[6] if len(sys.argv) > 6 else "demo")
    d = Path("runs", name).resolve()
    d.mkdir()
    (d / "tmp").mkdir()
    env = dict(
        os.environ,
        BASE_RECORD=str(d),
        FFMPEG_REAL=shutil.which("ffmpeg"),
        PATH=str(Path("meter").resolve()) + ":" + os.environ["PATH"],
    )
    timed(
        [
            "node",
            "original/templates/threejs_film/render_gpu.mjs",
            str(ep / "film.json"),
            "--software",
            "--animatic",
            "--fps",
            "60",
            "--scale",
            scale,
            "--seed",
            "8371",
            "--range",
            a + "-" + b,
            "--grab",
            grab,
            "--tmp",
            str(d / "tmp"),
        ],
        d,
        env,
    )
    shutil.copyfile(ep / "out/animatic_part.mp4", d / "video.mp4")
