/* ---------- a start that never loses a character ----------
   At start-up the builder opens the character this browser kept. If a rule fails on it, the page must neither stay empty nor
   write another character over it:
   - openKept() opens the kept character. When that fails, the sample character opens instead, and only once that works is the
     kept one moved to its own place (HELD_LS), where nothing is ever saved over it.
   - While something is held, a window at every start says so, with buttons to try it again (a later version may open it), to
     save it as a file, and, once it was saved, to forget it.
   If not even the sample opens, the start stops with the error. template.html then shows it, with the kept character as a file. */
const HELD_LS = 'pf1-builder-held';
const heldList = () => { try { const l = JSON.parse(localStorage.getItem(HELD_LS) || '[]'); return Array.isArray(l) ? l.filter(h => h && typeof h.text === 'string') : []; } catch (e) { return []; } };
function heldSet(list) { if (list.length) putLocal(HELD_LS, JSON.stringify(list)); else localStorage.removeItem(HELD_LS); }
const HELD_SAVED = new Set(); // the texts saved as a file since the page opened

/** Opens a character from its text. When a rule fails on it, throws and leaves C and R as they were. */
function openText(text) { const was = [C, R]; try { C = readSaved(text); if (!D.classes[C.cls]) throw new Error(`this builder has no class "${C.cls}"`); renderNow(); } catch (e) { [C, R] = was; throw e; } }

/** Start-up: opens the kept character and returns it, or opens the sample character and returns null. */
function openKept() {
  if (EMBEDDED) { C = blankFor('Bard'); useClass(C.cls, C.guide); R = calc(); return null; } // over a Roll20 sheet nothing is kept here: lkBoot draws once it has read that sheet
  const text = savedText(); let error = null; SAVING = false; KEPT_TEXT = keptNow();
  if (text) try { openText(text); SAVING = true; save(); return C; } catch (e) { if (e.message === TOO_EARLY) throw e; console.error(e); error = e; }
  C = loadTemplate('Bard', 0, 0); renderNow();
  if (error) try { holdText(text, error); } catch (e) { showRule('<h3>Nothing is being saved</h3><p>Your last character could not be opened, and this browser has no room to keep it beside a new one. Until the page opens it again, nothing you do here is kept by the browser: use Save.</p>'); return null; }
  SAVING = true; save(); return null;
}
/** Moves the kept character to the held ones. Throws when there is no room, with the kept one still in its place. */
function holdText(text, error) {
  const list = heldList().filter(h => h.text !== text), key = localStorage.getItem(STORE) ? STORE : OLD_STORE;
  let name = ''; try { name = S(JSON.parse(text).name); } catch (e) { }
  localStorage.removeItem(key); // first, because the browser's space may not be enough for both
  try { heldSet([...list, { name, text, error: S(error && error.message), builder: BUILDER_VERSION, at: Date.now() }]); } catch (e) { putLocal(key, text); throw e; }
}

function heldShow(note = '') {
  const list = heldList(); if (!list.length) return popupClose('held');
  popupHtml('held', 'A character could not be opened', `<h2>${list.length > 1 ? 'Some characters' : 'A character'} could not be opened</h2>
    <p>The builder ran into a mistake of its own. Nothing is lost: the character is kept safe here until you remove it. A newer version of the builder may open it, so save it as a file too.</p>
    ${list.map((h, i) => `<div class="card"><b>${esc(h.name || 'Unnamed character')}</b> <span class="small">kept ${esc(new Date(h.at).toLocaleDateString())} by ${esc(h.builder)}</span>
      <p class="small">What went wrong: ${esc(h.error || 'unknown')}</p>
      <button class="btn" data-held="file" data-i="${i}">Save as a file</button> <button class="btn" data-held="again" data-i="${i}">Try again</button>
      ${HELD_SAVED.has(h.text) ? `<button class="btn" data-held="drop" data-i="${i}">Remove from here</button>` : ''}</div>`).join('')}
    ${note}<p><button class="btn pri" data-held="close">Go on without it</button></p>`);
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-held]'); if (!b) return; const a = b.dataset.held, list = heldList(), h = list[+b.dataset.i];
  if (a === 'close' || !h) return popupClose('held');
  if (a === 'file') { downloadFile(charFileName({ name: h.name }), h.text); HELD_SAVED.add(h.text); heldShow('<p>Saved in your Downloads.</p>'); }
  else if (a === 'drop') { heldSet(list.filter(x => x !== h)); heldShow(); }
  else if (a === 'again') {
    confirmReplace(); // "Undo replace" has what was open
    try { openText(h.text); heldSet(list.filter(x => x !== h)); popupClose('held'); } catch (err) { console.error(err); render(); heldShow(`<p>It still can't be opened: ${esc(err.message)}</p>`); }
  }
});
