/* ---------- Homebrew packs (loadable homebrew content) ----------
   Homebrew comes in "packs": small JSON files the builder reads at start-up, so new homebrew needs no new builder.
   Where packs come from, in this order (a later pack with the same pack id replaces an earlier one; an entry id
   that appears twice keeps the later entry):
     1. built in: homebrew.json, embedded in the page (<script id="homebrew">: { packs: [...] })
     2. files added with "Add a pack file" (kept in this browser, localStorage)
     3. the homebrew folder: every .json file in it and in its subfolders (Chrome/Edge folder link, kept in IndexedDB
        like the characters folder; read again when the page opens and when you come back to the tab)
   The last folder read is kept in localStorage too, so the page has the homebrew at once on the next start, before the
   browser has allowed the folder again.

   A pack file:
     { "schema": "pf1-homebrew/1", "id": "my-pack", "pack": "Name shown", "version": "...", "source": "...",
       "requires": "gambit",                  optional: only with this campaign switch on (Start tab)
       "character": "Vessa" | ["Vessa", ...], optional: only when playing as one of these characters
       "limits": { "boon": 2 },               optional: most picks of a type (a warning on the Homebrew tab)
       "types": { "soul-kind": { "n": "Soul kind", "one": true, "dest": "abilities", "about": "..." } },  optional new types
       "entries": [ entry, ... ] }
   An entry: { "id", "type", "n", "summary", "text", "source", "character", "requires", "effects", "parts", "readouts",
               "ask", "rulings", "lvl", "pre", "cat" }
     type      where it goes (HB_TYPES below, or a type the pack declares). Unknown types are shown with Other abilities.
     effects   numbers it changes, in the effect language ("speed +10; fort +1"), or [{ "fx", "when", "src" }]
     parts     [{ "n", "text" }] pieces listed on the card (an ability, each hero point use...)
     readouts  [{ "n", "v", "when" }] lines on the card; {braces} in v are formulas (lvl, cl), see hbExpr
     ask       a question with a text box for the player's answer (kept with the character)
     lvl       feats: the character level the granted feat comes at (default 1)
     pre, cat  feats: prerequisites text; traits: trait category (default "Homebrew")
     group     items and gear: the heading they stand under (56-homebrew-groups.js)
   Items (type "item") use the item format described in 55-homebrew.js; things to buy (type "gear": price, slot, holds) the one in
   56-homebrew-gear.js.
   What is picked is kept per character in C.homebrew[id] ({ on, ask, ... }); homebrew traits are in C.traits, gear in C.gear. */
const HB_SCHEMA = 'pf1-homebrew/1';
const HB_TYPES = {
  'soul-kind': { n: 'Soul kind', one: true, dest: 'abilities' },
  boon: { n: 'Boons', dest: 'abilities' },
  item: { n: 'Items', dest: 'gear' },
  gear: { n: 'Gear to buy', dest: 'bought' },
  feat: { n: 'Feats', dest: 'feats' },
  trait: { n: 'Traits', dest: 'traits' },
  spell: { n: 'Spells and spell-like abilities', dest: 'abilities' },
  ability: { n: 'Other abilities', dest: 'abilities' },
};
const HB_DEST = {
  gear: 'Gear & wealth tab (Homebrew items) and the Attacks table',
  bought: 'Gear & wealth tab, as an item you own, with its price',
  feats: 'Feats tab, as a granted feat (also typed into any feat slot)',
  traits: 'Traits tab, as one of your traits',
  abilities: 'character sheet, Special abilities',
};
const HBP = { packs: [], entries: [], byId: new Map(), types: {}, problems: [], gen: 0, dirName: '', at: 0, need: false, reading: false };
const HB_LS = 'pf1-builder-homebrew';
const hbStore = () => { try { return Object.assign({ files: [], folder: [], dirName: '', at: 0 }, JSON.parse(localStorage.getItem(HB_LS) || '{}')); } catch (e) { return { files: [], folder: [], dirName: '', at: 0 }; } };
const hbStoreSet = s => { try { putLocal(HB_LS, JSON.stringify(s)); } catch (e) { HBP.problems.push({ file: '', msg: 'This browser is out of storage space for homebrew; packs still load from the folder.' }); } };
const hbSlug = s => lc(s).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const hbList = v => v == null || v === '' ? [] : [].concat(v).map(String);

