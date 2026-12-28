/* ---------- the equipment slots on the Gear tab ----------
   A plain figure with the magic item slots around it (Core Rulebook, Magic Items on the Body), above or beside "Worn and held".
   Every slot is a button: pointing at it, or the keyboard on it, shows what is in it in the box beside the figure; a click or a
   tap keeps it there, with what can be done: open the item, take it off, put on something carried, add something new.

   WORN_SLOTS            the places, in the order of the two columns beside the figure. at: where on the figure (70-gear-figure.js) its line ends.
   placesOf(text)   an item's slot as the rules files write it ("waist", "neck or shoulder", "head and eyes") as slots of ours.
   gearPlaces(g)    the same for a gear row, also for weapons, armor and items the files don't have.
   slotFill()       what is where: [{ k, n, has: [thing] }] and the things worn without a slot. The figure only shows it; what counts
                    stays with the rows (g.off) and the tool slots of the Gambit (56-homebrew-slots.js), whose controls are here too.
   SLV              which slot is kept open, and whether the breakdown under it is (70-gear-changes.js); not part of the character. */
const WORN_SLOTS = [
  { k: 'headband', n: 'Headband', side: 0, at: [56, 20] }, { k: 'eyes', n: 'Eyes', side: 0, at: [59, 33] }, { k: 'neck', n: 'Neck', side: 0, at: [65, 60] },
  { k: 'armor', n: 'Armor', side: 0, at: [47, 128] }, { k: 'body', n: 'Body', side: 0, at: [47, 212] }, { k: 'wrists', n: 'Wrists', side: 0, at: [19, 160] },
  { k: 'weapon', n: 'Weapons and held', side: 0, at: [14, 194], many: true }, { k: 'ring1', n: 'Ring 1', side: 0, at: [16, 204], of: 'ring' },
  { k: 'head', n: 'Head', side: 1, at: [71, 17] }, { k: 'shoulders', n: 'Shoulders', side: 1, at: [97, 84] }, { k: 'chest', n: 'Chest', side: 1, at: [70, 96] },
  { k: 'belt', n: 'Belt', side: 1, at: [80, 153] }, { k: 'shield', n: 'Shield', side: 1, at: [111, 150] }, { k: 'hands', n: 'Hands', side: 1, at: [116, 192] },
  { k: 'ring2', n: 'Ring 2', side: 1, at: [114, 204], of: 'ring' }, { k: 'feet', n: 'Feet', side: 1, at: [84, 345] },
];
const SLOT_WORDS = [['headband', /^headband/], ['head', /^(head|helm|helmet|face|mask)$/], ['eyes', /^(eyes?|goggles)$/], ['neck', /^(neck|necklace|amulet)$/], ['shoulders', /^(shoulders?|cloak|mantle|back)$/], ['chest', /^chest$/],
  ['body', /^(body|torso)$/], ['armor', /^armor$/], ['belt', /^(belt|waist)$/], ['wrists', /^wrists?$/], ['hands', /^(hands?|gloves?|gauntlets?)$/], ['ring', /^rings?$/], ['feet', /^(feet|boots)$/], ['shield', /^shield$/], ['weapon', /^(weapon|held|rod)$/]];
/** Names that tell the slot of an item the rules files don't have ("Ring of the Moon"). */
const SLOT_NAMES = [['ring', /^ring\b/], ['headband', /\b(headband|circlet|diadem)\b/], ['head', /\b(hat|helm|helmet|mask|crown|hood)\b/], ['eyes', /\b(goggles|lenses|spectacles|glasses)\b/], ['neck', /\b(amulet|necklace|periapt|medallion|pendant|brooch|scarab|collar)\b/],
  ['shoulders', /\b(cloak|cape|mantle)\b/], ['wrists', /\b(bracers?|bracelets?|armbands?)\b/], ['hands', /\b(gloves?|gauntlets?)\b/], ['feet', /\b(boots?|slippers|sandals|shoes|horseshoes)\b/], ['belt', /\b(belt|girdle|sash)\b/], ['body', /\b(robes?|vestments?)\b/], ['chest', /\b(vest|shirt)\b/]];
