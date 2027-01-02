/* ---------- buffs and conditions: search and switches ----------
   One card, at the top of the character sheet (in the builder and over a Roll20 sheet) and on the Play screen: type a few
   letters of a spell, song, hex, condition or attack option, Enter puts it on, and every number of the sheet follows
   (tableCalc, 38-table-effects.js). The x ends it. What was on before stays one click away. B jumps to the search box.
   The search also takes any other spell of the reference data (with the bonuses read from its text, to be checked) and an
   effect typed out: "+2 morale to attack".
   Kept with the character: C.play.buffs (on now), C.play.quick (used lately), C.play.cond and C.play.opts (94-play.js).
   An entry is { kind: 'buff' | 'cond' | 'opt', n, v?, pick?, fx?, text? }; text: its numbers were read from a spell's text. */
const BF = { q: '', hi: 0, rows: [], all: false, at: '' }; // at: the card ('sheet' or 'play') whose box gets the focus back after a redraw
const BF_SHOWN = 12, BF_QUICK = 10;
const bfKey = e => `${e.kind}|${lc(e.n)}${(BUFF.get(lc(e.n)) || {}).many ? '|' + (e.pick || '') : ''}`;
/** Everything on now, in the order it is shown. */
const bfActive = () => { const P = playState(); return [...P.buffs.map(b => ({ kind: 'buff', ...b })), ...P.cond.map(n => ({ kind: 'cond', n })), ...P.opts.filter(n => { const o = optionRec(n); return o && o.has(); }).map(n => ({ kind: 'opt', n }))]; };
/** Their names, for a line under a roll. */
const buffNames = () => buffsOn().map(buffLabel);

/* ----- the list and the search ----- */
/** The other spells that last a while, with the bonuses deriveEffect() reads from their text. Versions of a listed spell (mass,
    communal, against another alignment) are left out: the listed one is found by their names too (bfIndex). */
