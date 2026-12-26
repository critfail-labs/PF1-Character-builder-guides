/* ---------- the smaller bonuses of hybrid, occult, shifter and vigilante archetypes ----------
   Rows as in 38-class-fx.js: [archetype, feature, class level it starts, effects, state]. The bonuses that make these archetypes
   work are in 38-other-class-fx.js; here is the rest: lore skills, a home terrain, saves against one kind of magic, and the
   forms and mutations a player picks (bodyRows). Bonuses that are always on for a skill are rows of ARCH_BONUS (33-archetype-bonuses.js). */
const swimsLikeWalks = () => `speed:swim =${ownLand()}`, climbsLikeWalks = () => `speed:climb =${ownLand()}`;
const inPlace = (fx, ok = lightArmor) => (n, M, R) => ok(R) ? typeof fx === 'function' ? fx(n, M, R) : fx : '';
const beastBonus = n => 2 * UP(3, 4, 5)(n); // Hidden Viking beast-wrestler: +2 against the first kind of creature, up to +10
const ASPECT_OF_LAW = 'Aspect of law'; // its base attack bonus: BAB_STATES (38-other-class-fx.js)
const stolen = n => n >= 16 ? [6, 4, 2] : n >= 11 ? [4, 2, 2] : [2, 2, 0]; // blighted defiler: Strength, the ability you choose, the other
addClassFx({
  'Investigator': [
    ['', 'alchemy', 1, n => `skill:Craft (alchemy) competence +${n} when making alchemical items`], ['Scavenger', 'alchemy', 21, ''], // a scavenger builds gadgets instead
    ['Cryptid Scholar', 'intuitive monster lore', 2, (n, M) => M.Wis > 0 ? `skill:Knowledge +${M.Wis} when identifying creatures` : ''],
    ['Cryptid Scholar', 'opportune advice', 4, n => (v => `ac insight +${v}; saves insight +${v}`)(UP(4, 4, 5)(n)), 'Opportune advice'],
    ['Cult Hunter', 'sense madness', 1, skillWhen('Sense Motive', halfLevel, 'when judging madness')], ['Cult Hunter', 'student of the beyond', 2, skillWhen('Knowledge, Spellcraft', halfLevel, 'about summoning, portals and planar travel')],
    ['Hallucinist', 'psychedelic perception', 1, n => [`skill:Perception insight +${n >= 15 ? 10 : n >= 11 ? 8 : n >= 7 ? 6 : n >= 3 ? 4 : 2}`, 'Dex -2', lowLight(), n >= 7 && `sense:see invisibility =0; ${darkBy(60, 30)(n)}`, n >= 15 && 'sense:blindsense =60'].filter(Boolean).join('; '), 'Hallucinogen'],
    ['Hallucinist', 'drug resistance', 2, n => n >= 11 ? immunes('drug addiction') : againstPoison(n, 'drug addiction')],
    ['Jinyiwei', 'suspicious mind', 1, n => `skill:Linguistics +${halfLevel(n)} when detecting forgeries; skill:Perception +${halfLevel(n)} when seeing through disguises and finding hidden creatures and doors`],
    ['Jinyiwei', 'celestial insight', 3, n => `saves competence +${UP(3, 3, 6)(n)} vs enchantment and illusion`],
    ['Hidden University City Inspector', 'relentless pursuit', 5, `attack +2; damage +2; ${skillsTo(STUDY_SKILLS, 2)}`, 'Relentless pursuit'], ['Majordomo', 'paper trail', 1, skillWhen('Linguistics, Profession', halfLevel, 'about paperwork and forgeries')],
    ['Malice Binder', 'take a bit more', 8, 'cmb competence +2 when stealing a token'], ['Natural Philosopher', 'track', 1, trackFx], ['Natural Philosopher', 'herbalism', 3, skillWhen('Profession (herbalist)', n => `competence +${halfLevel(n)}`, 'when finding herbs')],
    ['Portal Seeker', 'resist teleportation', 2, saveVs(n => 1 + UP(2, 3)(n), 'being teleported and imprisonment')], ['Profiler', 'divination analysis', 2, saveVs(UP(2, 3, 3), 'divination')], ['Profiler', 'pack psychology', 7, 'ac +1 vs thinking creatures around you'],
    ['Reckless Epicurean', 'a familiar taste', 2, skillWhen('Perception, Spellcraft', halfLevel, 'when identifying potions')], ['Spiritualist', 'whispering spirits', 4, (n, M) => (v => `ac insight +${v}; saves insight +${v}`)(Math.max(1, M.Wis)), 'Whispering spirits'],
    ['Hidden Law Monitor Arbiter', 'fluent speaker', 3, skillWhen('Diplomacy, Disguise, Sense Motive', UP(3, 3, 6), 'among speakers of your chosen languages')],
  ],
  'Hunter': [
    ['Aquatic Beastmaster', 'oceanic defense', 4, saveVs(4, 'water spells and the abilities of aquatic creatures')], ['Feykiller', "resist nature's lure", 4, saveVs(4, 'the magic of fey, and effects on or of plants')],
    ['Chameleon Adept', 'savage diplomacy', 2, n => skillsTo('Diplomacy, Intimidate', `circumstance +${2 + (n >= 5 ? UP(5, 4)(n) : 0)}`), 'Near your companion'],
    ['Flood Flourisher', 'watery stride', 5, n => `speed:swim =${Math.min(30, ownLand()) + (n >= 18 && !replacedBy('fast swimmer') ? 20 : 0)}`],
    ['Roof Runner', 'natural leaper', 2, skillWhen('Acrobatics', halfLevel, 'when jumping')], ['Roof Runner', 'master climber', 20, climbsLikeWalks],
    ['Treestrider', 'brachiation', 1, n => `speed:climb =${n >= 8 ? ownLand() : 5 * Math.floor(ownLand() / 10)}`, 'Brachiation'], ['Uprooter Scout', 'lore of the blight', 6, inTerrain(n => 2 * UP(6, 5)(n)), terrainState('the Abyss')],
  ],
  'Brawler': [
    ['Turfer', 'terrain mastery', 4, inPlace(n => `speed enhancement +${10 * UP(4, 6, 3)(n)}`), 'On your turf'], ['Hinyasi', 'improvisation mastery', 5, 'attack +2; damage +2', 'With your chosen improvised weapons'],
    ['Hidden Viking Beast-Wrestler', 'beast training', 3, n => `cmb +${beastBonus(n)}; cmd +${beastBonus(n)}`, 'Against your best-known beasts'], ['Hidden Viking Beast-Wrestler', 'beast defenses', 4, n => `ac +${beastBonus(n) / 2}`, 'Against your best-known beasts'],
  ],
  'Skald': [
    ['Augur', 'monster insight', 2, (n, M) => M.Cha > 0 ? `skill:Knowledge +${M.Cha} when identifying creatures` : ''], ['Hidden Orc Hold War Drummer', 'deadly rhythm', 3, n => `damage +${UP(3, 4, 5)(n)} when using a club or greatclub`],
    ['Bold Schemer', 'skald of twists and turns', 4, n => skillsTo('Bluff, Disable Device, Disguise, Sleight of Hand, Stealth', `insight +${2 * UP(4, 4, 5)(n)}`), 'In the place you studied'],
    ['Court Poet', 'raging song', 1, n => { const v = n >= 16 ? 6 : n >= 8 ? 4 : 2; return `Int morale +${v}; Cha morale +${v}; will morale +${1 + Math.floor(n / 4)}; ac contemplation -1`; }, 'Insightful contemplation'],
    ['Twilight Speaker', 'raging song', 1, n => (v => `attack competence +${v}; saves morale +${v}`)(1 + Math.floor(n / 6)), 'Inspired devotion'], ['Fated Champion', 'shield of foresight', 10, 'immune:fear =1', 'Rage'],
    ['Hunt Caller', 'raging song', 2, () => ['skill:Perception competence +2; skill:Survival competence +2', lowLight()].filter(Boolean).join('; '), 'Song of the senses'],
    ['Totem Channeler', "totem's guidance", 9, n => (v => `ac insight +${v}; saves insight +${v}`)(n >= 14 ? 2 : 1), 'Totem power in your song'], ['Urban Skald', 'back of the crowd', 3, n => `ac dodge +${UP(3, 6)(n)} when beside two or more allies`],
  ],
  'Slayer': [
    ['Avalancher', 'falling strike', 1, n => (v => `attack +${v}; damage +${v}; skill:Stealth +${v}`)(studied(n)), 'Falling strike'], ['Avalancher', 'cliff jumper', 1, skillWhen('Acrobatics', halfLevel, 'when jumping and softening a fall')],
    ['Cleaner', 'without a trace', 4, skillsTo('Disguise, Sleight of Hand, Stealth', 4, 'when hiding things and yourself in a place you studied')], ['Covenbane', 'hag sense', 1, skillWhen('Perception, Sense Motive, Survival', halfLevel, 'about hags, arcane casters and creatures with spell-like abilities')],
    ['Dune Rider', 'sand foot', 1, n => `skill:Ride +${halfLevel(n)}${n >= 11 ? '; speed enhancement +10' : ''}`, 'In warm desert, hills or mountains'], ['Guerrilla', 'strike first, strike last', 1, n => `skill:Stealth +${halfLevel(n)} when motionless or sniping; init +${halfLevel(n)} when surprising an enemy`],
    ['Spawn Slayer', 'gain leverage', 7, 'cmb +1 vs a Large studied target (Huge +2, Gargantuan +4, Colossal +8); cmd +1 vs a Large studied target (Huge +2, Gargantuan +4, Colossal +8)'], ['Spire Diver', 'swift swimmer', 11, swimsLikeWalks],
    ['Turncoat', 'dubious recognition', 1, skillWhen('Sense Motive', halfLevel, 'when spotting lies and swindles')], ['Woodland Sniper', 'tree climber', 1, skillWhen('Acrobatics, Climb', halfLevel, 'in trees')], ['Woodland Sniper', 'branchwalking', 11, climbsLikeWalks],
  ],
  'Swashbuckler': [
    ['Courser', 'nimble toes', 3, 'ac dodge +1', 'Moved 20 ft. this turn'], ['Hidden Name 153 Corsair', 'ki panache', 3, 'ac dodge +4', 'Ki: dodge'], ['Hidden Name 153 Corsair', 'ki panache', 3, 'speed +20', 'Ki: speed'],
    ['Hidden Name 153 Corsair', 'high jump', 11, skillWhen('Acrobatics', n => n, 'when jumping')], ['Veiled Blade', 'hidden blade', 3, 'skill:Sleight of Hand insight +4 when hiding a piercing weapon'],
  ],
  'Warpriest': [
    ['Forgepriest', 'heat of the forge', 6, n => `resist:fire =${n >= 13 ? 10 : 5}`], ['Cult Leader', 'sneak attack', 3, n => `sneak +${UP(3, 3)(n)}`], ['Disenchanter', 'mystic interference', 4, n => `saves sacred +${UP(4, 4, 5)(n)}`, 'Mystic interference (against spells)'],
    ['Fist of the Hidden Five-Claw Order', 'aspect of law', 20, `dr =20 vs chaotic; ${immunes('mind-affecting effects')}`, ASPECT_OF_LAW],
  ],
  'Kineticist': [
    ['Blightburner', 'radiation resistance', 6, saveVs(n => Math.floor(n / 3), 'radiation')], ['Hidden Ash Plains Adept', 'galloping siphon', 1, n => `concentration +${1 + Math.floor(n / 4)} when riding`],
    ['Hidden Ash Plains Adept', 'galloping siphon', 1, n => `resist:fire =${n >= 11 ? 10 : 5}`, 'Gathered power while mounted'], ['Psammokinetic', 'ki pool', 3, n => `damage +${1 + Math.floor(n / 3)} when using kinetic blasts with a ki point left`], ['Psammokinetic', 'ki pool', 3, 'ac dodge +2', 'Ki: dodge'],
    ...[['Dex', 'Con'], ['Con', 'Dex']].map(([a, b]) => ['Blighted Defiler', 'stolen strength', 6, n => { const [s, x, y] = stolen(n); return `Str size +${s}; ${a} size +${x}${y ? `; ${b} size +${y}` : ''}`; }, `Stolen strength: ${a}`]),
  ],
  'Medium': [
    ['Medium of the Master', 'shared prowess', 2, inPlace(n => spiritHeld() ? `ac dodge +${spiritBonus(n)}` : '')], ['Hidden Wizard Nation Channeler', 'impossible eye', 3, n => `${darkBy(60, 0)(n)}${n >= 9 ? '; sense:see invisibility =0' : ''}`, 'Third eye open'],
    ['Storm Dreamer', 'storm seer', 7, 'sense:blindsense =10', 'Storm trance'], ['Spirit Dancer', 'spirit dance', 1, 'attack -2; saves -2; skills -2', 'After a spirit dance (1 minute)'],
  ],
  'Occultist': [
    ['Geomancer', 'survivalist', 2, n => `skill:Survival +${n}`, 'Terrain focus as high as your level'], ['Geomancer', 'terrain stride', 5, 'speed +20', 'Terrain stride (2 focus)'], ['Occult Historian', 'trap sense', 3, trapSense],
    ['Psychodermist', 'monster hunting lore', 2, n => `skill:Knowledge +${halfLevel(n)} when identifying creatures; skill:Craft +${halfLevel(n)} when making trophies`],
    ['Psychodermist', 'residual hatred', 8, n => (v => `attack +${v}; damage +${v}; ${skillsTo(STUDY_SKILLS, v)}`)(2 * Math.floor(n / 5)), 'Residual hatred (most focus)'],
  ],
  'Shaman': [
    ['Crystal Tender', 'reciprocal resonance', 4, n => `dr =${Math.floor(n / 4)} vs adamantine`, 'Reciprocal resonance'], ['Spirit Warden', 'unnatural mien', 1, 'skill:Intimidate +2 when demoralizing'],
    ['True Silvered Throne', 'esoteric rites', 8, n => `skills insight +${UP(8, 4, 5)(n)} when performing an occult ritual`],
  ],
  'Spiritualist': [
    ['Onmyoji', 'spiritual resistance', 1, saveVs(n => 2 + Math.min(3, Math.floor(n / 6)), 'the magic of fey, outsiders and incorporeal undead'), 'Phantom in your mind'],
    ['Seeker of Enlightenment', 'echoes of expertise', 1, n => `saves +${n >= 12 ? 4 : 2} vs mind-affecting effects`, 'Phantom in your mind'],
  ],
  'Vigilante': [
    ['Faceless Enforcer', "enforcer's wrath", 6, 'skill:Intimidate +4 when no other foe is within 30 ft.'], ['Hangman', 'bound to truth', 3, skillWhen('Sense Motive', halfLevel, 'when a creature in your noose lies')],
    ['Hidden Current', 'stealthy swimmer', 2, 'skill:Stealth circumstance +5 when moving between land and water'], ['Imperial Agent', 'false flag', 5, 'skill:Disguise circumstance +20', 'False flag, among outsiders'],
    ['Masked Maiden', 'imperfect control', 1, `skill:Cha-based -2; skill:Intimidate +2`, inIdentity], ['Mounted Fury', 'furious charge', 6, 'attack:melee +4', 'Mounted charge'],
  ],
});

