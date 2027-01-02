/* ---------- wild shape: the rules ----------
   What the druid's, the shifter's and a few archetypes' wild shape does to the numbers. The card is in 75-wild-shape-view.js.
   A form is worked out by running calc() once more with FORM set (inForm): the form's size, ability, natural armor, speed
   and attacks take the place of the body's (formEffects and the FORM lines in 30-calc.js, 31-speed.js and 19-race-body.js),
   so gear, feats and class features count as always. calc() itself never does this: only the card, the sheet and
   wildShapeCalc() (for the virtual table) ask for a form.
   Rules: Core Rulebook, Druid and Transmutation (Polymorph); Beast Shape I-III, Elemental Body I-IV, Plant Shape I-III,
   Vermin Shape II; Ultimate Wilderness, Shifter. Creatures: D.forms (forms.py). */
let FORM = null; // the form inForm works out; false: her own body, without the form that is always on
/** The form that counts now: the one being worked out, otherwise the one that is always on (a skinshaper's under the house rule, 37-skinshaper.js).
    It is read from the character each time, so every calc(), view and export agrees and nothing has to be switched on or put back. */
const formNow = () => FORM === null ? skinAlways() : FORM;

/** Size, ability and natural armor changes per kind of form: [{ ability: change }, natural armor]. Penalties are not size bonuses. */
const FORM_SIZE = {
  animal: { Diminutive: [{ Dex: 6, Str: -4 }, 1], Tiny: [{ Dex: 4, Str: -2 }, 1], Small: [{ Dex: 2 }, 1], Medium: [{ Str: 2 }, 2], Large: [{ Str: 4, Dex: -2 }, 4], Huge: [{ Str: 6, Dex: -4 }, 6] },
  vermin: { Tiny: [{ Dex: 4, Str: -2 }, 1], Small: [{ Dex: 2 }, 2], Medium: [{ Str: 2 }, 3], Large: [{ Str: 4, Dex: -2 }, 5] },
  plant: { Small: [{ Con: 2 }, 2], Medium: [{ Str: 2, Con: 2 }, 2], Large: [{ Str: 4, Con: 2 }, 4], Huge: [{ Str: 8, Dex: -2, Con: 4 }, 6] },
  air: { Small: [{ Dex: 2 }, 2], Medium: [{ Dex: 4 }, 3], Large: [{ Str: 2, Dex: 4 }, 4], Huge: [{ Str: 4, Dex: 6 }, 4] },
  earth: { Small: [{ Str: 2 }, 4], Medium: [{ Str: 4 }, 5], Large: [{ Str: 6, Dex: -2, Con: 2 }, 6], Huge: [{ Str: 8, Dex: -2, Con: 4 }, 6] },
  fire: { Small: [{ Dex: 2 }, 2], Medium: [{ Dex: 4 }, 3], Large: [{ Dex: 4, Con: 2 }, 4], Huge: [{ Dex: 6, Con: 4 }, 4] },
  water: { Small: [{ Con: 2 }, 4], Medium: [{ Con: 4 }, 5], Large: [{ Str: 2, Dex: -2, Con: 6 }, 6], Huge: [{ Str: 4, Dex: -2, Con: 8 }, 6] },
};
const ELEMENTS = ['air', 'earth', 'fire', 'water'], elementalKind = k => ELEMENTS.includes(k), formKind = k => elementalKind(k) ? 'elemental' : k;
/** The druid level each size opens at, and the spell a form works like from each level on. */
const FORM_AT = { animal: { Small: 4, Medium: 4, Tiny: 6, Large: 6, Diminutive: 8, Huge: 8 }, elemental: { Small: 6, Medium: 8, Large: 10, Huge: 12 }, plant: { Small: 8, Medium: 8, Large: 10, Huge: 12 } };
const FORM_SPELL = { animal: [[8, 3], [6, 2], [0, 1]], elemental: [[12, 4], [10, 3], [8, 2], [0, 1]], plant: [[12, 3], [10, 2], [0, 1]] };
const FORM_SPELL_NAME = { animal: 'Beast Shape', elemental: 'Elemental Body', plant: 'Plant Shape' };
/** What each spell lets a form keep: the fastest speeds, the best maneuverability and the abilities (words of the creature's own lines). */
const FORM_KEEPS = {
  animal: { 1: [{ climb: 30, fly: 30, swim: 30 }, 'average', []], 2: [{ climb: 60, fly: 60, swim: 60 }, 'good', ['grab', 'pounce', 'trip']],
    3: [{ burrow: 30, climb: 90, fly: 90, swim: 90 }, 'good', ['constrict', 'ferocity', 'grab', 'jet', 'poison', 'pounce', 'rake', 'trample', 'trip', 'web']] },
  plant: { 1: [{}, '', ['constrict', 'grab', 'poison']], 2: [{}, '', ['constrict', 'grab', 'poison']], 3: [{}, '', ['constrict', 'grab', 'poison', 'regeneration', 'trample']] },
};
const ELEMENT_GIVES = {
  air: e => ({ mv: { fly: e >= 4 ? 120 : 60 }, man: 'perfect', says: ['whirlwind'] }), earth: () => ({ mv: {}, says: ['earth glide'] }),
  fire: () => ({ mv: {}, says: ['burn', 'resist fire 20', 'vulnerability to cold'] }), water: e => ({ mv: { swim: e >= 4 ? 120 : 60 }, says: ['vortex', 'breathe water'] }),
};
/** Forms outside the druid's own list that some archetypes open (rule.more): the spell a form works like at each step. size: the changes per size;
    most, man: the fastest speeds and the best maneuverability; words: the abilities kept; senses: [word in the creature's senses, what you get];
    gives: what every form gives; giant: a humanoid shape, so gear stays on and weapons grow with you. rock: [range, dice]; rend: dice. */
