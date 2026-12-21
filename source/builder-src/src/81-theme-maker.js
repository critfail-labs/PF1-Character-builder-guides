/* ---------- theme maker ----------
   Make or change a custom theme in the side panel, with the page itself as the live preview (the unsaved theme is a
   "draft" theme, c:__draft, shown with setTheme(k, false) so it isn't remembered until saved). Quick start: pick
   three colours and "Fill in the rest" works out the others (thDerive); then any colour can be changed one by one.
   Saving keeps it in this browser (thStore().files, 80-theme.js); "Save theme file" also downloads it to share. */
const TH_FONTS = [['Georgia,"Palatino Linotype","Book Antiqua",Palatino,serif', 'Storybook (serif)'], ['system-ui,-apple-system,"Segoe UI",Roboto,sans-serif', 'Clean (sans-serif)'],
  ['"Palatino Linotype","Book Antiqua",Palatino,"Times New Roman",serif', 'Old book'], ['"Courier New",Courier,monospace', 'Typewriter'],
  ['"Segoe Print","Bradley Hand","Comic Sans MS",cursive', 'Handwritten'], ['Impact,"Arial Black","Franklin Gothic Bold",sans-serif', 'Bold poster']];
const TH_GROUPS = [['page', 'Page pattern'], ['cards', 'Cards and rows'], ['inputs', 'Boxes and buttons'], ['messages', 'Good, problem and warning'], ['ratings', 'Guide rating colours']];
// [foreground, background, minimum ratio] pairs the maker checks for readability
const TH_PAIRS = [['text', 'card', 4.5], ['muted', 'card', 3], ['link', 'card', 4.5], ['accentText', 'accent', 4.5], ['headerText', 'header', 4.5], ['tabsText', 'tabs', 3], ['buttonText', 'button', 4.5], ['text', 'input', 4.5]];