/* The forms of an adaptive shifter's reactive aspect and the mutations of a mutation mind, one row for each one picked.
   (class level, ability modifiers, times picked) => effects. Those not listed do nothing a number shows. */
const REACTIVE_FORMS = {
  'Adaptive Defense': (n, M) => M.Wis > 0 ? ['fort', 'ref', 'will'].map(s => [s, `${s} competence +${M.Wis}`]) : [],
  'Aquatic Form': swimsLikeWalks, 'Climbing Form': climbsLikeWalks, 'Durable Form': n => `dr =${5 + Math.max(0, Math.floor((n - 8) / 2))} vs adamantine`,
  'Evasive Form': (n, M) => `cmd dodge +4 vs grapple${M.Wis > 0 ? `; skill:Escape Artist competence +${M.Wis}` : ''}`, 'Giant Form': () => `Str size +2; Dex size -2; ${growFx(1)}`,
  'Resistant Form': (n, M, k) => `resist:one energy =${k > 1 ? 10 + n : 5 + halfLevel(n)}`, 'Scouting Form': (n, M) => M.Wis > 0 ? `skill:Stealth competence +${M.Wis}` : '',
  'Sensory Form': (n, M, k) => [lowLight(), 'sense:scent =0', k > 1 && !seesDark() && 'sense:darkvision =60', k > 1 && M.Wis > 0 && `skill:Perception competence +${M.Wis}`].filter(Boolean).join('; '),
  'Sky Hunter Form': (n, M, k) => `speed:fly =${ownLand() + (k > 1 ? 20 : 0)}`, 'Sprinting Form': () => 'speed +20',
};
const BODY_MUTATIONS = {
  'Adhesive': () => 'cmb +4 when disarming and grappling', 'Bulging Eyes': () => seesDark() ? '' : 'sense:darkvision =60', 'Elongated Legs': () => 'speed +10', 'Energy Resistance': (n, M, k) => `resist:one energy =${5 * k}`,
  'Enlarged Torso': () => 'ac natural +2', 'Rubbery': () => 'dr =2 vs —', 'Slimy': () => 'cmd +4', 'Aquatic Form': () => 'speed:swim =30; sense:tremorsense =30', 'Enlarged Body': () => `Str size +2; Dex size -2; ${growFx(1)}`,
  'Multiple Eyes': () => 'skill:Perception +4', 'Wings': () => 'speed:fly =60',
};
const countPicks = list => list.reduce((m, x) => m.set(x, (m.get(x) || 0) + 1), new Map());
STATE_ROWS.push(function bodyRows() {
  const out = [], shifter = levelsIn('Shifter'), psychic = levelsIn('Psychic');
  if (shifter && hasArch('Adaptive Shifter')) for (const [form, k] of countPicks(pickedFor('Shifter', 'form', shifter))) { const fx = REACTIVE_FORMS[form]; if (!fx) continue;
    if (form === 'Adaptive Defense') for (const [i, s] of ['fort', 'ref', 'will'].entries()) out.push(['Shifter', 'reactive aspect', (n, M) => (fx(n, M)[i] || [])[1] || '', `${form}: ${COND_NAMES[s]}`]);
    else out.push(['Shifter', 'reactive aspect', (n, M) => fx(n, M, k), form]); }
  if (psychic && hasArch('Mutation Mind')) for (const [name, k] of countPicks(pickedFor('Psychic', 'amp', psychic))) if (BODY_MUTATIONS[name]) out.push(['Psychic', 'bodily mutation', (n, M) => BODY_MUTATIONS[name](n, M, k), 'Physical mutation']);
  return out;
});

