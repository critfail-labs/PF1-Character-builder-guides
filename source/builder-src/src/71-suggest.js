/* ---------- Touch screens: the list of suggestions under a text box ----------
   A phone draws the browser's own list for <input list="..."> wherever it likes: above or below the box, over most of the
   page, over the keyboard, sometimes see-through, and a page can't change that. So on a touch screen the builder shows the
   list itself, for every box with a list attribute: solid, and always between the box and the keyboard. With a mouse the
   browser's own list stays. A view needs to do nothing for this: it writes list="..." and its <datalist> as usual.

   Two parts:
   - DROP places a list under its box (dropUnder, dropEnd). The feat box (71-feat-box.js) uses it for its own list too.
   - SUG fills the list from the <datalist> and writes the pick into the box, with the same events the browser would send. */
const TOUCH = matchMedia('(pointer:coarse)');

const DROP_ROOM = 270;    // px a list should have; with less, the page moves the box up to the top of the screen
const DROP_KEYS_MS = 450; // how long a keyboard may take to come up after a tap
/** box, el: the open list and its box. tall: the height without a keyboard, per screen width. pad: the element that got room
    at its end, so that a box at the end of the page can move up as well. */
const DROP = { box: null, el: null, tall: {}, wait: 0, settle: 0, pad: null };
const dropView = () => { const v = window.visualViewport; return v ? { top: v.offsetTop, left: v.offsetLeft, w: v.width, h: v.height } : { top: 0, left: 0, w: innerWidth, h: innerHeight }; };
const dropTall = v => DROP.tall[Math.round(v.w)] = Math.max(v.h, DROP.tall[Math.round(v.w)] || 0);
const keysUp = () => { const v = dropView(); return v.h < dropTall(v) * .8; };
dropTall(dropView());

/** Shows el right under box. `typing`: the keyboard is up already; after a tap the list waits for it, so it is drawn once, in its place. */
function dropUnder(box, el, typing) {
  const same = DROP.el === el && DROP.box === box && el.isConnected;
  if (DROP.el && DROP.el !== el) DROP.el.remove();
  DROP.box = box; DROP.el = el; el.classList.add('drop'); if (el.parentNode !== document.body) document.body.appendChild(el);
  if (typing || keysUp()) dropShow();
  else if (!same) { el.classList.add('later'); clearTimeout(DROP.wait); DROP.wait = setTimeout(dropShow, DROP_KEYS_MS); }
}
function dropShow() { clearTimeout(DROP.wait); if (!DROP.el) return; DROP.el.classList.remove('later'); dropFit(true); }
function dropEnd() {
  clearTimeout(DROP.wait); clearTimeout(DROP.settle); if (DROP.el) DROP.el.remove(); DROP.box = DROP.el = null;
  setTimeout(() => { if (!DROP.el) dropPad(null); }, 400); // not at once: the button being tapped must not move away under the finger
}
function dropPad(el, px) { if (DROP.pad && DROP.pad !== el) DROP.pad.style.paddingBottom = ''; DROP.pad = el; if (el) el.style.paddingBottom = px + 'px'; }

