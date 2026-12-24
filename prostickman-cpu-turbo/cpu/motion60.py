"""Report camera speed at the real presentation rate, keeping native QC untouched."""

import argparse
import json
import runpy
import sys
from pathlib import Path
import numpy as np
from integrity import check_engine, digest, fatal
from engine import probe_video


def timed_series(data, fm, frames=480, *, diagnostic=False):
    # Native camera fit uses 360x640 for 720x1280 motion units. Preserve the original
    # confidence and cut tests. Express time windows at twice the sample rate.
    g, hist = data["g"], data["hist"]
    if (
        frames < 6
        or g.shape != (frames - 1, 6)
        or len(hist) != frames
        or hist.ndim != 2
        or not np.isfinite(g).all()
        or not np.isfinite(hist).all()
    ):
        fatal("Missing or malformed camera measurements")
    delta = np.abs(np.diff(hist, axis=0)).sum(1)
    med = np.asarray([np.median(delta[max(i - 12, 0) : i + 13]) for i in range(len(g))])
    confidence = g[:, 4]
    cut = ((delta >= 0.5) & (delta >= 3 * med + 0.05)) | (
        (delta >= 0.22) & (delta >= 4 * med + 0.05) & (confidence < 0.06)
    )
    bad = cut | (confidence < 0.04)
    ok = ~np.convolve(cut.astype(int), np.ones(5, dtype=int), mode="same").astype(bool)
    if not ok.any():
        fatal("No measurable interval")
    speed = []
    for col, units in [(0, 2.0), (1, 2.0), (2, fm.CORNER), (3, 1.0)]:
        # 1.2 at 30Hz => 2.4 at 60Hz. Conversion to a 1/30 s reference
        # interval comes after smoothing the trajectory. No video resampling.
        pos = fm.gs(np.cumsum(np.where(bad, 0, g[:, col] * units)), s=2.4)
        speed.append(2 * np.diff(pos, prepend=pos[0]))
    s = np.hypot(np.hypot(*speed[:2]), speed[2])
    S = dict(
        n=len(g),
        sp=s,
        vz=speed[2] / fm.CORNER,
        vr=speed[3],
        cut=cut,
        cutm=~ok,
        hd=delta,
        fps=60.0,
    )
    if not diagnostic:
        x, y = data["gx"], data["gy"]
        if any(v.shape != (frames,) or not np.isfinite(v).all() for v in (x, y)):
            fatal("Missing gradient measurements")
        ratio = np.maximum(x, y)[1:] / (np.minimum(x, y)[1:] + 1e-6)
        S["whip0"] = ok & ((s >= 40) | ((confidence < 0.04) & (ratio > 2.2)))
    return S


def report_series(data, fm):
    S = timed_series(data, fm, diagnostic=True)
    g = data["g"]
    s, cut, ok, confidence = S["sp"], S["cut"], ~S["cutm"], g[:, 4]
    return dict(
        fitted=len(g),
        intervals_used=int(ok.sum()),
        low_confidence=int((confidence < 0.04).sum()),
        cuts=int(cut.sum()),
        still_percent=100 * float(np.mean(s[ok] < 0.3)),
        rest_percent=100 * float(np.mean(s[ok] < 2)),
        median_px_per_1_30_s=float(np.median(s[ok])),
        p90_px_per_1_30_s=float(np.percentile(s[ok], 90)),
    )


def measured(S, words, fm, original):
    # check_film distinguishes planned flashes from cuts. Restore its time
    # window in seconds and avoid wrapping adjacent frames across the ends.
    S["cutm"] = np.convolve(S["jumps"].astype(int), np.ones(5, int), mode="same") > 0
    result = original(S, words)
    n = S["n"]
    result["dur"] = (n + 1) / 60
    for key in ("cuts_10s", "holds_10s", "whips_min"):
        result[key] *= n / (n + 1)
    # Rate is per 1/30 s, integration steps are 1/60 s.
    result["roll_drift_deg"] /= 2
    vz = S["vz"]
    peaks = [
        100 * float(np.abs(vz[a : a + k]).max())
        for sign in (1, -1)
        for a, k in fm.spans((sign * vz * 100 >= 0.3) & ~S["cutm"], 6)
        if 50 * abs(vz[a : a + k].sum()) >= 15
    ]
    result["zoom_peak_p90"] = float(np.percentile(peaks, 90)) if peaks else 0.0
    return result


def recheck(root, video, width, film, output, frames):
    # Called in its own process. Reuse the current native fit, never the
    # previous preview's results. Do not edit the kit or its official report.
    check_engine(root)
    meta = probe_video(video, frames, [width, width * 16 // 9])
    sys.path.insert(0, str(root / "tools/measure"))
    import film_motion as fm

    source = output.parent / "native/motion_raw.npz"
    with np.load(source, allow_pickle=False) as fit:
        S = timed_series(fit, fm, frames)
    S["jumps"] = S["cut"].copy()
    output.mkdir()
    evidence = dict(
        video=digest(video),
        fit=digest(source),
        metadata=meta,
        frames=frames,
        intervals=frames - 1,
        duration=frames / 60,
        pts_verified=frames,
    )
    (output / "timing.json").write_text(json.dumps(evidence, indent=2))
    original = fm.analyse
    fm.raw = lambda *args: S
    fm.series = lambda data: data
    fm.analyse = lambda data, words=None: measured(data, words, fm, original)
    script = root / "tools/check_film.py"
    sys.argv = list(map(str, [script, video, "--film", film, "--out", output]))
    runpy.run_path(str(script), run_name="__main__")


def analyse(root, video, width):
    check_engine(root)
    meta = probe_video(video, 480, [width, width * 16 // 9])
    sys.path.insert(0, str(root / "tools/measure"))
    import film_motion as fm

    original = digest(video)
    raw = fm.raw(str(video))
    normal = report_series(raw, fm)
    native = fm.analyse(fm.series(raw))
    if digest(video) != original:
        fatal("Video changed during measurement")
    return dict(
        diagnostic_only=True,
        video=original,
        metadata=meta,
        duration=8,
        reference_rate_hz=30,
        decoded_fps=60,
        native_reported_seconds=native["dur"],
        native_still_percent=native["pct_hold03"],
        native_rest_percent=native["pct_settled"],
        measured=normal,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("video", type=Path)
    p.add_argument("--width", type=int, choices=(540, 1080), required=True)
    p.add_argument("--film", type=Path)
    p.add_argument("--output", type=Path)
    p.add_argument("--frames", type=int, default=480)
    args = p.parse_args()
    if args.film and args.output:
        recheck(
            args.root.resolve(),
            args.video.resolve(),
            args.width,
            args.film.resolve(),
            args.output.resolve(),
            args.frames,
        )
        sys.exit(0)
    print(
        json.dumps(
            analyse(args.root.resolve(), args.video.resolve(), args.width), indent=2
        )
    )
