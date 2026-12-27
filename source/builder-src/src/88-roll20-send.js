// ---------- Roll20: send straight to a sheet in the open game (needs the MF1 Roll20 Helper v0.2+) ----------
// Flow (Roll20 button, official sheet, helper installed):
//   1. ask the helper for the characters the player can edit in every open Roll20 game tab (list);
//   2. the player picks one; the confirm view warns that the sheet is replaced and says where the backup goes;
//   3. "Back up and replace": the helper sends the sheet's current data (backup), the builder writes it into the
//      archive folder as "<sheet> Archived <HHMM> <DD MON YYYY>.json" (24-hour local time); only
//      when that file is written does it build the file (on that backup, so macros, buffs and extras stay, unless
//      unticked) and ask the helper to load it onto the sheet (load).
//   The tick "Save a backup of the old sheet first" (PREFS.r20NoBackup, on by default) skips only writing that file: the
//   sheet is still read, because the kept macros come from it and the helper loads the old values that way.
//   "Back up only" does step 3 without loading. The archive folder is picked once and remembered in this browser
//   (IndexedDB key 'archDir', next to the characters folder 'dir'); one click makes "Archived" inside the characters folder.
// Messages go page -> bridge-builder.js (the helper's script on this page) -> the helper's background -> the Roll20 tab.
const R2S = { games: [], pick: null, keep: true, q: '' };
const R20_HOST = window.MF1_EMBED ? window.parent : window; // inside Roll20 (89-roll20-link.js) the game page around it answers
const r20HelperHere = () => !!document.documentElement.dataset.pf1Roll20Helper;
/** Runs `f` once the helper is on the page. Chrome may put it there after the builder has started, so asking once at the start isn't enough. */
function whenR20Helper(f) {
  if (r20HelperHere()) return f();
  const seen = new MutationObserver(() => { if (r20HelperHere()) { seen.disconnect(); f(); } }); seen.observe(document.documentElement, { attributes: true, attributeFilter: ['data-pf1-roll20-helper'] });
}

/** One request to the helper. Resolves with its data, rejects with an Error (err.code 'no-tab' / 'reload' when known). */
function r20Ask(cmd, data, tab, ms = 120000) {
  return new Promise((ok, no) => {
    const id = 'q' + Math.random().toString(36).slice(2) + Date.now();
    const done = (fn, v) => { window.removeEventListener('message', on); clearTimeout(t); fn(v); };
    const on = e => {
      const m = e.data; if (e.source !== R20_HOST || !m || m.pf1h !== 'res' || m.id !== id) return;
      if (m.ok) return done(ok, m.data);
      const err = new Error(m.error || 'The Roll20 Helper could not do that.'); err.code = m.code; done(no, err);
    };
    const t = setTimeout(() => done(no, new Error('The Roll20 Helper did not answer. Reload this page and your Roll20 tab, then try again.')), ms);
    window.addEventListener('message', on);
    R20_HOST.postMessage({ pf1h: 'req', id, cmd, tab, data }, window.MF1_EMBED ? 'https://app.roll20.net' : '*');
  });
}

