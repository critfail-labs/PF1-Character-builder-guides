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

// Size effects parsed from the Size Quality text ("+2 size bonus to Strength", "–4 size penalty on Stealth checks")
function sizeEffectsFor(size, withAbilities) {
  const sz = RB.sizes.find(x => x.n === size); if (!sz) return [];
  const txt = rbOptText(RB.sizeText, size); const out = [];
  for (const m of txt.matchAll(/([+–-])(\d+) size (?:bonus|penalty) (?:to|on) (Strength|Dexterity|Stealth)/g)) {
    const v = (m[1] === '+' ? 1 : -1) * +m[2];
    if (m[3] === 'Stealth') out.push(`skill:Stealth size ${sgn(v)}`);
    else if (withAbilities) out.push(`${ABIL_FULL[lc(m[3])]} size ${sgn(v)}`);
  }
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
function slotPool(slot, grp, picks) {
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
const validateAbilQ = (q, m) => !!abilQSolve(q, m);

// Traits the builder applies itself (outside the effect box). Keep in step with raceMods() and raceFeatures().
const RB_AUTO = [
  [/^Advanced (Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)$/, m => `${ABIL_FULL[lc(m[1])]} +2 (racial), applied to your scores`],
  [/^(Flexible|Static) Bonus Feat$/, () => 'one extra feat slot at 1st level (Feats tab)'],
  [/^Skilled$/, () => '+1 skill rank per level (Skills tab)'],
  [/^Focused Study$/, () => 'Skill Focus bonus feats at 1st, 8th and 16th level: add them as bonus feats'],
];
function rbAuto(n) { for (const [re, f] of RB_AUTO) { const m = re.exec(n); if (m) return f(m); } return ''; }
