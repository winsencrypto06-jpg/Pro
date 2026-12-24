# HANDOFF: dibikingerak-pro

Read at the start of every session together with DIBIKINGERAK_RULES.md and SKILL.md. Keep it under 80 lines. Newest first.

## 2026-12-09: `macet-hantu` V3–V5 Final Delivered (60 fps, 0 collisions, RHD + trapezoid window — DIBIKINGERAK_RULES 11q #6–7)
- **Realistic silhouettes & zero collisions:** Bus/truck use crisp beveled rectangular profiles (`subsurf=0`, never puffy/balloon!). Run automated 3D bounding-box collision audit across all frames (`0 COLLISIONS`, `>=0.70 m` gap) and isolate abstract explainers (domino/diagrams) in a dedicated 3D studio stage (`<= 2` cuts).
- **RHD driver logic & exact trapezoidal rolling windows:** Indonesian drivers stay locked in the right driver seat (`+X`) behind a 3-spoke steering wheel + steering column + binnacle across every frame (max `<=5 cm` lean, NEVER slide onto passenger seat). Build all side & power windows as exact 4-corner trapezoids matching pillar/roof/seal corners (never rectangular `BoxGeometry` poking past slanted A-pillars).
- **Pacing & contrast:** Speed up sluggish VO cleanly (`atempo=1.10`, pitch-preserved, scaled `words.json`); exaggerate visual contrast (packed bumper-to-bumper jam lane vs wide-open MC lane). Final V5: `1080x1920 60fps`, `65.80 s`, `LOOP PASS` (`seam 3.4`), `16/23` Rick's Clips metrics (`11/11` structure/audio patterns YES).

## 2026-12-08: `macet-hantu` (5x Realism Mode A+ 60 fps + `/ricks-clips-check` — DIBIKINGERAK_RULES 11p-11q)
- **VO standard (11p):** max creative, ekspresif, friendly, energik, tempo agak cepat; cek kredit ElevenLabs dulu.
- **Hollow 5x vehicles & buildings (11q):** loft + `subsurf=1` + end control loops (zero corner shrink/pillar gap), transparent glass (`opacity 0.22`) with visible characters in ALL vehicles, explicit-rotation side glass (never `add_strut`), `scene.fog` pushed (`140..640`) so skyscrapers keep crisp detail.
- **Face FX inside outline:** invert `char2d.mjs` `scale(FK)` (`1.3`/`1.2`) and draw `smooth(headPts(..., 99.2))` directly with `mix-blend-mode:multiply` (zero bleed outside outline, jet-black eyes/teeth).
- **Pipeline & QA:** always run `choreo.py` AFTER `film_plan.py bake`; audit `words.json` for crammed `<0.06s` hyphenated Whisper tokens; ACES brake lights `emissiveIntensity <= 1.65` pure red; warm sunlight balance (`R-B` inside `-42..+67`) + centered stereo (`corr >= 0.985`, `LRA ~2.4`, `-14 LUFS`); `loopBlend` returns all vehicle wobbles to Frame 0 (`seam 3.8 PASS`); 16-frame full-film contact sheet catches late-film bugs -> re-render affected chunks only!

## 2026-12-06: 60 fps + Three.js realism + max 2 cuts + Rubik subtitles (DIBIKINGERAK_RULES 11l-11o)
- Final render is now **60 fps** (`render_fps: 60` default in `render_gpu.mjs`, plan stays `"fps": 30`, previews may use `--fps 30`; mode B still 30).
- **Three.js realism** (`film.json` `realism` block): PBR (`MeshStandardMaterial` + `ctx.pbr.glass()` / `ctx.pbr.paint()` `MeshPhysicalMaterial`), HDR env (`hdr_env.mjs` -> PMREM -> `scene.environment`), `ACESFilmicToneMapping` + exposure, 4096 PCF shadows + `sun_follow` + 4x MSAA, and static baked lighting (`bake_hero.py --light` + `HERO.lit: true` + shadow catcher).
- **Camera cuts**: at most 2 in the whole film, fewer is better, 0 is best (`film_plan.py` hard gate).
- **Subtitles ON** (supersedes 11f no-caption): **Rubik Bold** (`templates/threejs_film/fonts/Rubik.ttf`), white, thin black outline (`outline: 0.12`), centred low (`y: 0.74`, `CAPTION_BAND 67-78%`), cover stays text-free.

## DEFAULT = mode A+ since 2026-11-20 (DIBIKINGERAK_RULES 11h); mode B (full Blender render, 11e) only on request

