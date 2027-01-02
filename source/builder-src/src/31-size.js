/* ---------- size categories ----------
   Everything that follows from being Tiny, Large and so on, in one place (Core Rulebook, tables 6-5, 6-8, 7-4 and 8-4; the
   damage dice chart of its FAQ; Magic, Polymorph). What a size adds to attacks, AC and maneuvers is SIZES (00-core.js), to
   Stealth and Fly FLY_SIZE (15-race-rules.js).

     raceSizeName()   the size the character was made with (19-race-points.js)
     sizeNameNow()    the same, or that of the form it is in (30-calc.js)
     gearMadeFor()    the size its armor and weapons were bought for
     grownSize()      its body at the table, with what makes it grow or shrink for a while (GROW_STATES, buffs)
     weaponSize()     the weapons in its hands at the table: they don't grow with every ability

   A class ability that makes its user bigger: one row in GROW_STATES, and growFx(steps) among its effects. */
const SIZE_ORDER = ['Fine', 'Diminutive', 'Tiny', 'Small', 'Medium', 'Large', 'Huge', 'Gargantuan', 'Colossal'];
const sizeIdx = s => SIZE_ORDER.indexOf(s || 'Medium');
/** A size k steps up or down; it stops at Fine and Colossal. */
const sizeShift = (s, k) => SIZE_ORDER[Math.max(0, Math.min(SIZE_ORDER.length - 1, sizeIdx(s) + k))];
const isTinyOrLess = s => sizeIdx(s) <= sizeIdx('Tiny');

/* ----- growing and shrinking for a while ----- */
const DEVASTATING = [{ at: 1, up: 1, state: 'Devastating form' }, { at: 10, up: 2, state: 'Devastating form, two sizes larger' }, { at: 20, up: 3, state: 'Devastating form, three sizes larger' }];
/** Class abilities that change the size. gear: what is worn and held grows too (they work as enlarge person); when: what else has to be true. */
const GROW_STATES = [
  { state: 'Demonic bulk (one size larger)', up: 1, gear: true }, { state: 'Titanic rage', up: 1, gear: true }, { state: 'Unbound rage', up: 1, gear: true }, { state: 'Paragon of battle (Large)', up: 1, gear: true },
  { state: 'Giant Form', up: 1, gear: true }, { state: 'Physical mutation', up: 1, gear: true, when: () => pickedFor('Psychic', 'amp').includes('Enlarged Body') },
  { state: 'Vermin form', up: 1 }, { state: () => inIdentity, up: 1, when: () => hasArch('Brute') }, { state: 'Kinetic form: Large', up: 1 }, { state: 'Kinetic form: Huge', up: 2 }, ...DEVASTATING,
];
const growStates = () => GROW_STATES.filter(g => tableState(typeof g.state === 'function' ? g.state() : g.state) && (!g.when || g.when()));
const sizeUp = k => sizeShift(sizeNameNow(), k);
/** Two things that enlarge don't add up, nor do two that shrink; one of each does. */
const sizeChanged = states => sizeUp(Math.max(0, buffGrow(1), ...states.map(g => g.up)) + buffGrow(-1)); // buffs: 38-buffs.js
const grownSize = () => sizeChanged(growStates()), weaponSize = () => sizeChanged(growStates().filter(g => g.gear));
/** What k size steps change on the numbers, without the ability scores. */
function growFx(k) {
  const was = sizeNameNow(), now = sizeUp(k), [hit, man] = SIZES[now].map((v, i) => v - SIZES[was][i]), fly = (FLY_SIZE[now] || 0) - (FLY_SIZE[was] || 0);
  return `attack size ${sgn(hit)}; ac size ${sgn(hit)}; cmb growth ${sgn(man - hit)}; cmd growth ${sgn(man)}; skill:Stealth growth ${sgn(2 * fly)}; skill:Fly growth ${sgn(fly)}`; // what changes attack rolls counts for CMB too, so CMB gets that back
}

