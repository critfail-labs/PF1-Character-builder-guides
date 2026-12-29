/* ---------- picks an archetype gives from another class's list, and choices its own text asks for ----------
   The rest of the archetype picks (66-options-archetype.js has the first part and the helpers). Three kinds of rows:
     BORROWED_PICKS   options of another class: an archaeologist's rogue talents, a nature fang's slayer talents, an exploiter
                      wizard's arcanist exploits. [class, archetype, id, class levels, label, records, more spec fields]
     OWN_TEXT_PICKS       choices out of the archetype's own text, with what each changes (fields as in 66-option-effects.js)
     instead          the class table's pick an optional choice takes the place of ("a viking can gain a rage power in place of
                      the bonus feat"): once the optional pick is made, the class's own pick of that level is gone (takenAt, 30-calc.js)
   Spec field eff: class level => the level the option's numbers count from, where that isn't the class level. */
ALLOW.grit = { txt: 'grit feat', ok: f => (f.ft || []).includes('Grit') };
const BARE = new Map(); // one copy of each record: these lists are read hundreds of times while a character is built
/** The option without the class skills and spells it gives its own class. */
const bareRec = r => { if (!BARE.has(r)) BARE.set(r, Object.assign({}, r, { cs: undefined, sp: undefined })); return BARE.get(r); };
const recsOf = (grp, ok) => () => (COPT.get(grp) || []).filter(r => !ok || ok(r)).map(bareRec);
const namedIn = (list, names) => { const want = names.split(', '); return () => list().filter(r => want.includes(tkey(r.n))); };
const EVEN_10 = everyN(10, 2);
const basicOnly = r => !isAdvanced(r), advancedFrom = (recs, from12) => s => recs().filter(r => s.k >= from12 || basicOnly(r));
const WHITE_HAIR = namedIn(ROGUE_TALENTS, 'assault leader, combat trick, finesse rogue, major magic, minor magic, positioning attack, resiliency, surprise attack, weapon training');
const WHITE_HAIR_ADVANCED = namedIn(ROGUE_TALENTS, 'another day, defensive roll, improved evasion, opportunist, redirect attack, slippery mind, thoughtful reexamining');
const MASKED = namedIn(ROGUE_TALENTS, 'expert leaper, fast stealth, ledge walker, rogue crawl, rope master, stand up, wall scramble'), MASKED_ADVANCED = namedIn(ROGUE_TALENTS, 'defensive roll, fast tumble, hide in plain sight, skill mastery');
const MOTHER_FANG = 'celebrity discount, celebrity perks, great renown, incredible renown, instant recognition, loyal aid, renown, social grace, triumphant return';
const EDGE_TALENTS = 'deft palm, fast fingers, fast stealth, honeyed words, lasting poison, minor magic, quick trapsmith';
const RAVENER = 'ancestor, battle, flame, heavens, life, lunar, nature, solar, stone, time, volcano, waves, wind, wood'.split(', ');
// the gunslinger level that opens each deed (the class text)
const DEED_LEVELS = { 1: "deadeye, gunslinger's dodge, quick clear", 3: 'gunslinger initiative, pistol-whip, utility shot', 7: 'dead shot, startling shot, targeting', 11: 'bleeding wound, expert loading, lightning reload', 15: "evasive, menacing shot, slinger's luck", 19: "cheat death, death's shot, stunning shot" };
const deedLevel = n => +(Object.keys(DEED_LEVELS).find(l => DEED_LEVELS[l].split(', ').includes(coptKey(n).replace(/’/g, "'"))) || 1);
const GRIT_DEEDS = () => recsOf('gunslinger-deeds')().map(r => Object.assign(r, { min: deedLevel(r.n) }));
const elementTalents = (kind, element) => recsOf('kineticist-talents', r => (r.ty || '').includes(kind) && !/^basic /i.test(r.n) && (r.el.includes('universal') || r.el.includes(lc(element() || ''))));
const RAGE_POWERS = recsOf('barbarian-rage-powers');
const HOAXES = ['blight', 'charm', 'evil eye', 'fortune', 'healing', 'misfortune', 'slumber', 'unnerve beasts'], HOAXES_12 = ['agony', 'hoarfrost', 'ice tomb', 'infected wounds', 'nightmares', 'retribution', 'speak in dreams'];
/** The witch hexes named, and from class level k on those of the second list too. */
const hexesNamed = (first, later, k) => s => recsOf('witch-hexes', r => (s && s.k < k ? first : [...first, ...later]).includes(coptKey(r.n)))();
const JIN_ELEMENTS = FOUR_ELEMENTS.map(n => ({ n, text: `The jin also stands for the elemental school of ${lc(n)}: that school's wizard spells of 6th level and lower are on your occultist list, and you know one more of them for every spell level you can cast.` }));
const BORROWED_PICKS = [
  // alchemist, bard, cavalier
  ['Bard', 'Archaeologist', 'rtalent', everyN(4, 4), 'Rogue talent', advancedFrom(ROGUE_TALENTS, 12)], ['Bard', 'Negotiator', 'rtalent', everyN(2, 4), 'Rogue talent (none that changes sneak attack)', advancedFrom(ROGUE_TALENTS, 10)],
  ['Bard', 'Masked Performer', 'rtalent', [5, 17], 'Masked talent', s => s && s.k < 17 ? MASKED() : [...MASKED(), ...MASKED_ADVANCED()]],
  ['Bard', 'Hoaxer', 'hex', [1, ...everyN(3, 3)], 'Hex (invested in objects)', hexesNamed(HOAXES, HOAXES_12, 12)],
  ['Bard', 'Faith Singer', 'fdomain', 2, 'Domain of your deity (its spells, once a day each)', () => D.domains.map(bareRec)],
  ['Cavalier', "First Mother's Fang", 'social', [2, 8, 15], 'Social talent', recsOf('vigilante-talents', r => MOTHER_FANG.split(', ').includes(coptKey(r.n)))],
  // cleric, druid, inquisitor
  ['Cleric', 'Divine Scourge', 'hex', everyN(3, 4), 'Hex', hexesNamed(['blight', 'cursed wound', 'evil eye', 'misfortune', 'scar', 'slumber', 'unnerve beasts'], ['agony', 'hoarfrost', 'infected wounds', 'nightmares', 'retribution'], 11)],
  ['Inquisitor', 'Hexenhammer', 'hex', [3, 6, 12, 15], 'Hex', hexesNamed(['blight', 'misfortune', 'slumber'], ['agony', 'nightmares', 'retribution'], 12)],
  ['Swashbuckler', 'Dashing Thief', 'rtalent', everyN(4, 4), 'Rogue talent', advancedFrom(ROGUE_TALENTS, 12)],
  ['Druid', 'Nature Fang', 'talent', everyN(4, 2), 'Slayer talent', advancedFrom(recsOf('slayer-talents'), 12)], ['Druid', 'Wild Whisperer', 'italent', 8, 'Investigator talent', recsOf('investigator-talents')],
  ['Inquisitor', 'Sanctified Slayer', 'talent', [8, 16, 17, 20], 'Slayer talent', recsOf('slayer-talents', basicOnly)],
  ['Inquisitor', 'Ravener Hunter', 'mystery', 1, 'Oracle mystery', recsOf('oracle-mysteries', r => RAVENER.includes(coptKey(r.n)))],
  ['Inquisitor', 'Ravener Hunter', 'rev', [1, 8], 'Revelation of that mystery', () => revelationsOf([lc(pickedFor('Inquisitor', 'mystery')[0] || '')])()],
  ['Inquisitor', 'Relic Hunter', 'relic', [1, 1, ...everyN(4, 3)], 'Relic school', recsOf('occultist-implements', r => / Implements$/.test(r.n)), { plan: planSchool }], ['Inquisitor', 'Relic Hunter', 'focus', [1, ...everyN(4, 4)], 'Focus power (from your relic schools)', focusPowersOf('Inquisitor', 'relic')],
  // magus, monk, paladin, ranger, fighter
  ['Magus', 'Eldritch Scion', 'bloodline', 1, 'Bloodrager bloodline', () => (COPT.get('bloodrager-bloodlines') || []).map(r => Object.assign({}, r, { cs: undefined }))],
  ['Monk', 'Water Dancer', 'utility', everyN(2, 4), 'Utility wild talent (water or universal)', elementTalents('utility', () => 'water'), { lv: k => Math.max(1, k - 2) }],
  ['Paladin', 'Temple Champion', 'tdomain', 4, 'Domain (its 1st-level power, and the blessing from 5th level)', () => D.domains.map(bareRec)],
  ['Ranger', 'Divine Tracker', 'blessing', 4, 'Blessing (minor)', optionList('blessing'), { num: 2 }],
  ['Fighter', 'Mutation Warrior', 'disc', everyN(7, 4), 'Mutagen discovery', recsOf('alchemist-discoveries', r => ['feral mutagen', 'grand mutagen', 'greater mutagen', 'infuse mutagen', 'nauseating flesh', 'preserve organs', 'rag doll mutagen', 'spontaneous healing', 'tentacle', 'vestigial arm', 'wings'].includes(coptKey(r.n)))],
  ['Fighter', 'Viking', 'rage', everyN(6, 2), 'Rage power (optional, in place of the bonus feat)', RAGE_POWERS, { optional: true, instead: 'bonus feat' }],
  ['Fighter', 'Opportunist', 'edgeTalent', everyN(4, 4), 'Rogue talent (optional, as your cunning edge)', namedIn(ROGUE_TALENTS, EDGE_TALENTS), { optional: true }],
  ['Ranger', 'Wild Stalker', 'rage', everyN(5, 5), 'Rage power', RAGE_POWERS, { lv: k => k - 3, eff: n => n - 3 }],
  ['Ranger', 'Wild Stalker', 'wild', [6, 11, 16, 20], 'Wild talent (rage power or +2 on a skill)', () => [...['Acrobatics', 'Climb', 'Perception', 'Stealth', 'Survival', 'Swim'].map(n => ({ n: `+2 ${n}`, text: `A +2 insight bonus on ${n} checks.`, fx: `skill:${n} insight +2` })), ...RAGE_POWERS()], { lv: k => k - 3, eff: n => n - 3 }],
  ['Ranger', 'Trophy Hunter', 'deed', everyN(6, 4), 'Gunslinger deed or grit feat', () => [{ n: 'Grit feat', text: 'A grit feat you qualify for, in place of a deed.', feat: 'grit' }, ...GRIT_DEEDS()]],
  ['Ranger', 'Poison Darter', 'venom', 2, 'Rogue talent or poison discovery', () => [...ROGUE_TALENTS().filter(r => basicOnly(r) && /sneak attack/i.test(r.text || '')), ...recsOf('alchemist-discoveries', r => /poison/i.test(r.text || ''))()]],
  // cavalier, paladin: gunslinger deeds
  ['Cavalier', 'Hidden Scarred Desert Drifter', 'deed', [3, 9, 9], 'Gunslinger deed (one of 1st level; at 9th one of 1st and one of 3rd level)', s => GRIT_DEEDS().filter(r => r.min <= (s && s.key === '9_2' ? 3 : 1))], ['Paladin', 'Holy Gun', 'deed', everyN(11, 3), 'Gunslinger deed', GRIT_DEEDS, { lv: k => k - 4 }],
  // summoner, witch, wizard, vigilante, occultist
  ['Vigilante', 'Psychometrist', 'impl', [2, 6, 12, 18], 'Implement school', recsOf('occultist-implements', r => / Implements$/.test(r.n) && !/^Conjuration/.test(r.n)), { plan: planSchool }],
  ['Vigilante', 'Psychometrist', 'focus', [6, 12, 12, 18, 18, 18], 'Focus power (from the schools you had before)', focusPowersOf('Vigilante', 'impl')],
  ['Occultist', "Sha'ir", 'impl', [1, 6, 14], "School of the jin", recsOf('occultist-implements', r => / Implements$/.test(r.n)), { plan: planSchool }],
  ['Occultist', "Sha'ir", 'jin', [1, 6, 14], 'Element of the jin', () => JIN_ELEMENTS, { plan: (part, s) => [...part('^schools?').matchAll(/\b(air|earth|fire|water) jin\b/gi)].map(m => cap(lc(m[1])))[[1, 6, 14].indexOf(s.k)] }],
  ['Summoner', 'Blood God Disciple', 'rage', [11, 15], 'Rage power (while you rage)', RAGE_POWERS],
  ['Witch', 'White-Haired Witch', 'rtalent', EVEN_10, 'Rogue talent', s => s && s.k < 18 ? WHITE_HAIR() : [...WHITE_HAIR(), ...WHITE_HAIR_ADVANCED()]],
  ['Witch', 'Havocker', 'element', 1, 'Element', recsOf('kineticist-elements', isElement)], ['Witch', 'Havocker', 'infusion', everyN(2, 4), 'Infusion', () => elementTalents('infusion', () => pickedFor('Witch', 'element')[0])()],
  ['Wizard', 'Exploiter Wizard', 'exploit', everyN(1, 4), 'Arcanist exploit', recsOf('arcanist-exploits')],
  ['Wizard', 'Pact Wizard (HHH)', 'patron', 1, 'Patron (its spells go into your spellbook)', recsOf('witch-patrons')], ['Wizard', 'Pact Wizard (HHH)', 'curse', 5, "Oracle's curse (at half your level)", recsOf('oracle-curses'), { eff: n => Math.floor(n / 2) }],
  ['Wizard', 'Spirit Whisperer', 'spirit', 1, 'Spirit', recsOf('shaman-spirits')], ['Wizard', 'Spirit Whisperer', 'hex', 5, 'Spirit hex', () => whisperHexes()],
  ['Wizard', 'Spirit Whisperer', 'hexMore', [10, 15], 'Spirit hex (optional, in place of the bonus feat)', () => whisperHexes(), { optional: true, instead: 'bonus feat' }],
];
const whisperHexes = () => { const sp = optionNamed('shaman-spirits', pickedFor('Wizard', 'spirit')[0]); return sp ? optionsInText(sp, 'Hexes') : []; };
for (const [cls, arch, id, at, label, from, more] of BORROWED_PICKS) asPick(cls, arch, id, at, label, Object.assign({ from }, more));
for (const [, , option, sp] of SUB_PICKS.filter(r => r[0] === 'Slayer' && /^Rogue/.test(r[2]))) for (const c of ['Druid', 'Inquisitor']) addSubPick([c, 'talent', option, sp]); // a nature fang's or sanctified slayer's slayer talents
addChoices('Magus', [dragonChoice('Magus'), elementChoice('Magus')].map(c => Object.assign(c, { arch: 'Eldritch Scion' })));

