// SHEET 18 — PROFESI MASYARAKAT & APARAT INDONESIA (10 karakter)
import { INK, P, L, poly, rect, circ, pole, C, libHair, helmet, cap, peci, hijab, uniformDet, batikDet, apronDet, sh } from './_kit_v2.mjs';

export const CAST = [
  { name: 'satpam_komplek', label: 'Satpam Komplek', form: 'standard', coat: '#c29b6c', face: 'stern',
    shoes: sh('formal', '#5c4028', '#24180e', '#facc15', true),
    hat: cap('#4a3520', '#18181b', 'S'),
    details: uniformDet('#18181b', '#4a3520', '#eab308'),
    props: ({ cx, top }) => [pole(cx + 150, top + 120, cx + 190, top + 240, '#18181b', 14)] },

  { name: 'hansip_linmas', label: 'Hansip / Linmas', form: 'dad', coat: '#65a30d', face: 'awkward',
    shoes: sh('boots', '#4d7c0f', '#1a2e05', '#facc15'),
    hat: cap('#4d7c0f', '#1a2e05', 'L'),
    details: uniformDet('#1a2e05', null, '#facc15') },

  { name: 'kasir_minimarket', label: 'Kasir Minimarket', form: 'teengirl', coat: '#2563eb', face: 'happy',
    shoes: sh('sneakers', '#2563eb', '#ffffff', '#ef4444'),
    hat: libHair('ponytail', '#1c1917'),
    details: ({ cx, top }) => [rect(cx - 170, top + 90, 340, 24, '#ef4444', 3, 0), rect(cx - 170, top + 114, 340, 16, '#facc15', 3, 0)] },

  { name: 'pak_rt', label: 'Pak RT / Kades', form: 'dad', coat: '#9a3412', face: 'smirk',
    shoes: sh('loafers', '#9a3412', '#431407', '#facc15'),
    hat: peci('#18181b', '#eab308'),
    details: batikDet('#facc15') },

  { name: 'guru_pns', label: 'Guru PNS', form: 'standard', coat: '#ca9e67', face: 'tired',
    shoes: sh('formal', '#855828', '#38220c', '#fde68a', true),
    hat: libHair('sidePart', '#292524'),
    details: uniformDet('#451a03', null, '#eab308'),
    props: ({ cx, top }) => [rect(cx + 120, top + 120, 86, 108, '#1d4ed8', 5, 6)] },

  { name: 'tentara_tni', label: 'Tentara TNI', form: 'chad', coat: '#3f6212', face: 'rage',
    shoes: sh('boots', '#365314', '#1a2e05', '#bef264'),
    hat: ({ cx, hy }) => [P(`M${cx - 98},${hy - 34} Q${cx - 80},${hy - 122} ${cx + 50},${hy - 114} Q${cx + 118},${hy - 86} ${cx + 98},${hy - 34} Z`, '#dc2626', INK, 6.5)],
    details: ({ cx, top }) => [circ(cx - 60, top + 110, 34, '#65a30d', 0), circ(cx + 50, top + 180, 40, '#1a2e05', 0), circ(cx - 30, top + 250, 36, '#854d0e', 0), ...uniformDet('#1a2e05', null, '#facc15')({ cx, top, bot: top + 400 })] },

  { name: 'damkar_indo', label: 'Damkar Indonesia', form: 'standard', coat: '#1e40af', face: 'standard',
    shoes: sh('boots', '#ea580c', '#1e3a8a', '#fde047', true),
    hat: helmet('#dc2626', '#facc15', '#0f172a', 'DMK'),
    details: ({ cx, top }) => [rect(cx - 180, top + 120, 360, 26, '#f97316', 3, 0), rect(cx - 180, top + 240, 360, 26, '#facc15', 3, 0)] },

  { name: 'montir_motor', label: 'Montir Bengkel Motor', form: 'standard', coat: '#475569', face: 'smirk',
    shoes: sh('boots', '#475569', '#0f172a', '#f97316'),
    hat: cap('#334155', '#f97316'),
    details: uniformDet('#0f172a', null, '#f97316'),
    props: ({ cx, top }) => [pole(cx + 140, top + 100, cx + 195, top + 230, '#cbd5e1', 12), circ(cx + 140, top + 96, 18, '#cbd5e1', 4)] },

  { name: 'kuli_bangunan', label: 'Kuli Bangunan', form: 'chad', coat: '#ea580c', face: 'happy',
    shoes: sh('boots', '#d97706', '#451a03', '#facc15'),
    hat: helmet('#facc15', '#ea580c', null),
    details: ({ cx, top }) => [rect(cx - 180, top + 150, 360, 24, '#facc15', 3, 0)] },

  { name: 'bidan_puskesmas', label: 'Bidan Puskesmas', form: 'lady', coat: '#14b8a6', face: 'happy',
    shoes: sh('clog', '#14b8a6', '#134e4a', '#ffffff'),
    hat: hijab('#0d9488', '#ffffff'),
    details: ({ cx, top }) => [rect(cx - 12, top + 110, 24, 68, '#ef4444', 3, 3), rect(cx - 34, top + 132, 68, 24, '#ef4444', 3, 3)] },
];
