/* ---------- sigils of the Gambit ----------
   With the Gambit house rules on, magic goes onto things as sigils (also called runes); C.gambit off: nothing here applies.
   Two kinds, and neither needs a field of its own in a save, so older characters are right as they are:
   1. Resistance and ability scores (SIGIL_ITEMS). The gear row is the Cloak of Resistance, the belt or the headband of the rules, with
      its price and effects. It lies on top of what is worn in the same slot, so it takes no slot: isSigil(g), and wornSlot() calls its
      place "sigil shoulders" (92-quick-fill.js), one per slot. Moving it is free: it is on whatever is worn there.
   2. Weapons, armor and shields. "+1 keen longsword" is a masterwork longsword with sigils; name, price and effects follow from both
      as in the item maker. Sigils taken off are a gear row of their own, "Weapon sigils (+1 keen)", read from its name.
        sigilSet(g)          { mode, enh, abil: [names] } of a weapon, armor, shield or loose row; null: it can't have any
        setSigils(g, set)    changes them, with name, price, effects and attack rows
        moveSigils(g, to)    to another row, or off (to = null); two rows that both have some swap. What was paid moves along.
   Price: that of the normal magic item. Only masterwork takes sigils (sigilReady). Magic weapons and armor with a name of their own
   (Celestial Armor) take none; an artifact that does would be an exception in sigilArms(). */
const SIGIL_ITEMS = { shoulders: /^cloak of resistance\b/i, belt: /^belt of (giant strength|incredible dexterity|mighty constitution|physical (might|perfection))\b/i, headband: /^headband of (alluring charisma|inspired wisdom|vast intelligence|mental (prowess|superiority))\b/i };
/** The slot whose item this gear row lies on as a sigil, or ''. */
const sigilSlot = g => (C.gambit && !g.made && Object.keys(SIGIL_ITEMS).find(k => SIGIL_ITEMS[k].test(S(g.item).trim()))) || '';
const isSigil = g => !!sigilSlot(g);
/** The rows worn in a slot by the same wearer, sigils or the items under them. */
const wornAt = (slot, g, sigils) => C.gear.filter(h => h !== g && !h.off && !h.forComp === !g.forComp && S(h.item).trim() && isSigil(h) === sigils && gearPlaces(h).some(way => way.includes(slot)));
/** What a worn sigil lies on, by name; '' is a plain cloak, belt or band. */
const sigilHost = g => { const k = sigilSlot(g), h = wornAt(k, g, false)[0]; return h ? gearName(h) : g.forComp ? '' : (hbOn().filter(it => !isCasterTool(it) && placesOf(S(it.slot).split(',')[0]).some(way => way.includes(k))).map(hbName)[0] || ''); };

