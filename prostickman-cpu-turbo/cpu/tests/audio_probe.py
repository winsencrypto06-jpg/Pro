"""Isolated mux QA. Generated signals never enter an episode or a preview."""

import json
import sys
import tempfile
import wave
from pathlib import Path
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engine
import integrity


def probe(c):
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        path = d / "timing.wav"
        sr = 48000
        n = 180
        data = np.zeros((int(sr * 2.95), c))
        for k in range(c):
            for t in [0.08, 1.121, 2.7]:
                x = np.arange(7200) / sr
                start = int((t + k * 0.03) * sr)
                data[start : start + len(x), k] = (
                    0.55
                    * np.hanning(len(x))
                    * np.sin(2 * np.pi * (450 * x + 2700 * x * x) * (1 + k))
                )
        with wave.open(str(path), "wb") as f:
            f.setparams((c, 2, sr, 0, "NONE", "NONE"))
            f.writeframes((data * 32767).astype("<i2").tobytes())
        for i in range(n):
            Image.new("RGB", (64, 96), (i, 170, 129)).save(integrity.frame(d, i))
        state = dict(key=dict(size=[64, 96]), frames=n)
        engine.encode(d, state, path)
        return state["audio"]


if __name__ == "__main__":
    print(json.dumps([probe(c) for c in (1, 2)], indent=2))
