/* ---------- Saved characters (one JSON file per character) ----------
   Chrome and Edge can link the page to one folder on the computer (File System Access API). Save then writes
   "<character name>.json" into that folder and Open lists every character in it. The link is kept in this
   browser (IndexedDB), so next time the page only asks to allow the folder again with one click.
   Other browsers (Firefox, Safari) can't write to a folder: Save downloads the file and Open uses a file picker.
   A friend's file opens the same way (Open > Open a file, or drag it onto the page). */
const SLOTS = { dir: null, list: null, last: '', lastAt: 0 };
const FOLDER_OK = typeof window.showDirectoryPicker === 'function';
const IDB = {
  db: null,
  open() { return this.db || (this.db = new Promise((ok, no) => { const r = indexedDB.open('pf1-builder', 1); r.onupgradeneeded = () => r.result.createObjectStore('kv'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); })); },
  async get(k) { try { const db = await this.open(); return await new Promise(ok => { const q = db.transaction('kv').objectStore('kv').get(k); q.onsuccess = () => ok(q.result); q.onerror = () => ok(undefined); }); } catch (e) { return undefined; } },
  async set(k, v) { try { const db = await this.open(); await new Promise(ok => { const t = db.transaction('kv', 'readwrite'); t.objectStore('kv').put(v, k); t.oncomplete = ok; t.onerror = ok; }); } catch (e) { } }
};
const charFileName = c => ((c.name || lc(c.cls) || 'character').replace(/[^\w\- ']+/g, '').trim().replace(/\s+/g, ' ') || 'character') + '.json';
const charSummary = c => { try { return withChar(Object.assign(blank(), c), () => classSummary()); } catch (e) { return c.cls || ''; } };

/** The linked folder, or null. ask = true may show the browser's "allow" prompt (needs a click). */
async function slotDir(ask) {
  if (!FOLDER_OK) return null;
  if (!SLOTS.dir) SLOTS.dir = await IDB.get('dir') || null;
  if (!SLOTS.dir) return null;
  try {
    let p = await SLOTS.dir.queryPermission({ mode: 'readwrite' });
    if (p !== 'granted' && ask) p = await SLOTS.dir.requestPermission({ mode: 'readwrite' });
    return p === 'granted' ? SLOTS.dir : null;
  } catch (e) { return null; }
}
async function chooseFolder() {
  try { SLOTS.dir = await window.showDirectoryPicker({ id: 'pf1-characters', mode: 'readwrite', startIn: 'documents' }); } catch (e) { return null; } // cancelled
  await IDB.set('dir', SLOTS.dir); SLOTS.list = null; return SLOTS.dir;
}
/** Characters in the folder: [{ file, name, summary, level, at }], newest first. Files that aren't builder saves are skipped. */
async function listSlots(dir) {
  const out = [];
  for await (const [file, h] of dir.entries()) {
    if (h.kind !== 'file' || !/\.json$/i.test(file)) continue;
    try { const f = await h.getFile(); const j = JSON.parse(await f.text()); if (j.schema !== 'pf1-builder/1') continue; out.push({ file, name: j.name || file, summary: charSummary(j), at: f.lastModified }); } catch (e) { }
  }
  return SLOTS.list = out.sort((a, b) => b.at - a.at);
}
async function saveChar() {
  const file = charFileName(C), text = exportText();
  let dir = await slotDir(true);
  if (!dir && FOLDER_OK && !(await IDB.get('dir'))) dir = await chooseFolder();
  if (dir) {
    try { const h = await dir.getFileHandle(file, { create: true }); const w = await h.createWritable(); await w.write(text); await w.close(); }
    catch (e) { showRule(`<h3>Could not save</h3><p>${esc(e.message)}</p>`); return; }
    SLOTS.last = file; SLOTS.lastAt = Date.now(); SLOTS.list = null; savedNote(`Saved <b>${esc(file)}</b> in your characters folder (${esc(dir.name)}).`);
    return;
  }
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'application/json' })); a.download = file; document.body.appendChild(a); a.click(); a.remove();
  SLOTS.last = file; SLOTS.lastAt = Date.now();
  savedNote(`Downloaded <b>${esc(file)}</b>.${FOLDER_OK ? '' : ' This browser can\'t save into a folder by itself, so move the file into your characters folder. Chrome or Edge can save there directly.'}`);
}
function savedNote(html) { const b = document.getElementById('bSave'); if (b) { b.textContent = 'Saved ✓'; setTimeout(() => { b.textContent = 'Save'; }, 1800); } showRule('<h3>Saved</h3><p>' + html + '</p>'); }
/** Loads a character object (from a file, the folder or a friend). */
function openCharJson(j, from) {
  if (j.schema !== 'pf1-builder/1') throw new Error('This file is not a character saved by the builder.');
  delete j.computed; delete j.exported; delete j.builder;
  confirmReplace(); C = Object.assign(blank(), j); ensureLevels(C); if (!D.classes[C.cls]) C.cls = CLASSES[0];
  SLOTS.last = from || ''; hideStartBar(); tab = 'start'; render();
}
async function openSlot(file) {
  const dir = await slotDir(true); if (!dir) return openPanel();
  try { const f = await (await dir.getFileHandle(file)).getFile(); openCharJson(JSON.parse(await f.text()), file); }
  catch (e) { showRule(`<h3>Could not open ${esc(file)}</h3><p>${esc(e.message)}</p>`); }
}
/** The Open panel: characters in the linked folder plus "Open a file" for anything else. */
async function openPanel(ask) {
  const dir = await slotDir(ask);
  const fileBtn = `<label class="btn">Open a file…<input type="file" data-act-file="open" accept=".json,application/json" hidden></label>`;
  let h = '<h3>Open a character</h3>';
  if (!FOLDER_OK) h += `<p class="small">This browser can't link a folder. Pick a character file instead (a friend's file works too, or drag it onto the page). Chrome or Edge can list a whole characters folder.</p><p>${fileBtn}</p>`;
  else if (!dir) {
    const linked = await IDB.get('dir');
    h += linked ? `<p>Your characters folder is <b>${esc(linked.name)}</b>. The browser needs your OK to read it again.</p><p><button class="btn" data-act="slotAllow">Allow folder</button> ${fileBtn}</p>`
      : `<p class="small">Pick a folder on your computer to keep characters in. Each character is saved there as its own file, and this list shows them all. A friend's character file can go in the same folder, or open it directly.</p><p><button class="btn" data-act="slotFolder">Choose characters folder</button> ${fileBtn}</p>`;
  } else {
    const L = SLOTS.list || await listSlots(dir);
    h += `<p class="small">Folder <b>${esc(dir.name)}</b> · <a href="#" data-act="slotFolder">change</a> · <a href="#" data-act="slotRefresh">refresh</a></p>`;
    h += L.length ? `<input id="slotq" placeholder="Filter characters" style="width:100%" autocomplete="off"><table class="tbl" id="slotTable"><tbody>${L.map(s => `<tr><td><a href="#" data-act="slotOpen" data-file="${esc(s.file)}"><b>${esc(s.name)}</b></a><div class="small mut">${esc(s.summary)}</div></td><td class="small mut">${new Date(s.at).toLocaleDateString()}</td></tr>`).join('')}</tbody></table>`
      : '<p class="small">No characters saved here yet. Use Save to put the current one here.</p>';
    h += `<p>${fileBtn}</p>`;
  }
  showRule(h); setTimeout(() => document.getElementById('slotq')?.focus(), 0);
}
/* Opening the page with a character from last time: a welcome panel asks whether to keep going, start blank or
   open another. Enter keeps going, N starts blank, O opens; Esc or a click outside keeps going. The last character
   is already loaded under the panel, so closing it loses nothing. */
