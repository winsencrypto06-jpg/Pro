"""check_loop.py: is the film a seamless loop?   python tools/check_loop.py <video.mp4>   (DIBIKINGERAK_RULES 11g)
Prints the picture difference between the LAST and the FIRST frame (mean absolute difference, 0-255; PASS <= 12),
silence at the head and the tail of the sound (PASS <= 0.15 s each), and writes <video>_loop3.mp4 = the film three times in a row to watch the seam."""
import sys, subprocess, re, os, json
import numpy as np
from PIL import Image
v = os.path.abspath(sys.argv[1]); tmp = v + "_loopcheck"; os.makedirs(tmp, exist_ok=True)
dur = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", v], capture_output=True, text=True).stdout)["format"]["duration"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-frames:v", "1", os.path.join(tmp, "first.png")])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", v, "-update", "1", os.path.join(tmp, "last.png")])
a, b = (np.asarray(Image.open(os.path.join(tmp, f)).convert("RGB").resize((270, 480))).astype(np.float32) for f in ("first.png", "last.png"))
d = float(np.abs(a - b).mean()); ok = d <= 12
print("picture seam: last vs first frame mean difference %.1f  %s (<= 12)" % (d, "PASS" if ok else "FAIL"))
r = subprocess.run(["ffmpeg", "-v", "info", "-i", v, "-af", "silencedetect=n=-40dB:d=0.05", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
head = en[0] if st and st[0] < 0.01 and en else 0.0
tail = dur - st[-1] if st and (len(en) < len(st) or en[-1] >= dur - 0.05) else 0.0
if "Audio" not in subprocess.run(["ffprobe", "-v", "error", "-show_streams", v], capture_output=True, text=True).stdout: print("sound: no audio stream (silent video)")
else:
    for name, val in (("head", head), ("tail", tail)): ok &= val <= .15; print("sound %s silence %.2f s  %s (<= 0.15)" % (name, val, "PASS" if val <= .15 else "FAIL"))
lst = os.path.join(tmp, "list.txt"); open(lst, "w").write(("file '%s'\n" % v.replace("\\", "/")) * 3)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", v[:-4] + "_loop3.mp4"])
print("watch the seam:", v[:-4] + "_loop3.mp4"); print("LOOP PASS" if ok else "LOOP FAIL"); sys.exit(0 if ok else 1)
