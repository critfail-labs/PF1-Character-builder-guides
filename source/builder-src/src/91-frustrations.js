/* ---------- Frustration notes ----------
   A player jots down anything that annoyed them while building (header button "Frustration", or the F key). Each note
   keeps where it happened (tab, character, class and level, builder version, date) so it can be fixed later.
   Notes stay in this browser (localStorage FRUS_KEY) until the player exports them: "Export my notes" saves one file,
   "Frustrations - <player> - <date>.txt", that they send to the GM. The file reads as plain text, and ends with a
   data block (FRUS_MARK + JSON) so the GM's builder can open it: drop one or several players' files on the page, or use
   "Open players' files". Those land in a second list (FRUS_IN_KEY), grouped by player, with "Export all" to keep
   them together in one file. Nothing here touches the character. */
const FRUS_KEY = 'pf1-builder-frustrations', FRUS_IN_KEY = 'pf1-builder-frustrations-in';
const FRUS_MARK = '=== builder data (leave this part as it is) ===';
const FRUS_LEVELS = [['minor', 'Minor'], ['annoying', 'Annoying'], ['blocker', 'Stopped me']];
const frusRead = k => { try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch (e) { return []; } };
const frusWrite = (k, v) => { try { putLocal(k, JSON.stringify(v)); } catch (e) { } };
const FRUS = { open: false, level: 'annoying', msg: '' };