/** What scrolls the box: a panel or pop-up lying over the page, or the page. */
function dropScroller(box) {
  for (let e = box.parentElement; e && e !== document.body; e = e.parentElement) { const s = getComputedStyle(e); if (s.position === 'fixed' && /auto|scroll/.test(s.overflowY)) return e; }
  return document.scrollingElement;
}
/** Where the part of the screen starts in which the box can be seen: below the bars that stay at the top. */
function dropCeiling(scroller, v) {
  if (scroller !== document.scrollingElement) return Math.max(v.top, scroller.getBoundingClientRect().top);
  return Math.max(v.top, ...[...document.querySelectorAll('body>header,body>nav,#embedViews')].filter(e => getComputedStyle(e).position === 'sticky').map(e => e.getBoundingClientRect().bottom));
}
/** Puts the open list between its box and the keyboard. move: the page may scroll to make room (not while the player scrolls). */
function dropFit(move) {
  const { box, el } = DROP; if (!el || el.classList.contains('later')) return;
  if (!box.isConnected) return dropEnd();
  const v = dropView(), end = v.top + v.h, sc = dropScroller(box), top = dropCeiling(sc, v); let b = box.getBoundingClientRect();
  if (move && (end - b.bottom < DROP_ROOM || b.top < top)) {
    const by = b.top - top - 8, left = sc.scrollHeight - sc.clientHeight - sc.scrollTop;
    if (by > left) { const p = sc === document.scrollingElement ? document.body : sc, had = DROP.pad === p ? parseFloat(p.style.paddingBottom) || 0 : parseFloat(getComputedStyle(p).paddingBottom) || 0; dropPad(p, Math.ceil(had + by - left)); }
    sc.scrollBy({ top: by, behavior: 'instant' }); b = box.getBoundingClientRect();
  }
  const room = end - b.bottom - 6, wide = v.w > 600, w = wide ? Math.min(440, v.w - 16) : v.w - 16, x = wide ? Math.max(v.left + 8, Math.min(b.left, v.left + v.w - w - 8)) : v.left + 8;
  const st = el.style; st.visibility = b.bottom < top || room < 40 ? 'hidden' : ''; // the box was scrolled away
  st.width = w + 'px'; st.maxHeight = Math.max(0, Math.min(room, 420)) + 'px'; st.left = st.top = '0px';
  const o = el.getBoundingClientRect(); st.left = x - o.left + 'px'; st.top = b.bottom + 2 - o.top + 'px';
}
// The keyboard comes up or goes, or the phone is turned. The browser may scroll the box into view by itself just after, so look once more.
function dropResized() { dropTall(dropView()); if (!DROP.el) return; dropShow(); clearTimeout(DROP.settle); DROP.settle = setTimeout(() => dropFit(true), 300); }
(window.visualViewport || window).addEventListener('resize', dropResized);
if (window.visualViewport) visualViewport.addEventListener('scroll', () => dropFit());
document.addEventListener('scroll', e => { if (DROP.el && e.target !== DROP.el) dropFit(); }, { capture: true, passive: true });
AFTER_RENDER.push(() => { if (DROP.el) dropFit(); });

/* ---------- The list itself ---------- */
const SUG = { box: null, rows: [], hi: -1, quiet: false, read: new WeakMap() };
const SUG_MAX = 60;
const sugId = el => el && el.tagName === 'INPUT' ? el.getAttribute('list') || el.dataset.sug : null;
/** Takes the list away from the browser. A redraw may give the box its attribute back, so this runs at every use. */
function sugTake(box) {
  const id = sugId(box); if (!id) return;
  box.dataset.sug = id; box.removeAttribute('list'); box.autocomplete = 'off'; box.setAttribute('role', 'combobox'); box.setAttribute('aria-autocomplete', 'list');
}
/** The entries of a <datalist>, read once for as long as it stays the same. */
function sugEntries(id) {
  fillList(id); const el = document.getElementById(id); if (!el) return [];
  const old = SUG.read.get(el), first = el.firstElementChild, n = el.childElementCount; if (old && old.first === first && old.n === n) return old.all;
  const all = [...el.querySelectorAll('option')].map(o => { const v = o.value, label = (o.getAttribute('label') || o.textContent).trim(); return { v, label: label === v ? '' : label, l: lc(v), all: lc(v + ' ' + label) }; });
  SUG.read.set(el, { first, n, all }); return all;
}
/** Entries with all the typed words: names that start with the text first, then names in which each typed word starts a word,
    then the rest; within each in the order of the list (best rated first where it has ratings). */
