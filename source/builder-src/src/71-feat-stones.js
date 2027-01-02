/* ---------- Feats tab as rune stones ----------
   The look of the feat slots: every slot is a stone in the dark, every feat lights it. The colour shows the feat's stars (gemStars), the rune in the stone
   its kind (featKind: melee, ranged, defense, skill, magic...), the name stands below in gold. Up to TRACK_LEVELS the stones stand along a track of levels;
   above that they flow. A click on an empty slot lists the feats it can take, best first; a click on a filled one shows what the feat does, its choices and
   everything else that can be changed. On a wide screen that panel stands below the stones, under GEM_WIDE it slides over the page.
   Feats move between slots by dragging (mouse) or with the Move button.
   It draws from the same parts as the plain look: featRow(), featStatus(), the choices (34-feat-choices.js), setSlotFeat(), swapFeatSlots().
   Pictures, fonts and CSS are in <script id="gemCss"> (stone-art/build_css.py) and are put to use the first time the tab is opened.
   PREFS.gemFeats: false = the plain look. Kept in this browser.
   GF: page state, not part of the character. */
const GF = { sel: null, mode: 'read', q: '', stars: null, only: true, hi: 0, max: 40, opts: [], moving: null, set: '', char: null };
const GEM_WIDE = matchMedia('(min-width:1101px)');
const gemsOn = () => PREFS.gemFeats !== false && !!document.getElementById('gemCss');
const GEM_WORDS = { 5: 'Essential', 4: 'Great', 3: 'Good', 2: 'Situational', 1: 'Weak', 0: 'Not ranked' };
GEM_WIDE.addEventListener('change', () => { if (tab === 'feats' && gemsOn() && PREFS.mode !== 'play') gemDraw(); });

/* ---- stars and kind ---- */
/** 1 to 5, or 0: a class guide's stars, else the feat ranking's (rating(), 00-core.js). */
function gemStars(n) { const r = rating('feat', n); return !r || r.removed ? 0 : Math.max(0, Math.min(5, Math.round(r.rating || 0))); }
const gemPlace = n => { const p = plainMode() ? null : featPlace(n, ['feats']); return p ? p[1] : 9999; };
/** Kind: [its name, what it covers]. Each has its rune (stone-art/render/signs.py). */
const KIND_WORDS = { melee: ['Melee', 'fighting up close'], ranged: ['Ranged', 'bows, guns and throwing'], defense: ['Defense', 'armor, saves and staying alive'], combat: ['Combat', 'any kind of fighting'],
  critical: ['Critical', 'what your critical hits do'], style: ['Style', 'fighting styles and stances'], teamwork: ['Teamwork', 'shared with your allies'], skill: ['Skill', 'skills and social talents'],
  magic: ['Magic', 'spells and magical powers'], craft: ['Crafting', 'making magic items'], story: ['Story', 'story and faction feats'], general: ['General', 'everything else'] };
/** Types in the rules data that settle the kind; the first that fits counts. */
const KIND_TYPES = [['teamwork', 'Teamwork', 'Betrayal', 'Coven'], ['style', 'Style', 'Armor Style', 'Shield Style', 'Meditation', 'Combination'], ['critical', 'Critical', 'Called Shot'], ['magic', 'Metamagic', 'Words of Power', 'Conduit', 'Esoteric', 'Blood Hex'],
  ['craft', 'Item Creation', 'Item Mastery'], ['story', 'Story', 'Faction', 'Achievement', 'Origin', 'Alignment', 'Damnation'], ['combat', 'Combat']];
let KINDS = null;
/** The kind of a feat. A feat the table doesn't know (homebrew) goes by its types; a feat of the player's own is general. */
function featKind(n) {
  const f = findFeat(n); if (!f) return 'general';
  KINDS ||= unnoted(() => new Map(Object.entries(FEAT_KINDS).flatMap(([k, l]) => l.split('\n').map(x => [x, k]))));
  const ft = f.ft || []; return KINDS.get(f.n) || (KIND_TYPES.find(([, ...l]) => l.some(t => ft.includes(t))) || ['general'])[0];
}
const gemStarsHtml = q => plainMode() ? '' : q ? `<span class="st q${q}" role="img" aria-label="${q} of 5 stars">${'★'.repeat(q)}<i>${'★'.repeat(5 - q)}</i></span>` : '<span class="st q0">Not ranked</span>';

