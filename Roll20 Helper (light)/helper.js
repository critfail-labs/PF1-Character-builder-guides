/* MF1 Builder Roll20 Helper (Critical Fail Labs)
   Runs inside the Roll20 game page (app.roll20.net/editor) and adds a small "MF1 Helper" button at the bottom left.
   Its panel lists the characters you can edit and offers, for each one:
     - Back up: save the character to a .json file (same format as the VTT Enhancement Suite export).
     - Load builder file: replace the character's sheet with a file from the MF1 Character Builder's Roll20 button
       (any VTTES schema 2/3 character file works). A backup is saved first, unless the tick for it is off.
   Why this exists: the VTT Enhancement Suite add-on stopped starting on Roll20's newer engine (Jumpgate), because it
   waits for a "d20" object that page no longer has. The character data it needs (window.Campaign and its Backbone
   collections) is still there, so this helper uses only that.
   v0.2: the MF1 Character Builder's Roll20 button can talk to this helper (through bridge-builder.js, bg.js and
   bridge-roll20.js): it asks for the list of characters, a backup of one, and to load a file onto one. The builder
   writes the backup into the player's chosen archive folder before it asks to load anything. Backups made from this
   panel go into a folder picked here once (remembered by this browser for app.roll20.net), else to Downloads.
   Backup files are named "<sheet name> Archived <HHMM> <DD MON YYYY>.json" (24-hour local time).
   v0.3: a builder file with a picture and token (Story tab) puts them on the character through Roll20's own picture
   box (putArt), so Roll20 uploads them to the player's art library.
   v0.5: live link with the builder and the builder shown over the sheet (link.js).
   What it never does: it sends nothing anywhere outside this browser, and leaves a character's permissions
   (who controls it, who sees it), tags and token alone. It only touches characters Roll20 lets you edit. */
