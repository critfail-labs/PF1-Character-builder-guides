/* ---------- archetypes that change a class's spellcasting ----------
   castingOf(cls) is what a casting class casts like for this character: its own record, or a copy with the changes of the
   archetypes (and sorcerer mutated bloodlines) in CASTING. Every caster is made from it (casterStart, 12-classes.js), so
   spells per day, spells known, save DCs, concentration, spell pickers and the exports follow. Row fields:
     cls, arch    the class and the archetype          pick   [choice id, value]: only with this class choice (CLASS_CHOICES)
                                                       wb     the wildblooded (mutated) bloodline instead of an archetype
     cast         the ability that now casts (or () => ability)           all    true: it also takes over the class's other features
     slots        change to spells per day of every level that has any, 0 included ("one fewer spell of each level"; at 0
                  only bonus spells are left)          known  change to spells known (for an arcanist: prepared) of every level
     like         class whose spells per day, spells known and way of casting (spontaneous or prepared) it uses
     kind         'psychic' when its spells are
     list         spell list                           bonus  { spell level: name } known on top of the others
     none         true: the archetype gives up spells  max    highest spell level taken from the list
     slotsOf      class whose spells per day it uses, with one more spell known of each level (a medium who channels a caster's spirit)
     more         added to the ability's modifier for spells per day, the highest level and DCs
     table        its own spells per day, from level 0 zero   the list its 0-level spells come from, when it's another one
   A class without spells of its own casts when a row names both "like" (or "table") and "cast". */
