// UNIVERSAL SHOES MODULE (2026-12-14 v4): 14 DRAMATICALLY distinct cartoon shoe silhouettes
// that read clearly even at zoomed-out grid scale, using vivid outfit-matched colors!
import { INK, shade, tint, boostDoff } from './char2d.mjs';

const f = v => (+v).toFixed(1);

export const SHOE_PRESETS = {
  sneakers:    { style: 'sneakers',    col: '#e0453a', sole: '#ffffff', accent: '#ffe066' },
  boots:       { style: 'boots',       col: '#7a4422', sole: '#2a1d16', accent: '#f2c230' },
  glossyBoots: { style: 'boots',       col: '#1b1922', sole: '#0e0d12', accent: '#9ea6b8', glossy: true },
  formal:      { style: 'formal',      col: '#2b3860', sole: '#18151c', accent: '#f2c84a', glossy: true },
  sport:       { style: 'sport',       col: '#2678d8', sole: '#ffffff', accent: '#ff5238' },
  sandals:     { style: 'sandals',     col: '#d4943a', sole: '#5a3618', accent: '#ffe08a' },
  heels:       { style: 'heels',       col: '#d82e5a', sole: '#24141c', accent: '#ffe066', glossy: true },
  slippers:    { style: 'slippers',    col: '#f08fb0', sole: '#b85c7c', accent: '#ffffff' },
  clog:        { style: 'clog',        col: '#e2a43c', sole: '#7c4c1c', accent: '#fff2cc' },
  armored:     { style: 'armored',     col: '#aeb6c6', sole: '#3a3f4a', accent: '#f5c842', glossy: true },
  pointed:     { style: 'pointed',     col: '#7438b8', sole: '#2e164c', accent: '#ffd84a' },
  furBoots:    { style: 'furBoots',    col: '#96582c', sole: '#382214', accent: '#fff8ec' },
  loafers:     { style: 'loafers',     col: '#9c5c32', sole: '#342014', accent: '#f5cc4c' },
  highTops:    { style: 'highTops',    col: '#384258', sole: '#ffffff', accent: '#ff4a68' },
  babyBooties: { style: 'babyBooties', col: '#6cb8f0', sole: '#ffffff', accent: '#ffd84a' },
};

export function resolveShoe(shoes) {
  if (shoes === false) return null;
  if (!shoes || shoes === true) return { ...SHOE_PRESETS.sneakers };
  if (typeof shoes === 'string') return { ...(SHOE_PRESETS[shoes] || SHOE_PRESETS.sneakers) };
  const base = SHOE_PRESETS[shoes.style || 'sneakers'] || SHOE_PRESETS.sneakers;
  return { ...base, ...shoes };
}

