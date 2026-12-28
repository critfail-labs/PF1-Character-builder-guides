/* ---------- the browser's storage ----------
   On a very busy computer Chrome now and then hands a page an empty localStorage although everything is still kept; it stays empty for
   that page as long as it is open, and what the page writes replaces what was kept. So an empty storage is not taken for a first visit
   at once: STORAGE.sure is false, putLocal() holds back what is to be written, and storageCheck() (called by zz-boot.js) asks the
   browser's database (IDB in 85-saves.js), which knows whether the builder has been here. If it has, the page starts again. */
const STORAGE = { sure: true, later: new Map() }; // later: what waits to be written
try { STORAGE.sure = localStorage.length !== 0; } catch (e) { } // a browser that allows no storage: nothing to lose
const STORAGE_TRIES = 5, STORAGE_NAME = 'pf1-empty-storage:'; // window.name outlives a new start of the page; the page's history entry is the start's own (template.html)

/** localStorage.setItem for everything: when the browser's room is used up, the kept texts (00-blocks.js) go first. Throws when it is full even then. */
function putLocal(key, value) {
  if (!STORAGE.sure) { STORAGE.later.set(key, value); return; }
  try { localStorage.setItem(key, value); } catch (e) { if (!localStorage.getItem(KEPT_LS)) throw e; localStorage.removeItem(KEPT_LS); localStorage.setItem(key, value); }
}
/** Has the builder been here? A database that never answers counts as no, or nothing would ever be saved. */
const usedBefore = () => Promise.race([IDB.get('used'), new Promise(ok => setTimeout(ok, 15000))]);
async function storageCheck() {
  const tries = window.name.startsWith(STORAGE_NAME) ? +window.name.slice(STORAGE_NAME.length) : 0;
  if (!STORAGE.sure && tries < STORAGE_TRIES && await usedBefore()) { window.name = STORAGE_NAME + (tries + 1); return setTimeout(() => location.reload(), 200 * tries); }
  if (tries) window.name = '';
  if (!STORAGE.sure) { STORAGE.sure = true; for (const [key, value] of STORAGE.later) try { putLocal(key, value); } catch (e) { } STORAGE.later.clear(); }
  if (!EMBEDDED) IDB.set('used', true);
}