function frusContext() {
  let summary = ''; try { summary = classSummary(); } catch (e) { }
  return { tab: tabName(tab), character: C ? C.name : '', classes: summary, version: BUILDER_VERSION + (LIGHT ? ' light' : ''), at: new Date().toISOString() };
}
function frusAdd(text, level) {
  text = String(text || '').trim(); if (!text) return false;
  const list = frusRead(FRUS_KEY); list.push(Object.assign({ id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6), text, level }, frusContext()));
  frusWrite(FRUS_KEY, list); return true;
}
const frusWhen = iso => { const d = new Date(iso); return isNaN(d) ? '' : d.toLocaleString(undefined, { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }); };
const frusLevelName = k => (FRUS_LEVELS.find(x => x[0] === k) || [k, k])[1];
const frusFileDate = () => { const d = new Date(); return `${d.getDate()} ${d.toLocaleString('en', { month: 'short' }).toUpperCase()} ${d.getFullYear()}`; };
const frusSafe = s => String(s || '').replace(/[^\w\- ']+/g, '').trim().replace(/\s+/g, ' ');

/** The text of an export: readable notes, then the data block the builder reads back. */
function frusFileText(player, notes) {
  const lines = [`Frustration notes from ${player || 'a player'}`, `Builder ${BUILDER_VERSION} · ${notes.length} note${notes.length === 1 ? '' : 's'} · exported ${frusWhen(new Date().toISOString())}`, ''];
  notes.forEach((n, i) => {
    lines.push(`${i + 1}. [${frusLevelName(n.level)}] ${n.tab} tab${n.player && n.player !== player ? ' · from ' + n.player : ''}`);
    lines.push('   ' + n.text.replace(/\n/g, '\n   '));
    lines.push(`   (${[n.character, n.classes].filter(Boolean).join(', ')}${n.character || n.classes ? ' · ' : ''}${n.version || ''} · ${frusWhen(n.at)})`, '');
  });
  lines.push('', 'To read these in the builder: drop this file on the builder page.', '', FRUS_MARK, JSON.stringify({ schema: 'pf1-frustrations/1', player, notes }));
  return lines.join('\r\n');
}
function frusDownload(name, text) {
  downloadFile(name, text, 'text/plain');
}
function frusExportMine() {
  const notes = frusRead(FRUS_KEY); if (!notes.length) return;
  const player = (PREFS.frusName || '').trim();
  if (!player) { FRUS.msg = 'Type your name first, so your GM knows who the notes are from.'; frusShow(); document.getElementById('frusName')?.focus(); return; }
  const name = `Frustrations - ${frusSafe(player)} - ${frusFileDate()}.txt`;
  frusDownload(name, frusFileText(player, notes));
  for (const n of notes) n.sent = true; frusWrite(FRUS_KEY, notes);
  FRUS.msg = `Saved <b>${esc(name)}</b> to your downloads. Send that file to your GM (Discord, email or Google Drive all work).`; frusShow();
}
function frusExportAll() {
  const notes = frusRead(FRUS_IN_KEY); if (!notes.length) return;
  frusDownload(`Frustrations - all players - ${frusFileDate()}.txt`, frusFileText('all players', notes));
}

/** Reads a frustration file (text with the data block, or the bare JSON). Returns true when it was one. */
function frusTakeFile(text, fileName) {
  const i = text.indexOf(FRUS_MARK); let j;
  try { j = JSON.parse(i >= 0 ? text.slice(i + FRUS_MARK.length) : text); } catch (e) { return false; }
  if (!j || j.schema !== 'pf1-frustrations/1' || !Array.isArray(j.notes)) return false;
  const have = frusRead(FRUS_IN_KEY); const ids = new Set(have.map(n => n.id + '|' + n.player)); let added = 0;
  for (const n of j.notes) { const m = Object.assign({}, n, { player: n.player || j.player || fileName }); if (ids.has(m.id + '|' + m.player)) continue; have.push(m); ids.add(m.id + '|' + m.player); added++; }
  frusWrite(FRUS_IN_KEY, have);
  FRUS.open = true; FRUS.view = 'in'; FRUS.msg = `${esc(fileName)}: ${added} new note${added === 1 ? '' : 's'}${added < j.notes.length ? ` (${j.notes.length - added} already here)` : ''}.`; frusShow();
  return true;
}

function frusNoteHtml(n, del) {
  return `<div class="frus-note lv-${esc(n.level)}"><div class="small mut"><span class="pill ${n.level === 'blocker' ? 'p-ask' : n.level === 'minor' ? 'p-raw' : 'p-check'}">${esc(frusLevelName(n.level))}</span> ${esc(n.tab)} tab · ${esc([n.character, n.classes].filter(Boolean).join(', '))} · ${esc(frusWhen(n.at))}${n.sent ? ' · sent' : ''}</div><div>${esc(n.text).replace(/\n/g, '<br>')}</div>${del ? `<button class="btn small" data-fb="del" data-id="${esc(n.id)}" data-list="${del}">Delete</button>` : ''}</div>`;
}
function frusShow() {
  FRUS.open = true;
  const mine = frusRead(FRUS_KEY), inn = frusRead(FRUS_IN_KEY), view = FRUS.view === 'in' && inn.length ? 'in' : 'mine';
  const ctx = frusContext();
  let h = `<h3>Frustration notes</h3>${FRUS.msg ? `<div class="issue ok">${FRUS.msg}</div>` : ''}`;
  if (inn.length) h += `<div class="row"><button class="btn ${view === 'mine' ? 'pri' : ''}" data-fb="view" data-v="mine">My notes (${mine.length})</button><button class="btn ${view === 'in' ? 'pri' : ''}" data-fb="view" data-v="in">Players' notes (${inn.length})</button></div>`;
  if (view === 'mine') {
    h += `<p class="small">What annoyed you, slowed you down or confused you? A few words is plenty. The builder notes where you were (<b>${esc(ctx.tab)}</b> tab, ${esc(ctx.character || 'this character')}).</p>
      <textarea id="frusText" rows="4" placeholder="e.g. I had to scroll a long way to find Power Attack" style="width:100%"></textarea>
      <div class="row">${FRUS_LEVELS.map(([k, n]) => `<button class="btn ${FRUS.level === k ? 'pri' : ''}" data-fb="level" data-v="${k}">${n}</button>`).join('')}<button class="btn pri" data-fb="add" title="Ctrl+Enter">Save note</button></div>
      <p class="small mut">Ctrl+Enter saves. Notes stay in this browser until you export them.</p>
      <h4>Your notes (${mine.length})</h4>${mine.length ? mine.slice().reverse().map(n => frusNoteHtml(n, 'mine')).join('') : '<p class="small mut">None yet.</p>'}
      <div class="row"><label class="small">Your name <input id="frusName" value="${esc(PREFS.frusName || '')}" placeholder="so your GM knows who" style="width:12em"></label></div>
      <div class="row"><button class="btn pri" data-fb="export" ${mine.length ? '' : 'disabled'}>Export my notes</button><button class="btn" data-fb="copy" ${mine.length ? '' : 'disabled'}>Copy as text</button>${mine.some(n => n.sent) ? '<button class="btn" data-fb="clearSent">Delete sent notes</button>' : ''}</div>`;
  } else {
    const by = {}; for (const n of inn) (by[n.player] = by[n.player] || []).push(n);
    h += Object.entries(by).map(([p, L]) => `<h4>${esc(p)} (${L.length})</h4>` + L.slice().sort((a, b) => (b.level === 'blocker') - (a.level === 'blocker') || String(b.at).localeCompare(a.at)).map(n => frusNoteHtml(n, 'in')).join('')).join('');
    h += `<div class="row"><button class="btn pri" data-fb="exportAll">Export all as one file</button><button class="btn" data-fb="clearIn">Clear players' notes</button></div>`;
  }
  h += `<p class="small mut"><label class="btn">Open players' files…<input type="file" data-act-file="frus" accept=".txt,.json,text/plain" multiple hidden></label> or drop them on the page.</p>`;
  FRUS.msg = '';
  showRule(h);
  if (view === 'mine') setTimeout(() => document.getElementById('frusText')?.focus(), 0);
}
function frusSave() { const t = document.getElementById('frusText'); if (t && frusAdd(t.value, FRUS.level)) { FRUS.msg = 'Saved. Thanks, that helps.'; frusShow(); } }

document.addEventListener('click', e => {
  const b = e.target.closest('[data-fb]'); if (!b) return;
  const a = b.dataset.fb;
  if (a === 'level') { FRUS.level = b.dataset.v; const keep = document.getElementById('frusText')?.value || ''; frusShow(); document.getElementById('frusText').value = keep; }
  else if (a === 'add') frusSave();
  else if (a === 'del') { const k = b.dataset.list === 'in' ? FRUS_IN_KEY : FRUS_KEY; frusWrite(k, frusRead(k).filter(n => n.id !== b.dataset.id)); frusShow(); }
  else if (a === 'view') { FRUS.view = b.dataset.v; frusShow(); }
  else if (a === 'export') frusExportMine();
  else if (a === 'exportAll') frusExportAll();
  else if (a === 'copy') { const notes = frusRead(FRUS_KEY); const txt = frusFileText(PREFS.frusName || '', notes).split(FRUS_MARK)[0].trim(); navigator.clipboard?.writeText(txt).then(() => { FRUS.msg = 'Copied. Paste it into a message to your GM.'; frusShow(); }, () => showRule('<h3>Your notes</h3><textarea style="height:60vh;width:100%">' + esc(txt) + '</textarea>')); }
  else if (a === 'clearSent') { frusWrite(FRUS_KEY, frusRead(FRUS_KEY).filter(n => !n.sent)); frusShow(); }
  else if (a === 'clearIn') { frusWrite(FRUS_IN_KEY, []); FRUS.view = 'mine'; frusShow(); }
});
document.addEventListener('input', e => { if (e.target.id === 'frusName') { PREFS.frusName = e.target.value; savePrefs(); } });
document.addEventListener('keydown', e => {
  if (e.target.id === 'frusText' && e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); frusSave(); return; }
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.key === 'f' || e.key === 'F') { e.preventDefault(); frusShow(); }
});
document.addEventListener('change', e => {
  if (!e.target.dataset || e.target.dataset.actFile !== 'frus') return;
  for (const f of e.target.files) { const rd = new FileReader(); rd.onload = () => { if (!frusTakeFile(rd.result, f.name)) showRule(`<h3>Not a frustration file</h3><p>${esc(f.name)} isn't a notes file exported by the builder.</p>`); }; rd.readAsText(f); }
  e.target.value = '';
});
document.getElementById('bFrus').onclick = () => frusShow();
