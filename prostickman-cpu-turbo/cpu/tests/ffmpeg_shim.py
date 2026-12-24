#!/usr/bin/env python3
import os
import sys
import time
from pathlib import Path

d = Path(os.environ["BASE_RECORD"])
for p in Path(sys.argv[sys.argv.index("-i") + 1]).parent.glob("f_*.png"):
    os.link(p, d / p.name)
(d / "encode.start").write_text(str(time.monotonic()))
os.execv(os.environ["FFMPEG_REAL"], ["ffmpeg", *sys.argv[1:]])
