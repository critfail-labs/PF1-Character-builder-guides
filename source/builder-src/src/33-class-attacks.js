/* ---------- class features on the Attacks table ----------
   WEAPON_BONUS lists features that add to attack and damage with some weapons all the time. attackRows (30-calc.js) asks
   classWeaponMods() for every row. Row fields:
     cls, arch, repl  as in CLASS_AC (32-class-bonuses.js)      n     the feature's name        at   class level it starts
     fits             (weapon, base name, row, ability on damage) => whether it applies  up    (class level, base name) => the bonus to attack and damage
     dmg              extra damage on top of that (a number, or class level => number)
     abil             ability whose modifier adds to damage      crit  true: works as Improved Critical with the weapon
     multi            added to the weapon's critical multiplier       atk   bonus to attack only (class level, modifiers => number)
     grow             class level => steps the damage die goes up     when  () => whether the feature is held (a talent, say)
   Class attacks (the shifter's claws) are rows added to the table by classAttacks(). Fighter, brawler and warpriest
   weapon features are in their own modules (63, 64). */
const isMelee = (w, ...cats) => /^weapons-(?!firearm)/.test(w.g || '') && cats.includes(w.cat);
/** "Light or one-handed piercing melee weapon", with the weapons that feats and archetypes treat as one. */
function piercingFinesse(w, base, row) {
  if (!isMelee(w, 'Light', 'One-Handed')) return false;
  if (hasArch('Hidden Name 153 Corsair')) return groupsOf(base).includes('Monk'); // monk weapons, and only those
  const as = { 'Whirling Dervish': 'scimitar', 'Hidden Name 94 Swashbuckler': 'falcata' }, oneHanded = !['two', 'main', 'off'].includes(row.hand);
  return /\bP\b/.test(w.type || '') || Object.entries(as).some(([arch, n]) => hasArch(arch) && sameWeapon(n, base))
    || (oneHanded && hasFeat('Dervish Dance') && sameWeapon('scimitar', base)) // "for all feats and class abilities that require such a weapon"
    || (oneHanded && /\bS\b/.test(w.type || '') && featParamFor('Slashing Grace', base));
}
/** Whether a weapon type picked for this class choice (CLASS_CHOICES id) is this weapon. */
const trainedWith = (cls, id) => (w, base, row) => { const own = lc(row.weapon || row.name || '').replace(/^\+\d\s+/, ''); return choiceSlots(cls, levelsIn(cls)).some(s => s.sp.id === id && !!choiceVal(s) && (sameWeapon(choiceVal(s), base) || sameWeapon(choiceVal(s), own))); };
const named = (...ns) => (w, base) => ns.some(n => sameWeapon(n, base));
const inGroup = (...gs) => (w, base) => groupsOf(base).some(g => gs.includes(g));
/** A natural weapon's row, whatever name it was given. */
const naturalWeapon = (w, base) => groupsOf(base).includes('Natural') || /\b(bite|claw|gore|hoof|hooves|slam|sting|tail|talon|tentacle|wing|natural)/i.test(base);
/** Weapon groups picked for a class choice, at a level each: the first keeps growing (fighter weapon training, given to another class). */
const pickedGroups = (cls, id) => choiceSlots(cls, levelsIn(cls)).filter(s => s.sp.id === id);
const pickedGroupUp = (cls, id) => (n, base) => { const all = pickedGroups(cls, id), gs = groupsOf(base); return Math.max(0, ...all.map((s, i) => gs.includes(choiceVal(s)) ? all.length - i : 0)); };
/** Savage hurl: +1, and more with level and Strength together. */
const savageHurl = (n, M) => 1 + (n >= 4 && M.Str >= 4) + (n >= 8 && M.Str >= 6) + (n >= 12 && M.Str >= 8);
const madeAtRange = (w, row) => !!(row.ranged || row.thrown || isRangedWeapon(w));
const WEAPON_BONUS = [
  { cls: 'Swashbuckler', n: 'swashbuckler weapon training', repl: 'swashbuckler weapon training', at: 5, fits: piercingFinesse, up: everyFrom(5, 4, 4), crit: true },
  { cls: 'Swashbuckler', arch: 'Inspired Blade', n: 'rapier training', at: 5, fits: named('rapier'), up: everyFrom(5, 4, 4), dmg: 1, crit: true },
  { cls: 'Swashbuckler', arch: 'Flying Blade', n: 'flying blade training', at: 5, fits: named('dagger', 'starknife'), up: everyFrom(5, 4), crit: true },
  { cls: 'Swashbuckler', arch: 'Mysterious Avenger', n: "avenger's target", at: 5, fits: (w, base, row) => piercingFinesse(w, base, row) || sameWeapon('whip', base), up: () => 1 },
  { cls: 'Gunslinger', n: 'gun training', at: 1, fits: (...x) => trainedWith('Gunslinger', 'gt')(...x) || trainedWith('Gunslinger', 'gt1')(...x), abil: 'Dex' }, // from 1st level only with guns everywhere (gunsmithTraded)
  { cls: 'Gunslinger', arch: 'Bolt Ace', n: 'crossbow training', at: 5, fits: trainedWith('Gunslinger', 'xbow'), abil: 'Dex', multi: 1 },
  { cls: 'Gunslinger', arch: 'Techslinger', n: 'technic training', at: 5, fits: trainedWith('Gunslinger', 'tech'), abil: 'Dex' },
  ...['Barbarian', 'Barbarian (Unchained)'].map(cls => ({ cls, arch: 'Savage Technologist', n: 'crack shot', at: 5, fits: w => W_IS.firearm(w) && tableState('Rage'), abil: 'Dex' })), // while raging
  { cls: 'Fighter', arch: 'Trench Fighter', n: 'trench warfare', at: 3, fits: trainedWith('Fighter', 'trench'), abil: 'Dex' },
  { cls: 'Fighter', arch: 'Archer', n: 'expert archer', at: 5, fits: inGroup('Bows'), up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Brawler', n: 'close combatant', at: 3, fits: inGroup('Close'), up: everyFrom(3, 4, 5), dmg: 2 },
  { cls: 'Fighter', arch: 'Cavern Sniper', n: 'sniper training', at: 5, fits: (w, base) => pickedGroups('Fighter', 'snipe').some(s => groupsOf(base).includes(choiceVal(s))), up: n => 1 + everyFrom(5, 4)(n) },
  { cls: 'Fighter', arch: 'Crossbowman', n: 'crossbow expert', at: 5, fits: inGroup('Crossbows'), up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Dragoon', n: 'spear training', at: 5, fits: inGroup('Spears'), dmg: everyFrom(5, 4, 4) }, // on top of its weapon training
  { cls: 'Fighter', arch: 'Polearm Master', n: 'polearm training', at: 5, fits: inGroup('Spears', 'Polearms'), up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Savage Warrior', n: 'natural savagery', at: 5, fits: naturalWeapon, up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Shielded Fighter', n: 'shield fighter', at: 5, fits: (w, base) => /shield/i.test(base), up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Steelbound Fighter', n: 'steelbound awakening', at: 5, fits: trainedWith('Fighter', 'own'), up: n => n >= 20 ? 5 : everyFrom(5, 4, 4)(n) },
  { cls: 'Fighter', arch: 'Hidden Old Empire: Hidden Name 94 Duelist', n: 'strong swing', at: 5, fits: named('falcata', 'buckler'), up: everyFrom(5, 4) },
  { cls: 'Fighter', arch: 'Unarmed Fighter', n: 'weapon training', at: 5, fits: (w, base) => inGroup('Monk')(w, base) || naturalWeapon(w, base), up: everyFrom(5, 4, 4) },
  { cls: 'Fighter', arch: 'Hidden Gothic Kingdom Duelist', n: 'duelist training', at: 5, fits: inGroup('Blades, Light'), up: everyFrom(5, 4, 4) },
  { cls: 'Fighter', arch: 'Weapon Master', n: 'weapon training', at: 3, fits: trainedWith('Fighter', 'own'), up: everyFrom(3, 4) },
  { cls: 'Vigilante', arch: 'Gunmaster', n: 'gunmaster', at: 5, fits: w => W_IS.firearm(w), up: everyFrom(5, 4) },
  { cls: 'Magus', arch: 'Myrmidarch', n: 'weapon training', at: 6, fits: (w, base) => pickedGroupUp('Magus', 'mwt')(0, base) > 0, up: pickedGroupUp('Magus', 'mwt') },
  { cls: 'Gunslinger', arch: 'Musket Master', n: 'musket training', at: 5, fits: w => W_IS.firearm(w) && w.cat === 'Two-Handed', abil: 'Dex', dmg: everyFrom(9, 4, 3) },
  { cls: 'Gunslinger', arch: 'Pistolero', n: 'pistol training', at: 5, fits: w => W_IS.firearm(w) && w.cat === 'One-Handed', abil: 'Dex', dmg: everyFrom(9, 4, 3) },
  { cls: 'Vigilante', n: 'lethal grace', at: 2, when: () => hasOption('Vigilante', 'Lethal Grace'), fits: (w, base, row, dmgAbil) => row.abil === 'Dex' && dmgAbil === 'Str' && !madeAtRange(w, row), dmg: halfLevel },
  { cls: 'Vigilante', n: 'fist of the avenger', at: 2, when: () => hasOption('Vigilante', 'Fist of the Avenger'), fits: named('unarmed strike', 'gauntlet'), dmg: n => Math.min(5, halfLevel(n)) },
  ...['Barbarian', 'Barbarian (Unchained)'].map(cls => ({ cls, n: 'savage hurl', at: 2, when: () => hasOption(cls, 'Savage Hurl'), fits: (w, base, row) => row.abil === 'Dex' && madeAtRange(w, row) && thrownWeapon(w), atk: savageHurl })),
  { cls: 'Slayer', arch: 'Butterfly Blade', n: "butterfly's kiss", at: 3, fits: named('butterfly sword'), atk: everyFrom(3, 6, 3), grow: everyFrom(3, 6, 3) },
  { cls: 'Skald', arch: 'Hidden Orc Hold War Drummer', n: 'deadly rhythm', at: 3, fits: named('club', 'greatclub'), dmg: everyFrom(3, 4, 5) },
];
/** Those features for one attack row: [{ src, atk, dmg, crit, multi }]. A weapon that is not in the equipment table (technological
    weapons) still counts by its name. */
/** An iron tyrant's gauntlets and armor spikes hit as a warpriest's sacred weapon does. */
const ironFist = base => { const n = levelsIn('Antipaladin', C.level); return n >= 2 && hasArch('Iron Tyrant') && /^(?:spiked )?gauntlets?$|^armor spikes$/i.test(base || '') ? [{ src: 'Iron fist', dice: sizedDice('Warpriest', 'Sacred Weapon Damage', n) }] : []; };
function classWeaponMods(weapon, base, row, M, dmgAbil) {
  const w = weapon || { n: base };
  const added = new Set([row.dmgAbil]); // an ability adds to one attack's damage once, however many features name it
  return ironFist(base).concat(WEAPON_BONUS.map(r => ({ r, n: levelsIn(r.cls, C.level) })).filter(({ r, n }) => n >= r.at && classRowOn(r) && r.fits(w, base, row, dmgAbil))
    .map(({ r, n }) => { const up = r.up ? r.up(n, base) : 0, more = typeof r.dmg === 'function' ? r.dmg(n) : r.dmg || 0, abil = r.abil && !added.has(r.abil) ? M[r.abil] : 0; if (r.abil) added.add(r.abil);
      return { src: `${r.arch || r.cls}: ${r.n}${abil ? ` (${r.abil}${more ? ' +' + more : ''})` : ''}`, atk: up + (r.atk ? r.atk(n, M) : 0), dmg: up + more + abil, grow: r.grow ? r.grow(n) : 0, crit: r.crit, multi: r.multi }; }));
}

/** The ability a row attacks with: the one set on it, or Wisdom where a zen archer or the feat of the hidden hunt's god allows it for a bow and it is better. */
const attackAbility = (a, w, M) => a.abil === 'Dex' && w && W_IS.bow(w) && M.Wis > M.Dex && (hasArch('Zen Archer') && levelsIn('Monk', C.level) >= 3 || hasFeat("Hidden Hunt God's Blessing")) ? 'Wis' : a.abil || 'Str';

/** Enhancement bonus of a worn amulet of mighty fists (unarmed strikes and natural weapons). */
const amuletOfFists = () => oozeBody() ? 0 : Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp).map(g => +((/amulet of mighty fists \+(\d)/i.exec(g.item) || [])[1] || 0)));
const unarmedEnh = () => Math.max(+C.unarmedEnh || 0, amuletOfFists());
/* Unarmed strikes of the monks and the Sacred Fist warpriest: their levels count together for the damage dice. Weapon
   Finesse lets them (and the brawler, 63-martial.js) attack with Dexterity. Core flurry: as Two-Weapon Fighting with the
   monk levels in full as base attack bonus. Unchained flurry: extra attacks at the highest bonus, no penalty. */
const UNARMED_AS_MONK = [['Legendary Samurai', 'Master Striker'], ['Magus', 'Iron-Ring Striker'], ['Magus', 'Esoteric'], ['Samurai', 'Brawling Blademaster'],
  ['Paladin', 'Hidden Perfection God Paladin', n => Math.max(1, Math.floor(n / 2))]]; // [class, archetype, class level => monk level]: a monk's unarmed damage, at class level unless it says otherwise, without the flurry
const unarmedLevels = () => monkLevels() + vmcMonk() + UNARMED_AS_MONK.filter(([, a]) => hasArch(a)).reduce((t, [c, , as = n => n]) => { const n = levelsIn(c, C.level); return t + (n && as(n)); }, 0);
const monkLevels = () => replacedBy('unarmed strike') ? 0 : sharedSum(['Monk', 'Monk (Unchained)', ...(hasArch('Sacred Fist') ? ['Warpriest'] : [])].map(c => [c, levelsIn(c, C.level)]));
/** Damage dice of an unarmed strike for this character: the class (or Unarmed Combatant) that hits hardest, else 1d3 (Medium). */
function unarmedDice() {
  const monk = Math.min(20, Math.max(skinMonk(), unarmedLevels()) + (hasOption('Vigilante', 'Heavy Punches') ? levelsIn('Vigilante', C.level) : 0) + gearLevels('monk')), brawler = replacedBy('unarmed strike') ? 0 : levelsIn('Brawler', C.level);
  const dice = [monk && sizedDice('Monk', 'Unarmed Damage', hasArch('Sohei') ? 1 : monk, grownSize()), brawler && sizedDice('Brawler', 'Unarmed Damage', brawler, grownSize())].filter(Boolean);
  if (hasFeat('Unarmed Combatant') || eitrUnarmed(C.level)) dice.push({ Tiny: '1d3', Small: '1d4', Large: '1d8' }[grownSize()] || '1d6'); // Elephant in the Room
  return dice.sort((a, b) => dieAvg(b) - dieAvg(a))[0] || { Tiny: '1', Small: '1d2', Large: '1d4' }[grownSize()] || '1d3';
}
const unarmedRow = (cls, M) => ({ weapon: 'Unarmed strike', base: 'Unarmed strike', cls, hand: 'one', abil: hasFeat('Weapon Finesse') && M.Dex > M.Str ? 'Dex' : 'Str', dmgAbil: 'Str', enh: unarmedEnh(), dmg: unarmedDice(), crit: limbCrit() });
/** A constructed pugilist's limb with blades or spikes. */
const limbCrit = () => hasOption('Brawler', 'Vicious Blades') ? '19-20/x2' : hasOption('Brawler', 'Vicious Spikes') ? 'x3' : 'x2';
const iteratives = bab => { const out = [bab]; for (let b = bab - 5; b > 0; b -= 5) out.push(b); return out; };
/** A flurry row: attack bonuses from the character's base attack bonus, highest first. */
const flurryRow = (row, weapon, R, attacks, note) => Object.assign({}, row, { weapon, its: attacks.sort((a, b) => b - a).map(x => x - R.bab), note });
function monkAttacks(M, R) {
  if (!monkLevels()) return [];
  const unchained = levelsIn('Monk (Unchained)', C.level), core = monkLevels() - unchained, row = unarmedRow('Monk', M);
  const rows = [Object.assign({ note: 'Full Str to damage, lethal or nonlethal.' }, row)];
  const worn = ARMOR_RANK[R.armor || 'none'] > ARMOR_RANK[hasArch('Sohei') ? 'light' : 'none'] || shieldInUse(R.E);
  if (worn || replacedBy('flurry of blows')) return rows;
  const bab = R.bab + monkBabGain(baseAt()), attacks = unchained ? [...iteratives(R.bab), R.bab, ...(unchained >= 11 ? [R.bab] : [])]
    : [...iteratives(bab), bab, ...(core >= 8 ? [bab - 5] : []), ...(core >= 15 ? [bab - 10] : [])].map(x => x - 2);
  const how = unchained ? `Full attack with ${unchained >= 11 ? 'two extra attacks' : 'one extra attack'} at the highest bonus, no penalty.` : 'Full attack as two-weapon fighting (−2 on every attack). Monk levels count in full as base attack bonus.';
  if (hasArch('Zen Archer')) return [...rows, ...bowFlurries(M, R, attacks, how, unchained || core)]; // a zen archer flurries with a bow only
  const far = hasArch('Far Strike Monk'), fits = far ? thrownWeapon : (w, base) => groupsOf(base).includes('Monk'), full = unchained ? {} : { mult: 1 }; // the core flurry: full Str whatever hand holds the weapon
  const armed = weaponFlurries(M, R, attacks, how + (unchained ? '' : ' Full Str on each hit.') + (far ? ' Thrown weapons only, and not with Rapid Shot.' : ''), fits, full);
  return [...rows, ...(far ? [] : [flurryRow(row, 'Flurry of blows', R, [...attacks], how + (unchained ? '' : ' Full Str on each hit.') + ' Unarmed strikes and monk weapons.')]), ...armed];
}
const thrownWeapon = w => !W_IS.bow(w) && !W_IS.crossbow(w) && !W_IS.firearm(w) && attackRange({ w, a: {} }).ft > 0;
/** The flurry with every weapon on the Attacks table that fits(weapon, name). */
const weaponFlurries = (M, R, attacks, note, fits, more = {}, name = 'Flurry of blows') => C.attacks.map(a => [a, weaponOf(a.base || a.weapon || a.name)]).filter(([a, { w, base }]) => w && a.hand !== 'off' && fits(w, lc(w.n).replace(/\s*\(\d+\)$/, '') || base))
  .map(([a]) => flurryRow(Object.assign({}, autoRow(a, M), { row: undefined, cls: 'Monk', ownCrit: !!a.crit, base: a.base || a.weapon || a.name, hand: a.hand === 'main' ? 'one' : a.hand }, more), `${name}: ${a.weapon || a.name}`, R, [...attacks], note));
/** A zen archer's flurry with every bow on the Attacks table. */
function bowFlurries(M, R, attacks, how, n) {
  return weaponFlurries(M, R, attacks, `${how} Not with Rapid Shot or Manyshot.${n >= 5 ? ` Ki arrows (1 ki point, swift action): arrows deal ${unarmedDice()} until your next turn, if that is more.` : ''}`, w => W_IS.bow(w));
}
// Damage dice one size larger (Improved Natural Attack's list)
const DIE_UP = { '1d2': '1d3', '1d3': '1d4', '1d4': '1d6', '1d6': '1d8', '1d8': '2d6', '1d10': '2d8', '1d12': '3d6', '2d4': '2d6', '2d6': '3d6', '3d6': '4d6', '4d6': '6d6', '2d8': '3d8', '3d8': '4d8', '4d8': '6d8', '6d6': '8d6', '6d8': '8d8' };
const DIE_DOWN = { '3d6': '2d6', '2d8': '1d10', '2d6': '1d8', '1d10': '1d8', '1d8': '1d6', '1d6': '1d4', '1d4': '1d3', '1d3': '1d2', '1d2': '1' };
/* Shifter claws in natural form: two primary natural attacks; damage and critical grow with level. From 6th, shifter's fury
   can make iterative attacks with one of them. Forms taken with wild shape are left to the player. */
const CLAW_DICE = [[13, '1d10', '1d8'], [11, '1d8', '1d6'], [7, '1d6', '1d4'], [1, '1d4', '1d3']]; // from level, Medium, Small
const CLAW_SLAMS = ['Leafshifter', 'Rageshaper']; // archetypes whose claws are slams
function shifterClaws(M) {
  const n = levelsIn('Shifter', C.level); if (!n || replacedBy('shifter claws')) return [];
  const slam = CLAW_SLAMS.some(hasArch), base = slam ? 'Slam' : 'Claw', size = grownSize();
  const [, medium, small] = CLAW_DICE.find(d => n >= d[0]); let dmg = SIZE_ORDER.indexOf(size) < SIZE_ORDER.indexOf('Medium') ? small : medium;
  for (let k = SIZE_ORDER.indexOf(size); k < SIZE_ORDER.indexOf('Small'); k++) dmg = DIE_DOWN[dmg] || dmg;
  for (let k = SIZE_ORDER.indexOf('Medium') + (fiendDice() ? 0 : 1); k <= SIZE_ORDER.indexOf(size); k++) dmg = DIE_UP[dmg] || dmg; // a size larger, or a demon's claws
  if (featParamFor('Improved Natural Attack', base)) dmg = DIE_UP[dmg] || dmg;
  const row = { base, cls: 'Shifter', hand: 'nat1', abil: hasFeat('Weapon Finesse') && M.Dex > M.Str ? 'Dex' : 'Str', dmgAbil: 'Str', enh: amuletOfFists(), dmg, crit: n >= 17 ? 'x3' : 'x2' };
  const rows = [Object.assign({}, row, { weapon: slam ? 'Slams (2)' : 'Claws (2)', its: [0, 0], note: 'Two primary natural attacks, full Str on each. With a weapon in the other hand, one of them attacks at −5 with half Str instead. Not in prohibited (metal) armor.' })];
  if (n >= 6 && !replacedBy("shifter's fury")) rows.push(Object.assign({}, row, { weapon: `Shifter's fury (${lc(base)})`, its: [0, -5, -10, -15].slice(0, n >= 16 ? 4 : n >= 11 ? 3 : 2),
    note: `Full attack with one ${lc(base)}. The other one can be added as a secondary attack: −5, half Str.` }));
  return rows;
}
/* What some shifter archetypes attack with besides or instead of claws. */
const MORPHIC = n => n >= 15 ? 4 : n >= 6 ? 3 : 2, fiendDice = () => tableState('Chimeric fiend: demon') && levelsIn('Shifter') >= 14;
const oozeBody = () => tableState('Ooze form'); // no gear, no weapons
function shifterMore(M) {
  const n = levelsIn('Shifter', C.level); if (!n) return [];
  const small = sizeNameNow() === 'Small', up = (base, d) => featParamFor('Improved Natural Attack', base) ? DIE_UP[d] || d : d;
  const row = { cls: 'Shifter', hand: 'nat1', natural: 'primary', abil: hasFeat('Weapon Finesse') && M.Dex > M.Str ? 'Dex' : 'Str', dmgAbil: 'Str', enh: amuletOfFists(), crit: 'x2' }, out = [];
  if (hasArch('Oozemorph')) out.push(Object.assign({}, row, { weapon: `Morphic weapons (${MORPHIC(n)})`, base: 'Morphic weapon', its: Array(MORPHIC(n)).fill(0), dmg: '1d6', note: 'Primary natural attacks you form as a move action, in any shape; bludgeoning, piercing or slashing.' }));
  if (hasArch('Fiendflesh Shifter') && tableState('Fiendish aspect')) { const d = small ? '1d4' : '1d6'; out.push(Object.assign({}, row, { weapon: 'Gore', base: 'Gore', dmg: up('Gore', fiendDice() ? DIE_UP[d] : d), note: 'Primary, together with your claws.' })); }
  if (hasArch('Swarm Shifter') && n >= 4) out.push(Object.assign({}, row, { weapon: 'Swarmer', base: 'Swarmer', dmgAbil: 'none', dmg: `${n >= 20 ? 6 : 1 + Math.floor((n - 3) / 4)}d6`, note: 'Touch attack, piercing, no Str; counts as an area attack against swarms. Instead of your claws.' }));
  return out;
}
/* Alchemist bombs: 1d6 per two levels, rounded up, + Int. BOMB_CLASSES: prestige classes that raise them (their class text). */
const BOMB_CLASSES = {
  'Master Chymist': { dice: (alch, n) => Math.ceil((alch + n) / 2) - Math.ceil(alch / 2) },       // bomb-thrower: levels add together for damage
  'Hidden Elixir Land Alchemist': { dice: (alch, n) => Math.floor(n / 3) },    // bombs: +1d6 every 3 levels
};
function alchemistBombs(M) {
  const wiz = hasArch('Arcane Bomber') ? levelsIn('Wizard', C.level) : 0, alch = replacedBy('bomb') || replacedBy('bombs') ? 0 : levelsIn('Alchemist', C.level), n = alch + wiz; if (!n) return []; // an arcane bomber's levels stack with an alchemist's
  let dice = Math.ceil(n / 2);
  for (const [cls, r] of Object.entries(BOMB_CLASSES)) { const k = levelsIn(cls, C.level); if (k) dice += r.dice(n, k); }
  const fast = !wiz && hasOption('Alchemist', 'Fast bombs'), energy = lc((wiz && pickedFor('Wizard', 'energy')[0]) || 'fire');
  return [{ weapon: 'Bomb', base: 'Bomb', cls: alch ? 'Alchemist' : 'Wizard', hand: 'one', abil: 'Dex', dmgAbil: 'none', single: !fast, thrown: true, ranged: 20, dmg: dice + 'd6', crit: 'x2', mods: [{ src: 'Int', dmg: M.Int }],
    note: `Ranged touch attack, 20 ft., ${energy}. Splash ${Math.max(0, dice + M.Int)}, Reflex DC ${10 + Math.floor(n / 2) + M.Int} for half.${fast ? ' Fast bombs: one bomb for each attack of a full attack.' : ''}` }];
}
/** Every row a class feature adds to the Attacks table (kinetic blasts: 34-kineticist.js). */
/** Every attack row the class, the race and the feats give. */
const classAttacks = (M, R) => [...monkAttacks(M, R), ...(own => [...own, ...naturalRows(M, own)])([...shifterClaws(M), ...shifterMore(M)]), ...alchemistBombs(M), ...kineticBlastRows(M)];
