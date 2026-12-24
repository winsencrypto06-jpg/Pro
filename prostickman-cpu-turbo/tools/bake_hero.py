"""bake_hero.py: mode A+ ("aset di Blender, jalan di three.js", the detailed way). Blender bakes its full materials ONTO a hero object
of the lock (unique UVs, so world-space camo, chips, rust streaks, dust and zimmerit land exactly where the Blender render has them),
plus ambient occlusion into the colour, a tangent normal map and a roughness map; then exports the hero as one GLB with those textures.
three.js loads it (tools/baked_hero_template.js) and draws it with MeshStandardMaterial.

    blender -b --factory-startup --python tools/bake_hero.py -- --ep <film> --place <place> --root tiger2 [--px 4096] [--preset day]
Output: <film>/baked_hero/<root>.glb + the PNGs + bake_log.json. Cycles CPU. One material group = one joined mesh = one texture set.
"""
import bpy, sys, os, json, argparse, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "templates"))
from blender_look import from_lock as FL, look as LOOK  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser(); ap.add_argument("--ep", required=True); ap.add_argument("--place", required=True); ap.add_argument("--root", required=True)
ap.add_argument("--light", action="store_true", help="REALISM 11m (2026-12-06): also bake the place's light (sun from lock.json lights.<place>.dir + sky fill, direct + indirect, soft shadows) into <atlas>_lit.png for a STATIC hero/room; baked_hero_template.js HERO.lit draws it")
ap.add_argument("--light-samples", type=int, default=64); ap.add_argument("--sun-energy", type=float, default=3.0); ap.add_argument("--sky-strength", type=float, default=.8)
ap.add_argument("--px", type=int, default=4096); ap.add_argument("--preset", default="day"); ap.add_argument("--ao-samples", type=int, default=24)
ap.add_argument("--keep-radius", type=float, default=0, help="drop meshes farther than this (m) from the hero before baking; 0 = keep all (2026-11-23: a 3400-mesh set ran Cycles out of memory)")
a = ap.parse_args(argv)
ep = os.path.abspath(a.ep); out = os.path.join(ep, "baked_hero"); os.makedirs(out, exist_ok=True); t0 = time.time(); log = {}
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
LOOK.set_materials_state(a.preset)
objs, rep = FL.import_set(sc, os.path.join(ep, "out", "lock"), a.place)
root = next((o for o in bpy.data.objects if o.name.split(".")[0] == a.root), None)
if root is None: sys.exit("no object named %s in the lock" % a.root)
hero = [o for o in root.children_recursive if o.type == "MESH"]
print("hero %s: %d meshes" % (a.root, len(hero)))
if a.keep_radius > 0:
    import mathutils
    c0 = root.matrix_world.translation; hs = set(hero); drop = []
    for o in list(bpy.data.objects):
        if o.type != "MESH" or o in hs: continue
        bc = o.matrix_world @ (sum((mathutils.Vector(v) for v in o.bound_box), mathutils.Vector()) / 8)
        if (bc - c0).length > a.keep_radius: drop.append(o)
    for o in drop: bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.users == 0: bpy.data.meshes.remove(m)
    print("keep-radius %.0f m: dropped %d far meshes" % (a.keep_radius, len(drop)))
