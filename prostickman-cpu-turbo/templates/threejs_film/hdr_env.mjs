// hdr_env.mjs (kit 2026-12-06, DIBIKINGERAK_RULES 11m REALISM): an HDR environment map for the PBR surfaces.
// Reads a Radiance .hdr (RGBE, flat or run-length scanlines, e.g. a Poly Haven CC0 HDRI at 1k/2k), turns it into a PMREM cube so
// MeshStandardMaterial / MeshPhysicalMaterial get real reflections and image-based light (scene.environment). No loader from three's
// examples is needed (vendor/ has none); this file is the whole parser.
//   const env = await loadHDREnv(THREE, renderer, '/ep/hdri/sky_2k.hdr')   -> { env (PMREM texture), equirect (for a background), w, h }
// film.js calls it from film.json "realism": { "env_hdr": "hdri/<file>.hdr", "env_intensity": 1, "env_rotate": 0, "env_background": false }.

export function parseHDR(buf) {
  const u8 = new Uint8Array(buf); let p = 0;
  const line = () => { let s = ''; while (p < u8.length && u8[p] !== 10) s += String.fromCharCode(u8[p++]); p++; return s; };
  const magic = line(); if (!/^#\?(RADIANCE|RGBE)/.test(magic)) throw new Error('hdr_env: not a Radiance .hdr file');
  let fmt = '', l; while ((l = line()) !== '') { if (/^FORMAT=/.test(l)) fmt = l.slice(7); if (p >= u8.length) throw new Error('hdr_env: no header end'); }
  if (fmt && fmt !== '32-bit_rle_rgbe') throw new Error('hdr_env: only 32-bit_rle_rgbe is read, got ' + fmt);
  const m = /^-Y (\d+) \+X (\d+)$/.exec(line().trim()); if (!m) throw new Error('hdr_env: only "-Y h +X w" files are read');
  const h = +m[1], w = +m[2], rgbe = new Uint8Array(w * h * 4), row = new Uint8Array(w * 4);
  for (let y = 0; y < h; y++) {
    if (w >= 8 && w < 32768 && u8[p] === 2 && u8[p + 1] === 2 && !(u8[p + 2] & 128)) {           // new run-length scanline: 4 planes, each run-length coded
      if (((u8[p + 2] << 8) | u8[p + 3]) !== w) throw new Error('hdr_env: bad scanline width'); p += 4;
      for (let c = 0; c < 4; c++) { let x = 0; while (x < w) { let n = u8[p++];
        if (n > 128) { n -= 128; const v = u8[p++]; for (let i = 0; i < n; i++) row[(x++) * 4 + c] = v; }
        else { for (let i = 0; i < n; i++) row[(x++) * 4 + c] = u8[p++]; } } }
      rgbe.set(row, y * w * 4);
    } else { rgbe.set(u8.subarray(p, p + w * 4), y * w * 4); p += w * 4; }                          // flat scanline (old files, tiny widths)
  }
  const out = new Float32Array(w * h * 4);
  for (let i = 0; i < w * h; i++) { const e = rgbe[i * 4 + 3], k = e ? Math.pow(2, e - 136) : 0;      // 2^(e-128) / 256
    out[i * 4] = rgbe[i * 4] * k; out[i * 4 + 1] = rgbe[i * 4 + 1] * k; out[i * 4 + 2] = rgbe[i * 4 + 2] * k; out[i * 4 + 3] = 1; }
  return { w, h, data: out };
}

const CACHE = new Map();
export async function loadHDREnv(THREE, renderer, url) {
  if (CACHE.has(url)) return CACHE.get(url);
  const job = (async () => {
    const r = await fetch(url); if (!r.ok) throw new Error('hdr_env: cannot load ' + url);
    const { w, h, data } = parseHDR(await r.arrayBuffer());
    const half = new Uint16Array(data.length), RW = w * 4;   // half floats filter on every GPU (float32 needs an extension); rows flipped here, because .hdr rows run top to bottom (= RGBELoader's flipY)
    for (let y = 0; y < h; y++) { const src = y * RW, dst = (h - 1 - y) * RW; for (let i = 0; i < RW; i++) half[dst + i] = THREE.DataUtils.toHalfFloat(Math.min(data[src + i], 65000)); }
    const tex = new THREE.DataTexture(half, w, h, THREE.RGBAFormat, THREE.HalfFloatType);
    tex.colorSpace = THREE.LinearSRGBColorSpace; tex.mapping = THREE.EquirectangularReflectionMapping;
    tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.needsUpdate = true;
    const pm = new THREE.PMREMGenerator(renderer), env = pm.fromEquirectangular(tex).texture; pm.dispose();
    return { env, equirect: tex, w, h };
  })();
  CACHE.set(url, job); return job;
}
