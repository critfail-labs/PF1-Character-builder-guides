/* ---------- What a plan picks, up to 20th level ----------
   A plan's own words rarely name every feat, talent, spell and item up to 20th level; Quick build then picks what is
   missing. PLAN_PICKS (54-plan-picks-data.js) names it, for a guide's plans and for our own alike:
     { guide file, or 'workshop': { plan name: { f, o, sk, sp, use, inc, g } } }, every part may be left out
       f    feats by the level of their slot:                { 7: 'Iron Will', 9: 'Dodge; Mobility' }
       o    class picks by the name the Class tab gives them: { 'Rogue talent': 'Fast Stealth; Combat Trick' }, in the order taken
       sk   skills that get ranks before any other:           'Spellcraft; Perform (string)'
       sp   spells by spell level, the most wanted first:     { 1: 'Shield; Mage Armor; Mage Armor' } (twice: prepared twice);
            with two casting classes by class:                { Wizard: { 1: ... }, Cleric: { 1: ... } }
       use  a list of SPELL_SETS that goes on where sp ends:  'wizard control', or by class like sp
       inc  ability increases by level:                       { 16: 'Wis' }
       g    gear by the level it is bought at:                { 5: 'Blinkback Belt; Signal flag (10 gp)', 12: '+2 flaming longsword; Wand of Fly' }; "(yours)" after a
            name: you wear it, though the kit gives such a thing to the companion
   Names are separated by semicolons, since many have a comma. The plan's own feats come first; a pick that isn't legal at a
   level is passed over there, and what is still open is filled in as before. tools/check_plans.js shows what a plan leaves
   open and which names here don't work; tools/plan_picks.py puts such lists into the data file. */

const NO_PICKS = {};
/** The entry of the plan being followed, or an empty one. */
function planPicks() {
  const fp = focusPath(); if (!fp) return NO_PICKS; const own = /^workshop:(.*)$/.exec(fp.bp.n);
  const row = own && GESTALT_PLANS.find(x => x.n === own[1]); if (row) return row.pk || NO_PICKS; // 53-gestalt.js
  return (PLAN_PICKS[own ? 'workshop' : fp.g.guide] || NO_PICKS)[own ? own[1] : fp.bp.name] || NO_PICKS;
}
const pickNames = text => S(text).split(';').map(s => s.trim()).filter(Boolean);

/** Feats named for a slot of this level; all of them without a level. */
const plannedFeats = lvl => Object.entries(planPicks().f || {}).filter(([l]) => lvl == null || +l === +lvl).flatMap(([, t]) => pickNames(t));
/** Class picks named under a label ("Rogue talent"), in the order taken. */
function plannedPicks(label) {
  const o = planPicks().o, k = o && Object.keys(o).find(k => lc(k) === lc(label)); return k ? pickNames(o[k]) : [];
}
/** The first of the names that is on the list and not held yet (as often as it is named), or null. */
function firstPlanned(names, recs, have) {
  const held = new Map(); for (const x of have) held.set(planName(x), (held.get(planName(x)) || 0) + 1);
  for (const name of names) {
    const n = planName(name), left = held.get(n) || 0; if (left) { held.set(n, left - 1); continue; } // this mention is taken already
    const r = recs.find(r => planName(r.n) === n); if (r) return r;
  }
  return null;
}
/** Spells named for a caster's spell level, the most wanted first. */
function plannedSpells(cls, s) {
  const { sp, use } = planPicks(), of = x => x && typeof x === 'object' && x[cls] !== undefined ? x[cls] : x;
  const own = of(sp) || {}, set = SPELL_SETS[typeof of(use) === 'string' ? of(use) : ''] || {}, mine = pickNames(own[s]);
  return [...mine, ...pickNames(set[s]).filter(n => !mine.some(m => lc(m) === lc(n)))];
}
const plannedIncreases = () => { for (const [l, a] of Object.entries(planPicks().inc || {})) C.increases[l] = a; };

/* ----- gear ----- */
/** A named item as a line of a kit (67-kits.js): "Blinkback Belt", "+2 flaming longsword", "Wand of Fly",
    "Headband of Mental Prowess +2 (Int and Wis)", or with its price what the
    data has none for: "Signal flag (10 gp)". "(yours)" after a name: you wear it, though the
    kit gives such a thing to the companion. It has "bad" when it can't be bought. */
