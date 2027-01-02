/* MF1 Roll20 Helper: live link and the builder over the sheet (v0.6). Runs in the Roll20 game page after helper.js.

   The builder (its own tab, or its copy shown here in a frame) decides what changes; this file only carries it out:
     linkOpen   the sheet's values now, the link's saved state, and the values as they were after the last exchange
     linkNew    starts a link: keeps the state and a full copy of the sheet from before; writes nothing to the sheet. Refused
                ("linked") when the sheet has a link by now: that one, and the character in it, must not be lost
     linkPut    single changes: set these values, add these, take these rows off. Refused ("stale") when it is based on an old
                state or when one of the values it changes no longer says what the builder thought
     linkBack   puts rows back that were taken off (state.trash)        linkFirst  the copy from before linking
     linkEnd    forgets the link, buffs off        linkEnv  settings for the frame        linkChat  posts a roll in the chat
     linkHello  is this character here, and is it linked (asked by a popped-out sheet)
   State is kept in the extension's storage in this browser (bridge-roll20.js), never on the Roll20 sheet, so nobody else
   sees a trace of it. While a sheet is linked its values are compared twice a second; a change tells the builders.

   remember(): when a builder file is loaded onto a sheet, the builder's own character that came with it is kept here too
   (linkM), so linking that sheet later finds the level of every pick. It is not on the sheet either.

   Over the sheet: every open sheet you may edit gets a "My sheet" button. On a linked sheet the builder's own page
   (builder.html in this folder, the same file as the builder) is laid on top at once, with the button to see Roll20's
   sheet; on another one the button opens the builder there to link it. Other players and the GM see Roll20's sheet.
   Roll20 shows a sheet as a window in the game, as a page of its own in a frame (/editor/character/...), or popped out as
   a browser window with that page. findSheets() knows all three. A popped-out window has no game data, so this file only
   lays the builder over it there and passes its requests to the game's tab (BroadcastChannel). When a linked sheet is not
   on screen or its window isn't recognized, a button at the bottom left opens the builder in a window of its own. */
