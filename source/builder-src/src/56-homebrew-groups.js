/* ---------- groups of homebrew items ----------
   One list of groups for everything a homebrew pack brings to carry (types "item" and "gear"): the Homebrew tab
   (74-homebrew-view.js) and the homebrew card of the Gear tab (55-homebrew.js) show items under these headings, in this order.
     hbGroup(e)     the group of an entry: { key, n, about }
     hbGrouped(L)   [[group, entries], ...] in order, empty groups left out, entries by name
   An entry says its group itself: "group": "bomb", a key below, or any words for a group of its own ("group": "Books").
   Without one (packs made before v0.53) it is worked out from its attacks and its slot. */
const HB_GROUPS = [
  { key: 'weapon', n: 'Weapons' },
  { key: 'caster', n: 'Caster tools', about: 'tools with powers at 4th, 8th and 12th level' },
  { key: 'bomb', n: 'Grenades, bombs and traps' },
  { key: 'armor', n: 'Armor and shields' },
  { key: 'worn', n: 'Worn items', about: 'belts, masks, gloves, clothing' },
  { key: 'pocket', n: 'Pocket and belt tools', about: 'used from the swift belt or a pocket slot' },
  { key: 'heal', n: 'Healing and drugs' },
  { key: 'tool', n: 'Tools and devices' },
  { key: 'other', n: 'Other items' },
];
function hbGroup(e) {
  const own = S(e.group).trim();
  if (own) { const k = lc(own); return HB_GROUPS.find(g => g.key === k || lc(g.n) === k) || { key: 'own-' + hbSlug(own), n: own }; }
  const slot = lc(S(e.slot)), is = Object.keys(e.attacks || {}).length ? 'weapon' : /swift belt|pocket/.test(slot) ? 'pocket' : /armor|shield/.test(slot) ? 'armor' : WORN_SLOT.test(slot) ? 'worn' : 'other';
  return HB_GROUPS.find(g => g.key === is);
}
function hbGrouped(list) {
  const by = new Map(), at = g => { const i = HB_GROUPS.findIndex(x => x.key === g.key); return i < 0 ? HB_GROUPS.length - 1.5 : i; }; // groups of a pack's own stand before "Other items"
  for (const e of list) { const g = hbGroup(e); if (!by.has(g.key)) by.set(g.key, [g, []]); by.get(g.key)[1].push(e); }
  const rows = [...by.values()].sort(([a], [b]) => at(a) - at(b) || a.n.localeCompare(b.n));
  for (const [, L] of rows) L.sort((a, b) => a.n.localeCompare(b.n));
  return rows;
}
const hbPrice = e => { const c = hbCost(e); return c == null ? '' : gp(c); };
