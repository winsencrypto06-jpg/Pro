// SHEET 19 — WARGA +62 & KARAKTER KESEHARIAN VIRAL (10 karakter)
import { INK, P, L, poly, rect, circ, hl, C, libHair, helmet, cap, peci, hijab, shades, jacketSplit, batikDet, sarungDet, uniformDet, apronDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'emak_matic', label: 'Emak-Emak Daster Matic', form: 'lady', coat: '#ec4899', face: 'rage',
    shoes: sh('sandals', '#ec4899', '#831843', '#fde047'),
    hat: helmet('#f472b6', '#ffffff', '#1e293b'),
    details: batikDet('#fef08a') },

  { name: 'bapak_sarungan', label: 'Bapak Komplek Sarungan', form: 'dad', coat: '#f8fafc', face: 'tired',
    shoes: sh('sandals', '#16a34a', '#14532d', '#facc15'),
    hat: peci('#1e293b', '#94a3b8'),
    details: sarungDet('#16a34a', '#facc15') },

  { name: 'ibu_gosip', label: 'Ibu-Ibu Gosip Tetangga', form: 'lady', coat: '#a855f7', face: 'smirk',
    shoes: sh('slippers', '#a855f7', '#581c87', '#f472b6'),
    hat: hijab('#c084fc', '#f8fafc'),
    details: batikDet('#f8fafc') },

  { name: 'ibu_pkk', label: 'Ibu PKK / Arisan', form: 'lady', coat: '#06b6d4', face: 'happy',
    shoes: sh('heels', '#06b6d4', '#164e63', '#facc15', true),
    hat: libHair('lowBun', '#1c1917'),
    details: batikDet('#ffffff') },

  { name: 'bocil_warnet', label: 'Bocil Warnet / Epep', form: 'kid', coat: '#ef4444', face: 'starstruck',
    shoes: sh('sport', '#ef4444', '#ffffff', '#facc15'),
    hat: libHair('spiky', '#1c1917'),
    details: uniformDet('#991b1b', null, '#facc15', '99'),
    props: ({ cx, top }) => [rect(cx + 96, top + 90, 74, 42, '#18181b', 4, 8), rect(cx + 104, top + 96, 58, 30, '#38bdf8', 2, 4)] },

  { name: 'anak_skena', label: 'Anak Tongkrongan Skena', form: 'teen', coat: '#18181b', face: 'deadInside',
    shoes: sh('highTops', '#e11d48', '#ffffff', '#facc15'),
    hat: ({ cx, hy }) => [P(`M${cx - 96},${hy - 32} C${cx - 90},${hy - 134} ${cx + 90},${hy - 134} ${cx + 96},${hy - 32} Z`, '#be123c', INK, 6.5), rect(cx - 98, hy - 48, 196, 24, '#9f1239', 4, 8)],
    details: ({ cx, top }) => [poly([[cx, top + 80], [cx + 46, top + 160], [cx - 46, top + 160]], '#f43f5e', 4)] },

  { name: 'anak_ngabers', label: 'Anak Motor Ngabers', form: 'teen', coat: '#dc2626', face: 'smirk',
    shoes: sh('highTops', '#dc2626', '#ffffff', '#38bdf8'),
    hat: helmet('#ef4444', '#ffffff', '#0ea5e9', 'GAS'),
    details: jacketSplit('#18181b', '#facc15') },

  { name: 'karyawan_scbd', label: 'Karyawan SCBD', form: 'standard', coat: '#e2e8f0', face: 'tired',
    shoes: sh('loafers', '#0f766e', '#134e4a', '#f8fafc'),
    hat: libHair('sidePart', '#1c1917'),
    details: ({ cx, top }) => [L(`M${cx - 56},${top + 14} L${cx},${top + 180} L${cx + 56},${top + 14}`, 8, '#0ea5e9'), rect(cx - 26, top + 180, 52, 68, '#ffffff', 4, 6), rect(cx - 18, top + 190, 36, 26, '#0ea5e9', 2, 3)] },

  { name: 'mahasiswa_kkn', label: 'Mahasiswa KKN', form: 'teen', coat: '#1e3a8a', face: 'happy',
    shoes: sh('sneakers', '#1e3a8a', '#ffffff', '#facc15'),
    hat: libHair('curtains90', '#271e1a'),
    details: uniformDet('#172554', '#facc15', '#facc15') },

  { name: 'kang_cuci_steam', label: 'Kang Cuci Steam', form: 'standard', coat: '#0284c7', face: 'grin',
    shoes: sh('boots', '#facc15', '#854d0e', '#0284c7', true),
    hat: cap('#0369a1', '#facc15'),
    details: apronDet('#facc15', '#0284c7') },
];
