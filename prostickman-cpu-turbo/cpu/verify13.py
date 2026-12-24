"""Read-only checks of the packaged CPU previews, evidence and timings. Never renders."""

import json

import coldbench
import engine
import gates
import integrity as ix


CASES = {
    "sixty": (60, 540),
    "hd": (12, 1080),
    "hd60": (60, 1080),
    "repeat": (60, 1080),
    "eight": (480, 540),
}


def frame_proof(original, manifest, diff, n):
    indices = {str(i) for i in range(n)}
    if (
        original["frames"] != n
        or manifest["frames"] != n
        or original["start"] != 0
        or set(original["png"]) != indices
        or original["png"] != manifest["done"]
        or set(manifest["captions"]) != indices
        or len(set(original["png"].values())) != n
    ):
        ix.fatal("PNG or caption manifest mismatch")
    if (
        not diff["passed"]
        or diff["exact"] != n
        or diff["frames"] != n
        or diff["changed_pixels"]
        or diff["adjacent_duplicates"]
        or [r["i"] for r in diff["rows"]] != list(range(n))
        or any(
            not r["exact"]
            or r["changed"]
            or r["mae"]
            or r["ssim"] != 1
            or r["psnr"] != "inf"
            or r["temporal_delta_mae"]
            or r.get("repeat_a")
            or r.get("repeat_b")
            for r in diff["rows"]
        )
    ):
        ix.fatal("Frame evidence is incomplete or inconsistent")


def verify(tag, n, width, base=ix.HERE):
    historical = tag == "eight"
    d = base / "reports/v13" / tag
    a = base / "reports/v11/golden" if historical else d / "stock/baseline"
    b = d if historical else d / "turbo"
    ref = ix.read(a / "baseline.json")
    m = ix.read(b / "manifest.json")
    proof = ix.read(d / "proof.json")
    if tag == "repeat":
        original = ix.read(d.parent / "hd60/proof.json")
        if (
            original["order"] != ["turbo", "stock"]
            or proof["order"] != ["stock", "turbo"]
            or ref["png"]
            != ix.read(d.parent / "hd60/stock/baseline/baseline.json")["png"]
        ):
            ix.fatal("Repeat order or PNG fingerprints changed")
    key = m["key"]
    size = [width, width * 16 // 9]
    if (
        key["size"] != size
        or key["seed"] != 8371
        or key["output_fps"] != 60
        or key["graph"] != "off"
        or key["lazy"]
        or key["capture"] != "screenshot"
        or n * key["fps"] >= key["length"] * 60
        or gates.visual(key) != ref["visual"]
        or ix.digest(a / "log") != ref["log"]
        or "(Subzero)" not in (a / "log").read_text()
    ):
        ix.fatal("Scene or renderer mismatch")
    diff = ix.read(d / "diff/comparison.json")
    frame_proof(ref, m, diff, n)
    vid = ref["video"]
    if not proof["bitstream"] or proof["video"] != vid or m["video"] != vid:
        ix.fatal("Video evidence mismatch")
    for label in ("Asli", "Turbo"):
        path = base / "previews" / f"{label}-V13-{n}-{width}.mp4"
        if ix.digest(path) != vid:
            ix.fatal("Video failed integrity check")
        engine.probe_video(path, n, size)
    events = [
        json.loads(line) for line in (b / "events.jsonl").read_text().splitlines()
    ]
    stats = json.loads((b / "log").read_text().splitlines()[-1])
    details = coldbench.evidence(events, stats, n)
    if historical:
        qa = ix.read(d / "qa/results.json")
        if (
            qa["automatic"]
            or not qa["visual_equivalence"]
            or qa["video"] != vid
            or qa["input_sha256"] != ix.identity(key)
            or proof["driver"] != coldbench.TRIAL_SHA
            or proof["exact"] != n
        ):
            ix.fatal("Unexpected eight-second QC state")
        seconds = [ix.read(p / "stats.json")["seconds"] for p in [a, b]]
        captions = proof["caption"]
    else:
        if (
            not proof["passed"]
            or proof["production_eligible"]
            or proof["measure"] != details
            or proof["drivers"] != [coldbench.STOCK, coldbench.TRIAL_SHA]
            or proof["png_exact"] != n
            or ix.read(d / "summary.json")["cold_pairs"] != [proof]
        ):
            ix.fatal("Unexpected cold benchmark evidence")
        seconds = [proof["seconds"][side] for side in ("stock", "turbo")]
        captions = proof["captions"]
    if (
        not captions["passed"]
        or captions["mismatch"]
        or captions["frames"] != n
        or min(seconds) <= 0
        or seconds[0] / seconds[1] != proof["ratio"]
    ):
        ix.fatal("Invalid captions or speed measurement")
    return dict(
        frames=n,
        width=width,
        native_fps=60,
        comparison="archive" if historical else "paired",
        seconds=seconds,
        ratio=proof["ratio"],
        sha256=vid,
        cache_hits=details["cache_hits"],
    )


if __name__ == "__main__":
    result = {tag: verify(tag, *args) for tag, args in CASES.items()}
    print(json.dumps(dict(samples=result, production_eligible=False), indent=2))