/* ---- on weapons, armor and shields ---- */
const LOOSE_SIGILS = /^(weapon|armor|shield) sigils \((.+)\)$/i, LOOSE_BASE = { weapon: 'longsword', armor: 'full plate', shield: 'heavy steel' };
const looseSigils = g => { const m = LOOSE_SIGILS.exec(gearName(g)), A = m && readArms(`${m[2]} ${LOOSE_BASE[lc(m[1])]}`); return A && !A.left && A.enh ? { mode: lc(m[1]), enh: A.enh, abil: A.abil.map(it => it.n) } : null; };
/** A weapon, armor or shield row as an item maker recipe; null for anything else and for magic arms with a name of their own. */
function sigilArms(g) {
  if (g.made) return isArmsMode(g.made.mode) && armsQuote(g.made).name ? Object.assign({}, g.made, { abil: [...(g.made.abil || [])] }) : null;
  const own = ITEM.get(lc(gearName(g))), A = !(own && MAGIC_GROUP.test(own.g || '')) && readArms(gearName(g)); if (!A || A.left || !mkGroupOk(A.mode, A.e.g)) return null;
  return { mode: A.mode, base: A.e.n, enh: A.enh, mw: A.mw, mat: A.mat, abil: A.abil.map(it => it.n) };
}
const sigilSet = g => { const x = looseSigils(g) || sigilArms(g); return x && { mode: x.mode, enh: +x.enh || 0, abil: [...x.abil] }; };
const sigilReady = x => !!x.mw || +x.enh > 0 || !!(MATERIALS[x.mat] || {}).mw;
const plusName = s => [s.enh ? `+${s.enh}` : '', ...s.abil.map(n => abilityWord(qItem(n, s.mode)))].filter(Boolean).join(' ');
/** What the sigils alone cost. */
const sigilPrice = s => { const x = { mode: s.mode, base: LOOSE_BASE[s.mode], mw: true, mat: '' }; return armsQuote({ ...x, enh: s.enh, abil: s.abil }).total - armsQuote({ ...x, enh: 0, abil: [] }).total; };
/** Why these sigils can't go on that row ('' when they can). */
function sigilProblem(g, s) {
  if (looseSigils(g)) return ''; const x = sigilArms(g); if (!x || x.mode !== s.mode) return 'another kind of item'; if (!sigilReady(x)) return 'not masterwork';
  return armsQuote({ ...x, enh: s.enh, abil: s.abil, mw: true }).problems.join('; ');
}
/** The attack rows made with this weapon: by its name, its own hand's when there are two alike, else by the kind of weapon if it is the only one. */
function sigilAttacks(g, base) {
  const name = lc(gearName(g)), twins = C.gear.filter(h => lc(gearName(h)) === name).length > 1, own = C.attacks.filter(a => lc(oneName(a.weapon)) === name);
  if (own.length) { const hand = own.filter(a => (a.hand === 'off') === (g.hand === 'off')); return twins ? (hand.length ? hand : own).slice(0, 1) : own; }
  const kind = n => (weaponOf(n).w || {}).n; return C.gear.filter(h => kind(h.item) === base).length > 1 ? [] : C.attacks.filter(a => kind(a.weapon) === base);
}
/** Gives the row this recipe: name, price, effects and attacks. pay: how much of the change in price was paid, 0 to 1 (null: as the row says). worth: price against the usual one. */
function setArms(g, made, pay = null, worth = 1) {
  const n = gearQty(g); setGearQty(g, 1);
  const x = sigilArms(g), old = armsQuote(x), Q = armsQuote(made), name = gearName(g), more = (Q.total - old.total) * worth, paid = gearPaid(g), was = +x.enh || 0;
  const tail = (/(\s*\([^()]*\))+$/.exec(name) || [''])[0], size = (readArms(name) || {}).size, own = lc(name).indexOf(lc(old.name));
  const now = own >= 0 ? name.slice(0, own) + Q.name + name.slice(own + old.name.length) : Q.name + (lc(Q.name).endsWith(lc(tail)) ? '' : tail) + (size && !lc(tail).includes(size) ? ` (${size})` : '');
  if (made.mode === 'weapon') for (const a of sigilAttacks(g, old.base.n)) { a.weapon = now; if (a.enh !== '' && a.enh != null && +a.enh === was) a.enh = ''; }
  if (made.mode !== 'weapon') g.effects = !g.made && gearFxUntouched(name, g.effects) || g.effects === old.effects ? Q.effects : S(g.effects).replace(/\b(ac (?:armor|shield) \+)(\d+)/i, (all, a, v) => a + Math.max(0, +v + (+made.enh || 0) - was));
  if (g.made) { g.made = Object.assign(made, { full: Q.mundane }); g.note = old.quals.length || Q.quals.length ? [MATERIALS[made.mat] && made.mat, ...Q.quals.map(it => it.n)].filter(Boolean).join(', ') : g.note; }
  const m = +g.market || 0, share = pay ?? (more >= 0 ? 1 : m ? paid / m : 0); g.item = now; g.market = Math.max(0, cents(m + more));
  const want = Math.max(0, cents(paid + more * share)); if ((pay != null || g.how === 'custom') && Math.abs(gearPaid(g) - want) > 0.01) { g.how = 'custom'; g.paid = want; }
  setGearQty(g, n);
}
/** The sigils of a row. Those of a loose row change its name and price. */
function setSigils(g, s, pay = null, worth = 1) {
  if (!looseSigils(g)) return setArms(g, Object.assign(sigilArms(g), { enh: s.enh, abil: s.abil, mw: true }), pay, worth);
  const m = cents(sigilPrice(s) * worth); Object.assign(g, { item: `${cap(s.mode)} sigils (${plusName(s)})`, market: m, how: 'custom', paid: cents(m * pay) }); if (pay === 1 || pay === 0) { g.how = pay ? 'bought' : 'found'; delete g.paid; }
}
/** What was paid for a row's sigils, 0 to 1, and what they cost against the usual price. */
function sigilTerms(g, s) {
  const m = +g.market || 0; if (looseSigils(g)) return { pay: m ? gearPaid(g) / m : 0, worth: m / (sigilPrice(s) * gearQty(g)) };
  return { pay: g.how === 'custom' ? (m ? Math.min(1, gearPaid(g) / m) : 0) : ({ found: 0, crafted: 0.5 })[g.how] ?? 1, worth: Math.min(1, m / (armsQuote(sigilArms(g)).total - armsQuote({ ...sigilArms(g), enh: 0, abil: [], mw: true }).total)) }; // a row typed in without a price has none to pass on
}
function moveSigils(g, to) {
  const s = sigilSet(g), T = sigilTerms(g, s), none = { mode: s.mode, enh: 0, abil: [] }; let had = to && sigilSet(to); if (had && !had.enh) had = null; const H = had && sigilTerms(to, had);
  if (!to) { const loose = { item: `${cap(s.mode)} sigils (${plusName(s)})`, market: 0, how: 'bought', effects: '', note: '' }; if (g.forComp) loose.forComp = true; setSigils(g, none, T.pay, T.worth); setSigils(loose, s, T.pay, T.worth); C.gear.push(loose); return; }
  if (had) setSigils(to, none, H.pay, H.worth); if (!looseSigils(g)) setSigils(g, none, T.pay, T.worth);
  setSigils(to, s, T.pay, T.worth);
  if (had) setSigils(g, had, H.pay, H.worth); else if (looseSigils(g)) { C.gear.splice(C.gear.indexOf(g), 1); showGear(to); }
}

