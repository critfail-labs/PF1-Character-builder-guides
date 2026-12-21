/* ---------- Level up ----------
   One click (header "Level up", or the L key) adds a level and opens a panel with only what that level brings: the class
   for the level (to multiclass), hit points or the favored class bonus, the ability increase every 4th level, the new
   feat slots, class choices, skill ranks and spells still to fill, and the new class features. Each line jumps to the
   place to fill it in. The panel follows the character as it changes (AFTER_RENDER) and ends with Save and Roll20.
   "Undo replace" in the top bar takes the level back off. */
const LU = { open: false, lvl: 0 };
// Character wealth by level (Core Rulebook table 12-4; 1st level: an average starting purse). Quick build sets it; level up
// moves it along only when the budget still equals the table value for the old level (a typed-in budget stays).
const WBL = [0, 150, 1000, 3000, 6000, 10500, 16000, 23500, 33000, 46000, 62000, 82000, 108000, 140000, 185000, 240000, 315000, 410000, 530000, 685000, 880000];

function levelUp() {
  if (C.level >= 20) { showRule('<h3>Level 20</h3><p>This character is already 20th level, the highest the builder goes.</p>'); return; }
  confirmReplace();
  const prev = C.classLevels[C.level - 1] || C.cls; if (+C.wealth === WBL[C.level]) C.wealth = WBL[C.level + 1]; C.level += 1;
  if (!C.classLevels[C.level - 1]) C.classLevels[C.level - 1] = prev;
  if (!C.fcb[C.level]) C.fcb[C.level] = 'hp';
  ensureLevels(); LU.open = true; LU.lvl = C.level; render();
}
function luHtml(R) {
  const L = LU.lvl; if (L !== C.level) return `<h3>Level up</h3><p>The character is now level ${C.level}. <button class="btn pri" data-lu="again">Level up to ${Math.min(20, C.level + 1)}</button></p>`;
  const cls = C.classLevels[L - 1]; const n = levelsIn(cls, L); const row = progRow(cls, n) || [];
  const held = [...new Set(C.classLevels.slice(0, L - 1))]; const others = CLASSES.filter(c => !held.includes(c));
  const go = (t, label, extra = '') => `<button class="btn small" data-lu="go" data-t="${t}" ${extra}>${label}</button>`;
  const line = (done, title, body) => `<div class="lu-line ${done ? 'done' : ''}"><span class="lu-mark">${done ? '✓' : '•'}</span><div><b>${title}</b> ${body}</div></div>`;
  let h = `<div id="luPanel"><h3>Level ${L}: what's new</h3><p class="small mut">Only the things this level brings. Each line jumps to where you fill it in. Undo replace (top bar) takes the level back off.</p>`;
  h += line(true, 'Class', `${sel(`classLevels.${L - 1}`, [...held, ...others].map(c => [c, c + (held.includes(c) ? '' : ' (new class)')]))} → ${esc(cls)} ${n}`);
  const hd = CLS(cls).hd;
  h += line(true, 'Hit points', `d${hd} (average ${Math.floor(hd / 2) + 1})${cls === favored() ? ' · favored class bonus ' + sel(`fcb.${L}`, [['hp', '+1 hp'], ['skill', '+1 skill rank'], ['other', 'Other (racial option)']]) : ''}`);
  if (L % 4 === 0) h += line(true, 'Ability increase', `+1 to ${sel(`increases.${L}`, ABIL)}`);
  const slots = featSlots().filter(s => s.lvl === L && !s.fixed);
  for (const s of slots) { const v = C.feats[s.key]; h += line(!!v, 'Feat', `<span class="small mut">${esc(s.why)}</span> ${v ? esc(v) + ' ' : ''}<button class="btn small ${v ? '' : 'pri'}" data-lu="feat" data-k="${esc(s.key)}">${v ? 'Change' : 'Pick a feat'}</button>`); }
  for (const s of featSlots().filter(s => s.lvl === L && s.fixed)) h += line(true, 'Feat granted', `${esc(s.fixed)} <span class="small mut">${esc(s.why)}</span>`);
  for (const [c, k] of heldClasses(L)) if (c === cls) for (const s of choiceSlots(c, k).filter(x => x.k === k)) { const v = choiceVal(s); h += line(!!v, esc(s.sp.label.replace(/\s*\(.*\)$/, '')), `${v ? esc(v) + ' ' : ''}${go('class', v ? 'Change' : 'Choose', 'data-f="' + esc(`[data-p="${s.path}"]`) + '"')}`); }
  const left = R.ranksAvail.total - R.ranksUsed;
  h += line(left === 0, 'Skill ranks', `${CLS(cls).skp} + Int this level · ${left > 0 ? left + ' left to spend' : left < 0 ? -left + ' too many' : 'all spent'} ${left ? go('skills', 'Spend') : ''}`);
  const sp = openSpellLevels(R); if (casterInfo()) h += line(!sp.length, 'Spells', `${sp.length ? sp.map(o => `${o.cls}${nth(o.s)} ${o.have}/${o.of}`).join(', ') + ' ' + go('spells', 'Choose') : 'all chosen'}`);
  const feats = String(row[5] || '').split(/,\s*/).filter(x => x && !/^—$/.test(x));
  if (feats.length) h += line(true, 'New class features', esc(feats.join(', ')));
  const todo = slots.some(s => !C.feats[s.key]) || left !== 0 || sp.length;
  h += `<div class="row" style="margin-top:8px"><button class="btn ${todo ? '' : 'pri'}" data-lu="save">Save</button><button class="btn" data-act="r20">Send to Roll20</button>${L < 20 ? `<button class="btn" data-lu="again">Level up again</button>` : ''}<button class="btn" data-lu="close">Close</button></div></div>`;
  return h;
}
function luShow(R) { if (!LU.open) return; const r = document.getElementById('rule'); const keep = r.querySelector('#luPanel') || !r.classList.contains('on'); if (!keep && LU.shown) { LU.open = false; return; } showRule(luHtml(R)); LU.shown = true; }
AFTER_RENDER.push(luShow);

document.addEventListener('click', e => {
  const b = e.target.closest('[data-lu]'); if (!b) return; const a = b.dataset.lu;
  if (a === 'again') levelUp();
  else if (a === 'close') { LU.open = false; document.getElementById('rule').classList.remove('on'); }
  else if (a === 'save') saveChar().then(() => { LU.open = false; });
  else if (a === 'feat') { tab = 'feats'; location.hash = tab; FB.slot = b.dataset.k; FB.refocus = true; render(); }
  else if (a === 'go') { tab = b.dataset.t; location.hash = tab; render(); const f = b.dataset.f && document.querySelector(b.dataset.f); if (f) { f.scrollIntoView({ block: 'center' }); f.focus(); } else window.scrollTo(0, 0); }
});
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'l' || e.key === 'L') { e.preventDefault(); levelUp(); }
});
document.getElementById('bLevelUp').onclick = levelUp;
