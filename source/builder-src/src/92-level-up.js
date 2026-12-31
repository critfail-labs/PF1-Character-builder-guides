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
/** The gold a new character of this class starts with: the class's average starting wealth at 1st level (from its text), then wealth by level. */
function usualWealth(cls, lv) {
  const m = lv > 1 ? null : /Starting Wealth[^\n]*?average ([\d,]+)/i.exec((D.classes[cls] || {}).text || '');
  return m ? +m[1].replace(/,/g, '') : Math.floor(WBL[Math.max(1, lv)] / (lv > 1 && optOn('abp') ? 2 : 1)); // automatic bonus progression halves it (38-optional-rules.js)
}
/** Whose starting money a 1st-level character has: the class of its first level (a wizard who began as a fighter starts with a fighter's purse).
    With gestalt the richer of its two classes: the better of both, as with everything else. */
const purseClass = (cls, lv) => {
  if (lv !== 1 || !C) return cls; const own = (C.classLevels || [])[0] || cls, other = gestaltOn() ? (C.classLevels2 || [])[0] || C.cls2 : '';
  return other && usualWealth(other, 1) > usualWealth(own, 1) ? other : own;
};
/** Does the budget still say the usual gold for this level (or 150 gp, what every 1st-level character got before v0.28)? */
const wealthIsUsual = (cls, lv) => [usualWealth(cls, lv), usualWealth(purseClass(cls, lv), lv), WBL[lv]].includes(+C.wealth);

