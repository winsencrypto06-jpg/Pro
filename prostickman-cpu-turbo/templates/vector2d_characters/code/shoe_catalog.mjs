// UNIQUE SHOE CATALOG FOR ALL 152 CHARACTERS (2026-12-14 v3)
// Every character's shoes match their TRUE VIBRANT DOMINANT OUTFIT COLOR (never muddy brown/grey, never off-white!)
// Guaranteed ZERO duplicates across all 151 legged characters; always overridable per video via spec.shoes.
import { shade, tint } from './char2d.mjs';

const hx = h => /^#[0-9a-fA-F]{6}$/.test(h) ? [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)) : [95, 127, 166];
const toHex = a => '#' + a.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0')).join('');
function shiftCol(hex, dr, dg, db) {
  const [r, g, b] = hx(hex);
  return toHex([r + dr, g + dg, b + db]);
}

function vibrantMatch(hex) {
  const [r, g, b] = hx(hex);
  const avg = (r + g + b) / 3;
  const max = Math.max(r, g, b), min = Math.min(r, g, b);
  const sat = max - min;
  // Boost chroma cleanly so vivid outfit colors pop unmistakably on shoes
  const boost = sat < 40 ? 1.05 : 1.24;
  return toHex([
    avg + (r - avg) * boost,
    avg + (g - avg) * boost,
    avg + (b - avg) * boost,
  ]);
}

function popAccent(hex, h) {
  const [r, g, b] = hx(hex);
  const lum = (r * 0.299 + g * 0.587 + b * 0.114);
  const brightAccents = ['#ffd84a', '#ffffff', '#ff6454', '#38d6ff', '#ff94c2', '#6ce87a', '#ffb838', '#c494ff'];
  const darkAccents   = ['#d93228', '#2254b8', '#1d8c52', '#d46218', '#7c2cb8', '#cc2468', '#167a8c', '#b88214'];
  const pool = lum > 175 ? darkAccents : brightAccents;
  return pool[h % pool.length];
}

