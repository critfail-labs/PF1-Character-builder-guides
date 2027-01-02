/* ---------- land speed ----------
   R.speed starts from the race's base speed, adds every "speed" effect (race, feats, gear, misc bonuses and the
   fast-movement class features below), then slows it for medium or heavy armor (Core Rulebook, Armor: 30 ft. becomes
   20, 20 becomes 15). Carried load is not counted: the builder shows gear, not what is on the mule or in the bag.

   FAST_MOVE and FULL_SPEED are the whole rule list. One row per class or archetype feature that is always on; features
   that need a rage, a stance, a panache point or a choice are left to the player (Gear tab, misc bonuses). Row fields:
     cls    class names (checked against the classes held)      arch  archetype that grants it
     repl   feature name an archetype can replace               ft    (class level, class) => feet, 0 when not yet gained
     armor  heaviest armor it works in: none, light, medium, heavy (default heavy)
     type   bonus type (default untyped)                        same  "fast movement" that doesn't stack with another one */
const ARMOR_RANK = { none: 0, light: 1, medium: 2, heavy: 3 };
const fromLevel = (lvl, ft) => n => n >= lvl ? ft : 0;
const FAST_MOVE = [
  { cls: ['Barbarian', 'Barbarian (Unchained)', 'Bloodrager'], n: 'fast movement', repl: 'fast movement', armor: 'medium', ft: fromLevel(1, 10), same: true },
  { cls: ['Monk', 'Monk (Unchained)'], n: 'fast movement', repl: 'fast movement', armor: 'none', noShield: true, type: 'enhancement',
    ft: (n, c) => parseInt(colAt(c, 'Fast Movement', Math.min(20, n + levelsIn('Student of Perfection', C.level)))) || 0 },
  { cls: ['Hinterlander'], n: 'fast movement', ft: fromLevel(2, 10) },
  { cls: ['Hidden Lion Spy'], n: 'expeditious advance', armor: 'light', ft: fromLevel(4, 10) },
  { cls: ['Barbarian', 'Barbarian (Unchained)'], arch: 'Armored Hulk', n: 'improved armored swiftness', ft: fromLevel(5, 10) },
  { cls: ['Cavalier'], arch: 'Herald Squire', n: 'fleet of foot', armor: 'medium', ft: fromLevel(2, 10), same: true },
  { cls: ['Cavalier'], arch: 'Charger', n: 'courser', armor: 'medium', ft: fromLevel(4, 10) },
  { cls: ['Spiritualist'], arch: 'Exciter', n: 'fast movement', armor: 'medium', ft: fromLevel(1, 10), same: true },
  { cls: ['Druid'], arch: 'Plains Druid', n: 'run like the wind', armor: 'light', ft: fromLevel(3, 10) },
  { cls: ['Samurai'], arch: 'Warrior Poet', n: 'exodus of Hidden Elf Isle', armor: 'light', type: 'untyped', ft: n => 10 * Math.min(3, pickedFor('Samurai', 'flourish', n).filter(x => x === 'Exodus of Hidden Elf Isle').length) },
  { cls: ['Fighter'], arch: 'Skirmisher', n: 'skirmisher speed', armor: 'light', type: 'enhancement', ft: n => n >= 7 ? 10 : n >= 3 ? 5 : 0 },
  { cls: ['Fighter'], arch: 'Mobile Fighter', n: 'fleet footed', ft: fromLevel(15, 10) },
  { cls: ['Samurai'], arch: 'Ward Speaker', n: 'jinushigami', type: 'enhancement', ft: n => n >= 9 ? 20 : 10 },
  { cls: ['Swashbuckler'], arch: 'Azatariel', n: 'battle dance', armor: 'light', type: 'enhancement', ft: n => n >= 3 ? 10 * (1 + Math.floor((n - 3) / 4)) : 0 },
  { cls: ['Swashbuckler'], arch: 'Courser', n: 'swift target', armor: 'light', ft: n => n >= 4 ? 10 : 5 }, // while a panache point is left
  { cls: ['Bard'], arch: 'Flamesinger', n: 'wildfire', type: 'enhancement', ft: n => n >= 2 ? Math.min(25, 5 * (1 + Math.floor((n - 2) / 4))) : 0 },
];
// Armor that doesn't slow: at (class level) the wearer moves at full speed in `armor`; `plus` gives back that many feet instead.
const FULL_SPEED = [
  { cls: 'Fighter', when: () => !trainingLost('armor').has(1), armor: 'medium', at: 3 }, { cls: 'Fighter', when: () => !trainingLost('armor').has(2), armor: 'heavy', at: 7 }, // armor training 1 and 2 (63-martial.js)
  { cls: 'Fighter', arch: 'Hidden Old Empire: Hidden Name 94 Duelist', armor: 'medium', at: 7 }, { cls: 'Fighter', arch: 'Hidden Old Empire: Hidden Name 94 Duelist', armor: 'heavy', at: 15 },
  { cls: 'Cavalier', arch: 'Emissary', armor: 'medium', at: 1 },
  { cls: 'Vigilante', arch: 'Faceless Enforcer', armor: 'heavy', at: 16 }, { cls: 'Vigilante', arch: 'Faceless Enforcer', armor: 'heavy', at: 8, plus: 5 },
  ...['Barbarian', 'Barbarian (Unchained)'].flatMap(cls => ['medium', 'heavy'].map(armor => ({ cls, arch: 'Armored Hulk', armor, at: 2, plus: 5 }))),
  ...['medium', 'heavy'].map(armor => ({ cls: 'Bloodrager', arch: 'Steelblood', armor, at: 2, plus: 5 })),
];
FULL_SPEED.push({ cls: 'Slayer', armor: 'heavy', at: 10, when: () => hasOption('Slayer', 'Armored Swiftness') }, { cls: 'Vigilante', armor: 'medium', at: 8, when: () => hasOption('Vigilante', 'Armor Skin') },
  { cls: 'Vigilante', armor: 'heavy', at: 16, when: () => hasOption('Vigilante', 'Armor Skin') && hasOption('Vigilante', 'Heavy Training') }, ...['medium', 'heavy'].map(armor => ({ cls: 'Oracle', armor, at: 10, when: () => hasOption('Oracle', 'Lame') })));