/* ---- pictures ---- */
const GLOW = { 5: '#8a45e6', 4: '#2a78e0', 3: '#2fae48', 2: '#dc7a1c', 1: '#d8301c', 0: '#7c8088', F: '#e8b257' }; // what a stone throws on the wall behind it
/** The class of a stone's picture: its stars ('F': a free feat), and the kind of the feat n if one is given. */
function stoneClass(q, n) { const cls = `g${q}${n ? '-' + featKind(n) : ''}`; stoneNeeds(cls); return cls; } // 71-stone-paint.js
/** A small stone with q stars, with the rune of the feat n if one is given. */
const gemBare = (q, n) => `<i class="gem ${stoneClass(q, n)}"></i>`;
/** The stone of a slot. q: its stars, 'F' for a free feat, null: empty. o: { n: the feat, cls: size, set: let it light up, dull: a prerequisite is not met } */
const gemSocket = (q, { n, cls = 'sk', set, dull } = {}) => `<i class="soc ${cls}${dull ? ' dull' : ''}${set ? ' set' : ''}"${q == null ? '' : ` style="--c:${GLOW[q]}"`}>${q == null ? '' : '<i class="cast"></i>'}<i class="gE"></i>${q == null ? '<i class="plus">+</i>' : `<i class="obj ${stoneClass(q, n)}"></i>`}</i>`;

