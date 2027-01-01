/* ---------- quick fill: finishes the tabs a build plan leaves open ----------
   quickPicks() (92-quick-picks.js) fills class choices; this file does the same for feats, traits, spells and gold.
   Used by Quick build, and by the "Fill the rest for me" button on the step card of each tab.
     quickFeats()   plan feats that are illegal here are moved or get their prerequisite (planRepair, on the rules of
                    71-feat-refit.js), then every empty slot up to the current level takes the best rated legal feat
     quickTraits()  up to the number allowed: the plan's, then the guide's best rated, one per category
     quickSpells()  every open spell known or prepared, for each caster: the plan's, then the guide's best rated
     quickUpgrades() gold left after the gear kit: the worn bonuses, armor and weapons go up, cheapest step first
   Nothing the player chose is changed, except feats whose prerequisites aren't met, and only by Quick build.
   Each returns what it did as [{ label, n }] for picksList(). */

/* ----- ability scores ----- */
/** Scores for a character whose plan names none: bought step by step in this order, as far as the budget goes. Then the
    casting score goes up to what the highest spell level asks for, paid with a score the class uses least. */
function quickScores() {
  const cost = D.pb_costs, spent = () => ABIL.reduce((s, a) => s + (cost[C.pointBuy[a]] || 0), 0), main = keyAbil(C.cls);
  if (ABIL.every(a => +C.pointBuy[a] === 10)) {
    const order = [[main, 15], ['Con', 14], [main === 'Dex' ? 'Str' : 'Dex', 14], [main, 16], ['Wis', 12], [main, 17], ['Int', 12], [main, 18], ['Str', 12], ['Cha', 12]];
    for (const [a, to] of order) { const was = +C.pointBuy[a]; if (to <= was || to > C.pbMax) continue; C.pointBuy[a] = to; if (spent() > C.pbBudget) C.pointBuy[a] = was; }
  }
  R = calc(); const K = (R.casterCalc || [])[0]; if (!K || !K.ca) return;
  for (let need = 10 + K.maxSpell - castScore(K), least = ['Int', 'Cha', 'Wis', 'Str'].filter(a => a !== K.ca && a !== main), guard = 0; need > 0 && guard < 20; guard++) {
    const up = +C.pointBuy[K.ca] + 1; if (up > Math.min(14, C.pbMax)) break; C.pointBuy[K.ca] = up; need--;
    for (const low of [10, 8]) for (const a of least) while (spent() > C.pbBudget && +C.pointBuy[a] > Math.max(low, C.pbMin)) C.pointBuy[a]--;
    if (spent() > C.pbBudget) { C.pointBuy[K.ca] = up - 1; break; }
    for (const a of ['Con', 'Dex', 'Wis', 'Int', 'Str', 'Cha']) while (spent() < C.pbBudget && cost[+C.pointBuy[a] + 1] != null && spent() + cost[+C.pointBuy[a] + 1] - cost[C.pointBuy[a]] <= C.pbBudget && +C.pointBuy[a] < C.pbMax) C.pointBuy[a]++; // points the trade left over
  }
}

/** A full caster whose plan raises another score (a channeling cleric's Charisma): the last increases go to the casting
    score, as many as the highest spell level still needs after the gear. */
function castIncreases() {
  const out = []; R = calc(); const K = (R.casterCalc || [])[0]; if (!K || !K.ca || !(K.maxSpell > C.level * 0.4 + 0.5)) return out;
  let need = 10 + K.maxSpell - castScore(K); if (need < 1 || need > 2) return out;
  for (const l of [20, 16, 12, 8, 4]) if (need > 0 && l <= C.level && C.increases[l] && C.increases[l] !== K.ca) { C.increases[l] = K.ca; need--; out.push({ label: `Ability increase at ${l}`, n: K.ca }); }
  R = calc(); return out;
}

