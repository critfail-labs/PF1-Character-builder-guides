/* ---------- the packed blocks of the page ----------
   Everything the start doesn't need stands in the page as packed blocks, <script id="pack-N"> (pack_lib.py), and is unpacked when
   something in it is first used: unpackBlock(N) gives what is in a block, and the script goes. Blocks of like texts start from the
   text model (00-unpack.js) that has read their phrase book, <script id="book-NAME">; common words are in <script id="words">.

   Three things keep that from ever being felt:
   - While nobody does anything, the books are read beforehand, a few ms at a time (readAhead).
   - What the open character needed at the start is kept in the browser as it is (KEPT_LS): the next start unpacks nothing.
   - So the start can run while the browser still reads the blocks further down in the page (template.html). Until they are
     there, whenRead(f) puts off what needs them. If the start needs one after all, it throws TOO_EARLY, and template.html starts
     again, this time after everything has been read. */
const PACKS = {}, TEXTS = { model: null, words: null, fresh: null, books: {}, job: null };
const quick = el => !!el && el.type === 'application/deflate-t245'; // a block of the light edition: unpacked in one go, without the text model
const TOO_EARLY = 'This part of the page has not been read yet';

/** Starts unpacking a script: { id, step(ms) }; step works on for about `ms` and returns the bytes once it is done. */
function unpacking(id) {
  const el = document.getElementById(id); if (!el) throw new Error(document.readyState === 'loading' ? TOO_EARLY : `The page has no block ${id}`);
  const { size, book } = el.dataset, coder = textReader(unpackText(el.textContent)); (book ? TEXTS.books[book] : TEXTS.fresh)();
  const step = TEXTS.words(() => TEXTS.model.next(coder), +size); return { id, step: ms => { const out = step(ms); if (out) el.remove(); return out; } };
}
/** Unpacks one now. There is one model, so a book that was being read ahead has to start again, unless it is the one. */
function unpackNow(id) { const job = TEXTS.job && TEXTS.job.id === id ? TEXTS.job : unpacking(id); TEXTS.job = null; return job.step(Infinity); }
/** Goes on with one for about `ms`; returns its bytes once it is done. */
function readOn(id, ms) { if (!TEXTS.job || TEXTS.job.id !== id) TEXTS.job = unpacking(id); const out = TEXTS.job.step(ms); if (out) TEXTS.job = null; return out; }
function readWords() {
  if (TEXTS.model) return; const model = textModel(), fresh = model.keep(); Object.assign(TEXTS, { model, fresh, words: wordReader('') });
  try { TEXTS.words = wordReader(JSON.parse(new TextDecoder().decode(unpackNow('words')))); } catch (e) { TEXTS.model = null; throw e; }
}
function readBook(book) { if (!TEXTS.books[book]) { unpackNow('book-' + book); TEXTS.books[book] = TEXTS.model.keep(); } }
const hasBlock = n => !!(PACKS[n] || document.getElementById('pack-' + n));
function unpackBlock(n) {
  if (PACKS[n]) return PACKS[n];
  const el = document.getElementById('pack-' + n); if (quick(el)) { const out = inflate(unpackText(el.textContent), +el.dataset.size); el.remove(); return PACKS[n] = JSON.parse(new TextDecoder().decode(out)); }
  readWords(); if (el && el.dataset.book) readBook(el.dataset.book);
  return PACKS[n] = JSON.parse(new TextDecoder().decode(unpackNow('pack-' + n)));
}
/** Whether the phrase book of a record's text has been read. If not, reads on in it for `ms`. */
function bookReady(rec, ms) {
  if (!textWaits(rec) || Object.hasOwn(KEPT.had, rec[PLACE].join('.'))) return true;
  const book = document.getElementById('pack-' + rec[PLACE][0])?.dataset.book; if (!book || TEXTS.books[book]) return true; readWords();
  if (readOn('book-' + book, ms)) TEXTS.books[book] = TEXTS.model.keep(); return !!TEXTS.books[book];
}
/** Runs f once the whole page has been read: at once, except in the first moment of the start. */
function whenRead(f) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => f(), { once: true }); else f(); }
const pageRead = () => new Promise(whenRead);