cam = bpy.data.objects.new("bake_cam", bpy.data.cameras.new("bake_cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.location = root.matrix_world.translation + __import__("mathutils").Vector((0, -6, 2))   # near: no haze in the bake
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 1
SKIP = ("glass", "emissive", "flat")

# ONE ATLAS for the whole hero (2026-11-20: one bake per material group took over 2 hours on this CPU; one atlas = one bake per pass).
# Painted, metal and wood parts are joined into one mesh with several material slots; every slot's node tree gets an image node
# pointing at the SAME image, so each pass bakes once for all of them. Glass, lamps and flat decals keep their own simple material.
def join(objs, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.make_single_user(type="SELECTED_OBJECTS", object=True, obdata=True)   # 2026-11-22: shared meshes (one lathe on 9 cylinders) broke transform_apply
    if len(objs) > 1: bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active; ob.name = name
    for c in list(ob.constraints): ob.constraints.remove(c)
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return ob
skip = lambda o: (not o.material_slots) or o.material_slots[0].material is None or any(o.material_slots[0].material.name.startswith(k) for k in SKIP) or not o.material_slots[0].material.use_nodes
plain = [o for o in hero if skip(o)]; paint = [o for o in hero if not skip(o)]
made = []
if plain: made.append(join(plain, a.root + "_plain")); log[made[-1].name] = dict(parts=len(plain), baked=False)
ob = join(paint, a.root + "_atlas"); px = a.px
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.001, scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT")
mats = [s_.material for s_ in ob.material_slots if s_.material]
print("atlas: %d parts, %d materials, %d px" % (len(paint), len(mats), px))
_lit_done = []
def place_light():
    """sun + sky of the place as the three.js kit lights it (lock.json lights.<place>: dir in three.js axes, sun colour, si, amb, ai)."""
    if _lit_done: return
    from mathutils import Vector
    lk = os.path.join(ep, "out", "lock", "lock.json"); Lp = (json.load(open(lk, encoding="utf-8")).get("lights", {}) if os.path.exists(lk) else {}).get(a.place) or {}
    lin = lambda h: tuple((int(str(h).lstrip("#")[i:i + 2], 16) / 255.) ** 2.2 for i in (0, 2, 4)) if isinstance(h, str) and len(str(h).lstrip("#")) >= 6 else (1., 1., 1.)
    d = Lp.get("dir") or [.4, .8, .3]; bd = Vector((d[0], -d[2], d[1])).normalized()          # three.js (x, y, z) -> Blender (x, -z, y), pointing TO the sun
    ld = bpy.data.lights.new("bake_sun", "SUN"); ld.energy = a.sun_energy * (Lp.get("si", 2.0) / 2.0); ld.color = lin(Lp.get("sun", "#ffffff")); ld.angle = .02
    so = bpy.data.objects.new("bake_sun", ld); sc.collection.objects.link(so); so.rotation_euler = bd.to_track_quat("Z", "Y").to_euler()
    w = sc.world or bpy.data.worlds.new("bake_world"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get("Background")
    if bg: bg.inputs[0].default_value = (*lin(Lp.get("amb", "#9fb6ff")), 1.0); bg.inputs[1].default_value = a.sky_strength * Lp.get("ai", 1.0)
    print("bake light: sun %s energy %.2f, sky strength %.2f" % (tuple(round(x, 2) for x in bd), ld.energy, a.sky_strength * Lp.get("ai", 1.0))); _lit_done.append(1)
def bake(kind, **kw):
    img = bpy.data.images.new("%s_%s" % (ob.name, kind), px, px, alpha=False, float_buffer=False)
    if kind in ("nrm", "rough"): img.colorspace_settings.name = "Non-Color"
    nodes = []
    for m in mats:
        nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexImage"); n.image = img
        for x in nt.nodes: x.select = False
        n.select = True; nt.nodes.active = n; nodes.append((nt, n))
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True); bpy.context.view_layer.objects.active = ob
    tb = time.time(); bpy.ops.object.bake(margin=6, **kw)
    for nt, n in nodes: nt.nodes.remove(n)
    print("  pass %s %.0f s" % (kind, time.time() - tb)); return img
col = bake("col", type="DIFFUSE", pass_filter={"COLOR"})
sc.cycles.samples = a.ao_samples; ao = bake("ao", type="AO"); sc.cycles.samples = 1
lit = None
if a.light:   # REALISM 11m baked lighting: the same light the three.js place uses, baked once (no GPU cost per frame)
    place_light(); sc.cycles.samples = a.light_samples; lit = bake("lit", type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT", "COLOR"}); sc.cycles.samples = 1
nrm = bake("nrm", type="NORMAL", normal_space="TANGENT"); rough = bake("rough", type="ROUGHNESS"); metal = bake("metal", type="EMIT") if False else None
c = np.empty(px * px * 4, np.float32); col.pixels.foreach_get(c); o_ = np.empty(px * px * 4, np.float32); ao.pixels.foreach_get(o_)
c = c.reshape(-1, 4); occ = o_.reshape(-1, 4)[:, :1]; c[:, :3] *= (.35 + .65 * occ); col.pixels.foreach_set(c.ravel())
files = {}
for img, k in ((col, "col"), (nrm, "nrm"), (rough, "rough")) + (((lit, "lit"),) if lit else ()):
    p_ = os.path.join(out, "%s_%s.png" % (ob.name, k)); img.filepath_raw = p_; img.file_format = "PNG"; img.save(); files[k] = os.path.basename(p_)
m2 = bpy.data.materials.new(ob.name + "_baked"); m2.use_nodes = True; nt = m2.node_tree; b = nt.nodes["Principled BSDF"]; L = nt.links.new
def tex(img, sock):
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img; L(t.outputs[0], sock); return t
tex(col, b.inputs["Base Color"]); tex(rough, b.inputs["Roughness"]); nm = nt.nodes.new("ShaderNodeNormalMap"); tex(nrm, nm.inputs["Color"]); L(nm.outputs[0], b.inputs["Normal"]); b.inputs["Metallic"].default_value = .15
ob.data.materials.clear(); ob.data.materials.append(m2); made.append(ob); log[ob.name] = dict(parts=len(paint), materials=len(mats), px=px, files=files)

bpy.ops.object.select_all(action="DESELECT")
for ob in made: ob.select_set(True)
glb = os.path.join(out, a.root + ".glb")
bpy.ops.export_scene.gltf(filepath=glb, use_selection=True, export_format="GLB", export_image_format="AUTO", export_apply=True)
log["_total_sec"] = round(time.time() - t0, 1); json.dump(log, open(os.path.join(out, "bake_log.json"), "w"), indent=1)
print("BAKED HERO -> %s (%.1f MB) in %.0f s" % (glb, os.path.getsize(glb) / 1e6, time.time() - t0))
