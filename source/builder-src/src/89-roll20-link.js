/* ---------- Roll20: live link ----------
   "Link to Roll20" ties this character to one Roll20 sheet (needs the MF1 Roll20 Helper v0.6.0 or newer, link.js there). The same
   code runs in the builder's own tab and in the copy the helper lays over the sheet inside Roll20 (EMBEDDED).

   Rules the link keeps, because a player's sheet must never lose anything by accident:
   1. Linking reads the whole Roll20 sheet first (88-roll20-read.js), saves a backup and writes nothing to it.
   2. After that only changes are written. E is what the builder expected the sheet to say after the last exchange; the
      sheet gets the difference between E and what the builder says now (lkDiff), never a whole new sheet.
      A number goes up or down by as much as it did here, so a sheet's own extra +1 stays. A text is only replaced while it
      still is what the builder wrote. Rows the builder doesn't know are never touched.
   3. A row is taken off only when it was taken off here, and it can be put back. More than LK_ASK rows at once waits for a yes.
   4. The link belongs to the character (C.r20). Opening, making or loading another one pauses it.

   What the helper keeps per linked sheet (its own storage in this browser, not the Roll20 sheet): the state
   { rev, save (the builder character), E, map (row key -> Roll20 row id), trash (rows taken off) } and the sheet's values
   as they were after the last exchange (known). When the two differ, something was changed on Roll20: lkTake() brings it over.
   Every write names the rev it is based on; the helper refuses an old one, so two open builders can't undo each other. */
const EMBEDDED = !!window.MF1_EMBED;
const LK_ASK = 3;
const LK = { on: false, id: '', tab: null, name: '', state: null, sheet: {}, busy: false, again: false, timer: 0, status: '', bad: '', ask: null, approved: false, games: [], review: null, news: [], toast: 0 };
/** What a character says about itself, without the play state: to tell whether two are the same. */
const lkSaid = c => { const o = JSON.parse(lkBare(c)); for (const k of ['play', 'used', 'art', 'exported', 'computed', 'builder']) delete o[k]; return lkText(o); };
const lkHere = () => EMBEDDED || r20HelperHere();
const lkBare = c => { const o = Object.assign({}, c); delete o.r20; delete o.rev; return lkText(o); };
/** JSON with the fields of every object in the same order: the extension's storage hands them back sorted. */
const lkText = o => JSON.stringify(o, (k, v) => v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a < b ? -1 : 1)) : v);
/** Inside Roll20 a linked sheet opens as a character sheet, the first time. */
const lkShowSheet = () => { if (EMBEDDED && !LK.shown) { LK.shown = true; goEmbedView('sheet', false); } }; // the first time; render() follows
const lkMine = () => LK.on && !!C.r20 && C.r20.id === LK.id;

/** A request about the linked sheet. If its Roll20 tab was reopened, the sheet is looked up again once. */
async function lkAsk(cmd, data = {}) {
  const ask = () => r20Ask(cmd, Object.assign({ id: LK.id }, data), LK.tab, 60000);
  if (EMBEDDED || LK.tab != null) { try { return await ask(); } catch (e) { if (EMBEDDED || !/was closed|no longer edit/.test(e.message)) throw e; } }
  const g = (await r20Ask('list', null, undefined, 40000)).find(g => g.characters.some(c => c.id === LK.id));
  if (!g) { const e = new Error(`The game with "${LK.name}" isn't open. Open it on Roll20; changes made here wait until then.`); e.code = 'no-tab'; throw e; }
  LK.tab = g.tab; return ask();
}

/* ----- what to write ----- */
const lkSame = (a, b) => S(a).replace(/\r\n/g, '\n').trim() === S(b).replace(/\r\n/g, '\n').trim();
/** The sheet's next value when the builder's went from a to b and the sheet says s. undefined: leave it. */
function lkNext(s, a, b) {
  if (lkSame(a, b)) return undefined;
  if (s == null || S(s).trim() === '') return S(b);
  const [x, y, z] = [s, a, b].map(r20Num); if (x != null && y != null && z != null) return S(Math.round((x + z - y) * 100) / 100);
  return lkSame(s, a) ? S(b) : undefined;
}
const lkBase = n => lc(S(n).replace(/\s*\([^()]*\)$/, '')); // "Aromatic Pocket Infuser (Haste)" without what is in it
/** Operations that bring the sheet from E to X: { set: [[name, current|null, max|null, and what the sheet says now, twice]], add: [[name, current, max]], del: [{ id, sec, n }], map, kept: [name] }.
    skip: names that were just changed on Roll20 (they are already right there). */
