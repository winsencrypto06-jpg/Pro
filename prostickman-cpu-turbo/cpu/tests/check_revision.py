"""Check a face-only preview revision against its own independent stock reference."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gates
from engine import probe_video
from integrity import digest, fatal, frame, read, valid_frames, tree
from regression import compare, load


def check(before, after, stock, episode, out):
    old, new = [read(p / "manifest.json") for p in (before, after)]
    n = new["frames"]
    key = new["key"]
    if not 0 < n <= 480 or old["frames"] != n or n * key["fps"] >= key["length"] * 60:
        fatal("Two previews of the same length are required")
    if before.samefile(after) or any(
        len(valid_frames(p, m)) != n or digest(p / "video.mp4") != m["video"]
        for p, m in [(before, old), (after, new)]
    ):
        fatal("Expected intact independent checkpoints")
    if tree(episode, ("out", ".git")) != key["source"]:
        fatal("Different episode than the revised preview")
    if old["key"]["size"] != key["size"] or not gates.provenance(stock, after, new):
        fatal("Wrong size or mismatched stock proof")
    for path in [stock, after]:
        probe_video(path / "video.mp4", n, key["size"])
    captions = gates.check_captions(episode, new)
    bitstream = digest(stock / "video.mp4") == new["video"]
    result = compare(stock, after, out, n, key["size"])
    changed = [
        i
        for i in range(n)
        if old["done"][str(i)] != new["done"][str(i)]
        and (load(frame(before, i)) != load(frame(after, i))).any()
    ]
    events = [
        json.loads(line) for line in (after / "events.jsonl").read_text().splitlines()
    ]

    def indices(kind):
        return [event["g"] for event in events if event["kind"] == kind]

    inherited = new.get("inherited", 0)
    # This integration test deliberately covers a change *inside* the prefix length.
    # A fresh one-pass revision must rebuild state before publishing the new tail.
    ok = (
        changed
        and 0 < inherited <= min(changed)
        and indices("warm") == list(range(inherited))
        and indices("frame") == list(range(inherited, n))
        and result["passed"]
        and captions["passed"]
        and bitstream
    )
    return dict(
        passed=bool(ok),
        frames=n,
        inherited=inherited,
        warm=indices("warm"),
        captured=indices("frame"),
        changed_vs_old=changed,
        captions=captions,
        verified_provenance=True,
        same_bitstream=bitstream,
        video=new["video"],
        exact_vs_stock=result["exact"],
        changed_pixels_vs_stock=result["changed_pixels"],
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for field in ("before", "after", "stock", "episode", "out"):
        p.add_argument("--" + field, type=Path, required=True)
    report = check(**vars(p.parse_args()))
    print(json.dumps(report, indent=2))
    sys.exit(int(not report["passed"]))
