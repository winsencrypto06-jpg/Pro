// SHEET 27 — TOKOH SOSMED & YOUTUBER POPULER DUNIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, cap, shades, glassesRound, jacketSplit, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'mrbeast', label: 'MrBeast', form: 'standard', coat: '#0ea5e9', face: 'grin',
    shoes: sh('sneakers', '#0ea5e9', '#ffffff', '#ec4899'),
    hat: libHair('sidePart', '#5c4028'),
    details: ({ cx, top }) => [circ(cx, top + 145, 44, '#ec4899', 4.5), `<text x="${cx}" y="${top + 160}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="34" fill="#ffffff">$</text>`],
    props: ({ cx, top }) => [rect(cx + 120, top + 140, 102, 72, '#22c55e', 5, 8), `<text x="${cx + 171}" y="${top + 188}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="36" fill="#ffffff">$1M</text>`] },

  { name: 'ishowspeed', label: 'IShowSpeed', form: 'teen', coat: '#dc2626', face: 'hysterical',
    shoes: sh('sport', '#dc2626', '#ffffff', '#16a34a'),
    hat: libHair('dreads', '#18181b'),
    details: uniformDet('#16a34a', null, '#facc15', '7') },

  { name: 'khaby_lame', label: 'Khaby Lame', form: 'standard', coat: '#334155', face: 'deadInside',
    shoes: sh('sneakers', '#475569', '#ffffff', '#38bdf8'),
    hat: libHair('fade', '#18181b'),
    details: jacketSplit('#f8fafc', null) },

  { name: 'salt_bae', label: 'Salt Bae', form: 'standard', coat: '#f8fafc', face: 'cool',
    shoes: sh('formal', '#1e293b', '#09090b', '#f8fafc', true),
    hat: libHair('slickBack', '#18181b'),
    faceTop: glassesRound('#18181b'),
    details: ({ cx, top }) => [poly([[cx - 42, top + 12], [cx + 42, top + 12], [cx, top + 90]], '#f4d6b8', 3.5)] },

  { name: 'uncle_roger', label: 'Uncle Roger', form: 'standard', coat: '#f97316', face: 'smirk',
    shoes: sh('loafers', '#f97316', '#7c2d12', '#fef08a'),
    hat: libHair('sidePart', '#18181b'),
    details: ({ cx, top }) => [poly([[cx - 40, top + 12], [cx + 40, top + 12], [cx, top + 66]], '#ea580c', 3.5), `<text x="${cx}" y="${top + 170}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="30" fill="#ffffff">MSG</text>`] },

  { name: 'gordon_ramsay', label: 'Gordon Ramsay', form: 'chad', coat: '#f8fafc', face: 'rage',
    shoes: sh('clog', '#2563eb', '#0f172a', '#ffffff'),
    hat: libHair('spiky', '#eab308'),
    details: ({ cx, top }) => [...[0, 1, 2, 3].map(i => circ(cx - 24, top + 80 + i * 54, 7, '#18181b', 2.5)), ...[0, 1, 2, 3].map(i => circ(cx + 24, top + 80 + i * 54, 7, '#18181b', 2.5))] },

  { name: 'elon_musk', label: 'Elon Musk', form: 'standard', coat: '#18181b', face: 'smirk',
    shoes: sh('formal', '#0ea5e9', '#0c4a6e', '#ffffff', true),
    hat: libHair('sidePart', '#3b2416'),
    details: ({ cx, top }) => [`<text x="${cx}" y="${top + 170}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="68" fill="#ffffff">X</text>`] },

  { name: 'steve_jobs', label: 'Steve Jobs', form: 'standard', coat: '#1e293b', face: 'cool',
    shoes: sh('sneakers', '#64748b', '#ffffff', '#e2e8f0'),
    hat: libHair('baldTufts', '#94a3b8'),
    faceTop: glassesRound('#64748b'),
    details: ({ cx, top }) => [rect(cx - 60, top + 4, 120, 44, '#0f172a', 4, 8)] },

  { name: 'mark_zuck', label: 'Mark Zuckerberg', form: 'standard', coat: '#64748b', face: 'awkward',
    shoes: sh('loafers', '#2563eb', '#1e3a8a', '#e2e8f0'),
    hat: libHair('curlyCrop', '#78350f'),
    details: ({ cx, top }) => [`<text x="${cx}" y="${top + 165}" text-anchor="middle" font-family="Arial Black,sans-serif" font-weight="900" font-size="44" fill="#38bdf8">∞</text>`] },

  { name: 'kai_cenat', label: 'Streamer Hype', form: 'teen', coat: '#eab308', face: 'hysterical',
    shoes: sh('highTops', '#eab308', '#ffffff', '#18181b'),
    hat: libHair('dreads', '#18181b'),
    details: jacketSplit('#18181b', '#facc15', 'LIVE') },
];