const SENSES = (dark, ...more) => [['darkvision', `darkvision ${dark} ft.`], ['low-light vision', 'low-light vision'], ['scent', 'scent'], ...more];
const BEAST_WORDS = ['constrict', 'ferocity', 'grab', 'jet', 'poison', 'pounce', 'rake', 'trample', 'trip', 'web'], BEAST_4 = { most: { burrow: 60, climb: 90, fly: 120, swim: 120 }, man: 'good', words: ['breath weapon', 'rend', 'roar', 'spikes', ...BEAST_WORDS], senses: SENSES(90, ['blindsense', 'blindsense 60 ft.'], ['tremorsense', 'tremorsense 60 ft.']) };
const OOZE_GIVES = ['immune to poison, sneak attacks and critical hits'], GIANT_SIZES = v => ({ Large: v, Huge: v });
const FORM_STEP = {
  vermin1: { spell: 'Vermin Shape I', size: FORM_SIZE.vermin, most: { climb: 30, fly: 30, swim: 30 }, man: 'average', words: ['lunge'], senses: SENSES(60), gives: ['+2 on saves against mind-affecting effects'] },
  vermin2: { spell: 'Vermin Shape II', size: FORM_SIZE.vermin, most: { burrow: 30, climb: 60, fly: 60, swim: 60 }, man: 'good', words: ['blood drain', 'constrict', 'grab', 'lunge', 'poison', 'pull', 'trample', 'web'], senses: SENSES(60, ['tremorsense', 'tremorsense 30 ft.']), gives: ['+4 on saves against mind-affecting effects'] },
  verminAsBeast: Object.assign({ spell: 'Beast Shape IV', size: FORM_SIZE.animal }, BEAST_4),
  ooze1: { spell: 'Beast Shape III', size: { Small: [{ Dex: 4 }, 0], Medium: [{ Str: 4 }, 0] }, most: { burrow: 30, climb: 90, fly: 90, swim: 90 }, man: 'good', words: BEAST_WORDS, senses: SENSES(60, ['blindsense', 'blindsense 30 ft.']), gives: OOZE_GIVES },
  ooze2: Object.assign({ spell: 'Beast Shape IV', size: { Tiny: [{ Str: -2, Dex: 8 }, 0], Small: [{ Dex: 4 }, 0], Medium: [{ Str: 4 }, 0], Large: [{ Str: 6, Dex: -2, Con: 2 }, 0] }, gives: OOZE_GIVES }, BEAST_4),
  goliath: { spell: 'Alter Self, with the goliath druid\'s changes', size: GIANT_SIZES([{ Str: 4, Dex: -2 }, 1]), most: { swim: 30 }, words: [], senses: SENSES(60), giant: true, rock: [40, '1d8'] },
  giant1: { spell: 'Giant Form I', size: GIANT_SIZES([{ Str: 6, Dex: -2, Con: 4 }, 4]), most: {}, words: [], senses: SENSES(60).slice(0, 1), gives: ['low-light vision'], giant: true, rock: [60, '2d6'], rend: '2d6' },
  giant2: { spell: 'Giant Form II', size: GIANT_SIZES([{ Str: 8, Dex: -2, Con: 6 }, 6]), most: { swim: 60 }, words: [], senses: SENSES(60).slice(0, 1), gives: ['low-light vision'], giant: true, rock: [120, '2d10'], rend: '2d8', fx: ['speed enhancement +10'], immune: true },
};
/** Shapes with numbers of their own (rule.fixed), from a class level on. self: your own body with something added; grows: one size larger. */
const DRAGON_FORMS = (one, two, note) => [
  { at: one, n: 'Medium dragon', kind: 'dragon', size: 'Medium', spell: 'Form of the Dragon I', abil: { Str: 4, Con: 2 }, nat: 4, land: 40, mv: { fly: 60 }, man: 'poor', gives: ['darkvision 60 ft.', 'breath weapon (6d8, Reflex half, once per use)', 'resistance to one element by dragon kind', ...note], atk: [[1, 'bite', '1d8'], [2, 'claws', '1d6'], [2, 'wings', '1d4', 1]] },
  { at: two, n: 'Large dragon', kind: 'dragon', size: 'Large', spell: 'Form of the Dragon II', abil: { Str: 6, Con: 4 }, nat: 6, land: 40, mv: { fly: 90 }, man: 'poor', gives: ['darkvision 60 ft.', 'DR 5/magic', 'breath weapon (8d8, Reflex half, twice per use, 1d4 rounds apart)', 'resistance to one element by dragon kind', ...note], atk: [[1, 'bite', '2d6'], [2, 'claws', '1d8'], [2, 'wings', '1d6', 1], [1, 'tail slap', '1d8', 1]] }];
const DRAGON_SELF = { at: 4, n: 'Dragon-scaled self', kind: 'dragon-scaled', self: true, spell: 'Dragon Shape', abil: {}, nat: 1, mv: {}, gives: [], atk: [[1, 'bite', '1d6']] };
const NAGA_FORM = { at: 6, n: 'True naga', kind: 'naga', grows: true, spell: 'Naga Shape', abil: { Str: 4, Con: 4, Dex: -2 }, natEnh: 2, nat: 0, mv: {}, fx: ['speed enhancement +10'], gives: ['cast spells with only verbal components'], atk: [[1, 'bite', '1d6']] };
/** Fey Form I to IV (Ultimate Wilderness) by shifter level: a form per size, with your gear and weapons; what the creature itself adds is the player's to read. */
const FEY_SIZE = { Diminutive: { Dex: 8, Str: -4 }, Tiny: { Dex: 6, Str: -2 }, Small: { Dex: 2, Con: 2 }, Medium: { Str: 2, Con: 2 }, Large: { Str: 4, Con: 4, Dex: -2 }, Huge: { Str: 6, Con: 6, Dex: -4 } };
const FEY_AT = { Small: 4, Medium: 4, Tiny: 8, Large: 8, Diminutive: 10, Huge: 10 };
const FEY_GIVES = [[14, 'IV', 'burrow 60 ft., climb 90 ft., fly 120 ft. (good), swim 120 ft.', 'blindsight 30 ft., fast healing 5, DR 5/cold iron, spell resistance'], [10, 'III', 'burrow 60 ft., climb 90 ft., fly 90 ft. (good), swim 90 ft.', 'blindsense 60 ft., DR 5/cold iron, tremorsense 60 ft.'],
  [8, 'II', 'burrow 30 ft., climb 90 ft., fly 60 ft. (good), swim 60 ft.', 'blindsense 30 ft., DR 2/cold iron, scent'], [0, 'I', 'climb 30 ft., fly 30 ft. (average), swim 30 ft.', 'darkvision 60 ft., low-light vision, scent']];
const feyForms = n => { const [, tier, moves, more] = FEY_GIVES.find(([l]) => n >= l);
  return Object.entries(FEY_SIZE).map(([size, abil]) => ({ at: FEY_AT[size], n: `${size} fey`, kind: 'fey', size, spell: `Fey Form ${tier}`, abil, nat: 0, mv: {}, giant: true, atk: [], gives: [`the fey's own speeds, up to ${moves}`, `if the fey has them: ${more}`] })); };
/** Your own body changed by a class ability (rule.self): the switches of the Play screen that make the form, so both count the same rows. */
const ownForm = (n, ...states) => ({ at: 1, n, kind: 'own body', self: true, spell: '', states, abil: {}, nat: 0, mv: {}, gives: [], atk: [] });
const DINOSAUR = /saur|raptor|pteranodon|rhamphorhynchus|dimetrodon|dimorphodon|triceratops|deinonychus|compsognathus|quetzalcoatlus|troodon|iguanodon|archaeopteryx/i;
const flies = r => !!(r.mv || {}).fly, swims = r => !!(r.mv || {}).swim, animalNamed = re => r => r.k === 'animal' && re.test(r.n), prehistoric = r => r.k === 'animal' && (!!r.fam || DINOSAUR.test(r.n)), REPTILE = /snake|lizard|crocodile|caiman|viper|cobra|\basp\b|turtle|tortoise|tuatara|gecko|chameleon|megalania|archelon/i, OWN = (re, own = 2) => ({ from: 6, by: -2, own, is: typeof re === 'function' ? re : animalNamed(re) });
const NO_PLANT = ['animal', 'elemental'], NO_ELEMENT = ['animal', 'plant'], ANIMAL = ['animal'];
/** Druid archetypes. from: the druid level wild shape starts at; by: change to the effective druid level; own and is: the change for its own kind
    of form instead; kinds: the kinds it can take; tier: the best Beast Shape it reaches; at: its own levels per size; less: druid levels
    whose extra daily use it gives up; more: kinds of form of its own [{ k, at: druid level per size, step: [[druid level, FORM_STEP]] }], highest
    level first; fixed: shapes with their own numbers; says: what the player must check; none: its shapes follow rules of their own. */