function sugMatch(all, text) {
  const q = lc(text.trim()), words = q.split(/\s+/).filter(Boolean); if (!words.length) return all;
  const tier = [[], [], []];
  for (const o of all) if (words.every(w => o.all.includes(w))) { const parts = o.l.split(/[^a-z0-9'+]+/); tier[o.l.startsWith(q) ? 0 : words.every(w => parts.some(p => p.startsWith(w))) ? 1 : 2].push(o); }
  return tier.flat();
}
function sugOpen(box, typing) {
  const found = sugMatch(sugEntries(sugId(box)), box.value);
  if (!found.length || (found.length === 1 && found[0].v === box.value)) return sugClose();
  let el = document.getElementById('sugOpts');
  if (!el) { el = document.createElement('div'); el.id = 'sugOpts'; el.setAttribute('role', 'listbox'); el.setAttribute('aria-label', 'Suggestions'); }
  SUG.box = box; SUG.rows = found.slice(0, SUG_MAX); SUG.hi = -1;
  el.innerHTML = SUG.rows.map((o, i) => `<div class="fo" id="sug-${i}" data-sug-i="${i}" role="option" aria-selected="false"><b>${esc(o.v)}</b>${o.label ? ` <span class="small mut">${esc(o.label)}</span>` : ''}</div>`).join('') + (found.length > SUG_MAX ? '<div class="fotxt fomore">There are more: keep typing</div>' : '');
  dropUnder(box, el, typing); el.scrollTop = 0; box.setAttribute('aria-expanded', 'true'); box.setAttribute('aria-controls', 'sugOpts');
}
function sugClose() {
  if (!SUG.box) return; SUG.box.setAttribute('aria-expanded', 'false'); SUG.box.removeAttribute('aria-activedescendant');
  Object.assign(SUG, { box: null, rows: [], hi: -1 }); if (DROP.el && DROP.el.id === 'sugOpts') dropEnd();
}
function sugPick(i) {
  const o = SUG.rows[i], box = SUG.box; if (!o) return;
  sugClose(); box.value = o.v; SUG.quiet = true;
  try { for (const type of ['input', 'change']) box.dispatchEvent(new Event(type, { bubbles: true })); } finally { SUG.quiet = false; }
}
function sugMark(i) {
  SUG.hi = Math.max(0, Math.min(i, SUG.rows.length - 1));
  document.querySelectorAll('#sugOpts .fo').forEach((x, k) => { x.classList.toggle('hi', k === SUG.hi); x.setAttribute('aria-selected', k === SUG.hi); });
  SUG.box.setAttribute('aria-activedescendant', 'sug-' + SUG.hi); document.getElementById('sug-' + SUG.hi)?.scrollIntoView({ block: 'nearest' });
}
for (const ev of ['pointerdown', 'focusin']) document.addEventListener(ev, e => { if (TOUCH.matches) sugTake(e.target); }, true);
document.addEventListener('input', e => { if (!TOUCH.matches || SUG.quiet || !sugId(e.target)) return; sugTake(e.target); sugOpen(e.target, true); });
document.addEventListener('focusout', e => { if (e.target === SUG.box) sugClose(); });
document.addEventListener('mousedown', e => { if (e.target.closest && e.target.closest('#sugOpts')) e.preventDefault(); }); // the box keeps the focus
document.addEventListener('click', e => {
  if (!TOUCH.matches || !e.target.closest) return;
  const o = e.target.closest('[data-sug-i]'); if (o) return sugPick(+o.dataset.sugI);
  if (sugId(e.target) && e.target !== SUG.box && !e.target.value.trim()) sugOpen(e.target); // an empty box offers the whole list at a tap; a filled one when its text is changed
});
document.addEventListener('keydown', e => { // a keyboard connected to a tablet
  if (!SUG.box || e.target !== SUG.box || e.isComposing) return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); sugMark(SUG.hi + (e.key === 'ArrowDown' ? 1 : -1)); }
  else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); sugClose(); }
  else if (e.key === 'Enter') { if (SUG.hi < 0) return sugClose(); e.preventDefault(); e.stopPropagation(); sugPick(SUG.hi); }
}, true);