/* ----- a kineticist's defense talents (flesh of stone and shroud of water without burn: 32-class-bonuses.js) ----- */
/** By element: the effects without burn, what each point of burn accepted for it adds, and how many points it takes at that level. */
const KIN_DEFENSE = {
  earth: { n: 'flesh of stone', fx: n => `dr =${Math.floor(n / 2)} vs adamantine`, burn: k => `dr +${k} stacks`, max: n => n - Math.floor(n / 2) },
  water: { n: 'shroud of water', fx: n => `ac armor +${shroud(n)}`, burn: k => `ac armor +${k} stacks`, max: n => Math.floor(shroud(n) / 2) },
  wood: { n: 'flesh of wood', fx: () => 'ac natural +1 enhances', burn: k => `ac natural +${k + 1} enhances`, max: n => 1 + Math.floor((n - 2) / 3) },
  void: { n: 'emptiness', fx: () => 'resist:negative energy =2; will +1 vs emotion effects', burn: k => `resist:negative energy =${2 + 2 * k}; will +${1 + k} vs emotion effects`, max: () => 7 },
};
const shroud = n => 4 + Math.floor((n - 2) / 4);
const BURN_STEPS = [1, 2, 3, 5, 7];
/** The elements whose defense talent is held: the primary one, and one expanded element for each Expanded Defense. */
function kinDefenses(n) {
  if (n < 2 || replacedBy('elemental defense')) return [];
  const els = kinElements(n), first = (els[0] || {}).el, more = wildTalentsHeld('utility').filter(t => coptKey(t) === 'expanded defense').length;
  return [first, ...[...new Set(els.slice(1).map(e => e.el))].filter(e => e !== first).slice(0, more)].filter(Boolean);
}
/** Resistances of twice the burn held. */
const BURN_RESIST = { 'aerial adaptation': 'electricity', 'cold adaptation': 'cold', 'heat adaptation': 'fire' };
STATE_ROWS.push(function kineticistTalents() {
  const n = levelsIn('Kineticist'), out = []; if (!n) return out;
  kinDefenses(n).forEach((el, i) => { const d = KIN_DEFENSE[el]; if (!d) return;
    if (i || !/^(earth|water)$/.test(el)) out.push(['Kineticist', d.n, d.fx(n)]);
    for (const k of BURN_STEPS) if (k <= d.max(n)) out.push(['Kineticist', d.n, d.burn(k), `${cap(d.n)}: ${k} burn accepted for it`]); });
  const held = wildTalentsHeld('utility').map(coptKey);
  for (const [t, e] of Object.entries(BURN_RESIST)) if (held.includes(t)) for (const k of BURN_STEPS) out.push(['Kineticist', t, `resist:${e} =${2 * k}`, `${k} burn held`]);
  if (held.includes('kinetic form')) { out.push(['Kineticist', 'kinetic form', growFx(1), 'Kinetic form: Large']); if (n >= 16) out.push(['Kineticist', 'kinetic form', growFx(2), 'Kinetic form: Huge']); }
  return out;
});

