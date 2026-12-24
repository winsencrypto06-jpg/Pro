"""Run the unmodified software renderer for a bounded preview with an FFmpeg observer."""

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path
import engine
from gates import visual
from integrity import HERE, atomic, digest, fatal, frame, lock, prepare, tree, validate


def record(d, key, n, start=0):
    log = (d / "log").read_text()
    if not all(
        s in log
        for s in (
            "SwiftShader",
            "WebGL 2.0",
            "mode software, grab screenshot",
            f"({n} frames,",
            "at 60 fps",
        )
    ):
        fatal("Invalid software render log")
    engine.probe_video(d / "video.mp4", n, key["size"])
    result = dict(
        visual=visual(key),
        start=start,
        frames=n,
        runtime=key["runtime"],
        log=digest(d / "log"),
        video=digest(d / "video.mp4"),
        png={str(i): validate(frame(d, i), key["size"]) for i in range(n)},
    )
    atomic(d / "baseline.json", result)
    return result


def interval(n, start, key):
    ticks, rem = divmod(n * key["fps"], 60)
    first, phase = divmod(start * key["fps"], 60)
    if (
        rem
        or phase
        or first < 0
        or ticks < 1
        or ticks >= key["length"]
        or first + ticks > key["length"]
        or n > 480
    ):
        fatal(
            "Use whole plan ticks inside the film, 1 to 480 frames and shorter than film"
        )
    return first, first + ticks - 1


def run(root, film, work, width, n, seed, start=0):
    from tests.measure import timed

    if os.name != "posix":
        fatal("FFmpeg hardlink observer currently requires POSIX")
    if work.is_relative_to(root) or work.is_relative_to(film.parent):
        fatal("Keep baseline outside source")
    with lock(work):
        key, ep, _ = prepare(
            root,
            film,
            work,
            dict(size=[width, width * 16 // 9], output_fps=60, seed=seed),
        )
        first, last = interval(n, start, key)
        d = work / "baseline"
        d.mkdir()
        (d / "tmp").mkdir()
        with tempfile.TemporaryDirectory(dir=work) as tmp:
            setup = Path(tmp) / "episode"
            shutil.copytree(ep, setup)
            shim = Path(tmp) / "ffmpeg"
            shutil.copyfile(HERE / "tests/ffmpeg_shim.py", shim)
            shim.chmod(0o700)
            env = dict(
                os.environ,
                BASE_RECORD=str(d),
                FFMPEG_REAL=shutil.which("ffmpeg"),
                PATH=tmp + os.pathsep + os.environ["PATH"],
            )
            cmd = [
                "node",
                root / "templates/threejs_film/render_gpu.mjs",
                setup / "film.json",
                "--software",
                "--animatic",
                "--fps",
                "60",
                "--scale",
                str(width / 1080),
                "--seed",
                str(seed),
                "--range",
                f"{first}-{last}",
                "--grab",
                "screenshot",
                "--tmp",
                d / "tmp",
            ]
            timed(cmd, d, env)
            if (
                tree(setup, ("out",)) != key["source"]
                or tree(setup / "out/plan") != key["bake"]
            ):
                fatal("Baseline inputs changed")
            shutil.copyfile(setup / "out/animatic_part.mp4", d / "video.mp4")
        record(d, key, n, start)
        print(json.dumps(dict(reference=str(d), visual=visual(key))))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for k in ("root", "film", "work"):
        p.add_argument("--" + k, type=Path, required=True)
    p.add_argument("--width", type=int, choices=[540, 1080], required=True)
    p.add_argument("--frames", type=int, default=480)
    p.add_argument("--seed", type=int, default=8371)
    p.add_argument(
        "--start-frame",
        type=int,
        default=0,
        help="Global index at 60 fps, aligned to a whole plan tick",
    )
    args = p.parse_args()
    run(
        args.root.resolve(),
        args.film.resolve(),
        args.work.resolve(),
        args.width,
        args.frames,
        args.seed,
        args.start_frame,
    )