/* ---- the slots ---- */
const gemFrom = s => featFrom(s).replace(/: bonus feat · level \d+$/, '');
const upFirst = t => t ? cap(t) : '';
/** Does the feat need a choice, and is it made? null: no choice. */
function gemChoice(row) {
  const { n, asks, s } = row; if (!n || s.fixed) return null; const sp = featPickSpec(n);
  if (sp) return { done: featChosen(n, sp).length >= sp.n, text: upFirst(featChosen(n, sp).join(', ')) };
  return WEAPON_CHOICE.test(featBase(n)) ? { done: !!featParam(n) && !/class="issue/.test(asks), text: upFirst(featParam(n)) } : null;
}
/** May the feat n go into slot s? A feat of the player's own goes anywhere. */
const gemFits = (s, n) => { const f = n && findFeat(n); return !f || !s.allow || s.allow.ok(f); };
const gemCanSwap = (a, b) => movableSlot(a) && movableSlot(b) && a.key !== b.key && gemFits(b, slotFeat(a)) && gemFits(a, slotFeat(b));
function gemSlot(s, from) {
  const row = featRow(s), { n, ck } = row, q = n ? gemStars(n) : null, bad = n && ck.bad.length, ch = gemChoice(row), to = from && from.key !== s.key;
  const name = ch ? n.replace(/\s*\(.*\)$/, '') : n, cls = (GF.sel === s.key ? ' sel' : '') + (to ? gemCanSwap(from, s) ? ' to' : ' no' : '');
  const rest = bad ? `<span class="need">${esc(ck.bad[0])}</span>` : ck && ck.check.length ? `<span class="need look">Check: ${esc(ck.check[0])}</span>` : '';
  return `<div class="slot${cls}" data-gem-slot="${esc(s.key)}" style="--l:${s.lvl}"><button class="main" data-gem-open="${esc(s.key)}">${gemSocket(q, { n, set: GF.set === s.key, dull: bad })}<span class="tx">${n
    ? `<span class="nm">${esc(name)}</span><span class="sub">${gemFrom(s)}</span>${gemStarsHtml(q)}${ch ? `<span class="${ch.done ? 'grp' : 'need'}">${esc(ch.done ? ch.text : 'Make a choice')}</span>` : ''}${rest}`
    : `<span class="none">Empty slot</span><span class="sub">${gemFrom(s)}${s.allow ? `, ${esc(s.allow.txt)} only` : ''}</span>`}</span></button></div>`;
}
const TRACK_LEVELS = 12; // more columns than this don't fit side by side
function gemFeats(slots = featSlots()) {
  if (GF.char !== C.name + C.cls) Object.assign(GF, { sel: null, mode: 'read', moving: null, char: C.name + C.cls }); // another character
  const own = slots.filter(s => !s.eitrFree), free = slots.filter(s => s.eitrFree), byLevel = s => /^c\d+$/.test(s.key), from = GF.moving && slotByKey(GF.moving);
  if (GF.sel && !slots.some(s => s.key === GF.sel)) { GF.sel = null; GF.mode = 'read'; }
  const names = own.map(s => slotFeat(s) || s.fixed).filter(Boolean), stars = names.map(gemStars), track = C.level <= TRACK_LEVELS;
  const part = (title, l) => l.length ? `<section><h3>${title}</h3><div class="rows${track ? ' track' : ''}" style="--cols:${Math.max(6, C.level)}">${[...l].sort((a, b) => a.lvl - b.lvl).map(s => gemSlot(s, from)).join('')}</div></section>` : '';
  const html = `<div class="gemf" id="gemFeats"><div class="ghead"><h2>Feats</h2><p>${esc(classSummary())}: ${names.length} of ${own.length} feat slots filled</p></div>
   ${plainMode() ? '' : `<div class="tally">${[5, 4, 3, 2, 1, 0].map(q => { const n = stars.filter(x => x === q).length; return `<span class="${n ? '' : 'no'}">${gemBare(q)}${GEM_WORDS[q]} <b>${n}</b></span>`; }).join('')}</div>`}
   <div class="cols">${part('Character feats', own.filter(byLevel))}${part('Bonus feats', own.filter(s => !byLevel(s)))}${gemPanel()}</div>
   ${free.length ? `<div class="free"><p>Free with The Elephant in the Room:</p>${free.map(s => `<button data-gem-open="${esc(s.key)}">${gemBare('F', s.fixed)}<span class="nm">${esc(s.fixed)}</span></button>`).join('')}</div>` : ''}
   <div class="btns gfoot"><button data-act="addBonusFeat">Add a bonus slot</button><button data-gem-look="0">Plain list</button></div>
   <details class="runes"${GF.runes ? ' open' : ''}><summary>What the runes mean</summary><div>${Object.entries(KIND_WORDS).map(([k, [name, what]]) => `<p><i class="gem g5-${k}"></i><span class="nm">${name}</span><small>${what}</small></p>`).join('')}</div></details>
   ${from ? `<div class="gbar" role="status"><span>Choose a slot for ${esc(slotFeat(from))}</span><button data-gem-stop>Cancel</button></div>` : ''}</div>`;
  GF.set = ''; return html;
}

/* ---- the panel ---- */
function gemPanel() {
  const s = GF.sel && slotByKey(GF.sel), open = GF.mode !== 'read' ? ' open' : '', shade = open ? '<div class="shade" data-gem-close></div>' : '';
  if (!s) return '<p class="rest">Click a stone to read its feat, or an empty one to fill it. Drag a stone onto another to move the feat.</p>';
  const row = featRow(s), { n, f, ck, eitr, asks } = row, head = (t, sub) => `<div class="ph"><div>${t ? `<span class="nm">${t}</span>` : ''}<small>${sub}</small></div><button class="x" data-gem-close aria-label="Close">×</button></div>`;
  const where = gemFrom(s) + (s.allow ? `, ${esc(s.allow.txt)} only` : '');
  if (GF.mode === 'pick' || !n) return `${shade}<aside class="gpanel pick${open}">${head(n ? 'Replace this feat' : 'Choose a feat', where)}<div class="pbar"><input id="gemQ" type="search" placeholder="Search feats" aria-label="Search feats" autocomplete="off" spellcheck="false" value="${esc(GF.q)}">
    ${plainMode() ? '' : `<div class="flt" role="group" aria-label="Show one rank">${[5, 4, 3, 2, 1, 0].map(q => `<button data-gem-stars="${q}" class="${GF.stars === q ? 'on' : ''}" aria-pressed="${GF.stars === q}" aria-label="${GEM_WORDS[q]}" title="${GEM_WORDS[q]}">${gemBare(q)}</button>`).join('')}</div>`}
    <label class="only"><input type="checkbox" id="gemOnly" ${GF.only ? 'checked' : ''}> Only feats I qualify for</label></div><div class="list" id="gemList" role="listbox" aria-label="Feats">${gemList(s)}</div></aside>`;
  const q = s.eitrFree ? 'F' : gemStars(n), r = rating('feat', n), ch = gemChoice(row), b = s.bonus != null ? C.bonusFeats[s.bonus] : null, field = (name, html) => `<label><span>${name}</span>${html}</label>`;
  return `${shade}<aside class="gpanel${open}">${head('', where)}<div class="det">${gemSocket(q, { n, cls: 'bigsoc', dull: ck.bad.length })}<div class="side"><p class="big">${esc(ch ? n.replace(/\s*\(.*\)$/, '') : n)}</p><p class="ty">${KIND_WORDS[featKind(n)][0]} feat</p>
    ${s.eitrFree ? '<p class="why">Everyone has this without spending a feat while The Elephant in the Room is on.</p>' : `<p>${gemStarsHtml(q)} ${q ? `<span class="q${q}">${GEM_WORDS[q]}</span>` : ''} ${fitTag('feat', n)}</p>`}${r && r.note && !s.eitrFree ? `<p class="why">${esc(r.note)}</p>` : ''}
    ${ck.bad.length || ck.check.length ? `<p>${featStatus(ck)}</p>` : ''}${eitr && !s.eitrFree && !(r && r.note && eitr.includes(r.note)) ? `<p class="small">${EITR_PILL} ${esc(eitr)}</p>` : ''}${asks ? `<div class="ch">${asks}</div>` : ''}${customFeatBox(n)}
    ${movableSlot(s) ? `<div class="btns"><button data-gem-pick>Replace</button><button data-gem-move>Move</button><button data-gem-clear>Remove</button></div>` : ''}
    ${s.eitrFree ? '' : `<div class="gmore">${field('Effect used in numbers', featFxInput(n))}${b ? field('Where it came from', `<input data-p="bonusFeats.${s.bonus}.why" value="${esc(b.why === 'Bonus feat' ? '' : b.why || '')}" placeholder="archetype, item, GM…">`) + field('Level', inp(`bonusFeats.${s.bonus}.lvl`, 'number', 'min="1"')) : ''}</div>`}
    ${b ? `<div class="btns"><button data-del="bonusFeats" data-i="${s.bonus}">Remove this slot</button></div>` : ''}</div>
    <div class="txt">${gemText(f)}<p>${ruleLink('feat', n, 'Full rule and link')} ${f ? tagPills(f) : ''}</p></div></div></aside>`;
}
const gemText = f => !f ? '' : esc(ownFeatText(f).split(/\n(?=Q: |FAQ)/)[0].replace(/^Source [^\n]*\n+/, '').trim()).split(/\n\s*\n/).map(p => `<p>${p.replace(/^(Prerequisites?|Benefits?|Special|Normal|Note)\b(?:\(s\))?:?/, '<b>$1</b>').replace(/\n/g, '<br>')}</p>`).join('');

/* ---- the list of feats for a slot ---- */
function gemOptions(s) {
  const { q, param } = foQuery(GF.q), words = q.split(/\s+/).filter(Boolean), have = heldFeats(s.key), now = lc(baseName(slotFeat(s))), out = []; let more = false;
  let list = featPool().filter(f => (!s.allow || s.allow.ok(f)) && lc(f.n) !== now); if (words.length) list = list.filter(f => { const n = lc(f.n); return words.every(w => n.includes(w)) || (words.some(w => w.length > 2) && (x => words.every(w => n.includes(w) || x.includes(w)))(lc(featWords(f.n)))); });
  const mythic = n => !plainMode() && !!featPlace(n, ['mythic']) && !featPlace(n, ['feats']); // these and the monster feats come last
  const key = new Map(list.map(f => [f, { stars: gemStars(f.n), place: gemPlace(f.n), hit: !q ? 0 : lc(f.n) === q ? 0 : lc(f.n).startsWith(q) ? 1 : 2, fit: fitTag('feat', f.n) ? 0 : 1, late: (mythic(f.n) && !C.mythic?.on) || (f.ft || []).includes('Monster') ? 1 : 0 }]));
  if (GF.stars != null) list = list.filter(f => key.get(f).stars === GF.stars);
  list.sort((a, b) => { const x = key.get(a), y = key.get(b); return x.hit - y.hit || x.late - y.late || y.stars - x.stars || x.fit - y.fit || x.place - y.place || a.n.localeCompare(b.n); });
  for (const f of list) {
    const held = have.get(baseName(f.n)); if (held && !held.again) continue;
    const ck = checkFeat(f.n, s.lvl, s); if (GF.only && ck.bad.length) continue;
    if (out.length >= GF.max) { more = true; break; }
    out.push({ n: param ? `${f.n} ${param}` : f.n, f, ck, held, stars: key.get(f).stars });
  }
  if (!words.length) out.sort((a, b) => key.get(a.f).late - key.get(b.f).late || b.stars - a.stars || !!a.ck.check.length - !!b.ck.check.length); // what the builder can't be sure of comes after the rest of its rank
  const typed = GF.q.trim(); if (typed && !findFeat(typed)) out.push({ n: typed, own: true });
  return { out, more };
}
function gemList(s) {
  const { out, more } = gemOptions(s); GF.opts = out; GF.hi = Math.max(0, Math.min(GF.hi, out.length - 1)); const hi = i => i === GF.hi && !TOUCH.matches, found = out.some(o => !o.own);
  return (found ? '' : `<p class="rest">No feat matches.${GF.only ? ' Untick the box above to see feats you don\'t qualify for yet.' : ''}</p>`) + out.map((o, i) => `<button class="opt${hi(i) ? ' hi' : ''}" data-gem-take="${i}" role="option" aria-selected="${hi(i)}" tabindex="-1">${o.own ? `<span>Use <b>${esc(o.n)}</b> as a feat of your own</span>`
    : `${gemBare(o.stars, o.n)}<span><span class="nm">${esc(o.n)}</span>${fitTag('feat', o.f.n)}<small>${esc(foText(o.f))}</small>${o.ck.bad.length ? `<small class="need">${esc(o.ck.bad.slice(0, 2).join('; '))}</small>` : o.ck.check.length ? `<small class="need look">Check: ${esc(o.ck.check[0])}</small>` : ''}${o.held ? `<small>${esc(heldFeatText(o.held))}</small>` : ''}</span>`}</button>`).join('') + (more ? '<button class="opt more" data-gem-more>Show more</button>' : '');
}
const gemListDraw = () => { const s = slotByKey(GF.sel), el = document.getElementById('gemList'); if (s && el) el.innerHTML = gemList(s); };

/* ---- what the clicks do ---- */
/** Draws only this part again: nothing of the character has changed. */
function gemDraw() {
  const el = document.getElementById('gemFeats'); if (!el) return; const top = el.querySelector('.det')?.scrollTop || 0;
  el.outerHTML = gemFeats(); const d = document.querySelector('#gemFeats .det'); if (d && top && GF.mode !== 'pick') d.scrollTop = 0;
}
const gemFocus = k => document.querySelector(`[data-gem-open="${CSS.escape(k || '')}"]`)?.focus({ preventScroll: true });
function gemPick() { Object.assign(GF, { mode: 'pick', q: '', stars: null, hi: 0, max: 40 }); gemDraw(); if (!TOUCH.matches) document.getElementById('gemQ')?.focus({ preventScroll: true }); }
function gemOpen(k) {
  const s = slotByKey(k); if (!s) return;
  if (GF.moving) { const from = slotByKey(GF.moving); GF.moving = null; return gemSwap(from, s); }
  GF.sel = k; if (slotFeat(s) || s.fixed) { GF.mode = 'open'; gemDraw(); } else gemPick();
  if (GEM_WIDE.matches) document.querySelector(`[data-gem-slot="${CSS.escape(k)}"]`)?.scrollIntoView({ block: 'nearest' });
}
function gemSwap(a, b) {
  if (!gemCanSwap(a, b)) return gemDraw();
  swapFeatSlots(a.key, b.key); Object.assign(GF, { sel: b.key, mode: 'read', set: b.key }); render(); gemFocus(b.key);
}
function gemTake(i) {
  const o = GF.opts[i], s = slotByKey(GF.sel); if (!o || !s) return;
  setSlotFeat(s, o.n); const ch = gemChoice(featRow(s)), ask = ch && !ch.done;
  if (ask && hasOptionTexts(o.n)) { FP.open = `${s.bonus != null ? `bonusFeats.${s.bonus}.n` : 'feats.' + s.key}|0`; FP.q = ''; } // its choice comes next (34-feat-choices.js)
  Object.assign(GF, { mode: ask || o.own ? 'open' : 'read', set: s.key }); render(); gemFocus(s.key);
}
function gemClose() { const k = GF.sel; GF.mode = 'read'; GF.sel = null; gemDraw(); gemFocus(k); }
document.addEventListener('click', e => {
  if (GD.done) { GD.done = false; e.stopPropagation(); return; }
  const t = e.target.closest && e.target.closest('#gemFeats button, #gemFeats .shade, [data-gem-look]'); if (!t) return; const d = t.dataset;
  if (d.gemLook) { PREFS.gemFeats = d.gemLook === '1'; savePrefs(); render(); }
  else if (d.gemOpen) gemOpen(d.gemOpen);
  else if (d.gemTake) gemTake(+d.gemTake);
  else if ('gemMore' in d) { GF.max += 60; gemListDraw(); }
  else if (d.gemStars) { GF.stars = GF.stars === +d.gemStars ? null : +d.gemStars; GF.hi = 0; GF.max = 40; gemDraw(); }
  else if ('gemClose' in d) gemClose();
  else if ('gemPick' in d) gemPick();
  else if ('gemMove' in d) { GF.moving = GF.sel; GF.mode = 'read'; gemDraw(); }
  else if ('gemStop' in d) { GF.moving = null; gemDraw(); }
  else if ('gemClear' in d) { const s = slotByKey(GF.sel); setSlotFeat(s, ''); GF.mode = 'read'; render(); gemFocus(s.key); }
});
document.addEventListener('input', e => { if (e.target.id === 'gemQ') { GF.q = e.target.value; GF.hi = 0; GF.max = 40; gemListDraw(); document.getElementById('gemList').scrollTop = 0; } });
document.addEventListener('change', e => { if (e.target.id === 'gemOnly') { GF.only = e.target.checked; GF.hi = 0; gemListDraw(); } });
document.addEventListener('keydown', e => {
  if (!document.getElementById('gemFeats')) return;
  if (e.key === 'Escape') { if (GD.ghost) gemDrop(e); else if (GF.moving) { GF.moving = null; gemDraw(); } else if (GF.sel && e.target.closest('#gemFeats')) gemClose(); return; }
  if (e.target.id !== 'gemQ' || e.isComposing) return;
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); GF.hi += e.key === 'ArrowDown' ? 1 : -1; gemListDraw(); document.querySelector('#gemList .hi')?.scrollIntoView({ block: 'nearest' }); }
  else if (e.key === 'Enter') { e.preventDefault(); gemTake(GF.hi); }
});

