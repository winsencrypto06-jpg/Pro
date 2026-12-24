"""Compare an isolated native preview range. Never publishes production approval."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from integrity import HERE, digest, read, fatal, atomic
from regression import compare


def pair(root, film, work, stock, turbo, width, frames, start_frame):
    if (
        work.is_relative_to(root)
        or work.is_relative_to(film.parent)
        or stock.samefile(turbo)
    ):
        fatal(
            "Use separate browser trees and a fresh output location outside all inputs"
        )
    work.mkdir(parents=True, exist_ok=False)
    output = {}
    for mode, path in [("stock", stock), ("turbo", turbo)]:
        cmd = [
            sys.executable,
            HERE / "baseline.py",
            "--root",
            root,
            "--film",
            film,
            "--work",
            work / mode,
            "--width",
            str(width),
            "--frames",
            str(frames),
            "--start-frame",
            str(start_frame),
        ]
        subprocess.run(
            cmd, env=dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=str(path)), check=True
        )
        folder = work / mode / "baseline"
        data = read(folder / "baseline.json")
        if data["start"] != start_frame or data["frames"] != frames:
            fatal("Wrong range")
        expected = "(Subzero)" if mode == "stock" else "(LLVM 10.0.1)"
        if expected not in (folder / "log").read_text():
            fatal("Unexpected renderer")
        output[mode] = data
    a, b = [work / label / "baseline" for label in ("stock", "turbo")]
    if output["stock"]["visual"] != output["turbo"]["visual"]:
        fatal("Mismatched camera or inputs")
    pixels = compare(a, b, work / "pixels", frames, [width, width * 16 // 9])
    times = [read(x / "stats.json")["seconds"] for x in (a, b)]
    equal = digest(a / "video.mp4") == digest(b / "video.mp4")
    report = dict(
        start=start_frame,
        end_inclusive=start_frame + frames - 1,
        frames=frames,
        verified_pixels=pixels["exact"],
        mp4_equal=equal,
        seconds=times,
        ratio=times[0] / times[1],
        passed=bool(equal and pixels["passed"]),
        isolated=True,
        production_eligible=False,
    )
    atomic(work / "comparison.json", report)
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "work", "film", "stock", "turbo"):
        p.add_argument(
            "--" + name, type=lambda value: Path(value).resolve(), required=True
        )
    p.add_argument("--width", type=int, choices=[540, 1080], required=True)
    for name in ("frames", "start-frame"):
        p.add_argument("--" + name, type=int, required=True)
    result = pair(**vars(p.parse_args()))
    print(json.dumps(result))
    sys.exit(int(not result["passed"]))