/* ----- feats ----- */
// Feats nearly everybody qualifies for and can use, for a slot no rated feat fits
const QUICK_FEATS = ['Toughness', 'Improved Initiative', 'Iron Will', 'Dodge', 'Lightning Reflexes', 'Great Fortitude', 'Power Attack', 'Combat Reflexes', 'Weapon Focus', 'Blind-Fight', 'Extend Spell', 'Empower Spell', 'Reach Spell', 'Silent Spell', 'Still Spell', 'Scribe Scroll', 'Run', 'Endurance', 'Skill Focus (Perception)', 'Alertness'];
/** Fits the followed plan's feats to this character: another race or level order can leave prerequisites open. */
function planRepair() {
  const toCome = new Set(C.bonusFeats.filter(b => b.why === FROM_PLAN && b.lvl > C.level).map(b => b.n));
  return atFullLevel(() => {
    const out = { swapped: [], freed: [], moved: 0, added: [], dropped: [] }, open = () => featSlots().filter(s => !s.fixed).sort((a, b) => a.lvl - b.lvl);
    const nameIn = s => s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key] || '', own = s => s.bonus != null && C.bonusFeats[s.bonus].why !== FROM_PLAN;
    const put = (s, n) => { if (s.bonus != null) C.bonusFeats[s.bonus].n = n; else if (n) C.feats[s.key] = n; else delete C.feats[s.key]; };
    // a feat in a slot this character doesn't have (the plan's human bonus feat on an elf) goes to the first empty slot that can take it
    const keys = new Set(featSlots().map(s => s.key));
    for (const [k, n] of Object.entries(C.feats)) { if (!n || keys.has(k)) continue; delete C.feats[k]; const s = open().find(x => !nameIn(x) && !checkFeat(n, x.lvl, x).bad.length); if (s) { put(s, n); out.moved++; } }
    refitRepair({ open, nameIn, put, own, empty: new Set(), wrongBefore: new Set(), out });
    // a plan's feat that got no slot goes into the next empty one that takes it; without one it goes: nobody has more feats than slots
    for (const b of C.bonusFeats.filter(b => b.n && b.why === FROM_PLAN)) {
      const n = b.n; b.n = ''; const s = hasFeat(n) ? null : open().find(x => x.bonus == null && x.lvl >= b.lvl && !nameIn(x) && !checkFeat(n, x.lvl, x).bad.length);
      if (s) { put(s, n); out.moved++; } else if (!hasFeat(n)) out.dropped.push(n);
    }
    // whatever is still not allowed goes; quickFeats() fills the slot
    for (let guard = 0; guard < 20; guard++) { const s = open().find(s => nameIn(s) && !own(s) && checkFeat(nameIn(s), s.lvl, s).bad.length); if (!s) break; out.dropped.push(nameIn(s)); put(s, ''); }
    // a prerequisite added only for feats of levels to come that got no slot (a class option gives them then, prerequisite
    // and all) hands its slot back to the feat the plan's picks name for it
    const wrong = () => open().filter(s => nameIn(s) && checkFeat(nameIn(s), s.lvl, s).bad.length).length;
    const needs = (d, n) => { const s = open().find(s => nameIn(s) === n); if (!s) return false; put(s, ''); const b = checkFeat(d, 20).bad.flatMap(feasible).includes(n); put(s, n); return b; };
    for (const n of out.added) {
      const s = open().find(s => nameIn(s) === n && !own(s)), users = out.dropped.filter(d => needs(d, n));
      if (!s || !plannedFeats(s.lvl).some(m => !hasFeat(m)) || !users.length || !users.every(d => toCome.has(d))) continue;
      const before = wrong(); put(s, ''); if (wrong() > before) put(s, n); else out.dropped.push(n);
    }
    C.bonusFeats = C.bonusFeats.filter(b => b.n || b.why !== FROM_PLAN); settleNarrowSlots(true); takeEarlier(); // with all levels in sight, so the result is the same at each of them
    return out;
  });
}
/** A repeatable or weapon feat needs its choice named; returns the name to write in the slot. */
const quickFeatName = f => { const w = WEAPON_CHOICE.test(f.n) && !eitrOn() && [mainWeapon(), 'longbow', 'light crossbow', 'dagger'].find(w => w && !hasFeat(`${f.n} (${lc(w)})`)); return w ? `${f.n} (${lc(w)})` : f.n; };
/** A slot that takes only certain feats, left empty while such a feat sits in a free slot of its level or a later one: the feat
    moves there. To a later slot only while all 20 levels are in sight (planRepair), else the character of 5th level would have
    a feat that the same one of 20th hasn't, and only when nothing else on its list is left to take. */
function settleNarrowSlots(allLevels = false) {
  const nameIn = s => (s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]) || '', put = (s, n) => { if (s.bonus != null) C.bonusFeats[s.bonus].n = n; else if (n) C.feats[s.key] = n; else delete C.feats[s.key]; };
  const wrong = () => featSlots().filter(s => !s.fixed && nameIn(s) && checkFeat(nameIn(s), s.lvl, s).bad.length).length;
  for (const s of openFeatSlots().filter(x => x.allow && !plannedFeats(x.lvl).length)) { // a slot the plan's entry has a feat for stays open for it
    const later = !allLevels || D.feats.some(f => s.allow.ok(f, f.n) && !hasFeat(f.n) && techFits(f) && (c => !c.bad.length && !c.check.length)(checkFeat(f.n, s.lvl, s)));
    const before = wrong(), free = featSlots().filter(x => !x.fixed && !x.allow && (!later || x.lvl >= s.lvl) && nameIn(x) && (x.bonus == null || C.bonusFeats[x.bonus].why === FROM_PLAN) && s.allow.ok(findFeat(nameIn(x)) || { n: '' }, nameIn(x))).sort((a, b) => b.lvl - a.lvl);
    for (const x of free) { const n = nameIn(x); put(x, ''); put(s, n); if (wrong() <= before) break; put(s, ''); put(x, n); } // feats that build on it stay legal
  }
  C.bonusFeats = C.bonusFeats.filter(b => b.n || b.why !== FROM_PLAN);
}
// Feats for shooting or for close combat only: an open slot isn't filled with the other kind. Metamagic: from the level its higher slots exist.
const SHOOTING = /^(Point-Blank|Precise Shot|Improved Precise|Rapid Shot|Manyshot|Many-Shot|Far Shot|Deadly Aim|Clustered Shots|Shot on the Run|Rapid Reload|Snap Shot|Improved Snap)/, CLOSE = /^(Power Attack|Furious Focus|Cleave|Great Cleave|Two-Weapon|Double Slice|Combat Reflexes|Spring Attack|Lunge|Step Up)/;
const META_FROM = { 'Extend Spell': 3, 'Silent Spell': 3, 'Still Spell': 3, 'Reach Spell': 3, 'Empower Spell': 5, 'Maximize Spell': 7, 'Quicken Spell': 9 };
/** Would this feat be of any use here? shoots: the plan's weapon is ranged (true), for close combat (false) or unknown (null). */
const usefulFeat = (f, lvl, shoots) => !(shoots === false && SHOOTING.test(f.n)) && !(shoots === true && CLOSE.test(f.n)) && !(META_FROM[f.n] > lvl);
/** Feats that do nothing beside another one or for some characters. Only for slots the plan leaves open. */
const fightsWithTwo = () => C.attacks.some(a => a.hand === 'off');
const FEAT_USE = { 'Slashing Grace': () => !hasFeat('Fencing Grace') && R.mod.Dex > R.mod.Str, 'Fencing Grace': () => !hasFeat('Slashing Grace') && R.mod.Dex > R.mod.Str,
  'Two-Weapon Fighting': fightsWithTwo, 'Improved Two-Weapon Fighting': fightsWithTwo, 'Greater Two-Weapon Fighting': fightsWithTwo, 'Elemental Spell': () => false,
  'Shield Focus': () => C.gear.some(g => !g.forComp && ((g.made || {}).mode === 'shield' || /\b(?:shield|buckler)\b/i.test(g.item))) };