export function drawShoe(ankle, toe, opts = {}) {
  const cfg = resolveShoe(opts.shoes);
  if (!cfg) return '';
  const { view = 'front', dir = 1, far = false, scale: rawScale = 1 } = opts;
  const scale = rawScale * 1.48;
  const rawCol = boostDoff(cfg.col);
  const rawAcc = boostDoff(cfg.accent);
  const col = far ? shade(rawCol, 0.84) : rawCol;
  const sole = far ? shade(cfg.sole, 0.88) : cfg.sole;
  const accent = far ? shade(rawAcc, 0.86) : rawAcc;
  const lt = tint(col, 0.22);
  const dk = shade(col, 0.68);
  const sw = 3.8; // crisp outline, rich matte/doff finish (no plastic glossy white glare!)
  const isDoff = true;
  const [ax, ay] = ankle;
  const [tx] = toe;
  const st = cfg.style || 'sneakers';
  const hasShaft = st === 'boots' || st === 'armored' || st === 'furBoots' || st === 'highTops';

  // Back view
  if (view === 'back') {
    const w = 27 * scale, h = 22 * scale, sH = 8.5 * scale;
    const x0 = ax - w * 0.5, yG = ay + 6, y0 = yG - h;
    const parts = [];
    if (hasShaft) {
      const shH = 28 * scale;
      parts.push(`<rect x="${f(ax - 13.5 * scale)}" y="${f(y0 - shH + 4)}" width="${f(27 * scale)}" height="${f(shH)}" rx="5" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}"/>`);
      if (st === 'furBoots') {
        parts.push(`<rect x="${f(ax - 17 * scale)}" y="${f(y0 - shH)}" width="${f(34 * scale)}" height="${f(13 * scale)}" rx="6" fill="${accent}" stroke="${INK}" stroke-width="${f(sw * 0.9)}"/>`);
      } else if (cfg.glossy) {
        parts.push(`<path d="M${f(ax - 7 * scale)},${f(y0 - shH + 10)} L${f(ax - 7 * scale)},${f(y0 - 2)}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="3.6" stroke-linecap="round"/>`);
      }
    }
    const heel = `M${f(x0)},${f(y0 + 4)} Q${f(ax)},${f(y0 - 4)} ${f(x0 + w)},${f(y0 + 4)} L${f(x0 + w + 2)},${f(yG - sH + 2)} Q${f(ax)},${f(yG - sH + 6)} ${f(x0 - 2)},${f(yG - sH + 2)} Z`;
    const soleD = `M${f(x0 - 2)},${f(yG - sH)} Q${f(ax)},${f(yG - sH + 4)} ${f(x0 + w + 2)},${f(yG - sH)} L${f(x0 + w + 1)},${f(yG)} Q${f(ax)},${f(yG + 4)} ${f(x0 - 1)},${f(yG)} Z`;
    parts.push(`<path d="${heel}" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
    parts.push(`<path d="${soleD}" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.9)}" stroke-linejoin="round"/>`);
    return `<g class="shoe-back">${parts.join('')}</g>`;
  }

  // Front / 3/4 / Side: upright cuff centered on shin x=0
  const dx = tx - ax;
  const faceDir = view === 'side' ? dir : (dx >= 0 ? 1 : -1);
  const ang = view === 'side' ? 0 : 4;

  const L = (st === 'pointed' ? 72 : st === 'formal' || st === 'heels' ? 60 : st === 'clog' ? 62 : st === 'babyBooties' ? 48 : 58) * scale;
  const H = (hasShaft ? 27 : st === 'clog' ? 25 : st === 'formal' || st === 'heels' ? 21 : st === 'sandals' ? 14 : st === 'slippers' ? 17 : 24) * scale;
  const sH = (st === 'clog' ? 13 : hasShaft ? 11 : st === 'sport' || st === 'highTops' ? 12 : st === 'formal' || st === 'heels' ? 7.5 : 8) * scale;
  const cuffW = (st === 'babyBooties' ? 12 : 14) * scale;
  const heelX = -cuffW - 2 * scale;
  const toeX = heelX + L;
  const baseY = 0;
  const topY = baseY - H;

  const parts = [];

  if (st === 'sandals') {
    // Open gladiator/ancient sandals: visible white foot + vivid strapped bands + criss-cross shin lace!
    // Shin straps going up the leg
    parts.push(`<path d="M${f(-9 * scale)},${f(topY - 22 * scale)} L${f(9 * scale)},${f(topY - 12 * scale)} M${f(9 * scale)},${f(topY - 22 * scale)} L${f(-9 * scale)},${f(topY - 12 * scale)} M${f(-9 * scale)},${f(topY - 10 * scale)} L${f(9 * scale)},${f(topY - 2 * scale)}" stroke="${INK}" stroke-width="${f(6.5 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="M${f(-9 * scale)},${f(topY - 22 * scale)} L${f(9 * scale)},${f(topY - 12 * scale)} M${f(9 * scale)},${f(topY - 22 * scale)} L${f(-9 * scale)},${f(topY - 12 * scale)} M${f(-9 * scale)},${f(topY - 10 * scale)} L${f(9 * scale)},${f(topY - 2 * scale)}" stroke="${col}" stroke-width="${f(4.2 * scale)}" stroke-linecap="round"/>`);
    // Barefoot white silhouette inside sandal
    parts.push(`<path d="M${f(heelX + 3 * scale)},${f(baseY - sH)} Q${f(cuffW)},${f(topY + 2 * scale)} ${f(toeX - 2 * scale)},${f(baseY - sH - 1 * scale)} Z" fill="#f7f5f2" stroke="${INK}" stroke-width="${f(sw * 0.75)}"/>`);
    // Thick sandal sole
    const soleD = `M${f(heelX)},${f(baseY - sH)} L${f(toeX + 2 * scale)},${f(baseY - sH)} Q${f(toeX + 5 * scale)},${f(baseY)} ${f(toeX - 2 * scale)},${f(baseY + 2 * scale)} L${f(heelX + 2 * scale)},${f(baseY + 2 * scale)} Q${f(heelX - 4 * scale)},${f(baseY)} ${f(heelX)},${f(baseY - sH)} Z`;
    parts.push(`<path d="${soleD}" fill="${sole}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
    // Two bold vivid straps over foot
    const s1 = `M${f(heelX + 10 * scale)},${f(baseY - sH)} Q${f(cuffW * 0.6)},${f(topY - 6 * scale)} ${f(cuffW + 14 * scale)},${f(baseY - sH)}`;
    const s2 = `M${f(cuffW + 16 * scale)},${f(baseY - sH)} Q${f(toeX - 14 * scale)},${f(topY + 1 * scale)} ${f(toeX - 6 * scale)},${f(baseY - sH)}`;
    parts.push(`<path d="${s1}" fill="none" stroke="${INK}" stroke-width="${f(11 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="${s1}" fill="none" stroke="${col}" stroke-width="${f(7.5 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="${s2}" fill="none" stroke="${INK}" stroke-width="${f(10 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="${s2}" fill="none" stroke="${accent}" stroke-width="${f(6.6 * scale)}" stroke-linecap="round"/>`);
  } else if (st === 'heels') {
    // Dramatic high stiletto heel with clear arch gap & bright bow/gem!
    const upperD = `M${f(heelX)},${f(baseY - 19 * scale)} L${f(heelX + 2 * scale)},${f(topY - 10 * scale)} Q${f(cuffW * 0.2)},${f(topY + 6 * scale)} ${f(cuffW + 12 * scale)},${f(topY + 5 * scale)} Q${f(toeX - 2 * scale)},${f(topY + 6 * scale)} ${f(toeX + 5 * scale)},${f(baseY - sH)} L${f(cuffW + 10 * scale)},${f(baseY - sH)} Q${f(cuffW - 2 * scale)},${f(baseY - 17 * scale)} ${f(heelX + 10 * scale)},${f(baseY - 17 * scale)} L${f(heelX + 7 * scale)},${f(baseY + 2 * scale)} L${f(heelX)},${f(baseY + 2 * scale)} Z`;
    parts.push(`<path d="${upperD}" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
    parts.push(`<path d="M${f(cuffW + 8 * scale)},${f(baseY - sH)} L${f(toeX + 4 * scale)},${f(baseY - sH)} L${f(toeX + 2 * scale)},${f(baseY + 2 * scale)} L${f(cuffW + 10 * scale)},${f(baseY + 2 * scale)} Z" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.8)}"/>`);
    // Bright ankle strap + big gem/bow
    parts.push(`<path d="M${f(-cuffW)},${f(topY - 9 * scale)} L${f(cuffW)},${f(topY - 9 * scale)}" stroke="${INK}" stroke-width="${f(7 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="M${f(-cuffW)},${f(topY - 9 * scale)} L${f(cuffW)},${f(topY - 9 * scale)}" stroke="${accent}" stroke-width="${f(3.8 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<circle cx="${f(toeX - 15 * scale)}" cy="${f(topY + 8 * scale)}" r="${f(6 * scale)}" fill="${accent}" stroke="${INK}" stroke-width="2.4"/>`);
  } else if (st === 'pointed') {
    // Dramatic curled fantasy/elf/wizard shoe with big curling tip + bright bell!
    const upperD = `M${f(heelX)},${f(baseY - sH)} L${f(heelX + 1 * scale)},${f(topY - 6 * scale)} Q0,${f(topY + 3 * scale)} ${f(cuffW + 4 * scale)},${f(topY)} Q${f(toeX - 16 * scale)},${f(topY + 2 * scale)} ${f(toeX - 2 * scale)},${f(topY - 12 * scale)} Q${f(toeX + 14 * scale)},${f(topY - 26 * scale)} ${f(toeX - 4 * scale)},${f(topY - 24 * scale)} Q${f(toeX + 12 * scale)},${f(topY - 8 * scale)} ${f(toeX - 8 * scale)},${f(baseY - sH)} Z`;
    parts.push(`<path d="${upperD}" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
    // Contrasting zig-zag cuff collar + bright golden bell at tip
    parts.push(`<path d="M${f(-cuffW - 2 * scale)},${f(topY - 6 * scale)} L${f(-cuffW * 0.3)},${f(topY + 2 * scale)} L${f(cuffW * 0.4)},${f(topY - 6 * scale)} L${f(cuffW + 3 * scale)},${f(topY + 2 * scale)}" fill="none" stroke="${accent}" stroke-width="${f(5.5 * scale)}" stroke-linecap="round" stroke-linejoin="round"/>`);
    parts.push(`<circle cx="${f(toeX - 4 * scale)}" cy="${f(topY - 24 * scale)}" r="${f(6.5 * scale)}" fill="${accent}" stroke="${INK}" stroke-width="2.6"/>`);
    parts.push(`<path d="M${f(heelX - 1 * scale)},${f(baseY - sH)} L${f(toeX - 8 * scale)},${f(baseY - sH)} L${f(toeX - 10 * scale)},${f(baseY + 2 * scale)} L${f(heelX)},${f(baseY + 2 * scale)} Z" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.85)}"/>`);
  } else if (st === 'slippers') {
    // Dainty ballet/traditional flats with criss-cross ribbons going up the shin
    parts.push(`<path d="M${f(-9 * scale)},${f(topY - 24 * scale)} L${f(9 * scale)},${f(topY - 12 * scale)} M${f(9 * scale)},${f(topY - 24 * scale)} L${f(-9 * scale)},${f(topY - 12 * scale)} M${f(-8 * scale)},${f(topY - 10 * scale)} L${f(8 * scale)},${f(topY)}" stroke="${INK}" stroke-width="${f(6.2 * scale)}" stroke-linecap="round"/>`);
    parts.push(`<path d="M${f(-9 * scale)},${f(topY - 24 * scale)} L${f(9 * scale)},${f(topY - 12 * scale)} M${f(9 * scale)},${f(topY - 24 * scale)} L${f(-9 * scale)},${f(topY - 12 * scale)} M${f(-8 * scale)},${f(topY - 10 * scale)} L${f(8 * scale)},${f(topY)}" stroke="${accent}" stroke-width="${f(3.4 * scale)}" stroke-linecap="round"/>`);
    const upperD = `M${f(heelX)},${f(baseY - sH)} Q${f(heelX - 1 * scale)},${f(topY + 2 * scale)} ${f(-cuffW + 3 * scale)},${f(topY + 1 * scale)} Q${f(cuffW)},${f(topY + 11 * scale)} ${f(toeX - 8 * scale)},${f(topY + 6 * scale)} Q${f(toeX + 4 * scale)},${f(topY + 7 * scale)} ${f(toeX + 2 * scale)},${f(baseY - sH)} Z`;
    parts.push(`<path d="${upperD}" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
    parts.push(`<path d="M${f(heelX - 1 * scale)},${f(baseY - sH)} L${f(toeX + 2 * scale)},${f(baseY - sH)} L${f(toeX)},${f(baseY + 1 * scale)} L${f(heelX)},${f(baseY + 1 * scale)} Z" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.85)}"/>`);
    parts.push(`<circle cx="${f(toeX - 12 * scale)}" cy="${f(topY + 7 * scale)}" r="${f(4.5 * scale)}" fill="${accent}" stroke="${INK}" stroke-width="2"/>`);
  } else {
    // Tall upright shaft for boots / armored / furBoots / highTops
    if (hasShaft) {
      const shH = (st === 'highTops' ? 22 : st === 'boots' ? 30 : 28) * scale;
      const shTop = topY - shH + 5 * scale;
      parts.push(`<path d="M${f(-cuffW)},${f(shTop)} Q0,${f(shTop - 3 * scale)} ${f(cuffW)},${f(shTop)} L${f(cuffW + 2 * scale)},${f(topY + 5 * scale)} L${f(-cuffW - 2 * scale)},${f(topY + 5 * scale)} Z" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);
      if (st === 'furBoots') {
        // BIG puffy cloud fur cuff!
        const r = 8.5 * scale;
        const pts = [[-14, 0], [-6, -3], [4, -3], [13, 0], [11, 8], [0, 9], [-12, 8]];
        parts.push(...pts.map(([px, py]) => `<circle cx="${f(px * scale)}" cy="${f(shTop + py * scale)}" r="${f(r)}" fill="${accent}" stroke="${INK}" stroke-width="${f(sw * 0.9)}"/>`));
        parts.push(...pts.map(([px, py]) => `<circle cx="${f(px * scale)}" cy="${f(shTop + py * scale)}" r="${f(r - 2.6)}" fill="${accent}"/>`));
      } else if (st === 'armored') {
        // Bold angular armored knee/shin plate + bright gold chevron trim
        parts.push(`<path d="M${f(-cuffW - 3 * scale)},${f(shTop - 5 * scale)} L0,${f(shTop - 13 * scale)} L${f(cuffW + 4 * scale)},${f(shTop - 5 * scale)} L${f(cuffW + 2 * scale)},${f(shTop + 8 * scale)} L${f(-cuffW - 1 * scale)},${f(shTop + 8 * scale)} Z" fill="${accent}" stroke="${INK}" stroke-width="${f(sw * 0.9)}" stroke-linejoin="round"/>`);
        parts.push(`<path d="M${f(-cuffW + 5 * scale)},${f(shTop + 10 * scale)} L${f(-cuffW + 5 * scale)},${f(topY + 1 * scale)}" stroke="#ffffff" stroke-opacity="0.75" stroke-width="${f(4 * scale)}" stroke-linecap="round"/>`);
      } else if (st === 'highTops') {
        // Bright contrast top collar band + star patch
        parts.push(`<rect x="${f(-cuffW - 1 * scale)}" y="${f(shTop)}" width="${f(cuffW * 2 + 2 * scale)}" height="${f(8 * scale)}" rx="3" fill="${accent}" stroke="${INK}" stroke-width="${f(sw * 0.75)}"/>`);
      } else {
        parts.push(`<path d="M${f(-cuffW + 1)},${f(shTop + 4 * scale)} Q0,${f(shTop + 2 * scale)} ${f(cuffW - 1)},${f(shTop + 4 * scale)}" fill="none" stroke="${cfg.glossy ? '#6c7284' : accent}" stroke-width="${f(3.6 * scale)}" stroke-linecap="round"/>`);
      }
    }

    // Main shoe upper
    const upperD = st === 'clog'
      ? `M${f(heelX)},${f(baseY - sH)} Q${f(heelX - 2 * scale)},${f(topY + 1 * scale)} ${f(-cuffW + 2 * scale)},${f(topY)} Q0,${f(topY + 5 * scale)} ${f(cuffW + 4 * scale)},${f(topY + 1 * scale)} Q${f(toeX + 4 * scale)},${f(topY - 7 * scale)} ${f(toeX + 8 * scale)},${f(topY - 4 * scale)} Q${f(toeX + 7 * scale)},${f(baseY - sH)} ${f(toeX - 2 * scale)},${f(baseY - sH)} Z`
      : st === 'formal'
      ? `M${f(heelX)},${f(baseY - sH)} L${f(heelX + 1 * scale)},${f(topY + 1 * scale)} Q${f(cuffW * 0.4)},${f(topY + 5 * scale)} ${f(cuffW + 4 * scale)},${f(topY + 3 * scale)} Q${f(toeX - 6 * scale)},${f(topY + 5 * scale)} ${f(toeX + 4 * scale)},${f(baseY - sH - 2 * scale)} L${f(toeX + 2 * scale)},${f(baseY - sH)} Z`
      : `M${f(heelX)},${f(baseY - sH)} Q${f(heelX - 2 * scale)},${f(topY + 2 * scale)} ${f(-cuffW + 2 * scale)},${f(topY + 1 * scale)} Q0,${f(topY + 5 * scale)} ${f(cuffW + 2 * scale)},${f(topY + 2 * scale)} Q${f(toeX - 3 * scale)},${f(topY + 3 * scale)} ${f(toeX + 2 * scale)},${f(baseY - sH - 1 * scale)} L${f(toeX)},${f(baseY - sH)} Z`;

    parts.push(`<path d="${upperD}" fill="${col}" stroke="${INK}" stroke-width="${f(sw)}" stroke-linejoin="round"/>`);

    // Bold style details
    if (st === 'sneakers' || st === 'highTops') {
      const capD = `M${f(toeX - 16 * scale)},${f(baseY - sH)} Q${f(toeX - 11 * scale)},${f(topY + 6 * scale)} ${f(toeX + 2 * scale)},${f(baseY - sH - 1 * scale)} L${f(toeX)},${f(baseY - sH)} Z`;
      parts.push(`<path d="${capD}" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.7)}" stroke-linejoin="round"/>`);
      for (let i = 0; i < (st === 'highTops' ? 4 : 3); i++) {
        const lx = st === 'highTops' ? (cuffW - 7 * scale) : (cuffW * 0.3 + i * 5.5 * scale);
        const ly = st === 'highTops' ? (topY - (10 - i * 4.8) * scale) : (topY + (5 + i * 2.2) * scale);
        parts.push(`<path d="M${f(lx)},${f(ly)} L${f(lx + 7 * scale)},${f(ly - 2.2 * scale)}" stroke="${INK}" stroke-width="${f(4.6 * scale)}" stroke-linecap="round"/>`);
        parts.push(`<path d="M${f(lx)},${f(ly)} L${f(lx + 7 * scale)},${f(ly - 2.2 * scale)}" stroke="${accent}" stroke-width="${f(2.4 * scale)}" stroke-linecap="round"/>`);
      }
      if (st === 'highTops') {
        parts.push(`<circle cx="${f(-2 * scale)}" cy="${f(topY - 5 * scale)}" r="${f(4.6 * scale)}" fill="${sole}" stroke="${INK}" stroke-width="2"/>`);
      }
    } else if (st === 'sport') {
      // Bold high-contrast racing stripe
      parts.push(`<path d="M${f(heelX + 10 * scale)},${f(baseY - sH - 3 * scale)} L${f(cuffW + 4 * scale)},${f(topY + 6 * scale)} L${f(toeX - 10 * scale)},${f(baseY - sH - 3 * scale)}" fill="none" stroke="${INK}" stroke-width="${f(8.5 * scale)}" stroke-linecap="round" stroke-linejoin="round"/>`);
      parts.push(`<path d="M${f(heelX + 10 * scale)},${f(baseY - sH - 3 * scale)} L${f(cuffW + 4 * scale)},${f(topY + 6 * scale)} L${f(toeX - 10 * scale)},${f(baseY - sH - 3 * scale)}" fill="none" stroke="${accent}" stroke-width="${f(5.2 * scale)}" stroke-linecap="round" stroke-linejoin="round"/>`);
    } else if (st === 'formal') {
      // Matte/doff oxford spat accent (no plastic glossy glare)
      parts.push(`<path d="M${f(heelX + 1 * scale)},${f(topY + 2 * scale)} L${f(cuffW + 6 * scale)},${f(topY + 4 * scale)} L${f(cuffW + 2 * scale)},${f(baseY - sH)} L${f(heelX)},${f(baseY - sH)} Z" fill="${accent}" fill-opacity="0.45" stroke="${INK}" stroke-width="2"/>`);
    } else if (st === 'loafers') {
      // Big bright gold/contrast buckle bar across top
      parts.push(`<rect x="${f(cuffW - 5 * scale)}" y="${f(topY + 2 * scale)}" width="${f(16 * scale)}" height="${f(7.5 * scale)}" rx="3" fill="${accent}" stroke="${INK}" stroke-width="2.4"/>`);
    } else if (st === 'babyBooties') {
      // Big cute pom-pom on toe
      parts.push(`<circle cx="${f(toeX - 10 * scale)}" cy="${f(topY + 2 * scale)}" r="${f(7.5 * scale)}" fill="${accent}" stroke="${INK}" stroke-width="2.6"/>`);
    } else if (st === 'clog') {
      // Carved wooden band across vamp
      parts.push(`<path d="M${f(heelX + 8 * scale)},${f(topY + 7 * scale)} Q${f(cuffW + 4 * scale)},${f(topY + 12 * scale)} ${f(toeX - 10 * scale)},${f(topY + 5 * scale)}" fill="none" stroke="${accent}" stroke-width="${f(4.8 * scale)}" stroke-linecap="round"/>`);
    } else if (st === 'armored') {
      parts.push(`<path d="M${f(toeX - 20 * scale)},${f(topY + 8 * scale)} Q${f(toeX - 8 * scale)},${f(topY + 6 * scale)} ${f(toeX - 2 * scale)},${f(baseY - sH - 3 * scale)}" fill="none" stroke="${accent}" stroke-width="${f(3.6 * scale)}" stroke-linecap="round"/>`);
    } else if (st === 'boots') {
      const laceCol = cfg.glossy ? '#dce0ea' : accent;
      const xL = cuffW - 8.5 * scale, xR = cuffW + 2 * scale;
      for (let i = 0; i < 4; i++) {
        const ly = topY - (20 - i * 5.6) * scale;
        parts.push(`<path d="M${f(xL)},${f(ly)} L${f(xR)},${f(ly - 1.8 * scale)}" stroke="${INK}" stroke-width="${f(5.4 * scale)}" stroke-linecap="round"/>`);
        parts.push(`<path d="M${f(xL)},${f(ly)} L${f(xR)},${f(ly - 1.8 * scale)}" stroke="${laceCol}" stroke-width="${f(3 * scale)}" stroke-linecap="round"/>`);
        parts.push(`<circle cx="${f(xL)}" cy="${f(ly)}" r="${f(1.9 * scale)}" fill="${accent}" stroke="${INK}" stroke-width="1"/>`);
      }
      const bowY = topY - 23 * scale;
      parts.push(`<path d="M${f(xR - 2 * scale)},${f(bowY)} Q${f(xR + 7.5 * scale)},${f(bowY - 6 * scale)} ${f(xR + 4.5 * scale)},${f(bowY + 1 * scale)} Q${f(xR + 9.5 * scale)},${f(bowY + 4 * scale)} ${f(xR - 1 * scale)},${f(bowY + 2 * scale)}" fill="none" stroke="${INK}" stroke-width="${f(4.6 * scale)}" stroke-linecap="round" stroke-linejoin="round"/>`);
      parts.push(`<path d="M${f(xR - 2 * scale)},${f(bowY)} Q${f(xR + 7.5 * scale)},${f(bowY - 6 * scale)} ${f(xR + 4.5 * scale)},${f(bowY + 1 * scale)} Q${f(xR + 9.5 * scale)},${f(bowY + 4 * scale)} ${f(xR - 1 * scale)},${f(bowY + 2 * scale)}" fill="none" stroke="${laceCol}" stroke-width="${f(2.4 * scale)}" stroke-linecap="round" stroke-linejoin="round"/>`);
      if (cfg.glossy && !isDoff) {
        parts.push(`<path d="M${f(toeX - 20 * scale)},${f(topY + 6 * scale)} Q${f(toeX - 8 * scale)},${f(topY + 5 * scale)} ${f(toeX - 3 * scale)},${f(baseY - sH - 5 * scale)}" fill="none" stroke="#ffffff" stroke-opacity="0.82" stroke-width="${f(4.2 * scale)}" stroke-linecap="round"/>`);
      }
    }

    // Subtle rich matte depth line instead of plastic glossy glare
    parts.push(`<path d="M${f(heelX + 6 * scale)},${f(topY + 6 * scale)} Q${f(cuffW * 0.3)},${f(topY + 9 * scale)} ${f(cuffW + 2 * scale)},${f(topY + 7 * scale)}" fill="none" stroke="${dk}" stroke-opacity="0.35" stroke-width="${f(2.4 * scale)}" stroke-linecap="round"/>`);

    // Sole
    const soleD = (st === 'formal' || st === 'boots' || st === 'armored' || st === 'furBoots' || st === 'clog')
      ? `M${f(heelX - 1.5 * scale)},${f(baseY - sH)} L${f(toeX + 2 * scale)},${f(baseY - sH)} Q${f(toeX + 3.5 * scale)},${f(baseY - 1 * scale)} ${f(toeX)},${f(baseY)} L${f(cuffW + 2 * scale)},${f(baseY)} L${f(cuffW - 2 * scale)},${f(baseY - 2 * scale)} L${f(heelX + 18 * scale)},${f(baseY - 2 * scale)} L${f(heelX + 16 * scale)},${f(baseY + 2 * scale)} L${f(heelX - 1 * scale)},${f(baseY + 2 * scale)} Z`
      : `M${f(heelX - 2 * scale)},${f(baseY - sH)} L${f(toeX + 2 * scale)},${f(baseY - sH)} Q${f(toeX + 4 * scale)},${f(baseY + 1 * scale)} ${f(toeX - 1 * scale)},${f(baseY + 1.5 * scale)} L${f(heelX)},${f(baseY + 1.5 * scale)} Q${f(heelX - 4 * scale)},${f(baseY)} ${f(heelX - 2 * scale)},${f(baseY - sH)} Z`;
    parts.push(`<path d="${soleD}" fill="${sole}" stroke="${INK}" stroke-width="${f(sw * 0.92)}" stroke-linejoin="round"/>`);
    if (st === 'sneakers' || st === 'sport' || st === 'highTops') {
      parts.push(`<path d="M${f(heelX + 1 * scale)},${f(baseY - sH * 0.45)} L${f(toeX - 1 * scale)},${f(baseY - sH * 0.45)}" stroke="${dk}" stroke-opacity="0.4" stroke-width="${f(2 * scale)}" stroke-linecap="round"/>`);
    }
  }

  const sx = faceDir < 0 ? -1 : 1;
  const groundY = view === 'side' ? (ay + 6) : (ay + 24);
  return `<g class="shoe" transform="translate(${f(ax)},${f(groundY)}) rotate(${f(sx * ang)}) scale(${sx},1)">${parts.join('')}</g>`;
}
