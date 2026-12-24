# Visual Benchmark V2 — Acuan Resmi Kualitas `dibikingerak-pro` (User Lock 2026-12-14)

> **WAJIB SETARA ATAU MELAMPAUI ACUAN INI** di setiap produksi baru (kecuali user meminta revisi/gaya khusus).

## 1. File Gambar Acuan di Folder Ini
- **`REF_RENCANA_A_FULL_THREEJS.png`** — **Acuan Utama Rencana A (Default — Full Three.js WebGL2 + Aset/Bake Blender)**
- **`REF_RENCANA_B_BLENDER_CYCLES.png`** — **Acuan Utama Rencana B (Full Blender Cycles / EEVEE Next Raytracing — Siang Cerah Bersinar Anti-Overexposure)**
- **`REF_PRESET_1_TROPICAL_DAY.png`**, **`REF_PRESET_2_GOLDEN_CINEMA.png`**, **`REF_PRESET_3_NIGHT_NEON.png`** — **Acuan Preset Palet Warna & Cahaya (`lighting_presets.mjs`)**

## 2. Resep Wajib Rencana A (Full Three.js — `world_realism_kit.mjs` + `lighting_presets.mjs`)
1. **Aset Photogrammetry Asli (DILARANG Low Poly untuk Scene Realistis):**
   - Gunakan model photogrammetry CC0 Poly Haven yang sudah dioptimasi di Blender (`library/pbr_starter_v2/glb/` atau unduh baru sesuai tema, decimate ringan agar aman di Intel UHD 620).
   - Minimal 3 spesies pohon/tanaman organik berbeda (tidak boleh pohon kerucut monoton atau pohon bola).
2. **Langit Hidup Berawan 2K (0% Langit Polos):**
   - Muat HDRI awan 2K (`cloudy_day_2k.hdr` atau HDRI cuaca sesuai cerita) sebagai `scene.environment` (`env_intensity: 0.85–0.95`) **DAN** `scene.background` (`env_background: true`), rotasi (`env_rotate`) agar awan kumulus mengisi langit di sela pohon/bangunan.
3. **Material PBR 2K + Weathering Fisik (Doff di Cat, Silau Nyata di Logam, Rapuh di Kayu):**
   - **Cat/Bodi Kendaraan & Bangunan:** tekstur 2K PBR + `injectWeatheringShader()` untuk **warna doff/matte (`roughness 0.56–0.86`, `metalness <= 0.18`)**, garis sambungan panel/las, dan **cipratan lumpur/kotoran otomatis di bagian bawah**.
   - **Logam Telanjang (laras, baut, kabel derek, velg, rel):** `metal_plate_02` 2K (`metalness: 0.90–0.95`, `roughness: 0.22–0.36`, `envMapIntensity: 1.5+`) agar memantulkan langit & silau matahari.
   - **Penyok Fisik (*Dents*) & Kerusakan:** sculpt lekukan lokal di Blender sebelum ekspor GLB (bukan kubus mulus).
   - **Kayu Rapuh/Lapuk:** `brown_planks_09` 2K (`normalScale: 1.5+`, `roughness: 0.92`) + model peti kayu photogrammetry (`wood_crate.glb`).
   - **Tanah/Kerikil/Aspal Anti-Silau:** `antiGlitter: true` (`roughness: 0.95–0.96`, `envMapIntensity: 0.20–0.22`) untuk permukaan kering + transisi gelap basah (`roughness: 0.16–0.18`) tepat di tepi genangan air.
4. **Air Pantulan Cermin Real-Time (`createPlanarMirrorWater`):**
   - Gunakan Planar Mirror `WebGLRenderTarget` + riak normal map + Fresnel + kilau matahari sehingga genangan air, sungai, atau jalan basah **memantulkan karakter 2D, objek hero, percikan, pohon, dan awan secara nyata di Three.js**.
5. **Percikan Api/Logam & Cahaya Praktis (`createSparkBurst`):**
   - Pasang sprite inti + garis percikan aditif + `PointLight` oranye hangat agar logam di sekitar titik benturan/penyok benar-benar menyala dan ikut terpantul di air.
6. **Cahaya Cerah Bersinar Tanpa Overexposure & Karakter 2D Tajam:**
   - Matahari miring 3/4 (`si: 3.8–4.4`, `#fff4da`, `shadow_px: 4096`, `sun_follow: true`), `Neutral` tone mapping (`exposure: 1.02–1.08`), `ao: 0.65–0.74`, `bloom: 0.72–0.78` (`bloom_thr: 0.96–1.02`), `dof: 0.15–0.35`, `vibrance: 0.24–0.28`.
   - Karakter 2D vector puppet tetap `toneMapped: false` + `layers.enable(1)` sehingga wajah putih bersih & warna kostum doff tajam menyatu di dunia 3D photoreal.

## 3. Pustaka Starter Siap Pakai (`library/pbr_starter_v2/`)
- **HDRI:** `hdri/cloudy_day_2k.hdr`
- **Tekstur PBR 2K (Diffuse + Rough + nor_gl + AO):** `green_metal_rust`, `metal_plate_02`, `rust_coarse_01`, `brown_planks_09`, `brown_mud_rocks_01`, `brick_moss_001`
- **GLB Photogrammetry Optimal:** `tree_oak.glb`, `tree_broad.glb`, `tree_fir.glb`, `dead_log.glb`, `wood_crate.glb`, `boulder.glb`, `grass.glb`, `ww2_tank_hero.glb`
