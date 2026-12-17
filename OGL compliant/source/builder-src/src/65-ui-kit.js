/* ---------- UI kit: type-to-search picker with a live preview ----------
   picker(id, cfg) returns the HTML; cfg is kept in PICKERS until the next render.
   cfg: { opts: [{ v, label }], find(v) -> record|null, preview(rec) -> html, add(rec, raw), placeholder, width }
   Typing updates only the preview (no full re-render), Enter or the Add button adds, and focus
   returns to the same box so several items can be added from the keyboard. */

/* Long option lists (<datalist>) live in #lists, outside the view, and are rebuilt only when their key changes,
   so re-rendering a tab doesn't re-parse thousands of <option>s. Returns '' so it can sit inside a view template. */
function datalist(id, key, build) {
  let el = document.getElementById(id);
  if (!el) { el = document.createElement('datalist'); el.id = id; document.getElementById('lists').appendChild(el); }
  if (el.dataset.key !== key) { el.innerHTML = build(); el.dataset.key = key; }
  return '';
}
const weaponDatalist = () => datalist('weaponList', 'all', () => WEAPON_NAMES().map(w => `<option value="${esc(lc(w))}">`).join(''));
// a picker's option list changes with its length, its ends, the class and guide (ratings) and the EitR and 3.5e switches
const pickKey = o => [o.length, o[0] && o[0].v, o.length && o[o.length - 1].v, o.length && o[o.length - 1].label, rankKey()].join('|');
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
  const q = inpEl.value.trim(); const hit = pickerMatch(cfg, q);
  box.innerHTML = hit ? (hit.exact ? '' : `<div class="mut">Best match for "${esc(q)}" (Enter adds it):</div>`) + cfg.preview(hit.rec) : (q ? '<span class="mut">No match. Try fewer letters.</span>' : (cfg.empty || ''));
}
function pickerAdd(id) {
  const cfg = PICKERS[id]; const inpEl = document.getElementById('pk-' + id); if (!cfg || !inpEl) return;
  const raw = inpEl.value.trim(); if (!raw) return;
  const hit = pickerMatch(cfg, raw); const rec = hit && hit.rec;
  if (!rec && !cfg.allowFree) { const box = document.getElementById('pkp-' + id); if (box) box.innerHTML = '<span class="warn">Not in the list. Pick an entry from the suggestions.</span>'; return; }
  cfg.add(rec, raw); PICK_FOCUS = id; render();
}
// Exact name first, then the first option that starts with the text, then the first that contains it.
function pickerMatch(cfg, q) {
  if (!q) return null; const exact = cfg.find(q); if (exact) return { rec: exact, exact: true };
  const l = lc(q); const o = cfg.opts.find(x => lc(x.v).startsWith(l)) || cfg.opts.find(x => lc(x.v).includes(l) || lc(x.label || '').includes(l));
  const rec = o && cfg.find(o.v); return rec ? { rec, exact: false } : null;
}
function restorePickerFocus() { if (!PICK_FOCUS) return; const el = document.getElementById('pk-' + PICK_FOCUS); PICK_FOCUS = null; if (el) el.focus(); }
document.addEventListener('input', e => { const id = e.target.dataset && e.target.dataset.picker; if (id) pickerPreview(id); });
document.addEventListener('keydown', e => { const id = e.target.dataset && e.target.dataset.picker; if (id && e.key === 'Enter') { e.preventDefault(); pickerAdd(id); } });
document.addEventListener('click', e => { const id = e.target.dataset && e.target.dataset.pickAdd; if (id) pickerAdd(id); });

// Short "what it changes" line from an effect string, e.g. "skill:Stealth racial +4" -> "Stealth +4 (racial)"
function fxSummary(fx) {
  return parseEffects(fx, '').map(e => e.bad ? `<span class="warn">${esc(e.bad)}</span>` : `${esc(e.t.replace(/^skill:/, ''))} ${e.set != null ? '= ' + e.set : sgn(e.v) + (e.type && e.type !== 'untyped' ? ' (' + esc(e.type) + ')' : '')}`).join(', ');
}

// Description part of a rules text: drop the "Source" line and spell stat lines.
function briefText(t, n = 320) {
  let s = String(t || '').replace(/^Source [^\n]*\n/, '');
  const blocks = s.split(/\n\n+/); const desc = blocks.filter(b => !/^(School|Casting Time|Range|Area|Target|Effect|Duration|Saving Throw|Category|Prerequisites?|Components)\b/.test(b)).join(' ');
  s = (desc || s).replace(/\s+/g, ' ').trim();
  return s.length > n ? s.slice(0, n).replace(/\s\S*$/, '') + '…' : s;
}
const ratingLine = (rt, kind, name) => rt || (kind && rankInfo(kind, name).named) ? `<div>${sq(rt)}${rt ? `<b>Guide ${rt.rating}/5</b> ` : ''}${kind ? fitTag(kind, name) : ''} ${esc((rt && rt.note) || '')}</div>` : '';
const pkCard = (title, meta, body) => `<div class="card" style="margin:6px 0"><b>${title}</b> <span class="mut">${meta || ''}</span>${body}<div class="hint">Press Enter or Add to add it.</div></div>`;