/* ---- reading packs ---- */
// One pack's JSON text -> { pack, problems }. Never throws.
function hbParse(text, file, from) {
  let j; try { j = JSON.parse(text); } catch (e) { return { problems: [{ file, msg: 'Not valid JSON: ' + e.message }] }; }
  if (j && j.schema === 'pf1-builder/1') return { skip: true }; // a character save in the folder
  if (j && !j.schema && Array.isArray(j.items)) j = { schema: HB_SCHEMA, id: 'legacy-' + hbSlug(file), pack: file, entries: j.items.map(x => Object.assign({ type: 'item' }, x)) };
  if (!j || j.schema !== HB_SCHEMA || !Array.isArray(j.entries)) return { problems: [{ file, msg: `Not a homebrew pack (needs "schema": "${HB_SCHEMA}" and an "entries" list).` }] };
  const pack = Object.assign({}, j, { id: j.id || hbSlug(j.pack || file), pack: j.pack || file.replace(/\.json$/i, ''), file, from, entries: [] });
  const problems = [];
  j.entries.forEach((e, i) => {
    if (!e || typeof e !== 'object' || !e.n) { problems.push({ file, msg: `Entry ${i + 1} has no name ("n"), so it was left out.` }); return; }
    if (/^(__proto__|constructor|prototype)$/.test(e.id)) { problems.push({ file, msg: `Entry ${i + 1} has an id that can't be used, so it was left out.` }); return; }
    const x = Object.assign({}, e, { id: String(e.id || hbSlug(e.n)), type: String(e.type || 'ability'), pack });
    if (x.type === 'item' && !(x.features && x.text)) { problems.push({ file, msg: `${x.n}: an item needs "text" and "features" (see the item format), so it was left out.` }); return; }
    if (!HB_TYPES[x.type] && !(j.types || {})[x.type]) problems.push({ file, msg: `${x.n}: type "${x.type}" is not one the builder knows; it is shown with Other abilities.`, warn: true });
    for (const s of hbFx(x)) for (const fx of parseEffects(s.fx, '')) if (fx.bad) problems.push({ file, msg: `${x.n}: the builder can't read the effect "${fx.bad}".`, warn: true });
    pack.entries.push(x);
  });
  return { pack, problems };
}
/** What the page brings with it (homebrew.json and gambit-characters.json): { packs, characters }. Read once. */
const HB_BUILT = { text: null, j: {} };
function hbBuiltIn() {
  const text = document.getElementById('homebrew').textContent; if (text !== HB_BUILT.text) { HB_BUILT.text = text; try { HB_BUILT.j = JSON.parse(text) || {}; } catch (e) { HB_BUILT.j = {}; } }
  return HB_BUILT.j;
}
// Every source as [{ text, file, from }] in load order: built in, added files, folder
function hbSources() {
  const st = hbStore(), out = [];
  try { const b = hbBuiltIn(); for (const p of b.packs && [...b.packs, ...profilePacks()] || (b.items ? [{ schema: HB_SCHEMA, id: 'builtin', pack: 'Built-in homebrew', entries: b.items.map(x => Object.assign({ type: 'item' }, x)) }] : [])) out.push({ text: JSON.stringify(p), file: p.pack, from: 'built in' }); } catch (e) { }
  for (const f of st.files) out.push({ text: f.text, file: f.name, from: 'added file' });
  for (const f of st.folder) out.push({ text: f.text, file: f.name, from: 'folder' });
  return out;
}
/** Rebuilds the pack list, the entries and everything that depends on them (items, feats, traits). */
function hbRefresh() {
  const byPack = new Map(), problems = [];
  for (const s of hbSources()) { const r = hbParse(s.text, s.file, s.from); if (r.skip) continue; problems.push(...(r.problems || [])); if (r.pack) byPack.set(r.pack.id, r.pack); }
  HBP.packs = [...byPack.values()]; HBP.types = {}; HBP.byId = new Map(); HBP.problems = problems;
  for (const p of HBP.packs) { for (const [k, t] of Object.entries(p.types || {})) HBP.types[k] = Object.assign({}, HB_TYPES[k], HBP.types[k], t);
    for (const e of p.entries) { const was = HBP.byId.get(e.id); if (was && was.pack !== p) problems.push({ file: p.file, msg: `${e.n} replaces the entry with the same id from ${was.pack.pack}.`, warn: true }); HBP.byId.set(e.id, e); } }
  HBP.entries = [...HBP.byId.values()];
  HBP.gen++; HBP.vis = ''; // installed by hbSync() at the next render (C may not exist yet at start-up)
}
const hbType = k => HBP.types[k] || HB_TYPES[k] || { n: 'Other abilities', dest: 'abilities', unknown: true };
const hbChars = e => hbList(e.character != null ? e.character : e.pack.character);
const hbNeeds = e => e.requires || e.pack.requires;