/* ----- damage dice ----- */
const DICE_CHART = '1 1d2 1d3 1d4 1d6 1d8 1d10 2d6 2d8 3d6 3d8 4d6 4d8 6d6 6d8 8d6 8d8 12d6 12d8 16d6'.split(' ');
const CHART_AS = { '2d4': '1d8', '3d4': '2d6', '1d12': '2d6', '2d12': '4d6' }, TWO_D10 = { '1': '4d8', '-1': '2d8' };
/** Where dice stand on the chart; other numbers of d6 and d8 count as the next ones the FAQ names. -1: nowhere. */
function chartIdx(d) {
  const i = DICE_CHART.indexOf(CHART_AS[d] || d), m = /^(\d+)d([68])$/.exec(d); if (i >= 0 || !m) return i;
  const counts = DICE_CHART.filter(x => x.endsWith('d' + m[2])).map(x => parseInt(x)), n = m[2] === '6' ? Math.max(...counts.filter(x => x < m[1])) : Math.min(...counts.filter(x => x > m[1]));
  return DICE_CHART.indexOf(`${n}d${m[2] === '6' ? 8 : 6}`);
}
function dieStep(d, size, way) {
  if (d === '2d10') return TWO_D10[way]; const i = chartIdx(d); if (i < 0) return d;
  const one = way > 0 ? sizeIdx(size) <= sizeIdx('Small') || i <= DICE_CHART.indexOf('1d6') : sizeIdx(size) <= sizeIdx('Medium') || i <= DICE_CHART.indexOf('1d8');
  return DICE_CHART[Math.max(0, Math.min(DICE_CHART.length - 1, i + way * (one ? 1 : 2)))];
}
/** Damage dice printed for one size, for another: sizeDice('1d8', 'Medium', 'Large') is 2d6. "1d6/1d4" changes both. */
function sizeDice(dice, from, to) {
  const k = sizeIdx(to) - sizeIdx(from), way = Math.sign(k); if (!k) return dice;
  return String(dice).replace(/\d+d\d+|^1$/g, d => { for (let i = 0; i < Math.abs(k); i++) d = dieStep(d, sizeShift(from, i * way), way); return d; });
}
/** The dice for a size from those a table prints, { Small, Medium, Large }: its own, else worked out from the nearest one. */
function diceAt(by, size) {
  if (by[size]) return by[size]; const near = Object.keys(by).filter(k => by[k]).sort((a, b) => Math.abs(sizeIdx(a) - sizeIdx(size)) - Math.abs(sizeIdx(b) - sizeIdx(size)))[0];
  return near ? sizeDice(by[near], near, size) : '';
}
/** Dice "as if one size larger" (impact, lead blades) for a weapon or body of that size. */
const diceUp = (dice, size, k = 1) => sizeDice(dice, size, sizeShift(size, k));

/* ----- weapons made for another size ----- */
const SIZE_WORD = new RegExp(`\\b(${SIZE_ORDER.join('|')})\\b`);
/** The size a weapon's name gives ("+1 Large greatsword"), else that of the character's gear. No item in the lists has such a word in its name. */
const sizeNamed = a => (SIZE_WORD.exec(`${a.weapon || ''} ${a.base || ''}`) || [])[1] || gearMadeFor();
/** The size of this row's weapon at the table. */
const rowWeaponSize = a => sizeShift(sizeNamed(a), sizeIdx(weaponSize()) - sizeIdx(gearMadeFor()));
/** -2 on attack rolls for each size a weapon is off; what archetypes change about it. Nothing when the row has a penalty typed in. */
function wrongSize(a, w) {
  const k = sizeIdx(sizeNamed(a)) - sizeIdx(gearMadeFor()); if (!w || !k || +a.atk < 0) return null;
  const mauler = hasArch('Titan Mauler') ? levelsIn('Barbarian') + levelsIn('Barbarian (Unchained)') : 0, titan = hasArch('Titan Fighter') ? levelsIn('Fighter') : 0, both = k === 1 && w.cat === 'Two-Handed';
  const pen = 2 * Math.abs(k) + (both && titan ? 2 : both && mauler >= 3 ? 4 : 0), less = k < 0 ? 0 : Math.floor(mauler / 3) + (titan >= 3 ? 1 + Math.floor((titan - 3) / 4) : 0);
  return { src: `Made for a ${sizeNamed(a)} creature`, v: -Math.max(0, pen - less) };
}

/* ----- armor, weight and price ----- */
/** An always-on form of its own (37-skinshaper.js) buys its gear at its own size; any other form or spell changes gear made for the race's size. */
const gearMadeFor = () => (formNow() || {}).own ? sizeNameNow() : raceSizeName();
const ARMOR_GIVEN = /^ac armor \+(\d+)/i;
/** Armor for Tiny or smaller creatures gives half its armor bonus (table 6-8). Its enhancement bonus stays whole: the Familiar
    Folio's +1 leather barding gives a Tiny familiar +2. { full, now, bare } or null. Left alone: shields, which the table
    doesn't name, bracers and the like, a bonus typed in by hand, and a game that gives the full bonus (C.fullArmor). */
