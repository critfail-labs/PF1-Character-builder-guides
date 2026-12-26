/* ---------- Feats granted by racial traits ----------
   One table for every racial trait that gives a feat or a feat slot: the race builder's traits (custom race,
   C.race.traits) and a standard race's own and alternate traits (C.race.std, C.race.alts; a standard trait an
   alternate replaces gives nothing). raceFeatSlots() turns them into feat slots for featSlots() (30-calc.js).

   RACE_FEATS: trait name -> grant, or a list of grants when the same name differs by race ({ race } picks one).
     open: true          an ordinary extra feat slot at 1st level (Human Bonus Feat, Flexible Bonus Feat)
     fixed: 'Feat'       the feat itself, granted (nothing to choose; counts for prerequisites like any feat)
     allow: [names], txt the player picks the feat from this list, e.g. Skill Focus (and names its skill)
     allow: 'noPrereq'   any feat without prerequisites (Static Bonus Feat)
     lvls: [1, 8, 16]    character levels the slots come at (default 1st only)
     waive: 'text'       prerequisites waived, with the reason shown in the feat's status
     need: { Dex: 13 }   only when the character's score is at least this (Hidden Underworld Stalker)
     ranks: 1            extra skill rank per level instead of a feat (Half-Orc Human-Raised: "the human's skilled trait")
   tests/race-feats.js checks every racial trait text that says "bonus feat" or "gain the X feat" is either in this
   table or in RACE_FEATS_NONE, so a trait added to the reference data can't be missed silently. */
const SKILL_FOCUS = { allow: ['Skill Focus'], txt: 'Skill Focus: name the skill' };
const RACE_FEATS = {
  // race builder (Advanced Race Guide pp.224-238)
  'Flexible Bonus Feat': { open: true },
  'Static Bonus Feat': { allow: 'noPrereq', txt: 'a feat with no prerequisites' },
  'Focused Study': { ...SKILL_FOCUS, lvls: [1, 8, 16] }, // race builder trait and Human alternate trait
  'Quick Reactions': { fixed: 'Improved Initiative' },
  'Nimble Attacks': { fixed: 'Weapon Finesse' },
  'Fleet-Footed': { fixed: 'Run' },
  'Hidden Underworld Stalker': { fixed: 'Nimble Moves', need: { Dex: 13 } },
  'Grabbing Appendages': { fixed: 'Improved Grapple' },
  // standard races: standard traits
  'Bonus Feat': { open: true },
  'Adaptability': SKILL_FOCUS,
  'Primitive Feat': { allow: ['Endurance', 'Fleet', 'Great Fortitude', 'Iron Will', 'Lightning Reflexes', 'Toughness'], txt: 'Endurance, Fleet, Great Fortitude, Iron Will, Lightning Reflexes or Toughness' },
  'Psychic Attunement': { allow: ['Psychic Virtuoso', 'Psychic Sensitivity'], txt: 'Psychic Virtuoso, or Psychic Sensitivity if you can\'t use occult skill unlocks yet', waive: 'Granted by your race' },
  // standard races: alternate traits
  'Siege Survivor': { fixed: 'Endurance' },
  'Wanderer': { fixed: 'Endurance' },
  "Shaman's Apprentice": { fixed: 'Endurance' },
  'Unstoppable': { fixed: 'Toughness' },
  'Fey-Quickened': { fixed: 'Run' },
  'Shadowhunter': [{ race: 'Human', fixed: 'Iron Will' }],
  'Skilled': [{ race: 'Half-Orc', ranks: 1 }, { race: 'Kitsune', ranks: 1 }], // alternate traits; a standard Skilled is read in raceFeatures (30-calc.js)
  'Round Ears': { ranks: 1 },
  'Human-Raised': [{ race: 'Elf', ...SKILL_FOCUS }, { race: 'Half-Orc', ranks: 1 }],
  'Overwhelming Magic': { allow: ['Spell Focus'], txt: 'Spell Focus: name the school' },
  'Illustrious Urbanite': { allow: ['Spell Focus'], txt: 'Spell Focus (conjuration, illusion or transmutation)' },
  'Psychic Sensitivity': { fixed: 'Psychic Sensitivity' },
  'Occult Scion': { fixed: 'Psychic Sensitivity' },
  'Starchild': { fixed: 'Psychic Sensitivity' },
  'Ancestral Arms': { allow: ['Exotic Weapon Proficiency', 'Martial Weapon Proficiency'], txt: 'Exotic or Martial Weapon Proficiency: name the weapon' },
  'Superior Shapeshifter': { fixed: 'Fox Shape' },
  'Adoptive Parentage': { allow: ['Skill Focus', 'Weapon Focus'], txt: 'Skill Focus or Weapon Focus, only if the adopted race has no weapon familiarity (else leave it empty)' },
};
// Traits whose text mentions a feat without granting one (they only use a feat's effect or ease its prerequisites)
const RACE_FEATS_NONE = ['Crystalline Form', 'Heroic', 'Scion of Humanity', 'Dirty Trickster', 'Crossbow Training',
  'Bound to MathFinder World', 'War-Leader', 'Dragon Scholar', 'Powerful Presence', 'Draconic Heritage', 'Spellcaster Sneak', 'Claw Attack',
  'Mostly Human', 'Pass for Human', 'Scion of Shadows', 'Oread Gem Magic', 'Drow Heritage', 'Military Tradition', 'Halfling Jinx', 'Social Ties'];