function lkDiff(E, X, map0, sheet, skip = new Set()) {
  const ops = { set: [], add: [], del: [], map: Object.assign({}, map0), kept: [] };
  const field = (name, a, b) => { if (skip.has(name)) return; const s = sheet[name], [c, m] = [0, 1].map(i => lkNext(s && s[i], (a || ['', ''])[i], b[i]));
    if (c === undefined && m === undefined) { if (s && [0, 1].some(i => !lkSame((a || ['', ''])[i], b[i]) && !lkSame(s[i], b[i]))) ops.kept.push(name); return; }
    if (s) { if ((c !== undefined && !lkSame(c, s[0])) || (m !== undefined && !lkSame(m, s[1]))) ops.set.push([name, c ?? null, m ?? null, s[0], s[1]]); } else ops.add.push([name, c ?? '', m ?? '']); };
  for (const [n, b] of Object.entries(X.f)) field(n, E.f[n], b);
  for (const [n, a] of Object.entries(E.f)) if (!(n in X.f)) field(n, a, a.map(x => r20Num(x) != null ? '0' : ''));
  const was = new Map(E.rows.map(r => [r.key, r])), now = new Map(X.rows.map(r => [r.key, r]));
  let gone = E.rows.filter(r => !now.has(r.key)), fresh = X.rows.filter(r => !was.has(r.key));
  const inRow = (id, sec, f0, f1) => { for (const [k, b] of Object.entries(f1)) field(`repeating_${sec}_${id}_${k}`, f0[k], b); };
  // one row out and one in, in the same list: it was renamed ("Longsword" to "+1 longsword"), so its own notes and count stay
  for (const sec of new Set(gone.map(r => r.sec))) { const g = gone.filter(r => r.sec === sec), a = fresh.filter(r => r.sec === sec); if (g.length !== 1 || a.length !== 1 || !map0[g[0].key] || (/^spell-/.test(sec) && !(sec === 'spell-like' && lkBase(g[0].n) === lkBase(a[0].n)))) continue; // spell-like: another potion in the same item
    const id = map0[g[0].key]; ops.map[a[0].key] = id; delete ops.map[g[0].key]; inRow(id, sec, g[0].f, a[0].f); gone = gone.filter(r => r !== g[0]); fresh = fresh.filter(r => r !== a[0]); }
  for (const r of X.rows) { const a = was.get(r.key), id = map0[r.key]; if (a && id) inRow(id, r.sec, a.f, r.f); }
  for (const r of gone) { const id = map0[r.key]; delete ops.map[r.key]; if (id) ops.del.push({ id, sec: r.sec, n: r.n }); }
  if (fresh.length) { const used = new Set(Object.values(ops.map)), P = r20Parse(sheet); r20KeyRows(P.rows);
    for (const r of fresh) {
      const there = P.rows.find(x => !used.has(x.id) && x.sec === r.sec && lc(x.n) === lc(r.n)), id = there ? there.id : r20Id(); used.add(id); ops.map[r.key] = id; // a row of that name is already there: it is this one
      if (!there) for (const [k, b] of Object.entries(r.f)) ops.add.push([`repeating_${r.sec}_${id}_${k}`, S(b[0]), S(b[1])]);
    } }
  return ops;
}
/** Which Roll20 row each of the builder's rows is, by section, name and count. */
function lkMapRows(X, sheet) { const P = r20Parse(sheet), by = new Map(r20KeyRows(P.rows).map(r => [r.key, r.id])), map = {}; for (const r of X.rows) if (by.has(r.key)) map[r.key] = by.get(r.key); return map; }

/* ----- builder -> Roll20 ----- */
function lkSchedule(ms = 350) { clearTimeout(LK.timer); LK.timer = setTimeout(lkPush, ms); }
function lkAfterRender() {
  lkPaint(); if (!LK.on || LK.review) return;
  if (!lkMine()) return;
  if (lkBare(C) !== LK.saved) { C.r20.dirty = true; save(); lkSchedule(); }
  else if (LK.ask) { LK.ask = null; LK.status = 'ok'; delete C.r20.dirty; clearTimeout(LK.timer); lkCloseAsk(); lkPaint(); } // undone, so there is nothing to ask any more
}
async function lkPush(skip) {
  if (!lkMine() || LK.review) return; if (LK.busy) { LK.again = true; return; }
  if (LK.ask) { LK.ask = null; lkCloseAsk(); }
  const X = r20Expect(), ops = lkDiff(LK.state.E, X, LK.state.map, LK.sheet, skip instanceof Set ? skip : undefined), bare = lkBare(C);
  if (ops.del.length > LK_ASK && !LK.approved) { LK.ask = ops.del; LK.status = 'ask'; lkPaint(); return lkAskView(); }
  if (LK.approved === 'keep') { ops.del = []; }
  LK.approved = false;
  LK.busy = true; LK.status = 'busy'; lkPaint();
  try {
    const wire = layWire(ops, LK.sheet, LK.raw, LK.state.L); // buffs that are on (89-roll20-layer.js)
    const now = Date.now(), state = { E: X, map: ops.map, L: wire.L, save: Object.assign({}, C, { r20: { id: LK.id, name: LK.name, rev: LK.state.rev + 1, at: now } }), builder: BUILDER_VERSION, name: LK.name, at: now };
    const r = await lkAsk('linkPut', { rev: LK.state.rev, ops: wire.ops, state });
    Object.assign(LK.state, state, { rev: r.rev, trash: r.trash }); LK.saved = bare; LK.sheet = r.sheet; LK.raw = r.raw || r.sheet;
    if (lkMine()) { C.r20.rev = r.rev; C.r20.at = now; delete C.r20.dirty; if (lkBare(C) !== bare) C.r20.dirty = true; save(); }
    LK.status = 'ok'; LK.bad = '';
    if (ops.del.length) lkToast(`Taken off the Roll20 sheet: ${ops.del.map(d => d.n || d.sec).join(', ')}.`, 'lkBack', 'Put back');
    lkFile();
  } catch (e) {
    if (e.code === 'stale' || /changed in the meantime/.test(e.message)) { LK.busy = false; return lkTake(); }
    LK.status = 'bad'; LK.bad = e.message; if (e.code === 'no-tab' || e.code === 'reload') setTimeout(() => { if (LK.status === 'bad') lkTake(); }, 15000);
  } finally { LK.busy = false; lkPaint(); }
  if (LK.again) { LK.again = false; lkSchedule(50); }
}

