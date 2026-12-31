/* ---------- what features of hybrid, occult, unchained and prestige classes do to the numbers ----------
   More rows for CLASS_FX (38-class-fx.js, which explains the format): the switches on the Play screen for these classes
   (rage, studied target, animal focus, a defensive stance...) and bonuses that count against poison, in a forest and so on.
   The third-party and core classes' own rows stay in 38-class-fx.js. Bonuses that depend on nothing are in
   32-class-bonuses.js, 33-archetype-bonuses.js and 35-prestige.js; those of a talent or hex in 66-option-effects.js.
   ANIMAL_FOCI     what each animal focus gives (hunter), in the short form of scaled(): #2 stands for +2, +4 at 8th level, +6 at 15th.
   ASPECTS  the same for the minor forms of shifter aspects. Foci and aspects that change no number have no entry. */

/** "Con enhancement #2" at class level n: #1 is +1/+2/+3, #2 is +2/+4/+6 and #4 is +4/+6/+8 (from level 1, 8 and 15). */
const scaled = (fx, n) => fx.replace(/#(\d)/g, (_, v) => '+' + (+v + (v === '1' ? 1 : 2) * ((n >= 8) + (n >= 15))));
const onSkill = s => `skill:${s} competence #4`;
const GRAPPLE = 'cmb competence #2 when grappling';
const AOO = 'attack #2 when making attacks of opportunity; ac dodge #2 vs attacks of opportunity';
const DARK = n => `sense:darkvision =${n >= 8 ? 90 : 60}${n >= 15 ? '; sense:blindsense =10' : ''}`;
const HIDE = 'ac natural #2 enhances', KNOWS = 'skill:Knowledge competence #4 when identifying creatures', TRACKS = 'skill:Survival competence #4 when tracking a creature you wounded';
const ANIMAL_FOCI = {
  '': {
    'Bat': DARK, 'Bear': 'Con enhancement #2', 'Bull': 'Str enhancement #2', 'Falcon': onSkill('Perception'), 'Frog': `${onSkill('Swim')}; ${onSkill('Acrobatics')} when jumping`, 'Monkey': onSkill('Climb'),
    'Owl': onSkill('Stealth'), 'Snake': AOO, 'Stag': n => `speed enhancement +${n >= 15 ? 20 : n >= 8 ? 10 : 5}`, 'Tiger': 'Dex enhancement #2',
  },
  'Aquatic Beastmaster': {
    'Crab': `${onSkill('Swim')}; ${GRAPPLE}`, 'Dolphin': KNOWS, 'Eel': 'Dex enhancement #2', 'Manta Ray': `${onSkill('Stealth')}; saves #2 vs poison`, 'Octopus': `${onSkill('Swim')}; ${GRAPPLE}`,
    'Orca': 'Str enhancement #2', 'Shark': TRACKS, 'Snake': AOO, 'Turtle': HIDE,
  },
  'Courtly Hunter': {
    'Beaver': onSkill('Craft'), 'Chameleon': onSkill('Disguise'), 'Eagle': 'Cha enhancement #2', 'Fox': onSkill('Bluff'), 'Frilled Lizard': onSkill('Intimidate'), 'Octopus': onSkill('Escape Artist'),
    'Raccoon': onSkill('Sleight of Hand'), 'Songbird': onSkill('Perform'),
  },
  'Feykiller': { 'Crow': KNOWS, 'Goat': 'saves competence #2 vs enchantment', 'Mongoose': `${GRAPPLE}; saves competence #2 vs poison`, 'Shark': TRACKS, 'Turtle': HIDE },
  'Pelagic Hunter': { 'Aboleth': 'saves morale #1 vs divine spells and spell-like abilities', 'Hippocampus': onSkill('Swim'), 'Selkie': onSkill('Bluff'), 'Shoggoth': n => `skill:Perception competence +${n >= 15 ? 4 : n >= 8 ? 3 : 2}` },
  'Plant Master': {
    'Assassin Vine': n => `cmb +${n >= 15 ? 4 : n >= 8 ? 3 : 2} when grappling`, 'Creeping Vine': onSkill('Climb'), 'Giant Flytrap': onSkill('Stealth'), 'Mushroom': 'saves enhancement #4 vs poison', 'Oak': 'cmd enhancement #2',
    'Shrieker': DARK, 'Spore': onSkill('Fly'), 'Water Lily': onSkill('Swim'),
  },
  'Scarab Stalker': {
    'Bee': onSkill('Fly'), 'Cat': onSkill('Acrobatics'), 'Cow': 'fort resistance #1', 'Crocodile': onSkill('Swim'), 'Ibis': 'saves resistance #2 vs disease', 'Jackal': onSkill('Survival'), 'Leopard': onSkill('Escape Artist'),
    'Lion': onSkill('Intimidate'), 'Ram': 'damage #1 when charging', 'Scarab Beetle': 'ac natural #1 enhances', 'Scorpion': 'saves resistance #2 vs poison', 'Uraeus': 'saves resistance #2 vs breath weapons',
  },
  'Verminous Hunter': {
    'Ant': 'Str enhancement #2', 'Beetle': HIDE, 'Centipede': 'skill:Climb competence #2; cmd #2 vs pull, push, reposition and trip', 'Cockroach': 'saves #4 vs cold and heat dangers, disease, starvation and thirst',
    'Crab': `${onSkill('Swim')}; ${GRAPPLE}`, 'Flea': `saves competence #4 vs disease; ${onSkill('Acrobatics')} when jumping`, 'Fly': 'skill:Perception #2; skill:Acrobatics #2 when balancing or falling', 'Leech': GRAPPLE,
    'Mantis': `attack #2 when making attacks of opportunity; ${GRAPPLE}`, 'Moth': DARK, 'Phasmid': `${onSkill('Stealth')} when in forests or plains`,
    'Scorpion': n => `skill:Stealth competence +${n >= 15 ? 8 : n >= 8 ? 6 : 2}; ${scaled(GRAPPLE, n)}`, 'Spider': 'skill:Stealth competence #2; saves competence #2 vs webs', 'Wasp': onSkill('Perception'),
  },
};
/** Archetypes that emulate only their own animals. A feykiller's list stands in for some of the hunter's. */
const OWN_FOCI = ['Aquatic Beastmaster', 'Courtly Hunter', 'Pelagic Hunter', 'Plant Master', 'Scarab Stalker', 'Verminous Hunter'];
const FEYKILLER_LOSES = ['Bear', 'Frog', 'Monkey', 'Snake'];
const ASPECTS = {
  'Bat': DARK, 'Bear': ANIMAL_FOCI[''].Bear, 'Bull': ANIMAL_FOCI[''].Bull, 'Crocodile': `skill:Swim competence #2; ${GRAPPLE}`, 'Deinonychus': 'init #2', 'Dolphin': KNOWS, 'Dragonfly': n => `speed enhancement +${n >= 15 ? 30 : n >= 8 ? 20 : 10} when charging`,
  'Elephant': 'cmb enhancement #4 when bull rushing or overrunning', 'Falcon': ANIMAL_FOCI[''].Falcon, 'Frog': ANIMAL_FOCI[''].Frog, 'Giant Wasp': 'will #4 vs mind-affecting effects', 'Horse': n => `speed enhancement +${n >= 15 ? 15 : 5}`,
  'Lion': onSkill('Intimidate'), 'Lizard': onSkill('Acrobatics'), 'Monkey': onSkill('Climb'), 'Octopus': onSkill('Escape Artist'), 'Owl': onSkill('Stealth'), 'Peafowl': 'Cha enhancement #2',
  'Scorpion': `skill:Stealth competence #2; ${GRAPPLE}`, 'Snake': AOO, 'Snapping Turtle': 'Wis enhancement #2', 'Spider': 'skill:Climb competence #2; skill:Stealth competence #2; saves competence #2 vs webs', 'Stag': ANIMAL_FOCI[''].Stag,
  'Tiger': ANIMAL_FOCI[''].Tiger, 'Wolverine': () => `hp +${C.level}`,
  'Air': 'Dex enhancement #2', 'Earth': 'Con enhancement #2', 'Fire': 'Dex enhancement #2', 'Water': 'Str enhancement #2', // elementalist shifter
};
const focusFx = (fx, n) => typeof fx === 'function' ? fx(n) : scaled(fx, n);

/** Archetypes of other classes with the hunter's animal focus: class, archetype, from level. second: two at once from there;
    companion: from this level the animal companion has one too (shares: the same one, not its own). */
const FOCUS_BY = [{ cls: 'Inquisitor', arch: 'Sacred Huntsmaster', at: 4, second: 17, companion: 4 }, { cls: 'Druid', arch: 'Feral Shifter', at: 1, second: 9 },
  { cls: 'Ranger', arch: 'Jungle Lord', at: 1 }, { cls: 'Ranger', arch: 'Wild Hunter', at: 1, companion: 7, shares: true }];
/** Who has an animal focus now: [{ cls, n (the hunter level it counts as), foci: { animal: effects }, second, companion, shares }]. */
function focusSources() {
  const out = [], add = (r, n, list) => out.push({ ...r, n, foci: Object.fromEntries(Object.entries(list).map(([k, fx]) => [k, focusFx(fx, n)])) });
  const h = levelsIn('Hunter'), own = OWN_FOCI.find(a => hasArch(a));
  if (h && (own || !replacedBy('animal focus'))) add({ cls: 'Hunter', second: replacedBy('second animal focus') ? 99 : 8, companion: 1 }, h, own ? ANIMAL_FOCI[own] : hasArch('Feykiller') ? { ...Object.fromEntries(Object.entries(ANIMAL_FOCI['']).filter(([k]) => !FEYKILLER_LOSES.includes(k))), ...ANIMAL_FOCI.Feykiller } : ANIMAL_FOCI['']);
  for (const r of FOCUS_BY) { const n = levelsIn(r.cls); if (n >= r.at && hasArch(r.arch)) add(r, n, ANIMAL_FOCI['']); }
  return out;
}

/* ----- the rows ----- */
const PHYSICAL = ['Str', 'Dex', 'Con'], MENTAL = ['Int', 'Wis', 'Cha'];
/** Rows for a state that comes in one version per ability score: "Rage: Dex". */
const perAbility = (abils, arch, name, at, fx, state, replace) => abils.map(a => [arch, name, at, (n, M, R) => fx(a, n, M, R), `${state}: ${a}`, replace]);
const againstPoison = (n, vs = 'poison') => `saves +${n >= 8 ? 6 : n >= 5 ? 4 : 2} vs ${vs}`;
const dangerSense = cls => n => { const v = stepHeld(cls, 'danger sense')(n); return v ? `${trapBonus(v)}; skill:Perception +${v} when about to be surprised` : ''; };
const trackFx = n => `skill:Survival +${halfLevel(n)} when following tracks`;
const lightArmor = R => !R.armor || R.armor === 'light';
const wildDefense = R => !metalArmor().length && R.armor !== 'heavy'; // a shifter's armor: none, or light or medium without metal
/* Growing by a class ability: your own size changes on the numbers (gear keeps its size unless the ability says otherwise). */
const DEVASTATING = [{ at: 1, up: 1, state: 'Devastating form' }, { at: 10, up: 2, state: 'Devastating form, two sizes larger' }, { at: 20, up: 3, state: 'Devastating form, three sizes larger' }];
const FIENDS = ['daemon', 'demon', 'devil'], SWARM_FLOWS = ['crawling', 'flying', 'undulating'];
const sizeUp = k => SIZE_ORDER[Math.max(0, Math.min(SIZE_ORDER.length - 1, SIZE_ORDER.indexOf(sizeNameNow() || 'Medium') + k))];
const GEAR_GROWS = ['Demonic bulk (one size larger)', 'Titanic rage'], gearGrows = () => GEAR_GROWS.some(s => tableState(s)); // as enlarge person: what you hold grows with you
/** The size of the weapons in hand. */
const weaponSize = () => sizeUp((gearGrows() ? 1 : Math.max(0, buffGrow())) + Math.min(0, buffGrow())); // buffs: 38-buffs.js
const grownSize = () => sizeUp(Math.min(0, buffGrow()) + Math.max(0, buffGrow(), gearGrows() || tableState('Vermin form') || (tableState(inIdentity) && hasArch('Brute')) || tableState('Unbound rage') ? 1 : 0, ...DEVASTATING.filter(d => tableState(d.state)).map(d => d.up)));
function growFx(k) {
  const was = sizeNameNow() || 'Medium', now = sizeUp(k), [hit, man] = SIZES[now].map((v, i) => v - SIZES[was][i]), fly = (FLY_SIZE[now] || 0) - (FLY_SIZE[was] || 0);
  return `attack size ${sgn(hit)}; ac size ${sgn(hit)}; cmb ${sgn(man - hit)}; cmd ${sgn(man)}; skill:Stealth ${sgn(2 * fly)}; skill:Fly ${sgn(fly)}`; // what changes attack rolls counts for CMB too, so CMB gets that back
}
/** States in which a class level counts in full as base attack bonus: [class, state (class level => its name), when else]. */
const fullBab = n => n - Math.floor(3 * n / 4), TRAPPINGS = n => `Trappings of the Warrior (${4 * fullBab(n)}+ focus)`; // martial skill: 1 for every 4 points of focus, at most the class level
const BAB_STATES = [['Vigilante', () => inIdentity, () => hasArch('Brute')], ['Occultist', TRAPPINGS], ['Warpriest', () => ASPECT_OF_LAW, n => n >= 20 && hasArch('Fist of the Hidden Five-Claw Order')]];
const stateBab = () => buffFlag('fullBab') ? C.level - baseAt(C.level).bab : BAB_STATES.reduce((s, [cls, state, ok]) => { const n = levelsIn(cls); return s + (n && tableState(state(n)) && (!ok || ok(n)) ? fullBab(n) : 0); }, 0);
/* A fiend keeper's dark communion. */
const COMMUNION = k => `Dark communion: ${k}`, spiritHeld = () => pickedFor('Medium', 'spirit')[0] || Object.keys(OPTION_RULES['medium-spirits']).find(k => tableState(`Channeling: ${k}`));
const fiendResist = (kind, n) => n < 20 ? `resist:${kind} =${(n >= 16 ? 15 : 10) * (n >= 10 ? 3 : 2)}` : ''; // fiendish resilience doubled, from 10th level twice (two doublings are a tripling)
const studied = n => 1 + Math.floor(n / 5);
const STUDY_SKILLS = 'Bluff, Knowledge, Perception, Sense Motive, Survival', STALKER_SKILLS = 'Disguise, Intimidate, Stealth';
const studiedCombat = (n, more = 0) => { const v = halfLevel(n), far = hasOption('Investigator', 'Ranged Study'); return `attack:melee +${v}; damage:melee +${v + more}${far ? `; attack:ranged +${v}; damage:ranged +${v + more}` : ''}`; };
const unchainedRage = n => { const v = n >= 20 ? 4 : n >= 11 ? 3 : 2; return `attack:melee +${v}; damage:melee +${v}; will +${v}; ac rage -2; hp +${v * C.level}`; };
const inspiredRage = n => { const v = n >= 16 ? 6 : n >= 8 ? 4 : 2; return `Str morale +${v}; Con morale +${v}; will morale +${1 + Math.floor(n / 4)}; ac rage -1`; };
const shieldAlly = n => { const v = n >= 12 && !replacedBy('greater shield ally') ? 4 : 2; return `ac shield +${v}; saves circumstance +${v}`; };
/** The enhancement bonus of the armor or shield worn. */
const ownEnhancement = kind => Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp && gearKind(g) === kind).map(g => +g.enh || +(/\+(\d)/.exec(g.item || '') || [])[1] || 0));
/** Enhancement a class adds to worn armor or a shield: with its own, at most +5. */
const upToFive = (v, kind) => Math.max(0, Math.min(v, 5 - ownEnhancement(kind)));
/** Eldritch armor: an enhancement bonus on the armor or the shield, whichever gains more. It doesn't add to their own. */
function eldritchArmor(n, M, R) {
  if (!hasOption('Esoteric Knight', 'Eldritch Armor')) return '';
  const v = Math.min(5, n, Math.max(M.Int, M.Cha)), armor = R.armor ? v - ownEnhancement('armor') : 0, shield = shieldInUse(R.E) ? v - ownEnhancement('shield') : 0;
  return armor > 0 && armor >= shield ? `ac armor +${armor} stacks` : shield > 0 ? `ac shield +${shield} stacks` : '';
}
const elementalOverflow = (n, abils, type) => { // the size bonuses a kineticist has while at 3, 5 and 7 points of burn: [[effects, state]]
  if (n < 6) return [];
  const out = [], burn = n >= 16 ? 7 : n >= 11 ? 5 : 3, add = (...l) => out.push([l.map(([a, v]) => `${a} ${type} +${v}`).join('; '), `Overflow (${burn}+ burn): ${l.map(x => x[0]).join(', ')}`]);
  for (const a of abils) { const [b, c] = abils.filter(x => x !== a);
    if (n >= 16) { add([a, 6], [b, 4], [c, 2]); add([a, 6], [c, 4], [b, 2]); } else if (n >= 11) add([a, 4], [b, 2], [c, 2]); }
  if (n < 11) for (const [a, b] of [[0, 1], [0, 2], [1, 2]]) add([abils[a], 2], [abils[b], 2]);
  return out;
};
/** An occultist's implements at the most their resonant power can give: school => class level => [[mental focus it takes, effects, ability]]. */
const quarterUp = n => 1 + Math.floor(n / 4);
const RESONANT = {
  'Abjuration Implements': n => [[2 * quarterUp(n), `saves resistance +${quarterUp(n)}`]],
  'Divination Implements': n => [[2 * n, `skill:Perception insight +${n}${n >= 5 ? '; sense:darkvision =60' : ''}`]],
  'Enchantment Implements': n => [[2 * quarterUp(n), skillFx(skillsBy('Cha'), `competence +${quarterUp(n)}`)]],
  "Mage's Paraphernalia": n => [[4 * halfLevel(n), `skill:Knowledge +${halfLevel(n)}`]],
  "Performer's Accoutrements": n => [[3 * halfLevel(n), `${skillsTo('Bluff, Disguise, Perform', halfLevel(n))}; saves +${halfLevel(n)} vs divination`]],
  'Transmutation Implements': n => { const v = 2 + 2 * Math.floor(n / 6); return PHYSICAL.map(a => [1.5 * v, `${a} enhancement +${v}`, a]); },
};
const inIdentity = 'Vigilante identity';
/** Whether the Attacks table has an attack that takes the off hand. */
const offHandAttacking = () => C.attacks.some(a => a.hand === 'off' || a.hand === 'two');