const hasArch = n => (C.archetypes || []).some(a => lc(a) === lc(n));
// a row of these lists (and of CLASS_AC, 32-class-bonuses.js) applies: its archetype is taken, or (class feature) no archetype replaces it; when: () => a further condition
const classRowOn = (r, cls) => (!r.when || r.when()) && (r.arch ? hasArch(r.arch) : !(r.repl && replacedBy(r.repl, cls)));

const shieldInUse = E => E.some(e => e.t === 'ac' && e.type === 'shield' && e.v > 0 && /^Gear: /.test(e.src));

/** Class features that raise land speed, as effects (so breakdowns and the Foundry export list them by name). */
function fastMovement(armor, E) {
  const worn = ARMOR_RANK[armor || 'none'], shield = shieldInUse(E); let same = false; const out = [];
  for (const r of FAST_MOVE) for (const c of r.cls) {
    const n = levelsIn(c, C.level); if (!n || !classRowOn(r) || worn > ARMOR_RANK[r.armor || 'heavy'] || (r.noShield && shield)) continue;
    const v = r.ft(n, c); if (!v || (r.same && same)) continue; if (r.same) same = true;
    out.push({ t: 'speed', v, type: r.type || 'untyped', src: `${r.arch || c}: ${r.n}` });
  }
  out.push(...borrowedSpeed(worn)); // an Orthodoxy Soul's (57-soul-orthodoxy.js)
  out.push(...optionSpeed(worn)); // an oracle's revelation (66-option-effects.js)
  // Fleet: +5 ft. each time it is taken, in light or no armor (unless the player typed its effect on the Feats tab)
  const fleet = chosenFeats().filter(f => /^fleet$/i.test(f.n)); if (fleet.length && worn <= ARMOR_RANK.light && !(C.featFx || {})[fleet[0].n]) out.push({ t: 'speed', v: 5 * fleet.length, type: 'untyped', src: 'Feat: ' + fleet[0].n });
  return out;
}
/** Races whose speed armor never changes: dwarf and duergar (Slow and Steady), custom Medium races with Slow Speed. */
function raceNeverSlowed() {
  if (builtLand()) return raceQ('speed') === 'Slow Speed' && raceSizeName() === 'Medium';
  const rep = stdReplaced(); return raceTraitsOf((RACE.get(lc(C.race.std)) || {}).n).some(t => t.kind === 'standard' && !rep.has(lc(t.n)) && /speed is never modified by armor/i.test(t.text || ''));
}
/** Which armor weights this character wears at full speed: { medium, heavy }. */
function fullSpeedIn() {
  const all = raceNeverSlowed(), can = w => all || FULL_SPEED.some(r => !r.plus && r.armor === w && levelsIn(r.cls, C.level) >= r.at && classRowOn(r));
  return { medium: can('medium'), heavy: can('heavy') };
}
// Speed in medium or heavy armor: two thirds, rounded up to 5 feet (matches the Core Rulebook table for every speed)
const armorSpeed = ft => ft > 0 ? Math.min(ft, 5 * Math.ceil(Math.floor(ft / 5) * 2 / 3)) : ft;

/** Your race's land speed. */
const ownLand = () => builtLand() || (raceSpeeds().land || {}).ft || (RACE.get(lc(C.race.std)) || {}).speed || 30;
/** R.speed: { total, parts, free: { medium, heavy } }. E already holds fastMovement()'s effects. */
function landSpeed(R, E) {
  const form = formNow(), body = !!form && form.land != null, base = body ? form.land : ownLand();
  const s = stat([{ src: body ? 'Form' : 'Race base speed', v: base }], t => t === 'speed', E); s.free = fullSpeedIn();
  if (!['medium', 'heavy'].includes(R.armor) || s.free[R.armor]) return halfSpeed(s);
  const plus = Math.max(0, ...FULL_SPEED.filter(r => r.plus && r.armor === R.armor && levelsIn(r.cls, C.level) >= r.at && classRowOn(r)).map(r => r.plus));
  const cut = Math.min(s.total, armorSpeed(s.total) + plus) - s.total;
  if (cut) { s.parts.push({ src: `${r20Cap(R.armor)} armor slows you`, v: cut, type: 'armor', on: true }); s.total += cut; }
  return halfSpeed(s);
}
/** Half speed from a condition on the Play screen (38-table-effects.js), rounded down to 5 feet. */
function halfSpeed(s) { if (tableFlag('half')) { const v = 5 * Math.floor(s.total / 10) - s.total; s.parts.push({ src: tableConds().some(c => (c[3] || {}).half) ? 'Condition: half speed' : 'Half speed', v, type: 'penalty', on: true }); s.total += v; } return s; }
