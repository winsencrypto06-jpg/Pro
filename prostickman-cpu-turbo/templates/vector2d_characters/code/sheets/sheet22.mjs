// SHEET 22 — SEJARAH & BUDAYA NUSANTARA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, peci, batikDet, uniformDet, capeBehind, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'si_pitung', label: 'Pendekar Si Pitung', form: 'standard', coat: '#18181b', face: 'cool',
    shoes: sh('slippers', '#dc2626', '#450a0a', '#22c55e'),
    hat: peci('#dc2626', '#facc15'),
    details: ({ cx, top, bot }) => [rect(cx - 190, top + (bot - top) * 0.65, 380, 38, '#16a34a', 4, 0), rect(cx - 104, top + 12, 42, 180, '#dc2626', 3.5, 4)] },

  { name: 'gajah_mada', label: 'Patih Gajah Mada', form: 'chad', coat: '#b91c1c', face: 'stern',
    shoes: sh('armored', '#b91c1c', '#450a0a', '#facc15', true),
    hat: ({ cx, hy }) => [poly([[cx - 92, hy - 42], [cx - 72, hy - 126], [cx, hy - 156], [cx + 72, hy - 126], [cx + 92, hy - 42]], '#eab308', 6.5)],
    details: uniformDet('#eab308', null, '#facc15'),
    props: ({ cx, top }) => [P(`M${cx + 150},${top + 220} Q${cx + 165},${top + 170} ${cx + 148},${top + 130} Q${cx + 166},${top + 95} ${cx + 155},${top + 60} L${cx + 172},${top + 130} Z`, '#cbd5e1', INK, 4.5)] },

  { name: 'diponegoro', label: 'Pangeran Diponegoro', form: 'standard', coat: '#f8fafc', face: 'stern',
    shoes: sh('boots', '#d97706', '#451a03', '#fef08a', true),
    hat: ({ cx, hy }) => [P(`M${cx - 106},${hy - 30} C${cx - 110},${hy - 146} ${cx + 110},${hy - 146} ${cx + 106},${hy - 30} Q${cx},${hy - 56} ${cx - 106},${hy - 30} Z`, '#f8fafc', INK, 6.5), L(`M${cx - 80},${hy - 78} Q${cx},${hy - 102} ${cx + 80},${hy - 78}`, 4, '#cbd5e1')],
    details: uniformDet('#eab308', null, '#facc15'),
    behind: capeBehind('#e2e8f0') },

  { name: 'ra_kartini', label: 'R.A. Kartini', form: 'lady', coat: '#d97706', face: 'happy',
    shoes: sh('slippers', '#b45309', '#451a03', '#fde68a'),
    hat: libHair('lowBun', '#18181b'),
    details: batikDet('#fef3c7') },

  { name: 'dalang_wayang', label: 'Dalang Wayang Kulit', form: 'elder', coat: '#78350f', face: 'smirk',
    shoes: sh('sandals', '#78350f', '#291003', '#facc15'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 32} C${cx - 90},${hy - 118} ${cx + 90},${hy - 118} ${cx + 98},${hy - 32} Z`, '#92400e', INK, 6.5), L(`M${cx - 88},${hy - 50} Q${cx},${hy - 66} ${cx + 88},${hy - 50}`, 5, '#facc15')],
    details: batikDet('#facc15') },

  { name: 'penari_bali', label: 'Penari Bali', form: 'lady', coat: '#eab308', face: 'happy',
    shoes: sh('sandals', '#eab308', '#713f12', '#ef4444'),
    hat: ({ cx, hy }) => [poly([[cx - 92, hy - 38], [cx - 56, hy - 142], [cx, hy - 168], [cx + 56, hy - 142], [cx + 92, hy - 38]], '#facc15', 6.5), circ(cx - 58, hy - 72, 16, '#ef4444', 3.5), circ(cx + 58, hy - 72, 16, '#ef4444', 3.5)],
    details: batikDet('#dc2626') },

  { name: 'reog_ponorogo', label: 'Penari Reog Ponorogo', form: 'chad', coat: '#dc2626', face: 'rage',
    shoes: sh('boots', '#dc2626', '#450a0a', '#22c55e'),
    hat: ({ cx, hy }) => [P(`M${cx - 145},${hy - 30} Q${cx},${hy - 190} ${cx + 145},${hy - 30} Z`, '#16a34a', INK, 7), poly([[cx - 72, hy - 36], [cx, hy - 122], [cx + 72, hy - 36]], '#eab308', 5)],
    details: ({ cx, top }) => [...[0, 1, 2, 3, 4].map(i => rect(cx - 190, top + 30 + i * 68, 380, 26, '#ffffff', 3, 0))] },

  { name: 'prajurit_keraton', label: 'Prajurit Keraton', form: 'standard', coat: '#ef4444', face: 'stern',
    shoes: sh('boots', '#b91c1c', '#450a0a', '#ffffff'),
    hat: ({ cx, hy }) => [poly([[cx - 102, hy - 36], [cx - 80, hy - 132], [cx + 80, hy - 132], [cx + 102, hy - 36]], '#18181b', 6.5), rect(cx - 88, hy - 64, 176, 22, '#facc15', 3.5, 0)],
    details: uniformDet('#ffffff', null, '#facc15'),
    props: ({ cx, top }) => [pole(cx + 165, top - 60, cx + 165, 1000, '#78350f', 9), poly([[cx + 165, top - 110], [cx + 182, top - 56], [cx + 148, top - 56]], '#cbd5e1', 4)] },

  { name: 'pengantin_jawa', label: 'Pengantin Adat Jawa', form: 'lady', coat: '#1e1b4b', face: 'happy',
    shoes: sh('heels', '#312e81', '#1e1b4b', '#facc15', true),
    hat: ({ cx, hy }) => [poly([[cx - 86, hy - 38], [cx - 40, hy - 130], [cx, hy - 148], [cx + 40, hy - 130], [cx + 86, hy - 38]], '#facc15', 6)],
    details: batikDet('#facc15') },

  { name: 'pengantin_minang', label: 'Pengantin Minang', form: 'lady', coat: '#be123c', face: 'happy',
    shoes: sh('heels', '#be123c', '#4c0519', '#facc15', true),
    hat: ({ cx, hy }) => [P(`M${cx - 136},${hy - 34} Q${cx},${hy - 210} ${cx + 136},${hy - 34} Z`, '#facc15', INK, 7), L(`M${cx - 90},${hy - 68} Q${cx},${hy - 122} ${cx + 90},${hy - 68}`, 5, '#dc2626')],
    details: batikDet('#facc15') },
];