/** Does the plan's own weapon shoot? null without one, and for full casters, who aim rays with Precise Shot; a gestalt caster's named weapon is what it fights with. */
function planShoots() {
  const fp = focusPath(), w = fp ? weaponOf(planWeapons(fp.bp)[0] || '').w : null; if (!w || !gestaltOn() && (R.casterCalc || []).some(K => K.maxSpell > C.level * 0.4 + 0.5 && K.maxSpell > 1)) return null; return isRangedWeapon(w);
}
/** A feat that PLAN_PICKS names for an open slot of an earlier level than the plan's own list: it is taken there, and its later slot opens. */
function takeEarlier() {
  const rows = () => [...featSlots().filter(x => !x.fixed).map(x => ({ lvl: x.lvl, holds: x.bonus != null ? C.bonusFeats[x.bonus].n : C.feats[x.key], put: n => { if (x.bonus != null) C.bonusFeats[x.bonus].n = n; else if (n) C.feats[x.key] = n; else delete C.feats[x.key]; } })),
    ...Object.keys(C.feats).filter(k => /^c\d+$/.test(k) && +k.slice(1) > C.level).map(k => ({ lvl: +k.slice(1), holds: C.feats[k], put: n => { if (n) C.feats[k] = n; else delete C.feats[k]; } }))]; // the levels to come too
  for (const s of openFeatSlots()) for (const n of plannedFeats(s.lvl)) {
    const later = rows().find(x => x.lvl > s.lvl && lc(x.holds || '') === lc(n)); if (!later || !/\(/.test(n) && featRepeats((findFeat(n) || {}).n || n)) continue;
    later.put(''); if (checkFeat(n, s.lvl, s).bad.length) later.put(n); else { C.feats[s.key] = n; break; }
  }
  C.bonusFeats = C.bonusFeats.filter(b => b.n || b.why !== FROM_PLAN);
}
function quickFeats() {
  takeEarlier();
  const shoots = planShoots(), planned = new Set([...Object.values(C.feats), ...plannedFeats()].map(lc)); // a feat the plan takes at a later level isn't taken now: the character stays the same at every level
  const out = []; settleNarrowSlots(); takeEarlier(); // once more: a slot may just have opened
  for (const f of bareWeaponFeats()) { const w = (/^(claw|bite|gore|talon)/i.exec(C.focusWeapon || '') || [])[0] || mainWeapon() || (proficientUnarmed() ? 'unarmed strike' : ''); if (!w) continue; // the weapon the character carries
    const path = f.slot && f.slot.bonus != null ? `bonusFeats.${f.slot.bonus}.n` : f.slot && `feats.${f.slot.key}`; if (path) { setFeatWeapon(path, eitrOn() && groupsOf(w)[0] || w); out.push({ label: 'Weapon of ' + f.n, n: w }); } }
  for (let guard = 0; guard < 30; guard++) {
    const s = openFeatSlots().sort((a, b) => a.lvl - b.lvl).find(x => !out.some(o => o.key === x.key)); if (!s) break;
    const armed = f => { const w = WEAPON_CHOICE.test(f.n) && mainWeapon(), n = w && `${f.n} (${lc(w)})`; return n && !hasFeat(n) ? n : quickFeatName(f); }; // Weapon Specialization needs the focus with this very weapon
    const legal = f => { const c = checkFeat(armed(f), s.lvl, s); return !c.bad.length && !c.check.length; };
    const fits = f => { if (WEAPON_CHOICE.test(quickFeatName(f)) && !mainWeapon() && !C.focusWeapon) return false; // no weapon to name yet
      if (!usefulFeat(f, s.lvl, shoots) || FEAT_USE[f.n] && !FEAT_USE[f.n]() || planned.has(lc(quickFeatName(f))) && !featRepeats(f.n)) return false; return legal(f); };
    const told = plannedFor(s); if (told) { C.feats[s.key] = told; out.push({ label: 'Feat', n: told, key: s.key }); continue; } // 54-plan-picks.js
    const best = featSuggestions(s, 8).map(x => findFeat(x.n)).find(f => f && fits(f)) || QUICK_FEATS.map(n => findFeat(n)).filter(f => f && !hasFeat(f.n) && techFits(f)).find(fits)
      || (s.allow && ['Weapon Focus', 'Improved Critical', 'Greater Weapon Focus'].map(n => findFeat(n)).find(f => f && s.allow.ok(f) && fits(f))) // a slot for that feat alone: with a second weapon
      || (s.allow && D.feats.find(f => s.allow.ok(f, f.n) && !hasFeat(f.n) && techFits(f) && legal(f))); // a style's short list with nothing useful left: any feat on it rather than none
    const listed = best && s.allow && ((s.allow.names || []).find(n => lc(n) === lc(armed(best))) || (s.allow.names || []).find(n => n.startsWith(best.n + ' ('))); // a list can name the weapon carried or the skill: Skill Focus (Intimidate)
    if (best) C.feats[s.key] = listed || armed(best);
    out.push({ label: best ? 'Feat' : '', n: best ? C.feats[s.key] : '', key: s.key });
  }
  nameWeapons(); laterPlanFeats(); return out.filter(o => o.n);
}
/** The feat the plan's picks (54-plan-picks.js) name for an open slot, if it may stand there. */
const plannedFor = s => plannedFeats(s.lvl).find(n => (!hasFeat(n) || !/\(/.test(n) && featRepeats((findFeat(n) || {}).n || n)) && findFeat(n) && !checkFeat(n, s.lvl, s).bad.length);
/** The plan's own feats for slots of levels to come that planRepair() left open, so that a character made at 5th level grows
    into the one made at 20th. Slots the plan has nothing for stay open: the player is asked for them at that level. */
const laterPlanFeats = () => atFullLevel(() => { for (const s of openFeatSlots().sort((a, b) => a.lvl - b.lvl)) { const n = s.lvl > PLAN_FROM && !C.feats[s.key] && plannedFor(s); if (n) C.feats[s.key] = n; } });
/** The usual pick of a feat whose choice is free text and that a plan leaves open; the first one that isn't taken and does something here. */
const QUICK_OPTIONS = {
  'Advanced Weapon Training': () => [braveryBonus() && 'Armed Bravery', 'Focused Weapon', 'Trained Grace'], 'Advanced Armor Training': () => ['Armored Juggernaut', 'Adaptable Training'], 'Elemental Spell': () => ['Cold', 'Electricity', 'Acid', 'Fire'],
};
/** The trained skill a plan lives on: named first in its pitch, else in the usual order. */
const quickSkillFocus = opts => { const bp = followedPath() || {}, text = lc(`${bp.pitch || ''} ${bp.round || ''}`), most = Math.max(...opts.map(o => +C.skills[o] || 0)), at = o => { const i = text.indexOf(lc(o)); return i < 0 ? 1e6 + (QB_SKILL_ORDER.indexOf(o) + 1 || 99) : i; };
  return most > 0 ? opts.filter(o => (+C.skills[o] || 0) === most).sort((a, b) => at(a) - at(b))[0] : ''; };
/** The choice inside a feat: the weapon carried (Slashing Grace), the school of the most spells that allow a save (Spell Focus,
    and Greater Spell Focus after it). After quickSpells(). */
function quickFeatPicks() {
  const count = {}; for (const l of [C.spells, C.prepared]) for (const n of Object.values(l || {}).flat()) { const x = spellNamed(n); if (x && x.sch) { const k = SCHOOLS.find(q => lc(x.sch).startsWith(lc(q))); if (k) count[k] = (count[k] || 0) + (/none|harmless/i.test(x.saves || 'none') ? 0.1 : 1); } }
  const bpPlan = followedPath() || {}, bpText = lc([...(bpPlan.levels || []), ...(bpPlan.build || [])].map(x => x.text).concat(plannedFeats()).join('; ')); // "Spell Focus (enchantment)" in the feats entry, "Spell Focus" at its level
  const bySpells = l => l.slice().sort((a, b) => (count[b] || 0) - (count[a] || 0));
  for (const s of featSlots()) { if (s.fixed) continue; const path = s.bonus != null ? `bonusFeats.${s.bonus}.n` : `feats.${s.key}`, n = s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]; const sp = FEAT_PICKS[featBase(n)], usual = QUICK_OPTIONS[n];
    if (usual) { const o = usual().find(x => x && !hasFeat(`${n} (${x})`)); if (o) { if (s.bonus != null) C.bonusFeats[s.bonus].n = `${n} (${o})`; else C.feats[s.key] = `${n} (${o})`; } continue; }
    if (!sp || sp.n !== 1 || featPicked(n).length) continue;
    const opts = sp.of(), taken = new Set(chosenFeats().filter(f => FEAT_PICKS[featBase(f.n)] === sp).flatMap(f => featPicked(f.n)).map(lc)); const w = mainWeapon(), mine = w && opts.find(o => lc(o) === lc(w)); if (mine && !taken.has(lc(mine))) { setFeatPick(path, 0, mine); continue; } // Slashing Grace
    if (opts.length && SCHOOLS.includes(opts[0])) { const said = opts.filter(x => bpText.includes(`${lc(n)} (${lc(x)}`)), o = [...said, ...bySpells(opts)].find(x => !taken.has(lc(x))); if (o) setFeatPick(path, 0, o); }
    if (/^Skill Focus/.test(n)) { const o = quickSkillFocus(opts.filter(x => !taken.has(lc(x)))); if (o) setFeatPick(path, 0, o); } }
  nameWeapons();
}
/** Weapon Focus and its kin without a weapon: the one carried (before it is bought: the one another feat or the plan names), unless the
    same feat has it already. For the feats of levels to come too: Greater Weapon Focus asks for the same weapon. */
const nameWeapons = () => atFullLevel(() => {
  const focus = chosenFeats().map(f => (/^weapon focus \((.+)\)$/i.exec(f.n) || [])[1]).find(Boolean), bp = followedPath(), w = lc(mainWeapon() || focus || (bp && planWeapons(bp)[0]) || ''); if (!w) return;
  const names = [eitrOn() && lc(groupsOf(w)[0] || '') || w, 'dagger', 'light crossbow'];
  for (const s of featSlots()) { const own = s.bonus != null ? C.bonusFeats[s.bonus] : null, n = own ? own.n : C.feats[s.key]; if (!n || !WEAPON_CHOICE.test(n)) continue; const free = names.find(x => !hasFeat(`${n} (${x})`)); if (!free) continue; if (own) own.n = `${n} (${free})`; else C.feats[s.key] = `${n} (${free})`; }
});
const proficientUnarmed = () => hasFeat('Improved Unarmed Strike') || heldClasses().some(([c]) => /^(Monk|Brawler)/.test(c));

/* ----- traits ----- */
/** Whether the character has a metamagic feat or the plan takes one at some level. */
const plansMetamagic = () => { const text = planParts().levels, meta = f => !!f && (f.ft || []).includes('Metamagic'); return chosenFeats().some(f => meta(findFeat(f.n))) || D.feats.some(f => meta(f) && text.includes(f.n)); };
/** Traits that do nothing for some characters: Intelligence in place of Charisma has to be the better of the two, concentration needs spells (extracts ask for none), better bombs need bombs, a cheaper metamagic spell a metamagic feat (one the plan takes later will do), a synthesist has no life link. */
const TRAIT_USE = { 'Greater Link': () => !hasArch('Synthesist'), 'Magical Lineage': plansMetamagic, 'Wayang Spellhunter': plansMetamagic, 'Focused Burn': () => !levelsIn('Alchemist') || !replacedBy('bomb', 'Alchemist'), 'Clever Wordplay': () => R.mod.Int > R.mod.Cha, 'Pragmatic Activator': () => R.mod.Int > R.mod.Cha, 'Focused Mind': () => (R.casterCalc || []).some(k => !/^(Alchemist|Investigator)$/.test(k.ci.cls)) };
const QUICK_TRAITS = ['Reactionary', 'Resilient', 'Indomitable Faith', 'Deft Dodger', 'Fate\'s Favored', 'Magical Knack', 'Focused Mind', 'Armor Expert', 'Dangerously Curious', 'Seeker'];
function quickTraits() {
  const out = [], of = traitAllowance().n, count = () => C.traits.filter(t => !isDrawback(traitRec(t))).length;
  const free = n => { const tr = TRAIT.get(lc(n)); return tr && techFits(tr) && !isDrawback(tr) && !/^(Race|Region|Religion|Campaign|Faction|Family)$/.test(tr.cat) && !tr.req && !(C.hide35 && (tr.tags || []).includes('3.5e')) && !(/Magical Knack|Focused Mind/.test(tr.n) && !(R.casterCalc || []).length) && (TRAIT_USE[tr.n] || (() => true))(); };
  const list = [...topRated(['trait'], { n: 40 }).map(x => x.n), ...QUICK_TRAITS].filter(free);
  // two of the plan's traits in one category: the second goes, the rules allow one
  for (let i = C.traits.length - 1; i >= 0; i--) if (C.template && traitIssues(i).some(x => x.lvl === 'bad')) C.traits.splice(i, 1);
  for (const n of list) {
    if (count() >= of) break; const had = C.traits.length; takeTrait(n); if (C.traits.length === had) continue;
    if (traitIssues(had).some(x => x.lvl === 'bad')) { C.traits.pop(); continue; }
    quickTraitSkill(C.traits[had]); out.push({ label: 'Trait', n: C.traits[had].n });
  }
  for (const t of C.traits) quickTraitSkill(t);
  return out;
}
/** A trait that asks for a skill gets the one its owner would roll most. */
function quickTraitSkill(t) {
  const tr = traitRec(t); if (!tr || !tr.pick) return; const done = tr.n === 'Clever Wordplay' && C.traits.some(x => x.n === 'Pragmatic Activator') ? 'Use Magic Device' : ''; // that trait has it already
  const names = [...allSkillNames(), ...skillPickOptions(tr.pick)].filter(n => n !== done && (!tr.pick.length || tr.pick.some(p => skillMatches(p, n)))), cs = classSkillList();
  for (const f of PICK_FIELDS.slice(0, tr.pickN || 1)) if (!t[f]) t[f] = [...QB_SKILL_ORDER.filter(n => !tr.pickCs || !inClassSkills(cs, n)), ...names].find(n => names.includes(n) && !traitPicked(t, tr).includes(n)) || (traitPicked(t, tr).length ? '' : tr.pick[0]) || '';
}

/* ----- spells ----- */
const castScore = K => ((R.abil || {})[K.ca] || { total: 10 }).total;
/** Can this caster cast spells of level s? The rules ask for a casting ability score of 10 + the spell's level. */
const scoreAllows = (K, s) => castScore(K) >= 10 + +s;
/** Stars from any class guide for the same spell list, where the character's own guide rates too few of a level. */
const LIST_STARS = new Map();
function listStars(list) {
  if (!LIST_STARS.has(list)) { const m = new Map(); for (const [cls, gs] of Object.entries(D.guides)) if ((D.classes[cls] || {}).list === list || lc((D.classes[cls] || {}).list) === lc(list)) for (const g0 of gs) for (const [k, v] of Object.entries(fullGuide(g0).ratings || {})) if (/^spell:/.test(k)) { const n = lc(normSpellName((v && v.db) || k.slice(6))); m.set(n, Math.max(m.get(n) || 0, rnum(v))); } LIST_STARS.set(list, m); }
  return LIST_STARS.get(list);
}
/** The spells of one level for the caster being shown (withCaster), best first. */
function spellOrder(s, K) {
  const barredSchools = heldClasses().some(([c]) => c === 'Wizard') && K.ci.cls === 'Wizard' ? oppSchools().map(o => lc(String(o).replace(/ School$/, ''))) : [];
  const given = new Set([(K.bonusKnown || {})[s], ...[].concat((K.archKnown || {})[s] || [])].flat().filter(Boolean).map(n => lc(normSpellName(n))));
  const pool = listSpells(s).filter(x => !spellBarred(x, K.ci.cls) && !barredSchools.includes(lc(x.sch)) && !given.has(lc(x.n)));
  const other = listStars(SB.list), sc = new Map(pool.map(x => { const i = rankInfo('spell', x.n), v = i.r ? rnum(i.r) : 0; return [x, v || i.named ? i.score : 20000 - (other.get(lc(x.n)) || 0) * 100]; }));
  return pool.sort((a, b) => sc.get(a) - sc.get(b) || a.n.localeCompare(b.n)).map(x => ({ n: x.n, rated: sc.get(x) < 19900 }));
}
function quickSpells() {
  const out = [];
  for (const K of R.casterCalc || []) withCaster(K, () => {
    const book = spellBook();
    for (const s of Object.keys(K.spd).map(Number).sort((a, b) => a - b)) {
      if (!scoreAllows(K, s)) continue;
      const of = SB.spont ? (K.known[s] ? K.known[s].base + K.known[s].extra : 0) : typeof K.spd[s].total === 'number' ? K.spd[s].total - (K.slotLabel === 'school' ? 0 : K.spd[s].dom || 0) : 0;
      const list = book[s] = book[s] || []; if (list.length >= of) continue; const may = schoolRoom(K, list);
      const order = spellOrder(s, K), told = plannedSpells(K.ci.cls, s), was = list.length;
      if (s && K.ci.cls === 'Wizard' && sinMagic() && of - list.length >= 2) { // the two slots of a Hidden Sin Empire specialist: one spell of the school, twice
        const own = x => lc(x.sch) === lc(sinMagic().school), x = order.find(o => told.some(n => lc(n) === lc(o.n)) && own(spellNamed(o.n))) || order.find(o => own(spellNamed(o.n)));
        if (x) { while (list.filter(m => lc(spellParts(m).base) === lc(x.n)).length < 2) list.push(x.n); } }
      for (const n of told) { const x = order.find(o => lc(o.n) === lc(n)), times = l => l.filter(m => lc(spellParts(m).base) === lc(n)).length; if (x && list.length < of && times(list) < (SB.spont ? 1 : times(told)) && may(x.n)) list.push(x.n); }
      const have = new Set(list.map(n => lc(spellParts(n).base))), fresh = order.filter(x => !have.has(lc(x.n))), good = fresh.filter(x => x.rated);
      const take = []; for (const x of good.length ? good : fresh) if (take.length < of - list.length && may(x.n)) take.push(x.n);
      if (take.length < of - list.length) { // too few rated: known spells take what is left on the list, prepared ones repeat the best
        const more = SB.spont || s === 0 ? fresh.map(x => x.n).filter(n => !take.includes(n) && may(n)) : take.length ? take.slice() : [];
        for (let i = 0; take.length < of - list.length && more.length && i < 99; i++) { if ((SB.spont || s === 0) && i >= more.length) break; take.push(more[i % more.length]); }
      }
      list.push(...take); if (list.length > was) out.push({ label: `${(R.casterCalc || []).length > 1 ? K.ci.cls + ' ' : ''}${s ? nth(s) + '-level spells' : 'Cantrips and orisons'}`, n: list.slice(was) });
    }
    for (const x of K.expanded || []) for (let s = x.top; s > 0 && x.left; s--) { // Expanded Arcana: one spell of the highest level the feat allows
      if (x.left < (s === x.top ? 2 : 1) || !scoreAllows(K, s) || !K.known[s]) continue;
      const list = book[s] = book[s] || [], have = new Set(list.map(n => lc(spellParts(n).base))), fresh = spellOrder(s, K).filter(o => !have.has(lc(o.n))), told = plannedSpells(K.ci.cls, s);
      const best = told.map(n => fresh.find(o => lc(o.n) === lc(n))).find(Boolean) || fresh.find(o => o.rated); if (!best) continue;
      list.push(best.n); useExpanded([x], s, 1); out.push({ label: 'Expanded Arcana', n: [best.n] }); s = x.left ? s + 1 : s;
    }
  });
  return out;
}

/* ----- gold ----- */
const UPGRADES = /^(Cloak of Resistance|Ring of Protection|Amulet of Natural Armor|Amulet of Mighty Fists|Bracers of Armor|Belt of (Giant Strength|Incredible Dexterity|Mighty Constitution)|Headband of (Vast Intelligence|Inspired Wisdom|Alluring Charisma))$/;
/** The main weapon of a plan that fights with it, still an ordinary one (a caster's kit leaves it plain). */
const plainWeapon = g => { const fp = focusPath(), a = C.attacks[0]; return !!(fp && fp.bp && planFights(fp.bp) && a && a.weapon === g.item && weaponOf(g.item).w); };
/** The next better version of a gear row: { row fields, cost } or null. */
function nextUpgrade(g) {
  if (gearQty(g) > 1 || g.how !== 'bought') return null;
  if (g.made && isArmsMode(g.made.mode)) { if ((+g.made.enh || 0) >= 5) return null;
    const made = Object.assign({}, g.made, { enh: (+g.made.enh || 0) + 1 }), Q = armsQuote(made); if (!Q.name || Q.problems.length || Q.bonus > 10) return null;
    return { ...ratedBow(Q.name, Q.total), effects: Q.effects || '', made: Object.assign(made, { full: Q.mundane }) }; }
  if (!g.made && plainWeapon(g)) { const made = { mode: 'weapon', base: weaponOf(g.item).w.n, enh: 1, mw: true, abil: [], mat: '' }, Q = armsQuote(made); return Q.name && !Q.problems.length ? { ...ratedBow(Q.name, Q.total), effects: Q.effects || '', made: Object.assign(made, { full: Q.mundane }) } : null; }
  const it = findItem(g.item); if (!it || !it.grade || !UPGRADES.test(it.grade)) return null;
  const l = gradesOf(it.grade).filter(x => /\+\d+$/.test(x.n)), up = l[l.findIndex(x => x.n === it.n) + 1]; return up && up.gp != null ? { item: up.n, market: priceOf(up), effects: gearEffectGuess(up.n, '') } : null;
}
/** The body slot a gear row takes ("neck"), or '', as one word however the files spell it (placesOf, 70-gear-slots.js). A character has one of each and two rings. A sigil of the Gambit has a place of its own on its slot, "sigil belt" (56-sigils.js). */
const wornSlot = g => { const on = sigilSlot(g); if (on) return 'sigil ' + on; const s = lc((findItem(g.item) || {}).slot || '').trim(); if (!s || /^(none|—|-|varies)/.test(s)) return ''; if (BELT_SLOT.test(s)) return s; const k = (placesOf(s)[0] || [s])[0]; return /^(armor|shield|weapon)/.test(k) ? '' : k; };
/** Gear rows by the slot they take. An eidolon or a phantom uses its master's slots, other companions have their own. */
function slotsWorn() {
  const shared = slotsShared(), out = new Map();
  for (const g of C.gear) { if (g.off || g.forComp && !shared) continue; const s = wornSlot(g); if (s) out.set(s, [...(out.get(s) || []), g]); }
  return out;
}
const slotRoom = s => s === 'ring' ? 2 : BELT_SLOT.test(s) ? beltNow().slots : 1;
/** Leaves out items whose slot is already full. */
const withFreeSlot = recs => { const worn = slotsWorn(); return recs.filter(x => { const s = wornSlot({ item: x.n }); return !s || (worn.get(s) || []).length < slotRoom(s); }); };

/** Items nearly everybody wears that the kit left out, at their lowest grade: a slot already in use is skipped. */
function missingBasics() {
  const has = re => C.gear.some(g => !g.forComp && re.test(g.item || '')), a = kitAbility(), cast = ((R.casterCalc || [])[0] || {}).ca, body = KIT_BELT[a] ? a : +C.pointBuy.Dex > +C.pointBuy.Str ? 'Dex' : 'Con', out = [];
  const free = (slot, re) => C.gambit ? !C.gear.some(g => !g.forComp && sigilSlot(g) === slot) : !has(re); // a sigil goes on top of what is worn
  if (free('shoulders', /^(cloak|cape|wings) |\bcloak\b/i)) out.push('Cloak of Resistance +1');
  if (!has(/^ring of protection/i)) out.push('Ring of Protection +1');
  if (!has(/amulet|necklace|periapt|medallion|scarab|brooch/i)) out.push('Amulet of Natural Armor +1');
  if (free('belt', /^belt|\bbelt\b|girdle/i)) out.push(`${KIT_BELT[body]} +2`);
  if (cast && KIT_HEAD[cast] && free('headband', /^headband|circlet|diadem|\bhat\b|helm|crown/i)) out.push(`${KIT_HEAD[cast]} +2`);
  return withFreeSlot(out.map(n => findItem(n)).filter(x => x && x.gp != null && techFits(x)));
}
/** A tome or manual one better than the one read so far, for the scores the character lives on. It works for good once
    read, so its bonus goes to the inherent column of the Abilities tab. */
function nextTomes() {
  const cast = ((R.casterCalc || [])[0] || {}).ca, main = kitAbility(), want = [...new Set([main, cast, 'Con', 'Dex'].filter(Boolean))];
  return want.map(a => { const now = inherentBonus(a), row = C.gear.find(g => (g.item || '').startsWith(TOMES[a])); if (now >= 5 || (now && !row)) return null;
    const up = findItem(`${TOMES[a]} +${now + 1}`); return up && up.gp != null ? { a, n: now + 1, row, item: up.n, market: priceOf(up) } : null; }).filter(Boolean);
}
/** What any character can use once the basics are at their best: { name, unless } = left out when something like it is worn. */
const QUICK_EXTRAS = [['Handy Haversack', /haversack|bag of holding/i], ['Boots of Speed', /\bboots?\b|slippers|sandals|horseshoe/i], ['Stone of Good Luck (Luckstone)', /luckstone/i], ['Ring of Freedom of Movement', /freedom of movement/i]];
function quickExtras() {
  const has = re => C.gear.some(g => !g.forComp && re.test(g.item || ''));
  return withFreeSlot(QUICK_EXTRAS.filter(([, re]) => !has(re)).map(([n]) => findItem(n)).filter(x => x && x.gp != null && techFits(x)));
}
/** A +6 belt or headband of one score becomes the one of all three: { g, u, cost }. */
function widerItems() {
  return C.gear.map(g => { const phys = /^Belt of (Giant Strength|Incredible Dexterity|Mighty Constitution) \+6$/.test(g.item || ''), mind = /^Headband of (Alluring Charisma|Inspired Wisdom|Vast Intelligence) \+6$/.test(g.item || ''); if (!phys && !mind || g.forComp) return null;
    const x = findItem(phys ? 'Belt of Physical Perfection +6' : 'Headband of Mental Superiority +6'); if (!x) return null; return { g, u: { item: x.n, market: priceOf(x), effects: gearEffectGuess(x.n, '') }, cost: priceOf(x) - g.market }; }).filter(Boolean);
}
/** Spends what the gear kit left: raises its items a step at a time and adds the basics it lacks, the cheapest step first;
    then the extras, then tomes, then a belt or headband of all three scores. Keeps a twentieth of the budget (at most 1,000 gp) for the player. No item
    goes over half the budget. */
function quickUpgrades() {
  const from = new Map(), added = [], keep = Math.min(1000, (+C.wealth || 0) * 0.05), half = (+C.wealth || 0) / 2, kit = (C.gear.find(g => g.kit) || {}).kit; R = calc(); let left = R.wealth.left - keep;
  for (let guard = 0; guard < 120; guard++) {
    const steps = C.gear.filter(g => !spareWeapon(g)).map(g => [g, nextUpgrade(g)]).filter(([, u]) => u).map(([g, u]) => ({ g, u, cost: u.market - g.market }));
    for (const it of missingBasics()) steps.push({ it, cost: priceOf(it), u: { market: priceOf(it) } });
    let can = steps.filter(x => x.cost > 0 && x.u.market <= half && x.cost <= left).sort((a, b) => a.cost - b.cost)[0];
    if (!can) { const it = quickExtras().map(it => ({ it, cost: priceOf(it) })).filter(x => x.cost <= left && x.cost <= half / 3).sort((a, b) => a.cost - b.cost)[0]; if (it) can = it; }
    if (!can) { const t = nextTomes().map(t => ({ t, cost: t.market - (t.row ? t.row.market : 0) })).find(x => x.cost <= left && x.t.market <= half); can = t || widerItems().find(x => x.cost <= left); if (!can) break; }
    left -= can.cost;
    if (can.t) { const { t } = can; C.inherent = Object.assign({}, C.inherent, { [t.a]: t.n }); if (t.row) Object.assign(t.row, { item: t.item, market: t.market }); else C.gear.push({ item: t.item, market: t.market, how: 'bought', effects: '', note: `Read: +${t.n} ${t.a} counts as an inherent bonus on the Abilities tab`, kit }); added.push(t.item); continue; }
    if (can.it) { C.gear.push({ item: can.it.n, market: can.cost, how: 'bought', effects: gearEffectGuess(can.it.n, ''), note: '', kit }); added.push(can.it.n); from.set(C.gear[C.gear.length - 1], ''); continue; }
    const { g, u } = can; if (!from.has(g)) from.set(g, g.item);
    for (const a of C.attacks) if (a.weapon === g.item && (a.hand === 'off') === (g.hand === 'off')) a.weapon = u.item;
    Object.assign(g, u);
  }
  return [...[...from].map(([g, was]) => was ? { label: 'Upgraded', n: `${was} to ${g.item}` } : { label: 'Added', n: g.item }), ...C.gear.filter(g => added.includes(g.item) && !from.has(g)).map(g => ({ label: 'Added', n: g.item }))];
}

/** A haramaki weighs a pound and has no limit on Dexterity: for someone too nimble or too weak for the suit bought it is the better
    armor. It takes the suit's place, with the same enhancement, where that raises the AC by two or more. */
function lighterSuit() {
  const g = C.gear.find(x => x.made && x.made.mode === 'armor' && !x.forComp); if (!g || Object.keys(NO_METAL).some(c => levelsIn(c, C.level)) || proficientWith('light armor', hasFeat) === false) return;
  const made = Object.assign({}, g.made, { base: 'Haramaki', mat: '' }), Q = armsQuote(made); if (!Q.name || Q.problems.length || (Q.base && !techFits(Q.base))) return;
  R = calc(); // with the upgrades just bought
  const was = Object.assign({}, g), ac = R.ac.total; Object.assign(g, { item: Q.name, market: Q.total, effects: Q.effects || '', made: Object.assign(made, { full: Q.mundane }) }); R = calc();
  if (R.ac.total < ac + 2) { Object.assign(g, was); R = calc(); }
}

/* ----- the button on the step card ----- */
const TAB_FILL = {
  class: { can: () => !plainMode(), run: () => quickPicks() }, skills: { can: () => true, run: () => { const n = qbSpendSkills(planParts()('.') + ' ' + planParts().levels); return n ? [{ label: 'Skill ranks spent', n: String(n) }] : []; } },
  feats: { can: () => !plainMode(), run: () => { const l = quickFeats(); quickFeatPicks(); return l; } }, traits: { can: () => !plainMode(), run: quickTraits }, spells: { can: () => !plainMode(), run: quickSpells },
  gear: { can: () => !plainMode() && C.gear.some(g => g.kit), run: quickUpgrades },
};
/** Shown while the tab has something open that can be filled in. */
const fillButton = (k, left) => left && TAB_FILL[k] && TAB_FILL[k].can() ? `<button class="btn" data-act="fillTab" data-t="${k}" title="Fills only what is still open, with the guide's best rated options">Fill the rest for me</button>` : '';
document.addEventListener('click', e => {
  const b = e.target.closest('[data-act="fillTab"]'); if (!b) return; e.preventDefault();
  confirmReplace(); const picks = TAB_FILL[b.dataset.t].run(); render();
  showRule(picks.length ? `<h3>Filled in</h3><ul class="small">${picksList(picks)}</ul><p class="small">Change any of them on this tab. Undo replace (top bar) takes them all back.</p>` : '<h3>Nothing to fill in</h3><p>What is open here needs something decided first, or no option fits.</p>');
});
