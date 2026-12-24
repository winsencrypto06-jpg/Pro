"""bake_materials.py: Blender makes the MATERIALS, three.js shows them in real time (option "aset di Blender, jalan di three.js").

Runs inside Blender. For every library material a place's lock uses (mat:<tag>[.<hex>] in out/lock/sets/<place>.glb), it bakes
a 2 x 2 m tile of the Blender library material (templates/blender_look/materials.py) into:
    <out>/<tag>_<hex>_col.png   colour (the procedural pattern: cobbles, plaster, grain, wear)
    <out>/<tag>_<hex>_nrm.png   tangent-space normal map (the bump relief)
and writes <out>/baked.json { "<tag>_<hex>": {col, nrm, tile_m} }. The three.js set override applies them
(tools/baked_set_template.js). Cycles CPU, 1 sample per pass, 1024 px: a few seconds per material.

    blender -b --factory-startup --python tools/bake_materials.py -- --ep <film> --place <place> [--px 1024] [--out <film>/baked]
"""
import bpy, sys, os, json, argparse, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "templates"))
from blender_look import materials as M, from_lock as FL  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--ep", required=True); ap.add_argument("--place", required=True)
ap.add_argument("--px", type=int, default=1024); ap.add_argument("--out", default=None); ap.add_argument("--tile", type=float, default=2.0); ap.add_argument("--want", default=None)   # 2026-11-23: JSON list of "tag_hex" keys (no lock GLB needed)
a = ap.parse_args(argv)
ep = os.path.abspath(a.ep); out = os.path.abspath(a.out or os.path.join(ep, "baked")); os.makedirs(out, exist_ok=True)
SKIP = {"glass", "emissive_lamp", "flat", "matte", "foliage", "water"}

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
if not a.want: bpy.ops.import_scene.gltf(filepath=os.path.join(ep, "out", "lock", "sets", a.place + ".glb"))
want = {}
if a.want:
    for key in json.load(open(a.want)):
        tag, hx = key.rsplit("_", 1); tag = FL.ALIAS.get(tag, tag)
        if tag in SKIP or (tag not in M.LIB and tag not in getattr(M, "CUSTOM", {})): continue
        want["%s_%s" % (tag, hx)] = (tag, tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4)))
for m in ([] if a.want else bpy.data.materials):
    if not m.name.startswith("mat:") or not m.use_nodes: continue
    tag = FL.ALIAS.get(m.name.split(".")[0][4:], m.name.split(".")[0][4:])
    p = m.node_tree.nodes.get("Principled BSDF")
    if tag in SKIP or (tag not in M.LIB and tag not in getattr(M, "CUSTOM", {})) or not p: continue
    rgb = tuple(int(round(255 * (v ** (1 / 2.2)))) for v in p.inputs["Base Color"].default_value[:3])
    hx = "%02x%02x%02x" % rgb
    if len(m.name.split(".")) > 1 and len(m.name.split(".")[1]) == 6: hx = m.name.split(".")[1]; rgb = tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4))
    want["%s_%s" % (tag, hx)] = (tag, rgb)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)

sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 1
bpy.ops.mesh.primitive_plane_add(size=a.tile, location=(0, 0, 1.6)); pl = bpy.context.active_object   # 1.6 m up: world-position recipes (armour dust) bake the clean upper paint
man = {}; t0 = time.time()
for key, (tag, rgb) in sorted(want.items()):
    mat = M.CUSTOM[tag](rgb) if tag in getattr(M, "CUSTOM", {}) else M.get(tag, color=rgb); pl.data.materials.clear(); pl.data.materials.append(mat); nt = mat.node_tree
    for kind in ("col", "nrm"):
        img = bpy.data.images.new("%s_%s" % (key, kind), a.px, a.px, alpha=False, float_buffer=False)
        if kind == "nrm": img.colorspace_settings.name = "Non-Color"
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = img
        for x in nt.nodes: x.select = False
        n.select = True; nt.nodes.active = n
        bpy.context.view_layer.objects.active = pl; pl.select_set(True)
        if kind == "col": bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=0)
        else: bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", margin=0)
        p = os.path.join(out, "%s_%s.png" % (key, kind)); img.filepath_raw = p; img.file_format = "PNG"; img.save(); nt.nodes.remove(n)
    man[key] = dict(col="%s_col.png" % key, nrm="%s_nrm.png" % key, tile_m=a.tile, tag=tag, rgb=list(rgb))
    print("baked %s  (%.0f s)" % (key, time.time() - t0))
json.dump(man, open(os.path.join(out, "baked.json"), "w"), indent=1)
print("BAKED %d materials -> %s in %.0f s" % (len(man), out, time.time() - t0))