/* ----- Roll20 -> builder ----- */
/** Looks at the sheet and brings over what was changed there or in another builder. */
async function lkTake() {
  if (!LK.on || LK.review) return; if (LK.busy) { setTimeout(lkTake, 400); return; } LK.busy = true; let again = null;
  try {
    const r = await lkAsk('linkOpen'); if (!r.state) { LK.on = false; LK.status = ''; return lkToast('This link was ended elsewhere.'); }
    if (r.state.rev !== LK.state.rev) { // another builder wrote: its character is the newer one
      const mine = lkMine(), page = window.scrollY; LK.state = r.state; if (mine) { if (C.r20.dirty && lkBare(C) !== LK.saved) { confirmReplace(); lkToast('Both builders were changed at the same moment; the other one was first. "Undo replace" has the change from here.'); }
        C = fromSaved(JSON.parse(JSON.stringify(r.state.save))); LK.saved = lkBare(C); LK.sheet = r.known; renderNow(); window.scrollTo(0, page); }
    }
    LK.sheet = r.sheet; LK.raw = r.raw; LK.status = 'ok'; LK.bad = '';
    if (lkMine()) { again = lkRemote(r.known || {}, r.sheet); if (r.off) { laySwitchedOff(r.off); again = again || new Set(); } }
  } catch (e) { LK.status = 'bad'; LK.bad = e.message; if (e.code === 'no-tab' || e.code === 'reload') setTimeout(() => { if (LK.status === 'bad') lkTake(); }, 15000); }
  finally { LK.busy = false; lkPaint(); }
  if (lkMine()) { if (again) { lkPush(again); if (LK.news.length) lkToast(LK.news[0].text); } else if (C.r20.dirty) lkPush(); }
}
/** Puts what changed on Roll20 (values was -> now) into C. Returns the names that changed, or null. */
function lkRemote(was, now) {
  const names = [...new Set([...Object.keys(was), ...Object.keys(now)])].filter(n => { const a = was[n], b = now[n]; return !a || !b || a[0] !== b[0] || a[1] !== b[1]; }).filter(n => !n.startsWith('_reporder_')); if (!names.length) return null;
  const changed = new Set(names), num = (o, n, i = 0) => o[n] ? r20Num(o[n][i]) || 0 : 0, d = (n, i = 0) => num(now, n, i) - num(was, n, i), cur = n => S((now[n] || [''])[0]).trim(), news = [], tell = t => news.push(t);
  const active = document.activeElement, keep = active && active.id, P0 = r20Parse(was), P1 = r20Parse(now); r20KeyRows(P0.rows); r20KeyRows(P1.rows); const has = n => changed.has(n);
  // hit points and other play values
  const pl = playState(); if (has('hp') && d('hp')) { const v = (pl.hp == null ? R.hp.main : pl.hp) + d('hp'); pl.hp = v === R.hp.main ? null : v; tell(`Hit points ${v}`); }
  if (has('hp_temp')) pl.temp = Math.max(0, (+pl.temp || 0) + d('hp_temp')); if (has('nonlethaldmg')) pl.nonlethal = Math.max(0, (+pl.nonlethal || 0) + d('nonlethaldmg'));
  const coins = ['pp', 'gp', 'sp', 'cp'].reduce((t, c, i) => t + d('money_' + c) * [10, 1, 0.1, 0.01][i], 0); if (coins) { C.wealth = Math.round(((+C.wealth || 0) + coins) * 100) / 100; tell(`Money ${sgn(coins)} gp`); }
  // who, scores, skill ranks
  for (const [k, f] of [['character_name', 'name'], ['player', 'player'], ['deity', 'deity']]) if (has(k) && cur(k)) C[f] = cur(k);
  if (has('languages')) { takeLanguages(cur('languages')); tell('Languages'); }
  if (has('alignment')) { const al = Object.keys(ALIGN_NAMES).find(k => lc(ALIGN_NAMES[k]) === lc(cur('alignment'))); if (al) C.alignment = al; }
  for (const k of ['age', 'gender', 'height', 'weight']) if (has(k)) C.looks = Object.assign({}, C.looks, { [k]: cur(k) });
  for (const a of ABIL) { const k = r20Abil(a) + '_base'; if (has(k) && d(k)) { C.pointBuy[a] = (+C.pointBuy[a] || 10) + d(k); tell(`${ABIL_NAMES[a]} ${sgn(d(k))}`); } }
  const sk = P => new Map(r20SheetSkills(P).map(s => [s.n, s])), s0 = sk(P0), s1 = sk(P1), skills = {}; for (const [n, s] of s1) { const o = s0.get(n) || { ranks: 0, total: null }; if (s.ranks !== o.ranks) { C.skills[n] = Math.max(0, (+C.skills[n] || 0) + s.ranks - o.ranks); tell(`${n}: ${s.ranks} ranks`); } if (s.total != null && s.total !== o.total) skills[n] = s.total; }
  // rows
  const ids0 = new Map(P0.rows.map(r => [r.id, r])), ids1 = new Map(P1.rows.map(r => [r.id, r])), keyOf = Object.fromEntries(Object.entries(LK.state.map).map(([k, id]) => [id, k])), uses = r20UseKeys(R); R = calc();
  for (const r of P1.rows) { const old = ids0.get(r.id), v = k => S((r.f[k] || [''])[0]);
    if (r.sec === 'spell-like' && old) { const u = uses.get(lc(r.n)), n = `repeating_spell-like_${r.id}_perday`; if (u && has(n)) { const x = Math.max(0, (+C.used[u] || 0) + d(n)); if (x) C.used[u] = x; else delete C.used[u]; tell(`${r.n}: ${x} used`); } continue; }
    if (/^skill/.test(r.sec)) continue;
    if (!old || (!old.n && r.n && !keyOf[r.id])) { if (!r.n) continue; // Roll20 adds an empty row first; its name comes later
      const take = /^spell-\d$/.test(r.sec) ? () => r20TakeSpell(r, r.n, v) : R20_TAKE[r.sec] && (() => R20_TAKE[r.sec](r.n, v)); if (take && take()) { R = calc(); tell(`Added on Roll20: ${r.n}`); } else tell(`"${r.n}" was added on Roll20. The builder doesn't know it, so it stays only there.`); }
    else if (keyOf[r.id] && old.n !== r.n && r.n) { if (r.sec === 'gear') { const g = C.gear.find(g => lc(g.item) === lc(old.n)); if (g) { g.item = r.n; tell(`${old.n} is now ${r.n}`); R = calc(); continue; } } tell(`"${old.n}" was renamed "${r.n}" on Roll20. The builder keeps its own name.`); } }
  for (const r of P0.rows) if (!ids1.has(r.id) && keyOf[r.id]) { const key = keyOf[r.id]; delete LK.state.map[key]; news.push({ text: `"${r.n}" was deleted on Roll20. It is still in the builder.`, row: { sec: r.sec, n: r.n } }); }
  // totals: what the sheet's own sums changed by, and the builder's didn't, is a bonus typed in on Roll20
  R = calc(); const want = {}; for (const k of Object.keys(R20_TOTALS)) { const i = R20_TOTALS[k][4] ? 1 : 0; if (now[k] && was[k] && d(k, i)) want[k] = num(now, k, i); }
  for (const x of r20MatchTotals(want, skills)) tell(`${x.what} is ${x.sheet} on Roll20 (rules: ${x.rules})`);
  R = calc(); LK.news = [...news.map(n => Object.assign({ at: Date.now() }, typeof n === 'string' ? { text: n } : n)), ...LK.news].slice(0, 60);
  renderNow(); if (keep) document.getElementById(keep)?.focus({ preventScroll: true });
  return changed;
}

