"""Read-only checks for time and channel integrity. Never rewrite voice files."""

import json
import subprocess
from fractions import Fraction
import numpy as np
from integrity import digest, fatal


def audio_info(path):
    data = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "a",
                "-show_entries",
                "stream=codec_name,sample_rate,channels,time_base,start_time,duration_ts",
                "-of",
                "json",
                path,
            ]
        )
    )
    if len(data["streams"]) != 1:
        fatal("Expected one audio track")
    s = data["streams"][0]
    return dict(
        channels=int(s["channels"]),
        hz=int(s["sample_rate"]),
        duration=float(Fraction(s["time_base"]) * s["duration_ts"]),
        start=float(s.get("start_time", 0)),
        codec=s["codec_name"],
        sha256=digest(path),
    )


def before(path, n):
    src = audio_info(path)
    if src["duration"] > n / 60:
        fatal("VO exceeds video duration. No trimming allowed")
    if (
        src["hz"] <= 0
        or src["channels"] <= 0
        or src["duration"] <= 0
        or not np.isfinite(src["duration"])
        or not np.isfinite(src["start"])
    ):
        fatal("Invalid VO timing")
    return src


def read_samples(path, c):
    buf = subprocess.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-i",
            path,
            "-map",
            "0:a:0",
            "-f",
            "f32le",
            "pipe:1",
        ]
    )
    return np.frombuffer(buf, dtype="<f4").reshape(-1, c)


def verify(src, voice, target, n):
    from scipy.signal import correlate

    out = audio_info(target)
    if src["sha256"] != digest(voice):
        fatal("Source VO changed")
    if (
        src["channels"] != out["channels"]
        or src["hz"] != out["hz"]
        or out["codec"] != "aac"
    ):
        fatal("Audio layout or rate changed")
    rate = src["hz"]
    if (
        not np.isfinite(out["duration"])
        or not np.isfinite(out["start"])
        or abs(out["start"]) > 1 / rate
        or out["duration"] < src["duration"] - 1 / rate
        or abs(out["duration"] - n / 60) > 2048 / rate
    ):
        fatal("Audio duration mismatch")
    a = read_samples(voice, src["channels"])
    b = read_samples(target, out["channels"])
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        fatal("Nonfinite samples")
    if len(b) < len(a):
        fatal("Missing audio samples")
    offsets = []
    # Cover all channels in successive windows, skipping silent blocks.
    pad = rate // 10
    for ch in range(a.shape[1]):
        for s in range(0, len(a), rate):
            x = a[s : s + rate, ch].astype(float)
            if len(x) < rate // 50 or np.max(abs(x)) < 1e-4:
                continue
            t = max(0, s - pad)
            y = b[t : s + len(x) + pad, ch].astype(float)
            corr = correlate(y, x, mode="valid", method="fft")
            i = int(corr.argmax())
            delta = i + t - s
            score = float(
                corr[i]
                / (np.linalg.norm(x) * np.linalg.norm(y[i : i + len(x)]) + 1e-20)
            )
            if abs(delta) > rate / 120 or not score >= 0.90:
                fatal("Audio sync or correlation failure")
            offsets.append(dict(channel=ch, sample=s, lag=delta, similarity=score))
    if not offsets:
        fatal("No measurable audio")
    lags = [r["lag"] for r in offsets]
    drift = max(lags) - min(lags)
    if drift > rate / 120:
        fatal("Audio drift")
    if len(b) > len(a) + 2048 and np.max(np.abs(b[len(a) + 2048 :])) > 1e-4:
        fatal("Unexpected audio after VO")
    active = np.flatnonzero(np.max(np.abs(b[: round(n * rate / 60)]), axis=1) > 0.01)
    if not active.size:
        fatal("No audible signal above -40 dBFS")
    head = active[0] / rate
    tail = (round(n * rate / 60) - 1 - active[-1]) / rate
    return dict(
        head_s=float(head),
        tail_s=float(tail),
        seam_passed=bool(max(head, tail) <= 0.15),
        drift_samples=drift,
        source=src,
        output=out,
        windows=offsets,
        max_lag_samples=max(abs(x["lag"]) for x in offsets),
    )


def source(ep):
    tracks = [
        ep / "voice" / name
        for name in ("voice.wav", "voice.mp3")
        if (ep / "voice" / name).is_file()
    ]
    if len(tracks) > 1:
        fatal("Ambiguous VO. Select one original track in the project copy")
    return tracks[0] if tracks else None


def for_preview(ep, n):
    track = source(ep)
    if track and audio_info(track)["duration"] > n / 60:
        print(
            "VO longer than preview. Leaving preview silent and QC blocked. No trimming."
        )
        return None
    return track


def loudness(path):
    """Measure only, never write the normalized output."""
    proc = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "info",
            "-i",
            path,
            "-map",
            "0:a:0",
            "-af",
            "loudnorm=print_format=json",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    values = json.loads(
        proc.stderr[proc.stderr.rindex("{") : proc.stderr.rindex("}") + 1]
    )
    data = {k: float(values[k]) for k in ("input_i", "input_lra", "input_tp")}
    if not all(np.isfinite(n) for n in data.values()):
        fatal("Unmeasurable loudness")
    return data


def tracks(path):
    data = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "a",
                "-show_entries",
                "stream=index",
                "-of",
                "json",
                path,
            ],
            timeout=60,
        )
    )
    return len(data["streams"])


def audit(ep, video, n):
    from gates import word_times

    result = dict(passed=False, stream_present=False, source_present=False)
    try:
        track = source(ep)
        result["source_present"] = track is not None
        if not video.is_file():
            fatal("Missing preview")
        count = tracks(video)
        result.update(stream_count=count, stream_present=count == 1)
        if count != 1 or not track:
            fatal("Both a single VO and a single preview audio stream are required")
        src = before(track, n)
        words = word_times(ep)
        if any(w["e"] > src["duration"] + 1 / src["hz"] for w in words):
            fatal("Words exceed VO duration")
        evidence = verify(src, track, video, n)
        left, right = loudness(track), loudness(video)
        result.update(
            word_count=len(words),
            source_loudness=left,
            preview_loudness=right,
            **evidence,
        )
        if abs(left["input_i"] - right["input_i"]) > 1.0:
            fatal("Integrated loudness changed by more than 1 LU")
        result["passed"] = True
    except (
        OSError,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
        subprocess.SubprocessError,
    ) as exc:
        result["error"] = str(exc)
    return result
