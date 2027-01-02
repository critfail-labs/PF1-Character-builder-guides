/* ---------- the inventory on the Gear tab ----------
   gearCard(R)          the list: one line per row of C.gear with amount and weight, sorted into GEAR_GROUPS. A click on a line
                        opens its editing menu (gearEditor); one line is open at a time.
   gearGroup(g)         which group a row belongs to. Worn or not is g.off, which also switches its effects off.
   setGearQty(g, n)     the only place that changes an amount. The amount stays in the name ("Javelin ×5", read by gearQty) and
                        market is the price of all of them, as in every saved character.
   GL                   what is open and what was just removed; not part of the character.
   New rows: addGearRow(). To show the row that holds a control: gearReveal(selector). */
const GEAR_GROUPS = [['worn', 'Worn and held'], ['off', 'Not worn'], ['magic', 'Magic items'], ['use', 'Consumables'], ['plain', 'Mundane gear'], ['comp', 'Worn by your companion'], ['away', 'Mounts, vehicles and what they carry'], ['new', 'New item']];
const GL = { open: null, gone: null };
const KIND_ORDER = ['weapon', 'armor', 'worn', 'pack'];
const USED_UP_GROUP = /^(potions|poisons|drugs|weapons-ammo|gear-(alchemical|concoction|food|herbs|pharma|tincture))/;
const USED_UP_NAME = /^(potion|oil|scroll|wand|elixir|dust|incense|salve|unguent|bead of force|elemental gem|feather token|sovereign glue|universal solvent|alchemist's fire|acid|holy water|antitoxin|tanglefoot|thunderstone|sunrod|tindertwig|torch|candle)s?\b|\brations?\b/i;
const MAGIC_GROUP = /^(armor-and|artifacts|cursed|intelligent|other-|potions|rings|rods|staves|weapons-[a-z]-[a-z]|wondrous)/;
const AWAY_GROUP = /^(vehicles|gear-(lodging|mounts|siege|transport))/;
const gearRec = g => (g.made ? null : findItem(g.item));
const usedUpGear = g => {
  if (g.made) return !isArmsMode(g.made.mode); const w = weaponOf(g.item).w;
  return !!(w && /^weapons-/.test(w.g || '') && !w.dmg) || USED_UP_GROUP.test((gearRec(g) || {}).g || '') || USED_UP_NAME.test(g.item);
};
const magicGear = g => { const A = g.made ? g.made : readArms(g.item); return !!(A && +A.enh > 0) || !!looseSigils(g) || MAGIC_GROUP.test((gearRec(g) || {}).g || ''); };
function gearGroup(g) {
  if (!S(g.item).trim()) return 'new'; if (g.forComp) return 'comp';
  if (g.on || AWAY_GROUP.test((gearRec(g) || {}).g || '')) return 'away';
  if (usedUpGear(g)) return 'use';
  if (g.off) return 'off';
  return gearKind(g) !== 'pack' ? 'worn' : magicGear(g) ? 'magic' : 'plain';
}
function setGearQty(g, n) {
  n = Math.max(1, Math.min(KIT_MOST, Math.floor(+n) || 1)); const was = gearQty(g), all = v => Math.round(v / was * n * 100) / 100; if (n === was) return;
  g.item = n > 1 ? `${gearName(g)} ×${n}` : gearName(g); g.market = all(+g.market || 0); if (+g.paid) g.paid = all(+g.paid);
}
/** Another item in the row: fills its price and effect, unless they were typed in by hand. The amount stays, unless the new name has one. */
function renameGear(g, name) {
  const typed = gearQty({ item: name }), n = typed > 1 ? typed : gearQty(g), was = findItem(g.item), prev = gearName(g); setGearQty(g, 1);
  const plain = gearName({ item: S(name).trim() }); g.item = startTier(plain) || plain; // "Pearl of Power" alone: its first tier (00-item-tiers.js)
  if (lc(g.item) !== lc(prev)) delete g.charges;
  const it = findItem(g.item);
  if (it && it.gp != null && (!(+g.market) || (was && priceOf(was) === +g.market))) g.market = priceOf(it);
  if (gearFxUntouched(prev, g.effects)) g.effects = gearEffectGuess(g.item, g.note);
  setGearQty(g, n);
}
const showGear = g => { GL.open = g; GL.gone = null; };
function addGearRow() {
  const blank = C.gear.find(g => gearGroup(g) === 'new'); // one empty line is enough
  if (!blank) C.gear.push({ item: '', market: 0, how: 'bought', effects: '', note: '' }); showGear(blank || C.gear[C.gear.length - 1]);
}
function removeGear(g) { const at = C.gear.indexOf(g); if (at < 0) return; C.gear.splice(at, 1); GL.gone = S(g.item).trim() ? { g, at, of: C } : null; if (GL.open === g) GL.open = null; }
/** Opens the row whose editing menu has the control a reminder points to, and returns the control. */
function gearReveal(sel) {
  if (tab !== 'gear') return null; const box = document.createElement('template');
  const g = C.gear.find((g, i) => { box.innerHTML = gearEditor(g, i, R); return box.content.querySelector(sel); }); if (!g) return null;
  showGear(g); render(); return document.querySelector(sel);
}

/* ---- weight ---- */
/** What the character carries, in pounds: not the companion's things, mounts, vehicles and what lies on them. */
const carriedWeight = () => C.gear.reduce((t, g) => t + (/^(comp|away|new)$/.test(gearGroup(g)) ? 0 : gearWeight(g)), 0);
function loadLine(R) {
  const w = carriedWeight(), heavy = heavyLoadNow(R), light = Math.floor(heavy / 3), medium = Math.floor(heavy * 2 / 3);
  const load = w <= light ? `light load, up to ${lb(light)}` : w <= medium ? `medium load, over ${lb(light)}` : w <= heavy ? `heavy load, over ${lb(medium)}` : `more than you can carry, ${lb(heavy)}`;
  return `<span class="${w <= light ? '' : w <= heavy ? 'warn' : 'bad'}">You carry <b>${lb(w)}</b> (${load})</span>${w > light ? ' <span class="mut">The sheet doesn\'t lower your speed or skills for it.</span>' : ''}`;
}

/* ---- the list ---- */
/** The amount with minus and plus. typed: with a box to type it in (editing menu). */
const gearStep = (g, i, typed) => { const n = gearQty(g), name = esc(gearName(g) || 'new item');
  return `<span class="kitstep invstep"><button class="btn" data-gl="less" data-i="${i}" aria-label="One less: ${name}">−</button>${typed ? `<input type="text" inputmode="numeric" maxlength="3" autocomplete="off" value="${n}" data-glq="${i}" aria-label="Amount: ${name}">` : `<span class="invn" aria-label="Amount">${n}</span>`}<button class="btn" data-gl="more" data-i="${i}" aria-label="One more: ${name}">+</button></span>`; };
/** The small line under a name: what it is, and what still needs a look. */
function gearTags(g) {
  const it = gearRec(g), kind = gearKind(g), slot = lc((it || {}).slot || '').replace(/^(none|see text|special).*/, ''), cf = g.how === 'crafted' ? craftFeatFor(g) : null;
  const parts = [it && it.hb ? '<span class="pill p-house">HOMEBREW</span>' : '', magicGear(g) ? 'magic' : '', isSigil(g) && !g.off ? `sigil on ${esc(sigilHost(g) || 'a plain item')}` : '', kind === 'weapon' || kind === 'armor' ? kind : esc(slot), gearHolds(g) ? (holdsWhat(g) ? `holds ${esc(holdsWhat(g))}` : 'nothing in it yet') : '', isWandOrStaff(g) ? `${chargesLeft(g)} of ${chargesMax(g)} charges` : '', g.how !== 'bought' ? esc(g.how) : '',
    !g.off && !g.forComp && armorHalved(g) ? 'armor bonus halved for your size' : '', gearOptions(g.item) && !gearOptionNow(g) ? '<span class="warn">choice open</span>' : '', cf && cf.length && !cf.some(hasFeat) ? '<span class="bad">feat missing</span>' : '',
    !it && !g.made && !looseSigils(g) && !itemKnown(g.item) ? '<span class="warn">not in the reference files</span>' : ''].filter(Boolean).join(' · ');
  return `${parts}<span class="invgp">${parts ? ' · ' : ''}${gp(+g.market || 0)}</span>`; // narrow screens, which have no price column
}
function gearLine(g, i, R) {
  const open = GL.open === g, w = gearWeight(g);
  return `<li class="inv${open ? ' open' : ''}"><div class="invrow"><button class="invname" data-gl="open" data-i="${i}" aria-expanded="${open}"><b>${esc(gearName(g).replace(/\s*\[\d+ charges?\]$/, '') || 'New item')}</b><span class="small mut">${g.item ? gearTags(g) : 'type its name below'}</span></button>${gearStep(g, i)}<span class="invwt">${w ? lb(w) : '—'}</span><span class="invcost">${gp(+g.market || 0)}</span></div>${open ? gearEditor(g, i, R) : ''}</li>`;
}
/** Armor made for a Tiny character: the rule, and the switch for a game that doesn't use it. */
function halvedArmorCheck(g) {
  const was = C.fullArmor; C.fullArmor = false; const h = !g.forComp && armorHalved(g); C.fullArmor = was; if (!h) return '';
  return `<label title="Core Rulebook, table 6-8: armor for Tiny and smaller creatures gives half its armor bonus. Its enhancement bonus stays whole.">${inp('fullArmor', 'checkbox')} my GM gives Tiny armor its full bonus (+${h.full} instead of +${h.now})</label>`;
}
function gearEditor(g, i, R) {
  const it = gearRec(g), cf = g.how === 'crafted' ? craftFeatFor(g) : null, craftOk = cf == null ? null : (!cf.length || cf.some(hasFeat)), n = gearQty(g), field = (name, html) => `<label><span>${name}</span>${html}</label>`;
  const link = it && it.hb ? ' <span class="pill p-house">HOMEBREW</span>' : it ? ` <a class="rl" href="${esc(url(it) || '#')}" target="_blank" title="Archives of Nethys">↗</a>` : g.item && !g.made && !looseSigils(g) && !itemKnown(g.item) ? ' <span class="small warn" title="not in reference files">?</span>' : '';
  return `<div class="invedit"><div class="invitem"><input list="itemList" data-p="gear.${i}.item" value="${esc(gearName(g))}" placeholder="Type an item" aria-label="Item" autocomplete="off">${link}</div>${gearSkillPicks(g)}${gearInfo(g, it)}${gearOptionSelect(g, i)}${gearHoldsPick(g, i)}${chargesInput(g, i)}${sigilMenu(g, i)}
    <div class="invfields"><div class="invqty"><span>Quantity</span>${gearStep(g, i, true)}</div>${field(n > 1 ? `Market, all ${n}` : 'Market', inp(`gear.${i}.market`, 'number'))}${field('How', sel(`gear.${i}.how`, ['bought', 'crafted', 'found', 'custom']))}${g.how === 'custom' ? field('Paid', inp(`gear.${i}.paid`, 'number')) : `<div><span>Paid</span>${gp(gearPaid(g))}</div>`}<div><span>Sells for</span>${gp(gearSell(g))}</div><div><span>Weight</span>${gearWeight(g) ? lb(gearWeight(g)) : '—'}</div></div>
    ${g.how === 'crafted' ? `<div class="small ${craftOk === false ? 'bad' : craftOk ? 'ok' : 'warn'}">${craftOk === false ? 'Crafting needs ' + esc(cf.join(' or ')) : craftOk ? '✓ ' + esc((cf || []).join(', ')) : 'Crafting feat unknown'}</div>` : ''}
    <div class="invchecks">${g.off || (g.item && gearKind(g) !== 'pack') ? `<label title="Off: it is carried, and its bonuses don't count"><input type="checkbox" data-p="gear.${i}.off" data-invert="1" ${g.off ? '' : 'checked'}> worn or held</label>` : ''}${R.comp && !R.comp.none || g.forComp ? `<label title="Its effects go to the companion, not you">${inp(`gear.${i}.forComp`, 'checkbox')} worn by companion</label>` : ''}${halvedArmorCheck(g)}</div>
    <div class="invlong">${field('Effects (mini-format)', inp(`gear.${i}.effects`))}${field('Note', inp(`gear.${i}.note`))}</div>
    <div class="row"><button class="btn pri" data-gl="done">Done</button><button class="btn" data-gl="del" data-i="${i}">Remove</button></div></div>`;
}
function gearCard(R) {
  if (GL.open && !C.gear.includes(GL.open)) GL.open = null; if (GL.gone && GL.gone.of !== C) GL.gone = null;
  const by = new Map(GEAR_GROUPS.map(([k]) => [k, []])); C.gear.forEach((g, i) => by.get(gearGroup(g)).push({ g, i, k: KIND_ORDER.indexOf(gearKind(g)) }));
  const back = GL.gone && `<li class="inv invgone"><span>Removed ${esc(GL.gone.g.item)}.</span> <button class="btn" data-gl="back">Undo</button></li>`, backAt = GL.gone && gearGroup(GL.gone.g);
  if (GL.gone) by.get(backAt).push({ g: GL.gone.g, k: KIND_ORDER.indexOf(gearKind(GL.gone.g)) });
  let h = '';
  for (const [key, title] of GEAR_GROUPS) {
    const rows = by.get(key).sort((a, b) => a.k - b.k || gearName(a.g).localeCompare(gearName(b.g)) || a.i - b.i), w = rows.reduce((t, x) => t + (x.i == null ? 0 : gearWeight(x.g)), 0); if (!rows.length && key !== 'worn') continue;
    const list = rows.length ? `<ul class="invlist">${rows.map(x => x.i == null ? back : gearLine(x.g, x.i, R)).join('')}</ul>` : '';
    h += `<h3 class="invhead"><span>${title}</span><span class="mut">${w ? lb(w) : ''}</span></h3>${key === 'worn' ? slotsHtml(list) : list}`; // the equipment slots: 70-gear-slots.js
  }
  return `<h2>Inventory</h2>${C.gear.length ? `<p class="small">${loadLine(R)}</p>` : '<p class="mut">Nothing yet. Add an item, or take a kit above.</p>'}${h}<p><button class="btn" data-act="addGear">Add item</button></p>`;
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-gl]'); if (!t) return; const a = t.dataset.gl, g = C.gear[+t.dataset.i];
  if (a === 'back') { if (GL.gone) C.gear.splice(GL.gone.at, 0, GL.gone.g); GL.gone = null; render(); return; }
  if (a === 'done') GL.open = null;
  else if (!g) return;
  else if (a === 'open') { const was = GL.open; showGear(was === g ? null : g); }
  else if (a === 'del' || (a === 'less' && gearQty(g) === 1)) removeGear(g);
  else { GL.gone = null; setGearQty(g, gearQty(g) + (a === 'more' ? 1 : -1)); }
  render();
});
document.addEventListener('change', e => { const i = e.target.dataset && e.target.dataset.glq, g = i != null && C.gear[+i]; if (!g) return; if (+e.target.value === 0 && e.target.value.trim()) removeGear(g); else setGearQty(g, e.target.value); render(); });
document.addEventListener('focusin', e => { if (e.target.matches('[data-glq]')) e.target.select(); });
