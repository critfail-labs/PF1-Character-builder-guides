/* ---------- AC, saves and CMB from class features ----------
   CLASS_AC lists the class and archetype features that raise AC all the time in the right armor: an ability bonus
   ("the monk adds his Wisdom bonus to his AC and CMD"), a bonus that grows with level, or both. calc() adds them as
   effects once the ability scores are known, so breakdowns, CMD, touch and flat-footed AC and the Foundry export all
   follow. Features that need a stance, a rage, a panache point or a spell are left to the player (misc bonuses).
   "Unencumbered" is taken as true: carried load isn't tracked (31-speed.js). Row fields:
     cls    class names                      arch   archetype that grants it         repl   feature an archetype can replace
     at     class level it starts            armor  heaviest armor it works in (default none)       shield  true: works with one
     abil   ability whose bonus counts (a function when it depends on the build)     cap    true: at most the class level
     type   bonus type of the ability part (default untyped)                         up     class level => the growing part
     half   () => true: outside that armor it still gives half the ability bonus, to AC only (not CMD)
     upType its bonus type (default dodge)   monk   levels of all rows marked monk count together, and only one of them applies
     notMonk its growing part doesn't stack with that of the monk rows: the higher one counts */
const everyFrom = (first, each, max) => n => n < first ? 0 : Math.min(max || 99, 1 + Math.floor((n - first) / each));
const CLASS_AC = [
  { cls: ['Warpriest'], arch: 'Sacred Fist', n: 'AC bonus', abil: 'Wis', up: everyFrom(4, 4, 5), monk: true },
  { cls: ['Kineticist'], arch: 'Elemental Ascetic', n: 'AC bonus', at: 2, abil: 'Wis', up: everyFrom(6, 4), upType: 'untyped', monk: true },
  // a water dancer and a scaled fist use Charisma for the effects of monk features
  { cls: ['Monk', 'Monk (Unchained)'], n: 'AC bonus', repl: 'ac bonus', abil: () => hasArch('Water Dancer') || hasArch('Scaled Fist') ? 'Cha' : 'Wis', up: everyFrom(4, 4, 5), upType: 'untyped', monk: true },
  { cls: ['Monk'], arch: 'Water Dancer', n: "nereid's grace", abil: 'Cha', cap: true, type: 'dodge', shield: true },
  { cls: ['Fighter'], arch: 'Warlord', n: 'battle bravado', at: 3, abil: 'Cha', up: everyFrom(7, 4, 3) },
  // the Jungle Lord text says "AC and his CMB"; read as CMD, like the Sword-Devil's word for word twin
  { cls: ['Ranger'], arch: 'Jungle Lord', n: 'hardened by nature', at: 4, abil: 'Wis', up: everyFrom(6, 3, 5) },
  { cls: ['Ranger'], arch: 'Sword-Devil', n: 'untouchable', at: 4, abil: 'Cha', up: everyFrom(6, 3, 5) },
  { cls: ['Paladin'], arch: 'Hidden Perfection God Paladin', n: 'confident defense', armor: 'light', abil: 'Cha', cap: true, type: 'dodge' },
  { cls: ['Magus'], arch: 'Kensai', n: 'canny defense', armor: 'light', abil: 'Int', cap: true, type: 'dodge' },
  { cls: ['Magus'], arch: 'Hidden Name 103 Dancer', n: 'canny defense', armor: 'light', abil: 'Int', cap: true, type: 'dodge' },
  { cls: ['Duelist'], n: 'canny defense', armor: 'light', abil: 'Int', cap: true, type: 'dodge' },
  { cls: ['Gunslinger'], n: 'nimble', repl: 'nimble', armor: 'light', shield: true, up: n => stepHeld('Gunslinger', 'nimble')(n) },
  { cls: ['Swashbuckler'], n: 'nimble', repl: 'nimble', armor: 'light', shield: true, up: everyFrom(3, 4, 5) },
  { cls: ['Shifter'], n: 'defensive instinct', repl: 'defensive instinct', at: 2, abil: 'Wis', half: () => !metalArmor().length, up: everyFrom(4, 4, 5), upType: 'untyped', notMonk: true },
  { cls: ['Student of Perfection'], n: 'AC bonus', armor: 'light', shield: true, up: everyFrom(1, 4, 3) },
  { cls: ['Fighter'], arch: 'Free Hand Fighter', n: 'elusive', armor: 'light', shield: true, up: everyFrom(3, 4) },
  { cls: ['Legendary Samurai'], arch: 'Alternate feature: AC Bonus', n: 'AC bonus', abil: () => lsAbil(), up: everyFrom(4, 4, 5), upType: 'untyped' },
  { cls: ['Legendary Samurai'], arch: 'Master Striker', n: 'AC bonus', armor: 'light', abil: () => lsAbil(), cap: true },
  { cls: ['Psychic'], n: 'self-perfection', abil: 'Wis', when: () => hasOption('Psychic', 'Self-Perfection') },
  { cls: ['Stalwart Defender'], n: 'AC bonus', armor: 'heavy', shield: true, up: everyFrom(1, 3, 4) },
];

