"""Validate the artifacts produced by one isolated QC run."""

from collections import Counter
import csv
import re
import subprocess
from pathlib import Path

from gates import finite
from integrity import HERE, digest, read, identity

SCHEMA = HERE / "reports/v13"
PLAN = SCHEMA / "camera/plan/plan_report.json"
FILM = SCHEMA / "eight/qa/native/film_check.json"
STATUS = ("PASS", "WARN", "FAIL")


def signature(r):
    name = r["name"]
    if re.fullmatch(r"rest share: plan [0-9]+ % vs picture [0-9]+ %", name):
        name = "rest share"
    return (r["group"], name)


def complete(doc, template, count):
    spec = read(template)
    keys = {signature(x) for x in spec["gates"]}
    rows = doc["gates"]
    if (
        not isinstance(rows, list)
        or not keys
        or len(rows) != len(keys)
        or {signature(r) for r in rows} != keys
    ):
        return False
    for r in rows:
        if r["status"] not in STATUS or not r["target"] or "fix" not in r:
            return False
        if not finite(r["value"]) and not (
            r["name"].startswith("shot mix ")
            and re.fullmatch(r"\d+(?:/\d+){4}", str(r["value"]))
        ):
            return False
    if template == PLAN:
        return len(doc["speed"]) == count and all(finite(v) for v in doc["speed"])
    nums = doc["numbers"]
    for k, x in spec["numbers"].items():
        if isinstance(x, list):
            if not isinstance(nums[k], list) or not all(
                len(pair) == 2 and all(finite(v) for v in pair) for pair in nums[k]
            ):
                return False
        elif not finite(nums[k]):
            return False
    return nums["dur"] == count


def framing(project, length, end):
    v = read(project / "out/plan/visibility.json")["frames"]
    doc = read(project / "out/frame_checks.json")
    rows, s = doc["rows"], doc["summary"]
    if not (
        len(v) == length
        and all(isinstance(r, dict) and r and r.keys() == v[0].keys() for r in v)
        and Path(s["film"]).resolve() == (project / "film.json").resolve()
        and s["frames_in_film"] == length
        and 0 < s["frames_checked"] <= end + 1 <= length
        and not s["page_errors"]
        and s["cast"]
        and set(s["cast"]) <= v[0].keys()
        and rows
    ):
        return False
    counts = Counter(r["status"] for r in rows)
    if any(counts[k] != s[k.lower()] for k in STATUS) or counts.keys() - set(STATUS):
        return False
    if len({(r["who"], r["rest"], r["check"]) for r in rows}) != len(rows):
        return False
    return all(
        r["who"] in s["cast"]
        and r["check"]
        in {"body_in_mesh", "head_cut", "body_side", "face_covered", "feet"}
        and finite(r["value"])
        and 0 <= r["frame"] <= end
        and 0 <= r["bad_frames"] <= r["frames"]
        and 0 < r["frames"] <= s["frames_checked"]
        for r in rows
    )


def rick_data(path, video, n, size, audio):
    info = read(path / "summary.json")
    grid = info["n_grid_frames"]
    if not (
        info["video"] == video.name
        and [info["width"], info["height"]] == size
        and info["source_fps"] == 60
        and abs(info["dur_s"] - n / 60) < 0.001
        and info["audio"] is audio
        and grid == round(n * 24 / 60)
    ):
        return False

    def table(name):
        with (path / (name + ".csv")).open(encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))

    pairs, frames, shots = map(table, ("pairs", "frames", "shots"))
    if not (
        len(pairs) == n - 1
        and len(frames) == grid
        and len(shots) == info["n_shots"] > 0
    ):
        return False
    for i, r in enumerate(pairs):
        if not (
            abs(float(r["pts_from"]) - i / 60) < 0.00006
            and abs(float(r["source_pts"]) - (i + 1) / 60) < 0.00006
        ):
            return False
    for i, r in enumerate(frames):
        j = int(r["source_frame"])
        if not (
            int(r["F24"]) == i
            and 0 <= j < n
            and abs(j - i * 2.5) <= 0.5
            and abs(float(r["source_pts"]) - j / 60) < 0.00006
        ):
            return False
    cursor = 0
    for r in shots:
        if not cursor == int(r["start_f24"]) < int(r["end_f24"]):
            return False
        cursor = int(r["end_f24"])
    return cursor == grid


def video_payload(path):
    # The range encoder in the stock kit has no sound. Compare H.264 payloads
    # independently of container offsets and the separately validated AAC track.
    value = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            path,
            "-map",
            "0:v:0",
            "-c",
            "copy",
            "-bsf:v",
            "h264_mp4toannexb",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ],
        text=True,
        timeout=90,
    ).strip()
    if not re.fullmatch("SHA256=[0-9a-fA-F]{64}", value):
        raise ValueError("Missing H.264 digest")
    return value


FILES = (
    "project/out/plan/plan_report.json",
    "project/out/plan/visibility.json",
    "project/out/frame_checks.json",
    "native/film_check.json",
    "native/motion_raw.npz",
    "timed/film_check.json",
    "timed/timing.json",
    "rick/report.json",
    "rick/summary.json",
    "rick/pairs.csv",
    "rick/shots.csv",
    "rick/frames.csv",
    "loop.log",
    "pixels/comparison.json",
)


def hashes(target):
    return {
        k: digest(target / k)
        for k in FILES
        if (target / k).is_file()
        and (target / k).resolve().is_relative_to(target.resolve())
        and not (target / k).is_symlink()
    }


def fingerprint(state):
    return identity(
        {
            k: state.get(k)
            for k in ("key", "frames", "video", "done", "captions", "timeline")
        }
    )


def bound(target, report):
    return (
        report.get("technical_passed") is True
        and report.get("editorial_passed") is True
        and set(report.get("artifacts", {})) == set(FILES)
        and report["artifacts"] == hashes(target)
    )


def inspect(target, video, state, audio):
    n = state["frames"]
    project = target / "project"
    native = read(target / "native/film_check.json")
    corrected = read(target / "timed/film_check.json")
    clock = read(target / "timed/timing.json")
    checks = dict(
        framing=framing(
            project, state["key"]["length"], (n - 1) * state["key"]["fps"] // 60
        ),
        plan=digest(project / "out/plan/plan_report.json")
        == state["key"]["bake"]["plan_report.json"],
        native=complete(native, FILM, round((n - 1) / 30, 1)),
        timed=complete(corrected, FILM, n / 60)
        and clock["video"] == state["video"] == digest(video)
        and clock["fit"] == digest(target / "native/motion_raw.npz")
        and clock["pts_verified"] == clock["frames"] == n
        and clock["intervals"] == n - 1
        and clock["duration"] == n / 60,
        rick=rick_data(
            target / "rick", video, n, state["key"]["size"], audio["stream_present"]
        ),
    )
    loop = (target / "loop.log").read_text()
    seam = re.search(
        r"^picture seam: last vs first frame mean difference ([0-9.]+) +PASS ",
        loop,
        re.M,
    )
    passed = (
        all(checks.values())
        and all(r["status"] == "PASS" for d in (native, corrected) for r in d["gates"])
        and all(
            r["status"] == "PASS"
            for r in read(project / "out/frame_checks.json")["rows"]
        )
        and seam is not None
        and float(seam.group(1)) <= 12
        and loop.strip().endswith("LOOP PASS")
        and audio.get("seam_passed") is True
    )
    return checks, passed
