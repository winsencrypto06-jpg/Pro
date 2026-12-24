// CAST of "Kenapa Jalan Lurus Sengaja Dibikin Berkelok" (2026-11-23). Built only from the locked kit (bible body, hair_lib, head_wear,
// head_gear, face_gear, outfit_lib). Every character unique, no clones (user rule). Short costumes.
// CHAR_001 "bos": the project boss. Fat, navy pinstripe suit, gold tie, comb-over, pencil moustache. Smug, loud, points with his chin,
//   laughs at other people's work. Signature detail: the gold tie and the gold tie pin.
// CHAR_002 "insinyur": the road engineer. Thin, calm expert, cool half-smile (the quiet MC). Signature: the yellow pencil behind his ear
//   is replaced by the cyan diamond badge of the architect outfit + square glasses.
// CHAR_003 "sopir": long-distance truck driver (scene 7 phone, scene 8 in the cab). Red plaid shirt, denim vest, trucker cap.
// CHAR_004..006: three angry truck drivers / site workers in project hard hats (scene 5), each a different body, colour and helmet.
import { wear } from '../head_wear.mjs';
import { withGear, HELMETS } from '../head_gear.mjs';
import { withFace } from '../face_gear.mjs';
import { EXT } from '../char2d.mjs';
export const TITLE = 'Jalan Lurus: pemeran';

// FLUSH: a face that turns red from the chin up (user: "muka menjadi merah dimulai dari bagian bawah muka, tengah dan akhirnya penuh").
// fx 'flush1' (lower third), 'flush2' (to the eyes), 'flush3' (the whole face). A soft red wash clipped to the head circle.
const flush = lvl => ({ fx, ey, cx, hy }) => {
  const x = fx ?? cx, cy = (hy ?? ey) + 6, r = 118, top = cy + r - lvl * 2 * r, id = 'fl' + lvl + Math.round(x) + Math.round(cy);
  return [`<defs><clipPath id="c${id}"><ellipse cx="${x}" cy="${cy}" rx="${r * .96}" ry="${r}"/></clipPath><linearGradient id="g${id}" x1="0" y1="1" x2="0" y2="0">` +
    `<stop offset="0" stop-color="#d8242c" stop-opacity=".78"/><stop offset=".75" stop-color="#e8434a" stop-opacity=".62"/><stop offset="1" stop-color="#ef5a5e" stop-opacity="0"/></linearGradient></defs>` +
    `<g clip-path="url(#c${id})"><rect x="${x - r}" y="${top}" width="${2 * r}" height="${cy + r - top + 4}" fill="url(#g${id})"/></g>`];
};
EXT.fx.flush1 = flush(.38); EXT.fx.flush2 = flush(.68); EXT.fx.flush3 = flush(1.08);

// the kit hard hat is yellow only: recolour shell + brim per worker (every helmet a different colour, no clones)
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), Y = hx('#f5c518');
const hat = col => { const C = hx(col);   // every yellow-family colour of the kit hard hat is re-tinted by its ratio to the base yellow
  const re = h => { const v = hx(h); if (!(v[0] > 120 && v[1] > 90 && v[2] < 200 && v[0] - v[2] > 60)) return h; return '#' + v.map((x, i) => Math.max(0, Math.min(255, Math.round(C[i] * x / Y[i] + (x > Y[i] ? (x - Y[i]) * .6 : 0))))).map(x => x.toString(16).padStart(2, '0')).join(''); };
  return PP => HELMETS.hardhat(PP).map(x => x.replace(/#[0-9a-fA-F]{6}/g, re)); };
const base = spec => ({ form: 'standard', face: 'standard', views: true, sideFarArm: true, ...spec });
export const CAST = [
  withFace(wear(base({ name: 'bos', label: 'Bos proyek (gemuk, jas garis, dasi emas)', size: 'fat',
    outfit: 'pinstripe', outfitPal: { a: '#1f2a4a', b: '#f4f0e6', c: '#e0b22a' } }), 'combOver', { col: '#2a1c16' }), { stache: 'pencil', col: '#2a1c16' }),
  withFace(wear(base({ name: 'insinyur', label: 'Insinyur jalan (tenang, cool)', size: 'thin',
    outfit: 'architect', outfitPal: { a: '#2b3440', b: '#f2f2ee', c: '#3fc7d8' } }), 'quiffFade', { col: '#1c1512' }), { acc: ['squareGlasses'] }),
  wear(base({ name: 'sopir', label: 'Sopir truk antar kota', size: 'standard',
    outfit: 'trucker', outfitPal: { a: '#b8343a', b: '#22201e', c: '#f2ede2' } }), 'buzz', { col: '#2a201a', hat: 'baseball', hatCol: '#2f6fae' }),
  withFace(withGear(base({ name: 'pekerja1', label: 'Sopir proyek Darto (helm kuning)', size: 'fat',
    outfit: 'roadWorker', outfitPal: { a: '#f07a1e', b: '#f2e23a', c: '#c9ced4' } }), 'buzz', { col: '#2a201a', helmet: hat('#f5c518') }), { stache: 'walrus', col: '#2a201a' }),
  withGear(base({ name: 'pekerja2', label: 'Sopir dump truck Ucok (helm putih)', size: 'standard',
    outfit: 'builder', outfitPal: { a: '#3f7ac0', b: '#e9f03a', c: '#9aa3ad' } }), 'curlyCrop', { col: '#1a1410', helmet: hat('#e8ecef') }),
  withFace(withGear(base({ name: 'pekerja3', label: 'Operator eskavator Jono (helm oranye)', size: 'thin',
    outfit: 'trucker', outfitPal: { a: '#3e7d4a', b: '#2c2a28', c: '#efe8d8' } }), 'sidePart', { col: '#3a2418', helmet: hat('#f0761e') }), { beard: 'stubble', col: '#3a2418' }),
];
