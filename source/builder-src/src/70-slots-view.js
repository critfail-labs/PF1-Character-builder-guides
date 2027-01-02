/* ---------- prepared spells, slot by slot: what is drawn and clicked ----------
   Spells tab: slotRows() draws a level as one line per slot. A line is dragged by its handle onto another slot (slots: 69-spell-slots.js),
     ✦ opens the metamagic of that spell, "+1" prepares it once more, × empties the slot; an open slot takes what is added next.
   Sheet and Play: slotUse() is one slot with its box: a click casts that spell, which stays readable but struck out. The ▾ beside it
     casts it with a metamagic rod, or loses it for another spell. recallHtml() stands at a pearl of power: what it can bring back.
   Everything is a data-spslot="what" with data-k, the slot's key; one listener at the end does it all.
   SLOT_UI is page state, not part of the character: aim (the open slot the next spell goes into), meta (the slot whose metamagic is open),
   full (a question: which spell makes room), say (what was just done or why not). */
const SLOT_UI = { aim: '', meta: '', full: null, say: null };
const slotBtn = (what, key, label, title, more = '') => `<button type="button" class="btn small" data-spslot="${what}" data-k="${esc(key)}" title="${esc(title)}" aria-label="${esc(title)}" ${more}>${label}</button>`;

/* ----- the Spells tab ----- */
const slotWord = x => x.own ? `${x.own} slot` : x.school ? 'School slot' : '';
function slotRow(x) {
  const word = slotWord(x), lead = `<span class="sno">${x.own ? '✧' : x.i + 1}</span>`, cls = ['slotrow', x.spent && 'spent', x.over && 'over', !x.n && 'open', SLOT_UI.aim === x.key && 'aim'].filter(Boolean).join(' ');
  const note = [word && `<span class="pill slotkind">${esc(word)}</span>`, x.spent && `<span class="small mut">${x.as ? `spent on ${esc(x.as)}` : 'cast today'}</span>`, x.over && '<span class="bad small">no slot for this</span>'].filter(Boolean).join(' ');
  if (x.own) return `<div class="${cls}" data-sk="${esc(x.key)}">${lead}<span class="sbody">${x.opts.length > 1 ? `<select data-slotown="${esc(x.key)}" aria-label="${esc(x.own)} slot">${x.opts.map(o => `<option value="${esc(o.n)}"${o.n === x.n ? ' selected' : ''}>${esc(o.n)} (${esc(o.from)})</option>`).join('')}</select>` : ''}${x.n ? `${spellLink(x.n)}${x.opts.length > 1 ? '' : ` <span class="small mut">${esc((x.opts[0] || {}).from)}</span>`}` : '<span class="mut">no spell for this level</span>'} ${note}</span></div>`;
  if (!x.n) return `<div class="${cls}" data-sk="${esc(x.key)}">${lead}<button type="button" class="slotopen" data-spslot="aim" data-k="${esc(x.key)}">${SLOT_UI.aim === x.key ? 'The next spell goes here' : 'Open slot'}</button>${note}</div>`;
  const metas = metaOf(spellParts(x.n).tag).meta, wrong = x.school && !sameSchool(x.n);
  return `<div class="${cls}" data-sk="${esc(x.key)}"><button type="button" class="sdrag" data-sdrag="${esc(x.key)}" title="Drag onto another slot to move this spell; the two change places. Keyboard: ↑ and ↓." aria-label="Move ${esc(x.n)}">⠿</button>${lead}<span class="sbody">${spellChipBody(x.n, x.s)} ${note}${wrong ? ` <span class="warn small">this slot takes ${esc(lc(C.school).replace(/ school$/, ''))} spells only</span>` : ''}</span>
    <span class="sbtns">${x.s && (metas.length || metaFeats().length) ? slotBtn('meta', x.key, '✦', `Metamagic for ${x.n}`, `aria-expanded="${SLOT_UI.meta === x.key}"`) : ''}${!x.over && openSpellSlot(x.K, x.s) >= 0 ? slotBtn('again', x.key, '+1', `Prepare ${x.n} once more`) : ''}${slotBtn('clear', x.key, '×', `Take out ${x.n}`)}</span></div>${SLOT_UI.meta === x.key ? metaPanel(x, metas) : ''}`;
}
/** Whether a spell may stand in the specialist's slot; true when the school isn't one of the eight (elemental schools have lists of their own). */
const sameSchool = n => { const sch = lc(S(C.school)).replace(/ school$/, ''), sp = spellNamed(n); return !sp || !/^(abjuration|conjuration|divination|enchantment|evocation|illusion|necromancy|transmutation)$/.test(sch) || lc(sp.sch) === sch; };
function metaPanel(x, metas) {
  const K = x.K, p = slotNeed(K, x.n), has = new Set(metas.map(m => m.feat)), rows = [...metaFeats(), ...metas.filter(m => !metaFeats().some(f => f.feat === m.feat))];
  const need = meta => p.lv == null ? null : slotNeed(K, metaName(p.base, meta, p.rest)).need, top = Math.max(...slotLevels(K).filter(s => ownCount(K, s)));
  const one = m => { const on = has.has(m.feat), bad = metaMisfit(m, p.sp);
    if (m.feat === HEIGHTEN.feat) { const now = (metas.find(y => y.feat === m.feat) || {}).up || 0, rest = metas.filter(y => y.feat !== m.feat), opts = [0]; for (let u = 1; p.lv + u <= 9; u++) if (need([...rest, { ...m, up: u }]) <= top) opts.push(u);
      return `<div class="metarow"><label>Heighten <select data-slotheight="${esc(x.key)}">${opts.map(u => `<option value="${u}"${u === now ? ' selected' : ''}>${u ? `to ${nth(p.lv + u)} level` : 'no'}</option>`).join('')}</select></label> <span class="small mut">${esc(m.says)}</span></div>`; }
    const then = need(on ? metas.filter(y => y.feat !== m.feat) : [...metas, m]), cant = !on && then > top;
    return `<div class="metarow"><label><input type="checkbox" data-slotmeta="${esc(x.key)}" data-m="${esc(m.word)}" ${on ? 'checked' : ''} ${cant ? 'disabled' : ''}> ${esc(m.short)}</label> <span class="small mut">${on ? '' : then == null ? '' : `${nth(then)}-level slot · `}${m.says ? esc(m.says) + ' · ' : ''}${ruleLink('feat', m.feat, 'rules')}</span>${cant ? ' <span class="small warn">you have no such slot</span>' : bad ? ` <span class="small warn">does nothing here: ${esc(bad)}</span>` : ''}${metaFeats().some(f => f.feat === m.feat) ? '' : ' <span class="small warn">you don\'t have this feat</span>'}</div>`; };
  const F = SLOT_UI.full && SLOT_UI.full.key === x.key ? SLOT_UI.full : null;
  return `<div class="metapanel">${p.lv == null ? '' : `<div class="small"><b>${esc(p.base)}</b>, ${nth(p.lv)} level${p.need > p.lv ? `, needs a ${nth(p.need)}-level slot` : ''}${p.by.length ? ` <span class="ok">(${esc(p.by.join(' and '))} makes it cheaper)</span>` : ''}</div>`}${rows.map(one).join('')}
    ${F ? `<div class="metafull"><b>Your ${nth(F.full)}-level slots are full.</b> Which spell makes room? ${slotsOf(K, F.full).filter(y => !y.own && !y.over).map(y => slotBtn('room', x.key, esc(y.n), `Take out ${y.n}`, `data-i="${y.i}"`)).join(' ')} ${slotBtn('noroom', x.key, 'None', 'Leave everything as it is')}</div>` : ''}</div>`;
}
/** A level's slots on the Spells tab. K: the caster; s: the level. */
function slotRows(K, s) {
  const say = SLOT_UI.say && SLOT_UI.say.pool === spellPool(K, s) ? `<div class="small ${SLOT_UI.say.bad ? 'bad' : 'ok'}" role="status">${esc(SLOT_UI.say.text)}</div>` : '';
  return `<div class="slots">${slotsOf(K, s).map(slotRow).join('')}</div>${say}`;
}
/** The search box of a level: its own spells, with metamagic those of this character that then need this level, and typed in full any lower one. */
function slotPicker(K, s) {
  const base = PICK.spell(s, [], () => {}), metas = metaFeats().filter(m => m.up && m.feat !== HEIGHTEN.feat), mine = [...new Set(slotLevels(K).filter(l => l && l < s).flatMap(l => prepared(K, l)))].map(n => spellNamed(n)).filter(Boolean);
  const more = s ? [...new Set(mine.flatMap(sp => metas.map(m => metaName(sp.n, [m]))))].filter(n => slotNeed(K, n).need === s) : [];
  const read = v => { const t = S(v).trim(), words = [...META_WORD.keys()].sort((a, b) => b.length - a.length); let rest = t; const meta = []; // "extended entangle" as well as "Entangle (extended)"
    for (let hit = true; hit && !spellNamed(rest);) { hit = false; for (const w of words) if (lc(rest).startsWith(w + ' ')) { const m = META_WORD.get(w); meta.push(m === HEIGHTEN ? { ...m, up: 1 } : m); rest = rest.slice(w.length + 1); hit = true; break; } }
    const p = spellParts(rest); return p.sp ? metaName(p.base, [...meta, ...metaOf(p.tag).meta]) : ''; };
  const rec = n => ({ sp: spellNamed(n), n }), at = (typeof SLOT_UI.aim === 'string' && SLOT_UI.aim.startsWith(spellPool(K, s) + '#')) ? `slot ${+SLOT_UI.aim.split('#')[1] + 1}` : '';
  return Object.assign({}, base, {
    placeholder: at ? `Spell for ${at}…` : base.placeholder, opts: [...base.opts, ...more.map(n => ({ v: n, label: `with metamagic, from ${nth(slotNeed(K, n).lv)} level` }))],
    find: v => { const n = read(v), p = n && slotNeed(K, n); return p && p.need != null && fitsSlot(K, n, s) ? rec(n) : null; },
    why: v => { const n = read(v), p = n && slotNeed(K, n); return p && p.need > s ? `${n} needs a ${nth(p.need)}-level slot.` : ''; },
    preview: r => (slotNeed(K, r.n).lv < s ? `<div class="small mut">${esc(r.n)}: a ${nth(slotNeed(K, r.n).lv)}-level spell in a ${nth(s)}-level slot.${metaOf(spellParts(r.n).tag).meta.length ? ' ' + esc(cap(metaSays(metaOf(spellParts(r.n).tag).meta))) + '.' : ''}</div>` : '') + base.preview(r.sp),
    add: r => { const list = prepList(K, s), i = SLOT_UI.aim.startsWith(spellPool(K, s) + '#') ? +SLOT_UI.aim.split('#')[1] : openSpellSlot(K, s); if (i >= 0) setSlot(K, s, i, r.n); else list.push(r.n); slotSaid(''); },
  });
}
const prepared = (K, s) => ((C[K.store.prepared] || {})[s] || []).filter(Boolean);
/** Forgets the open question and what was said; text: what to say now, at the level of pool. */
function slotSaid(text, pool = '', bad = false) { Object.assign(SLOT_UI, { aim: '', full: null, say: text ? { text, pool, bad } : null }); }