// Picker configs shared by several tabs. Each returns a picker() config; the caller passes the add() action.
const PICK = {
  spell(s, list, add) {
    const sb = SB; // this picker's caster (the second one of a gestalt character is shown through withCaster)
    const opts = listSpells(s).filter(x => sb.spont ? !list.includes(x.n) : true).sort(rankCmp('spell'));
    return {
      placeholder: `Add level ${s} ${sb.list} spell…`, width: 260,
      opts: opts.map(x => ({ v: x.n, label: starLabel('spell', x.n, x.sch || '') })),
      find: v => { const sp = SPELL.get(lc(v)); return sp && spellLv(sp, sb) === s ? sp : null; },
      preview: sp => pkCard(esc(sp.n), `${esc(sp.sch || '')} · ${esc(sp.ct || '')} · ${esc(sp.rng || '')}${sp.dur ? ' · ' + esc(sp.dur) : ''}${sp.save ? ' · ' + esc(sp.save) : ''}`,
        ratingLine(rating('spell', sp.n), 'spell', sp.n) + (sp.text ? `<p>${esc(briefText(sp.text))}</p>` : `<p class="mut">Full text isn't bundled for this spell. ${url(sp) ? `<a href="${esc(url(sp))}" target="_blank">Archives of Nethys ↗</a>` : ''}</p>`)),
      add: sp => add(sp.n),
    };
  },
  trait(add) {
    return {
      placeholder: 'Search traits (name or category)…', width: 260,
      opts: D.traits.filter(t => !(C.hide35 && (t.tags || []).includes('3.5e'))).sort(rankCmp('trait')).map(t => ({ v: t.n, label: starLabel('trait', t.n, t.cat || '') })),
      find: v => TRAIT.get(lc(v)),
      preview: t => { const fx = deriveEffect(t.text || ''); return pkCard(esc(t.n), esc(t.cat || ''), ratingLine(rating('trait', t.n), 'trait', t.n) + (t.text ? `<p>${esc(briefText(t.text))}</p>` : `<p class="mut">Text not bundled. ${url(t) ? `<a href="${esc(url(t))}" target="_blank">Archives of Nethys ↗</a>` : ''}</p>`) + `<div><b>Builder applies:</b> ${fx ? fxSummary(fx) : '<span class="mut">nothing automatic</span>'}</div>`); },
      add: t => add(t),
    };
  },
  archetype(add, only) {
    // archetypes of every class the character has (both sides of a gestalt character, multiclass levels too),
    // or of one class (only = its archetype key) for the per-class sections on the Class tab
    const held = only ? new Set([only]) : archClasses(C.level); const ok = a => archFits(a, held);
    const mine = D.archetypes.filter(a => ok(a) && !(C.hide35 && (a.tags || []).includes('3.5e')) && !C.archetypes.includes(a.n)).sort(rankCmp('archetype'));
    return {
      placeholder: held.size > 1 ? 'Search archetypes of your classes…' : `Search ${archKey(C.cls)} archetypes…`, width: 260,
      opts: mine.map(a => ({ v: a.n, label: starLabel('archetype', a.n, (held.size > 1 && a.cls ? a.cls + ' · ' : '') + (archBorrowed(a) ? 'original-class archetype · ' : '') + 'replaces ' + (a.repl || []).slice(0, 3).join(', ')) })),
      find: v => { const a = ARCH.get(lc(v)); return a && ok(a) ? a : null; },
      preview: a => { const conf = archConflicts([...C.archetypes, a.n]).filter(c => c.a === a.n || c.b === a.n);
        return pkCard(esc(a.n), books(a.src), ratingLine(rating('archetype', a.n), 'archetype', a.n) + `<div><b>Gains:</b> ${esc((a.abil || []).join(', '))}</div><div><b>Replaces:</b> ${esc((a.repl || []).join(', ') || 'not parsed')}</div>` + conf.map(c => `<div class="${c.hard.length ? 'bad' : 'warn'}">${c.hard.length ? '✗ Conflicts with' : '? May overlap'} ${esc(c.a === a.n ? c.b : c.a)}${c.hard.length ? ': ' + c.hard.map(esc).join(', ') : ''}</div>`).join('') + `<p>${esc(briefText(a.text))}</p>`); },
      add: a => add(a.n),
    };
  },
  feat(add, placeholder) {
    return {
      placeholder: placeholder || 'Search feats…', width: 260,
      opts: D.feats.filter(f => !(C.hide35 && (f.tags || []).includes('3.5e'))).map(f => { const rt = rating('companion-feat', f.n) || rating('feat', f.n); return { v: f.n, label: `${rt ? '★'.repeat(rt.rating) + '☆'.repeat(5 - rt.rating) + ' · ' : ''}${(f.ft || []).join(', ')}` }; }),
      find: v => findFeat(v),
      preview: f => pkCard(esc(f.n), esc((f.ft || []).join(', ')), ratingLine(rating('companion-feat', f.n) || rating('feat', f.n)) + (f.pre ? `<div><b>Prerequisites:</b> ${esc(f.pre)}</div>` : '') + (f.text ? `<p>${esc(briefText(f.text))}</p>` : '')),
      add: f => add(f.n),
    };
  },
};
