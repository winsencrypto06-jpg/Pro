"""Compare sequential file reads and bounded lossless PNG piping on the same sample."""

from pathlib import Path
import subprocess as sp
import sys
import tempfile
import time
import hashlib
import json


def run(source):
    result = []
    paths = sorted(source.glob("f_*.png"))
    if not paths:
        raise ValueError("No sample")
    with tempfile.TemporaryDirectory() as tmp:
        for mode, threads in (("files", 0), ("pipe", 0), ("files", 2)):
            dest = Path(tmp) / f"{mode}-{threads}.mp4"
            start = time.monotonic()
            inp = (
                ["-i", str(source / "f_%05d.png")]
                if mode == "files"
                else ["-f", "image2pipe", "-c:v", "png", "-i", "pipe:0"]
            )
            command = [
                "ffmpeg",
                "-nostdin",
                "-loglevel",
                "error",
                "-framerate",
                "60",
                *inp,
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-crf",
                "20",
                "-r",
                "60",
                "-threads",
                str(threads),
                str(dest),
            ]
            with sp.Popen(command, stdin=sp.PIPE) as p:
                if mode == "pipe":
                    for path in paths:
                        p.stdin.write(path.read_bytes())
                p.stdin.close()
                if p.wait() != 0:
                    raise RuntimeError(mode)
            elapsed = time.monotonic() - start
            hashes = sp.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-i",
                    str(dest),
                    "-f",
                    "framehash",
                    "-hash",
                    "sha256",
                    "-",
                ]
            )
            frames = [line for line in hashes.splitlines() if not line.startswith(b"#")]
            if len(paths) != len(frames):
                raise ValueError("Frame count")
            result.append(
                dict(
                    mode=mode,
                    threads=threads,
                    seconds=elapsed,
                    count=len(paths),
                    video=hashlib.sha256(dest.read_bytes()).hexdigest(),
                    decoded=hashlib.sha256(b"".join(frames)).hexdigest(),
                )
            )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run(Path(sys.argv[1]))
