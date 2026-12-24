# Blender final render (dibikingerak-pro)

Rule: DIBIKINGERAK_RULES.md section 11e. The film is **built in three.js** and **rendered in Blender**. This page is the how-to.

## Who does what
| Step | Tool | Output |
|---|---|---|
| Sets, cast, acting, camera, picture plan | three.js kit, `film.json`, `tools/film_plan.py check` | `out/plan/*_baked.json` |
| Rough board, hook moving, rough film, fix rounds | `templates/threejs_film/render_gpu.mjs` (previews only) | stills, `animatic.mp4` |
| Frame checks | `node tools/frame_checks/check.mjs <film.json>` | 0 FAIL before the lock |
| Lock | `node render.mjs <film.json> --export-lock` | `out/lock/` (sets .glb, cards, motion, highlights, lights) |
| Drawn layer (drawn fx, glints; no captions, 11f) | `node render.mjs <film.json> --overlay --scale 1` | `out/overlay/o_#####.png` |
| Look pass per place | `<film>/look/<place>_look.py` (exec'd by the driver) | real models, materials, lights, air, DOF |
| Final frames | `tools/blender_render.py` inside Blender, one place per call | `out/blender/raw/b_#####.png` |
| Grade + overlay + audio | `python tools/blender_comp.py --ep <film>` | `out/final_blender.mp4` |

## Commands (PowerShell, from the skill folder)
Skill folder: `~/.claude/skills/dibikingerak-pro`. Blender: `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`.

```powershell
cd "$env:USERPROFILE\.claude\skills\dibikingerak-pro\templates\threejs_film"
node render.mjs <WORKSPACE>\shorts\<film>\film.json --export-lock
node render.mjs <WORKSPACE>\shorts\<film>\film.json --overlay --scale 1
```

Look test (3 stills, half size) for one place:

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python "$env:USERPROFILE\.claude\skills\dibikingerak-pro\tools\blender_render.py" -- --ep <WORKSPACE>\shorts\<film> --place <place> --frames 0,90,180 --res 50 --out <WORKSPACE>\shorts\<film>\out\blender\look_test --look <WORKSPACE>\shorts\<film>\look\<place>_look.py
```

Final frames for one place (run in the background; resumable, re-run to continue):

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python "$env:USERPROFILE\.claude\skills\dibikingerak-pro\tools\blender_render.py" -- --ep <WORKSPACE>\shorts\<film> --place <place> --samples 24 --look <WORKSPACE>\shorts\<film>\look\<place>_look.py
```

Finish:

```powershell
python "$env:USERPROFILE\.claude\skills\dibikingerak-pro\tools\blender_comp.py" --ep <WORKSPACE>\shorts\<film> --audio <WORKSPACE>\shorts\<film>\sound\mix.wav
```

Driver options: `--frames a-b | a,b,c`, `--preset day|morning|golden|night|interior` (default: the place's light in lock.json), `--samples`, `--res` (percent), `--out`, `--no-blur`, `--save-blend` (writes `out/blender/<place>.blend` to inspect), `--engine cycles` (hero still only).
Comp options: `--frames a-b`, `--no-grade`, `--no-overlay`, `--vig`, `--redo`, `--audio`, `--mp4`, `--no-mp4`.

## Option B on the cloud
Not included in this package. Render Rencana B locally on this PC (above), or use Rencana A (default 60 fps).

## A look file
`<film>/look/<place>_look.py` runs after `lock2.build()` with these names in scope: `bpy`, `scene`, `K` (camera, cards, set, by_id, materials, frames, ranges, keep_clear, lock, lights), `M` (materials), `LOOK`, `LIGHTS`, `R`, `lock2`, `ep`, `place`, `preset`.

```python
# example: soften the background like the three.js lens, add a warm practical, swap a library material
cam = K["camera"].data; cam.dof.aperture_fstop = 2.8          # close-ups only; wides stay sharp
lamp = LIGHTS.practical(scene, (2.0, 4.5, 2.6), (1.0, .72, .45), 60) if hasattr(LIGHTS, "practical") else None
for o in K["set"]:
    if o.name.startswith("wall"):
        for s in o.material_slots: s.material = M.get("plaster", color=(186, 40, 38))
```
Never move the camera, a card or a set part here; that is a three.js change and a new lock.

## Checks before the user sees Blender frames
1. Side-by-side per place (three.js left, Blender right) on the look-test stills: brightness, light direction, every prop, word, glow and colour the three.js frame has (BLENDER NEVER WEAKER, BLENDER KEEPS THE CODED LIGHT).
2. On `final_blender.mp4`: the 16-frame contact sheet, 8 random full-size frames, and `python tools/check_film.py out/final_blender.mp4 --film film.json`.
3. Faces stay white, cards never blurred or squashed, and NO caption or subtitle anywhere (11f).

## Bridge test (2026-11-20)
`templates/film_example` on this PC: plan check 0 FAIL / 1 WARN, three.js frame 1.1 s (Intel UHD 620 via ANGLE), lock 12 MB, Blender 5.2.3 EEVEE 16 samples 1080x1920: first frame 98 s (shader compile), next 28 s; grade + overlay composite works. What the lock does not carry (owed by the look pass): three.js DOF softness, particle layers, decals and painted canvas faces, held 3D props, window glass tint, painted sky details.

## Fast mode A (option, not the default): Blender makes the materials, three.js renders
Measured 2026-11-20 on film_example frame 200 (samples in `<WORKSPACE>\shorts\_sampel_render\`):
| | A: Blender assets, three.js render | B: three.js build, Blender render (default, 11e) |
|---|---|---|
| per frame (1080x1920, this PC) | about 1.7 s | about 28 s |
| 100 s film (3000 frames) | about 1.5 h (+ about 1 min bake per place) | about 23 h |
| looks | Blender's procedural patterns (cobbles, plaster, wear, grain) as baked colour + normal maps, three.js toon light | real raytraced shadows, reflections, bounce light, deeper relief |
How: `blender -b --factory-startup --python tools/bake_materials.py -- --ep <film> --place <place>` writes `<film>/baked/` (colour + normal map per library material); copy `tools/baked_set_template.js` to `<film>/sets/<place>.js` with `BASE_SET` pointing at the place's real set; then render with `render_gpu.mjs` as usual. Limits: a 2 m tile repeats (seams can show on big flat walls), boxes use world box projection, glass, lamps, foliage and water are not baked.

### Always run bakes through tools/run_bake.py (2026-11-23)
`python tools/run_bake.py hero --limit-min 20 -- --ep <film> --place <place> --root <group> [--keep-radius 14]` or `python tools/run_bake.py materials --limit-min 20 -- --ep <film> --place <place>`. It refuses to start while another Blender runs, logs unbuffered to `<film>/_bake_logs/`, prints a heartbeat every minute, stops Blender at the limit, deletes a half-written output and writes `<film>/bake_status.json`. On a timeout or failure it prints FALLBACK and the render goes on: `baked_set_template.js` keeps the procedural materials when `baked.json` is missing, `baked_hero_template.js` keeps the kit hero model when the GLB is missing. Why: on Pesawat Kain a hero bake hung for 3 hours on this CPU-only PC and the whole night waited for it. A bake is done ONCE per object (never per frame); every frame is rendered by three.js.

## Mode A+ (option): Blender bakes ONTO the hero model, three.js renders it (tested 2026-11-20, Tiger II sample)
`blender -b --factory-startup --python tools/bake_hero.py -- --ep <film> --place <place> --root <hero group name> [--px 4096] [--ao-samples 12]` joins the hero's painted parts into ONE atlas (smart UV) and bakes colour x AO, tangent normal and roughness once each (Tiger II: 1,659 parts, 34 materials, 3.5 min on this CPU; one bake per material group took over 2 hours: never do that), exports `<film>/baked_hero/<root>.glb`. Copy `tools/baked_hero_template.js` to `<film>/sets/<place>.js` (BASE_SET = the real set, HERO = group name + glb): it hides the kit model, loads the GLB (vendor/GLTFLoader.js r165), puts the other surfaces on baked tiling textures as MeshStandardMaterial and adds a sky/sand hemisphere fill. Measured: about 1 s per frame after load. Looks close to B on the hero (camo, zimmerit, chips, rust); still behind B on shadows inside the running gear, metal reflections and soft light. A moving hero part (turret turning) needs its own atlas object per moving part (not built yet).
