// SHEET 26 — ANIME POPULER HASIL RISET #1 (10 karakter: AoT, Demon Slayer, JJK, Naruto, One Piece, DBZ, OPM)
import { INK, P, L, poly, rect, circ, pole, C, libHair, spikyHair, headband, capeBehind, jacketSplit, uniformDet, sh } from './_kit_v2.mjs';

export const CAST = [
  // 1. Levi Ackerman (Attack on Titan) — Survey Corps light brown cropped jacket, white cravat, forest green cloak, dark brown tall boots
  { name: 'levi_aot', label: 'Levi (Attack on Titan)', form: 'standard', coat: '#a67b52', face: 'deadInside',
    shoes: sh('boots', '#5c3820', '#29170b', '#e2c49e', true),
    hat: libHair('curtains90', '#18181b'),
    behind: capeBehind('#14532d'),
    details: ({ cx, top, bot }) => [
      rect(cx - 46, top + 14, 92, 130, '#f8fafc', 3.5, 6), // crisp white cravat
      L(`M${cx - 140},${top + 190} L${cx + 140},${top + 190} M${cx - 80},${top + 20} L${cx - 60},${bot} M${cx + 80},${top + 20} L${cx + 60},${bot}`, 10, '#5c3820'),
    ] },

  // 2. Eren Yeager (Attack on Titan) — Survey Corps jacket, white shirt, silver key necklace, green cloak, dark brown combat boots
  { name: 'eren_aot', label: 'Eren (Attack on Titan)', form: 'teen', coat: '#b08256', face: 'rage',
    shoes: sh('boots', '#6b4226', '#2e1a0c', '#cbd5e1'),
    hat: libHair('spiky', '#3b2416'),
    behind: capeBehind('#166534'),
    details: ({ cx, top, bot }) => [
      rect(cx - 44, top + 12, 88, bot - top - 10, '#f8fafc', 3.5, 4),
      circ(cx, top + 110, 14, '#cbd5e1', 3.5), // father's silver key
      L(`M${cx - 140},${top + 200} L${cx + 140},${top + 200}`, 10, '#5c3820'),
    ] },

  // 3. Tanjiro Kamado (Demon Slayer) — green-black ichimatsu checkerboard haori, white belt, dark zori sandals
  { name: 'tanjiro_ds', label: 'Tanjiro (Demon Slayer)', form: 'teen', coat: '#10b981', face: 'happy',
    shoes: sh('sandals', '#10b981', '#064e3b', '#f8fafc'),
    hat: spikyHair('#5c1d24', 0.95),
    details: ({ cx, top, bot }) => {
      const o = [];
      for (let r = 0; r < 6; r++) for (let c = -3; c <= 3; c++) {
        if ((r + c) % 2 === 0) o.push(rect(cx + c * 46 - 23, top + 20 + r * 54, 46, 54, '#18181b', 2, 0));
      }
      o.push(rect(cx - 170, top + (bot - top) * 0.68, 340, 24, '#f8fafc', 3.5, 0));
      return o;
    } },

  // 4. Nezuko Kamado (Demon Slayer) — pink kimono + dark brown haori + red-white checkered obi + green bamboo muzzle + pink zori sandals
  { name: 'nezuko_ds', label: 'Nezuko (Demon Slayer)', form: 'teengirl', coat: '#f472b6', face: 'happy',
    shoes: sh('sandals', '#f472b6', '#831843', '#ffffff'),
    hat: libHair('longStraight', '#18181b'),
    faceTop: ({ cx, hy }) => [rect(cx - 32, hy + 24, 64, 18, '#22c55e', 4, 6), L(`M${cx - 58},${hy + 33} L${cx - 32},${hy + 33} M${cx + 32},${hy + 33} L${cx + 58},${hy + 33}`, 4, '#ef4444')],
    details: ({ cx, top, bot }) => [
      rect(cx - 170, top + 10, 82, bot - top, '#451a03', 4, 0),
      rect(cx + 88, top + 10, 82, bot - top, '#451a03', 4, 0),
      rect(cx - 160, top + (bot - top) * 0.56, 320, 42, '#dc2626', 3.5, 0),
      rect(cx - 80, top + (bot - top) * 0.56, 40, 42, '#ffffff', 2, 0),
      rect(cx, top + (bot - top) * 0.56, 40, 42, '#ffffff', 2, 0),
      rect(cx + 80, top + (bot - top) * 0.56, 40, 42, '#ffffff', 2, 0),
    ] },

  // 5. Zenitsu Agatsuma (Demon Slayer) — yellow-orange haori with white triangles + white zori sandals
  { name: 'zenitsu_ds', label: 'Zenitsu (Demon Slayer)', form: 'teen', coat: '#facc15', face: 'terrified',
    shoes: sh('sandals', '#facc15', '#854d0e', '#ffffff'),
    hat: spikyHair('#eab308', 0.9),
    details: ({ cx, top }) => [
      poly([[cx - 70, top + 100], [cx - 46, top + 60], [cx - 22, top + 100]], '#ffffff', 3),
      poly([[cx + 22, top + 100], [cx + 46, top + 60], [cx + 70, top + 100]], '#ffffff', 3),
      poly([[cx - 24, top + 200], [cx, top + 160], [cx + 24, top + 200]], '#ffffff', 3),
      poly([[cx - 86, top + 280], [cx - 62, top + 240], [cx - 38, top + 280]], '#ffffff', 3),
      poly([[cx + 38, top + 280], [cx + 62, top + 240], [cx + 86, top + 280]], '#ffffff', 3),
    ] },

  // 6. Satoru Gojo (Jujutsu Kaisen) — white spiky hair, black blindfold, high-collar dark navy/black uniform, matte black ankle boots
  { name: 'gojo_jjk', label: 'Gojo Satoru (JJK)', form: 'standard', coat: '#1e1b4b', face: 'smirk',
    shoes: sh('boots', '#1e1b4b', '#09090b', '#38bdf8'),
    hat: spikyHair('#f8fafc', 1.15),
    faceTop: ({ cx, hy }) => [rect(cx - 96, hy - 34, 192, 42, '#18181b', 5, 6)],
    details: uniformDet('#09090b', null, '#38bdf8') },

  // 7. Naruto Uzumaki (Naruto Shippuden) — blonde spikes, metal headband, orange-black jacket, blue/black ninja sandals
  { name: 'naruto_uzumaki', label: 'Naruto Uzumaki', form: 'teen', coat: '#f97316', face: 'grin',
    shoes: sh('sandals', '#2563eb', '#1e3a8a', '#f97316'),
    hat: ({ cx, hy }) => [...spikyHair('#facc15', 1.05)({ cx, hy }), ...headband('#1e3a8a', '#cbd5e1')({ cx, hy })],
    details: ({ cx, top }) => [rect(cx - 170, top + 10, 340, 108, '#18181b', 4, 0), L(`M${cx},${top + 10} L${cx},${top + 360}`, 5, '#ffffff')] },

  // 8. Monkey D. Luffy (One Piece) — straw hat with red ribbon, red open vest, yellow sash, straw sandals
  { name: 'luffy_op', label: 'Luffy (One Piece)', form: 'teen', coat: '#dc2626', face: 'hysterical',
    shoes: sh('sandals', '#eab308', '#78350f', '#dc2626'),
    hat: ({ cx, hy }) => [
      P(`M${cx - 144},${hy - 32} Q${cx},${hy - 62} ${cx + 144},${hy - 32} Q${cx},${hy - 10} ${cx - 144},${hy - 32} Z`, '#facc15', INK, 6.5),
      P(`M${cx - 88},${hy - 42} C${cx - 82},${hy - 128} ${cx + 82},${hy - 128} ${cx + 88},${hy - 42} Z`, '#facc15', INK, 6.5),
      rect(cx - 88, hy - 58, 176, 18, '#dc2626', 3.5, 4),
    ],
    details: ({ cx, top, bot }) => [rect(cx - 32, top + 12, 64, bot - top - 80, '#fde68a', 3.5, 4), rect(cx - 170, bot - 88, 340, 34, '#facc15', 4, 0)] },

  // 9. Son Goku (Dragon Ball) — golden Super Saiyan spikes, bright orange gi, royal blue undershirt & sash, blue-gold martial arts boots
  { name: 'goku_dbz', label: 'Goku (Dragon Ball)', form: 'chad', coat: '#f97316', face: 'rage',
    shoes: sh('boots', '#1d4ed8', '#78350f', '#facc15'),
    hat: spikyHair('#facc15', 1.3),
    details: ({ cx, top, bot }) => [poly([[cx - 48, top + 12], [cx + 48, top + 12], [cx, top + 96]], '#1d4ed8', 4), rect(cx - 180, top + (bot - top) * 0.66, 360, 34, '#1d4ed8', 4, 0), circ(cx + 52, top + 112, 24, '#f8fafc', 3.5)] },

  // 10. Saitama (One Punch Man) — bald head, bright yellow hero suit, black belt gold buckle, pure white cape, bright red hero boots
  { name: 'saitama_opm', label: 'Saitama (One Punch)', form: 'standard', coat: '#facc15', face: 'deadInside',
    shoes: sh('boots', '#ef4444', '#991b1b', '#facc15', true),
    behind: capeBehind('#f8fafc'),
    details: ({ cx, top, bot }) => [rect(cx - 180, top + (bot - top) * 0.7, 360, 28, '#18181b', 4, 0), circ(cx, top + (bot - top) * 0.72, 22, '#eab308', 4), circ(cx - 64, top + 46, 16, '#eab308', 3.5), circ(cx + 64, top + 46, 16, '#eab308', 3.5)] },
];
