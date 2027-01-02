/* ---------- UI kit: type-to-search picker with a live preview ----------
   picker(id, cfg) returns the HTML; cfg is kept in PICKERS until the next render.
   cfg: { opts: [{ v, label }], find(v) -> record|null, preview(rec) -> html, add(rec, raw), placeholder, width, why(text) -> why a name can't be taken, or '' }
   Typing updates only the preview (no full re-render), Enter or the Add button adds, and focus
   returns to the same box so several items can be added from the keyboard. */

/* Long option lists (<datalist>) live in #lists, outside the view, and are rebuilt only when their key changes,
   so re-rendering a tab doesn't re-parse thousands of <option>s. They are written when their box is reached (fillList).
   Returns '' so it can sit inside a view template. */
const LIST_BUILD = {}; // id -> build, for a list that isn't written yet
function datalist(id, key, build) {
  let el = document.getElementById(id);
  if (!el) { el = document.createElement('datalist'); el.id = id; document.getElementById('lists').appendChild(el); }
  if (el.dataset.key !== String(key)) { el.dataset.key = key; LIST_BUILD[id] = build; const box = document.activeElement; if (box && box.list === el) fillList(id); }
  return '';
}
function fillList(id) { const build = LIST_BUILD[id]; if (build) { delete LIST_BUILD[id]; document.getElementById(id).innerHTML = build(); } }
for (const ev of ['pointerover', 'pointerdown', 'focusin']) document.addEventListener(ev, e => { const id = e.target.getAttribute && e.target.getAttribute('list'); if (id) fillList(id); }, true);

/* The first line of a long text, in lists of many records: a text that is still packed is filled in right after the list is on
   the page, because unpacking those of a whole list takes a slow computer the better part of a second. */