const WILD_ARCH = {
  'Ape Shaman': OWN(/\bape\b|gorilla|monkey|baboon|gigantopithecus/i), 'Bat Shaman': OWN(/\bbat\b|flying fox/i), 'Bear Shaman': OWN(/\bbear\b/i), 'Boar Shaman': OWN(/boar|\bpig\b/i), 'Eagle Shaman': OWN(/eagle/i),
  'Lion Shaman': OWN(/lion|tiger(?! fish)|leopard|cheetah|\bcat\b|warcat|smilodon/i), 'Saurian Shaman': OWN(r => animalNamed(DINOSAUR)(r) || animalNamed(REPTILE)(r)),
  'Serpent Shaman': OWN(/snake|viper|cobra|\basp\b/i), 'Shark Shaman': OWN(/shark|helicoprion/i), 'Wolf Shaman': OWN(/wolf|\bdog\b|hound|jackal|\bfox\b/i), 'Dragon Shaman': { from: 6, by: -4, own: 0, is: animalNamed(/lizard|gecko|chameleon|megalania|tuatara/i) },
  'Aerie Protector': Object.assign(OWN(r => r.k === 'animal' && flies(r)), { faster: { at: 9, modes: ['climb', 'fly'], man: 1 } }), 'Sky Druid': { from: 6, by: 0, own: 1, is: flies }, 'Undine Adept': { from: 6, by: 0, own: 1, is: swims },
  'Aquatic Druid': { from: 6, by: -2 }, 'Arctic Druid': { from: 6, by: -2 }, 'Jungle Druid': { from: 6, by: -2 }, 'Plains Druid': { from: 6, by: -2 }, 'Reincarnated Druid': { from: 6, by: -2 }, 'River Druid': { from: 6, by: -2 }, 'Swamp Druid': { from: 6, by: -2 }, 'Urban Druid': { from: 8, by: -4 },
  'Cave Druid': { from: 6, by: -2, kinds: NO_PLANT, more: [{ k: 'ooze', at: { Small: 10, Medium: 10, Tiny: 12, Large: 12 }, step: [[12, 'ooze2'], [10, 'ooze1']] }] }, 'Desert Druid': { from: 6, by: -2, kinds: NO_PLANT, more: [{ k: 'vermin', at: { Small: 10, Medium: 10, Tiny: 12, Large: 12, Diminutive: 14, Huge: 14 }, step: [[10, 'verminAsBeast']] }] },
  'Mountain Druid': { from: 6, by: -2, kinds: NO_PLANT, more: [{ k: 'giant', at: { Large: 12, Huge: 16 }, step: [[16, 'giant2'], [12, 'giant1']] }] }, 'Rot Warden': { from: 6, by: -2, kinds: NO_ELEMENT }, 'Feyspeaker': { from: 6, by: -2, kinds: NO_ELEMENT },
  'Season Keeper': { from: 6, by: -2, own: 0, is: r => formKind(r.k) === 'plant', kinds: NO_ELEMENT, says: 'Plants only while your companion holds the spirit of summer. With the spirit of winter you can become an ice elemental instead, which the elemental body spells don\'t describe: ask your GM for its numbers.' },
  'Goliath Druid': { kinds: ANIMAL, only: prehistoric, more: [{ k: 'giant', at: { Large: 6, Huge: 14 }, step: [[14, 'giant2'], [12, 'giant1'], [6, 'goliath']] }],
    says: 'Animals: dinosaurs and megafauna only (the animals the Bestiaries file under those names; ask your GM about others, such as the mastodon or dire animals). From 6th level also Large giants, from 14th Huge ones.' }, 'Kraken Caller': { kinds: ANIMAL, only: r => !!r.sub, says: 'You can take animals with the aquatic or water subtype or that are amphibious.' },
  'Mantella': { kinds: NO_ELEMENT, keeps: 'poison' }, 'Progenitor': { kinds: NO_ELEMENT }, 'Toxicologist': { kinds: ANIMAL, more: [{ k: 'vermin', at: { Small: 8, Medium: 8, Tiny: 10, Large: 10 }, step: [[10, 'vermin2'], [8, 'vermin1']] }] }, 'Dinosaur Druid': { dino: 2 }, 'Ancient Guardian': { faster: { at: 3, modes: ['climb', 'fly', 'swim'] } },
  'Leshy Warden': { from: 6, usesBy: -2, kinds: ['plant'], at: { Small: 6, Medium: 6, Large: 8, Huge: 10 } }, 'Treesinger': { kinds: ['plant'], at: { Small: 4, Medium: 4, Large: 10, Huge: 12 } }, 'Tempest Tamer': { kinds: ['elemental'], only: r => r.k === 'air' || r.k === 'water', at: { Small: 4, Medium: 8, Large: 10, Huge: 12 } },
  'Wild Whisperer': { kinds: ANIMAL, tier: 1, less: [6, 8] }, 'Ashvawg Tamer': { less: [6] }, 'Pack Lord': { less: [6] }, 'Green Faith Initiate': { less: [6, 10] },
  'Draconic Druid': { kinds: [], fixed: [DRAGON_SELF, ...DRAGON_FORMS(10, 12, ['costs two uses of wild shape'])] }, 'Naga Aspirant': { kinds: ['animal', 'elemental', 'plant'], until: 6, fixed: [NAGA_FORM], says: 'From 6th level your wild shape is your true naga form only. Augmented Form choices (9th level and up) are not counted.' }, 'Fungal Pilgrim': { none: 'Your archetype has no wild shape: with the Plant domain you summon fungal creatures instead, with an animal companion the companion becomes a fungal creature.' },
};
const DRUID_ARCH = Object.keys(WILD_ARCH);
/** Other classes that use the druid's wild shape. lvl: the effective druid level; uses: times (or hours) a day. */
const WILD_OTHER = [
  { cls: 'Hunter', arch: 'Feral Hunter', from: 4, lvl: n => n, kinds: ANIMAL },
  { cls: 'Shifter', arch: 'Adaptive Shifter', from: 6, lvl: n => n, kinds: NO_ELEMENT, uses: n => `${Math.floor(n / 2)} hours` },
  { cls: 'Shifter', arch: 'Style Shifter', from: 6, lvl: n => n, kinds: NO_ELEMENT, uses: n => `${Math.floor(n / 3)} hours` },
  { cls: 'Shifter', arch: 'Verdant Shifter', from: 6, lvl: n => n, kinds: ['plant'], at: { Small: 6, Medium: 6, Large: 12, Huge: 18 }, uses: n => `${n} rounds` },
  { cls: 'Vigilante', arch: 'Avenging Beast', from: 5, lvl: n => n, kinds: ANIMAL, tier: 1, uses: n => Math.min(8, Math.floor((n - 3) / 2)), says: 'You take the shape of the animal on your mask.' },
  { cls: 'Warpriest', arch: 'Feral Champion', from: 7, lvl: n => n - 3, kinds: ANIMAL, uses: n => Math.min(4, Math.floor((n - 3) / 4)) },
  { cls: 'Skald', arch: 'Totemic Skald', from: 5, lvl: n => n - 1, kinds: ANIMAL, tier: 1, uses: n => n >= 17 ? 3 : n >= 11 ? 2 : 1, says: 'You take the shape of your totem animal.' },
  { cls: 'Skald', arch: 'Serpent Herald', from: 5, lvl: n => n - 1, kinds: ANIMAL, uses: () => 1, only: r => !!r.sub || DINOSAUR.test(r.n) || REPTILE.test(r.n), says: 'You can take the form of reptiles and aquatic animals only.' },
  { cls: 'Shifter', arch: 'Fiendflesh Shifter', self: true, from: 1, lvl: n => n, kinds: [], uses: n => `${n + 3} minutes`, fixed: n => n < 9 ? [ownForm('Fiendish aspect', 'Fiendish aspect')] : FIENDS.map(k => ownForm(`Fiendish aspect: ${k}`, 'Fiendish aspect', `Chimeric fiend: ${k}`)) },
  { cls: 'Shifter', arch: 'Swarm Shifter', self: true, from: 1, lvl: n => n, kinds: [], uses: n => `${n + 3} minutes`, fixed: n => n < 9 ? [ownForm('Vermin form', 'Vermin form')] : SWARM_FLOWS.map(k => ownForm(`Vermin form: ${k}`, 'Vermin form', `Swarm flow: ${k}`)) },
  { cls: 'Shifter', arch: 'Rageshaper', self: true, from: 1, lvl: n => n, kinds: [], uses: n => `${n} rounds`, fixed: n => DEVASTATING.filter(d => n >= d.at).map(d => ownForm(d.state, d.state)), says: 'Ending it takes a Will save, and you are fatigued afterwards. What you wear and hold does not grow.' },
  { cls: 'Shifter', arch: 'Oozemorph', self: true, from: 1, lvl: n => n, kinds: ANIMAL, at: { Small: 8, Medium: 8, Tiny: 15, Large: 15 }, more: [{ k: 'giant', at: { Large: 15 }, step: [[15, 'giant1']] }], attacks: MORPHIC, uses: n => Math.max(1, Math.floor(n / 2)), fixed: () => [ownForm('Ooze body', 'Ooze form')],
    says: 'The ooze body is your natural shape: no gear counts in it and it costs no use. A use turns you into a humanoid (the numbers on your sheet), from 8th level also into an animal, from 15th into a Large giant.' },
  { cls: 'Dragon Disciple', arch: '', title: 'Dragon form', from: 7, lvl: n => n, kinds: [], fixed: DRAGON_FORMS(7, 10, []), uses: n => n >= 10 ? '2 times' : '1 time', says: 'Your dragon form is a dragon of your bloodline\'s kind; it lasts 1 minute per level like the spell.' },
  { cls: 'Shifter', arch: 'Dragonblood Shifter', from: 9, lvl: n => n, kinds: [], fixed: DRAGON_FORMS(9, 14, []), uses: n => n >= 20 ? `${n} + Wis hours` : `${n >= 14 ? 2 * n : n} + Wis minutes` },
];
/** The major form of each shifter aspect (Ultimate Wilderness, Heroes of MathFinder World, Wilderness Origins): [size, what it gives from 4th, 8th, 15th level].
    Entries: "land 40", "fly 60 good"; attacks "2 claws 1d6 +grab" ("*" after the name: secondary); "up claws" Improved Natural Attack;
    "crit claws" one step of critical multiplier; "natural 2" more natural armor; "= Str racial +2" an effect; anything else is told as it is. Speeds and attacks the
    aspect doesn't list (a crocodile's walk, a dire lion's bite) are the animal's own. V: works like Vermin Shape II. */
