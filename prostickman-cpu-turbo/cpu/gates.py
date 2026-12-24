"""Strict validation against the pinned ink-blender profile and painter timing."""

import math
import re
from integrity import HERE, digest, read, frame, identity


def finite(x):
    return type(x) in (int, float) and math.isfinite(x)


def rick(report):
    # Lock the expected names, exemptions and numeric ranges, not the demo's scores.
    expected = read(HERE / "reports/v13/eight/qa/rick/report.json")
    errors = []
    bad = []
    failed = []
    counts = [0, 0]
    if not isinstance(report, dict) or report.get("profile") != "ink-blender":
        report = {}
        errors.append("profile")
    if not isinstance(report.get("shots"), list):
        errors.append("shots")
    elif any(
        not isinstance(r, dict)
        or type(r.get("shot")) is not int
        or r["shot"] < 1
        or not all(finite(r.get(k)) for k in ("yours", "ref_p5", "ref_p95"))
        or not all(isinstance(r.get(k), str) and r[k] for k in ("start", "what", "how"))
        for r in report["shots"]
    ):
        errors.append("malformed shot")
    for i, (field, label, flag) in enumerate(
        [("checks", "check", "severity"), ("patterns", "id", "holds")]
    ):
        schema = {x[label]: x for x in expected[field]}
        rows = report.get(field)
        seen = set()
        if not isinstance(rows, list) or len(rows) != len(schema):
            errors.append(field + " count")
        for row in rows if isinstance(rows, list) else []:
            name = row.get(label) if isinstance(row, dict) else None
            if not isinstance(name, str) or name not in schema or name in seen:
                errors.append(field + " unknown/duplicate")
                continue
            seen.add(name)
            spec = schema[name]
            if (
                not spec.keys() <= row.keys()
                or flag not in row
                or row.get("exempt") is not spec["exempt"]
            ):
                errors.append(name + " status")
                continue
            value = row[flag]
            if i == 0 and any(
                row.get(k) != spec[k]
                for k in (
                    "exempt_reason",
                    "unit",
                    "area",
                    "digits",
                    "ref_min",
                    "ref_median",
                    "ref_max",
                )
            ):
                errors.append(name + " profile")
                continue
            if i and "title" in spec and spec["title"] != row.get("title"):
                errors.append(name + " title")
                continue
            if spec["exempt"]:
                if (
                    value is not None
                    or (i and row.get("yours") != spec["yours"])
                    or (not i and row.get("verdict") != spec["verdict"])
                ):
                    errors.append(name + " invalid exemption")
                continue
            if i == 0:
                y = row.get("yours")
                if not finite(value) or not finite(y):
                    errors.append(name + " unmeasured")
                    continue
                lo, hi = spec["ref_min"], spec["ref_max"]
                span = max(hi - lo, 1e-9)
                severity = (
                    0
                    if lo - 0.01 * span <= y <= hi + 0.01 * span
                    else max(lo - y, y - hi) / span
                )
                if (
                    row.get("side")
                    != ("" if severity == 0 else "low" if y < lo else "high")
                    or value < 0
                    or not math.isclose(value, severity, abs_tol=1e-12)
                    or (value == 0) != (row.get("verdict") == "like theirs")
                ):
                    errors.append(name + " inconsistent score")
                    continue
                if value != 0:
                    bad.append(name)
            else:
                if (
                    type(value) is not bool
                    or not isinstance(row.get("yours"), str)
                    or not row["yours"].strip()
                    or row["yours"] == "no audio track"
                ):
                    errors.append(name + " unmeasured")
                    continue
                if not value:
                    failed.append(name)
            counts[i] += 1
        if seen != schema.keys():
            errors.append(field + " incomplete")
    return dict(
        passed=not (errors or bad or failed),
        complete=not errors,
        errors=errors,
        checks=counts[0],
        within=counts[0] - len(bad),
        outside=bad,
        patterns=counts[1],
        held=counts[1] - len(failed),
        failed=failed,
    )


