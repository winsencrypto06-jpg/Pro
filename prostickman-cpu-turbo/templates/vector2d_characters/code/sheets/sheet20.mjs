// SHEET 20 — TOKOH POPULER SOSMED & HIBURAN INDONESIA (10 karakter)
import { INK, P, L, poly, rect, circ, hl, pole, C, libHair, spikyHair, cap, shades, jacketSplit, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'konten_kreator', label: 'Konten Kreator Gimbal', form: 'teen', coat: '#06b6d4', face: 'happy',
    shoes: sh('sneakers', '#06b6d4', '#ffffff', '#f43f5e'),
    hat: libHair('spiky', '#271e1a'),
    details: jacketSplit('#ffffff', '#f43f5e', 'REC'),
    props: ({ cx, top }) => [pole(cx + 150, top + 180, cx + 150, top + 80, '#18181b', 8), rect(cx + 126, top + 40, 48, 72, '#18181b', 4, 8), rect(cx + 132, top + 48, 36, 56, '#38bdf8', 2, 4)] },

  { name: 'food_vlogger', label: 'Food Vlogger Indo', form: 'dad', coat: '#f97316', face: 'grin',
    shoes: sh('sport', '#f97316', '#ffffff', '#dc2626'),
    hat: cap('#ea580c', '#18181b'),
    details: ({ cx, top }) => [`<text x="${cx}" y="${top + 160}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="34" fill="#ffffff" stroke="${INK}" stroke-width="3" paint-order="stroke">MANTAP</text>`] },

  { name: 'sultan_flexing', label: 'Sultan Crazy Rich', form: 'standard', coat: '#eab308', face: 'cool',
    shoes: sh('formal', '#eab308', '#713f12', '#ffffff', true),
    hat: libHair('slickBack', '#18181b'),
    faceTop: shades('#facc15'),
    details: uniformDet('#713f12', '#18181b', '#ffffff'),
    props: ({ cx, top }) => [rect(cx + 115, top + 130, 96, 56, '#22c55e', 4.5, 6), `<text x="${cx + 163}" y="${top + 170}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="32" fill="#ffffff">Rp</text>`] },

  { name: 'pengacara_bling', label: 'Pengacara Nyentrik', form: 'dad', coat: '#d946ef', face: 'smirk',
    shoes: sh('formal', '#d946ef', '#701a75', '#facc15', true),
    hat: libHair('pompadour', '#18181b'),
    details: uniformDet('#701a75', '#facc15', '#38bdf8') },

  { name: 'pesulap_merah', label: 'Pesulap Merah-style', form: 'standard', coat: '#dc2626', face: 'cool',
    shoes: sh('boots', '#dc2626', '#450a0a', '#facc15', true),
    hat: spikyHair('#ef4444', 1.05),
    details: uniformDet('#18181b', '#18181b', '#facc15') },

  { name: 'dukun_komedi', label: 'Dukun Komedi', form: 'elder', coat: '#581c87', face: 'smirk',
    shoes: sh('pointed', '#6b21a8', '#2e1065', '#facc15'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 32} C${cx - 92},${hy - 122} ${cx + 92},${hy - 122} ${cx + 98},${hy - 32} Z`, '#78350f', INK, 6.5), L(`M${cx - 94},${hy - 46} Q${cx},${hy - 62} ${cx + 94},${hy - 46}`, 6, '#facc15')],
    details: ({ cx, top }) => [...[-50, -25, 0, 25, 50].map(dx => circ(cx + dx, top + 90 + Math.abs(dx) * 0.4, 12, '#b45309', 3.5))] },

  { name: 'chef_galak', label: 'Chef Juri Galak', form: 'chad', coat: '#18181b', face: 'rage',
    shoes: sh('clog', '#dc2626', '#18181b', '#ffffff'),
    hat: libHair('spiky', '#18181b'),
    details: ({ cx, top }) => [L(`M${cx - 34},${top + 40} L${cx - 34},${top + 320} M${cx + 34},${top + 40} L${cx + 34},${top + 320}`, 3, '#475569'), ...[0, 1, 2, 3].map(i => circ(cx - 22, top + 80 + i * 56, 7, '#ef4444', 2.5)), ...[0, 1, 2, 3].map(i => circ(cx + 22, top + 80 + i * 56, 7, '#ef4444', 2.5))] },

  { name: 'komika_standup', label: 'Komika Stand-Up', form: 'standard', coat: '#4f46e5', face: 'hysterical',
    shoes: sh('sneakers', '#4f46e5', '#ffffff', '#facc15'),
    hat: libHair('curlyCrop', '#1c1917'),
    details: jacketSplit('#f8fafc', null),
    props: ({ cx, top }) => [pole(cx + 150, top + 140, cx + 150, top + 240, '#334155', 9), circ(cx + 150, top + 126, 20, '#94a3b8', 4.5)] },

  { name: 'streamer_rgb', label: 'Streamer Gaming RGB', form: 'teen', coat: '#7c3aed', face: 'starstruck',
    shoes: sh('highTops', '#7c3aed', '#ffffff', '#22d3ee'),
    hat: ({ cx, hy }) => [P(`M${cx - 104},${hy - 20} C${cx - 104},${hy - 134} ${cx + 104},${hy - 134} ${cx + 104},${hy - 20}`, 'none', '#22d3ee', 14), rect(cx - 122, hy - 36, 30, 62, '#ec4899', 5, 10), rect(cx + 92, hy - 36, 30, 62, '#ec4899', 5, 10)],
    details: jacketSplit('#18181b', '#22d3ee', 'GG') },

  { name: 'dj_horeg', label: 'DJ Sound Horeg', form: 'standard', coat: '#10b981', face: 'cool',
    shoes: sh('sport', '#10b981', '#ffffff', '#f43f5e'),
    hat: libHair('mohawk', '#ec4899'),
    faceTop: shades('#22d3ee'),
    details: jacketSplit('#18181b', '#facc15', 'BASS') },
];
