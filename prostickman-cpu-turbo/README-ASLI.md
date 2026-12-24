# dibikingerak.pro v2

Skill AI versi lengkap untuk bikin **Shorts kartun 3D vertikal (1080×1920, 60 fps)** dari ide sampai MP4 jadi — sudah termasuk **Rick's Clips Style Checker bawaan (`tools/ricks_checker/`)** yang otomatis mengecek kualitas video final di akhir produksi.

## Apa saja yang ada di paket ini
- **Alur lengkap end-to-end:** pitch 3 ide cerita nyata, naskah Bahasa Indonesia, rencana gambar, preview karakter & storyboard kasar (kamu ACC dulu), lalu agen kerja sampai render final 60 fps.
- **Standar Visual V2 (Three.js + Bake Blender — Rencana A default):** material PBR 2K (`library/pbr_starter_v2/`), langit HDRI berawan 2K, preset cahaya sinematik (`lighting_presets.mjs`), tone mapping Neutral PBR / ACES, bayangan tajam 4096px, Planar Mirror Water, serta baked lighting Blender untuk set statis.
- **Pustaka 302 Karakter Unik & Micro-Acting:** karakter 2D vector-puppet dengan 301 sepatu unik, warna doff pekat, jalan kaki manusia kanan-kiri, gestur bicara/mendengar/bereaksi, lirikan mata ke kamera, dan lip-sync suara.
- **Kamera sinematik & micro-motion dunia:** maksimal 2 cut per film (target 0 cut / one-take), kamera tidak pernah diam > 1 detik, pohon/rumput bergoyang angin otomatis, dan seamless loop.
- **Final halus 60 fps + Subtitle otomatis:** font Rubik Bold putih, outline hitam tipis, tengah bawah (`74%`).
- **Built-in Rick's Clips Style Checker (`tools/ricks_checker/`):** otomatis mengukur video final 60 fps pada 20 metrik aktif (gerak kamera, kecepatan, zoom, cahaya, warna, detail, ketajaman, 60 fps smoothness `37.4–60.0 /s`, broadcast audio `-14 LUFS`), 13 pola terukur aktif, dan inspeksi visual `stills/` + `strips/` — sudah disesuaikan dengan **pengecualian aturan 0–2 cut & Bahasa Indonesia** (mode ketat `--profile strict` juga tersedia).
- **Opsi Rencana B (opsional):** render penuh di Blender lokal (EEVEE/Cycles) bila diinginkan.
- **Setelah final:** agen menyiapkan judul hook, 3 tagar trending, dan cover 1080×1920 tanpa teks. Email hanya dikirim bila kamu mengetik `kirim`.
- **Contoh film lengkap:** kode + dokumen contoh di `examples/lightning-spear/`.

## Yang kamu perlukan
- Agen AI coding yang mendukung skill (Claude Code, Antigravity, Cursor, Codex, dll.).
- PC Windows (GPU apa saja bisa; NVIDIA jauh lebih cepat).
- Node.js 18+, Python 3.11+, `ffmpeg` (+ `ffprobe`), dan Blender 5.x (opsional untuk bake/Rencana B).
- Paket Python: `pip install pillow numpy scipy pandas`.
- API key layanan suara (TTS) **milikmu sendiri**, atau rekam suaramu sendiri.
- Folder musik dan SFX milikmu sendiri (bebas royalti).

## Tidak termasuk
- Video/frame milik kreator lain (berhak cipta).
- Musik dan SFX (bawa sendiri).
- Aset BlenderKit (berlisensi per akun).
- Setup render cloud / GPU jarak jauh (tidak termasuk, butuh setup sendiri).

## Mulai
1. Baca `INSTALL.md`.
2. Buka agen AI di folder project-mu, lalu ketik:
   > Pakai skill dibikingerak-pro. Bikinin Short baru, pitch 3 cerita dulu.

Catatan: di beberapa file aturan internal, **"CB" = kamu**, pemilik skill yang memberi arahan ke agen.

Lisensi: `LICENSE.txt` — Copyright (c) 2026 @dibikingerak.
