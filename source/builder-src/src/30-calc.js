/* ---------- archetypes ---------- */
function normFeature(s) {
  return lc(s).replace(/[-–]/g, ' ').replace(/’/g, "'")
    .replace(/\b(all (levels|instances|increments) of|the|his|her|their|normal|bard'?s?|ability|abilities|bardic performances?|class feature)\b/g, ' ')
    .replace(/\+\d+/g, ' ').replace(/gained at \d+\w* level/g, ' ').replace(/\d+\w* level/g, ' ').replace(/\s+/g, ' ').trim();
}
function archConflicts(list) {
  const out = [];
  for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
    const a = ARCH.get(lc(list[i])), b = ARCH.get(lc(list[j])); if (!a || !b) continue;
    const A = [...(a.repl || []), ...(a.mod || [])].map(normFeature).filter(Boolean), Bb = [...(b.repl || []), ...(b.mod || [])].map(normFeature).filter(Boolean);
    const hard = A.filter(x => Bb.includes(x)); const soft = [];
    for (const x of A) for (const y of Bb) if (x !== y && (x.startsWith(y) || y.startsWith(x))) soft.push(x + ' / ' + y);
    const noParse = !(a.repl || []).length || !(b.repl || []).length;
    if (hard.length || soft.length || noParse) out.push({ a: a.n, b: b.n, hard: [...new Set(hard)], soft: [...new Set(soft)], noParse });
  }
  return out;
}
function replacedBy(feature) {
  const f = normFeature(feature.replace(/\s*\d+\/day$/, ''));
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)); if (!a) continue; for (const r of (a.repl || [])) { const n = normFeature(r); if (n && (n === f || (f.length > 4 && n.startsWith(f)) || (n.length > 4 && f.startsWith(n)))) return a.n; } }
  return null;
}
function hasFeature(name, lvl) {
  const f = normFeature(name);
  if (/bardic performance/.test(lc(name))) return lvl >= 1 && !C.archetypes.some(an => (ARCH.get(lc(an))?.repl || []).some(r => normFeature(r) === 'bardic performance' || lc(r) === 'bardic performance'));
  for (const ft of featuresUpTo(lvl)) for (const x of ft.text.split(/,\s*/)) if (normFeature(x) === f && !replacedBy(x)) return true;
  return false;
}

/* ---------- core calculation ---------- */
// Inherent bonuses (manuals, tomes, wish): one value per ability, the highest applies, RAW maximum +5.
function inherentBonus(a) { return Math.max(0, Math.min(5, +((C.inherent || {})[a]) || 0)); }
function abilAtLevel(a, lvl) { // permanent score: point buy + race + level increases (no gear)
  let s = (+C.pointBuy[a] || 10) + raceMods()[a];
  for (const [l, ab] of Object.entries(C.increases)) if (+l <= lvl && l % 4 === 0 && ab === a) s += 1;
  return s;
}
/* Standard race alternate racial traits (C.race.alts: [{ n, effect }], see 72-race-view.js): the standard traits
   they replace stop counting. */
