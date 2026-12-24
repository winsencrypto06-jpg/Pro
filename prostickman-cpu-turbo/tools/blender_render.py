"""blender_render.py: the FINAL picture of an dibikingerak-pro film is rendered in Blender (user rule 2026-11-20:
"dibuat di threejs tetapi render di blender"). three.js builds, stages and previews; Blender renders every final frame.

Runs INSIDE Blender, one place per call, resumable (a frame whose PNG exists is skipped):

    "C:/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --python tools/blender_render.py -- ^
        --ep <film folder> --place <place> [--frames 0-120 | --frames 0,45,200] [--preset day] [--samples 32] [--res 100]
        [--out <film>/out/blender/raw] [--no-blur] [--save-blend] [--look <film>/look/<place>_look.py]

What it does, in order:
 1. lock2.build(): the locked set (.glb, library materials by tag), the camera of every frame, the character cards
    (drawings swapped per frame, turned to the lens, half self-lit), moving set parts, highlights. Refuses if the plan
    changed after --export-lock.
 2. The light of the coded film is kept: the key comes from where the animatic had it (key_dir="lock"), the preset is the
    place's light from lock.json (morning, day, golden, night, interior) unless --preset says otherwise.
 3. --look <file.py>: the place's own look-pass script (real models, BlenderKit swaps, extra practicals, air, dressing).
    It is exec'd with K (the build result), scene, bpy and the skill's modules in scope. This is where the 3d-designer and
    look-finisher work goes; the layout, camera and timing are never touched there.
 4. Resolution = lock.json size (1080x1920 by default) so the three.js overlay (captions, drawn fx) fits pixel for pixel.
 5. Renders the frames of this place (or the --frames asked) to <out>/b_#####.png and writes <out>/render_log.json.
"""
import bpy, sys, os, json, time, argparse

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "templates"))
from blender_look import lock2, look as LOOK, materials as M, lights as LIGHTS, render as R   # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--ep", required=True); ap.add_argument("--place", required=True)
ap.add_argument("--frames", default=None, help="a-b or a,b,c; default every frame of the place")
ap.add_argument("--preset", default=None); ap.add_argument("--samples", type=int, default=32); ap.add_argument("--res", type=int, default=100)
ap.add_argument("--out", default=None); ap.add_argument("--no-blur", action="store_true"); ap.add_argument("--save-blend", action="store_true")
ap.add_argument("--look", default=None, help="the place's look-pass script, exec'd after the build")
ap.add_argument("--engine", default="eevee", choices=["eevee", "cycles"])
a = ap.parse_args(argv)

ep = os.path.abspath(a.ep); out = os.path.abspath(a.out or os.path.join(ep, "out", "blender", "raw")); os.makedirs(out, exist_ok=True)
L = json.load(open(os.path.join(ep, "out", "lock", "lock.json"), encoding="utf-8"))
pl = next((p for p in L["places"] if p["name"] == a.place), None)
if pl is None: sys.exit("no place %r in lock.json (have: %s)" % (a.place, ", ".join(p["name"] for p in L["places"])))
preset = a.preset or pl.get("light") or "day"
if preset not in LOOK.PRESETS: print("light %r is not a look preset, using day" % preset); preset = "day"

t0 = time.time(); scene = bpy.context.scene
K = lock2.build(scene, ep, a.place, preset=preset, samples=a.samples, res=a.res, motion_blur=not a.no_blur)
W, H = (L.get("size") or [1080, 1920])[:2]; scene.render.resolution_x, scene.render.resolution_y = int(W), int(H)
if a.engine == "cycles":
    scene.render.engine = "CYCLES"; scene.cycles.samples = a.samples; scene.cycles.device = "GPU"
print("build %s (%s): %.1f s | materials %s | motion %s | highlights %s" % (a.place, preset, time.time() - t0, K["materials"], K["motion"], K["highlights"]))

if a.look:
    g = dict(bpy=bpy, scene=scene, K=K, M=M, LOOK=LOOK, LIGHTS=LIGHTS, R=R, lock2=lock2, ep=ep, place=a.place, preset=preset)
    exec(compile(open(a.look, encoding="utf-8").read(), a.look, "exec"), g); print("look pass:", a.look)

if a.save_blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ep, "out", "blender", "%s.blend" % a.place))

mine = K["frames"]
if a.frames:
    want = []
    for part in a.frames.split(","):
        if "-" in part: s, e = map(int, part.split("-")); want += list(range(s, e + 1))
        else: want.append(int(part))
    frames = [f for f in want if f in set(mine)]
    skipped = sorted(set(want) - set(frames))
    if skipped: print("not in place %s, skipped: %s" % (a.place, skipped[:20]))
else: frames = mine

log_p = os.path.join(out, "render_log.json"); log = json.load(open(log_p)) if os.path.exists(log_p) else {}
done = 0
for f in frames:
    p = os.path.join(out, "b_%05d.png" % f)
    if os.path.exists(p) and os.path.getsize(p) > 0: continue
    s = R.still(scene, p, f); done += 1; log[str(f)] = dict(place=a.place, preset=preset, sec=s)
    print("frame %d  %.1f s" % (f, s)); json.dump(log, open(log_p, "w"), indent=0)
print("RENDERED %d new frames of %s (%d asked) -> %s  total %.0f s" % (done, a.place, len(frames), out, time.time() - t0))