// ----- the archive folder for old sheets -----
const R2S_ARCH = { dir: null };
async function archiveDir(ask) {
  if (!FOLDER_OK) return null;
  if (!R2S_ARCH.dir) R2S_ARCH.dir = await IDB.get('archDir') || null;
  if (!R2S_ARCH.dir) return null;
  try {
    let p = await R2S_ARCH.dir.queryPermission({ mode: 'readwrite' });
    if (p !== 'granted' && ask) p = await R2S_ARCH.dir.requestPermission({ mode: 'readwrite' });
    return p === 'granted' ? R2S_ARCH.dir : null;
  } catch (e) { return null; }
}
async function chooseArchive() {
  const chars = await slotDir(false);
  try { R2S_ARCH.dir = await window.showDirectoryPicker({ id: 'pf1-archive', mode: 'readwrite', startIn: chars || R2S_ARCH.dir || 'documents' }); } catch (e) { return null; }
  await IDB.set('archDir', R2S_ARCH.dir); return R2S_ARCH.dir;
}
/** One click: an "Archived" folder inside the characters folder (made if missing). */
async function archiveInChars() {
  const chars = await slotDir(true); if (!chars) return null;
  try { R2S_ARCH.dir = await chars.getDirectoryHandle('Archived', { create: true }); } catch (e) { return null; }
  await IDB.set('archDir', R2S_ARCH.dir); return R2S_ARCH.dir;
}
const R2S_MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
/** "Orrin Archived 0635 21 DEC 2026.json" (local time, 24-hour). */
function archivedFileName(name, d = new Date()) {
  const p2 = n => String(n).padStart(2, '0');
  const n = String(name || 'character').replace(/[\\/:*?"<>|]+/g, '-').replace(/\s+/g, ' ').trim() || 'character';
  return `${n} Archived ${p2(d.getHours())}${p2(d.getMinutes())} ${p2(d.getDate())} ${R2S_MONTHS[d.getMonth()]} ${d.getFullYear()}.json`;
}
/** Writes the backup (never over an older one). Returns a sentence saying where; throws if it couldn't. */
async function writeArchive(dir, file, obj) {
  const text = JSON.stringify(obj, null, 1);
  if (dir) {
    let f = file;
    for (let i = 2; i < 100; i++) { try { await dir.getFileHandle(f); f = file.replace(/\.json$/, ` (${i}).json`); } catch (e) { break; } }
    const h = await dir.getFileHandle(f, { create: true }), w = await h.createWritable(); await w.write(text); await w.close();
    return `<b>${esc(f)}</b> in your <b>${esc(dir.name)}</b> folder`;
  }
  downloadFile(file, text);
  return `<b>${esc(file)}</b> in your Downloads folder`;
}
async function archiveLine() {
  if (!FOLDER_OK) return '<p class="small">Old sheets are saved to your Downloads folder (this browser can\'t save into a folder by itself).</p>';
  const saved = R2S_ARCH.dir || await IDB.get('archDir');
  if (saved) return `<p class="small">Old sheets are saved to your <b>${esc(saved.name)}</b> folder · <a href="#" data-act="r2sArch">change</a></p>`;
  const chars = await IDB.get('dir');
  return `<div class="issue"><b>Where should old sheets go?</b> Pick it once; the builder remembers it.<br>
    ${chars ? `<button class="btn pri" data-act="r2sArchChars">Use "Archived" inside ${esc(chars.name)}</button> ` : ''}<button class="btn" data-act="r2sArch">Pick a folder…</button>
    <div class="small mut">Not picked yet: the first backup asks for it${chars ? '' : ' (tip: make a folder called Archived inside your characters folder)'}.</div></div>`;
}

// ----- views -----
const r2sOther = () => `<p class="small mut"><a href="#" data-act="r20file">Just make the Roll20 file instead</a> · ${r20SheetSwitch('official').replace(/^<p class="small">|<\/p>$/g, '')}</p>`;
function r2sBusy(text) { showRule(`<h3>Send to Roll20</h3><p>${text}</p>`); }

async function r20SendStart() {
  r2sBusy('Looking for your Roll20 game…');
  try { R2S.games = await r20Ask('list', null, undefined, 40000); }
  catch (e) {
    return showRule(`<h3>Send to Roll20</h3><div class="issue">${esc(e.message)}</div>
      ${e.code === 'no-tab' ? '<p class="small">Open <b>app.roll20.net</b>, launch your game and wait until the map shows. Keep that tab open.</p>' : ''}
      <p><button class="btn pri" data-act="r2sFresh">Try again</button></p>${r2sOther()}`);
  }
  r2sList();
}
async function r2sList() {
  const me = lc(C.name || ''), all = R2S.games.flatMap(g => g.characters.map(c => ({ ...c, tab: g.tab, game: g.game })));
  const q = lc(R2S.q), shown = all.filter(c => !q || lc(c.name).includes(q))
    .sort((a, b) => (lc(b.name) === me) - (lc(a.name) === me) || a.name.localeCompare(b.name));
  const many = R2S.games.length > 1;
  const rows = shown.map(c => `<tr><td><a href="#" data-act="r2sPick" data-tab="${c.tab}" data-id="${esc(c.id)}"><b>${esc(c.name)}</b></a>${lc(c.name) === me && me ? ' <span class="pill">same name</span>' : ''}${many ? `<div class="small mut">${esc(c.game)}</div>` : ''}</td></tr>`).join('');
  showRule(`<h3>Send ${esc(C.name || 'this character')} to Roll20</h3>
    <p class="small">Pick the sheet to replace${many ? '' : ` in <b>${esc(R2S.games[0].game)}</b>`}. These are the characters you can edit${R2S.games.some(g => g.gm) ? ' (as GM, that is every character)' : ''}.</p>
    ${all.length > 6 ? `<input id="r2sq" placeholder="Filter sheets (Enter picks the first)" style="width:100%" autocomplete="off" value="${esc(R2S.q)}">` : ''}
    ${rows ? `<table class="tbl" id="r2sTable"><tbody>${rows}</tbody></table>` : `<div class="issue">${all.length ? 'No sheet matches that filter.' : 'You can\'t edit any character in this game yet. Make a new character in Roll20 (Journal > + Add > Character) and ask your GM to set "Can Be Edited &amp; Controlled By" to you, then click Try again.'}</div>`}
    <p><button class="btn" data-act="r2sFresh">Refresh the list</button></p>
    ${await archiveLine()}${r2sOther()}`);
  const f = document.getElementById('r2sq'); if (f) { f.focus(); f.setSelectionRange(f.value.length, f.value.length); }
}
async function r2sConfirm() {
  const p = R2S.pick, other = C.name && lc(p.name) !== lc(C.name), save = !PREFS.r20NoBackup;
  showRule(`<h3>Replace "${esc(p.name)}"?</h3>
    <p>Everything on the Roll20 sheet <b>${esc(p.name)}</b> is replaced with <b>${esc(C.name || 'this character')}</b> from the builder. Who controls it stays.${C.art ? ' Your Story tab picture and token go on too.' : ' The picture and token stay.'}</p>
    ${other ? `<div class="issue bad"><b>Careful:</b> that sheet is called "${esc(p.name)}", not "${esc(C.name)}". Make sure it's the right one.</div>` : ''}
    <p class="small"><label><input type="checkbox" id="r2sOld" ${save ? 'checked' : ''}> Save a backup of the old sheet first</label></p>
    ${save ? `<p class="small">It is saved as <b>${esc(archivedFileName(p.name))}</b>. To undo, load that file with the helper's <b>Load builder file</b>.</p>
    ${await archiveLine()}` : '<div class="issue bad"><b>No backup:</b> the old sheet can\'t be brought back.</div>'}
    <p class="small"><label><input type="checkbox" id="r2sKeep" ${R2S.keep ? 'checked' : ''}> Keep that sheet's macros, buffs and other extras (the builder replaces only what it fills in)</label></p>
    <p><button class="btn pri" data-act="r2sGo" id="r2sGo">${save ? 'Back up and replace' : 'Replace without a backup'}</button> <button class="btn" data-act="r2sBackup">Back up only</button> <button class="btn" data-act="r2sList">Back</button></p>`);
  document.getElementById('r2sGo')?.focus();
}

/** Backs up the picked sheet (unless save is off); then, if load, puts this character on it. */
async function r2sRun(load, save = true) {
  const p = R2S.pick;
  // Ask for the folder first, while this click still lets the browser show its prompt.
  let dir = save ? await archiveDir(true) : null;
  if (save && !dir && FOLDER_OK && !(await IDB.get('archDir'))) dir = await chooseArchive();
  r2sBusy(`Getting the current sheet of <b>${esc(p.name)}</b> from Roll20…`);
  let bk, where = '';
  try { bk = await r20Ask('backup', { id: p.id }, p.tab); }
  catch (e) { return showRule(`<h3>Could not ${save ? 'back up' : 'read'} ${esc(p.name)}</h3><div class="issue">${esc(e.message)}</div><p class="small">Nothing was changed.</p><p><button class="btn" data-act="r2sList">Back</button></p>`); }
  if (save) try { where = await writeArchive(dir, archivedFileName(p.name), bk.snapshot); }
  catch (e) { return showRule(`<h3>Could not save the backup</h3><div class="issue">${esc(e.message)}</div><p class="small">Nothing was changed on Roll20.</p><p><button class="btn" data-act="r2sArch">Pick another folder…</button> <button class="btn" data-act="r2sList">Back</button></p>`); }
  if (!load) return showRule(`<h3>Backed up ${esc(p.name)}</h3><p>Saved ${where} (${bk.snapshot.character.attribs.length} values). Nothing on Roll20 changed.</p><p><button class="btn" data-act="r2sList">Back to the sheet list</button></p>`);
  r2sBusy(`${where ? `Backup saved: ${where}.<br>` : ''}Replacing the sheet of <b>${esc(p.name)}</b>…`);
  let doc, r;
  try { doc = await storyAddArt(r20OfficialDoc(R, R2S.keep ? bk.snapshot : null)); } // + picture and token (74-story.js)
  catch (e) { return showRule(`<h3>Could not make the Roll20 sheet</h3><div class="issue">${esc(e.message)}</div><p class="small">Nothing was changed on Roll20.${where ? ` Backup: ${where}.` : ''}</p>`); }
  try { r = await r20Ask('load', { id: p.id, doc }, p.tab, 180000); }
  catch (e) { return showRule(`<h3>Something went wrong</h3><div class="issue">${esc(e.message)}</div><p class="small">${where ? `Your backup is ${where}. To put the old sheet back, use the helper's <b>Load builder file</b> with it.` : 'No backup was saved. Reload the Roll20 tab (F5) and send again.'}</p><p><button class="btn" data-act="r2sList">Back</button></p>`); }
  showRule(`<h3>${r.missing ? 'Almost done' : 'Sent to Roll20 ✓'}</h3>
    ${r.missing ? `<div class="issue bad">${r.missing} of ${r.written} values did not save. Reload the Roll20 tab (F5), then send again.</div>` : `<p>${r.written} values written to <b>${esc(p.name)}</b>.</p>`}
    ${await storyArtNote(r)}<p class="small">${where ? `Backup of the old sheet: ${where}.` : 'No backup of the old sheet was saved.'}</p>
    <ol class="small"><li>In Roll20, close the character sheet if it's open, then open it again.</li><li>On its <b>Configuration</b> tab, click <b>RECALC</b> so Roll20 redoes its own totals.</li></ol>
    <p><button class="btn" data-act="r2sList">Send to another sheet</button></p>`);
}

document.addEventListener('click', async e => {
  const t = e.target.closest('[data-act^="r2s"]'); if (!t) return; e.preventDefault();
  const act = t.dataset.act;
  if (act === 'r2sFresh') return r20SendStart();
  if (act === 'r2sList') return R2S.games.length ? r2sList() : r20SendStart();
  if (act === 'r2sPick') { const g = R2S.games.find(g => g.tab === +t.dataset.tab); R2S.pick = { ...(g.characters.find(c => c.id === t.dataset.id)), tab: g.tab, game: g.game }; return r2sConfirm(); }
  if (act === 'r2sArch' || act === 'r2sArchChars') { const d = act === 'r2sArch' ? await chooseArchive() : await archiveInChars(); if (!d) return; return R2S.pick && document.getElementById('r2sGo') ? r2sConfirm() : r2sList(); }
  if (act === 'r2sGo' || act === 'r2sBackup') { R2S.keep = document.getElementById('r2sKeep')?.checked !== false; return act === 'r2sGo' ? r2sRun(true, !PREFS.r20NoBackup) : r2sRun(false); }
});
document.addEventListener('change', e => { if (e.target.id !== 'r2sOld') return;
  R2S.keep = document.getElementById('r2sKeep')?.checked !== false; PREFS.r20NoBackup = !e.target.checked; savePrefs(); r2sConfirm(); });
document.addEventListener('input', e => { if (e.target.id !== 'r2sq') return; R2S.q = e.target.value; r2sList(); });
document.addEventListener('keydown', e => {
  if (e.target.id !== 'r2sq' || e.key !== 'Enter') return; e.preventDefault();
  document.querySelector('#r2sTable [data-act="r2sPick"]')?.click();
});
