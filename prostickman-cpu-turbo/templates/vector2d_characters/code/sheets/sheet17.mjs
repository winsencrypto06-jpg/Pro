// SHEET 17 — KULINER & PEDAGANG KAKI LIMA INDONESIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, cap, peci, hijab, apronDet, batikDet, sarungDet, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'tukang_nasgor', label: 'Tukang Nasi Goreng', form: 'standard', coat: '#ef4444', face: 'grin',
    shoes: sh('clog', '#ef4444', '#7f1d1d', '#fde047'),
    hat: cap('#b91c1c', '#facc15'),
    details: apronDet('#fef2f2', '#dc2626'),
    props: ({ cx, top }) => [P(`M${cx + 100},${top + 160} Q${cx + 165},${top + 220} ${cx + 230},${top + 160} Z`, '#334155', INK, 5), pole(cx + 80, top + 160, cx + 110, top + 160, '#78350f', 10)] },

  { name: 'tukang_sate', label: 'Tukang Sate Madura', form: 'standard', coat: '#dc2626', face: 'happy',
    shoes: sh('sandals', '#dc2626', '#450a0a', '#ffffff'),
    hat: peci('#18181b', '#f8fafc'),
    details: ({ cx, top, bot }) => [...[0, 1, 2, 3, 4, 5].map(i => rect(cx - 190, top + 30 + i * 62, 380, 26, '#ffffff', 2.5, 0))],
    props: ({ cx, top }) => [rect(cx + 130, top + 110, 82, 82, '#d4a359', 4.5, 10), pole(cx + 170, top + 190, cx + 170, top + 245, '#78350f', 9)] },

  { name: 'mbok_jamu', label: 'Mbok Jamu Gendong', form: 'lady', coat: '#d97706', face: 'happy',
    shoes: sh('slippers', '#d97706', '#78350f', '#fde047'),
    hat: libHair('lowBun', '#1c1917'),
    details: batikDet('#fde047'),
    props: ({ cx, top }) => [rect(cx + 120, top + 130, 86, 98, '#b45309', 5, 14), rect(cx + 134, top + 90, 22, 46, '#facc15', 3.5, 4), rect(cx + 166, top + 94, 22, 42, '#ea580c', 3.5, 4)] },

  { name: 'tukang_cilok', label: 'Tukang Cilok', form: 'standard', coat: '#eab308', face: 'smirk',
    shoes: sh('sneakers', '#eab308', '#ffffff', '#854d0e'),
    hat: cap('#ca8a04', '#18181b'),
    details: apronDet('#fef9c3', '#ca8a04'),
    props: ({ cx, top }) => [pole(cx + 150, top + 200, cx + 170, top + 90, '#d4a359', 5), circ(cx + 162, top + 136, 12, '#e2e8f0', 3), circ(cx + 166, top + 112, 12, '#e2e8f0', 3)] },

  { name: 'tukang_esteh', label: 'Tukang Es Teh Jumbo', form: 'teen', coat: '#22c55e', face: 'starstruck',
    shoes: sh('sport', '#22c55e', '#ffffff', '#f59e0b'),
    hat: cap('#16a34a', '#fde047', 'TEH'),
    details: apronDet('#f0fdf4', '#16a34a'),
    props: ({ cx, top }) => [poly([[cx + 126, top + 110], [cx + 210, top + 110], [cx + 196, top + 230], [cx + 140, top + 230]], '#d97706', 5), pole(cx + 172, top + 110, cx + 186, top + 66, '#ef4444', 6)] },

  { name: 'penjual_martabak', label: 'Penjual Martabak', form: 'dad', coat: '#9333ea', face: 'grin',
    shoes: sh('clog', '#9333ea', '#3b0764', '#facc15'),
    hat: cap('#7e22ce', '#facc15'),
    details: apronDet('#faf5ff', '#7e22ce'),
    props: ({ cx, top }) => [circ(cx + 166, top + 166, 46, '#d97706', 5), circ(cx + 166, top + 166, 36, '#facc15', 3)] },

  { name: 'barista_starling', label: 'Barista Starling', form: 'standard', coat: '#0284c7', face: 'cool',
    shoes: sh('highTops', '#0284c7', '#ffffff', '#f97316'),
    hat: cap('#0369a1', '#f97316'),
    details: ({ cx, top }) => [...[-60, -20, 20, 60].map((dx, i) => rect(cx + dx - 14, top + 60, 28, 38, ['#ef4444', '#facc15', '#22c55e', '#f97316'][i], 3, 4))] },

  { name: 'warung_madura', label: 'Penjaga Warung Madura', form: 'standard', coat: '#10b981', face: 'awkward',
    shoes: sh('sandals', '#10b981', '#064e3b', '#fde047'),
    hat: peci('#065f46', '#facc15'),
    details: sarungDet('#047857', '#fde047') },

  { name: 'tukang_galon', label: 'Tukang Galon & LPG', form: 'chad', coat: '#0ea5e9', face: 'happy',
    shoes: sh('boots', '#0ea5e9', '#0c4a6e', '#22c55e'),
    hat: libHair('buzz', '#1c1917'),
    details: uniformDet('#0369a1', null, '#22c55e'),
    props: ({ cx, top }) => [rect(cx + 124, top + 90, 82, 114, '#38bdf8', 5, 18), rect(cx + 150, top + 72, 30, 22, '#0284c7', 4, 4)] },

  { name: 'tukang_siomay', label: 'Tukang Siomay', form: 'standard', coat: '#f59e0b', face: 'smirk',
    shoes: sh('loafers', '#f59e0b', '#78350f', '#fef3c7'),
    hat: cap('#d97706', '#ffffff'),
    details: apronDet('#fffbeb', '#d97706') },
];
