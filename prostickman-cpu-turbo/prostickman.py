"""ProStickman CPU Turbo. Satu pintu untuk instalasi, preview, QC dan pemulihan."""

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CPU = ROOT / "cpu"
KIT = ROOT / "templates/threejs_film"
LOCAL = ROOT / ".runtime"
STOCK = LOCAL / "stock"
TURBO = LOCAL / "llvm-v13"
MODE = LOCAL / "mode.json"
BUILD = "chromium_headless_shell-1148"
PYTHON = LOCAL / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
DEPS = CPU / "requirements.txt"
TURBO_COMMANDS = (
    "selftest",
    "compare",
    "render-preview",
    "quality-check",
    "resume",
    "rerender",
    "pack",
    "unpack",
    "bake-materials",
    "benchmark",
    "profile",
    "render",
)
EXTRAS = {"baseline": "baseline.py", "repair": "repair.py", "prefix": "prefix.py"}
ACTIONS = ("verify", "setup", "doctor", "plan", *EXTRAS, *TURBO_COMMANDS)
GUIDE = """Mulai dengan setup, doctor dan selftest. Perintah verify tidak memerlukan paket eksternal.
Preview dan QC memakai mesin bawaan. Jalankan baseline untuk acuan gambar.
Simpan --work dan film baru di luar folder skill. Produksi memerlukan izin pengguna."""


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check_file(path, expected):
    if (
        path.is_symlink()
        or not path.resolve().is_relative_to(ROOT)
        or sha(path) != expected
    ):
        raise ValueError(f"Integritas berkas gagal: {path}")


def verify():
    entries = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(f"Path ganda atau tidak aman: {name}")
        entries[name] = digest
        check_file(ROOT / name, digest)
    if {s for s in entries if Path(s).name.casefold() == "skill.md"} != {"SKILL.md"}:
        raise ValueError("Harus ada satu SKILL.md")
    paths = json.loads((CPU / "kit-paths.json").read_text())
    manifest = json.loads((CPU / "reports/original.json").read_text(encoding="utf-8"))[
        "manifest"
    ]
    origin = {}
    for rec in manifest:
        label = rec["path"]
        if label == "BACA_DULU.md":
            name = "BACA_DULU-ASLI.md"
        elif label.startswith("dibikingerak-pro/"):
            clean = label.split("/", 1)[1]
            name = paths.get(clean, clean)
        else:
            raise ValueError("Entri kit tidak dikenal")
        if name in origin or entries.get(name) != rec["sha256"]:
            raise ValueError(f"Berkas sumber hilang atau berubah: {name}")
        origin[name] = rec["sha256"]
    if len(origin) != 1207:
        raise ValueError("Inventaris sumber tidak lengkap")
    print(
        f"OK · {len(entries)} berkas terverifikasi, 1 SKILL.md, 1.206 berkas kit dan BACA_DULU.md.",
        flush=True,
    )


def run(args, **kw):
    subprocess.run([str(a) for a in args], check=True, **kw)


def interpreter():
    return str(PYTHON) if PYTHON.is_file() else sys.executable


def packages_ok():
    try:
        for line in DEPS.read_text().splitlines():
            name, version = line.split("==")
            if importlib.metadata.version(name) != version:
                return False
    except importlib.metadata.PackageNotFoundError:
        return False
    return True


def llvm_supported():
    if sys.platform != "linux" or platform.machine() != "x86_64":
        return False
    cpuinfo = Path("/proc/cpuinfo")
    if not cpuinfo.exists():
        return False
    flags = [
        set(line.split())
        for line in cpuinfo.read_text().splitlines()
        if line.startswith("flags")
    ]
    return bool(flags) and all({"avx2", "f16c"} <= row for row in flags)


def check_llvm():
    if not llvm_supported():
        raise ValueError("Gunakan setup --stock pada perangkat ini.")
    lib = TURBO / BUILD / "chrome-linux"
    check_file(
        lib / "headless_shell",
        "ca54e4dd0b4c7f8dd9b923df8f4fe6d21f703179592f4135d7821eef24558e2c",
    )
    for target, source in (
        ("libvk_swiftshader.so", "preview13/libvk_swiftshader.so"),
        ("libLLVM-10.so", "libLLVM-10.so"),
    ):
        check_file(lib / target, sha(CPU / "driver" / source))


def browser_path(stock=False):
    mode = json.loads(MODE.read_text())["driver"]
    if mode not in ("llvm-v13", "stock"):
        raise ValueError("Konfigurasi browser tidak sah.")
    if stock or mode == "stock":
        return STOCK
    check_llvm()
    return TURBO


def env_for(browser):
    env = dict(
        os.environ,
        PLAYWRIGHT_BROWSERS_PATH=str(browser),
        NODE_PATH=str(KIT / "node_modules"),
        PYTHONDONTWRITEBYTECODE="1",
    )
    if PYTHON.is_file():
        env["PATH"] = str(PYTHON.parent) + os.pathsep + env["PATH"]
    return env


def shell(browser):
    js = """const reg=require(require('node:path').resolve('node_modules/playwright-core/lib/server/registry/index.js'));
    console.log(reg.registry.findExecutable('chromium-headless-shell').executablePath());"""
    result = subprocess.check_output(
        ["node", "-e", js], cwd=KIT, env=env_for(browser), text=True
    )
    path = Path(result.strip())
    if not path.is_file() or not path.resolve().is_relative_to(browser.resolve()):
        raise ValueError("Playwright 1.49.1 build 1148 tidak tersedia. Jalankan setup.")
    return path


