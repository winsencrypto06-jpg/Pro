// OFFICIAL MAIN CHARACTER (MC) PRESET (2026-12-14 — Locked Design)
// Taller non-stocky 'standard' body, organic curly-wavy natural dark hair (all 4 views: front/34/side/back),
// dark brown open-front jacket over plain black t-shirt (mcJacket),
// large glossy black leather boots with clearly visible laces (glossyBoots), clean face (no moustache).
import { INK, shade, tint } from './char2d.mjs';

const f = v => (+v).toFixed(1);
const COL = '#2a201b';
const LT = tint(COL, 0.25);
const HL = tint(COL, 0.42);
const DK = shade(COL, 0.62, 1);

let HID = 0;

/**
 * Multi-view organic fluffy curly hair for MC (supports front, 34, side, back & dir = 1 / -1).
 */
export function mcHair({ cx, hy, view = 'front', dir = 1 }) {
  const gId = 'mcHairG_' + (HID++);

  if (view === 'back') {
    // Full fluffy organic curly back of head covering down to the nape
    const backD = `
      M -98,10
      C -112,-14 -116,-48 -100,-72
      C -114,-94 -94,-122 -70,-116
      C -62,-140 -30,-148 -12,-130
      C 4,-152 40,-148 50,-124
      C 74,-136 100,-118 94,-92
      C 112,-76 114,-40 100,-12
      C 106,12 96,38 78,52
      C 62,64 40,68 18,64
      C 0,72 -24,72 -40,62
      C -62,68 -84,56 -92,36
      C -100,26 -102,18 -98,10 Z
    `;
    const curls = [
      `M -74,-82 C -54,-98 -34,-86 -44,-66`,
      `M -22,-108 C 2,-122 18,-102 4,-84`,
      `M 28,-110 C 52,-118 64,-96 46,-78`,
      `M 62,-68 C 82,-74 88,-52 72,-40`,
      `M -72,-42 C -52,-54 -36,-38 -46,-20`,
      `M -22,-54 C 0,-66 16,-48 4,-30`,
      `M 26,-50 C 48,-60 60,-40 44,-24`,
      `M -56,-6 C -34,-16 -18,2 -30,20`,
      `M -4,-10 C 18,-18 34,0 20,18`,
      `M 42,-8 C 62,-14 74,4 58,22`,
      `M -42,32 Q -18,46 8,36`,
      `M 22,36 Q 48,46 66,30`,
    ];
    const sheens = [
      `M -56,-110 Q -36,-124 -18,-112`,
      `M 10,-126 Q 30,-134 44,-120`,
      `M 62,-106 Q 78,-112 84,-96`,
    ];
    const wisps = [
      `M 24,-140 Q 38,-154 48,-142`,
      `M -66,-116 Q -78,-128 -68,-134`,
    ];
    return [
      `<g transform="translate(${f(cx)},${f(hy)})">
        <defs>
          <linearGradient id="${gId}" x1="0" y1="-150" x2="0" y2="70" gradientUnits="userSpaceOnUse">
            <stop offset="0" stop-color="${LT}"/>
            <stop offset="0.4" stop-color="${COL}"/>
            <stop offset="1" stop-color="${DK}"/>
          </linearGradient>
        </defs>
        <path d="${backD}" fill="url(#${gId})" stroke="${INK}" stroke-width="7.2" stroke-linejoin="round" stroke-linecap="round"/>
        ${wisps.map(s => `<path d="${s}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`).join('')}
        ${curls.map(s => `<path d="${s}" fill="none" stroke="${DK}" stroke-opacity="0.82" stroke-width="3.8" stroke-linecap="round"/>`).join('')}
        ${sheens.map(s => `<path d="${s}" fill="none" stroke="${HL}" stroke-opacity="0.7" stroke-width="4.2" stroke-linecap="round"/>`).join('')}
      </g>`
    ];
  }

  if (view === 'side') {
    // Side profile (drawn facing right, mirrored automatically when dir < 0):
    // Organic fluffy curls on crown & back down to nape, textured curly bangs over forehead, clear face & eye
    const sideD = `
      M 76,-54
      C 92,-68 92,-96 72,-106
      C 64,-128 32,-142 12,-126
      C -4,-148 -42,-146 -54,-122
      C -78,-132 -106,-112 -98,-86
      C -118,-70 -120,-34 -104,-10
      C -116,14 -106,48 -84,60
      C -68,70 -48,66 -38,52
      C -44,34 -38,14 -24,4
      C -14,-6 -6,-26 4,-44
      C 18,-36 36,-36 46,-50
      C 58,-36 72,-38 76,-54 Z
    `;
    const curls = [
      `M -82,-76 C -64,-94 -44,-82 -54,-62`,
      `M -34,-110 C -10,-124 8,-104 -8,-86`,
      `M 16,-114 C 40,-122 54,-100 36,-84`,
      `M -84,-34 C -66,-46 -50,-30 -60,-12`,
      `M -42,-60 C -22,-72 -6,-56 -18,-38`,
      `M 2,-70 C 24,-80 38,-62 24,-46`,
      `M -86,10 C -68,2 -54,18 -64,34`,
      `M -52,18 C -36,12 -26,28 -38,42`,
    ];
    const sheens = [
      `M -46,-120 Q -26,-132 -8,-120`,
      `M 18,-126 Q 38,-132 52,-116`,
      `M -90,-62 Q -96,-78 -80,-86`,
    ];
    const wisps = [
      `M -10,-138 Q 2,-152 16,-142`,
      `M 58,-118 Q 74,-126 80,-112`,
    ];
    return [
      `<g transform="translate(${f(cx)},${f(hy)})${dir < 0 ? ' scale(-1,1)' : ''}">
        <defs>
          <linearGradient id="${gId}" x1="0" y1="-150" x2="0" y2="68" gradientUnits="userSpaceOnUse">
            <stop offset="0" stop-color="${LT}"/>
            <stop offset="0.42" stop-color="${COL}"/>
            <stop offset="1" stop-color="${DK}"/>
          </linearGradient>
        </defs>
        <path d="${sideD}" fill="url(#${gId})" stroke="${INK}" stroke-width="7.2" stroke-linejoin="round" stroke-linecap="round"/>
        ${wisps.map(s => `<path d="${s}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`).join('')}
        ${curls.map(s => `<path d="${s}" fill="none" stroke="${DK}" stroke-opacity="0.82" stroke-width="3.8" stroke-linecap="round"/>`).join('')}
        ${sheens.map(s => `<path d="${s}" fill="none" stroke="${HL}" stroke-opacity="0.72" stroke-width="4.2" stroke-linecap="round"/>`).join('')}
      </g>`
    ];
  }

  // Front & 3/4 view (mirrors cleanly when dir < 0)
  const mainD = `
    M -95,-4
    C -104,-28 -104,-56 -90,-78
    C -104,-96 -86,-122 -64,-114
    C -56,-138 -24,-144 -8,-126
    C 6,-150 44,-146 52,-122
    C 74,-134 98,-116 92,-92
    C 108,-78 108,-42 96,-6
    C 92,8 84,8 82,-6
    C 82,-26 76,-42 62,-48
    C 58,-28 42,-16 32,-38
    C 22,-18 2,-14 -6,-36
    C -18,-18 -38,-22 -44,-42
    C -58,-26 -72,-32 -78,-42
    C -82,-22 -84,-6 -88,6
    C -92,10 -94,4 -95,-4 Z
  `;
  const curlLines = [
    `M -72,-92 C -54,-108 -34,-94 -44,-76`,
    `M -24,-116 C -2,-130 14,-110 0,-92`,
    `M 22,-120 C 46,-130 60,-108 42,-90`,
    `M 62,-96 C 82,-100 88,-78 72,-68`,
    `M -46,-68 C -26,-80 -10,-64 -20,-48`,
    `M 6,-74 C 28,-84 42,-66 28,-48`,
    `M 44,-66 C 60,-72 68,-54 56,-42`,
  ];
  const sheenArcs = [
    `M -50,-116 Q -34,-128 -18,-116`,
    `M 10,-130 Q 28,-138 42,-124`,
    `M 60,-112 Q 76,-116 82,-102`,
  ];
  const wisps = [
    `M 24,-140 Q 38,-154 48,-142`,
    `M -66,-116 Q -78,-128 -68,-134`,
  ];
  return [
    `<g transform="translate(${f(cx)},${f(hy)})${dir < 0 ? ' scale(-1,1)' : ''}">
      <defs>
        <linearGradient id="${gId}" x1="0" y1="-150" x2="0" y2="10" gradientUnits="userSpaceOnUse">
          <stop offset="0" stop-color="${LT}"/>
          <stop offset="0.42" stop-color="${COL}"/>
          <stop offset="1" stop-color="${DK}"/>
        </linearGradient>
      </defs>
      <path d="${mainD}" fill="url(#${gId})" stroke="${INK}" stroke-width="7.2" stroke-linejoin="round" stroke-linecap="round"/>
      ${wisps.map(s => `<path d="${s}" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"/>`).join('')}
      ${curlLines.map(s => `<path d="${s}" fill="none" stroke="${DK}" stroke-opacity="0.82" stroke-width="3.8" stroke-linecap="round"/>`).join('')}
      ${sheenArcs.map(s => `<path d="${s}" fill="none" stroke="${HL}" stroke-opacity="0.72" stroke-width="4.2" stroke-linecap="round"/>`).join('')}
    </g>`
  ];
}

export const MC_SPEC = {
  name: 'mc',
  label: 'MC (Main Character)',
  form: 'standard',
  size: 'standard',
  face: 'standard',
  outfit: 'mcJacket',
  shoes: 'glossyBoots',
  hat: mcHair,
};
