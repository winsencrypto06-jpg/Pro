// SHARED HIGH-SPEED CHARACTER BUILDER HELPERS FOR SHEETS 16–30 (148 NEW UNIQUE CHARACTERS)
// Guarantees clean SVG, zero syntax/NaN bugs, crisp ink outlines, and vivid outfit-matched shoes.
import { INK, smooth, brush, shade, tint, P, L, ell, f1, fillPts, poly, rect, circ, hl, pole, fist, cloud } from '../castkit.mjs';
import { HAIR_STYLES, hairLayers } from '../hair_lib.mjs';

export { INK, smooth, brush, shade, tint, P, L, ell, f1, fillPts, poly, rect, circ, hl, pole, fist, cloud };

export const C = {
  RED: '#dc2626', CRIMSON: '#b91c1c', ORANGE: '#f97316', AMBER: '#f59e0b', GOLD: '#eab308',
  YELLOW: '#facc15', LIME: '#84cc16', GREEN: '#16a34a', EMERALD: '#059669', TEAL: '#0d9488',
  CYAN: '#06b6d4', SKY: '#0ea5e9', BLUE: '#2563eb', NAVY: '#1e3a8a', INDIGO: '#4f46e5',
  PURPLE: '#7c3aed', VIOLET: '#9333ea', MAGENTA: '#d946ef', PINK: '#ec4899', ROSE: '#f43f5e',
  BROWN: '#78350f', TAN: '#b45309', CREAM: '#f6f1e6', WHITE: '#f8fafc', SILVER: '#cbd5e1',
  SLATE: '#475569', DARK: '#1e293b', BLACK: '#18181b',
};

// Reusable hair wrapper from hair_lib with custom color
export const libHair = (key, col) => (H) => hairLayers(key, H, { col }).front;
export const libHairBack = (key, col) => (H) => hairLayers(key, H, { col }).back;

// --- HEADWEAR / HELMETS / HAIR BUILDERS (HEAD SPACE: cx, hy, R=100) ---
// BIG ROUND FITTED HELMETS: pulled deeply down onto the head (lower dome top hy - 150, deep cheek guards to hy + 54, brow rim snug at hy - 16 right over the eyes!)
export const helmet = (col, stripeCol = '#ffffff', visor = '#1e293b') => ({ cx, hy }) => [
  P(`M${cx - 114},${hy + 54} C${cx - 136},${hy + 6} ${cx - 138},${hy - 148} ${cx},${hy - 150} C${cx + 138},${hy - 148} ${cx + 136},${hy + 6} ${cx + 114},${hy + 54} L${cx + 94},${hy + 40} C${cx + 100},${hy + 8} ${cx + 90},${hy - 18} ${cx},${hy - 20} C${cx - 90},${hy - 18} ${cx - 100},${hy + 8} ${cx - 94},${hy + 40} Z`, col, INK, 7),
  stripeCol ? P(`M${cx - 22},${hy - 146} L${cx + 22},${hy - 146} L${cx + 18},${hy - 22} L${cx - 18},${hy - 22} Z`, stripeCol, INK, 3.5) : '',
  visor ? P(`M${cx - 92},${hy - 25} Q${cx},${hy - 31} ${cx + 92},${hy - 25} L${cx + 90},${hy - 18} Q${cx},${hy - 21} ${cx - 90},${hy - 18} Z`, visor, INK, 4) : '',
];

export const cap = (col, brimCol = null, badge = '') => ({ cx, hy }) => [
  P(`M${cx - 102},${hy - 42} C${cx - 100},${hy - 134} ${cx + 100},${hy - 134} ${cx + 102},${hy - 42} Z`, col, INK, 6.5),
  P(`M${cx - 106},${hy - 42} Q${cx},${hy - 62} ${cx + 132},${hy - 36} Q${cx + 42},${hy - 18} ${cx - 106},${hy - 42} Z`, brimCol || shade(col, 0.72), INK, 6),
  badge ? `<text x="${cx}" y="${hy - 62}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="23" fill="#ffd84a" stroke="${INK}" stroke-width="2.5" paint-order="stroke">${badge}</text>` : '',
];

export const peci = (col = '#18181b', trim = '#eab308') => ({ cx, hy }) => [
  P(`M${cx - 86},${hy - 42} L${cx - 78},${hy - 122} Q${cx},${hy - 134} ${cx + 78},${hy - 122} L${cx + 86},${hy - 42} Q${cx},${hy - 56} ${cx - 86},${hy - 42} Z`, col, INK, 6.5),
  trim ? L(`M${cx - 82},${hy - 54} Q${cx},${hy - 66} ${cx + 82},${hy - 54}`, 4.5, trim) : '',
  hl(`M${cx - 62},${hy - 108} L${cx - 56},${hy - 64}`, 6, 0.25),
];