/* ----- the sheet and Play ----- */
const slotTag = x => x.rod ? ` with ${((ROD.exec(x.rod.replace(/^it:/, '').replace(/\b\w/g, c => c.toUpperCase())) || [])[1]) || ''} rod` : '';
/** The ▾ of a slot that isn't spent: rods, and what it can be lost for. */
function slotOther(x, R) {
  const day = daySpell(), rods = x.own && !x.n ? [] : rodsLeft(R).filter(r => x.n && castLevel(x.K, x.n, x.s) <= r.top), lose = x.own || !x.n ? [] : loseFor(x.K, x.s), opts = [];
  if (rods.length) opts.push(`<optgroup label="Cast it with a metamagic rod">${rods.map(r => `<option value="rod:${esc(r.key)}">${esc(r.n)} (${r.left} left)</option>`).join('')}</optgroup>`);
  if (day && day.lv <= x.s) opts.push(`<optgroup label="Spell of the day"><option value="as:${esc(day.sp.n + DAY_TAG)}">${esc(day.sp.n)}</option></optgroup>`);
  if (lose.length) opts.push(`<optgroup label="Lose it to cast">${lose.map(o => `<option value="as:${esc(o.n)}">${esc(o.n)}</option>`).join('')}</optgroup>`);
  return opts.length ? `<select class="slotmore noprint" data-slotmore="${esc(x.key)}" title="Cast something else with this slot, or use a rod" aria-label="Other ways to use the slot of ${esc(x.n || 'no spell')}"><option value="">▾</option>${opts.join('')}</select>` : '';
}
/** One slot with its box. link: n => html of the spell's name; more: html after it. */
function slotUse(x, R, link, more = '') {
  const back = x.spent && recallers(R).find(p => p.slots.some(y => y.key === x.key)), name = x.n ? link(x.n) : '<span class="mut">open</span>';
  return `<span class="suse${x.spent ? ' spent' : ''}"><span class="box ${x.spent ? 'used' : ''}" role="checkbox" aria-checked="${x.spent}" tabindex="0" data-spslot="cast" data-k="${esc(x.key)}" aria-label="${esc(x.n || 'Open slot')}" title="${x.spent ? 'Cast. Click to give the slot back' : `Cast ${esc(x.n || 'with this slot')}`}"></span><span class="slname">${name}</span>${x.own ? ` <span class="small mut">${esc(lc(x.own))}</span>` : ''}${x.spent ? `<span class="small mut sdone">${x.as ? ` lost for ${esc(x.as)}` : slotTag(x)}</span>${back ? ` ${slotBtn('recall', x.key, '↺', `Bring ${x.n} back with ${back.n}`, `data-p="${esc(back.key)}"`).replace('btn small', 'btn small noprint')}` : ''}` : slotOther(x, R) + more}</span>`;
}
/** Under a pearl of power: the spells it can bring back. */
function recallHtml(key, R) {
  const p = recallers(R).find(p => p.key === key); if (!p) return ''; const seen = new Map(); for (const x of p.slots) { const k = x.s + x.n; if (!seen.has(k)) seen.set(k, { x, n: 0 }); seen.get(k).n++; }
  if (!seen.size) return +C.used[key] ? '' : '<div class="small mut noprint">No spell of its level cast yet.</div>';
  return `<div class="row noprint recall"><span class="small">${p.half ? 'One more, of another level:' : 'Bring back:'}</span>${[...seen.values()].map(({ x, n }) => slotBtn('recall', x.key, `${esc(x.n)}${n > 1 ? ` (${n} cast)` : ''}${p.two ? ` <span class="mut">${nth(x.s)}</span>` : ''}`, `Bring ${x.n} back`, `data-p="${esc(key)}"`)).join('')}</div>`;
}
/** Play's log line for a spell just cast. */
function logCast(x, name, R) {
  const s = x.s, sp = spellNamed(name) || {}, meta = metaOf(spellParts(name).tag).meta, dc = slotDc(x.K, name, s);
  PLAY.log.unshift({ label: `Cast ${name}`, note: [`${nth(s)}-level slot`, dc && `DC ${dc} (${sp.save})`, `caster level ${x.K.cl + spellClMore(x.K, sp)}`, metaSays(meta)].filter(Boolean).join(' · ') }); PLAY.log.length = Math.min(PLAY.log.length, 30);
}