/* ----- beforehand ----- */
const AHEAD = []; // [block or 'book-NAME', what to do then]
const whenIdle = f => window.requestIdleCallback ? requestIdleCallback(f, { timeout: 2000 }) : setTimeout(f, 30);
/** Unpacks blocks while nothing else happens, then runs f. first: before what already waits. */
function readAhead(ids, f = () => { }, first = false) {
  const idle = !AHEAD.length; AHEAD.splice(first ? 0 : AHEAD.length, 0, ...ids.map((id, i) => [id, i === ids.length - 1 ? f : null])); if (idle) whenRead(() => whenIdle(aheadStep));
}
function aheadStep() {
  const [id, then] = AHEAD[0], book = id.startsWith('book-') ? id.slice(5) : (document.getElementById('pack-' + id)?.dataset.book || ''), script = book && !TEXTS.books[book] ? 'book-' + book : 'pack-' + id;
  if (quick(document.getElementById(script))) unpackBlock(id);
  else if (LATE_TEXT.size) { } // a list on the screen waits for its texts: those first (65-ui-kit.js)
  else if (!TEXTS.model && document.getElementById('words')) readWords();
  else if (document.getElementById(script)) {
    const out = readOn(script, 25); if (out && script.startsWith('book-')) TEXTS.books[book] = TEXTS.model.keep(); else if (out) PACKS[id] = JSON.parse(new TextDecoder().decode(out));
  } else { AHEAD.shift(); if (then) then(); }
  if (AHEAD.length) nextStep(aheadStep);
}
/** After everything the page itself has to do, clicks and drawing first; whenIdle leaves half the time unused. */
function nextStep(f) { if (window.scheduler?.postTask) scheduler.postTask(f, { priority: 'background' }); else whenIdle(f); }

/* ----- what is in the blocks ----- */
/** Large tables of the app itself (DATA_MODULES in pack_lib.py), or of the rules data (WAITING in page_data.py): each is unpacked the
    first time the code names it. */
function packedConsts(names, home = globalThis) {
  for (const name of names) {
    let value; // stays a getter, so a start or a drawing that reads it notes it each time: keepStep may have forgotten it when there was too much
    Object.defineProperty(home, name, { configurable: true, enumerable: true, set(v) { value = v; }, get() {
      value ??= Object.hasOwn(KEPT.had, name) ? KEPT.had[name] : unpackBlock(name); if (KEPT.on) KEPT.now[name] = value; return value; } });
  }
}
/* Big text fields (D.lazy, from page_data.py): the record holds a number, 10000 * which of the field's blocks + the place in it; a
   getter puts the real text there on first read, so code just reads rec.text as usual. */
const KEPT_LS = 'pf1-builder-texts', KEPT = { on: true, had: window.MF1_KEPT || {}, now: {}, saved: null }; // had, now: { place: text, or the name of a table: the table }; on: what is read now is kept for the next start
delete window.MF1_KEPT; // read by template.html
/** What a block has at a place: as kept from the last start, or unpacked. */
const blockPart = (block, i) => { const at = block + '.' + i; return Object.hasOwn(KEPT.had, at) ? KEPT.had[at] : unpackBlock(block)[i]; };
/** Runs f, which the next start will do too: every packed text it reads is kept for that start. */
function noting(f, on = true) { const was = KEPT.on; KEPT.on = on; try { return f(); } finally { KEPT.on = was; } }
/** Runs f, a part of the Start tab that the next start shows only later (countStyles in 52-play-styles.js): what it reads is not kept. */
const unnoted = f => noting(f, false);
const guideRest = g => { g.place = [g.z, g.zi]; return structuredClone(blockPart(g.z, g.zi)); }; // a copy, because fixPlans changes the guide. place: for keepStep
const PLACE = Symbol('place'), TEXT = Symbol('text'); // of a record with a packed text: [block, place in it]; the text once it has been read
const textWaits = r => r[PLACE] !== undefined && r[TEXT] === undefined; // lateBrief in 65-ui-kit.js shows such a text a moment later
const PACKED_TEXT = { configurable: true, enumerable: true, // one for all records: with functions of their own the start takes longer
  get() { const at = this[PLACE], text = this[TEXT] ?? (this[TEXT] = blockPart(at[0], at[1])); if (KEPT.on) KEPT.now[at.join('.')] = text; return text; }, set(value) { this[TEXT] = value; } };
