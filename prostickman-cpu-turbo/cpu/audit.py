"""Index every upstream file without copying source or assets into reports."""

import csv
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

from PIL import Image

root = Path(sys.argv[1])
manifest = json.loads(Path("reports/inventory.json").read_text())["manifest"]
patterns = {
    "state": r"Math\.random|Date\.now|performance\.now|random\.|\+=.*dt",
    "io": r"readFile|writeFile|rmSync|copyFile|open\(",
    "paths": r"[A-Z]:\\|/mnt/|/opt/|/home/",
    "gpu": r"CUDA|OPTIX|GPU|d3d11|WebGL",
    "draw": r"traverse\(|getObjectByName|updateMatrixWorld|Texture\(|render\(",
    "process": r"chromium.launch|ffmpeg|spawnSync|subprocess\.",
}
with Path("reports/index.csv").open("w", newline="") as out:
    w = csv.writer(out)
    w.writerow(["path", "lines or metadata", *patterns])
    for info in manifest:
        path = root / info["path"]
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != info["sha256"]:
            raise ValueError(path)
        meta = ""
        lines = []
        if path.suffix in (".png", ".jpg"):
            with Image.open(path) as im:
                meta = str(im.size) + " " + im.mode
                im.verify()
        elif path.suffix == ".glb":
            magic, v, n, j, _ = struct.unpack_from("<4sIIII", data)
            if magic != b"glTF" or n != len(data):
                raise ValueError(path)
            hdr = json.loads(data[20 : 20 + j])
            meta = "glTF%d " % v + str(
                {k: len(hdr.get(k, [])) for k in ("meshes", "materials", "textures")}
            )
        elif path.suffix in (".hdr", ".ttf"):
            meta = data[:10].hex()
        else:
            lines = data.decode("utf8", errors="replace").splitlines()
            meta = len(lines)
        w.writerow(
            [
                info["path"],
                meta,
                *[
                    " ".join(
                        str(i) for i, line in enumerate(lines, 1) if re.search(p, line)
                    )
                    for p in patterns.values()
                ],
            ]
        )
print(len(manifest), "hashes OK")
