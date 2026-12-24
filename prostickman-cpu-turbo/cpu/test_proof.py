import unittest

from verify13 import frame_proof


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        frames = {"0": "a", "1": "b"}
        self.original = dict(frames=2, png=frames, start=0)
        self.m = dict(frames=2, done=frames, captions={"0": {}, "1": {}})
        self.diff = dict(
            passed=True,
            exact=2,
            frames=2,
            changed_pixels=0,
            adjacent_duplicates=[],
            rows=[
                dict(
                    i=i,
                    exact=True,
                    changed=0,
                    mae=0,
                    ssim=1,
                    psnr="inf",
                    temporal_delta_mae=0,
                )
                for i in range(2)
            ],
        )

    def test_frames(self):
        frame_proof(self.original, self.m, self.diff, 2)
        for change in [
            dict(done={"1": "b"}),
            dict(captions={}),
            dict(done={"0": "a", "1": "a"}),
        ]:
            with self.assertRaisesRegex(ValueError, "manifest"):
                frame_proof(self.original, {**self.m, **change}, self.diff, 2)

    def test_temporal_results(self):
        for change in [
            dict(i=1),
            dict(ssim=0.999),
            dict(temporal_delta_mae=0.1),
            dict(repeat_b=True),
        ]:
            bad = {
                **self.diff,
                "rows": [{**self.diff["rows"][0], **change}, self.diff["rows"][1]],
            }
            with self.assertRaisesRegex(ValueError, "evidence"):
                frame_proof(self.original, self.m, bad, 2)

    def test_duplicate_pair(self):
        self.m["done"]["1"] = "a"
        with self.assertRaisesRegex(ValueError, "manifest"):
            frame_proof(self.original, self.m, self.diff, 2)