def word_times(ep):
    film = read(ep / "film.json")
    path = (ep / film.get("words", "voice/words.json")).resolve()
    if not path.is_relative_to(ep.resolve()):
        raise ValueError("Invalid word path")
    words = read(path)
    if not isinstance(words, list) or not words:
        raise ValueError("Empty word track")
    start = -1
    for word in words:
        if (
            not isinstance(word, dict)
            or not isinstance(word.get("w"), str)
            or not word["w"].strip()
            or not all(finite(word.get(k)) for k in ("s", "e"))
            or not (0 <= word["s"] < word["e"] and word["s"] >= start)
        ):
            raise ValueError("Invalid word or timestamp")
        start = word["s"]
    return words


def chunks(words, style="rubik"):
    parts = []
    i = 0
    while i < len(words):
        a = words[i]
        if style == "old":
            parts.append((a["s"] - 0.1, a["e"], re.sub(r"""[.,?!"';:]""", "", a["w"])))
            i += 1
            continue
        txt = a["w"].strip()
        end = a["e"]
        i += 1
        if i < len(words):
            b = words[i]
            joint = txt + " " + b["w"].strip()
            if (
                len(txt.encode("utf-16-le")) <= 6
                and txt
                and txt[-1] not in ".,?!;:"
                and len(joint.encode("utf-16-le")) <= (20 if style == "rick" else 24)
                and b["s"] - end < 0.25
            ):
                txt = joint
                end = b["e"]
                i += 1
        parts.append((a["s"] - 0.1, end, txt.translate(str.maketrans("", "", '"“”'))))
    return parts


def check_captions(ep, state):
    film = read(ep / "film.json")
    style = film.get("caption_style", "rubik")
    if film.get("captions") is False or style not in ("rubik", "old", "rick"):
        return dict(passed=False, reason="Unsupported or disabled captions")
    try:
        parts = chunks(word_times(ep), style)
    except (OSError, ValueError, TypeError):
        return dict(passed=False, reason="Invalid timed words")
    S = film.get("subtitle", {}) if style == "rubik" else {}
    ypos = {"rubik": S.get("y", 0.74), "old": 0.67, "rick": 0.715}[style]
    if not finite(ypos) or not 0 < ypos < 1:
        return dict(passed=False, reason="Invalid subtitle position")
    w, h = state["key"]["size"]
    log = state.get("captions", {})
    mismatch = []
    seen = 0
    j = -1
    for g in range(state["frames"]):
        t = g / 60
        while j + 1 < len(parts) and parts[j + 1][0] <= t:
            j += 1
        expected = None
        if j >= 0:
            start, end, txt = parts[j]
            if t <= end + 0.6 and (j + 1 < len(parts) or t <= end + 0.35):
                expected = txt.upper() if S.get("upper") else txt
        got = log.get(str(g))
        if expected is not None:
            seen += 1
        if (
            str(g) not in log
            or (expected is None and got is not None)
            or (
                expected is not None
                and (
                    not isinstance(got, dict)
                    or not all(finite(got.get(k)) for k in ("t", "x", "y"))
                    or got.get("style", "rubik") != style
                    or got.get("txt") != expected
                    or abs(got["x"] - w / 2) > 1e-6
                    or abs(got["y"] - h * ypos) > 1e-6
                    or abs(got["t"] - t) > 1e-8
                )
            )
        ):
            mismatch.append(g)
    return dict(
        passed=bool(seen and not mismatch and len(log) == state["frames"]),
        style=style,
        frames=state["frames"],
        painted=seen,
        mismatch=mismatch,
    )


def visual(key):
    return identity(
        {
            k: key[k]
            for k in (
                "engine",
                "source",
                "bake",
                "fps",
                "length",
                "seed",
                "output_fps",
                "size",
            )
        }
    )


def provenance(reference, folder, state):
    path = reference / "baseline.json"
    if not path.is_file() or reference.samefile(folder):
        return False
    info = read(path)
    if (
        info.get("visual") != visual(state["key"])
        or info.get("frames") != state["frames"]
        or info.get("start") != 0
    ):
        return False
    if info.get("video") != digest(reference / "video.mp4") or (
        reference / "video.mp4"
    ).samefile(folder / "video.mp4"):
        return False
    if (
        digest(reference / "log") != info["log"]
        or "SwiftShader" not in (reference / "log").read_text()
    ):
        return False
    return all(
        info["png"][str(i)] == digest(frame(reference, i))
        and not frame(reference, i).samefile(frame(folder, i))
        for i in range(state["frames"])
    )