/** The ways an item can be worn: [[slots it fills]], the first way first. [] = it takes no slot. */
function placesOf(text) {
  return lc(text || '').replace(/\(.*?\)/g, '').split(/\s*,\s*(?:or\s+)?|\s+or\s+/).map(way => way.split(/\s+and\s+/).map(w => (SLOT_WORDS.find(([, re]) => re.test(w.trim())) || [])[0]).filter(Boolean)).filter(way => way.length);
}
function gearPlaces(g) {
  const kind = gearKind(g); if (kind === 'weapon') return [['weapon']];
  if (kind === 'armor') return [[(g.made ? g.made.mode === 'shield' : /\bac shield\b/i.test(g.effects || '') || /\b(shield|buckler|madu)\b/i.test(g.item)) ? 'shield' : 'armor']];
  const it = gearRec(g); if (!it) return g.made || kind !== 'worn' ? [] : SLOT_NAMES.filter(([, re]) => re.test(lc(g.item))).slice(0, 1).map(([k]) => [k]);
  const l = placesOf(it.slot); return l.length || it.g !== 'rings' ? l : [['ring']];
}
const SLV = { pin: '', open: false };
const toolSlotsShown = () => !!C.gambit || casterTools().length > 0 || beltTools().length > 0;

function slotFill() {
  const cells = WORN_SLOTS.map(s => ({ ...s, has: [] })), loose = [], shared = slotsShared(), wait = [];
  const room = k => cells.filter(c => (c.of || c.k) === k), put = (way, x) => way.forEach(k => { const l = room(k); (l.find(c => !c.has.length) || l[l.length - 1]).has.push(x); }); // the third ring lies over the second
  const place = (ways, x) => ways.length > 1 ? wait.push([ways, x]) : ways.length ? put(ways[0], x) : loose.push(x);
  C.gear.forEach((g, i) => {
    if (g.off || g.forComp && !shared || !S(g.item).trim() || BELT_SLOT.test(wornSlot(g))) return;
    const ways = gearPlaces(g); if (ways.length && !/^(use|away)$/.test(gearGroup(g)) || gearGroup(g) === 'worn') place(ways, { g, i, n: gearName(g), fx: g.effects });
  });
  for (const it of hbOn()) if (!isCasterTool(it) && !BELT_SLOT.test(S(it.slot))) { const ways = placesOf(S(it.slot).split(',')[0]); if (ways.length) place(ways, { hb: it, n: hbName(it) }); }
  for (const [ways, x] of wait) put(ways.find(way => way.every(k => room(k).some(c => !c.has.length))) || ways[0], x); // what fits in two places takes the free one
  if (toolSlotsShown()) {
    const now = casterToolNow(), b = beltNow(); cells.push({ k: 'caster', n: 'Caster tool', tool: true, has: now ? [{ hb: now, n: hbName(now) }] : [] });
    beltHeld().forEach((n, i) => cells.push({ k: 'belt' + (i + 1), n: b.slots > 1 ? `Belt tool ${i + 1}` : 'Belt tool', tool: true, has: n ? [{ n }] : [] }));
  }
  return { cells, loose };
}
/** Of the things in a slot: the sigils on it (56-sigils.js), and the items themselves. One of each fits. */
const sigilsIn = c => c.has.filter(x => x.g && isSigil(x.g)), itemsIn = c => c.has.filter(x => !(x.g && isSigil(x.g)));
const slotOver = c => !c.many && Math.max(sigilsIn(c).length, itemsIn(c).length) > 1;
/** What can still go into a slot: 'any', 'sigil' (an item is there), 'item' (a sigil is there), or '' when it is full. */
const slotTakes = c => c.many || !c.has.length ? 'any' : C.gambit && SIGIL_ITEMS[c.k] ? (!sigilsIn(c).length ? 'sigil' : !itemsIn(c).length ? 'item' : '') : '';
const slotLets = (takes, item) => takes === 'any' || !!takes && isSigil({ item }) === (takes === 'sigil');

