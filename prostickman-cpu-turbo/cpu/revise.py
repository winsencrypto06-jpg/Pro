"""Bounded random-access test for face-only edits to the stationary-set demo.
Keeps candidate results apart from production and normal resume checkpoints.
"""

import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

import engine
import voice
import gates
import integrity as ix
import regression
from store import clone
from turbo import reusable_prefix


def copy_prefix(source, pending, old, key, count, boundary):
    if not 0 < boundary <= count - 3:
        ix.fatal("Need a visible change and two matching guard frames")
    captions, done = {}, {}
    for g in range(boundary):
        i = str(g)
        p = ix.frame(source, g)
        if p.is_symlink() or not p.is_file() or i not in old["captions"]:
            ix.fatal("Incomplete source")
        dest = ix.frame(pending, g)
        clone(p, dest)
        if ix.validate(dest, key["size"]) != old["done"][i]:
            ix.fatal("Source prefix is damaged")
        captions[i], done[i] = old["captions"][i], old["done"][i]
    shared = dict(
        key=key, frames=count, done=done, captions=captions, inherited=boundary
    )
    if old.get("timeline"):
        shared["timeline"] = ix.carry_timeline(old, done)
    ix.atomic(pending / "manifest.json", shared)


def check_guards(previous, state, boundary):
    for g in range(boundary, boundary + 2):
        i = str(g)
        if (
            previous["done"][i] != state["done"][i]
            or previous["captions"][i] != state["captions"][i]
        ):
            ix.fatal("Non-matching guard. Use turbo.py rerender with state replay")


def revise(root, work, original, edit, count, source_count, shm, reference=None):
    import tempfile

    start = time.monotonic()
    if any(work.is_relative_to(p) for p in (root, original.parent, edit.parent)):
        ix.fatal("Use separate trusted work and input directories")
    if not 1 <= count <= source_count <= 480:
        ix.fatal("Require 1 to 480 frames and a source at least as long")
    opts = dict(
        size=[540, 960],
        seed=8371,
        capture="screenshot",
        lazy=False,
        graph="off",
        shm=shm,
        output_fps=60,
    )
    with ix.lock(work):
        old_key, before, known = ix.prepare(root, original, work, opts)
        if not known or source_count * old_key["fps"] >= old_key["length"] * 60:
            ix.fatal(
                "Original must be the unmodified reference example with a partial preview"
            )
        source = work / "runs" / ix.identity([old_key, source_count])
        if (
            source.parent.is_symlink()
            or source.is_symlink()
            or (source / "manifest.json").is_symlink()
        ):
            ix.fatal("Require local source checkpoint")
        old = ix.read(source / "manifest.json")
        if old["key"] != old_key or old["frames"] != source_count:
            ix.fatal("Unexpected checkpoint")
        key, ep, same = ix.prepare(root, edit, work, opts)
        if same or count * key["fps"] >= key["length"] * 60:
            ix.fatal("Only revised previews are supported")
        prev, new = ix.read(before / "film.json"), ix.read(ep / "film.json")
        allowed = {
            x.get("face") for x in prev["acts"] if isinstance(x.get("face"), str)
        }
        if len(prev["acts"]) != len(new["acts"]) or not any(
            x.get("face") != y.get("face") for x, y in zip(prev["acts"], new["acts"])
        ):
            ix.fatal("Expected a face edit")
        for old_act, act in zip(prev["acts"], new["acts"]):
            if (
                old_act.get("face") != act.get("face")
                and act.get("face") not in allowed
            ):
                ix.fatal("Use an expression already present in the example")
        boundary = reusable_prefix(old_key, key, before, ep)
        if not 0 < boundary <= count - 3:
            ix.fatal("Cannot prove a safe prefix. Use turbo.py rerender")
        area = work / "edits"
        if area.is_symlink():
            ix.fatal("Require a local work directory")
        area.mkdir(exist_ok=True)
        # Each invocation is a separate experiment, never an input to turbo.py render.
        target = area / (
            ix.identity([key, count, ix.digest(Path(__file__))])
            + "-"
            + str(time.time_ns())
        )
        cache = work / "rig" / ix.identity([key["engine"], key["runtime"]])
        cache.parent.mkdir(exist_ok=True)
        if engine.capacity() < 1:
            ix.fatal("Insufficient memory for a worker")
        with tempfile.TemporaryDirectory(dir=area) as tmp:
            pending = Path(tmp) / "preview"
            pending.mkdir()
            copy_prefix(source, pending, old, key, count, boundary)
            state, hits = engine.render_frames(
                root, ep, pending, key, count, 1, True, 180, cache
            )
            check_guards(old, state, boundary)
            if hits != boundary or not gates.check_captions(ep, state)["passed"]:
                ix.fatal("Guard, caption or hit count error")
            for p in (before, ep):
                if ix.tree(p) != ix.read(p.parent / "snapshot.json")["files"]:
                    ix.fatal("Modified snapshot")
            engine.encode(pending, state, voice.for_preview(ep, count))
            measured = time.monotonic() - start
            result = dict(
                frames=count,
                hits=hits,
                captured=count - hits,
                guards=[boundary, boundary + 1],
                render_and_encode=measured,
                video=state["video"],
                verified_against_original=False,
                preview_only=True,
                production_eligible=False,
            )
            if reference:
                if not gates.provenance(reference, pending, state):
                    ix.fatal("Use a matching continuous stock baseline for the edit")
                engine.probe_video(reference / "video.mp4", count, key["size"])
                d = regression.compare(
                    reference, pending, pending / "diff", count, key["size"]
                )
                if not d["passed"] or state["video"] != ix.digest(
                    reference / "video.mp4"
                ):
                    ix.fatal("Different revision output. Use the continuous path")
                result.update(
                    verified_against_original=True,
                    exact=d["exact"],
                    changed_pixels=d["changed_pixels"],
                )
            result.update(total=time.monotonic() - start)
            ix.atomic(pending / "revision.json", result)
            pending.rename(target)
            print("Run:", target, flush=True)
            return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "work", "original", "edit", "reference"):
        p.add_argument(
            "--" + name, type=lambda x: Path(x).resolve(), required=name != "reference"
        )
    p.add_argument("--frames", dest="count", type=int, required=True)
    p.add_argument("--source-frames", dest="source_count", type=int, default=480)
    p.add_argument("--shm", action="store_true")
    try:
        print(json.dumps(revise(**vars(p.parse_args()))))
    except (
        ValueError,
        KeyError,
        OSError,
        TypeError,
        subprocess.SubprocessError,
        TimeoutError,
    ) as exc:
        sys.exit(f"Stopped: {exc}")