## State 2026-11-20 (skill created)
- Source: the user's Ricks Clips Animation Skill V1.1 release (3 zips: skill, character views, character sheets) merged into `~/.claude/skills/dibikingerak-pro/`. Original zips: `<DOWNLOADS>`.
- Change of pipeline: build in three.js, render the final in Blender (DIBIKINGERAK_RULES 11e, BLENDER_RENDER.md). New tools: `tools/blender_render.py` (Blender driver on `lock2.build`), `tools/blender_comp.py` (grade + overlay + audio).
- Bridge proven on `templates/film_example` (test folder `<WORKSPACE>\shorts\_ibs_bridge_test`, safe to delete).
- Installed on this PC: three.js kit `npm install` done (playwright 1.49.1 + its Chromium 1148). Blender 5.2.3 at `C:\Program Files\Blender Foundation\Blender 5.2\`. ffmpeg 9, Node 24, Python 3.15 with Pillow + numpy.
- Machine: Intel UHD 620, NO NVIDIA card (the release was tuned on an RTX 2070 SUPER). Blender final about 28 s per 1080x1920 frame at 16 samples; three.js preview about 1.1 s per frame.
- `install.py` is not used (it would install a second copy named ricks-clips-v1-1). `tools/refresh_installed_skill.py` was rewritten: it only rebuilds rule slices and checks the skill. The 16 department briefs in `agents/` are NOT installed as global agents.

## 2026-11-20 (later): Indonesian + no captions
- DIBIKINGERAK_RULES 11f: talk and make films in Bahasa Indonesia, NO captions anywhere. Kit (film.js, render.mjs, render_gpu.mjs) draws no captions unless `--captions`; backup of film.js in references/reports/.
- Sound library chosen: `<AUDIO_LIBRARY>/` (sfx: 50 Mixkit effects, music: 2 beds, copied from earlier shorts); placeholders filled.

## Still open
- Voice: the release uses Fish Audio (`%USERPROFILE%\.fish_api_key`, not set up). The user's FILM_PROMPT supplies their own voice file: use it as is, no trims (prompt rule).
- faster-whisper is blocked on this PC (memory: transformers.js Whisper via Playwright msedge + align.py) for `words.json`.
- Run on this PC 2026-11-20: `tools/check_views.mjs` PASS; `tools/frame_checks/check.mjs` works (on film_example: 1 FAIL in the demo itself). Not yet run: `templates/pieces/prove.mjs`.
- First real film on this skill: none yet.

## Token report
None yet (T9: run `python tools/token_report.py` at delivery and write the totals here).

## 2026-11-20 (later): Tiger II sample, new Blender materials
- `templates/blender_look/materials.py`: added `dirt` (was missing, fell back to matte), `desert_sand` (wind ripples), `track_steel`, and CUSTOM recipes `tiger_camo` / `tiger_zimmerit` (ambush camo in world space, chips, rust streaks, dust on the lower hull, zimmerit ridges). `from_lock.import_set` and `tools/bake_materials.py` use `M.CUSTOM`. Backups in references/reports/.
- Sample: `<WORKSPACE>\shorts\_sampel_tiger` (own Tiger II model, about 2,200 meshes; cast sheet `cast/sheets/tiger.mjs` = commander with toothbrush moustache; look file adds the turret number in Blender). Comparison images in `shorts\_sampel_render\TIGER2_*`.
- Measured on this PC with that set: mode B about 75 s per frame (24 samples), mode A about 3 s. Mode A loses most of the camo (2 m baked tile + toon light): B is the only mode that shows the material work.
- Mode A+ built and tested (BLENDER_RENDER.md): tools/bake_hero.py + tools/baked_hero_template.js + vendor/GLTFLoader.js (r165). Images: shorts\_sampel_render\TIGER3_*. Lesson: bake ONE atlas per hero, never one bake per material (2 h vs 3.5 min).

## 2026-11-29: ayam-jam-tiga (kit fixes & lessons) — kit fixes + lessons
- film.js exportSet: noExport honoured at any depth; one-off painted pictures (non-tiling maps: signs, clock faces, LED, posters) export as `mat:painted.<n>` and from_lock.import_set keeps them (before: all painted words/clocks vanished in Blender); a white base colour with a tiling colour map exports the map's mean colour (before: dirt/wood turned snow-white). Backups in references/reports/*_2026-11-28_*.
- render.mjs `--export-set-only` re-exports only sets/<place>.glb into an existing lock (cards take ~17 min).
- film.js transition kind `eye` (iris + pupil) for diving into a character's eye/body.
- OVERLAY: render it from a film copy with `"moods": []` — mood colour washes are animatic placeholders and otherwise land on the Blender final (white flash at frame 0 broke the loop seam).
- Loop seam: keep practical lights in the same state at the end as at frame 0 (re-light at the loop cut).
