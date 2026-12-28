/* ---------- Feats tab: the feat box of a slot ----------
   A filled box shows what its feat does in the rules panel on the right as soon as it is clicked or tabbed to.
   Typing lists the feats whose name fits, best first; an empty box lists the best feats the slot can take. The feat
   marked in the list (arrow keys or mouse) shows in the panel too. Enter or a click takes it, Escape closes the list and
   puts the old name back, and leaving the box keeps what was typed (any other name is a custom feat, 71-feat-custom.js).
   There is one list for all boxes (#featOpts); it moves into the slot in use
   (on a touch screen it lies between the box and the keyboard, 71-suggest.js). FO is page state, not part of the character. */
const FO = { box: null, rows: [], hi: 0, was: '', more: false, read: '' }; // read: the feat whose whole text stands in the list
const FO_MAX = 40;
// Up to 1100 px the rules panel lies over the page: up to 800 it would cover the boxes (there a feat is read in its line, 71-feat-list.js), above that only the open list
const FO_BESIDE = matchMedia('(min-width:801px)'), FO_WIDE = matchMedia('(min-width:1101px)');
const foKey = box => box.closest('[data-fbox]').dataset.fbox;
/** The box of a slot (70-views.js). The row or line carries the slot's key in data-fbox. */
const featBox = (s, n, path) => `<span class="fobox"><input data-fo-box data-p="${esc(path)}" value="${esc(n || '')}" role="combobox" aria-expanded="false" aria-autocomplete="list" aria-label="Feat for ${esc(s.why || 'bonus slot')}, level ${s.lvl}" placeholder="Type to search feats" autocomplete="off" spellcheck="false"${featBoxAttrs(s, n)}></span>`;

/** "Weapon Focus (longsword)" -> what to search for, and the part in brackets, which stays with the feat taken. */
function foQuery(text) {
  const t = rulesName(text).trim(), m = findFeat(t) && lc(findFeat(t).n) === lc(t) ? null : t.match(/^(.*?)\s*(\([^)]*\)?)$/);
  return m ? { q: lc(m[1]), param: /\)$/.test(m[2]) ? m[2] : '' } : { q: lc(t), param: '' };
}
/** Feats for a slot: with nothing typed, the ones it can take now that you don't have; otherwise every feat the slot
    allows whose name has all the typed words: names that start with the text first, then the order of the ratings. */