function levelUp() {
  if (C.level >= 20) { showRule('<h3>Level 20</h3><p>This character is already 20th level, the highest the builder goes.</p>'); return; }
  confirmReplace();
  const prev = C.classLevels[C.level - 1] || C.cls; if (wealthIsUsual(C.cls, C.level)) C.wealth = usualWealth(C.cls, C.level + 1); C.level += 1; if (heroOn()) heroSet(heroHeld() + heroGain()); // 57-hero-points.js
  if (!C.classLevels[C.level - 1]) C.classLevels[C.level - 1] = prev;
  if (!C.fcb[C.level]) C.fcb[C.level] = 'hp';
  ensureLevels(); LU.open = LU.fresh = true; LU.lvl = C.level; render();
}
function luHtml(R) {
  const L = LU.lvl;
  const sides = SIDES().map(s => { const [cls, n] = classLevelAt(L, s); return { s, cls, n, row: progRow(cls, n) || [] }; }), gst = sides.length > 1; // two with gestalt
  const classPick = s => { const held = [...new Set(Array.from({ length: L - 1 }, (_, i) => clsAt(i + 1, s)))], rest = Object.keys(D.classes).filter(c => !held.includes(c)), pre = c => CLS(c).kind === 'prestige';
    return sel(`${s ? 'classLevels2' : 'classLevels'}.${L - 1}`, [...held, ...rest.filter(c => !pre(c)), ...rest.filter(pre)].map(c => [c, c + (pre(c) ? ' (prestige)' : held.includes(c) ? '' : ' (new class)') + techClassName(c)])); };
  const go = (t, label, extra = '') => `<button class="btn small" data-lu="go" data-t="${t}" ${extra}>${label}</button>`;
  const line = (done, title, body) => `<div class="lu-line ${done ? 'done' : ''}"><span class="lu-mark">${done ? '✓' : '•'}</span><div><b>${title}</b> ${body}</div></div>`;
  let h = `<div id="luPanel"><h3>Level ${L}: what's new</h3><p class="small mut">Only the things this level brings. Each line jumps to where you fill it in. Undo replace (top bar) takes the level back off.</p>`;
  for (const x of sides) h += line(true, gst ? (x.s ? 'Gestalt class' : 'Class') : 'Class', `${classPick(x.s)} → ${esc(x.cls)} ${x.n}${CLS(x.cls).kind === 'prestige' && x.n === 1 ? prestigeCheck(x.cls, L - 1) : ''}`);
  const hd = hdAt(L);
  h += line(true, 'Hit points', `d${hd} (average ${Math.floor(hd / 2) + 1})${sides.some(x => isFavored(x.cls)) ? ' · favored class bonus ' + fcbSelect(L) : ''}`);
  if (L % 4 === 0) h += line(true, 'Ability increase', `+1 to ${sel(`increases.${L}`, ABIL)}`);
  const slots = featSlots().filter(s => s.lvl === L && !s.fixed);
  for (const s of slots) { const v = C.feats[s.key]; h += line(!!v, 'Feat', `<span class="small mut">${esc(s.why)}</span> ${v ? esc(v) + ' ' : ''}<button class="btn small ${v ? '' : 'pri'}" data-lu="feat" data-k="${esc(s.key)}">${v ? 'Change' : 'Pick a feat'}</button>`); }
  for (const s of featSlots().filter(s => s.lvl === L && s.fixed)) h += line(true, 'Feat granted', `${esc(s.fixed)} <span class="small mut">${esc(s.why)}</span>`);
  for (const [c, k] of pickClasses(L)) if (c === VMC || sides.some(x => x.cls === c)) for (const row of nestSlots(choiceSlots(c, k)).filter(x => x.s.k === k)) { const s = row.s, v = choiceVal(s); h += line(!!v, subLabel(row, esc(pickLabel(s.sp)), true), `${v ? esc(v) + ' ' : ''}${go('class', v ? 'Change' : 'Choose', 'data-f="' + esc(`[data-p="${s.path}"]`) + '"')}`); }
  const left = ranksLeftText(R);
  h += line(!left, 'Skill ranks', `${skpAt(L)} + Int${bgOn() ? ' and 2 background' : ''} this level · ${left || 'all spent'} ${left ? go('skills', 'Spend') : ''}`);
  const sp = openSpellLevels(R); if (casterInfo()) h += line(!sp.length, 'Spells', `${sp.length ? sp.map(o => `${o.cls}${nth(o.s)} ${o.have}/${o.of}`).join(', ') + ' ' + go('spells', 'Choose') : 'all chosen'}`);
  for (const x of sides) { // what an archetype takes away is left out, what it gives is in
    const own = String(x.row[5] || '').split(/,\s*/).filter(f => f && !/^—$/.test(f) && !replacedBy(f, x.cls)), arch = archFeatures().filter(f => f.cls === x.cls && f.n0 === x.n).map(f => `${f.n} (${f.arch})`);
    if (own.length + arch.length) h += line(true, `New ${gst ? lc(x.cls) : 'class'} features`, esc([...own, ...arch].join(', '))); }
  const todo = slots.some(s => !C.feats[s.key]) || left || sp.length;
  h += `<div class="row" style="margin-top:8px"><button class="btn ${todo ? '' : 'pri'}" data-lu="save">Save</button><button class="btn" data-act="r20">Send to Roll20</button>${L < 20 ? `<button class="btn" data-lu="again">Level up again</button>` : ''}<button class="btn" data-lu="close">Close</button></div></div>`;
  return h;
}
/** Shows the panel after Level up and keeps it current while it stays on screen. Closed, replaced by a rule or left
    behind by an undo, it stays gone until the next Level up. */
function luShow(R) {
  if (!LU.open) return; const r = document.getElementById('rule'), shown = r.classList.contains('on') && r.querySelector('#luPanel');
  if (!LU.fresh && (!shown || C.level !== LU.lvl)) { LU.open = false; if (shown) r.classList.remove('on'); return; }
  LU.fresh = false; showRule(luHtml(R));
}
AFTER_RENDER.push(luShow);

document.addEventListener('click', e => {
  const b = e.target.closest('[data-lu]'); if (!b) return; const a = b.dataset.lu;
  if (a === 'again') levelUp();
  else if (a === 'close') { LU.open = false; document.getElementById('rule').classList.remove('on'); }
  else if (a === 'save') saveChar().then(() => { LU.open = false; });
  else if (a === 'feat') { tab = 'feats'; location.hash = tab; FB.slot = b.dataset.k; FB.refocus = true; render(); }
  else if (a === 'go') { tab = b.dataset.t; location.hash = tab; render(); const f = b.dataset.f && (document.querySelector(b.dataset.f) || gearReveal(b.dataset.f) || featReveal(b.dataset.f)); if (f) { f.scrollIntoView({ block: 'center' }); f.focus(); } else window.scrollTo(0, 0); }
});
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'l' || e.key === 'L') { e.preventDefault(); levelUp(); }
});
document.getElementById('bLevelUp').onclick = levelUp;