const LATE_TEXT = new Map(); // id of its place -> [() => what to write there, the record]
let lateCount = 0;
function lateBrief(rec, n, clean = t => t, before = '') { // before: stands in front of it, when there is a text
  const write = () => rec.text ? before + esc(briefText(clean(rec.text), n)) : ''; if (!textWaits(rec)) return write();
  const id = 'late' + ++lateCount; if (!LATE_TEXT.size) afterPaint(() => fillTexts(12)); LATE_TEXT.set(id, [write, rec]); return `<span id="${id}">…</span>`;
}
/** Writes them, for `ms` at a time, so that a click in between is answered. */
function fillTexts(ms = Infinity) {
  const end = performance.now() + ms;
  for (const [id, [write, rec]] of LATE_TEXT) {
    if (!bookReady(rec, ms)) break; // 00-blocks.js
    LATE_TEXT.delete(id); const el = document.getElementById(id); if (el) el.outerHTML = write(); if (performance.now() > end) break;
  }
  if (LATE_TEXT.size) setTimeout(() => fillTexts(ms));
}
const weaponDatalist = () => datalist('weaponList', techKey(), () => D.equipment.filter(e => /^weapons/.test(e.g || '') && techFits(e)).map(e => e.n).map(w => `<option value="${esc(lc(w))}">`).join(''));
// a picker's option list changes with its length, its ends, the class and guide (ratings) and the EitR and 3.5e switches
const pickKey = o => [o.length, o[0] && o[0].v, o.length && o[o.length - 1].v, o.length && o[o.length - 1].label, C.alignment, C.deity, rankKey()].join('|');
const PICKERS = {};
let PICK_FOCUS = null;
function picker(id, cfg) {
  PICKERS[id] = cfg;
  return `<div class="picker"><div class="row"><input id="pk-${id}" data-picker="${id}" list="pkl-${id}" placeholder="${esc(cfg.placeholder || 'Type to search…')}" style="width:${cfg.width || 280}px" autocomplete="off"><button class="btn" data-pick-add="${id}">Add</button>${cfg.extra || ''}</div>
  ${datalist('pkl-' + id, pickKey(cfg.opts), () => cfg.opts.map(o => `<option value="${esc(o.v)}"${o.label ? ` label="${esc(o.label)}"` : ''}></option>`).join(''))}
  <div class="pkprev small" id="pkp-${id}">${cfg.empty || '<span class="mut">Pick or type a name to see what it does before adding it.</span>'}</div></div>`;
}
function pickerPreview(id) {
  const cfg = PICKERS[id]; const box = document.getElementById('pkp-' + id); const inpEl = document.getElementById('pk-' + id);
  if (!cfg || !box || !inpEl) return;
  const q = inpEl.value.trim(), no = q && cfg.why && cfg.why(q); if (no) { box.innerHTML = `<span class="warn">${esc(no)}</span>`; return; }
  const hit = pickerMatch(cfg, q);
  box.innerHTML = hit ? (hit.exact ? '' : `<div class="mut">Best match for "${esc(q)}" (Enter adds it):</div>`) + cfg.preview(hit.rec) : (q ? '<span class="mut">No match. Try fewer letters.</span>' : (cfg.empty || ''));
}
function pickerAdd(id) {
  const cfg = PICKERS[id]; const inpEl = document.getElementById('pk-' + id); if (!cfg || !inpEl) return;
  const raw = inpEl.value.trim(); if (!raw) return; if (cfg.why && cfg.why(raw)) { pickerPreview(id); return; }
  const hit = pickerMatch(cfg, raw); const rec = hit && hit.rec;
  if (!rec && !cfg.allowFree) { const box = document.getElementById('pkp-' + id); if (box) box.innerHTML = '<span class="warn">Not in the list. Pick an entry from the suggestions.</span>'; return; }
  cfg.add(rec, raw); PICK_FOCUS = id; render();
}
// Exact name first, then the first option that starts with the text, then the first that contains it.
function pickerMatch(cfg, q) {
  if (!q) return null; q = rulesName(q); const exact = cfg.find(q); if (exact) return { rec: exact, exact: true };
  const l = lc(q); const o = cfg.opts.find(x => lc(x.v).startsWith(l)) || cfg.opts.find(x => lc(x.v).includes(l) || lc(x.label || '').includes(l));
  const rec = o && cfg.find(o.v); return rec ? { rec, exact: false } : null;
}
function restorePickerFocus() { if (!PICK_FOCUS) return; const el = document.getElementById('pk-' + PICK_FOCUS); PICK_FOCUS = null; if (el) el.focus(); }
document.addEventListener('input', e => { const id = e.target.dataset && e.target.dataset.picker; if (id) pickerPreview(id); });
document.addEventListener('keydown', e => { const id = e.target.dataset && e.target.dataset.picker; if (id && e.key === 'Enter') { e.preventDefault(); pickerAdd(id); } });
document.addEventListener('click', e => { const id = e.target.dataset && e.target.dataset.pickAdd; if (id) pickerAdd(id); });

// Short "what it changes" line from an effect string, e.g. "skill:Stealth racial +4" -> "Stealth +4 (racial)"
function fxSummary(fx) {
  const name = t => (t = t.replace(/^cond:/, '').replace(/^skill:/, ''), COND_NAMES[t] || t); // "cond:saves" is a bonus that counts only sometimes (20-effects.js)
  return parseEffects(fx, '').map(e => e.bad ? `<span class="warn">${esc(e.bad)}</span>` : `${esc(name(e.t))} ${e.set != null ? '= ' + e.set : sgn(e.v) + (e.type && e.type !== 'untyped' ? ' (' + esc(e.type) + ')' : '')}${e.cond ? ' ' + esc(e.cond) : ''}`).join(', ');
}

/* Abilities on the Class & levels tab stand there by name, with the short facts beside it ("13/day"); a click or tap opens
   the whole rules text under the name, another closes it. Which ones are open is remembered while the page is. */
const ABIL_OPEN = new Set();
const ruleBody = t => String(t || '').replace(/^Source:? [^\n]*\n+/, '').trim();
/** The name of an ability that opens its rules text in place. facts: HTML shown beside the name; rec: its record, for the link. */
function abilityFold(name, text, facts = '', rec = null) {
  const body = ruleBody(text), key = lc(name); if (!body) return `<b>${esc(name)}</b>${facts}`;
  return `<details class="abil" data-abil="${esc(key)}"${ABIL_OPEN.has(key) ? ' open' : ''}><summary><b>${esc(name)}</b>${facts}</summary><div class="abiltext">${esc(body)}${rec && url(rec) ? `\n<a href="${esc(url(rec))}" target="_blank" rel="noopener">Archives of Nethys ↗</a>` : ''}</div></details>`;
}
document.addEventListener('toggle', e => { const k = e.target.dataset && e.target.dataset.abil; if (k != null) ABIL_OPEN[e.target.open ? 'add' : 'delete'](k); }, true);
/** The whole rules text in a picker's preview; a long one scrolls. */
const pkText = t => `<div class="pktext">${esc(ruleBody(t))}</div>`;

