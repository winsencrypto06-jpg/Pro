import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

import composition13
from driver import install


class CandidateTests(unittest.TestCase):
    def test_disjoint(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            for dest in [p, p / "inner"]:
                with self.assertRaises(ValueError):
                    install.install(p, dest, True)

    def test_cannot_install_unverified(self):
        with TemporaryDirectory() as tmp:
            src = Path(tmp) / "stock"
            target = Path(tmp) / "turbo"
            with (
                patch("driver.install.sha", return_value="changed"),
                self.assertRaises(ValueError),
            ):
                install.install(src, target, True)
            self.assertFalse(target.exists())

    def test_sample_code_digest(self):
        lib = Path(install.__file__).parent / "preview13/libvk_swiftshader.so"
        self.assertEqual(install.sha(lib), install.TRIAL_SHA)
        self.assertNotEqual(
            install.sha(lib.parent.parent / lib.name), install.TRIAL_SHA
        )

    def test_camera_guard(self):
        scene = {
            "word": "stopped",
            "pos": [0.17, -1.24, 1.15],
            "aim": [0, 0, 1.39],
            "lens": 24,
        }
        plan = {"takes": [{"stations": [{}, scene]}]}
        composition13.update(plan)
        self.assertEqual(scene["pos"], [0.17, -1.72, 1.15])
        self.assertEqual(scene["aim"], [0, 0, 1.21])
        self.assertEqual(scene["lens"], 24)
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            composition13.update(plan)

    def test_kit_guard(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)
            with self.assertRaisesRegex(ValueError, "outside"):
                composition13.create(path, path / "kit")
            self.assertFalse(list(path.iterdir()))