/* ----- what is clicked ----- */
function slotDo(what, key, d = {}) {
  const x = spellSlotAt(R, key); if (!x) return; const { K, s, i } = x, pool = spellPool(K, s), list = prepList(K, s);
  if (what === 'cast') { if (x.spent) spendSlot(x, { back: true }); else { spendSlot(x); if (x.n) logCast(x, x.n, R); } }
  else if (what === 'day') { const sp = daySpell(); if (x.spent) spendSlot(x, { back: true }); else if (sp) { spendSlot(x, { as: sp.sp.n + DAY_TAG }); logCast(x, sp.sp.n + DAY_TAG, R); } }
  else if (what === 'recall') { const p = recallers(R).find(p => p.key === d.p); if (p && p.slots.some(y => y.key === key)) { recallSlot(p, x); PLAY.log.unshift({ label: p.n, note: `${x.n} is prepared again` }); } }
  else if (what === 'aim') { slotSaid(''); SLOT_UI.aim = key; PICK_FOCUS = slotPickerId(K, s); }
  else if (what === 'clear') { setSlot(K, s, i, ''); slotSaid(''); SLOT_UI.meta = ''; }
  else if (what === 'again') { const to = openSpellSlot(K, s); if (to >= 0) setSlot(K, s, to, list[i]); slotSaid(''); }
  else if (what === 'meta') { const was = SLOT_UI.meta; slotSaid(''); SLOT_UI.meta = was === key ? '' : key; }
  else if (what === 'room') { const F = SLOT_UI.full; if (F) putMeta(x, F.meta, +d.i); }
  else if (what === 'noroom') slotSaid('');
  render();
}
function putMeta(x, meta, room) {
  const r = setMeta(x.K, x.s, x.i, meta, room); slotSaid('');
  if (r.full) { SLOT_UI.full = { ...r, key: x.key, meta }; return; }
  if (r.no) { SLOT_UI.say = { text: r.no, pool: spellPool(x.K, x.s), bad: true }; return; }
  const pool = spellPool(x.K, r.s); SLOT_UI.meta = `${pool}#${r.i}`; if (r.s !== x.s) SLOT_UI.say = { text: `${prepList(x.K, r.s)[r.i]} moved here from ${nth(x.s)} level.`, pool };
}
const slotPickerId = (K, s) => 'sp' + (K.ci.idx ? K.ci.idx + '_' : '') + s;
function slotMove(from, to) {
  const a = spellSlotAt(R, from), b = spellSlotAt(R, to); if (!a || !b || a.own || b.own) return;
  if (a.K.ci.idx !== b.K.ci.idx) { slotSaid('A spell stays with the class that prepares it.', spellPool(b.K, b.s), true); return render(); }
  const no = moveSlot(a.K, a, b); if (no === 'same') return; slotSaid(no, spellPool(b.K, b.s), !!no); if (!no) SLOT_UI.meta = ''; render();
}
document.addEventListener('click', e => { const t = e.target.closest('[data-spslot]'); if (!t) return; e.preventDefault(); slotDo(t.dataset.spslot, t.dataset.k, t.dataset); });
document.addEventListener('keydown', e => {
  const t = e.target; if (!t.dataset) return;
  if (/^(cast|day)$/.test(t.dataset.spslot) && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); slotDo(t.dataset.spslot, t.dataset.k); }
  if (t.dataset.sdrag && (e.key === 'ArrowUp' || e.key === 'ArrowDown')) { e.preventDefault(); const rows = [...document.querySelectorAll('#view .slotrow[data-sk]:not(.over)')].filter(r => !/#d/.test(r.dataset.sk)), at = rows.findIndex(r => r.dataset.sk === t.dataset.sdrag), to = rows[at + (e.key === 'ArrowUp' ? -1 : 1)];
    if (to) { const k = to.dataset.sk; slotMove(t.dataset.sdrag, k); (document.querySelector(`[data-sdrag="${CSS.escape(k)}"]`) || document.querySelector(`[data-sdrag="${CSS.escape(t.dataset.sdrag)}"]`) || t).focus(); } }
});
document.addEventListener('change', e => {
  const t = e.target, d = t.dataset; if (!d) return;
  if (d.slotown) { (C.ownSlots = C.ownSlots || {})[d.slotown] = t.value; render(); }
  else if (d.slotmore && t.value) { const x = spellSlotAt(R, d.slotmore), [, kind, v] = /^(rod|as):([\s\S]*)$/.exec(t.value); if (!x) return;
    if (kind === 'as') { spendSlot(x, { as: v }); logCast(x, v, R); } else { const r = rodsLeft(R).find(r => r.key === v), m = r && META_WORD.get(lc(r.n)); if (r) { spendSlot(x, { rod: r }); const p = spellParts(x.n), had = metaOf(p.tag); logCast(x, m ? metaName(p.base, [...had.meta, { ...m, up: 0 }], had.rest) : x.n, R); } } render(); }
  else if (d.slotmeta || d.slotheight) { const x = spellSlotAt(R, d.slotmeta || d.slotheight); if (!x) return; const had = metaOf(spellParts(x.n).tag).meta, m = d.slotheight ? HEIGHTEN : META_WORD.get(d.m), rest = had.filter(y => y.feat !== m.feat), on = d.slotheight ? +t.value : t.checked;
    putMeta(x, on ? [...rest, d.slotheight ? { ...m, up: +t.value } : m] : rest, -1); render(); }
});