const ASPECT_FORMS = {
  Bat: ['Large', 'land 30; fly 40 clumsy; bite 1d8; blindsense 10 ft.', 'fly 60 good; blindsense 20 ft.; Flyby Attack', 'fly 80 good; Hover'],
  Bear: ['Large', 'land 40; bite 1d8; 2 claws 1d6 +grab', 'up claws', 'crit claws; Awesome Blow'],
  Boar: ['Large', 'land 40; gore 1d8', 'up gore; powerful charge (gore +1d8)', '= hp +HD; Awesome Blow'],
  Bull: ['Large', 'land 40; gore 1d8; powerful charge (gore +1d8)', 'trample (gore damage + 1½ × Str)', 'gore 2d8; Awesome Blow'],
  Crocodile: ['Large', 'land 20; swim 30; bite 1d8 +grab; tail slap* 1d12', '+20 ft. land speed for 1 round, once a minute', 'up bite; knock a grappled foe prone'],
  Deinonychus: ['Medium', 'land 60; bite 1d8; 2 talons 1d8; pounce', '2 foreclaws* 1d4; = skill:Acrobatics racial +4', '= AC dodge +1; Spring Attack'],
  Dolphin: ['Large', 'land 0; swim 60; bite 1d8; blindsense 10 ft.; hold breath 6 × Con minutes', 'blindsense 20 ft.', 'swim 80; blindsense 60 ft.'],
  Dragonfly: ['Medium', 'land 20; fly 60 average; bite 2d6 +grab; darkvision 60 ft.', 'fly 60 good; Flyby Attack', 'fly 80 perfect; +4 to grapple for 1 round after a flying charge', 'V'],
  'Electric Eel': ['Small', 'land 5; swim 30; bite 1d6; tail* 1d6 +electricity, touch attack, no Str; resist electricity 5', 'resist electricity 10; = skill:Escape Artist racial +4', 'tail critical hit stuns for 1d4 rounds (Fort)'],
  Elephant: ['Large', 'land 40; gore 1d6; slam 1d8; = Str racial +2; natural 2', 'trample (shifter claw damage)', '= Str racial +4; natural 4; Improved Bull Rush'],
  Falcon: ['Small', 'land 30; fly 60 good; bite 1d4; 2 claws 1d3; = skill:Perception racial +4', 'darkvision 120 ft.; = skill:Perception racial +6', 'fly 90 perfect; blindsense 60 ft.'],
  Frog: ['Large', 'land 30; swim 30; bite 1d6 +grab; jumps count as running jumps', 'tongue - +grab, reach 15 ft.', 'swim 60; tongue claw +grab, reach 30 ft.'],
  'Giant Wasp': ['Large', 'land 20; fly 40 clumsy; sting 1d8; vermin and swarms leave you alone', 'fly 60 average; poison sting (3 + Wis a day, Fort, 1d3 Dex)', 'fly 80 good; control a mindless swarm', 'V'],
  Horse: ['Large', 'land 50; 2 hooves 1d4; Ride-By Attack', 'move through threatened squares freely; trample (shifter claw damage)', 'Improved Overrun'],
  Lion: ['Large', 'land 40; bite 1d8; 2 claws 1d6; mighty roar (1 a day per 2 levels)', 'a teamwork feat you can share', 'you count as flanking for allies; Swap Places'],
  Lizard: ['Large', 'land 40; bite 1d8 +grab; tail* 1d6 +trip', 'land 60; climb 30', 'up bite; up tail; tail reach 10 ft.'],
  Mantis: ['Large', 'land 30; 2 claws 1d6 +grab; darkvision 60 ft.; = init racial +2', 'always act in the surprise round', 'roll initiative three times', 'V'],
  Monkey: ['Large', 'land 30; climb 30; bite 1d6; 2 claws 1d6; hands work normally', 'climb 50; tail holds things', 'rend (shifter claw damage + 1½ × Str)'],
  Mouse: ['Tiny', 'land 30; climb 20; swim 20; bite 1d4; Dex for Climb and Swim', 'climb 40; swim 40', 'no attacks of opportunity for moving through or into spaces'],
  Octopus: ['Small', 'land 20; swim 30; bite 1d3; tentacles* - +grab; aquatic; Multiattack', 'jet 200 ft.', 'ink cloud; tentacles* claw +grab'],
  Owl: ['Medium', 'land 30; fly 60 average; 2 talons 1d6; darkvision 60 ft.; = skill:Stealth racial +2', 'Flyby Attack; darkvision 120 ft.', 'can be Large; Snatch'],
  Peafowl: ['Small', 'land 20; fly 40 clumsy; 2 talons 1d3; = skill:Stealth racial +4; captivating dance (Will or stunned 1 round)', 'captivating dance (Will or stunned 2 rounds)', 'captivating dance (Will or stunned 4 rounds)'],
  Scorpion: ['Large', 'land 50; 2 claws 1d6 +grab; sting* 1d6; darkvision 60 ft.; tremorsense 10 ft.', 'tremorsense 20 ft.; = skill:Climb racial +4; = skill:Perception racial +4', 'poison sting on attacks of opportunity and grapples (Fort, 1d3 Str)', 'V'],
  Snake: ['Large', 'land 30; climb 30; swim 30; bite 2d6; Combat Reflexes', '= skill:Acrobatics racial +4; = skill:Stealth racial +4', 'poison bite on attacks of opportunity (Fort, 1d3 Con)'],
  'Snapping Turtle': ['Large', 'land 20; swim 20; bite 1d8', '+Wis to CMD against bull rush, drag, overrun, reposition and trip', 'DR 5/silver'],
  Spider: ['Medium', 'land 30; climb 30; bite 1d6; web; darkvision 60 ft.; tremorsense 10 ft.', '= skill:Perception racial +4; tremorsense 20 ft.', 'up bite; tremorsense 30 ft.', 'V'],
  Stag: ['Large', 'land 50; gore 1d6; 2 hooves 1d4', '+4 racial on Acrobatics to jump', 'up gore; Awesome Blow'],
  Tiger: ['Large', 'land 40; bite 2d6 +grab; 2 claws 2d4 +grab; pounce', '= skill:Stealth racial +4', 'rake (claw damage)'],
  Wolf: ['Large', 'land 50; bite 1d8 +trip', 'scent 40 ft.; +4 racial on Survival to track by scent', 'up bite'],
  Wolverine: ['Large', 'land 30; climb 10; bite 1d6; 2 claws 1d8; rage after taking damage (1 round a day per level)', 'two rage powers', 'no fatigue after the rage'],
};

