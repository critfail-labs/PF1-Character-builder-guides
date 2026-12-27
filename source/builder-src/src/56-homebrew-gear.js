/* ---------- homebrew gear with a price ----------
   Pack entries with "type": "gear" (56-homebrew-packs.js): things a character buys, such as the belt tools of the Gambit.
   They join the item list (D.items) while the character can use them, so everything that works for an item of the rules works
   for them: the Gear tab finds them by name and fills in the price, they count against the gold, stand on the sheet and in every
   export, and "three times per day" in their text gives boxes to tick (82-item-uses.js). Items that bring attacks, styles or
   level choices are type "item" instead (55-homebrew.js).
   Besides the usual fields an entry has:
     price    in gp
     slot     where it is worn. "swift belt" is the special belt of the Gambit (R0007: one thing in it, used as a swift action;
              the house rules call it belt slot and pocket slot). It is not the belt slot of a Belt of Giant Strength.
     effects  what it changes while it is worn, as one text; fills the Effects box of the row
     holds    { "n": "Potion inside", "of": "potion", "lasts": "...", "instant": "..." }: something put into it, picked under
              the item on the Gear tab and kept in the gear row (g.holds). lasts and instant: what a use gives when the spell
              has a duration and when it is instantaneous.
   Picking one on the Homebrew tab puts it in C.gear, like a homebrew trait in C.traits. */
const hbGearRec = e => ({ n: e.n, text: e.text || e.summary || '', sum: e.summary || '', hb: e.id, tags: ['homebrew'], src: e.pack.pack, g: 'wondrous-homebrew', slot: e.slot || '', gp: e.price == null ? null : +e.price,
  price: e.price == null ? '' : (+e.price).toLocaleString('en-US') + ' gp', fx: hbFx(e).map(x => x.fx).join('; '), holds: e.holds });
const hbGearOwned = e => C.gear.some(g => lc(S(g.item).trim()) === lc(e.n));
function hbGearToggle(e, on) {
  if (!on) C.gear = C.gear.filter(g => lc(S(g.item).trim()) !== lc(e.n));
  else if (!hbGearOwned(e)) C.gear.push({ item: e.n, market: +e.price || 0, how: 'bought', effects: hbFx(e).map(x => x.fx).join('; '), note: '' });
}

/* ---- what is put into an item ---- */
/** A potion holds a spell of 3rd level or lower that can target others. */
const potionSpells = () => D.spells.filter(s => Object.values(s.lv || {}).some(l => +l <= 3) && !/^personal/i.test(S(s.rng)));
const gearHolds = g => (findItem(g.item) || {}).holds || null;
/** "holds Haste: lasts 1 round", for the uses per day and the exports; '' for an item that holds nothing. */
function holdsNote(g) {
  const h = gearHolds(g); if (!h) return ''; const what = S(g.holds).trim(); if (!what) return `${lc(h.n)}: none yet`;
  const sp = spellNamed(what.replace(/^(?:potion|oil) of /i, '')), gives = sp && (/^instantaneous/i.test(S(sp.dur)) ? h.instant : h.lasts);
  return `holds ${what}${gives ? `: ${gives}` : ''}`;
}
/** Under the item on the Gear tab. */
function gearHoldsPick(g, i) {
  const h = gearHolds(g); if (!h) return ''; const what = S(g.holds).trim(), sp = what && spellNamed(what.replace(/^(?:potion|oil) of /i, ''));
  return `<div class="small"><label>${esc(h.n)} <input ${h.of === 'potion' ? 'list="potionList" ' : ''}data-p="gear.${i}.holds" value="${esc(what)}" class="${what ? '' : 'warn'}" placeholder="type or pick" style="width:170px"></label>${what ? ` ${sp ? spellLink(sp.n) + ' · ' : ''}${esc(holdsNote(g).replace(/^holds .*?(?:: |$)/, ''))}` : ''}</div>`
    + (h.of === 'potion' ? datalist('potionList', 'all', () => potionSpells().map(s => `<option value="${esc(s.n)}">`).join('')) : '');
}
