"""Cache only complete Blender CPU bakes. Never write to a kit or episode."""

import argparse
import math
import os
import platform
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from PIL import Image
from integrity import atomic, check_engine, digest, fatal, identity, lock, read, tree


def validate_materials(out, keys, px, tile):
    manifest = read(out / "baked.json")
    if set(keys) != set(manifest):
        fatal("Blender skipped one or more requested materials")
    for key, item in manifest.items():
        if item["tile_m"] != tile:
            fatal("Tile mismatch")
        for layer in ["col", "nrm"]:
            name = key + "_" + layer + ".png"
            if item[layer] != name:
                fatal("Invalid map path")
            with Image.open(out / name) as im:
                if im.format != "PNG" or im.size != (px, px):
                    fatal("Map resolution mismatch")
                im.load()
    return tree(out)


def materials(root, work, want, px, tile, threads, blender):
    t = time.monotonic()
    root = root.resolve()
    work = work.resolve()
    if (
        work.is_relative_to(root)
        or threads < 1
        or px < 1024
        or not math.isfinite(tile)
        or tile <= 0
    ):
        fatal("Use separate work, positive tile, 1024+ and positive thread count")
    keys = read(want)
    if (
        not isinstance(keys, list)
        or not keys
        or not all(
            isinstance(k, str) and re.fullmatch("[a-z0-9_]+_[0-9a-f]{6}", k)
            for k in keys
        )
        or len(set(keys)) != len(keys)
    ):
        fatal("Expected unique tag_rrggbb entries")
    exe = Path(shutil.which(blender) or fatal("Blender missing")).resolve()
    with lock(work):
        provenance = dict(
            engine=check_engine(root),
            blender=digest(exe),
            version=subprocess.check_output([exe, "--version"], text=True),
            os=platform.platform(),
            machine=platform.processor(),
            keys=sorted(keys),
            px=px,
            tile=tile,
            threads=threads,
        )
        dest = work / "materials" / identity(provenance)
        if dest.exists():
            meta = read(dest / "manifest.json")
            if (
                meta["key"] != provenance
                or validate_materials(dest / "maps", keys, px, tile) != meta["files"]
            ):
                fatal("Material cache damaged")
            hit = True
        else:
            hit = False
            dest.parent.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
                d = Path(tmp) / "entry"
                d.mkdir()
                atomic(d / "keys.json", sorted(keys))
                with (d / "bake.log").open("w") as log:
                    code = subprocess.run(
                        [
                            exe,
                            "-b",
                            "--factory-startup",
                            "-t",
                            str(threads),
                            "--python-exit-code",
                            "1",
                            "--python",
                            root / "tools/bake_materials.py",
                            "--",
                            "--ep",
                            d,
                            "--place",
                            "local",
                            "--px",
                            str(px),
                            "--tile",
                            str(tile),
                            "--want",
                            d / "keys.json",
                            "--out",
                            d / "maps",
                        ],
                        env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
                        cwd=d,
                        stdout=log,
                        stderr=subprocess.STDOUT,
                    ).returncode
                if code:
                    fatal((d / "bake.log").read_text()[-1600:])
                files = validate_materials(d / "maps", keys, px, tile)
                atomic(d / "manifest.json", dict(key=provenance, files=files))
                d.rename(dest)
        return dict(
            seconds=time.monotonic() - t,
            hit=hit,
            folder=str(dest / "maps"),
            files=read(dest / "manifest.json")["files"],
        )


def arguments(p):
    for key in ("root", "work", "want"):
        p.add_argument("--" + key, type=Path, required=True)
    p.add_argument("--px", type=int, default=2048)
    p.add_argument("--threads", type=int, default=1)
    p.add_argument("--tile", type=float, default=2)
    p.add_argument("--blender", default="blender")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    arguments(parser)
    print(materials(**vars(parser.parse_args())))