(() => {
  'use strict';
  const H = window.MF1Roll20Helper; if (!H || !H.link || window.__pf1Roll20Link) return; window.__pf1Roll20Link = true;
  const { findPc, hydrateAll, snapshot, waitForGame, $, sleep, POPPED } = H.link, TRASH = 300; // POPPED: this page is one sheet in a window of its own
  const S = v => v == null ? '' : String(v);

  // ---------- storage (through bridge-roll20.js) ----------
  const waiting = new Map(); let pageUrl = '';
  window.addEventListener('message', e => { const m = e.data; if (e.source !== window || !m) return; if (m.pf1h === 'stored' && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } });
  const store = (op, key, val) => new Promise((ok, no) => { const id = 's' + Math.random().toString(36).slice(2) + Date.now(), t = setTimeout(() => { waiting.delete(id); no(new Error('The helper was updated. Reload this Roll20 tab (F5).')); }, 15000);
    waiting.set(id, m => { clearTimeout(t); m.error ? no(new Error('The helper could not save the link: ' + m.error)) : ok(m.val); }); window.postMessage({ pf1h: 'store', op, key, val, id }, '*'); });
  const get = k => store('get', k), put = o => store('set', null, o), drop = l => store('del', l);

  // ---------- the sheet ----------
  const loaded = new Set();
  async function ready(id) { await waitForGame(); const pc = findPc(id); if (!loaded.has(id)) { await hydrateAll(pc); loaded.add(id); } return pc; }
  const values = pc => { const o = {}; for (const a of pc.attribs.models) { const n = a.get('name'); if (n && !(n in o)) o[n] = [S(a.get('current')), S(a.get('max'))]; } return o; };
  const sameValues = (a, b) => { const k = Object.keys(a); if (k.length !== Object.keys(b).length) return false; for (const n of k) if (!b[n] || a[n][0] !== b[n][0] || a[n][1] !== b[n][1]) return false; return true; };
  const opened = {}, seen = {}, links = {}; // links: id -> true for every linked sheet

  // ---------- the layer: buffs and conditions that are on ----------
  /* While something is on in the builder, its numbers lie over the character's own ones on the sheet, for everybody to see. The
     state then has L = { f: { name: { b: [current, max] | null, v: [current, max] } }, rows: { key: { id, f: { name: value } } } }:
     what each value was underneath (b; null: it wasn't there), what was written over it (v), and the rows added to the Buffs
     section. The builder only ever gets to see the sheet without it, so nothing of it can turn into a lasting change. */
  const layers = {}, empty = L => !L || !(Object.keys(L.f).length + Object.keys(L.rows).length), NUM = /[+-]?\d+(?:\.\d+)?/g;
  const rowNames = (o, L) => { const at = Object.values(L.rows).map(r => `repeating_buff_${r.id}_`); return Object.keys(o).filter(n => at.some(p => n.startsWith(p))); };
  /** One value without its layer. Changed since it was written (damage taken, a roll text made new): the same change to what was underneath. */
  function under(s, b, v) {
    if (s === v) return b; const nums = t => S(t).match(NUM) || [], bare = t => S(t).replace(NUM, '#'), [x, y, z] = [s, b === '' ? '0' : b, v === '' ? '0' : v].map(nums);
    if (x.length && x.length === y.length && x.length === z.length && bare(s).trim() === bare(b === '' ? '0' : b).trim()) { let i = 0; const out = S(b === '' ? '0' : b).replace(NUM, m => { const r = Math.round((+m + +x[i] - +z[i]) * 100) / 100; i++; return (/^\+/.test(m) && r >= 0 ? '+' : '') + r; }); return b === '' && out === '0' ? '' : out; }
    return b;
  }
  /** Which entries of the layer were switched off on the sheet itself: a row deleted or unticked, a condition's box cleared. null: none. */
  function switchedOff(o, L) {
    if (empty(L)) return null; const now = (n) => (o[n] || [''])[0], off = [];
    for (const [key, r] of Object.entries(L.rows)) if (now(`repeating_buff_${r.id}_toggle`) !== r.f.toggle || now(`repeating_buff_${r.id}_mods`) !== r.f.mods) off.push(key);
    for (const [n, x] of Object.entries(L.f)) if (n.startsWith('condition_') && now(n) !== x.v[0]) off.push('cond|' + n.slice(10).replace(/_/g, ' '));
    return off.length ? off : null;
  }
  /** The sheet's values without the layer. Was part of it switched off there, the sheet has worked everything out anew: then what was underneath counts as it is. */
  function lifted(o, L) {
    if (empty(L)) return o; const out = Object.assign({}, o), off = switchedOff(o, L); for (const n of rowNames(o, L)) delete out[n];
    for (const [n, { b, v }] of Object.entries(L.f)) { const s = o[n]; if (!s && !off) continue; // deleted there, with its row
      if (off || !b) { if (b) out[n] = b; else delete out[n]; } else out[n] = [0, 1].map(i => under(s[i], b[i], v[i])); }
    return out;
  }
  /** Takes the layer off the sheet itself: every value as it was underneath, our rows gone. */
  async function takeOff(pc, st) {
    const L = st && st.L; delete layers[pc.id]; if (empty(L)) return; const now = values(pc), plain = lifted(now, L), mine = new Set([...Object.keys(L.f), ...rowNames(now, L)]);
    for (const a of pc.attribs.models.filter(a => mine.has(a.get('name')))) { const p = plain[a.get('name')]; if (!p) a.destroy(); else if (S(a.get('current')) !== p[0] || S(a.get('max')) !== p[1]) a.save({ current: p[0], max: p[1] }); }
    st.L = null; await put({ ['link:' + pc.id]: st }); seen[pc.id] = values(pc);
  }
  const err = (code, text) => Object.assign(new Error(text), { code });

  // one change at a time per page, so two builders can't mix
  let line = Promise.resolve(); const inLine = f => (line = line.then(f, f));
  async function tell(id) { const st = await get('link:' + id), ev = { pf1h: 'linkEvent', id, rev: st ? st.rev : -1 }; toFrames(ev); await put({ ['linkEv:' + id]: { rev: ev.rev, at: Date.now() } }); }
  /** Compares every linked sheet with what was last seen; acts once the values have stopped moving. */
  const moving = {};
  async function watch() {
    for (const id of Object.keys(links)) { let pc; try { pc = findPc(id); } catch (e) { continue; } if (!loaded.has(id) || !seen[id]) continue;
      const now = values(pc); if (sameValues(now, seen[id])) { delete moving[id]; continue; }
      if (!moving[id] || !sameValues(moving[id], now)) { moving[id] = now; continue; }
      delete moving[id]; seen[id] = now; tellSheet(id); }
  }
  // the state's rev is unchanged then, so say -1: "look again"
  async function tellSheet(id) { const ev = { pf1h: 'linkEvent', id, rev: -1 }; toFrames(ev); try { await put({ ['linkEv:' + id]: { rev: -1, at: Date.now() } }); } catch (e) { } }

  /** Every value of the sheet is about to be replaced: the layer goes with them. */
  async function forget(pc) { if (empty(layers[pc.id])) return; delete layers[pc.id]; const st = await get('link:' + pc.id); if (st) { st.L = null; await put({ ['link:' + pc.id]: st }); } }
  /** The builder's character that came with a file just loaded onto pc ({ save } or null: a backup or another file). */
  async function remember(pc, save) {
    if (links[pc.id] || (await get('links') || {})[pc.id]) await CMD.linkEnd({ id: pc.id }); // every row was replaced: the old link no longer fits
    if (save) await put({ ['linkM:' + pc.id]: { at: Date.now(), save, sheet: values(pc) } }); else await drop(['linkM:' + pc.id]);
  }
  /** Once per page, with the first change written: the old automatic texts go out of the bio. They are kept beside the link. */
  const tidied = new Set();
  async function tidy(pc) { if (tidied.has(pc.id)) return; tidied.add(pc.id); try { const was = H.link.tidyBio(pc); if (was) await put({ ['linkBio:' + pc.id]: { at: Date.now(), bio: was } }); } catch (e) { console.warn('[MF1 Helper] bio', e); } }
  const CMD = {
    linkHello: async ({ id }) => { await waitForGame(); return { name: S(findPc(id).get('name')), linked: !!links[id] }; },
    linkOpen: ({ id }) => inLine(async () => { const pc = await ready(id), raw = values(pc), state = await get('link:' + id) || null, L = state && state.L; seen[id] = raw; opened[id] = raw; if (state) { links[id] = true; layers[id] = L; }
      return { name: S(pc.get('name')), sheet: lifted(raw, L), raw, off: switchedOff(raw, L), state, known: state ? lifted(await get('linkS:' + id) || raw, L) : null, built: state ? null : await get('linkM:' + id) || null, version: H.version }; }),
    linkNew: ({ id, state }) => inLine(async () => { const pc = await ready(id), all = await get('links') || {}, old = await get('link:' + id); if (old) throw err('linked', 'This sheet is linked already.'); state.rev = 1; all[id] = { name: S(pc.get('name')), at: Date.now() };
      await put({ ['link:' + id]: state, ['linkS:' + id]: opened[id] || values(pc), ['linkB:' + id]: { at: Date.now(), snapshot: snapshot(pc) }, links: all }); links[id] = true; setTimeout(overlays, 0); await tell(id); return { rev: state.rev }; }),
    linkPut: ({ id, rev, ops, state }) => inLine(async () => {
      const pc = await ready(id), st = await get('link:' + id); if (!st) throw new Error('This sheet is no longer linked.');
      const stale = () => err('stale', 'The sheet was changed in the meantime.'); if (st.rev !== rev) throw stale();
      const by = new Map(); for (const a of pc.attribs.models) if (!by.has(a.get('name'))) by.set(a.get('name'), a);
      for (const [n, , , c, m] of ops.set) { const a = by.get(n); if (!a || S(a.get('current')) !== S(c) || S(a.get('max')) !== S(m)) throw stale(); }
      for (const d of ops.del) if (!/^[a-z0-9-]+$/.test(d.sec) || !d.id || S(d.id).length < 4) throw new Error('Unclear which row to take off, so nothing was changed.');
      const drop = ops.drop || { names: [], rows: [] }; for (const id of drop.rows) if (S(id).length < 4 || !/^[\w-]+$/.test(id)) throw new Error('Unclear which buff to take off, so nothing was changed.');
      const layered = new Set(drop.names), ours = n => layered.has(n) || drop.rows.some(x => n.startsWith(`repeating_buff_${x}_`)); // of the layer: goes without a trace
      const before = values(pc), trash = st.trash || [], gone = [];
      for (const d of ops.del) { const p = `repeating_${d.sec}_${d.id}_`, mine = pc.attribs.models.filter(a => S(a.get('name')).startsWith(p)); if (mine.length) { trash.push({ k: d.sec + d.id + Date.now(), at: Date.now(), sec: d.sec, n: d.n, attrs: mine.map(a => [a.get('name'), ...((d.base || {})[a.get('name')] || [S(a.get('current')), S(a.get('max'))])]) }); gone.push(...mine); } } // base: without the layer
      if (gone.length) { st.trash = trash.slice(-TRASH); await put({ ['link:' + id]: st }); } // kept before anything is taken off
      for (const [n, c, m] of ops.set) { const o = {}; if (c != null) o.current = c; if (m != null) o.max = m; by.get(n).save(o); }
      for (const [n, c, m] of ops.add) { const a = by.get(n), o = { current: c, max: m }; if (a) a.save(o); else pc.attribs.create(Object.assign({ name: n }, o)); }
      for (const a of [...gone, ...pc.attribs.models.filter(a => !gone.includes(a) && ours(S(a.get('name'))))]) a.destroy();
      if (ops.add.length) { await sleep(ops.add.length > 40 ? 900 : 150); const have = new Set(pc.attribs.models.map(a => a.get('name'))); for (const [n, c, m] of ops.add) if (!have.has(n)) pc.attribs.create({ name: n, current: c, max: m }); } // Roll20 sometimes drops part of a big write
      if (state.name && state.save && state.save.name && state.save.name !== S(pc.get('name')) && st.save && st.save.name !== state.save.name) pc.save({ name: state.save.name }); // renamed in the builder
      // known: what the sheet says after this. Something typed on Roll20 while this ran is not in it, so it counts as new
      const known = Object.assign({}, before), now = values(pc); for (const [n, c, m] of ops.set) known[n] = [c ?? before[n][0], m ?? before[n][1]]; for (const [n, c, m] of ops.add) known[n] = [c, m]; for (const d of ops.del) for (const n of Object.keys(known)) if (n.startsWith(`repeating_${d.sec}_${d.id}_`)) delete known[n]; for (const n of Object.keys(known)) if (ours(n)) delete known[n];
      const next = Object.assign(st, state, { rev: rev + 1, trash: st.trash || [] }); seen[id] = sameValues(known, now) ? now : known;
      await put({ ['link:' + id]: next, ['linkS:' + id]: known }); layers[id] = next.L; tell(id); await tidy(pc);
      return { rev: next.rev, sheet: lifted(known, next.L), raw: known, trash: next.trash };
    }),
    linkBack: ({ id, k }) => inLine(async () => { const pc = await ready(id), st = await get('link:' + id), t = st && (st.trash || []).find(x => x.k === k); if (!t) throw new Error('That entry is no longer kept.');
      const have = new Set(pc.attribs.models.map(a => a.get('name'))); for (const [n, c, m] of t.attrs) if (!have.has(n)) pc.attribs.create({ name: n, current: c, max: m }); st.trash = st.trash.filter(x => x !== t); st.rev++; await put({ ['link:' + id]: st }); await sleep(150); return { rev: st.rev }; }),
    linkFirst: async ({ id }) => { const b = await get('linkB:' + id); if (!b) throw new Error('No copy from before linking was found.'); return b; },
    linkEnd: ({ id }) => inLine(async () => { const st = await get('link:' + id), L = st && st.L, last = lifted(await get('linkS:' + id) || {}, L); if (!empty(L)) await takeOff(await ready(id), st); if (st && st.save) await put({ ['linkM:' + id]: { at: Date.now(), save: st.save, sheet: last } }); const all = await get('links') || {}; delete all[id]; delete links[id]; await put({ links: all }); await drop(['link:' + id, 'linkS:' + id, 'linkB:' + id, 'linkBio:' + id]); setTimeout(() => { for (const [el, f] of frames) if (f.id === id) close(el); }, 300); toFrames({ pf1h: 'linkOver', id }); return {}; }),
    linkEnv: async ({ env }) => { const old = await get('env') || {}, mode = old['pf1-builder-prefs']; const next = Object.assign({}, old, env); try { if (mode) next['pf1-builder-prefs'] = JSON.stringify(Object.assign(JSON.parse(env['pf1-builder-prefs'] || '{}'), { mode: JSON.parse(mode).mode })); } catch (e) { } await put({ env: next }); return {}; },
    linkChat: ({ id, text }) => inLine(async () => chat(findPc(id), text)),
    async backup({ id }) { await ready(id); return { snapshot: snapshot(findPc(id)) }; },
  };

  // ---------- chat ----------
  /** Types a message into Roll20's chat box and sends it, speaking as the character; what the player was typing stays. */
  async function chat(pc, text) {
    const box = document.getElementById('textchat-input'), txt = box && box.querySelector('textarea'), btn = box && (box.querySelector('#chatSendBtn') || box.querySelector('button, .btn')), as = document.getElementById('speakingas');
    if (!txt || !btn) throw new Error('Roll20\'s chat box was not found. Open the chat tab in Roll20 and roll again.');
    text = asSheet(pc, text);
    const was = txt.value, who = as && as.value, set = (el, v, ev) => { el.value = v; el.dispatchEvent(new Event(ev, { bubbles: true })); };
    if (as) { const o = [...as.options].find(o => o.value === 'character|' + pc.id); if (o) set(as, o.value, 'change'); }
    set(txt, text, 'input'); btn.click(); set(txt, was, 'input'); if (as && as.value !== who) set(as, who, 'change'); return {};
  }

  /** The message with what the sheet's Configuration tab asks for, as its own roll buttons do: whisper to the GM, hide the
      character's name, ask for a modifier on this kind of roll. A setting that was never touched isn't on the sheet. */
  function asSheet(pc, text) {
    if (!text.startsWith('&{template:pc}')) return text;
    const val = n => { const a = pc.attribs.models.find(a => a.get('name') === n); return a ? S(a.get('current')) : null; }, type = (/\{\{type=(\w+)/.exec(text) || [])[1];
    const show = val('rollshowchar'); if (show != null && show !== '[[1]]') text = text.replace('{{showchar=[[1]]}}', '{{showchar=[[0]]}}');
    const ask = (setting, word, dflt) => /^\?\{/.test(val(setting) || '') ? `+?{${(val(word) || dflt).replace(/[{}|]/g, '')}|0}` : '';
    const d20 = { ability: 1, skill: 1, save: 1, initiative: 1, attack: 1 }[type] ? ask('rollmod_' + type, type === 'attack' ? 'ask_atk_modifier' : 'ask_modifier', type === 'attack' ? 'Attack Modifier' : 'Modifier') : '';
    if (d20) text = text.replace(/(\{\{(?:roll\d?|critconfirm\d?)=\[\[1d20[^\]&]*?)(?= &|\]\])/g, '$1' + d20);
    const dmg = type === 'attack' ? ask('rollmod_damage', 'ask_dmg_modifier', 'Damage Modifier') : ''; if (dmg) text = text.replace(/(\{\{(?:roll\d?)?dmg1=\[\[[^\]]*)/g, '$1' + dmg);
    const w = val('whispertype') || ''; return /^(\/w gm |\?\{Whisper)/.test(w) ? w + text : text;
  }

  // ---------- a popped-out sheet and the game's tab ----------
  const air = new BroadcastChannel('pf1-roll20-helper'), asked = new Map();
  /** An event for every frame that shows this sheet, here and in popped-out windows. */
  function toFrames(ev) { for (const f of frames.values()) if (f.id === ev.id && f.el.contentWindow) f.el.contentWindow.postMessage(ev, '*'); air.postMessage({ ev }); }
  const run = (cmd, data) => POPPED ? new Promise((ok, no) => { const n = Math.random().toString(36).slice(2), t = setTimeout(() => { asked.delete(n); no(new Error('The Roll20 game itself isn\'t open in this browser, or it needs a reload (F5). Keep its tab open while you use a popped-out sheet.')); }, cmd === 'linkHello' ? 8000 : 60000);
    asked.set(n, m => { clearTimeout(t); asked.delete(n); m.ok ? ok(m.data) : no(err(m.code, m.error)); }); air.postMessage({ n, cmd, data }); }) : CMD[cmd](data);
  air.onmessage = async e => { const m = e.data; if (m.ev) { if (POPPED) { if (m.ev.pf1h === 'linkOver') for (const [box, f] of frames) { if (f.id === m.ev.id) close(box); } for (const f of frames.values()) if (f.id === m.ev.id && f.el.contentWindow) f.el.contentWindow.postMessage(m.ev, '*'); } return; }
    if (m.res) { if (asked.has(m.res)) asked.get(m.res)(m); return; }
    if (POPPED || !CMD[m.cmd]) return; try { findPc(m.data.id); } catch (x) { return; } // another game's tab answers
    let out; try { out = { ok: true, data: await CMD[m.cmd](m.data) }; } catch (x) { out = { ok: false, error: x.message, code: x.code }; } air.postMessage(Object.assign(out, { res: m.n })); };

  // ---------- requests: from the builder's tab (bridge-roll20.js) and from the frames ----------
  window.addEventListener('message', async e => {
    const m = e.data; if (!m) return;
    if (e.source === window) { if (m.pf1h !== 'cmd' || !/^link/.test(m.cmd) || !CMD[m.cmd]) return; let out; try { out = { ok: true, data: await CMD[m.cmd](m.data || {}) }; } catch (x) { out = { ok: false, error: x.message, code: x.code }; } window.postMessage(Object.assign(out, { pf1h: 'reply', id: m.id }), '*'); return; }
    const f = [...frames.values()].find(f => f.el.contentWindow === e.source); if (!f) return; const send = o => e.source.postMessage(o, '*');
    if (m.pf1h === 'embedReady') f.ready = true; if (m.pf1h === 'embedReady') return send({ pf1h: 'embed', env: await get('env') || {}, link: { id: f.id, name: f.name } });
    if (m.pf1h === 'envSet' && /^pf1-builder/.test(m.k)) return inLine(async () => { const env = await get('env') || {}; if (m.v == null) delete env[m.k]; else env[m.k] = S(m.v); await put({ env }); });
    if (m.pf1h !== 'req') return; let out;
    try { if (!CMD[m.cmd]) throw new Error('That is not possible inside Roll20. Use the builder\'s own tab.'); out = { ok: true, data: await run(m.cmd, Object.assign({}, m.data, { id: f.id })) }; } catch (x) { out = { ok: false, error: x.message, code: x.code }; } // a frame only reaches its own sheet
    send(Object.assign(out, { pf1h: 'res', id: m.id }));
  });

  // ---------- the builder over the sheet ----------
  const frames = new Map(); // the box a frame is in -> { id, name, el, wrap, tab, off, linked, ready }
  const css = `.pf1l-wrap{position:absolute;left:0;right:0;bottom:0;z-index:9000;background:#1d130d;display:flex;flex-direction:column}.pf1l-wrap iframe{border:0;flex:1;width:100%;height:100%}.pf1l-wrap.off{display:none}
.pf1l-tab,.pf1l-pill{background:#7a2e1f;color:#fff;border:0;border-radius:5px;padding:3px 9px;font:600 12px system-ui,sans-serif;cursor:pointer}.pf1l-tab{position:absolute;right:120px;z-index:9001}
.pf1l-pills{position:fixed;left:100px;bottom:8px;z-index:9999;display:flex;gap:6px}.pf1l-pill{padding:6px 10px;border-radius:6px;box-shadow:0 2px 6px #0006}
.pf1l-why{color:#f5ead9;font:14px/1.5 system-ui,sans-serif;padding:18px;max-width:46em}
.pf1l-float{position:fixed;left:6vw;top:5vh;width:min(1150px,70vw);height:88vh;z-index:10500;background:#1d130d;border:1px solid #7a2e1f;border-radius:8px;box-shadow:0 8px 30px #000a;resize:both;overflow:hidden}
.pf1l-bar{height:28px;line-height:28px;padding:0 10px;color:#fff;font:600 13px/28px system-ui,sans-serif;cursor:move;background:#7a2e1f;display:flex;justify-content:space-between}.pf1l-bar .pf1l-own{font-size:12px;margin-right:10px;border:1px solid #fff8;border-radius:4px}.pf1l-bar button{background:none;border:0;color:#fff;font-size:16px;cursor:pointer}`;
  function frame(id, name) { return $('iframe', { src: pageUrl, title: `MF1 builder: ${name}`, allow: 'clipboard-write' }); }
  function close(box) { const f = frames.get(box); if (!f) return; frames.delete(box); f.wrap.remove(); f.tab && f.tab.remove(); if (f.float) box.remove(); }
  const ID = /-[A-Za-z0-9_-]{19}/g, tall = el => el.offsetHeight > 150 && el.offsetWidth > 150, OURS = '.pf1l-wrap, .pf1l-float', LISTS = '#journal, #journalfolderroot, #rightsidebar', INSIDE = 'iframe, .charsheet, .sheetform';
  /** The character a page element shows, from what Roll20 writes on it or, for a sheet's own page, from inside it. */
  function idOf(el) {
    if (el.dataset && el.dataset.characterid) return el.dataset.characterid; if (el.tagName !== 'IFRAME') return '';
    const m = /^iframe_(.+)$/.exec(el.name || el.id || ''); if (m) return m[1];
    try { const w = el.contentWindow; if (w.d20 && w.d20.characterId) return w.d20.characterId; } catch (e) { }
    const at = /\/editor\/(character|popout)/.test(el.src) && el.src.match(ID); return at ? at[at.length - 1] : '';
  }
  /** Every sheet window open in the game: box (the window) -> { id, top (where its content starts) }. */
  function findSheets() {
    const out = new Map(), add = (box, id, part) => { if (!box || out.has(box) || !tall(box)) return; const bar = box.querySelector('.ui-dialog-titlebar');
      out.set(box, { id, bar, top: bar ? bar.offsetTop + bar.offsetHeight : Math.max(0, part.getBoundingClientRect().top - box.getBoundingClientRect().top) }); };
    for (const el of document.querySelectorAll('iframe, [data-characterid]')) { if (el.closest(OURS + ', ' + LISTS)) continue; const id = idOf(el); if (!id) continue;
      const box = el.closest('.ui-dialog') || el.closest('.characterdialog'); if (box) { if (box.querySelector(INSIDE)) add(box, id, el); } else if (el.tagName === 'IFRAME' && tall(el)) add(el.parentElement, id, el); }
    // a window that says no id anywhere: by its title, when exactly one linked character has that name
    for (const box of document.querySelectorAll('.ui-dialog')) { if (out.has(box) || !box.querySelector(INSIDE)) continue; const t = box.querySelector('.ui-dialog-title'), name = t && t.textContent.trim(), ids = name ? Object.keys(links).filter(id => nameOf(id) === name) : []; if (ids.length === 1) add(box, ids[0], box); }
    return out;
  }
  const known = {}; // id -> { name ('' = not yours to edit), at }
  function nameOf(id) { const k = known[id]; if (k && Date.now() - k.at < 5000) return k.name; let name = ''; try { name = S(findPc(id).get('name')) || '(no name)'; } catch (e) { } known[id] = { name, at: Date.now() }; return name; }
  const offKey = id => 'pf1l-off:' + id;
  function lay(box, id, name, linked, { bar, top }) {
    const wrap = $('div', { className: 'pf1l-wrap' }), tab = $('button', { className: 'pf1l-tab', type: 'button' }), f = { id, name, el: frame(id, name), wrap, tab, linked, off: !linked || localStorage.getItem(offKey(id)) === '1', ready: false };
    if (!bar) { top = Math.max(top, 28); wrap.classList.add('nobar'); } // room for the button
    if (getComputedStyle(box).position === 'static') box.style.position = 'relative'; wrap.style.top = top + 'px'; tab.style.top = (bar ? bar.offsetTop + 4 : 3) + 'px'; if (!bar) tab.style.right = '12px';
    f.paint = () => { wrap.classList.toggle('off', f.off); tab.textContent = f.off ? 'My sheet' : 'Roll20 sheet';
      tab.title = !f.off ? 'Show the normal Roll20 sheet' : f.linked ? 'Show the builder over this sheet (only you see it)' : 'This sheet isn\'t linked to the builder yet. Click to link it here (only you see this)'; if (!f.off && !f.el.isConnected) { wrap.append(f.el); watchdog(f); } };
    for (const ev of ['mousedown', 'pointerdown', 'dblclick']) tab.addEventListener(ev, e => e.stopPropagation()); tab.onclick = e => { e.stopPropagation(); e.preventDefault(); f.off = !f.off; if (f.linked) localStorage.setItem(offKey(id), f.off ? '1' : '0'); f.paint(); };
    frames.set(box, f); box.append(wrap, tab); f.paint();
  }
  /** The builder's page says hello when it starts. If it doesn't, say so instead of leaving an empty box. */
  function watchdog(f) { setTimeout(() => { if (f.ready || !f.el.isConnected) return; f.wrap.replaceChildren($('div', { className: 'pf1l-why' }, [$('b', { textContent: 'The builder could not open over this sheet.' }), $('p', { textContent: 'Reload Roll20 (F5) and open the sheet again. If it still doesn\'t open, use the builder in its own tab: the link works there just the same. "Roll20 sheet" above brings the normal sheet back.' })])); }, 20000); }
  /** Roll20's own window for the character, uncovered. */
  function normalSheet(id) {
    localStorage.setItem(offKey(id), '1'); for (const f of frames.values()) if (f.id === id && !f.float) { f.off = true; f.paint(); return; }
    try { const v = findPc(id).view; if (v && typeof v.showDialog === 'function') return v.showDialog(); } catch (e) { console.warn('[MF1 Helper] link', e); }
    alertBox('Open the sheet from Roll20\'s Journal tab.');
  }
  function alertBox(text) { const el = $('div', { className: 'pf1l-pill', textContent: text }); el.style.cssText = 'position:fixed;left:100px;bottom:48px;z-index:10600'; document.body.append(el); setTimeout(() => el.remove(), 7000); }
  function float(id, name) {
    for (const f of frames.values()) if (f.id === id && f.float) return; const box = $('div', { className: 'pf1l-float' }), el = frame(id, name), bar = $('div', { className: 'pf1l-bar' }, [$('span', { textContent: name }), $('span', {}, [Object.assign($('button', { textContent: 'Roll20 sheet', className: 'pf1l-own', title: 'Close this and open the normal Roll20 sheet' }), { onclick: () => { close(box); normalSheet(id); } }), Object.assign($('button', { textContent: '×', title: 'Close' }), { onclick: () => close(box) })])]), wrap = $('div', { className: 'pf1l-wrap' }, [el]);
    wrap.style.top = '28px'; box.append(bar, wrap); frames.set(box, { id, name, el, wrap, float: true }); document.body.append(box);
    bar.onpointerdown = e => { if (e.target !== bar && e.target.tagName === 'BUTTON') return; const r = box.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; bar.setPointerCapture(e.pointerId); el.style.pointerEvents = 'none'; bar.onpointermove = m => { box.style.left = m.clientX - x + 'px'; box.style.top = Math.max(0, m.clientY - y) + 'px'; }; bar.onpointerup = () => { bar.onpointermove = null; el.style.pointerEvents = ''; }; };
  }
  let pills;
  function overlays() {
    for (const box of [...frames.keys()]) if (!box.isConnected) close(box);
    if (!pageUrl) return;
    for (const [box, w] of findSheets()) { const name = nameOf(w.id); if (!name) continue; const f = frames.get(box);
      if (f && f.id !== w.id) close(box); // the window now shows another character
      if (!frames.has(box)) lay(box, w.id, name, !!links[w.id], w); else if (!f.linked && links[w.id]) { f.linked = true; f.off = localStorage.getItem(offKey(w.id)) === '1'; f.paint(); } } // it was linked since
    // a linked sheet that no window here shows
    const open = new Set([...frames.values()].map(f => f.id)), rest = Object.keys(links).filter(id => !open.has(id) && nameOf(id)).slice(0, 3), key = rest.map(id => id + nameOf(id)).join();
    if (!pills) document.body.append(pills = $('div', { className: 'pf1l-pills' })); if (pills.dataset.key === key) return; pills.dataset.key = key;
    pills.replaceChildren(...rest.map(id => Object.assign($('button', { className: 'pf1l-pill', type: 'button', textContent: 'My sheet: ' + nameOf(id), title: 'Open the builder for this linked sheet in a window here (only you see it)' }), { onclick: () => float(id, nameOf(id)) })));
  }
  /** A sheet popped out into a browser window: the builder over the whole page. */
  async function popped() {
    let id = ''; for (let i = 0; i < 60 && !id; i++) { const at = location.href.match(ID), el = document.querySelector('[data-characterid]'); id = window.d20 && window.d20.characterId || (el && el.dataset.characterid) || (at && at[at.length - 1]) || ''; if (!id) await sleep(500); }
    if (!id) return; for (;;) { let h; try { h = await run('linkHello', { id }); } catch (e) { await sleep(5000); continue; } // the game's tab isn't there, or this character isn't yours
      const f = frames.get(document.body); if (!f) lay(document.body, id, h.name, h.linked, { bar: null, top: 0 }); else if (!f.linked && h.linked) { f.linked = true; f.off = localStorage.getItem(offKey(id)) === '1'; f.paint(); }
      const g = frames.get(document.body); g.wrap.style.position = g.tab.style.position = 'fixed'; await sleep(3000); }
  }
  H.link.open = pc => float(pc.id, S(pc.get('name'))); H.link.linked = id => !!links[id]; Object.assign(H.link, { remember, forget, plain: pc => empty(layers[pc.id]) ? null : lifted(values(pc), layers[pc.id]) }); // plain: for backups, the sheet without buffs that are on

  (async () => {
    document.head.append($('style', { textContent: css }));
    if (POPPED) { try { pageUrl = await store('url'); await popped(); } catch (e) { console.warn('[MF1 Helper] link', e); } return; }
    await waitForGame().catch(() => { });
    try { pageUrl = await store('url'); for (const id of Object.keys(await get('links') || {})) { try { findPc(id); } catch (e) { continue; } links[id] = true; layers[id] = ((await get('link:' + id)) || {}).L; await ready(id); seen[id] = values(findPc(id)); tellSheet(id); } } catch (e) { console.warn('[MF1 Helper] link', e); }
    for (;;) { try { await watch(); overlays(); } catch (e) { console.warn('[MF1 Helper] link', e); } await sleep(500); }
  })();
})();