/* ----- choices of the archetype's own text ----- */
const opt = (n, fx, text, more) => Object.assign({ n, fx, text: text || '' }, more);
const eachName = (names, fx, more) => names.map(n => opt(n, typeof fx === 'function' ? k => fx(n, k) : fx, '', more && more(n)));
/** Sections of an archetype's text as options ("Crane Trance (Ex): ..."), with the fields of rows for some of them. */
const fromText = (arch, names, rows = {}, cls) => { let l; return () => l || (l = archTextSections(arch, names.split('; '), '(?: \\([ES][xup]\\))?:', cls).map(r => Object.assign(r, rows[r.n]))); };
/** Favored enemies of an archetype: +2, and +2 more on one of them with each later pick. */
const enemyFx = (cls, up) => (type, n) => { const v = 2 + 2 * (up ? pickedFor(cls, 'enemyUp', n).filter(x => x === type).length : 0), vs = `vs favored enemy (${lc(type)})`;
  return `attack +${v} ${vs}; damage +${v} ${vs}; ` + skillsBonus(['Bluff', 'Knowledge', 'Perception', 'Sense Motive', 'Survival'], v, vs); };
const skillsBonus = (skills, v, vs) => skills.map(s => `skill:${s} +${v} ${vs}`).join('; ');
const enemies = (cls, up, types = FAVORED_TYPES) => () => eachName(types, enemyFx(cls, up));
/** A favored terrain: +2, more with each later pick where the text says so. */
const terrainFx = bonus => (t, n) => { const v = bonus(n), w = `when in favored terrain (${lc(t)})`; return `init +${v} ${w}; ` + skillsBonus(['Knowledge (geography)', 'Perception', 'Stealth', 'Survival'], v, w); };
const terrains = bonus => () => eachName(FAVORED_TERRAINS, terrainFx(bonus));
const saveStep = (from, by = 4) => n => 1 + Math.floor((n - from) / by);
const maneuvers = (names, fx) => () => eachName(names, fx);
/** Pit fighter: a maneuver and whether its CMB or CMD goes up, each once. */
const pitFighter = s => MANEUVER_KINDS.flatMap(m => [['CMB', `cmb insight +# when using ${lc(m)}`], ['CMD', `cmd insight +# vs ${lc(m)}`]].map(([to, fx]) => opt(`${m} (${to})`, () => fx.replace('#', armorWorn() ? 1 : 2), `+1 insight bonus on your ${to} ${to === 'CMB' ? 'for' : 'against'} this maneuver, +2 while you wear no armor.`)))
  .filter(o => !s || !Object.entries(((C.choices || {})[s.cls] || {}).pit || {}).some(([k, v]) => v === o.n && +k !== s.k));