def setup(args):
    parser = argparse.ArgumentParser(
        prog="prostickman.py setup", description="Siapkan dependensi dalam skill ini."
    )
    parser.add_argument(
        "--stock", action="store_true", help="Pakai SwiftShader standar."
    )
    parser.add_argument(
        "--browser-source",
        type=Path,
        help="Opsional, direktori cache Playwright 1148 standar milik pengguna.",
    )
    opts = parser.parse_args(args)
    verify()
    if LOCAL.is_symlink():
        raise ValueError("Direktori runtime harus lokal.")
    LOCAL.mkdir(exist_ok=True)
    npm = shutil.which("npm")
    if not npm or any(not shutil.which(s) for s in ("node", "ffmpeg", "ffprobe")):
        raise ValueError("Sediakan Node.js 24, npm, FFmpeg dan ffprobe di PATH.")
    if (
        subprocess.check_output(
            ["node", "-p", "process.versions.node.split('.')[0]"], text=True
        ).strip()
        != "24"
    ):
        raise ValueError("Gunakan Node.js 24 sesuai versi yang diuji.")
    if not PYTHON.is_file() and not packages_ok():
        run([sys.executable, "-m", "venv", LOCAL / "venv"])
    if PYTHON.is_file():
        run([PYTHON, "-m", "pip", "install", "--disable-pip-version-check", "-r", DEPS])
    for name in ("playwright", "playwright-core"):
        pkg = KIT / "node_modules" / name / "package.json"
        if not pkg.is_file() or json.loads(pkg.read_text()).get("version") != "1.49.1":
            run(
                [
                    npm,
                    "ci",
                    "--ignore-scripts",
                    "--no-audit",
                    "--no-fund",
                    "--prefer-offline",
                ],
                cwd=KIT,
            )
            break
    if not (STOCK / BUILD).exists():
        if opts.browser_source:
            source = opts.browser_source.resolve() / BUILD
            if not source.is_dir() or STOCK.is_relative_to(source):
                raise ValueError("Cache sumber browser 1148 tidak sah.")
            STOCK.mkdir(exist_ok=True)
            with tempfile.TemporaryDirectory(dir=STOCK) as work:
                candidate = Path(work) / BUILD
                shutil.copytree(source, candidate)
                candidate.rename(STOCK / BUILD)
        else:
            run(
                [
                    "node",
                    KIT / "node_modules/playwright/cli.js",
                    "install",
                    "chromium",
                    "--only-shell",
                ],
                cwd=KIT,
                env=env_for(STOCK),
            )
    shell(STOCK)
    chosen = STOCK
    if not opts.stock and llvm_supported():
        if not TURBO.exists():
            run(
                [
                    interpreter(),
                    "-B",
                    CPU / "driver/install.py",
                    STOCK,
                    TURBO,
                    "--preview13",
                ]
            )
        check_llvm()
        shell(TURBO)
        chosen = TURBO
    with tempfile.TemporaryDirectory(dir=LOCAL) as tmp:
        stage = Path(tmp) / "mode.json"
        stage.write_text(json.dumps({"driver": chosen.name}, indent=2) + "\n")
        stage.replace(MODE)
    print(
        f"Siap · ProStickman CPU Turbo · {chosen.name}. Jalankan doctor dan selftest."
    )


def dispatch(command, args):
    if command == "verify":
        if args:
            raise ValueError("verify tidak menerima argumen")
        verify()
        return 0
    if command == "setup":
        setup(args)
        return 0
    if any(x == "--root" or x.startswith("--root=") for x in args):
        raise ValueError("Lokasi mesin sudah ditentukan oleh skill.")
    if command == "plan":
        parser = argparse.ArgumentParser(prog="prostickman.py plan")
        parser.add_argument("--film", type=Path, required=True)
        film = parser.parse_args(args).film.resolve()
        if film.is_relative_to(ROOT) or film.name != "film.json":
            raise ValueError("Gunakan film.json di folder proyek di luar skill.")
        cmd = [ROOT / "tools/film_plan.py", "check", film]
    elif command in EXTRAS:
        cmd = [CPU / EXTRAS[command], "--root", ROOT, *args]
    elif command == "bake-materials":
        cmd = [CPU / "turbo.py", command, "--root", ROOT, *args]
    else:
        cmd = [CPU / "turbo.py", command, *args]
    helper = any(x in ("-h", "--help") for x in args)
    if command in ("compare", "selftest", "plan") or helper:
        env = env_for(STOCK)
    else:
        if not MODE.is_file():
            raise ValueError("Jalankan python prostickman.py setup dahulu.")
        browser = browser_path(command == "baseline")
        env = env_for(browser)
        if command == "doctor":
            if any(x.startswith("--chromium") for x in args):
                raise ValueError("doctor menggunakan browser aktif skill.")
            cmd.extend(["--chromium", shell(browser)])
    return subprocess.call([interpreter(), "-B", *map(str, cmd)], env=env)


def main():
    if sys.version_info < (3, 11):
        raise ValueError("Gunakan Python 3.12.")
    parser = argparse.ArgumentParser(description=__doc__, epilog=GUIDE)
    parser.add_argument("command", choices=ACTIONS)
    parser.add_argument("args", nargs=argparse.REMAINDER)
    options = parser.parse_args()
    return dispatch(options.command, options.args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        sys.exit(f"ProStickman berhenti. {error}")