// Description part of a rules text: drop the "Source" line and spell stat lines.
function briefText(t, n = 320) {
  let s = String(t || '').replace(/^Source [^\n]*\n/, '');
  const blocks = s.split(/\n\n+/); const desc = blocks.filter(b => !/^(School|Casting Time|Range|Area|Target|Effect|Duration|Saving Throw|Category|Prerequisites?|Components)\b/.test(b)).join(' ');
  s = (desc || s).replace(/\s+/g, ' ').trim();
  return s.length > n ? s.slice(0, n).replace(/\s\S*$/, '') + '…' : s;
}
const ratingWords = rt => rt.place ? rankWords(rt) : `Guide ${rt.rating}/5`;
const ratingLine = (rt, kind, name) => rt || (kind && rankInfo(kind, name).named) ? `<div>${sq(rt)}${rt ? `<b>${ratingWords(rt)}</b> ` : ''}${kind ? fitTag(kind, name) : ''} ${esc((rt && rt.note) || '')}</div>` : '';
const pkCard = (title, meta, body) => `<div class="card" style="margin:6px 0"><b>${title}</b> <span class="mut">${meta || ''}</span>${body}<div class="hint">Press Enter or Add to add it.</div></div>`;

// Picker configs shared by several tabs. Each returns a picker() config; the caller passes the add() action.
const PICK = {
  spell(s, list, add) {
    const sb = SB, cls = R.ci && R.ci.cls; // this picker's caster (the second one of a gestalt character is shown through withCaster)
    const opts = listSpells(s).filter(x => sb.spont ? !list.includes(x.n) : true).filter(x => !spellBarred(x, cls)).sort(rankCmp('spell')), extra = x => (sb.added || {})[lc(x.n)] != null; // extra: put on the list by an archetype, shown first
    opts.sort((a, b) => extra(b) - extra(a)); // a barred spell can still be typed; its preview says why
    return {
      placeholder: `Add level ${s} ${sb.list} spell…`, width: 260,
      opts: opts.map(x => ({ v: x.n, label: starLabel('spell', x.n, (extra(x) ? 'archetype · ' : '') + (x.sch || '')) })),
      find: v => { const sp = spellNamed(v); return sp && spellLv(sp, sb) === s ? sp : null; },
      preview: sp => pkCard(esc(sp.n) + techPill(sp), `${esc(sp.sch || '')} · ${esc(sp.ct || '')} · ${esc(sp.rng || '')}${sp.dur ? ' · ' + esc(sp.dur) : ''}${sp.save ? ' · ' + esc(sp.save) : ''}`,
        (spellBarred(sp, cls) ? `<div class="bad">You can't cast this: ${esc(spellBarred(sp, cls))}.</div>` : '') + ratingLine(rating('spell', sp.n), 'spell', sp.n) + (sp.text ? pkText(sp.text) : `<p class="mut">Full text isn't bundled for this spell. ${url(sp) ? `<a href="${esc(url(sp))}" target="_blank">Archives of Nethys ↗</a>` : ''}</p>`)),
      add: sp => add(sp.n),
    };
  },
  archetype(add, only) {
    // archetypes of every class the character has (both sides of a gestalt character, multiclass levels too),
    // or of one class (only = its archetype key) for the per-class sections on the Class tab
    const held = only ? new Set([only]) : archClasses(C.level); const ok = a => archFits(a, held);
    const mine = D.archetypes.filter(a => ok(a) && techFits(a) && !(C.hide35 && (a.tags || []).includes('3.5e')) && !C.archetypes.includes(a.n)).sort(rankCmp('archetype'));
    return {
      placeholder: held.size > 1 ? 'Search archetypes of your classes…' : `Search ${archKey(C.cls)} archetypes…`, width: 260,
      opts: mine.map(a => ({ v: a.n, label: starLabel('archetype', a.n, (held.size > 1 && a.cls ? a.cls + ' · ' : '') + (archBorrowed(a) ? 'original-class archetype · ' : '') + 'replaces ' + (a.repl || []).slice(0, 3).join(', ')) })),
      find: v => { const a = ARCH.get(lc(v)); return a && ok(a) ? a : null; },
      preview: a => { const conf = archConflicts([...C.archetypes, a.n]).filter(c => c.a === a.n || c.b === a.n);
        return pkCard(esc(a.n) + techPill(a), books(a.src), ratingLine(rating('archetype', a.n), 'archetype', a.n) + `<div><b>Gains:</b> ${esc((a.abil || []).join(', '))}</div><div><b>Replaces:</b> ${esc((a.repl || []).join(', ') || 'not parsed')}</div>` + conf.map(c => `<div class="${c.hard.length ? 'bad' : 'warn'}">${c.hard.length ? '✗ Conflicts with' : '? May overlap'} ${esc(c.a === a.n ? c.b : c.a)}${c.hard.length ? ': ' + c.hard.map(esc).join(', ') : ''}</div>`).join('') + `<p>${esc(briefText(a.text))}</p>`); },
      add: a => add(a.n),
    };
  },
  feat(add, placeholder) {
    return {
      placeholder: placeholder || 'Search feats…', width: 260,
      opts: D.feats.filter(f => techFits(f) && !(C.hide35 && (f.tags || []).includes('3.5e'))).map(f => { const rt = rating('companion-feat', f.n) || guideRating('feat', f.n); return { v: f.n, label: `${rt ? '★'.repeat(rt.rating) + '☆'.repeat(5 - rt.rating) + ' · ' : ''}${(f.ft || []).join(', ')}` }; }),
      find: v => findFeat(v),
      preview: f => pkCard(esc(f.n) + techPill(f), esc((f.ft || []).join(', ')), ratingLine(rating('companion-feat', f.n) || guideRating('feat', f.n)) + (f.pre ? `<div><b>Prerequisites:</b> ${esc(f.pre)}</div>` : '') + (f.text ? pkText(f.text) : '')),
      add: f => add(f.n),
    };
  },
};

