/* ---------- natural attacks ----------
   Bites, claws, horns and tails a character gets from the race, feats, traits, class options, bloodlines and archetypes, as rows of
   the Attacks table (naturalRows(), called by classAttacks() in 33-class-attacks.js). A new one = one entry in a table below.
   An attack is written "2 claws 1d6": how many, the name, the dice for a Medium creature. After the dice:
     *        always secondary (-5, half Str); the others are primary, and secondary next to a weapon attack
     ^        always 1½ × Str           /19-20/x2   its critical, when it isn't x2
     +words   what a hit adds; the note under the attack tells it
   Several attacks are separated by "; ", alternatives (one or the other) by " | ".
   when: the state that gives the attack ("rage"), shown in its name; without one the attack is always there.
   own: the dice are printed for the race's own size (a goblin's bite), not for a Medium creature. */
const NATURAL_RACE = {
  'Adaro|Powerful Bite': 'bite 1d6', "Catfolk|Cat's Claws": '2 claws 1d4', 'Cecaelia|Tentacle Attacks': '2 tentacles 1d4*', 'Changeling|Claws': '2 claws 1d4', 'Goblin|Hard Head, Big Teeth': 'bite 1d4', 'Grindylow|Bite': 'bite 1d3',
  'Half-Orc|Toothy': 'bite 1d4', 'Locathah|Blunt Head': 'bite 1d4', 'Vine Leshy|Lashvine': 'lashvine 1d3 +that hand holds nothing',
  'Kitsune|Natural Weapons': ['bite 1d4', 'natural form'], 'Kobold|Dragonmaw': 'bite 1d4', 'Kuru|Natural Weapon': 'bite 1d6', 'Reptoid|Natural Weapons': ['bite 1d3; 2 claws 1d3', 'natural form'], 'Rougarou|Natural Weapon': 'bite 1d4',
  'Sahuagin|Bite': 'bite 1d4', 'Sahuagin|Claws': '2 claws 1d4', 'Tengu|Natural Weapon': 'bite 1d3', 'Tengu|Claw Attack': '2 claws 1d3', 'Tiefling|Maw or Claw': 'bite 1d6 | 2 claws 1d4', 'Yaddithian|Claws': '2 claws 1d4',
};
/** Race builder traits, for a Medium race; Natural Attack names its kind in the trait. */
const NATURAL_BUILT = { 'claws': '2 claws 1d4', 'slapping tail': 'tail slap 1d8 +attacks of opportunity only' }, NATURAL_KINDS = { gore: 'gore 1d6', hoof: 'hoof 1d4*', slam: 'slam 1d4', talons: 'talon 1d4', wings: 'wing 1d4*' };
const NATURAL_FEATS = {
  'Razortusk': 'bite 1d4', 'Deadly Horns': 'gore 1d6 +not in the same full attack as other natural attacks', 'Dangerous Tail': 'tail swipe 1d4*', 'Tail Weapon': 'tail slap 1d6*',
  'Snapping Jaws': { t: 'bite 1d6', own: true }, 'Tail Terror': { t: 'tail slap 1d4*', own: true }, 'Sharpclaw': { t: '2 claws 1d4', own: true }, 'Aspect of the Beast': { t: '2 claws 1d4', only: /claw/i },
};
const NATURAL_TRAITS = { 'Tusked': 'bite 1d4', "Mother's Teeth": { t: 'bite 1d2*', own: true } };
const stepClaws = (n, at, less, more) => n >= at ? more : less;
/** A bloodline's claws: the sorcerer's (1d4, 1d6 from 7th), the bloodrager's (1d6, 1d8 from 8th); from: when a hit adds more. */
const bloodClaws = (adds, from = 11) => n => `2 claws ${stepClaws(n, 7, '1d4', '1d6')}${n >= from ? ` +${adds}` : ''}`, ragerClaws = adds => n => `2 claws ${stepClaws(n, 8, '1d6', '1d8')}${n >= 12 ? ` +${adds}` : ''}`;
const BLOOD_POWERS = {
  'Abyssal|Claws': bloodClaws('1d6 fire'), 'Draconic|Claws': bloodClaws('1d6 of your energy type'), 'Ghoul|Ghoulish Claws': n => `2 claws 1d4${n >= 5 ? ' +paralysis (Fort)' : ''}`,
  'Serpentine|Serpent\'s Fang': 'bite 1d4 +poison (Con)', 'Salamander|Serpent\'s Tail': 'tail slap 1d8',
};
/** Class options by name, whichever class holds them: [attacks or (class level) => attacks, state, { enh: (class level) => bonus, abil }]. */
const NATURAL_OPTIONS = {
  'Feral Mutagen': ['2 claws 1d6; bite 1d8', 'mutagen'], 'Tentacle': ['tentacle 1d4* +grab'], 'Monstrous Graft': ['claw 1d6 | slam 1d6', 'grafted arm'],
  'Arms of the Hidden Mantis God': ['2 claws 1d4*', 'mutagen, no armor'], 'Improved Arms of the Hidden Mantis God': ['2 claws 1d6 +1d4 bleed', 'mutagen, no armor'],
  'Feral Shifting': ['bite 1d6 | 2 claws 1d4', 'feral shifting'], 'Tentacles': ['2 tentacles 1d4*', 'tentacles'],
  'Abyssal Blood, Lesser': ['2 claws 1d6', 'rage'], 'Draconic Blood, Lesser': ['2 claws 1d6', 'rage'], 'Beast Totem, Lesser': ['2 claws 1d6', 'rage'], 'Beast Totem, Greater': ['2 claws 1d8/x3', 'rage'],
  'Animal Fury': [(n, cls) => cls === 'Barbarian (Unchained)' ? 'bite 1d4' : 'bite 1d4*', 'rage'], 'Atavism Totem, Lesser': ['bite 1d6', 'rage'], 'Fiend Totem, Lesser': ['gore 1d8', 'rage'],
  'Abyssal Bloodline': [ragerClaws('1d6 fire'), 'rage'], 'Draconic Bloodline': [ragerClaws('1d6 of your energy type'), 'rage'], 'Sphinx Bloodline': [n => ragerClaws('')(n).replace(/ \+$/, '/19-20/x2'), 'rage'],
  'Shapechanger Bloodline': ['2 claws 1d4 +as one of the aspects you may choose', 'rage'], 'Medusa Bloodline': [n => n >= 12 ? '2 claws 1d8 +poison (Str)' : '', 'rage'], 'Naga Bloodline': [n => `bite ${stepClaws(n, 8, '1d8', '1d10')}${n >= 12 ? ' +poison (Con)' : ''}`, 'rage'], 'Salamander Bloodline': [n => `tail slap ${stepClaws(n, 8, '1d6', '1d8')}`, 'rage'],
  'Talons of the Dragon': [bloodClaws('1d6 of your energy type')], 'Gift of Claw and Horn': ['bite 1d6 | claw 1d4 | gore 1d6', 'gift of claw and horn', { enh: n => Math.floor(n / 5) }],
  "Tiger's Claws": [n => `2 claws ${stepClaws(n, 11, '1d4', '1d6')}`], 'Nails': ['2 nails 1d3'], 'Prehensile Hair': ['hair 1d3* +reach 10 feet', 'prehensile hair', { abil: 'Int' }], 'Bite Attack': ['bite 1d4'], 'Hunger': [n => `bite ${stepClaws(n, 10, '1d6', '1d8')}*${n >= 15 ? ' +blood drain on a grapple' : n >= 5 ? ' +grab' : ''}`],
  'Wolfscarred Face': [n => `bite ${n >= 15 ? '2d6' : n >= 10 ? '1d8' : n >= 5 ? '1d6' : '1d4'}`], 'Claws': ['2 claws 1d4'],
};
/** Powers that make a bite you have bite as if you were a size larger. */
const BIGGER_BITE = ['Greater Animal Fury', 'Tyrant Totem, Lesser'];
/** Archetypes and prestige classes: [class, archetype or '', class level, attacks or (class level) => attacks, state]. */
const TOTEM_SHIFT = 'totem transformation';
const NATURAL_CLASS = [
  ['Alchemist', 'Dragonblood Chymist', 2, '2 claws 1d4; bite 1d6', 'mutagen'], ['Alchemist', 'Crimson Chymist', 1, '2 claws 1d4* +your hands stay free', 'mantis mutagen'], ['Barbarian', 'Feral Gnasher', 1, n => (big => `bite ${n >= 10 ? big ? '1d8/x3' : '1d6/x3' : big ? '1d6' : '1d4'}${n >= 3 ? ' +grab' : ''}`)(altTraitsHeld().some(t => /^Hard Head/.test(t.n))), '', { own: true }],
  ['Bloodrager', 'Hag-Riven', 1, n => `2 claws ${n >= 16 ? '1d8' : n >= 5 ? '1d6' : '1d4'}${n >= 13 ? '/19-20/x2' : ''}`],
  ['Druid', 'Ape Shaman', 2, '2 slams 1d6', TOTEM_SHIFT], ['Druid', 'Bear Shaman', 2, 'bite 1d6; 2 claws 1d4', TOTEM_SHIFT], ['Druid', 'Boar Shaman', 2, 'gore 1d8', TOTEM_SHIFT], ['Druid', 'Lion Shaman', 2, 'bite 1d4; 2 claws 1d4 +rake', TOTEM_SHIFT],
  ['Druid', 'Wolf Shaman', 2, 'bite 1d4 +trip', TOTEM_SHIFT], ['Druid', 'Eagle Shaman', 2, 'bite 1d4; 2 talons 1d4', TOTEM_SHIFT], ['Druid', 'Saurian Shaman', 2, 'bite 1d6; 2 claws 1d4 +rake', TOTEM_SHIFT], ['Druid', 'Dragon Shaman', 2, 'bite 1d6; 2 claws 1d4', TOTEM_SHIFT],
  ['Druid', 'Serpent Shaman', 2, 'bite 1d4 +poison (Con)', TOTEM_SHIFT], ['Druid', 'Shark Shaman', 2, 'bite 1d6', TOTEM_SHIFT], ['Druid', 'Bat Shaman', 2, 'bite 1d4', TOTEM_SHIFT], ['Druid', 'Supernaturalist', 2, 'bite 1d6; 2 claws 1d4 +as your animal spirit has them', TOTEM_SHIFT],
  ['Druid', 'Kraken Caller', 4, n => `${2 + [6, 8, 10, 12].filter(l => n >= l).length} tentacles 1d4*`, 'wild shape'], ['Fighter', 'Cyber-Soldier', 5, 'slam 1d6 +one for each cybernetic arm'],
  ['Legendary Samurai', 'Oni Warrior', 6, n => `gore 1d8${n >= 11 ? '/18-20/x2' : ''}`, 'rage'],
  ['Medium', 'Fiend Keeper', 3, n => (d => `2 claws ${d}; bite ${d}`)(n >= 13 ? '1d8' : '1d6'), 'dark communion'],
  ['Skald', 'Hidden Slaver Tribes Demon Dancer', 3, n => `bite ${n >= 17 ? '3d6' : n >= 12 ? '2d6' : n >= 7 ? '1d8' : '1d6'}*`, 'rage'],
  ['Vigilante', 'Chu Ye Enforcer', 6, 'gore 1d6', 'vigilante identity'], ['Vigilante', 'Agathiel', 2, 'bite 1d8 | gore 1d8 | 2 slams 1d4', 'vigilante identity'], ['Vigilante', 'Wildsoul', 2, n => pickedFor('Vigilante', 'course').some(c => /ursine/i.test(c)) ? `2 claws 1d4${n >= 6 ? '; bite 1d4' : ''}` : '', 'vigilante identity'],
  ['Warpriest', 'Feral Champion', 1, n => `2 claws ${sizedDice('Warpriest', 'Sacred Weapon Damage', n)}`, '', { own: true }],
  ['Witch', 'Gingerbread Witch', 12, 'bite 1d6'], ['Witch', 'Hagbound', 1, '2 claws 1d4'],
  ['Witch', 'White-Haired Witch', 1, n => `hair 1d4 +${[[1, 'grapple'], [2, 'constrict'], [4, 'trip'], [6, 'pull']].filter(([at]) => n >= at).map(x => x[1]).join(', ')}; reach ${5 + 5 * Math.floor(n / 4)} feet`.replace(';', ','), '', { dmgAbil: 'Int' }],
  ['Dragon Disciple', '', 2, n => `bite 1d6^${n >= 6 ? ' +1d6 of your energy type' : ''}`, 'dragon claws'],
];
const natName = t => t.replace(/ \([^)]*\)/g, '').trim(), natKey = t => lc(natName(t)).replace(/[’`]/g, "'");
/** Everything that gives the character natural attacks: [{ src, t: the attacks, when, own, enh, abil }]. */
function naturalSources() {
  const out = [], add = (src, x, n, more, cls) => { let [t, when, o] = Array.isArray(x) ? x : typeof x === 'object' ? [x.t, '', x] : [x]; if (typeof t === 'function') t = t(n, cls); if (t) out.push(Object.assign({ src, t, when: when || '', n }, o, more)); };
  {
    const bites = builtTraits().filter(t => lc(t.n) === 'bite').length; if (bites) add('Race', `bite ${bites > 1 ? '1d4' : '1d3'}`);
    for (const t of builtTraits()) { if (NATURAL_BUILT[lc(t.n)]) add('Race', NATURAL_BUILT[lc(t.n)]); if (lc(t.n) === 'natural attack') for (const [k, a] of Object.entries(NATURAL_KINDS)) if (new RegExp(k.replace(/s$/, ''), 'i').test(t.param || '')) add('Race', a); }
    const table = new Map(Object.entries(NATURAL_RACE).map(([k, v]) => [natKey(k), v]));
    for (const t of [...stdTraitsHeld(), ...altTraitsHeld()]) { const x = table.get(natKey(`${C.race.std}|${t.n}`)); if (x) add(`Race: ${natName(t.n)}`, x, 0, { own: true }); else if (lc(t.n) === 'slapping tail') add(`Race: ${t.n}`, NATURAL_BUILT['slapping tail']); }
  }
  for (const f of countedFeats()) { const x = NATURAL_FEATS[f.n.replace(/\s*\(.*\)$/, '')], param = featParam(f.n); if (x && (!x.only || !param || x.only.test(param))) add(f.n, x); }
  for (const t of C.traits) if (NATURAL_TRAITS[t.n]) add(`Trait: ${t.n}`, NATURAL_TRAITS[t.n]);
  const table = new Map(Object.entries(NATURAL_OPTIONS).map(([k, v]) => [natKey(k), v]));
  for (const o of classOptionsHeld()) { const x = table.get(natKey(o.r.n)); if (!x || (o.id === 'power' && RAGER_STATE[o.cls])) continue; // a power picked by itself: its bloodline brings the claws
    if (o.r.grp === 'bloodrager-bloodlines') { const n = ragerClawLevel(o.cls, o.r); if (n) add(natName(o.r.n), x, n, { when: lc(RAGER_STATE[o.cls]) }, o.cls); } else add(natName(o.r.n), x, o.n, null, o.cls); } // a bloodline's come with its power: 39-bloodrager-bloodlines.js
  const levels = new Map(featureClasses()), disciple = levels.get('Dragon Disciple') || 0;
  if (levels.get('Sorcerer')) for (const p of bloodPowers(bloodLevel(levels.get('Sorcerer')), null)) { const x = BLOOD_POWERS[natKey(p.opt.n.replace(/ Bloodline$/, '')).replace(/^./, c => c.toUpperCase()) + '|' + p.n.replace(/’/g, "'")]; if (x) add(p.n, x, bloodLevel(levels.get('Sorcerer'))); }
  if (disciple && !levels.get('Sorcerer') && !levels.get('Bloodrager')) add('Dragon Disciple: claws', bloodClaws('1d6 of your energy type'), disciple);
  for (const f of countedFeats()) { const m = /^Eldritch Heritage \((.+?)(?: bloodline)?\)$/i.exec(f.n); if (m) for (const [k, x] of Object.entries(BLOOD_POWERS)) if (lc(k.split('|')[0]) === lc(m[1])) add(f.n, x, C.level - 2); } // "treat your sorcerer level as equal to your character level - 2"
  if (/^Shapechange/.test(C.school || '')) add('Battleshaping', ['bite 1d6 | claw 1d4 | gore 1d6', 'battleshaping', { enh: n => Math.floor(n / 4) }], levels.get('Wizard') || 0);
  for (const [cls, arch, at, t, when, o] of NATURAL_CLASS) { const n = levels.get(cls) || 0; if (n >= at && (!arch || hasArch(arch))) add(arch || cls, [t, when, o], n); }
  return out;
}
const sizeSteps = (dice, k) => { for (; k > 0; k--) dice = DIE_UP[dice] || dice; for (; k < 0; k++) dice = DIE_DOWN[dice] || dice; return dice; };
const NATURAL_ATTACK = /^(?:(\d) )?([a-z]+(?: [a-z]+)?) (\d*d?\d+)(\*?)(\^?)(?:\/([\d-]+\/x\d|x\d))?(?: \+(.*))?$/;
/** One source's attacks: [{ count, name, dice, secondary, big, crit, adds, alt }]; alt: the number of the alternative. */
const readNatural = t => t.split(' | ').flatMap((alt, i, all) => alt.split('; ').map(x => { const m = NATURAL_ATTACK.exec(x); return { count: +(m[1] || 1), name: m[2], dice: m[3], secondary: !!m[4], big: !!m[5], crit: m[6] || 'x2', adds: m[7] || '', alt: all.length > 1 ? i + 1 : 0 }; }));
function naturalRows(M, others = []) {
  const now = SIZE_ORDER.indexOf(grownSize()), typed = new Set([...C.attacks.map(a => lc(singular(a.base || a.weapon || a.name || ''))), ...others.map(a => lc(a.base))]);
  const bites = BIGGER_BITE.filter(k => classOptionsHeld().some(o => natKey(o.r.n) === natKey(k))).length;
  const all = naturalSources().flatMap(s => readNatural(s.t).map(a => { const base = r20Cap(singular(a.name)), up = now - SIZE_ORDER.indexOf(s.own ? sizeNameNow() || 'Medium' : 'Medium') + (base === 'Bite' && s.when === 'rage' ? bites : 0) + (featParamFor('Improved Natural Attack', base) ? 1 : 0);
    return Object.assign(a, { s, base, dice: sizeSteps(a.dice, up), key: `${base}|${s.when}|${a.alt}` }); }));
  // the same attack from two sources is one attack: the stronger one counts
  const best = new Map(); for (const a of all) if (!typed.has(lc(a.base))) { const b = best.get(a.key); if (!b || dieAvg(a.dice) * (a.secondary ? 0.99 : 1) > dieAvg(b.dice) * (b.secondary ? 0.99 : 1)) best.set(a.key, a); }
  const rows = [...best.values()], together = a => rows.filter(b => a.alt ? b.s === a.s && b.alt === a.alt : !b.alt && (!b.s.when || b.s.when === a.s.when)).reduce((t, b) => t + b.count, 0);
  return rows.map(a => ({ weapon: r20Cap(a.name) + (a.count > 1 ? ` (${a.count})` : '') + (a.s.when ? ` (${a.s.when})` : ''), base: a.base, cls: 'Natural', hand: a.secondary ? 'nat2' : 'nat1', natural: a.secondary ? 'secondary' : 'primary', only: together(a) === 1 && !others.length && !a.s.dmgAbil, mult: a.big ? 1.5 : 0,
    abil: a.s.abil || (hasFeat('Weapon Finesse') && M.Dex > M.Str ? 'Dex' : 'Str'), dmgAbil: a.s.dmgAbil || a.s.abil || 'Str', enh: Math.max(amuletOfFists(), a.s.enh ? a.s.enh(a.s.n) : 0), dmg: a.dice, crit: a.crit, its: Array(a.count).fill(0),
    note: [a.s.src, a.alt && 'one or the other', a.adds && (/^(as|one|not|attacks|reach)\b/.test(a.adds) ? a.adds : `a hit adds ${a.adds}`), !a.secondary && 'next to a weapon attack: −5 and half Str'].filter(Boolean).join('; ') + '.' }));
}
