# Built-in Rick's Clips Style Checker (`tools/ricks_checker/`)

Bundled quality & style verifier inside **`dibikingerak-pro`**. It measures any rendered vertical Short (9:16, **60 fps target**) against the reverse-engineered benchmark of ten Rick's Clips Shorts (13,852 frames, 164 shots, 183 style patterns) and reports what matches and what differs most.

## Quick Run (Default `ink-blender` Profile)

Run from the film folder (writes output to `gauge-<name>` next to your video, never inside `tools/ricks_checker/`):

```powershell
python <SKILL_DIR>/tools/ricks_checker/scripts/measure.py <video.mp4> --out gauge-final
python <SKILL_DIR>/tools/ricks_checker/scripts/compare.py gauge-final
```

- **Default `--profile ink-blender`** (recommended for all `dibikingerak-pro` productions):
  - **60 fps target:** `New pictures per second` (`P076`) expects **`37.4–60.0 /s`** (catches 30 fps or duplicated/held frames while passing smooth native 60 fps motion), and `P078` scales its ≥ 0.27 s held-frame run threshold to `source_fps` (`16` consecutive frames at 60 fps).
  - **Camera-cut exception (0–2 cut / one-take rule):** exempts `Shot length`, `Shots per minute`, `Dissolves among transitions`, `Dissolve length`, measured patterns `P023, P024, P030, P031, P037, P038, P078, P136`, and 13 multi-cut/dissolve visual patterns (`P039, P040, P043, P044, P054, P055, P056, P060, P092, P121, P139, P165, P168`).
  - **Language exception (Indonesian / multilingual narration):** exempts English-specific ASR/script rules (`P001, P003, P004, P007, P010, P013, P015, P017, P133`, plus the 16 transcript patterns in `to_judge.md`, and checks `P002, P141, P142` purely on audio-signal & visual/camera metrics). No `openai-whisper` install required!
  - **Strictly enforced:**
    - **20 active numerical checks:** camera motion share (`92–100%`), camera speed (`12.0–41.4 % width/s`), zoom/push-in rate (`5.15–15.93 %/s`), lighting (brightness, shadows, highlights, contrast, in-shot luma IQR), colour (saturation, colourfulness, green/magenta tint, warm/cool balance, warm/green/blue hue shares), fine detail, sharpness, **60 fps update rate (`37.4–60.0 /s`)**, and broadcast loudness (`-15.6..-14.0 LUFS`, `1.6–3.5 LU`).
    - **13 active measured patterns:** `P002, P025, P027, P029, P041, P076, P114, P125, P126, P127, P128, P141, P142`.
    - **101 active visual patterns** in `to_judge.md` (judged from `stills/` and `strips/`) + 3 contextual patterns + 11 sound-by-ear checks passed to the maker.

## Strict Mode (Optional — Full Original English 10-Video Benchmark)

If you want to evaluate all 24 numerical checks and all 30 measured patterns (including multi-cut/dissolve editing and English script pace via `openai-whisper`):

```powershell
python <SKILL_DIR>/tools/ricks_checker/scripts/measure.py <video.mp4> --out gauge-strict --transcribe --language en
python <SKILL_DIR>/tools/ricks_checker/scripts/compare.py gauge-strict --profile strict
```

## Review Workflow After `compare.py`

1. Read `gauge-final/report.md`: check **In words**, **Differences, biggest first**, **Shots outside 90 % of their shots**, and **Patterns**.
2. Inspect `gauge-final/stills/` (middle frame of each shot) and `gauge-final/strips/` (8 fps contact strips) against `gauge-final/to_judge.md` — numbers alone never see drawing craft, outline quality, PBR realism, or staging bugs.
3. Summarize measured vs. visual findings cleanly for the user (and fix any severe visual/camera/audio/60fps issues before handing off the final video). Do not invent a single combined percentage score.
4. Delete `gauge-final/` during post-approval cleanup along with temporary frame folders.
