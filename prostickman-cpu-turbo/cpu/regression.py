"""Pixel and time-domain comparisons. No metric can override a mismatching pixel."""

import gates
import integrity as ix
import qcproof
import voice
import math
import subprocess
import sys
import time

import numpy as np
from PIL import Image

from engine import probe_video
from integrity import atomic, digest, fatal, frame, read, valid_frames


def ssim(x, y):
    from scipy.ndimage import gaussian_filter

    def blur(z):
        return gaussian_filter(z, (1.5, 1.5, 0), truncate=3.5)

    x, y = x.astype("float64"), y.astype("float64")
    a, b = blur(x), blur(y)
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    cov = blur(x * y) - a * b
    var = blur(x * x) + blur(y * y) - a * a - b * b
    return float(
        np.mean((2 * a * b + c1) * (2 * cov + c2) / ((a * a + b * b + c1) * (var + c2)))
    )


def load(path):
    with Image.open(path) as im:
        return np.asarray(im.convert("RGBA"))


def compare(a, b, out, n, size, *, window=False):
    if n <= 0:
        fatal("Frame count must be positive")
    expected = {frame(a, i).name for i in range(n)}
    extra = {
        side: sorted(p.name for p in folder.glob("f_*.png") if p.name not in expected)
        for side, folder in (("a", a), ("b", b))
    }
    for root in (a, b):
        for name in expected:
            p = root / name
            if not p.is_file():
                raise FileNotFoundError(p)
            if p.is_symlink():
                fatal("Unexpected frame link")

    out.mkdir(parents=True, exist_ok=False)
    rows = []
    peak = np.zeros((size[1], size[0]), dtype="uint8")
    previous = None
    for i in range(n):
        x, y = load(frame(a, i)), load(frame(b, i))
        if x.shape != y.shape or x.shape[:2] != peak.shape:
            fatal("Different dimensions")
        same = np.array_equal(x, y)
        row = dict(
            i=i, exact=same, mae=0, psnr="inf", ssim=1, changed=0, temporal_delta_mae=0
        )
        if previous is not None:
            u, v = previous
            row["repeat_a"] = np.array_equal(x, u)
            row["repeat_b"] = np.array_equal(y, v)
            if not same or not rows[-1]["exact"]:
                delta = x.astype("int16") - u - y + v
                row["temporal_delta_mae"] = float(np.abs(delta).mean())
        if not same:
            diff = np.abs(x.astype("int16") - y)
            mask = diff.max(axis=2).astype("uint8")
            np.maximum(peak, mask, out=peak)
            Image.fromarray(mask).save(out / f"diff_{i:05d}.png")
            mse = np.square(diff.astype("float64")).mean()
            row.update(
                mae=float(diff.mean()),
                psnr=10 * math.log10(255**2 / mse),
                ssim=ssim(x, y),
                changed=int(np.count_nonzero(mask)),
            )
        rows.append(row)
        previous = x, y
    Image.fromarray(peak).save(out / "max_delta.png")
    summary = dict(
        frames=n,
        size=size,
        exact=sum(r["exact"] for r in rows),
        scope="window" if window else "sequence",
        extra_frames=extra,
        reference_holds=[
            r["i"]
            for r in rows
            if r.get("repeat_a")
            and r.get("repeat_b")
            and r["exact"]
            and rows[r["i"] - 1]["exact"]
        ],
        adjacent_duplicates=[
            r["i"] for r in rows if r.get("repeat_b") and not r.get("repeat_a")
        ],
        changed_pixels=sum(r["changed"] for r in rows),
        rows=rows,
    )
    summary["passed"] = (
        summary["exact"] == n
        and (window or not any(extra.values()))
        and not summary["adjacent_duplicates"]
    )
    atomic(out / "comparison.json", summary)
    return summary