/* ----- making a link ----- */
function lkBusy(t) { showRule(`<h3>Link to Roll20</h3><p>${t}</p>`); }
const lkFail = (e, again = 'lkStart') => showRule(`<h3>Link to Roll20</h3><div class="issue">${esc(e.message)}</div><p><button class="btn pri" data-act="${again}">Try again</button></p>`);
async function lkStart() {
  if (EMBEDDED && !LK.on) return lkPickOwn();
  if (LK.on && lkMine()) return lkPanel();
  if (!lkHere()) return showRule(`<h3>Link to Roll20</h3>${r20NoHelper().replace(', so it made a file instead of sending straight to your sheet', '')}`);
  lkBusy('Looking for your Roll20 game…');
  try { LK.games = await r20Ask('list', null, undefined, 40000); } catch (e) { return lkFail(e); }
  if (!LK.games.some(g => g.link && parseFloat(g.version) >= 0.6)) return showRule('<h3>Link to Roll20</h3><div class="issue">Linking needs the MF1 Roll20 Helper v0.6 or newer. Update it (its folder next to the builder), click the reload arrow on its card, then reload this page and Roll20 (F5).</div>');
  const all = LK.games.flatMap(g => g.characters.map(c => ({ ...c, tab: g.tab, game: g.game }))), me = lc(C.name);
  showRule(`<h3>Link to Roll20</h3><p class="small">Pick your sheet. It is <b>read first</b>, everything on it included, and you see what was found. Nothing is written to it before you say so.</p>
    <table class="tbl"><tbody>${all.sort((a, b) => (lc(b.name) === me) - (lc(a.name) === me) || a.name.localeCompare(b.name)).map(c => `<tr><td><a href="#" data-act="lkPick" data-id="${esc(c.id)}" data-tab="${c.tab}"><b>${esc(c.name)}</b></a> <span class="small mut">${esc(c.game)}</span></td></tr>`).join('') || '<tr><td>You can\'t edit any character in that game.</td></tr>'}</tbody></table>`);
}
/** Reads the picked sheet. A sheet that is linked already just opens. */
async function lkPick(id, tab, name) {
  const turn = LK.turn = (LK.turn || 0) + 1, late = () => turn !== LK.turn; // late: picked again in the meantime, so that one goes on
  Object.assign(LK, { id, tab, name, on: false, review: null, news: [] }); lkPaint(); lkBusy(`Reading <b>${esc(name || 'the sheet')}</b> from Roll20…`);
  let r; try { r = await lkAsk('linkOpen'); } catch (e) { return late() || lkFail(e); } if (late()) return;
  if (!r.raw) return lkFail(new Error('This needs the MF1 Roll20 Helper v0.6 or newer. Click the reload arrow on its card, then reload this page and Roll20 (F5).'));
  LK.name = r.name; LK.read = r;
  if (r.state) {
    const before = C; try { return lkOpen(r); } catch (e) { if (e.message !== TOO_EARLY) throw e; C = before; } // needs a text the page hasn't read yet: a moment later, then
    await pageRead(); return late() || lkOpen(r);
  }
  await pageRead(); if (late()) return;
  const made = r.built, twin = !EMBEDDED && lc(C.name) === lc(r.name); // made: the character this sheet was sent from (the helper kept it)
  if (made && (!twin || lkSaid(C) === lkSaid(fromSaved(JSON.parse(JSON.stringify(made.save)))))) return lkReview(made.save, made.sheet);
  if (twin) return showRule(`<h3>Is "${esc(C.name)}" here the same character?</h3><p>You have a character with that name open in the builder.</p>
    <p><button class="btn pri" data-act="lkBase">Yes, bring over what's different on Roll20</button></p><p class="small mut">Keeps what a Roll20 sheet can't tell, such as when each level increase was taken.</p>
    <p><button class="btn" data-act="${made ? 'lkMade' : 'lkNew'}">No, ${made ? 'use the character this sheet was sent from' : 'build it from the Roll20 sheet only'}</button></p>`);
  lkReview(null);
}
/** Inside Roll20: the one sheet this copy lies over. A character only shows here once it is the linked one (body.unlinked until then). */
const lkPickOwn = () => { const w = window.MF1_EMBED_FOR || {}; return lkPick(w.id, null, w.name).catch(e => { LK.on = false; lkPaint(); console.error(e); lkFail(e); }); };
/** Opens a sheet that is linked already, here or in another builder. */
function lkOpen(r) {
  const mine = C.r20 && C.r20.id === LK.id, older = r.state.builder !== BUILDER_VERSION; LK.state = r.state; LK.on = true; LK.sheet = r.sheet; LK.raw = r.raw || r.sheet;
  if (mine && C.r20.rev === r.state.rev) LK.saved = lkBare(fromSaved(JSON.parse(JSON.stringify(r.state.save)))); // the same, or changed here since
  else {
    if (mine && C.r20.dirty) confirmReplace(); else if (!mine && !EMBEDDED) confirmReplace(); // "Undo replace" has what was open
    if (mine && C.r20.dirty) lkToast('This sheet was changed somewhere else since, so that newer version is open. "Undo replace" has the one from here.');
    C = fromSaved(JSON.parse(JSON.stringify(r.state.save))); C.r20 = { id: LK.id, name: LK.name, rev: r.state.rev, at: r.state.at }; ensureLevels(C); LK.saved = lkBare(C);
  }
  document.getElementById('rule').classList.remove('on'); if (typeof hideStartBar === 'function') hideStartBar(); lkShowSheet(); renderNow();
  lkTake().then(() => older && pageRead()).then(() => { if (older && LK.on && LK.status === 'ok') lkPush(); }); // another version wrote the sheet last: its wording is brought up to date now, not at the next change. Once per opening, so two versions can't take turns
}
const LK_SECS = { feats: 'Feat', abilities: 'Ability', gear: 'Gear', acitems: 'Armor', attacks: 'Attack', buff: 'Buff', metamagic: 'Metamagic', 'spell-like': 'Limited use' };
const lkSec = s => LK_SECS[s] || (/^spell-/.test(s) ? 'Spell' : /^skill/.test(s) ? 'Skill' : 'Other');
const lkExtras = l => l.length ? `<details ${l.length < 9 ? 'open' : ''}><summary><b>${l.length} only on Roll20</b> <span class="small mut">kept there as they are; the builder never changes them</span></summary><table class="bd">${l.map(x => `<tr><td class="small mut">${lkSec(x.sec)}</td><td>${x.text ? `<details><summary>${esc(x.n)}</summary><div class="small" style="white-space:pre-wrap">${esc(x.text)}</div></details>` : esc(x.n)}</td></tr>`).join('')}</table></details>` : '';
function lkReview(base, sent) {
  const old = C, oldR = R; let rep;
  try { rep = r20Port(LK.read.sheet, base, sent); } catch (e) { console.error(e); C = old; R = oldR; return lkFail(new Error('The sheet could not be read: ' + e.message + '. Nothing was changed.')); }
  const found = C, X = r20Expect(), map = lkMapRows(X, LK.read.sheet), only = X.rows.filter(r => !map[r.key]);
  LK.review = { C: found, rep, X, map, only }; C = old; R = oldR;
  const count = s => withChar(found, () => s === 'feats' ? chosenFeats().length : found.gear.length);
  showRule(`<h3>Read from Roll20: ${esc(found.name)}</h3><p>${esc(withChar(found, () => classSummary()))} · ${count('feats')} feats · ${count('gear')} pieces of gear · ${rep.matched} of ${rep.rows} entries on the sheet recognized. <b>Nothing has been written to Roll20.</b></p>
    ${rep.notes.length ? `<ul class="small">${rep.notes.map(n => `<li>${esc(n)}</li>`).join('')}</ul>` : ''}
    ${lkExtras(rep.extras)}
    ${rep.differs.length ? `<details><summary><b>${rep.differs.length} number${rep.differs.length > 1 ? 's differ' : ' differs'} from the rules</b> <span class="small mut">your sheet's numbers are kept</span></summary><table class="bd"><tr><th></th><th class="n">Roll20</th><th class="n">Rules</th></tr>${rep.differs.map(x => `<tr><td>${esc(x.what)}</td><td class="n">${x.sheet}</td><td class="n">${x.rules}</td></tr>`).join('')}</table><p class="small mut">Each difference is a bonus called "${FROM_R20}" on the Skills and Gear tabs. Remove one there to use the rules' number.</p></details>` : ''}
    ${only.length ? `<details ${only.some(r => r.sec === 'spell-like') ? 'open' : ''}><summary><b>${only.length} only in the builder</b> <span class="small mut">not on the sheet</span></summary><p class="small">${only.map(r => `${lkSec(r.sec)}: ${esc(r.n)}`).join('; ')}</p><label class="small"><input type="checkbox" id="lkAdd"> Add these to the Roll20 sheet too</label></details>` : ''}
    <p class="small">A backup of the Roll20 sheet is saved to your computer first.${EMBEDDED ? '' : ' The character open here now can be brought back with "Undo replace".'}</p>
    <p><button class="btn pri" id="lkGo" data-act="lkGo">Link it</button> <button class="btn" data-act="lkCancel">Cancel</button></p>`);
  document.getElementById('lkGo')?.focus();
}
async function lkGo() {
  const v = LK.review; if (!v) return; const add = !!document.getElementById('lkAdd')?.checked, dir = EMBEDDED ? null : await archiveDir(true); lkBusy('Saving the backup…'); let where;
  try { const b = await lkAsk('backup'); where = await writeArchive(dir, archivedFileName(LK.name), b.snapshot); } catch (e) { LK.review = null; return lkFail(new Error('The backup could not be saved, so nothing was linked: ' + e.message)); }
  confirmReplace(); C = v.C; C.r20 = { id: LK.id, name: LK.name, rev: 0, at: Date.now() };
  // rows that are only in the builder count as "not there yet" when they are to be added; otherwise the link leaves them out
  const E = add ? { f: v.X.f, rows: v.X.rows.filter(r => v.map[r.key]) } : v.X;
  LK.linking = true; LK.state = { rev: 0, E, map: v.map, trash: [], extras: v.rep.extras }; LK.sheet = LK.read.sheet; LK.raw = LK.read.raw;
  try { const r = await lkAsk('linkNew', { state: Object.assign({}, LK.state, { save: C, name: LK.name, builder: BUILDER_VERSION, at: Date.now() }) }); LK.state.rev = C.r20.rev = r.rev; if (!EMBEDDED) await lkSendLook(); }
  catch (e) { LK.review = null; if (e.code !== 'linked') return lkFail(e); lkToast('This sheet was linked somewhere else in the meantime, so that character is open.'); return lkPick(LK.id, LK.tab, LK.name); }
  finally { LK.linking = false; }
  LK.review = null; LK.on = true; LK.saved = add || bfActive().length ? '' : lkBare(C); LK.status = 'ok'; if (typeof hideStartBar === 'function') hideStartBar(); lkShowSheet(); renderNow();
  if (!EMBEDDED) setTimeout(() => { noting(() => sheetPages(R)); keepStep(); lkSendLook().catch(() => { }); }); // now, because the player goes to Roll20 next: the texts of the sheet, so that it opens quickly there
  showRule(`<h3>Linked ✓</h3><p><b>${esc(LK.name)}</b> on Roll20 and this page now follow each other. Backup: ${where}.</p>${lkFileLine()}<p class="small">${EMBEDDED ? 'The builder now covers this sheet for you; "Roll20 sheet" at the top shows the normal one.' : 'Now open the sheet in Roll20: the builder covers it for you, with a button to see the normal sheet. If it isn\'t open or can\'t be covered, use "My sheet" at the bottom left of the game.'} Everyone else sees the normal sheet.</p>`); lkFile();
}
/** Themes, homebrew packs and settings of this browser for the copy inside Roll20, which can't read this page's storage. */
const lkSendLook = () => { const env = {}; try { for (const k of Object.keys(localStorage)) if (k.startsWith('pf1-builder') && ![STORE, OLD_STORE].includes(k)) env[k] = localStorage.getItem(k); } catch (e) { } return lkAsk('linkEnv', { env }); };

