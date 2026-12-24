"""The preview utilities must stay separate from authorization and full-length renders."""

from pathlib import Path
import tempfile
import unittest

import numpy as np
from PIL import Image

import baseline
import gates
import integrity as ix
import motion60
import revise


class MotionModel:
    CORNER = 734.0

    @staticmethod
    def gs(a, s):
        if s != 2.4:
            raise AssertionError("Wrong timing scale")
        return a


class ClipTests(unittest.TestCase):
    def test_no_full_timeline(self):
        for fps in (30, 60):
            spec = dict(length=10 * fps, fps=fps)
            self.assertEqual(baseline.interval(60, 60, spec), (fps, 2 * fps - 1))
            self.assertEqual(baseline.interval(60, 540, spec), (9 * fps, 10 * fps - 1))
            for n, s in ((0, 0), (2, -2), (482, 0), (60, 542), (600, 0)):
                with self.subTest(n=n, start=s, fps=fps), self.assertRaises(ValueError):
                    baseline.interval(n, s, spec)
            with self.assertRaises(ValueError):
                baseline.interval(60, 0, dict(fps=fps, length=fps))
        for n, s in ((1, 0), (2, 1)):
            with self.assertRaises(ValueError):
                baseline.interval(n, s, dict(fps=30, length=460))

    def test_offset_cannot_approve_full_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "a"
            b = Path(tmp) / "b"
            a.mkdir()
            b.mkdir()
            key = {
                k: 1
                for k in (
                    "engine",
                    "source",
                    "bake",
                    "fps",
                    "length",
                    "seed",
                    "output_fps",
                    "size",
                )
            }
            ix.atomic(
                a / "baseline.json", dict(visual=gates.visual(key), frames=480, start=2)
            )
            self.assertFalse(gates.provenance(a, b, dict(key=key, frames=480)))

    def test_prefix_has_no_gate_or_video(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            dst = Path(tmp) / "dst"
            src.mkdir()
            dst.mkdir()
            p = ix.frame(src, 0)
            Image.new("RGB", (16, 24)).save(p)
            old = dict(
                done={"0": ix.digest(p)},
                captions={"0": None},
                video="old",
                quality={"automatic": True},
            )
            revise.copy_prefix(src, dst, old, dict(size=[16, 24]), 4, 1)
            m = ix.read(dst / "manifest.json")
            self.assertEqual(set(m), {"frames", "done", "captions", "key", "inherited"})
            self.assertEqual(m["done"], old["done"])
            self.assertFalse(p.samefile(ix.frame(dst, 0)))

    def test_corrupt_input_aborts_before_publication(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            dst = Path(tmp) / "dst"
            src.mkdir()
            dst.mkdir()
            Image.new("RGB", (16, 24)).save(ix.frame(src, 0))
            with self.assertRaisesRegex(ValueError, "damaged"):
                revise.copy_prefix(
                    src,
                    dst,
                    dict(done={"0": "stale"}, captions={"0": None}),
                    dict(size=[16, 24]),
                    4,
                    1,
                )
            self.assertFalse((dst / "manifest.json").exists())

    def test_both_guards_and_captions_required(self):
        old = dict(done={"2": "x", "3": "y"}, captions={"2": None, "3": None})
        revise.check_guards(old, old, 2)
        for field in ("done", "captions"):
            for i in ("2", "3"):
                mod = {**old, field: {**old[field], i: "changed"}}
                with self.subTest(field=field, index=i), self.assertRaises(ValueError):
                    revise.check_guards(old, mod, 2)

    def test_revise_refuses_oversized_and_partial_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            for count, source in ((481, 481), (1, 920), (45, 44), (0, 56)):
                with self.assertRaisesRegex(ValueError, "1 to 480"):
                    revise.revise(
                        p / "kit",
                        p / "work",
                        p / "a/film.json",
                        p / "b/film.json",
                        count,
                        source,
                        False,
                    )
            self.assertFalse((p / "work").exists())

    def test_camera_timebase(self):
        g = np.zeros((479, 6))
        g[:, 4] = 1
        g[:, 0] = 1
        d = dict(g=g, hist=np.ones((480, 32)))
        s = motion60.report_series(d, MotionModel)
        self.assertEqual(s["intervals_used"], 479)
        self.assertEqual(s["median_px_per_1_30_s"], 4.0)
        g[:, 0] = 0
        self.assertEqual(motion60.report_series(d, MotionModel)["still_percent"], 100.0)
        g[1, 1] = np.nan
        with self.assertRaises(ValueError):
            motion60.report_series(d, MotionModel)
