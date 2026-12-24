"""Regression checks for the self-contained skill. No production renders."""

from argparse import Namespace
import importlib.util
from pathlib import Path
from unittest.mock import patch
import unittest

import integrity as ix
import turbo

ROOT = ix.HERE.parent
spec = importlib.util.spec_from_file_location("private_skill", ROOT / "prostickman.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)


class IntegratedTests(unittest.TestCase):
    def test_one_entry_and_inventory(self):
        names = [
            line.split("  ", 1)[1]
            for line in (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines()
        ]
        self.assertEqual(
            [n for n in names if Path(n).name.lower() == "skill.md"], ["SKILL.md"]
        )
        self.assertIn(
            "name: prostickman-cpu-turbo",
            (ROOT / "SKILL.md").read_text(encoding="utf8"),
        )
        self.assertTrue(
            {
                "templates/threejs_film/film.js",
                "cpu/worker.cjs",
                "tools/ricks_checker/scripts/measure.py",
                "library/INDEX.md",
            }
            <= set(names)
        )
        self.assertFalse(any(s.lower().endswith("prostickman.zip") for s in names))

    def test_original_kit_identity(self):
        self.assertEqual(len(ix.upstream()), 1206)
        self.assertEqual(ix.check_engine(ROOT), ix.identity(ix.upstream()))

    def test_relocated_original_guide_is_not_exempt(self):
        read_digest = ix.digest

        def changed(path):
            return "changed" if path.name == "PANDUAN-ASLI.md" else read_digest(path)

        with (
            patch("integrity.digest", side_effect=changed),
            self.assertRaisesRegex(ValueError, "SKILL.md"),
        ):
            ix.check_engine(ROOT)

    def test_reference_always_uses_stock(self):
        with (
            patch.object(app, "browser_path", return_value=app.STOCK) as path,
            patch.object(app.MODE.__class__, "is_file", return_value=True),
            patch.object(app.subprocess, "call", return_value=0) as proc,
        ):
            app.dispatch("baseline", ["--film", "demo/film.json"])
            path.assert_called_once_with(True)
            self.assertEqual(
                proc.call_args.kwargs["env"]["PLAYWRIGHT_BROWSERS_PATH"], str(app.STOCK)
            )
            self.assertIn(str(ROOT), proc.call_args.args[0])

    def test_external_kit_rejected(self):
        with self.assertRaises(ValueError):
            app.dispatch("render-preview", ["--root=/elsewhere"])

    def test_no_production_without_explicit_approval(self):
        args = Namespace(
            root=ROOT,
            film=ROOT / "templates/film_example/film.json",
            work=ROOT.parent / "outputs",
            command="render",
            approval=None,
        )
        with (
            patch("turbo.prepare") as prepare,
            self.assertRaisesRegex(ValueError, "Production locked"),
        ):
            turbo.command(args)
        prepare.assert_not_called()

    def test_plan_does_not_write_into_skill(self):
        with self.assertRaises(ValueError):
            app.dispatch(
                "plan", ["--film", str(ROOT / "templates/film_example/film.json")]
            )
