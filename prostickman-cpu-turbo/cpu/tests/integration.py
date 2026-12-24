"""Run from an isolated Linux lab with original/, dev/, demo/, runs/.
Requires the six 540p and four 1080p reference PNGs described in the guide.
Production is never invoked with an approval.
"""

import json
import os
import signal
import subprocess
import sys
from pathlib import Path

from measure import timed

here = Path(__file__).resolve().parents[1]
cmd = [sys.executable, str(here / "turbo.py")]
work = Path("integration")


def args(action, n=6, width=540, extra=(), source="demo"):
    return cmd + [
        action,
        "--root",
        "dev",
        "--film",
        source + "/film.json",
        "--work",
        str(work),
        "--width",
        str(width),
        "--frames",
        str(n),
        *extra,
    ]


def run(name, command, ok=(0,)):
    folder = Path("runs", name)
    folder.mkdir()
    with (folder / "log").open("w") as out:
        r = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT)
    if r.returncode not in ok:
        raise RuntimeError(
            f"{name} exit {r.returncode}: " + (folder / "log").read_text()[-500:]
        )
    print(name, r.returncode, flush=True)
    return (folder / "log").read_text()


def find(text):
    return Path(
        next(line[5:] for line in text.splitlines() if line.startswith("Run: "))
    )


def compare(name, ref, target, n=6, width=540):
    return run(
        name,
        cmd
        + [
            "compare",
            str(ref),
            str(target),
            "runs/" + name + "-pixels",
            "--width",
            str(width),
            "--frames",
            str(n),
        ],
    )


def recover():
    # Interrupt a live process after frame #1 has reached the durable manifest.
    p = subprocess.Popen(
        args("profile"),
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
        stderr=subprocess.STDOUT,
    )
    with (Path("runs") / "interrupt.log").open("w") as out:
        for line in p.stdout:
            out.write(line)
            if line.startswith("Run: "):
                dest = find(line)
            if line.startswith("2/6 "):
                p.send_signal(signal.SIGINT)
                break
        out.write(p.communicate(timeout=60)[0])
    path = dest / "manifest.json"
    old = json.loads(path.read_text())
    if p.returncode == 0 or len(old["done"]) != 2:
        raise RuntimeError("Interruption not confirmed")
    print("Interrupted:", p.returncode, old["done"], flush=True)
    stamp = (dest / "f_00000.png").stat().st_mtime_ns
    run("recovered", args("resume"))
    compare("recovered-check", "runs/base540", dest)
    (dest / "f_00003.png").write_bytes(b"corrupt test frame")
    run("repaired", args("resume"))
    if (dest / "f_00000.png").stat().st_mtime_ns != stamp:
        raise RuntimeError("Rewrote valid frame")
    compare("repair-check", "runs/base540", dest)
    run("reuse", args("resume"))
    print("Validated interrupted, repaired and warm runs", flush=True)


def measure(name, command):
    folder = Path("runs", name)
    folder.mkdir()
    (folder / "tmp").mkdir()
    timed(command, folder, os.environ.copy())
    return find((folder / "log").read_text())


def tests():
    run("denied", args("render", width=1080), ok=(1,))
    if "Production locked" not in Path("runs/denied/log").read_text():
        raise RuntimeError("Wrong gate")
    recover()
    a = measure("turbo1080", args("profile", 4, 1080))
    compare("compare1080", "runs/base1080", a, 4, 1080)
    lazy = measure("lazy", args("profile", extra=["--lazy"]))
    compare("lazy-check", "runs/base540", lazy)
    run("tune", args("benchmark"))
    for path in work.glob("bench/*"):
        compare("bench-check-" + path.name, "runs/base540", path)
    print("Integration completed", flush=True)


def preview():
    target = measure("preview", args("render-preview", 480))
    compare("full-preview-check", "runs/golden", target, 480)
    run(
        "qa",
        args("quality-check", 480, extra=["--reference", "runs/golden"]),
        ok=(0, 1),
    )
    run("warm-preview", args("resume", 480))
    print("Preview complete:", target, flush=True)


if __name__ == "__main__":
    {"tests": tests, "preview": preview}[sys.argv[1]]()