function featOptions(s, q, max = FO_MAX) {
  const have = heldFeats(s.key); // 34-feat-repeats.js
  let list = featPool(); if (s.allow) list = list.filter(f => s.allow.ok(f));
  const words = q.split(/\s+/).filter(Boolean), order = rankCmp('feat');
  if (words.length) {
    const tier = new Map(); // 0 starts with the text, 1 every typed word starts a word of the name, 2 the rest
    for (const f of list) { const n = lc(f.n); if (!words.every(w => n.includes(w))) continue; const parts = n.split(/[^a-z0-9']+/); tier.set(f, n.startsWith(q) ? 0 : words.every(w => parts.some(p => p.startsWith(w))) ? 1 : 2); }
    list = [...tier.keys()].sort((a, b) => (lc(b.n) === q) - (lc(a.n) === q) || tier.get(a) - tier.get(b) || order(a, b));
  } else list = list.sort(order);
  const rows = []; let more = false;
  for (const f of list) {
    const ck = checkFeat(f.n, s.lvl, s), held = have.get(baseName(f.n));
    if (!words.length && (held && (!held.again || held.choice) || ck.bad.length)) continue;
    if (rows.length >= max) { more = true; break; }
    rows.push({ n: f.n, f, ck, held });
  }
  return { rows, more };
}
/** One line of what a feat does: its opening words, or its benefit when the text has none. */
const foText = f => briefText(f.text, 110) || briefText(String(f.text || '').replace(/^[^]*?Benefits?:\s*/, ''), 110);
const foRow = ({ n, f, ck, held, own }, i) => {
  const cls = `fo${i === FO.hi ? ' hi' : ''}`, at = `class="${cls}" id="fo-${i}" data-fo="${i}" role="option" aria-selected="${i === FO.hi}"`;
  if (own) return `<div ${at}>Use <b>${esc(n)}</b>${f ? '' : ' as a feat of your own'}</div>`;
  const had = held ? `<span class="mut">${heldFeatText(held)}</span>` : '', st = held && !held.again ? had : ck.bad.length ? `<span class="bad">✗ ${esc(ck.bad[0])}${ck.bad.length > 1 ? ' …' : ''}</span>` : ck.check.length ? `<span class="warn">? ${esc(ck.check[0])}</span>` : '<span class="ok">✓ qualify</span>';
  return `<div ${at}>${sq(rating('feat', n))}${fitTag('feat', n)} <b>${esc(n)}</b> <span class="small">${st}${held && held.again ? ' ' + had : ''}</span>${foReads(n, f, i)}</div>`;
};
/* On a touch screen a tap takes the feat, so each line has a button that shows the whole text first, inside the list. */
const foReads = (n, f, i) => !TOUCH.matches ? `<div class="fotxt">${esc(foText(f))}</div>` : `<div class="fotxt${FO.read === n ? ' all' : ''}">${esc(FO.read === n ? ownFeatText(f).replace(/^Source [^\n]*\n+/, '').trim() : foText(f))}</div><button class="btn foread" data-fo-read="${i}" tabindex="-1">${FO.read === n ? 'Less' : 'Read it all'}</button>`;
function foDraw(typing) {
  let el = document.getElementById('featOpts');
  if (!el) { el = document.createElement('div'); el.id = 'featOpts'; el.setAttribute('role', 'listbox'); el.setAttribute('aria-label', 'Feats'); }
  if (!TOUCH.matches && el.parentNode !== FO.box.parentNode) FO.box.after(el);
  el.innerHTML = FO.rows.map(foRow).join('') + (FO.more ? '<div class="fotxt fomore">There are more: keep typing</div>' : '');
  if (TOUCH.matches) dropUnder(FO.box, el, typing); // between the box and the keyboard (71-suggest.js)
  FO.box.setAttribute('aria-expanded', 'true'); FO.box.setAttribute('aria-controls', 'featOpts');
  foMark(FO.hi);
}
/** Marks a row and shows its feat in the rules panel. */
function foMark(i) {
  FO.hi = Math.max(0, Math.min(i, FO.rows.length - 1)); const r = FO.rows[FO.hi];
  document.querySelectorAll('#featOpts .fo').forEach((x, k) => { x.classList.toggle('hi', k === FO.hi); x.setAttribute('aria-selected', k === FO.hi); });
  if (r) { FO.box.setAttribute('aria-activedescendant', 'fo-' + FO.hi); if (FO_WIDE.matches) foShow(r.n); } else FO.box.removeAttribute('aria-activedescendant');
}
const foShow = n => { if (n && FO_BESIDE.matches) showRule(featRuleHtml(n)); };
function foOpen(box, text, typing) {
  const s = slotByKey(foKey(box)); if (!s) return;
  if (FO.box !== box) { foClose(); FO.box = box; FO.was = slotFeat(s) || s.fixed || ''; }
  const { q, param } = foQuery(text), { rows, more } = featOptions(s, q), typed = text.trim();
  for (const r of rows) if (param) r.n = `${r.f.n} ${param}`;
  if (typed && !rows.some(r => lc(r.f.n) === q)) rows.push({ n: typed, f: findFeat(typed), own: true }); // a custom feat, or one the lists leave out
  Object.assign(FO, { rows, more, hi: 0, read: '' }); foDraw(typing); document.getElementById('featOpts').scrollTop = 0;
}
function foClose() {
  const el = document.getElementById('featOpts'); if (el) { if (DROP.el === el) dropEnd(); else el.remove(); }
  if (FO.box) { FO.box.setAttribute('aria-expanded', 'false'); FO.box.removeAttribute('aria-activedescendant'); }
  Object.assign(FO, { box: null, rows: [], hi: 0 });
}
function foTake(i, refocus) {
  const r = FO.rows[i], box = FO.box, key = r && foKey(box), s = r && slotByKey(key); if (!s) return;
  foClose(); box.value = r.n; // the box says the same as the slot, so leaving it changes nothing
  setSlotFeat(s, r.n); if (hasOptionTexts(r.n) && !featChosen(r.n, featPickSpec(r.n)).length) { FP.open = `${s.bonus != null ? `bonusFeats.${s.bonus}.n` : 'feats.' + s.key}|0`; FP.q = ''; } // the choice comes next (34-feat-choices.js)
  render(); foShow(r.n);
  if (refocus) refocusFeat(key);
}
const refocusFeat = k => document.querySelector(`[data-fbox="${CSS.escape(k)}"] [data-fo-box]`)?.focus();

const isFeatBox = el => !!(el && el.dataset && 'foBox' in el.dataset);
/** The box was clicked or tabbed to: what its feat does, or the best feats for an empty slot. */
function foEnter(box) { if (FO.box === box) return; if (box.value.trim()) foShow(box.value.trim()); else foOpen(box, ''); }
document.addEventListener('focusin', e => { if (isFeatBox(e.target)) foEnter(e.target); });
document.addEventListener('focusout', e => { if (e.target === FO.box) foClose(); });
document.addEventListener('input', e => { if (isFeatBox(e.target)) foOpen(e.target, e.target.value, true); });
document.addEventListener('mousedown', e => { if (e.target.closest && e.target.closest('#featOpts')) e.preventDefault(); }); // the box keeps the focus
document.addEventListener('click', e => {
  if (isFeatBox(e.target)) return foEnter(e.target); // clicked again after the list or the panel was closed
  const rd = e.target.closest && e.target.closest('[data-fo-read]');
  if (rd) { const r = FO.rows[+rd.dataset.foRead], el = document.getElementById('featOpts'), top = el.scrollTop; FO.read = FO.read === r.n ? '' : r.n; foDraw(true); el.scrollTop = top; return; }
  const o = e.target.closest && e.target.closest('[data-fo]'); if (o) foTake(+o.dataset.fo, false);
});
document.addEventListener('pointermove', e => { // not pointerover: a list that opens under a resting mouse must not change the marked row
  if (!FO.box || e.pointerType !== 'mouse') return; const o = e.target.closest && e.target.closest('[data-fo]'); if (o && +o.dataset.fo !== FO.hi) foMark(+o.dataset.fo);
});
document.addEventListener('keydown', e => {
  if (!isFeatBox(e.target) || e.altKey || e.ctrlKey || e.metaKey || e.isComposing) return; // Alt+↑ / Alt+↓ move the feat (71-feat-moves.js)
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    e.preventDefault(); if (FO.box !== e.target) { if (e.key === 'ArrowDown') foOpen(e.target, ''); return; }
    foMark(FO.hi + (e.key === 'ArrowDown' ? 1 : -1)); document.getElementById('fo-' + FO.hi)?.scrollIntoView({ block: 'nearest' });
  } else if (e.key === 'Enter' && FO.box === e.target && FO.rows.length) { e.preventDefault(); foTake(FO.hi, true); }
  else if (e.key === 'Escape' && FO.box === e.target) { e.preventDefault(); const was = FO.was; e.target.value = was; foClose(); foShow(was); }
});
AFTER_RENDER.push(() => { if (FO.box && !FO.box.isConnected) foClose(); });
