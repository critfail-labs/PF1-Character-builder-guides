/* ---------- Leadership: cohort and followers (Companion / Cohort tab) ----------
   Leadership score = leader's character level + Charisma modifier + reputation and other modifiers (Core Rulebook,
   Leadership feat; table in D.leadership: [score, cohort level, followers of 1st..6th], scores 1..25).
   The cohort can be up to the table's level, and never higher than the leader's level - 2.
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
const COH = { show: false, cls: '', race: '', level: 0, wealth: 'npc' }; // the maker's picks (not saved)
// The Companion tab shows the cohort card for a character with Leadership, a cohort, or after More > Leadership cohort.
const cohortTab = () => !!(C.cohort || COH.show || (C.lead || {}).manual || hasFeat('Leadership'));
const leadPath = () => C.cohort ? 'cohort.lead' : 'lead';
const leadMods = () => get(leadPath()) || {};
/** The leader: { name, level, cha, comp, from } (from: 'this' | 'typed' | 'linked'). */
function leaderOf(R) {
  if (C.cohort) return { name: C.cohort.leader || 'Leader', level: +C.cohort.level || 0, cha: +C.cohort.cha || 0, comp: !!C.cohort.comp, from: 'linked' };
  const L = C.lead || {};
  if (L.manual) return { name: 'Leader', level: +L.mLevel || 0, cha: +L.mCha || 0, comp: false, from: 'typed' };
  return { name: C.name, level: C.level, cha: R.mod.Cha, comp: !!compLevel() || !!familiarOf(), from: 'this' };
}
/** Leadership score and what it gives: { score, parts, row, tableLevel, max, followers } */
function leadCalc(R) {
  const who = leaderOf(R), m = leadMods();
  const parts = [{ src: 'Character level', v: who.level }, { src: 'Charisma modifier', v: who.cha }];
  for (const [k, n, v] of LEAD_REP) if ((m.rep || {})[k]) parts.push({ src: 'Reputation: ' + n, v });
  const pet = m.pet ?? who.comp; if (pet) parts.push({ src: 'Has a familiar, special mount or animal companion', v: -2 });
  if (m.align) parts.push({ src: 'Cohort of a different alignment', v: -1 });
  if (+m.killed) parts.push({ src: `Caused the death of ${+m.killed} cohort${+m.killed > 1 ? 's' : ''}`, v: -2 * +m.killed });
  if (+m.misc) parts.push({ src: 'Other (GM)', v: +m.misc });
  const score = parts.reduce((s, p) => s + p.v, 0);
  const row = D.leadership[Math.max(1, Math.min(25, score)) - 1];
  const tableLevel = row[1], max = Math.max(0, Math.min(tableLevel, who.level - 2));
  return { who, pet, score, parts, row, tableLevel, max, followers: row.slice(2) };
}
const ordinal = n => n + (n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th');
function cohortCard(R) {
  if (!cohortTab()) return '';
  const has = hasFeat('Leadership');
  const L = leadCalc(R), who = L.who, p = leadPath(), m = leadMods();
  let h = `<div class="card" id="cohortCard"><h2>${C.cohort ? 'Cohort of ' + esc(who.name) : 'Leadership: your cohort'} ${ruleLink('feat', 'Leadership', 'rule')}</h2>`;
  // the leader's numbers
  if (C.cohort) h += `<div class="row"><label>Leader's level ${inp('cohort.level', 'number', 'min="1" max="20" style="width:60px"')}</label><label>Leader's Cha modifier ${inp('cohort.cha', 'number', 'min="-5" max="20" style="width:60px"')}</label>
    <button class="btn" data-act="cohRefresh" title="Read ${esc(C.cohort.file || 'the leader')} from your characters folder">Update from ${esc(C.cohort.file || 'leader\'s save')}</button></div>
    <p class="small mut">Linked to <b>${esc(who.name)}</b>${C.cohort.at ? ', numbers as of ' + esc(C.cohort.at) : ''}. Update after the leader levels up or changes Charisma.</p>`;
  else h += `<div class="row"><label><input type="radio" name="leadsrc" data-p="lead.manual" value="" ${!(C.lead || {}).manual ? 'checked' : ''}> This character: level ${C.level}, Cha ${sgn(R.mod.Cha)}</label>
    <label><input type="radio" name="leadsrc" data-p="lead.manual" value="1" ${(C.lead || {}).manual ? 'checked' : ''}> Numbers I type</label>
    ${(C.lead || {}).manual ? `<label>Level ${inp('lead.mLevel', 'number', 'min="1" max="20" style="width:60px"')}</label><label>Cha modifier ${inp('lead.mCha', 'number', 'min="-5" max="20" style="width:60px"')}</label>` : ''}</div>`;
  if (who.from === 'this' && !has) h += `<div class="issue">This character doesn't have the Leadership feat yet (character level 7th). The numbers below are what it would give.</div>`;
  else if (who.level && who.level < 7) h += `<div class="issue">Leadership needs character level 7th.</div>`;
  // modifiers
  h += `<details ${LEAD_REP.some(([k]) => (m.rep || {})[k]) || m.align || +m.killed || +m.misc ? 'open' : ''}><summary class="small">Modifiers: reputation, companion, alignment</summary><div class="row small">
    ${LEAD_REP.map(([k, n, v]) => `<label>${inp(p + '.rep.' + k, 'checkbox')} ${esc(n)} ${sgn(v)}</label>`).join('')}</div>
    <div class="row small"><label><input type="checkbox" data-p="${p}.pet" ${L.pet ? 'checked' : ''}> Has a familiar, special mount or animal companion −2${m.pet == null ? ' <span class="mut">(from the sheet)</span>' : ''}</label>
    <label>${inp(p + '.align', 'checkbox')} Cohort of a different alignment −1</label>
    <label>Cohorts killed ${inp(p + '.killed', 'number', 'min="0" style="width:50px"')} (−2 each)</label>
    <label>Other ${inp(p + '.misc', 'number', 'style="width:50px"')}</label></div></details>`;
  // result
  h += `<div class="grid" style="margin-top:8px">${statBox('lead', 'Leadership score', L.score)}${statBox('', 'Cohort level, at most', L.max ? ordinal(L.max) : '—', null, L.max < L.tableLevel ? `table ${ordinal(L.tableLevel)}; capped at leader level − 2` : 'from the table')}</div>
    <p class="small"><b>Followers:</b> ${L.followers.some(Boolean) ? L.followers.map((n, i) => n ? `${n} of ${ordinal(i + 1)} level` : '').filter(Boolean).join(', ') : 'none until score 10'}. The followers table uses its own modifiers (a stronghold +2, moving around a lot −1, followers killed −1): <span class="pill p-ask">ASK YOUR GM</span></p>`;
  if (C.cohort) {
    if (C.level > L.max) h += `<div class="issue">This cohort is level ${C.level}, but ${esc(who.name)} can only have a cohort up to level ${L.max || '—'}. Lower its level, or update the leader's numbers.</div>`;
    else h += `<div class="issue ok">Level ${C.level} is within the limit (${ordinal(L.max)}). A cohort never levels to within one level of its leader.</div>`;
    return h + '</div>';
  }
  // the maker
  if (L.max) {
    const lv = Math.min(COH.level || L.max, L.max), cls = COH.cls || C.cls;
    h += `<h3>Make the cohort</h3><div class="row"><label>Level <select data-coh="level">${Array.from({ length: L.max }, (_, i) => i + 1).reverse().map(l => `<option ${l === lv ? 'selected' : ''}>${l}</option>`).join('')}</select></label>
      <label>Class <select data-coh="cls">${CLASSES.filter(c => CLS(c).kind !== 'prestige' && classOffered(c)).map(c => `<option ${c === cls ? 'selected' : ''} value="${esc(c)}">${esc(c)}${techClassName(c)}</option>`).join('')}</select></label>
      <label>Race <select data-coh="race"><option value="">The plan's race</option>${D.races.filter(r => !r.hidden && techFits(r)).map(r => r.n).sort().map(r => `<option ${r === COH.race ? 'selected' : ''}>${esc(r)}</option>`).join('')}</select></label>
      <label>Gear <select data-coh="wealth"><option value="npc" ${COH.wealth === 'npc' ? 'selected' : ''}>Heroic NPC gear (${gp(NPC_GEAR_HEROIC[lv])})</option><option value="pc" ${COH.wealth === 'pc' ? 'selected' : ''}>Character wealth (${gp(WBL[lv])})</option></select> <span class="pill p-ask">ASK YOUR GM</span></label>
      <button class="btn pri" data-act="cohMake">Make the cohort</button></div>
      <p class="small mut">${who.from === 'this' ? 'Saves this character first, then' : 'It'} builds a level-${lv} ${esc(cls)} from the class guide's best-rated plan (like Quick build) and links it back${who.from === 'this' ? ` to ${esc(C.name)}` : ''}, so its tab shows the limit. Change anything afterwards. The rules give a cohort "gear appropriate for its level (see Creating NPCs)", the heroic NPC gear table; many tables use character wealth instead.</p>`;
  } else h += `<p class="small">No cohort yet: a Leadership score of 2 or more and leader level 3+ are needed.</p>`;
  return h + '</div>';
}
function cohortSheetLine(R) {
  if (!hasFeat('Leadership') && !C.cohort) return '';
  const L = leadCalc(R);
  return C.cohort ? `<p class="small">Cohort of <b>${esc(L.who.name)}</b> (Leadership ${L.score}: cohort up to level ${L.max || '—'}).</p>`
    : `<p class="small">Leadership score <b>${L.score}</b>: cohort up to level ${L.max || '—'}; followers ${L.followers.map((n, i) => n ? n + '×' + ordinal(i + 1) : '').filter(Boolean).join(', ') || 'none'}.</p>`;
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
function leaderInfo(c) { return withChar(c, () => { useClass(C.cls, C.guide); const r = calc(); return { name: C.name, level: C.level, cha: r.mod.Cha, comp: !!compLevel() }; }); }
async function cohMake() {
  const R0 = calc(), L = leadCalc(R0); if (!L.max) return;
  const lv = Math.min(COH.level || L.max, L.max), lead = JSON.parse(JSON.stringify(leadMods()));
  let file = '';
  if (L.who.from === 'this') { await saveChar(); file = SLOTS.last; }
  const link = { leader: L.who.name, file, level: L.who.level, cha: L.who.cha, comp: !!L.pet, lead, at: today() };
  const picks = Object.assign({}, QB); // the Quick build window's own settings come back afterwards
  Object.assign(QB, { cls: COH.cls || C.cls, race: COH.race, level: lv, path: '', align: '', skills: true, kit: false, eitr: null }); // no kit: a cohort's budget is usually smaller
  const leader = C;
  qbBuild(); // builds over C (Undo replace brings the leader back)
  Object.assign(QB, picks);
  const b = blank(); for (const k of STORY_KEYS) C[k] = b[k]; // the leader's backstory and art stay with the leader
  for (const k of COHORT_KEEP) C[k] = JSON.parse(JSON.stringify(leader[k] ?? null)); // same table, same campaign settings
  C.cohort = link; C.name = `${L.who.name}'s cohort`; C.wealth = COH.wealth === 'pc' ? usualWealth(C.cls, lv) : NPC_GEAR_HEROIC[lv];
  tab = 'bond'; location.hash = tab; render();
  showRule(`<h3>Made ${esc(C.name)}</h3><p>${esc(classSummary())}, level ${lv}, linked to ${esc(L.who.name)}${file ? ` (${esc(file)})` : ''}.</p><p class="small">Gear budget ${gp(C.wealth)} (${COH.wealth === 'pc' ? 'character wealth' : 'heroic NPC gear'}). Press <b>Save</b> to keep the cohort as its own file; <b>Undo replace</b> brings the leader back.</p>`);
}
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.coh; if (!k) return; COH[k] = k === 'level' ? +e.target.value : e.target.value; render(); });
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act="cohMake"],[data-act="cohRefresh"]'); if (!t) return;
  e.preventDefault(); e.stopImmediatePropagation(); (t.dataset.act === 'cohMake' ? cohMake : cohRefresh)();
}, true);
document.getElementById('bCohort').onclick = () => { COH.show = true; tab = 'bond'; location.hash = tab; render(); document.getElementById('cohortCard')?.scrollIntoView({ block: 'start' }); };
BD.lead = () => { const L = leadCalc(R); return `<h3>Leadership score ${L.score}</h3><table class="bd">${L.parts.map(p => `<tr><td>${esc(p.src)}</td><td class="n">${sgn(p.v)}</td></tr>`).join('')}<tr><th>Total</th><th class="n">${L.score}</th></tr></table><p class="small">Cohort level from the table: ${L.tableLevel ? ordinal(L.tableLevel) : 'none'}; never more than the leader's level − 2 (${L.who.level - 2}).</p>`; };
