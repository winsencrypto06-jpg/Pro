import json
import hashlib
import tarfile
import subprocess
from pathlib import Path

for f, x in json.load(open("packages.json")).items():
    if "hf817b99_2" not in f:
        continue
    if not Path(f).exists():
        subprocess.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "2",
                "https://conda.anaconda.org/conda-forge/linux-64/" + f,
                "-o",
                f,
            ],
            check=True,
        )
    if hashlib.sha256(Path(f).read_bytes()).hexdigest() != x["sha256"]:
        raise ValueError(f)
    with tarfile.open(f) as t:
        for member in t:
            if (
                member.name.startswith(("lib/libLLVM-10.so", "include/llvm"))
                and member.isfile()
            ):
                t.extract(member, "toolchain", filter="data")
    print("verified", f, flush=True)