const KNOWLEDGE_LIST = () => D.skills.filter(s => /^Knowledge/.test(s.n)).map(s => s.n);
const picksAt = (levels, n) => levels.filter(l => l <= n).length;
const SPECIAL_SCHOOLS = ['Abjuration', 'Conjuration', 'Divination', 'Enchantment', 'Evocation', 'Illusion', 'Necromancy', 'Transmutation'], ENERGIES = ['Acid', 'Cold', 'Electricity', 'Fire'];
const DRAGON_ENERGY = { Black: 'acid', Blue: 'electricity', Green: 'acid', Red: 'fire', White: 'cold', Brass: 'fire', Bronze: 'electricity', Copper: 'acid', Gold: 'fire', Silver: 'cold' };
const conditions = rows => s => rows.filter(([k]) => !s || s.k >= k).flatMap(([, l]) => l.split(', ')).map(n => ({ n }));
const landOf = () => raceLand(); // "a fly speed equal to his land speed"
const ROGUE_SKILLS = 'Acrobatics, Appraise, Bluff, Climb, Craft, Diplomacy, Disable Device, Disguise, Escape Artist, Handle Animal, Heal, Intimidate, Knowledge, Linguistics, Perception, Perform, Profession, Ride, Sense Motive, Sleight of Hand, Spellcraft, Stealth, Survival, Swim, Use Magic Device'.split(', ').flatMap(s => s === 'Knowledge' ? KNOWLEDGE_LIST() : [s]); // a phantom thief's
const OWN_TEXT_PICKS = [
  // alchemist, barbarian
  ['Alchemist', 'Energist', 'energy', 1, 'Energy', { names: ['Positive energy', 'Negative energy'] }],
  ...['Barbarian', 'Barbarian (Unchained)'].map(cls => [cls, 'Brutal Pugilist', 'pit', everyN(3, 3), 'Pit fighter: maneuver and bonus', { from: pitFighter }]),
  ['Barbarian', 'Hateful Rager', 'enemy', [2, 8, 14, 20], 'Favored enemy', { from: enemies('Barbarian', true) }], ['Barbarian', 'Hateful Rager', 'enemyUp', [8, 14, 20], 'Favored enemy whose bonus rises by 2', { names: FAVORED_TYPES }],
  ['Barbarian', 'Jungle Rager', 'terrain', 2, 'Home ground', { names: FAVORED_TERRAINS }], ['Barbarian', 'Invulnerable Rager', 'climate', 3, 'Extreme endurance', { from: () => ['cold', 'fire'].map(e => opt(`${e === 'cold' ? 'Cold' : 'Hot'} climate`, n => n >= 6 ? `resist:${e} =${Math.floor((n - 3) / 3)}` : '', 'As if using endure elements, for this climate.')) }],
  // favored terrains as a ranger's: another at each step, and one of them rises by 2
  ...[['Druid', 'World Walker', everyN(3, 5)], ['Druid', 'Feral Child', everyN(3, 5), 'Urban'], ['Bard', 'Wasteland Chronicler', everyN(3, 5), 'Forest, Jungle, Plains, Planes (one plane), Underground, Urban, Water'], ['Gunslinger', 'Commando', everyN(2, 4)]].flatMap(([cls, arch, at, not]) => {
    const names = FAVORED_TERRAINS.filter(t => !(not || '').split(', ').includes(t));
    return [[cls, arch, 'terrain', at, 'Favored terrain', { from: () => eachName(names, (t, n) => terrainFx(() => 2 + 2 * pickedFor(cls, 'terrainUp', n).filter(x => x === t).length)(t, n)) }], [cls, arch, 'terrainUp', at.slice(1), 'Favored terrain whose bonus rises by 2', { names }]]; }),
  ['Paladin', 'Forest Preserver', 'terrain', 3, 'Favored terrain', { from: () => eachName(['Forest', 'Jungle'], terrainFx(n => 2 + 2 * Math.floor((n - 3) / 5))) }],
  ['Cavalier', 'Disciple of the Pike', 'pike', 5, 'Weapon training: weapon group', { names: ['Polearms', 'Spears'] }],
  ['Barbarian', 'Wildborn', 'wfeat', [4, 10, 16], 'Bonus feat (optional, in place of the rage power)', { optional: true, instead: 'rage power', from: () => ['Alertness', 'Animal Affinity', 'Athletic', 'Great Fortitude', 'Improvised Weapon Mastery', 'Iron Will', 'Lightning Reflexes', 'Self-Sufficient', 'Stealthy', 'Throw Anything'].map(n => opt(n, '', 'The feat, in place of a rage power.', { feat: n })) }],
  ['Skald', 'Battle Scion', 'prowess', everyN(3, 3), 'Battle prowess: feat (optional, in place of the rage power)', { optional: true, instead: 'rage power', from: () => [['Combat feat', 'combat'], ['Teamwork feat', 'teamwork']].map(([n, feat]) => opt(n, '', `A ${lc(n)} you qualify for, in place of a rage power; you can grant it to those under your inspired rage.`, { feat })) }],
  ['Barbarian', 'Pack Hunter', 'tfeat', [2, ...everyN(4, 2)].filter(k => k !== 6), 'Teamwork feat (optional, in place of the rage power)', { optional: true, instead: 'rage power', from: () => [opt('Teamwork feat', '', 'A teamwork feat you qualify for, in place of a rage power.', { feat: 'teamwork' })] }],
  // bard
  ['Bard', 'Daredevil', 'maneuver', everyN(2, 4), 'Canny foe: maneuver', { from: maneuvers([...MANEUVER_NAMES, 'Overrun'].sort(), m => `cmb +2 when using ${lc(m)}; cmd +2 vs ${lc(m)}`) }],
  ['Bard', 'Chronicler of Worlds', 'skill', everyN(2, 4), 'Skill that may use your Linguistics bonus', { names: ['Bluff', 'Diplomacy', 'Disable Device', 'Heal', 'Intimidate', 'Profession (scribe)', 'Sense Motive', 'Survival'] }],
  ['Bard', 'Animal Speaker', 'kind', 1, 'Animal friend: kind of animal', { from: () => eachName(['Apes', 'Badgers', 'Bears', 'Birds', 'Boars', 'Cats', 'Dogs', 'Horses', 'Rodents', 'Snakes', 'Wolves'], (k) => `skill:Handle Animal +4 when influencing ${lc(k)}`) }],
  // cleric and wizard
  ['Cleric', 'Merciful Healer', 'condition', [3, 6, 9, 12], 'Merciful healing: condition', { from: conditions([[3, 'Fatigued, Shaken, Sickened'], [6, 'Dazed, Diseased, Staggered'], [9, 'Cursed, Exhausted, Frightened, Nauseated, Poisoned'], [12, 'Blinded, Deafened, Paralyzed, Stunned']]) }],
  ['Cleric', 'Idealist', 'plane', 1, 'Planar bond', { from: fromText('Idealist', 'Abaddon; Abyss; Astral; Hidden Law City; Hidden Graveyard Plane; Elysium; Ethereal; First World; Heaven; Hell; Maelstrom; Nirvana; Plane of Air; Plane of Earth; Plane of Fire; Plane of Water; Shadow Plane') }],
  ...['Cleric', 'Wizard'].map(cls => [cls, 'Scroll Scholar', 'field', [1, ...everyN(5, 5)], 'Diligent student: Knowledge skill', { from: () => eachName(KNOWLEDGE_LIST(), (k, n) => `skill:${k} +${Math.max(1, halfLevel(n))}`, k => ({ cs: { add: [k] } })) }]),
  ['Wizard', 'Arcane Bomber', 'energy', 1, 'Energy of your bombs', { names: ENERGIES }],
  // druid
  ['Druid', 'Troll Fury', 'enemy', 4, 'Chosen prey: creature type', { from: () => eachName(FAVORED_TYPES, (t, n) => { const v = 2 + 2 * Math.floor(n / 5), vs = `vs favored enemy (${lc(t)})`; return `attack +${v} ${vs}; damage +${v} ${vs}; ` + skillsBonus(['Bluff', 'Knowledge', 'Perception', 'Sense Motive', 'Survival'], v, vs); }) }],
  // fighter
  ['Fighter', 'Skirmisher', 'special', 2, 'Specialization', { from: fromText('Skirmisher', 'Alpine Training; Counter-Interrogation Training; Jungle Training; Light Infantry Training', {
    'Alpine Training': { fx: n => `fort +${saveStep(2)(n)} vs altitude sickness, cold weather, fatigue and exhaustion` }, 'Counter-Interrogation Training': { fx: n => `will +${saveStep(2)(n)} vs charms and divinations` },
    'Jungle Training': { fx: n => `fort +${saveStep(2)(n)} vs disease and poison` }, 'Light Infantry Training': { fx: n => `ref +${saveStep(2)(n)} vs attacks that deal half damage on a save` } }) }],
  ['Fighter', 'Archer', 'trick', everyN(3, 4), 'Trick shot', { from: () => ['Disarm', 'Feint', 'Sunder', 'Bull rush', 'Grapple', 'Trip'].map((n, i) => opt(n, i === 1 ? '' : `cmb -4 when using a trick shot to ${n === 'Bull rush' ? 'bull rush' : lc(n)}`, 'With a bow, at a target within 30 feet.', i > 2 ? { min: 11 } : {})) }],
  ['Fighter', 'Hidden Imperial Province Defender', 'maneuver', [3, 7, 11, 15], 'Armored defense: maneuver', { from: maneuvers(['Bull rush', 'Dirty trick', 'Drag', 'Grapple', 'Overrun', 'Reposition', 'Trip'], (m, n) => n >= 7 ? `cmb +${n >= 15 ? 2 : 1} when using ${lc(m)} in medium or heavy armor` : '') }],
  ['Fighter', 'Dragonheir Scion', 'dragon', 1, 'Dragon type', { from: () => Object.entries(DRAGON_ENERGY).map(([d, e]) => opt(d, n => n >= 20 ? `immune:${e} =1` : n >= 3 ? `resist:${e} =${n >= 13 ? 20 : n >= 7 ? 10 : 5}` : '', `Energy: ${e}.`)) }],
  // inquisitor
  ['Inquisitor', 'Spellbreaker', 'school', everyN(3, 4), 'Defense against magic: school', { from: s => eachName(SPECIAL_SCHOOLS, (x, n) => `saves +${picksAt([3, 7, 11, 15, 19], n) - picksAt([3, 7, 11, 15, 19], s.k) + 1} vs arcane ${lc(x)} spells`) }],
  ['Inquisitor', 'Royal Accuser', 'enemy', [3, 9, 15], 'Favored enemy', { from: enemies('Inquisitor', true, ['Aberration', 'Dragon', 'Humanoid (orc)', 'Humanoid (shapechanger)', 'Undead']) }], ['Inquisitor', 'Royal Accuser', 'enemyUp', [9, 15], 'Favored enemy whose bonus rises by 2', { names: ['Aberration', 'Dragon', 'Humanoid (orc)', 'Humanoid (shapechanger)', 'Undead'] }],
  ['Inquisitor', 'Kinslayer', 'brand', everyN(3, 3), 'Greater brand (optional, in place of the teamwork feat)', { optional: true, instead: 'teamwork feat', from: fromText('Kinslayer', 'Branding Ray; Debilitating Brand; Devastating Brand; Dual Brand; Holy Brand; Searing Brand; Silver Brand', { 'Searing Brand': { min: 6 } }) }],
  ['Inquisitor', 'Preacher', 'determination', everyN(3, 3), 'Determination (optional, in place of the teamwork feat)', { optional: true, instead: 'teamwork feat', from: () => [opt('One more use a day', '', 'Determination can be used one more time a day, in place of the teamwork feat of this level.')] }],
  // monk
  ['Monk', 'Scaled Fist', 'energy', 3, 'Draconic fury: energy', { names: ENERGIES }],
  ['Monk', 'Monk of the Four Winds', 'aspect', 17, 'Aspect master', { from: fromText('Monk of the Four Winds', 'Aspect of the Carp; Aspect of the Ki-Rin; Aspect of the Monkey; Aspect of the Oni; Aspect of the Owl; Aspect of the Tiger', {
    'Aspect of the Carp': { fx: () => `speed:swim =${landOf()}` }, 'Aspect of the Ki-Rin': { fx: () => `speed:fly =${landOf()}` }, 'Aspect of the Monkey': { fx: () => `speed:climb =${landOf()}` }, 'Aspect of the Owl': { fx: 'speed:fly =30' } }) }],
  // paladin
  ['Paladin', 'Wilderness Warden', 'terrain', [3, 9, 15], 'Favored terrain', { from: s => eachName(FAVORED_TERRAINS, (t, n) => terrainFx(() => 2 * (picksAt([3, 9, 15], n) - picksAt([3, 9, 15], s.k) + 1))(t, n)) }],
  ['Paladin', 'Holy Guide', 'terrain', 3, 'Favored terrain', { from: terrains(n => 2 + 2 * pickedFor('Paladin', 'terrainMore', n).length) }], ['Paladin', 'Holy Guide', 'terrainMore', [9, 12, 15, 18], 'Favored terrain (optional, in place of the mercy; the first one rises by 2)', { optional: true, instead: 'mercy', from: terrains(() => 2) }],
  // ranger
  ['Ranger', 'Yokai Hunter', 'yokai', [1, ...everyN(5, 5)], 'Favored yokai', { from: () => eachName(['Aberration', 'Dragon', 'Fey', 'Magical beast', 'Outsider (native)', 'Undead (incorporeal)'], t => `attack +2 vs favored yokai (${lc(t)}); damage +2 vs favored yokai (${lc(t)})`) }],
  ['Ranger', 'Shapeshifter', 'form', everyN(3, 5), "Shifter's blessing: form", { from: fromText('Shapeshifter', 'Form of the Bear; Form of the Cat; Form of the Dragon; Form of the Eagle; Form of the Jackal; Form of the Otter') }],
  ['Ranger', 'Infiltrator', 'adapt', [3, 8, 8, 13, 13, 15, 15], 'Adaptation (creature type and ability)', { from: fromText('Infiltrator', 'Aberration; Animal; Construct; Dragon; Fey; Humanoid (aquatic); Humanoid (dwarf); Humanoid (elf); Humanoid (giant); Humanoid (gnoll); Humanoid (gnome); Humanoid (goblinoid); Humanoid (halfling); Humanoid (human); Humanoid (orc); Humanoid (reptilian); Magical Beast; Monstrous Humanoid; Ooze; Outsider; Plant; Undead; Vermin', {}, 'ranger') }],
  ['Ranger', 'Sword-Devil', 'style2', 11, 'Second combat style', { from: optionList('style') }], ['Ranger', 'Sword-Devil', 'blade', everyN(3, 5), 'Slashing weapon that may attack with Dexterity', { from: () => D.equipment.filter(e => /^(Light|One-Handed)$/.test(e.cat || '') && /S/.test(e.type || '')).map(e => ({ n: e.n })) }],
  // rogue
  ...['Rogue', 'Rogue (Unchained)'].flatMap(cls => [
    [cls, 'Phantom Thief', 'refined', everyN(1, 2), 'Refined education: rogue class skill', { from: () => eachName(ROGUE_SKILLS, (k, n) => `skill:${k} +${Math.max(1, halfLevel(n))}`) }],
    [cls, 'Chameleon', 'terrain', everyN(3, 3), 'Effortless sneak: terrain', { names: FAVORED_TERRAINS }],
    [cls, 'Swordmaster', 'trance', everyN(3, 3), 'Trance', { from: fromText('Swordmaster', 'Crane Trance; Dragon Trance; Leopard Trance; Monkey Trance; Serpent Trance; Tiger Trance') }]]),
  // samurai
  ['Samurai', 'Warrior Poet', 'flourish', [1, 3, 5, 9, 13, 17, 20], 'Flourish', { from: fromText('Warrior Poet', "Chrysanthemum's Blooming; Exodus of Hidden Elf Isle; Harmony of the Tranquil Garden; Hidden Name 871's Guidance; Kitsune's Mystique; Petals on the Wind; Wrath of the Heavens", { // the speed of Exodus of Hidden Elf Isle: 31-speed.js
    "Chrysanthemum's Blooming": { min: 11, feat: 'Vital Strike' }, "Hidden Name 871's Guidance": { min: 4 }, "Kitsune's Mystique": { feat: 'Improved Feint' }, 'Wrath of the Heavens': { feat: 'Shot on the Run' } }) }],
];
for (const [cls, arch, id, at, label, more] of OWN_TEXT_PICKS) asPick(cls, arch, id, at, label, more);

