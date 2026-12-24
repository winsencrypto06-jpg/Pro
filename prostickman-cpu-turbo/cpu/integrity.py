"""Content-addressed inputs, provenance and single-writer checkpoint storage."""

import contextlib
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
INVENTORY = HERE / "reports/original.json"
DEMO = "templates/film_example/"


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def identity(data):
    return hashlib.sha256(
        json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def atomic(path, data):
    """Publish one synced record. No writer ever truncates a live JSON file."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(json.dumps(data, ensure_ascii=False, sort_keys=True).encode())
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            f.close()
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.replace(tmp, path)
        if os.name == "posix":
            fd = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
    finally:
        tmp.unlink(missing_ok=True)


@contextlib.contextmanager
def lock(folder):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / ".writer").open("a+b") as f:
        f.seek(0)
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def tree(folder, skip=()):
    result = {}
    if not folder.is_dir():
        raise FileNotFoundError(folder)
    for base, dirs, files in os.walk(folder, onerror=lambda exc: fatal(str(exc))):
        base = Path(base)
        if base == folder:
            dirs[:] = [name for name in dirs if name not in skip]
        for name in dirs + files:
            if (base / name).is_symlink():
                raise ValueError(f"Symlink outside fingerprint policy: {name}")
        for name in files:
            path = base / name
            result[path.relative_to(folder).as_posix()] = digest(path)
    return result


def fatal(message):
    raise ValueError(message)


def upstream():
    return {
        i["path"].split("/", 1)[1]: i["sha256"]
        for i in read(INVENTORY)["manifest"]
        if i["path"].startswith("dibikingerak-pro/")
    }


def check_engine(root):
    expected = upstream()
    # Keep the stock identity for baseline comparisons. The unified guide
    # has its own digest, and all original files must still match exactly.
    redirects = read(HERE / "kit-paths.json") if root.resolve() == HERE.parent else {}
    for path, sha in expected.items():
        if digest(root / redirects.get(path, path)) != sha:
            fatal(f"Original file missing or changed: {path}")
    for folder in (
        "templates/threejs_film",
        "templates/vector2d_characters/code",
        "templates/motion_styles",
    ):
        for file in tree(root / folder, ("node_modules",)):
            if folder + "/" + file not in expected:
                fatal(f"Unexpected engine input: {folder}/{file}")
    return identity(expected)


def cpu_id():
    cpu = Path("/proc/cpuinfo")
    if cpu.is_file():
        details = sorted(
            {
                line.strip()
                for line in cpu.read_text().splitlines()
                if line.split(":", 1)[0].strip()
                in (
                    "vendor_id",
                    "model name",
                    "cpu family",
                    "model",
                    "stepping",
                    "flags",
                    "Features",
                    "CPU part",
                    "microcode",
                )
            }
        )
    else:
        details = [platform.processor(), os.getenv("PROCESSOR_IDENTIFIER")]
    return identity([platform.machine(), details])


def runtime(kit):
    pw = kit / "node_modules/playwright"
    if read(pw / "package.json")["version"] != "1.49.1":
        fatal("Install locked Playwright using npm ci")
    js = """const pw=require('playwright');

    const path=require('path');
    const reg=require(path.resolve('node_modules/playwright-core/lib/server/registry/index.js'));
    console.log(reg.registry.findExecutable('chromium-headless-shell').executablePath());"""
    exe = Path(subprocess.check_output(["node", "-e", js], cwd=kit, text=True).strip())
    fonts = None
    if shutil.which("fc-list"):
        paths = set(
            subprocess.check_output(
                ["fc-list", "-f", "%{file}\\n"], text=True, stderr=subprocess.PIPE
            ).splitlines()
        )
        fonts = identity(sorted(digest(Path(p)) for p in paths if Path(p).is_file()))
    elif os.name == "nt":
        fonts = identity(tree(Path(os.environ["WINDIR"]) / "Fonts"))
    else:
        fatal("Unable to fingerprint fonts. Install fontconfig")
    return dict(
        node=subprocess.check_output(["node", "-v"], text=True).strip(),
        python=platform.python_version(),
        os=platform.platform(),
        cpu=cpu_id(),
        shell=identity(tree(exe.parent)),
        fonts=fonts,
        playwright=identity(
            {
                name: tree(kit / "node_modules" / name)
                for name in ("playwright", "playwright-core")
            }
        ),
        adapter=identity(
            {
                name: digest(HERE / name)
                for name in (
                    "../prostickman.py",
                    "../SKILL.md",
                    "kit-paths.json",
                    "worker.cjs",
                    "integrity.py",
                    "engine.py",
                    "turbo.py",
                    "store.py",
                    "regression.py",
                    "gates.py",
                    "voice.py",
                    "qcproof.py",
                    "motion60.py",
                    "reports/v13/eight/qa/rick/report.json",
                    "reports/v13/eight/qa/native/film_check.json",
                    "reports/v13/camera/plan/plan_report.json",
                )
            }
        ),
        ffmpeg=digest(Path(shutil.which("ffmpeg") or fatal("ffmpeg missing"))),
    )


def frame(folder, index):
    return folder / f"f_{index:05d}.png"


def validate(path, size):
    with Image.open(path) as image:
        if (
            image.format != "PNG"
            or list(image.size) != size
            or image.mode not in ("RGB", "RGBA")
        ):
            fatal(f"Bad frame {path.name}")
        image.verify()
    with Image.open(path) as image:
        image.load()
        if image.mode == "RGBA" and image.getextrema()[3] != (255, 255):
            fatal(f"Unexpected transparency {path.name}")
    return digest(path)


def valid_frames(folder, state):
    good = {}
    for i, sha in state["done"].items():
        if not i.isdecimal() or str(int(i)) != i or not 0 <= int(i) < state["frames"]:
            fatal("Bad frame ID")
        path = frame(folder, int(i))
        if path.is_file() and not path.is_symlink() and digest(path) == sha:
            good[i] = sha
    return good


def prepare(root, film, work, options):
    if (
        film.name != "film.json"
        or work.is_relative_to(film.parent)
        or work.is_relative_to(root)
    ):
        fatal("Use film.json and keep the checkpoint outside the project and kit")
    configuration = read(film)
    if configuration.get("puppet_pkg") or os.getenv("PUPPET_PKG"):
        fatal("Only the verified built-in character library is supported")
    if configuration.get("size", [1080, 1920]) != [1080, 1920]:
        fatal("Expected a 1080x1920 master")
    source = tree(film.parent, ("out", ".git"))
    kit = root / "templates/threejs_film"
    if Path(configuration.get("words", "voice/words.json")).as_posix() not in source:
        fatal("A project-local words.json is required")
    key = dict(engine=check_engine(root), source=source, runtime=runtime(kit))
    snapshot = work / "inputs" / identity(key)
    ep = snapshot / "episode"
    record = snapshot / "snapshot.json"
    if record.exists():
        if read(record)["key"] != key or tree(ep) != read(record)["files"]:
            fatal("Snapshot damaged. Preserve it and rebuild in a new workspace")
    else:
        snapshot.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=snapshot) as tmp:
            staging = Path(tmp) / "episode"
            from store import stage

            hits = 0
            for rel in source:
                dest = staging / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                hits += stage(work, film.parent / rel, dest, source[rel])
            if tree(staging) != source:
                fatal("Project changed while copying")
            with (snapshot / "plan.log").open("w") as log:
                subprocess.run(
                    [
                        sys.executable,
                        str(root / "tools/film_plan.py"),
                        "check",
                        str(staging / "film.json"),
                    ],
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    check=True,
                )
            if ep.exists():
                # Unpublished snapshot after interruption. Preserve it for diagnosis.
                ep.rename(Path(tempfile.mkdtemp(dir=snapshot)) / "abandoned")
            staging.rename(ep)
            atomic(record, dict(key=key, files=tree(ep), reused_assets=hits))
    plan = ep / "out/plan"
    cam = read(plan / "camera_baked.json")
    if cam["fps"] not in (30, 60) or cam["fps"] != configuration.get("fps", 30):
        fatal("Unsupported timing")
    key.update(options, bake=tree(plan), fps=cam["fps"], length=len(cam["frames"]))
    demo = {k[len(DEMO) :]: v for k, v in upstream().items() if k.startswith(DEMO)}
    return key, ep, source == demo


def carry_timeline(state, indices):
    observed = state.get("timeline", {})
    return {i: observed[i] for i in indices if i in observed}


def timeline_valid(state):
    records = state.get("timeline", {})
    fps = state["key"]["fps"]
    return (
        fps in (30, 60)
        and state["key"].get("output_fps") == 60
        and isinstance(records, dict)
        and set(records)
        == set(state["done"])
        == {str(i) for i in range(state["frames"])}
        and all(
            type(t) in (float, int) and t == int(g) * fps / 60
            for g, t in records.items()
        )
    )
