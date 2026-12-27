/* ---------- the Languages card on the Skills tab ----------
   How many languages the character gets and from where (languagesNow(), 19-languages.js), the picks in their places, one search
   box to add more. Free names (a regional language) can be typed. */
/** Places of one source as one row: { src, slots, may }. */
function languageRows(L) {
  const rows = new Map(); for (const s of L.slots) { const may = s.any ? 'any language' : [...(s.from || []), ...(s.human ? ['any regional human language'] : [])].join(', '), k = [s.src, may, s.note || '', !!s.opt].join('|'); if (!rows.has(k)) rows.set(k, { src: s.src, may, note: s.note || '', opt: s.opt, slots: [] }); rows.get(k).slots.push(s); }
  return [...rows.values()];
}
const langChip = (n, cls = '') => `<span class="chip ${cls}">${esc(n)} <button class="btn x" data-act="langDrop" data-n="${esc(n)}" title="Take ${esc(n)} away" aria-label="Take ${esc(n)} away">×</button></span>`;
function languageCard() {
  const L = languagesNow(), have = L.total - L.open, opts = languageChoices(L), fits = n => L.slots.some(s => !s.n && langFits(s, n));
  const known = [...new Set(L.auto.map(a => a.src))].map(src => `<tr><td>${esc(src)}</td><td class="n">${L.auto.filter(a => a.src === src).length}</td><td><b>${L.auto.filter(a => a.src === src).map(a => esc(a.n)).join(', ')}</b></td></tr>`).join('');
  const why = r => r.src === 'Linguistics' ? `${L.ranks} rank${L.ranks === 1 ? '' : 's'}${L.race.per === 1 ? '' : L.race.per === 2 ? ', two languages each' : ', one language for every 2'}` : r.src === 'Intelligence' ? 'your bonus without items' : '';
  const row = r => { const open = r.slots.filter(s => !s.n).length, small = [why(r), r.note, r.may].filter(Boolean).join('; ');
    return `<tr><td>${esc(r.src)}</td><td class="n">${r.opt ? 'up to ' : ''}${r.slots.length}</td><td>${r.slots.filter(s => s.n).map(s => langChip(s.n)).join(' ')} ${open && !r.opt ? `<span class="warn">${open} to choose</span>` : ''}<div class="small mut">${esc(small)}</div></td></tr>`; };
  const over = L.extra.length ? `<p class="small warn">${L.open ? 'Not on the lists you can choose from' : 'More than your character gets'}: ${L.extra.map(n => langChip(n, 'warn')).join(' ')} ${L.open ? 'A rank in Linguistics can buy any language; otherwise ask your GM.' : 'Kept, in case your GM gave it to you.'}</p>` : '';
  return `<div class="card" id="langCard"><h2>Languages: <span class="${L.open || L.extra.length ? 'warn' : 'ok'}">${have} / ${L.total}</span></h2>
  <p class="small">Your character gets <b>${L.total}</b> language${L.total === 1 ? '' : 's'}${L.open ? `; <b>${L.open}</b> still to choose` : ''}.</p>
  <table><tr><th>From</th><th class="n">How many</th><th>Languages</th></tr>${known}${languageRows(L).map(row).join('')}</table>${over}
  ${L.dup.length ? `<p class="small mut">Also picked, but known anyway: ${L.dup.map(n => langChip(n)).join(' ')}</p>` : ''}
  ${L.race.guess ? `<p class="small warn">The books' text for this race lists no languages here. Common is assumed; check with your GM.</p>` : ''}${L.race.note ? `<p class="small mut">Intelligence buys from ${esc(L.race.note)}.</p>` : ''}
  ${hasLang(L.known, SIGN_LANGUAGE) ? `<p class="small"><span class="pill p-ask">ASK YOUR GM</span> The rulebooks have no sign language of their own to learn. Here it counts as one language, bought with an Intelligence bonus or a rank in Linguistics.</p>` : ''}
  <div style="margin-top:8px">${picker('lang', { opts: opts.map(n => ({ v: n, label: LANGUAGES.get(n) || '' })).sort((a, b) => fits(b.v) - fits(a.v)), find: n => { const x = opts.find(o => langKey(o) === langKey(n)); return x ? { n: x } : null; }, allowFree: true, placeholder: 'Add a language, e.g. Sign Language', empty: '<span class="mut">Type a language and press Enter. A regional language that isn\'t listed can be typed in full.</span>',
    preview: r => `<b>${esc(r.n)}</b>${LANGUAGES.has(r.n) ? `: ${esc(LANGUAGES.get(r.n))}` : ''}${fits(r.n) ? '' : ' <span class="warn">(no open place for it)</span>'}`, add: (r, raw) => { C.languages = uniqueLangs([...languagePicks(), r ? r.n : raw.slice(0, 40)]); }, extra: L.open ? '<button class="btn" data-act="langFill" title="Fills the open places with widely spoken languages you can use">Choose the rest for me</button>' : '' })}</div></div>`;
}
const languageTodo = () => { const n = languagesNow().open; return { t: n ? `Choose ${n} language${n === 1 ? '' : 's'}` : 'Languages chosen', done: !n, focus: '#pk-lang' }; };
document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-act="langDrop"],[data-act="langFill"]'); if (!b) return;
  if (b.dataset.act === 'langFill') fillLanguages(); else C.languages = languagePicks().filter(n => langKey(n) !== langKey(b.dataset.n)); render(); });
