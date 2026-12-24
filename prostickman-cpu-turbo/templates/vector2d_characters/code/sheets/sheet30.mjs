// SHEET 30 — ANIME POPULER #2 (Sukuna, Zoro, Denji, Ultraman, Godzilla) + IKON SPESIAL DUNIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, spikyHair, glassesRound, capeBehind, jacketSplit, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  // 1. Ryomen Sukuna (JJK) — white-black open kimono, facial tattoo lines, dark traditional sandals
  { name: 'sukuna_jjk', label: 'Sukuna (JJK)', form: 'chad', coat: '#f8fafc', face: 'smirk',
    shoes: sh('sandals', '#be123c', '#18181b', '#f8fafc'),
    hat: spikyHair('#f472b6', 1.0),
    faceTop: ({ cx, hy }) => [L(`M${cx - 64},${hy - 44} L${cx - 44},${hy - 30} M${cx + 64},${hy - 44} L${cx + 44},${hy - 30} M${cx - 72},${hy + 12} L${cx - 48},${hy + 12} M${cx + 72},${hy + 12} L${cx + 48},${hy + 12}`, 5, '#18181b')],
    details: ({ cx, top, bot }) => [L(`M${cx - 90},${top + 10} L${cx + 80},${bot - 80} M${cx + 90},${top + 10} L${cx - 80},${bot - 80}`, 14, '#18181b'), rect(cx - 180, top + (bot - top) * 0.66, 360, 32, '#18181b', 4, 0)] },

  // 2. Roronoa Zoro (One Piece) — green hair, dark green open samurai robe, red sash, 3 katanas, black martial arts boots
  { name: 'zoro_op', label: 'Zoro (One Piece)', form: 'chad', coat: '#15803d', face: 'stern',
    shoes: sh('boots', '#14532d', '#052e16', '#dc2626'),
    hat: spikyHair('#22c55e', 0.9),
    details: ({ cx, top, bot }) => [rect(cx - 180, top + (bot - top) * 0.64, 360, 42, '#dc2626', 4, 0)],
    props: ({ cx, top }) => [pole(cx + 120, top + 240, cx + 220, top + 190, '#18181b', 8), pole(cx + 120, top + 260, cx + 220, top + 214, '#dc2626', 8), pole(cx + 120, top + 280, cx + 220, top + 238, '#f8fafc', 8)] },

  // 3. Denji (Chainsaw Man) — blonde messy hair, white collared shirt, black tie, ripcord, white-red skate sneakers
  { name: 'denji_csm', label: 'Denji (Chainsaw Man)', form: 'teen', coat: '#f8fafc', face: 'grin',
    shoes: sh('sneakers', '#f8fafc', '#dc2626', '#ef4444'),
    hat: spikyHair('#facc15', 1.0),
    details: ({ cx, top }) => [poly([[cx - 12, top + 22], [cx + 12, top + 22], [cx + 16, top + 170], [cx, top + 196], [cx - 16, top + 170]], '#18181b', 3.5), circ(cx, top + 112, 16, '#ef4444', 4)] },

  // 4. Ultraman — silver-red suit, glowing blue color timer, silver-red armored boots
  { name: 'ultraman', label: 'Ultraman', form: 'chad', coat: '#dc2626', face: 'standard',
    shoes: sh('armored', '#dc2626', '#94a3b8', '#38bdf8', true),
    hat: ({ cx, hy }) => [
      P(`M${cx - 100},${hy} C${cx - 102},${hy - 116} ${cx + 102},${hy - 116} ${cx + 100},${hy} C${cx + 102},${hy + 108} ${cx - 102},${hy + 108} ${cx - 100},${hy} Z`, '#cbd5e1', INK, 7),
      rect(cx - 12, hy - 140, 24, 96, '#cbd5e1', 5, 6),
      P(`M${cx - 64},${hy - 14} Q${cx - 34},${hy - 34} ${cx - 14},${hy - 6} Q${cx - 38},${hy + 12} ${cx - 64},${hy - 14} Z`, '#fef08a', INK, 4),
      P(`M${cx + 64},${hy - 14} Q${cx + 34},${hy - 34} ${cx + 14},${hy - 6} Q${cx + 38},${hy + 12} ${cx + 64},${hy - 14} Z`, '#fef08a', INK, 4),
    ],
    details: ({ cx, top }) => [poly([[cx - 160, top + 30], [cx, top + 180], [cx + 160, top + 30], [cx + 160, top + 110], [cx, top + 240], [cx - 160, top + 110]], '#cbd5e1', 4), circ(cx, top + 130, 24, '#38bdf8', 4.5)] },

  // 5. Godzilla — dark kaiju scales, glowing cyan dorsal fins
  { name: 'godzilla', label: 'Godzilla Kaiju', form: 'brute', coat: '#334155', face: 'rage',
    shoes: sh('furBoots', '#334155', '#0f172a', '#38bdf8'),
    hat: spikyHair('#38bdf8', 1.2),
    details: ({ cx, top }) => [L(`M${cx - 140},${top + 110} Q${cx},${top + 135} ${cx + 140},${top + 110} M${cx - 140},${top + 190} Q${cx},${top + 215} ${cx + 140},${top + 190} M${cx - 140},${top + 270} Q${cx},${top + 295} ${cx + 140},${top + 270}`, 6, '#38bdf8')] },

  // 6. Santa Claus
  { name: 'santa_claus', label: 'Santa Claus', form: 'bigboi', coat: '#dc2626', face: 'happy',
    shoes: sh('furBoots', '#dc2626', '#18181b', '#ffffff'),
    hat: ({ cx, hy }) => [P(`M${cx - 102},${hy - 38} Q${cx},${hy - 170} ${cx + 128},${hy - 62} L${cx + 98},${hy - 38} Z`, '#dc2626', INK, 6.5), rect(cx - 106, hy - 54, 212, 24, '#ffffff', 4.5, 10), circ(cx + 132, hy - 60, 20, '#ffffff', 4.5)],
    details: ({ cx, top, bot }) => [rect(cx - 26, top + 10, 52, bot - top, '#ffffff', 3.5, 0), rect(cx - 210, top + (bot - top) * 0.66, 420, 34, '#18181b', 4, 0), rect(cx - 28, top + (bot - top) * 0.64, 56, 38, '#facc15', 4, 4)] },

  // 7. Jack Sparrow-style
  { name: 'jack_sparrow', label: 'Jack Sparrow-style', form: 'standard', coat: '#78350f', face: 'smirk',
    shoes: sh('boots', '#78350f', '#291003', '#dc2626'),
    hat: ({ cx, hy }) => [P(`M${cx - 134},${hy - 36} Q${cx},${hy - 142} ${cx + 134},${hy - 36} Z`, '#3b2416', INK, 6.5), rect(cx - 100, hy - 50, 200, 18, '#dc2626', 3.5, 4)],
    details: jacketSplit('#f8fafc', '#dc2626') },

  // 8. Harry Potter-style
  { name: 'harry_potter', label: 'Harry Potter-style', form: 'teen', coat: '#1e293b', face: 'happy',
    shoes: sh('loafers', '#991b1b', '#18181b', '#facc15'),
    hat: libHair('spiky', '#18181b'),
    faceTop: glassesRound('#18181b'),
    details: ({ cx, top }) => [rect(cx - 90, top + 14, 180, 36, '#dc2626', 4, 6), rect(cx + 22, top + 46, 44, 150, '#dc2626', 4, 6), rect(cx + 22, top + 86, 44, 22, '#facc15', 2.5, 0), rect(cx + 22, top + 136, 44, 22, '#facc15', 2.5, 0)] },

  // 9. Gandalf-style
  { name: 'gandalf_wizard', label: 'Gandalf-style', form: 'elder', coat: '#64748b', face: 'stern',
    shoes: sh('pointed', '#64748b', '#1e293b', '#38bdf8'),
    hat: ({ cx, hy }) => [P(`M${cx - 138},${hy - 34} L${cx},${hy - 196} L${cx + 138},${hy - 34} Q${cx},${hy - 12} ${cx - 138},${hy - 34} Z`, '#64748b', INK, 7)],
    details: uniformDet('#334155', null, '#cbd5e1'),
    props: ({ cx, top }) => [pole(cx + 165, top - 60, cx + 165, 1000, '#78350f', 11), circ(cx + 165, top - 72, 22, '#38bdf8', 4)] },

  // 10. Agen Rahasia 007
  { name: 'agent_007', label: 'Agen Rahasia 007', form: 'chad', coat: '#0f172a', face: 'cool',
    shoes: sh('formal', '#1e293b', '#09090b', '#e2e8f0', true),
    hat: libHair('slickBack', '#271e1a'),
    details: ({ cx, top }) => [poly([[cx - 44, top + 12], [cx + 44, top + 12], [cx, top + 146]], '#f8fafc', 3.5), poly([[cx, top + 48], [cx - 26, top + 34], [cx - 26, top + 62]], '#18181b', 3), poly([[cx, top + 48], [cx + 26, top + 34], [cx + 26, top + 62]], '#18181b', 3)] },
];
