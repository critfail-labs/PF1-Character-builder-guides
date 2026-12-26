/* ---------- choices that belong to another choice ----------
   Some picks only exist because of another one: a slayer who takes "Ranger Combat Style" as a talent then chooses the style.
   The row of such a pick says where it belongs with the spec field under (CLASS_CHOICES, 66-class-choices.js):
     { id }               the pick with this id: the one at the same class level, else the last one before it
     { id, option }       only where that option was picked; the first such pick opens the first row, the second the second...
     { id, option, once } the same, but picked one time only and kept for every later pick of the option
     { name: () => text } a choice made on another card (a sorcerer's bloodline): only its name is shown
   The class choices card, the level-up panel, the character sheet and the exports all take their order from here, so a
   pick always stands right below the one it belongs to. */
/** Where a pick belongs; under may be a function of the slot when that depends on what was picked. */
const underOf = s => typeof s.sp.under === 'function' ? s.sp.under(s) : s.sp.under;
const tookOption = (s, option) => coptKey(choiceVal(s)) === coptKey(option);
/** The slot a pick belongs to, out of the slots of its class; null for a pick that stands by itself. */
function parentSlot(s, slots) {
  const u = underOf(s); if (!u || !u.id) return null;
  const from = slots.filter(x => x !== s && x.sp.id === u.id && (!u.option || tookOption(x, u.option))).sort((a, b) => a.k - b.k);
  if (u.option) return from[slots.filter(x => x.sp === s.sp).indexOf(s)] || from[0] || null;
  return from.find(x => x.key === s.key) || from.filter(x => x.k <= s.k).pop() || null;
}
/** The slots in reading order, each pick followed by those that belong to it: [{ s, depth, from (name of what it belongs to), keeps (the slot of a one-time pick made under an earlier pick of the same option) }]. */
function nestSlots(slots) {
  const parent = new Map(slots.map(s => [s, parentSlot(s, slots)])), out = [], seen = new Set();
  const add = (s, depth) => {
    if (seen.has(s)) return; seen.add(s);
    const p = parent.get(s), u = underOf(s);
    out.push({ s, depth, from: p ? choiceVal(p) : u && u.name ? u.name() || '' : '', keeps: slots.find(x => { const w = underOf(x); return w && w.once && w.id === s.sp.id && parent.get(x) !== s && tookOption(s, w.option); }) });
    for (const x of slots) if (parent.get(x) === s) add(x, depth + 1);
  };
  for (const s of slots) if (!parent.get(s)) add(s, (underOf(s) || {}).name ? 1 : 0);
  for (const s of slots) add(s, 0); // two rows that name each other would otherwise be lost
  return out;
}
const SUB_MARK = '<span class="submark" aria-hidden="true">↳</span> ';
/** The words before a pick that belongs to another one; the name of that one unless it is the row right above. */
const subLabel = (row, label, always) => row.depth ? `${SUB_MARK}${label}${row.from && (always || underOf(row.s).name) ? ` <span class="mut">(from ${esc(row.from)})</span>` : ''}` : label;
/** Behind a repeated option: the one-time pick it goes by. */
const keepsNote = row => row.keeps ? `<span class="mut">${esc(pickLabel(row.keeps.sp))}: <b>${esc(choiceVal(row.keeps) || 'not chosen yet')}</b> (chosen at level ${row.keeps.k})</span>` : '';
