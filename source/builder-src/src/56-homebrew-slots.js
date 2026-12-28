/* ---------- tool slots of the Gambit ----------
   A character has one caster tool slot and one belt tool slot (R0007: the special belt; the house rules also call it pocket slot).
   Neither is a body slot: a Belt of Giant Strength is worn as usual. A special belt changes the belt tool slot into two for one
   kind of thing.
   In a pack (56-homebrew-packs.js):
     slot  "caster tool" or "belt tool" (anything may follow: "caster tool, held in the hand"); gear also "swift belt (pocket)"
     belt  { "slots": 2, "of": "alchemical items" }: a belt that is worn. "of" left out: the player says what it is for.
   Per character, all optional: C.toolSlots = { caster: id of the tool in the slot, belt1, belt2: what is in the belt, of }.
   Nothing chosen: the tools the character has fill the slots by themselves. A caster tool that isn't in the slot is only carried:
   its powers, attacks and spells wait (hbInUse). */
const toolSlots = () => C.toolSlots || {};
const isCasterTool = it => /^caster tool/.test(S(it.slot));
const casterTools = () => hbOn().filter(isCasterTool);
/** The caster tool in the slot: the one chosen, else the first. */
const casterToolNow = () => { const l = casterTools(); return l.find(it => it.id === toolSlots().caster) || l[0] || null; };
/** The homebrew items that work now: all that are owned but the caster tools outside the slot. */
const hbInUse = () => { const now = casterToolNow(); return hbOn().filter(it => !isCasterTool(it) || it === now); };

/** The belt tool slot: { n (the belt's name, '' for the usual one), slots, of }. */
function beltNow() {
  const it = hbOn().find(x => x.belt); if (!it) return { n: '', slots: 1, of: '' };
  return { n: hbName(it), slots: Math.min(2, Math.max(1, +it.belt.slots || 1)), of: S(it.belt.of), ask: !it.belt.of };
}
/** Belt tools the character has, by name. */
const BELT_SLOT = /^(swift belt|belt tool)/;
const beltTools = () => [...C.gear.filter(g => !g.off && !g.forComp && BELT_SLOT.test(wornSlot(g))).map(gearName), ...hbOn().filter(it => BELT_SLOT.test(S(it.slot))).map(hbName)];
const beltTakesTools = b => !b.of || /tool/.test(b.of);
/** What is in the belt, one text per slot: as chosen, and empty slots take the belt tools left over. */
function beltHeld() {
  const b = beltNow(), have = beltTools(), T = toolSlots(), gone = new Set(HBP.entries.filter(e => BELT_SLOT.test(S(e.slot))).map(e => lc(hbName(e))));
  const chosen = ['belt1', 'belt2'].slice(0, b.slots).map(k => S(T[k]).trim()).map(n => gone.has(lc(n)) && !have.some(h => lc(h) === lc(n)) ? '' : n); // a tool that was sold leaves its slot
  const left = beltTakesTools(b) ? have.filter(n => !chosen.some(x => lc(x) === lc(n))) : [];
  return chosen.map(n => n || left.shift() || '');
}
/** Belt tools without a slot. */
const beltSpare = () => { const held = beltHeld().map(lc); return beltTools().filter(n => !held.includes(lc(n))); };
const beltOut = g => BELT_SLOT.test(wornSlot(g)) && beltSpare().includes(gearName(g));

const toolNames = l => l.map(hbName).join(', ');
/** For the Rulings tab: more belt tools than slots. Spare caster tools are fine: they are carried. */
function toolSlotIssues() {
  const spare = beltSpare(), b = beltNow(); if (!spare.length) return [];
  return [{ id: 'beltslot', label: 'CHECK', bad: true, title: `No belt tool slot for ${spare.join(', ')}`, body: `${b.n ? `${esc(b.n)} gives two slots, for ${esc(b.of || 'one kind of item')} only` : 'You have one belt tool slot, or two for one kind of item with a special belt'}. Choose what is in it: click the belt tool slot on the <a href="#" data-tab="gear">Gear &amp; wealth tab</a>. <span class="pill p-house">HOUSE RULE</span>` }];
}
/** One line for the sheet, '' when both slots are empty. */
function toolSlotLine() {
  const now = casterToolNow(), rest = casterTools().filter(it => it !== now), belt = beltHeld().filter(Boolean);
  return [now && `Caster tool: ${hbName(now)}${rest.length ? ` (carried: ${toolNames(rest)})` : ''}`, belt.length && `Belt tool${belt.length > 1 ? 's' : ''}: ${belt.join(', ')}`].filter(Boolean).join(' · ');
}
/** The controls of the tool slots, in the box of the equipment slots on the Gear tab (70-gear-slots.js). */
function toolSlotControls() {
  const tools = casterTools(), now = casterToolNow(), b = beltNow(), held = beltHeld(), spare = beltSpare();
  const caster = !tools.length ? '<span class="mut">empty</span>' : tools.length === 1 ? `<b>${esc(hbName(now))}</b>` : `<select data-p="toolSlots.caster" aria-label="Caster tool in the slot">${tools.map(it => `<option value="${esc(it.id)}" ${it === now ? 'selected' : ''}>${esc(hbName(it))}</option>`).join('')}</select>`;
  const belt = held.map((n, i) => `<input list="beltList" data-p="toolSlots.belt${i + 1}" value="${esc(n)}" placeholder="empty: type or pick" aria-label="Belt tool slot ${i + 1}" autocomplete="off" style="width:220px">`).join(' ');
  const fits = [...new Set([...(beltTakesTools(b) ? beltTools() : []), ...C.gear.filter(g => !g.forComp && usedUpGear(g) && !/^(scroll|wand)\b/i.test(g.item)).map(gearName), ...hbOn().filter(it => it.group === 'bomb' || it.id === 'gambit-derringer').map(hbName)])];
  return `<div class="toolslots">
    <table class="bd"><tr><td>Caster tool</td><td>${caster}${tools.length > 1 ? `<div class="small mut">Only the tool in the slot works. Carried: ${esc(toolNames(tools.filter(it => it !== now)))}.</div>` : ''}</td></tr>
    <tr><td>Belt tool</td><td>${belt}<datalist id="beltList">${fits.map(n => `<option value="${esc(n)}">`).join('')}</datalist>
      <div class="small mut">${b.n ? `${esc(b.n)}: ${b.slots} slots, only for ${b.ask ? inp('toolSlots.of', 'text', 'placeholder="which kind of item?" aria-label="What this belt is for" style="width:170px"') : esc(b.of)}.` : 'One slot, used as a swift action. A special belt gives two for one kind of item.'}</div>
      ${spare.length ? `<div class="small bad">No slot for ${esc(spare.join(', '))}.</div>` : ''}</td></tr></table></div>`;
}
