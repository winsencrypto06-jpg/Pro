// SHEET 16 — PROFESI JALANAN & OJOL INDONESIA (10 karakter, rekomendasi wajib user)
import { INK, P, L, poly, rect, circ, hl, pole, fist, C, libHair, helmet, cap, shades, jacketSplit, uniformDet, apronDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'ojek_pangkalan', label: 'Abang Ojek Pangkalan', form: 'standard', coat: '#1d4ed8', face: 'standard',
    shoes: sh('boots', '#1d4ed8', '#0f2568', '#facc15'),
    hat: helmet('#1d4ed8', '#facc15', '#0f172a'),
    details: jacketSplit('#e2e8f0', '#facc15') },

  { name: 'grab', label: 'Grab', form: 'standard', coat: '#00994d', face: 'happy',
    shoes: sh('sneakers', '#00994d', '#ffffff', '#18181b'),
    hat: helmet('#00994d', '#ffffff', '#14532d'),
    details: jacketSplit('#18181b', '#ffffff') },

  { name: 'abang_shopee', label: 'Abang Shopee', form: 'standard', coat: '#ff5500', face: 'grin',
    shoes: sh('sport', '#ff5500', '#ffffff', '#fde047'),
    hat: helmet('#ff5500', '#ffffff', '#7c2d12'),
    details: jacketSplit('#ffffff', '#ea580c'),
    props: ({ cx, top }) => [rect(cx + 125, top + 120, 96, 92, '#ff5500', 5, 10), rect(cx + 145, top + 144, 56, 44, '#ffffff', 3.5, 6)] },

  { name: 'gojek', label: 'Gojek', form: 'standard', coat: '#00b14f', face: 'smirk',
    shoes: sh('highTops', '#00b14f', '#ffffff', '#052e16'),
    hat: helmet('#00b14f', '#18181b', '#052e16'),
    details: jacketSplit('#052e16', '#4ade80') },

  { name: 'kurir_paket', label: 'Kurir Paket', form: 'standard', coat: '#dc2626', face: 'tired',
    shoes: sh('boots', '#dc2626', '#450a0a', '#f8fafc'),
    hat: cap('#dc2626', '#1e3a8a', 'EXP'),
    details: uniformDet('#1e293b', null, '#facc15', 'COD'),
    props: ({ cx, top }) => [rect(cx + 110, top + 130, 118, 96, '#d4a36a', 5, 6), L(`M${cx + 110},${top + 178} L${cx + 228},${top + 178} M${cx + 169},${top + 130} L${cx + 169},${top + 226}`, 4, '#8a5e2c')] },

  { name: 'tukang_bakso', label: 'Tukang Bakso', form: 'dad', coat: '#0ea5e9', face: 'happy',
    shoes: sh('sandals', '#0ea5e9', '#0369a1', '#fef08a'),
    hat: cap('#0284c7', '#f8fafc'),
    details: apronDet('#f8fafc', '#ef4444'),
    props: ({ cx, top }) => [P(`M${cx + 110},${top + 150} Q${cx + 168},${top + 220} ${cx + 226},${top + 150} Z`, '#f8fafc', INK, 5), circ(cx + 146, top + 144, 15, '#9a6b48', 3.5), circ(cx + 174, top + 140, 15, '#9a6b48', 3.5), circ(cx + 196, top + 146, 13, '#9a6b48', 3.5)] },

  { name: 'polantas_indo', label: 'Polantas Indonesia', form: 'standard', coat: '#926c48', face: 'stern',
    shoes: sh('formal', '#6b4828', '#26180c', '#f8fafc', true),
    hat: helmet('#f8fafc', '#1d4ed8', '#0f172a', 'POL'),
    details: uniformDet('#f8fafc', '#18181b', '#eab308') },

  { name: 'tukang_parkir', label: 'Tukang Parkir', form: 'standard', coat: '#fb923c', face: 'shout',
    shoes: sh('sandals', '#fb923c', '#7c2d12', '#fef08a'),
    hat: cap('#ea580c', '#18181b', 'P'),
    details: jacketSplit('#334155', '#fde047', 'PARKIR') },

  { name: 'supir_angkot', label: 'Supir Angkot', form: 'dad', coat: '#06b6d4', face: 'smirk',
    shoes: sh('loafers', '#06b6d4', '#164e63', '#f8fafc'),
    hat: libHair('spiky', '#1e1b18'),
    details: ({ cx, top, bot }) => [rect(cx - 104, top + 16, 48, 220, '#f8fafc', 4, 8), L(`M${cx - 94},${top + 40} L${cx - 66},${top + 40} M${cx - 94},${top + 60} L${cx - 66},${top + 60}`, 3.5, '#ef4444')] },

  { name: 'supir_bus_akap', label: 'Supir Bus AKAP', form: 'chad', coat: '#1d4ed8', face: 'cool',
    shoes: sh('formal', '#1d4ed8', '#172554', '#38bdf8', true),
    hat: libHair('slickBack', '#1c1917'),
    faceTop: shades('#0f172a'),
    details: uniformDet('#18181b', '#dc2626', '#facc15') },
];
