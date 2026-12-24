// SHEET 31 — Authentic WWII Soldiers (1940s steel pot helmets, olive/khaki doff uniforms, combat boots)
import { withGear } from '../head_gear.mjs';

export const CAST = [
  withGear({
    name: 'ww2_soldier_1', label: 'Tentara PD II (Komandan)', form: 'standard', size: 'standard',
    coat: '#4f5d38', face: 'standard', outfit: 'soldier',
    shoes: { style: 'boots', main: '#3d3024', dark: '#211912', hi: '#6e5842' },
  }, 'sidePart', { helmet: 'soldier', col: '#4a5738' }),

  withGear({
    name: 'ww2_soldier_2', label: 'Tentara PD II (Prajurit)', form: 'chad', size: 'standard',
    coat: '#6b6344', face: 'standard', outfit: 'soldier',
    shoes: { style: 'boots', main: '#382c20', dark: '#1e1710', hi: '#66513c' },
  }, 'sidePart', { helmet: 'soldier', col: '#3e4a30' }),
];
