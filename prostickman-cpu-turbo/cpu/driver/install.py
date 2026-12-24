"""Create a private Playwright CPU browser directory. Never modify the original."""

import argparse
import hashlib
import shutil
import platform
import tempfile
from pathlib import Path


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


TRIAL_SHA = "66321b99621288b068dd7f90fa8fe176f467a8ef20a99f3e01439e58255bd7d3"


def install(src, dst, preview13=False):
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise ValueError("Use stock Playwright on this system")
    name = "chromium_headless_shell-1148"
    d = src / name / "chrome-linux"
    if dst.exists() or dst.is_relative_to(src):
        raise ValueError("Destination must be new and separate")
    if (
        sha(d / "headless_shell")
        != "ca54e4dd0b4c7f8dd9b923df8f4fe6d21f703179592f4135d7821eef24558e2c"
        or sha(d / "libvk_swiftshader.so")
        != "cd4d501f343479f72be142ad96a02181144504e2d67c2a67c1e8de6e6cbdc4e8"
    ):
        raise ValueError("Expected original Playwright headless shell 1148 x64")
    dst.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dst.parent) as tmp:
        staging = Path(tmp) / "verified"
        shutil.copytree(src / name, staging / name)
        for file, expected in {
            "libLLVM-10.so": "13e3e163ba18fac75dbf3e03f6773816e48e5b800d01afe0bd1b146d19fdbcd0",
            "libvk_swiftshader.so": TRIAL_SHA
            if preview13
            else "40a1cad85f137d36d2a70603796d178a9a6653bdc864840ff62c6140c6b56a1d",
        }.items():
            dest = staging / name / "chrome-linux" / file
            folder = Path(__file__).resolve().parent
            if preview13 and file == "libvk_swiftshader.so":
                folder = folder / "preview13"
            shutil.copyfile(folder / file, dest)
            if sha(dest) != expected:
                raise ValueError("Driver integrity error")
        staging.rename(dst)
    print(dst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument(
        "--preview13", action="store_true", help="Isolated V1.3 CPU preview driver"
    )
    args = parser.parse_args()
    install(args.original.resolve(), args.destination.resolve(), args.preview13)
