/* ---------- race builder rules (Advanced Race Guide) ----------
   Everything here is read from the race-builder reference text where possible, so a data refresh
   updates what the page explains. Hand-written parts are marked and kept small:
   ABILQ_SPEC turns each Ability Score Quality paragraph into "slots" the user fills from dropdowns. */

// Paragraph for one option inside a quality's rule text: "Name (N RP)\n\n…" or "Name (N RP): …"
function rbOptText(full, name) {
  if (!full) return '';
  const esc_ = name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const m = new RegExp('(?:^|\\n)' + esc_ + ' \\((?:–|-)?\\d+ RP\\)(?::\\s*|\\s*\\n+)([\\s\\S]*?)(?=\\n\\n?[A-Z][\\w ()]+ \\((?:–|-)?\\d+ RP\\)|$)').exec(full);
  return m ? m[1].trim() : '';
}
const rbPrereq = t => { const m = /^Prerequisites?: ([^;]+);/.exec(t || ''); return m ? m[1] : ''; };
const rbBody = t => String(t || '').replace(/^Prerequisites?: [^;]+;\s*(Benefit|Modifiers): /, '');

// Table 4-1 (power levels): RP range and traits per category
function powerTable() {
  const out = {};
  for (const m of String(RB.powerText || '').matchAll(/\|\s*(Standard|Advanced|Monstrous)\s*\|\s*(\d+)(?:-(\d+)|\+)\s*\|\s*(\d+)\s*\|/g))
    out[lc(m[1])] = { min: +m[2], max: m[3] ? +m[3] : Infinity, perCat: +m[4] };
  return out;
}

// Size effects: the skill modifiers of every size (Core Rulebook: Stealth is twice Fly; forms reach sizes the race builder
// doesn't have), and the race builder's ability changes, read from its Size Quality text ("+2 size bonus to Strength")
const FLY_SIZE = { Fine: 8, Diminutive: 6, Tiny: 4, Small: 2, Large: -2, Huge: -4, Gargantuan: -6, Colossal: -8 };
function sizeEffectsFor(size, withAbilities) {
  const out = [], fly = FLY_SIZE[size];
  if (withAbilities && RB.sizes.some(x => x.n === size)) for (const m of rbOptText(RB.sizeText, size).matchAll(/([+–-])(\d+) size (?:bonus|penalty) (?:to|on) (Strength|Dexterity)/g)) out.push(`${ABIL_FULL[lc(m[3])]} size ${sgn((m[1] === '+' ? 1 : -1) * +m[2])}`);
  if (fly) out.push(`skill:Stealth size ${sgn(2 * fly)}`, `skill:Fly size ${sgn(fly)}`);
  return out;
}

// Type: the bullet list of features, and the senses traits the type grants
function typeInfo(name) {
  const t = RB.types.find(x => x.n === name); if (!t) return null;
  const bullets = [...String(t.text).matchAll(/\n\* ([^\n]+)/g)].map(m => m[1]);
  const senses = bullets.map(b => /have the ([\w -]+?) racial trait/.exec(b)).filter(Boolean).map(m => m[1]);
  return { ...t, bullets, senses };
}

/* Ability Score Quality slots. pool: P (physical), M (mental), any, X (the group you pick), Y (the other group).
   all: give every score in that group the value. Every slot needs a different score. */