function plannedItem(name) {
  if (/ \(yours\)$/.test(name)) return Object.assign(plannedItem(name.slice(0, -8)), { yours: true });
  const priced = /^(.+?) \(([\d,]+) gp\)$/.exec(name); if (priced) return kitLine(priced[1], 1, +priced[2].replace(/,/g, ''), findItem(priced[1]) || null);
  const which = /^(.+?) \(([^()]+)\)$/.exec(name), option = which && (optionTable(which[1]) || {})[which[2]]; // 36-gear-options.js
  if (option) { const line = kitItem(which[1]); if (!line.bad) line.row.effects = [].concat(option)[0]; return line; }
  const A = readArms(name);
  if (A && !(ITEM.get(lc(name)) || {}).slot) { // not "Celestial Armor", an item of its own
    const recipe = { mode: A.mode, base: A.e.n, enh: A.enh, mw: A.mw, mat: A.mat, abil: A.abil.map(it => it.n) }, Q = armsQuote(recipe);
    if (A.left || !Q.name || Q.problems.length) return { name, bad: A.left ? `"${A.left}" isn't known` : Q.problems.join('; ') || 'no price' };
    return kitLine(Q.name, 1, Q.total, Q.base, { arms: A.mode, row: { effects: Q.effects || '', made: Object.assign(recipe, { full: Q.mundane }) } });
  }
  const m = /^(potion|scroll|wand) of (.+)$/i.exec(name), spell = m && spellNamed(m[2]);
  if (spell) { // from the class that makes it cheapest
    const made = castingClasses().filter(c => spellLevelFor(spell, c) != null).map(c => kitItem(`${m[1][0].toUpperCase()}:${c}/${spell.n}`)).filter(l => !l.bad).sort((a, b) => a.gp - b.gp)[0]; if (made) return made; }
  const worn = lc((findItem(name) || {}).slot);
  const line = kitItem(name); if (!line.bad && !line.gp) return { name, bad: 'no price: say which kind' }; // "Rod of Metamagic, Persistent" comes in three
  return Object.assign(line, /^(armor|shield)$/.test(worn) && { arms: worn });
}
/** An eidolon or phantom shares its master's magic item slots. */
const slotsShared = () => heldClasses().some(([c]) => /^(eidolon|phantom)$/.test(PETS[petLike(c)] || ''));
/** Does the plan's item do what the creature's did, so that it is meant for the creature? Another version of the same thing, or a belt that gives Strength too. */
const sameJob = (was, now) => { const stem = n => lc(n).replace(/ \+\d.*$/, ''), strong = /^belt of (?:giant strength|physical (?:might|perfection))/i; return stem(was) === stem(now) || strong.test(was) && strong.test(now); };
/** Takes away what was bought for the same place: the armor for an armor, the plain sword for the better one, the belt for a
    belt, the lesser version of the same thing first. named: what the plan named at earlier levels (two pistols of one level are a pair). */
function clearPlaceFor(line, named = []) {
  const mode = line.arms, place = wornSlot(line.row), base = lc((line.rec || {}).n), of = g => (g.made || {}).mode || (/^(armor|shield)$/i.exec((findItem(g.item) || {}).slot || '') || [])[1]?.toLowerCase() || (readArms(g.item) || {}).mode, out = [];
  if (mode === 'weapon') out.push(...C.gear.filter(g => (g.kit || named.includes(g)) && of(g) === 'weapon' && lc((weaponOf(g.item).w || {}).n) === base).slice(0, 1));
  else if (mode) out.push(...C.gear.filter(g => of(g) === mode));
  else if (place) {
    const stem = n => lc(n).replace(/ \+\d.*$/, ''), same = g => stem(g.item) === stem(line.row.item), worn = C.gear.filter(g => (!g.forComp || slotsShared()) && wornSlot(g) === place).sort((a, b) => same(b) - same(a) || !!b.kit - !!a.kit || a.market - b.market);
    out.push(...worn.slice(0, Math.max(worn.filter(same).length, worn.length + 1 - slotRoom(place))));
  }
  if (mode === 'armor') out.push(...C.gear.filter(g => /^Bracers of Armor/i.test(g.item || '')));
  C.gear = C.gear.filter(g => !out.includes(g)); return out;
}
/** Is this weapon from the kit only a spare, because the plan names its own? Then no gold goes into it: it isn't used in any attack, or the plan's is the better one. */
function spareWeapon(g) {
  const weapon = x => x.made ? x.made.mode === 'weapon' : !!weaponOf(x.item).w; if (!g.kit || !weapon(g)) return false;
  const named = C.gear.filter(x => !x.kit && weapon(x)); return !!named.length && (!C.attacks.some(a => a.weapon === g.item) || named.some(x => x.market >= g.market));
}
/** Buys the plan's gear up to this level, after the kit and before the upgrades. It stands first on the list, so when the
    money runs out the kit's things go back and these stay (qbSellBack). An item dearer than the money left for the plan's gear is left out. */
function buyPlanned() {
  let purse = +C.wealth || 0; const got = [], at = new Map();
  for (const [l, text] of Object.entries(planPicks().g || {}).sort((a, b) => a[0] - b[0])) if (+l <= C.level) for (const name of pickNames(text)) {
    const line = plannedItem(name); if (line.bad || line.gp > purse) continue;
    const gone = clearPlaceFor(line, got.filter(g => at.get(g) < +l)), was = gone.find(g => C.attacks.some(a => a.weapon === g.item)); purse -= line.gp; for (const g of gone) if (got.includes(g)) { purse += +g.market || 0; got.splice(got.indexOf(g), 1); }
    const row = Object.assign(JSON.parse(JSON.stringify(line.row)), was && was.hand && { hand: was.hand }, !line.yours && gone.some(g => g.forComp && sameJob(g.item, line.row.item)) && { forComp: true }); C.gear.splice(got.length, 0, row); got.push(row); at.set(row, +l);
    if (was) { for (const a of C.attacks) if (a.weapon === was.item && (a.hand === 'off') === (was.hand === 'off')) a.weapon = row.item; }
    else if (line.arms === 'weapon') C.attacks.push({ weapon: row.item, ...rowAbils(), hand: /two-handed/i.test((line.rec || {}).cat || '') ? 'two' : 'one', enh: '' });
  }
  return got;
}
