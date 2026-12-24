"""Verify first, extract into a brand new private folder. No overwrite mode."""

from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile

from integrity import digest
from preflight import inspect_archive


def install(source, dest):
    report = inspect_archive(source)
    if not report["verified"]:
        raise ValueError(report["error"])
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as stage:
        pending = Path(stage) / "private"
        pending.mkdir(mode=0o700)
        extract_verified(source, pending, report)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        pending.rename(dest)
    print("Verified", report["skill_files"], "skill files plus BACA_DULU.md")
    print("Development copy:", dest / "dev")


def extract_verified(source, dest, report):
    backup = dest / "prostickman.zip"
    with source.open("rb") as src, backup.open("xb") as out:
        shutil.copyfileobj(src, out)
    if digest(backup) != report["sha256"]:
        raise ValueError("Source changed during copy")
    with ZipFile(backup) as z:
        z.extractall(dest / "reference")
    for row in report["manifest"]:
        p = dest / "reference" / row["path"]
        if digest(p) != row["sha256"]:
            raise ValueError(f"Extraction mismatch: {row['path']}")
    shutil.copytree(dest / "reference" / "dibikingerak-pro", dest / "dev")
    backup.chmod(0o400)
    for p in (dest / "reference").rglob("*"):
        if p.is_file():
            p.chmod(0o400)