/** Brings an element up to date with new HTML for it, changing only what differs, so focus, a press in progress and the
    page position survive. A part whose shape changed is replaced whole. The field being typed in keeps its text. */
function domSync(el, html) { const box = document.createElement('template'); box.innerHTML = html.trim(); domMatch(el, box.content.firstElementChild); }
function domMatch(a, b) {
  for (const { name } of [...a.attributes]) if (!b.hasAttribute(name)) a.removeAttribute(name);
  for (const { name, value } of b.attributes) if (a.getAttribute(name) !== value) a.setAttribute(name, value);
  if (a.tagName === 'INPUT') { if (a !== document.activeElement && a.value !== b.value) a.value = b.value; return; }
  const x = [...a.childNodes], y = [...b.childNodes];
  if (x.length !== y.length || x.some((n, i) => n.nodeName !== y[i].nodeName)) { a.innerHTML = b.innerHTML; return; }
  x.forEach((n, i) => { if (n.nodeType === 1) domMatch(n, y[i]); else if (n.data !== y[i].data) n.data = y[i].data; });
}

/* ---------- settings and help ----------
   settingRow() is one line of a settings card: a box to tick, the name, one short sentence, and the whole explanation behind "?".
   settingFold() is a line that opens to more settings, with what is chosen now in the place of the sentence.
   section() is such a line for a whole list or text with its own "?"; .secnote is the first line inside it.
   helpBtn(id) and helpText(id, html) are the two halves of "?": use them anywhere an explanation is longer than a line.
   What is open stays open while the page is (HELP_OPEN), also through a redraw. Folds with data-keep are opened again the
   next time too (PREFS.folds, read in 68-steps.js). reveal(el) opens every fold around an element. */