(() => {
  'use strict';
  if (window.__pf1Roll20Helper) return;
  window.__pf1Roll20Helper = true;

  const VERSION = '0.6.22';
  const POPPED = /^\/editor\/(character|popout)/.test(location.pathname); // a sheet in a browser window of its own, without the game
  const $ = (tag, props = {}, kids = []) => { const e = Object.assign(document.createElement(tag), props); for (const k of [].concat(kids)) e.append(k); return e; };
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const campaign = () => window.Campaign;
  const playerId = () => (window.currentPlayer && window.currentPlayer.id) || window.d20_player_id || '';
  const isGM = () => window.is_gm === true || window.is_gm === 'true';

  // ---------- Roll20 data ----------
  function canEdit(pc) {
    if (isGM()) return true;
    const by = String(pc.get('controlledby') || '');
    return by.split(',').some(p => p === 'all' || (playerId() && p === playerId()));
  }
  function editableCharacters() {
    const C = campaign(); if (!C || !C.characters) return [];
    return C.characters.models.filter(canEdit).sort((a, b) => String(a.get('name')).localeCompare(String(b.get('name'))));
  }
  /** Roll20 loads a character's attributes and abilities only when something needs them. Make sure they are loaded,
      then wait until the count stops changing. */
  async function hydrate(coll) {
    if (!coll) return;
    try {
      if (coll.backboneFirebase && coll.backboneFirebase.reference) await coll.backboneFirebase.reference.once('value');
      else if (typeof window.BackboneFirebase === 'function') { coll.backboneFirebase = new window.BackboneFirebase(coll); await coll.backboneFirebase.reference.once('value'); }
    } catch (e) { console.warn('[MF1 Helper] could not load', e); }
    let last = -1;
    for (let i = 0; i < 20 && coll.length !== last; i++) { last = coll.length; await sleep(250); }
  }
  async function hydrateAll(pc) {
    await hydrate(pc.attribs); await hydrate(pc.abilities);
    await new Promise(ok => { if (typeof pc._getLatestBlob !== 'function') return ok(); const t = setTimeout(ok, 3000); try { pc._getLatestBlob('bio', () => { clearTimeout(t); ok(); }); } catch (e) { clearTimeout(t); ok(); } });
  }
  function snapshot(pc) {
    const blobs = pc._blobcache || {}, plain = window.MF1Roll20Helper.link.plain, own = plain && plain(pc); // own: its values without buffs that are on now (link.js), or null
    return { schema_version: 3, type: 'character', character: {
      oldId: pc.id || '', name: pc.get('name') || '', avatar: pc.get('avatar') || '', bio: blobs.bio || '', gmnotes: blobs.gmnotes || '', defaulttoken: blobs.defaulttoken || '',
      tags: pc.get('tags') || '', controlledby: pc.get('controlledby') || '', inplayerjournals: pc.get('inplayerjournals') || '',
      attribs: pc.attribs.models.filter(a => !own || own[a.get('name')]).map(a => { const p = own && own[a.get('name')]; return { name: a.get('name'), current: p ? p[0] : a.get('current') ?? '', max: p ? p[1] : a.get('max') ?? '', id: a.get('id') || a.id }; }),
      abilities: pc.abilities.models.map(a => ({ name: a.get('name'), description: a.get('description') ?? '', istokenaction: !!a.get('istokenaction'), action: a.get('action') ?? '', order: a.get('order') ?? -1 })) } };
  }
  const safeName = n => String(n).replace(/[\\/:*?"<>|]+/g, '-').replace(/\s+/g, ' ').trim();
  function download(name, obj) {
    const a = $('a', { href: URL.createObjectURL(new Blob([JSON.stringify(obj, null, 1)], { type: 'application/json' })), download: safeName(name) });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  }
  /** "Orrin Archived 0635 21 DEC 2026.json": the sheet's name, "Archived", 24-hour local time and the date. */
  const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  function archivedName(name, d = new Date()) {
    const p2 = n => String(n).padStart(2, '0');
    return `${safeName(name || 'character') || 'character'} Archived ${p2(d.getHours())}${p2(d.getMinutes())} ${p2(d.getDate())} ${MONTHS[d.getMonth()]} ${d.getFullYear()}.json`;
  }

  // ---------- backup folder (picked once in this panel; this browser remembers it for app.roll20.net) ----------
  const FOLDER_OK = typeof window.showDirectoryPicker === 'function';
  const store = {
    db: null,
    open() { return this.db || (this.db = new Promise((ok, no) => { const r = indexedDB.open('pf1-roll20-helper', 1); r.onupgradeneeded = () => r.result.createObjectStore('kv'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); })); },
    async get(k) { try { const db = await this.open(); return await new Promise(ok => { const q = db.transaction('kv').objectStore('kv').get(k); q.onsuccess = () => ok(q.result); q.onerror = () => ok(undefined); }); } catch (e) { return undefined; } },
    async set(k, v) { try { const db = await this.open(); await new Promise(ok => { const t = db.transaction('kv', 'readwrite'); t.objectStore('kv').put(v, k); t.oncomplete = ok; t.onerror = ok; }); } catch (e) { } }
  };
  let folder = null, folderName = '';
  /** The remembered backup folder if this browser may write to it (ask = may show the "allow" prompt; needs a click). */
  async function backupFolder(ask) {
    if (!FOLDER_OK) return null;
    if (!folder) { folder = await store.get('archive') || null; folderName = folder ? folder.name : ''; }
    if (!folder) return null;
    try { let p = await folder.queryPermission({ mode: 'readwrite' }); if (p !== 'granted' && ask) p = await folder.requestPermission({ mode: 'readwrite' }); return p === 'granted' ? folder : null; }
    catch (e) { return null; }
  }
  /** The folder for a backup: the remembered one, or (the first time) the one the player picks now. null = Downloads. */
  async function folderForBackup() {
    const d = await backupFolder(true); if (d || !FOLDER_OK || await store.get('archive')) return d;
    say('First backup: pick the folder for old sheets (for example an "Archived" folder inside your characters folder). Cancel to use Downloads.');
    const picked = await chooseBackupFolder(); renderPanel(); return picked;
  }
  async function chooseBackupFolder() {
    try { folder = await window.showDirectoryPicker({ id: 'pf1-archive', mode: 'readwrite', startIn: folder || 'documents' }); } catch (e) { return null; }
    folderName = folder.name; await store.set('archive', folder); return folder;
  }
  /** Writes a backup into the folder (never over an older file), else downloads it. Returns where it went. */
  async function saveBackup(name, obj, dir) {
    if (dir) {
      let file = name;
      for (let i = 2; i < 100; i++) { try { await dir.getFileHandle(file); file = name.replace(/\.json$/, ` (${i}).json`); } catch (e) { break; } }
      const h = await dir.getFileHandle(file, { create: true }), w = await h.createWritable();
      await w.write(JSON.stringify(obj, null, 1)); await w.close();
      return `your ${dir.name} folder as "${file}"`;
    }
    download(name, obj); return `your Downloads folder as "${safeName(name)}"`;
  }

  /** Reads a VTTES character file (schema 2 or 3) and checks its shape. Returns the character part. */
  function readCharacterFile(text) {
    let j; try { j = JSON.parse(text); } catch (e) { throw new Error('That file is not a character file (it is not JSON).'); }
    const ch = j && (j.schema_version === 3 ? (j.type === 'character' ? j.character : null) : j.schema_version === 2 ? j : null);
    if (!ch || !Array.isArray(ch.attribs)) throw new Error('That file is not a character file. Use the file from the builder\'s Roll20 button, or a backup made here.');
    ch.attribs.forEach((a, i) => { if (!a || typeof a.name !== 'string' || !a.name) throw new Error(`Attribute ${i + 1} in the file has no name.`); });
    if (!Array.isArray(ch.abilities)) ch.abilities = [];
    return ch;
  }

  /** Builder versions before 0.62 put their automatic summary and tactics into the character's bio, each in a paragraph that
      says so. Takes exactly those paragraphs out again; everything else in the bio stays. Returns what was taken out. */
  const AUTO_BIO = /<p>(?:Summary|Tactics) \(written by the builder from the choices made\): [\s\S]*?<\/p>\s*/g;
  function tidyBio(pc) {
    const bio = String((pc._blobcache || {}).bio || ''), out = bio.match(AUTO_BIO); if (!out || typeof pc.updateBlobs !== 'function') return '';
    pc.updateBlobs({ bio: bio.replace(AUTO_BIO, '') }); return out.join('');
  }

  /** Replaces pc's attributes and abilities with the file's. Keeps permissions, tags and token. */
  async function overwrite(pc, ch, say) {
    let data = ch;
    if (ch.oldId) { const s = JSON.stringify(ch).split(ch.oldId).join(pc.id); data = JSON.parse(s); }
    if (window.MF1Roll20Helper.link.forget) await window.MF1Roll20Helper.link.forget(pc);
    say('Removing the old sheet values…');
    for (const coll of [pc.attribs, pc.abilities]) { let guard = coll.length + 5; while (coll.length && guard-- > 0) coll.models[coll.length - 1].destroy(); }
    const save = { name: data.name || pc.get('name') }; if (data.avatar) save.avatar = data.avatar;
    pc.save(save);
    if (data.bio && typeof pc.updateBlobs === 'function') pc.updateBlobs({ bio: data.bio }); else tidyBio(pc);
    say(`Writing ${data.attribs.length} values…`);
    const put = list => { for (const a of list) pc.attribs.create({ name: a.name, current: a.current ?? '', max: a.max ?? '' }, { silent: true }); };
    put(data.attribs);
    for (const ab of data.abilities) pc.abilities.create({ name: ab.name, description: ab.description ?? '', istokenaction: !!ab.istokenaction, action: ab.action ?? '', order: ab.order ?? -1 }, { silent: true });
    // Check, and write again whatever didn't stick (Roll20 sometimes drops part of a big write).
    for (let pass = 0; pass < 2; pass++) {
      await sleep(1500);
      const have = new Set(pc.attribs.models.map(a => a.get('name')));
      const missing = data.attribs.filter(a => !have.has(a.name));
      if (!missing.length) return { written: data.attribs.length, missing: 0, art: await putArt(pc, data.pf1_art, say) };
      say(`Roll20 dropped ${missing.length} values; writing them again…`); put(missing);
    }
    const have = new Set(pc.attribs.models.map(a => a.get('name')));
    return { written: data.attribs.length, missing: data.attribs.filter(a => !have.has(a.name)).length, art: await putArt(pc, data.pf1_art, say) };
  }

  /** A builder file also carries the builder's own character (pf1_build). It goes into this browser's storage, not on the
      sheet, so that linking later knows at which level everything was taken (link.js). */
  async function keepBuild(pc, ch) {
    const keep = window.MF1Roll20Helper.link.remember, save = ch.pf1_build; if (!keep) return;
    if (save && !save.art && ch.pf1_art) save.art = ch.pf1_art.portrait;
    try { await keep(pc, save || null); } catch (e) { console.warn('[MF1 Helper] could not remember the character', e); }
  }

  // ---------- picture and token (v0.3) ----------
  /* A builder file can carry character.pf1_art = { portrait, token, portraitFile, tokenFile } (data URLs). Roll20
     only shows pictures that are in its own art library, so they can't just be written into the character: the
     helper hands each file to Roll20's own picture drop box in the character's Edit window, the same as dragging a
     file from the desktop, and Roll20 uploads it. The token goes up first (its library address becomes the default
     token's picture), then the portrait (it stays as the character's picture). If Roll20 doesn't take a file within
     a few seconds, nothing else changes and the result says why, so the builder can show the drag-it-yourself steps. */
  const ART_WAIT = 12000;
  const thumbOf = u => String(u).replace(/\/(max|med|original)\.(png|jpe?g|webp|gif)/i, '/thumb.$2');
  /** The character's picture drop box, opening its Edit window if needed. null when it can't be found. */
  async function avatarZone(pc) {
    const find = () => { const roots = [pc.editview && pc.editview.el, ...document.querySelectorAll(`[data-characterid="${pc.id}"]`)].filter(Boolean);
      for (const r of roots) { const z = r.querySelector && r.querySelector('.avatar.dropbox, .avatar .dropbox, .avatar, [data-avatar-drop]'); if (z && z.isConnected) return z; } return null; }; // only a box that is on screen
    let z = find(); if (z) return z;
    try { if (pc.editview && typeof pc.editview.showDialog === 'function') pc.editview.showDialog(); else if (pc.view && typeof pc.view.showDialog === 'function') pc.view.showDialog(); } catch (e) { console.warn('[MF1 Helper] could not open the Edit window', e); }
    for (let i = 0; i < 20 && !(z = find()); i++) await sleep(250);
    return z;
  }
  /** Drops one picture file on Roll20's drop box and waits for the character's picture to change. Returns the new address or ''. */
  async function dropPicture(pc, zone, dataUrl, name) {
    const before = pc.get('avatar') || '';
    const blob = await (await fetch(dataUrl)).blob(), file = new File([blob], name || 'picture.png', { type: blob.type || 'image/png' });
    const dt = new DataTransfer(); dt.items.add(file);
    for (const type of ['dragenter', 'dragover', 'drop']) zone.dispatchEvent(new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dt }));
    for (let t = 0; t < ART_WAIT; t += 300) { await sleep(300); const a = pc.get('avatar') || ''; if (a && a !== before && !/^data:|^blob:/.test(a)) return a; }
    return '';
  }
  /** Puts the file's portrait and token on pc. Returns { portrait: bool, token: bool, reason }. */
  async function putArt(pc, art, say) {
    const out = { portrait: false, token: false, reason: '' };
    if (!art || !(art.portrait || art.token)) return out;
    say('Putting the picture and token on the character…');
    const zone = await avatarZone(pc);
    if (!zone) { out.reason = 'Roll20 did not show the picture box of the character\'s Edit window.'; return out; }
    if (art.token) {
      const u = await dropPicture(pc, zone, art.token, art.tokenFile || 'token.png');
      if (u) { const tok = { imgsrc: thumbOf(u), represents: pc.id, name: pc.get('name') || '', showname: true, width: 70, height: 70, layer: 'objects' };
        try { if (typeof pc.updateBlobs === 'function') pc.updateBlobs({ defaulttoken: JSON.stringify(tok) }); pc.save({ defaulttoken: Date.now() }); out.token = true; } catch (e) { console.warn('[MF1 Helper] default token', e); } }
      else out.reason = 'Roll20 did not take the token picture.';
    }
    if (art.portrait) { const u = await dropPicture(pc, zone, art.portrait, art.portraitFile || 'portrait.png'); out.portrait = !!u; if (!u) out.reason = 'Roll20 did not take the picture.'; }
    return out;
  }
  const artNote = a => !a || (!a.portrait && !a.token && !a.reason) ? '' : a.portrait && (a.token || !a.reason) ? '\nPicture' + (a.token ? ' and token added. If the token looks wrong on the map, set it again under Edit > Default Token.' : ' added.')
    : `\nPicture and token: ${a.reason} Open the character's Edit window and drag the portrait file (saved by the builder) onto the picture box.`;

  // ---------- panel ----------
  const css = `#pf1h-btn{position:fixed;left:8px;bottom:8px;z-index:2147483000;background:#7a2e1f;color:#fff;border:0;border-radius:6px;padding:6px 10px;font:600 12px system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 6px #0006}
#pf1h-panel{position:fixed;left:8px;bottom:44px;z-index:2147483000;width:380px;max-height:70vh;overflow:auto;background:#fffaf2;color:#222;border:1px solid #7a2e1f;border-radius:8px;padding:10px 12px;font:13px/1.4 system-ui,sans-serif;box-shadow:0 4px 16px #0007}
#pf1h-panel h3{margin:0 0 6px;font-size:15px}#pf1h-panel .row{display:flex;gap:6px;align-items:center;padding:5px 0;border-top:1px solid #e6dccb}
#pf1h-panel .nm{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#pf1h-panel button{font:12px system-ui,sans-serif;padding:3px 7px;border:1px solid #7a2e1f;border-radius:4px;background:#fff;color:#7a2e1f;cursor:pointer}
#pf1h-panel button.go{background:#7a2e1f;color:#fff}#pf1h-panel .msg{margin-top:8px;padding:6px;background:#f3ead9;border-radius:4px;white-space:pre-wrap}#pf1h-panel .small{font-size:11px;color:#666}
#pf1h-panel input[type=search]{width:100%;box-sizing:border-box;margin:4px 0;padding:4px}`;
  let panel, msgBox, filter = '';
  let saveOld = true;      // back up before replacing (the tick in the panel; this browser remembers it)
  let builderLink = null;  // may the helper run on the builder page, a file on this computer? null = not known yet
  const say = t => { if (msgBox) msgBox.textContent = t; };

  function renderPanel() {
    if (!panel) return;
    const chars = editableCharacters().filter(pc => !filter || String(pc.get('name')).toLowerCase().includes(filter));
    panel.replaceChildren(
      $('h3', { textContent: 'MF1 Builder Roll20 Helper' }),
      $('div', { className: 'small', textContent: `Characters you can edit (${chars.length}). "Load builder file" replaces that character's sheet.` }),
      $('label', { className: 'small' }, [Object.assign($('input', { type: 'checkbox', id: 'pf1h-keep', checked: saveOld }), { onchange: e => { saveOld = e.target.checked; store.set('saveOld', saveOld); renderPanel(); } }),
        saveOld ? ' Save a backup of the old sheet first' : ' Save a backup of the old sheet first (off: a replaced sheet can\'t be brought back)']),
      builderLink === false ? $('div', { className: 'msg' }, [$('b', { textContent: 'The builder can\'t reach this helper yet. ' }), 'Turn on "Allow access to file URLs" for it, then reload the builder page and this one (F5). ',
        Object.assign($('button', { textContent: 'Open that setting' }), { onclick: () => window.postMessage({ pf1h: 'ext', cmd: 'settings' }, '*') })]) : '',
      Object.assign($('input', { type: 'search', placeholder: 'Filter by name', value: filter }), { oninput: e => { filter = e.target.value.toLowerCase(); renderPanel(); const f = panel.querySelector('input[type=search]'); f.focus(); f.setSelectionRange(f.value.length, f.value.length); } }),
      ...chars.map(pc => $('div', { className: 'row' }, [
        $('span', { className: 'nm', textContent: pc.get('name') || '(no name)', title: pc.get('name') || '' }),
        window.__pf1Roll20Link ? Object.assign($('button', { textContent: window.MF1Roll20Helper.link.linked(pc.id) ? 'Open' : 'Link', title: window.MF1Roll20Helper.link.linked(pc.id) ? 'Open the builder for this linked sheet' : 'Show this sheet in the builder and keep both in step' }), { onclick: () => window.MF1Roll20Helper.link.open(pc) }) : '',
        Object.assign($('button', { textContent: 'Back up' }), { onclick: () => backUp(pc) }),
        Object.assign($('button', { className: 'go', textContent: 'Load builder file' }), { onclick: () => pickAndLoad(pc) })])),
      chars.length ? '' : $('div', { className: 'msg', textContent: campaign() ? 'No characters you can edit here. Ask your GM to give you control of your character (Edit character > "Can Be Edited & Controlled By").' : 'Waiting for the game to finish loading…' }),
      FOLDER_OK ? $('div', { className: 'small' }, [folderName ? `Backups go to your "${folderName}" folder. ` : 'Backups go to your Downloads folder. ',
        Object.assign($('a', { href: '#', textContent: folderName ? 'change' : 'choose a backup folder' }), { onclick: async e => { e.preventDefault(); if (await chooseBackupFolder()) { say(`Backups will go to your "${folderName}" folder.`); renderPanel(); } } })]) : '',
      msgBox = $('div', { className: 'msg', textContent: msgBox ? msgBox.textContent : 'Ready.' }),
      $('div', { className: 'small', textContent: `v${VERSION} · Critical Fail Labs · ${isGM() ? 'GM' : 'player'}` }));
  }

  async function backUp(pc) {
    try { const dir = await folderForBackup(); say(`Loading ${pc.get('name')}…`); await hydrateAll(pc); const snap = snapshot(pc); const where = await saveBackup(archivedName(pc.get('name')), snap, dir); say(`Saved a backup of ${pc.get('name')} (${snap.character.attribs.length} values) to ${where}.`); }
    catch (e) { console.error(e); say('Backup failed: ' + e.message); }
  }

  async function pickAndLoad(pc) {
    const keepOld = saveOld; // what the tick said when the button was clicked
    // Ask for the backup folder now, while the click still counts (the browser only shows its prompt after a click).
    const first = keepOld && FOLDER_OK && !(await store.get('archive'));
    const dir = keepOld ? await folderForBackup() : null;
    if (first && dir) { say(`Backups will go to your "${dir.name}" folder. Now click "Load builder file" again to pick the file.`); return; }
    const inp = $('input', { type: 'file', accept: '.json,application/json' });
    inp.onchange = async () => {
      const f = inp.files[0]; if (!f) return;
      let ch; try { ch = readCharacterFile(await f.text()); } catch (e) { say(e.message); return; }
      const name = pc.get('name') || 'this character';
      if (!window.confirm(`Replace the sheet of "${name}" with "${f.name}" (${ch.name || 'no name'})?\n\nEverything on that sheet is replaced. ${keepOld ? `A backup of it is saved ${folderName ? `to your "${folderName}" folder` : 'to your Downloads folder'} first.` : 'NO backup is saved: the old sheet can\'t be brought back.'}`)) { say('Cancelled. Nothing changed.'); return; }
      try {
        say(`Loading ${name}…`); await hydrateAll(pc);
        let where = '';
        if (keepOld) { try { where = await saveBackup(archivedName(name), snapshot(pc), dir); } catch (e) { say('Could not save the backup, so nothing was changed: ' + e.message); return; } }
        say(`${where ? `Backup saved to ${where}. ` : ''}Replacing the sheet…`);
        const r = await overwrite(pc, ch, say); await keepBuild(pc, ch);
        say(r.missing
          ? `Done, but ${r.missing} of ${r.written} values did not save. Close the sheet, reload Roll20 (F5) and load the file again.${where ? ` Your backup is in ${where.replace(/ as .*/, '')}.` : ''}`
          : `Done: ${r.written} values written to "${ch.name || name}".${artNote(r.art)}\nClose the character sheet and open it again. On its Configuration tab, click RECALC.`);
        renderPanel();
      } catch (e) { console.error(e); say('Something went wrong: ' + e.message + (keepOld ? '\nIf a backup was saved, load it the same way to put the old sheet back.' : '\nReload Roll20 (F5) and load the file again.')); }
    };
    inp.click();
  }

  // ---------- requests from the MF1 Character Builder (relayed by bridge-roll20.js) ----------
  const gameName = () => String(document.title || '').replace(/\s*\|\s*Roll20.*$/i, '').trim() || 'Roll20 game';
  const findPc = id => { const pc = editableCharacters().find(p => p.id === id); if (!pc) throw new Error('That character is gone or you can no longer edit it. Click Try again for a fresh list.'); return pc; };
  async function waitForGame() { for (let i = 0; i < 60 && !(campaign() && campaign().characters); i++) await sleep(500); if (!(campaign() && campaign().characters)) throw new Error('The Roll20 game is still loading. Wait for it, then try again.'); }
  const COMMANDS = {
    async list() { await waitForGame(); return { game: gameName(), gm: isGM(), version: VERSION, link: true, characters: editableCharacters().map(pc => ({ id: pc.id, name: pc.get('name') || '(no name)' })) }; },
    async backup({ id }) { await waitForGame(); const pc = findPc(id); await hydrateAll(pc); const snap = snapshot(pc); return { snapshot: snap, file: archivedName(pc.get('name')) }; },
    async load({ id, doc }) {
      await waitForGame(); const pc = findPc(id), ch = readCharacterFile(JSON.stringify(doc));
      const r = await overwrite(pc, ch, t => say(t)); await keepBuild(pc, ch); renderPanel(); return r;
    }
  };
  window.addEventListener('message', async e => {
    const m = e.data; if (e.source !== window || !m || m.pf1h !== 'cmd' || !COMMANDS[m.cmd]) return;
    let out; try { out = { pf1h: 'reply', id: m.id, ok: true, data: await COMMANDS[m.cmd](m.data || {}) }; } catch (err) { console.error('[MF1 Helper]', err); out = { pf1h: 'reply', id: m.id, ok: false, error: err.message }; }
    window.postMessage(out, '*');
  });
  window.addEventListener('message', e => { if (e.source === window && e.data && e.data.pf1h === 'toggle') togglePanel(); });

  function togglePanel() { if (!document.getElementById('pf1h-btn')) return; if (panel) { panel.remove(); panel = null; return; } panel = $('div', { id: 'pf1h-panel' }); document.body.append(panel); window.postMessage({ pf1h: 'ext', cmd: 'link' }, '*');
    Promise.all([backupFolder(false), store.get('saveOld')]).then(([, v]) => { saveOld = v !== false; renderPanel(); }); }
  window.addEventListener('message', e => { if (e.source === window && e.data && e.data.pf1h === 'link') { builderLink = e.data.files; renderPanel(); } });

  function start() {
    document.head.append($('style', { textContent: css }));
    const btn = $('button', { id: 'pf1h-btn', textContent: 'MF1 Helper', title: 'MF1 Builder Roll20 Helper: back up characters, load builder files' });
    btn.onclick = togglePanel;
    document.body.append(btn);
  }
  // Wait for Roll20's game data before adding the button (up to 3 minutes).
  if (!POPPED) (async () => { for (let i = 0; i < 360 && !(campaign() && campaign().characters); i++) await sleep(500); start(); })();
  window.MF1Roll20Helper = { version: VERSION, readCharacterFile, editableCharacters, archivedName, putArt, link: { findPc, hydrateAll, snapshot, tidyBio, waitForGame, $, sleep, POPPED } }; // link: for link.js
})();
