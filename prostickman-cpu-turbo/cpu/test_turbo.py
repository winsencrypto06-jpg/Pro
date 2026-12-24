import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

import engine
import integrity
import regression
import turbo


class TurboTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def test_lock_released_on_exception(self):
        with self.assertRaises(ValueError), integrity.lock(self.d):
            with self.assertRaises(OSError), integrity.lock(self.d):
                self.fail("writer conflict")
            raise ValueError()
        with integrity.lock(self.d):
            pass

    def test_atomic_failure_keeps_old_manifest(self):
        path = self.d / "manifest.json"
        integrity.atomic(path, {"done": {"0": "x"}})
        with patch("os.replace", side_effect=OSError), self.assertRaises(OSError):
            integrity.atomic(path, {"done": {}})
        self.assertEqual(integrity.read(path), {"done": {"0": "x"}})

    def test_scheduler(self):
        for count in range(1, 5):
            for n in range(0, 18):
                missing = [i for i in range(n) if i % 5 != 2]
                chunks = engine.schedule(missing, count, True)
                self.assertEqual(sum([chunk for chunk, _ in chunks], []), missing)
                self.assertLessEqual(len(chunks), count)
        self.assertEqual(engine.schedule([3, 6], 4, False), [(list(range(7)), 3)])

    def test_memory_budget(self):
        with patch(
            "engine.resources",
            return_value=dict(
                available_host_ram_bytes=9 * engine.GIB,
                cgroup_memory_current_bytes=str(6 * engine.GIB),
                usable_ram_upper_bound_bytes=8 * engine.GIB,
                effective_cpu_upper_bound=4,
            ),
        ):
            self.assertEqual(engine.capacity(), 0)

    def test_production_locked(self):
        with self.assertRaisesRegex(ValueError, "Production locked"):
            turbo.review(self.d, {}, None)
        integrity.atomic(self.d / "manifest.json", dict(key={"seed": 2}, frames=480))
        with self.assertRaisesRegex(ValueError, "invalid"):
            turbo.review(self.d, {"seed": 1}, self.d / "yes")

    def test_integrity(self):
        state = dict(frames=4, done={})
        for i in range(4):
            path = integrity.frame(self.d, i)
            Image.new("RGB", (10, 10), (i, 1, 1)).save(path)
            state["done"][str(i)] = integrity.validate(path, [10, 10])
        integrity.frame(self.d, 1).write_bytes(b"corrupt")
        integrity.frame(self.d, 2).unlink()
        self.assertEqual(set(integrity.valid_frames(self.d, state)), {"0", "3"})
        with self.assertRaises(ValueError):
            integrity.validate(integrity.frame(self.d, 0), [10, 11])

    def test_cache_invalidation(self):
        base = dict(seed=1, fps=30, size=[540, 960], material="red", scene={"light": 3})
        self.assertEqual(
            integrity.identity(base),
            integrity.identity(dict(reversed(list(base.items())))),
        )
        for k, v in dict(
            seed=2, fps=60, size=[1080, 1920], scene={"light": 4}, material="blue"
        ).items():
            self.assertNotEqual(
                integrity.identity(base), integrity.identity(dict(base, **{k: v}))
            )
        asset = self.d / "wall.jpg"
        asset.write_bytes(b"x")
        old = integrity.tree(self.d)
        asset.write_bytes(b"y")
        self.assertNotEqual(old, integrity.tree(self.d))

    def test_local_revision(self):
        before, after = self.d / "one", self.d / "two"
        for p, face in ((before, "calm"), (after, "angry")):
            (p / "out/plan").mkdir(parents=True)
            integrity.atomic(p / "film.json", dict(acts=[dict(who="mc", face=face)]))
            integrity.atomic(
                p / "out/plan/performance_baked.json",
                dict(
                    mc=[
                        dict(f0=0, f1=599, state={"face": "same"}),
                        dict(f0=600, f1=749, state={"face": face}),
                    ]
                ),
            )
        old = dict(
            source={"film.json": "x"},
            bake={"camera_baked.json": "a"},
            fps=30,
            length=750,
        )
        new = copy.deepcopy(old)
        new["source"]["film.json"] = "y"
        with patch("turbo.upstream", return_value={integrity.DEMO + "film.json": "x"}):
            self.assertEqual(turbo.reusable_prefix(old, new, before, after), 1198)
            new["bake"]["camera_baked.json"] = "b"
            self.assertEqual(turbo.reusable_prefix(old, new, before, after), 0)

    def test_pixels_and_timing(self):
        other = self.d / "other"
        other.mkdir()
        for i in range(2):
            im = Image.new("RGB", (20, 24), (10 + i, 5, 5))
            im.save(integrity.frame(self.d, i))
            im.save(integrity.frame(other, i))

        def compare(tag):
            return regression.compare(self.d, other, self.d / tag, 2, [20, 24])

        self.assertTrue(compare("equal")["passed"])
        im.putpixel((9, 9), (10, 5, 5))
        im.save(integrity.frame(other, 1))
        stats = compare("one")
        self.assertFalse(stats["passed"])
        self.assertEqual(stats["changed_pixels"], 1)
        self.assertLess(stats["rows"][1]["ssim"], 1)
        self.assertGreater(stats["rows"][1]["temporal_delta_mae"], 0)
        shutil.copyfile(integrity.frame(other, 0), integrity.frame(other, 1))
        self.assertFalse(compare("duplicate")["passed"])
        shutil.copyfile(integrity.frame(self.d, 0), integrity.frame(self.d, 1))
        self.assertTrue(compare("static")["passed"])
        integrity.frame(other, 0).unlink()
        with self.assertRaises(FileNotFoundError):
            compare("gap")

    def test_timebase(self):
        info = dict(
            streams=[
                dict(
                    width=540,
                    height=960,
                    codec_name="h264",
                    pix_fmt="yuv420p",
                    avg_frame_rate="60/1",
                    duration_ts=3,
                    time_base="1/60",
                )
            ],
            frames=[dict(pts=i) for i in range(3)],
        )
        with patch("subprocess.check_output", return_value=json.dumps(info)):
            engine.probe_video("unused", 3, [540, 960])
        info["frames"][1]["pts"] = 2
        with (
            patch("subprocess.check_output", return_value=json.dumps(info)),
            self.assertRaises(ValueError),
        ):
            engine.probe_video("unused", 3, [540, 960])