const DIMINISHED = {
  'Alchemist': ['Alchemical Sapper', 'Construct Rider'], 'Bard': ['Arrowsong Minstrel'], 'Druid': ['Planar Extremist', 'Survivor'], 'Mesmerist': ['Umbral Mesmerist'], 'Oracle': ['Purifier'],
  'Cleric': ['Angelfire Apostle', 'Channeler of the Unknown', 'Cloistered Cleric', 'Crusader'], 'Paladin': ['Silver Champion'], 'Sorcerer': ['Umbral Scion'], 'Summoner': ['Pyroclast'], 'Witch': ['Witch-Watcher'],
  'Magus': ['Esoteric', 'Iron-Ring Striker', 'Hidden Ancient Imperium Artificer', 'Hidden Name 103 Dancer', 'Kensai', 'Myrmidarch', 'Skirnir', 'Soul Forger'],
};
const CASTING = [
  ...Object.entries(DIMINISHED).flatMap(([cls, archs]) => archs.map(arch => ({ cls, arch, slots: -1 }))),
  { cls: 'Bloodrager', arch: 'Bloody-Knuckled Rowdy', known: -1 }, { cls: 'Medium', arch: 'Hidden Name 90 Spirit Channeler', known: -1 },
  { cls: 'Medium', arch: 'Hidden Name 90 Spirit Channeler', pick: ['mind', 'Wis'], cast: 'Wis', all: true }, { cls: 'Sorcerer', arch: 'Crossblooded', known: -1 },
  { cls: 'Summoner', arch: 'Morphic Savant', known: -1, bonus: { 1: 'Protection from Law', 2: 'Shard of Chaos', 3: 'Magic Circle against Law', 4: 'Chaos Hammer', 5: 'Dispel Law', 6: 'Word of Chaos' } },
  { cls: 'Summoner', arch: 'Unwavering Conduit', known: -1, bonus: { 1: 'Protection from Chaos', 2: 'Arrow of Law', 3: 'Magic Circle against Chaos', 4: "Order's Wrath", 5: 'Dispel Chaos', 6: 'Dictum' } },
  { cls: 'Bard', arch: 'Chronicler of Worlds', cast: 'Int', all: true }, { cls: 'Bard', arch: 'Dwarven Scholar', cast: 'Wis', all: true },
  { cls: 'Cleric', arch: 'Elder Mythos Cultist', cast: 'Cha' }, { cls: 'Druid', arch: 'Feyspeaker', cast: 'Cha' },
  { cls: 'Inquisitor', arch: 'Living Grimoire', cast: 'Int', like: 'Warpriest' }, { cls: 'Inquisitor', arch: 'Sworn of the Eldest', cast: 'Cha', all: true },
  { cls: 'Arcanist', arch: 'Eldritch Font', slots: 1, known: -1 }, { cls: 'Investigator', arch: 'Jinyiwei', cast: 'Wis', like: 'Inquisitor', list: 'inquisitor', kind: 'divine' },
  { cls: 'Investigator', arch: 'Psychic Detective', like: 'Bard', list: 'psychic' }, { cls: 'Investigator', arch: 'Questioner', like: 'Bard', list: 'bard' },
  { cls: 'Bloodrager', arch: 'Id Rager', kind: 'psychic' }, { cls: 'Magus', arch: 'Eldritch Scion', cast: 'Cha', like: 'Bard' }, { cls: 'Magus', arch: 'Mindblade', like: 'Bard', kind: 'psychic' },
  { cls: 'Paladin', arch: 'Tortured Crusader', cast: 'Wis' }, { cls: 'Ranger', arch: 'Dandy', cast: 'Cha', like: 'Medium', list: 'bard' },
  { cls: 'Spiritualist', arch: 'Fractured Mind', cast: 'Cha' }, { cls: 'Witch', arch: 'Seducer', cast: 'Cha', all: true },
  // archetypes that give up their class's spells, and those that bring spells to a class without any
  ...['Skirmisher', 'Trapper', 'Jungle Lord', 'Sword-Devil', 'Hidden Name 170 Archer'].map(arch => ({ cls: 'Ranger', arch, none: true })),
  ...['Temple Champion', 'Warrior of the Holy Light', 'Virtuous Bravo', 'Tempered Champion'].map(arch => ({ cls: 'Paladin', arch, none: true })),
  ...['Dread Vanguard', 'Insinuator'].map(arch => ({ cls: 'Antipaladin', arch, none: true })), { cls: 'Bloodrager', arch: 'Untouchable Rager', none: true },
  { cls: 'Rogue', arch: 'Eldritch Scoundrel', cast: 'Int', like: 'Magus', list: 'wizard', max: 6 },
  { cls: 'Vigilante', arch: 'Warlock', cast: 'Int', like: 'Magus', list: 'wizard', max: 6 }, { cls: 'Vigilante', arch: 'Cabalist', cast: 'Int', like: 'Magus', list: 'witch', max: 6 },
  { cls: 'Vigilante', arch: 'Magical Child', cast: 'Cha', like: 'Summoner (Unchained)' }, { cls: 'Vigilante', arch: 'Zealot', cast: 'Wis', like: 'Inquisitor' }, { cls: 'Vigilante', arch: 'Avenging Beast', cast: 'Wis', like: 'Hunter' },
  { cls: 'Fighter', arch: 'Child of the Hidden Moon Goddess and the Hidden Wizard God', cast: 'Int', list: 'bloodrager', zero: 'wizard',
    table: () => Object.fromEntries(everyLevel(1, 1, 20).map(l => [l, [l >= 2 ? 1 + Math.floor(l / 6) : null, ...(l >= 5 ? CLS('Ranger').spd[l] : [null, null, null, null])]])) },
  ...['Ranger', 'Bloodrager'].map(like => ({ cls: 'Legendary Samurai', arch: 'Alternate feature: Spellcasting', pick: ['magic', like], like, cast: () => lsAbil() })), // 61-legendary-samurai.js
  { cls: 'Witch', arch: 'Ley Line Guardian', like: 'Sorcerer' }, { cls: 'Witch', arch: 'Scarred Witch Doctor', more: 1 }, { cls: 'Investigator', arch: 'Sleuth', none: true },
  ...['Archmage', 'Hierophant'].map(s => ({ cls: 'Medium', pick: ['spirit', s], slotsOf: 'Mesmerist' })),
  { cls: 'Arcanist', arch: 'Unlettered Arcanist', list: 'witch' }, { cls: 'Mesmerist', arch: 'Fey Trickster', list: 'hunter', kind: 'divine' }, { cls: 'Bard', arch: 'Speaker of the Palatine Eye', list: 'mesmerist', kind: 'psychic' },
  { cls: 'Paladin', arch: 'Pearl Seeker', like: 'Bloodrager' }, { cls: 'Occultist', arch: 'Reliquarian', kind: 'divine' },
  { cls: 'Sorcerer', wb: 'Empyreal', cast: 'Wis', all: true }, { cls: 'Sorcerer', wb: 'Sage', cast: 'Int', all: true },
];
/** Implement schools an occultist casts from at class level n: one spell of each level comes with each (no table). Panoplies teach none,
    a sha'ir's jin has a school of magic and an elemental one. */
const implementSchools = n => choiceSlots('Occultist', n).filter(s => s.sp.id === 'impl').map(choiceVal);
const spellSchools = n => implementSchools(n).filter(v => !v || / Implements$/.test(v)).length * (hasArch("Sha'ir") ? 2 : 1);
/** Spells known that follow another rule than the class table: class => (spell level, the table's number, highest castable level, class level) => number.
    An amnesiac holds on to half of her two highest levels; the rest are amnesia slots. */
