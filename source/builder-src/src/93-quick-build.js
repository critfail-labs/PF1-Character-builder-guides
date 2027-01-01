/* ---------- Quick build ----------
   A sensible starting character in one click: pick a class, a race, a level and a plan (the class guide's build paths,
   best rated first; "Best rated" by default), then Build. It loads the plan like Quick start (fromBuildPath), puts in
   the race picked, and spends the skill ranks (92-quick-skills.js), sets an alignment the class allows, fills the class choices
   (92-quick-picks.js) and buys the gear kit that fits the plan (67-kits.js), so the character is playable at once. What
   is still open shows in the step list as usual.
   Header button "Quick build", or Q. */
const QB = { name: '', cls: '', race: '', level: 0, path: '', align: '', skills: true, picks: true, kit: true, eitr: null }; // eitr null: as the character on screen
const QB_TICKS = ['skills', 'picks', 'kit', 'eitr'];

/** The class a plan starts in: a Barbarian guide's plans are mostly for the unchained barbarian. */
const pathClass = (bp, cls) => ((bp.classes || [])[0] || [])[0] || cls;
const qbPaths = cls => { const out = []; if (plainMode()) return out; (D.guides[cls] || []).forEach((g0, gi) => { if (g0.kind === 'prestige') return; const g = fullGuide(g0); (g.build_paths || []).forEach((bp, i) => out.push({ g, gi, bp, i, key: g.guide + '|' + i, r: +bp.rating || 0 })); }); const own = p => pathClass(p.bp, cls) === cls; return out.sort((a, b) => own(b) - own(a) || b.r - a.r); };
/** The panel's plans: the guide's, then the ready-made builds of the class (51-ready-builds.js). */
const qbPlans = cls => plainMode() ? [] : [...(classList(cls).length ? classPlans(cls) : qbPaths(cls)), ...readyFor(cls).filter(r => !classList(cls).some(b => b.n === r.n)).map(ready => ({ ready, bp: { name: ready.n, pitch: ready.pitch + ' Turns on the Gambit house rules and The Elephant in the Room.' }, key: 'ready|' + ready.n, r: 0 }))];
/** The plans as options: a class with class builds has them in two groups, strong and fun. */
function qbPlanOptions(paths, cls) {
  const row = p => `<option value="${esc(p.key)}" ${p.key === QB.path ? 'selected' : ''}>${'★'.repeat(p.r)} ${esc(p.n || p.bp.name)}${pathClass(p.bp, cls) !== cls ? ` (${esc(pathClass(p.bp, cls))})` : ''}${p.score == null ? '' : ` · ${p.score}`}</option>`;
  const group = (label, l) => l.length ? `<optgroup label="${label}">${l.map(row).join('')}</optgroup>` : '', rest = paths.filter(p => !p.mix);
  return paths.some(p => p.mix) ? group('Strongest', paths.filter(p => p.mix === 'strong')) + group('Fun and unusual', paths.filter(p => p.mix === 'fun')) + group('Ready-made', rest) : rest.map(row).join('');
}
function qbHtml() {
  const cls = QB.cls || C.cls, paths = qbPlans(cls);
  const races = D.races.filter(r => !r.hidden && techFits(r)).map(r => r.n).sort();
  let h = `<div id="qbPanel"><h3>Quick build</h3><p class="small mut">A ready-to-play starting point from your class guide. Change anything afterwards.</p>
   <table class="qb"><tr><td>Name</td><td><input data-qb="name" value="${esc(QB.name)}" placeholder="Your character's name" autocomplete="off"></td></tr><tr><td>Class</td><td><select data-qb="cls">${CLASSES.filter(c => CLS(c).kind !== 'prestige' && classOffered(c)).map(c => `<option ${c === cls ? 'selected' : ''} value="${esc(c)}">${esc(c)}${techClassName(c)}</option>`).join('')}</select></td></tr>
   <tr><td>Race</td><td><select data-qb="race"><option value="">The plan's race</option><option value="${PLAN_RACE}" ${QB.race === PLAN_RACE ? 'selected' : ''}>A 25-point race made for the plan</option>${races.map(r => `<option ${r === QB.race ? 'selected' : ''}>${esc(r)}</option>`).join('')}</select></td></tr>
   <tr><td>Level</td><td><select data-qb="level">${Array.from({ length: 20 }, (_, i) => i + 1).map(l => `<option ${l === (QB.level || C.level) ? 'selected' : ''}>${l}</option>`).join('')}</select></td></tr>
   <tr><td>Plan</td><td><select data-qb="path"><option value="">Best rated</option>${qbPlanOptions(paths, cls)}</select></td></tr>
   <tr><td>Alignment</td><td><select data-qb="align"><option value="">Pick one that fits</option>${allowedAlignments([cls]).map(a => `<option ${a === QB.align ? 'selected' : ''}>${a}</option>`).join('')}</select></td></tr></table>
   ${paths.length ? '' : '<p class="small">This class\'s guide has no build plans, so you get a blank character with your race and level.</p>'}
   <label class="small"><input type="checkbox" data-qb="skills" ${QB.skills ? 'checked' : ''}> Spend the leftover skill ranks for me</label>${plainMode() ? '' : `<br>
   <label class="small"><input type="checkbox" data-qb="picks" ${QB.picks ? 'checked' : ''}> Fill in the rest for me (class choices, traits, open feats, spells)</label><br>
   <label class="small"><input type="checkbox" data-qb="kit" ${QB.kit ? 'checked' : ''}> Buy gear that fits the plan, up to my level's wealth</label>`}<br>
   <label class="small"><input type="checkbox" data-qb="eitr" ${QB.eitr ?? C.eitr ? 'checked' : ''}> Use The Elephant in the Room feat rules (third-party)</label>
   <div class="row" style="margin-top:8px"><button class="btn pri" data-qb="go">Build it</button><button class="btn" data-close-rule>Cancel</button></div>`;
  const pick = paths.find(p => p.key === QB.path) || paths[0]; if (pick && pick.bp.pitch) h += `<p class="small"><b>${esc(pick.n || pick.bp.name)}:</b> ${esc(pick.bp.pitch)}${pick.why ? ` <i>${esc(pick.why)}</i>` : ''}</p>${pathClass(pick.bp, cls) !== cls ? `<p class="small">This plan starts as <b>${esc(pathClass(pick.bp, cls))}</b>, the version the guide recommends.</p>` : ''}`;
  return h + '</div>';
}
function qbShow() { if (!QB.cls) QB.cls = C.cls; showRule(qbHtml()); }
/** The gear kit Quick build buys: the best one for the plan followed at the highest kit level reached, with a weapon the character can use. */
function qbKitChoice(bp) {
  const cls = qbKitClass(), l = CLASS_KITS[cls] ? classKits(cls, KIT_TIERS.filter(l => l <= C.level).pop()) : [], own = bp && planWeapons(bp, true).some(n => { const w = weaponOf(n).w; return !!w && weaponProf(w, planHand(bp)) !== false; }), can = own ? l : l.filter(k => { const w = k.w && weaponOf(k.w).w; return !w || weaponProf(w) !== false; }); // the plan's weapon takes the place of the kit's
  if (!bp || !can.length || can[0].fits) return can[0] || l[0];
  const mine = weaponOf(planWeapons(bp, true)[0] || '').w, near = k => { const T = CLASS_KITS[cls].find(x => x.n === k.n) || {}, w = weaponOf([].concat(T.w || [])[0] || '').w; return T.st === 'fist' ? (naturalPlan(bp) ? 3 : bareHanded(bp) ? 0 : -1) : mine && w && isRangedWeapon(mine) === isRangedWeapon(w) ? 0.5 : 0; }; // a fist fighter wears no armor
  const want = planWeapons(bp, true).map(lc), shield = planShield(bp), fit = k => (want.includes(lc(k.w)) ? 2 : 0) + (shield && k.lines.some(x => x.arms === 'shield') ? 1 : 0) + near(k);
  return can.map(k => [fit(k), k]).sort((a, b) => b[0] - a[0])[0][1]; // the kit nearest to the plan; the best rated one when none is
}
/** The class most of the levels are in, the first one of equals: one level of oracle doesn't make a paladin's kit an oracle's. */
const qbKitClass = () => gestaltKitClass() || (heldClasses().filter(([c]) => CLASS_KITS[c]).sort((a, b) => b[1] - a[1])[0] || [C.cls])[0];
/** Buys that kit, with the plan's own weapon, and returns it. */
function qbKit(bp) {
  const kit = planKit(qbKitChoice(bp), bp, qbKitClass()); // 92-plan-weapon.js
  if (kit) kitBuy(kit); buyPlanned(); R = calc(); bareHandRows(bp); qbOneSlot(); R = calc(); qbSellBack(); return kit || null;
}
/** Two bought things can't share a body slot (a cloak and muleback cords): the dearer one stays. */
function qbOneSlot() {
  for (const [s, l] of slotsWorn()) for (const g of l.sort((a, b) => b.market - a.market).slice(slotRoom(s))) if (g.kit) C.gear.splice(C.gear.indexOf(g), 1);
}
/** A kit with a second weapon can cost more than the level's wealth: the last things bought go back, weapons and armor stay. */
function qbSellBack() {
  for (let i = C.gear.length - 1; i >= 0 && R.wealth.left < 0; i--) { const g = C.gear[i], e = g.made || weaponOf(g.item).w; if (e || !(+g.market > 0)) continue; C.gear.splice(i, 1); R = calc(); }
}
function qbBuild() {
  const cls = QB.cls || C.cls, paths = qbPlans(cls), pick = paths.find(p => p.key === QB.path) || qbPaths(cls).find(p => p.key === QB.path) || paths.find(p => !p.ready); // a guide's plan that isn't suggested still builds
  if (pick && pick.ready) { loadReady(pick.ready, +(QB.level || C.level), { name: QB.name.trim(), race: QB.race.startsWith(PLAN_RACE) ? '' : QB.race, align: QB.align }); QB.name = ''; return; }
  if (pick && pick.mix && !QB.race) QB.race = PLAN_RACE + pick.race; // a class build comes with its race, as it was tested
  qbBuildFrom(pick, cls);
}
/** One plan of any guide, a prestige guide's too, at the level on screen: the "Build it" buttons under Play style. */
function qbBuildPlan(g, bp, race = '') { Object.assign(QB, { race, level: 0, align: '', eitr: null }); const full = fullGuide(g); qbBuildFrom({ g: full, bp: full.build_paths.find(p => p.n === bp.n && p.name === bp.name) || bp }, C.cls); QB.race = ''; } // the full path, not its index entry
/** Builds a character from a plan ({ g, bp }), or a blank one of the class without a plan, with the panel's ticks. */
function qbBuildFrom(pick, cls) {
  const level = +(QB.level || C.level);
  confirmReplace(); const twoClasses = !!C.gestalt, eitr = QB.eitr, rules = () => { if (eitr != null) C.eitr = eitr; }; QB.eitr = null; rules();
  if (pick) { C.level = level; C = keepStory(fromBuildPath(pick.g, pick.bp), C); C.level = level; } // fromBuildPath takes the level from C
  else { C = keepStory(keepHouseRules(blankFor(cls), C), C); C.level = level; }
  rules(); if (!QB.race && !pick) QB.race = 'Human'; // no plan to bring a race
  if (QB.race.startsWith(PLAN_RACE)) { if (pick) givePlanRace(QB.race.slice(PLAN_RACE.length), pick.bp); else C.race.std = 'Human'; } // 52-plan-race.js
  else if (QB.race) Object.assign(C.race, { mode: 'standard', std: QB.race, name: QB.race, stdChoice: keyAbil(cls), alts: [], picks: {}, points: null });
  for (let l = 1; l <= C.level; l++) if (!C.fcb[l]) C.fcb[l] = 'hp';
  C.name = QB.name.trim() || `New ${lc(C.cls)}`; QB.name = ''; // a character isn't called after its plan
  C.wealth = usualWealth(purseClass(C.cls, C.level), C.level);
  if (twoClasses) C.gestalt = true; // the table's rule stays on; a plan for one class leaves the second one to pick
  ensureLevels(); useClass(C.cls, C.guide);
  plannedIncreases(); // 54-plan-picks.js
  quickScores();
  if (QB.align) C.alignment = QB.align;
  const feats = eitrRefit(); // after the race: a human's bonus feat is a slot too (71-feat-refit.js)
  if (!plainMode()) quickPatron();
  if (!plainMode() && !QB.align && (C.deity || planParts()('^alignment') || heldClasses().some(([c]) => /^(Summoner|Cleric)/.test(c)))) quickAlignment(); // a deity, an eidolon's subtype are picked to fit it
  const picks = QB.picks && !plainMode() ? quickPicks() : []; // before the skills: a companion or a mount asks for ranks
  const fixed = pick ? planRepair() : null; // after the picks: a talent can give a feat the plan has in a slot
  const chose = QB.align || plainMode() ? '' : quickAlignment(); if (!plainMode()) { quickPatron(true); if (!QB.align) followPatron(); } if (C.alignment) alignChannel();
  const spend = () => QB.skills ? qbSpendSkills(pick ? (pick.bp.build || []).map(x => x.text).join(' ') : '', true) : 0; let spent = spend(); // 92-quick-skills.js
  const kit = QB.kit && !plainMode() ? qbKit(pick && pick.bp) : null, ups = kit ? quickUpgrades() : []; if (kit) lighterSuit();
  // feats after the gear: Weapon Focus takes the weapon carried. Traits and spells last: they need the final scores (92-quick-fill.js)
  if (QB.picks && !plainMode()) { picks.push(...castIncreases()); R = calc(); picks.push(...quickFeats(), ...quickTraits()); R = calc(); picks.push(...quickPicks(), ...quickSpells()); quickFeatPicks(); picks.push(...quickPetTeamwork()); }
  spent = spend(); // a tome's Intelligence, a feat that adds ranks
  tab = 'start'; location.hash = tab; render();
  showRule(`<h3>Built: ${esc(C.name)}</h3><p>${esc(classSummary())}, level ${C.level}${pick ? `, from the plan <b>${esc(pick.bp.name)}</b>` : ''}${QB.race ? `, race: ${esc(C.race.mode === 'custom' ? C.race.name : C.race.std)}` : ''}.${spent ? ` ${spent} skill ranks spent on class skills.` : ''}${kit ? ` Gear: the kit <b>${esc(kit.n)}</b> ${ups.length ? ' with better versions of ' + ups.length + ' item' + (ups.length > 1 ? 's' : '') : ''} (${gp(R.wealth.spent)} of ${gp(+C.wealth)}); change it on the Gear tab.` : ''}${C.alignment ? ` Alignment: ${esc(C.alignment)}${chose ? ' (picked for you)' : ''}.` : ''}</p>${picks.length ? `<details><summary class="small">${picks.length} choices filled in: see which</summary><ul class="small">${picksList(picks)}</ul></details>` : ''}${fixed && (fixed.added.length || fixed.dropped.length) ? `<p class="small">Some of the plan's feats needed something this character lacks:${fixed.added.length ? ` added ${esc(fixed.added.join(', '))}.` : ''}${fixed.dropped.length ? ` Left out ${esc(fixed.dropped.join(', '))}.` : ''}</p>` : ''}${eitrRefitText(feats) ? `<p class="small">${esc(eitrRefitText(feats))}</p>` : ''}<p class="small">The step list at the top shows what is left (usually a few choices). Undo replace (top bar) brings back the character you had.</p>`);
}
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.qb; if (!k || k === 'name') return; QB[k] = QB_TICKS.includes(k) ? e.target.checked : k === 'level' ? +e.target.value : e.target.value; if (k === 'cls') QB.path = QB.align = ''; qbShow(); });
document.addEventListener('input', e => { if (e.target.dataset && e.target.dataset.qb === 'name') QB.name = e.target.value; }); // no redraw: the box keeps its cursor
document.addEventListener('click', e => { const b = e.target.closest('[data-qb="go"]'); if (b) qbBuild(); });
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'q' || e.key === 'Q') { e.preventDefault(); qbShow(); }
});
document.getElementById('bQuick').onclick = qbShow;