def quality(root, ep, folder, reference):
    state = read(folder / "manifest.json")
    video = folder / "video.mp4"
    n = state["frames"]
    size = state["key"]["size"]
    if len(valid_frames(folder, state)) != n or digest(video) != state["video"]:
        fatal("Damaged checkpoint or video")
    target = folder / f"qa-{time.time_ns()}"
    target.mkdir()
    # Retire an earlier QC link even if an external checker crashes.
    state.pop("quality", None)
    atomic(folder / "manifest.json", state)
    result = dict(
        video=state["video"],
        metadata=probe_video(video, n, size),
        input_sha256=gates.identity(state["key"]),
        baseline=False,
        manual_review_required=True,
        automatic=False,
        technical_passed=False,
        editorial_passed=False,
        voice_present=False,
    )
    result["checkpoint_sha256"] = qcproof.fingerprint(state)
    key = state["key"]
    try:
        plan = read(ep / "out/plan/plan_report.json")
        if not (
            qcproof.complete(plan, qcproof.PLAN, key["length"])
            and ix.tree(ep, ("out", ".git")) == key["source"]
            and ix.tree(ep / "out/plan") == key["bake"]
        ):
            fatal("Invalid plan or changed inputs")
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        result["error"] = "Missing, stale or incomplete input evidence: " + str(exc)
        atomic(target / "results.json", result)
        return result
    result["plan_failures"] = [
        x["name"] for x in plan["gates"] if x["status"] == "FAIL"
    ]
    result["plan_warnings"] = [
        x["name"] for x in plan["gates"] if x["status"] == "WARN"
    ]
    result["captions"] = gates.check_captions(ep, state)
    result["timeline"] = ix.timeline_valid(state)
    result["audio"] = voice.audit(ep, video, n)
    result["voice_present"] = result["audio"]["stream_present"]
    if reference:
        result["baseline"] = gates.provenance(reference, folder, state)
        probe_video(reference / "video.mp4", n, size)
        stats = compare(reference, folder, target / "pixels", n, size)
        result["pixels"] = stats["passed"]
        result["same_bitstream"] = digest(reference / "video.mp4") == digest(video)
        result["same_video"] = result["same_bitstream"] or qcproof.video_payload(
            reference / "video.mp4"
        ) == qcproof.video_payload(video)
    kit = root / "templates/threejs_film"
    tools = root / "tools"
    checker = tools / "ricks_checker/scripts"
    plan_end = (n - 1) * state["key"]["fps"] // 60
    import shutil

    # Keep even the legacy tools' side effects outside the immutable snapshot.
    check_ep = target / "project"
    shutil.copytree(
        ep,
        check_ep,
        ignore=shutil.ignore_patterns(
            "frame_checks", "frame_checks.json", "visibility.json"
        ),
    )
    loop_video = target / "video.mp4"
    shutil.copyfile(video, loop_video)
    film = check_ep / "film.json"
    py = sys.executable
    cmds = {
        "visibility": [
            "node",
            kit / "render_gpu.mjs",
            film,
            "--software",
            "--visibility",
            "--seed",
            str(state["key"]["seed"]),
        ],
        "frames": [
            "node",
            tools / "frame_checks/check.mjs",
            film,
            "--software",
            "--frames",
            f"0-{plan_end}",
        ],
        "native": [
            py,
            tools / "check_film.py",
            video,
            "--film",
            film,
            "--out",
            target / "native",
        ],
        "timed": [
            py,
            "-B",
            ix.HERE / "motion60.py",
            root,
            video,
            "--film",
            film,
            "--output",
            target / "timed",
            "--width",
            str(size[0]),
            "--frames",
            str(n),
        ],
        "loop": [py, tools / "check_loop.py", loop_video],
        "rick_measure": [py, checker / "measure.py", video, "--out", target / "rick"],
        "rick_compare": [py, checker / "compare.py", target / "rick"],
    }
    for name, cmd in cmds.items():
        with (target / (name + ".log")).open("w") as log:
            try:
                result[name] = subprocess.run(
                    cmd, stdout=log, stderr=subprocess.STDOUT, timeout=900
                ).returncode
            except OSError as exc:
                result[name] = str(exc)
            except subprocess.TimeoutExpired:
                result[name] = "timeout"
    result["visual_equivalence"] = bool(
        result["baseline"]
        and result.get("pixels")
        and result.get("same_video")
        and result["captions"]["passed"]
    )
    result["technical_passed"] = bool(
        result["visual_equivalence"]
        and result["timeline"]
        and result["audio"]["passed"]
    )
    result["rick"] = dict(passed=False)
    result["artifacts"] = qcproof.hashes(target)
    try:
        result["rick"] = gates.rick(read(target / "rick/report.json"))
        result["reports"], eligible = qcproof.inspect(
            target, video, state, result["audio"]
        )
        result["editorial_passed"] = bool(
            eligible
            and result["rick"]["passed"]
            and not result["plan_failures"]
            and not result["plan_warnings"]
            and all(result[name] == 0 for name in cmds)
        )
        result["automatic"] = bool(n == 480 and qcproof.bound(target, result))
    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        AttributeError,
    ) as exc:
        result["error"] = "Missing or malformed QC evidence: " + str(exc)
    atomic(target / "results.json", result)
    state["quality"] = {
        "file": target.name + "/results.json",
        "sha256": digest(target / "results.json"),
    }
    atomic(folder / "manifest.json", state)
    return result