/* ---- in the editing menu of the Gear tab ---- */
const SIGIL_PILL = '<span class="pill p-house">HOUSE RULE</span>';
/** Where a row's sigils can go, as options; what doesn't fit is listed with the reason. */
function sigilTargets(g, s) {
  return C.gear.map((h, i) => ({ h, i, x: h !== g && !looseSigils(h) && sigilArms(h) })).filter(o => o.x && o.x.mode === s.mode).map(({ h, i, x }) => {
    const swap = +x.enh > 0, no = gearQty(h) > 1 ? 'more than one' : sigilProblem(h, s) || (swap && sigilProblem(g, sigilSet(h)));
    return `<option value="${i}" ${no ? 'disabled' : ''}>${swap ? 'swap with ' : ''}${esc(gearName(h))}${h.forComp ? ' (companion)' : ''}${no ? ` · ${esc(no)}` : ''}</option>`; }).join('');
}
function sigilMenu(g, i) {
  if (!C.gambit || !S(g.item).trim()) return ''; const box = h => `<div class="small sigils">${SIGIL_PILL} ${h}</div>`, k = sigilSlot(g);
  if (k) { const host = sigilHost(g); return box(`<b>A sigil.</b> ${g.off ? 'It works once it is on something you wear.' : host ? `It is on your ${esc(host)} and takes no slot of its own.` : `It is on a plain ${({ shoulders: 'cloak', belt: 'belt', headband: 'headband' })[k]}. Wear another item in that slot, and it goes on top.`}`); }
  const loose = looseSigils(g), s = sigilSet(g);
  if (!s) {
    const on = !g.off && Object.keys(SIGIL_ITEMS).find(q => gearPlaces(g).some(way => way.includes(q))); if (on) {
      const now = wornAt(on, g, true)[0], l = D.items.filter(x => SIGIL_ITEMS[on].test(x.n) && x.gp != null).sort((a, b) => a.gp - b.gp), at = now && lc((findItem(now.item) || {}).n);
      return box(`<label>Sigil on it <select data-sig="slot" data-i="${i}"><option value="">none</option>${l.map(x => `<option value="${esc(x.n)}" ${lc(x.n) === at ? 'selected' : ''}>${esc(slotShort(x.n))} · ${gp(priceOf(x))}</option>`).join('')}</select></label>`); }
    return gearKind(g) === 'weapon' || gearKind(g) === 'armor' ? magicGear(g) ? box('It has magic of its own and takes no sigils, unless your GM makes an exception.') : '' : ''; }
  if (!loose && !sigilReady(sigilArms(g))) return box(`Only a masterwork ${s.mode} takes sigils. <button class="btn small" data-sig="mw" data-i="${i}">Make it masterwork, ${s.mode === 'weapon' ? 300 : 150} gp</button>`);
  const chips = s.abil.map((n, j) => `<span class="chip">${abilityLink(n, s.mode)}${loose ? '' : ` <button class="btn x" data-sig="drop" data-i="${i}" data-j="${j}" aria-label="Remove ${esc(n)}">×</button>`}</span>`).join(' '), e = EQUIP.get(lc((sigilArms(g) || {}).base || ''));
  const fits = it => s.mode !== 'weapon' || qualityFits(it, e), list = 'sigilList-' + s.mode, targets = s.enh && gearQty(g) === 1 ? sigilTargets(g, s) : '';
  return box(`<b>Sigils</b> ${loose ? esc(plusName(s)) : `<select data-sig="enh" data-i="${i}" aria-label="Enhancement sigil">${[0, 1, 2, 3, 4, 5].map(n => `<option value="${n}" ${n === s.enh ? 'selected' : ''} ${!n && s.abil.length ? 'disabled' : ''}>${n ? '+' + n : 'none'}</option>`).join('')}</select>`} ${chips}
    ${loose ? '' : `<input list="${list}" data-sig="add" data-i="${i}" placeholder="Add an ability" aria-label="Add an ability as a sigil" autocomplete="off">${datalist(list, lc((e || {}).n), () => mkQualities(s.mode).filter(fits).map(it => `<option value="${esc(it.n)}">${priceLabel(it)}</option>`).join(''))}`}
    ${s.enh && gearQty(g) === 1 && (targets || !loose) ? `<label>${loose ? 'Put them on' : 'Move them'} <select data-sig="move" data-i="${i}"><option value="">choose</option>${targets}${loose ? '' : '<option value="off">take them off</option>'}</select></label>` : loose ? `<span class="mut">You have no other ${s.mode} to put them on.</span>` : ''}<div class="bad" role="alert" data-sigbad></div>`);
}
/** Puts this sigil on a slot, in place of the one there; '' takes it away, with an Undo. */
function sigilOnSlot(g, name) {
  const k = Object.keys(SIGIL_ITEMS).find(q => gearPlaces(g).some(way => way.includes(q))), now = wornAt(k, g, true)[0], open = GL.open;
  if (!name) { if (now) removeGear(now); } else if (now) renameGear(now, name);
  else { const s = { item: '', market: 0, how: 'bought', effects: '', note: '' }; if (g.forComp) s.forComp = true; renameGear(s, name); C.gear.push(s); }
  GL.open = open;
}
document.addEventListener('change', e => {
  const a = e.target.dataset && e.target.dataset.sig, g = a && C.gear[+e.target.dataset.i], v = e.target.value; if (!g) return;
  if (a === 'slot') sigilOnSlot(g, v);
  else if (a === 'move') { if (v === '') return; moveSigils(g, v === 'off' ? null : C.gear[+v]); }
  else {
    const s = sigilSet(g); if (a === 'enh') s.enh = +v;
    else { const it = qItem(v.trim(), s.mode); if (!v.trim()) return; if (it && !s.abil.some(n => qLink(qItem(n, s.mode)) === qLink(it))) s.abil.push(it.n); s.enh = s.enh || 1;
      if (!it) { e.target.parentElement.querySelector('[data-sigbad]').textContent = `"${v}" isn't a ${s.mode} ability in the reference files.`; return; } }
    const no = sigilProblem(g, s); if (no) { render(); const bad = document.querySelector('.inv.open [data-sigbad]'); if (bad) bad.textContent = no; return; }
    setSigils(g, s);
  }
  render();
});
document.addEventListener('click', e => {
  const t = e.target.closest('button[data-sig]'), g = t && C.gear[+t.dataset.i]; if (!g) return;
  if (t.dataset.sig === 'mw') setArms(g, Object.assign(sigilArms(g), { mw: true })); else { const s = sigilSet(g); s.abil.splice(+t.dataset.j, 1); setSigils(g, s); }
  render();
});
