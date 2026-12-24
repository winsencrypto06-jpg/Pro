# Changelog

## 2026-12-17 (bundled Rick's Clips Style Checker — DIBIKINGERAK_RULES 11w)
- Physically bundled the self-contained Rick's Clips Style Checker into `tools/ricks_checker/` (scripts, pattern registry, and ten-video reference tables; no separate skill needed).
- Calibrated animation rate (`New pictures per second` / `P076`) from 30 fps to **60 fps** (`37.4–60.0 /s`) and scaled `P078` held-frame runs (`>= 0.27 s`) to `source_fps` (`16` frames at 60 fps).
- Fixed Windows UTF-8 encoding across all checker scripts (`measure.py`, `compare.py`, `patterns.py`, `reference.py`, `transcribe.py`).
- Added `--profile ink-blender` (default) to exempt multi-cut/dissolve rules (matching `11n` 0–2 cut one-take) and English-only narration/WPM rules (matching `11f` Bahasa Indonesia / multilingual scripts) while strictly enforcing 20 active numerical checks, 14 active measured patterns, and visual inspection (`stills/`, `strips/`, `to_judge.md`). `--profile strict` remains available for full 10-video English comparison.

## 2026-12-06 (user update: 60 fps, realism, cuts, subtitles)
- 60 fps final (DIBIKINGERAK_RULES 11l): film.js renders fractional plan frames (camera + card positions interpolated, motion time continuous); `render_gpu.mjs` / `render.mjs` `--fps` (default `render_fps` 60) and `--range a-b` for the animatic. Plan stays 30 fps.
- Realism (11m): film.json `realism` block: ACES Filmic + exposure in the post pass and the renderer, HDR environment (`hdr_env.mjs`, RGBE parser -> PMREM -> scene.environment), 4096 shadow maps + sun_follow by default; `ctx.pbr.glass()` and `ctx.pbr.paint()` (MeshPhysicalMaterial transmission / clearcoat); `bake_hero.py --light` + `HERO.lit` baked lighting with a shadow catcher.
- At most 2 camera cuts per film (11n): new `film_plan.py` gate.
- Subtitles on (11o): Rubik Bold (fonts/Rubik.ttf, OFL), white, thin black outline, centred, baseline 74 %; `--no-captions` to switch off; caption band in film_plan moved to 67-78 %.
- Tested on templates/film_example (copy): 60 fps clip even/odd frame ratio 0.95, glass refraction and HDR reflections visible, plan 0 FAIL.

## V1.1 (2026-11-15)

### New
- The lean pipeline: one gate for the user (whole film rough board plus the hook moving), then Claude works alone to the final.
- Rule slices per helper (`rules/dept/`).
- A fresh helper for every fix round.
- Numbers before pictures.
- A token report for every film.
- The look kit kit3d:
  - PBR metal with the sky as reflection.
  - Real-size relief surfaces.
  - Painted storm skies with flash.
  - Kit trees.
  - Real lightning, `fx_bolt`.
  - Hero props built first.
- Face fixes and long-cloth fixes.
- First film on V1.1: 716M tokens instead of 1.66B. 8.9 hours of real work instead of 22.7 hours.

### Bug fixes
- `castkit` ignored `faceShadow`. Fixed.
- `costume_shade` darkened white drawn pixels. Fixed with `keep_drawn_light`.
- Legs are now drawn over long cloth in moves.
- GPU render is now the default (`render_gpu.mjs`).

### Known issue
- The storm sky goes black at a long lens.
