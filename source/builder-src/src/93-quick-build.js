/* ---------- Quick build ----------
   A sensible starting character in one click: pick a class, a race, a level and a plan (the class guide's build paths,
   best rated first; "Best rated" by default), then Build. It loads the plan like Quick start (fromBuildPath), puts in
   the race picked, and spends the skill ranks left over on class skills (the plan's skills first, then the usual
   useful ones), so the character is playable at once. What is still open shows in the step list as usual.
   Header button "Quick build", or Q. */
const QB = { cls: '', race: '', level: 0, path: '', skills: true };
const QB_SKILL_ORDER = ['Perception', 'Stealth', 'Acrobatics', 'Sense Motive', 'Use Magic Device', 'Diplomacy', 'Spellcraft', 'Knowledge (arcana)', 'Knowledge (religion)',
  'Knowledge (nature)', 'Survival', 'Intimidate', 'Bluff', 'Heal', 'Climb', 'Swim', 'Disable Device', 'Knowledge (dungeoneering)', 'Knowledge (planes)', 'Knowledge (local)', 'Ride', 'Linguistics', 'Escape Artist', 'Sleight of Hand'];

const qbPaths = cls => { const out = []; if (plainMode()) return out; (D.guides[cls] || []).forEach((g0, gi) => { if (g0.kind === 'prestige') return; const g = fullGuide(g0); (g.build_paths || []).forEach((bp, i) => out.push({ g, gi, bp, i, key: g.guide + '|' + i, r: +bp.rating || 0 })); }); return out.sort((a, b) => b.r - a.r); };
function qbHtml() {
  const cls = QB.cls || C.cls, paths = qbPaths(cls);
  const races = D.races.filter(r => !r.hidden).map(r => r.n).sort();
  let h = `<div id="qbPanel"><h3>Quick build</h3><p class="small mut">A ready-to-play starting point from your class guide. Change anything afterwards.</p>
   <table class="qb"><tr><td>Class</td><td><select data-qb="cls">${CLASSES.filter(c => CLS(c).kind !== 'prestige').map(c => `<option ${c === cls ? 'selected' : ''}>${esc(c)}</option>`).join('')}</select></td></tr>
   <tr><td>Race</td><td><select data-qb="race"><option value="">The plan's race</option>${races.map(r => `<option ${r === QB.race ? 'selected' : ''}>${esc(r)}</option>`).join('')}</select></td></tr>
   <tr><td>Level</td><td><select data-qb="level">${Array.from({ length: 20 }, (_, i) => i + 1).map(l => `<option ${l === (QB.level || C.level) ? 'selected' : ''}>${l}</option>`).join('')}</select></td></tr>
   <tr><td>Plan</td><td><select data-qb="path"><option value="">Best rated</option>${paths.map(p => `<option value="${esc(p.key)}" ${p.key === QB.path ? 'selected' : ''}>${'★'.repeat(p.r)} ${esc(p.bp.name)}</option>`).join('')}</select></td></tr></table>
   ${paths.length ? '' : '<p class="small">This class\'s guide has no build plans, so you get a blank character with your race and level.</p>'}
   <label class="small"><input type="checkbox" data-qb="skills" ${QB.skills ? 'checked' : ''}> Spend the leftover skill ranks for me</label>
   <div class="row" style="margin-top:8px"><button class="btn pri" data-qb="go">Build it</button><button class="btn" data-close-rule>Cancel</button></div>`;
  const pick = paths.find(p => p.key === QB.path) || paths[0]; if (pick && pick.bp.pitch) h += `<p class="small"><b>${esc(pick.bp.name)}:</b> ${esc(pick.bp.pitch)}</p>`;
  return h + '</div>';
}
function qbShow() { if (!QB.cls) QB.cls = C.cls; showRule(qbHtml()); }
/** Puts ranks on class skills until none are left: the plan's skills first, then QB_SKILL_ORDER. */
function qbSpendSkills(planText) {
  const R0 = calc(); let left = R0.ranksAvail.total - R0.ranksUsed; if (left <= 0) return 0;
  const cs = classSkillList(); const names = allSkillNames();
  const plan = names.filter(n => new RegExp('\\b' + n.replace(/[()]/g, '\\$&') + '\\b', 'i').test(planText || ''));
  const order = [...new Set([...plan, ...QB_SKILL_ORDER.filter(n => names.includes(n)), ...names])].filter(n => cs.has(n));
  let spent = 0;
  for (const n of order) { if (left <= 0) break; const have = +C.skills[n] || 0; const add = Math.min(C.level - have, left); if (add > 0) { C.skills[n] = have + add; left -= add; spent += add; } }
  return spent;
}
function qbBuild() {
  const cls = QB.cls || C.cls, level = +(QB.level || C.level), paths = qbPaths(cls); const pick = paths.find(p => p.key === QB.path) || paths[0];
  confirmReplace();
  if (pick) { C.level = level; C = keepStory(fromBuildPath(pick.g, pick.bp), C); C.level = level; } // fromBuildPath takes the level from C
  else { C = keepStory(blankFor(cls), C); C.level = level; }
  if (QB.race) Object.assign(C.race, { mode: 'standard', std: QB.race, name: QB.race, stdChoice: keyAbil(cls), alts: [] });
  for (let l = 1; l <= C.level; l++) if (!C.fcb[l]) C.fcb[l] = 'hp';
  C.wealth = WBL[C.level];
  ensureLevels(); useClass(C.cls, C.guide);
  const spent = QB.skills ? qbSpendSkills(pick ? (pick.bp.build || []).map(x => x.text).join(' ') : '') : 0;
  tab = 'start'; location.hash = tab; render();
  showRule(`<h3>Built: ${esc(C.name)}</h3><p>${esc(classSummary())}, level ${C.level}${pick ? `, from the plan <b>${esc(pick.bp.name)}</b>` : ''}${QB.race ? `, as a ${esc(QB.race)}` : ''}.${spent ? ` ${spent} skill ranks spent on class skills.` : ''}</p><p class="small">The step list at the top shows what is left (usually gear and a few choices). Undo replace (top bar) brings back the character you had.</p>`);
}
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.qb; if (!k) return; QB[k] = k === 'skills' ? e.target.checked : k === 'level' ? +e.target.value : e.target.value; if (k === 'cls') QB.path = ''; qbShow(); });
document.addEventListener('click', e => { const b = e.target.closest('[data-qb="go"]'); if (b) qbBuild(); });
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'q' || e.key === 'Q') { e.preventDefault(); qbShow(); }
});
document.getElementById('bQuick').onclick = qbShow;
