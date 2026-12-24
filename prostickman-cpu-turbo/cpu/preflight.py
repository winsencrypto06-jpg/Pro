"""Read-only archive checks. This tool never invokes the engine or extracts files."""

import argparse
import hashlib
import json
import stat
import sys
import unicodedata
import unittest
from collections import Counter
from pathlib import Path, PureWindowsPath
from zipfile import BadZipFile, ZipFile

from doctor import doctor

SHA256 = "dc0b188727049c570d3fdf255f2f12f48894d34aa130dc7713266c64abab70d9"
COUNT = 1206
LIBRARY_SIZE = 304110535
REVIEW = {
    "skill.md",
    "dibikingerak_rules.md",
    "blender_render.md",
    "gpu_render.md",
    "render.mjs",
    "render_gpu.mjs",
    "film.js",
    "film_page.html",
    "film_plan.py",
    "start_here.md",
    "install.md",
    "package.json",
    "package-lock.json",
    "requirements.txt",
}


def check_paths(entries):
    seen, files = set(), set()
    directories = set()
    for entry in entries:
        name = entry.filename
        path = name.removesuffix("/")
        parts = path.split("/")
        key = unicodedata.normalize("NFC", path).casefold()
        mode = entry.external_attr >> 16
        if (
            entry.orig_filename != name
            or "\\" in name
            or ":" in name
            or any(
                p in ("", ".", "..")
                or p.endswith((" ", "."))
                or PureWindowsPath(p).is_reserved()
                for p in parts
            )
            or stat.S_IFMT(mode) not in (0, stat.S_IFDIR, stat.S_IFREG)
            or entry.flag_bits & 1
        ):
            raise ValueError(f"Unsafe or unsupported entry: {name!r}")
        if key in seen:
            raise ValueError(f"Duplicate path: {name!r}")
        seen.add(key)
        (directories if entry.is_dir() else files).add(key)
        directories.update(str(p).replace("\\", "/") for p in Path(key).parents)
    if files & directories:
        raise ValueError("File and directory collision")


def inspect_archive(source):
    with source.open("rb") as raw:
        digest = hashlib.file_digest(raw, "sha256").hexdigest()
        size = raw.seek(0, 2)
        report = dict(
            archive=source.name,
            sha256=digest,
            expected_sha256=SHA256,
            size_bytes=size,
            library_size_reference=LIBRARY_SIZE,
            expected_files=COUNT,
            verified=False,
        )
        if digest != SHA256:
            report["error"] = (
                "SHA-256 mismatch. Source must be identified before proceeding."
            )
            return report
        with ZipFile(raw) as archive:
            entries = archive.infolist()
            files = [e for e in entries if not e.is_dir()]
            report.update(files=len(files), directory_entries=len(entries) - len(files))
            check_paths(entries)
            manifest, folders, extensions, review = [], Counter(), Counter(), []
            for entry in files:
                name = entry.filename
                with archive.open(entry) as file:
                    sha = hashlib.file_digest(file, "sha256").hexdigest()
                manifest.append(
                    dict(
                        path=name,
                        bytes=entry.file_size,
                        crc32=f"{entry.CRC:08x}",
                        sha256=sha,
                    )
                )
                folders[name.split("/")[0] if "/" in name else "."] += 1
                extensions[Path(name).suffix.lower()] += 1
                if Path(name).name.lower() in REVIEW:
                    review.append(name)
            report.update(
                manifest=manifest,
                top_level=folders,
                extensions=extensions,
                review_paths=review,
            )
            skill_count = folders["dibikingerak-pro"]
            report.update(
                skill_files=skill_count,
                expected_files=COUNT + 1,
                expected_skill_files=COUNT,
            )
            if (
                len(files) != COUNT + 1
                or skill_count != COUNT
                or "BACA_DULU.md" not in archive.namelist()
            ):
                report["error"] = (
                    "Unexpected file count. Review inventory before proceeding."
                )
            elif size != LIBRARY_SIZE:
                report["error"] = (
                    "Size conflicts with the Library record. Review before proceeding."
                )
            else:
                report["verified"] = True
        return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    probe = commands.add_parser("doctor")
    probe.add_argument("--chromium", help="Path to a trusted Chromium binary")
    verify = commands.add_parser("inspect")
    verify.add_argument("archive", type=Path)
    for command in (probe, verify):
        command.add_argument(
            "--out", type=Path, help="New JSON path. Existing files are protected."
        )
    commands.add_parser("selftest")
    options = parser.parse_args()
    if options.command == "selftest":
        suite = unittest.defaultTestLoader.discover(
            str(Path(__file__).parent), "test_preflight.py"
        )
        return int(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
    try:
        if options.command == "inspect":
            report = inspect_archive(options.archive)
            ok = report["verified"]
        else:
            report = doctor(options.chromium)
            ok = not report["errors"] and all(
                k in report for k in ("video_540", "video_1080")
            )
        data = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
        if options.out:
            with options.out.open("x", encoding="utf-8") as output:
                output.write(data)
            print(options.out)
            if not ok:
                print(report.get("error") or report.get("errors"), file=sys.stderr)
        else:
            print(data, end="")
        return 0 if ok else 1
    except (OSError, ValueError, BadZipFile, RuntimeError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
