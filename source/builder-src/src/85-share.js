/* ---------- Share: a character in a chat ----------
   A character file is 15,000 characters and more, and a Discord message holds 2,000 (4,000 with Nitro). So the Share panel offers the
   file itself and a short code that fits one message:

     CHAR1-1/1-9f3c01ab-<letters>.      format, part and number of parts, check of the text, the packed character (base64), a point

   shareCode(j) makes the message or messages, shareFind(text) reads them back, out of whatever else was copied with them. A code holds
   the character without what the other builder knows anyway: values as in SHARE_BASE, homebrew items that aren't in use, and the powers
   of a character profile (58-character-profiles.js) that are still as the profile has them. The picture is left out, because it is
   bigger than all the rest a hundred times over. Packing: 85-share-code.js. What comes back goes through fromSaved() like any file.

   The character file (exportText) stays as it is: the virtual table and the exports read that one.
   shareWays(file) is the part of the panel that hands over the file; the phone app has its own (85z-phone-saves.js). */
const SHARE_FORMAT = 1, SHARE_LIMIT = 2000;
const SHARE_RE = /CHAR(\d+)-(\d+)\/(\d+)-([0-9a-f]{8})-([A-Za-z0-9+/\s]+)\./g;

/* ----- what goes into a code ----- */
const sharePlain = x => !!x && typeof x === 'object' && !Array.isArray(x);
/** What a has that b hasn't. A record that lost a field of b's is kept whole, as { '=': record }. */
function shareDiff(a, b) {
  const out = {};
  for (const k of Object.keys(a)) { const x = a[k], y = Object.hasOwn(b, k) ? b[k] : undefined;
    if (y !== undefined && JSON.stringify(x) === JSON.stringify(y)) continue;
    out[k] = !sharePlain(x) || !sharePlain(y) ? x : Object.keys(y).every(f => Object.hasOwn(x, f)) ? shareDiff(x, y) : { '=': x }; }
  return out;
}
function shareJoin(d, b) {
  const out = structuredClone(b);
  for (const k of Object.keys(d)) { if (k === '__proto__') continue; const x = d[k], y = Object.hasOwn(b, k) ? b[k] : undefined;
    out[k] = !sharePlain(x) || !sharePlain(y) ? x : Object.hasOwn(x, '=') ? x['='] : shareJoin(x, y); }
  return out;
}
/** A saved character as a code holds it. */
function shareSlim(j) {
  const s = structuredClone(j), same = (a, b) => JSON.stringify(a) === JSON.stringify(b); s.rev = +s.rev || 0;
  for (const k of ['schema', 'exported', 'builder', 'computed', 'art', 'artW', 'artH', 'token']) delete s[k];
  for (const [id, v] of Object.entries(s.homebrew || {})) { const e = HBP.byId.get(id); if (e && e.type === 'item' && same(v, hbUnused(e))) delete s.homebrew[id]; }
  const p = profileOf(s), got = p && s.profile.got; // 0 in got: "as your builder has it"
  if (got) for (const x of p.powers || []) { const key = 'p:' + x.id; if (got[key] === (x.at || 1) && (s.powers || []).some(o => o.id === x.id && same(o, cleanPower(x)))) { got[key] = 0; s.powers = s.powers.filter(o => o.id !== x.id); } }
  return shareDiff(s, SHARE_BASE);
}
/** Back to a saved character: { j, lost: names of powers this builder doesn't have }. */
function shareWhole(slim) {
  const j = shareJoin(slim, SHARE_BASE), got = (j.profile && sharePlain(j.profile.got) && j.profile.got) || {}, owed = Object.keys(got).filter(k => got[k] === 0); if (!owed.length) return { j, lost: [] };
  for (const k of owed) delete got[k];
  const c = fromSaved(j); withChar(c, profileSync); const lost = owed.map(k => k.slice(2)).filter(id => !c.powers.some(o => o.id === id));
  return { j: c, lost: lost.map(id => id.replace(/-/g, ' ')) };
}

