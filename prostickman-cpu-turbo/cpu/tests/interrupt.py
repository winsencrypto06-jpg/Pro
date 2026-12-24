"""Recover and validate only a six-frame preview in a fresh POSIX test folder."""

import argparse
import json
import signal
import subprocess
import sys
from pathlib import Path


def test(root, work, reference):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import integrity as ix
    import regression

    if work.is_relative_to(root) or work.is_relative_to(reference):
        raise ValueError("New workspace required")
    work.mkdir(parents=True, exist_ok=False)
    film = root / "templates/film_example/film.json"

    def command(action, extra=()):
        return [
            sys.executable,
            ix.HERE / "turbo.py",
            action,
            "--root",
            root,
            "--film",
            film,
            "--work",
            work,
            "--width",
            "540",
            "--frames",
            "6",
            "--shm",
            *extra,
        ]

    with subprocess.Popen(
        command("profile"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
    ) as p:
        for line in p.stdout:
            if line.startswith("Run: "):
                d = Path(line[5:].strip())
            if line.startswith("2/6 "):
                p.send_signal(signal.SIGINT)
                break
        p.communicate(timeout=90)
    manifest = d / "manifest.json"
    first = ix.read(manifest)
    if p.returncode == 0 or len(first["done"]) != 2:
        raise RuntimeError("Did not interrupt two-frame checkpoint")
    ix.atomic(work / "interrupted.json", first)
    stamp = ix.frame(d, 0).stat().st_mtime_ns
    summary = {"interrupt_code": p.returncode, "frames_before_stop": len(first["done"])}
    for label, hits in [("resumed", 2), ("repaired", 5), ("cached", 6)]:
        if label == "repaired":
            # Only the throwaway test work created above. Never touch an upstream file.
            ix.frame(d, 3).write_bytes(b"intentional corruption")
        log = subprocess.check_output(command("resume"), text=True)
        stats = json.loads(log.splitlines()[-1])
        if stats["cache_hits"] != hits or ix.frame(d, 0).stat().st_mtime_ns != stamp:
            raise RuntimeError("Unexpected cache miss")
        if not regression.compare(reference, d, work / label, 6, [540, 960])["passed"]:
            raise RuntimeError("Recovery mismatch")
        summary[label] = stats
    result = subprocess.check_output(command("rerender", ["--range", "3-3"]), text=True)
    summary["forced"] = json.loads(result.splitlines()[-1])
    if (
        summary["forced"]["cache_hits"] != 5
        or not regression.compare(reference, d, work / "forced", 6, [540, 960])[
            "passed"
        ]
    ):
        raise RuntimeError("Bad repair range")
    if ix.digest(reference / "video.mp4") != ix.digest(d / "video.mp4"):
        raise RuntimeError("Video mismatch")
    summary["reference_video"] = ix.digest(reference / "video.mp4")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ["root", "work", "reference"]:
        parser.add_argument(arg, type=Path)
    a = parser.parse_args()
    test(a.root.resolve(), a.work.resolve(), a.reference.resolve())