/* ---- who is playing: "Playing as" (PREFS.hbAs: '' = the open character, '*' = show everything, else a name) ---- */
const hbAsName = () => PREFS.hbAs === '*' ? '*' : (PREFS.hbAs || C.name || '');
const hbForMe = e => { if (e.pack.profile) return !!(C.profile && C.profile.id === e.pack.profile); const L = hbChars(e); if (!L.length) return true; const as = hbAsName(); return as === '*' || L.some(n => lc(n.trim()) === lc(as.trim())); };
const hbAvailE = e => !hbNeeds(e) || !!C[hbNeeds(e)];
/** Entries this character can use: tied to nobody or to the character played, with their campaign switch on. */
const hbVisible = () => HBP.entries.filter(e => hbForMe(e) && hbAvailE(e));
const hbIsOn = e => e.type === 'gear' ? hbGearOwned(e) : e.type === 'trait' ? C.traits.some(t => lc(t.n) === lc(e.n)) : !!((C.homebrew || {})[e.id] || {}).on;
/** Entries in use (picked, for this character, campaign switch on). */
const hbPicked = () => hbVisible().filter(hbIsOn);

/* ---- install into the rest of the builder: items (55-homebrew.js), feats (FEAT, featPool, featSlots), traits, gear (ITEM) ---- */
function hbInstall() {
  const vis = [...hbVisible(), ...hbGearKept()];
  HB.splice(0, HB.length, ...vis.filter(e => e.type === 'item'));
  for (const [list, map] of [[D.feats, FEAT], [D.traits, TRAIT], [D.items, ITEM]]) { for (let i = list.length - 1; i >= 0; i--) if (list[i].hb) { if (map.get(lc(list[i].n)) === list[i]) map.delete(lc(list[i].n)); list.splice(i, 1); } }
  for (const e of vis) {
    if (!['feat', 'trait', 'gear'].includes(e.type)) continue;
    const [list, map] = { feat: [D.feats, FEAT], trait: [D.traits, TRAIT], gear: [D.items, ITEM] }[e.type];
    if (map.has(lc(e.n))) { HBP.problems.push({ file: e.pack.file, msg: `${e.n}: a ${e.type} with this name is already in the rules, so the homebrew one was left out.`, warn: true }); continue; }
    const rec = e.type === 'gear' ? hbGearRec(e) : { n: e.n, text: e.text || e.summary || '', hb: e.id, tags: ['homebrew'], src: e.pack.pack };
    if (e.type === 'feat') Object.assign(rec, { pre: e.pre || '', ft: ['Homebrew'] });
    else if (e.type === 'trait') Object.assign(rec, { cat: e.cat || 'Homebrew', req: e.req || '' });
    list.push(rec); map.set(lc(e.n), rec);
  }
  HBP.vis = HBP.gen + '|' + vis.map(e => e.id).join(',');
}
// Re-install when the character played or a campaign switch changes what is visible (cheap: compares ids)
function hbSync() { const vis = HBP.gen + '|' + [...hbVisible(), ...hbGearKept()].map(e => e.id).join(','); if (vis !== HBP.vis) { HBP.gen++; hbInstall(); } }