/* ----- the message ----- */
const shareCheck = text => { let h = 0; for (const c of new TextEncoder().encode(text)) h = shareHash(h, c); return (h >>> 0).toString(16).padStart(8, '0'); };
/** The messages for a saved character: usually one, more when it doesn't fit. */
function shareCode(j) {
  const text = JSON.stringify(shareSlim(j)), check = shareCheck(text), bytes = packSmall(text); let b64 = '';
  for (let i = 0; i < bytes.length; i += 3000) b64 += btoa(String.fromCharCode(...bytes.subarray(i, i + 3000))); b64 = b64.replace(/=+$/, ''); // 3000 is a multiple of 3, so the pieces join
  const plain = s => String(s || '').replace(/[*_~|`>@#<\\\n]/g, '').trim().slice(0, 60), name = plain(j.name) || 'A character', what = plain(charSummary(j));
  const message = (i, n, part) => `**${name}**${what ? ` (${what})` : ''}${n > 1 ? `, part ${i} of ${n}` : ''}. Copy this message, then in the character builder: Open, Paste a character.\n\`\`\`\nCHAR${SHARE_FORMAT}-${i}/${n}-${check}-${part}.\n\`\`\``;
  const room = SHARE_LIMIT - 20 - message(10, 10, '').length, one = SHARE_LIMIT - 20 - message(1, 1, '').length, n = b64.length <= one ? 1 : Math.ceil(b64.length / room);
  return Array.from({ length: n }, (_, i) => message(i + 1, n, n === 1 ? b64 : b64.slice(i * room, (i + 1) * room)));
}
/** Reads a short code out of a text. null: there is none. { missing: [part numbers], of } when parts are still to come, else { j, lost }. */
function shareFind(text) {
  const all = [...String(text).matchAll(SHARE_RE)].map(m => ({ format: +m[1], i: +m[2], n: +m[3], check: m[4], data: m[5].replace(/\s+/g, '') })); if (!all.length) return null;
  const last = all.at(-1), parts = new Map(all.filter(p => p.check === last.check && p.n === last.n).map(p => [p.i, p.data])), of = last.n;
  if (last.format > SHARE_FORMAT) throw new Error('This short code was made with a newer builder. Update this one, or ask for the character file.');
  if (!(of >= 1 && of <= 300)) throw new Error('This short code is damaged.');
  const missing = Array.from({ length: of }, (_, i) => i + 1).filter(i => !parts.has(i)); if (missing.length) return { missing, of };
  let slim; try { const s = unpackSmall(Uint8Array.from(atob(Array.from({ length: of }, (_, i) => parts.get(i + 1)).join('')), c => c.charCodeAt(0))); if (shareCheck(s) === last.check) slim = JSON.parse(s); } catch (e) { }
  if (!sharePlain(slim)) throw new Error('This short code is damaged. Copy the whole message again, from its first line to its last.');
  return shareWhole(slim);
}

/* ----- the Share panel ----- */
const SHARE = { file: '', text: '', name: '', codes: [] }; // what the panel is about
function shareWays() { return '<p><button class="btn pri" data-share="file">Save the file</button></p><p class="small">Then drag it from your downloads into Discord. The file holds everything, the picture too.</p>'; }
/** Opens the panel for the open character, or for one in the characters folder. */
async function sharePanel(file = '') {
  try {
    SHARE.text = exportText(); SHARE.file = charFileName(C); // the open character as it is now, saved or not
    if (file) { SHARE.text = await (await (await (await slotDir(true)).getFileHandle(file)).getFile()).text(); SHARE.file = file; }
    const j = JSON.parse(SHARE.text), text = SHARE.text; SHARE.name = j.name || 'this character'; SHARE.codes = [];
    showRule(`<h3>Share ${esc(SHARE.name)}</h3>${shareWays()}<h3>Short code</h3><div id="shareCode"><p class="small mut">Making the code…</p></div>`);
    afterPaint(() => { if (SHARE.text !== text) return; const el = document.getElementById('shareCode'); if (!el) return;
      try { SHARE.codes = shareCode(j); } catch (e) { el.innerHTML = `<p>${esc(e.message)}</p>`; return; }
      const n = SHARE.codes.length, art = j.art ? ' The picture is not in it.' : '';
      el.innerHTML = `<p>${SHARE.codes.map((_, i) => `<button class="btn" data-share="copy" data-i="${i}">${n > 1 ? `Copy part ${i + 1} of ${n}` : 'Copy short code'}</button>`).join(' ')}</p>
        <p class="small">${n > 1 ? `This character is too long for one Discord message, so it takes ${n}. The file is easier.` : `Text that fits in one Discord message (${GP_FMT.format(SHARE.codes[0].length)} of ${GP_FMT.format(SHARE_LIMIT)} characters).`}${art} Whoever gets it copies the message and pastes it under Open. Needs builder v0.53 or later.</p>`; });
  } catch (e) { showRule(`<h3>Could not share</h3><p>${esc(e.message)}</p>`); }
}
document.getElementById('bShare').onclick = () => sharePanel();
document.addEventListener('click', async e => {
  const b = e.target.closest('[data-share]'); if (!b) return; e.preventDefault(); const a = b.dataset.share;
  if (a === 'open') sharePanel(b.dataset.file);
  else if (a === 'file') downloadFile(SHARE.file, SHARE.text);
  else if (a === 'copy') { const was = b.textContent, t = SHARE.codes[+b.dataset.i];
    try { await navigator.clipboard.writeText(t); b.textContent = 'Copied ✓'; setTimeout(() => { b.textContent = was; }, 1800); }
    catch (err) { document.getElementById('shareCode')?.insertAdjacentHTML('beforeend', `<p class="small">This browser doesn't let the page copy. Select the text and copy it:</p><textarea readonly style="height:30vh">${esc(t)}</textarea>`); } }
  else if (a === 'paste') { const box = document.getElementById('pasteBox'); try { box.value += '\n' + await navigator.clipboard.readText(); sharePasted(box); } catch (err) { box.focus(); } }
});

/* ----- bringing one in ----- */
/** On the Open panel: takes a short code, or the text of a character file. It opens as soon as it is complete. */
const sharePasteBox = () => `<h3>Paste a character</h3><textarea id="pasteBox" rows="3" placeholder="Paste a short code here, or the text of a character file" aria-label="Paste a character" autocomplete="off" spellcheck="false"></textarea>
  <p>${navigator.clipboard && navigator.clipboard.readText ? '<button class="btn" data-share="paste">Paste</button> ' : ''}<span id="pasteSay" class="small" role="status"></span></p>`;
function sharePasted(box) {
  const text = box.value.trim(), say = t => { const el = document.getElementById('pasteSay'); if (el) el.textContent = t; }; if (!text) return say('');
  try {
    const got = shareFind(text); if (got && got.missing) return say(`Now paste part ${got.missing.join(' and ')} of ${got.of} below it.`);
    if (got) return shareOpen(got);
    if (!/^[\[{]/.test(text)) return say(/CHAR\d+-\d/.test(text) ? 'The end of the code is missing. Copy the whole message.' : 'There is no character in this text.');
    try { JSON.parse(text); } catch (e) { return say('The end of this text is missing. Discord cuts long texts: ask for the file or the short code.'); }
    importText(text, '');
  } catch (e) { say(e.message); }
}
function shareOpen(got) {
  document.getElementById('rule').classList.remove('on'); openCharJson(got.j, '');
  if (got.lost.length) showRule(`<h3>Something is missing</h3><p>This builder doesn't have: ${got.lost.map(esc).join(', ')}. Update the builder, or ask for the character file.</p>`);
}
document.addEventListener('input', e => { if (e.target.id === 'pasteBox') sharePasted(e.target); });
/* A short code pasted anywhere outside a text field opens too. */
document.addEventListener('paste', e => {
  if (e.target.closest && e.target.closest('input,textarea,select,[contenteditable]')) return;
  const text = e.clipboardData && e.clipboardData.getData('text'); if (!text || !/CHAR\d+-\d+\/\d+-/.test(text)) return; e.preventDefault();
  openPanel().then(() => { const box = document.getElementById('pasteBox'); box.value = text; sharePasted(box); });
});
