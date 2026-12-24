// SHEET 29 — ATLET & LEGENDA OLAHRAGA DUNIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, helmet, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'ronaldo_cr7', label: 'Cristiano Ronaldo (CR7)', form: 'chad', coat: '#dc2626', face: 'cool',
    shoes: sh('sport', '#b91c1c', '#14532d', '#facc15'),
    hat: libHair('spiky', '#1c1917'),
    details: uniformDet('#16a34a', null, '#facc15', '7') },

  { name: 'lionel_messi', label: 'Lionel Messi', form: 'standard', coat: '#38bdf8', face: 'happy',
    shoes: sh('sport', '#0284c7', '#ffffff', '#facc15'),
    hat: libHair('sidePart', '#3b2416'),
    details: ({ cx, top, bot }) => [rect(cx - 90, top + 10, 48, bot - top, '#ffffff', 2.5, 0), rect(cx + 42, top + 10, 48, bot - top, '#ffffff', 2.5, 0), `<text x="${cx}" y="${top + 200}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="64" fill="#1e3a8a" stroke="#ffffff" stroke-width="4" paint-order="stroke">10</text>`] },

  { name: 'mike_tyson', label: 'Mike Tyson', form: 'brute', coat: '#18181b', face: 'rage',
    shoes: sh('highTops', '#18181b', '#ffffff', '#ef4444'),
    hat: libHair('buzz', '#18181b'),
    details: ({ cx, top, bot }) => [rect(cx - 190, bot - 100, 380, 110, '#18181b', 4, 0), rect(cx - 190, bot - 110, 380, 20, '#ffffff', 3, 0)],
    props: ({ cx, top }) => [circ(cx + 188, top + 230, 42, '#dc2626', 5), circ(cx - 188, top + 230, 42, '#dc2626', 5)] },

  { name: 'bruce_lee', label: 'Bruce Lee', form: 'chad', coat: '#facc15', face: 'rage',
    shoes: sh('sport', '#facc15', '#18181b', '#ffffff'),
    hat: libHair('bowlCut', '#18181b'),
    details: ({ cx, top, bot }) => [rect(cx - 140, top + 10, 26, bot - top, '#18181b', 2, 0), rect(cx + 114, top + 10, 26, bot - top, '#18181b', 2, 0)] },

  { name: 'jackie_chan', label: 'Jackie Chan', form: 'standard', coat: '#f8fafc', face: 'happy',
    shoes: sh('slippers', '#18181b', '#f8fafc', '#dc2626'),
    hat: libHair('sidePart', '#18181b'),
    details: ({ cx, top }) => [...[0, 1, 2, 3].map(i => L(`M${cx - 44},${top + 70 + i * 52} L${cx + 44},${top + 70 + i * 52}`, 6, '#18181b'))] },

  { name: 'pembalap_f1', label: 'Pembalap F1', form: 'standard', coat: '#dc2626', face: 'standard',
    shoes: sh('sport', '#b91c1c', '#18181b', '#facc15'),
    hat: helmet('#dc2626', '#facc15', '#0f172a', 'F1'),
    details: ({ cx, top }) => [rect(cx - 180, top + 120, 360, 24, '#ffffff', 3, 0), rect(cx - 180, top + 220, 360, 24, '#facc15', 3, 0)] },

  { name: 'michael_jordan', label: 'Michael Jordan-style', form: 'chad', coat: '#b91c1c', face: 'cool',
    shoes: sh('highTops', '#dc2626', '#ffffff', '#18181b'),
    details: uniformDet('#18181b', null, '#ffffff', '23') },

  { name: 'usain_bolt', label: 'Usain Bolt', form: 'noodle', coat: '#facc15', face: 'grin',
    shoes: sh('sport', '#16a34a', '#ffffff', '#facc15'),
    hat: libHair('buzz', '#18181b'),
    details: ({ cx, top }) => [rect(cx - 140, top + 140, 280, 32, '#16a34a', 3.5, 0), rect(cx - 140, top + 172, 280, 18, '#18181b', 3, 0)] },

  { name: 'valentino_rossi', label: 'Pembalap MotoGP #46', form: 'standard', coat: '#bef264', face: 'grin',
    shoes: sh('boots', '#84cc16', '#1e3a8a', '#facc15', true),
    hat: helmet('#bef264', '#2563eb', '#0f172a', '46'),
    details: uniformDet('#2563eb', null, '#1e3a8a', '46') },

  { name: 'khabib_mma', label: 'Petarung MMA Papakha', form: 'chad', coat: '#1e3a8a', face: 'stern',
    shoes: sh('furBoots', '#f8fafc', '#1e3a8a', '#e2e8f0'),
    hat: ({ cx, hy }) => [P(`M${cx - 122},${hy - 20} C${cx - 134},${hy - 146} ${cx + 134},${hy - 146} ${cx + 122},${hy - 20} Z`, '#f8fafc', INK, 7)],
    details: uniformDet('#dc2626', null, '#facc15') },
];