/* Dragging, with pointer events so that it works with a finger too: the handle arms it, 5 px start it, the slot under the pointer is
   marked with whether the spell fits there; letting go over it moves the spell. Escape stops it. */
const SD = { from: null, on: false, x: 0, y: 0, dy: 0, ghost: null, over: null, timer: 0 };
function sdStop() { if (SD.ghost) SD.ghost.remove(); if (SD.over) SD.over.classList.remove('sdrop', 'sbad'); document.body.classList.remove('fdrag-on'); clearInterval(SD.timer); Object.assign(SD, { from: null, on: false, ghost: null, over: null, dy: 0 }); }
const sdRow = (x, y) => { const el = document.elementFromPoint(x, y), r = el && el.closest('#view .slotrow[data-sk]'); return r && r.dataset.sk !== SD.from && !/#d/.test(r.dataset.sk) ? r : null; };
document.addEventListener('pointerdown', e => { const h = e.button === 0 && e.target.closest && e.target.closest('[data-sdrag]'); if (h) Object.assign(SD, { from: h.dataset.sdrag, x: e.clientX, y: e.clientY }); });
document.addEventListener('pointermove', e => {
  if (!SD.from) return; const a = spellSlotAt(R, SD.from); if (!a) return sdStop();
  if (!SD.on) { if (Math.abs(e.clientX - SD.x) + Math.abs(e.clientY - SD.y) < 5) return; SD.on = true; SD.ghost = Object.assign(document.createElement('div'), { className: 'fghost', textContent: a.n }); document.body.append(SD.ghost); document.body.classList.add('fdrag-on'); SD.timer = setInterval(() => { if (SD.dy) window.scrollBy(0, SD.dy); }, 30); }
  SD.ghost.style.left = e.clientX + 12 + 'px'; SD.ghost.style.top = e.clientY + 8 + 'px'; SD.dy = e.clientY < 60 ? -14 : e.clientY > innerHeight - 60 ? 14 : 0;
  const r = sdRow(e.clientX, e.clientY); if (r === SD.over) return; if (SD.over) SD.over.classList.remove('sdrop', 'sbad'); SD.over = r;
  if (r) { const b = spellSlotAt(R, r.dataset.sk); r.classList.add('sdrop'); if (!b || b.K.ci.idx !== a.K.ci.idx || !fitsSlot(a.K, a.n, b.s)) r.classList.add('sbad'); }
});
document.addEventListener('pointerup', e => { if (!SD.from) return; const { from, on } = SD, r = on && sdRow(e.clientX, e.clientY); sdStop(); if (r) slotMove(from, r.dataset.sk); });
document.addEventListener('pointercancel', sdStop);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && SD.from) sdStop(); });