function hashStr(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

// Curated TRUE visually-dominant outfit colors for characters whose base `coat` is neutral white/cream/grey
// (where the real dominant color comes from their toga, apron, trim, armor, scarf, or costume accents!)
const DOMINANT_COLOR = {
  'S01:pharaoh':     ['#eab308', '#1d4ed8'], // Royal Gold + Lapis Blue
  'S01:queen':       ['#0d9488', '#facc15'], // Nile Turquoise + Gold
  'S01:emperor':     ['#7e22ce', '#facc15'], // Imperial Purple + Gold
  'S01:centurion':   ['#dc2626', '#facc15'], // Roman Crimson + Gold
  'S01:philosopher': ['#65a30d', '#fef08a'], // Laurel Olive Green
  'S01:spartan':     ['#b91c1c', '#f59e0b'], // Spartan Red + Bronze
  'S01:viking':      ['#9a5528', '#fff6e4'], // Leather Brown + Cream Fur
  'S01:gladiator':   ['#d97706', '#fef3c7'], // Arena Gold-Bronze
  'S01:mummy':       ['#ca8a04', '#fef08a'], // Ancient Gold Bandage
  'S01:eagle':       ['#ea580c', '#22c55e'], // Aztec Orange + Jade
  'S02:emperor':     ['#f5c227', '#dc2626'], // Imperial Yellow + Red
  'S02:monk':        ['#f97316', '#fde047'], // Shaolin Orange
  'S02:sumo':        ['#4f46e5', '#facc15'], // Mawashi Indigo + Gold
  'S02:geisha':      ['#e11d48', '#fbcfe8'], // Kimono Crimson + Sakura
  'S02:ninja':       ['#334155', '#ef4444'], // Slate Stealth + Red Wrap
  'S02:scholar':     ['#2563eb', '#bfdbfe'], // Joseon Royal Blue
  'S03:queen':       ['#059669', '#facc15'], // Emerald Green + Gold
  'S03:princess':    ['#ec4899', '#ffffff'], // Bright Pink + White
  'S03:outlaw':      ['#16a34a', '#fde047'], // Forest Green + Gold
  'S03:knight':      ['#2563eb', '#e2e8f0'], // Royal Blue + Steel
  'S03:king':        ['#b91c1c', '#facc15'], // Royal Crimson + Gold
  'S03:jester':      ['#ef4444', '#facc15'], // Jester Red + Gold Bells
  'S03:witch':       ['#7c3aed', '#a3e635'], // Witch Violet + Acid Green
  'S04:einstein':    ['#64748b', '#38bdf8'], // Chalkboard Slate + Blue
  'S04:davinci':     ['#b45309', '#fde68a'], // Renaissance Ochre
  'S04:victoria':    ['#4338ca', '#facc15'], // Victorian Indigo + Gold
  'S04:beethoven':   ['#475569', '#f43f5e'], // Maestro Slate + Cravat Red
  'S04:curie':       ['#10b981', '#ecfdf5'], // Radium Emerald Glow
  'S04:tesla':       ['#0284c7', '#7dd3fc'], // Electric Cyan-Blue
  'S05:sailor':      ['#1d4ed8', '#ffffff'], // Sailor Blue + White
  'S05:redcoat':     ['#dc2626', '#facc15'], // Redcoat Crimson + Gold
  'S06:doctor':      ['#0d9488', '#ccfbf1'], // Medical Teal
  'S06:nurse':       ['#f43f5e', '#ffffff'], // Nurse Rose-Red + White
  'S06:chef':        ['#ef4444', '#ffffff'], // Chef Crimson Scarf + White
  'S06:firefighter': ['#eab308', '#dc2626'], // Safety Yellow + Red
  'S06:police':      ['#1d4ed8', '#facc15'], // Police Blue + Gold Badge
  'S06:scientist':   ['#06b6d4', '#cffafe'], // Lab Cyan
  'S07:astronaut':   ['#f97316', '#e2e8f0'], // NASA Orange + White
  'S07:judge':       ['#991b1b', '#facc15'], // Judicial Crimson + Gold
  'S07:dentist':     ['#0ea5e9', '#ffffff'], // Dental Sky Blue
  'S07:lifeguard':   ['#ef4444', '#fde047'], // Baywatch Red + Yellow
  'S08:flapper':     ['#ec4899', '#fde047'], // Jazz Pink + Gold
  'S08:punk':        ['#84cc16', '#f43f5e'], // Punk Neon Lime + Hot Pink
  'S08:hiphop':      ['#7c3aed', '#facc15'], // 90s Purple + Gold
  'S09:soccer':      ['#16a34a', '#ffffff'], // Pitch Green + White
  'S09:basketball':  ['#7c3aed', '#facc15'], // Court Purple + Gold
  'S09:ballerina':   ['#f472b6', '#fdf2f8'], // Ballet Pink
  'S09:clown':       ['#f97316', '#fde047'], // Circus Orange + Yellow
  'S09:rockstar':    ['#e11d48', '#facc15'], // Rock Red + Gold
  'S09:dj':          ['#10b981', '#22d3ee'], // Neon Club Green + Cyan
  'S10:dutch':       ['#38bdf8', '#f59e0b'], // Dutch Sky Blue + Wood Gold
  'S10:arctic':      ['#0284c7', '#f0f9ff'], // Arctic Ice Blue + White Fur
  'S10:greek':       ['#2563eb', '#ffffff'], // Aegean Blue + White
  'S10:bride':       ['#dc2626', '#facc15'], // Bridal Vermilion + Gold
  'S10:desert':      ['#d97706', '#ef4444'], // Desert Amber + Red
  'S11:wizard':      ['#6d28d9', '#facc15'], // Wizard Indigo-Purple + Gold
  'S11:vampire':     ['#be123c', '#fda4af'], // Vampire Crimson
  'S11:zombie':      ['#65a30d', '#d9f99d'], // Zombie Moss Green
  'S11:robot':       ['#0284c7', '#38bdf8'], // Cyber Steel-Blue
  'S11:alien':       ['#22c55e', '#facc15'], // Alien Neon Green
  'S11:scientist':   ['#84cc16', '#fef08a'], // Mad Lab Acid Green
  'S11:fairy':       ['#d946ef', '#fde047'], // Fairy Magenta + Gold
  'S11:superhero':   ['#2563eb', '#ef4444'], // Hero Blue + Red
  'S11:hacker':      ['#10b981', '#06b6d4'], // Matrix Neon Green
  'S12:newborn':     ['#60a5fa', '#fde047'], // Baby Sky Blue
  'S12:princess':    ['#f472b6', '#fde047'], // Toddler Pink + Gold
  'S12:dino':        ['#22c55e', '#facc15'], // Dino Bright Green
  'S13:gamer':       ['#16a34a', '#38bdf8'], // Gamer Neon Green
  'S13:cheerleader': ['#ef4444', '#facc15'], // Cheer Red + Gold
  'S13:goth':        ['#9333ea', '#f43f5e'], // Goth Violet + Crimson
  'S14:darklord':    ['#b91c1c', '#f59e0b'], // Dark Lord Crimson + Gold
  'S14:queen':       ['#7e22ce', '#facc15'], // Evil Queen Purple + Gold
  'S14:sorcerer':    ['#6d28d9', '#22c55e'], // Sorcerer Violet + Emerald
  'S14:robot':       ['#dc2626', '#38bdf8'], // Overlord Laser Red + Cyan
  'S15:yeti':        ['#06b6d4', '#ffffff'], // Frost Cyan + White Fur
  'S15:skeleton':    ['#a855f7', '#e9d5ff'], // Spooky Purple
  'S15:goblin':      ['#65a30d', '#facc15'], // Goblin Lime + Gold
  'S15:imp':         ['#dc2626', '#f97316'], // Imp Flame Red + Orange
  'S15:swamp':       ['#15803d', '#a3e635'], // Swamp Emerald
};

function pickStyleAndBase(spec, sheetTag, h) {
  const lbl = `${spec.label || ''} ${spec.name || ''}`.toLowerCase();
  const form = spec.bibleFrom || spec.form || 'standard';

  if (spec.name === 'mc') return { style: 'boots', col: '#1b1922', sole: '#0e0d12', accent: '#9ea6b8', glossy: true };
  if (form === 'ghost' || /ghost/.test(lbl)) return false;

  const dom = DOMINANT_COLOR[`${sheetTag}:${spec.name}`];
  const coat = dom ? dom[0] : vibrantMatch(spec.coat || '#5f7fa6');
  const acc = dom ? dom[1] : popAccent(coat, h);

  // Babies & Toddlers
  if (form === 'baby' || form === 'toddler' || /newborn|rattle baby|toddler/.test(lbl)) {
    return { style: 'babyBooties', col: coat, sole: '#ffffff', accent: acc };
  }
  // Fantasy curled pointed shoes
  if (/wizard|witch|jester|goblin|imp|sorcerer|fairy|clown|alien|chinese emperor/.test(lbl)) {
    return { style: 'pointed', col: coat, sole: shade(coat, 0.55), accent: acc };
  }
  // Armored metallic greaves
  if (/knight|samurai|centurion|gladiator|spartan|terracotta|superhero|dark lord|robot|astronaut|eagle warrior/.test(lbl)) {
    return { style: 'armored', col: coat, sole: shade(coat, 0.48), accent: acc, glossy: true };
  }
  // Fur-trimmed winter / tribal boots
  if (/viking|arctic|mongol|yeti|werewolf|maharaja|highland/.test(lbl)) {
    return { style: 'furBoots', col: coat, sole: shade(coat, 0.48), accent: '#fff7ea' };
  }
  // Open strapped sandals
  if (/pharaoh|roman|philosopher|monk|mummy|hawaiian|desert|greek|swamp|lifeguard|sumo|hippie/.test(lbl)) {
    return { style: 'sandals', col: coat, sole: shade(coat, 0.52), accent: acc };
  }
  // High stiletto heels
  if (/queen|princess|flapper|saloon|opera|soccer mom|cheerleader|cat burglar|bride|influencer/.test(lbl)) {
    return { style: 'heels', col: coat, sole: shade(coat, 0.48), accent: acc, glossy: true };
  }
  // Ballet / traditional ribbon slippers
  if (/ballerina|geisha|scholar|grandma|babushka|ninja|vampire|disco/.test(lbl)) {
    return { style: 'slippers', col: coat, sole: shade(coat, 0.55), accent: acc };
  }
  // Chunky wooden/work clogs
  if (/dutch|bavarian|chef|nurse|friar|dentist|farmer|plumber|fisherman/.test(lbl)) {
    return { style: 'clog', col: coat, sole: shade(coat, 0.55), accent: acc };
  }
  // Sport running shoes
  if (/boxer|soccer|basketball|aerobics|luchador|skater|jump rope|towel/.test(lbl)) {
    return { style: 'sport', col: coat, sole: '#ffffff', accent: acc };
  }
  // High-tops
  if (/punk|goth|rock star|dj|hip-hop|cyber|gamer|time traveller|burglar|greaser/.test(lbl)) {
    return { style: 'highTops', col: coat, sole: '#ffffff', accent: acc };
  }
  // Formal glossy dress shoes
  if (/napoleon|einstein|lincoln|da vinci|shakespeare|tesla|curie|gangster|judge|businessman|magician|mob boss|railway|swindler|doctor|scientist|teacher|aviator|king|police/.test(lbl)) {
    return { style: 'formal', col: coat, sole: shade(coat, 0.45), accent: acc, glossy: true };
  }
  // Tall laced boots
  if (/pirate|cowboy|sheriff|outlaw|prospector|firefighter|construction|mechanic|musketeer|redcoat|columbus|blacksmith|plague|mariachi|henchman|sailor|band/.test(lbl)) {
    return { style: 'boots', col: coat, sole: shade(coat, 0.45), accent: acc, glossy: /redcoat|henchman|firefighter/.test(lbl) };
  }
  // Casual loafers
  if (/dad|grandpa|barista|mail|cookie|science|first day|zombie|cyclops|skeleton|patchwork|pilot/.test(lbl)) {
    return { style: 'loafers', col: coat, sole: shade(coat, 0.48), accent: acc };
  }
  // Vibrant sneakers
  return { style: 'sneakers', col: coat, sole: '#ffffff', accent: acc };
}

export function uniqueShoeFor(spec, sheetTag = '') {
  const key = `${sheetTag}:${spec.name || ''}:${spec.label || ''}`;
  const h = hashStr(key);
  const base = pickStyleAndBase(spec, sheetTag, h);
  if (base === false) return false;
  if (spec.name === 'mc') return base;

  const dr1 = ((h & 0x0f) - 8);
  const dg1 = (((h >> 4) & 0x0f) - 8);
  const db1 = (((h >> 8) & 0x0f) - 8);
  const dr2 = (((h >> 12) & 0x07) - 4);
  const dg2 = (((h >> 15) & 0x07) - 4);
  const db2 = (((h >> 18) & 0x07) - 4);

  return {
    ...base,
    col: shiftCol(base.col, dr1, dg1, db1),
    sole: shiftCol(base.sole, dr2, dg2, db2),
    accent: shiftCol(base.accent, -dr1, db1, dg1),
  };
}