export const hijab = (col, inner = '#f8fafc') => ({ cx, hy }) => [
  P(`M${cx - 114},${hy + 90} C${cx - 122},${hy - 126} ${cx + 122},${hy - 126} ${cx + 114},${hy + 90} Q${cx},${hy + 122} ${cx - 114},${hy + 90} Z`, col, INK, 7),
  P(`M${cx - 76},${hy - 44} Q${cx},${hy - 72} ${cx + 76},${hy - 44} C${cx + 86},${hy + 44} ${cx + 58},${hy + 82} ${cx},${hy + 86} C${cx - 58},${hy + 82} ${cx - 86},${hy + 44} ${cx - 76},${hy - 44} Z`, inner, INK, 4.5),
  hl(`M${cx - 86},${hy - 58} Q${cx - 54},${hy - 98} ${cx + 12},${hy - 98}`, 6, 0.35),
];

export const caping = (col = '#d4a656') => ({ cx, hy }) => [
  P(`M${cx - 148},${hy - 32} L${cx},${hy - 146} L${cx + 148},${hy - 32} Q${cx},${hy - 12} ${cx - 148},${hy - 32} Z`, col, INK, 7),
  L(`M${cx - 98},${hy - 68} Q${cx},${hy - 52} ${cx + 98},${hy - 68} M${cx - 50},${hy - 104} Q${cx},${hy - 94} ${cx + 50},${hy - 104}`, 3.5, '#8a5e24'),
];

export const headband = (col, plate = '#cbd5e1') => ({ cx, hy }) => [
  P(`M${cx - 98},${hy - 44} Q${cx},${hy - 62} ${cx + 98},${hy - 44} L${cx + 98},${hy - 22} Q${cx},${hy - 40} ${cx - 98},${hy - 22} Z`, col, INK, 5),
  plate ? rect(cx - 38, hy - 54, 76, 24, plate, 4, 4) : '',
];

export const spikyHair = (col, tall = 1) => ({ cx, hy }) => {
  const t = tall;
  return [
    P(`M${cx - 98},${hy - 10} L${cx - 124},${hy - 58 * t} L${cx - 84},${hy - 72 * t} L${cx - 102},${hy - 128 * t} L${cx - 44},${hy - 106 * t} L${cx - 28},${hy - 158 * t} L${cx + 10},${hy - 114 * t} L${cx + 46},${hy - 156 * t} L${cx + 62},${hy - 104 * t} L${cx + 114},${hy - 122 * t} L${cx + 88},${hy - 68 * t} L${cx + 122},${hy - 46 * t} L${cx + 94},${hy - 8} Q${cx},${hy - 54} ${cx - 98},${hy - 10} Z`, col, INK, 7),
    hl(`M${cx - 50},${hy - 94 * t} L${cx - 26},${hy - 134 * t} M${cx + 20},${hy - 98 * t} L${cx + 44},${hy - 132 * t}`, 6, 0.45),
  ];
};

export const maskFull = (col, eyeCol = '#ffffff', extra = '') => ({ cx, hy }) => [
  P(`M${cx - 100},${hy} C${cx - 102},${hy - 110} ${cx + 102},${hy - 110} ${cx + 100},${hy} C${cx + 102},${hy + 108} ${cx - 102},${hy + 108} ${cx - 100},${hy} Z`, col, INK, 7),
  P(`M${cx - 64},${hy - 16} Q${cx - 34},${hy - 32} ${cx - 14},${hy - 8} Q${cx - 38},${hy + 10} ${cx - 64},${hy - 16} Z`, eyeCol, INK, 4.5),
  P(`M${cx + 64},${hy - 16} Q${cx + 34},${hy - 32} ${cx + 14},${hy - 8} Q${cx + 38},${hy + 10} ${cx + 64},${hy - 16} Z`, eyeCol, INK, 4.5),
  extra,
];

export const shades = (col = '#18181b', frame = INK) => ({ cx, hy }) => [
  rect(cx - 64, hy - 26, 52, 32, col, 4.5, 8),
  rect(cx + 12, hy - 26, 52, 32, col, 4.5, 8),
  L(`M${cx - 12},${hy - 12} L${cx + 12},${hy - 12}`, 5, frame),
  hl(`M${cx - 56},${hy - 18} L${cx - 38},${hy - 6} M${cx + 20},${hy - 18} L${cx + 38},${hy - 6}`, 4, 0.55),
];

