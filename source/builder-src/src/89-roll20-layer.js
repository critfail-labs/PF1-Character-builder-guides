/* ---------- the live link: buffs and conditions on the real sheet ----------
   What is on at the table is laid over the character's own numbers on the linked Roll20 sheet and taken off again
   (r20BuffLayer, 86-roll20-buffs.js, says what it looks like). The link itself (89-roll20-link.js) only knows the sheet without the
   layer: LK.sheet. The helper lifts the layer off before it hands the sheet over (link.js, "the layer") and says what really stands
   there: LK.raw. The state of the link keeps the layer as L = { f: { name: { b, v } }, rows: { key: { id, f } } }: b what was underneath
   (null: nothing), v what was written. It is in the extension's storage, never on the sheet. */
const layEmpty = L => !L || !(Object.keys(L.f).length + Object.keys(L.rows).length);
/** The sheet after a set of changes (lkDiff), nothing written yet. */
function layAfter(sheet, ops) {
  const o = Object.assign({}, sheet); for (const d of ops.del) for (const n of Object.keys(o)) if (n.startsWith(`repeating_${d.sec}_${d.id}_`)) delete o[n];
  for (const [n, c, m] of ops.set) o[n] = [c ?? o[n][0], m ?? o[n][1]]; for (const [n, c, m] of ops.add) o[n] = [c, m]; return o;
}
/** Turns changes to the character's own values into changes to what the sheet really says, with the layer of what is on now in
    place of the old one L: { ops: { set, add, del, drop: { names, rows } }, L }. drop: values and rows of the old layer that go. */
function layWire(ops, sheet, raw, L) {
  const old = L || { f: {}, rows: {} }; if (layEmpty(L) && !bfActive().length) return { ops: { set: ops.set, add: ops.add, del: ops.del }, L: null };
  const own = layAfter(sheet, ops), now = r20BuffLayer(own), next = { f: {}, rows: {} }, target = Object.assign({}, own), names = new Set([...ops.set, ...ops.add].map(x => x[0]).concat(Object.keys(old.f)));
  for (const [n, v] of Object.entries(now.set)) { next.f[n] = { b: own[n] || null, v: v.map(S) }; target[n] = next.f[n].v; names.add(n); }
  for (const r of now.rows) { const id = (old.rows[r.key] || {}).id || r20Id(); next.rows[r.key] = { id, f: r.f }; for (const [k, v] of Object.entries(r.f)) { const n = `repeating_buff_${id}_${k}`; target[n] = [S(v), '']; names.add(n); } }
  const del = ops.del.map(d => { const p = `repeating_${d.sec}_${d.id}_`, base = {}; for (const n of Object.keys(old.f)) if (n.startsWith(p) && sheet[n]) base[n] = sheet[n]; return Object.assign({ base }, d); }); // for "Put back"
  const out = { set: [], add: [], del, drop: { names: [], rows: Object.entries(old.rows).filter(([k]) => !next.rows[k]).map(([, r]) => r.id) } }, leaves = n => del.some(d => n.startsWith(`repeating_${d.sec}_${d.id}_`));
  for (const n of names) { const t = target[n], s = raw[n]; if (leaves(n)) continue;
    if (!t) { if (s) out.drop.names.push(n); } else if (!s) out.add.push([n, t[0], t[1]]); else if (t[0] !== s[0] || t[1] !== s[1]) out.set.push([n, t[0] === s[0] ? null : t[0], t[1] === s[1] ? null : t[1], s[0], s[1]]); }
  return { ops: out, L: layEmpty(next) ? null : next };
}
/** Something of the layer was switched off on the sheet itself (keys: bfKey of each): it ends here too. The row of worn items just comes back. */
function laySwitchedOff(keys) {
  const names = []; for (const k of keys) { const i = bfActive().findIndex(e => bfKey(e) === k || (e.kind === 'cond' && k === 'cond|' + lc(e.n))); if (i >= 0) { names.push(bfActive()[i].n); bfEnd(i); } }
  if (names.length) { LK.news.unshift({ at: Date.now(), text: `Switched off on Roll20: ${names.join(', ')}` }); render(); } return names;
}