/** The elementalist shifter's aspects: the Medium elemental, with only what the aspect lists (no ability or natural armor change). */
const ELEMENT_ASPECTS = {
  Air: ['Medium', 'land 0; fly 60 average; slam 1d6; airborne creatures take -1 to hit and damage you', 'fly 100 perfect; whirlwind (1 round per 2 levels)', 'up slam', 'E'],
  Earth: ['Medium', 'land 20; burrow 10; slam 1d8; +1 to hit and damage when you both touch the ground, -4 against airborne or waterborne targets', 'burrow 20; earth glide', 'up slam', 'E'],
  Fire: ['Medium', 'land 50; slam 1d6 +burn; immune to fire; vulnerable to cold', 'up slam', 'burn deals double slam damage', 'E'],
  Water: ['Medium', 'land 20; swim 60; slam 1d8; +1 to hit and damage when you both touch water, -4 against targets on the ground', 'swim 90; touch puts out fires (dispel magic on magical ones)', 'up slam; vortex (1 round per 2 levels)', 'E'],
};
const majorForm = aspect => ASPECT_FORMS[aspect] || ELEMENT_ASPECTS[aspect];
const NO_SCENT = new Set(['Crocodile', 'Dolphin', 'Electric Eel', 'Falcon', 'Octopus', 'Peafowl']);

