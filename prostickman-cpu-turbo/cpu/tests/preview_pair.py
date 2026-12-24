"""Run only the two matched previews. No production entry point, approval or upload."""

import argparse
import os
import subprocess
import sys
import json
from pathlib import Path
from measure import timed

here = Path(__file__).resolve().parents[1]


def pair(a):
    lab = a.work.resolve()
    if lab.is_relative_to(a.root.resolve()) or lab.is_relative_to(
        a.film.resolve().parent
    ):
        raise ValueError("Use a new workspace outside kit and film")
    lab.mkdir(parents=True, exist_ok=False)
    opts = [
        "--root",
        str(a.root.resolve()),
        "--film",
        str(a.film.resolve()),
        "--width",
        str(a.width),
        "--frames",
        str(a.frames),
        "--seed",
        str(a.seed),
    ]
    for name in ["stock", "turbo"]:
        env = dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=str(getattr(a, name).resolve()))
        if name == "stock":
            cmd = [
                sys.executable,
                str(here / "baseline.py"),
                *opts,
                "--work",
                str(lab / "A"),
            ]
            subprocess.run(cmd, env=env, check=True)
            continue
        d = lab / "meter"
        d.mkdir()
        (d / "tmp").mkdir()
        args = [*opts, "--work", str(lab / "B")]
        if a.shm:
            args.append("--shm")
        cli = [sys.executable, str(here / "turbo.py")]
        timed(cli + ["render-preview", *args], d, env)
        folder = next((lab / "B/runs").iterdir())
        ref = lab / "A/baseline"
        if a.frames == 480:
            code = subprocess.run(
                cli + ["quality-check", *args, "--reference", str(ref)], env=env
            ).returncode
        else:
            code = subprocess.run(
                cli
                + [
                    "compare",
                    str(ref),
                    str(folder),
                    str(lab / "diff"),
                    "--frames",
                    str(a.frames),
                    "--width",
                    str(a.width),
                ],
                env=env,
            ).returncode
        seconds = [
            json.loads((path / "stats.json").read_text())["seconds"]
            for path in [ref, d]
        ]
        print(
            json.dumps(
                dict(
                    quality_exit=code,
                    original_s=seconds[0],
                    turbo_s=seconds[1],
                    raw_time_ratio=seconds[0] / seconds[1],
                )
            )
        )
        return code


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for key in ["root", "film", "work", "stock", "turbo"]:
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--width", type=int, choices=[540, 1080], required=True)
    p.add_argument("--frames", type=int, default=4)
    p.add_argument("--seed", type=int, default=8371)
    p.add_argument("--shm", action="store_true")
    sys.exit(pair(p.parse_args()))