const ABILQ_SPEC = {
  'Standard': { slots: [{ v: 2, pool: 'P' }, { v: 2, pool: 'M' }, { v: -2, pool: 'any' }] },
  'Weakness': { slots: [{ v: 2, pool: 'P' }, { v: 2, pool: 'M' }, { v: -4, pool: 'any' }] },
  'Flexible': { slots: [{ v: 2, pool: 'any' }, { v: 2, pool: 'any' }] },
  'Human Heritage': { slots: [{ v: 2, pool: 'any' }] },
  'Greater Paragon': { slots: [{ v: 4, pool: 'any' }, { v: -2, pool: 'P' }, { v: -2, pool: 'M' }] },
  'Paragon': { slots: [{ v: 4, pool: 'any' }, { v: -2, all: 'other0' }] },
  'Advanced': { group: true, slots: [{ v: 2, all: 'X' }, { v: 4, pool: 'Y' }, { v: -2, pool: 'Y' }] },
  'Specialized': { group: true, slots: [{ v: 2, pool: 'X' }, { v: 2, pool: 'X' }, { v: -2, pool: 'Y' }] },
  'Greater Weakness': { group: true, slots: [{ v: -4, pool: 'X' }, { v: -2, pool: 'X' }, { v: 2, pool: 'X' }] },
  'Mixed Weakness': { group: true, slots: [{ v: 2, pool: 'X' }, { v: -2, pool: 'X' }, { v: 2, pool: 'Y' }, { v: -4, pool: 'Y' }] },
};
const GRP = { P: PHYS, M: MENT };
const GRP_NAME = { P: 'physical', M: 'mental' };
function slotPool(slot, grp) {
  const other = grp === 'P' ? 'M' : 'P';
  const p = slot.pool === 'X' ? grp : slot.pool === 'Y' ? other : slot.pool;
  return p === 'any' ? ABIL : GRP[p];
}
function slotLabel(slot, grp) {
  const v = sgn(slot.v), other = grp === 'P' ? 'M' : 'P';
  if (slot.all === 'X') return `${v} to all ${GRP_NAME[grp]} scores`;
  if (slot.all === 'other0') return `${v} to all scores of the other type`;
  const p = slot.pool === 'X' ? grp : slot.pool === 'Y' ? other : slot.pool;
  return `${v} to ${p === 'any' ? 'any' : 'a ' + GRP_NAME[p]} score`;
}
// pick = { grp: 'P'|'M', s: ['Dex', 'Wis', ...] } (one entry per slot; '' for an "all" slot)
function abilQApply(q, pick) {
  const spec = ABILQ_SPEC[q]; const m = { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 }; if (!spec) return m;
  const grp = pick.grp || 'P';
  spec.slots.forEach((sl, i) => {
    if (sl.all === 'X') GRP[grp].forEach(a => m[a] += sl.v);
    else if (sl.all === 'other0') { const a0 = pick.s[0]; if (a0) GRP[PHYS.includes(a0) ? 'M' : 'P'].forEach(a => m[a] += sl.v); }
    else if (pick.s[i]) m[pick.s[i]] += sl.v;
  });
  return m;
}
function abilQComplete(q, pick) {
  const spec = ABILQ_SPEC[q]; if (!spec) return false;
  const used = spec.slots.map((sl, i) => sl.all ? null : pick.s[i]).filter(x => x !== null);
  return used.every(Boolean) && new Set(used).size === used.length && spec.slots.every((sl, i) => sl.all || slotPool(sl, pick.grp || 'P').includes(pick.s[i]));
}
// Find picks that produce the given modifiers (used for templates, imports and old saves).
function abilQSolve(q, mods) {
  const spec = ABILQ_SPEC[q]; if (!spec) return null;
  const want = ABIL.map(a => +mods[a] || 0).join(',');
  for (const grp of spec.group ? ['P', 'M'] : ['P']) {
    const rec = (i, s) => {
      if (i === spec.slots.length) { const p = { grp, s: s.slice() }; return abilQComplete(q, p) && ABIL.map(a => abilQApply(q, p)[a]).join(',') === want ? p : null; }
      const sl = spec.slots[i]; if (sl.all) return rec(i + 1, [...s, '']);
      for (const a of slotPool(sl, grp)) if (!s.includes(a)) { const r = rec(i + 1, [...s, a]); if (r) return r; }
      return null;
    };
    const r = rec(0, []); if (r) return r;
  }
  return null;
}

// Traits the builder applies itself (outside the effect box). Keep in step with raceMods() and raceFeatures().
// Traits that grant feats or feat slots come from RACE_FEATS (16-race-feats.js), see rbAuto().
const RB_AUTO = [
  [/^Advanced (Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)$/, m => `${ABIL_FULL[lc(m[1])]} +2 (racial), applied to your scores`],
  [/^Skilled$/, () => '+1 skill rank per level (Skills tab)'],
];

/* Racial traits that can be taken more than once (each trait's Special line, Advanced Race Guide pp.220-238).
   max: picks allowed; step: each extra pick costs this much more than the one before (Fast 1, 2, 3...);
   extra: a fixed cost for every pick after the first (Flight +2 RP per step); param: what each pick names;
   spell: cost from the spell's level (lvl * mult, at least floor), spells of level lo to hi.
   A trait not listed here can be taken once. */
