/* ---------- the rarer creatures in the companion guides ----------
   One row of GUIDE_KINDS (75-companion-guides.js) for each: drake (75-drake.js), homunculus (75-promethean.js), corpse companion, shadow
   and fiendish servant (75-servants.js). Their part of the character is what the player set for the class (C.pet, C.petFeats and, for a
   drake, its picks in C.choices). In a guide "on" is the drake's subtype, the corpse's body or the servant's creature.
   pick: level | field | value lines set: power (drake: the level is the drake's), variant, fight, unholy, classSkill. */
const copyOf = o => JSON.parse(JSON.stringify(o || {}));
/** The state of a creature kept by class. find(): that class or key; picks: ids in C.choices that belong to it. */
const classPart = (find, picks = []) => ({
  state: () => { const k = find(), own = ((C.choices || {})[k] || {}); return { k, pet: copyOf(petSet(k)), feats: byPosition((C.petFeats || {})[k]), picks: Object.fromEntries(picks.map(id => [id, copyOf(own[id])])) }; },
  put(v) { (C.pet = C.pet || {})[v.k] = v.pet; (C.petFeats = C.petFeats || {})[v.k] = v.feats; if (picks.length) Object.assign((C.choices = C.choices || {})[v.k] = C.choices[v.k] || {}, v.picks); },
});
const petOfKind = (R, word) => Object.values((R || {}).pets || {}).find(c => c && c.pet === word) || null;
const creatureRows = (c, foe) => [['Attacks', compAttackText(c)], c.pet === SERVANT_WORD.shadow ? ['Strength damage a round', '3.5 for each touch that hits'] : [`${c.staggered ? 'One attack' : 'Full attack'} against AC ${foe[0]}`, servantAverage(c, foe[0]).toFixed(1) + ' damage'], ['AC / hit points', `${c.ac.total} / ${c.hp.total}`],
  ['Fort / Ref / Will', ['fort', 'ref', 'will'].map(k => sgn(c.save[k].total)).join(' / ')], ['Initiative', sgn(c.init.total)], ['Maneuvers (CMB / CMD)', `${sgn(c.cmb)} / ${c.cmd}`]];
const raisedBy = (o, level) => Object.fromEntries(Object.entries(o || {}).filter(([l]) => +l <= level)), buildPicks = (b, field, level = 20) => (b.picks || []).filter(([l, f]) => f === field && l <= level);
/** Name, gear effects and what else the player typed stay; feats, ability raises and skills are the build's. */
const buildPet = (b, level, was) => ({ ...was.pet, incs: raisedBy(b.raises, level), ...(b.tricks ? { skills: b.tricks.split(/,\s*/) } : {}) });
const buildFeats = (b, level) => guideFeats(b, level).slice(0, petFeatCount(level));

const homunculusClass = () => heldClasses().map(([c]) => c).find(c => petLike(c) === 'Homunculus');
GUIDE_KINDS.homunculus = { word: 'homunculus', ...classPart(homunculusClass), level: R => (petOfKind(R, 'homunculus') || {}).n || 0, now: () => 'Homunculus', may: () => true, calc: R => homunculusCalc(R, homunculusClass(), levelsIn(homunculusClass())), rows: creatureRows,
  make: (b, level, was) => ({ ...was, pet: { ...buildPet(b, level, was), classSkills: buildPicks(b, 'classSkill').map(p => p[2]) }, feats: buildFeats(b, level) }) };

const drakeClass = () => heldClasses().map(([c]) => c).find(c => drakeOf(c)), drakeEnergy = b => (buildPicks(b, 'breath')[0] || [])[2];
GUIDE_KINDS.drake = { word: 'drake', ...classPart(drakeClass, ['drakeType', 'drakePower', 'drakeBreath']), level: R => (petOfKind(R, 'drake') || {}).n || (drakeClass() ? drakeOf(drakeClass()).level(levelsIn(drakeClass())) : 0), now: () => drakeType(drakeClass()), may: () => true,
  calc: R => drakeCalc(R, drakeClass(), levelsIn(drakeClass())), rows: creatureRows,
  make(b, level, was) { // the build names powers by the drake's level; the picks are kept by class level, in order
    const r = drakeOf(was.k), n = levelsIn(was.k), slots = choiceSlots(was.k, n).filter(s => s.sp.id === 'drakePower').map(s => s.key), want = buildPicks(b, 'power').map(p => p[2]), energy = drakeEnergy(b);
    return { ...was, pet: buildPet(b, level, was), feats: buildFeats(b, level), picks: { drakeType: { [r.from]: b.on }, drakePower: Object.fromEntries(slots.map((k, i) => [k, want[i]]).filter(x => x[1])), drakeBreath: energy ? { [r.from]: energy } : {} } }; } };