/* ----- the running file ----- */
const lkFileName = () => charFileName(C);
function lkFile() { clearTimeout(LK.fileT); if (!EMBEDDED) LK.fileT = setTimeout(lkWriteFile, 1500); }
/** Keeps "<name>.json" in the characters folder current. Another character's file of that name is left alone. */
async function lkWriteFile() {
  if (!lkMine()) return; const dir = await slotDir(false); if (!dir) return;
  const base = lkFileName().replace(/\.json$/, '');
  for (const file of [base + '.json', base + ' (Roll20 link).json']) {
    try { const old = await dir.getFileHandle(file).then(h => h.getFile()).then(f => f.text()).then(JSON.parse, () => null).catch(() => null), exists = await dir.getFileHandle(file).then(() => true, () => false); if (exists && !(old && old.r20 && old.r20.id === LK.id)) continue;
      const h = await dir.getFileHandle(file, { create: true }), w = await h.createWritable(); await w.write(exportText()); await w.close(); LK.file = file; LK.fileAt = Date.now(); LK.folder = dir.name; SLOTS.list = null; return; } catch (e) { console.warn('link file', e); return; }
  }
}
function lkFileLine() {
  if (EMBEDDED) return '<p class="small">The file on your computer is kept up to date while the builder is also open in its own tab.</p>';
  if (!FOLDER_OK) return '<p class="small">This browser can\'t keep a file up to date by itself: click Save when you want one.</p>';
  if (LK.file) return `<p class="small">Kept up to date on your computer: <b>${esc(LK.file)}</b> in ${esc(LK.folder)}, last at ${new Date(LK.fileAt).toLocaleTimeString()}.</p>`;
  return `<p class="small">An up-to-date file is kept in your characters folder. <button class="btn" data-act="lkFolder">${SLOTS.dir ? 'Allow the folder' : 'Pick the folder'}</button></p>`;
}