const ENERGY = 'energy type';
const RB_REPEAT = {
  'Advanced Strength': { max: 9, step: 1 }, 'Advanced Dexterity': { max: 9, step: 1 }, 'Advanced Constitution': { max: 9, step: 1 },
  'Advanced Intelligence': { max: 9, step: 1 }, 'Advanced Wisdom': { max: 9, step: 1 }, 'Advanced Charisma': { max: 9, step: 1 },
  'Fast': { max: 9, step: 1 }, 'Improved Natural Armor': { max: 9, step: 1 }, 'Fast Healing': { max: 9, step: 1 },
  'Improved Resistance': { max: 4, step: 1, param: ENERGY }, 'Elemental Immunity': { max: 4, step: 1, param: ENERGY },
  'Breath Weapon': { max: 9, step: 1, param: 'energy or augmentation' },
  'Energy Resistance': { max: 4, param: ENERGY }, 'Elemental Vulnerability': { max: 4, param: ENERGY },
  'Natural Attack': { max: 5, param: 'attack' }, 'Skill Bonus': { max: 3, param: 'skill' },
  'Bite': { max: 2 }, 'Weapon Familiarity': { max: 2, param: 'weapons' }, 'Multi-Armed': { max: 2 }, 'Powerful Swimmer': { max: 2 },
  'Burrow': { max: 2 }, 'Flight': { max: 5, extra: 2 }, 'Quadruped': { max: 9, extra: 1 },
  'Spell-Like Ability, Lesser': { max: 3, param: 'spell', spell: { lo: 0, hi: 2, mult: 1, floor: 1 } },
  'Spell-Like Ability, Greater': { max: 3, param: 'spell', spell: { lo: 3, hi: 4, mult: 1, floor: 3 } },
  'Spell-Like Ability, At-Will': { max: 5, param: 'spell', spell: { lo: 0, hi: 3, mult: 2, floor: 2 } },
};
const repeatRule = n => RB_REPEAT[n] || { max: 1 };
// Lowest level the spell has on any class list (the race builder doesn't name a list); null if not found
const slaLevel = name => { const sp = spellNamed(name); if (!sp || !sp.lv) return null; const v = Object.values(sp.lv).map(Number); return v.length ? Math.min(...v) : null; };
// RP for the k-th pick (from 1) of trait n; t is the taken entry (spell picks read its level)
function rbPickCost(n, k, t) {
  const d = RB.traits.get(lc(n)); const rule = repeatRule(n); const base = d ? (d.rp ?? 0) : (+(t && t.rp) || 0);
  if (rule.spell) { const L = t && t.lvl !== '' && t.lvl != null ? +t.lvl : slaLevel(t && t.param); return Math.max(rule.spell.floor, (L ?? rule.spell.lo) * rule.spell.mult); }
  if (k > 1 && rule.extra) return rule.extra;
  return base + (rule.step ? (k - 1) * rule.step : 0);
}
// Fly maneuverability from the number of Flight picks: clumsy, then one step better per extra pick
const FLY_MAN = ['clumsy', 'poor', 'average', 'good', 'perfect'];
const flyManeuver = ft => { const form = formNow(); if (form && (form.man || !form.own)) return form.man; const n = builtTraits().filter(t => t.n === 'Flight').length, fly = raceSpeeds().fly, from = fly ? FLY_MAN.indexOf(fly.man) + 1 : 0; return n ? FLY_MAN[Math.min(from + n, 5) - 1] : fly && fly.ft === ft ? fly.man : ''; }; // not when a faster fly speed from elsewhere counts
// Effect of the k-th pick of a trait: later picks of some traits add something other than the first pick's effect
function rbPickEffect(d, k) {
  if (k > 1 && d.n === 'Flight') return 'speed:fly +10';
  if (k > 1 && d.n === 'Burrow') return 'speed:burrow =30';
  if (k > 1 && d.n === 'Quadruped') return ''; // more legs: +4 CMD against trip attempts only (not a number on the sheet)
  return raceTraitFx(d); // 21-read-bonuses.js
}

function rbAuto(n) { for (const [re, f] of RB_AUTO) { const m = re.exec(n); if (m) return f(m); } return raceFeatAuto(n); }
