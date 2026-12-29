/* ---------- Gear kits (Gear tab) ----------
   Ready-made shopping lists: kits for the character's class (one per kind of build, at four levels of wealth),
   travel and supply kits, and the standard magic items almost every build wants. Each shows its stars against the
   others in its list, what it is for, its price and its weight; "Add to gear" puts every item on the gear list as a
   normal row (g.kit = the kit it came from), with an attack row for each weapon. Each item has a minus, an amount and a
   plus; 0 leaves the item out. See "amounts" below.
   The choices are in 67-kits-data.js; prices, weights and effects come from the rules data and the item maker.
   Plain mode shows only the travel and supply lists, without stars or advice. */
const KT = { open: null, group: 'class', cls: '', tier: 0, show: new Set(), msg: '', amounts: new WeakMap() };
const ADVANCED_GUN = /^(?:rifle|revolver|(?:double-barreled )?shotgun|pepperbox rifle)\b/i; // these load only metal cartridges
for (const x of KIT_EXTRA_ITEMS) if (!EQUIP.has(lc(x.n))) EQUIP.set(lc(x.n), x);

const KIT_BELT = { Str: 'Belt of Giant Strength', Dex: 'Belt of Incredible Dexterity', Con: 'Belt of Mighty Constitution' };
const KIT_HEAD = { Int: 'Headband of Vast Intelligence', Wis: 'Headband of Inspired Wisdom', Cha: 'Headband of Alluring Charisma' };
const kitFind = n => findItem(n) || findItem(n.replace(/'/g, '’')); // the data has both apostrophes
/** The ability a character leans on: the class's casting or key ability, else the higher of Str and Dex. */
const kitAbility = () => { const k = keyAbil(C.cls); return KIT_HEAD[k] || k === 'Con' ? k : (+C.pointBuy.Dex || 10) > (+C.pointBuy.Str || 10) ? 'Dex' : 'Str'; };

/* A line of a kit: { name, qty, gp and wt (for all of them), row (what goes on the gear list), rec, on, comp, bad } */
function kitLine(name, qty, unitGp, rec, extra) {
  const item = qty > 1 ? `${name} ×${qty}` : name;
  const row = Object.assign({ item, market: Math.round(unitGp * qty * 100) / 100, how: 'bought', effects: gearEffectGuess(name, ''), note: '' }, extra && extra.row);
  return Object.assign({ name, qty, gp: row.market, rec, row }, extra, { row, wt: gearWeight(row) });
}
const KIT_NOT_HERE = 'not in this campaign (technology level)';
/** Does negative energy heal this character, and positive energy harm it, as if it were undead? */
const healedByNegative = () => (hasArch('Knight of the Sepulcher') && levelsIn('Antipaladin', C.level) >= 5) || hasArch('Black-Blooded Oracle') || pickedFor('Oracle', 'curse')[0] === 'Lich' || [...builtTraits(), ...stdTraitsHeld(), ...altTraitsHeld()].some(t => /^negative energy affinity/i.test(t.n));
/** One item code (see the top of 67-kits-data.js) -> a line. */
function kitItem(code) {
  let s = healedByNegative() ? code.replace('/Cure ', '/Inflict ') : code, on = '', comp = false;
  if (/^[\^!]/.test(s)) { on = s[0] === '!' ? 'walks' : 'mount'; s = s.slice(1); }
  if (s[0] === '~') { comp = true; s = s.slice(1); }
  const q = /\*(\d+)$/.exec(s); const qty = q ? +q[1] : 1; if (q) s = s.slice(0, -q[0].length);
  const more = { on, comp, row: Object.assign({}, on && { on: 'mount' }, comp && { forComp: true }) };
  const cons = /^([PSW]):([^/]+)\/(.+)$/.exec(s);
  if (cons) {
    const mode = { P: 'potion', S: 'scroll', W: 'wand' }[cons[1]], recipe = { mode, cls: cons[2], spell: cons[3], cl: '' }, Q = consumableQuote(recipe);
    if (Q.problems.length) return { name: s, qty, gp: 0, wt: 0, bad: Q.problems.join('; ') };
    more.row.made = Object.assign(recipe, { cl: Q.cl, full: Q.mat }); more.spell = Q.sp.n; more.row.effects = '';
    return kitLine(Q.name, qty, Q.total, null, more);
  }
  const w = /^w:(.+)\|(\d+)$/.exec(s); if (w) return Object.assign(kitArms('weapon', w[1], +w[2]), { comp, weapon: false });
  const rec = kitFind(s); if (!rec) return { name: s, qty, gp: 0, wt: 0, bad: 'not in the reference data' };
  if (!techFits(rec)) return { name: s, qty, gp: 0, wt: 0, bad: KIT_NOT_HERE };
  const unit = rec.gp != null ? priceOf(rec) : /^[—-]?$/.test(String(rec.cost || '').trim()) ? 0 : null;
  if (unit == null) return { name: s, qty, gp: 0, wt: 0, bad: 'no single price' };
  return kitLine(rec.n.replace(/ \((Alchemical Weapons|Adventuring Gear)\)$/, m => EQUIP.has(lc(rec.n.slice(0, -m.length))) ? '' : m), qty, unit, rec, more);
}
/** A weapon, armor or shield from the item maker. bonus counts special abilities too (0 = masterwork, null = plain). */
function kitArms(mode, base, bonus, abil, flat) {
  const [b, mat] = base.split('@'); if (bonus == null) return Object.assign(kitItem(b), { arms: mode });
  let enh = bonus, list = [];
  if (abil && bonus) { const cost = qualityPrice(qItem(abil, mode)).bonus || 0; if (enh - cost >= 1) { enh -= cost; list = [abil]; } }
  if (flat && bonus > 1) list.push(flat);
  const recipe = { mode, base: b, enh, mw: true, abil: list, mat: mat || '' }, Q = armsQuote(recipe);
  if (Q.base && !techFits(Q.base)) return { name: Q.base.n, qty: 1, gp: 0, wt: 0, bad: KIT_NOT_HERE };
  if (!Q.name || Q.problems.length) return { name: base, qty: 1, gp: 0, wt: 0, bad: Q.problems.join('; ') || 'no price' };
  return kitLine(Q.name, 1, Q.total, Q.base, { arms: mode, row: { effects: Q.effects || '', made: Object.assign(recipe, { full: Q.mundane }) } });
}
// Rings, cloaks and so on that a style lists as a bonus
const kitWorn = (S, belt, head) => [
  S.cloak && `Cloak of Resistance +${S.cloak}`, S.ring && `Ring of Protection +${S.ring}`, S.nat && `Amulet of Natural Armor +${S.nat}`,
  S.fist && `Amulet of Mighty Fists +${S.fist}`, S.belt && belt && `${KIT_BELT[belt]} +${S.belt}`, S.head && head && `${KIT_HEAD[head]} +${S.head}`].filter(Boolean);

/** What gives this caster a spell back: Boro Beads work for extracts, pearls of power for prepared spells, runestones for spontaneous ones. */
function kitSpellAid(cls) {
  const K = (R.casterCalc || []).find(k => k.ci.cls === cls); if (!K) return '';
  return K.SB.spont ? 'Runestone of Power' : /^(Alchemist|Investigator)$/.test(cls) && !castingRows(cls).some(r => r.like) ? 'Boro Bead' : 'Pearl of Power';
}
/** The Strength a bought composite bow is made for (100 gp a point); an adaptive one needs no rating. */
const kitBowStr = () => (R.mod || {}).Str || 0;
const ratedBow = (item, market) => { const n = kitBowStr(); return n > 0 && /composite/i.test(item) && !/adaptive/i.test(item) ? { item: `${item} (+${n} Str)`, market: market + 100 * n } : { item, market }; };
/** With a Strength penalty a composite bow costs 2 on attack rolls (featWeaponMods, 34-feat-rules.js): the plain bow is bought. */
const kitBowName = (n, adaptive) => kitBowStr() < 0 && !adaptive ? n.replace(/^composite (l|s)/i, (_, c) => c.toUpperCase()) : n;
const kitRatedBow = l => { if (l.bad) return l; const b = ratedBow(l.name, l.gp); return Object.assign({}, l, { name: b.item, gp: b.market, row: Object.assign({}, l.row, b) }); };
/** Everything in a class theme at one level. */
const KIT_SIDE = { 4: 0, 8: 1, 12: 2 }; // the bonus of a weapon worn at the side of the main one, by level
/** Archetypes whose main power works in light or no armor only, whatever the class may wear. */
const LIGHT_ARMOR_ONLY = ['Blood Conduit'], lightOnly = () => LIGHT_ARMOR_ONLY.some(hasArch);
/** A summoner or spiritualist whose archetype gives the eidolon or phantom up: the kit's belt for it goes to the character, the rest isn't bought. */
const noCreature = cls => !!PETS[petLike(cls)] && !!petGone(cls);
const STARTING_GUNS = ['Pistol', 'Musket', 'Blunderbuss', 'Dragon pistol'], GUN_UNTIL = 'Light crossbow';
/** Archetypes that begin with a gunslinger's battered gun, beside the gunsmith feature itself. */
const GUN_ARCHETYPES = ['Gun Chemist', 'Musketeer', 'Hidden Scarred Desert Drifter', 'Steel Hound', 'Holy Gun'];
/** The gun the class gives at 1st level: the one chosen on the Class tab, else the one closest to the weapon wanted; '' without the feature. */
function startingGun(cls, want) {
  if (!(cls === 'Gunslinger' && levelsIn(cls) && !replacedBy('gunsmith')) && !GUN_ARCHETYPES.some(hasArch)) return '';
  const w = weaponOf(want).w || {};
  return pickedFor('Gunslinger', 'gun')[0] || STARTING_GUNS.find(n => n === w.n) || (/two-handed/i.test(w.cat || '') ? 'Musket' : 'Pistol');
}
/** The weapons of a kit with guns at 1st level: { names, free }. The class's own gun costs nothing; else the gun is bought when the
    starting money covers it, and a crossbow takes its place until it does. A second gun waits as well. */
function firstGun(cls, names) {
  const main = names.find(n => isGun(weaponOf(n).w || {})), own = startingGun(cls, main), price = n => kitItem(n).gp, can = n => !isGun(weaponOf(n).w || {}) || price(n) <= kitBudget(cls, 1) / names.length;
  if (own) return { names: [own, ...names.filter((n, i) => i && !isGun(weaponOf(n).w || {}))], free: true };
  const now = names.filter(can); return { names: now.length ? now : [GUN_UNTIL], free: false };
}
const classGun = n => { const l = kitItem(n); return Object.assign(l, { gp: 0, arms: 'weapon', row: Object.assign(l.row, { market: 0, note: 'Battered: the gun your class starts with. It works for you alone and has no price.' }) }); };
function classKitLines(cls, T, lv) {
  const i = KIT_TIERS.indexOf(lv), S = Object.assign({}, (KIT_STYLES[T.st] || {})[lv], (T.o || {})[lv]), L = [], first = lv === 1;
  const headTaken = l => l.some(n => (kitFind(n) || {}).slot === 'headband'), kept = lv === 12 && !(S.head && T.h) && !headTaken((T.x || {})[12] || []) && ((T.x || {})[8] || []).filter(n => /^Headband/.test(n));
  if (kept && kept.length) S.cloak = Math.min(S.cloak || 0, 3); // the headband of 8th level is still worn at 12th; the cloak pays for it
  const set = T.a && (lightOnly() ? KIT_ARMOR.light : Array.isArray(T.a) ? T.a : KIT_ARMOR[T.a]), extra = [...(T.x || {})[lv] || []];
  if (kept) extra.push(...kept);
  const aid = kitSpellAid(cls); if (aid) extra.forEach((n, j) => { extra[j] = n.replace(/^(Boro Bead|Pearl of Power)(?= \()/, aid); });
  if (first) L.push(kitItem(CLASS_KIT_NAMES[cls] || `${cls.replace(/ \(Unchained\)$/, '')}'s kit`));
  const names = [].concat(T.w || []).map(n => kitBowName(first && T.w1 || n, T.qf === 'Adaptive' && S.w > 1)), gun0 = first && names.some(n => isGun(weaponOf(n).w || {})) ? firstGun(cls, names) : null;
  const [w, w2] = gun0 ? gun0.names : names, hasGun = isGun(weaponOf(w || '').w || {});
  if (w) L.push(Object.assign(gun0 && gun0.free ? classGun(w) : first ? kitArms('weapon', w) : kitRatedBow(kitArms('weapon', w, S.w, T.q, T.qf)), { weapon: 'main' }));
  if (w2) L.push(Object.assign(kitArms('weapon', w2, first ? null : S.w2, T.q), { weapon: 'off' }));
  if (T.side) L.push(Object.assign(kitArms('weapon', T.side, first ? null : KIT_SIDE[lv]), { weapon: 'side' }));
  if (w && (hasGun || /bow$/i.test(w))) L.push(kitItem(KIT_AMMO[hasGun ? (ADVANCED_GUN.test(w) ? 'advanced' : 'gun') : /crossbow/i.test(w) ? 'crossbow' : 'bow']));
  if (set) { // mithral only up to KIT_MITHRAL_MAX at that level
    const suit = first && T.a1 || set[i], most = /@Mithral/.test(suit) && KIT_MITHRAL_MAX[lv];
    L.push(kitArms('armor', suit, first ? null : most ? Math.min(most, S.a) : S.a, lv === 12 ? T.aq : ''));
  }
  if (T.sh) L.push(kitArms('shield', T.sh, first ? null : S.sh || 0));
  if (S.brac && !set) L.push(kitItem(`Bracers of Armor +${S.brac}`));
  const own = noCreature(cls) ? extra.filter(n => n[0] !== '~' || /^~Belt/.test(n) && !T.b).map(n => n.replace(/^~/, '')) : extra;
  for (const n of [...kitWorn(S, T.b, T.h), ...own, ...KIT_COMMON[lv]]) if (!KIT_NEEDS[n] || !replacedBy(KIT_NEEDS[n])) L.push(kitItem(n));
  return L;
}
/** What a kit is meant to cost at most: the class's average starting wealth, then wealth by level. */
const kitBudget = usualWealth; // 92-level-up.js
function kitTotals(lines) {
  const sum = f => lines.reduce((t, l) => t + (f(l) || 0), 0);
  return { lines, gp: Math.round(sum(l => l.gp) * 100) / 100, wt: sum(l => l.on || l.comp ? 0 : l.wt), pack: sum(l => l.on === 'mount' ? l.wt : 0) };
}
const KIT_CACHE = new Map();
function kitDone(k, make, changes) { // totals, worked out once per kit and per set of changes a plan makes to it (92-plan-weapon.js)
  const key = k.id + '|' + techKey() + kitSpellAid(k.id.split(':')[1]) + kitBowStr() + (healedByNegative() ? 'n' : '') + (lightOnly() ? 'l' : '') + (noCreature(k.id.split(':')[1]) ? 'c' : '') + startingGun(k.id.split(':')[1], '') + (changes ? '|' + JSON.stringify(changes) : ''); // gun prices and what exists
  if (!KIT_CACHE.has(key)) {
    KIT_CACHE.set(key, kitTotals(make()));
  }
  return Object.assign({}, k, KIT_CACHE.get(key));
}
const kitMissing = k => k.lines.some(l => l.bad === KIT_NOT_HERE) ? 1 : 0;
/** Class kits at a level: the ones for the build path being followed first, then by stars. */
function classKits(cls, lv) {
  const fp = focusPath(), n = fp && (D.guides[cls] || []).includes(fp.g) ? fp.bp.n : null;
  return (CLASS_KITS[cls] || []).map(T => kitDone({ id: `class:${cls}:${T.n}:${lv}`, n: T.n, s: T.s, t: T.t, w: lv === 1 && T.w1 || T.w, fits: n != null && T.p.includes(n) }, () => classKitLines(cls, T, lv)))
    .sort((a, b) => kitMissing(a) - kitMissing(b) || b.fits - a.fits || b.s - a.s); // kits the campaign can't supply go last
}
const generalKits = () => { const l = KIT_GENERAL.map(k => kitDone({ id: 'general:' + k.id, n: k.n, s: k.s, t: k.t }, () => k.items.map(kitItem))); return plainMode() ? l : l.sort((a, b) => b.s - a.s); };
function standardKits() {
  const a = kitAbility();
  return Object.entries(KIT_STANDARD.tiers).map(([lv, S]) => kitDone({ id: `standard:${lv}:${a}`, n: `${KIT_STANDARD.n}, level ${lv}`, s: KIT_STANDARD.s, t: KIT_STANDARD.t, lv: +lv },
    () => [...kitWorn(Object.assign({ belt: S.main, head: S.main }, S), a, a in KIT_HEAD ? a : ''), ...S.x].filter(x => !/^undefined/.test(x)).map(kitItem)));
}
const kitTier = (tiers = KIT_TIERS) => tiers.includes(KT.tier) ? KT.tier : tiers.filter(l => l <= Math.max(C.level, tiers[0])).pop();
const kitClasses = () => heldClasses().map(([c]) => c).filter(c => CLASS_KITS[c]);
const kitCls = () => { const l = kitClasses(); return l.includes(KT.cls) ? KT.cls : l.includes(C.cls) ? C.cls : l[0]; };
const kitGroups = () => [!plainMode() && kitCls() && ['class', `For your ${kitCls()}`], ['general', 'Travel and supplies'], !plainMode() && ['standard', 'Standard magic items']].filter(Boolean);
const kitGroup = () => { const g = kitGroups().map(x => x[0]); return g.includes(KT.group) ? KT.group : g[0]; };
function kitsShown() { const g = kitGroup(); return g === 'class' ? classKits(kitCls(), kitTier()) : g === 'standard' ? standardKits().filter(k => k.lv === kitTier([4, 8, 12, 16])) : generalKits(); }

/* ---- amounts ----
   Before a kit is added, the amounts the player chose are kept per character in KT.amounts ({ kit id: [one per line] }).
   Once it is on the gear list, the gear rows are the only record: the amounts are read from them, and plus and minus
   change them at once. */
const KIT_MOST = 999;
const kitHeld = id => C.gear.some(g => g.kit === id);
function kitPicked(id, list) { // the chosen amounts; with a list: remember it (null forgets)
  const all = KT.amounts.get(C) || {}; if (list === undefined) return all[id];
  if (list) all[id] = list; else delete all[id];
  KT.amounts.set(C, all);
}
/** The gear row a line of an added kit became. Two equal weapons are told apart by g.hand (rows from before v0.27 by order). */
function kitGearRow(k, l) {
  const rows = C.gear.filter(g => g.kit === k.id && gearName(g) === l.name && !!g.forComp === !!l.comp), plain = rows.filter(g => !g.hand);
  if (l.weapon !== 'off') return plain[0];
  return rows.find(g => g.hand === 'off') || plain[k.lines.some(x => x !== l && x.name === l.name) ? 1 : 0];
}
/** Is the item, or another grade of it, on the gear list from somewhere else? */
const kitOwned = (k, l) => C.gear.some(g => g.kit !== k.id && !!g.forComp === !!l.comp && (gearName(g) === l.name || (l.rec && l.rec.grade && (findItem(g.item) || {}).grade === l.rec.grade)));
/** A line of a kit at another amount; 0 is an item left out. */
function kitLineAt(l, n) {
  if (n === l.qty || l.bad) return l;
  const gp = Math.round(l.gp / l.qty * n * 100) / 100;
  return Object.assign({}, l, { qty: n, gp, wt: l.wt / l.qty * n, row: Object.assign({}, l.row, { item: n > 1 ? `${l.name} ×${n}` : l.name, market: gp }) });
}
const kitAmounts = k => { const got = kitHeld(k.id) ? k.lines.map(l => { const g = kitGearRow(k, l); return g ? gearQty(g) : 0; }) : kitPicked(k.id); return got || k.lines.map(l => l.qty); };
/** The kit as the player has set it: k plus lines, price and weight at the chosen amounts. */
function kitNow(k) { const a = kitAmounts(k); return Object.assign({}, k, kitTotals(k.lines.map((l, i) => kitLineAt(l, a[i])))); }
/** Before an added kit is taken off: keep its amounts for next time. Items it left out because they were owned don't count as a choice. */
function kitRemember(k) {
  const a = kitAmounts(k).map((n, i) => n || (kitOwned(k, k.lines[i]) ? k.lines[i].qty : 0));
  kitPicked(k.id, a.some((n, i) => n !== k.lines[i].qty) ? a : null);
}
/** Sets the amount of one line. Returns true when the gear list changed. */
function kitSetAmount(k, i, n) {
  n = Math.max(0, Math.min(KIT_MOST, Math.floor(+n) || 0)); const a = kitAmounts(k).slice(), l = k.lines[i]; if (l.bad || a[i] === n) return false;
  a[i] = n; if (!kitHeld(k.id)) { kitPicked(k.id, a); return false; }
  const g = kitGearRow(k, l);
  if (g && n) setGearQty(g, n); // 70-gear-list.js
  else if (g) { C.gear.splice(C.gear.indexOf(g), 1); C.attacks = C.attacks.filter(x => !(x.kit === k.id && x.weapon === l.name && (x.hand === 'off') === (l.weapon === 'off'))); }
  else kitPut(k, kitLineAt(l, n));
  if (!kitHeld(k.id)) kitPicked(k.id, a); // the last item went: keep the zeros, so nothing comes back by itself
  return true;
}

/* ---- the card ---- */
const WT_FMT = new Intl.NumberFormat('en-US', { maximumFractionDigits: 1 });
const lb = n => WT_FMT.format(n) + ' lb.';
const kitStars = s => `<span class="sq stars" style="color:${RCOL[s]}" title="${s} of 5, compared with the other kits in this list" aria-label="${s} of 5 stars">${'★'.repeat(s)}<s>${'★'.repeat(5 - s)}</s></span>`;
/** Minus, amount, plus. l is the line at its present amount, i its place in the kit. */
const kitStep = (k, l, i) => { const at = `data-id="${esc(k.id)}" data-i="${i}"`, n = esc(l.name);
  return `<span class="kitstep"><button class="btn" data-kit="less" ${at} aria-label="One less: ${n}" aria-disabled="${!l.qty}">−</button><input type="text" inputmode="numeric" maxlength="3" autocomplete="off" value="${l.qty}" data-kitn ${at} aria-label="Amount: ${n}"><button class="btn" data-kit="more" ${at} aria-label="One more: ${n}" aria-disabled="${l.qty >= KIT_MOST}">+</button></span>`; };
function kitContents(k, held) {
  const link = l => l.spell ? `<a class="rl" data-spell="${esc(l.spell)}">${esc(l.name)}</a>` : l.rec ? `<a class="rl" data-item="${esc(l.arms ? l.name : l.rec.n)}">${esc(l.name)}</a>` : esc(l.name);
  const row = (l, i) => `<tr class="${l.qty || l.bad ? '' : 'kitout'}"><td><div class="kititem"><div class="kitname">${link(l)}${l.weapon === 'off' ? ' <span class="mut">off hand</span>' : ''}${l.comp ? ' <span class="mut">for your companion</span>' : l.on ? ` <span class="mut">${l.on === 'walks' ? 'pulls or carries' : 'on the animal or wagon'}</span>` : ''}${l.bad ? ` <span class="bad">${esc(l.bad)}</span>` : l.qty ? '' : ` <span class="mut">· ${held && kitOwned(k, l) ? 'already on your gear list' : 'left out'}</span>`}${l.rec && l.rec.g === 'gear-kit' && l.rec.t ? `<div class="mut">${esc(l.rec.t)}</div>` : ''}</div>${l.bad ? '' : kitStep(k, l, i)}</div></td><td class="n">${gp(l.gp)}</td><td class="n">${l.on === 'walks' || !l.wt ? '—' : lb(l.wt)}</td></tr>`;
  return `<p class="hint">${held ? 'Plus and minus change your gear list right away.' : 'Set how many of each to buy. At 0 an item is left out.'}</p><table class="small kitlist slide"><tr><th>Item</th><th class="n">Cost</th><th class="n">Weight</th></tr>${k.lines.map(row).join('')}</table>`;
}
function kitRow(base, R) {
  const k = kitNow(base), count = k.lines.filter(l => l.qty && !l.bad).length, changed = !!kitPicked(k.id) && !kitHeld(k.id);
  const held = kitHeld(k.id), open = KT.show.has(k.id), W = R.wealth, over = W.budget && !held ? k.gp - W.left : 0, plain = plainMode();
  const swap = !held && k.id.startsWith('class:') && C.gear.some(g => /^class:/.test(g.kit || ''));
  return `<div class="kit${held ? ' held' : ''}"><div class="kithead">${plain ? '' : kitStars(k.s) + ' '}<b>${esc(k.n)}</b>${k.fits ? ' <span class="pill p-raw">YOUR BUILD PATH</span>' : ''}
    <span class="kitcost"><b>${gp(k.gp)}</b> · ${lb(k.wt)}${k.pack ? ` <span class="mut">on you, ${lb(k.pack)} packed</span>` : ''}</span></div>
    ${plain ? '' : `<p class="small">${esc(k.t)}</p>`}
    <div class="row"><button class="btn ${held ? '' : 'pri'}" data-kit="${held ? 'drop' : 'add'}" data-id="${esc(k.id)}" ${count ? '' : 'disabled'}>${held ? 'Remove from gear' : swap ? 'Swap to this kit' : 'Add to gear'}</button>
    <button class="btn" data-kit="show" data-id="${esc(k.id)}" aria-expanded="${open}">${open ? 'Hide items' : `Items and amounts (${count})`}</button>${changed ? `<button class="btn" data-kit="reset" data-id="${esc(k.id)}">Reset amounts</button>` : ''}${held ? '<span class="ok small">✓ on your gear list</span>' : over > 0 && !swap ? `<span class="warn small">${gp(over)} more than you have left</span>` : ''}</div>
    ${open ? kitContents(k, held) : ''}</div>`;
}
function kitsCard(R) {
  const isOpen = KT.open == null ? !C.gear.length : KT.open, g = kitGroup();
  let h = `<details class="card" id="kitCard" ${isOpen ? 'open' : ''}><summary><b>Gear kits</b> <span class="small mut">${plainMode() ? 'supply lists' : 'ready-made gear for your class, travel and standard magic items'}</span></summary>`;
  if (!isOpen) return h + '</details>';
  h += `<div class="row kittabs" role="tablist">${kitGroups().map(([k, n]) => `<button class="btn ${k === g ? 'on' : ''}" data-kit="group" data-id="${k}" role="tab" aria-selected="${k === g}">${esc(n)}</button>`).join('')}</div>`;
  if (g !== 'general') {
    const cls = kitCls(), held = kitClasses(), tiers = g === 'class' ? KIT_TIERS : [4, 8, 12, 16], now = kitTier(tiers);
    h += `<div class="row kittabs">${g === 'class' && held.length > 1 ? `<select data-kitcls aria-label="Class">${held.map(c => `<option ${c === cls ? 'selected' : ''}>${esc(c)}</option>`).join('')}</select>` : ''}${tiers.map(l => `<button class="btn ${l === now ? 'on' : ''}" data-kit="tier" data-id="${l}" aria-pressed="${l === now}">Level ${l} <span class="mut">${gp(g === 'class' ? kitBudget(cls, l) : WBL[l])}</span></button>`).join('')}</div>`;
    h += `<p class="hint">${g === 'class' ? `${now === 1 ? 'Fits the class\'s average starting gold.' : 'Costs no more than the usual wealth at that level.'} Stars compare the kits in this list. ${now > 1 ? 'Keep your level 1 pack: these kits don\'t buy it again.' : ''}` : 'The level button shows the usual wealth at that level; the kit costs about half, so you can still buy a weapon and armor.'}</p>`;
  } else h += `<p class="hint">For one Medium character unless it says otherwise.${plainMode() ? '' : ' Stars show how often a kit is worth buying.'}</p>`;
  if (KT.msg) h += `<p class="ok small" role="status">${esc(KT.msg)}</p>`;
  return h + kitsShown().map(k => kitRow(k, R)).join('') + '</details>';
}

/* ---- adding and removing ---- */
const kitDrop = test => { C.gear = C.gear.filter(g => !test(g.kit || '')); C.attacks = C.attacks.filter(a => !test(a.kit || '')); };
/** Puts one line of a kit on the gear list, with its attack row when it is a weapon. */
function kitPut(k, l) {
  C.gear.push(Object.assign(JSON.parse(JSON.stringify(l.row)), l.comp && { forComp: true }, l.weapon === 'off' && { hand: 'off' }, { kit: k.id }));
  const e = l.weapon && (l.rec || kitFind(l.name)); // main and off hand at once, or a side weapon used in place of the main one
  if (!e || (l.weapon === 'main' && C.attacks.some(a => a.weapon === l.name && a.hand !== 'off'))) return;
  const two = k.lines.some(x => x.weapon === 'off' && x.qty);
  C.attacks.push({ weapon: l.name, ...rowAbils(), hand: l.weapon === 'off' ? 'off' : two ? 'main' : (e.cat === 'Two-Handed' || (weaponProf(e) === false && weaponProf(e, 'two') === true)) && !k.lines.some(x => x.arms === 'shield' && x.qty && !/buckler/i.test(x.name)) ? 'two' : 'one', enh: '', kit: k.id });
}
/** Puts a kit on the gear list, at the chosen amounts. A class kit replaces the class kit before it. Items already owned are left out; of an
    item sold in grades (Cloak of Resistance +1 to +5) only the better one is kept. */
function kitBuy(base) {
  const k = kitNow(base), type = k.id.split(':')[0]; if (type !== 'general') kitDrop(id => id.startsWith(type + ':'));
  const before = C.gear.slice(); let had = 0, up = 0;
  for (const l of k.lines) {
    if (l.bad || !l.qty) continue;
    const mine = before.filter(g => C.gear.includes(g) && !!g.forComp === !!l.comp), base = l.rec && l.rec.grade;
    const same = mine.find(g => g.item === l.row.item) || (base && mine.find(g => (findItem(g.item) || {}).grade === base));
    if (same) { if (!base || (+findItem(same.item).gp || 0) >= l.rec.gp) { had++; continue; } C.gear.splice(C.gear.indexOf(same), 1); up++; }
    kitPut(k, l);
  }
  kitPicked(k.id, null); // from here on the gear rows say how many
  return { had, up };
}
/** The "Add to gear" button. */
function kitAdd(k) {
  confirmReplace(); const { had, up } = kitBuy(k);
  KT.open = true;
  KT.msg = `Added ${k.n}.${had ? ` Left out ${had} item${had > 1 ? 's' : ''} you already have.` : ''}${up ? ` Replaced ${up} weaker version${up > 1 ? 's' : ''}.` : ''} "Undo replace" in the top bar takes it back.`;
}
const kitById = id => { const [type, cls, , lv] = id.split(':'); return (type === 'class' ? classKits(cls, +lv) : type === 'standard' ? standardKits() : generalKits()).find(k => k.id === id); };

// Search everything (97-search.js): every kit this character can see, by name
const kitIndex = () => [...(plainMode() ? [] : kitClasses().flatMap(c => CLASS_KITS[c].map(T => ({ n: `${T.n} (${c})`, group: 'class', cls: c }))).concat({ n: KIT_STANDARD.n, group: 'standard' })), ...KIT_GENERAL.map(k => ({ n: k.n, group: 'general' }))];
function kitOpen(k) { Object.assign(KT, { open: true, group: k.group, cls: k.cls || KT.cls, msg: '' }); tab = 'gear'; location.hash = tab; render(); document.getElementById('kitCard')?.scrollIntoView({ block: 'start' }); }

/** Plus, minus or a typed amount; t is the control used. Until the kit is on the gear list only the card changes, and it
    is updated in place (domSync), so a finger on a button or the phone's keyboard is not interrupted. */
function kitStepTo(t, n) {
  const { id, i, kit } = t.dataset, top = t.getBoundingClientRect().top; KT.msg = '';
  // the control stays under the finger: what goes away above it ("Added ...") must not move the list
  const stay = () => { const b = [...document.querySelectorAll(`#kitCard [data-i="${i}"]`)].find(x => x.dataset.id === id && x.dataset.kit === kit); if (b) window.scrollBy({ top: b.getBoundingClientRect().top - top, behavior: 'instant' }); return b; }; if (KT.open == null) KT.open = true;
  if (!kitSetAmount(kitById(id), +i, n)) { domSync(document.getElementById('kitCard'), kitsCard(R)); stay(); return; }
  render();
  const same = stay(); if (same && kit) same.focus({ preventScroll: true });
}
document.addEventListener('click', e => {
  const s = e.target.closest('#kitCard > summary'); if (s) { e.preventDefault(); KT.open = !s.parentElement.open; KT.msg = ''; render(); document.querySelector('#kitCard > summary').focus(); return; }
  const t = e.target.closest('[data-kit]'); if (!t) return;
  const a = t.dataset.kit, id = t.dataset.id; if (a !== 'show') KT.msg = '';
  if (KT.open == null) KT.open = true;
  if (a === 'group') KT.group = id;
  else if (a === 'tier') KT.tier = +id;
  else if (a === 'show') KT.show.has(id) ? KT.show.delete(id) : KT.show.add(id);
  else if (a === 'add') kitAdd(kitById(id));
  else if (a === 'less' || a === 'more') { kitStepTo(t, kitAmounts(kitById(id))[+t.dataset.i] + (a === 'more' ? 1 : -1)); return; }
  else if (a === 'reset') kitPicked(id, null);
  else if (a === 'drop') { confirmReplace(); kitRemember(kitById(id)); kitDrop(x => x === id); KT.msg = 'Removed. "Undo replace" in the top bar brings it back.'; }
  render();
  const again = [...document.querySelectorAll('#kitCard [data-kit]')].find(b => b.dataset.id === id && (b.dataset.kit === a || (/add|drop/.test(a) && /add|drop/.test(b.dataset.kit)))); if (again) again.focus({ preventScroll: true }); // keep the keyboard's place
});
document.addEventListener('input', e => { const t = e.target; if (t.matches('[data-kitn]') && t.value.trim() && !kitHeld(t.dataset.id)) kitStepTo(t, t.value); }); // the price follows while typing
document.addEventListener('focusin', e => { if (e.target.matches('[data-kitn]')) e.target.select(); });
document.addEventListener('change', e => { if (e.target.matches('[data-kitn]')) kitStepTo(e.target, e.target.value.trim() || kitAmounts(kitById(e.target.dataset.id))[+e.target.dataset.i]); else if (e.target.dataset && e.target.dataset.kitcls != null) { KT.cls = e.target.value; render(); } });