/** Those features as effects. The same ability bonus of the same type counts once (two classes that both add Wisdom). */
function classAC(R, E) {
  const worn = ARMOR_RANK[R.armor || 'none'], shield = shieldInUse(E), out = [], seen = new Set();
  const rows = CLASS_AC.flatMap(r => r.cls.map(c => ({ r, c, n: levelsIn(c, C.level) }))).filter(({ r, c, n }) => n >= (r.at || 1) && classRowOn(r, c));
  const robe = gearLevels('monk'), monkLevels = sharedSum(rows.filter(x => x.r.monk).map(x => [x.c, x.n])) + robe; let monkDone = false; // 36-gear-levels.js
  if (robe && monkLevels === robe && worn <= ARMOR_RANK.none && !shield) out.push({ t: 'ac', type: 'untyped', v: everyFrom(4, 4, 5)(robe), src: "Monk's robe: AC bonus of a 5th-level monk", once: 'monk' });
  for (const { r, c, n } of rows) {
    const off = worn > ARMOR_RANK[r.armor || 'none'] || (shield && !r.shield);
    if ((off && !r.half) || (r.monk && monkDone)) continue;
    if (r.monk) monkDone = true;
    const src = `${r.arch || c}: ${r.n}`, up = r.up ? r.up(r.monk ? monkLevels : n) : 0;
    if (r.abil) { const a = typeof r.abil === 'function' ? r.abil() : r.abil, type = r.type || 'untyped', v = off ? (r.half() ? Math.floor(R.mod[a] / 2) : 0) : r.cap ? Math.min(n, R.mod[a]) : R.mod[a];
      if (v > 0 && !seen.has(a + type)) { seen.add(a + type); out.push({ t: 'ac', type, v, src: `${src} (${off ? 'half ' : ''}${a})`, noCmd: off }); } }
    if (up) out.push({ t: 'ac', type: r.upType || 'dodge', v: up, src, once: r.monk || r.notMonk ? 'monk' : r.repl === 'nimble' && gestaltOn() ? 'nimble' : '' }); // nimble on both sides of a gestalt character: the faster one
  }
  const best = new Map(); for (const e of out) if (e.once && !(best.has(e.once) && best.get(e.once).v >= e.v)) best.set(e.once, e);
  return out.filter(e => !e.once || best.get(e.once) === e);
}
/* Class features that add an ability bonus (if any) to saves, initiative or a skill, from class level 2 on (or at). */
const CLASS_SAVES = [
  { cls: 'Paladin', n: 'divine grace', t: 'saves', abil: 'Cha' }, { cls: 'Antipaladin', n: 'unholy resilience', t: 'saves', abil: 'Cha' },
  { cls: 'Mesmerist', n: 'towering ego', t: 'will', abil: 'Cha' }, { cls: 'Inquisitor', n: 'cunning initiative', t: 'init', abil: 'Wis' },
  { cls: 'Heritor Knight', n: "heritor's honor", t: 'will', abil: 'Cha', unless: ['Paladin', 'Antipaladin', 'Mesmerist'] }, // doesn't stack with those
  { cls: 'Shieldmarshal', n: 'eye for detail', t: 'skill:Perception', abil: 'Int', at: 1 }, { cls: 'Shieldmarshal', n: 'eye for detail', t: 'skill:Sense Motive', abil: 'Int', at: 1 },
];
const classSaves = R => CLASS_SAVES.filter(r => levelsIn(r.cls, C.level) >= (r.at || 2) && !(r.unless || []).some(c => levelsIn(c, C.level) >= 2) && modsFor(r.cls, R.mod)[r.abil] > 0 && !replacedBy(r.n))
  .map(r => ({ t: r.t, type: 'untyped', v: modsFor(r.cls, R.mod)[r.abil], src: `${r.cls}: ${r.n} (${(castingRows(r.cls).find(x => x.all) || {}).cast || r.abil})` }));
/* Class features that are a plain number by class level, shown wherever such an effect shows (damage reduction with the
   defenses, skills on the skill list). Fields as in CLASS_AC; t and vs are the effect's
   target (or targets) and what overcomes it; type its bonus type (default untyped);
   own: true for a bonus that adds to others of its type. Prestige classes: 35-prestige.js. */