const ordinalOf = n => n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
const noApos = n => String(n || '').replace(/[’‘]/g, "'");
// The grant for a trait name, for this race (standard race name, or '' for a custom race)
function raceFeatGrant(name, race) {
  const g = RACE_FEATS[noApos(name)]; if (!g) return null;
  if (!Array.isArray(g)) return g;
  return g.find(x => x.race && lc(x.race) === lc(race || '')) || g.find(x => !x.race) || null;
}
/** The effect an alternate racial trait starts with: its flat bonuses (build_data.py), else what its wording gives. */
const altEffect = (r, before43) => raceTraitFx(r, before43); // 21-read-bonuses.js
// Racial traits the character has now, in order: [{ n, race }]
function heldRaceTraits() {
  const r = C.race;
  if (r.mode === 'custom') return (r.traits || []).map(t => ({ n: t.n, race: '' }));
  const s = RACE.get(lc(r.std)); if (!s) return [];
  const rep = stdReplaced();
  return [...(s.traits || []).filter(n => !rep.has(lc(n))), ...(r.alts || []).map(a => a.n)].map(n => ({ n, race: s.n })).concat(builtTraits().map(t => ({ n: t.n, race: '' })));
}
// Feats from racial traits as they stand: [{ trait, grant }] (a need the character doesn't meet leaves the grant out)
function raceFeatGrants() {
  const out = [];
  for (const t of heldRaceTraits()) {
    const g = raceFeatGrant(t.n, t.race); if (!g) continue;
    if (g.need && Object.entries(g.need).some(([a, v]) => abilAtLevel(a, C.level) < v)) continue;
    out.push({ trait: noApos(t.n), grant: g });
  }
  return out;
}
const NO_PREREQ = { txt: 'feat with no prerequisites', ok: f => !f.req || !Object.keys(f.req).length };
/* Feat slots from racial traits, up to character level L. Open slots keep the keys 'race', 'race1'... (saves made before
   v0.17 store their feat there); the others are 'rf' + the trait's name + the slot's level. */
function raceFeatSlots(L) {
  const slots = []; let open = 0;
  for (const { trait, grant: g } of raceFeatGrants()) {
    if (g.ranks) continue;
    const why = trait + ' (racial trait)';
    if (g.open) { slots.push({ key: open ? 'race' + open : 'race', lvl: 1, why: trait === 'Bonus Feat' ? 'Race bonus feat' : why }); open++; continue; }
    for (const lvl of g.lvls || [1]) {
      if (lvl > L) continue;
      const s = { key: 'rf' + trait.replace(/\W+/g, '') + lvl, lvl, why: (g.lvls ? `${trait} ${lvl}` : trait) + ' (racial trait)' };
      if (g.fixed) s.fixed = g.fixed;
      else { s.allow = g.allow === 'noPrereq' ? NO_PREREQ : ALLOW.list(g.allow, g.txt); if (g.waive) s.noPrereq = g.waive; }
      slots.push(s);
    }
  }
  return slots;
}
// "Automatic" note for a trait: race builder (rbAuto, 15-race-rules.js) and taken alternate traits (72-race-view.js)
function raceFeatAuto(name, race = '') {
  const g = raceFeatGrant(name, race); if (!g) return '';
  if (g.open) return 'one extra feat slot at 1st level (Feats tab)';
  if (g.ranks) return `+${g.ranks} skill rank per level (Skills tab)`;
  const at = (g.lvls || [1]).map(ordinalOf).join(', ').replace(/, ([^,]*)$/, ' and $1') + ' level';
  const need = g.need ? ` (with ${Object.entries(g.need).map(([a, v]) => a + ' ' + v).join(', ')} or higher)` : '';
  return g.fixed ? `${g.fixed} as a bonus feat${need}, shown on the Feats tab` : `bonus feat slot at ${at} for ${g.txt} (Feats tab)`;
}
