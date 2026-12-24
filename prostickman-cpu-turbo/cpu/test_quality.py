import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import zipfile
from PIL import Image
import bake
import store
import gates
import integrity
import voice


class AdditionalTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.size = [16, 24]

    def test_report_process_is_not_a_pass(self):
        report = integrity.read(integrity.HERE / "reports/qa/rick/report.json")
        q = gates.rick(report)
        self.assertEqual(
            (q["within"], q["checks"], q["held"], q["patterns"]), (13, 18, 6, 8)
        )
        self.assertFalse(q["passed"])
        self.assertFalse(
            gates.rick(dict(profile="ink-blender", checks=[], patterns=[]))["passed"]
        )

    def test_asset_revision(self):
        p = self.d / "texture"
        p.write_bytes(b"asset")
        sha = integrity.digest(p)
        one, two = self.d / "a", self.d / "b"
        self.assertFalse(store.stage(self.d, p, one, sha))
        self.assertTrue(store.stage(self.d, p, two, sha))
        one.write_bytes(b"edited")
        self.assertEqual(two.read_bytes(), b"asset")
        self.assertEqual(p.read_bytes(), b"asset")
        p.write_bytes(b"second")
        self.assertFalse(store.stage(self.d, p, self.d / "c", integrity.digest(p)))
        (self.d / "blobs" / sha[:2] / sha).write_bytes(b"bad")
        with self.assertRaises(ValueError):
            store.stage(self.d, one, self.d / "d", sha)

    def test_safe_portability(self):
        a, b, z = self.d / "input", self.d / "output", self.d / "transfer.zip"
        a.mkdir()
        im = integrity.frame(a, 0)
        Image.new("RGB", self.size).save(im)
        k = dict(size=self.size, seed=17)
        integrity.atomic(
            a / "manifest.json",
            dict(
                key=k,
                frames=2,
                done={"0": integrity.digest(im)},
                quality={"automatic": True},
            ),
        )
        info = store.pack(a, z, k, 2)
        with self.assertRaises(ValueError):
            store.unpack(b, z, k, 2, "wrong")
        with self.assertRaises(ValueError):
            store.unpack(b, z, dict(k, seed=18), 2, info["sha256"])
        self.assertFalse(b.exists())
        store.unpack(b, z, k, 2, info["sha256"])
        self.assertNotIn("quality", integrity.read(b / "manifest.json"))
        self.assertEqual(integrity.frame(b, 0).read_bytes(), im.read_bytes())
        with zipfile.ZipFile(z, "a") as f:
            f.writestr("../bad", "bad")
        with self.assertRaises(ValueError):
            store.unpack(self.d / "unsafe", z, k, 2, integrity.digest(z))
        self.assertFalse((self.d / "bad").exists())

    def test_audio_overrun(self):
        with (
            patch("voice.audio_info", return_value=dict(duration=2.01)),
            self.assertRaisesRegex(ValueError, "No trimming"),
        ):
            voice.before(None, 120)

    def test_captions(self):
        integrity.atomic(self.d / "film.json", dict(words="words.json"))
        integrity.atomic(
            self.d / "words.json",
            [dict(w="di", s=0.0, e=0.2), dict(w="sini", s=0.24, e=0.65)],
        )
        state = dict(
            key=dict(size=[540, 960]),
            frames=1,
            captions={"0": dict(txt="di sini", x=270, y=710.4, t=0)},
        )
        self.assertTrue(gates.check_captions(self.d, state)["passed"])
        state["captions"]["0"]["t"] = 1 / 60
        self.assertFalse(gates.check_captions(self.d, state)["passed"])

    def test_bake_missing_map(self):
        integrity.atomic(self.d / "baked.json", {})
        with self.assertRaises(ValueError):
            bake.validate_materials(self.d, ["oak_abcdef"], 2048, 2)

    def test_duplicate_id_rejected(self):
        with self.assertRaises(ValueError):
            integrity.valid_frames(self.d, dict(done={"00": "a"}, frames=1))

    def test_audio_only(self):
        import turbo

        k = dict(
            source={"film.json": "a", "voice/words.json": "b"},
            fps=30,
            length=460,
            bake={"camera_baked.json": "q"},
        )
        demo = {integrity.DEMO + path: value for path, value in k["source"].items()}
        with patch("turbo.upstream", return_value=demo):
            updated = dict(k, source={**k["source"], "voice/voice.wav": "x"})
            self.assertEqual(turbo.reusable_prefix(k, updated, None, None), 920)
            updated["source"]["voice/words.json"] = "new"
            self.assertEqual(turbo.reusable_prefix(k, updated, None, None), 0)
