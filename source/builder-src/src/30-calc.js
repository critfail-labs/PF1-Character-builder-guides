/* ---------- archetypes ---------- */
function normFeature(s) {
  return lc(s).replace(/[-–]/g, ' ').replace(/’/g, "'").replace(/\b(gunslinger|swashbuckler|slinger)'s /g, '').replace(/(\w) deeds?$/, '$1') // "dodge deed" = "gunslinger's dodge"
    .replace(/\b(all (levels|instances|increments) of|the|his|her|their|normal|bard'?s?|ability|abilities|bardic performances?|class feature)\b/g, ' ')
    .replace(/\+\d+/g, ' ').replace(/gained at \d+\w* level/g, ' ').replace(/\d+\w* level/g, ' ').replace(/\s+/g, ' ').trim() || (/^bardic performance$/i.test(String(s).trim()) ? 'bardic performance' : '');
}
/** The name of a feature in an archetype's "replaces" or "alters" list, without what the sentence puts around it: "the standard
    cavalier's mount ability" is "mount". '' for a piece of a list that names nothing by itself ("8th", "s", "that"). */
function claimName(raw, cls) {
  const n = normFeature(raw).replace(/^(?:it )?(?:replaces|alters|modifies) /, '').replace(/^(?:(?:an?|all|of|both|as well as|standard) )+/, '')
    .replace(new RegExp(`^${cls}(?:'s)? `), '').replace(/^standard /, '').replace(/ class(?: features?| abilities)?$/, '').trim();
  return /^(?:\d.*|s|that|this|and|or|so on|in this way|associated)$/.test(n) ? '' : n;
}
/** What an archetype takes from the class table, one entry for each class level and feature: "7 Weapon training 2". */
const TAKES_MEMO = new WeakMap();
function archTakes(a) {
  const held = heldClasses(20).map(([c]) => c), cls = [...held, ...Object.keys(D.classes)].find(c => archKey(c) === archKey(a.cls)); if (!cls) return new Set();
  if (!TAKES_MEMO.has(a)) TAKES_MEMO.set(a, new Map()); const memo = TAKES_MEMO.get(a);
  if (!memo.has(cls)) memo.set(cls, new Set(LEVELS.flatMap(k => tableEntries(cls, k).filter(t => archetypeLoses(t, [a.n]) || archetypeTakes(cls, t, k, [a.n])).map(t => k + ' ' + t))));
  return memo.get(cls);
}
/** Pairs of archetypes that touch the same feature. hard: both take or change it, so they can't be combined (FAQ); soft: the names are
    alike, so the player should read both. */
function archConflicts(list) {
  const out = [];
  for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
    const a = ARCH.get(lc(list[i])), b = ARCH.get(lc(list[j])); if (!a || !b || a.cls !== b.cls || (a.stacks || []).includes(b.n) || (b.stacks || []).includes(a.n)) continue; // two classes never share a feature; stacks: the text says they combine
    const steps = r => [...(r.repl || []), ...(r.mod || [])].map(raw => ({ x: claimName(raw, r.cls), at: (/\+\d+/.exec(raw) || [''])[0] })).filter(o => o.x);
    const taken = archTakes(b), both = [...archTakes(a)].filter(t => taken.has(t)), hard = both.map(t => normFeature(t.replace(/^\d+ /, '').replace(/\s*(?:\d+\/day|\+?\d+d\d+)$/, '')) || t), soft = [];
    for (const { x, at } of steps(a)) for (const { x: y, at: on } of steps(b)) {
      if (at && on && at !== on) continue; // two steps of one feature: poison resistance +2 and poison resistance +4
      if (x === y) hard.push(x); else if (x.startsWith(y) || y.startsWith(x)) soft.push(x + ' / ' + y);
    }
    const unread = r => !r.exact && !(r.repl || []).length, noParse = unread(a) || unread(b); // exact: entered by hand (third_party.py)
    if (hard.length || soft.length || noParse) out.push({ a: a.n, b: b.n, hard: [...new Set(hard)], soft: [...new Set(soft)], noParse });
  }
  return out;
}
/** Whether an archetype takes a feature (its plain name, normFeature) away. One that takes only some picks of it (less, takenAt) leaves the feature itself. */
const archReplaces = (an, f, step = 0) => {
  const a = ARCH.get(lc(an)); if (!a || !a.repl) return false;
  if (a.less) { const plain = f.replace(/ \([^)]*\)$/, '').replace('combat feat', 'feat'); if (Object.entries(a.less).some(([n, at]) => at && (plain === n || plain === n + 's'))) return false; }
  const altered = (a.mod || []).some(m => normFeature(m) === f); // "replaces spirit" and "alters spirit animal": the longer name stays
  // "bombs" is the bomb feature; "summon monster i" goes on to "ii", "spells" isn't spellstrike, "weapon and armor proficiency" isn't weapon mastery, and a mystery's bonus spells aren't the mystery
  const goesOn = (long, short) => long.startsWith(short) && !/^(?:s[a-z]|(?![ivx]+$)[a-rt-z])/.test(long.slice(short.length)), own = (n, g) => new RegExp(`^${g.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')} (?:bonus spells|class skills)`).test(n);
  const is = (n, g) => n === g || n === g + 's' || (g.length > 4 && goesOn(n, g) && !own(n, g) && !namesOther(a.cls, n, g)) || (n.length > 4 && goesOn(g, n) && !/^(?:weapon|armor)$/.test(n) && !altered), also = UNCHAINED_FOR[f], steps = []; let name = '';
  for (const r of a.repl) { const n = normFeature(r), at = stepOf(r); name = n || name; // "poison resistance +2", "+4", "+6": the name carries over
    if (!(n || at) || !name || !(is(name, f) || (also && name === also && levelsIn('Rogue (Unchained)') + levelsIn('Barbarian (Unchained)')))) continue;
    if (!at) return true; steps.push(at); }
  return steps.length > 0 && (step ? steps.includes(step) : tableSteps(f).every(v => steps.includes(v)));
};
/* Features that grow in named steps ("trap sense +3"). An archetype may take one step: the others stay. */
const stepOf = s => +(/\+(\d+)(?!\d*d\d)/.exec(s) || [])[1] || 0;
const CLASS_MEMO = new WeakMap(); // what was read from a class table, by the class record: { key: value }
const readOnce = (cls, key, read) => { const rec = CLS(cls); if (!rec) return read(); if (!CLASS_MEMO.has(rec)) CLASS_MEMO.set(rec, new Map()); const m = CLASS_MEMO.get(rec); if (!m.has(key)) m.set(key, read()); return m.get(key); };
const tableEntries = (cls, k) => rowText(cls, k).split(/,\s*(?![^(]*\))/).map(x => x.trim()).filter(x => x && x !== '—');
const rowText = (cls, k) => String((progRow(cls, k) || [])[5] || ''), LEVELS = Array.from({ length: 20 }, (_, i) => i + 1);
/** The features the class table names. "Spirit magic" is one of them, so taking it away leaves "spirit" alone. */
const featureNames = cls => readOnce(cls, 'names', () => [...new Set(LEVELS.map(k => rowText(cls, k)).join(',').split(/,\s*(?![^(]*\))/).map(x => normFeature(x.replace(/\s*(?:\d+\/day|\d+d\d+)$/, ''))).filter(Boolean))]);
const namesOther = (key, n, f) => Object.keys(D.classes).some(c => archKey(c) === archKey(key) && featureNames(c).some(t => t.startsWith(f) && /^ ?(?!i+$)[a-z]{3,}/.test(t.slice(f.length)) && n.startsWith(t))); // n is about another feature whose name begins like f ("armor training 1" is the same one)
const UNCHAINED_FOR = { 'danger sense': 'trap sense' }; // "can be replaced by any archetype class feature that replaces trap sense"
/** The steps of a feature in a class table: [[class level, step]]. */
const stepsIn = (cls, f) => readOnce(cls, 'steps ' + f, () => { const re = new RegExp(`\\b${f} \\+(\\d+)(?!\\d*d\\d)`, 'i'); return LEVELS.map(k => [k, +(re.exec(rowText(cls, k)) || [])[1] || 0]).filter(x => x[1]); });
const tableSteps = f => featureClasses().flatMap(([cls]) => stepsIn(cls, f).map(x => x[1]));
/** The highest step of a feature that the class table has given by class level n and no archetype took. */
const stepHeld = (cls, f) => n => stepsIn(cls, f).filter(([k, v]) => k <= n && !replacedBy(`${f} +${v}`)).map(x => x[1]).pop() || 0;
const FEATURE_SWAPS = [], PICK_SWAPS = []; // what class choices take away: normalized feature => name or null; (class, table text, class level) => name or null (66-more-choices.js)
/** Whose feature is meant while a class's own rules run (ofClass): a monk's archetype that replaces "bonus feats" leaves the fighter's alone. */
const FEATURE_OF = { cls: '' };
function ofClass(cls, run) { const was = FEATURE_OF.cls; FEATURE_OF.cls = cls; try { return run(); } finally { FEATURE_OF.cls = was; } }
/** Is this an archetype of that class? Yes too when no class is meant. */
const archOfClass = (an, cls) => { const own = cls && levelsIn(cls) ? archClassOf(ARCH.get(lc(an))) : ''; return !own || own === cls; };
/** What takes a class feature away: an archetype, or a choice made in its place. null: nothing. cls: whose feature it is, where two classes can have one of the same name. */
function replacedBy(feature, cls = FEATURE_OF.cls) {
  const gone = archetypeLoses(feature, C.archetypes, cls); if (gone) return gone;
  const f = normFeature(feature.replace(/\s*(?:\d+\/day|\d+d\d+)$/, '')); for (const swap of FEATURE_SWAPS) { const by = swap(f); if (by) return by; }
  return null;
}
/** The archetype (or "guns everywhere") that replaces a class feature, or null. */
function archetypeLoses(feature, list = C.archetypes, cls = '') {
  const f = normFeature(feature.replace(/\s*(?:\d+\/day|\d+d\d+)$/, '')); // "Bomb 5d6" is the bomb feature
  if (f === 'gunsmith' && gunsmithTraded()) return 'Guns everywhere';
  const step = stepOf(feature), by = list.find(an => archReplaces(an, f, step) && archOfClass(an, cls)); return by ? ARCH.get(lc(by)).n : null;
}
/** The archetype that takes away the pick a class table row gives at class level k ("mercy", "major hex", "bonus feat"), or null. */
function takenAt(cls, text, k) {
  const gone = archetypeTakes(cls, text, k); if (gone) return gone;
  for (const swap of PICK_SWAPS) { const by = swap(cls, text, k); if (by) return by; }
  return null;
}
function archetypeTakes(cls, text, k, list = C.archetypes) {
  let t = '';
  for (const an of list) { const a = ARCH.get(lc(an)); if (!a || !a.less || (a.cls !== archKey(cls) && a.cls !== lc(cls))) continue;
    t = t || lc(text).replace(/’/g, "'").replace('combat feat', 'feat');
    for (const [n, at] of Object.entries(a.less)) if (at ? at.includes(k) && t.includes(n) && (!/^wandering/.test(t) || /^wandering/.test(n)) : t.replace(/s?( \d+)?$/, '') === n || t === n) return a.n; }
  return null;
}
function hasFeature(name, lvl) {
  const f = normFeature(name);
  if (/bardic performance/.test(lc(name)) && levelsIn('Bard', lvl)) return !C.archetypes.some(an => (ARCH.get(lc(an))?.repl || []).some(r => normFeature(r) === 'bardic performance' || lc(r) === 'bardic performance'));
  for (const ft of featuresUpTo(lvl)) for (const x of ft.text.split(/,\s*(?![^(]*\))/)) if ((normFeature(x) === f || normFeature(x.replace(/\s*\([^)]*\)/g, '')) === f) && !replacedBy(x, ft.cls)) return true; // "brawler's flurry (Two-Weapon Fighting)"
  return vmcFeatures(lvl).some(x => normFeature(x.n) === f); // 66-variant-multiclass.js
}