/* ---- what picked entries do ---- */
const hbFx = e => typeof e.effects === 'string' ? [{ fx: e.effects }] : Array.isArray(e.effects) ? e.effects.filter(x => x && x.fx) : [];
const hbEVars = () => { const ci = casterInfo(); return { lvl: C.level, cl: ci ? ci.cl : C.level }; };
const hbSafe = (f, fallback) => { try { return f(); } catch (e) { return fallback; } };
/** Effects of picked entries that go to the sheet (soul kinds, boons...). Items, gear, feats and traits have their own paths. */
function hbEntryEffects() {
  const E = [], V = hbEVars();
  for (const e of hbPicked()) { if (['item', 'gear', 'feat', 'trait'].includes(e.type)) continue;
    for (const x of hbFx(e)) if (hbSafe(() => hbWhen(x.when, V), false)) E.push(...parseEffects(x.fx, `${hbType(e.type).one ? hbType(e.type).n : 'Homebrew'}: ${e.n}${x.src ? ', ' + x.src : ''}`).filter(f => !f.bad)); }
  return E;
}
/** Effect string of a homebrew feat (featEffect, 20-effects.js), or null for other feats. */
function hbFeatFx(name) { const r = FEAT.get(lc(name)); if (!r || !r.hb) return null; const e = HBP.byId.get(r.hb); return e ? hbFx(e).map(x => x.fx).join('; ') : ''; }
/** Granted feat rows for picked homebrew feats (featSlots, 30-calc.js). */
function hbFeatSlots(L) {
  return hbPicked().filter(e => e.type === 'feat' && FEAT.get(lc(e.n)) && FEAT.get(lc(e.n)).hb === e.id && (+e.lvl || 1) <= L)
    .map(e => ({ key: 'hb' + hbSlug(e.id), lvl: +e.lvl || 1, why: 'Homebrew: ' + e.pack.pack, fixed: e.n, noPrereq: 'Granted by homebrew' }));
}
const hbReadouts = e => { const V = hbEVars(); return (e.readouts || []).filter(r => hbSafe(() => hbWhen(r.when, V), false)).map(r => [r.n, hbSafe(() => hbFill(r.v, V), r.v)]); };
/** Picked entries for the sheet and Roll20: [{ e, type, line }]. Feats and traits have their own places; of an item, the powers it has now. */
function hbAbilityRows(now = R) { // now: the worked-out character
  return [...hbPicked().filter(e => hbType(e.type).dest === 'abilities').map(e => {
    const ans = ((C.homebrew || {})[e.id] || {}).ask;
    const line = [e.summary || briefText(e.text || '', 140), ...hbReadouts(e).map(([n, v]) => `${n} ${v}`), e.ask && ans ? `${e.ask} ${ans}` : ''].filter(Boolean).join(' ');
    return { e, type: hbType(e.type).one ? hbType(e.type).n : hbType(e.type).n.replace(/s$/, ''), line };
  }), ...hbItemPowers(now), ...powerRows()]; // and the character's extra powers (57-custom-powers.js)
}

/* ---- picking ---- */
function hbToggle(id, on) {
  const e = HBP.byId.get(id); if (!e) return;
  if (e.type === 'trait') { if (on) { takeTrait(e.n); const t = C.traits.find(x => lc(x.n) === lc(e.n)); if (t && hbFx(e).length) t.effect = hbFx(e).map(x => x.fx).join('; '); } else C.traits = C.traits.filter(t => lc(t.n) !== lc(e.n)); return; }
  if (e.type === 'gear') { hbGearToggle(e, on); return; }
  C.homebrew = C.homebrew || {};
  if (on && hbType(e.type).one) for (const o of hbVisible()) if (o.type === e.type && o !== e && C.homebrew[o.id]) C.homebrew[o.id].on = false;
  const tool = casterToolNow(); // a new caster tool doesn't push out the one in the slot (56-homebrew-slots.js)
  C.homebrew[e.id] = Object.assign({}, C.homebrew[e.id], { on });
  if (on && tool && casterToolNow() !== tool) C.toolSlots = Object.assign({}, C.toolSlots, { caster: tool.id });
}
/** Problems with what is picked: over a pack's limit, two of a pick-one type. */
function hbPickIssues() {
  const out = [], P = hbPicked();
  for (const [k, t] of Object.entries(Object.assign({}, HB_TYPES, HBP.types))) { const n = P.filter(e => e.type === k).length; if (t.one && n > 1) out.push(`Only one ${t.n.toLowerCase()} at a time: ${n} are picked.`); }
  for (const p of HBP.packs) for (const [k, max] of Object.entries(p.limits || {})) { const n = P.filter(e => e.type === k && e.pack === p).length; if (n > max) out.push(`${p.pack} allows ${max} ${hbType(k).n.toLowerCase()}; ${n} are picked.`); }
  return out;
}

