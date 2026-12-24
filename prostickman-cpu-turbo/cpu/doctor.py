"""Probes for an isolated CPU-only preflight. No engine, scene or VO."""

import hashlib
import importlib.metadata
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path


def run(*args, timeout=90):
    proc = subprocess.run(
        args,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )
    if proc.returncode:
        raise RuntimeError(
            f"{args[0]} exited {proc.returncode}: "
            + proc.stderr.decode(errors="replace")[-1600:]
        )
    return proc.stdout.decode().strip()


def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None


def cpu_limit(raw):
    if raw:
        quota, period = raw.split()
        if quota != "max" and int(quota) > 0 and int(period) > 0:
            return int(quota) / int(period)
    return None


def resources():
    import psutil

    group = Path("/sys/fs/cgroup")
    cpu = read(group / "cpu.max")
    memory = read(group / "memory.max")
    v1 = group / "cpu"
    if not cpu:
        q, p = read(v1 / "cpu.cfs_quota_us"), read(v1 / "cpu.cfs_period_us")
        if q and p:
            cpu = f"{q} {p}"
    if not memory:
        memory = read(group / "memory/memory.limit_in_bytes")
    quota = cpu_limit(cpu)
    affinity = (
        len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else None
    )
    threads = os.cpu_count()
    limits = [x for x in (threads, affinity, quota) if x is not None]
    ram = psutil.virtual_memory()
    mem_cap = int(memory) if memory and memory.isnumeric() else None
    return dict(
        os=platform.freedesktop_os_release()["PRETTY_NAME"]
        if sys.platform == "linux" and Path("/etc/os-release").exists()
        else platform.platform(),
        arch=platform.machine(),
        logical_cpus=threads,
        physical_cores_visible=psutil.cpu_count(logical=False),
        affinity=affinity,
        cpu_max=cpu,
        cpu_quota=quota,
        effective_cpu_upper_bound=min(limits, default=None),
        ram_bytes=ram.total,
        memory_max=memory,
        usable_ram_upper_bound_bytes=min(ram.total, mem_cap or ram.total),
        available_host_ram_bytes=ram.available,
        cgroup_memory_current_bytes=read(group / "memory.current"),
        disk_free_bytes=shutil.disk_usage(Path.cwd()).free,
        gpu_device_nodes=(
            [
                str(p)
                for pat in ("dri/renderD*", "nvidia[0-9]*")
                for p in Path("/dev").glob(pat)
            ]
            if sys.platform == "linux"
            else None
        ),
    )


def check_video(directory, details):
    width, height = details["size"]
    video = directory / f"{width}.mp4"
    run(
        "ffmpeg",
        "-v",
        "error",
        "-nostdin",
        "-framerate",
        "60",
        "-start_number",
        "0",
        "-i",
        str(directory / f"{width}-%d.png"),
        "-frames:v",
        "3",
        "-c:v",
        "libx264rgb",
        "-crf",
        "0",
        "-threads",
        "2",
        "-fps_mode",
        "passthrough",
        "-video_track_timescale",
        "60000",
        str(video),
    )
    meta = json.loads(
        run(
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "stream=width,height,avg_frame_rate,time_base,duration_ts:frame=pts",
            "-of",
            "json",
            str(video),
        )
    )
    (stream,) = meta["streams"]
    base = Fraction(stream["time_base"])
    pts = [f["pts"] for f in meta["frames"]]
    if (
        [stream["width"], stream["height"]] != [width, height]
        or Fraction(stream["avg_frame_rate"]) != 60
        or base * stream["duration_ts"] != Fraction(3, 60)
        or [base * t for t in pts] != [Fraction(i, 60) for i in range(3)]
    ):
        raise RuntimeError(f"Incorrect timing/size: {meta}")
    hashes = run(
        "ffmpeg",
        "-v",
        "error",
        "-nostdin",
        "-i",
        str(video),
        "-pix_fmt",
        "rgb24",
        "-fps_mode",
        "passthrough",
        "-f",
        "framehash",
        "-hash",
        "sha256",
        "-",
    )
    actual = [
        s.split(",")[-1].strip() for s in hashes.splitlines() if not s.startswith("#")
    ]
    expected = [
        hashlib.sha256(bytes(color[:3]) * (width * height)).hexdigest()
        for color in details["readback"]
    ]
    if actual != expected:
        raise RuntimeError("RGB round trip failed")
    return dict(
        size=details["size"],
        frame_hashes_rgb24=actual,
        pts=pts,
        stream=stream,
        codec_test_only="libx264rgb CRF 0",
        exact=True,
    )


def doctor(browser=None):
    result = {
        "scope": "Environment probes only. No engine baseline or production settings.",
        "python": platform.python_version(),
        "errors": {},
    }

    def check(key, func):
        try:
            result[key] = func()
        except Exception as error:
            result["errors"][key] = str(error)

    check("system", resources)
    for module in ("psutil", "playwright"):
        try:
            result["python_" + module] = importlib.metadata.version(module)
        except importlib.metadata.PackageNotFoundError:
            result["python_" + module] = None
    for name, option in (
        ("node", "--version"),
        ("blender", "--version"),
        ("ffmpeg", "-version"),
        ("ffprobe", "-version"),
    ):
        check(name, lambda: run(name, option).splitlines()[0])
    path = browser or shutil.which("chromium") or shutil.which("chromium-browser") or ""
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as folder:
        probe = Path(__file__).with_name("probe.cjs")
        check("webgl", lambda: json.loads(run("node", str(probe), folder, path)))
        for details in result.get("webgl", {}).get("probes", []):
            check(
                "video_" + str(details["size"][0]),
                lambda: check_video(Path(folder), details),
            )
    return result
