// LIGHTING_PRESETS.MJS (dibikingerak-pro Visual Upgrade V2, 2026-12-14)
// Curated cinema lighting + anti-pale color palette presets for Rencana A (Three.js PBR/HDR/Neutral/ACES).
// Designed to eliminate washed-out greys, flat overhead lighting, and chalky fog while keeping 2D character faces pure white.

export const CINEMA_PRESETS = {
  // 1. Siang Tropis Cerah — Vibrant Daylight (Default recommended for outdoor daytime)
  // Raking 3/4 warm-white sun, deep cerulean sky, warm terracotta ground bounce, crisp cool shadows, rich vibrance.
  tropical_day: {
    top: '#0f4fb8', mid: '#3a8ee6', hor: '#a8dcf8',
    sun: '#fff1d0', si: 3.85,
    amb: '#5a92e0', gnd: '#8a6244', ai: 0.54,
    dir: [-13, 10.5, 7],
    tint: '#fffdf8', card_gain: 1.0, card_fog: false,
    fog_near: 110, fog_far: 520, fog_col: '#9ed2f2',
    sun_disc: { color: '#fff6d6', glow: '#ffcf70', size: 1.0 },
    costume_shade: { amount: 0.42, start: 0.36, cool: 0.22, keep_drawn_light: true, smooth: 3 },
    realism: { tone: 'neutral', exposure: 1.02, env_intensity: 0.48 },
    post: {
      dof: 0.55, bloom: 0.65, bloom_thr: 1.05, dust: 0.75, dust_color: '#ffe4a8', vignette: 0.55, ao: 0.65,
      haze: { amount: 0.22, near: 42, far: 260, color: '#9ed4f5' },
      grade: { amount: 1.0, shadows: '#d8e4ff', highs: '#fff3d6', sat: 1.08, vibrance: 0.28, contrast: 0.16 },
    },
  },

  // 2. Sore Emas — Golden Hour Cinema
  // Low raking amber-gold sun, violet-cobalt upper sky, warm apricot horizon, rich teal-indigo shadows.
  golden_cinema: {
    top: '#243b7a', mid: '#8e6b8e', hor: '#ffad5e',
    sun: '#ffb357', si: 4.15,
    amb: '#6876c4', gnd: '#7a442a', ai: 0.48,
    dir: [-16, 5.2, 6.5],
    tint: '#fff6eb', card_gain: 1.0, card_fog: false,
    fog_near: 95, fog_far: 440, fog_col: '#f2a460',
    sun_disc: { color: '#ffe3a3', glow: '#ff8a2b', size: 1.45 },
    costume_shade: { amount: 0.48, start: 0.32, cool: 0.28, keep_drawn_light: true, smooth: 3 },
    realism: { tone: 'neutral', exposure: 1.0, env_intensity: 0.45 },
    post: {
      dof: 0.62, bloom: 0.85, bloom_thr: 0.92, bloom_wide: 0.25, dust: 1.0, dust_color: '#ffcc73', vignette: 0.68, ao: 0.68,
      haze: { amount: 0.28, near: 36, far: 220, color: '#f5a55d' },
      grade: { amount: 1.0, shadows: '#c8d6ff', highs: '#ffe6b8', sat: 1.10, vibrance: 0.30, contrast: 0.20 },
    },
  },

  // 3. Malam Kota Neon — Chiaroscuro Night
  // Deep midnight-indigo sky, crisp cool moonlight rim, high-contrast warm practical pools (streetlamps/shops).
  night_neon: {
    top: '#05091a', mid: '#0e1b42', hor: '#1d3166',
    sun: '#7aa4ff', si: 1.25,
    amb: '#2d468a', gnd: '#1e1b2c', ai: 0.55,
    dir: [10, 12, -6],
    tint: '#e8f0ff', card_gain: 1.0, card_fog: false,
    fog_near: 75, fog_far: 340, fog_col: '#14224a',
    costume_shade: { amount: 0.50, start: 0.32, cool: 0.32, keep_drawn_light: true, smooth: 3 },
    realism: { tone: 'aces', exposure: 1.02, env_intensity: 0.38 },
    post: {
      dof: 0.55, bloom: 0.72, bloom_thr: 1.18, bloom_wide: 0.22, dust: 0.65, dust_color: '#a8c8ff', vignette: 0.78, ao: 0.65,
      haze: { amount: 0.28, near: 28, far: 185, color: '#162552' },
      grade: { amount: 1.0, shadows: '#bfd4ff', highs: '#ffe4b8', sat: 1.10, vibrance: 0.22, contrast: 0.16 },
    },
  },

  // 4. Pagi Segar — Crisp Morning
  // Soft peach-gold low sun, bright turquoise-blue zenith, clean airy shadows, cheerful fresh palette.
  morning_fresh: {
    top: '#1b6cc9', mid: '#5eb0f0', hor: '#ffe1b8',
    sun: '#ffe8bd', si: 3.45,
    amb: '#6ea8e8', gnd: '#8c6d52', ai: 0.56,
    dir: [14, 7.5, 6],
    tint: '#fffdf7', card_gain: 1.0, card_fog: false,
    fog_near: 105, fog_far: 480, fog_col: '#cde2f2',
    sun_disc: { color: '#fff3cc', glow: '#ffc278', size: 1.15 },
    costume_shade: { amount: 0.40, start: 0.38, cool: 0.18, keep_drawn_light: true, smooth: 3 },
    realism: { tone: 'neutral', exposure: 1.02, env_intensity: 0.50 },
    post: {
      dof: 0.55, bloom: 0.70, bloom_thr: 1.0, dust: 0.85, dust_color: '#ffe8b8', vignette: 0.50, ao: 0.60,
      haze: { amount: 0.24, near: 40, far: 240, color: '#d8e8f5' },
      grade: { amount: 1.0, shadows: '#dce8ff', highs: '#fff0d4', sat: 1.06, vibrance: 0.26, contrast: 0.14 },
    },
  },

  // 5. Indoor Hangat — Warm Interior / Cafe / Workshop
  // Directional warm window/ceiling key, cool ambient fill in corners, rich cozy tones without mud.
  warm_indoor: {
    top: '#1f1916', mid: '#3b2e26', hor: '#5e4838',
    sun: '#ffd79a', si: 2.95,
    amb: '#6e7da8', gnd: '#6b4932', ai: 0.52,
    dir: [-8, 10, 6],
    tint: '#fffaf2', card_gain: 1.0, card_fog: false,
    fog_near: 80, fog_far: 320, fog_col: '#3b2d24',
    costume_shade: { amount: 0.44, start: 0.35, cool: 0.20, keep_drawn_light: true, smooth: 3 },
    realism: { tone: 'neutral', exposure: 1.02, env_intensity: 0.42 },
    post: {
      dof: 0.60, bloom: 0.75, bloom_thr: 0.95, bloom_wide: 0.20, dust: 0.90, dust_color: '#ffd996', vignette: 0.72, ao: 0.74,
      grade: { amount: 1.0, shadows: '#ccd8f5', highs: '#ffe8c2', sat: 1.08, vibrance: 0.24, contrast: 0.18 },
    },
  },
};