const KNOWN_RULES = {
  Occultist: (s, v, top, n) => s || !hasArch('Reliquarian') ? spellSchools(n) : v,
  Psychic: (s, v, top) => hasArch('Amnesiac') && s && s > top - 2 ? Math.ceil(v / 2) : v,
};
/** An occultist's list may hold one spell of each level per school picked. Returns a test for further spells beside those in "list";
    a spell that passes counts as taken. Other classes: always true. */
function schoolRoom(K, list) {
  if (K.ci.cls !== 'Occultist' || hasArch("Sha'ir")) return () => true;
  const left = {}, picks = implementSchools(levelsIn('Occultist')); if (picks.some(v => !v)) return () => true;
  for (const v of picks) { const k = lc(v.split(' ')[0]); left[k] = (left[k] || 0) + 1; }
  const take = n => { const sp = spellNamed(n), k = lc((sp || {}).sch || ''); if (!sp) return true; if (!(left[k] > 0)) return false; left[k]--; return true; };
  list.forEach(take); return take;
}
/** Says which spells an occultist can't know, because no school picked has room for them at that level. */
function schoolOpen(O) {
  for (const K of (R.casterCalc || []).filter(k => k.ci.cls === 'Occultist')) for (const [s, list] of Object.entries(C[K.store.spells] || {})) {
    const may = schoolRoom(K, []), over = +s ? list.filter(n => !may(n)) : []; if (!over.length) continue;
    O.push({ id: 'school:' + s, label: 'CHECK', bad: true, title: `${nth(s)}-level spells: no implement school for ${over.map(n => spellParts(n).base || n).join(', ')}`, body: 'Each implement school you pick teaches one spell of each level, from that school.' });
  }
}
const castAbil = r => typeof r.cast === 'function' ? r.cast() : r.cast;
const castingRows = (cls, c = C) => CASTING.filter(r => archKey(r.cls) === archKey(cls) && (!r.pick || Object.values(((c.choices || {})[cls] || {})[r.pick[0]] || {}).includes(r.pick[1])) && (r.wb ? lc(String(c.wildblooded || '').replace(/ bloodline$/i, '')) === lc(r.wb) : !r.arch || (c.archetypes || []).some(a => lc(a) === lc(r.arch))));
/** The class's casting with the changes of CASTING; castingOf adds the spells its archetypes give (14-archetype-spells.js). */
const castingOf = cls => { const SB = castingRecord(cls); return SB.cast && archSpellRows(cls).length ? addArchetypeSpells(cls, Object.assign({}, SB)) : SB; };
function castingRecord(cls) {
  const base = CLS(cls), rows = castingRows(cls); if (!rows.length) return base;
  if (rows.some(r => r.none)) return Object.assign({}, base, { cast: null, spd: {}, known: null });
  if (!base.cast && !rows.some(r => r.cast)) return base;
  const SB = Object.assign({}, base), shift = (table, by, from) => Object.fromEntries(Object.entries(table).map(([l, row]) => [l, row.map((v, i) => typeof v === 'number' && i >= from ? Math.max(0, v + by) : v)]));
  for (const r of rows) {
    if (r.like) { const t = CLS(r.like); Object.assign(SB, { spd: t.spd, spd_from: t.spd_from, known: t.known, spont: t.spont }, base.cast ? {} : { list: t.list, cl_off: t.cl_off || 0 }); }
    if (r.slotsOf) { const t = CLS(r.slotsOf); SB.known = Object.fromEntries(Object.entries(SB.known).map(([l, row]) => [l, (t.spd[l] || []).reduce((out, v, i) => { const s = i + t.spd_from; if (v != null) out[s] = out[s] || 0; return out; }, [...row])])); Object.assign(SB, { spd: t.spd, spd_from: t.spd_from }); }
    if (r.more) SB.castMore = r.more;
    if (r.list) SB.list = r.list;
    if (r.kind) SB.castKind = r.kind;
    if (r.max) SB.maxLevel = r.max;
    if (r.table) Object.assign(SB, { spd: r.table(), spd_from: 0, spont: false, cl_off: 0 });
    if (r.zero) SB.zeroList = r.zero;
    if (r.cast) SB.cast = castAbil(r);
    if (r.slots) SB.spd = shift(SB.spd, r.slots, 0);
    if (r.known && SB.known) SB.known = shift(SB.known, r.known, 0);
    if (r.bonus) SB.bonusKnown = r.bonus;
  }
  return SB;
}
/** Ability modifiers as a class's own features see them: with "Wisdom instead of Charisma for all class features" (all),
    the class's usual casting ability reads as the new one. */
function modsFor(cls, M) { const r = castingRows(cls).find(x => x.all), was = r && CLS(cls).cast; return r ? Object.assign({}, M, { [was]: M[castAbil(r)] }) : M; }