const TICK = 'class="tickbox"'; // the box of a settings line
const HELP_OPEN = new Set();
const helpBtn = (id, what = 'this') => `<button type="button" class="helpq" data-help="${esc(id)}" aria-expanded="${HELP_OPEN.has(id)}" aria-controls="help-${esc(id)}" aria-label="Explain ${esc(what)}" title="Explain">?</button>`;
const helpText = (id, html) => `<div class="helptext" id="help-${esc(id)}" ${HELP_OPEN.has(id) ? '' : 'hidden'}>${html}</div>`;
function settingRow({ id, on, box, name, pill = '', short, help = '', more = '', end = '' }) {
  const tag = box ? 'label' : 'div';
  return `<div class="setrow ${on ? 'on' : ''}"><${tag} class="setmain">${box}<span class="settext"><b>${name}</b>${pill}<span class="setsub">${short}</span></span></${tag}>${end}${help ? helpBtn(id, name) + helpText(id, help) : ''}${more ? `<div class="setmore">${more}</div>` : ''}</div>`;
}
const foldAttrs = id => `id="${esc(id)}" data-fold="${esc(id)}" data-keep ${HELP_OPEN.has(id) ? 'open' : ''}`;
const foldLine = ({ name, pill = '', now }) => `<summary class="setmain"><span class="settext"><b>${name}</b>${pill}<span class="setsub">${now}</span></span></summary>`;
const settingFold = ({ id, on, body, ...line }) => `<details class="setrow setfold ${on ? 'on' : ''}" ${foldAttrs(id)}>${foldLine(line)}<div class="setbody">${body}</div></details>`;
const section = ({ id, name, pill, now, body, cls = '' }) => `<details class="setrow setfold sec ${cls}" ${foldAttrs(id)}>${foldLine({ name, pill, now })}<div class="secbody">${body}</div></details>`;
function reveal(el) { for (let d = el && el.closest('details'); d; d = d.parentElement.closest('details')) if (!d.open) { d.open = true; noteFold(d, true); } return el; }
/** Long explanations of a card go behind one "?" beside its heading, so views just write <p class="hint">. Short ones, warnings and
    hints with a control in them stay where they are, and so do those inside a fold. Runs on what was just drawn, like stackTables(). */
const HINT_LONG = 110;
function foldHints(root) {
  for (const card of root.querySelectorAll('.card,.sec')) {
    const head = card.querySelector(':scope>h2,:scope>.secbody>.secnote'); if (!head) continue;
    const long = [...card.querySelectorAll('.hint')].filter(p => p.closest('.card,.sec') === card && p.textContent.length > HINT_LONG && [null, card].includes(p.closest('details,.helptext,.setrow,td')) && !p.querySelector('input,select,button,.warn,.bad'));
    if (!long.length) continue; let box = head.nextElementSibling;
    if (!(box && box.classList.contains('cardhelp'))) {
      const id = 'card-' + lc(card.matches('details') ? card.id : head.childNodes[0].textContent).replace(/[^a-z]+/g, '-'); box = document.createElement('div'); box.className = 'cardhelp'; box.innerHTML = helpText(id, ''); head.insertAdjacentHTML('beforeend', helpBtn(id, head.childNodes[0].textContent.trim())); head.after(box);
    }
    for (const p of long) { const d = document.createElement('p'); d.append(...p.childNodes); p.remove(); box.firstChild.append(d); }
  }
}
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-help]'); if (!b) return; const id = b.dataset.help, open = !HELP_OPEN.has(id);
  if (open) HELP_OPEN.add(id); else HELP_OPEN.delete(id);
  b.setAttribute('aria-expanded', open); const t = document.getElementById('help-' + id); if (t) t.hidden = !open;
});
/** Notes at once that a fold opens or shuts: the browser's toggle event comes later, and a redraw in between would undo the click. */
function noteFold(d, open) {
  const id = d.dataset.fold; if (!id) return; if (open) HELP_OPEN.add(id); else HELP_OPEN.delete(id);
  if ('keep' in d.dataset) keepFold(id, open); // 68-steps.js
}
document.addEventListener('click', e => { const s = e.target.closest && e.target.closest('summary'), d = s && s.parentElement; if (d && d.dataset.fold && !e.defaultPrevented && !e.target.closest('a,button,input,select')) noteFold(d, !d.open); });
document.addEventListener('toggle', e => { if (e.target.dataset) noteFold(e.target, e.target.open); }, true);