/* ---- dragging a gem with the mouse ---- */
const GD = { key: null, x: 0, y: 0, ghost: null, done: false };
document.addEventListener('pointerdown', e => {
  GD.done = false; const b = e.target.closest && e.target.closest('[data-gem-slot] [data-gem-open]'), s = b && e.pointerType === 'mouse' && e.button === 0 && !GF.moving && slotByKey(b.dataset.gemOpen);
  if (s && movableSlot(s) && slotFeat(s)) Object.assign(GD, { key: s.key, x: e.clientX, y: e.clientY });
});
document.addEventListener('pointermove', e => {
  if (!GD.key) return;
  if (!GD.ghost) {
    if (Math.hypot(e.clientX - GD.x, e.clientY - GD.y) < 6) return;
    GF.moving = GD.key; gemDraw(); document.querySelector('#gemFeats .gbar')?.remove();
    const g = GD.ghost = document.createElement('div'); g.className = 'gghost'; g.innerHTML = gemBare(gemStars(slotFeat(slotByKey(GD.key))), slotFeat(slotByKey(GD.key))); document.getElementById('gemFeats').append(g); document.body.classList.add('fdrag-on');
  }
  GD.ghost.style.left = e.clientX + 'px'; GD.ghost.style.top = e.clientY + 'px';
  const by = e.clientY < 60 ? -12 : e.clientY > innerHeight - 60 ? 12 : 0; if (by) window.scrollBy(0, by);
});
function gemDrop(e) {
  if (!GD.key) return; const from = GD.key, g = GD.ghost; Object.assign(GD, { key: null, ghost: null }); if (!g) return;
  g.remove(); document.body.classList.remove('fdrag-on'); GF.moving = null; GD.done = e.type === 'pointerup'; setTimeout(() => { GD.done = false; });
  const to = e.type === 'pointerup' && document.elementFromPoint(e.clientX, e.clientY)?.closest('[data-gem-slot]');
  if (to && to.dataset.gemSlot !== from) gemSwap(slotByKey(from), slotByKey(to.dataset.gemSlot)); else gemDraw();
}
document.addEventListener('pointerup', gemDrop); document.addEventListener('pointercancel', gemDrop);

/* ---- for the Feats tab (70-views.js) and the reminders (featReveal, 71-feat-list.js) ---- */
/** Puts the look's CSS, with its pictures and fonts, into the page the first time. */
function gemStyle() { if (document.getElementById('gemStyle')) return; const st = document.createElement('style'); st.id = 'gemStyle'; st.textContent = document.getElementById('gemCss').textContent; document.head.append(st); }
/** Opens the slot whose panel has the control a reminder points to, and returns the control. */
function gemReveal(sel) {
  const box = document.createElement('template'), before = [GF.sel, GF.mode]; GF.mode = 'open';
  const s = featSlots().find(s => { if (!(slotFeat(s) || s.fixed)) return false; GF.sel = s.key; box.innerHTML = gemPanel(); return box.content.querySelector(sel); });
  if (!s) { [GF.sel, GF.mode] = before; return null; }
  GF.sel = s.key; gemDraw(); return document.querySelector(sel);
}