const bfListed = n => BUFF.has(n) || BUFF.has(n.replace(/, (mass|communal)$/, '')) || n === 'haste' || /^(protection from|magic circle against) (good|law|chaos)/.test(n);
const BF_SPELLS = lazyList(() => D.spells.filter(s => !bfListed(lc(s.n)) && !/^instantaneous|^permanent/i.test(s.dur || '')).map(s => ({ kind: 'buff', n: s.n, l: lc(s.n), words: '', group: 'Other spells', t: [s.sch, s.dur].filter(Boolean).join(', '), spell: s })));
function bfIndex() {
  const row = (kind, n, group, t, words, bad) => ({ kind, n, l: lc(n), words: lc(words || ''), group, t, bad });
  return [...powerBuffRows(), ...[...BUFF.values()].map(r => row('buff', r.n, r.group, r.t, `${r.also || ''} mass communal`, r.bad)), ...optionsHeld().map(o => row('opt', o.n, o.cls ? 'Your class abilities' : 'Attack options', o.t)),
    ...CONDITIONS.map(([n, t]) => row('cond', n, 'Conditions', t, 'condition ' + (CONDITION_WORDS[n] || ''), true))];
}
/** How well a row fits, lower is better: the start of its name, of a word of it, of a word it is also found by, then anywhere. */
function bfScore(row, words) {
  let s = 0; const starts = (text, w) => text.startsWith(w) || text.split(/[^a-z']+/).some(x => x.startsWith(w));
  for (const w of words) s += row.l.startsWith(w) ? 0 : starts(row.l, w) ? 1 : row.words && starts(row.words, w) ? 3 : row.l.includes(w) ? 4 : NaN;
  return s;
}
function bfSearch(q) {
  const words = lc(q).split(/\s+/).filter(Boolean); if (!words.length) return [];
  const own = /\d/.test(q) ? typedEffects(q) : null, fit = (list, extra) => list.map(r => ({ r, s: bfScore(r, words) + extra })).filter(x => x.s >= 0);
  const found = [...fit(bfIndex(), 0), ...fit(BF_SPELLS(), 4)].sort((a, b) => a.s - b.s || a.r.l.length - b.r.l.length || (a.r.l < b.r.l ? -1 : 1)).map(x => x.r);
  return [...(own ? [{ kind: 'buff', n: q.trim(), group: 'Your own effect', t: '', fx: own }] : []), ...found];
}
/** Effects in words: "+1 attack (morale), +1 saves vs fear (morale), fly 60 ft." */
function bfFxText(fx) {
  return parseEffects(fx, '').filter(e => !e.bad && (e.v || e.set != null)).map(e => {
    const t = e.t.replace(/^cond:/, ''), n = COND_NAMES[t] || t.replace(/^\w+:/, ''), kind = e.enh ? 'natural armor' : e.type && e.type !== 'untyped' ? e.type : '';
    if (e.v != null) return `${sgn(e.v)} ${n}${e.cond ? ' ' + e.cond : ''}${kind ? ` (${kind})` : ''}`;
    return t === 'miss' ? `${e.set}% miss chance` : t === 'dr' ? `DR ${e.set}/${e.vs || '—'}` : t === 'sr' ? `SR ${e.set}` : /^speed:/.test(t) ? `${n} ${e.set} ft.` : /^resist:/.test(t) ? `resist ${n} ${e.set}` : /^immune:/.test(t) ? `immune to ${n}` : `${n}${e.set ? ' ' + e.set : ''}`;
  }).join(', ');
}

/* ----- switching ----- */
const bfIsOn = e => bfActive().some(x => bfKey(x) === bfKey(e));
/** Puts an entry on; a buff that is on already takes the new choices. */
function bfAdd(e) {
  const P = playState(), k = bfKey(e);
  if (e.kind === 'cond') P.cond = [...new Set([...P.cond, e.n])];
  else if (e.kind === 'opt') tableOption(e.n, true);
  else {
    const { kind, ...b } = e, rec = BUFF.get(lc(b.n)); if (rec && rec.pick && !b.pick) b.pick = bfFreePick(rec, P); // the choice is fixed when it goes on: the first weapon stays the first weapon
    const i = P.buffs.findIndex(x => bfKey({ kind: 'buff', ...x }) === bfKey({ kind: 'buff', ...b })); P.buffs = i < 0 ? [...P.buffs, b] : P.buffs.map((x, j) => j === i ? { ...x, ...b } : x);
  }
  const Q = playState(); Q.quick = Q.quick.filter(x => bfKey(x) !== k);
}
/** The first choice that isn't on yet, for what can be on more than once (another energy type, another ability). */
const bfFreePick = (rec, P) => { const all = buffPicks(rec), used = rec.many ? P.buffs.filter(b => lc(b.n) === lc(rec.n)).map(b => b.pick) : []; return all.find(p => !used.includes(p)) || all[0]; };
function bfEnd(i) {
  const e = bfActive()[i]; if (!e) return; const P = playState();
  if (e.kind === 'cond') P.cond = P.cond.filter(n => n !== e.n); else if (e.kind === 'opt') P.opts = P.opts.filter(n => n !== e.n);
  else { P.buffs = P.buffs.filter((_, j) => j !== i); P.temp = Math.max(0, (+P.temp || 0) - (e.temp || 0)); } // buffs come first in bfActive(), so i is its place there too
  const { temp, ...kept } = e; P.quick = [kept, ...P.quick.filter(x => bfKey(x) !== bfKey(e))].slice(0, BF_QUICK);
}
/** A row of the list as an entry to put on. */
function bfEntry(r) {
  if (r.fx) return { kind: 'buff', n: r.n, fx: r.fx };
  return r.spell ? { kind: 'buff', n: r.n, fx: deriveEffect(r.spell.text), text: true } : { kind: r.kind, n: r.n };
}
function bfRollTemp(i) {
  const P = playState(), b = P.buffs[i], x = buffNow(b), r = rollExpr(x.rec.temp(x.v)); if (!r) return;
  P.temp = Math.max(0, (+P.temp || 0) - (b.temp || 0)) + Math.max(0, r.total); b.temp = Math.max(0, r.total);
  PLAY.log.unshift({ label: x.n, note: `${b.temp} temporary hit points (${rollDetail(r)})` }); PLAY.log.length = Math.min(PLAY.log.length, 30);
}

/* ----- the card ----- */
function bfRows() {
  const shown = BF.all && !BF.q.trim() ? BF.rows : BF.rows.slice(0, BF_SHOWN); let group = '';
  return shown.map((r, i) => { const on = bfIsOn(r), rec = r.kind === 'buff' && BUFF.has(r.l) ? buffNow({ n: r.n }) : null, fx = r.fx || (rec ? rec.fx : r.spell && i < BF_SHOWN ? deriveEffect(r.spell.text) : r.kind === 'cond' ? (condRec(r.n)[2] || '').replace(/; strdex.*/, '') : ''), nums = fx && bfFxText(fx);
    const head = BF.all && !BF.q.trim() && r.group !== group ? `<div class="bfg">${esc(group = r.group)}</div>` : '';
    return `${head}<div class="bfr${i === BF.hi ? ' hi' : ''}${r.bad ? ' bad' : ''}" data-bf="add" data-i="${i}" role="option" aria-selected="${i === BF.hi}"><b>${esc(r.n)}</b>${on ? ' <span class="bfis">on</span>' : ''} <span class="bfx">${esc(nums || '')}</span><div class="bft">${esc(r.fx ? 'Your own effect' : r.spell ? `${r.t}${nums ? '. Numbers read from its text: check them' : '. No numbers read: type them once it is on'}` : r.t)}</div></div>`; }).join('')
    + (BF.q.trim() && !BF.rows.length ? '<div class="bft bfnone">Nothing by that name. An effect works too: <b>+2 morale to attack</b></div>' : BF.q.trim() && BF.rows.length > shown.length ? `<div class="bft bfnone">${BF.rows.length - shown.length} more: keep typing</div>` : '');
}
/** One line for something that is on. */
function bfLine(e, i) {
  const end = `<button type="button" class="bfend noprint" data-bf="end" data-i="${i}" title="End it" aria-label="End ${esc(e.n)}">✕</button>`;
  if (e.kind !== 'buff') { const c = e.kind === 'cond', neg = e.n === 'Energy drained';
    return `<div class="bfon${c ? ' bad' : ''}">${end}<b>${esc(e.n)}</b>${neg ? `<label>negative levels <input type="number" min="1" max="20" data-pl="neg" value="${Math.max(1, +playState().neg || 1)}"></label>` : ''}<span class="bfx">${esc(c ? condRec(e.n)[1] : (optionRec(e.n) || {}).t || '')}</span></div>`; }
  const all = buffsOn(), x = all[i], idle = buffIdle(x, all), ask = buffAsk(x.rec), listed = BUFF.has(lc(e.n)), picks = buffPicks(x.rec), spell = spellNamed(x.n), nums = x.fx && bfFxText(x.fx), temp = x.rec.temp && x.rec.temp(x.v);
  return `<div class="bfon${x.rec.bad ? ' bad' : ''}">${end}${spell ? `<a class="sk" data-spell="${esc(x.n)}"><b>${esc(x.n)}</b></a>` : `<b${x.rec.t ? tipAttr(x.rec.t) : ''}>${esc(x.n)}</b>`}`
    + (picks.length ? `<select data-bf="pick" data-i="${i}" aria-label="Choice for ${esc(x.n)}">${[...new Set([...picks, x.pick])].map(p => `<option ${p === x.pick ? 'selected' : ''}>${esc(p)}</option>`).join('')}</select>` : '')
    + (ask ? `<label>${esc(lc(ask.label))} <input type="number" min="0" max="60" data-bf="v" data-i="${i}" value="${x.v}"></label>` : '')
    + (listed ? `<span class="bfx">${esc(idle || nums || x.rec.t)}</span>` : `<input class="bffx" data-bf="fx" data-i="${i}" value="${esc(e.fx || '')}" placeholder="its numbers, such as +2 attack, -2 AC" aria-label="Effect of ${esc(x.n)}">${e.bad ? '<span class="bad">not understood; try +2 attack</span>' : e.text ? '<span class="bft">read from its text: check it</span>' : ''}`)
    + (temp ? `<button type="button" class="btn small noprint" data-bf="temp" data-i="${i}">${e.temp ? `${e.temp} temporary HP, roll again` : `Roll ${esc(temp)} temporary HP`}</button>` : '') + '</div>';
}
/** where: 'sheet' or 'play'. */
function buffCard(where) {
  const on = bfActive(), quick = playState().quick.filter(e => !on.some(x => bfKey(x) === bfKey(e)) && (e.kind !== 'opt' || (optionRec(e.n) || { has: () => false }).has()));
  return `<div class="bfcard${on.length ? '' : ' noprint'}" data-where="${where}">
    <div class="bftop noprint"><input class="bfq" type="search" value="${esc(BF.q)}" placeholder="Add a buff, debuff or condition: haste, bless, shaken, +2 attack" aria-label="Find a buff, debuff or condition" autocomplete="off" spellcheck="false"><button type="button" class="btn small" data-bf="all" aria-pressed="${BF.all}">${BF.all ? 'Close the list' : 'Whole list'}</button>${on.length > 1 ? '<button type="button" class="btn small" data-bf="none">End all</button>' : ''}</div>
    <div class="bflist noprint" role="listbox">${bfRows()}</div>
    ${on.map(bfLine).join('')}${quick.length ? `<div class="bfquick noprint"><span class="bft">Again:</span>${quick.map(e => `<button type="button" class="cond" data-bf="again" data-k="${esc(bfKey(e))}">${esc(e.n)}${e.pick && e.pick !== 'All of them' ? ` (${esc(e.pick)})` : ''}</button>`).join('')}</div>` : ''}</div>`;
}
const bfFind = () => { BF.rows = BF.q.trim() ? bfSearch(BF.q) : BF.all ? bfIndex().sort((a, b) => a.group === b.group ? (a.l < b.l ? -1 : 1) : 0) : []; };
function bfRedrawList() { bfFind(); BF.hi = Math.max(0, Math.min(BF.hi, Math.min(BF.rows.length, BF.all && !BF.q.trim() ? BF.rows.length : BF_SHOWN) - 1)); for (const el of document.querySelectorAll('.bflist')) el.innerHTML = bfRows(); }
/** After a switch: the whole page follows; the box keeps the focus, so the next one can be typed at once. */
function bfDone(card, focus) { BF.at = focus ? card.dataset.where : ''; render(); }
AFTER_RENDER.push(() => { const at = BF.at; BF.at = ''; const q = at && document.querySelector(`.bfcard[data-where="${at}"] .bfq`); if (q) q.focus({ preventScroll: true }); });
function bfTake(i, card) { const r = BF.rows[i]; if (!r) return; bfAdd(bfEntry(r)); BF.q = ''; BF.hi = 0; bfFind(); bfDone(card, true); }

/* ----- clicks and keys ----- */
document.addEventListener('click', e => {
  const b = e.target.closest('[data-bf]'); if (!b || /^(INPUT|SELECT)$/.test(b.tagName)) return; const card = b.closest('.bfcard'), i = +b.dataset.i, a = b.dataset.bf;
  if (a === 'add') return bfTake(i, card);
  if (a === 'all') { BF.all = !BF.all; BF.q = ''; BF.hi = 0; bfFind(); return bfDone(card, true); }
  if (a === 'end') bfEnd(i); else if (a === 'none') { for (let n = bfActive().length; n-- > 0;) bfEnd(n); }
  else if (a === 'again') { const q = playState().quick.find(x => bfKey(x) === b.dataset.k); if (q) bfAdd(q); } else if (a === 'temp') bfRollTemp(i);
  bfDone(card, false);
});
document.addEventListener('change', e => {
  const k = e.target.dataset && e.target.dataset.bf; if (!['pick', 'v', 'fx'].includes(k)) return; const P = playState(), b = { ...P.buffs[+e.target.dataset.i] }, v = e.target.value;
  if (k === 'v') b.v = Math.max(0, Math.min(60, Math.round(+v) || 0)); else if (k === 'pick') b.pick = v;
  else { const fx = v.trim() ? typedEffects(v) : ''; b.fx = fx == null ? v : fx; b.bad = fx == null; delete b.text; }
  P.buffs = P.buffs.map((x, i) => i === +e.target.dataset.i ? b : x).filter((x, i, all) => i === all.findIndex(y => bfKey({ kind: 'buff', ...y }) === bfKey({ kind: 'buff', ...x }))); render();
});
document.addEventListener('input', e => { if (!e.target.classList.contains('bfq')) return; BF.q = e.target.value; BF.hi = 0; bfRedrawList(); });
document.addEventListener('keydown', e => {
  if (e.target.classList && e.target.classList.contains('bfq')) {
    const card = e.target.closest('.bfcard');
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); BF.hi += e.key === 'ArrowDown' ? 1 : -1; bfRedrawList(); card.querySelector('.bfr.hi')?.scrollIntoView({ block: 'nearest' }); }
    else if (e.key === 'Enter') { e.preventDefault(); bfTake(BF.hi, card); }
    else if (e.key === 'Escape') { if (BF.q || BF.all) { BF.q = ''; BF.all = false; bfFind(); bfDone(card, true); } else e.target.blur(); }
    return;
  }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey || !/^b$/i.test(e.key)) return;
  e.preventDefault(); if (!playing() && !SHEET.open) setSheet(true);
  const q = document.querySelector(playing() && !SHEET.open ? '.bfcard[data-where="play"] .bfq' : '.bfcard[data-where="sheet"] .bfq'); if (q) { q.focus(); q.scrollIntoView({ block: 'nearest' }); }
});
