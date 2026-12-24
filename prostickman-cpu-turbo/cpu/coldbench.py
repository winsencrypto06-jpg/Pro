"""Paired cold CPU preview trials. Separate process and fresh workspace per side."""

import argparse
import json
import os
from pathlib import Path
from statistics import median
import sys
import time
import engine
import gates
import hostmeter
import integrity as ix
from driver.install import TRIAL_SHA
import regression
from tests.measure import timed

SHELL = "chromium_headless_shell-1148/chrome-linux/"
STOCK = "cd4d501f343479f72be142ad96a02181144504e2d67c2a67c1e8de6e6cbdc4e8"
CHROME = "ca54e4dd0b4c7f8dd9b923df8f4fe6d21f703179592f4135d7821eef24558e2c"


def guard(root, film, work, stock, turbo, frames, pairs):
    if not 2 <= frames <= 480 or frames % 2 or not 1 <= pairs <= 5:
        ix.fatal("Use 1 to 5 pairs and an even 2 to 480 frames")
    if work.exists() or any(
        work.is_relative_to(x) for x in (root, film.parent, stock, turbo)
    ):
        ix.fatal("Use a new workspace outside every input")
    if stock.samefile(turbo) or any(
        ix.digest(b / SHELL / "headless_shell") != CHROME for b in (stock, turbo)
    ):
        ix.fatal("Expected two private copies of pinned Chromium 131")
    drivers = [ix.digest(b / SHELL / "libvk_swiftshader.so") for b in (stock, turbo)]
    if drivers != [STOCK, TRIAL_SHA]:
        ix.fatal("Use stock Subzero followed by a verified LLVM candidate")
    return drivers


def evidence(events, stats, n):
    ready = [e for e in events if e["kind"] == "ready"]
    frames = [e for e in events if e["kind"] == "frame"]
    if (
        len(ready) != 1
        or stats["frames"] != n
        or stats["workers"] != 1
        or stats["cache_hits"] != 0
        or any(e["kind"] == "warm" for e in events)
        or [e["g"] for e in frames] != list(range(n))
        or any(e["f"] != e["g"] * ready[0]["info"]["fps"] / 60 for e in frames)
        or "LLVM 10.0.1" not in ready[0]["glInfo"]["renderer"]
    ):
        ix.fatal("Invalid cold trial or sequence")
    return dict(
        first_ms=frames[0]["ms"],
        later_interval_ms=(frames[-1]["ms"] - frames[0]["ms"]) / (n - 1),
        frames=n,
        cache_hits=0,
        device=ready[0]["glInfo"],
    )


def bench(root, film, work, stock, turbo, width, frames, pairs, reverse, shm):
    drivers = guard(root, film, work, stock, turbo, frames, pairs)
    source = ix.tree(film.parent, ("out", ".git"))
    work.mkdir(parents=True)
    results = []
    for j in range(pairs):
        p = work / f"pair-{j + 1}"
        p.mkdir()
        order = ["stock", "turbo"]
        if bool(j % 2) != reverse:
            order.reverse()
        elapsed = {}
        for side in order:
            d = p / side
            d.mkdir()
            (d / "tmp").mkdir()
            browser = stock if side == "stock" else turbo
            cmd = [sys.executable, "-B"]
            if side == "stock":
                cmd += [ix.HERE / "baseline.py"]
            else:
                cmd += [ix.HERE / "turbo.py", "render-preview", "--single"] + (
                    ["--shm"] if shm else []
                )
            cmd += [
                "--work",
                d / "fresh",
                "--root",
                root,
                "--film",
                film,
                "--seed",
                "8371",
                "--width",
                str(width),
                "--frames",
                str(frames),
            ]
            if ix.tree(film.parent, ("out", ".git")) != source:
                ix.fatal("Input changed")
            print(f"Pair {j + 1}, {side}, {frames} frames", flush=True)
            before = hostmeter.snapshot()
            t = time.monotonic()
            timed(cmd, d, dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=str(browser)))
            elapsed[side] = time.monotonic() - t
            ix.atomic(d / "host.json", hostmeter.delta(before, hostmeter.snapshot()))
        ref = p / "stock/fresh/baseline"
        (run,) = list((p / "turbo/fresh/runs").iterdir())
        m = ix.read(run / "manifest.json")
        if (
            not gates.provenance(ref, run, m)
            or "(Subzero)" not in (ref / "log").read_text()
            or m["frames"] != frames
            or m["key"]["source"] != source
            or ix.tree(film.parent, ("out", ".git")) != source
            or len(ix.valid_frames(run, m)) != frames
        ):
            ix.fatal("Mismatched inputs or baseline")
        stats = json.loads((p / "turbo/log").read_text().splitlines()[-1])
        events = [
            json.loads(line) for line in (run / "events.jsonl").read_text().splitlines()
        ]
        details = evidence(events, stats, frames)
        size = [width, width * 16 // 9]
        for f in [ref, run]:
            engine.probe_video(f / "video.mp4", frames, size)
        pixels = regression.compare(ref, run, p / "diff", frames, size)
        captions = gates.check_captions(film.parent, m)
        mp4 = ix.digest(ref / "video.mp4") == ix.digest(run / "video.mp4") == m["video"]
        ok = bool(pixels["passed"] and captions["passed"] and mp4)
        row = dict(
            order=order,
            seconds=elapsed,
            ratio=elapsed["stock"] / elapsed["turbo"] if ok else None,
            measure=details,
            png_exact=pixels["exact"],
            captions=captions,
            bitstream=mp4,
            video=m["video"],
            passed=ok,
            production_eligible=False,
            drivers=drivers,
        )
        ix.atomic(p / "proof.json", row)
        if not ok:
            ix.fatal("Quality regression, candidate rejected")
        results.append(row)
        print(row, flush=True)
    report = dict(
        cold_pairs=results,
        median_ratio=median(r["ratio"] for r in results),
        width=width,
        fps=60,
        frames=frames,
        production_eligible=False,
    )
    ix.atomic(work / "summary.json", report)
    print("Median speedup", round(report["median_ratio"], 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ["root", "work", "film", "stock", "turbo"]:
        parser.add_argument("--" + key, type=lambda x: Path(x).resolve(), required=True)
    parser.add_argument("--width", type=int, choices=[540, 1080], required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--pairs", type=int, default=1)
    parser.add_argument("--shm", action="store_true")
    parser.add_argument("--reverse", action="store_true")
    bench(**vars(parser.parse_args()))