/* ---- the figure ---- */
const SLOT_ROW = 48; // px per slot, the same in the picture and in template.html (.slotcol)
/** A name short enough for its button, which already says the slot: "Cloak of Resistance +2" is "Resistance +2" under Shoulders. */
const slotShort = n => n.replace(/^(\w+) of (?:the )?(?=\S)/, (all, w) => SLOT_NAMES.some(([, re]) => re.test(lc(w))) ? '' : all).replace(/^./, x => x.toUpperCase());
function slotCell(c) {
  const items = itemsIn(c), what = items.length && sigilsIn(c).length ? items.map(x => slotShort(x.n)).join(', ') + ' + sigil' : c.has.map(x => c.tool ? x.n : slotShort(x.n)).join(', '), all = c.has.map(x => x.n).join(', ');
  return `<button class="slotcell${c.has.length ? ' full' : ''}${slotOver(c) ? ' over' : ''}" data-slot="${c.k}" aria-pressed="${SLV.pin === c.k}" aria-label="${esc(c.n)}: ${esc(all || 'empty')}"><span class="slotn">${esc(c.n)}</span><span class="slotw">${what ? esc(what) : 'empty'}</span></button>`;
}
function slotPicture(F) {
  const col = side => F.cells.filter(c => c.side === side), H = SLOT_ROW * col(0).length, tools = F.cells.filter(c => c.tool);
  const lines = [0, 1].flatMap(side => col(side).map((c, i) => `<g data-line="${c.k}" class="${c.has.length ? 'full' : ''}${SLV.pin === c.k ? ' on' : ''}"><path d="M${side ? 125 : 5} ${SLOT_ROW * (i + .5)}L${c.at.join(' ')}"/><circle cx="${c.at[0]}" cy="${c.at[1]}" r="4"/></g>`)).join('');
  return `<div class="slotpic" role="group" aria-label="Equipment slots"><div class="slotcol">${col(0).map(slotCell).join('')}</div>
    <svg viewBox="5 0 120 ${H}" width="120" height="${H}" aria-hidden="true"><g class="slotman">${SLOT_MAN}</g><g class="slotlines">${lines}</g></svg>
    <div class="slotcol">${col(1).map(slotCell).join('')}</div>${tools.length ? `<div class="slottools"><span class="small mut">Tool slots <span class="pill p-house">HOUSE RULE</span></span>${tools.map(slotCell).join('')}</div>` : ''}</div>`;
}

/* ---- the box beside it ---- */
/** What the list of an empty slot offers: everything the files have for it that fits the technology level. */
function slotOffers(k, takes) {
  const ways = x => k === 'weapon' ? /^weapons-/.test(x.g || '') : k === 'armor' ? /^armor-(light|medium|heavy|and)/.test(x.g || '') && !/shield|buckler/i.test(x.n) : k === 'shield' ? /^armor-shield|^shield/.test(x.g || '') || /^armor-and/.test(x.g || '') && /shield|buckler/i.test(x.n) : placesOf(x.slot).some(way => way.includes(k));
  return [...D.items, ...D.equipment].filter(x => !/quality/.test(x.slot || '') && ways(x) && slotLets(takes, x.n) && techFits(x)).map(x => `<option value="${esc(x.n)}">${x.gp != null ? priceOf(x) + ' gp' : ''}</option>`).join('');
}
function slotThing(x, c) {
  const it = x.g && gearRec(x.g), e = x.g ? fxSummary(x.fx) : '';
  const text = e ? `Gives ${e}` : it && it.sum ? esc(it.sum) : x.hb ? 'Homebrew: its powers are on the sheet.' : 'It changes no number by itself.';
  return `<div class="slotthing"><b>${esc(x.n)}</b>${x.g && x.g.forComp ? ' <span class="small mut">worn by your companion, which shares your slots</span>' : ''}<div class="small">${text}${x.g && isSigil(x.g) ? ` <span class="mut">A sigil on ${esc(sigilHost(x.g) || 'a plain item')}.</span>` : ''}</div>
    ${x.g ? `<div class="row"><button class="btn small" data-slotdo="show" data-i="${x.i}">Open</button><button class="btn small" data-slotdo="off" data-i="${x.i}">${c.k === 'weapon' ? 'Put away' : 'Take off'}</button> <a class="rl small" data-item="${esc(x.g.item)}">What it does</a></div>` : ''}</div>`;
}
function slotBox(F, k) {
  const c = F.cells.find(x => x.k === k);
  if (!c) {
    const own = F.cells.filter(x => !x.tool), over = own.filter(slotOver), empty = own.filter(x => !x.has.length);
    return `<p><b>${own.length - empty.length} of ${own.length} slots filled.</b> ${TOUCH.matches ? 'Tap' : 'Point at'} a slot to see what is in it${TOUCH.matches ? '' : ', or click it to change it'}.</p>${over.map(x => `<p class="small bad">${esc(x.n)}: ${esc(x.has.map(y => y.n).join(' and '))}. ${sigilsIn(x).length > 1 ? 'Only one sigil fits.' : 'Only one fits.'}</p>`).join('')}${empty.length ? `<p class="small mut">Empty: ${esc(empty.map(x => x.n).join(', '))}.</p>` : ''}${F.loose.length ? `<p class="small mut">Worn without a slot: ${esc(F.loose.map(x => x.n).join(', '))}.</p>` : ''}`;
  }
  const kind = c.of || c.k, head = `<h4>${esc(c.n)}${c.has.length ? '' : ' <span class="mut">empty</span>'}</h4>`;
  if (c.tool) return head + toolSlotControls();
  const takes = slotTakes(c), ready = !takes ? [] : C.gear.map((g, i) => ({ g, i })).filter(({ g }) => g.off && !g.forComp && S(g.item).trim() && slotLets(takes, g.item) && gearPlaces(g).some(way => way.includes(kind)));
  return `${head}${c.has.map(x => slotThing(x, c)).join('')}${slotOver(c) ? `<p class="small bad">Only one of these fits here. The builder still counts both: take one off.</p>` : ''}
    ${ready.length ? `<div class="row">${ready.map(({ g, i }) => `<button class="btn small" data-slotdo="on" data-i="${i}">${c.k === 'weapon' ? 'Take in hand' : 'Put on'}: ${esc(gearName(g))}</button>`).join('')}</div>` : ''}
    ${!takes ? '' : `${datalist('slotList', kind + '|' + takes + '|' + C.gambit + '|' + techKey() + '|' + HBP.vis, () => slotOffers(kind, takes))}<input list="slotList" data-slotadd="${c.k}" placeholder="${c.many ? 'Add another' : takes === 'sigil' ? 'Add a sigil on top' : takes === 'item' ? 'Add an item under the sigil' : 'Add an item for this slot'}" aria-label="Add an item: ${esc(c.n)}" autocomplete="off">`}`;
}
/** The whole part, with the list of worn things (70-gear-list.js) beside the figure. */
function slotsHtml(rows) {
  const F = slotFill(); if (!F.cells.some(c => c.k === SLV.pin)) SLV.pin = '';
  return `<div class="slotwrap"><div class="slotgrid">${slotPicture(F)}<div class="slotside"><div class="slotbox" aria-live="polite">${slotBox(F, SLV.pin)}</div>${gearChangesHtml()}${rows}</div></div></div>`;
}