/* An optional pick made in place of one of the class table's: that pick is gone. */
const INSTEAD = Object.entries(CLASS_CHOICES).flatMap(([cls, l]) => l.filter(sp => sp.instead).map(sp => ({ cls, sp })));
PICK_SWAPS.push((cls, text, k) => { const t = lc(text).replace('combat feat', 'feat'); for (const x of INSTEAD) if (x.cls === cls && x.sp.instead === t && hasArch(x.sp.arch)) { const v = pickedAt(cls, x.sp.id, k); if (v) return v; } return null; });

/* ----- what an archetype adds to the rogue's talents (the rogue module, 62-rogue-arcane.js, keeps its own list) -----
   feats: [name shown, feat or ALLOW key, rogue level]; from: records of another class's list; own: [name, text, level]. */
const ROGUE_ARCH_TALENTS = {
  'Hidden Slaver Tribes Kidnapper': { feats: [['Improved Grapple', 'Improved Grapple'], ['Greater Grapple', 'Greater Grapple']] },
  'Consigliere': { feats: [['Teamwork feat', 'teamwork', 4]] },
  'Dark Lurker': { own: [['Evasion', 'The rogue ability of the same name.']] },
  'Eldritch Scoundrel': { own: [['Uncanny Dodge', 'The rogue ability of the same name.', 4], ['Improved Uncanny Dodge', 'The rogue ability of the same name.', 12]] },
  'Phantom Thief': { feats: [['Skill Focus', 'Skill Focus']], from: recsOf('vigilante-talents', r => r.social && coptKey(r.n) !== 'social grace') },
  'Skulking Slayer': { feats: [['Surprise Follow-Through', 'Surprise Follow-Through', 2], ['Improved Surprise Follow-Through', 'Improved Surprise Follow-Through', 10]] },
  'Snoop': { from: namedIn(recsOf('investigator-talents'), 'eidetic recollection, empathy, hidden agendas, inspired alertness, inspired intimidator, item lore, underworld inspiration') },
  'Sylvan Trickster': { from: recsOf('witch-hexes') },
  'Underground Chemist': { from: namedIn(recsOf('alchemist-discoveries'), 'concentrate poison, dilution, enhance potion, extend potion, mummification, nauseating flesh, poison conversion, preserve organs, spontaneous healing, sticky poison') },
  'Vexing Dodger': { own: [['Uncanny Dodge', 'The rogue ability of the same name.', 4], ['Improved Uncanny Dodge', 'The rogue ability of the same name.', 10]] },
};
/** The talents the character's archetypes add to the rogue's: [{ n, text, min?, feat? }]. */
const rogueArchTalents = () => Object.entries(ROGUE_ARCH_TALENTS).filter(([a]) => hasArch(a)).flatMap(([, x]) => [
  ...(x.feats || []).map(([n, feat, min]) => ({ n, feat, min, text: 'A feat you qualify for, in place of a rogue talent.' })), ...(x.own || []).map(([n, text, min]) => ({ n, text, min })), ...(x.from ? x.from() : [])]);
/** The feat such a talent gives: its name, a function giving what fits, or undefined. */
const rogueArchFeat = t => { const f = (rogueArchTalents().find(r => tkey(r.n) === tkey(t)) || {}).feat; return f && ALLOW[f] ? () => ALLOW[f] : f; };
