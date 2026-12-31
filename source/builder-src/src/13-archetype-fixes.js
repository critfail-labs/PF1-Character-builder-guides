/* ---------- what an archetype takes away, where the data misses it ----------
   build_data.py reads "this ability replaces ..." out of the archetype texts; a few sentences are worded so that it doesn't.
   { repl: [features added to the list], not: [entries that are wrong], less: { feature: [class levels whose pick or step is gone] } } per 'archetype|class'. */
const ARCH_FIXES = {
  'Shield Champion|brawler': { repl: ['maneuver training'] }, 'Snakebite Striker|brawler': { less: { 'maneuver training': [3, 7, 11, 19] } },
  'Curator|occultist': { repl: ['magic circles', 'binding circles', 'fast circles'], less: { implements: [6, 14] } }, 'Outer Channeler|medium': { repl: ['haunt channeler'] },
  'Augur|skald': { repl: ['versatile performance'] }, 'Herald of the Horn|skald': { repl: ['spell kenning'] }, 'Guiding Blade|swashbuckler': { less: { deeds: [1, 7, 15] } },
  'Bonded Investigator|investigator': { less: { 'studied strike': [4, 8, 12, 16, 20] } }, 'Involutionist|spiritualist': { less: { 'calm spirit': [11, 15, 19] } },
  'Hidden Scarred Desert Drifter|cavalier': { less: { 'bonus feat': [] } }, // keeps them, with a wider choice (35-class-bonus-feats.js)
  'Sixth Wing Bulwark|warpriest': { less: { 'bonus feat': [6, 12, 18] } }, 'Courtly Hunter|hunter': { repl: ['teamwork feats'] }, // "the hunter's bonus teamwork feats"
  'Siegebreaker|fighter': { less: { 'bonus feat': [1, 2, 8] } }, // "the feat gained at 1st level"
  'Elemental Monk|monk': { less: { 'bonus feat': [1, 2, 6, 10, 14, 18] } }, 'Scroll Scholar|wizard': { less: { 'bonus feat': [5] } },
  'Enlightened Bloodrager|bloodrager': { repl: ['damage reduction', 'bloodline spell'], less: { bloodline: [], 'bloodline power': [1, 4] } }, // both keep the bloodline; its powers come later (39-bloodrager-bloodlines.js)
  "Prowler at World's End|bloodrager": { less: { bloodline: [], 'bloodline power': [1, 8, 16] } },
  'Aeromancer|arcanist': { less: { 'arcanist exploit': [1, 5, 11] } }, 'Monk of the Mantis|monk': { less: { 'ki power': [6, 10, 12] } }, // ki powers: the unchained monk's table
  'Possessed Shaman|shaman': { less: { 'wandering hex': [6] } }, // the one of 14th level stays
  'Eldritch Scoundrel|rogue': { less: { 'rogue talent': [2, 6, 10, 14, 18] } }, // its slower sneak attack: ARCH_SNEAK (30-calc.js)
  'Gravewalker|witch': { not: ['patron spells'] }, // "some of her patron spells": the others stay
  'Alley Witch|witch': { repl: ['patron'] }, 'Rhetorician|witch': { repl: ['patron'] }, 'Havocker|witch': { repl: ['patron'] }, 'Hidden Slaver Tribes Demon Dancer|skald': { less: { 'rage power': [3, 6, 9] } }, // the totems it gets instead: GIVEN_OPTIONS (66-option-effects.js)
  'Hidden Orc Hold War Drummer|skald': { less: { 'versatile performance': [7] } }, 'Psychic Duelist|psychic': { less: { 'discipline spell': [4] } },
  'Psychic Searcher|oracle': { not: ['normal mystery bonus spells at these levels'] }, // the mystery itself stays
  // "as well as X", "both X and Y", "the standard cavalier's X", or a misspelt name
  'Knight of the Sepulcher|antipaladin': { not: ['smite good use gained at 10th level'] }, 'Mindchemist|alchemist': { repl: ['mutagen'] }, 'Beastmorph|alchemist': { repl: ['poison immunity'] }, 'Royal Alchemist|alchemist': { repl: ['poison use'] }, 'Blood Arcanist|arcanist': { repl: ['magical supremacy'] },
  'Sharptooth|barbarian': { repl: ['uncanny dodge'] }, 'Arcane Healer|bard': { repl: ['lore master'] }, 'Dervish Dancer|bard': { repl: ['frightening tune'] },
  'Musketeer|cavalier': { repl: ['mount'] }, 'Urban Druid|druid': { repl: ['woodland stride'] }, 'World Walker|druid': { repl: ['venom immunity'] },
  'Hidden Frontier Free-Style Fighter|fighter': { repl: ['weapon training'] }, 'Thronewarden|gunslinger': { repl: ['bleeding wound'] },
  'Planar Rifter|gunslinger': { repl: ["death's shot"] }, 'Exorcist|inquisitor': { repl: ['true judgment'] }, 'Monk of the Healing Hand|monk': { repl: ['diamond body'] },
  'Sentinel|ranger': { repl: ["hunter's bond"] }, 'Jungle Lord|ranger': { repl: ['camouflage'] },
  'Sword Saint|samurai': { repl: ['mount'] },
  'Hallucinist|investigator': { repl: ['trap sense +1'], not: ['trap sense gained at 3rd level'] }, // one step of it
  'Vox|mesmerist': { repl: ['touch treatment'] }, 'Cult Master|mesmerist': { repl: ['touch treatment'] }, 'Spirit Walker|mesmerist': { repl: ['touch treatment'] }, // in two halves: "3rd- and 6th-level", "10th- and 14th-level"
  'Metamorph|alchemist': { repl: ['bomb'] }, 'Treesinger|druid': { repl: ['nature bond'] },
  'Visionary|shaman': { not: ['spirit magic spells gained from the shaman’s wandering spirit'], less: { 'wandering hex': [6] } }, // her own spirit still has its magic
};
// "weapon training 1, 2, 3, and 4": the name carries over to the bare numbers
for (const a of D.archetypes) { let name = ''; a.repl = a.repl && a.repl.map(r => { const m = /^(.*[a-z]) \d$/i.exec(r); if (m) name = m[1]; else if (!/^\d$/.test(r)) name = ''; else if (name) return `${name} ${r}`; return r; }); }
for (const [key, f] of Object.entries(ARCH_FIXES)) { const [n, cls] = key.split('|'), a = D.archetypes.find(x => x.n === n && archKey(x.cls) === archKey(cls)); if (!a) continue;
  if (f.not) a.repl = (a.repl || []).filter(r => !f.not.includes(r));
  if (f.repl) a.repl = [...new Set([...(a.repl || []), ...f.repl])]; if (f.less) a.less = Object.assign({}, a.less, f.less); }