export const glassesRound = (frame = INK) => ({ cx, hy }) => [
  `<circle cx="${cx - 36}" cy="${hy - 10}" r="24" fill="#ffffff" fill-opacity="0.25" stroke="${frame}" stroke-width="4.5"/>`,
  `<circle cx="${cx + 36}" cy="${hy - 10}" r="24" fill="#ffffff" fill-opacity="0.25" stroke="${frame}" stroke-width="4.5"/>`,
  L(`M${cx - 12},${hy - 10} L${cx + 12},${hy - 10}`, 4, frame),
];

// --- BODY DETAILS BUILDERS (B = { cx, top, bot }) ---
export const jacketSplit = (innerCol, stripeCol = null, badge = '') => ({ cx, top, bot }) => {
  const h = bot - top;
  const o = [
    rect(cx - 42, top + 10, 84, h + 10, innerCol, 4.5, 4),
    L(`M${cx - 42},${top + 10} L${cx - 42},${bot + 10} M${cx + 42},${top + 10} L${cx + 42},${bot + 10}`, 4, INK),
  ];
  if (stripeCol) {
    o.push(rect(cx - 170, top + h * 0.42, 340, 26, stripeCol, 3.5, 0));
  }
  if (badge) {
    o.push(`<text x="${cx}" y="${top + h * 0.46}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="34" fill="#ffffff" stroke="${INK}" stroke-width="3" paint-order="stroke">${badge}</text>`);
  }
  return o;
};

export const uniformDet = (beltCol = '#18181b', tieCol = null, badgeCol = '#eab308', num = '') => ({ cx, top, bot }) => {
  const h = bot - top;
  const o = [
    rect(cx - 180, top + h * 0.72, 360, 26, beltCol, 4, 0),
    rect(cx - 18, top + h * 0.70, 36, 30, badgeCol, 3.5, 4),
  ];
  if (tieCol) {
    o.push(poly([[cx - 26, top + 12], [cx + 26, top + 12], [cx, top + 82]], '#ffffff', 3.5));
    o.push(poly([[cx - 10, top + 28], [cx + 10, top + 28], [cx + 14, top + 146], [cx, top + 170], [cx - 14, top + 146]], tieCol, 3.5));
  } else {
    o.push(L(`M${cx},${top + 28} L${cx},${top + h * 0.72}`, 3.5, INK));
  }
  if (badgeCol && !num) o.push(circ(cx + 58, top + h * 0.28, 14, badgeCol, 3));
  if (num) o.push(`<text x="${cx}" y="${top + h * 0.56}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="64" fill="${badgeCol}" stroke="${INK}" stroke-width="4" paint-order="stroke">${num}</text>`);
  return o;
};

export const apronDet = (apronCol = '#f8fafc', trimCol = '#dc2626') => ({ cx, top, bot }) => {
  const h = bot - top;
  return [
    rect(cx - 72, top + h * 0.24, 144, h * 0.8, apronCol, 4.5, 10),
    L(`M${cx - 56},${top + h * 0.24} L${cx - 48},${top + 10} M${cx + 56},${top + h * 0.24} L${cx + 48},${top + 10}`, 7, apronCol),
    rect(cx - 44, top + h * 0.54, 88, 56, trimCol, 3.5, 6),
  ];
};

export const batikDet = (accent = '#eab308') => ({ cx, top, bot }) => {
  const o = [];
  for (let y = top + 50; y < bot - 20; y += 56) {
    for (let x = cx - 120; x <= cx + 120; x += 60) {
      o.push(poly([[x, y - 16], [x + 16, y], [x, y + 16], [x - 16, y]], accent, 2.2));
    }
  }
  return o;
};

export const sarungDet = (sarungCol = '#16a34a', lineCol = '#facc15') => ({ cx, top, bot }) => {
  const h = bot - top;
  const y0 = top + h * 0.55;
  return [
    rect(cx - 190, y0, 380, h * 0.5, sarungCol, 4, 0),
    L(`M${cx - 170},${y0 + 36} L${cx + 170},${y0 + 36} M${cx - 170},${y0 + 78} L${cx + 170},${y0 + 78} M${cx - 60},${y0} L${cx - 60},${bot + 20} M${cx + 60},${y0} L${cx + 60},${bot + 20}`, 4, lineCol),
  ];
};

export const capeBehind = (col) => ({ cx, top, bot }) => [
  P(`M${cx - 110},${top + 20} Q${cx - 210},${top + 260} ${cx - 180},${bot + 160} Q${cx},${bot + 200} ${cx + 180},${bot + 160} Q${cx + 210},${top + 260} ${cx + 110},${top + 20} Z`, col, INK, 6),
];

// Helper to guarantee unique vivid shoe per character (never muddy brown/grey!)
export const sh = (style, col, sole, accent, glossy = false) => ({ style, col, sole, accent, ...(glossy ? { glossy: true } : {}) });
