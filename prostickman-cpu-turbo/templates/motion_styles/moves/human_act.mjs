// HUMAN_ACT.MJS (2026-12-14, dibikingerak rules — Realistic Micro-Acting Anti-Kaku!)
// Provides organic, non-stiff human micro-acting for standing/speaking/listening/reacting:
//   talk   : natural speech head nods, shoulder/torso breathing & emphasis, expressive gesturing hands with anticipation/settle
//   listen : subtle weight shift, gentle nodding in agreement, relaxed breathing arms
//   react  : realistic human startle/attention recoil (shoulders lift & drop, head turns, hands react — expressive, NOT lebay!)

import { reachDrop, blinkAt, clamp } from '../rig.mjs';
const sin = Math.sin, cos = Math.cos, PI = Math.PI;
const FX = [-38, 38];

function talk(t, ch) {
  // Natural speech cadence (~2.2 Hz emphasis + 0.45 Hz breathing/posture sway)
  const breath = sin(t * 2.1);
  const pulse = sin(t * 5.2) * 0.5 + 0.5;
  const nod = 5.2 * sin(t * 4.6) + 2.4 * sin(t * 2.3);            // organic head nod & tilt while speaking
  const shBounce = 5.5 * sin(t * 4.6 - 0.5) + 3.0 * breath;       // subtle shoulder/chest emphasis
  const lean = 2.6 * sin(t * 1.9) + 1.2 * sin(t * 4.6 - 0.8);     // micro torso sway (weight shifts naturally)
  // Expressive gesturing hands: near hand explains/points gently with anticipation & settle; far hand balances naturally
  const gWave = 0.5 + 0.5 * sin(t * 3.1 - 0.4);
  const gLift = -0.35 * gWave + 0.14 * sin(t * 6.2);
  const P = {
    view: '34', dir: 1,
    x: 3.5 * sin(t * 1.9),
    rot: lean,
    pivot: [0, 1003],
    feet: [{ x: FX[0], lift: 0, kneeK: .18, toe: -22 }, { x: FX[1], lift: 0, kneeK: .18, toe: -22 }],
    hands: [
      { f: .58 + .26 * gWave, d: .18 + gLift, bow: .55, over: gWave > 0.45 },
      { f: .34 + .12 * sin(t * 2.4 + 1.0), d: .66 - .16 * pulse, bow: .62 },
    ],
    shrug: [6 * pulse + 3 * breath, 4 * pulse + 3 * breath],
    head: nod,
    face: 'k:amused',
    blink: blinkAt(t),
  };
  P.y = 0; P.y = Math.max(reachDrop(ch, P), 14 + shBounce);
  return { ...P, cam: 0 };
}

function listen(t, ch) {
  // Subtle active listening: gentle double-nods, slow weight transfer, relaxed arms
  const sway = sin(t * 1.4);
  const nodBurst = Math.max(0, sin(t * 1.8 - 0.6)) * sin(t * 7.2) * 5.5;
  const breath = sin(t * 2.0) * 3.5;
  const P = {
    view: '34', dir: 1,
    x: 4.0 * sway,
    rot: 2.2 * sway,
    pivot: [0, 1003],
    feet: [{ x: FX[0], lift: 0, kneeK: .16, toe: -22 }, { x: FX[1], lift: 0, kneeK: .16, toe: -22 }],
    hands: [
      { f: .22 + .06 * sway, d: .74 + .04 * sin(t * 2.0), bow: .68 },
      { f: .24 - .05 * sway, d: .78 - .03 * sin(t * 2.0), bow: .65 },
    ],
    head: -1.8 * sway + nodBurst,
    face: 'k:amused',
    blink: blinkAt(t + 0.7),
  };
  P.y = 0; P.y = Math.max(reachDrop(ch, P), 12 + breath);
  return { ...P, cam: 0 };
}

function react(t, ch) {
  // Realistic human recoil & attention reaction (NOT cartoon pop!):
  // t = 0..0.35s quick startled shoulder/chest recoil -> 0.35..1.2s settle & cautious leaning -> steady alert breath
  const hit = Math.exp(-Math.pow((t - 0.22) / 0.16, 2));          // sharp natural flinch peak at 0.22s
  const settle = clamp((t - 0.45) / 0.65);
  const breath = sin(t * 2.6) * 2.8;
  const rot = -6.5 * hit + 2.2 * settle * sin(t * 1.6);
  const head = -9.5 * hit + 4.5 * sin(t * 2.8) * (1 - hit * 0.5);
  const P = {
    view: '34', dir: 1,
    x: -7.5 * hit + 2.5 * settle * sin(t * 1.5),
    rot,
    pivot: [0, 1003],
    feet: [{ x: FX[0] - 4 * hit, lift: 0, kneeK: .28 + .15 * hit, toe: -22 }, { x: FX[1] + 4 * hit, lift: 0, kneeK: .28 + .15 * hit, toe: -22 }],
    hands: [
      { f: .32 + .34 * hit + .08 * sin(t * 2.4), d: .58 - .52 * hit - .12 * settle, bow: .72, over: hit > 0.3 },
      { f: .28 + .30 * hit - .06 * sin(t * 2.2), d: .62 - .44 * hit - .08 * settle, bow: .75, over: hit > 0.35 },
    ],
    shrug: [22 * hit + 3 * breath, 22 * hit + 3 * breath],
    head,
    face: 'k:alert',
    blink: blinkAt(t + 1.1),
  };
  P.y = 0; P.y = Math.max(reachDrop(ch, P), 14 - 14 * hit + breath);
  return { ...P, cam: 0 };
}

export default {
  title: 'HUMAN MICRO-ACTING  ·  talk, listen, react',
  dur: 6,
  styles: [
    { key: 'talk',   name: 'Natural talk',   blurb: 'organic head nods, shoulder bounce, expressive explaining hands', pose: talk },
    { key: 'listen', name: 'Active listen',  blurb: 'gentle weight shift, subtle agreement nods, breathing', pose: listen },
    { key: 'react',  name: 'Realistic react',blurb: 'natural startled shoulder recoil, turn & alert settle (not lebay)', pose: react },
  ],
};
