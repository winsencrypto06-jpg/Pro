import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory

import coldbench


class ColdTests(unittest.TestCase):
    def setUp(self):
        self.events = [
            dict(kind="ready", info=dict(fps=30), glInfo=dict(renderer="LLVM 10.0.1")),
            dict(kind="frame", g=0, f=0, ms=525),
            dict(kind="frame", g=1, f=0.5, ms=600),
        ]
        self.stats = dict(frames=2, cache_hits=0, workers=1)

    def test_no_replay_or_hits(self):
        self.assertEqual(
            coldbench.evidence(self.events, self.stats, 2)["later_interval_ms"], 75
        )
        for change in [dict(cache_hits=1), dict(frames=3), dict(workers=0)]:
            with self.assertRaises(ValueError):
                coldbench.evidence(self.events, {**self.stats, **change}, 2)
        with self.assertRaises(ValueError):
            coldbench.evidence(self.events + [dict(kind="warm")], self.stats, 2)

    def test_cold_sequence(self):
        for events in [
            self.events[:2],
            self.events[::-1],
            self.events + [self.events[1]],
            self.events[:2] + [dict(self.events[2], f=1)],
            self.events[1:],
        ]:
            with self.assertRaises(ValueError):
                coldbench.evidence(events, self.stats, 2)

    def test_fresh_destination(self):
        with TemporaryDirectory() as temp:
            p = Path(temp)
            for path in [p, p / "a/new", p / "b/new", p / "kit/new", p / "ep/work"]:
                with self.assertRaisesRegex(ValueError, "new workspace"):
                    coldbench.guard(
                        p / "kit", p / "ep/film.json", path, p / "a", p / "b", 2, 1
                    )
            self.assertFalse(list(p.iterdir()))

    def test_bounded_trials(self):
        for n, pairs in [(0, 1), (1, 1), (481, 1), (920, 1), (4, 0), (4, 6)]:
            with self.assertRaisesRegex(ValueError, "1 to 5 pairs"):
                coldbench.guard(None, None, None, None, None, n, pairs)

    def test_driver_guard(self):
        with TemporaryDirectory() as temp:
            p = Path(temp)
            paths = [p / n for n in ("kit", "ep/film.json", "new", "a", "b")]
            for d in paths[3:]:
                d.mkdir()
            for stock, turbo in [
                ("x", coldbench.TRIAL_SHA),
                (coldbench.STOCK, "unknown"),
                (coldbench.STOCK, coldbench.TRIAL_SHA),
            ]:
                with patch(
                    "integrity.digest",
                    side_effect=[coldbench.CHROME, coldbench.CHROME, stock, turbo],
                ):
                    if stock == coldbench.STOCK and turbo == coldbench.TRIAL_SHA:
                        self.assertEqual(coldbench.guard(*paths, 60, 1), [stock, turbo])
                    else:
                        with self.assertRaisesRegex(ValueError, "stock"):
                            coldbench.guard(*paths, 60, 1)


class HostTests(unittest.TestCase):
    def test_meter_is_optional(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            self.assertEqual(coldbench.hostmeter.snapshot(p / "missing", p), {})
        self.assertNotIn(
            "steal_fraction", coldbench.hostmeter.delta({"ticks": 100}, {"ticks": 5})
        )

    def test_separate_host_counters(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "stat").write_text("cpu  1 2 3 4 5 6 7 8 9 10\n")
            (p / "cpu.stat").write_text(
                "nr_periods 10\nnr_throttled 2\nthrottled_usec 200\n"
            )
            before = coldbench.hostmeter.snapshot(p / "stat", p)
            self.assertEqual(before["ticks"], 36)
            after = dict(before, ticks=136, steal=28, periods=20, throttled=6)
            values = coldbench.hostmeter.delta(before, after)
            self.assertEqual(values["steal_fraction"], 0.20)
            self.assertEqual(values["throttled_period_fraction"], 0.40)