const heldServant = kind => servantsHeld().find(s => s.kind === kind), servantRow = (kind, field, extra) => ({ word: SERVANT_WORD[kind], ...classPart(() => (heldServant(kind) || {}).key), level: () => (heldServant(kind) || {}).n || 0, now: () => petSet((heldServant(kind) || {}).key)[field] || '', may: () => true,
  calc: R => SERVANT_CALC[kind](R, heldServant(kind)), rows: creatureRows, make: (b, level, was) => ({ ...was, pet: { ...was.pet, [field]: b.on } }), ...extra });
/** The last pick of a field at or below a level: a corpse is raised anew as its master grows. */
const latest = (b, field, level) => (buildPicks(b, field, level).pop() || [])[2];
GUIDE_KINDS.corpse = servantRow('corpse', 'body', { level: () => Math.min(20, (heldServant('corpse') || {}).limit || 0), // an alchemist's zombie may have twice the Hit Dice
  may: b => !heldServant('corpse').only || /^(zombie|fast|plague)$/.test((buildPicks(b, 'variant')[0] || [])[2]), now: () => petSet((heldServant('corpse') || {}).key).body ? 'Corpse' : '',
  make: (b, level, was) => ({ ...was, pet: { ...was.pet, body: latest(b, 'body', level) || b.on, variant: latest(b, 'variant', level) || '', fight: '', unholy: latest(b, 'unholy', level) || '' } }) });

GUIDE_KINDS.beast = servantRow('beast', 'creature', { now: () => petSet('Cohort').creature ? 'Mount' : '', level: () => !C.cohort && leadSource() && leadBy().beast ? Math.min(20, compLevel()) : 0, may: b => (servantStats(latest(b, 'creature', Math.min(20, compLevel()))) || {}).co <= leadCalc(R).max,
  state: () => ({ k: 'Cohort', pet: copyOf(petSet('Cohort')) }), put: v => { (C.pet = C.pet || {}).Cohort = v.pet; }, make: (b, level, was) => ({ ...was, pet: { ...was.pet, creature: latest(b, 'creature', level) } }) });
GUIDE_KINDS.shadow = servantRow('shadow', 'creature', { now: () => 'Shadow', make: (b, level, was) => was });
GUIDE_KINDS.fiend = servantRow('fiend', 'creature', { now: () => petSet((heldServant('fiend') || {}).key).creature ? 'Servant' : '', may: b => { const s = heldServant('fiend'), rec = servantStats(latest(b, 'creature', s.n) || ''); return !!rec && fiendFits(rec); },
  make: (b, level, was) => ({ ...was, pet: { ...was.pet, creature: latest(b, 'creature', level) } }) });

/** The picks of a build for the guide's page, one sentence for each field: "Creature: 5th Dire Ape, 7th Tiger". */
const PICK_WORDS = { body: 'Body', creature: 'Creature', power: 'Drake powers', breath: 'Breath', variant: 'Made into', unholy: 'Raised in', classSkill: 'Extra class skills' };
const PICK_NAMES = { variant: v => (CORPSE_VARIANTS[v] || { n: v }).n, unholy: v => v === '2' ? 'a desecrate at an evil altar' : 'a desecrate' };
const picksText = b => Object.entries(PICK_WORDS).map(([field, word]) => {
  const own = buildPicks(b, field); if (!own.length) return '';
  const alone = field === 'classSkill' || own.length === 1 && own[0][0] <= 1;
  return ` <b>${word}:</b> ${own.map(([l, , v]) => (alone ? '' : ordinalOf(l) + ' ') + esc((PICK_NAMES[field] || (x => x))(v))).join(', ')}.`;
}).join('');
for (const kind of ['drake', 'homunculus', 'corpse', 'beast', 'shadow', 'fiend']) GUIDE_KINDS[kind].picksText = picksText;
