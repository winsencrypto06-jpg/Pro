"""Cache boundaries and publication of preview checkpoints of different lengths."""

import tempfile
import unittest
from pathlib import Path

from PIL import Image

from integrity import atomic, digest, frame, identity, read
from prefix import seed_preview


class PrefixTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.work = Path(d.name)
        self.ep = self.work / "input"
        self.ep.mkdir()
        atomic(self.ep / "film.json", {"words": "words.json"})
        atomic(self.ep / "words.json", [{"w": "demo", "s": 0, "e": 0.5}])
        self.key = dict(fps=30, length=400, size=[16, 24], seed=8371)
        self.source = self.run_path(3)
        self.source.mkdir(parents=True)
        done, captions = {}, {}
        for i in range(3):
            p = frame(self.source, i)
            Image.new("RGB", self.key["size"], (i, 0, 0)).save(p)
            done[str(i)] = digest(p)
            captions[str(i)] = dict(t=i / 60, txt="demo", x=8, y=24 * 0.74)
        self.state = dict(
            key=self.key,
            frames=3,
            done=done,
            captions=captions,
            quality={"automatic": True},
            video="old",
            approval=True,
        )
        self.manifest = self.source / "manifest.json"
        atomic(self.manifest, self.state)

    def run_path(self, n):
        return self.work / "runs" / identity([self.key, n])

    def copy_preview(self, n):
        return seed_preview(self.work, self.ep, self.key, 3, n)

    def test_shorten_does_not_share_writable_files_or_transfer_approval(self):
        self.copy_preview(2)
        output = self.run_path(2)
        m = read(output / "manifest.json")
        self.assertEqual(set(m), {"key", "frames", "captions", "done", "inherited"})
        self.assertEqual(set(m["captions"]), {"0", "1"})
        self.assertFalse(frame(output, 2).exists())
        original = frame(self.source, 0)
        self.assertFalse(frame(output, 0).samefile(original))
        frame(output, 0).write_bytes(b"edited")
        self.assertEqual(digest(original), self.state["done"]["0"])
        self.assertEqual(read(self.manifest), self.state)

    def test_extend_leaves_only_tail_pending_and_never_replaces(self):
        result = self.copy_preview(5)
        self.assertEqual((result["inherited"], result["remaining"]), (3, 2))
        path = self.run_path(5) / "manifest.json"
        before = read(path)
        self.assertEqual(before["frames"], 5)
        self.assertEqual(before["done"], self.state["done"])
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.copy_preview(5)
        self.assertEqual(read(path), before)

    def test_damaged_png_cannot_publish_partial_run(self):
        Image.new("RGB", self.key["size"], (100, 0, 0)).save(frame(self.source, 1))
        with self.assertRaisesRegex(ValueError, "Damaged"):
            self.copy_preview(5)
        self.assertEqual(list((self.work / "runs").iterdir()), [self.source])

    def test_missing_index_or_bad_caption(self):
        self.state["captions"]["1"]["t"] = 0.75
        atomic(self.manifest, self.state)
        with self.assertRaisesRegex(ValueError, "Caption check"):
            self.copy_preview(5)
        self.state["done"].pop("1")
        atomic(self.manifest, self.state)
        with self.assertRaisesRegex(ValueError, "Missing"):
            self.copy_preview(5)
        self.assertFalse(self.run_path(5).exists())

    def test_no_production_or_wrong_key(self):
        for n in (0, 3, 481, 800):
            with (
                self.subTest(n=n),
                self.assertRaisesRegex(ValueError, "preview lengths"),
            ):
                self.copy_preview(n)
        with self.assertRaisesRegex(ValueError, "preview lengths"):
            seed_preview(self.work, self.ep, dict(self.key, length=10), 3, 20)
        atomic(self.manifest, dict(self.state, key=dict(self.key, seed=1)))
        with self.assertRaisesRegex(ValueError, "does not match"):
            self.copy_preview(5)
        self.assertFalse(self.run_path(5).exists())

    def test_symlinks_rejected(self):
        p = frame(self.source, 1)
        p.rename(self.work / "still.png")
        try:
            p.symlink_to(self.work / "still.png")
        except OSError:
            self.skipTest("symlinks unavailable")
        with self.assertRaisesRegex(ValueError, "unsafe"):
            self.copy_preview(5)
        self.assertFalse(self.run_path(5).exists())
