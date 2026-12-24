# ricks_checker (Bundled inside `dibikingerak-pro`)

Self-contained Rick's Clips style & technical QA checker (60 fps calibrated, UTF-8 safe on Windows, with built-in `ink-blender` profile exemptions for 0–2 cut one-take workflows and non-English / Indonesian narration).

## Requirements
- Python 3.9+ and `ffmpeg` / `ffprobe` on `PATH`
- `pip install -r requirements.txt` (`numpy`, `scipy`, `pandas`, `Pillow`)
- Optional (`--profile strict --transcribe` only): `pip install openai-whisper`

See `CHECKER_GUIDE.md` for full usage instructions.