function showStartBar(c) {
  const el = document.getElementById('startBar'); if (!el) return;
  el.innerHTML = `<div class="wel"><h2 id="welT">Welcome back</h2><div class="who">${esc(c.name || 'Your character')}</div><div class="what">${esc(charSummary(c))}</div>
    <div class="acts"><button class="btn pri" data-act="sbKeep">Keep going with this character <kbd>Enter</kbd></button>
    <button class="btn" data-act="sbBlank">Start a new character <kbd>N</kbd></button>
    <button class="btn" data-act="sbOpen">Open a saved character… <kbd>O</kbd></button></div></div>`;
  el.hidden = false; setTimeout(() => el.querySelector('button')?.focus({ preventScroll: true }), 0);
}
document.addEventListener('click', e => { if (e.target.id === 'startBar') hideStartBar(); });
document.addEventListener('keydown', e => {
  const el = document.getElementById('startBar'); if (!el || el.hidden || e.ctrlKey || e.metaKey || e.altKey) return;
  const k = e.key.toLowerCase(); const act = k === 'n' ? 'sbBlank' : k === 'o' ? 'sbOpen' : null;
  if (act) { e.preventDefault(); e.stopImmediatePropagation(); el.querySelector(`[data-act="${act}"]`).click(); }
}, true);
function hideStartBar() { const el = document.getElementById('startBar'); if (el) el.hidden = true; }
document.addEventListener('click', async e => {
  const t = e.target.closest('[data-act]'); if (!t || !/^(slot|sb)/.test(t.dataset.act)) return;
  e.preventDefault(); const a = t.dataset.act;
  if (a === 'sbKeep') hideStartBar();
  else if (a === 'sbBlank') { hideStartBar(); confirmReplace(); C = blankFor(C.cls); tab = 'start'; render(); }
  else if (a === 'sbOpen') { hideStartBar(); openPanel(true); }
  else if (a === 'slotFolder') { if (await chooseFolder()) openPanel(); }
  else if (a === 'slotAllow') openPanel(true);
  else if (a === 'slotRefresh') { SLOTS.list = null; openPanel(); }
  else if (a === 'slotOpen') openSlot(t.dataset.file);
});
document.addEventListener('input', e => { if (e.target.id === 'slotq') filterRows('#slotTable', e.target.value); });
document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && !e.altKey && (e.key === 's' || e.key === 'S')) { e.preventDefault(); saveChar(); }
  else if ((e.ctrlKey || e.metaKey) && !e.altKey && (e.key === 'o' || e.key === 'O')) { e.preventDefault(); openPanel(true); }
  else if (e.key === 'Escape' && !document.getElementById('startBar')?.hidden) hideStartBar();
});
// A character file (or class guide JSON) dropped anywhere on the page opens it.
addEventListener('dragover', e => { if ([...(e.dataTransfer?.types || [])].includes('Files')) e.preventDefault(); });
addEventListener('drop', e => { const f = e.dataTransfer?.files?.[0]; if (!f) return; e.preventDefault(); importFile(f); });