const RACE_TRAITS = (() => { const m = new Map(); for (const t of D.racial_traits || []) { if (!m.has(t.race)) m.set(t.race, []); m.get(t.race).push(t); } return m; })();
const raceTraitsOf = race => RACE_TRAITS.get(race) || [];
const altRec = (race, n) => raceTraitsOf(race).find(t => t.kind === 'alternate' && t.n === n) || null;
function stdReplaced() { const out = new Map(); if (C.race.mode !== 'standard') return out; for (const a of C.race.alts || []) for (const r of (altRec(C.race.std, a.n) || {}).repl || []) out.set(lc(r), a.n); return out; }
const ABIL_TRAIT = /ability score|^[+-]\d+ (str|dex|con|int|wis|cha)/i;
function raceMods() {
  const r = C.race, m = { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 };
  if (r.mode === 'custom') {
    for (const a of ABIL) m[a] += +r.abilMods[a] || 0;
    for (const t of r.traits) { const x = /^Advanced (Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)$/.exec(t.n); if (x) m[ABIL_FULL[lc(x[1])]] += 2; }
  } else {
    if ([...stdReplaced().keys()].some(k => ABIL_TRAIT.test(k))) return m; // an alternate trait replaces the race's ability modifiers
    const s = RACE.get(lc(r.std)); if (s && s.abil && typeof s.abil === 'object') for (const [a, v] of Object.entries(s.abil)) m[a] += v;
    else if (s && s.abil === 'any+2' && r.stdChoice) m[r.stdChoice] += 2;
  }
  return m;
}
function raceTraitCost(list) { // each pick's RP: repeat picks and spell-like abilities follow RB_REPEAT (15-race-rules.js)
  const seen = {}; return list.map(t => { seen[t.n] = (seen[t.n] || 0) + 1; return rbPickCost(t.n, seen[t.n], t); });
}
function rpTotal() {
  const r = C.race; let tot = 0; const parts = [];
  const ty = RB.types.find(x => x.n === r.type); parts.push(['Type: ' + r.type, ty ? ty.rp : 0]);
  const sz = RB.sizes.find(x => x.n === r.size); parts.push(['Size: ' + r.size, sz ? sz.rp : 0]);
  const sp = RB.speeds.find(x => x.n === r.speed); parts.push(['Speed: ' + r.speed, sp ? sp.rp : 0]);
  const aq = RB.abilQ.find(x => x.n === r.abilQ); parts.push(['Ability modifiers: ' + r.abilQ, aq ? aq.rp : 0]);
  const lg = RB.langs.find(x => x.n === r.lang); parts.push(['Languages: ' + r.lang, lg ? lg.rp : 0]);
  const sub = RB.subs.find(x => x.n === r.special); if (sub) parts.push(['Subtype: ' + sub.n, sub.rp]);
  const costs = raceTraitCost(r.traits); r.traits.forEach((t, i) => parts.push([t.n + (t.param ? ' (' + t.param + ')' : ''), costs[i]]));
  for (const p of parts) tot += p[1];
  return { tot, parts };
}
function raceFeatures() { // feat slots and extra ranks from race (feats from racial traits: 16-race-feats.js)
  const r = C.race, grants = raceFeatGrants(); let ranks = 0;
  if (r.mode === 'custom') { if (r.traits.some(t => t.n === 'Skilled')) ranks = 1; }
  else { const s = RACE.get(lc(r.std)); if (s && (s.traits || []).some(x => /^Skilled$/i.test(x)) && !stdReplaced().has('skilled')) ranks = 1; }
  for (const g of grants) ranks = Math.max(ranks, g.grant.ranks || 0);
  return { bonusFeat: grants.filter(g => g.grant.open).length, ranks };
}
function featSlots() {
  const slots = []; const L = C.level;
  for (let l = 1; l <= L; l += 2) slots.push({ key: 'c' + l, lvl: l, why: 'Character level ' + l });
  slots.push(...raceFeatSlots(L)); // racial traits: bonus feat slots and granted feats (16-race-feats.js)
  // class bonus feats (wizard bonus feats, rogue talents that grant a feat, finesse training...): { key, lvl, why, fixed? }
  hookAll('featSlots', (h, n, c) => { for (const sl of h(n, c)) if (sl.lvl && sl.lvl <= L) { if (!sl.cls) sl.cls = c; slots.push(sl); } }); // cls: for the source label (83-sources.js)
  // archetype bonus feats ("At 6th level, she gains Combat Expertise as a bonus feat"), granted without prerequisites
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)); if (!a) continue; const cls = archClassOf(a) || C.cls;
    archetypeFeats(a).forEach((g, i) => { const lvl = charLevelOf(cls, g.lvl); if (lvl && lvl <= L) slots.push({ key: 'ar' + lc(a.n).replace(/\W+/g, '') + i, lvl, why: `${a.n} ${g.lvl}`, fixed: g.n, arch: a.n, cls, clsLvl: g.lvl }); }); }
  slots.push(...eitrSlots(L)); // The Elephant in the Room: free feats (71-feat-eitr.js)
  slots.push(...hbFeatSlots(L)); // homebrew feats picked on the Homebrew tab (56-homebrew-packs.js)
  C.bonusFeats.forEach((b, i) => { if ((+b.lvl || 1) <= L) slots.push({ key: 'b' + i, lvl: +b.lvl || 1, why: b.why || (b.bought ? 'Bought (Gambit)' : 'Bonus feat'), bonus: i }); });
  return slots;
}
const ARCH_FEATS = new Map();
function archetypeFeats(a) {
  if (!ARCH_FEATS.has(a.n)) { const out = [];
    for (const m of String(a.text || '').matchAll(/At (\d+)(?:st|nd|rd|th) level,[^.]*?\bgains? ([A-Z][\w' -]+?)(?: \(([^)]*)\))? as a bonus feat/g)) {
      const f = findFeat(m[2]); if (!f) continue; const p = m[3] && /^[a-z][a-z \-]{1,30}$/.test(m[3]) ? ` (${m[3]})` : '';
      out.push({ lvl: +m[1], n: f.n + p }); }
    ARCH_FEATS.set(a.n, out); }
  return ARCH_FEATS.get(a.n);
}
function chosenFeats(upTo) {
  const out = []; for (const s of featSlots()) { const n = s.bonus != null ? C.bonusFeats[s.bonus].n : (C.feats[s.key] || s.fixed); if (n && (upTo == null || s.lvl <= upTo)) out.push({ n, lvl: s.lvl, slot: s }); } return out;
}
const hasFeat = n => chosenFeats().some(f => lc(f.n) === lc(n) || lc(f.n.replace(/\s*\(.*\)$/, '')) === lc(n));
function allSkillNames() {
  const set = new Set();
  for (const s of D.skills) { if (['Perform', 'Craft', 'Profession'].includes(s.n)) continue; if (s.bgonly && !C.gambit) continue; set.add(s.n); }
  for (const k of [...Object.keys(C.skills), ...Object.keys(C.bgRanks), ...C.skillList, ...Object.values(C.vp)]) if (k) set.add(k);
  if (![...set].some(s => s.startsWith('Perform'))) set.add('Perform (oratory)');
  return [...set].sort();
}
function ranksIn(n) { return (+C.skills[n] || 0) + (C.gambit ? (+C.bgRanks[n] || 0) : 0); }

function collectEffects() {
  const E = []; const L = C.level;
  // race
  if (C.race.mode === 'custom') {
    const rx = []; for (const t of C.race.traits) rx.push(...parseEffects(t.effect, 'Race: ' + t.n));
    // Natural Armor and Improved Natural Armor stack (Advanced Race Guide): one combined natural armor bonus
    const na = rx.filter(e => e.t === 'ac' && e.type === 'natural' && e.v != null);
    if (na.length > 1) { rx.splice(0, rx.length, ...rx.filter(e => !na.includes(e)), { t: 'ac', type: 'natural', v: na.reduce((s, e) => s + e.v, 0), src: 'Race: ' + na.map(e => e.src.replace(/^Race: /, '')).join(' + ') }); }
    E.push(...rx);
  }
  else { E.push(...parseEffects(C.race.stdEffect, 'Race: ' + C.race.std)); for (const a of C.race.alts || []) E.push(...parseEffects(a.effect, 'Race: ' + a.n + ' (alternate trait)')); }
  const sizeName = C.race.mode === 'custom' ? C.race.size : ((RACE.get(lc(C.race.std)) || {}).size || 'Medium');
  E.push(...parseEffects(sizeEffectsFor(sizeName, C.race.mode === 'custom').join('; '), 'Size: ' + sizeName));
  // traits
  for (const t of C.traits) E.push(...parseEffects(t.effect, 'Trait: ' + t.n));
  E.push(...traitAutoEffects()); // picked-skill trait bonuses (73-traits.js)
  // feats
  for (const f of chosenFeats()) { const e = (C.featFx || {})[f.n]; E.push(...parseEffects(e != null && e !== '' ? e : featEffect(f.n, ranksIn), 'Feat: ' + f.n)); }
  // gear
  for (const g of C.gear) if (!g.off && !g.forComp) E.push(...parseEffects(g.effects, 'Gear: ' + g.item));
  // homebrew items
  E.push(...homebrewEffects());
  // misc
  for (const b of C.bonuses) if (!b.off) E.push(...parseEffects(bonusEffect(b), bonusSrc(b)));
  // class features
  hookAll('effects', (h, n) => E.push(...h(n)));
  return E;
}
// The stacking group of a bonus: its type, except that a natural armor bonus from gear (amulet of natural armor) is an
// enhancement bonus to natural armor, so it stacks with a racial natural armor bonus (but not with another amulet).
const stackKey = p => (p.type || 'untyped') + (p.type === 'natural' && /^Gear: /.test(p.src || '') ? ':enh' : '');
function stack(parts) {
  // same-type bonuses don't stack (highest applies); dodge, circumstance and untyped stack. Same for penalties (worst applies).
  const best = {}, worst = {};
  parts.forEach((p, i) => {
    if (p.v == null) return; const ty = stackKey(p);
    if (STACKING.has(ty)) return;
    if (p.v > 0 && (best[ty] == null || p.v > parts[best[ty]].v)) best[ty] = i;
    if (p.v < 0 && (worst[ty] == null || p.v < parts[worst[ty]].v)) worst[ty] = i;
  });
  let tot = 0;
  parts.forEach((p, i) => { const ty = stackKey(p); p.on = STACKING.has(ty) || best[ty] === i || worst[ty] === i; if (p.on) tot += p.v; });
  return tot;
}
function stat(base, matches, E, filterType) {
  const parts = base.map(b => Object.assign({ type: 'base', on: true }, b));
  const fx = E.filter(e => e.v != null && matches(e.t) && (!filterType || filterType(e.type))).map(e => ({ src: e.src, type: e.type, v: e.v }));
  const all = [...parts, ...fx];
  const baseTot = parts.reduce((s, p) => s + p.v, 0);
  const fxTot = stack(fx);
  parts.forEach(p => p.on = true);
  return { total: baseTot + fxTot, parts: all };
}

// Climb, swim, burrow and fly speeds: the highest "speed:fly =30" plus every "speed:fly +10" (Flight picks, Powerful Swimmer)
function moveSpeeds(E) {
  const m = new Map();
  for (const e of E) { const k = /^speed:(\w+)$/.exec(e.t); if (!k || (e.set == null && e.v == null)) continue;
    const o = m.get(k[1]) || m.set(k[1], { set: 0, add: 0, src: [] }).get(k[1]);
    if (e.set != null) o.set = Math.max(o.set, e.set); else o.add += e.v; o.src.push(`${e.src}: ${e.set != null ? e.set + ' ft' : sgn(e.v) + ' ft'}`); }
  return [...m].map(([mode, o]) => ({ mode, ft: o.set + o.add, src: o.src, man: mode === 'fly' ? flyManeuver() : '' })).filter(x => x.ft > 0);
}
function calc() {
  hbSync(); // homebrew packs: install what the character played can use (56-homebrew-packs.js)
  const L = C.level, E = collectEffects(), R = { E, L };
  const bs = baseAt(L); R.classes = heldClasses(L);
  R.bab = bs.bab; R.baseSave = { fort: bs.fort, ref: bs.ref, will: bs.will };
  R.casters = casterInfos(L); R.caster = R.casters[0] || null; SB = R.caster ? R.caster.SB : null; SK = storeKeys(R.caster);
  R.bad = E.filter(e => e.bad);
  // abilities
  R.abil = {}; R.mod = {};
  for (const a of ABIL) {
    const base = [{ src: 'Point buy', v: +C.pointBuy[a] || 10 }, { src: 'Race', v: raceMods()[a] }];
    const inc = Object.entries(C.increases).filter(([l, ab]) => +l <= L && l % 4 === 0 && ab === a).length;
    if (inc) base.push({ src: 'Level increases', v: inc });
    const inh = inherentBonus(a); if (inh) base.push({ src: 'Inherent (manual or tome)', v: inh });
    const myA = mythicAbil(a); if (myA) base.push({ src: 'Mythic ability increases', v: myA }); // 99-mythic.js
    R.abil[a] = stat(base, t => t === a, E); R.mod[a] = mod(R.abil[a].total);
  }
  const M = R.mod;
  // armor limits
  const sets = t => E.filter(e => e.t === t && e.set != null).map(e => e.set);
  R.maxdex = sets('maxdex').length ? Math.min(...sets('maxdex')) : null;
  R.acp = sets('acp').length ? Math.min(...sets('acp').map(x => -Math.abs(x))) : 0;
  R.asf = sets('asf').length ? Math.max(...sets('asf')) : 0;
  R.armor = armorWorn();
  hookAll('armorLimits', (h, n) => h(R, n)); // fighter armor training changes max Dex and check penalty
  const dexAC = R.maxdex == null ? M.Dex : Math.min(M.Dex, R.maxdex);
  const size = SIZES[C.race.mode === 'custom' ? C.race.size : ((RACE.get(lc(C.race.std)) || {}).size || 'Medium')] || [0, 0];
  R.size = size;
  // AC
  const acFx = E.filter(e => e.t === 'ac' && e.v != null);
  const acParts = [{ src: '10', v: 10, type: 'base' }, { src: 'Dex' + (R.maxdex != null && M.Dex > R.maxdex ? ` (capped by max Dex ${R.maxdex})` : ''), v: dexAC, type: 'dex' }];
  if (size[0]) acParts.push({ src: 'Size', v: size[0], type: 'size' });
  const fx = acFx.map(e => ({ src: e.src, type: e.type, v: e.v })); stack(fx);
  const on = fx.filter(p => p.on);
  const sum = (arr, pred) => arr.filter(pred).reduce((s, p) => s + p.v, 0);
  R.ac = { total: 10 + dexAC + size[0] + sum(on, () => true), parts: [...acParts, ...fx] };
  R.touch = { total: 10 + dexAC + size[0] + sum(on, p => !['armor', 'shield', 'natural'].includes(p.type)), parts: [...acParts, ...fx.filter(p => !['armor', 'shield', 'natural'].includes(p.type))] };
  R.ff = { total: 10 + Math.min(0, dexAC) + size[0] + sum(on, p => p.type !== 'dodge'), parts: [{ src: '10', v: 10 }, ...(dexAC < 0 ? [{ src: 'Dex penalty', v: dexAC }] : []), ...(size[0] ? [{ src: 'Size', v: size[0] }] : []), ...fx.filter(p => p.type !== 'dodge')] };
  // saves
  const sv = { fort: 'Con', ref: 'Dex', will: 'Wis' };
  R.save = {};
  const sideTxt = (held, v) => held.map(([c, n]) => c + ' ' + n).join(' + ') + ' ' + sgn(v);
  const baseSrc = s => bs.sides ? `Base save (gestalt: better of ${sideTxt(bs.sides[0].held, bs.sides[0][s])} and ${sideTxt(bs.sides[1].held, bs.sides[1][s])})` : 'Base save' + (R.classes.length > 1 ? ' (' + R.classes.map(([c, n]) => c + ' ' + n).join(' + ') + ')' : '');
  for (const [s, a] of Object.entries(sv)) R.save[s] = stat([{ src: baseSrc(s), v: R.baseSave[s] }, { src: a, v: M[a] }], t => t === s || t === 'saves', E);
  R.init = stat([{ src: 'Dex', v: M.Dex }, ...(mythicTier() >= 2 ? [{ src: 'Amazing Initiative (mythic tier)', v: mythicTier() }] : [])], t => t === 'init', E);
  R.mythic = mythicCalc();
  R.cmb = stat([{ src: 'BAB', v: R.bab }, { src: 'Str', v: M.Str }, ...(size[1] ? [{ src: 'Size', v: size[1] }] : [])], t => t === 'cmb' || t === 'attack', E); // bonuses on attack rolls also apply to CMB
  const cmdAC = fx.filter(p => p.on && !['armor', 'shield', 'natural', 'enhancement'].includes(p.type));
  R.cmd = stat([{ src: '10', v: 10 }, { src: 'BAB', v: R.bab }, { src: 'Str', v: M.Str }, { src: 'Dex', v: M.Dex }, ...(size[1] ? [{ src: 'Size', v: size[1] }] : []), ...cmdAC.map(p => ({ src: p.src + ' (' + p.type + ')', v: p.v }))], t => t === 'cmd', E);
  // speed
  const baseSpeed = C.race.mode === 'custom' ? (C.race.speed === 'Slow Speed' ? 20 : 30) : ((RACE.get(lc(C.race.std)) || {}).speed || 30);
  R.speed = stat([{ src: 'Race base speed', v: baseSpeed }], t => t === 'speed', E);
  R.moves = moveSpeeds(E);
  // HP: 1st level is the maximum of that class's die; later levels use each level's class die.
  const conPerm = mod(abilAtLevel('Con', L)); const conNow = M.Con;
  const fcbHp = fcbCount('hp', L);
  const tough = hasFeat('Toughness') ? Math.max(3, L) : 0;
  const hpFx = E.filter(e => e.t === 'hp' && e.v != null).reduce((s, e) => s + e.v, 0);
  const dice = []; for (let l = 1; l <= L; l++) dice.push(hdAt(l)); // gestalt: the larger die of the two classes
  const later = dice.slice(1); const first = dice[0];
  const rolled = []; let rolledOk = true;
  for (let l = 2; l <= L; l++) { const v = +C.hpRolls[l]; if (v >= 1 && v <= dice[l - 1]) rolled.push(v); else rolledOk = false; }
  const myHp = mythicHp(); // mythic tiers: path bonus hit points per tier (99-mythic.js)
  const common = conNow * L + fcbHp + tough + hpFx + myHp;
  const down = later.reduce((t, d) => t + Math.floor((d + 1) / 2), 0), up = later.reduce((t, d) => t + Math.ceil((d + 1) / 2), 0);
  const dieTxt = [...new Set(later)].map(d => 'd' + d).join('/');
  R.hp = {
    raw: first + down + common, house: first + up + common,
    avg: first + Math.floor(later.reduce((t, d) => t + (d + 1) / 2, 0)) + common,
    rolled: rolledOk && L > 1 ? first + rolled.reduce((a, b) => a + b, 0) + common : null,
    parts: [{ src: '1st level: maximum d' + first, v: first }, ...(L > 1 ? [{ src: `Levels 2–${L} (${dieTxt}): RAW average rounded down | HOUSE RULE rounded up`, v: down, alt: up }] : []),
      { src: `Con modifier ${sgn(conNow)} × ${L}`, v: conNow * L }, ...(fcbHp ? [{ src: 'Favored class bonus (hp)', v: fcbHp }] : []), ...(tough ? [{ src: 'Toughness', v: tough }] : []), ...(hpFx ? [{ src: 'Other hp effects', v: hpFx }] : []), ...(myHp ? [{ src: `Mythic: ${C.mythic.path} tier ${mythicTier()}`, v: myHp }] : [])],
    conNote: conNow !== conPerm ? `Uses current Con modifier (${sgn(conNow)}, including gear). Without gear it is ${sgn(conPerm)}.` : ''
  };
  // class numbers (each class module adds its own, with its class level)
  R.sneak = sneakDice(L, E);
  // Domain and school slots belong to the class whose hook set them (matters with two casters).
  const slotBy = {};
  hookAll('calc', (h, n, c) => { const was = [R.domainSlots, R.slotLabel]; R.domainSlots = false; R.slotLabel = undefined; h(R, M, n, E); if (R.domainSlots) slotBy[c] = R.slotLabel || 'domain'; R.domainSlots = was[0] || R.domainSlots; R.slotLabel = was[1] || R.slotLabel; });
  R.comp = compLevel() ? companionCalc(R) : null; // druid, ranger or cleric companion
  // spells: from each casting class (two with gestalt), at its caster level (prestige levels that add spellcasting included).
  // The first caster's numbers are also on R itself (R.spd, R.cl, R.dcBase...), as every view expects.
  R.casterCalc = R.casters.map(ci => casterCalc(ci, R, M, E, slotBy));
  Object.assign(R, R.casterCalc[0] || { spd: {}, known: {}, maxSpell: -1, dcSchool: {}, cl: 0, ca: null, conc: null, bonusKnown: {} });
  // skills
  const intPerm = mod(abilAtLevel('Int', L));
  const rf = raceFeatures(); const fcbSk = fcbCount('skill', L);
  const raceRanks = rf.ranks * L + E.filter(e => e.t === 'ranks' && e.v != null).reduce((s, e) => s + e.v, 0) * L;
  let classRanks = 0; const perCls = {};
  for (let l = 1; l <= L; l++) { const v = Math.max(1, skpAt(l) + intPerm); classRanks += v; const c = classesAt(l).find(x => CLS(x).skp === skpAt(l)); perCls[c] = v; } // gestalt: the class with more skill points
  R.ranksAvail = { perLevel: Object.entries(perCls).map(([c, v]) => R.classes.length > 1 ? `${c} ${v}` : v).join(', '), perCls, total: classRanks + fcbSk + raceRanks, fcb: fcbSk, race: raceRanks, bg: C.gambit ? 2 * L : 0 };
  R.headband = headbandSkills();
  R.ranksUsed = Object.values(C.skills).reduce((s, v) => s + (+v || 0), 0);
  R.bgUsed = C.gambit ? Object.values(C.bgRanks).reduce((s, v) => s + (+v || 0), 0) : 0;
  R.skill = {};
  for (const n of allSkillNames()) {
    // ability: the player's pick (Skills tab), else a trait's swap, else the skill's own; armor check penalty follows the skill, not the ability
    const sw = traitAbilSwap(n, M), aDef = sw ? sw.a : skillAbil(n), a = (C.skillAbil || {})[n] || aDef;
    const hb = R.headband.includes(n) ? L : 0, r = Math.min(L, ranksIn(n) + hb), cs = isClassSkill(n);
    const base = [{ src: hb ? `Ranks (${hb} from headband)` : 'Ranks', v: r }, { src: a, v: M[a] }];
    if (cs && r > 0) base.push({ src: 'Class skill', v: 3 });
    if (ARMOR_CHECK.has(skillAbil(n)) && R.acp) base.push({ src: 'Armor check penalty', v: R.acp });
    R.skill[n] = stat(base, t => t === 'skills' || t === 'skill:' + n || (t === 'skill:Knowledge' && n.startsWith('Knowledge')) || (t === 'skill:' + skillBase(n) && n !== skillBase(n)), E);
    R.skill[n].cs = cs; R.skill[n].a = a; R.skill[n].r = r; R.skill[n].aDef = aDef; R.skill[n].aSrc = sw ? sw.src : '';
  }
  // versatile performance substitutes
  R.vpSub = {};
  hookAll('afterSkills', (h, n) => h(R, n));
  // attacks
  R.attacks = attackRows(R, M, E, size);
  // wealth
  let market = 0, paid = 0, sell = 0, largest = null; R.gearIssues = [];
  for (const g of C.gear) { const m = +g.market || 0; market += m; paid += gearPaid(g); sell += gearSell(g); if (!largest || m > (+largest.market || 0)) largest = g; }
  const feats = C.gambit ? boughtTotal() : 0; const budget = +C.wealth || 0; // bought feats: Gambit house rule (71-feat-custom.js)
  R.wealth = { market, paid, sell, budget, largest, feats, spent: paid + feats, left: budget - paid - feats };
  return R;
}
/* One caster's spell numbers: { ci, SB, store, cl, clParts, conc, spd, known, maxSpell, dcBase, dcSchool, ca, bonusKnown, slotLabel }.
   store names the character fields that hold its spells (storeKeys: side 1 uses spells2, prepared2, extraKnown2). */
function storeKeys(ci) { return ci && ci.idx ? { spells: 'spells2', prepared: 'prepared2', extraKnown: 'extraKnown2' } : { spells: 'spells', prepared: 'prepared', extraKnown: 'extraKnown' }; }
function casterCalc(ci, R, M, E, slotBy) {
  const SBc = ci.SB, TL = ci.lv, CA = SBc.cast, cm = M[CA], store = storeKeys(ci);
  const K = { ci, caster: ci, SB: SBc, store, ca: CA, spd: {}, known: {}, maxSpell: -1, dcSchool: {}, domainSlots: !!slotBy[ci.cls], slotLabel: slotBy[ci.cls] === 'school' ? 'school' : undefined };
  // effects on caster level (e.g. orange prism ioun stone) raise CL and concentration, not spells per day
  const clStat = stat(ci.parts, t => t === 'cl', E);
  K.cl = clStat.total; K.clParts = clStat.parts.filter(p => p.on !== false);
  K.conc = stat([{ src: 'Caster level', v: K.cl }, { src: CA, v: cm }], t => t === 'concentration', E);
  const spd = SBc.spd[TL] || []; const from = SBc.spd_from; const extra = C[store.extraKnown] || {};
  spd.forEach((base, i) => { const s = i + from; if (base == null) return; const bonus = s > 0 && cm >= s ? Math.floor((cm - s) / 4) + 1 : 0; const dom = K.domainSlots && s >= 1 ? 1 : 0; K.spd[s] = { base, bonus, dom, total: base + bonus + dom }; K.maxSpell = Math.max(K.maxSpell, s); });
  if (SBc.spont) { const kn = SBc.known[TL] || []; for (let s = 0; s < kn.length; s++) if (kn[s] != null) K.known[s] = { base: kn[s], extra: C.gambit ? (+extra[s] || 0) : 0 }; if (K.spd[0] == null && K.known[0]) K.spd[0] = { base: 'at will', bonus: 0, dom: 0, total: 'at will' }; }
  K.dcBase = 10 + cm + E.filter(e => e.t === 'spelldc' && e.v != null).reduce((s, e) => s + e.v, 0);
  for (const e of E) if (e.t.startsWith('spelldc:') && e.v != null) K.dcSchool[e.t.slice(8)] = (K.dcSchool[e.t.slice(8)] || 0) + e.v;
  // sorcerer bloodline spells: { spell level: name }, from the caster's own class only. Hooks read R.spd: give them this caster's.
  const keep = R.spd; R.spd = K.spd; K.bonusKnown = Object.assign({}, ...hookAll('bonusKnown', (h, n, c) => c === ci.cls ? h(R, n) : {})); R.spd = keep;
  return K;
}
/* Attacks. Row fields: weapon, abil (Str/Dex), dmgAbil (Str/Dex/none), enh, hand (one/two/main/off),
   natural (''/primary/secondary), atk and dmgBonus (extra), dmg and crit (override). */
function weaponOf(name) {
  const m = /^\+(\d)\s+(.+)$/.exec(String(name || '').trim()); const full = (m ? m[2] : String(name || '')).replace(/\s*\((off hand|main hand|offhand)\)\s*$/i, '').trim();
  // "+2 holy cold iron greatsword": drop leading words (special abilities, materials, masterwork) until a weapon matches
  const words = full.split(/\s+/); let base = full.replace(/^(masterwork|mithral|cold iron|adamantine|silver(ed)?)\s+/i, ''), w = null;
  for (let i = 0; i < words.length && !w; i++) { const b = words.slice(i).join(' '); const e = EQUIP.get(lc(b)); if (e && /^weapons-/.test(e.g || '')) { w = e; base = b; } }
  return { w: w || EQUIP.get(lc(base)) || null, base, enh: m ? +m[1] : null };
}
const featParamFor = (feat, base) => chosenFeats().some(f => lc(f.n.replace(/\s*\(.*\)$/, '')) === lc(feat) && base && lc(featParam(f.n)).replace(/s$/, '') === lc(base).replace(/s$/, ''));
function attackRows(R, M, E, size) {
  const atkFx = stat([], t => t === 'attack', E).total, dmgFx = stat([], t => t === 'damage', E).total;
  const twf = C.attacks.some(a => a.hand === 'off');
  const offLight = C.attacks.filter(a => a.hand === 'off').every(a => { const w = weaponOf(a.weapon).w; return !w || /light/i.test((w.cat || '') + (w.type || '') + (w.g || '')) || /dagger|short sword|kukri|sap|light/i.test(a.weapon); });
  // a.base names the standard weapon a homebrew row works as (feats, proficiency, size dice); a.mods, a.prof and a.plus come from homebrew too
  const hasTWF = hasFeat('Two-Weapon Fighting');
  return [...C.attacks, ...homebrewAttacks(M), ...hookAll('attacks', (h, n) => h(R, M, n)).flat()].map(a => {
    const { w, base, enh: nameEnh } = weaponOf(a.base || a.weapon || a.name); const enh = a.enh !== '' && a.enh != null ? +a.enh : (nameEnh || 0);
    const nat = a.natural || (a.hand === 'nat1' ? 'primary' : a.hand === 'nat2' ? 'secondary' : ''); const parts = [];
    const am = a.abil === 'Dex' ? M.Dex : M.Str; parts.push({ src: 'BAB', v: R.bab }, { src: a.abil || 'Str', v: am });
    if (enh) parts.push({ src: 'Enhancement', v: enh });
    else if (/\b(masterwork|adamantine|mithral)\b/i.test(a.weapon || '')) parts.push({ src: 'Masterwork', v: 1 }); // these are always masterwork
    if (size[0]) parts.push({ src: 'Size', v: size[0] });
    if (featParamFor('Weapon Focus', base)) parts.push({ src: 'Weapon Focus', v: 1 });
    if (featParamFor('Greater Weapon Focus', base)) parts.push({ src: 'Greater Weapon Focus', v: 1 });
    if (atkFx) parts.push({ src: 'Effects', v: atkFx });
    const xm = [...hookAll('attackMods', (h, n) => h(base, w, a, n)).flat(), ...(a.mods || [])].filter(Boolean); // [{ src, atk, dmg, dice }]; a.mods: homebrew
    for (const x of xm) if (x.atk) parts.push({ src: x.src, v: x.atk });
    if (+a.atk) parts.push({ src: 'Other', v: +a.atk });
    const pl = profList(); const prof = a.prof === true || nat ? true : w ? ((w.prof === 'Simple' && pl.simple) || (w.prof === 'Martial' && pl.martial) || profOk(w.n) || /natural/i.test(w.cat || '')) : a.cls ? true : null;
    if (prof === false) parts.push({ src: 'Not proficient', v: -4 });
    if (twf && (a.hand === 'main' || a.hand === 'off')) { const pen = a.hand === 'main' ? (hasTWF ? -2 : -4) - (offLight ? 0 : 2) : (hasTWF ? -2 : -8) - (offLight ? 0 : 2); parts.push({ src: 'Two-weapon fighting' + (offLight ? ' (light off-hand)' : ''), v: pen }); }
    if (nat === 'secondary') parts.push({ src: 'Secondary natural attack', v: -5 });
    const first = parts.reduce((t, p) => t + p.v, 0);
    let count = 1;
    if (a.single) count = 1;
    else if (a.its) count = 0;
    else if (!nat) { if (a.hand === 'off') count = 1 + (hasFeat('Improved Two-Weapon Fighting') && R.bab >= 6 ? 1 : 0) + (hasFeat('Greater Two-Weapon Fighting') && R.bab >= 11 ? 1 : 0); else for (let b = R.bab - 5; b > 0; b -= 5) count++; }
    const its = a.its ? a.its.map(d => first + d) : Array.from({ length: count }, (_, i) => first - 5 * i); // a.its: class rows give offsets (brawler's flurry)
    // damage
    const dexDmg = a.dmgAbil !== 'none' && hookAll('dexDamage', (f, n) => f(base, n)).some(Boolean) && M.Dex > M.Str;
    const dmA = dexDmg ? 'Dex' : (a.dmgAbil || 'Str');
    const dm = dmA === 'Dex' ? M.Dex : dmA === 'none' ? 0 : M.Str;
    const mult = a.mult ? a.mult : a.hand === 'off' || nat === 'secondary' ? 0.5 : a.hand === 'two' || (nat === 'primary' && a.only) ? 1.5 : 1;
    const dmgParts = [{ src: dmA + (dexDmg ? ' (finesse training)' : '') + (mult !== 1 ? ' ×' + mult : ''), v: dm > 0 ? Math.floor(dm * mult) : dm }];
    if (enh) dmgParts.push({ src: 'Enhancement', v: enh });
    if (featParamFor('Weapon Specialization', base)) dmgParts.push({ src: 'Weapon Specialization', v: 2 });
    if (featParamFor('Greater Weapon Specialization', base)) dmgParts.push({ src: 'Greater Weapon Specialization', v: 2 });
    if (dmgFx) dmgParts.push({ src: 'Effects', v: dmgFx });
    for (const x of xm) if (x.dmg) dmgParts.push({ src: x.src, v: x.dmg });
    if (+a.dmgBonus) dmgParts.push({ src: 'Other', v: +a.dmgBonus });
    const dsum = dmgParts.reduce((t, p) => t + p.v, 0);
    let dice = a.dmg; if (!dice && w && w.dmg) { const mm = new RegExp('([^,]+) \\(' + lc(sizeNameNow() || 'medium') + '\\)').exec(w.dmg); dice = mm ? mm[1].trim() : String(w.dmg).split(/[ ,]/)[0]; }
    for (const x of xm) if (x.dice && dieAvg(x.dice) > dieAvg(dice)) dice = x.dice; // sacred weapon: the larger die
    if (a.plus) dice = (dice || '?') + ' + ' + a.plus; // extra dice on top of the weapon's (homebrew shotgun hammer)
    return { a, w, prof, its: a.auto ? ['auto'] : its, parts, dmgParts, dmg: (dice || '?') + (dsum ? ' ' + sgn(dsum) : ''), crit: a.crit || critText((w && w.crit) || '', featParamFor('Improved Critical', base)), label: a.weapon || a.name || '' };
  });
}
function critText(c, dbl) { if (!dbl || !c) return c; const m = /^(\d+)(?:-20)?\/(x\d)$/.exec(c) || /^(x\d)$/.exec(c); if (!m) return c; const lo = m[2] ? +m[1] : 20; const range = 21 - lo; return `${21 - 2 * range}-20/${m[2] || m[1]}`; }
const sizeNameNow = () => C.race.mode === 'custom' ? C.race.size : ((RACE.get(lc(C.race.std)) || {}).size || 'Medium');
function hpPerm(l, up) { // HP at level l with permanent Con (no gear)
  let hp = hdAt(1); for (let k = 2; k <= l; k++) { const d = hdAt(k); hp += up ? Math.ceil((d + 1) / 2) : Math.floor((d + 1) / 2); }
  const t = chosenFeats(l).find(f => lc(f.n) === 'toughness');
  return hp + mod(abilAtLevel('Con', l)) * l + fcbCount('hp', l) + (t ? Math.max(3, l) : 0);
}
// Favored class bonuses count only on levels of the favored class.
const favored = () => C.favored || C.cls;
function fcbCount(kind, upTo) { let n = 0; for (let l = 1; l <= upTo; l++) if (C.fcb[l] === kind && classesAt(l).includes(favored())) n++; return n; }
// Sneak attack dice: from every class table ("sneak attack +Nd6"), plus effects with target "sneak".
function sneakDice(upTo, E) {
  const parts = [];
  for (const [c, n] of heldClasses(upTo)) { let best = 0; for (let k = 1; k <= n; k++) { const m = /sneak attack \+(\d+)d6/i.exec(progRow(c, k)[5]); if (m) best = Math.max(best, +m[1]); } if (best && !replacedBy('sneak attack')) parts.push({ src: c, v: best }); }
  for (const e of (E || [])) if (e.t === 'sneak' && e.v != null) parts.push({ src: e.src, v: e.v });
  return { total: parts.reduce((t, p) => t + p.v, 0), parts };
}
// Headband of vast intelligence / mental prowess (Int): ranks equal to HD in the chosen skills.
function headbandSkills() { return C.gear.some(g => !g.off && /headband of (vast intelligence|mental prowess|mental superiority)/i.test(g.item)) ? (C.headband || []).filter(Boolean) : []; }
// Selling an item gives half its market price (Core Rulebook), however it was paid for.
const gearSell = g => Math.floor((+g.market || 0) / 2);
// Crafting pays half of the magic part; an item-maker recipe records what is paid in full (base item, masterwork, material, costly components).
function gearPaid(g) { const m = +g.market || 0; if (g.how === 'crafted') { const full = Math.min(m, +(g.made && g.made.full) || 0); return full + (m - full) / 2; } if (g.how === 'found') return 0; if (g.how === 'custom') return +g.paid || 0; return m; }
function craftFeatFor(g) { const it = findItem(g.item) || findItem(String(g.item).replace(/\s*\(.*\)$/, '').replace(/\s*\+\d+.*$/, '')); return it ? (it.cf || []) : null; }

/* ---------- feat prerequisite check ---------- */
// "Fighter 4" style feat prerequisites: levels in that class, plus levels that count as it
// (brawler martial training: fighter and monk; Core and Unchained rogue; warpriest bonus feats via slot.qual).
function classReq(c, n, atLvl, qual = {}) {
  const k = Object.keys(D.classes).find(x => lc(x) === lc(c) || lc(x) === lc(c) + ' (unchained)');
  let have = k ? levelsIn(k, atLvl) + (k === 'Rogue (Unchained)' ? levelsIn('Rogue', atLvl) : k === 'Rogue' ? levelsIn('Rogue (Unchained)', atLvl) : 0) : 0;
  // Levels in other classes that count as this one (class text, build_data counts_as), plus any module countsAs hook.
  let as = hookAll('countsAs', (h, m, cls) => h(c, levelsIn(cls, atLvl))).reduce((t, x) => t + (x || 0), 0);
  for (const [cls] of heldClasses()) { const ca = (D.classes[cls].counts_as || {})[lc(c)]; const lv = levelsIn(cls, atLvl);
    if (ca && lv >= ca.from && !(ca.feature && replacedBy(ca.feature))) as += Math.floor(lv * ca.frac); }
  // archetype features that count as another class's levels (magus myrmidarch fighter training, ...): build_data counts_as
  for (const an of C.archetypes || []) { const a = ARCH.get(lc(an)); const cls = archClassOf(a); const ca = a && cls && (a.counts_as || {})[lc(c)];
    if (ca) { const lv = levelsIn(cls, atLvl); if (lv >= ca.from) as = Math.max(as, Math.floor(lv * ca.frac)); } }
  have = Math.max(have + as, lc(c) === 'fighter' ? qual.fighter || 0 : 0);
  const known = k || as || qual.fighter;
  return [known ? have >= n : null, `${c} level ${n}` + (known ? ` (have ${have})` : '')];
}
// slot (optional): the feat slot, for class slots that waive prerequisites (ranger combat style) or
// qualify with other numbers (warpriest bonus feats use warpriest level as BAB and fighter level).
function checkFeat(name, atLvl, slot) {
  const f = findFeat(name); const res = { ok: [], bad: [], check: [] };
  if (!f) { res.check.push('Not found in the reference data'); return res; }
  // a feat put in a slot when a racial trait or archetype already grants it (e.g. Improved Initiative with Quick Reactions)
  const dup = slot && !slot.fixed && featSlots().find(s => s.fixed && !s.eitrFree && lc(s.fixed) === lc(name)); if (dup) { res.bad.push(`Already granted by ${dup.why}: pick another feat here`); return res; }
  if (slot && slot.allow && !slot.allow.ok(f)) res.bad.push(`Not a ${slot.allow.txt}`);
  const eIssue = !(slot && slot.fixed) && eitrSlotIssue(name); if (eIssue) { res.bad.push(eIssue); return res; }
  if (slot && slot.noPrereq) { res.ok.push(slot.noPrereq); return res; }
  if (slot && slot.fixed && lc(slot.fixed.replace(/\s*\(.*\)$/, '')) === lc(f.n)) { res.ok.push('Granted by ' + slot.why); return res; }
  const q = f.req || {}; const qual = (slot && slot.qual) || {};
  const abil = a => abilAtLevel(a, atLvl);
  const bases = baseAt(atLvl); const bab = Math.max(bases.bab, qual.bab || 0); const cis = casterInfos(atLvl); const ci = cis[0] || null; const cl = Math.max(0, ...cis.map(x => x.cl));
  const clOf = kind => Math.max(-1, ...cis.filter(x => x.kind === kind).map(x => x.cl));
  const prior = chosenFeats().filter(x => x.lvl <= atLvl && lc(x.n) !== lc(name)).map(x => lc(x.n));
  const hasF = n => prior.includes(lc(n)) || prior.some(p => p.replace(/\s*\(.*\)$/, '') === lc(n)) || profFeatHeld(n) || featCounted(n, atLvl) || eitrHeldVia(n, hasF);
  const ranksAt = s => { const opts = s.split(/ or /); let best = 0; for (const o of opts) { let n = o.trim(); const mm = /^(\w[\w ]*?) \(([^)]+)\)$/.exec(s); if (mm && mm[2].includes(' or ')) { for (const t of mm[2].split(/ or /)) best = Math.max(best, Math.min(atLvl, ranksIn(mm[1] + ' (' + t.trim() + ')'))); continue; } const exact = allSkillNames().find(x => lc(x) === lc(n)); best = Math.max(best, Math.min(atLvl, exact ? ranksIn(exact) : 0)); } return best; };
  const one = (k, v) => {
    switch (k) {
      case 'abil': return Object.entries(v).map(([a, n]) => [abil(a) >= n, `${a} ${n} (have ${abil(a)})`]);
      case 'bab': return [[bab >= v, `BAB +${v} (have +${bab})`]];
      case 'feats': return v.map(n => { // "Weapon Focus (same choice)": the same weapon or school as this feat
        const sameRef = /\((same|selected|chosen)[^)]*\)$/i.test(n); const same = sameRef && featParam(name); const b = n.replace(/\s*\(.*\)$/, '');
        if (sameRef && !same) return [hasF(b), n]; // no weapon or school picked yet: any version of the feat counts
        return [same ? hasF(b + ' (' + featParam(name) + ')') || prior.some(p => p.replace(/\s*\(.*\)$/, '') === lc(b) && lc(featParam(p)).replace(/s$/, '') === lc(featParam(name)).replace(/s$/, '')) : (hasF(n.replace(/\s*\(.*?\d+\)$/, '')) || hasF(n)), n]; });
      case 'skills': return Object.entries(v).map(([s, n]) => [ranksAt(s) >= n, `${s} ${n} ranks (have ${ranksAt(s)} by level ${atLvl})`]);
      case 'caster': case 'cl_char': return [[cl >= v, `Caster level ${v} (have ${cl})`]];
      case 'casts': return v.map(x => /arcane spells/i.test(x) && !/\d/.test(x) ? [true, 'Casts arcane spells'] : [null, 'Casts: ' + x]);
      case 'feature': return v.map(x => hasFeature(x, atLvl) ? [true, x] : [null, 'Class feature: ' + x]);
      case 'class': return Object.entries(v).map(([c, n]) => /arcane caster/.test(c) ? [clOf('arcane') >= n, `Arcane caster level ${n}`] : /divine caster/.test(c) ? [clOf('divine') >= n, `Divine caster level ${n}`] : classReq(c, n, atLvl, qual));
      case 'hd': return [[atLvl >= v, `${v} Hit Dice`]];
      case 'first_level': return [[atLvl === 1, '1st level only']];
      case 'base_save': return v.map(([s, n]) => [bases[lc(s)] >= n, `Base ${s} save +${n}`]);
      case 'prof': return v.map(x => { const w = /selected|chosen|^(the )?weapon$/i.test(x) && featParam(name); return [proficientWith(w || x, hasF), 'Proficient with ' + (w || x)]; });
      case 'any': return v.map(alts => { const rs = alts.map(([kk, vv]) => one(kk, kk === 'feat' ? [vv] : kk === 'class' ? { [vv[0]]: vv[1] } : (kk === 'bab' || kk === 'caster' || kk === 'hd') ? vv : [vv].flat ? [].concat(vv) : vv).flat()); const okAny = rs.some(r => r[0] === true); const chk = rs.some(r => r[0] === null); return [okAny ? true : chk ? null : false, 'One of: ' + alts.map(a => a.join(' ')).join(' / ')]; });
      case 'feat': return v.map(n => [hasF(n), n]);
      default: return [].concat(v).map(x => [null, k + ': ' + (typeof x === 'object' ? JSON.stringify(x) : x)]);
    }
  };
  for (const [k, v] of Object.entries(q)) for (const [r, txt] of one(k, v)) (r === true ? res.ok : r === false ? res.bad : res.check).push(txt);
  if (f.req_text) res.check.push('Unparsed: ' + f.req_text);
  return res;
}
