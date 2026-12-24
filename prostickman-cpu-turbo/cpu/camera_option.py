"""Make a separate, optional preview candidate for the verified example."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

import integrity as ix


def proposal(root, output):
    if output.is_relative_to(root) or output.exists():
        ix.fatal("Choose a new folder outside the kit")
    ix.check_engine(root)
    source = root / ix.DEMO
    expected = {
        k[len(ix.DEMO) :]: v for k, v in ix.upstream().items() if k.startswith(ix.DEMO)
    }
    if ix.tree(source, ("out",)) != expected:
        ix.fatal("Example has changed")
    data = ix.read(source / "film.json")
    station = data["takes"][0]["stations"][3]
    if station["word"] != "own" or station["aim"] != [-2.26, -0.01, 0.63]:
        ix.fatal("Unexpected shot")
    station["aim"][2] = 0.72
    output.mkdir(parents=True, exist_ok=False)
    for name, sha in expected.items():
        if name == "film.json":
            continue
        dst = output / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / name, dst)
        if ix.digest(dst) != sha:
            ix.fatal("Changed input")
    film = output / "film.json"
    film.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8", newline="\n")
    subprocess.run(
        [sys.executable, root / "tools/film_plan.py", "check", film], check=True
    )
    print(film, ix.digest(film))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    proposal(args.root.resolve(), args.output.resolve())
