"""Seed a separate preview of a different length from verified leading frames."""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from gates import check_captions
from integrity import (
    atomic,
    carry_timeline,
    fatal,
    frame,
    identity,
    lock,
    prepare,
    read,
    validate,
)
from store import clone


def seed_preview(work, episode, key, source_count, target_count):
    """Caller owns the work lock. Never transfer video, approval or quality data."""
    total = key["length"] * 60 // key["fps"]
    if source_count == target_count or not all(
        1 <= count <= 480 and count < total for count in (source_count, target_count)
    ):
        fatal(
            "Choose two different preview lengths, each shorter than the film and at most 480 frames"
        )
    runs = work / "runs"
    source = runs / identity([key, source_count])
    target = runs / identity([key, target_count])
    manifest = source / "manifest.json"
    if (
        runs.is_symlink()
        or source.is_symlink()
        or manifest.is_symlink()
        or not manifest.is_file()
    ):
        fatal("Matching local source checkpoint required")
    if target.is_symlink() or target.exists():
        fatal("Destination already exists. Use resume to continue it")
    old = read(manifest)
    if old["key"] != key or old["frames"] != source_count:
        fatal("Checkpoint does not match the current inputs")
    count = min(source_count, target_count)
    done, captions = {}, {}
    with tempfile.TemporaryDirectory(dir=runs) as temp:
        pending = Path(temp) / "preview"
        pending.mkdir()
        for i in range(count):
            index = str(i)
            path = frame(source, i)
            if (
                path.is_symlink()
                or not path.is_file()
                or index not in old["done"]
                or index not in old["captions"]
            ):
                fatal(f"Missing or unsafe source frame or caption {i}")
            copy = frame(pending, i)
            clone(path, copy)
            sha = validate(copy, key["size"])
            if sha != old["done"][index]:
                fatal(f"Damaged source frame {i}")
            done[index] = sha
            captions[index] = old["captions"][index]
        state = dict(
            key=key,
            frames=count,
            done=done,
            captions=captions,
            timeline=carry_timeline(old, done),
            inherited=count,
        )
        if not state["timeline"]:
            state.pop("timeline")
        if not check_captions(episode, state)["passed"]:
            fatal("Caption check failed for the shared frames")
        state["frames"] = target_count
        atomic(pending / "manifest.json", state)
        pending.rename(target)
    return dict(
        source_frames=source_count,
        frames=target_count,
        inherited=count,
        remaining=target_count - count,
        run=target.name,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("root", "film", "work"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--width", type=int, choices=[540, 1080], required=True)
    parser.add_argument("--seed", type=int, default=8371)
    parser.add_argument("--shm", action="store_true")
    parser.add_argument("--from-frames", type=int, required=True)
    parser.add_argument("--to-frames", type=int, required=True)
    args = parser.parse_args()
    root, film, work = args.root.resolve(), args.film.resolve(), args.work.resolve()
    if work.is_relative_to(film.parent) or work.is_relative_to(root):
        fatal("Work directory must be separate")
    if args.seed != 8371:
        fatal("Only the verified reference seed is supported")
    with lock(work):
        key, episode, demo = prepare(
            root,
            film,
            work,
            dict(
                size=[args.width, args.width * 16 // 9],
                seed=args.seed,
                capture="screenshot",
                lazy=False,
                graph="off",
                shm=args.shm,
                output_fps=60,
            ),
        )
        if not demo:
            fatal("Only the unmodified reference preview has been qualified")
        print(
            json.dumps(
                seed_preview(work, episode, key, args.from_frames, args.to_frames)
            )
        )


if __name__ == "__main__":
    try:
        main()
    except (
        ValueError,
        KeyError,
        TypeError,
        OSError,
        subprocess.SubprocessError,
    ) as exc:
        sys.exit(f"Stopped: {exc}")