/** Levels a green faith acolyte's wild link adds to the effective druid level of wild shape. */
const wildLink = () => WILD_LINK_AT.filter(l => l <= levelsIn('Green Faith Acolyte', C.level)).length, WILD_LINK_AT = [2, 4, 6, 8, 9, 10];
/** How the character uses wild shape: { cls, n, kind: 'druid' | 'shifter', rows, uses, says } or { none: why }; null without the class feature. */
function wildSource() {
  const link = wildLink();
  for (const r of WILD_OTHER) { const n = levelsIn(r.cls, C.level); if (n >= r.from && (!r.arch || hasArch(r.arch))) { const more = r.cls === 'Shifter' ? 0 : link; return { cls: r.cls, n, kind: 'druid', rule: Object.assign({}, r, { fixed: typeof r.fixed === 'function' ? r.fixed(n) : r.fixed }), uses: r.uses ? r.uses(n + more) : druidShapes(n, {}, more), says: [r.says].filter(Boolean), base: r.lvl(n) + more }; } }
  const skin = skinSource(); if (skin) return skin; // 37-skinshaper.js
  const d = levelsIn('Druid', C.level);
  if (d) {
    const own = C.archetypes.filter(a => DRUID_ARCH.includes(a)).map(a => WILD_ARCH[a]), rule = Object.assign({}, ...own, { less: own.flatMap(r => r.less || []) });
    if (rule.none) return { cls: 'Druid', none: rule.none };
    if (!own.length && replacedBy('wild shape')) return null;
    if (d >= (rule.from || 4)) return { cls: 'Druid', n: d, kind: 'druid', rule, uses: druidShapes(d, rule, link), says: own.map(r => r.says).filter(Boolean), base: d + (rule.by || 0) + link };
  }
  const s = levelsIn('Shifter', C.level), later = WILD_OTHER.find(r => r.cls === 'Shifter' && hasArch(r.arch));
  if (s >= 4 && later) return { cls: 'Shifter', none: `Your archetype changes shape from ${ordinalOf(later.from)} level.` };
  if (s >= 4) return { cls: 'Shifter', n: s, kind: 'shifter', says: hasArch('Feyform Shifter') ? ['A fey form lasts 1 minute for each hour of wild shape you spend. Read the fey for what it adds, and tell your GM which one it is.'] : [], rule: hasArch('Feyform Shifter') ? { fixed: feyForms(s) } : {}, base: s };
  const other = vmcWild(); if (other) return other; // 66-variant-multiclass.js
  return link >= 4 ? { cls: 'Green Faith Acolyte', n: link, kind: 'druid', rule: {}, uses: druidShapes(link, {}), says: ['Wild link gives you the wild shape of a druid of that level.'], base: link } : null;
}
/** A druid's uses a day: a number, or 'at will'. more: levels of other classes that add to it. */
function druidShapes(n, rule, more = 0) {
  const e = n + more + (rule.usesBy || rule.by || 0); if (n < (rule.from || 4)) return 0;
  return e >= 20 ? 'at will' : Math.max(1, Math.min(8, Math.floor(e / 2) - 1) - (rule.less || []).filter(l => l <= n).length);
}
const druidWildUses = () => { const w = wildSource(); return w && w.cls === 'Druid' ? w.uses : 0; };
/** The archetype's own kind of form a creature falls under, once its level is there. */
const moreFor = (w, r) => (w.rule.more || []).find(m => m.k === r.k && w.n >= (m.at[r.size] || 99));
/** The effective druid level for one creature: the shamans count two levels more for their own animal. */
const wildLevel = (w, r) => w.base + (w.rule.is && w.rule.is(r) ? w.rule.own - (w.rule.by || 0) : 0);
/** Every form the character can take: [{ n, rec }] with the creature, { n, aspect } for a shifter, { n, fixed } for a shape with its own numbers. */
function wildForms(w = wildSource()) {
  if (!w || w.none) return [];
  const fixed = (w.rule.fixed || []).filter(f => w.n >= f.at).map(f => ({ n: f.n, fixed: f }));
  if (w.kind === 'shifter') return [...new Set(pickedFor('Shifter', 'aspect', w.n))].filter(majorForm).map(n => ({ n, aspect: n })).concat(fixed);
  const kinds = w.rule.until && w.n >= w.rule.until ? [] : w.rule.kinds || ['animal', 'elemental', 'plant'];
  return fixed.concat(D.forms.filter(r => { if (moreFor(w, r)) return true; const k = formKind(r.k); return kinds.includes(k) && wildLevel(w, r) >= ((w.rule.at || FORM_AT[k])[r.size] || 99) && !(w.rule.tier === 1 && !/Small|Medium/.test(r.size)) && !(w.rule.only && !w.rule.only(r)); }).map(rec => ({ n: rec.n, rec })));
}
const formSizeKind = f => f.rec ? [f.rec.size, f.rec.k] : f.fixed ? [f.fixed.size || '', f.fixed.kind] : ['', ''];
const singular = n => n === 'hooves' ? 'hoof' : n.replace(/s$/, ''), MAN_STEPS = ['clumsy', 'poor', 'average', 'good', 'perfect'];
const worseMan = (a, b) => !b || MAN_STEPS.indexOf(a) <= MAN_STEPS.indexOf(b) ? a : b;
/** A shape with its own numbers. */
function fixedForm(x) {
  const own = raceSizeName() || 'Medium', f = { n: x.n, size: x.grows ? SIZE_ORDER[SIZE_ORDER.indexOf(own) + 1] : x.size || own, kind: x.kind, spell: x.spell, abil: Object.assign({}, x.abil), nat: x.nat, natEnh: x.natEnh || 0, self: !!x.self, giant: !!x.giant, states: x.states || [], land: x.land, mv: Object.assign({}, x.mv), man: x.man || '', gives: [...x.gives], lost: [], fx: [...(x.fx || [])], monk: x.monk || 0, skin: x.skin, own: !!x.own };
  f.atk = x.atk.map(([count, name, dice, secondary]) => ({ count, name, dice: x.self && own === 'Small' ? '1d4' : dice, secondary: !!secondary, crit: '', extra: '' })); return f;
}
const splitWords = t => (t || '').split(/,\s*(?![^(]*\))/).filter(x => x && !/see table/.test(x)), bareWord = t => t.replace(/\s*\([^)]*\)/, '');
/** The form's attacks: what an attack adds stays only when the spell keeps it. */
const keptAttacks = (r, kept, lost) => r.atk.map(([count, name, dice, secondary, extra, crit]) => ({ count, name, dice, secondary: !!secondary, crit, extra: extra.split(/, | and /).filter(x => { const keep = kept(x); if (x && !keep) lost.push(x); return x && keep; }).join(' and ') }));
/** A creature of a kind the archetype opens (FORM_STEP). */
function stepForm(w, r, more) {
  const s = FORM_STEP[more.step.find(([l]) => w.n >= l)[1]], [abil, nat] = s.size[r.size], has = x => s.words.some(k => lc(x).startsWith(k));
  const f = { n: r.n, size: r.size, kind: r.k, spell: s.spell, abil: Object.assign({}, abil), nat, giant: !!s.giant, land: r.land, mv: {}, man: '', gives: [...(s.gives || [])], lost: [], fx: [...(s.fx || [])], atk: [] };
  for (const [m, ft] of Object.entries(r.mv || {})) if (s.most[m]) f.mv[m] = s.giant ? s.most[m] : Math.min(ft, s.most[m]); else f.lost.push(`${m} speed`);
  if (f.mv.fly) f.man = worseMan(r.man || 'average', s.man);
  for (const [word, gives] of s.senses) if ((r.sn || '').includes(word) && !f.gives.includes(gives)) f.gives.push(gives);
  if (r.weak) f.gives.push(r.weak);
  const rocks = s.rock && /rock throwing/.test(r.sa || ''), rend = s.rend && /\brend\b/.test(r.sa || '');
  for (const x of splitWords(r.sa)) if (!(rocks && /rock throwing/.test(x)) && !(rend && /^rend/.test(x))) (has(x) ? f.gives : f.lost).push(bareWord(x));
  if (rend) f.gives.push(`rend (${s.rend})`);
  if (s.rend && r.regen) f.gives.push(`regeneration 5 (${r.regen})`);
  if (s.rend && r.catch) f.gives.push('rock catching');
  if (s.rend) for (const e of new Set([...(r.imm || []), ...(r.res || [])])) f.gives.push(s.immune && (r.imm || []).includes(e) ? `immune to ${e}` : `resist ${e} ${s.immune ? 'as the giant' : 20}`);
  if (s.giant && r.sub && !s.rend) f.gives.push('aquatic and amphibious');
  if (rocks) f.rock = s.rock;
  f.atk = keptAttacks(r, has, f.lost); f.lost = [...new Set(f.lost)]; return f;
}
/** A creature as a form for this character. */
function creatureForm(w, r) {
  const more = moreFor(w, r); if (more) return stepForm(w, r, more);
  const k = formKind(r.k), lvl = wildLevel(w, r), at = w.rule.at, sizes = k === 'elemental' ? ['Small', 'Medium', 'Large', 'Huge'] : ['Small', 'Large', 'Huge'];
  const tier = w.rule.tier || (at ? sizes.filter(s => lvl >= at[s]).length : FORM_SPELL[k].find(([l]) => lvl >= l)[1]);
  const [abil, nat] = FORM_SIZE[r.k][r.size], f = { n: r.n, size: r.size, kind: r.k, spell: `${FORM_SPELL_NAME[k]} ${['', 'I', 'II', 'III', 'IV'][tier]}`, abil: Object.assign({}, abil), nat, land: r.land, mv: {}, man: '', gives: [], lost: [], fx: [], atk: [] };
  let keeps = [];
  if (k === 'elemental') { const g = ELEMENT_GIVES[r.k](tier); f.mv = Object.assign({}, g.mv); f.man = g.man || ''; f.gives.push('darkvision 60 ft.', ...g.says, ...(tier >= 3 ? ['immune to bleed, critical hits and sneak attacks'] : []), ...(tier >= 4 ? ['DR 5/—'] : [])); }
  else {
    const [most, man, words] = FORM_KEEPS[k][tier]; keeps = [...words, ...(w.rule.keeps ? [w.rule.keeps] : [])];
    for (const [m, ft] of Object.entries(r.mv || {})) if (most[m]) f.mv[m] = Math.min(ft, most[m]); else f.lost.push(`${m} speed`);
    if (f.mv.fly) f.man = worseMan(r.man || 'average', man);
    f.gives.push(...['darkvision', 'low-light vision', 'scent', ...(k === 'animal' && tier >= 3 ? ['blindsense'] : [])].filter(s => (k === 'animal' || s !== 'scent') && (r.sn || '').includes(s)).map(s => s === 'darkvision' ? 'darkvision 60 ft.' : s === 'blindsense' ? 'blindsense 30 ft.' : s));
    if (r.weak && k === 'plant') f.gives.push(r.weak);
    for (const s of splitWords(r.sa)) (keeps.some(x => lc(s).startsWith(x)) ? f.gives : f.lost).push(bareWord(s));
  }
  if (w.rule.dino && DINOSAUR.test(r.n)) f.abil.Con = (f.abil.Con || 0) + w.rule.dino;
  const q = w.rule.faster; if (q && w.n >= q.at) { for (const m of q.modes) if (f.mv[m]) f.mv[m] += 10; if (q.man && f.man) f.man = MAN_STEPS[Math.min(4, MAN_STEPS.indexOf(f.man) + q.man)]; }
  f.atk = keptAttacks(r, x => k === 'elemental' || keeps.includes(x), f.lost);
  f.lost = [...new Set(f.lost)]; return f;
}
/** A shifter aspect's major form at shifter level n. */
function aspectForm(w, aspect) {
  const [size, a4, a8, a15, mark] = majorForm(aspect), vermin = mark === 'V', element = mark === 'E', hybrid = hasArch('Weretouched'), kind = element ? lc(aspect) : vermin ? 'vermin' : 'animal', n = w.n;
  const [abil, nat] = element ? [{}, 0] : hybrid ? [{ Str: 2 }, 2] : FORM_SIZE[kind][size];
  const f = { n: aspect + (hybrid ? ' hybrid' : ''), size: hybrid ? sizeNameNow() || 'Medium' : size, kind, spell: element ? 'Elemental Body I, only what the aspect lists' : vermin ? 'Vermin Shape II' : 'Beast Shape II', abil: Object.assign({}, abil), nat, land: 0, mv: {}, man: '', gives: mark || aspect === 'Bat' || aspect === 'Owl' ? [] : NO_SCENT.has(aspect) ? ['low-light vision'] : ['low-light vision', 'scent'], lost: [], fx: [], atk: [] };
  const claw = diceAt(clawDice(n), sizeNameNow()), find = k => f.atk.find(a => singular(a.name) === singular(k)), fx = new Map();
  for (const step of [a4, n >= 8 && a8, n >= 15 && a15].filter(Boolean)) for (const x of step.split('; ')) {
    let m;
    if ((m = /^(land|burrow|climb|swim|fly) (\d+)(?: (\w+))?$/.exec(x))) { if (m[1] === 'land') f.land = +m[2]; else f.mv[m[1]] = +m[2]; if (m[3]) f.man = m[3]; }
    else if ((m = /^= (\S+(?: \S+)*?) ([+][\w]+)$/.exec(x))) fx.set(m[1], `${m[1]} ${m[2].replace('HD', C.level)}`);
    else if ((m = /^natural (\d)$/.exec(x))) f.nat = nat + +m[1];
    else if ((m = /^up (\w+)$/.exec(x))) { const a = find(m[1]); if (a) a.dice = DIE_UP[a.dice] || a.dice; }
    else if ((m = /^crit (\w+)$/.exec(x))) { const a = find(m[1]); if (a) a.multi = 1; }
    else if ((m = /^(\d )?([a-z]+(?: slap)?)(\*?) (\d+d\d+|-|claw)(?: \+(.*))?$/.exec(x))) { const a = { count: +(m[1] || 1), name: m[2], secondary: !!m[3], dice: m[4] === '-' ? '' : m[4] === 'claw' ? claw : m[4], extra: m[5] || '', crit: '', noStr: /no Str/.test(m[5] || ''), claw: !element && m[2] !== 'foreclaws' }, was = find(m[2]); if (was) Object.assign(was, a); else f.atk.push(a); }
    else { const head = /^(blindsense|darkvision|tremorsense|resist electricity|captivating dance|scent)\b/.exec(x), i = head ? f.gives.findIndex(g => g.startsWith(head[1])) : -1; if (i >= 0) f.gives[i] = x; else f.gives.push(x); }
  }
  f.fx = [...fx.values()];
  // shifter claws: the form's claws (or up to two of its other attacks) deal at least the claws' damage; from 17th level every critical is x3
  let left = 2; const own = f.atk.filter(a => /^claws?$/.test(a.name)); for (const a of own.length ? own : [...f.atk].filter(x => x.claw && x.dice && !x.noStr).sort((x, y) => dieAvg(x.dice) - dieAvg(y.dice))) if (a.count <= left && a.dice && dieAvg(claw) > dieAvg(a.dice)) { a.dice = claw; left -= a.count; }
  if (n >= 17) for (const a of f.atk) a.crit = 'x3';
  f.fury = n >= 6 ? n >= 16 ? 4 : n >= 11 ? 3 : 2 : 0; return f;
}
function wildForm(w, f) {
  const form = f.fixed ? fixedForm(f.fixed) : f.aspect ? aspectForm(w, f.aspect) : creatureForm(w, f.rec), more = f.rec && w.rule.attacks ? w.rule.attacks(w.n) - form.atk.filter(a => a.dice).reduce((t, a) => t + a.count, 0) : 0;
  form.states = form.states || [];
  if (more > 0) form.atk.push({ count: more, name: 'morphic weapon', dice: '1d6', secondary: false, crit: '', extra: '' }); // the oozemorph fills up to its own number of attacks
  return form;
}

