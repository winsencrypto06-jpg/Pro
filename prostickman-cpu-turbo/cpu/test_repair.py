from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import camera_option
import integrity as ix
import repair


class RecoveryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p = Path(tmp.name)
        self.k = dict(fps=30, length=460, size=[1080, 1920], engine="e", runtime={})
        self.record = dict(
            key=self.k,
            frames=2,
            captions={"0": None, "1": None},
            done={"0": "a", "1": "b"},
            video="digest",
        )

    def test_reject_missing_records(self):
        repair.validate_source(self.record, self.k, 2)
        for field, changed in [
            ("video", None),
            ("captions", {"0": None}),
            ("done", {"0": "a"}),
            ("frames", 1),
            ("key", {}),
        ]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                repair.validate_source({**self.record, field: changed}, self.k, 2)

    def test_no_full_recovery(self):
        k = dict(self.k, length=1)
        with self.assertRaises(ValueError):
            repair.validate_source(dict(self.record, key=k), k, 2)

    def test_match_enforced(self):
        for field, changed in [
            ("done", {"0": "a", "1": "X"}),
            ("captions", {"0": None, "1": "word"}),
        ]:
            with (
                self.subTest(field=field),
                self.assertRaisesRegex(ValueError, "Different"),
            ):
                repair.verify_match(
                    self.p, self.record, {**self.record, field: changed}
                )
        with self.assertRaisesRegex(ValueError, "Damaged"):
            repair.verify_match(self.p, self.record, self.record)

    def test_no_overwrite(self):
        film = self.p / "project" / "film.json"
        work = self.p / "work"
        work.mkdir()
        for target in [
            work,
            self.p,
            work / "nested",
            film.parent / "out",
            self.p / "root" / "new",
        ]:
            with self.subTest(target=target), self.assertRaises(ValueError):
                repair.repair(self.p / "root", film, work, target, 1080, 12, True)
        self.assertEqual(list(work.iterdir()), [])

    def test_isolated_restore_cannot_be_published_if_mismatch(self):
        work = self.p / "work"
        dest = self.p / "restored"
        name = ix.identity([self.k, 2])
        run = work / "runs" / name
        run.mkdir(parents=True)
        ix.frame(run, 0).write_bytes(b"test")
        self.record["done"]["0"] = ix.digest(ix.frame(run, 0))
        ix.atomic(run / "manifest.json", self.record)
        with (
            patch("repair.ix.prepare", return_value=(self.k, self.p, True)),
            patch("repair.gates.check_captions", return_value={"passed": True}),
            patch("repair.engine.budget"),
            patch(
                "repair.engine.render_frames",
                return_value=(dict(self.record, done={}), 1),
            ),
            self.assertRaisesRegex(ValueError, "Different"),
        ):
            repair.repair(
                self.p / "root", self.p / "project/film.json", work, dest, 1080, 2, True
            )
        self.assertFalse(dest.exists())
        self.assertEqual(ix.read(run / "manifest.json"), self.record)

    def test_camera_cannot_target_source_or_existing_folder(self):
        kit = self.p / "root"
        for target in [kit, kit / "sub", self.p]:
            with self.assertRaisesRegex(ValueError, "outside"):
                camera_option.proposal(kit, target)
        self.assertFalse(kit.exists())