/* ----- the shaman's Battle spirit, her own or the wandering one ----- */
STATE_ROWS.push(function battleSpirit() {
  const n = levelsIn('Shaman'), out = [], battle = v => coptKey(v || '') === 'battle spirit';
  const own = battle(pickedFor('Shaman', 'spirit', n)[0]), [k] = wanderingSpirits(n).find(x => battle(x[1])) || []; if (!own && !k) return out;
  const from = lvl => own ? lvl : spiritLevel(lvl, 'wspirit', k);
  const v = 1 + (n >= 8) + (n >= 16); out.push(['Shaman', 'battle spirit', `attack morale +${v}; damage morale +${v}`, 'Battle spirit']);
  if (n >= from(8)) out.push(['Shaman', "enemies' bane", 'attack +2; damage +2', "Enemies' bane"]);
  if (n >= from(16)) out.push(['Shaman', 'paragon of battle', () => `Str size +2; Dex size -2; ${growFx(1)}`, 'Paragon of battle (Large)']);
  if (own && n >= 20) out.push(['Shaman', 'manifestation', 'ac insight +4 vs rolls to confirm a critical hit']);
  return out;
});

/* ----- picks that count an ability modifier for a bonus against something or for a while ----- */
const ABILITY_PICKS = [
  ['Psychic', 'disc', 'haunted', 5, (n, M) => M.Cha > 0 ? `saves +${M.Cha} vs haunts, incorporeal undead and outsiders, and possession` : ''],
  ['Psychic', 'disc', 'sorrow', 1, (n, M) => M.Cha > 0 ? `saves morale +${Math.min(n, M.Cha)} vs mind-affecting effects` : ''],
  ['Arcanist', 'exploit', 'wooden flesh', 1, (n, M) => `ac natural +2; dr =${Math.max(1, M.Cha)} vs slashing`, 'Wooden flesh'],
];
STATE_ROWS.push(() => ABILITY_PICKS.filter(([cls, id, name, at]) => levelsIn(cls) >= at && pickedFor(cls, id, levelsIn(cls)).some(v => coptKey(v) === name)).map(([cls, , name, , fx, state]) => [cls, name, fx, state]));
