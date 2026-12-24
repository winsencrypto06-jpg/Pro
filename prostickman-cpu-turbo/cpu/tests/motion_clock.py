"""Non-gating diagnostic for a 30 Hz motion model. Preserve original video and gate."""

import argparse
import itertools
import json
import sys
from pathlib import Path
from unittest.mock import patch


def diagnostic(root, video):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from integrity import check_engine, digest
    from engine import probe_video

    check_engine(root)
    meta = probe_video(video, 480, [1080, 1920])
    sys.path.insert(0, str(root / "tools/measure"))
    import film_motion as fm

    original = fm.frames
    out = {
        "source": digest(video),
        "original_stream": meta,
        "duration_s": 8.0,
        "diagnostic_only": True,
        "phases": [],
    }
    for offset in [0, 1]:
        # Measure intervals of exactly 1/30 s starting at even and odd frames.
        def samples(*args, **kwargs):
            return itertools.islice(original(*args, **kwargs), offset, None, 2)

        with patch.object(fm, "frames", samples):
            raw = fm.raw(str(video))
        if len(raw["hist"]) != 240:
            raise ValueError("Unexpected decode count")
        summary = fm.analyse(fm.series(raw))
        out["phases"].append(dict(offset=offset, intervals=len(raw["g"]), **summary))
    if out["source"] != digest(video):
        raise ValueError("Video changed")
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("video", type=Path)
    a = parser.parse_args()
    print(json.dumps(diagnostic(a.root.resolve(), a.video.resolve()), indent=2))