/* ---- the homebrew folder (Chrome/Edge) ---- */
async function hbDirHandle(ask) {
  if (!FOLDER_OK) return null;
  const h = await IDB.get('hbDir'); if (!h) return null;
  try { let p = await h.queryPermission({ mode: 'read' }); if (p !== 'granted' && ask) p = await h.requestPermission({ mode: 'read' }); HBP.need = p !== 'granted'; return p === 'granted' ? h : null; }
  catch (e) { return null; }
}
async function hbChooseFolder() {
  let h; try { h = await window.showDirectoryPicker({ id: 'pf1-homebrew', mode: 'read', startIn: 'documents' }); } catch (e) { return false; }
  await IDB.set('hbDir', h); HBP.need = false; await hbReadFolder(h); return true;
}
// Every .json file in the folder and its subfolders (3 levels), as [{ name, text }]
async function hbFolderFiles(dir, path = '', depth = 0, out = []) {
  for await (const [name, h] of dir.entries()) {
    if (name.startsWith('.')) continue;
    if (h.kind === 'directory') { if (depth < 3) await hbFolderFiles(h, path + name + '/', depth + 1, out); }
    else if (/\.json$/i.test(name)) { try { out.push({ name: path + name, text: await (await h.getFile()).text() }); } catch (e) { } }
  }
  return out.sort((a, b) => a.name.localeCompare(b.name));
}
/** Reads the folder again; re-renders only when something changed. */
async function hbReadFolder(h) {
  if (HBP.reading) return; HBP.reading = true;
  try {
    // keep pack files (and broken JSON, to report it); character saves, guides and other JSON in the folder are skipped
    const all = await hbFolderFiles(h); thFromFolder(all); // theme files in the folder (80-theme.js)
    const files = all.filter(f => /"pf1-homebrew\/1"|"entries"\s*:/.test(f.text) || !hbSafe(() => (JSON.parse(f.text), true), false)); const st = hbStore();
    const same = st.dirName === h.name && JSON.stringify(st.folder) === JSON.stringify(files);
    st.folder = files; st.dirName = h.name; st.at = Date.now(); HBP.dirName = h.name; HBP.at = st.at;
    if (!same) { hbStoreSet(st); hbRefresh(); render(); } else if (tab === 'homebrew') render();
  } catch (e) { HBP.problems.push({ file: h.name, msg: 'Could not read the homebrew folder: ' + e.message }); }
  finally { HBP.reading = false; }
}
async function hbLoadFolder(ask) { const h = await hbDirHandle(ask); if (h) await hbReadFolder(h); else if (HBP.need && tab === 'homebrew') render(); }
async function hbUnlink() { await IDB.set('hbDir', null); const st = hbStore(); st.folder = []; st.dirName = ''; hbStoreSet(st); HBP.dirName = ''; HBP.need = false; hbRefresh(); render(); }
/** A pack file added by hand (file picker or dropped on the page). Returns true when the file was a pack. */
function hbTakePack(j, name) {
  if (!j || j.schema !== HB_SCHEMA) return false;
  const st = hbStore(); st.files = st.files.filter(f => f.name !== name).concat({ name, text: JSON.stringify(j) }); hbStoreSet(st);
  hbRefresh(); tab = 'homebrew'; render();
  showRule(`<h3>Homebrew pack added</h3><p><b>${esc(j.pack || name)}</b>: ${(j.entries || []).length} entries, now on the Homebrew tab. It stays in this browser until you remove it there.${FOLDER_OK ? ' Tip: put pack files in your homebrew folder instead and they load by themselves.' : ''}</p>`);
  return true;
}
function hbRemoveFile(name) { const st = hbStore(); st.files = st.files.filter(f => f.name !== name); hbStoreSet(st); hbRefresh(); render(); }

