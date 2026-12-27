/* ---------- Homebrew pack maker (Homebrew tab) ----------
   A form that writes a homebrew pack file (56-homebrew-packs.js format), so nobody has to type JSON.
   The pack being made is a draft kept in this browser (localStorage HBM_LS) until it is saved:
     { pack: { pack, requires, character }, entries: [entry, ...], cur: entry being typed, edit: index or -1 }
   "Try it now" adds the draft as a pack file (hbTakePack), "Save pack file" writes <pack name>.json into the homebrew
   folder when one is linked (after the browser's OK to write there), else downloads it. "Edit a pack file" loads a
   pack back into the form. Typing never re-renders the page; only the type drop-down does (its fields differ). */
const HBM_LS = 'pf1-builder-hb-draft';
const HBM_BLANK = () => ({ type: 'boon', n: '', summary: '', text: '', effects: '', lvl: '', pre: '', cat: '', price: '', slot: '', group: '', requires: '', character: '' });
// The fields each type shows besides name, summary, text and effects
const HBM_FIELDS = { feat: ['lvl', 'pre'], trait: ['cat'], item: ['group', 'price'], gear: ['group', 'price', 'slot'] };
const HBM_LABEL = {
  n: 'Name', summary: 'One-line summary (shown on the Homebrew tab)', text: 'Rules text (as written)',
  effects: 'Numbers it changes (optional), e.g. "speed +10; fort +1; skill:Stealth +2"',
  lvl: 'Character level the feat comes at', pre: 'Prerequisites', cat: 'Trait category (e.g. Combat, Magic, Social)', price: 'Price in gp', group: 'Group on the Homebrew tab (pick or type your own)', slot: 'Slot it is worn in (empty = none)',
};
let HBM = null;
function hbmLoad() {
  if (HBM) return HBM;
  try { HBM = JSON.parse(localStorage.getItem(HBM_LS) || 'null'); } catch (e) { HBM = null; }
  HBM = Object.assign({ pack: { pack: '', requires: '', character: '' }, entries: [], cur: HBM_BLANK(), edit: -1, open: false }, HBM || {});
  HBM.cur = Object.assign(HBM_BLANK(), HBM.cur);
  return HBM;
}
const hbmSave = () => { try { localStorage.setItem(HBM_LS, JSON.stringify(HBM)); } catch (e) { } };
const hbmTypes = () => Object.entries(Object.assign({}, HB_TYPES, HBP.types));