/* colour helpers: hex only (a gradient counts as its first hex colour) */
function thHex(v) {
  const m = String(v || '').match(/#([0-9a-f]{3,8})\b/i); if (!m) return null; let h = m[1];
  if (h.length === 3 || h.length === 4) h = h.slice(0, 3).split('').map(c => c + c).join(''); else h = h.slice(0, 6);
  return h.length === 6 ? '#' + h.toLowerCase() : null;
}
const thRgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const thToHex = a => '#' + a.map(x => Math.round(Math.max(0, Math.min(255, x))).toString(16).padStart(2, '0')).join('');
const thMix = (a, b, t) => { const x = thRgb(a), y = thRgb(b); return thToHex(x.map((v, i) => v + (y[i] - v) * t)); };
const thLum = h => { const [r, g, b] = thRgb(h).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const thContrast = (a, b) => { const x = thLum(a), y = thLum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
/** Pushes fg away from bg (toward black or white) until it reads at the ratio, or as far as it goes. */
function thReadable(fg, bg, ratio = 4.5) {
  const to = thLum(bg) > 0.4 ? '#000000' : '#ffffff';
  for (let t = 0; t <= 1.001; t += 0.05) { const c = thMix(fg, to, t); if (thContrast(c, bg) >= ratio) return c; }
  return to;
}
/** A whole theme's colours from three: page background, cards and accent. */
function thDerive(page, card, accent) {
  const darkCard = thLum(card) < 0.25, ink = darkCard ? thMix(card, '#ffffff', 0.88) : thMix(card, '#000000', 0.85);
  const hdr = thLum(page) < 0.2 ? thMix(page, '#000000', 0.35) : thMix(page, '#000000', 0.7), hdrInk = thMix(hdr, '#ffffff', 0.92);
  const accText = thLum(accent) > 0.45 ? thMix(accent, '#000000', 0.85) : '#ffffff', btn = thMix(card, accent, darkCard ? 0.18 : 0.14);
  const o = {
    page, card, text: ink, muted: thReadable(thMix(ink, card, 0.4), card, 3), lines: thMix(card, ink, 0.18), accent, accentText: accText,
    link: thReadable(accent, card), header: hdr, headerText: hdrInk, tabs: thMix(hdr, page, 0.15), tabsText: thReadable(thMix(hdrInk, hdr, 0.22), thMix(hdr, page, 0.15), 4.5), gold: thReadable(thMix(accent, '#ffd27a', 0.5), hdr, 3),
    button: btn, buttonText: thReadable(accent, btn), pageImage: 'none', stars: 'none',
    cardShade: thMix(card, ink, 0.06), soft: thMix(card, accent, 0.07), softLines: thMix(card, accent, 0.25), highlight: thMix(card, accent, 0.2),
    input: darkCard ? thMix(card, '#000000', 0.25) : thMix(card, '#ffffff', 0.6), inputLines: thMix(card, ink, 0.3),
    headerButton: thMix(hdr, '#ffffff', 0.1), headerButtonLines: thMix(hdr, '#ffffff', 0.3), buttonLines: thMix(btn, ink, 0.2),
    goodBox: thMix(card, '#2e8b3e', 0.15), badBox: thMix(card, '#c0392b', 0.15), warnBox: thMix(card, '#d9822b', 0.15), faq: thMix(card, '#e07a5a', 0.2),
    starOff: thMix(card, ink, 0.25),
  };
  o.good = thReadable(darkCard ? '#6fd67b' : '#1f7a3d', o.goodBox); o.bad = thReadable(darkCard ? '#ff7d7d' : '#b3261e', o.badBox); o.warn = thReadable(darkCard ? '#ffbe5c' : '#9a5a00', o.warnBox);
  return o;
}

const TMK = { d: null };
const thDraft = () => Object.assign({ schema: TH_SCHEMA, id: '__draft' }, { name: TMK.d.name, base: TMK.d.base, dark: TMK.d.dark, colors: TMK.d.colors });
function thPreview() { thRefresh(thDraft()); setTheme('c:__draft', false); }
/** Opens the maker. asNew: a new theme starting from theme k's colours; else edits custom theme k. */
function themeMaker(k, asNew) {
  const t = TH.byKey.get(k) || TH.byKey.get('tavern'), base = t.builtin ? t.key : t.base;
  TMK.d = { editing: asNew ? null : t.id, name: asNew ? (t.builtin ? 'My theme' : t.name + ' (copy)') : t.name, by: t.by || '', base,
    dark: t.builtin ? t.dark : thDark(t), colors: thValuesOf(k) };
  TMK.d.quick = [thHex(TMK.d.colors.page) || '#222222', thHex(TMK.d.colors.card) || '#ffffff', thHex(TMK.d.colors.accent) || '#8c2f14'];
  thPreview(); thMakerRender();
}
function thField([key, , label, , kind]) {
  const v = TMK.d.colors[key] ?? '';
  if (kind === 'font') { const known = TH_FONTS.some(f => f[0] === v);
    return `<label class="thf"><span>${esc(label)}</span><select data-thv="${key}">${TH_FONTS.map(([f, n]) => `<option value="${esc(f)}" ${f === v ? 'selected' : ''}>${esc(n)}</option>`).join('')}${known ? '' : `<option value="${esc(v)}" selected>${esc(v.split(',')[0].replace(/"/g, '') || 'Other')}</option>`}</select></label>`; }
  const hex = thHex(v), solid = /^#[0-9a-f]{3,8}$/i.test(v.trim());
  return `<label class="thf" title="${esc(v)}"><span>${esc(label)}</span>${kind === 'color' ? `<input type="color" data-thc="${key}" value="${hex || '#000000'}" aria-label="${esc(label)}">` : ''}<input type="text" data-thv="${key}" value="${esc(v)}" spellcheck="false" class="${solid || kind !== 'color' ? '' : 'thgrad'}" aria-label="${esc(label)} (CSS)"></label>`;
}
function thChecks() {
  const c = TMK.d.colors, bad = [];
  for (const [f, b, min] of TH_PAIRS) { const x = thHex(c[f]), y = thHex(c[b]); if (!x || !y) continue; const r = thContrast(x, y); if (r < min) bad.push(`${TH_VAR.get(f)[2]} on ${TH_VAR.get(b)[2].toLowerCase()}: ${r.toFixed(1)} to 1 (aim for ${min})`); }
  return bad.length ? `<div class="issue warn"><b>Hard to read:</b><br>${bad.map(esc).join('<br>')}</div>` : '<div class="issue ok">All the main text is easy to read.</div>';
}
function thMakerRender() {
  const d = TMK.d, r = document.getElementById('rule'), main = THEME_VARS.filter(v => v[3] === 'main');
  r.innerHTML = `<div class="thmaker"><div class="row" style="justify-content:space-between"><b>${d.editing ? 'Change theme' : 'Make a theme'}</b><button class="btn" data-act="thmCancel">Cancel</button></div>
    <p class="small">The page shows your theme as you go. Nothing is kept until you save.</p>
    <label class="thf"><span>Name</span><input type="text" data-thm="name" value="${esc(d.name)}" maxlength="40"></label>
    <label class="thf"><span>Made by</span><input type="text" data-thm="by" value="${esc(d.by)}" maxlength="60" placeholder="optional"></label>
    <label class="thf"><span>Start from</span><select data-thm="from"><option value="">pick a theme…</option>${TH.list.filter(t => t.from !== 'draft').map(t => `<option value="${esc(t.key)}">${esc(t.name)}</option>`).join('')}</select></label>
    <div class="thquick"><b>Quick start</b> <span class="small mut">pick three colours, then fill in the rest</span>
      <div class="row"><label>Page <input type="color" data-thq="0" value="${d.quick[0]}"></label><label>Cards <input type="color" data-thq="1" value="${d.quick[1]}"></label><label>Accent <input type="color" data-thq="2" value="${d.quick[2]}"></label>
      <button class="btn" data-act="thmDerive">Fill in the rest</button></div></div>
    <h3>Main colours</h3>${main.map(thField).join('')}
    <label class="thf"><span>Dark theme</span><input type="checkbox" data-thm="dark" ${d.dark ? 'checked' : ''}> <span class="small mut">dark scroll bars and pop-up lists</span></label>
    <div id="thChecks">${thChecks()}</div>
    ${TH_GROUPS.map(([g, n]) => `<details class="thmore"><summary>${esc(n)}</summary>${THEME_VARS.filter(v => v[3] === g).map(thField).join('')}</details>`).join('')}
    <p class="row"><button class="btn pri" data-act="thmSave">Save theme</button> <button class="btn" data-act="thmSaveFile">Save and make a theme file</button></p>
    <p class="small">A theme file can go to a friend, or into your homebrew folder so every builder that reads that folder has it.</p></div>`;
  r.classList.add('on');
}
function thMakerSync() {
  for (const [key, , , , kind] of THEME_VARS) {
    const v = TMK.d.colors[key] ?? '', tx = document.querySelector(`[data-thv="${key}"]`), cp = document.querySelector(`[data-thc="${key}"]`);
    if (tx && tx !== document.activeElement) tx.value = v; if (cp && cp !== document.activeElement) cp.value = thHex(v) || '#000000';
    if (tx && kind === 'color') tx.classList.toggle('thgrad', !/^#[0-9a-f]{3,8}$/i.test(v.trim()));
  }
  const ch = document.getElementById('thChecks'); if (ch) ch.innerHTML = thChecks();
}
function thMakerClose(msg) { TMK.d = null; thRefresh(); setTheme(PREFS.theme || THEMES[0][0]); themePanel(msg); }
function thMakerSave(file) {
  const d = TMK.d, name = d.name.trim() || 'My theme', taken = new Set(TH.list.filter(t => !t.builtin && t.from !== 'draft').map(t => t.id));
  let id = d.editing || thSlug(name) || 'theme'; if (!d.editing) { const b = id; for (let i = 2; taken.has(id) || thBuiltin(id) || id === '__draft'; i++) id = b + '-' + i; }
  const r = thParse({ schema: TH_SCHEMA, id, name, by: d.by.trim(), base: d.base, dark: d.dark, colors: d.colors }, name);
  const st = thStore(); st.files = st.files.filter(t => thSlug(t.id || t.name) !== id).concat(r.theme);
  if (!thStoreSet(st)) { document.getElementById('thChecks').innerHTML = '<div class="issue bad">This browser is out of storage space, so the theme could not be kept.</div>'; return; }
  TMK.d = null; thRefresh(); setTheme('c:' + id);
  const f = file ? thDownload(TH.byKey.get('c:' + id)) : '';
  const folderNote = TH.list.some(t => t.from === 'folder' && t.id === id) ? ' Your homebrew folder has a theme with the same name, and that copy is the one shown; replace that file to change it everywhere.' : '';
  themePanel(`<div class="issue ok">Saved <b>${esc(name)}</b> and switched it on.${f ? ` The theme file <b>${esc(f)}</b> is in your downloads.` : ''}${folderNote}</div>`);
}
document.addEventListener('input', e => {
  if (!TMK.d) return; const el = e.target, d = TMK.d;
  if (el.dataset.thv) { const s = thSafeVal(el.value); el.classList.toggle('thbad', s === null && el.value.trim() !== ''); if (s === null) return; d.colors[el.dataset.thv] = s; }
  else if (el.dataset.thc) d.colors[el.dataset.thc] = el.value;
  else if (el.dataset.thq) { d.quick[+el.dataset.thq] = el.value; return; }
  else if (el.dataset.thm === 'name' || el.dataset.thm === 'by') { d[el.dataset.thm] = el.value; return; }
  else return;
  thPreview(); thMakerSync();
});
document.addEventListener('change', e => {
  if (!TMK.d) return; const el = e.target, d = TMK.d;
  if (el.dataset.thm === 'dark') { d.dark = el.checked; thPreview(); }
  else if (el.dataset.thm === 'from' && el.value) { const t = TH.byKey.get(el.value); d.colors = thValuesOf(el.value); d.base = t.builtin ? t.key : t.base; d.dark = t.builtin ? t.dark : thDark(t); thPreview(); thMakerRender(); }
  else if (el.tagName === 'SELECT' && el.dataset.thv) { d.colors[el.dataset.thv] = el.value; thPreview(); }
});
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act^="thm"],[data-close-rule]'); if (!t || !TMK.d) return;
  if (t.hasAttribute('data-close-rule')) { TMK.d = null; thRefresh(); setTheme(PREFS.theme || THEMES[0][0]); return; } // closing the panel drops the preview
  e.preventDefault(); e.stopPropagation(); const a = t.dataset.act, d = TMK.d;
  if (a === 'thmCancel') thMakerClose();
  else if (a === 'thmSave' || a === 'thmSaveFile') thMakerSave(a === 'thmSaveFile');
  else if (a === 'thmDerive') { Object.assign(d.colors, thDerive(...d.quick)); d.dark = thLum(d.quick[1]) < 0.25; thPreview(); thMakerRender(); }
}, true);