function armorHalved(g, size = gearMadeFor()) {
  if (C.fullArmor || !isTinyOrLess(size) || !ARMOR_GIVEN.test(g.effects || '')) return null;
  const at = s => +(ARMOR_GIVEN.exec(s) || [])[1], full = at(g.effects); if (!armorTypeOf(g) || at(gearEffectGuess(g.item, '', null)) !== full) return null;
  const enh = +(/^\+(\d+) /.exec((armorOfItem(g.item) || {}).b || g.item) || [])[1] || 0, bare = Math.max(0, full - enh);
  return { full, bare, now: Math.floor(bare / 2) + enh };
}
/** The effects of a gear row on whoever wears it: a creature of this size. */
function wornFx(g, size) {
  const E = parseEffects(g.effects, 'Gear: ' + g.item), h = armorHalved(g, size); if (!h) return E;
  const e = E.find(e => e.t === 'ac' && e.type === 'armor' && e.v === h.full); if (e) { e.v = h.now; e.say = `${h.bare} halved: armor for a Tiny creature`; } return E;
}
/** The AC bonus of a piece of armor or a shield on the character, for the exports; null when its effects name none. */
const gearAcBonus = g => { const l = wornFx(g).filter(e => e.t === 'ac' && ['armor', 'shield'].includes(e.type) && e.v != null); return l.length ? l.reduce((t, e) => t + e.v, 0) : null; };
const SIZE_TIMES = { // table 6-8 (armor and shields), Weapon Qualities (weapons)
  armorCost: { Fine: 0.5, Diminutive: 0.5, Tiny: 0.5, Large: 2, Huge: 4, Gargantuan: 8, Colossal: 16 }, armorWeight: { Fine: 0.1, Diminutive: 0.1, Tiny: 0.1, Small: 0.5, Large: 2, Huge: 5, Gargantuan: 8, Colossal: 12 },
  weaponCost: { Large: 2, Huge: 2, Gargantuan: 2, Colossal: 2 }, weaponWeight: { Fine: 0.5, Diminutive: 0.5, Tiny: 0.5, Small: 0.5, Large: 2, Huge: 2, Gargantuan: 2, Colossal: 2 },
  wornWeight: { Fine: 0.25, Diminutive: 0.25, Tiny: 0.25, Small: 0.25 },
};
/** What weighs a quarter when made for small folk (the first footnote of the goods table). */
const QUARTER_WEIGHT = /^(backpack|bedroll|blanket|belt pouch|pouch|rations|trail rations|sack|tent|waterskin|climber's kit|disguise kit|musical instrument)\b|\b(outfit|vestments)$/i;
/** How much more or less an item costs or weighs, made for the character's size. what: 'Cost' or 'Weight'. */
function sizeTimes(rec, what, size = gearMadeFor()) {
  if (!rec || size === 'Medium') return 1; const g = rec.g || '';
  const kind = /^armor-(light|medium|heavy|shield)$/.test(g) || (rec.arm && what === 'Weight') ? 'armor' : /^weapons-(simple|martial|exotic|firearm)$/.test(g) ? 'weapon' : QUARTER_WEIGHT.test(rec.n || '') ? 'worn' : '';
  return ((SIZE_TIMES[kind + what] || {})[size]) || 1;
}
/** The most the character can carry (table 7-4): muleback cords count as 8 more Strength. */
const heavyLoadNow = R => r20HeavyLoad(R.abil.Str.total + (C.gear.some(g => gearWorn(g) && !g.forComp && /muleback cords/i.test(g.item)) ? 8 : 0), sizeNameNow());

/* ----- skills, space and reach ----- */
/** Tiny and smaller creatures climb and swim with Dexterity (Core Rulebook FAQ). */
const sizeAbilSwap = n => (n === 'Climb' || n === 'Swim') && isTinyOrLess(grownSize()) ? { a: 'Dex', src: 'Tiny or smaller' } : null;
const SPACES = { Fine: 0.5, Diminutive: 1, Tiny: 2.5, Small: 5, Medium: 5, Large: 10, Huge: 15, Gargantuan: 20, Colossal: 30 }, REACH_TALL = { Fine: 0, Diminutive: 0, Tiny: 0, Small: 5, Medium: 5, Large: 10, Huge: 15, Gargantuan: 20, Colossal: 30 }, REACH_LONG = { ...REACH_TALL, Large: 5, Huge: 10, Gargantuan: 15, Colossal: 20 };
/** Large and larger creatures on four legs or low to the ground reach less far ("long", table 8-4): those of the forms to choose from, and shifter aspects. */
const LONG_FORMS = new Set(('Archelon|Baluchitherium|Elephant|Frog Father|Giraffe|Great White Shark|Killer Seahorse|Megalania|Megatherium|Orca|Arsinoitherium|Aurochs|Bison|Crocodile|Dimetrodon|Dire Bat|Dire Bear (Cave Bear)|Dire Boar (Daeodon)|Dire Lion (Spotted Lion)|Dire Polar Bear|Dire Tiger (Smilodon)|Dire Wolf|Dire Wolverine|'
  + 'Eel, Sand|Giant Frilled Lizard|Giant Seahorse|Giant Skunk|Giant Vulture|Glyptodon|Goliath Frog|Gorthek|Grizzly Bear|Hammerhead Shark|Helicoprion|Hippopotamus|Horse|Camel|Lion|Megaloceros|Moose|Polar Bear|Rhinoceros|River Elk|Shark|Shissah|Stygian Hot-Blooded Horse|Styracosaurus|Tiger|Titanboar|Walrus (B4)|Walrus (FF)|'
  + 'Wolliped|Wolliped (Combat Trained)|Wolliped (Domesticated or Wild)|Woolly Rhinoceros|Yzobu|Adaptive Ooze|Freezing Flow|Gelatinous Cube|Globster|Hungry Flesh|Magma Ooze|Ochre Jelly|Radiant Essence|Ascomoid|Sawdust Slough|Bramble Throne|Canopy Creeper|Crag Spider|Giant Adult Ant Lion|Goliath Stag Beetle|Megapon Ant|'
  + 'Hidden Sunken Empire Chariot Beetle|Dark Spitter Beetle|Giant Ant Lion|Giant Black Widow|Giant Hellgrammite|Giant Queen Bee|Giant Scarab|Giant Stag Beetle|Giant Wasp|Giant Water Strider|Knight Ant|Scarab Beetle|Slicer Beetle|Spear Urchin|Venomroach|Bat|Bear|Boar|Bull|Dolphin|Lizard|Snapping Turtle|Stag|Wolf|Wolverine').split('|'));
/** Creatures whose reach is their own. */
const FORM_REACH = { 'Elasmosaurus': 20, 'Corpse Lotus': 25, 'Nirento': 15, 'Giant Jellyfish': 15, 'Scrapshell': 15, 'Sapphire Jellyfish': 20 };
/** Races born Large have a reach of 5 feet, unless the Reach trait says otherwise (Advanced Race Guide, Size). */
const reachTrait = () => builtTraits().some(t => t.n === 'Reach');
function isLong() { const f = formNow(); return formPolymorphs(f) ? LONG_FORMS.has(f.n) || f.kind === 'dragon' : sizeIdx(raceSizeName()) >= sizeIdx('Large') && !reachTrait(); }
const spaceNow = (size = grownSize()) => SPACES[size];
function reachNow(size = grownSize()) {
  const own = FORM_REACH[(formNow() || {}).n], r = (isLong() ? REACH_LONG : REACH_TALL)[size]; if (own) return own;
  return reachTrait() && sizeIdx(size) <= sizeIdx('Medium') ? r + 5 : r;
}
/** "Reach 5 ft", with the space for sizes that don't fill one square. */
const reachText = (space, reach) => `${space === 5 ? '' : `Space ${space === 2.5 ? '2½' : space === 0.5 ? '½' : space} ft | `}Reach ${reach} ft`;
const reachTip = (size, reach) => reach ? `${size} creatures like you have ${reach} ft reach.` : `${size} creatures have no reach: you attack from inside the enemy's space (moving in provokes an attack of opportunity), and you threaten no squares around you.`;

/* ----- polymorph ----- */
/** A creature that isn't Small or Medium changes its scores first, as if it were (Core Rulebook, Magic, table 9-1). */
const POLYMORPH_FIRST = { Fine: 'Str +6; Dex -6', Diminutive: 'Str +6; Dex -4', Tiny: 'Str +4; Dex -2', Large: 'Str -4; Dex +2; Con -2', Huge: 'Str -8; Dex +4; Con -4', Gargantuan: 'Str -12; Dex +4; Con -6', Colossal: 'Str -16; Dex +4; Con -8' };
const formPolymorphs = (f = formNow()) => !!f && !f.self && !f.own; // own: a Gambit skinshaper only changes their own body
/** The effects of a polymorphed character: that change, and the size bonuses of its race in it, which don't compete with the form's own. */
function polymorphFx(E) {
  const first = POLYMORPH_FIRST[raceSizeName()]; if (!first || !(formPolymorphs() || tableBuffs().some(x => x.rec.poly))) return E;
  return [...E.map(e => ABIL.includes(e.t) && /^Size: /.test(e.src || '') ? { ...e, type: 'untyped' } : e), ...parseEffects(first, `Polymorph: a ${raceSizeName()} creature counts as ${isTinyOrLess(raceSizeName()) ? 'Small' : 'Medium'} first`)];
}
/** Of the active buffs (buffNow rows), why one does nothing: '' when it counts. Only the last polymorph works, and under one no other spell changes the size. */
function buffIdle(x, all) {
  const last = [...all].reverse().find(y => y.rec.poly); if (!x.rec.poly && !x.rec.grow) return '';
  if (formPolymorphs()) return 'no effect in this form'; if (!last || last === x) return '';
  return x.rec.poly ? `no effect: ${last.n} replaced it` : `no effect while ${last.n} lasts`;
}
