# Cara Pasang dibikingerak.pro v2

1. **Taruh folder skill.** Ekstrak ZIP, lalu salin folder `dibikingerak-pro` ke folder skill agen AI-mu:
   - Claude Code (Windows): `C:\Users\<NAMA_USER>\.claude\skills\dibikingerak-pro`
   - Antigravity (Windows): `C:\Users\<NAMA_USER>\.gemini\config\skills\dibikingerak-pro`
   - Agen lain (Cursor/Codex/dll.): ikuti lokasi folder skill agenmu.
2. **Pasang paket three.js kit:**
   ```powershell
   cd <FOLDER_SKILL>\templates\threejs_film
   npm install
   npx playwright install chromium
   ```
3. **Pasang paket Python (termasuk untuk built-in Style Checker 60 fps):**
   ```powershell
   pip install pillow numpy scipy pandas
   ```
   *(Opsional: `pip install openai-whisper` hanya jika ingin menjalankan `--profile strict --transcribe` pada `tools/ricks_checker/`.)*
4. **Cek `ffmpeg`:** ketik `ffmpeg -version`. Jika gagal, pasang ffmpeg dan tambahkan ke `PATH`.
5. **Blender 5.x (opsional untuk bake/Rencana B):** unduh gratis dari blender.org (lokasi default `C:\Program Files\Blender Foundation\`).
6. **Folder musik & SFX:** siapkan folder milikmu sendiri, misalnya `D:\audio-library\sfx` dan `D:\audio-library\music`. Di file aturan tertulis `<AUDIO_LIBRARY>`; cukup beri tahu agen: *"AUDIO_LIBRARY = D:\audio-library"*.
7. **Suara (TTS):** siapkan API key layanan suara milikmu sendiri (atau rekam suaramu sendiri). Jangan pernah bagikan API key-mu.
8. **Cek kesiapan skill:**
   ```powershell
   python <FOLDER_SKILL>\tools\refresh_installed_skill.py
   ```
   Harus muncul `Skill checked, up to date`.
9. **Mulai produksi + Auto-QA Checker:** buka agen AI di folder kerjamu (misalnya `C:\Users\<NAMA_USER>\workspace`) lalu ketik:
   > Pakai skill dibikingerak-pro. Bikinin Short baru, pitch 3 cerita dulu.

Di file aturan, `<WORKSPACE>` = folder kerjamu; tiap proyek film disimpan di `<WORKSPACE>/shorts/<nama-film>/`. Setelah render 60 fps selesai, agen otomatis menjalankan `tools/ricks_checker/` (profil `ink-blender`: target 60 fps, pengecualian 0–2 cut & Bahasa Indonesia).