/* ---------- core calculation ---------- */
// Inherent bonuses (manuals, tomes, wish): one value per ability, the highest applies, RAW maximum +5.
function inherentBonus(a) { return Math.max(0, Math.min(5, Math.max(+((C.inherent || {})[a]) || 0, tomeRead(a)))); }
function abilAtLevel(a, lvl) { // permanent score: point buy + race + level increases + tomes (no gear)
  if (a === 'Con' && noConstitution()) return 10; // 19-race-body.js
  let s = (+C.pointBuy[a] || 10) + raceMods()[a];
  for (const [l, ab] of Object.entries(C.increases)) if (+l <= lvl && l % 4 === 0 && ab === a) s += 1;
  return s + ageMod(a) + inherentBonus(a) + abilityBoost(a, lvl); // tomes give skill ranks and count for feats (35-prestige.js: dragon disciple)
}
/* Standard race alternate racial traits (C.race.alts: [{ n, effect }], see 72-race-view.js): the standard traits
   they replace stop counting. */
const RACE_TRAITS = (() => { const m = new Map(); for (const t of D.racial_traits || []) { if (!m.has(t.race)) m.set(t.race, []); m.get(t.race).push(t); } return m; })();
const raceTraitsOf = race => RACE_TRAITS.get(race) || [];
const altRec = (race, n) => raceTraitsOf(race).find(t => t.kind === 'alternate' && t.n === n) || null;
function stdReplaced() { const out = new Map(); if (C.race.mode !== 'standard') return out; if (pointsOn()) pointsReplaced(out); for (const a of C.race.alts || []) for (const r of (altRec(C.race.std, a.n) || {}).repl || []) for (const x of r.split('; ')) out.set(lc(x), a.n); return out; }
/** The picked one of a race's own sets of modifiers (lashunta male or female, primitive human): race.stdChoice, else the first. */
const raceChoice = s => s.choice[C.race.stdChoice] ? C.race.stdChoice : Object.keys(s.choice)[0];
/** The race's standard traits in force: not replaced by an alternate trait. Records with fx add to the numbers. */
const stdTraitsHeld = () => { const rep = stdReplaced(); return C.race.mode === 'standard' ? raceTraitsOf(C.race.std).filter(t => t.kind === 'standard' && !rep.has(lc(t.n))) : []; };
const ABIL_TRAIT = /ability score|^[+-]\d+ (str|dex|con|int|wis|cha)/i;
function raceMods() {
  const r = C.race, m = { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 };
  for (const t of builtTraits()) { const x = /^Advanced (Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)$/.exec(t.n); if (x) m[ABIL_FULL[lc(x[1])]] += 2; }
  if (raceQ('abilQ')) for (const a of ABIL) m[a] += +raceForm().abilMods[a] || 0; // chosen in the race builder
  else if (r.mode !== 'custom') {
    if ([...stdReplaced().keys()].some(k => ABIL_TRAIT.test(k))) { for (const [a, v] of Object.entries(raceTraitAbil())) m[a] += v; return m; } // an alternate trait has its own ability modifiers (19-race-picks.js)
    const s = RACE.get(lc(r.std)); if (s && s.abil && typeof s.abil === 'object') for (const [a, v] of Object.entries(s.abil)) m[a] += v;
    else if (s && s.abil === 'any+2' && r.stdChoice) m[r.stdChoice] += 2;
    else if (s && s.abil === 'picks') for (const [a, v] of Object.entries(raceTraitAbil())) m[a] += v; // chosen in the race's own trait
    if (s && s.choice) for (const [a, v] of Object.entries(s.choice[raceChoice(s)])) m[a] += v;
  }
  return m;
}
function raceTraitCost(list, before = []) { // `before`: picks the race already has; each pick's RP: repeat picks and spell-like abilities follow RB_REPEAT (15-race-rules.js)
  const seen = {}; for (const t of before) seen[t.n] = (seen[t.n] || 0) + 1; return list.map(t => { seen[t.n] = (seen[t.n] || 0) + 1; return rbPickCost(t.n, seen[t.n], t); });
}
function rpTotal() {
  if (pointsOn()) return pointsTotal(); // 19-race-points.js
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
  const grants = raceFeatGrants(); let ranks = 0;
  if (builtTraits().some(t => t.n === 'Skilled') || stdTraitsHeld().some(t => /^Skilled$/i.test(t.n) && /additional skill rank|extra skill rank/i.test(t.text))) ranks = 1; // for most races "Skilled" is a bonus on named skills
  for (const g of grants) ranks = Math.max(ranks, g.grant.ranks || 0);
  return { bonusFeat: grants.filter(g => g.grant.open).length, ranks };
}
function featSlots() { return FRAME ? framed('feat slots', slotsNow).slice() : slotsNow(); }
function slotsNow() {
  const slots = []; const L = C.level;
  for (let l = 1; l <= L; l += 2) if (!vmcTakesFeat(l)) slots.push({ key: 'c' + l, lvl: l, why: 'Character level ' + l });
  slots.push(...raceFeatSlots(L)); // racial traits: bonus feat slots and granted feats (16-race-feats.js)
  // class bonus feats (wizard bonus feats, rogue talents that grant a feat, finesse training...): { key, lvl, why, fixed? }
  for (const sl of grantedFeatSlots()) if (sl.lvl && sl.lvl <= L) slots.push(sl); // Blind-Fight from the Darkness domain... (34-granted-powers.js)
  hookAll('featSlots', (h, n, c) => { for (const sl of h(n, c)) if (sl.lvl && sl.lvl <= L) { if (!sl.cls) sl.cls = c; slots.push(sl); } }); // cls: for the source label (83-sources.js)
  // archetype bonus feats ("At 6th level, she gains Combat Expertise as a bonus feat"), granted without prerequisites
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)); if (!a) continue; const cls = archClassOf(a) || C.cls, bow = pickedFor(cls, 'bow')[0]; // zen archer: the bow of its Weapon Focus
    archetypeFeats(a).forEach((g, i) => { const lvl = charLevelOf(cls, g.lvl); if (lvl && lvl <= L) slots.push({ key: 'ar' + lc(a.n).replace(/\W+/g, '') + i, lvl, why: `${a.n} ${g.lvl}`, fixed: g.weapon && bow ? `${g.n} (${lc(bow)})` : g.n, arch: a.n, cls, clsLvl: g.lvl }); });
    slots.push(...archetypePickSlots(a, cls, levelsIn(cls)).filter(s => s.lvl && s.lvl <= L)); } // 33-archetype-feats.js
  slots.push(...eitrSlots(L)); // The Elephant in the Room: free feats (71-feat-eitr.js)
  slots.push(...borrowedSlots()); // an Orthodoxy Soul's class ability (57-soul-orthodoxy.js)
  slots.push(...hbFeatSlots(L)); // homebrew feats picked on the Homebrew tab (56-homebrew-packs.js)
  for (const s of slots) { const p = !s.fixed && pieceInSlot(s.key); if (p) Object.assign(s, { fixed: pieceFeat(p), piece: p.key }); } // a feat spent on a bardic masterpiece
  C.bonusFeats.forEach((b, i) => { if ((+b.lvl || 1) <= L) slots.push({ key: 'b' + i, lvl: +b.lvl || 1, why: b.why || (b.bought ? 'Bought (Gambit)' : 'Bonus feat'), bonus: i }); });
  return slots;
}
const ARCH_FEATS = new Map(), THEIR_FEAT = /\b(companion|war beast|mount|familiar|eidolon|aide-de-camp)\b[^,.]* gains?\b/i; // "her war beast gains Improved Drag": not the character's feat
function archetypeFeats(a) {
  if (!ARCH_FEATS.has(a.n)) { const out = [];
    for (const m of String(a.text || '').matchAll(/At (\d+)(?:st|nd|rd|th) level,[^.]*?\bgains? ([A-Z][\w' -]+?)(?: \(([^)]*)\))?( with the same weapon)? as a bonus feat( with one type of)?/g)) {
      const f = findFeat(m[2]); if (!f || THEIR_FEAT.test(m[0])) continue; const p = m[3] && /^[a-z][a-z \-]{1,30}$/.test(m[3]) ? ` (${m[3]})` : '';
      out.push({ lvl: +m[1], n: f.n + p, weapon: !!(m[4] || m[5]) }); }
    const read = new Set(out.map(x => lc(x.n))); for (const g of archGives(a)) if (!read.has(lc(g.n))) out.push({ lvl: g.lvl, n: g.n }); // 33-archetype-bonuses.js
    ARCH_FEATS.set(a.n, out); }
  return ARCH_FEATS.get(a.n);
}
/** Copies of a feat as stored, with the character level of the slot: for what is read while feat slots are being made (class choices), where chosenFeats() would go round in circles. */
const featsStored = name => [...Object.entries(C.feats || {}).map(([k, n]) => ({ n, lvl: +(/(\d+)$/.exec(k) || [0, 1])[1] })), ...(C.bonusFeats || []).map(f => ({ n: f.n, lvl: +f.lvl || 1 }))]
  .filter(f => f.n && f.lvl <= C.level && lc(f.n).replace(/\s*\(.*\)$/, '') === lc(name));
function chosenFeats(upTo) {
  const out = []; for (const s of featSlots()) { const n = s.bonus != null ? C.bonusFeats[s.bonus].n : (C.feats[s.key] || s.fixed); if (n && (upTo == null || s.lvl <= upTo)) out.push({ n, lvl: s.lvl, slot: s }); } return out;
}
const hasFeat = n => chosenFeats().some(f => lc(f.n) === lc(n) || lc(f.n.replace(/\s*\(.*\)$/, '')) === lc(n));
/** Kinds of Craft, Perform and Profession picked for a trait or racial trait: they get a line of their own. */
const pickedKinds = () => [...C.traits.flatMap(t => PICK_FIELDS.map(f => t[f])), ...Object.values(C.race.picks || {}).flatMap(p => Object.values(p))].filter(k => /^(Craft|Perform|Profession) \(/.test(k || ''));
function allSkillNames() {
  const set = new Set();
  for (const s of D.skills) { if (['Perform', 'Craft', 'Profession'].includes(s.n)) continue; if (s.bgonly && !bgOn()) continue; set.add(s.n); }
  for (const k of [...Object.keys(C.skills), ...Object.keys(C.bgRanks), ...C.skillList, ...Object.values(C.vp), ...pickedKinds()]) if (k) set.add(k);
  if (![...set].some(s => s.startsWith('Perform'))) set.add('Perform (oratory)');
  return [...set].sort();
}
/** Skill ranks from race, feats and the like by level L. ranks: per level; oneranks: once. */
const extraRanks = (L, E = collectEffects()) => E.reduce((t, e) => t + (e.v == null ? 0 : e.t === 'ranks' ? e.v * L : e.t === 'oneranks' ? e.v : 0), raceFeatures().ranks * L);
const wholeRanks = v => Math.max(0, Math.floor(+v || 0)); // ranks come one at a time
/** The character's real level while atFullLevel() looks at all 20 levels of the plan, else 0. */
let PLAN_FROM = 0;
function ranksIn(n) { return wholeRanks(C.skills[n]) + (bgOn() ? wholeRanks(C.bgRanks[n]) : 0); }
/** Background ranks a character of level l has. */
const bgPool = l => bgOn() ? 2 * l : 0;
/** Which ranks pay for the skills: { bg, normal }. Background skills take background ranks while there are any (bg), and normal ones for the rest. */
function rankUse(pool = bgPool(C.level)) {
  let all = 0, inBg = 0; for (const n of new Set([...Object.keys(C.skills), ...Object.keys(C.bgRanks)])) { const v = ranksIn(n); all += v; if (isBgSkill(n)) inBg += v; }
  const bg = Math.min(inBg, pool); return { bg, normal: all - bg };
}
/** What is still to spend, in words: "3 left, 2 background left"; '' when every rank is spent. */
function ranksLeftText(R) {
  const left = R.ranksAvail.total - R.ranksUsed, bg = R.ranksAvail.bg - R.bgUsed;
  return [left > 0 ? `${left} left` : left < 0 ? `${-left} too many` : '', bg ? `${bg} background left` : ''].filter(Boolean).join(', ');
}

function collectEffects() {
  const E = []; const L = C.level;
  // race
  const built = builtTraits(), says = raceWording(), lost = raceTraitsLost(), ownFx = () => [...stdTraitsHeld().filter(t => !lost.includes(t.n)).flatMap(t => parseEffects(raceTraitFx(t), 'Race: ' + t.n)), ...parseEffects(C.race.stdEffect, 'Race: ' + C.race.std), ...(C.race.alts || []).flatMap(a => parseEffects(says(a.n, a.effect), 'Race: ' + a.n + ' (alternate trait)'))];
  if (C.race.mode !== 'custom') E.push(...raceMoveEffects());
  if (C.race.mode !== 'custom' && !built.length) E.push(...ownFx());
  else {
    const rx = C.race.mode === 'custom' ? [] : ownFx(); for (const t of built) rx.push(...parseEffects(says(t.n, t.effect), 'Race: ' + t.n));
    // Natural Armor and Improved Natural Armor stack (Advanced Race Guide): one combined natural armor bonus
    const na = rx.filter(e => e.t === 'ac' && e.type === 'natural' && e.v != null);
    if (na.length > 1) { rx.splice(0, rx.length, ...rx.filter(e => !na.includes(e)), { t: 'ac', type: 'natural', v: na.reduce((s, e) => s + e.v, 0), src: 'Race: ' + na.map(e => e.src.replace(/^Race: /, '')).join(' + ') }); }
    E.push(...rx);
  }
  const sizeName = raceSizeName();
  E.push(...parseEffects(sizeEffectsFor(sizeName, !!raceQ('size')).join('; '), 'Size: ' + sizeName));
  E.push(...raceTypeEffects(), ...racePickEffects()); // 22-gambit-races.js, 19-race-picks.js
  // traits
  for (const t of C.traits) E.push(...parseEffects(t.effect, 'Trait: ' + t.n));
  E.push(...traitAutoEffects(), ...traitSpellEffects()); // picked-skill trait bonuses (73-traits.js), bonuses to certain spells and channel energy (73-trait-spells.js)
  // feats
  for (const f of countedFeats()) { const e = (C.featFx || {})[f.n]; E.push(...parseEffects(e != null && e !== '' ? e : featEffect(f.n, ranksIn), 'Feat: ' + f.n)); }
  E.push(...mythicFeatEffects()); // 34-feat-rules.js
  // gear
  for (const g of C.gear) if (!g.off && !g.forComp) E.push(...parseEffects(g.effects, 'Gear: ' + g.item));
  E.push(...wielderEffects()); // 34-weapon-abilities.js
  // homebrew items
  E.push(...homebrewEffects());
  // misc
  for (const b of C.bonuses) if (!b.off) E.push(...parseEffects(bonusEffect(b), bonusSrc(b)));
  E.push(...fcbEffects()); // 34-favored-class.js
  // class features
  E.push(...sharedFx([...hookAll('effects', (h, n, cls) => h(n).map(e => ({ ...e, cls }))).flat(), ...classEffects()])); // the class modules; damage reduction, trapfinding (32-class-bonuses.js)
  E.push(...grantedEffects()); // domains, bloodlines and schools (34-granted-powers.js)
  E.push(...classFx(true)); // rage, mutagens: the class features that change ability scores (38-class-fx.js)
  E.push(...familiarEffects()); // 75-familiar-calc.js
  E.push(...obedienceEffects()); // 66-obedience.js
  E.push(...abpEffects()); // automatic bonus progression (38-optional-rules.js)
  E.push(...archetypeBonuses()); // 33-archetype-bonuses.js
  E.push(...tableEffects({ bab: baseAt(L).bab })); // the Play screen's conditions and options (38-table-effects.js)
  raiseLuck(E); // 21-trait-rows.js
  const worn = oozeBody() ? E.filter(e => !/^Gear: /.test(e.src || '')) : E;
  return FORM ? formEffects(worn) : worn; // 37-wild-shape.js
}
// The stacking group of a bonus: its type, except that a natural armor bonus from gear (amulet of natural armor) is an
// enhancement bonus to natural armor, so it stacks with a racial natural armor bonus (but not with another amulet).
// Shield Focus and Greater Shield Focus raise the shield's own bonus, so each adds to it.
/** Two untyped bonuses that are both the same ability modifier ("cunning initiative (Wis)") count once. */
const stackKey = p => (p.type || 'untyped') + (/ \((?:Str|Dex|Con|Int|Wis|Cha)\)$/.test(p.src || '') && (p.type || 'untyped') === 'untyped' ? ':' + p.src.slice(-4, -1) : '') + (p.own ? ':' + p.src : p.type === 'natural' && (p.enh || /^Gear: /.test(p.src || '')) ? ':enh' : p.type === 'shield' && /^Feat: /.test(p.src || '') ? ':' + p.src : '');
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
  const fx = E.filter(e => e.v != null && matches(e.t) && (!filterType || filterType(e.type))).map(e => ({ src: e.src, type: e.type, v: e.v, own: e.own }));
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
  return [...m].map(([mode, o]) => ({ mode, ft: o.set + o.add, src: o.src, man: mode === 'fly' ? flyManeuver(o.set) : '' })).filter(x => x.ft > 0);
}
/* Hit points after 1st level (C.hpView): 'both' = the average rounded up, or the rolls once any is typed in; the rest is
   what the player picked on the Class tab. */
const HP_WAYS = { both: 'Average, rounded up', raw: 'Average, rounded down', rolled: 'Rolled', max: 'Maximum at every level' };
const hpMode = () => C.hpView && C.hpView !== 'both' ? C.hpView : Object.entries(C.hpRolls || {}).some(([l, v]) => +l > 1 && +l <= C.level && +v > 0) ? 'rolled' : 'both';
function calc() { return inFrame(calcNow); }
function calcNow() {
  hbSync(); // homebrew packs: install what the character played can use (56-homebrew-packs.js)
  const L = C.level, E = collectEffects(), R = { E, L };
  const bs = baseAt(L); R.classes = heldClasses(L);
  R.bab = bs.bab + stateBab(); R.baseSave = { fort: bs.fort, ref: bs.ref, will: bs.will };
  R.casters = casterInfos(L); R.caster = R.casters[0] || null; SB = R.caster ? R.caster.SB : null; SK = storeKeys(R.caster);
  R.bad = E.filter(e => e.bad);
  // abilities
  R.abil = {}; R.mod = {};
  for (const a of ABIL) {
    const base = [{ src: 'Point buy', v: +C.pointBuy[a] || 10 }, { src: 'Race', v: raceMods()[a] }];
    const inc = Object.entries(C.increases).filter(([l, ab]) => +l <= L && l % 4 === 0 && ab === a).length;
    if (inc) base.push({ src: 'Level increases', v: inc });
    const cb = abilityBoost(a, L); if (cb) base.push({ src: 'Prestige class: ability boost', v: cb });
    if (ageMod(a)) base.push({ src: `Age: ${lc(ageName())}`, v: ageMod(a) }); // 38-optional-rules.js
    const inh = inherentBonus(a); if (inh) base.push({ src: 'Inherent (manual or tome)', v: inh });
    const myA = mythicAbil(a); if (myA) base.push({ src: 'Mythic ability increases', v: myA }); // 99-mythic.js
    R.abil[a] = stat(base, t => t === a, E); R.mod[a] = mod(R.abil[a].total);
  }
  const noCon = noConstitution(), body = bodyAbility(); // 19-race-body.js
  if (noCon) { R.abil.Con = { total: 10, none: noCon.type, parts: [{ src: `${noCon.type}: no Constitution score, counts as 10`, v: 10, type: 'base', on: true }] }; R.mod.Con = 0; }
  const M = R.mod;
  // armor limits
  const sets = t => E.filter(e => e.t === t && e.set != null).map(e => e.set);
  R.maxdex = sets('maxdex').length ? Math.min(...sets('maxdex')) : null;
  // a shield's check penalty and spell failure add to the armor's (Core Rulebook, Armor)
  const shieldSrc = new Set(E.filter(e => e.t === 'ac' && e.type === 'shield' && /^Gear: /.test(e.src)).map(e => e.src));
  const limitOf = (t, sh) => Math.max(0, ...E.filter(e => e.t === t && e.set != null && shieldSrc.has(e.src) === sh).map(e => Math.abs(e.set)));
  const armorPlusShield = t => limitOf(t, true) + limitOf(t, false);
  R.acp = -armorPlusShield('acp') || 0; R.asf = armorPlusShield('asf');
  R.armor = formMelds() || oozeBody() ? '' : armorWorn();
  hookAll('armorLimits', (h, n) => h(R, n)); borrowedArmorTraining(R); // fighter armor training changes max Dex and check penalty (39-borrowed-features.js: archetypes that gain it)
  const shieldLimits = { acp: limitOf('acp', true), asf: limitOf('asf', true) }; featArmorLimits(R, shieldLimits);
  R.acpAttack = armorAttackPenalty(R, shieldLimits.acp); // 36-gear-kinds.js
  const forAC = dexInstead('ac', M); // an oracle's Charisma in place of Dexterity (66-option-effects.js)
  const noDex = tableFlag('noDex'), dexUp = R.maxdex == null ? M[forAC.a] : Math.min(M[forAC.a], R.maxdex), dexAC = noDex ? tableFlag('dex0') ? -5 : Math.min(0, dexUp) : dexUp; // helpless: Dexterity 0
  const size = SIZES[sizeNameNow()] || [0, 0];
  R.size = size;
  E.push(...classFx(false, R)); // every other class and archetype feature (38-class-fx.js)
  // AC
  E.push(...classAC(R, E), ...twoWeaponDefense(), ...featWorn(R, 'ac')); // monk Wisdom, nimble, canny defense... (32-class-bonuses.js)
  const acFx = E.filter(e => e.t === 'ac' && e.v != null && !(noDex && e.type === 'dodge' && e.v > 0));
  const acParts = [{ src: '10', v: 10, type: 'base' }, { src: forAC.src + (noDex ? ' (denied by a condition)' : R.maxdex != null && M[forAC.a] > R.maxdex ? ` (capped by max Dex ${R.maxdex})` : ''), v: dexAC, type: 'dex' }];
  if (size[0]) acParts.push({ src: 'Size', v: size[0], type: 'size' });
  const fx = acFx.map(e => ({ src: e.src, type: e.type, v: e.v, noCmd: e.noCmd, own: e.own, enh: e.enh })); stack(fx);
  const on = fx.filter(p => p.on);
  const sum = (arr, pred) => arr.filter(pred).reduce((s, p) => s + p.v, 0);
  R.ac = { total: 10 + dexAC + size[0] + sum(on, () => true), parts: [...acParts, ...fx] };
  R.touch = { total: 10 + dexAC + size[0] + sum(on, p => !['armor', 'shield', 'natural'].includes(p.type)), parts: [...acParts, ...fx.filter(p => !['armor', 'shield', 'natural'].includes(p.type))] };
  R.ff = { total: 10 + Math.min(0, dexAC) + size[0] + sum(on, p => p.type !== 'dodge'), parts: [{ src: '10', v: 10 }, ...(dexAC < 0 ? [{ src: 'Dex penalty', v: dexAC }] : []), ...(size[0] ? [{ src: 'Size', v: size[0] }] : []), ...fx.filter(p => p.type !== 'dodge')] };
  // saves
  E.push(...implantStrain(R)); // 67-cybertech.js
  E.push(...classSaves(R), ...archetypeAbilities(R.mod), ...optionAbilities(R.mod)); // divine grace, unholy resilience, towering ego (32-class-bonuses.js)
  const fortBy = fortAbility(), sv = { fort: fortBy || body, ref: 'Dex', will: 'Wis' };
  R.save = {};
  const sideTxt = (held, v) => held.map(([c, n]) => c + ' ' + n).join(' + ') + ' ' + sgn(v);
  const baseSrc = s => bs.sides ? `Base save (gestalt: better of ${sideTxt(bs.sides[0].held, bs.sides[0][s])} and ${sideTxt(bs.sides[1].held, bs.sides[1][s])})` : 'Base save' + (R.classes.length > 1 ? ' (' + R.classes.map(([c, n]) => c + ' ' + n).join(' + ') + ')' : '');
  const forRef = dexInstead('ref', M), forCmd = dexInstead('cmd', M); sv.ref = forRef.a;
  for (const [s, a] of Object.entries(sv)) R.save[s] = stat([{ src: baseSrc(s), v: R.baseSave[s] }, { src: s === 'fort' && fortBy ? `${a} (Kobold Confidence)` : s === 'ref' ? forRef.src : a, v: M[a] }], t => t === s || t === 'saves', E);
  E.push(...featWorn(R, 'init'));
  R.init = stat([{ src: 'Dex', v: M.Dex }, ...(mythicTier() >= 2 ? [{ src: 'Amazing Initiative (mythic tier)', v: mythicTier() }] : [])], t => t === 'init', E);
  R.mythic = mythicCalc();
  E.push(...maneuverTraining(bs), ...featBonuses(R, L), ...featWorn(R)); // 34-feat-bonuses.js, 34-feat-rules.js
  const cmbA = maneuverAbil(R, size);
  R.cmb = stat([{ src: 'BAB', v: R.bab }, { src: cmbA.src, v: M[cmbA.a] }, ...(size[1] ? [{ src: 'Size', v: size[1] }] : []), ...(R.acpAttack ? [{ src: ARMOR_UNTRAINED, v: R.acpAttack }] : [])], t => t === 'cmb' || t === 'attack', E); // bonuses on attack rolls also apply to CMB
  const cmdAC = fx.filter(raisesCmd);
  R.cmd = stat([{ src: '10', v: 10 }, { src: 'BAB', v: R.bab }, { src: 'Str', v: M.Str }, { src: forCmd.src, v: noDex ? dexAC : M[forCmd.a] }, ...(size[1] ? [{ src: 'Size', v: size[1] }] : []), ...cmdAC.map(p => ({ src: p.src + ' (' + p.type + ')', v: p.v }))], t => t === 'cmd', E);
  // speed
  E.push(...fastMovement(R.armor, E)); // class features that raise speed (31-speed.js)
  E.push(...featWorn(R, 'speed')); R.speed = landSpeed(R, E); E.push(...featWorn(R, 'move'));
  R.moves = moveSpeeds(E);
  E.push(...moveSkillEffects(R.moves)); // swim, climb and fly speeds help those skills
  // HP: 1st level is the maximum of that class's die; later levels use each level's class die.
  const conPerm = mod(abilAtLevel(body, L)); const conNow = M[body];
  const fcbHp = fcbCount('hp', L);
  const tough = hasFeat('Toughness') ? Math.max(3, L) : 0;
  const hpFx = E.filter(e => e.t === 'hp' && e.v != null).reduce((s, e) => s + e.v, 0);
  const dice = []; for (let l = 1; l <= L; l++) dice.push(hdAt(l)); // gestalt: the larger die of the two classes
  const later = dice.slice(1); const first = dice[0];
  // what each level after the 1st adds, by the way the player picked (hpMode); a level with no roll yet counts its average
  const how = hpMode(), rollAt = l => { const v = +(C.hpRolls || {})[l]; return v >= 1 && v <= dice[l - 1] ? v : null; }, open = later.filter((d, i) => rollAt(i + 2) == null).length;
  const gain = dice.map((d, i) => i === 0 || how === 'max' ? d : how === 'raw' ? Math.floor((d + 1) / 2) : (how === 'rolled' && rollAt(i + 1)) || Math.ceil((d + 1) / 2));
  const myHp = mythicHp(); // mythic tiers: path bonus hit points per tier (99-mythic.js)
  const sizeHp = noCon ? noCon.hp : 0; // a construct's bonus hit points
  const common = conNow * L + fcbHp + tough + hpFx + myHp + sizeHp;
  const down = later.reduce((t, d) => t + Math.floor((d + 1) / 2), 0), up = later.reduce((t, d) => t + Math.ceil((d + 1) / 2), 0);
  // a Constitution penalty never takes a level below 1 hit point (Core Rulebook, Constitution)
  const atLeast1 = l => l.reduce((t, d) => t + Math.max(0, 1 - Math.floor(d) - conNow), 0), half = f => [first, ...later.map(d => f((d + 1) / 2))], lowDown = atLeast1(half(Math.floor)), lowUp = atLeast1(half(Math.ceil)), lowMain = atLeast1(gain);
  const dieTxt = [...new Set(later)].map(d => 'd' + d).join('/');
  R.hp = {
    raw: first + down + common + lowDown, house: first + up + common + lowUp,
    avg: first + Math.floor(later.reduce((t, d) => t + (d + 1) / 2, 0)) + common + lowDown,
    rolled: how === 'rolled' ? gain.reduce((a, b) => a + b, 0) + common + lowMain : null, main: gain.reduce((a, b) => a + b, 0) + common + lowMain, how, gain, open, // main: what the sheet, play mode and the exports use
    parts: [{ src: '1st level: maximum d' + first, v: first }, ...(L > 1 ? [{ src: `Levels 2–${L} (${dieTxt}): RAW average rounded down | HOUSE RULE rounded up`, v: down, alt: up }] : []),
      { src: noCon && body === 'Con' ? 'Construct: no Constitution' : `${body} modifier ${sgn(conNow)} × ${L}`, v: conNow * L }, ...(lowDown || lowUp ? [{ src: 'At least 1 hit point per level', v: lowDown, alt: lowUp }] : []), ...(sizeHp ? [{ src: `Construct: bonus for its size (${sizeNameNow()})`, v: sizeHp }] : []), ...(fcbHp ? [{ src: 'Favored class bonus (hp)', v: fcbHp }] : []), ...(tough ? [{ src: 'Toughness', v: tough }] : []), ...(hpFx ? [{ src: 'Other hp effects', v: hpFx }] : []), ...(myHp ? [{ src: `Mythic: ${C.mythic.path} tier ${mythicTier()}`, v: myHp }] : [])],
    conNote: conNow !== conPerm ? `Uses current ${body} modifier (${sgn(conNow)}, including gear). Without gear it is ${sgn(conPerm)}.` : ''
  };
  // class numbers (each class module adds its own, with its class level)
  R.sneak = sneakDice(L, E);
  // Domain and school slots belong to the class whose hook set them (matters with two casters).
  const slotBy = {};
  hookAll('calc', (h, n, c) => { const was = [R.domainSlots, R.slotLabel]; R.domainSlots = false; R.slotLabel = undefined; h(R, modsFor(c, M), n, E); if (R.domainSlots) slotBy[c] = R.slotLabel || 'domain'; R.domainSlots = was[0] || R.domainSlots; R.slotLabel = was[1] || R.slotLabel; });
  R.comp = compLevel() ? companionCalc(R) : null; // druid, ranger or cleric companion
  R.pack = packCalc(R); // the other animals of a pack (75-companion-pack.js)
  R.pets = petsCalc(R); // eidolon, phantom (75-pet-calc.js)
  R.familiar = familiarCalc(R); // 75-familiar-calc.js
  // spells: from each casting class (two with gestalt), at its caster level (prestige levels that add spellcasting included).
  // The first caster's numbers are also on R itself (R.spd, R.cl, R.dcBase...), as every view expects.
  R.casterCalc = R.casters.map(ci => casterCalc(ci, R, M, E, slotBy));
  Object.assign(R, R.casterCalc[0] || { spd: {}, known: {}, maxSpell: -1, dcSchool: {}, clSpell: {}, cl: 0, ca: null, conc: null, bonusKnown: {} });
  // skills
  const intPerm = mod(abilAtLevel('Int', L));
  const fcbSk = fcbCount('skill', L);
  const raceRanks = extraRanks(L, E);
  let classRanks = 0; const perCls = {};
  for (let l = 1; l <= L; l++) { const v = Math.max(1, skpAt(l) + intPerm); classRanks += v; const c = classesAt(l).find(x => classSkp(x) === skpAt(l)); perCls[c] = v; } // gestalt: the class with more skill points
  R.ranksAvail = { perLevel: Object.entries(perCls).map(([c, v]) => R.classes.length > 1 ? `${c} ${v}` : v).join(', '), perCls, total: classRanks + fcbSk + raceRanks, fcb: fcbSk, race: raceRanks, bg: bgPool(L) };
  R.headband = itemSkills(); // 36-gear-skills.js
  const use = rankUse(); R.ranksUsed = use.normal; R.bgUsed = use.bg;
  R.skill = {}; const classSkills = classSkillList(); // 18-class-skills.js
  for (const n of allSkillNames()) {
    // ability: the player's pick (Skills tab), else a trait's swap, else the skill's own; armor check penalty follows the skill, not the ability
    const sw = traitAbilSwap(n, M) || featAbilSwap(n, M) || archAbilSwap(n) || optionAbilSwap(n, M), aDef = sw ? sw.a : skillAbil(n), a = (C.skillAbil || {})[n] || aDef;
    const hb = R.headband.includes(n) ? L : 0, r = Math.max(Math.min(L, ranksIn(n) + hb), sharedRanks(n)), cs = inClassSkills(classSkills, n);
    const base = [{ src: hb ? `Ranks (${hb} from headband)` : r > ranksIn(n) ? 'Ranks (shared by the spirits)' : 'Ranks', v: r }, { src: a, v: M[a] }];
    if (cs && r > 0) base.push({ src: 'Class skill', v: 3 });
    if (ARMOR_CHECK.has(skillAbil(n)) && R.acp && !(n === 'Ride' && ridesUnhindered())) base.push({ src: 'Armor check penalty', v: R.acp });
    R.skill[n] = stat(base, t => t === 'skills' || t === 'skill:' + n || (t === 'skill:Knowledge' && n.startsWith('Knowledge')) || (t === 'skill:' + skillBase(n) && n !== skillBase(n)), E);
    R.skill[n].cs = cs; R.skill[n].a = a; R.skill[n].r = r; R.skill[n].aDef = aDef; R.skill[n].aSrc = sw ? sw.src : '';
  }
  // versatile performance substitutes
  R.vpSub = {};
  hookAll('afterSkills', (h, n) => h(R, n)); for (const [by, l] of optionStandIns()) skillStandsIn(R, by, l.split(', ')); // 66-option-effects.js
  // attacks
  R.attacks = attackRows(R, M, E, size);
  // wealth
  let market = 0, paid = 0, sell = 0, largest = null; R.gearIssues = [];
  for (const g of C.gear) { const m = +g.market || 0; market += m; paid += gearPaid(g); sell += gearSell(g); if (!largest || m > (+largest.market || 0)) largest = g; }
  for (const x of hbBought()) { market += x.market; paid += x.market; sell += x.market / 2; if (!largest || x.market > (+largest.market || 0)) largest = x; } // homebrew items with a price of their own (55-homebrew.js)
  const feats = C.gambit ? boughtTotal() : 0; const budget = +C.wealth || 0; // bought feats: Gambit house rule (71-feat-custom.js)
  R.wealth = { market, paid, sell, budget, largest, feats, spent: paid + feats, left: budget - paid - feats };
  return R;
}
/** Expanded Arcana adds a spell known of the highest level cast when it was taken (top), or two of lower levels: [{ top, left: 2 }],
    one row for each time it was taken, for the first class that has a list of spells known. */
function expandedArcana(ci, casters) {
  if (casters.find(x => x.SB.spont) !== ci) return [];
  return chosenFeats().filter(f => /^Expanded Arcana\b/i.test(f.n)).map(f => ({ top: castsUpTo(ci.cls, levelsIn(ci.cls, f.lvl)), left: 2 })).filter(x => x.top >= 0);
}
/** Takes n spells of level s from what the feat adds; returns how many it covers. */
function useExpanded(rows, s, n) {
  let got = 0; for (const x of rows) while (got < n && x.top >= s && x.left >= (x.top === s ? 2 : 1)) { x.left -= x.top === s ? 2 : 1; got++; }
  return got;
}
/* One caster's spell numbers: { ci, SB, store, cl, clParts, conc, spd, known, maxSpell, dcBase, dcSchool, clSpell, ca, bonusKnown, slotLabel }.
   dcSchool and clSpell: bonuses for a school or one spell, by name (spellDcMore, spellClMore in 73-trait-spells.js).
   store names the character fields that hold its spells (storeKeys: the second caster uses spells2, prepared2, extraKnown2, the third spells3...). */
function storeKeys(ci) { const n = ci && ci.idx ? ci.idx + 1 : ''; return { spells: 'spells' + n, prepared: 'prepared' + n, extraKnown: 'extraKnown' + n }; }
function casterCalc(ci, R, M, E, slotBy) {
  const SBc = ci.SB, TL = ci.lv, CA = SBc.cast, cm = M[CA] + (SBc.castMore || 0), store = storeKeys(ci);
  const K = { ci, caster: ci, SB: SBc, store, ca: CA, spd: {}, known: {}, maxSpell: -1, dcSchool: {}, clSpell: {}, domainSlots: !!slotBy[ci.cls] || !!SBc.slotFrom, slotLabel: slotBy[ci.cls] === 'domain' ? undefined : slotBy[ci.cls] }; // the extra slot: a domain's (no label), 'school' or 'spirit magic'
  // effects on caster level (e.g. orange prism ioun stone) raise CL and concentration, not spells per day
  const clStat = stat(ci.parts, t => t === 'cl', E);
  K.cl = clStat.total; K.clParts = clStat.parts.filter(p => p.on !== false);
  K.conc = stat([{ src: 'Caster level', v: K.cl }, { src: CA, v: M[CA] }], t => t === 'concentration', E);
  const spd = SBc.spd[TL] || []; const from = SBc.spd_from; const extra = C[store.extraKnown] || {};
  spd.forEach((base, i) => { const s = i + from; if (base == null) return; const bonus = s > 0 && cm >= s ? Math.floor((cm - s) / 4) + 1 : 0; const dom = K.domainSlots && s >= 1 ? domainSlotCount(ci.cls) : 0; K.spd[s] = { base, bonus, dom, total: base + bonus + dom }; K.maxSpell = Math.max(K.maxSpell, s); });
  if (SBc.spont) { const kn = SBc.known[TL] || []; for (let s = 0; s < kn.length; s++) if (kn[s] != null) K.known[s] = { base: kn[s], extra: C.gambit ? (+extra[s] || 0) : 0 }; if (K.spd[0] == null && K.known[0]) K.spd[0] = { base: 'at will', bonus: 0, dom: 0, total: 'at will' }; }
  if (SBc.spont && KNOWN_RULES[ci.cls]) for (const s of Object.keys(K.known).map(Number)) K.known[s].base = KNOWN_RULES[ci.cls](s, K.known[s].base, K.maxSpell, levelsIn(ci.cls)); // 14-casting-archetypes.js
  if (SBc.spont) for (const s of pieceSpells(ci.cls)) if (K.known[s]) K.known[s].base = Math.max(0, K.known[s].base - 1); // spells known given up for bardic masterpieces (66-more-choices.js)
  // favored class bonus "Add one spell known": any level below the highest, so each spell over a level's own limit uses one
  if (SBc.spont) { K.fcbKnown = { of: fcbSpellsKnown(ci.cls), used: 0 }; for (let s = 0; s < K.maxSpell; s++) if (K.known[s]) { const over = ((C[store.spells] || {})[s] || []).length - K.known[s].base - K.known[s].extra, v = Math.max(0, Math.min(over, K.fcbKnown.of - K.fcbKnown.used)); K.known[s].extra += v; K.fcbKnown.used += v; }
    K.expanded = expandedArcana(ci, R.casters); for (let s = K.maxSpell; s >= 0 && K.expanded.length; s--) if (K.known[s]) K.known[s].extra += useExpanded(K.expanded, s, Math.max(0, ((C[store.spells] || {})[s] || []).length - K.known[s].base - K.known[s].extra)); }
  K.dcBase = 10 + cm + E.filter(e => e.t === 'spelldc' && e.v != null).reduce((s, e) => s + e.v, 0);
  for (const e of E) if (e.t.startsWith('spellcl:') && e.v != null && (!e.kind || e.kind === ci.kind)) K.clSpell[e.t.slice(8)] = (K.clSpell[e.t.slice(8)] || 0) + e.v;
  for (const e of E) if (e.t.startsWith('spelldc:') && e.v != null && (!e.kind || e.kind === ci.kind)) K.dcSchool[e.t.slice(8)] = (K.dcSchool[e.t.slice(8)] || 0) + e.v;
  // bloodline, mystery, discipline and patron spells: { spell level: name }, from the caster's own class only. Hooks read R.spd: give them this caster's.
  K.archKnown = archKnownAt(SBc, levelsIn(ci.cls), K.maxSpell);
  const keep = R.spd; R.spd = K.spd; K.bonusKnown = Object.assign({}, Object.fromEntries(Object.entries(SBc.bonusKnown || {}).filter(([s]) => +s <= K.maxSpell)), ...hookAll('bonusKnown', (h, n, c) => c === ci.cls ? h(R, n) : {})); R.spd = keep;
  return K;
}
/* Attacks. Row fields: weapon, abil (Str/Dex), dmgAbil (Str/Dex/none), enh, hand (one/two/main/off),
   natural (''/primary/secondary), atk and dmgBonus (extra), dmg and crit (override). */
function weaponOf(name) {
  name = oneName(name); if (SIGIL_TAIL.test(name)) { const x = weaponOf(bareArms(name)); return { ...x, w: changedWeapon(x.w, namedOn(name)) }; } // 56-sigils-named.js
  const m = /^\+(\d)\s+(.+)$/.exec(String(name || '').trim()); const full = (m ? m[2] : String(name || '')).replace(/\s*\((off hand|main hand|offhand)\)\s*$/i, '').trim();
  // "+2 holy cold iron greatsword": drop leading words (special abilities, materials, masterwork) until a weapon matches
  const words = full.split(/\s+/); let base = full.replace(/^(masterwork|mithral|cold iron|adamantine|silver(ed)?)\s+/i, ''), w = null;
  for (let i = 0; i < words.length && !w; i++) { const b = words.slice(i).join(' '); const e = EQUIP.get(lc(b)); if (e && /^weapons-/.test(e.g || '')) { w = e; base = b; } }
  if (!w && /\)$/.test(full) && !EQUIP.get(lc(base))) { const bare = String(name).replace(/\s*\([^()]*\)\s*$/, ''), x = bare !== String(name) && weaponOf(bare); if (x && x.w) return x; } // "Composite longbow (+2 Str)"
  const other = w ? null : EQUIP.get(lc(base)); // a flask or a net; a siege engine's bomb isn't the alchemist's
  return { w: w || (other && other.g !== 'gear-siege-engines' ? other : null), base, enh: m ? +m[1] : null };
}
/* Weapon Focus and the other WEAPON_CHOICE feats (50-templates.js) taken without naming the weapon: the character's main
   weapon (the first attack row with a known weapon) counts, and openItems and the Feats tab ask for the choice. */
const bareWeaponFeats = () => chosenFeats().filter(f => WEAPON_CHOICE.test(f.n));
function mainWeapon() { for (const a of C.attacks) { const x = weaponOf(a.base || a.weapon || a.name); if (x.w) return lc(x.w.n); } return ''; }
const sameWeapon = (a, b) => lc(a).replace(/s$/, '') === lc(b).replace(/s$/, '');
const STANDS_FOR = { 'holy book': 'light mace' }; // a living grimoire's book strikes as one, and that is what the attack row is called
const featParamFor = (feat, base) => !!base && chosenFeats().some(f => lc(f.n.replace(/\s*\(.*\)$/, '')) === lc(feat) && weaponFeatFits(feat, STANDS_FOR[lc(featParam(f.n) || '')] || featParam(f.n) || (WEAPON_CHOICE.test(f.n) ? mainWeapon() : ''), base)); // with Elephant in the Room: a weapon group (71-feat-eitr.js)
/** What an attack row is, for effects like "attack:bow +1" and "damage:melee +2": melee or ranged, bow, unarmed. */
const attackKinds = (w, base, ranged) => new Set([(w ? isRangedWeapon(w) : ranged) ? 'ranged' : 'melee', w && W_IS.bow(w) && !W_IS.crossbow(w) ? 'bow' : '', sameWeapon('unarmed strike', base) ? 'unarmed' : '']);
/** An attack row with "auto" abilities worked out from its weapon and the feats. */
function autoRow(a, M) {
  if (a.abil !== '' && a.dmgAbil !== '') return a;
  const x = weaponOf(a.base || a.weapon || a.name), d = autoAbils(a, x.w, x.base, M);
  return Object.assign({}, a, { row: a, abil: a.abil || d.abil, dmgAbil: a.dmgAbil || d.dmgAbil, dmgCap: a.dmgAbil ? null : d.cap });
}
/** A weapon's damage dice at the size it has in the character's hands. The table lists Small and Medium; other sizes go up or down from there. */
function weaponDice(w) {
  const at = s => (new RegExp('([^,]+) \\(' + s + '\\)').exec(w.dmg) || [])[1], size = weaponSize(), k = SIZE_ORDER.indexOf(size);
  let d = (at(lc(size)) || at('medium') || String(w.dmg).split(/[ ,]/)[0]).trim(); if (at(lc(size)) || k < 0) return d;
  for (let i = SIZE_ORDER.indexOf('Medium'); i < k; i++) d = DIE_UP[d] || d;
  if (k < SIZE_ORDER.indexOf('Small')) { d = (at('small') || DIE_DOWN[d] || d).trim(); for (let i = SIZE_ORDER.indexOf('Small'); i > k; i--) d = DIE_DOWN[d] || d; }
  return d;
}
const ARMOR_UNTRAINED = 'Not proficient with the armor or shield (check penalty)';
function attackRows(R, M, E, size) {
  const atkFx = stat([], t => t === 'attack', E).total, dmgFx = stat([], t => t === 'damage', E).total;
  const twf = C.attacks.some(a => a.hand === 'off');
  const offLight = C.attacks.filter(a => a.hand === 'off').every(a => { const w = weaponOf(a.weapon).w; return !w || /light/i.test((w.cat || '') + (w.type || '') + (w.g || '')) || /dagger|short sword|kukri|sap|light/i.test(a.weapon); });
  // a.base names the standard weapon a homebrew row works as (feats, proficiency, size dice); a.mods, a.prof and a.plus come from homebrew too
  const hasTWF = hasFeat('Two-Weapon Fighting') || hasArch('Picaroon'), // two-weapon finesse
    doubleSlice = hasFeat('Double Slice'), held = profHeld();
  const rows = [...(FORM && !formKeepsWeapons() ? [] : [...(oozeBody() ? [] : C.attacks).map(a => autoRow(a, M)), ...homebrewAttacks(M), ...hookAll('attacks', (h, n) => h(R, M, n)).flat(), ...classAttacks(M, R)]), ...(FORM ? formAttacks(M) : [])];
  return finishRows(rows.map(a => {
    const { w: found, base, enh: nameEnh } = weaponOf(a.base || a.weapon || a.name), w = found && a.cls && !/^weapons-/.test(found.g || '') ? null : found; // an alchemist's bomb isn't the siege engine's
    const enh = a.enh !== '' && a.enh != null ? +a.enh : (nameEnh || (!a.cls && sameWeapon('unarmed strike', base) ? unarmedEnh() : 0));
    const nat = a.natural || (a.hand === 'nat1' ? 'primary' : a.hand === 'nat2' ? 'secondary' : ''); const parts = [];
    const abil = attackAbility(a, w, M); parts.push({ src: 'BAB', v: R.bab }, { src: abil, v: M[abil] });
    if (enh) parts.push({ src: 'Enhancement', v: enh });
    else if (/\b(masterwork|adamantine|mithral)\b/i.test(a.weapon || '')) parts.push({ src: 'Masterwork', v: 1 }); // these are always masterwork
    if (size[0]) parts.push({ src: 'Size', v: size[0] });
    if (featParamFor('Weapon Focus', base)) parts.push({ src: 'Weapon Focus', v: 1 });
    if (featParamFor('Greater Weapon Focus', base)) parts.push({ src: 'Greater Weapon Focus', v: 1 });
    if (atkFx) parts.push({ src: 'Effects', v: atkFx });
    const kinds = attackKinds(w, base, a.ranged), kindFx = stat([], t => t.startsWith('attack:') && kinds.has(t.slice(7)), E).total, kindDmg = stat([], t => t.startsWith('damage:') && kinds.has(t.slice(7)), E).total; if (kindFx) parts.push({ src: 'Effects', v: kindFx });
    // the ability on damage: some class features ask for it
    const dexDmg = a.dmgAbil !== 'none' && (hookAll('dexDamage', (f, n) => f(base, n)).some(Boolean) ? 'finesse training' : !isRangedWeapon(w) && (dexDamageFeat(w, base, a) || agileFor(w, base, a)));
    const dexBy = M.Dex > M.Str ? dexDmg : '', dmA = dexBy ? 'Dex' : (a.dmgAbil || 'Str');
    const xm = [...hookAll('attackMods', (h, n) => h(base, w, a, n)).flat(), ...classWeaponMods(w, base, a, M, dmA), ...featWeaponMods(w, base, a, M), ...weaponAbilityMods(w, a), ...abpWeapon(a), ...(a.mods || [])].filter(Boolean); // [{ src, atk, dmg, dice, crit, multi }]; a.mods: homebrew
    for (const x of xm) if (x.atk) parts.push({ src: x.src, v: x.atk });
    if (+a.atk) parts.push({ src: 'Other', v: +a.atk });
    const prof = a.prof === true || nat ? true : w ? weaponProf(w, a.hand, held) : a.cls ? true : null;
    if (prof === false) parts.push({ src: 'Not proficient', v: -4 });
    if (R.acpAttack) parts.push({ src: ARMOR_UNTRAINED, v: R.acpAttack });
    if (twf && (a.hand === 'main' || a.hand === 'off')) { const pen = a.hand === 'main' ? (hasTWF ? -2 : -4) - (offLight ? 0 : 2) : (hasTWF ? -2 : -8) - (offLight ? 0 : 2); parts.push({ src: 'Two-weapon fighting' + (offLight ? ' (light off-hand)' : ''), v: pen }); }
    if (w && w.n === 'Double hackbut') parts.push({ src: 'Not on its carriage', v: -4 }); // 38-table-effects.js has the switch
    if (nat === 'secondary') parts.push(hasFeat('Multiattack') ? { src: 'Secondary natural attack (Multiattack)', v: -2 } : { src: 'Secondary natural attack', v: -5 });
    const first = parts.reduce((t, p) => t + p.v, 0);
    let count = 1;
    if (a.single) count = 1;
    else if (a.its) count = 0;
    else if (!nat) { if (a.hand === 'off') count = offHandAttacks(R.bab); else for (let b = R.bab - 5; b > 0; b -= 5) count++; }
    const its = a.its ? a.its.map(d => first + d) : Array.from({ length: count }, (_, i) => first - 5 * i); // a.its: class rows give offsets (brawler's flurry)
    // damage
    const dm = dmA === 'Dex' ? M.Dex : dmA === 'none' ? 0 : a.dmgCap != null ? Math.min(M.Str, a.dmgCap) : M[dmA] ?? M.Str;
    const mult = a.mult ? a.mult : dexBy === AGILE && a.hand === 'two' ? 1 : a.hand === 'off' && doubleSlice && dmA === 'Str' ? 1 : a.hand === 'off' || nat === 'secondary' ? 0.5 : (a.hand === 'two' && !isRangedWeapon(w)) || (nat === 'primary' && a.only) ? 1.5 : 1;
    const dmgParts = [{ src: dmA + (dexBy ? ` (${dexBy})` : '') + (mult !== 1 ? ' ×' + mult : a.hand === 'off' && doubleSlice && !a.mult && dmA === 'Str' ? ' (Double Slice)' : ''), v: dm > 0 ? Math.floor(dm * mult) : dm }];
    if (enh) dmgParts.push({ src: 'Enhancement', v: enh });
    if (featParamFor('Weapon Specialization', base)) dmgParts.push({ src: 'Weapon Specialization', v: 2 });
    if (featParamFor('Greater Weapon Specialization', base)) dmgParts.push({ src: 'Greater Weapon Specialization', v: 2 });
    if (dmgFx + kindDmg) dmgParts.push({ src: 'Effects', v: dmgFx + kindDmg });
    for (const x of xm) if (x.dmg) dmgParts.push({ src: x.src, v: x.dmg });
    if (+a.dmgBonus) dmgParts.push({ src: 'Other', v: +a.dmgBonus });
    const dsum = dmgParts.reduce((t, p) => t + p.v, 0);
    let dice = a.dmg; if (!dice && w && w.dmg) { dice = weaponDice(w); }
    if (!dice && sameWeapon('unarmed strike', base)) dice = unarmedDice();
    for (const x of xm) for (let i = 0; i < (x.grow || 0); i++) dice = DIE_UP[dice] || dice; // butterfly's kiss
    dice = impactDice(w, a, dice);
    for (const x of xm) if (x.dice && dieAvg(x.dice) > dieAvg(dice)) dice = x.dice; // sacred weapon: the larger die
    if (a.plus) dice = (dice || '?') + ' + ' + a.plus; // extra dice on top of the weapon's (homebrew shotgun hammer)
    // a crit typed on a row is final; a class row's own crit and the weapon's double with Improved Critical (feat or class feature)
    const dbl = featParamFor('Improved Critical', base) || xm.some(x => x.crit), multi = xm.reduce((t, x) => t + (x.multi || 0), 0), crit = a.crit && (!a.cls || a.ownCrit) ? a.crit : critText(a.crit || (w ? w.crit : nat || /unarmed/i.test(base) ? 'x2' : '') || '', dbl, multi);
    return { a, w, nat, mult, dice, abil, dmgAbil: dmA, prof, its: a.auto ? ['auto'] : its, parts, dmgParts, dmg: (dice || '?') + (dsum ? ' ' + sgn(dsum) : ''), crit, extras: weaponExtras(a), label: a.weapon || a.name || '' };
  }), R);
}
/** A weapon's critical text ("19-20/x2") with a doubled threat range (Improved Critical) and a higher multiplier. */
function critText(c, dbl, multi = 0) {
  const m = /^(\d+)(?:-20)?\/x(\d)$/.exec(c) || /^()x(\d)$/.exec(c); if (!m || (!dbl && !multi)) return c;
  const range = (21 - (+m[1] || 20)) * (dbl ? 2 : 1), x = 'x' + (+m[2] + multi);
  return range > 1 ? `${21 - range}-20/${x}` : x;
}
/** The character's size; in a wild shape form (FORM, 37-wild-shape.js) the form's. */
const sizeNameNow = () => FORM ? FORM.size : raceSizeName();
function hpPerm(l, up) { // HP at level l with permanent Con (no gear)
  let hp = hdAt(1); for (let k = 2; k <= l; k++) { const d = hdAt(k); hp += up ? Math.ceil((d + 1) / 2) : Math.floor((d + 1) / 2); }
  const t = chosenFeats(l).find(f => lc(f.n) === 'toughness');
  return hp + ((noConstitution() || {}).hp || 0) + mod(abilAtLevel(bodyAbility(), l)) * l + fcbCount('hp', l) + (t ? Math.max(3, l) : 0);
}
// AC bonuses that count for CMD too (deflection, dodge, insight, luck, morale...); companions use it as well
const raisesCmd = p => p.on && !p.noCmd && !['armor', 'shield', 'natural', 'enhancement', 'size'].includes(p.type);
// Sneak attack dice: from every class table ("sneak attack +Nd6"), plus effects with target "sneak".
const ARCH_SNEAK = { 'Eldritch Scoundrel': n => everyFrom(3, 4)(n), 'Carnivalist': n => everyFrom(2, 4)(n) }; // archetypes with slower dice than the class table: class level => dice
const slowSneak = cls => { const own = Object.keys(ARCH_SNEAK).find(hasArch); return own && archClassOf(ARCH.get(lc(own))) === cls ? ARCH_SNEAK[own] : null; };
/** The class table's "sneak attack +5d6" as the archetype has it ('' while it has none). */
const ownSneak = (cls, n, x) => { const own = /^sneak attack \+\d+d6$/i.test(x) && slowSneak(cls); return own ? own(n) ? `Sneak attack +${own(n)}d6` : '' : x; };
/** Gestalt: a feature both sides have goes at the rate of the faster one, so only the better side's parts count. A part without a class (a feat, an item) always does. */
function fasterSide(parts, upTo) {
  if (!gestaltOn()) return parts;
  const on = [0, 1].map(s => new Set(sideClasses(s, upTo).map(([c]) => c))), sum = on.map(set => parts.reduce((t, p) => t + (set.has(p.cls) ? p.v : 0), 0)), side = on[sum[1] > sum[0] ? 1 : 0];
  return parts.filter(p => !p.cls || side.has(p.cls));
}
/** The sum of rows [[class, amount]], with gestalt that of the faster side. A class on neither side (variant multiclassing) counts beside both. */
const sharedSum = (rows, upTo = C.level) => { const held = heldClasses(upTo).map(([c]) => c); return fasterSide(rows.map(([c, v]) => ({ cls: held.includes(c) ? c : '', v })), upTo).reduce((t, p) => t + p.v, 0); };
/** Effects of class features ({ cls, feat }: whose, and which feature): with gestalt, one that both sides have (track, trapfinding, trap sense) counts
    at the rate of the faster side, compared for each number it changes. Effects without those two marks, and those that set a number, all stay;
    sneak attack has its own exceptions (sneakDice). */
function sharedFx(E) {
  if (!gestaltOn()) return E;
  const held = new Set(heldClasses().map(([c]) => c)), by = new Map();
  for (const e of E) if (held.has(e.cls) && e.feat && e.v != null && e.t !== 'sneak') { const k = [e.feat, e.t, e.type, e.vs, e.cond].join('|'); by.set(k, [...(by.get(k) || []), e]); }
  const slower = new Set(); for (const l of by.values()) if (l.length > 1) { const kept = fasterSide(l); for (const e of l) if (!kept.includes(e)) slower.add(e); }
  return slower.size ? E.filter(e => !slower.has(e)) : E;
}
/** Archetypes whose sneak attack says that it stacks with sneak attack from another source: with gestalt it adds to the other side's. */
const SNEAK_ADDS = new Set(['Snakebite Striker', 'Nature Fang', 'Greensting Slayer', 'Zealot']);
function sneakDice(upTo, E) {
  const parts = [];
  for (const [c, n] of featureClasses(upTo)) { let best = 0; for (let k = 1; k <= n; k++) { const m = /sneak attack \+(\d+)d6/i.exec(progRow(c, k)[5]); if (m) best = Math.max(best, +m[1]); } const own = slowSneak(c); if (own) best = own(n); if (best && !replacedBy('sneak attack', c)) parts.push({ src: c, cls: c, v: best }); }
  for (const e of (E || [])) if (e.t === 'sneak' && e.v != null) { const arch = S(e.src).split(':')[0]; parts.push({ src: e.src, cls: hasArch(arch) && !SNEAK_ADDS.has(arch) ? archClassOf(ARCH.get(lc(arch))) : '', v: e.v }); }
  const best = fasterSide(parts, upTo); return { total: best.reduce((t, p) => t + p.v, 0), parts: best, all: parts };
}
// Selling an item gives half its market price (Core Rulebook), however it was paid for, a used wand the share of its charges left, and more with a Commerce Soul in the party (57-soul-kinds.js).
const gearSell = g => Math.floor((+g.market || 0) / 2 * chargesWorth(g) * (1 + tradeBonus()) + 1e-9);
// Crafting pays half of the magic part; an item-maker recipe records what is paid in full (base item, masterwork, material, costly components).
function gearPaid(g) { const m = +g.market || 0; if (g.how === 'crafted') { const full = Math.min(m, +(g.made && g.made.full) || 0); return full + (m - full) / 2; } if (g.how === 'found') return 0; if (g.how === 'custom') return +g.paid || 0; return m; }
function craftFeatFor(g) { const it = findItem(g.item) || findItem(String(g.item).replace(/\s*\(.*\)$/, '').replace(/\s*\+\d+.*$/, '')); return it ? (it.cf || []) : null; }

/** "Perform (song)", "Perform (any)": ranks in any one Perform skill do. */
const ANY_PERFORM = /^Perform(?: \((?:song|any[^)]*)\))?$/;
/* ---------- feat prerequisite check ---------- */
// "Fighter 4" style feat prerequisites: levels in that class, plus levels that count as it
// (brawler martial training: fighter and monk; Core and Unchained rogue; warpriest bonus feats via slot.qual).
function classReq(c, n, atLvl, qual = {}) {
  const base = x => lc(x).replace(/ \(unchained\)$/, ''), kinds = Object.keys(D.classes).filter(x => base(x) === base(c)), k = kinds[0]; // "monk level 3": the core or the unchained one
  let have = kinds.reduce((t, x) => t + levelsIn(x, atLvl), 0);
  // Levels in other classes that count as this one (class text, build_data counts_as), plus any module countsAs hook.
  let as = hookAll('countsAs', (h, m, cls) => h(c, levelsIn(cls, atLvl))).reduce((t, x) => t + (x || 0), 0);
  for (const [cls] of heldClasses()) { const ca = (D.classes[cls].counts_as || {})[lc(c)]; const lv = levelsIn(cls, atLvl);
    if (ca && lv >= ca.from && !(ca.feature && replacedBy(ca.feature))) as += Math.floor(lv * ca.frac); }
  // archetype features that count as another class's levels (magus myrmidarch fighter training, ...): build_data counts_as
  for (const an of C.archetypes || []) { const a = ARCH.get(lc(an)); const cls = archClassOf(a); const ca = a && cls && (a.counts_as || {})[lc(c)];
    if (ca) { const lv = levelsIn(cls, atLvl); if (lv >= ca.from) as = Math.max(as, Math.floor(lv * ca.frac)); } }
  have = Math.max(have + as, lc(c) === 'fighter' ? qual.fighter || 0 : 0, qual.standIn ? qual.standIn(c) : 0); // standIn: 35-prereq-exceptions.js
  if (gestaltOn()) have = Math.min(have, Math.max(atLvl || C.level, qual.fighter || 0)); // two sides that count as one class don't add up past the character's level
  const known = k || as || qual.fighter;
  return [known ? have >= n : null, `${c} level ${n}` + (known ? ` (have ${have})` : '')];
}
/** What a character has at level atLvl towards the requirements of f, a feat or a prestige class (35-prestige-entry.js):
    ability scores, base attack bonus, feats, casting and skill ranks. */
function prereqCtx(f, name, atLvl, slot, qual = {}) {
  const abil = a => prereqAbility(f, a, atLvl, slot);
  const bases = baseAt(atLvl); const bab = Math.max(bases.bab, qual.bab || 0, prereqBab(f, atLvl)); const cis = casterInfos(atLvl); const cl = Math.max(0, ...cis.map(x => x.cl));
  const clOf = kind => Math.max(-1, ...cis.filter(x => x.kind === kind).map(x => x.cl));
  const prior = chosenFeats().filter(x => x.lvl <= atLvl && lc(x.n) !== lc(name)).map(x => lc(x.n));
  const hasF = n => prior.includes(lc(n)) || prior.some(p => p.replace(/\s*\(.*\)$/, '') === lc(n)) || profFeatHeld(n) || featCounted(n, atLvl) || prereqFeatHeld(f, n, atLvl) || eitrHeldVia(n, hasF) || eitrGroupHeld(n, prior) || eitrGiven(n, atLvl) || (lc(n) === 'unarmed combatant' && eitrUnarmed(atLvl));
  const ranksBy = n => { const r = ranksIn(n); return PLAN_FROM && r >= PLAN_FROM ? atLvl : Math.min(atLvl, r); }; // while planning ahead, a skill at its maximum stays there
  const ranksAt = s => { if (ANY_PERFORM.test(s)) return Math.max(0, ...allSkillNames().filter(n => n.startsWith('Perform')).map(ranksBy)); const opts = s.split(/ or /); let best = 0; for (const o of opts) { let n = o.trim(); const mm = /^(\w[\w ]*?) \(([^)]+)\)$/.exec(s); if (mm && mm[2].includes(' or ')) { for (const t of mm[2].split(/ or /)) best = Math.max(best, ranksBy(mm[1] + ' (' + t.trim() + ')')); continue; } const exact = allSkillNames().find(x => lc(x) === lc(n)); best = Math.max(best, exact ? ranksBy(exact) : 0); } return best; };
  return { at: atLvl, bases, bab, abil, hasF, prior, casters: cis, cl, clOf, ranks: ranksAt };
}
// slot (optional): the feat slot, for class slots that waive prerequisites (ranger combat style) or
// qualify with other numbers (warpriest bonus feats use warpriest level as BAB and fighter level).
function checkFeat(name, atLvl, slot) {
  const f = findFeat(name); const res = { ok: [], bad: [], check: [] };
  if (!f) { res.check.push('Not found in the reference data'); return res; }
  // a feat put in a slot when a racial trait or archetype already grants it (e.g. Improved Initiative with Quick Reactions)
  const again = featRepeats(name); // a repeatable feat may stand beside the copy a class or race gives (34-feat-repeats.js)
  const dup = slot && !slot.fixed && !again && featSlots().find(s => s.fixed && !s.eitrFree && lc(s.fixed) === lc(name)); if (dup) { res.bad.push(`Already granted by ${dup.why}: pick another feat here`); return res; }
  const giver = slot && !slot.fixed && !slot.noPrereq && !again && featGivenBy(name, atLvl); if (giver) { res.bad.push(`Your ${lc(giver)} levels already give you this: pick another feat here`); return res; }
  if (slot && slot.allow && !slot.allow.ok(f, name)) res.bad.push(`Not a ${slot.allow.txt}`);
  const eIssue = !(slot && slot.fixed) && eitrSlotIssue(name); if (eIssue) { res.bad.push(eIssue); return res; }
  if (slot && slot.noPrereq) { res.ok.push(slot.noPrereq === true ? 'Prerequisites waived' : slot.noPrereq); return res; }
  if (slot && slot.fixed && lc(slot.fixed.replace(/\s*\(.*\)$/, '')) === lc(f.n)) { res.ok.push('Granted by ' + slot.why); return res; }
  const waived = prereqWaivedBy(f, atLvl); if (waived) { res.ok.push('Prerequisites met through ' + waived); return res; }
  const q = f.req || {}, qual = Object.assign({ standIn: c => prereqLevels(f, c, atLvl, featParam(name)) }, slot && slot.qual);
  const ctx = prereqCtx(f, name, atLvl, slot, qual), { bases, bab, abil, hasF, prior, cl, clOf, ranks: ranksAt } = ctx; // ctx: for 35-prereq-checks.js too
  const one = (k, v) => {
    switch (k) {
      case 'abil': return Object.entries(v).map(([a, n]) => [abil(a) >= n, `${a} ${n} (have ${abil(a)})`]);
      case 'bab': return [[bab >= v, `BAB +${v} (have +${bab})`]];
      case 'feats': return v.map(n => { // "Weapon Focus (same choice)": the same weapon or school as this feat
        const sameRef = /\((same|selected|chosen)[^)]*\)$/i.test(n); const same = sameRef && featParam(name); const b = n.replace(/\s*\(.*\)$/, '');
        if (sameRef && !same) return [hasF(b), n]; // no weapon or school picked yet: any version of the feat counts
        return [same ? hasF(b + ' (' + featParam(name) + ')') || prior.some(p => p.replace(/\s*\(.*\)$/, '') === lc(b) && lc(featParam(p)).replace(/s$/, '') === lc(featParam(name)).replace(/s$/, '')) : (hasF(n.replace(/\s*\(.*?\d+\)$/, '')) || hasF(n)), n]; });
      case 'skills': return Object.entries(v).map(([s, n]) => [ranksAt(s) >= n, `${s} ${n} ranks (have ${ranksAt(s)} by level ${atLvl})`]);
      case 'cl_char': return [[atLvl >= v, `Character level ${v}`]];
      case 'caster': return [[cl >= v, `Caster level ${v} (have ${cl})`]];
      case 'class': if (lc(name) === 'weapon specialization (quarterstaff)' && hasF('Quarterstaff Master')) return [[true, 'No fighter levels needed (Quarterstaff Master)']];
        return Object.entries(v).map(([c, n]) => /arcane caster/.test(c) ? [clOf('arcane') >= n, `Arcane caster level ${n}`] : /divine caster/.test(c) ? [clOf('divine') >= n, `Divine caster level ${n}`] : classReq(c, n, atLvl, qual));
      case 'hd': return [[atLvl >= v, `${v} Hit Dice`]];
      case 'first_level': return [[atLvl === 1, '1st level only']];
      case 'base_save': return (Array.isArray(v[0]) ? v : [v]).map(([s, n]) => [bases[lc(s)] >= n, `Base ${s} save +${n}`]);
      case 'prof': return v.map(x => { const pick = /selected|chosen|^(the )?weapon$/i.test(x), w = pick && featParam(name); if (pick && !w) return [true, 'Proficient with the one you choose']; return [proficientWith(w || x, hasF), 'Proficient with ' + (w || x)]; });
      case 'any': return v.map(alts => { const rs = alts.map(([kk, vv]) => one(kk, kk === 'feat' ? [vv] : kk === 'class' ? { [vv[0]]: vv[1] } : (kk === 'bab' || kk === 'caster' || kk === 'hd') ? vv : [vv].flat ? [].concat(vv) : vv).flat()); const okAny = rs.some(r => r[0] === true); const chk = rs.some(r => r[0] === null); return [okAny ? true : chk ? null : false, 'One of: ' + alts.map(a => a.join(' ')).join(' / ')]; });
      case 'feat': return v.map(n => [hasF(n), n]);
      default: return [].concat(v).map(x => PREREQ_KINDS[k] ? PREREQ_KINDS[k](x, ctx) : [null, k + ': ' + (typeof x === 'object' ? JSON.stringify(x) : x)]);
    }
  };
  for (const [k, v] of Object.entries(q)) for (const [r, txt] of one(k, v)) (r === true ? res.ok : r === false ? res.bad : res.check).push(txt);
  if (f.req_text) for (const [r, txt] of textPrereqs(f.req_text, ctx)) (r === true ? res.ok : r === false ? res.bad : res.check).push(txt);
  return res;
}
