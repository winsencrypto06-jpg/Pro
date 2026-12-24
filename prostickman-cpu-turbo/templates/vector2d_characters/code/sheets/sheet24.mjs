// SHEET 24 — SUPERHERO MARVEL & DC POPULER (10 karakter)
import { INK, P, L, poly, rect, circ, hl, pole, C, spikyHair, maskFull, capeBehind, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'iron_man', label: 'Iron Man', form: 'chad', coat: '#dc2626', face: 'standard',
    shoes: sh('armored', '#dc2626', '#7f1d1d', '#facc15', true),
    hat: ({ cx, hy }) => [
      P(`M${cx - 100},${hy} C${cx - 102},${hy - 112} ${cx + 102},${hy - 112} ${cx + 100},${hy} C${cx + 102},${hy + 106} ${cx - 102},${hy + 106} ${cx - 100},${hy} Z`, '#dc2626', INK, 7),
      P(`M${cx - 68},${hy - 68} L${cx + 68},${hy - 68} L${cx + 58},${hy + 74} L${cx - 58},${hy + 74} Z`, '#facc15', INK, 5),
      rect(cx - 52, hy - 22, 38, 16, '#38bdf8', 3.5, 4), rect(cx + 14, hy - 22, 38, 16, '#38bdf8', 3.5, 4),
    ],
    details: ({ cx, top }) => [circ(cx, top + 130, 34, '#38bdf8', 5), circ(cx, top + 130, 16, '#ffffff', 2), rect(cx - 180, top + 240, 360, 32, '#facc15', 4, 0)] },

  { name: 'hulk', label: 'Hulk', form: 'brute', coat: '#16a34a', face: 'rage',
    shoes: sh('furBoots', '#16a34a', '#14532d', '#7c3aed'),
    hat: spikyHair('#18181b', 0.9),
    details: ({ cx, top, bot }) => [rect(cx - 210, bot - 110, 420, 120, '#7c3aed', 5, 0), L(`M${cx - 120},${top + 130} Q${cx - 40},${top + 170} ${cx},${top + 140} Q${cx + 40},${top + 170} ${cx + 120},${top + 130}`, 5, '#14532d')] },

  { name: 'spider_man', label: 'Spider-Man', form: 'teen', coat: '#ef4444', face: 'standard',
    shoes: sh('sport', '#ef4444', '#1d4ed8', '#ffffff'),
    hat: maskFull('#ef4444', '#ffffff', ''),
    details: ({ cx, top, bot }) => [rect(cx - 180, top + 210, 360, bot - top - 190, '#2563eb', 4, 0), circ(cx, top + 120, 22, '#18181b', 3)] },

  { name: 'batman', label: 'Batman', form: 'chad', coat: '#334155', face: 'stern',
    shoes: sh('boots', '#1e293b', '#0f172a', '#facc15', true),
    hat: ({ cx, hy }) => [
      P(`M${cx - 102},${hy + 10} C${cx - 104},${hy - 112} ${cx + 104},${hy - 112} ${cx + 102},${hy + 10} L${cx + 58},${hy + 10} L${cx},${hy + 32} L${cx - 58},${hy + 10} Z`, '#1e293b', INK, 7),
      poly([[cx - 94, hy - 48], [cx - 86, hy - 166], [cx - 34, hy - 86]], '#1e293b', 6.5),
      poly([[cx + 94, hy - 48], [cx + 86, hy - 166], [cx + 34, hy - 86]], '#1e293b', 6.5),
      poly([[cx - 52, hy - 22], [cx - 18, hy - 12], [cx - 48, hy - 4]], '#ffffff', 3),
      poly([[cx + 52, hy - 22], [cx + 18, hy - 12], [cx + 48, hy - 4]], '#ffffff', 3),
    ],
    behind: capeBehind('#0f172a'),
    details: ({ cx, top, bot }) => [circ(cx, top + 124, 34, '#facc15', 4.5), rect(cx - 190, top + (bot - top) * 0.72, 380, 30, '#facc15', 4, 0)] },

  { name: 'superman', label: 'Superman', form: 'chad', coat: '#2563eb', face: 'happy',
    shoes: sh('boots', '#dc2626', '#7f1d1d', '#facc15', true),
    hat: ({ cx, hy }) => [P(`M${cx - 96},${hy - 28} C${cx - 90},${hy - 122} ${cx + 90},${hy - 122} ${cx + 96},${hy - 28} Q${cx},${hy - 62} ${cx - 96},${hy - 28} Z`, '#18181b', INK, 6.5), P(`M${cx - 8},${hy - 58} Q${cx + 22},${hy - 32} ${cx - 6},${hy - 22}`, 'none', INK, 7)],
    behind: capeBehind('#dc2626'),
    details: ({ cx, top, bot }) => [poly([[cx, top + 84], [cx + 48, top + 114], [cx, top + 174], [cx - 48, top + 114]], '#facc15', 5), `<text x="${cx}" y="${top + 144}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="44" fill="#dc2626">S</text>`, rect(cx - 190, bot - 80, 380, 90, '#dc2626', 4, 0), rect(cx - 190, bot - 96, 380, 22, '#facc15', 3.5, 0)] },

  { name: 'thor', label: 'Thor', form: 'chad', coat: '#334155', face: 'cool',
    shoes: sh('armored', '#475569', '#0f172a', '#ef4444', true),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 34} C${cx - 96},${hy - 124} ${cx + 96},${hy - 124} ${cx + 98},${hy - 34} Z`, '#cbd5e1', INK, 6.5), poly([[cx - 96, hy - 62], [cx - 156, hy - 126], [cx - 82, hy - 96]], '#f8fafc', 5.5), poly([[cx + 96, hy - 62], [cx + 156, hy - 126], [cx + 82, hy - 96]], '#f8fafc', 5.5)],
    behind: capeBehind('#b91c1c'),
    details: ({ cx, top }) => [circ(cx - 56, top + 100, 22, '#cbd5e1', 4), circ(cx + 56, top + 100, 22, '#cbd5e1', 4), circ(cx - 56, top + 175, 22, '#cbd5e1', 4), circ(cx + 56, top + 175, 22, '#cbd5e1', 4)],
    props: ({ cx, top }) => [pole(cx + 170, top + 140, cx + 170, top + 240, '#78350f', 12), rect(cx + 132, top + 84, 76, 56, '#94a3b8', 5, 8)] },

  { name: 'captain_america', label: 'Captain America', form: 'chad', coat: '#1d4ed8', face: 'cool',
    shoes: sh('boots', '#dc2626', '#7f1d1d', '#ffffff', true),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 18} C${cx - 100},${hy - 120} ${cx + 100},${hy - 120} ${cx + 98},${hy - 18} Z`, '#1d4ed8', INK, 6.5), `<text x="${cx}" y="${hy - 54}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="42" fill="#ffffff">A</text>`],
    details: ({ cx, top, bot }) => [rect(cx - 180, top + 190, 360, 28, '#ef4444', 3, 0), rect(cx - 180, top + 218, 360, 28, '#ffffff', 3, 0), `<text x="${cx}" y="${top + 154}" text-anchor="middle" font-size="68" fill="#ffffff">★</text>`],
    props: ({ cx, top }) => [circ(cx + 166, top + 170, 56, '#dc2626', 5), circ(cx + 166, top + 170, 38, '#ffffff', 4), circ(cx + 166, top + 170, 22, '#1d4ed8', 3.5)] },

  { name: 'deadpool', label: 'Deadpool', form: 'standard', coat: '#dc2626', face: 'standard',
    shoes: sh('highTops', '#dc2626', '#18181b', '#f8fafc'),
    hat: maskFull('#dc2626', '#ffffff', ''),
    details: uniformDet('#78350f', null, '#dc2626'),
    behind: ({ cx, top }) => [pole(cx - 140, top - 110, cx + 80, top + 190, '#cbd5e1', 12), pole(cx + 140, top - 110, cx - 80, top + 190, '#cbd5e1', 12)] },

  { name: 'wolverine', label: 'Wolverine', form: 'chad', coat: '#facc15', face: 'rage',
    shoes: sh('boots', '#2563eb', '#1e3a8a', '#facc15'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 16} C${cx - 102},${hy - 122} ${cx + 102},${hy - 122} ${cx + 98},${hy - 16} Z`, '#facc15', INK, 6.5), poly([[cx - 96, hy - 34], [cx - 134, hy - 134], [cx - 34, hy - 70]], '#18181b', 5.5), poly([[cx + 96, hy - 34], [cx + 134, hy - 134], [cx + 34, hy - 70]], '#18181b', 5.5)],
    details: ({ cx, top }) => [poly([[cx - 170, top + 120], [cx - 60, top + 146], [cx - 170, top + 172]], '#18181b', 3), poly([[cx + 170, top + 120], [cx + 60, top + 146], [cx + 170, top + 172]], '#18181b', 3), rect(cx - 190, top + 270, 380, 32, '#dc2626', 4, 0)] },

  { name: 'the_flash', label: 'The Flash', form: 'teen', coat: '#dc2626', face: 'grin',
    shoes: sh('sport', '#facc15', '#dc2626', '#ffffff'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 20} C${cx - 100},${hy - 122} ${cx + 100},${hy - 122} ${cx + 98},${hy - 20} Z`, '#dc2626', INK, 6.5), poly([[cx - 96, hy - 48], [cx - 144, hy - 94], [cx - 88, hy - 76]], '#facc15', 4.5), poly([[cx + 96, hy - 48], [cx + 144, hy - 94], [cx + 88, hy - 76]], '#facc15', 4.5)],
    details: ({ cx, top }) => [circ(cx, top + 130, 40, '#ffffff', 4.5), poly([[cx + 12, top + 96], [cx - 18, top + 134], [cx + 2, top + 134], [cx - 12, top + 166], [cx + 22, top + 126], [cx, top + 126]], '#facc15', 3)] },
];
