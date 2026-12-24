// SHEET 28 — ARTIS MUSIK & SELEBRITI POP DUNIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, spikyHair, cap, shades, jacketSplit, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'michael_jackson', label: 'Michael Jackson', form: 'standard', coat: '#dc2626', face: 'cool',
    shoes: sh('formal', '#dc2626', '#18181b', '#ffffff', true),
    hat: ({ cx, hy }) => [P(`M${cx - 118},${hy - 38} Q${cx},${hy - 58} ${cx + 118},${hy - 38} L${cx + 80},${hy - 118} Q${cx},${hy - 134} ${cx - 80},${hy - 118} Z`, '#18181b', INK, 6.5), rect(cx - 84, hy - 58, 168, 16, '#f8fafc', 3, 2)],
    details: ({ cx, top, bot }) => [poly([[cx - 90, top + 16], [cx, top + 210], [cx + 90, top + 16], [cx + 50, top + 16], [cx, top + 140], [cx - 50, top + 16]], '#18181b', 4)] },

  { name: 'freddie_mercury', label: 'Freddie Mercury', form: 'chad', coat: '#facc15', face: 'shout',
    shoes: sh('sport', '#facc15', '#ffffff', '#dc2626'),
    hat: libHair('slickBack', '#18181b'),
    faceTop: ({ cx, hy }) => [rect(cx - 26, hy + 16, 52, 14, '#18181b', 3, 4)],
    details: ({ cx, top }) => [...[0, 1, 2, 3].map(i => rect(cx - 72, top + 70 + i * 54, 144, 14, '#eab308', 3, 4))] },

  { name: 'taylor_swift', label: 'Taylor Swift', form: 'lady', coat: '#ec4899', face: 'happy',
    shoes: sh('heels', '#ec4899', '#831843', '#facc15', true),
    hat: libHair('longStraight', '#facc15'),
    details: ({ cx, top }) => [circ(cx - 40, top + 110, 10, '#ffffff', 0), circ(cx + 42, top + 170, 12, '#fde047', 0), circ(cx - 20, top + 240, 10, '#ffffff', 0)],
    props: ({ cx, top }) => [circ(cx + 150, top + 180, 42, '#f472b6', 5), pole(cx + 150, top + 138, cx + 150, top + 50, '#78350f', 9)] },

  { name: 'kpop_boy', label: 'K-Pop Boyband Idol', form: 'teen', coat: '#8b5cf6', face: 'smirk',
    shoes: sh('highTops', '#8b5cf6', '#ffffff', '#38bdf8'),
    hat: libHair('curtains90', '#38bdf8'),
    details: uniformDet('#4c1d95', '#f8fafc', '#facc15') },

  { name: 'kpop_girl', label: 'K-Pop Girlband Idol', form: 'teengirl', coat: '#f43f5e', face: 'happy',
    shoes: sh('heels', '#f43f5e', '#881337', '#ffffff', true),
    hat: libHair('ponytail', '#f472b6'),
    details: ({ cx, top }) => [rect(cx - 170, top + 190, 340, 26, '#ffffff', 3, 0)] },

  { name: 'eminem', label: 'Eminem', form: 'standard', coat: '#475569', face: 'stern',
    shoes: sh('highTops', '#64748b', '#ffffff', '#ef4444'),
    hat: cap('#18181b', '#475569'),
    details: jacketSplit('#f8fafc', null) },

  { name: 'snoop_dogg', label: 'Snoop Dogg', form: 'noodle', coat: '#1d4ed8', face: 'cool',
    shoes: sh('sneakers', '#1d4ed8', '#ffffff', '#facc15'),
    hat: libHair('dreads', '#18181b'),
    faceTop: shades('#eab308'),
    details: ({ cx, top }) => [P(`M${cx - 66},${top + 20} Q${cx},${top + 160} ${cx + 66},${top + 20}`, 'none', '#facc15', 10)] },

  { name: 'bob_marley', label: 'Bob Marley', form: 'standard', coat: '#16a34a', face: 'happy',
    shoes: sh('sandals', '#15803d', '#7f1d1d', '#facc15'),
    hat: ({ cx, hy }) => [P(`M${cx - 102},${hy - 32} C${cx - 98},${hy - 144} ${cx + 98},${hy - 144} ${cx + 102},${hy - 32} Z`, '#dc2626', INK, 6.5), rect(cx - 98, hy - 74, 196, 22, '#facc15', 3, 0), rect(cx - 100, hy - 52, 200, 22, '#16a34a', 3, 0)],
    details: ({ cx, top }) => [rect(cx - 180, top + 140, 360, 26, '#facc15', 3, 0), rect(cx - 180, top + 166, 360, 26, '#dc2626', 3, 0)] },

  { name: 'billie_eilish', label: 'Billie Eilish', form: 'teengirl', coat: '#84cc16', face: 'deadInside',
    shoes: sh('highTops', '#84cc16', '#18181b', '#ffffff'),
    hat: libHair('longStraight', '#84cc16'),
    details: jacketSplit('#18181b', '#a3e635') },

  { name: 'elvis_presley', label: 'Elvis Presley', form: 'chad', coat: '#f8fafc', face: 'smirk',
    shoes: sh('formal', '#2563eb', '#1e3a8a', '#facc15', true),
    hat: libHair('pompadour', '#18181b'),
    details: ({ cx, top, bot }) => [rect(cx - 180, top + (bot - top) * 0.68, 360, 32, '#eab308', 4, 0), circ(cx, top + 130, 22, '#ef4444', 3.5)] },
];
