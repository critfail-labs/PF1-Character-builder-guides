/* ---------- a sorcerer's bloodlines ----------
   What the character's bloodline choice (C.bloodline, C.wildblooded) comes to once the archetypes are counted:
   bloodlines() the bloodline, or both of a crossblooded sorcerer; bloodPowers() the powers held at a sorcerer level;
   bloodSpells() the bonus spells. A crossblooded sorcerer picks one power at each step and the bonus spell of each step
   from either bloodline (class choices "second", "power", "spell").
   BLOODLINE_LOST says what an archetype takes away: powers (by the level that gives them, or by name), spells (by the
   level, or true for all), arcana, eschew (the Eschew Materials feat, where the archetype's text names it in passing). */
const SCHOOLS = ['Abjuration', 'Conjuration', 'Divination', 'Enchantment', 'Evocation', 'Illusion', 'Necromancy', 'Transmutation'];
const BLOOD_STEPS = [1, 3, 9, 15, 20], SPELL_STEPS = [3, 5, 7, 9, 11, 13, 15, 17, 19];
const BLOODLINE_LOST = {
  'Dragon Drinker': { arcana: true, powers: ['Claws'] }, 'Eldritch Scrapper': { powers: [1, 9, 15] }, 'Nine-Tailed Heir': { spells: true },
  'Hidden False God Priest': { eschew: true, spells: [3, 5], powers: [9] }, 'Seeker': { eschew: true, powers: [3, 15] }, 'Sorcerer of Sleep': { arcana: true, powers: [1] },
  'Stone Warder': { spells: [3] }, 'Tattooed Sorcerer': { powers: [1, 9] }, 'Umbral Scion': { powers: ['Shadowstrike'] }, 'Wishcrafter': { arcana: true, spells: true },
};
const mutationPick = k => (((C.choices || {}).Sorcerer || {}).mutation || {})[k] || ''; // a bloodline mutation taken in place of the power of level 1, 3 or 9
const bloodLost = what => [...Object.entries(BLOODLINE_LOST).filter(([a]) => hasArch(a)).flatMap(([, l]) => l[what] || []), ...(what === 'powers' ? [1, 3, 9].filter(mutationPick) : [])];
const arcanaLost = () => bloodLost('arcana').length > 0, eschewLost = () => !!replacedBy('eschew materials') || bloodLost('eschew').length > 0;
const isCrossblooded = () => hasArch('Crossblooded');
const wildRec = () => isCrossblooded() ? null : optFind('wildblooded', C.wildblooded), hasWild = n => lc((wildRec() || {}).n || '') === lc(n);
/** The bloodlines held, read from their text (bloodline() in 64-divine-arcane.js). */
const bloodlines = () => [bloodline(), isCrossblooded() && sorcPick('second') ? bloodline(sorcPick('second')) : null].filter(Boolean);
/** Every power the bloodlines offer, with the parent's powers a wildblooded bloodline replaces left out. */
const bloodOffer = M => { const ls = bloodlines(), w = wildRec(); return ls.length === 1 && w ? optionPowers(w, ls[0].rec, M) : ls.flatMap(b => optionPowers(b.rec, null, M)); };
function bloodPowers(n, M) {
  const lost = bloodLost('powers'), gone = p => lost.some(x => typeof x === 'number' ? stepOf(p) === x : lc(x) === lc(p.n)), stepOf = p => BLOOD_STEPS.filter(s => s <= p.lvl).pop();
  const all = bloodOffer(M).filter(p => powerReached(p, n)); if (!isCrossblooded()) return all.filter(p => !gone(p));
  const named = BLOOD_STEPS.filter(k => k <= n && !lost.includes(k)).map(k => powerPick(k)).filter(Boolean);
  return all.filter(p => named.includes(powerName(p)));
}
/** Whether a power is there at that level; a dragon disciple gets the breath weapon and the wings early. */
const DISCIPLE_EARLY = { 'Breath Weapon': 3, 'Wings': 9 };
const powerReached = (p, n) => p.lvl <= n || (/^Draconic/.test(p.opt.n) && levelsIn('Dragon Disciple', C.level) >= (DISCIPLE_EARLY[p.n] || 99));
/** The sorcerer level that counts for the bloodline's powers: a dragon disciple's levels add to it (blood of dragons). */
const bloodLevel = n => n + (isBlood(/^Draconic/) ? levelsIn('Dragon Disciple', C.level) : 0);
// a crossblooded sorcerer's power as the choice names it; two bloodlines can have a power of the same name
const powerName = p => `${p.n} (${p.opt.n.replace(/ Bloodline$/, '')})`;
const powerPick = k => (((C.choices || {}).Sorcerer || {}).power || {})[k] || '';
const powerOffer = s => bloodOffer(null).filter(p => p.lvl <= s.k && !BLOOD_STEPS.some(k => k < s.k && powerPick(k) === powerName(p))).map(p => ({ n: powerName(p), text: p.text }));
/** The bonus spells: { spell level: name } for sorcerer level n. */
function bloodSpells(n) {
  const ls = bloodlines(), lost = bloodLost('spells'), out = {}; if (!ls.length || lost.includes(true) || replacedBy('bloodline spell')) return out;
  for (const k of SPELL_STEPS) if (k <= n && !lost.includes(k)) { const s = (k - 1) / 2, own = ls.length > 1 ? (((C.choices || {}).Sorcerer || {}).spell || {})[k] : ''; const nm = ls.length > 1 ? own : ls[0].spells[s]; if (nm) out[s] = nm; }
  return out;
}
const spellOffer = s => bloodlines().map(b => b.spells[(s.k - 1) / 2]).filter(Boolean).map(n => ({ n, text: '' }));
/** Its class skills: a bloodline that lets the player choose uses C.blSkill. */
function bloodSkills() {
  const out = []; for (const b of bloodlines()) { if (/any/i.test(b.skill)) { if (C.blSkill) out.push(C.blSkill); continue; }
    out.push(b.skill.replace(/\((\w)/, (m, x) => '(' + x.toLowerCase())); if (/^Imperious/.test(b.rec.n)) out.push('Diplomacy', 'Knowledge (history)', 'Knowledge (local)', 'Knowledge (nobility)', 'Linguistics'); }
  return [...new Set(out)];
}
const isBlood = re => bloodlines().some(b => re.test(b.rec.n));
/** Bloodline mutations (Magic Tactics Toolbox) by the class level whose bloodline power each replaces. */
const MUTATIONS = { Sorcerer: { 1: ['Blood Havoc'], 3: ['Blood Intensity'], 9: ['Blood Piercing'] }, Bloodrager: { 4: ['Blood Havoc', 'Blood Piercing'], 8: ['Blood Intensity'] } };
const mutationChoice = cls => ({ id: 'mutation', at: Object.keys(MUTATIONS[cls]).map(Number), optional: true, repl: 'bloodline power', label: 'Bloodline mutation in place of the bloodline power (optional)',
  from: s => (COPT.get('bloodrager-bloodline-mutations') || []).filter(r => MUTATIONS[cls][s.k].includes(r.n)) });
/* These belong to the bloodline or school picked on the class's own card. */
const OF_BLOODLINE = { name: () => (bloodline() || { rec: {} }).rec.n }, OF_SCHOOL = { name: () => C.school };
/** What the bloodline asks (rows of CLASS_CHOICES, 66-class-choices.js). */
const SORCERER_CHOICES = [
  mutationChoice('Sorcerer'),
  { id: 'second', arch: 'Crossblooded', at: 1, counted: true, from: () => D.options.bloodline.filter(b => b.n !== (bloodline() || { rec: {} }).rec.n).map(b => ({ n: b.n, text: b.text })), label: 'Second bloodline' },
  { id: 'power', arch: 'Crossblooded', at: BLOOD_STEPS, counted: true, from: powerOffer, hide: s => bloodlines().length < 2 || bloodLost('powers').includes(s.k), label: 'Bloodline power' },
  { id: 'spell', arch: 'Crossblooded', at: SPELL_STEPS, from: spellOffer, hide: s => bloodlines().length < 2 || bloodLost('spells').some(x => x === true || x === s.k), label: 'Bloodline spell' },
  { id: 'dragon', at: 1, from: () => DRAGON_TYPES(), hide: () => !isBlood(/^Draconic/), under: OF_BLOODLINE, label: 'Dragon type' },
  { id: 'element', at: 1, opts: Object.entries(ELEMENT_TYPES).map(([k, [e]]) => [k, `${k}: ${e}`]), hide: () => !isBlood(/^Elemental/) || hasWild('Lifewater'), under: OF_BLOODLINE, label: 'Element' },
  { id: 'luckSave', at: 3, opts: ['Fortitude', 'Reflex', 'Will'].map(x => [x, x]), hide: () => !isBlood(/^Hidden Tarot/), under: OF_BLOODLINE, label: 'See it coming: saving throw' },
  { id: 'schoolPower', at: 15, opts: SCHOOLS.map(x => [x, x]), hide: () => !isBlood(/^Arcane/), under: OF_BLOODLINE, label: 'School power: school of magic' },
];
/** What an arcane school asks. */
const isSchool = re => re.test(C.school || '') || re.test((optFind('school', C.school) || {}).parent || '');
const WIZARD_CHOICES = [
  { id: 'energy', at: 1, opts: ENERGY_KINDS.map(x => [x, x]), hide: () => !isSchool(/^Abjuration/), under: OF_SCHOOL, label: 'Resistance: energy type (can change daily)' },
  { id: 'ability', at: [1, 20], from: () => (isSchool(/^Wood/) ? ['Dex', 'Con', 'Wis'] : ['Str', 'Dex', 'Con']).map(n => ({ n, text: '' })), hide: () => !isSchool(/^(Transmutation|Wood)/), under: OF_SCHOOL, label: 'Enhancement: ability score (can change daily)' },
  { id: 'undead', at: 1, opts: ['Command Undead', 'Turn Undead'].map(x => [x, x]), hide: () => !isSchool(/^Necromancy/) || /^Life/.test(C.school), under: OF_SCHOOL, label: 'Power over undead: feat' },
];
