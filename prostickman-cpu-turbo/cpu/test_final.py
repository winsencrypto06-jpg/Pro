"""Small fixtures for the audit cases. No benchmark or production job."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image

import engine
import gates
import integrity as ix
import qcproof as qc
import regression
import voice


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_rick_requires_complete_profile(self):
        ref = qc.SCHEMA / "eight/qa/rick/report.json"
        d = ix.read(ref)
        self.assertEqual(len(gates.rick(d)["errors"]), 7)
        for r in d["checks"]:
            if not r["exempt"]:
                r.update(
                    yours=r["ref_median"], side="", severity=0.0, verdict="like theirs"
                )
        for r in d["patterns"]:
            if not r["exempt"]:
                r.update(holds=True, yours="measured")
        self.assertTrue(gates.rick(d)["passed"])

        def change(field, **kwargs):
            return [{**r, **kwargs} if not r["exempt"] else r for r in d[field]]

        for delta in (
            dict(checks=d["checks"][:1], patterns=d["patterns"][:1]),
            dict(profile="other"),
            dict(shots=[{}]),
            dict(checks=d["checks"][1:] + [d["checks"][1]]),
            dict(patterns=d["patterns"][:-1]),
            dict(checks=change("checks", severity=True)),
            dict(checks=change("checks", yours=float("nan"))),
            dict(checks=change("checks", yours=999999)),
            dict(checks=change("checks", exempt=True)),
            dict(patterns=change("patterns", holds=1)),
            dict(patterns=change("patterns", holds=None)),
        ):
            self.assertFalse(gates.rick({**d, **delta})["passed"])

    def test_empty_duplicate_and_truncated_reports(self):
        for path, n in [(qc.FILM, 16), (qc.PLAN, 460)]:
            d = ix.read(path)
            self.assertTrue(qc.complete(d, path, n))
            self.assertFalse(qc.complete(d, path, n + 1))
            for rows in ([], d["gates"][:-1], d["gates"][1:] + [d["gates"][1]]):
                self.assertFalse(qc.complete({**d, "gates": rows}, path, n))

    def test_rick_csv_bound_to_input(self):
        path = qc.SCHEMA / "eight/qa/rick"

        def check(size, audio):
            return qc.rick_data(path, Path("video.mp4"), 480, size, audio)

        self.assertTrue(check([540, 960], False))
        self.assertFalse(check([540, 960], True))
        self.assertFalse(check([1080, 1920], False))

    def test_missing_or_changed_reports_block_reuse(self):
        for name in qc.FILES:
            part = self.root / name
            part.parent.mkdir(parents=True, exist_ok=True)
            part.write_text("test")
        report = dict(
            technical_passed=True, editorial_passed=True, artifacts=qc.hashes(self.root)
        )
        self.assertTrue(qc.bound(self.root, report))
        (self.root / "loop.log").write_text("changed")
        self.assertFalse(qc.bound(self.root, report))
        (self.root / "loop.log").unlink()
        self.assertFalse(qc.bound(self.root, report))

    def test_sequence_vs_window_and_alpha(self):
        a, b = self.root / "a", self.root / "b"
        for d in (a, b):
            d.mkdir()
            for i in range(3):
                Image.new("RGBA", (16, 16), (4, 5, 6, 255)).save(ix.frame(d, i))

        def compare(tag, window=False):
            return regression.compare(a, b, self.root / tag, 2, [16, 16], window=window)

        self.assertFalse(compare("whole")["passed"])
        part = compare("prefix", True)
        self.assertTrue(part["passed"])
        self.assertEqual(part["reference_holds"], [1])
        with Image.open(ix.frame(b, 0)) as image:
            image.putpixel((2, 7), (4, 5, 6, 254))
            image.save(ix.frame(b, 0))
        self.assertEqual(compare("alpha", True)["changed_pixels"], 1)

    def test_observed_subframes_survive_transfer(self):
        state = dict(
            frames=3,
            key=dict(fps=30, output_fps=60),
            done={"0": "a", "1": "b", "2": "c"},
            timeline={"0": 0, "1": 0.5, "2": 1},
        )
        self.assertTrue(ix.timeline_valid(state))
        self.assertEqual(ix.carry_timeline(state, ["1"]), {"1": 0.5})
        for x in (0, True, None, float("inf")):
            state["timeline"]["1"] = x
            self.assertFalse(ix.timeline_valid(state))

    def test_replay_accounting(self):
        items, first = engine.schedule([479], 1, False)[0]
        state = {}
        for i in items:
            engine.account(
                state,
                dict(
                    kind="warm" if i < first else "frame",
                    draw=1,
                    capture=int(i >= first),
                ),
            )
        stats = state["work"]
        self.assertEqual(
            [
                stats[k]
                for k in ["evaluations", "warmups", "captures", "writes", "capture_ms"]
            ],
            [480, 479, 1, 0, 1],
        )

    def test_worker_rejects_wrong_subframe(self):
        w = object.__new__(engine.Worker)
        w.pos, w.fps, w.first, w.todo = 0, 30, 1, [0, 1]
        w.events = self.root / "log"
        w.events.write_text(
            "".join(
                json.dumps(x) + "\n"
                for x in [dict(kind="warm", g=0, f=0), dict(kind="frame", g=1, f=0)]
            )
        )
        with self.assertRaises(ValueError):
            list(w.poll())

    def test_caption_styles_and_timing(self):
        ix.atomic(
            self.root / "words.json",
            [dict(w="We", s=0, e=0.21), dict(w="go!", s=0.27, e=0.5)],
        )
        for style, text, y in [
            ("old", "We", 0.67),
            ("rick", "We go!", 0.715),
            ("rubik", "WE GO!", 0.74),
        ]:
            ix.atomic(
                self.root / "film.json",
                dict(
                    words="words.json", caption_style=style, subtitle=dict(upper=True)
                ),
            )
            row = dict(style=style, txt=text, t=0, x=270, y=y * 960)
            state = dict(key=dict(size=[540, 960]), frames=1, captions={"0": row})
            self.assertTrue(gates.check_captions(self.root, state)["passed"])
            row["t"] = float("nan")
            self.assertFalse(gates.check_captions(self.root, state)["passed"])
        ix.atomic(self.root / "words.json", [dict(w="invalid", s=0.25, e=0.1)])
        self.assertFalse(gates.check_captions(self.root, state)["passed"])

    def test_preview_does_not_trim_audio(self):
        folder = self.root / "voice"
        folder.mkdir()
        src = folder / "voice.wav"
        src.touch()
        with patch("voice.audio_info", return_value=dict(duration=1)):
            self.assertEqual(voice.for_preview(self.root, 60), src)
            self.assertIsNone(voice.for_preview(self.root, 59))
        (folder / "voice.mp3").touch()
        with self.assertRaises(ValueError):
            voice.source(self.root)

    def test_source_file_is_not_an_audio_stream(self):
        (self.root / "voice").mkdir()
        (self.root / "voice/voice.wav").touch()
        video = self.root / "video.mp4"
        video.touch()
        for n in (0, 2):
            with patch("voice.tracks", return_value=n):
                result = voice.audit(self.root, video, 480)
                self.assertTrue(result["source_present"])
                self.assertFalse(result["stream_present"] or result["passed"])

    def test_stream_start_duration_and_sample_rate(self):
        src = dict(
            sha256="same", hz=48000, channels=1, duration=1, codec="pcm", start=0
        )
        for fields in (
            {"start": 0.02},
            {"duration": 0.98},
            {"duration": float("nan")},
            {"hz": 44100},
        ):
            with (
                patch(
                    "voice.audio_info", return_value={**src, "codec": "aac", **fields}
                ),
                patch("voice.digest", return_value="same"),
                self.assertRaises(ValueError),
            ):
                voice.verify(src, None, None, 60)

    def test_words_and_levels_are_checked(self):
        path = self.root / "video.mp4"
        path.touch()
        with (
            patch("voice.source", return_value=path),
            patch("voice.tracks", return_value=1),
            patch("voice.before", return_value=dict(hz=48000, duration=1)),
            patch("gates.word_times", return_value=[{"e": 0.8}]) as words,
            patch("voice.verify", return_value={}),
            patch(
                "voice.loudness",
                side_effect=[dict(input_i=a) for a in (-15, -15, -15, -18)],
            ),
        ):
            self.assertTrue(voice.audit(self.root, path, 60)["passed"])
            self.assertFalse(voice.audit(self.root, path, 60)["passed"])
            words.return_value = [{"e": 1.2}]
            self.assertFalse(voice.audit(self.root, path, 60)["passed"])

    def test_changed_observations_invalidate_qc(self):
        state = dict(video="unchanged", timeline={"0": 0}, captions={"0": None})
        stamp = qc.fingerprint(state)
        state["captions"]["0"] = {"txt": "different"}
        self.assertNotEqual(stamp, qc.fingerprint(state))

    def test_drift_and_bad_alignment_rejected(self):
        # Only mock the analysis arrays and correlation outputs, no media.
        src = dict(hz=120, channels=1, sha256="same", duration=2, start=0, codec="aac")
        samples = np.ones((240, 1))

        def peak(i):
            scores = np.zeros(13)
            scores[i] = 120
            return scores

        with (
            patch("voice.audio_info", return_value=src),
            patch("voice.digest", return_value="same"),
            patch("voice.read_samples", return_value=samples),
        ):
            for indices, pattern in [
                ([0, 12], None),
                ([1, 11], "drift"),
                ([2, 12], "sync"),
            ]:
                with patch(
                    "scipy.signal.correlate", side_effect=[peak(i) for i in indices]
                ):
                    if pattern:
                        with self.assertRaisesRegex(ValueError, pattern):
                            voice.verify(src, None, None, 120)
                    else:
                        self.assertEqual(
                            voice.verify(src, None, None, 120)["drift_samples"], 0
                        )
