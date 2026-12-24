"""blender_comp.py: finish the Blender frames of an dibikingerak-pro film (system Python + ffmpeg, no Blender).

    python tools/blender_comp.py --ep <film folder> [--frames 0-459] [--no-grade] [--no-overlay] [--vig 0.5] [--mp4 out/final_blender.mp4]

Per frame f:
  1. <ep>/out/blender/raw/b_#####.png             (tools/blender_render.py, one call per place)
  2. grade with templates/blender_look/grade.py, preset = the place's light (lock.json), one vignette per place
     (fitted once on that place's first frame, never per frame: it would flicker)
  3. the drawn layer of the three.js film laid on top: <ep>/out/overlay/o_#####.png
     (`node templates/threejs_film/render.mjs <film.json> --overlay --scale 1`: drawn fx, glints, transitions; no captions, DIBIKINGERAK_RULES 11f)
  -> <ep>/out/blender/final/c_#####.png
Then the frames are joined at the film's fps with <ep>/voice/voice.wav (or --audio <mix.wav>) into the mp4.
A missing raw frame stops the join and prints the list, so a half-rendered film is never delivered.
Resumable: a finished c_#####.png is kept unless --redo.
"""
import os, sys, json, argparse, subprocess
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "templates", "blender_look"))
import grade as G  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--ep", required=True); ap.add_argument("--frames", default=None); ap.add_argument("--no-grade", action="store_true")
ap.add_argument("--no-overlay", action="store_true"); ap.add_argument("--vig", type=float, default=None); ap.add_argument("--redo", action="store_true")
ap.add_argument("--audio", default=None); ap.add_argument("--mp4", default=None); ap.add_argument("--no-mp4", action="store_true")
a = ap.parse_args()
ep = os.path.abspath(a.ep); L = json.load(open(os.path.join(ep, "out", "lock", "lock.json"), encoding="utf-8"))
raw, ovl, fin = (os.path.join(ep, "out", "blender", "raw"), os.path.join(ep, "out", "overlay"), os.path.join(ep, "out", "blender", "final"))
os.makedirs(fin, exist_ok=True); fps = L.get("fps", 30); N = L["frames"]
cam = json.load(open(os.path.join(ep, "out", "plan", "camera_baked.json"), encoding="utf-8"))["frames"]
place_of = {c["f"]: c.get("place") or L["places"][0]["name"] for c in cam}
light_of = {p["name"]: (p.get("light") if p.get("light") in G.P else "day") for p in L["places"]}

if a.frames:
    s, e = (a.frames.split("-") + [None])[:2]; frames = list(range(int(s), int(e or s) + 1))
else: frames = list(range(N))
missing = [f for f in frames if not os.path.exists(os.path.join(raw, "b_%05d.png" % f))]
if missing:
    print("MISSING %d Blender frames, first: %s. Render them with tools/blender_render.py first." % (len(missing), missing[:15])); sys.exit(2)
if not a.no_overlay and not os.path.isdir(ovl):
    print("no %s: run  node templates/threejs_film/render.mjs <film.json> --overlay --scale 1  (or pass --no-overlay)" % ovl); sys.exit(2)

vig = {}
def load(p): return np.asarray(Image.open(p).convert("RGB")).astype(np.float32) / 255
for f in frames:
    dst = os.path.join(fin, "c_%05d.png" % f)
    if os.path.exists(dst) and not a.redo: continue
    img = load(os.path.join(raw, "b_%05d.png" % f)); pl = place_of.get(f, L["places"][0]["name"]); pre = light_of.get(pl, "day")
    if not a.no_grade:
        if pl not in vig: vig[pl] = a.vig if a.vig is not None else G.fit_vig(img, pre, G.P[pre].get("vig_target", .67)); print("place %s: preset %s, vignette %s" % (pl, pre, vig[pl]))
        img = G.grade(img, pre, vig[pl])
    out = Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8))
    op = os.path.join(ovl, "o_%05d.png" % f)
    if not a.no_overlay and os.path.exists(op):
        o = Image.open(op).convert("RGBA")
        if o.size != out.size: o = o.resize(out.size, Image.LANCZOS)
        out = Image.alpha_composite(out.convert("RGBA"), o).convert("RGB")
    out.save(dst)
print("composited -> %s" % fin)

if not a.no_mp4:
    mp4 = os.path.abspath(a.mp4 or os.path.join(ep, "out", "final_blender.mp4")); audio = a.audio or os.path.join(ep, "voice", "voice.wav")
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-start_number", str(frames[0]), "-i", os.path.join(fin, "c_%05d.png"), "-frames:v", str(len(frames))]
    if os.path.exists(audio): cmd += ["-ss", "%.3f" % (frames[0] / fps), "-i", audio, "-af", "apad", "-shortest", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", "-movflags", "+faststart", mp4]
    r = subprocess.run(cmd); print(("mp4 -> %s (%d frames, %s)" % (mp4, len(frames), "with audio" if os.path.exists(audio) else "silent")) if r.returncode == 0 else "ffmpeg failed")
