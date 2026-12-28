/* ---------- Leadership: cohort and followers (Companion / Cohort tab) ----------
   Leadership score = leader's character level + Charisma modifier + reputation and other modifiers (Core Rulebook,
   Leadership feat; table in D.leadership: [score, cohort level, followers of 1st..6th], scores 1..25).
   The cohort can be up to the table's level, and never higher than the leader's level - 2. Squire, Vile Leadership, archetypes
   and the like have limits of their own: LEAD_SOURCES (77-cohort-kinds.js); C.lead.by is the one chosen when there are several.
   Instead of a character the cohort may be a creature with a cohort level (C.pet.Cohort.creature, numbers in 75-servants.js).
   Where the leader's numbers come from:
     - a cohort character (C.cohort set, made with "Make the cohort"): the leader it is linked to. Its level and
       Charisma are kept in C.cohort and refreshed from the leader's save file with one click;
     - any other character: this character, or numbers typed in (C.lead.manual), for a leader built elsewhere.
   Modifiers live with the numbers they belong to: C.lead on a leader, C.cohort.lead on a cohort.
   "Make the cohort" saves the leader, then builds the cohort with Quick build (93-quick-build.js) at the level
   chosen and links it back. Header: More > Leadership cohort. */
const LEAD_REP = [['renown', 'Great renown', 2], ['fair', 'Fairness and generosity', 1], ['power', 'Special power', 1], ['failure', 'Failure', -1], ['aloof', 'Aloofness', -1], ['cruel', 'Cruelty', -2]];
// Core Rulebook Table 14-9, heroic NPC gear by level (gp), the rules' gear for a cohort ("see Creating NPCs").
const NPC_GEAR_HEROIC = [0, 390, 780, 1650, 2400, 3450, 4650, 6000, 7800, 10050, 12750, 16350, 21000, 27000, 34800, 45000, 58500, 75000, 96000, 123000, 159000];
// Campaign settings a cohort takes from its leader.
const COHORT_KEEP = ['gambit', 'eitr', 'thirdParty', 'hide35', 'tech', 'opt', 'hpView', 'pbBudget', 'pbMin', 'pbMax', 'player'];
const COH = { show: false, cls: '', race: '', level: 0, wealth: 'npc', plan: '', path: '' }; // the maker's picks (not saved)
// The Companion tab shows the cohort card for a character with Leadership, a cohort, or after More > Leadership cohort.
const cohortTab = () => !!(C.cohort || COH.show || (C.lead || {}).manual || leadSource());
const leadPath = () => C.cohort ? 'cohort.lead' : 'lead';
const leadMods = () => get(leadPath()) || {};
/** The leader: { name, level, cha, comp, from } (from: 'this' | 'typed' | 'linked'). */
function leaderOf(R) {
  if (C.cohort) return { name: C.cohort.leader || 'Leader', level: +C.cohort.level || 0, cha: +C.cohort.cha || 0, comp: !!C.cohort.comp, from: 'linked' };
  const L = C.lead || {};
  if (L.manual) return { name: 'Leader', level: +L.mLevel || 0, cha: +L.mCha || 0, comp: false, from: 'typed' };
  return { name: C.name, level: C.level, cha: R.mod[(leadSource() || {}).abil || 'Cha'], comp: !!compLevel() || !!familiarOf(), from: 'this' };
}
/** The rule the cohort comes by: the leader's own, or the one kept with a linked cohort. */
const leadBy = () => (C.cohort ? LEAD_SOURCES.find(s => s.n === C.cohort.by) : leadSource()) || LEAD_SOURCES[0];
const leadRep = by => by.vile ? VILE_REP : LEAD_REP;
/** Leadership score and what it gives: { score, parts, row, tableLevel, max, followers } */
function leadCalc(R) {
  const who = leaderOf(R), m = leadMods(), by = leadBy(), vile = !!by.vile;
  const parts = [{ src: 'Character level', v: who.level }, { src: `${{ Int: 'Intelligence' }[by.abil] || 'Charisma'} modifier`, v: who.cha }];
  for (const [k, n, v] of leadRep(by)) if ((m.rep || {})[k]) parts.push({ src: 'Reputation: ' + n, v });
  const pet = m.pet ?? who.comp; if (pet) parts.push({ src: 'Has a familiar, special mount or animal companion', v: -2 });
  if (vile && +m.unpunished) parts.push({ src: `Failed to punish disloyalty (${+m.unpunished} times)`, v: -2 * +m.unpunished });
  if (m.align) parts.push({ src: 'Cohort of a different alignment', v: -1 });
  if (+m.killed) parts.push({ src: `Caused the death of ${+m.killed} cohort${+m.killed > 1 ? 's' : ''}`, v: -2 * +m.killed });
  if (+m.misc) parts.push({ src: 'Other (GM)', v: +m.misc });
  const score = Math.floor(parts.reduce((s, p) => s + p.v, 0));
  const row = D.leadership[Math.max(1, Math.min(25, score)) - 1];
  const gap = leadGap(by), tableLevel = by.beast ? BEAST_COHORT[Math.min(20, compLevel())] : by.level ? by.level(row[1], who.level) : row[1], max = Math.max(0, by.beast ? tableLevel : Math.min(tableLevel, who.level - gap));
  return { who, by, gap, pet, score, parts, row, tableLevel, max, followers: by.followers === false ? [] : row.slice(2) };
}
const ordinal = n => n + (n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th');
function cohortCard(R) {
  if (!cohortTab()) return '';
  const all = C.cohort ? [] : leadSources(), has = all.length > 0;
  const L = leadCalc(R), by = L.by, who = L.who, p = leadPath(), m = leadMods();
  let h = `<div class="card" id="cohortCard"><h2>${C.cohort ? 'Cohort of ' + esc(who.name) : `${esc(by.n)}: your cohort`} ${by.cls ? '' : ruleLink('feat', by.n, 'rule')}</h2>${all.length > 1 ? `<div class="row"><label>By ${sel('lead.by', all.map((s, i) => [i ? s.n : '', s.n]))}</label></div>` : ''}${by.say ? `<p class="small">${esc(by.say)}</p>` : ''}`;
  // the leader's numbers
  if (C.cohort) h += `<div class="row"><label>Leader's level ${inp('cohort.level', 'number', 'min="1" max="20" style="width:60px"')}</label><label>Leader's Cha modifier ${inp('cohort.cha', 'number', 'min="-5" max="20" style="width:60px"')}</label>
    <button class="btn" data-act="cohRefresh" title="Read ${esc(C.cohort.file || 'the leader')} from your characters folder">Update from ${esc(C.cohort.file || 'leader\'s save')}</button></div>
    <p class="small mut">Linked to <b>${esc(who.name)}</b>${C.cohort.at ? ', numbers as of ' + esc(C.cohort.at) : ''}. Update after the leader levels up or changes Charisma.</p>`;
  else h += `<div class="row"><label><input type="radio" name="leadsrc" data-p="lead.manual" value="" ${!(C.lead || {}).manual ? 'checked' : ''}> This character: level ${C.level}, ${by.abil || 'Cha'} ${sgn(R.mod[by.abil || 'Cha'])}</label>
    <label><input type="radio" name="leadsrc" data-p="lead.manual" value="1" ${(C.lead || {}).manual ? 'checked' : ''}> Numbers I type</label>
    ${(C.lead || {}).manual ? `<label>Level ${inp('lead.mLevel', 'number', 'min="1" max="20" style="width:60px"')}</label><label>Cha modifier ${inp('lead.mCha', 'number', 'min="-5" max="20" style="width:60px"')}</label>` : ''}</div>`;
  if (who.from === 'this' && !has) h += `<div class="issue">This character doesn't have the Leadership feat yet (character level 7th). The numbers below are what it would give.</div>`;
  else if (who.level && !by.cls && who.level < (by.at || 7)) h += `<div class="issue">${esc(by.n)} needs character level ${ordinal(by.at || 7)}.</div>`;
  // modifiers
  if (!by.beast) h += `<details ${leadRep(by).some(([k]) => (m.rep || {})[k]) || m.align || +m.killed || +m.misc ? 'open' : ''}><summary class="small">Modifiers: reputation, companion, alignment</summary><div class="row small">
    ${leadRep(by).map(([k, n, v]) => `<label>${inp(p + '.rep.' + k, 'checkbox')} ${esc(n)} ${sgn(v)}</label>`).join('')}</div>
    <div class="row small"><label><input type="checkbox" data-p="${p}.pet" ${L.pet ? 'checked' : ''}> Has a familiar, special mount or animal companion −2${m.pet == null ? ' <span class="mut">(from the sheet)</span>' : ''}</label>
    <label>${inp(p + '.align', 'checkbox')} Cohort of a different alignment −1</label>
    <label>Cohorts killed ${inp(p + '.killed', 'number', 'min="0" style="width:50px"')} (−2 each)</label>
    ${by.vile ? `<label>Times disloyalty went unpunished ${inp(p + '.unpunished', 'number', 'min="0" style="width:50px"')} (−2 each)</label>` : ''}<label>Other ${inp(p + '.misc', 'number', 'style="width:50px"')}</label></div></details>`;
  // result
  h += `<div class="grid" style="margin-top:8px">${by.beast ? '' : statBox('lead', 'Leadership score', L.score)}${statBox('', 'Cohort level, at most', L.max ? ordinal(L.max) : '—', null, L.max < L.tableLevel ? `table ${ordinal(L.tableLevel)}; capped at leader level − ${L.gap}` : by.beast ? `from effective druid level ${compLevel()}` : 'from the table')}${by.many ? statBox('', 'Recruits in all', by.many(who.level)) : ''}</div>
    ${by.followers === false ? '' : `<p class="small"><b>Followers:</b> ${L.followers.some(Boolean) ? L.followers.map((n, i) => n ? `${n} of ${ordinal(i + 1)} level` : '').filter(Boolean).join(', ') : 'none until score 10'}. The followers table uses its own modifiers (a stronghold +2, moving around a lot −1, followers killed −1): <span class="pill p-ask">ASK YOUR GM</span></p>`}`;
  if (C.cohort) {
    if (C.level > L.max) h += `<div class="issue">This cohort is level ${C.level}, but ${esc(who.name)} can only have a cohort up to level ${L.max || '—'}. Lower its level, or update the leader's numbers.</div>`;
    else h += `<div class="issue ok">Level ${C.level} is within the limit (${ordinal(L.max)}). ${L.gap > 1 ? `It stays at least ${L.gap} levels lower than its leader.` : ''}</div>`;
    return h + '</div>';
  }
  // the maker
  if (L.max) {
    if (!C.cohort && who.from === 'this') h += beastPicker(R, L);
    if (by.beast) return h + '</div>';
    const lv = Math.min(COH.level || L.max, L.max), may = CLASSES.filter(c => CLS(c).kind !== 'prestige' && classOffered(c) && (!by.only || by.only.includes(c))), cls = may.includes(COH.cls) ? COH.cls : may.includes(C.cls) ? C.cls : may[0];
    h += `<h3>Make the cohort</h3>${guideCards('cohort', R)}<div class="row"><label>Level <select data-coh="level">${Array.from({ length: L.max }, (_, i) => i + 1).reverse().map(l => `<option ${l === lv ? 'selected' : ''}>${l}</option>`).join('')}</select></label>
      <label>Class <select data-coh="cls">${may.map(c => `<option ${c === cls ? 'selected' : ''} value="${esc(c)}">${esc(c)}${techClassName(c)}</option>`).join('')}</select></label>
      <label>Race <select data-coh="race"><option value="">The plan's race</option>${D.races.filter(r => !r.hidden && techFits(r)).map(r => r.n).sort().map(r => `<option ${r === COH.race ? 'selected' : ''}>${esc(r)}</option>`).join('')}</select></label>
      <label>Gear <select data-coh="wealth"><option value="npc" ${COH.wealth === 'npc' ? 'selected' : ''}>Heroic NPC gear (${gp(NPC_GEAR_HEROIC[lv])})</option><option value="pc" ${COH.wealth === 'pc' ? 'selected' : ''}>Character wealth (${gp(WBL[lv])})</option></select> <span class="pill p-ask">ASK YOUR GM</span></label>
      <button class="btn pri" data-act="cohMake">Make the cohort</button></div>
      <p class="small mut">${who.from === 'this' ? 'Saves this character first, then' : 'It'} builds a level-${lv} ${esc(cls)} ${COH.plan && COH.cls === cls ? `as <b>${esc(COH.plan)}</b>` : "from the class guide's best-rated plan"} (like Quick build) and links it back${who.from === 'this' ? ` to ${esc(C.name)}` : ''}, so its tab shows the limit. Change anything afterwards. The rules give a cohort "gear appropriate for its level (see Creating NPCs)", the heroic NPC gear table; many tables use character wealth instead.</p>`;
  } else h += `<p class="small">No cohort yet: a Leadership score of 2 or more and leader level 3+ are needed.</p>`;
  return h + '</div>';
}
/** A creature as the cohort: those whose cohort level fits, and the numbers of the one chosen (its missing levels are fighter levels). */
function beastPicker(R, L) {
  const fits = SERVANT_STATS.filter(r => r.co && r.co <= L.max && (!L.by.beast || BEAST_LIST.includes(r.n))).sort((a, b) => b.co - a.co || a.n.localeCompare(b.n)), now = petSet('Cohort').creature || ''; if (!L.by.beast && (L.by.only || !fits.length)) return '';
  const s = servantsHeld().find(x => x.kind === 'beast');
  return `${L.by.beast ? guideCards('beast', R) : `<details ${now ? 'open' : ''}><summary>Or a creature as your cohort <span class="pill p-ask">ASK YOUR GM</span></summary>`}<div class="row"><label>Creature ${sel('pet.Cohort.creature', [['', 'choose…'], ...fits.map(r => [r.n, `${r.n} (cohort level ${r.co})`]), ...(now && !fits.some(r => r.n === now) ? [now] : [])])}</label><span class="small mut">Its missing levels up to ${L.max} are fighter levels.</span></div>${s ? servantBox(s, R.pets[s.key]) : ''}${L.by.beast ? '' : '</details>'}`;
}
function cohortSheetLine(R) {
  if (!leadSource() && !C.cohort) return '';
  const L = leadCalc(R); if (L.by.beast) return `<p class="small">Monstrous Companion: effective cohort level <b>${L.max}</b>.</p>`;
  return C.cohort ? `<p class="small">Cohort of <b>${esc(L.who.name)}</b> (Leadership ${L.score}: cohort up to level ${L.max || '—'}).</p>`
    : `<p class="small">${L.by.n === 'Leadership' ? '' : `${esc(L.by.n)}: `}Leadership score <b>${L.score}</b>: cohort up to level ${L.max || '—'}${L.by.followers === false ? '' : `; followers ${L.followers.map((n, i) => n ? n + '×' + ordinal(i + 1) : '').filter(Boolean).join(', ') || 'none'}`}.</p>`;
}
/** Leader's numbers from its save file in the characters folder. */
async function cohRefresh() {
  const file = C.cohort && C.cohort.file; const dir = await slotDir(true);
  if (!dir || !file) return showRule(`<h3>Leader's save not found</h3><p>${dir ? 'This cohort has no linked file.' : 'Link your characters folder (Open) to read the leader\'s file.'} Type the leader's level and Charisma modifier on the tab instead.</p>`);
  try {
    const j = JSON.parse(await (await (await dir.getFileHandle(file)).getFile()).text());
    const info = leaderInfo(fromSaved(j));
    Object.assign(C.cohort, { leader: info.name, level: info.level, cha: info.cha, comp: info.comp, at: today() }); render();
    showRule(`<h3>Updated from ${esc(file)}</h3><p>${esc(info.name)}: level ${info.level}, Cha ${sgn(info.cha)}.</p>`);
  } catch (e) { showRule(`<h3>Could not read ${esc(file)}</h3><p>${esc(e.message)}</p>`); }
}
// A saved character's level, Charisma modifier and companion, worked out with its own rules.
function leaderInfo(c) { return withChar(c, () => { useClass(C.cls, C.guide); const r = calc(); return { name: C.name, level: C.level, cha: r.mod[(leadSource() || {}).abil || 'Cha'], comp: !!compLevel() }; }); }
async function cohMake() {
  const R0 = calc(), L = leadCalc(R0); if (!L.max) return;
  const lv = Math.min(COH.level || L.max, L.max), lead = JSON.parse(JSON.stringify(leadMods()));
  let file = '';
  if (L.who.from === 'this') { await saveChar(); file = SLOTS.last; }
  const link = { by: L.by.n, leader: L.who.name, file, level: L.who.level, cha: L.who.cha, comp: !!L.pet, lead, at: today() };
  const picks = Object.assign({}, QB); // the Quick build window's own settings come back afterwards
  const may = L.by.only, cls = may ? [COH.cls, C.cls, may[0]].find(c => may.includes(c)) : COH.cls || C.cls;
  Object.assign(QB, { cls, race: COH.race, level: lv, path: COH.cls === cls ? COH.path : '', align: '', skills: true, kit: false, eitr: null }); // no kit: a cohort's budget is usually smaller
  const leader = C;
  qbBuild(); // builds over C (Undo replace brings the leader back)
  Object.assign(QB, picks);
  const b = blank(); for (const k of STORY_KEYS) C[k] = b[k]; // the leader's backstory and art stay with the leader
  for (const k of COHORT_KEEP) C[k] = JSON.parse(JSON.stringify(leader[k] ?? null)); // same table, same campaign settings
  C.cohort = link; C.name = `${L.who.name}'s cohort`; C.wealth = COH.wealth === 'pc' ? usualWealth(C.cls, lv) : NPC_GEAR_HEROIC[lv];
  tab = 'bond'; location.hash = tab; render();
  showRule(`<h3>Made ${esc(C.name)}</h3><p>${esc(classSummary())}, level ${lv}, linked to ${esc(L.who.name)}${file ? ` (${esc(file)})` : ''}.</p><p class="small">Gear budget ${gp(C.wealth)} (${COH.wealth === 'pc' ? 'character wealth' : 'heroic NPC gear'}). Press <b>Save</b> to keep the cohort as its own file; <b>Undo replace</b> brings the leader back.</p>`);
}
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.coh; if (!k) return; COH[k] = k === 'level' ? +e.target.value : e.target.value; if (k === 'cls') COH.plan = COH.path = ''; render(); });
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act="cohMake"],[data-act="cohRefresh"]'); if (!t) return;
  e.preventDefault(); e.stopImmediatePropagation(); (t.dataset.act === 'cohMake' ? cohMake : cohRefresh)();
}, true);
document.getElementById('bCohort').onclick = () => { COH.show = true; tab = 'bond'; location.hash = tab; render(); document.getElementById('cohortCard')?.scrollIntoView({ block: 'start' }); };
BD.lead = () => { const L = leadCalc(R); return `<h3>Leadership score ${L.score}</h3><table class="bd">${L.parts.map(p => `<tr><td>${esc(p.src)}</td><td class="n">${sgn(p.v)}</td></tr>`).join('')}<tr><th>Total</th><th class="n">${L.score}</th></tr></table><p class="small">Cohort level from the table: ${L.tableLevel ? ordinal(L.tableLevel) : 'none'}; never more than the leader's level − ${L.gap} (${L.who.level - L.gap}).</p>`; };
