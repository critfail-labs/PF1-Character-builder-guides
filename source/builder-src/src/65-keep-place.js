/* ---------- the page stays put when the open tab is drawn again ----------
   Every change draws the whole tab anew. When something above gets longer or shorter, or the page ends sooner, the control
   just used would jump away from the finger. paint() (70-views.js) therefore asks holdPlace() where that control is, draws,
   and calls the function it got back, which scrolls so that the same control stands in the same spot. A page that has become too
   short for that keeps some room at its end until the next drawing. Nothing is held when another tab or mode is opened.
   A control is known by its tag, id and data-* fields; if it is gone, the nearest thing around it that is still there counts. */
const HOLD = { el: null, page: '' };
for (const ev of ['pointerdown', 'click', 'focusin', 'change']) document.addEventListener(ev, e => { HOLD.el = e.target; }, true);
const holdKey = el => el.tagName + '#' + el.id + JSON.stringify(Object.entries(el.dataset).filter(([k]) => k !== 'sug')); // data-sug: a box whose list 71-suggest.js shows, set while it is in use
const sameKind = (view, el, key) => [...view.querySelectorAll(el.id ? '#' + CSS.escape(el.id) : el.tagName)].filter(x => holdKey(x) === key);
function holdPlace(view) {
  const page = tab + '|' + (PREFS.mode === 'play'), same = page === HOLD.page; HOLD.page = page;
  if (!same) { view.style.minHeight = ''; return () => {}; }
  const y = window.scrollY, marks = [], used = HOLD.el && view.contains(HOLD.el) ? HOLD.el : document.activeElement; // picked from a list that lies over the page: the box it belongs to
  for (let el = used; el && el !== view && view.contains(el); el = el.parentElement) {
    if (!el.id && !Object.keys(el.dataset).length) continue;
    const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > window.innerHeight) continue; // not on the screen: nothing to hold
    const key = holdKey(el); marks.push({ el, key, at: sameKind(view, el, key).indexOf(el), top: r.top });
  }
  const typed = document.activeElement, focus = marks[0] && typed === marks[0].el && typed.tagName === 'BUTTON'; // a text box is left alone: it would bring the keyboard back
  return () => {
    view.style.minHeight = '';
    let to = y; const hit = marks.map(m => [m, sameKind(view, m.el, m.key)[m.at]]).find(x => x[1]);
    if (hit) to = window.scrollY + hit[1].getBoundingClientRect().top - hit[0].top;
    const root = document.documentElement, room = root.scrollHeight - root.clientHeight;
    if (to > room) view.style.minHeight = Math.ceil(view.offsetHeight + to - room) + 'px';
    if (Math.abs(window.scrollY - to) >= 1) window.scrollTo({ top: to, behavior: 'instant' });
    if (focus && hit && hit[0] === marks[0]) hit[1].focus({ preventScroll: true });
  };
}
