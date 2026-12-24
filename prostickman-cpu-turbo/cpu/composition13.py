"""Create an independent second camera proposal in a new folder, without touching the kit."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import camera_option
import integrity as ix


def update(config):
    st = config["takes"][0]["stations"][1]
    if (
        st["word"] != "stopped"
        or st["pos"] != [0.17, -1.24, 1.15]
        or st["aim"] != [0, 0, 1.39]
        or st["lens"] != 24
    ):
        ix.fatal("Unexpected opening camera")
    st["pos"][1] = -1.72
    st["aim"][2] = 1.21


def create(root, output):
    if output.exists() or output.is_relative_to(root):
        ix.fatal("Choose a new directory outside the kit")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as stage:
        draft = Path(stage) / "draft"
        camera_option.proposal(root, draft)
        data = ix.read(draft / "film.json")
        update(data)
        candidate = Path(stage) / "proposal"
        candidate.mkdir()
        for name in ix.tree(draft, ("out",)):
            if name == "film.json":
                continue
            target = candidate / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((draft / name).read_bytes())
        film = candidate / "film.json"
        film.write_text(
            json.dumps(data, indent=1) + "\n", encoding="utf8", newline="\n"
        )
        print("Separate opening proposal", flush=True)
        subprocess.run(
            [sys.executable, root / "tools/film_plan.py", "check", film], check=True
        )
        gates = ix.read(candidate / "out/plan/plan_report.json")["gates"]
        if len(gates) != 42 or not all(item["status"] == "PASS" for item in gates):
            ix.fatal("Proposal did not pass plan checks")
        if output.exists():
            ix.fatal("Output already exists")
        candidate.rename(output)
        print(output, ix.digest(output / "film.json"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    create(args.root.resolve(), args.output.resolve())