/** One form entry -> a pack entry (only the fields that have something in them). */
function hbmEntry(f) {
  const e = { id: hbSlug(f.n), type: f.type, n: f.n.trim() };
  for (const k of ['summary', 'text', 'effects', 'pre', 'cat']) if (String(f[k] || '').trim()) e[k] = String(f[k]).trim();
  if (f.type === 'feat' && +f.lvl > 1) e.lvl = +f.lvl;
  if (f.type === 'gear') { if (+f.price) e.price = +f.price; if (f.slot.trim()) e.slot = f.slot.trim(); }
  if (['item', 'gear'].includes(f.type) && f.group.trim()) e.group = f.group.trim();
  if (f.requires) e.requires = f.requires;
  if (hbList(f.character).length && f.character.trim()) e.character = f.character.split(',').map(s => s.trim()).filter(Boolean);
  if (f.type === 'item') { // the item engine (55-homebrew.js) shows features on the card; a made item has one, its text
    e.text = e.text || e.summary || e.n; e.features = [{ lvl: 1, n: e.n, text: e.text }]; if (+f.price) e.price = +f.price;
  }
  return e;
}
/** The whole draft as a pack file object. */
function hbmPack() {
  const P = hbmLoad(), name = P.pack.pack.trim() || 'My homebrew';
  const j = { schema: HB_SCHEMA, id: hbSlug(name), pack: name, version: new Date().toISOString().slice(0, 10), source: 'Made with the builder\'s pack maker', entries: P.entries };
  if (P.pack.requires) j.requires = P.pack.requires;
  const ch = String(P.pack.character || '').split(',').map(s => s.trim()).filter(Boolean); if (ch.length) j.character = ch;
  return j;
}
const hbmFile = () => hbmPack().pack.replace(/[\\/:*?"<>|]+/g, '-') + '.json';
// What the builder makes of the effects box, in words, for the line under it
function hbmFxCheck(s) {
  const fx = parseEffects(s, ''); if (!fx.length) return '';
  const bad = fx.filter(x => x.bad);
  if (bad.length) return `<span class="warn">The builder can't read: ${bad.map(x => '"' + esc(x.bad) + '"').join(', ')}. Write each as "what +number" (or "what = number"), separated by ";".</span>`;
  return `<span class="ok">Reads as: ${fx.map(x => esc(x.t) + ' ' + (x.set != null ? '= ' + x.set : (x.v > 0 ? '+' : '') + x.v + (x.type !== 'untyped' ? ' ' + esc(x.type) : ''))).join('; ')}</span>`;
}
function hbmInput(k, v, wide) {
  const big = k === 'text';
  return `<label class="hbm-f${big || wide ? ' wide' : ''}"><span class="small">${esc(HBM_LABEL[k] || k)}</span>${big
    ? `<textarea data-hbm="${k}" rows="6">${esc(v)}</textarea>`
    : `<input data-hbm="${k}" value="${esc(v)}" ${k === 'lvl' || k === 'price' ? 'type="number" min="0" style="width:110px"' : ''} ${k === 'group' ? 'list="hbGroupList"' : ''} autocomplete="off">${k === 'group' ? `<datalist id="hbGroupList">${HB_GROUPS.map(g => `<option value="${esc(g.n)}">`).join('')}</datalist>` : ''}`}</label>`;
}
/** The maker card at the bottom of the Homebrew tab. */
function hbMakerCard() {
  const P = hbmLoad(), f = P.cur, editing = P.edit >= 0;
  const typeSel = `<select data-hbm="type">${hbmTypes().map(([k, t]) => `<option value="${esc(k)}" ${k === f.type ? 'selected' : ''}>${esc(t.n)}</option>`).join('')}</select>`;
  const list = P.entries.length ? `<ul class="tight hbm-list">${P.entries.map((e, i) => `<li><b>${esc(e.n)}</b> <span class="small mut">${esc(hbType(e.type).n)}${e.requires ? ', Gambit only' : ''}${hbList(e.character).length ? ', for ' + esc(hbList(e.character).join(', ')) : ''}</span>
      <a href="#" data-act="hbmEdit" data-i="${i}">edit</a> · <a href="#" data-act="hbmDel" data-i="${i}">remove</a></li>`).join('')}</ul>`
    : '<p class="small mut">Nothing in this pack yet. Fill in the form and press "Add to pack".</p>';
  return `<details class="card hbm" ${P.open ? 'open' : ''} data-hbm-open><summary><b>Make your own homebrew</b> <span class="small mut">a form that writes the pack file for you</span></summary>
  <div class="row">
    <label class="hbm-f"><span class="small">Pack name</span><input data-hbm-pack="pack" value="${esc(P.pack.pack)}" placeholder="My homebrew" autocomplete="off"></label>
    <label class="hbm-f"><span class="small">Only for these characters (comma between names; empty = everyone)</span><input data-hbm-pack="character" value="${esc(P.pack.character)}" autocomplete="off"></label>
    <label class="small"><input type="checkbox" data-hbm-pack="requires" ${P.pack.requires ? 'checked' : ''}> Whole pack only with the Gambit house rules</label>
  </div>
  <h3>${editing ? `Changing "${esc(P.entries[P.edit] ? P.entries[P.edit].n : '')}"` : 'New entry'}</h3>
  <div class="row"><label class="hbm-f"><span class="small">Type (where it goes)</span>${typeSel}</label>
    <span class="small mut">Goes to the ${esc(HB_DEST[hbType(f.type).dest] || HB_DEST.abilities)}.${hbType(f.type).one ? ' A character picks only one of these.' : ''}</span></div>
  <div class="row">${hbmInput('n', f.n)}${(HBM_FIELDS[f.type] || []).map(k => hbmInput(k, f[k])).join('')}</div>
  <div class="row">${hbmInput('summary', f.summary, true)}</div>
  <div class="row">${hbmInput('text', f.text)}</div>
  <div class="row">${hbmInput('effects', f.effects, true)}</div><div class="small" id="hbmFx">${hbmFxCheck(f.effects)}</div>
  <div class="row small"><label><input type="checkbox" data-hbm="requires" ${f.requires ? 'checked' : ''}> Only with the Gambit house rules</label>
    <label class="hbm-f"><span>Only for (names, comma between)</span><input data-hbm="character" value="${esc(f.character)}" autocomplete="off"></label></div>
  <div class="row"><button class="btn pri" data-act="hbmAdd">${editing ? 'Save changes' : 'Add to pack'}</button> <button class="btn" data-act="hbmClear">${editing ? 'Stop changing it' : 'Clear the form'}</button> <span class="small warn" id="hbmMsg"></span></div>
  <h3>In this pack (${P.entries.length})</h3>${list}
  <div class="row"><button class="btn pri" data-act="hbmTry" ${P.entries.length ? '' : 'disabled'}>Try it now</button>
    <button class="btn" data-act="hbmSaveFile" ${P.entries.length ? '' : 'disabled'}>Save pack file</button>
    <label class="btn">Edit a pack file…<input type="file" data-act-file="hbmOpen" accept=".json,application/json" hidden></label>
    <button class="btn" data-act="hbmNew">Start a new pack</button></div>
  <p class="hint">"Try it now" puts the pack on this tab straight away. "Save pack file" writes <b>${esc(hbmFile())}</b>${HBP.dirName ? ` into your homebrew folder (${esc(HBP.dirName)})` : ' (put it in your homebrew folder, or send it to your players)'}. The draft stays here until you start a new pack.</p>
  </details>`;
}
/** Saves the pack into the homebrew folder when the browser allows writing there; else downloads it. */
async function hbmSaveFile() {
  const file = hbmFile(), text = JSON.stringify(hbmPack(), null, 2);
  const h = FOLDER_OK ? await IDB.get('hbDir') : null;
  if (h) {
    try {
      if (await h.queryPermission({ mode: 'readwrite' }) === 'granted' || await h.requestPermission({ mode: 'readwrite' }) === 'granted') {
        const fh = await h.getFileHandle(file, { create: true }), w = await fh.createWritable(); await w.write(text); await w.close();
        await hbReadFolder(h);
        showRule(`<h3>Pack saved</h3><p><b>${esc(file)}</b> is in your homebrew folder (${esc(h.name)}) and loaded on the Homebrew tab.</p>`); return;
      }
    } catch (e) { }
  }
  downloadFile(file, text);
  showRule(`<h3>Pack downloaded</h3><p><b>${esc(file)}</b> is in your Downloads folder. Move it into your homebrew folder and it loads every time the builder opens. You can also send it to your players.</p>`);
}
function hbmOpenText(s, name) {
  let j; try { j = JSON.parse(s); } catch (e) { showRule(`<h3>Not a pack file</h3><p>${esc(name)}: ${esc(e.message)}</p>`); return; }
  if (!j || j.schema !== HB_SCHEMA || !Array.isArray(j.entries)) { showRule(`<h3>Not a pack file</h3><p>${esc(name)} is not a homebrew pack.</p>`); return; }
  HBM = Object.assign(hbmLoad(), { pack: { pack: j.pack || name.replace(/\.json$/i, ''), requires: j.requires || '', character: hbList(j.character).join(', ') }, entries: j.entries, cur: HBM_BLANK(), edit: -1, open: true });
  hbmSave(); render();
}
// Entry from the pack -> form fields (items keep their extra item fields when saved again: see hbmAdd)
function hbmForm(e) {
  return Object.assign(HBM_BLANK(), { type: e.type || 'ability', n: e.n || '', summary: e.summary || '', text: e.text || '', pre: e.pre || '', cat: e.cat || '',
    lvl: e.lvl || '', price: e.price || '', slot: e.slot || '', group: (HB_GROUPS.find(g => g.key === e.group) || {}).n || e.group || '', requires: e.requires || '', character: hbList(e.character).join(', '),
    effects: typeof e.effects === 'string' ? e.effects : Array.isArray(e.effects) ? e.effects.map(x => x.fx || '').filter(Boolean).join('; ') : '' });
}
function hbmAdd() {
  const P = hbmLoad(), f = P.cur, msg = document.getElementById('hbmMsg');
  if (!f.n.trim()) { if (msg) msg.textContent = 'Give it a name first.'; return; }
  const e = hbmEntry(f), old = P.edit >= 0 ? P.entries[P.edit] : null;
  // keep what the form doesn't show (parts, readouts, attacks, styles of a hand-written item...)
  const kept = old ? Object.assign({}, old, e) : e;
  if (old) { for (const k of ['summary', 'effects', 'pre', 'cat', 'requires', 'character', 'price', 'slot', 'group', 'lvl']) if (!(k in e)) delete kept[k]; if (old.type === 'item' && old.features && old.features.length > 1) kept.features = old.features; }
  const clash = P.entries.findIndex((x, i) => i !== P.edit && (x.id || hbSlug(x.n)) === kept.id);
  if (clash >= 0) kept.id += '-' + (P.entries.length + 1);
  if (old) P.entries[P.edit] = kept; else P.entries.push(kept);
  P.cur = Object.assign(HBM_BLANK(), { type: f.type, requires: f.requires, character: f.character }); P.edit = -1;
  hbmSave(); render();
}
document.addEventListener('input', e => {
  const t = e.target; if (!t.dataset) return;
  if (t.dataset.hbm && t.dataset.hbm !== 'type' && t.type !== 'checkbox') {
    hbmLoad().cur[t.dataset.hbm] = t.value; hbmSave();
    if (t.dataset.hbm === 'effects') { const el = document.getElementById('hbmFx'); if (el) el.innerHTML = hbmFxCheck(t.value); }
  } else if (t.dataset.hbmPack && t.type !== 'checkbox') { hbmLoad().pack[t.dataset.hbmPack] = t.value; hbmSave(); }
});
document.addEventListener('change', e => {
  const t = e.target; if (!t.dataset) return;
  if (t.dataset.hbm === 'type') { hbmLoad().cur.type = t.value; hbmSave(); render(); }
  else if (t.dataset.hbm === 'requires') { hbmLoad().cur.requires = t.checked ? 'gambit' : ''; hbmSave(); }
  else if (t.dataset.hbmPack === 'requires') { hbmLoad().pack.requires = t.checked ? 'gambit' : ''; hbmSave(); }
  else if (t.dataset.actFile === 'hbmOpen') { const f = t.files[0]; if (f) f.text().then(s => hbmOpenText(s, f.name)); t.value = ''; }
});
document.addEventListener('toggle', e => { if (e.target.dataset && 'hbmOpen' in e.target.dataset) { hbmLoad().open = e.target.open; hbmSave(); } }, true);
document.addEventListener('click', async e => {
  const t = e.target.closest('[data-act]'); if (!t || !/^hbm/.test(t.dataset.act)) return;
  e.preventDefault(); const a = t.dataset.act, P = hbmLoad();
  if (a === 'hbmAdd') hbmAdd();
  else if (a === 'hbmClear') { P.cur = HBM_BLANK(); P.edit = -1; hbmSave(); render(); }
  else if (a === 'hbmEdit') { P.edit = +t.dataset.i; P.cur = hbmForm(P.entries[P.edit]); hbmSave(); render(); }
  else if (a === 'hbmDel') { P.entries.splice(+t.dataset.i, 1); if (P.edit >= P.entries.length) P.edit = -1; hbmSave(); render(); }
  else if (a === 'hbmTry') hbTakePack(hbmPack(), hbmFile());
  else if (a === 'hbmSaveFile') await hbmSaveFile();
  else if (a === 'hbmNew') { HBM = null; localStorage.removeItem(HBM_LS); hbmLoad().open = true; hbmSave(); render(); }
});
