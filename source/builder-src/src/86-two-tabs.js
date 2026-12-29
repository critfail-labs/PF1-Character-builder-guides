/* ---------- the builder open in two tabs ----------
   The browser keeps one open character for all tabs of the builder. A tab that finds another character there than the one it
   last read or wrote (KEPT_TEXT, 10-model.js) doesn't write over it: otherTabSaved() stops the saving, and a bar asks which of
   the two to go on with. Neither is lost: the tab that is asked still has its own, and "Undo replace" brings back the one not
   chosen. A copy inside Roll20 keeps nothing here and takes no part. */
const TABS = { waiting: false, asked: '' }; // asked: this tab's character when the question came up
const keptNow = () => { try { return localStorage.getItem(STORE); } catch (e) { return null; } };

/** May this tab not write `text` now, because another one saved something else since? Asked by save(). */
function otherTabSaved(text) {
  if (EMBEDDED || !STORAGE.sure) return false;
  const now = keptNow(); if (now == null || now === KEPT_TEXT || now === text) { if (TABS.waiting) tabsDone(); return false; }
  if (!TABS.waiting) { Object.assign(TABS, { waiting: true, asked: KEPT_TEXT || text }); tabsPaint(); }
  return true;
}
function tabsDone() { TABS.waiting = false; tabsPaint(); }
function tabsPaint() {
  const el = document.getElementById('tabsBar'); el.hidden = !TABS.waiting; if (el.hidden) return;
  let other = {}; try { other = JSON.parse(keptNow()) || {}; } catch (e) { }
  const who = c => `<b>${esc(c.name || 'Unnamed character')}</b> (${esc(charSummary(JSON.parse(JSON.stringify(c))))})`;
  el.innerHTML = `<p><b>The builder is open in another tab, which has saved since.</b> Until you choose, changes in this tab are not kept by the browser.</p>
    <p class="small">Saved there: ${who(other)}. Here: ${who(C)}.</p>
    <div class="row"><button class="btn pri" data-tabs="mine">Go on with this tab's character</button><button class="btn" data-tabs="other">Open the other one here</button></div>`;
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-tabs]'); if (!b) return; const other = keptNow(), undo = text => { PREV = text; document.getElementById('bUndo').hidden = false; };
  if (b.dataset.tabs === 'mine') { KEPT_TEXT = other; if (other) undo(other); tabsDone(); render(); return; } // KEPT_TEXT: seen, so save() may write again
  const mine = JSON.stringify(C); KEPT_TEXT = other;
  try { openText(other); undo(mine); tabsDone(); render(); } catch (err) { console.error(err); render(); showRule(`<h3>Could not open it</h3><p>${esc(err.message)}</p>`); }
});
window.addEventListener('storage', e => { if (e.key === STORE && e.newValue && SAVING && R) { otherTabSaved(JSON.stringify(C)); if (TABS.waiting) tabsPaint(); } });
window.addEventListener('beforeunload', e => { if (TABS.waiting && JSON.stringify(C) !== TABS.asked) e.preventDefault(); }); // what was changed here since would go with the tab