/* ----- rolls in Roll20's chat (logRoll, 94-play.js) ----- */
const lkRolls = () => lkMine() && LK.status !== 'bad' && !PREFS.r20NoRolls;
const lkChatText = t => S(t).replace(/[{}\[\]@%&?|#]/g, ' ').replace(/\s+/g, ' ').trim();
/** A roll for Roll20's dice, drawn with the sheet's own roll template so it looks like any other roll there. */
function lkRollText(e, kind, under = {}) { // kind: the sheet's own type of roll, when it is known; under: fields below the roll (89-sheet-chat.js)
  const extra = e.parts.filter(p => p.src).reduce((t, p) => t + p.n, 0), x = S(e.expr).replace(/\s+/g, '') + (extra ? sgn(extra) : ''), cr = /^(\d+)-20/.exec(S(e.crit)), d20 = /^1d20/.test(x);
  const type = kind || (e.crit != null || e.dmg ? 'attack' : /^(Fortitude|Reflex|Will)$/.test(e.label) ? 'save' : e.label === 'Initiative' ? 'initiative' : d20 ? 'skill' : '');
  const die = d20 && type === 'attack' ? x.replace(/^1d20/, `1d20cs>${cr ? cr[1] : 20}`) : x, dmg = S(e.dmgExpr);
  const mult = +(/x(\d+)/.exec(S(e.crit)) || [0, 2])[1];
  return `&{template:pc} {{name=${lkChatText(e.label)}}} ${type ? `{{type=${type}}} ` : ''}{{showchar=[[1]]}} {{charname=${lkChatText(C.name)}}} {{roll=[[${die}${type === 'initiative' ? ' &{tracker}' : ''}]]}}`
    + (type === 'attack' ? ` {{attack=1}} {{critconfirm=[[${x}]]}}` : '') + (dmg ? ` {{damage=1}} {{dmg1flag=1}} {{dmg1=[[${dmg}]]}} {{dmg1crit=[[${Array(mult).fill(dmg).join('+')}]]}}` : '')
    + Object.entries({ ...(e.tags && e.tags.length ? { shownotes: '[[1]]', notes: e.tags.map(lkChatText).join(', ') } : {}), ...under }).map(([k, v]) => ` {{${k}=${v}}}`).join('');
}
/** Posts a message in Roll20's chat, one after the other. Rejects with the reason when it didn't get there. */
const lkSay = text => { const p = (LK.rollQ || Promise.resolve()).then(() => lkAsk('linkChat', { text })); LK.rollQ = p.catch(() => { }); return p; };
function lkSendRoll(e) { e.sent = true; lkSay(lkRollText(e)).catch(err => { e.sent = false; e.sentBad = err.message; lkToast('That roll did not reach Roll20: ' + err.message); refreshLog(); }); }

/* ----- what the player sees ----- */
function lkPaint() {
  if (EMBEDDED) document.body.classList.toggle('unlinked', !LK.on);
  const b = document.getElementById('bLink'); if (!b) return; const mine = lkMine();
  const [t, cls] = !LK.on ? ['Link to Roll20', ''] : !mine ? ['Link paused', 'warn'] : LK.status === 'busy' ? ['Linked: saving…', 'on'] : LK.status === 'ask' ? ['Link waits for you', 'warn'] : LK.status === 'bad' ? ['Link: not connected', 'warn'] : ['Linked to Roll20 ✓', 'on'];
  if (b.textContent !== t) b.textContent = t; b.className = 'lk ' + cls; b.title = !LK.on ? 'Follow a Roll20 sheet live, both ways' : mine ? LK.bad || `Linked to "${LK.name}". Click for details` : `Another character is open. "${LK.name}" on Roll20 is not touched.`;
}
function lkPanel() {
  if (!LK.on) return lkStart();
  if (!lkMine()) return showRule(`<h3>Link paused</h3><p><b>${esc(C.name)}</b> is open here, not the character linked to "${esc(LK.name)}". The Roll20 sheet is not touched.</p><p><button class="btn pri" data-act="lkReopen">Open the linked character again</button> <button class="btn" data-act="lkOther">Link this one to a sheet</button></p>`);
  if (LK.ask) return lkAskView();
  const gone = (LK.state.trash || []).slice().reverse(), only = r20Expect().rows.filter(r => !LK.state.map[r.key]);
  showRule(`<h3>Linked to "${esc(LK.name)}"</h3>${LK.bad ? `<div class="issue">${esc(LK.bad)}</div>` : '<p>Changes go both ways as you make them.</p>'}${lkFileLine()}
    <p class="small"><label><input type="checkbox" id="lkRolls" ${PREFS.r20NoRolls ? '' : 'checked'}> Rolls on the Play screen are made in Roll20's chat</label></p>
    ${LK.news.length ? `<h4>From Roll20</h4><table class="bd">${LK.news.slice(0, 15).map((n, i) => `<tr><td class="small">${esc(n.text)}${n.row && n.row.sec === 'gear' ? ` <button class="btn small" data-act="lkAlso" data-i="${i}">Remove it here too</button>` : ''}</td></tr>`).join('')}</table>` : ''}
    ${gone.length ? `<details><summary><b>Taken off the Roll20 sheet (${gone.length})</b></summary><table class="bd">${gone.map(t => `<tr><td>${esc(t.n || lkSec(t.sec))}</td><td><button class="btn small" data-act="lkBack" data-k="${esc(t.k)}">Put back</button></td></tr>`).join('')}</table></details>` : ''}
    ${lkExtras(LK.state.extras || [])}
    ${only.length ? `<details><summary><b>${only.length} only in the builder</b></summary><p class="small">${only.map(r => `${lkSec(r.sec)}: ${esc(r.n)}`).join('; ')}</p><button class="btn" data-act="lkAddOnly">Add them to the Roll20 sheet</button></details>` : ''}
    <p><button class="btn" data-act="lkCheck">Check Roll20 now</button> <button class="btn" data-act="lkCopy">Save the backup from linking again</button> <button class="btn" data-act="lkEnd">End the link</button></p>`);
}
function lkAskView() {
  const l = LK.ask || []; showRule(`<h3 id="lkAskBox">Take ${l.length} entries off the Roll20 sheet?</h3><p>Your last change removes these from the character. Nothing has been written yet.</p><p class="small">${l.map(d => `${lkSec(d.sec)}: ${esc(d.n)}`).join('; ')}</p>
    <p><button class="btn" data-act="lkYes">Take them off</button> <button class="btn pri" data-act="lkKeep">Leave them on Roll20</button></p><p class="small mut">Changed by accident? Undo it here, and the question goes away.</p>`);
}
function lkCloseAsk() { if (document.getElementById('lkAskBox')) document.getElementById('rule').classList.remove('on'); }
function lkToast(text, act, label) {
  let el = document.getElementById('lkToast'); if (!el) { el = document.createElement('div'); el.id = 'lkToast'; el.setAttribute('role', 'status'); document.body.append(el); }
  el.innerHTML = `<span>${esc(text)}</span>${act ? ` <button class="btn small" data-act="${act}">${label}</button>` : ''}`; el.hidden = false; clearTimeout(LK.toast); LK.toast = setTimeout(() => { el.hidden = true; }, act ? 15000 : 6000);
}
async function lkRestore(k) { try { const t = LK.state.trash; await lkAsk('linkBack', { k: k || (t[t.length - 1] || {}).k }); const el = document.getElementById('lkToast'); if (el) el.hidden = true; await lkTake(); lkToast('Put back on the Roll20 sheet.'); } catch (e) { lkToast(e.message); } }
const LK_ACT = {
  lkStart, lkGo, lkPanel, lkBase: () => lkReview(C), lkNew: () => lkReview(null), lkMade: () => lkReview(LK.read.built.save, LK.read.built.sheet), lkPick: t => lkPick(t.dataset.id, +t.dataset.tab, t.textContent), lkCancel: () => { LK.review = null; document.getElementById('rule').classList.remove('on'); lkPaint(); },
  lkReopen: () => lkPick(LK.id, LK.tab, LK.name), lkOther: () => { LK.on = false; lkStart(); }, lkCheck: async () => { await lkTake(); lkPanel(); }, lkBack: t => lkRestore(t.dataset.k),
  lkFolder: async () => { if (!(await slotDir(true)) && !(await IDB.get('dir'))) await chooseFolder(); await lkWriteFile(); lkPanel(); },
  lkYes: () => { LK.approved = true; LK.ask = null; lkCloseAsk(); lkPush(); }, lkKeep: () => { LK.approved = 'keep'; LK.ask = null; lkCloseAsk(); lkPush(); },
  lkAddOnly: () => { const have = LK.state.map; LK.state.E = { f: LK.state.E.f, rows: LK.state.E.rows.filter(r => have[r.key]) }; document.getElementById('rule').classList.remove('on'); lkPush(); },
  lkAlso: t => { const n = LK.news[+t.dataset.i], i = C.gear.findIndex(g => lc(g.item) === lc(n.row.n)); if (i >= 0) C.gear.splice(i, 1); delete n.row; render(); lkPanel(); },
  lkCopy: async () => { try { const b = await lkAsk('linkFirst'); downloadFile(archivedFileName(LK.name, new Date(b.at)), JSON.stringify(b.snapshot, null, 1)); } catch (e) { lkToast(e.message); } },
  lkEnd: () => showRule(`<h3>End the link?</h3><p>The Roll20 sheet and the character here stay as they are now; they just stop following each other.</p><p><button class="btn pri" data-act="lkEndYes">End the link</button> <button class="btn" data-act="lkPanel">Back</button></p>`),
  lkEndYes: async () => { try { await lkAsk('linkEnd'); } catch (e) { return lkFail(e, 'lkEndYes'); } LK.on = false; delete C.r20; save(); lkPaint(); showRule('<h3>Link ended</h3><p>Nothing on Roll20 was changed.</p>'); },
};
document.addEventListener('click', e => { const t = e.target.closest('[data-act^="lk"]'); if (t && LK_ACT[t.dataset.act]) { e.preventDefault(); LK_ACT[t.dataset.act](t); } });
document.addEventListener('change', e => { if (e.target.id === 'lkRolls') { PREFS.r20NoRolls = !e.target.checked; savePrefs(); } });
document.getElementById('bLink')?.addEventListener('click', () => LK.on ? lkPanel() : lkStart());
// the helper says when the linked sheet changed on Roll20 or another builder wrote to it; inside Roll20 also when the sheet was linked in another tab since
window.addEventListener('message', e => {
  const m = e.data; if (e.source !== R20_HOST || !m || m.pf1h !== 'linkEvent' || m.id !== LK.id) return; const since = EMBEDDED && !LK.on && !LK.linking;
  if (!since && (!LK.on || m.rev === LK.state.rev)) return; clearTimeout(LK.evT); LK.evT = setTimeout(since ? () => { if (!LK.on && !LK.linking) lkPickOwn(); } : lkTake, EMBEDDED ? 50 : 700);
});
AFTER_RENDER.push(lkAfterRender);
/** At the start: the copy inside Roll20 opens its sheet (nothing was drawn before, see openKept); the builder's own tab picks its link up again. Called by zz-boot.js. */
function lkBoot() {
  if (EMBEDDED) { return lkPickOwn(); }
  if (C.r20 && C.r20.id) whenR20Helper(() => { if (LK.on || !C.r20 || !C.r20.id) return; // linked by hand, or another character opened, while the helper was on its way
    Object.assign(LK, { id: C.r20.id, name: C.r20.name, tab: null });
    lkAsk('linkOpen').then(r => { LK.name = r.name; if (r.state && C.r20 && C.r20.id === LK.id) lkOpen(r); }).catch(e => { console.info('[link]', e.message); LK.wait = true; }); });
}