/** The numbers of the whole character in a form: what calc() gives with the form's body. */
function inForm(form) { const was = FORM; FORM = form; try { return calc(); } finally { FORM = was; } }
/** Whether armor and shield melt into the form. They stay on in a giant's shape (the polymorph rules name animals, dragons, elementals,
    magical beasts, plants and vermin) and in your own body. */
const formMelds = (form = formNow()) => !!form && !form.giant && !form.self;
/** The effects in a form. Armor and shields that melt into the form count for nothing, unless they are wild. */
function formEffects(E, FORM) {
  if (FORM.self) return FORM.nat ? [...E, { t: 'ac', type: 'natural', own: true, v: FORM.nat, src: `Wild shape (${FORM.n})` }] : E;
  const wild = e => /\bwild\b(?! ?shape)/i.test(e.src || '') && /^Gear: /.test(e.src), src = FORM.own ? FORM.n : `Wild shape (${FORM.n})`;
  const melds = formMelds(FORM), out = E.filter(e => !((melds && ((e.t === 'ac' && ['armor', 'shield'].includes(e.type) && /^(Gear|Feat): /.test(e.src || '') && !wild(e)) || ['maxdex', 'acp', 'asf'].includes(e.t))) || (e.t === 'ac' && e.type === 'natural' && !FORM.natEnh && !FORM.own && /^Race: /.test(e.src || '')) || !FORM.own && e.t.startsWith('speed:') && /^Race: /.test(e.src || '') || (/^Size: /.test(e.src || '') && e.t.startsWith('skill:'))));
  for (const [a, v] of Object.entries(FORM.abil)) out.push({ t: a, type: v < 0 ? 'untyped' : FORM.kind === 'plant' && FORM.size === 'Medium' && a === 'Con' ? 'enhancement' : 'size', v, src });
  if (FORM.nat) out.push({ t: 'ac', type: 'natural', v: FORM.nat, src }); if (FORM.natEnh) out.push({ t: 'ac', type: 'natural', enh: true, v: FORM.natEnh, src });
  out.push(...parseEffects(sizeEffectsFor(FORM.size, false).join('; '), 'Size: ' + FORM.size), ...parseEffects(FORM.fx.join('; '), src));
  for (const [m, ft] of Object.entries(FORM.mv)) out.push({ t: 'speed:' + m, set: ft, src });
  return out;
}
/** The form's attacks as rows for the Attacks table (attackRows, 30-calc.js). In a giant's shape or your own body your weapons come first. */
const formKeepsWeapons = form => form.giant || form.self;
function formAttacks(M, FORM) {
  const total = FORM.atk.filter(a => a.dice).reduce((t, a) => t + a.count, 0), enh = amuletOfFists();
  const rows = FORM.atk.map(a => { const base = r20Cap(singular(a.name)), dice = featParamFor('Improved Natural Attack', base) ? DIE_UP[a.dice] || a.dice : a.dice;
    return { weapon: r20Cap(a.name) + (a.count > 1 ? ` (${a.count})` : ''), base, cls: 'Wild shape', hand: a.secondary ? 'nat2' : 'nat1', natural: a.secondary ? 'secondary' : 'primary', only: total === 1, abil: hasFeat('Weapon Finesse') && M.Dex > M.Str ? 'Dex' : 'Str', dmgAbil: a.noStr || !dice ? 'none' : 'Str',
      enh, dmg: dice || '0', crit: a.crit || 'x2', mods: a.multi ? [{ src: 'Aspect', multi: a.multi }] : [], note: [a.extra && 'plus ' + a.extra, formKeepsWeapons(FORM) && 'with a weapon attack: −5 and half Str'].filter(Boolean).join(', '), count: a.count }; });
  if (FORM.monk && !monkLevels() && !(FORM.own && C.attacks.some(a => isUnarmed({ a })))) rows.unshift(Object.assign({ note: 'lethal or nonlethal' }, unarmedRow('Wild shape', M)));
  if (FORM.rock) rows.push({ weapon: 'Rock', base: 'Rock', cls: 'Wild shape', hand: 'one', abil: 'Dex', dmgAbil: 'Str', mult: 1.5, dmg: FORM.rock[1], crit: 'x2', note: `range ${FORM.rock[0]} ft.`, mods: [{ src: 'Rock throwing', atk: 1 }] });
  if (FORM.fury && rows.length) { const best = rows.filter(r => r.natural === 'primary').sort((a, b) => dieAvg(b.dmg) - dieAvg(a.dmg))[0]; if (best) rows.push(Object.assign({}, best, { weapon: `Shifter's fury (${lc(best.base)})`, only: false, count: 1, its: [0, -5, -10, -15].slice(0, FORM.fury), note: 'instead of the attacks above' })); }
  return rows;
}
/** Average damage of a full attack in a form if everything hits: only to put the likely best forms first. */
function formPower(w, f, str) {
  const form = wildForm(w, f), s = str + Math.trunc((form.abil.Str || 0) / 2), hit = form.atk.filter(a => a.dice), one = hit.reduce((t, a) => t + a.count, 0) === 1;
  return hit.reduce((t, a) => t + a.count * (dieAvg(a.dice) + (s > 0 ? Math.floor(s * (one ? 1.5 : a.secondary ? 0.5 : 1)) : s)) * (a.secondary ? 0.75 : 1), 0) * (form.gives.includes('pounce') ? 1.25 : 1) * (form.land >= 20 || form.mv.fly ? 1 : 0.4);
}
/** Of the forms the guide gives its most stars, the one with the strongest attacks. */
function guideBest(R, w, list) {
  if (plainMode() || w.kind === 'shifter') return null;
  const rated = guideForms().map(([n, v]) => [list.find(x => x.n === formNamed(n, list)), v.rating]).filter(x => x[0]);
  return rated.length ? wildBest(R, w, rated.filter(x => x[1] === rated[0][1]).map(x => x[0]), 1)[0] : null;
}
/** The chosen form, else the guide's best, else the one with the strongest attacks: { w, list, f, form, chosen } or null. */
function wildChoice(R) {
  const w = wildSource(), list = wildForms(w); if (!list.length) return null;
  const f = list.find(x => lc(x.n) === lc(C.wildForm)) || guideBest(R, w, list) || wildBest(R, w, list, 1)[0]; return { w, list, f, form: wildForm(w, f), chosen: lc(f.n) === lc(C.wildForm) };
}
/** The forms with the strongest attacks, from the first Bestiary when it has any the character can take. */
const wildBest = (R, w, all, k) => { const core = all.filter(f => f.rec && f.rec.core), list = core.length ? core : all, str = R.mod.Str, p = new Map(list.map(f => [f, formPower(w, f, str)])); return [...list].sort((a, b) => p.get(b) - p.get(a)).slice(0, k); };
/** The whole character in the chosen form, for the virtual table: { form, R } or null. */
function wildShapeCalc(R = calc()) { const c = wildChoice(R); return c ? { form: c.form, R: inForm(c.form) } : null; }