const OTHER_CLASS_FX = {
  'Barbarian (Unchained)': [
    ['', 'danger sense', 3, dangerSense('Barbarian (Unchained)')], ['', 'rage', 1, unchainedRage, 'Rage'], ['', 'indomitable will', 14, 'will +4 vs enchantment', 'Rage'],
  ],
  'Monk (Unchained)': [['', 'still mind', 4, 'saves +2 vs enchantment'], ['', 'purity of body', 5, 'immune:disease =1']],
  'Rogue (Unchained)': [['', 'danger sense', 3, dangerSense('Rogue (Unchained)')]],
  'Summoner (Unchained)': [['', 'shield ally', 4, shieldAlly, 'Beside your eidolon']],

  'Bloodrager': [
    ['', 'bloodrage', 1, n => `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}; ac rage -2`, 'Rage'],
    ['', 'indomitable will', 14, 'will +4 vs enchantment', 'Rage'], ['', 'blood sanctuary', 3, 'saves +2 vs spells cast by you or an ally'],
    ['Crossblooded Rager', 'drawbacks', 1, 'will -2'],
    ['Crossblooded Rager', 'bloodrage', 1, n => `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; ac rage -2${n >= 11 ? `; will morale +${n >= 20 ? 2 : 1}` : ''}`, 'Rage'],
    ...perAbility(PHYSICAL, 'Urban Bloodrager', 'bloodrage', 1, (a, n) => `${a} morale +${RAGE_UP(n)}${n >= 14 ? '; will +4 vs enchantment' : ''}`, 'Rage'),
    ['Urban Bloodrager', 'indomitable will', 21, '', 'Rage'], // counted with its own rage
    ['Untouchable Rager', 'raging resistance', 4, n => `sr =${8 + n + Math.min(4, Math.floor((n - 4) / 3))}`, 'Rage'],
    ['Steelblood', 'indomitable stance', 1, 'cmb +1; cmd +1 vs overrun; ref +1 vs trample; ac +1 vs charge attacks; attack +1 vs charging creatures; damage +1 vs charging creatures'],
  ],
  'Brawler': [
    ['Bouncer', 'drunk handler', 2, skillsTo('Intimidate, Sense Motive', 2, 'vs drunk foes')],
    ['Living Avalanche', 'unyielding', 4, (n, M, R) => lightArmor(R) ? `dr =${1 + (n >= 9) + (n >= 13) + (n >= 18)} vs adamantine` : ''],
    ['Mutagenic Mauler', 'mutagen', 6, n => `damage:melee +${n >= 16 ? 4 : n >= 11 ? 3 : 2}`, 'In mutagenic form'],
    ['Mutagenic Mauler', 'beastmorph', 4, n => `speed enhancement +${n >= 18 ? 20 : n >= 13 ? 15 : 10}${n >= 9 ? `; sense:darkvision =30; speed:climb =${n >= 18 ? 30 : 15}` : ''}`, 'In mutagenic form'],
    ['Steel-Breaker', 'exploit weakness', 5, 'attack +2', 'Exploit weakness'],
    ['Steel-Breaker', 'sunder training', 3, n => { const v = n >= 7 ? 2 + Math.floor((n - 3) / 4) : 0; return `cmb +${v ? v : 2} when sundering; cmd +${v ? v : 2} vs sunder${v ? `; cmb +${v - 1} when disarming; cmd +${v - 1} vs disarm` : ''}`; }],
    ['Strong-Side Boxer', 'shield-hand', 1, n => `ac natural +${Math.min(5, 1 + Math.floor(n / 5))}${offHandAttacking() ? ' when your off hand makes no attacks' : ''}`],
    ['Turfer', 'favored turf', 3, 'init +2; cmb +1; cmd +1', 'On your turf'],
    ['Verdant Grappler', 'phytological anatomy', 11, 'saves +2 vs mind-affecting, paralysis, poison, polymorph, sleep and stunning effects'],
  ],
  'Hunter': [
    ['', 'track', 2, trackFx],
    ['Chameleon Adept', 'terrain chameleon', 1, n => `skill:Stealth +${halfLevel(n)} when in your chosen terrain`],
    ['Urban Hunter', 'animal insight', 5, n => `skill:Sense Motive insight +${halfLevel(n)}; will insight +2 vs illusions and mind-affecting effects`, 'Near your companion'],
    ['Feykiller', 'grounded', 17, 'saves insight +4 vs illusion and enchantment'],
  ],
  'Investigator': [
    ['', 'trapfinding', 1, trapFinding], ['', 'trap sense', 3, trapSteps('Investigator')], ['', 'poison resistance', 2, poisonSteps('Investigator', 11)],
    ['', 'studied combat', 4, n => studiedCombat(n), 'Studied combat'],
    ['Dread Investigator', 'studied combat', 7, n => studiedCombat(n), 'Studied combat'],
    ['Cult Hunter', 'studied combat', 4, n => studiedCombat(n, -1), 'Studied combat'], ['Cult Hunter', 'studied combat', 4, n => studiedCombat(n, 1), 'Studied combat: your cult'],
    ['Gravedigger', 'studied combat', 6, n => studiedCombat(n - 2), 'Studied combat'], ['Gravedigger', 'studied combat', 4, n => studiedCombat(n), 'Studied combat: undead'],
    ['Antiquarian', 'curse resistance', 2, n => n >= 11 ? 'immune:curses =1' : againstPoison(n, 'curses')], ['Cipher', 'null aura', 4, 'saves +4 vs divination'],
    ['Conspirator', 'watcher sense', 3, n => `skill:Perception +${everyFrom(3, 3, 6)(n)} when being watched or to act in a surprise round`],
    ['Cult Hunter', 'purify mind and body', 2, n => `saves +${n >= 8 ? 3 : n >= 5 ? 2 : 1} vs compulsion and poison`], ['Cult Hunter', 'ambush defense', 3, n => { const v = everyFrom(3, 3)(n); return `ref insight +${v} when ambushed; ac insight +${v} when ambushed`; }],
    ['Cult Hunter', 'cultic study', 4, n => skillsTo('Bluff, Intimidate, Knowledge, Perception, Sense Motive', everyFrom(4, 4)(n), 'vs the cult you studied and extraplanar creatures')],
    ['Dread Investigator', 'negative energy resistance', 2, n => againstPoison(n, 'death effects, energy drain and negative energy')], ['Empiricist', 'unfailing logic', 4, n => n >= 16 ? 'immune:illusions you can disbelieve =1' : `will insight +${n >= 8 ? 4 : 2} vs illusions you can disbelieve`],
    ['Forensic Physician', 'disease lore', 3, n => `saves +${2 * everyFrom(3, 3)(n)} vs disease`], ['Gravedigger', 'deny death', 2, n => `saves +${n >= 11 ? 8 : n >= 8 ? 6 : n >= 5 ? 4 : 2} vs death effects and energy drain`],
    ['Guardian of Immortality', "orchid's drop", 11, 'saves alchemical +1'], ['Hidden Name 160 Demolitionist', 'structural insight', 2, n => `skill:Acrobatics insight +${n} when crossing difficult terrain${n >= 8 ? '; cmb insight +2 when sundering' : ''}`],
    ['Psychic Detective', 'psychic meddler', 2, n => `saves +${everyFrom(2, 3, 6)(n)} vs psychic spells`], ['Scavenger', 'construct mastery', 2, n => { const v = n >= 8 ? 6 : n >= 5 ? 4 : 2; return `damage +${v} vs constructs; skill:Craft +${v} when working on constructs`; }],
    ['Skeptic', 'suspect hoax', 2, n => `saves insight +${n >= 8 ? 3 : n >= 5 ? 2 : 1} vs haunts, incorporeal undead and faked hauntings${n >= 11 ? '; immune:fear =1' : ''}`],
    ['Sleuth', "sleuth's initiative", 1, 'init +2'], ['Sleuth', 'run like hell', 4, 'speed +20', 'Run like hell'], ['Spiritualist', 'strong life', 2, n => againstPoison(n, 'death effects and negative energy')],
    ['Hidden Law Monitor Arbiter', 'hidden meaning', 2, n => n >= 11 ? 'immune:language-dependent effects =1' : againstPoison(n, 'language-dependent effects')],
  ],
  'Skald': [
    ['', 'well-versed', 2, 'saves +4 vs bardic performance, sonic and language-dependent effects'], ['', 'raging song', 1, inspiredRage, 'Rage', 'inspired rage'],
    ...perAbility(PHYSICAL, 'Urban Skald', 'raging song', 1, (a, n) => `${a} morale +${n >= 16 ? 6 : n >= 8 ? 4 : 2}`, 'Rage'),
    ['Wyrm Singer', 'raging song', 1, n => { const v = 2 + (n >= 8) + (n >= 16); return `attack:melee morale +${v}; damage:melee morale +${v}; saves morale +${2 + Math.floor(n / 4)} vs paralysis and sleep; ac rage -1`; }, 'Rage'],
    ['Undying Word', 'raging song', 1, n => `Con morale +${n >= 16 ? 6 : n >= 8 ? 4 : 2}; will morale +${1 + Math.floor(n / 4)}`, 'Rage'],
    ['Court Poet', 'handling the crowd', 2, n => `ac +1 when beside two or more creatures; skill:Perform +1 when beside two or more creatures; skill:Diplomacy +${halfLevel(n)} when influencing crowds`],
    ['Dragon Skald', 'fearless raider', 2, 'saves +4 vs fear'], ['Elegist', 'steady hearted', 2, 'saves +4 vs emotion effects'], ['Warlord', 'unshakable', 2, 'saves +2 vs fear'],
    ['Serpent Herald', 'serpentine rage', 3, skillsTo('Climb, Swim', 'competence +8'), 'Serpent aspect: movement'], ['Serpent Herald', 'serpentine rage', 3, 'ac natural +2', 'Serpent aspect: scales'],
  ],
  'Slayer': [
    ['', 'track', 1, trackFx], ['', 'studied target', 1, n => `attack +${studied(n)}; damage +${studied(n)}; ${skillsTo(STUDY_SKILLS, studied(n))}`, 'Studied target'],
    ['', 'stalker', 7, n => skillsTo(STALKER_SKILLS, studied(n)), 'Studied target'], ['', 'quarry', 14, n => `attack insight +${n >= 19 && !replacedBy('improved quarry') ? 4 : 2}`, 'Quarry'],
    ['Butterfly Blade', 'studied target', 1, n => `attack +${studied(n)}; damage +${studied(n)}; ${skillsTo('Bluff, Perception, Sense Motive', studied(n))}`, 'Studied target'], ['Butterfly Blade', 'stalker', 1, n => skillsTo(STALKER_SKILLS, studied(n)), 'Studied target'],
    ['Spire Diver', 'studied target', 1, n => `attack +${studied(n)}; damage +${studied(n)}; ${skillsTo('Knowledge, Perception, Sense Motive', studied(n))}`, 'Studied target'], ['Spire Diver', 'stalker', 7, n => skillsTo('Intimidate, Stealth', studied(n)), 'Studied target'],
    ['Toxic Sniper', 'studied target', 1, n => `attack:ranged +${studied(n)}; damage:ranged +${studied(n)}; ${skillsTo(STUDY_SKILLS, studied(n))}`, 'Studied target'],
    ['Velvet Blade', 'studied target', 1, n => skillsTo(`${STUDY_SKILLS}, Diplomacy, ${STALKER_SKILLS}`, studied(n)), 'Studied target'], ['Velvet Blade', 'stalker', 21, '', 'Studied target'],
    ['Hidden Wanderer Gangs Executioner', 'studied target', 1, n => `attack +${studied(n) + 1}; damage +${studied(n) + 1}; ${skillsTo(STUDY_SKILLS, studied(n) + 1)}`, 'Studied target: humanoid'],
    ['Hidden Wanderer Gangs Executioner', 'studied target', 1, n => studied(n) < 2 ? '' : `attack +${studied(n) - 1}; damage +${studied(n) - 1}; ${skillsTo(STUDY_SKILLS, studied(n) - 1)}`, 'Studied target: not a humanoid'],
    ['Hidden Wanderer Gangs Executioner', 'stalker', 7, n => skillsTo(STALKER_SKILLS, studied(n) + 1), 'Studied target: humanoid'], ['Hidden Wanderer Gangs Executioner', 'stalker', 7, n => skillsTo(STALKER_SKILLS, studied(n) - 1), 'Studied target: not a humanoid'],
    ['Deliverer', 'determined zeal', 2, 'will +2 vs a foe of opposed alignment you attacked'], ['Dune Rider', 'desert skirmisher', 1, n => { const v = studied(n); return `init +${2 * v}; ${skillsTo('Perception, Stealth', 2 * v)}; attack +${v}; damage +${v}`; }, 'In warm desert, hills or mountains'],
    ['Pureblade', 'steely mind', 8, n => `saves resistance +${n >= 16 ? 6 : n >= 12 ? 4 : 2} vs mind-affecting effects`],
  ],
  'Swashbuckler': [
    ['', 'swashbuckler initiative', 3, 'init +2'], ['', 'precise strike', 3, n => `damage:melee +${n}`, 'Precise strike'], ['', 'charmed life', 2, (n, M) => M.Cha > 0 ? `saves +${M.Cha}` : '', 'Charmed life'],
    ['', 'dodging panache', 1, (n, M) => M.Cha > 0 ? `ac dodge +${M.Cha}` : '', 'Dodging panache'],
    ['Daring Infiltrator', 'clandestine expertise', 3, skillsTo('Disguise, Stealth', 2)], ['Mysterious Avenger', 'secret identity', 3, 'skill:Disguise +4 when in your secret identity; saves +4 vs divination'],
    ['Mysterious Avenger', "avenger's target", 5, n => { const v = everyFrom(5, 4)(n); return `attack +${v}; damage +${v}; ${skillsTo(STUDY_SKILLS, v)}`; }, "Avenger's target"],
    ['Noble Fencer', 'aristocratic discipline', 2, n => `will +${everyFrom(2, 4)(n)} vs mind-affecting effects`],
    ['Hidden Name 94 Swashbuckler', 'shield catch', 3, 'cmb +4 when disarming with your buckler'],
  ],
  'Warpriest': [
    ['', 'sacred weapon', 4, n => { const v = Math.min(5, Math.floor(n / 4)); return `attack +${v}; damage +${v}`; }, 'Sacred weapon'],
    ['', 'sacred armor', 7, (n, M, R) => { const v = R.armor ? upToFive(Math.min(5, 1 + Math.floor((n - 7) / 3)), 'armor') : 0; return v ? `ac armor +${v} stacks` : ''; }, 'Sacred armor'],
    ['Champion of the Faith', 'sacred weapon', 21, '', 'Sacred weapon'], // aligned instead of enhanced
    ['Champion of the Faith', 'smite', 4, smiteFx, 'Smite'], ['Divine Champion', 'know the infidel', 6, `attack +2; damage +2; ${skillsTo('Bluff, Intimidate, Knowledge, Perception, Sense Motive', 2)}`, 'Against the enemy faith'],
    ['Sacred Fist', 'ki pool', 7, 'ac dodge +4', 'Ki: dodge'], ['Sacred Fist', 'ki pool', 7, n => `ac insight +${Math.min(5, 1 + Math.floor((n - 7) / 3))}`, 'Ki: insight'], ['Sacred Fist', 'ki pool', 7, 'speed +20', 'Ki: speed'],
    ['Shieldbearer', 'sacred shield', 4, (n, M, R) => { const v = shieldInUse(R.E) ? upToFive(Math.min(5, Math.floor(n / 4)), 'shield') : 0; return v ? `ac shield +${v} stacks` : ''; }, 'Sacred shield'],
    ['Sixth Wing Bulwark', 'sacred shield', 4, (n, M, R) => shieldInUse(R.E) ? `dr =${Math.floor(n / 4)} vs —; ${n >= 20 ? 'immune:fire =1' : `resist:fire =${5 * Math.floor(n / 4)}`}` : '', "Hidden Vengeance Angel's might"],
    ['Forgepriest', 'forge mastery', 2, n => `skill:Craft +${halfLevel(n)} when working metal`],
  ],

  'Kineticist': [
    ['', 'elemental overflow', 3, n => `attack +${Math.floor(n / 3)} when using kinetic blasts with that much burn; damage +${2 * Math.floor(n / 3)} when using kinetic blasts with that much burn`],
    ['Overwhelming Soul', 'overwhelming power', 3, n => `attack +${everyFrom(3, 3)(n)} when using kinetic blasts; damage +${everyFrom(3, 3)(n)} when using kinetic blasts`],
    ['Elemental Annihilator', 'blast training', 5, n => `attack +${everyFrom(5, 4)(n)} when using devastating infusion; damage +${everyFrom(5, 4)(n)} when using devastating infusion`],
    ['Arakineticist', 'accursed shadow', 4, n => `saves +${Math.min(6, 1 + Math.floor(n / 4))} vs necromancy and death effects`], ['Elysiokineticist', 'elysian aura', 2, 'ac deflection +1 vs evil creatures; saves resistance +1 vs evil creatures'],
  ],
  'Medium': [
    ['Storyteller', "storyteller's performance", 2, n => (v => `attack competence +${v}; damage competence +${v}; saves morale +${v} vs charm and fear`)(n >= 17 ? 4 : n >= 11 ? 3 : n >= 5 ? 2 : 1), 'Inspire courage'],
    ['Fiend Keeper', 'dark communion', 3, n => (v => `attack profane +${v}; damage profane +${v}; ac profane +${v}`)(n >= 13 ? 2 : 1), COMMUNION('dark power')],
    ['Fiend Keeper', 'dark communion', 3, n => ['sense:darkvision =60', n >= 7 && `speed:fly =${ownLand() * (n >= 13 ? 2 : 1)}`].filter(Boolean).join('; '), COMMUNION('fiendish form')],
    ['Fiend Keeper', 'dark communion', 3, n => `resist:two energy types you choose =${n >= 13 ? 20 : n >= 7 ? 10 : 5}`, COMMUNION('unholy resilience')],
    ['Reanimated Medium', 'spirit warding', 7, n => n >= 18 ? 'immune:possession, death effects and negative energy =1' : 'saves +4 vs possession, death effects and negative energy'],
    ['Storm Dreamer', 'storm trance', 3, (n, M) => `resist:cold =5; resist:electricity =5${M.Cha > 0 ? `; saves +${M.Cha} vs wind effects` : ''}`, 'Storm trance'],
  ],
  'Mesmerist': [
    ['', 'painful stare', 1, n => `damage +${halfLevel(n)}`, 'Painful stare (once a round)'],
    ['Dreamstalker', 'sleepless', 2, (n, M) => `immune:sleep =1${M.Cha > 0 ? `; saves +${M.Cha} vs fatigue and exhaustion` : ''}`],
    ['Dreamstalker', 'dreamwalker', 5, n => { const v = 2 * everyFrom(5, 4)(n); return `init +${v}; ${skillsTo('Knowledge (geography), Perception, Stealth, Survival', v)}`; }, 'In a dreamscape'],
  ],
  'Occultist': [...perAbility(PHYSICAL, 'Battle Host', 'heroic splendor', 6, a => `${a} insight +4`, 'Heroic splendor'), ['Extemporaneous Channeler', 'transformative resonance', 1, n => (v => `attack enhancement +${v}; damage enhancement +${v}`)(Math.min(5, 1 + Math.floor((n - 1) / 4))), 'Transformative resonance'], ['Curator', 'relic resistance', 4, 'will +4 vs intelligent items']],
  'Psychic': [['', 'phrenic amplification', 1, (n, M) => hasOption('Psychic', 'Radiation Resistance') && M.Int > 0 ? `fort +${M.Int} vs radiation` : ''], ['Mutation Mind', 'physical mutation', 1, n => `Str enhancement +${n >= 12 ? 6 : 4}; Int -2`, 'Physical mutation'], ['Psychic Marauder', 'unreal understanding', 20, 'immune:mind-affecting effects =1']],
  'Shaman': [['Spirit Warden', 'laugh at death', 10, 'saves insight +4 vs death effects and negative levels']],
  'Spiritualist': [ // what the phantom gives: 75-phantom.js
    ['Ectoplasmatist', 'ectoplasmic armor', 4, 'ac armor +4', 'Spiritual lash'],
    ['Usher of Lost Souls', 'spirit senses', 2, n => `skill:Perception +${halfLevel(n)} when detecting haunts and incorporeal creatures; skill:Sense Motive +${halfLevel(n)} when judging possession or enchantment`],
  ],

  'Shifter': [
    ['Oozemorph', 'damage reduction', 2, (n, M, R) => wildDefense(R) && lightArmor(R) ? `dr =${4 + 2 * Math.floor(n / 4)} vs slashing` : ''],
    ['Wild Effigy', 'armor plating', 1, n => `ac natural +${1 + Math.floor(n / 4)} enhances; dr =${halfLevel(n)} vs adamantine`, 'Armor plating'],
    ...DEVASTATING.map(d => ['Rageshaper', 'devastating form', d.at, (n, M, R) => `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}; ac rage -2; ${growFx(d.up)}${n >= 2 && wildDefense(R) ? '; ac natural +2; dr =2 vs —' : ''}`, d.state]),
    ['Swarm Shifter', 'vermin aspect', 1, () => `Str size +2; Dex size -2; ${growFx(1)}`, 'Vermin form'],
    ['Swarm Shifter', 'swarm flow', 9, () => `speed:climb =${ownLand()}`, 'Swarm flow: crawling'], ['Swarm Shifter', 'greater swarm flow', 14, 'sense:tremorsense =60; skill:Perception +4', 'Swarm flow: crawling'],
    ['Swarm Shifter', 'swarm flow', 9, () => `speed:fly =${ownLand()}`, 'Swarm flow: flying'], ['Swarm Shifter', 'swarm flow', 9, () => `speed:burrow =${ownLand()}`, 'Swarm flow: undulating'],
    ['Fiendflesh Shifter', 'chimeric fiend', 9, n => `resist:acid =10; saves profane +4 vs disease${n >= 14 ? `; Con enhancement +4; ${immunes('disease')}` : ''}`, 'Chimeric fiend: daemon'],
    ['Fiendflesh Shifter', 'chimeric fiend', 9, n => `${fiendResist('electricity', n)}${n >= 14 ? '; Str enhancement +4' : ''}`, 'Chimeric fiend: demon'],
    ['Fiendflesh Shifter', 'chimeric fiend', 9, n => `${fiendResist('fire', n)}${n >= 14 ? '; Dex enhancement +4; sense:see in darkness =0' : ''}`, 'Chimeric fiend: devil'],
  ],
  'Vigilante': [
    ['', 'seamless guise', 1, 'skill:Disguise circumstance +20 when passing as your current identity'],
    ['Brute', 'brute form', 1, n => { const v = n >= 19 ? 3 : n >= 13 ? 2 : n >= 5 ? 1 : 0; return `${growFx(1)}; ac brute -2${v ? `; attack:melee +${v}; damage:melee +${v}` : ''}`; }, inIdentity], // its base attack bonus: stateBab()
    ['Experimenter', 'forbidden science', 1, n => `skill:Craft (alchemy) +${halfLevel(n)} when making alchemical items`],
    ['Imperial Agent', 'manipulative', 3, n => `skill:Bluff +${halfLevel(n)} when not feinting; skill:Intimidate +${halfLevel(n)} when not demoralizing`],
    ['Zealot', 'smite', 1, (n, M) => hasOption('Vigilante', 'Zealot Smite') ? [M.Cha > 0 && `attack +${Math.min(M.Cha, halfLevel(n))}`, `damage +${n}`].filter(Boolean).join('; ') : '', 'Smite'],
  ],

  /* ----- prestige classes ----- */
  'Hidden Dueling School Swordlord': [['', 'display weapon prowess', 2, n => `skill:Intimidate +${halfLevel(n)} when using Dazzling Display`], ['', 'defensive parry', 3, n => `ac dodge +${n >= 7 ? 2 : 1}`, 'Full attack with your dueling sword']],
  'Asavir': [['', 'controlled charge', 4, 'attack:melee +4', 'Mounted charge']],
  'Hidden Consortium Agent': [['', 'trap sense', 1, n => { const v = 1 + Math.floor((n - 1) / 3); return `ref +${v} vs traps; ac +${v} vs traps`; }], ['', 'hidden stash', 1, n => `skill:Sleight of Hand +${n} when hiding small objects`]],
  'Assassin': [['', 'save bonus against poison', 2, n => `saves +${Math.floor(n / 2)} vs poison`]],
  'Battle Herald': [['', 'voice of authority', 1, skillsTo('Diplomacy, Intimidate', 2, 'when you share a language')]],
  'Hidden Halfling Railroad Tiller': [['', 'scarecrow', 2, n => `attack morale +${Math.floor(n / 2)}; damage morale +${Math.floor(n / 2)}`, 'Scarecrow'], ['', 'favored barn', 5, `init +2; ${skillsTo('Knowledge (local), Perception, Stealth, Survival', 2)}`, 'In your favored community']],
  'Blackfire Adept': [['', 'blackfire pact', 3, 'saves profane +1 vs your chosen outsiders']],
  'Brewkeeper': [['', 'faithful drinker', 1, 'will sacred +2 when you just drank a magical drink']],
  'Brightness Seeker': [['', 'tranquility', 2, 'saves resistance +10 vs fear']],
  'Dragon Disciple': [['', 'blindsense', 5, n => `sense:blindsense =${n >= 10 ? 60 : 30}`]],
  'Champion of the Hidden Perfection God': [['', 'valiant stand', 4, n => `attack sacred +${halfLevel(n)}; ac sacred +${halfLevel(n)}`, 'Valiant stand']],
  'Hidden Name 195 Warden': [['', 'unchained heart', 1, n => `will +${n >= 7 ? 4 : n >= 4 ? 3 : 2} vs compulsion and mind-affecting effects`]],
  'Chevalier': [['', 'recklessness', 1, n => `attack morale +${n}; damage morale +${n}`, 'First round of battle']],
  'Crimson Templar': [['', 'fiendish studies', 1, `attack +2; damage +2; ${skillsTo('Bluff, Disguise, Intimidate, Knowledge, Perception, Sense Motive, Stealth, Survival', 2)}`, 'Studied evil outsider']],
  'Cyphermage': [['', 'analyze scroll', 1, n => `skill:Use Magic Device insight +${n} when casting from scrolls`], ['', 'cypherlord', 10, 'saves insight +5 vs symbols, glyphs and written magic']],
  'Hidden Poisoners Guild Poisoner': [['', 'poison resistance', 1, n => n >= 9 ? 'immune:poison =1' : `saves +${n >= 7 ? 6 : n >= 4 ? 4 : 2} vs poison`]],
  'Darechaser': [['', 'adrenaline rush', 1, n => skillsTo('Acrobatics, Climb, Escape Artist, Ride, Swim', Math.min(5, 1 + Math.floor((n - 1) / 2))), 'Adrenaline rush']],
  'Hidden Sun Goddess Anchorite': [['', 'solar invocation', 1, n => `attack competence +${n >= 9 ? 3 : n >= 5 ? 2 : 1}; damage competence +${n >= 9 ? 3 : n >= 5 ? 2 : 1}`, 'Solar invocation']],
  'Hidden Sun Goddess Dissident': [['', 'divine deception', 1, n => skillsTo('Bluff, Sense Motive', `sacred +${halfLevel(n)}`, 'when handling secret messages')]],
  'Death Slayer': [['', 'deadly conviction', 6, 'saves morale +4 vs effects of undead']],
  'Demoniac': perAbility(ABIL, '', 'energumen', 2, (a, n) => `${a} profane +${n >= 7 ? 6 : n >= 5 ? 4 : 2}${n >= 7 ? '; immune:electricity =1; immune:poison =1' : n >= 5 ? '; resist:electricity =10; saves +4 vs poison' : ''}`, 'Energumen'),
  'Duelist': [
    ['', 'precise strike', 1, n => `damage:melee +${n}`, 'Precise strike'], ['', 'enhanced mobility', 3, (n, M, R) => lightArmor(R) && !shieldInUse(R.E) ? 'ac +4 vs attacks of opportunity for moving' : ''],
    ['', 'elaborate defense', 7, n => `ac dodge +${Math.floor(n / 3)} when fighting defensively`],
  ],
  'Feysworn': perAbility(MENTAL, '', 'alien mind', 5, a => `${a} sacred +4; saves sacred +4 vs mind-affecting effects`, 'Alien mind'),
  'Esoteric Knight': [['', 'eldritch armor', 2, eldritchArmor]],
  'Hidden Golden Legionnaire': [['', 'intercept', 2, n => `cmb +${halfLevel(n)} when using Stand Still; cmd +${halfLevel(n)} vs moving through your squares`]],
  'Gray Corsair': [['', 'favored port', 1, `init +2; will +2; ${skillsTo('Bluff, Diplomacy, Intimidate, Knowledge (local)', 2)}`, 'In a favored port'], ['', 'know the ropes', 2, 'skill:Climb circumstance +4 when climbing ropes'], ['', 'slaver slayer', 3, n => `attack +${2 * Math.floor(n / 3)}; damage +${2 * Math.floor(n / 3)}`, 'Against slavers']],
  'Hidden Revolution Executioner': [['', 'anonymity', 1, n => skillsTo('Bluff, Disguise', `morale +${n}`, 'when hiding your identity')]],
  'Hidden Order Knight': [['', 'infernal armor', 9, 'skill:Diplomacy +2 vs lawful nongood creatures; skill:Intimidate +2 vs lawful nongood creatures']],
  'Hidden Order Knight Signifer': [['', 'signifer mask', 1, 'skill:Sense Motive competence +2; saves competence +2 vs visual effects']],
  'Heritor Knight': [['', "witches' woe", 2, n => `saves +${halfLevel(n)} vs hexes and curses`]],
  'Hinterlander': [['', 'favored terrain', 2, n => { const v = n >= 9 ? 4 : 2; return `init +${v}; ${skillsTo('Knowledge (geography), Perception, Stealth, Survival', v)}`; }, 'In the hinterland']],
  'Knight of Hidden Watch': [['', 'sentinel against undeath', 1, n => { const v = Math.max(1, Math.floor(n / 3)); return `${skillsTo('Perception, Sense Motive', v, 'vs undead')}; ac dodge +${v} vs undead; cmd dodge +${v} vs undead`; }], ['', 'blessed conviction', 6, 'saves morale +4 vs effects of undead']],
  'Liberator': [['', 'poison resistance', 1, n => `saves +${n >= 7 ? 4 : 2} vs poison`]],
  'Living Monolith': [['', 'soul stone', 1, 'saves +2 vs death effects, mind-affecting effects and negative levels']],
  'Low Templar': [['', 'flag of convenience', 1, 'skill:Linguistics +2 when creating forgeries'], ['', 'crusader', 1, n => { const v = n >= 10 ? 4 : n >= 7 ? 3 : n >= 4 ? 2 : 1; return `attack +${v}; damage +${v}; will +${v}`; }, 'Against chaotic evil outsiders']],
  'Mammoth Rider': [['', 'colossus hunter', 2, 'attack +1; damage +1', 'Against Large or Huge foes'], ['', 'colossus hunter', 2, 'attack +2; damage +2', 'Against Gargantuan or bigger foes']],
  'Mystery Cultist': [['', 'incorruptible', 7, 'saves +2 vs disease and poison']],
  'Pain Taster': [['', 'masochism', 1, 'saves class +4 vs pain effects'], ['', 'masochism', 1, n => `attack morale +${n >= 7 ? 2 : 1}; damage +${2 + Math.floor((n - 1) / 3)}`, 'Hurt yourself (1 round)']],
  'MathFinder Chronicler': [['', 'pathfinding', 2, 'skill:Survival +5 when avoiding getting lost']],
  'MathFinder Savant': [['', 'sigil master', 5, n => `saves +${n} vs written magical traps`]],
  'Pit Fighter': [['', 'roar of the crowd', 5, n => { const v = n >= 10 ? 6 : 4; return `Str morale +${v}; Con morale +${v}; will morale +${v / 2}; ac rage -2`; }, 'Rage']],
  'Prophet of Hidden Prophet of Wealth': [['', 'auspicious display', 1, n => { const v = 1 + Math.floor((n - 1) / 3); return `ac dodge +${v}; saves morale +${v}`; }, 'Wearing your finery']],
  'Hidden Purity Legion Enforcer': [['', 'nonbeliever', 1, n => `saves +${halfLevel(n)} vs divine magic`], ['', 'confiscate', 4, 'cmb +2 when disarming or stealing divine items'], ['', 'iconoclast', 7, 'cmb +2 when sundering divine items']],
  'Rage Prophet': [['', 'greater rage', 10, 'Str morale +6; Con morale +6; will morale +3', 'Rage']],
  'Hidden Mantis Order Assassin': [['', 'red shroud', 3, 'ac dodge +1', 'Red shroud']],
  'Riftwarden': [['', 'eradication', 3, n => `saves sacred +${Math.floor(n / 3)} vs outsiders' abilities`]],
  'Rose Warden': [
    ['', 'anonymity', 1, n => skillsTo('Bluff, Disguise', n, 'when hiding your identity')], ['', 'liberated mind', 1, n => `saves +${n >= 5 ? 4 : 2} vs charm, compulsion and fear`], ['', 'voice of the masses', 2, n => `skill:Diplomacy +${n} when influencing crowds`],
    ['', 'street sentinel', 1, n => { const v = n >= 6 ? 4 : 2; return `init +${v}; ${skillsTo('Knowledge (local), Perception, Stealth, Survival', v)}`; }, 'In a city'],
  ],
  'Scar Seeker': [['', 'sanguine sacrifice', 6, 'attack morale +1; saves morale +1; skills morale +1', 'Sanguine sacrifice']],
  'Sentinel': [['', 'symbolic weapon', 1, n => { const v = Math.min(4, 1 + Math.floor(n / 3)); return `attack sacred +${v}; damage sacred +${v}`; }, "With your deity's weapon"], ['', 'stalwart', 5, 'saves sacred +2 vs divine spells'], ['', 'practiced combatant', 7, 'cmb sacred +2', "With your deity's weapon"]],
  'Shadowdancer': [['', 'shadow master', 10, 'dr =10 vs —; saves luck +2', 'In dim light']],
  'Shieldmarshal': [['', 'eye for detail', 1, n => `skill:Perception +${halfLevel(n)} vs Disguise and Sleight of Hand`]],
  'Sleepless Detective': [['', 'predictive riposte', 8, 'ac insight +4 vs the foe you predicted']],
  'Souldrinker': [['', 'apocalyptic vow', 1, 'saves +3 vs death effects and negative energy']],
  'Spherewalker': [['', 'efficient sleep', 2, 'saves sacred +4 vs sleep']],
  'Stalwart Defender': [['', 'defensive stance', 1, 'ac dodge +2; Str morale +4; Con morale +4; will morale +2', 'Stance']],
  'Hidden Republic Agent': [['', 'enemy of slavers', 1, n => { const v = n >= 9 ? 6 : n >= 5 ? 4 : 2; return `attack +${v}; damage +${v}; ${skillsTo(STUDY_SKILLS, v)}`; }, 'Against slavers'], ['', 'heart of freedom', 1, 'saves morale +4 vs charm, compulsion and possession'], ['', "hidden unicorn lord's blessing", 5, 'skill:Acrobatics competence +10 when jumping']],
  'Storm Kindler': [['', 'eye of the storm', 7, 'saves insight +4 vs air and water effects; ac insight +4 vs air and water effects']],
};
/** Adds rows to the table: a class that is there already keeps its own. */
function addClassFx(more) { for (const [cls, rows] of Object.entries(more)) CLASS_FX[cls] = [...(CLASS_FX[cls] || []), ...rows]; }
addClassFx(OTHER_CLASS_FX);

