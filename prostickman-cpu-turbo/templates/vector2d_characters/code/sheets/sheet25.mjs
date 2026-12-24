// SHEET 25 — SUPERVILLAIN & IKON FILM DUNIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, spikyHair, cap, shades, glassesRound, capeBehind, uniformDet, jacketSplit, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'doctor_doom', label: 'Doctor Doom', form: 'chad', coat: '#15803d', face: 'standard',
    shoes: sh('armored', '#15803d', '#052e16', '#cbd5e1', true),
    hat: ({ cx, hy }) => [
      P(`M${cx - 118},${hy + 80} C${cx - 130},${hy - 134} ${cx + 130},${hy - 134} ${cx + 118},${hy + 80} Z`, '#15803d', INK, 7),
      P(`M${cx - 72},${hy - 56} L${cx + 72},${hy - 56} L${cx + 62},${hy + 74} L${cx - 62},${hy + 74} Z`, '#94a3b8', INK, 5.5),
      rect(cx - 50, hy - 22, 34, 14, '#18181b', 3, 2), rect(cx + 16, hy - 22, 34, 14, '#18181b', 3, 2),
      L(`M${cx - 38},${hy + 34} L${cx + 38},${hy + 34} M${cx - 24},${hy + 24} L${cx - 24},${hy + 44} M${cx},${hy + 24} L${cx},${hy + 44} M${cx + 24},${hy + 24} L${cx + 24},${hy + 44}`, 4, '#18181b'),
    ],
    behind: capeBehind('#166534'),
    details: uniformDet('#78350f', null, '#facc15') },

  { name: 'thanos', label: 'Thanos', form: 'brute', coat: '#1e3a8a', face: 'smirk',
    shoes: sh('armored', '#eab308', '#713f12', '#7c3aed', true),
    hat: ({ cx, hy }) => [P(`M${cx - 100},${hy - 28} C${cx - 98},${hy - 126} ${cx + 98},${hy - 126} ${cx + 100},${hy - 28} Z`, '#eab308', INK, 6.5)],
    details: ({ cx, top }) => [rect(cx - 190, top + 60, 380, 44, '#eab308', 4, 0), rect(cx - 190, top + 240, 380, 36, '#eab308', 4, 0)],
    props: ({ cx, top }) => [rect(cx + 160, top + 140, 62, 74, '#eab308', 5, 12), circ(cx + 174, top + 160, 8, '#ef4444', 2), circ(cx + 192, top + 160, 8, '#3b82f6', 2), circ(cx + 208, top + 160, 8, '#22c55e', 2)] },

  { name: 'joker', label: 'Joker', form: 'standard', coat: '#7e22ce', face: 'hysterical',
    shoes: sh('pointed', '#7e22ce', '#3b0764', '#22c55e'),
    hat: spikyHair('#22c55e', 1.0),
    details: uniformDet('#3b0764', '#f97316', '#22c55e') },

  { name: 'venom', label: 'Venom', form: 'brute', coat: '#18181b', face: 'rage',
    shoes: sh('highTops', '#18181b', '#ef4444', '#ffffff'),
    hat: ({ cx, hy }) => [
      P(`M${cx - 102},${hy} C${cx - 106},${hy - 114} ${cx + 106},${hy - 114} ${cx + 102},${hy} C${cx + 106},${hy + 108} ${cx - 106},${hy + 108} ${cx - 102},${hy} Z`, '#18181b', INK, 7),
      P(`M${cx - 68},${hy - 30} Q${cx - 28},${hy - 50} ${cx - 14},${hy - 4} Q${cx - 44},${hy + 8} ${cx - 68},${hy - 30} Z`, '#ffffff', INK, 4),
      P(`M${cx + 68},${hy - 30} Q${cx + 28},${hy - 50} ${cx + 14},${hy - 4} Q${cx + 44},${hy + 8} ${cx + 68},${hy - 30} Z`, '#ffffff', INK, 4),
      P(`M${cx - 54},${hy + 32} Q${cx},${hy + 76} ${cx + 54},${hy + 32} Z`, '#ef4444', INK, 4),
    ],
    details: ({ cx, top }) => [circ(cx, top + 130, 32, '#ffffff', 4)] },

  { name: 'darth_vader', label: 'Darth Vader', form: 'chad', coat: '#18181b', face: 'standard',
    shoes: sh('armored', '#1e293b', '#09090b', '#ef4444', true),
    hat: ({ cx, hy }) => [P(`M${cx - 114},${hy + 44} L${cx - 92},${hy - 90} C${cx - 60},${hy - 134} ${cx + 60},${hy - 134} ${cx + 92},${hy - 90} L${cx + 114},${hy + 44} Z`, '#18181b', INK, 7), rect(cx - 56, hy - 22, 42, 22, '#334155', 3.5, 4), rect(cx + 14, hy - 22, 42, 22, '#334155', 3.5, 4), poly([[cx, hy + 6], [cx + 34, hy + 46], [cx - 34, hy + 46]], '#475569', 4)],
    behind: capeBehind('#09090b'),
    details: ({ cx, top }) => [rect(cx - 48, top + 110, 96, 76, '#334155', 4, 6), circ(cx - 22, top + 138, 10, '#ef4444', 2), circ(cx + 22, top + 138, 10, '#38bdf8', 2)],
    props: ({ cx, top }) => [pole(cx + 168, top + 200, cx + 168, top - 110, '#ef4444', 12)] },

  { name: 'john_wick', label: 'John Wick', form: 'standard', coat: '#1e293b', face: 'stern',
    shoes: sh('formal', '#334155', '#0f172a', '#94a3b8', true),
    hat: libHair('longStraight', '#18181b'),
    details: uniformDet('#0f172a', '#18181b', '#64748b') },

  { name: 'walter_white', label: 'Walter White', form: 'standard', coat: '#facc15', face: 'stern',
    shoes: sh('boots', '#eab308', '#713f12', '#18181b'),
    hat: ({ cx, hy }) => [rect(cx - 118, hy - 48, 236, 18, '#18181b', 5, 6), rect(cx - 76, hy - 110, 152, 64, '#18181b', 6, 8)],
    faceTop: shades('#18181b'),
    details: jacketSplit('#fde047', null) },

  { name: 'mr_bean', label: 'Mr. Bean', form: 'standard', coat: '#92400e', face: 'awkward',
    shoes: sh('formal', '#78350f', '#291003', '#dc2626', true),
    hat: libHair('sidePart', '#1c1917'),
    details: uniformDet('#451a03', '#dc2626', '#f8fafc') },

  { name: 'charlie_chaplin', label: 'Charlie Chaplin', form: 'standard', coat: '#27272a', face: 'happy',
    shoes: sh('formal', '#3f3f46', '#18181b', '#f8fafc', true),
    hat: ({ cx, hy }) => [P(`M${cx - 88},${hy - 44} C${cx - 86},${hy - 134} ${cx + 86},${hy - 134} ${cx + 88},${hy - 44} Z`, '#18181b', INK, 6.5), rect(cx - 116, hy - 50, 232, 16, '#18181b', 5, 8)],
    faceTop: ({ cx, hy }) => [rect(cx - 14, hy + 18, 28, 12, '#18181b', 2, 2)],
    details: uniformDet('#18181b', '#18181b', '#ffffff') },

  { name: 'sherlock_holmes', label: 'Sherlock Holmes', form: 'standard', coat: '#7c5c3c', face: 'smirk',
    shoes: sh('loafers', '#7c5c3c', '#3b2614', '#eab308'),
    hat: cap('#926c48', '#5c4028'),
    details: uniformDet('#451a03', '#dc2626', '#eab308'),
    props: ({ cx, top }) => [pole(cx + 150, top + 140, cx + 178, top + 204, '#78350f', 9), circ(cx + 142, top + 114, 30, '#bae6fd', 5)] },
];