const halfLevel = n => Math.max(1, Math.floor(n / 2));
const CLASS_EFFECTS = [
  ...['Barbarian', 'Barbarian (Unchained)'].flatMap(cls => [
    { cls, arch: 'Invulnerable Rager', n: 'invulnerability', t: 'dr', vs: '—', at: 2, v: n => Math.floor(n / 2) },
    { cls, n: 'damage reduction', repl: 'damage reduction', when: () => !['Mad Dog', 'Jungle Rager'].some(hasArch), t: 'dr', vs: '—', at: 7, v: everyFrom(7, 3, 5) }]), // those two gain it later (39-archetype-fx.js)
  { cls: 'Bloodrager', n: 'damage reduction', repl: 'damage reduction', t: 'dr', vs: '—', at: 7, v: everyFrom(7, 3, 5) },
  { cls: 'Bloodrager', arch: 'Enlightened Bloodrager', n: 'damage reduction', t: 'dr', vs: '—', at: 10, v: n => n >= 16 ? 2 : 1 },
  { cls: 'Investigator', n: 'trapfinding', repl: 'trapfinding', t: 'skill:Disable Device', at: 1, v: halfLevel },
  { cls: 'Sorcerer', arch: 'Crossblooded', n: 'conflicting urges', t: 'will', at: 1, v: () => -2 },
  { cls: 'Inquisitor', n: 'stern gaze', repl: 'stern gaze', t: ['skill:Intimidate', 'skill:Sense Motive'], type: 'morale', at: 1, v: halfLevel },
  { cls: 'Skald', n: 'damage reduction', repl: 'damage reduction', t: 'dr', vs: '—', at: 9, v: everyFrom(9, 5, 3) },
  // a kineticist's defense talent comes from the primary element at 2nd level (without burn)
  { cls: 'Kineticist', n: 'flesh of stone', repl: 'elemental defense', t: 'dr', vs: 'adamantine', at: 2, v: n => Math.floor(n / 2), when: () => kinDefense('earth') },
  { cls: 'Kineticist', n: 'shroud of water', repl: 'elemental defense', t: 'ac', type: 'armor', at: 2, v: n => 4 + Math.floor((n - 2) / 4), when: () => kinDefense('water') },
  { cls: 'Skald', n: 'bardic knowledge', repl: 'bardic knowledge', t: 'skill:Knowledge', at: 1, v: halfLevel },
  { cls: 'Mesmerist', n: 'consummate liar', repl: 'consummate liar', t: 'skill:Bluff', at: 1, v: halfLevel },
  { cls: 'Occultist', n: 'magic item skill', repl: 'magic item skill', t: 'skill:Use Magic Device', at: 2, v: halfLevel },
];
const kinDefense = el => (kinElements()[0] || {}).el === el;
const classEffects = () => [...CLASS_EFFECTS, ...PRESTIGE_EFFECTS].map(r => ({ r, n: levelsIn(r.cls, C.level) })).filter(({ r, n }) => n >= r.at && classRowOn(r))
  .flatMap(({ r, n }) => [].concat(r.t).map(t => ({ t, type: r.type || 'untyped', v: r.v(n), vs: r.vs, own: r.own, src: `${r.arch || r.cls}: ${r.n}`, cls: r.cls, feat: r.n })));
/** What a monk's levels add when they count in full as base attack bonus, for flurry of blows and maneuver training
    (CMB, not CMD). The unchained monk has full base attack bonus instead. With gestalt the monk side must beat the other side's base attack bonus. */
const monkBabGain = bs => {
  const n = levelsTaken('Monk'); if (!n) return 0; const gain = optOn('frac') ? Math.ceil(n * (1 - fracBab('Monk'))) : n - progRow('Monk', n)[1];
  return bs.sides ? Math.max(0, ...bs.sides.filter(s => s.held.some(([c]) => c === 'Monk')).map(s => s.bab + gain - bs.bab)) : gain;
};
function maneuverTraining(bs) {
  const v = levelsIn('Monk', C.level) < 3 || replacedBy('maneuver training') ? 0 : monkBabGain(bs);
  return v > 0 ? [{ t: 'cmb', type: 'untyped', v, src: 'Monk: maneuver training (monk level as base attack bonus)' }] : [];
}
/** Shield Focus and Greater Shield Focus raise the AC of the shield in use, so without a shield they give nothing. */
const shieldGear = () => C.gear.some(g => !g.off && !g.forComp && /\bac shield \+/i.test(g.effects || ''));
const shieldFocusEffect = () => shieldGear() ? 'AC shield +1' : '';
