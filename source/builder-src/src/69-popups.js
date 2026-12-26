/* Pop-up windows: one way to open and close them all. Used by the welcome panel (85-saves.js), search (97-search.js),
   compare (95-compare.js), the one-page summary (96-one-page.js) and the build guides (53-build-guides.js).
   A pop-up is a dimmed layer over the whole window (.pop) with the window itself in it (.pop-in). It closes with a click
   on the dimmed part, with Esc, or with its own button (popupClose). A new pop-up gets all of this from popupHtml().
   Nothing typed may live only in a pop-up: a click beside it must never lose work. Forms belong on a tab or in the side panel. */
const POPS = { open: [], down: null };
const popEl = p => typeof p === 'string' ? document.getElementById(p) : p;
/** Fills the pop-up `id` (made on first use) with html and opens it. Returns its layer. */
function popupHtml(id, label, html) {
  let el = popEl(id);
  if (!el) { el = Object.assign(document.createElement('div'), { id, className: 'pop', hidden: true, innerHTML: '<div class="pop-in" tabindex="-1"></div>' }); el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', label); document.body.appendChild(el); }
  el.firstElementChild.innerHTML = html; popupShow(el, el.firstElementChild); return el;
}
/** Opens a layer on top of any other and moves the focus into it. Showing an open one again keeps its place and focus. */
function popupShow(p, focus) {
  const el = popEl(p); if (!el || !el.hidden) return;
  POPS.open = POPS.open.filter(x => x.el !== el && popIsOpen(x.el)); POPS.open.push({ el, from: document.activeElement });
  document.body.appendChild(el); el.hidden = false; el.scrollTop = 0; focus?.focus({ preventScroll: true });
}
const popIsOpen = el => el.isConnected && !el.hidden;
/** Closes a layer; the focus goes back to where it was, unless the caller moves on to something else (back = false). */
function popupClose(p, back = true) {
  const el = popEl(p); if (!el || el.hidden) return;
  const was = POPS.open.find(x => x.el === el); POPS.open = POPS.open.filter(x => x !== was); el.hidden = true;
  if (back && was?.from?.isConnected) was.from.focus({ preventScroll: true });
}
// Only a press that starts and ends on the dimmed part counts: selecting text and letting go beside the window doesn't close it.
document.addEventListener('pointerdown', e => { POPS.down = e.target; }, true);
document.addEventListener('click', e => { const el = e.target; if (el === POPS.down && el.classList?.contains('pop') && e.clientX < el.clientWidth) popupClose(el); });
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape' || e.defaultPrevented) return;
  const top = POPS.open.filter(x => popIsOpen(x.el)).pop(); if (top) { e.preventDefault(); e.stopImmediatePropagation(); popupClose(top.el); }
});
