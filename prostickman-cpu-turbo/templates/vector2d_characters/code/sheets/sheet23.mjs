// SHEET 23 — HANTU & MITOS KOMEDI INDONESIA (10 karakter)
import { INK, P, L, poly, rect, circ, C, libHair, spikyHair, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'pocong_komedi', label: 'Pocong Komedi', form: 'standard', coat: '#f1f5f9', face: 'terrified',
    shoes: sh('slippers', '#e2e8f0', '#64748b', '#94a3b8'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy + 40} C${cx - 112},${hy - 110} ${cx - 36},${hy - 120} ${cx - 16},${hy - 150} L${cx + 16},${hy - 150} C${cx + 36},${hy - 120} ${cx + 112},${hy - 110} ${cx + 98},${hy + 40}`, 'none', '#cbd5e1', 16), poly([[cx - 26, hy - 136], [cx, hy - 188], [cx + 26, hy - 136]], '#f1f5f9', 6)],
    details: ({ cx, top, bot }) => [L(`M${cx - 160},${top + 110} L${cx + 160},${top + 110} M${cx - 160},${top + 230} L${cx + 160},${top + 230} M${cx - 150},${bot - 40} L${cx + 150},${bot - 40}`, 7, '#94a3b8')] },

  { name: 'kuntilanak_komedi', label: 'Kuntilanak Komedi', form: 'lady', coat: '#f8fafc', face: 'hysterical',
    shoes: sh('slippers', '#cbd5e1', '#475569', '#ef4444'),
    hat: libHair('longWild', '#18181b'),
    details: ({ cx, top }) => [circ(cx - 40, top + 160, 14, '#cbd5e1', 0), circ(cx + 50, top + 240, 18, '#cbd5e1', 0)] },

  { name: 'tuyul_botak', label: 'Tuyul Botak', form: 'toddler', coat: '#dcfce7', face: 'smirk',
    shoes: sh('babyBooties', '#22c55e', '#ffffff', '#facc15'),
    details: ({ cx, top, bot }) => [rect(cx - 150, top + (bot - top) * 0.55, 300, 110, '#ef4444', 4, 0)],
    props: ({ cx, top }) => [circ(cx + 120, top + 80, 26, '#facc15', 4.5)] },

  { name: 'genderuwo', label: 'Genderuwo', form: 'brute', coat: '#3f2e26', face: 'rage',
    shoes: sh('furBoots', '#573b2c', '#1c120d', '#dc2626'),
    hat: spikyHair('#291d18', 1.15),
    details: ({ cx, top }) => [L(`M${cx - 110},${top + 120} L${cx - 70},${top + 150} M${cx + 110},${top + 120} L${cx + 70},${top + 150}`, 6, '#1c120d')] },

  { name: 'sundel_bolong', label: 'Sundel Bolong', form: 'lady', coat: '#e2e8f0', face: 'deadInside',
    shoes: sh('heels', '#94a3b8', '#334155', '#ef4444'),
    hat: libHair('longStraight', '#18181b'),
    details: ({ cx, top }) => [circ(cx, top + 170, 36, '#7f1d1d', 4)] },

  { name: 'wewe_gombel', label: 'Wewe Gombel', form: 'elder', coat: '#7e22ce', face: 'shout',
    shoes: sh('pointed', '#9333ea', '#3b0764', '#facc15'),
    hat: spikyHair('#475569', 1.1),
    details: ({ cx, top }) => [rect(cx - 170, top + 80, 340, 32, '#facc15', 3.5, 0)] },

  { name: 'babi_ngepet', label: 'Babi Ngepet Komedi', form: 'bigboi', coat: '#f472b6', face: 'awkward',
    shoes: sh('clog', '#db2777', '#831843', '#fbcfe8'),
    hat: ({ cx, hy }) => [poly([[cx - 94, hy - 54], [cx - 116, hy - 122], [cx - 46, hy - 96]], '#f472b6', 6), poly([[cx + 94, hy - 54], [cx + 116, hy - 122], [cx + 46, hy - 96]], '#f472b6', 6)],
    props: ({ cx, top }) => [rect(cx + 176, top + 120, 26, 86, '#f8fafc', 4, 4), circ(cx + 189, top + 104, 16, '#f97316', 3.5)] },

  { name: 'barong_bali', label: 'Barong Bali', form: 'chad', coat: '#dc2626', face: 'hysterical',
    shoes: sh('furBoots', '#eab308', '#713f12', '#fef08a'),
    hat: ({ cx, hy }) => [P(`M${cx - 130},${hy - 20} Q${cx},${hy - 180} ${cx + 130},${hy - 20} Z`, '#eab308', INK, 7), circ(cx - 60, hy - 84, 22, '#ef4444', 4), circ(cx + 60, hy - 84, 22, '#ef4444', 4)],
    details: ({ cx, top }) => [rect(cx - 180, top + 90, 360, 28, '#facc15', 3.5, 0), rect(cx - 180, top + 200, 360, 28, '#22c55e', 3.5, 0)] },

  { name: 'suster_ngesot', label: 'Suster Ngesot Komedi', form: 'lady', coat: '#f8fafc', face: 'terrified',
    shoes: sh('clog', '#f43f5e', '#881337', '#ffffff'),
    hat: ({ cx, hy }) => [poly([[cx - 72, hy - 68], [cx - 56, hy - 126], [cx + 56, hy - 126], [cx + 72, hy - 68]], '#ffffff', 6), rect(cx - 10, hy - 114, 20, 34, '#ef4444', 2, 2), rect(cx - 18, hy - 106, 36, 18, '#ef4444', 2, 2)],
    details: ({ cx, top }) => [rect(cx - 170, top + 200, 340, 24, '#ef4444', 3, 0)] },

  { name: 'nyi_roro_kidul', label: 'Nyi Roro Kidul', form: 'lady', coat: '#10b981', face: 'cool',
    shoes: sh('heels', '#10b981', '#064e3b', '#facc15', true),
    hat: ({ cx, hy }) => [poly([[cx - 90, hy - 40], [cx - 54, hy - 134], [cx, hy - 166], [cx + 54, hy - 134], [cx + 90, hy - 40]], '#facc15', 6.5)],
    details: ({ cx, top }) => [L(`M${cx - 160},${top + 140} Q${cx},${top + 180} ${cx + 160},${top + 140} M${cx - 160},${top + 240} Q${cx},${top + 280} ${cx + 160},${top + 240}`, 6, '#facc15')] },
];
