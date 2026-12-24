// SHEET 21 — PROFESI & GAYA HIDUP MODERN INDONESIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, cap, peci, hijab, caping, jacketSplit, uniformDet, apronDet, batikDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'ustadz_marbot', label: 'Ustadz / Marbot', form: 'standard', coat: '#f8fafc', face: 'happy',
    shoes: sh('sandals', '#15803d', '#052e16', '#fde047'),
    hat: peci('#f8fafc', '#15803d'),
    details: ({ cx, top, bot }) => [rect(cx - 88, top + 12, 46, bot - top - 20, '#16a34a', 4, 6), L(`M${cx},${top + 20} L${cx},${top + 180}`, 3.5, '#cbd5e1')] },

  { name: 'wartawan_tv', label: 'Wartawan / Reporter TV', form: 'standard', coat: '#1e3a8a', face: 'shout',
    shoes: sh('loafers', '#1e3a8a', '#0f172a', '#ef4444'),
    hat: libHair('sidePart', '#271e1a'),
    details: jacketSplit('#e2e8f0', '#ef4444', 'PRESS'),
    props: ({ cx, top }) => [pole(cx + 150, top + 140, cx + 150, top + 240, '#18181b', 9), rect(cx + 132, top + 114, 36, 36, '#ef4444', 4, 6)] },

  { name: 'pendaki_gunung', label: 'Pendaki Gunung', form: 'standard', coat: '#ea580c', face: 'happy',
    shoes: sh('boots', '#ea580c', '#431407', '#facc15'),
    hat: cap('#15803d', '#facc15'),
    details: jacketSplit('#1e293b', '#facc15'),
    props: ({ cx, top }) => [pole(cx + 165, top + 60, cx + 165, 1000, '#64748b', 8)] },

  { name: 'masinis_kai', label: 'Masinis KAI', form: 'standard', coat: '#f8fafc', face: 'cool',
    shoes: sh('formal', '#2563eb', '#1e3a8a', '#f97316', true),
    hat: cap('#1e3a8a', '#f97316', 'KAI'),
    details: uniformDet('#1e3a8a', '#f97316', '#f97316') },

  { name: 'pramugari_indo', label: 'Pramugari Maskapai', form: 'lady', coat: '#0d9488', face: 'happy',
    shoes: sh('heels', '#0d9488', '#134e4a', '#facc15', true),
    hat: libHair('lowBun', '#18181b'),
    details: batikDet('#facc15') },

  { name: 'petani_caping', label: 'Petani Padi Caping', form: 'elder', coat: '#854d0e', face: 'happy',
    shoes: sh('clog', '#a16207', '#422006', '#fde047'),
    hat: caping('#d4a656'),
    details: uniformDet('#422006', null, '#fde047'),
    props: ({ cx, top }) => [pole(cx + 160, top + 80, cx + 160, 1000, '#78350f', 10), rect(cx + 132, top + 66, 62, 26, '#94a3b8', 4, 4)] },

  { name: 'nelayan_indo', label: 'Nelayan Nusantara', form: 'dad', coat: '#0284c7', face: 'smirk',
    shoes: sh('sandals', '#0284c7', '#0c4a6e', '#7dd3fc'),
    hat: cap('#0369a1', '#fde047'),
    details: ({ cx, top }) => [...[0, 1, 2, 3, 4].map(i => rect(cx - 190, top + 40 + i * 68, 380, 22, '#ffffff', 2.5, 0))] },

  { name: 'pengamen_jalan', label: 'Pengamen Jalanan', form: 'teen', coat: '#b45309', face: 'grin',
    shoes: sh('sneakers', '#b45309', '#ffffff', '#facc15'),
    hat: libHair('longWild', '#271e1a'),
    details: jacketSplit('#fef3c7', null),
    props: ({ cx, top }) => [circ(cx + 160, top + 180, 42, '#d97706', 5), circ(cx + 160, top + 180, 14, '#451a03', 3), pole(cx + 160, top + 138, cx + 160, top + 50, '#78350f', 10)] },

  { name: 'barber_garut', label: 'Barber / Tukang Cukur', form: 'standard', coat: '#334155', face: 'cool',
    shoes: sh('loafers', '#334155', '#0f172a', '#ef4444'),
    hat: libHair('pompadour', '#18181b'),
    details: apronDet('#1e293b', '#ef4444') },

  { name: 'pelukis_jalan', label: 'Pelukis Jalanan', form: 'standard', coat: '#7c3aed', face: 'happy',
    shoes: sh('slippers', '#7c3aed', '#4c1d95', '#f472b6'),
    hat: ({ cx, hy }) => [P(`M${cx - 106},${hy - 42} Q${cx},${hy - 134} ${cx + 114},${hy - 54} Q${cx + 40},${hy - 22} ${cx - 106},${hy - 42} Z`, '#db2777', INK, 6.5)],
    details: ({ cx, top }) => [circ(cx - 46, top + 120, 18, '#ef4444', 0), circ(cx + 42, top + 180, 22, '#facc15', 0), circ(cx - 20, top + 240, 20, '#38bdf8', 0)] },
];