/* ---- pointing and clicking: only the box and the marks change ---- */
/** Shows slot k in the box; '' the one that is kept. Not while something is being typed there. */
function slotLook(k) {
  const box = document.querySelector('.slotbox'); if (!box || box.contains(document.activeElement) && document.activeElement.matches('input,select')) return;
  const at = k || SLV.pin; if (box.dataset.at !== at) { box.dataset.at = at; box.innerHTML = slotBox(slotFill(), at); }
  for (const b of document.querySelectorAll('[data-slot]')) b.setAttribute('aria-pressed', b.dataset.slot === SLV.pin);
  for (const l of document.querySelectorAll('[data-line]')) l.classList.toggle('on', l.dataset.line === at);
}
const slotAt = e => e.target.closest && e.target.closest('[data-slot]');
document.addEventListener('pointerover', e => { if (e.pointerType !== 'mouse') return; const b = slotAt(e); if (b) slotLook(b.dataset.slot); });
document.addEventListener('pointerout', e => { if (e.pointerType === 'mouse' && slotAt(e) && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('[data-slot]'))) slotLook(''); });
document.addEventListener('focusin', e => { const b = slotAt(e); if (b && b.matches(':focus-visible')) slotLook(b.dataset.slot); });
document.addEventListener('focusout', e => { if (slotAt(e) && e.target.isConnected) slotLook(''); });
document.addEventListener('click', e => {
  const b = slotAt(e), t = e.target.closest('[data-slotdo]');
  if (b) {
    SLV.pin = SLV.pin === b.dataset.slot ? '' : b.dataset.slot; slotLook('');
    const r = document.querySelector('.slotbox').getBoundingClientRect(), low = r.bottom - innerHeight + 8; if (low > 0) scrollBy({ top: Math.min(low, b.getBoundingClientRect().top - 110), behavior: 'smooth' }); // on a phone the box is under the figure
  } else if (t) {
    const g = C.gear[+t.dataset.i], a = t.dataset.slotdo; if (!g) return;
    if (a === 'show') showGear(g); else if (a === 'off') g.off = true; else delete g.off;
    render(); if (a === 'show') { const row = document.querySelector('.inv.open'); if (row) row.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
  }
});
document.addEventListener('change', e => {
  if (!e.target.matches || !e.target.matches('[data-slotadd]') || !e.target.value.trim()) return;
  const g = { item: '', market: 0, how: 'bought', effects: '', note: '' }; renameGear(g, e.target.value.trim()); C.gear.push(g);
  const at = slotFill().cells.find(c => c.has.some(x => x.g === g)); if (at) SLV.pin = at.k; render();
});
