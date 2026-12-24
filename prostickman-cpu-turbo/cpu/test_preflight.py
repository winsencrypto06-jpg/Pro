import hashlib
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import BadZipFile, ZipFile, ZipInfo

import doctor
import legacy_archive as install
import preflight


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "fixture.zip"
        with ZipFile(self.path, "w") as archive:
            archive.mkdir("dibikingerak-pro/")
            archive.writestr("dibikingerak-pro/SKILL.md", b"fixture_only")
            archive.writestr("dibikingerak-pro/data.bin", b"tiny")
            archive.writestr("BACA_DULU.md", b"notes")

    def inspect_fixture(self, count=2):
        data = self.path.read_bytes()
        with patch.multiple(
            preflight,
            SHA256=hashlib.sha256(data).hexdigest(),
            LIBRARY_SIZE=len(data),
            COUNT=count,
        ):
            result = preflight.inspect_archive(self.path)
        self.assertEqual(self.path.read_bytes(), data)
        return result

    def test_inventory(self):
        report = self.inspect_fixture()
        self.assertTrue(report["verified"])
        self.assertEqual(report["files"], 3)
        self.assertEqual(report["directory_entries"], 1)
        self.assertEqual(report["review_paths"], ["dibikingerak-pro/SKILL.md"])
        self.assertEqual(
            report["manifest"][1]["sha256"], hashlib.sha256(b"tiny").hexdigest()
        )
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_install_publishes_verified_copy_only(self):
        dest = self.path.parent / "private"
        with (
            patch(
                "legacy_archive.inspect_archive", return_value=self.inspect_fixture()
            ),
            patch("builtins.print"),
        ):
            install.install(self.path, dest)
            self.assertEqual((dest / "dev/data.bin").read_bytes(), b"tiny")
            self.assertEqual(
                (dest / "prostickman.zip").read_bytes(), self.path.read_bytes()
            )
            with self.assertRaises(FileExistsError):
                install.install(self.path, dest)

    def test_failed_install_leaves_no_partial_destination(self):
        dest = self.path.parent / "private"
        with (
            patch(
                "legacy_archive.inspect_archive", return_value=self.inspect_fixture()
            ),
            patch("legacy_archive.shutil.copytree", side_effect=OSError("full disk")),
            self.assertRaises(OSError),
        ):
            install.install(self.path, dest)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_mismatch_before_parsing(self):
        with patch("preflight.ZipFile", side_effect=AssertionError):
            report = preflight.inspect_archive(self.path)
        self.assertFalse(report["verified"])
        self.assertIn("SHA-256", report["error"])

    def test_count(self):
        self.assertFalse(self.inspect_fixture(3)["verified"])

    def test_crc(self):
        self.path.write_bytes(
            self.path.read_bytes().replace(b"fixture_only", b"invalid_data")
        )
        with self.assertRaises(BadZipFile):
            self.inspect_fixture()

    def test_unsafe_names(self):
        for name in (
            "../x",
            "x/../../y",
            "/abs",
            r"C:\a",
            "COM1",
            "data:stream",
            "a//b",
        ):
            with self.subTest(name=name), self.assertRaises(ValueError):
                preflight.check_paths([ZipInfo(name)])

    def test_link(self):
        link = ZipInfo("link")
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        with self.assertRaises(ValueError):
            preflight.check_paths([link])

    def test_conflicts(self):
        for other in ("Test", "test/a", "TEST/"):
            with self.subTest(other=other), self.assertRaises(ValueError):
                preflight.check_paths([ZipInfo("test"), ZipInfo(other)])

    def test_no_overwrite(self):
        data = self.path.read_bytes()
        with patch(
            "sys.argv",
            ["preflight.py", "inspect", str(self.path), "--out", str(self.path)],
        ):
            with patch("sys.stderr"):
                self.assertEqual(preflight.main(), 2)
        self.assertEqual(self.path.read_bytes(), data)


class QuotaTests(unittest.TestCase):
    def test_quota(self):
        self.assertEqual(doctor.cpu_limit("400000 100000"), 4)
        self.assertEqual(doctor.cpu_limit("50000 100000"), 0.5)
        for raw in ("max 100000", "-1 100000", None):
            self.assertIsNone(doctor.cpu_limit(raw))
