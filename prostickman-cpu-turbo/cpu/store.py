"""Immutable blob copies and verified preview transfer. Only numbered PNGs and MP4."""

import os
from pathlib import Path
import json
import tempfile
import shutil
import zipfile
from integrity import (
    atomic,
    carry_timeline,
    digest,
    fatal,
    frame,
    identity,
    read,
    valid_frames,
    validate,
)


def clone(src, dest):
    # Copy on write where supported. No mutable hard links between projects.
    with src.open("rb") as source, dest.open("xb") as target:
        if os.name == "posix":
            import fcntl

            try:
                fcntl.ioctl(target.fileno(), 0x40049409, source.fileno())
                return
            except OSError:
                pass
        shutil.copyfileobj(source, target, 1024 * 1024)


def stage(root, src, dest, sha):
    blob = root / "blobs" / sha[:2] / sha
    blob.parent.mkdir(parents=True, exist_ok=True)
    if blob.exists():
        if blob.is_symlink() or digest(blob) != sha:
            fatal("Asset store damaged")
        hit = True
    else:
        with tempfile.TemporaryDirectory(dir=blob.parent) as tmp:
            part = Path(tmp) / "data"
            clone(src, part)
            if digest(part) != sha:
                fatal("Input changed during snapshot")
            part.rename(blob)
        hit = False
    clone(blob, dest)
    return hit


def pack(folder, path, key, n):
    manifest = read(folder / "manifest.json")
    if manifest["key"] != key or manifest["frames"] != n:
        fatal("Incompatible checkpoint")
    if path.exists() or path.resolve().is_relative_to(folder):
        fatal("Choose a new archive outside run")
    done = valid_frames(folder, manifest)
    meta = dict(
        key=key,
        frames=n,
        done=done,
        timeline=carry_timeline(manifest, done),
        captions={i: manifest.get("captions", {}).get(i) for i in done},
    )
    video = folder / "video.mp4"
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        part = Path(tmp) / "transfer.zip"
        with zipfile.ZipFile(part, "x", allowZip64=True) as z:
            for i in done:
                png = frame(folder, int(i))
                z.write(png, png.name)
            if (
                len(done) == n
                and manifest.get("video")
                and video.is_file()
                and digest(video) == manifest["video"]
            ):
                meta["video"] = manifest["video"]
                z.write(video, video.name)
            z.writestr("manifest.json", json.dumps(meta, sort_keys=True))
        part.rename(path)
    return dict(valid_frames=len(done), sha256=digest(path), key=identity(key))


def unpack(folder, path, key, n, checksum):
    import engine

    if not checksum or digest(path) != checksum:
        fatal("Transfer digest missing or different")
    if folder.exists():
        fatal("Restore into a clean work directory")
    folder.parent.mkdir(exist_ok=True, parents=True)
    with (
        zipfile.ZipFile(path) as z,
        tempfile.TemporaryDirectory(dir=folder.parent) as tmp,
    ):
        if z.getinfo("manifest.json").file_size > 32 * 1024**2:
            fatal("Oversized manifest")
        m = json.loads(z.read("manifest.json"))
        if (
            m["key"] != key
            or m["frames"] != n
            or set(m) - {"key", "frames", "done", "video", "captions", "timeline"}
        ):
            fatal("Different inputs, runtime or metadata")
        if any(i not in {str(j) for j in range(n)} for i in m["done"]):
            fatal("Invalid ID")
        files = {frame(folder, int(i)).name: sha for i, sha in m["done"].items()}
        if m.get("video"):
            if len(files) != n:
                fatal("Incomplete video checkpoint")
            files["video.mp4"] = m["video"]
        if len(z.infolist()) != len(files) + 1 or set(z.namelist()) != set(files) | {
            "manifest.json"
        }:
            fatal("Bad entry list")
        d = Path(tmp) / "verified"
        d.mkdir()
        engine.budget(d, key["size"])
        for name, sha in files.items():
            size = z.getinfo(name).file_size
            limit = 16 * 1024**2 * (n if name == "video.mp4" else 1)
            if size > limit or size + 1024**3 > shutil.disk_usage(d).free:
                fatal("Transfer too large")
            f = d / name
            with z.open(name) as src, f.open("xb") as out:
                shutil.copyfileobj(src, out)
            if name.endswith(".png"):
                if validate(f, key["size"]) != sha:
                    fatal("Bad frame digest")
            else:
                if digest(f) != sha:
                    fatal("Bad video digest")
                engine.probe_video(f, n, key["size"])
        atomic(d / "manifest.json", m)
        d.rename(folder)
    return dict(restored=len(m["done"]), key=identity(key))
