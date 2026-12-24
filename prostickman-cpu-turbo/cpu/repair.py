"""Rebuild damaged preview PNGs against a previously complete, trusted manifest.

Publishes a new workspace only if every recorded digest and caption still matches.
"""

import argparse
from pathlib import Path
import tempfile
import time

import engine
import voice
import gates
import integrity as ix
from store import clone


def validate_source(state, key, n):
    ids = {str(i) for i in range(n)}
    if (
        not 1 <= n <= 480
        or n * key["fps"] >= key["length"] * 60
        or state["frames"] != n
        or state["key"] != key
        or set(state["done"]) != ids
        or set(state["captions"]) != ids
        or not state.get("video")
    ):
        ix.fatal(
            "Need a previously completed partial preview. Use resume for unfinished work"
        )


def verify_match(folder, before, after):
    if any(before[k] != after[k] for k in ("key", "frames", "captions", "done")):
        ix.fatal("Different pixels, captions or settings. Use continuous resume")
    if before.get("timeline") and (
        before["timeline"] != after.get("timeline") or not ix.timeline_valid(after)
    ):
        ix.fatal("Timeline differs from the original checkpoint")
    if ix.valid_frames(folder, after) != before["done"]:
        ix.fatal("Damaged frame after recovery")


def repair(root, film, work, output, width, frames, shm):
    start = time.monotonic()
    if (
        output.exists()
        or not work.is_dir()
        or any(d.is_relative_to(s) for d in (work, output) for s in (root, film.parent))
        or output.is_relative_to(work)
        or not 1 <= frames <= 480
    ):
        ix.fatal("Use existing work and a new, separate output outside all inputs")
    opts = dict(
        size=[width, width * 16 // 9],
        seed=8371,
        capture="screenshot",
        lazy=False,
        graph="off",
        shm=shm,
        output_fps=60,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with ix.lock(work), tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        new = Path(tmp) / "recovered"
        key, ep, demo = ix.prepare(root, film, new, opts)
        if not demo:
            ix.fatal("Only the exact supplied demonstration is supported")
        run = ix.identity([key, frames])
        source = work / "runs" / run
        if any(
            p.is_symlink() for p in [source.parent, source, source / "manifest.json"]
        ):
            ix.fatal("Require local checkpoint")
        old = ix.read(source / "manifest.json")
        validate_source(old, key, frames)
        good = ix.valid_frames(source, old)
        if not 0 < len(good) < frames:
            ix.fatal("Expected a partial loss of numbered PNG files")
        if not gates.check_captions(ep, old)["passed"]:
            ix.fatal("Caption mismatch")
        folder = new / "runs" / run
        folder.mkdir(parents=True)
        engine.budget(folder, key["size"])
        for i in good:
            clone(ix.frame(source, int(i)), ix.frame(folder, int(i)))
        ix.atomic(
            folder / "manifest.json",
            dict(
                key=key,
                frames=frames,
                done=good,
                timeline=ix.carry_timeline(old, good),
                captions={i: old["captions"][i] for i in good},
            ),
        )
        cache = work / "rig" / ix.identity([key["engine"], key["runtime"]])
        if cache.is_symlink() or cache.parent.is_symlink():
            ix.fatal("Require local rig")
        if not cache.exists():
            cache = new / "rig" / cache.name
            cache.parent.mkdir()
        state, hits = engine.render_frames(
            root, ep, folder, key, frames, 1, True, 240, cache
        )
        verify_match(folder, old, state)
        if (
            hits != len(good)
            or ix.tree(ep) != ix.read(ep.parent / "snapshot.json")["files"]
        ):
            ix.fatal("Inputs changed during recovery")
        # Never splice new images into a video. Preserve an intact, verified encode.
        video = source / "video.mp4"
        reused = (
            not video.is_symlink()
            and video.is_file()
            and ix.digest(video) == old["video"]
        )
        if reused:
            clone(video, folder / "video.mp4")
            state["video"] = old["video"]
        else:
            engine.encode(folder, state, voice.for_preview(ep, frames))
        if ix.digest(folder / "video.mp4") != old["video"]:
            ix.fatal("Video differs from the completed preview")
        engine.probe_video(folder / "video.mp4", frames, key["size"])
        ix.atomic(folder / "manifest.json", state)
        report = dict(
            verified=frames,
            work=state.get("work", {}),
            repaired=sorted(int(i) for i in old["done"] if i not in good),
            reused_video=reused,
            preview_only=True,
            production_eligible=False,
            seconds=time.monotonic() - start,
        )
        ix.atomic(folder / "repair.json", report)
        if output.exists():
            ix.fatal("Output appeared during recovery")
        new.rename(output)
        print("Run:", output / "runs" / run)
        print(report)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "film", "work", "output"):
        p.add_argument("--" + name, type=lambda x: Path(x).resolve(), required=True)
    p.add_argument("--width", type=int, choices=[540, 1080], required=True)
    p.add_argument("--frames", type=int, required=True)
    p.add_argument("--shm", action="store_true")
    repair(**vars(p.parse_args()))