/** A copy of a record with other fields, which leaves a packed text packed ({ ...r } would read it). */
const copyRec = (r, more) => Object.assign(r[PLACE] ? Object.defineProperties({}, Object.getOwnPropertyDescriptors(r)) : { ...r }, more);
function installLazy(D) {
  packedConsts(D.waiting || [], D);
  for (const { path, field, blocks } of D.lazy || []) {
    const list = path.split('.').reduce((o, k) => o[k], D);
    for (const r of Array.isArray(list) ? list : Object.values(list)) {
      const at = r[field]; if (typeof at === 'number') { r[PLACE] = [blocks[Math.floor(at / 10000)], at % 10000]; Object.defineProperty(r, field, PACKED_TEXT); }
    }
  }
}
/** After a change: keeps the texts the character needs for the next start (template.html reads them). calc() and what every tab shows
    note what they read (noting); its feats, traits, archetypes, guide and gear are added here: the sheet and the Gear tab read those. */
function keepTexts() { if (!KEPT.wait) KEPT.wait = setTimeout(() => whenIdle(keepStep), 1500); }
function keepStep() {
  const gear = (C.gear || []).flatMap(g => [findItem((g.made && g.made.base) || g.item), itemRecord(g.item)]), waiting = [];
  for (const r of [...chosenFeats().map(f => findFeat(f.n)), ...(C.traits || []).map(t => TRAIT.get(lc(t.n))), ...(C.archetypes || []).map(n => ARCH.get(lc(n))), ...gear, ...gear.map(r => r && r.tierOf)]) {
    if (!r || !r[PLACE]) continue; if (textWaits(r)) waiting.push(r); else noting(() => r.text);
  }
  for (const g of [G, G2]) if (g && g.place) KEPT.now[g.place.join('.')] ||= blockPart(...g.place);
  const places = Object.keys(KEPT.now).join(' ');
  if (places !== KEPT.saved && STORAGE.sure) {
    KEPT.saved = places; const written = texts => document.querySelector('meta[name="pf1-stamp"]').content + JSON.stringify(texts), fits = text => text.length < 5e5;
    let text = written(EMBEDDED ? { ...KEPT.had, ...KEPT.now } : KEPT.now); if (EMBEDDED && !fits(text)) text = written(KEPT.now); // over Roll20 sheets: for the last few characters
    try { if (fits(text)) localStorage.setItem(KEPT_LS, text); else { KEPT.now = {}; localStorage.removeItem(KEPT_LS); } } catch (e) { } // no room: the next start unpacks them again
  }
  KEPT.wait = waiting.length ? setTimeout(() => whenIdle(() => { if (!AHEAD.length) waiting.slice(0, 3).forEach(r => r.text); keepStep(); }), AHEAD.length ? 1000 : 50) : 0; // read once their books have been
}
/** Tables that stand in the page by columns, { keys, columns } (to_columns in page_data.py), as lists of records again. A column is
    the list of its values, or { of, at }: which of its different texts each row has, or { skip, v }: how many rows to pass before each value. */
function fromColumns(D) {
  for (const name of D.tables || []) {
    const { keys, columns } = D[name], rows = (columns[0].of ? columns[0].at : columns[0]).map(() => ({})); // every row has a name, the first column
    keys.forEach((k, c) => {
      const column = columns[c], { of, at, skip, v } = column;
      if (skip) { let i = -1; skip.forEach((n, j) => { rows[i += n + 1][k] = v[j]; }); }
      else for (let i = 0; i < rows.length; i++) { const value = of ? of[at[i]] : column[i]; if (value !== null) rows[i][k] = value; }
    }); D[name] = rows;
  }
  delete D.tables;
}