/* ----- states that depend on what was picked ----- */
STATE_ROWS.push(
  function animalFocus() {
    return focusSources().flatMap(s => Object.entries(s.foci).map(([k, fx]) => [s.cls, 'animal focus', fx, `Focus: ${k}`]));
  },
  function shifterAspects() {
    const n = levelsIn('Shifter'); if (!n) return [];
    if (hasArch('Leafshifter')) return Object.entries(ANIMAL_FOCI['Plant Master']).map(([k, fx]) => ['Shifter', "leafshifter's aspect", focusFx(fx, n), `Aspect: ${k}`]);
    return [...new Set(pickedFor('Shifter', 'aspect', n))].filter(a => ASPECTS[a]).map(a => ['Shifter', 'minor form', focusFx(ASPECTS[a], n), `Aspect: ${a}`]);
  },
  function overflow() {
    const n = levelsIn('Kineticist'); if (n < 6 || replacedBy('elemental overflow') || ['Blighted Defiler', 'Dark Elementalist'].some(a => hasArch(a))) return [];
    const mind = hasArch('Psychokineticist'); return elementalOverflow(n, mind ? MENTAL : PHYSICAL, mind ? 'alchemical' : 'size').map(([fx, state]) => ['Kineticist', 'elemental overflow', fx, state]);
  },
  function mediumSpirits() { // a spirit picked as the usual one already counts (66-option-effects.js); without it, the one channeled today
    const n = levelsIn('Medium'); if (!n || pickedFor('Medium', 'spirit', n).length) return [];
    return Object.entries(OPTION_RULES['medium-spirits']).map(([k, r]) => ['Medium', 'spirit bonus', r.fx(n), `Channeling: ${k}`]);
  },
  function darkCommunion() { // spirit power: the spirit bonus rises by 1, from 13th level by 2; four levels are one step of it
    const n = levelsIn('Medium'), k = hasArch('Fiend Keeper') && n >= 3 && spiritHeld(); if (!k) return [];
    const fx = OPTION_RULES['medium-spirits'][k].fx, at = l => parseEffects(fx(l), ''), more = at(n + (n >= 13 ? 8 : 4));
    return [['Medium', 'dark communion', at(n).map((e, i) => more[i].v > e.v ? `${e.t} +${more[i].v - e.v}` : '').filter(Boolean).join('; '), COMMUNION('spirit power')]];
  },
  function songOfTheBeast() {
    const n = levelsIn('Skald'), k = hasArch('Totemic Skald') && n >= 3 && pickedFor('Skald', 'totem')[0], fx = k && Object.entries(ANIMAL_FOCI['']).find(([f]) => coptKey(f) === coptKey(k)); if (!fx) return [];
    return [['Skald', 'song of the beast', focusFx(fx[1], n), `Song of the beast: ${k}`]];
  },
  function resonantPowers() {
    const n = levelsIn('Occultist'); if (!n || replacedBy('resonant power')) return [];
    return [...new Set(pickedFor('Occultist', 'impl', n))].filter(k => RESONANT[k]).flatMap(k => RESONANT[k](n).map(([focus, fx, more]) => ['Occultist', 'resonant power', fx, `${k.replace(/ Implements$/, '')} (${focus}+ focus)${more ? ': ' + more : ''}`]))
      .concat(pickedFor('Occultist', 'impl', n).includes('Trappings of the Warrior') ? [['Occultist', 'resonant power', 'attack +0', TRAPPINGS(n)]] : []); // its base attack bonus: stateBab()
  },
  function maulerMutagen() {
    const n = levelsIn('Brawler'); if (!n || !hasArch('Mutagenic Mauler')) return [];
    return brews(new Set(['mutagen', ...(n >= 12 ? ['greater mutagen'] : [])])).map(([fx, state]) => ['Brawler', 'mutagen', fx, state]);
  },
);
