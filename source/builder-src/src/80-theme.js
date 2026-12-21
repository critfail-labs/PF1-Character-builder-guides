/* ---------- themes ----------
   The look is a set of CSS variables per theme. Built-in themes are CSS blocks in template.html ("themes"); custom
   themes are JSON theme files (schema "pf1-theme/1", below) that a player loads, gets from a friend, keeps in the
   homebrew folder, or makes in the theme maker (81-theme-maker.js). The choice is kept in PREFS.theme (this browser):
   a built-in key ("tavern") or "c:<id>" for a custom theme. Picked from the header menu or cycled with the T key.
   The character sheet keeps its paper look in every theme.

   Theme file:
     { "schema": "pf1-theme/1", "id": "blood-moon", "name": "Blood Moon", "by": "who made it",
       "base": "night",                      built-in theme that fills any colour the file leaves out (default tavern)
       "dark": true,                         optional: dark form controls and scroll bars (default: the base's)
       "colors": { "page": "#200808", "card": "#2a1012", "accent": "#e04a1c", ... } }
   "colors" keys are the names in THEME_VARS (or the CSS variable itself, e.g. "--bg"). Values are CSS colours,
   gradients or font lists; anything that could load a file or break out of the rule (url(), ;, {, <, \) is refused.

   How a custom theme is applied: <html data-theme="<base>" data-custom="c:<id>">, and one <style id="themeCustom">
   holds a [data-theme][data-custom="c:<id>"] rule per custom theme (beats the base's [data-theme=x] rule, and lets
   the theme panel's swatches wear any theme). The same CSS is cached in localStorage (TH_CSS_LS) so the boot script
   in template.html applies it before the page draws. */
const THEMES = [['tavern', 'Tavern', 0], ['night', 'Night', 1], ['arcane', 'Arcane', 1], ['parchment', 'Parchment', 0], ['classic', 'Classic', 0],
  ['forest', 'Forest', 0], ['dungeon', 'Dungeon', 1], ['infernal', 'Infernal', 1], ['frost', 'Frost', 0]]; // [key, name, dark]
const TH_SCHEMA = 'pf1-theme/1', TH_LS = 'pf1-builder-themes', TH_CSS_LS = 'pf1-builder-theme-css';
// [key in the file, CSS variable, label, group, kind]; group 'main' is shown first in the theme maker.
const THEME_VARS = [
  ['page', '--bg', 'Page background', 'main', 'color'], ['card', '--card', 'Cards', 'main', 'color'], ['text', '--ink', 'Text', 'main', 'color'],
  ['muted', '--mut', 'Quiet text', 'main', 'color'], ['lines', '--line', 'Lines and borders', 'main', 'color'],
  ['accent', '--acc', 'Accent (main buttons, picked items)', 'main', 'color'], ['accentText', '--acc-ink', 'Text on accent', 'main', 'color'],
  ['link', '--link', 'Links', 'main', 'color'], ['header', '--hdr', 'Top bar', 'main', 'color'], ['headerText', '--hdr-ink', 'Top bar text', 'main', 'color'],
  ['tabs', '--nav', 'Tab bar', 'main', 'color'], ['tabsText', '--nav-ink', 'Tab names', 'main', 'color'], ['gold', '--gold', 'Highlight (open tab, top bar totals)', 'main', 'color'],
  ['button', '--btn', 'Buttons', 'main', 'color'], ['buttonText', '--btn-ink', 'Button text', 'main', 'color'],
  ['headingFont', '--head-font', 'Heading font', 'main', 'font'],
  ['pageImage', '--bg-img', 'Page pattern (CSS gradient, or none)', 'page', 'css'], ['stars', '--stars', 'Sparkles over the page (CSS gradients, or none)', 'page', 'css'], ['starsSize', '--stars-size', 'Sparkle tile size', 'page', 'css'],
  ['cardShade', '--card2', 'Table headers, second card shade', 'cards', 'color'], ['soft', '--soft', 'Soft boxes', 'cards', 'color'], ['softLines', '--soft-line', 'Soft box borders', 'cards', 'color'],
  ['highlight', '--hl', 'Highlighted rows', 'cards', 'color'], ['shadow', '--shadow', 'Card shadow (CSS box-shadow, or none)', 'cards', 'css'],
  ['input', '--in', 'Text boxes', 'inputs', 'color'], ['inputLines', '--in-line', 'Text box borders', 'inputs', 'color'],
  ['headerButton', '--hbtn', 'Top bar buttons', 'inputs', 'color'], ['headerButtonLines', '--hbtn-line', 'Top bar button borders', 'inputs', 'color'], ['buttonLines', '--btn-line', 'Button borders', 'inputs', 'color'],
  ['good', '--ok', 'Good (rules met)', 'messages', 'color'], ['goodBox', '--ok-bg', 'Good box', 'messages', 'color'], ['bad', '--bad', 'Problem', 'messages', 'color'], ['badBox', '--bad-bg', 'Problem box', 'messages', 'color'],
  ['warn', '--warn', 'Warning', 'messages', 'color'], ['warnBox', '--warn-bg', 'Warning box', 'messages', 'color'], ['faq', '--faq', 'FAQ box', 'messages', 'color'],
  ['rating5', '--r5', 'Rating 5 (best)', 'ratings', 'color'], ['rating4', '--r4', 'Rating 4', 'ratings', 'color'], ['rating3', '--r3', 'Rating 3', 'ratings', 'color'],
  ['rating2', '--r2', 'Rating 2', 'ratings', 'color'], ['rating1', '--r1', 'Rating 1 (worst)', 'ratings', 'color'], ['starOff', '--star-off', 'Empty rating stars', 'ratings', 'color'],
];
const TH_VAR = new Map(THEME_VARS.flatMap(v => [[v[0], v], [v[1], v]]));
const TH = { list: [], byKey: new Map() };
const thBuiltin = k => THEMES.some(t => t[0] === k);
const thStore = () => { try { return Object.assign({ files: [], folder: [] }, JSON.parse(localStorage.getItem(TH_LS) || '{}')); } catch (e) { return { files: [], folder: [] }; } };
const thStoreSet = s => { try { localStorage.setItem(TH_LS, JSON.stringify(s)); return true; } catch (e) { return false; } };
const thSlug = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
/** A value is kept only if it can't load anything or end the CSS rule. */
function thSafeVal(v) {
  if (typeof v !== 'string') return null; v = v.trim();
  if (!v || v.length > 1500 || /[;{}<>\\@!]/.test(v) || /url\s*\(|image\s*\(|image-set|element\s*\(|expression|attr\s*\(|src\s*\(/i.test(v)) return null;
  return v;
}

/** Checks a parsed theme file. Returns { theme, refused } with a clean copy, or { problem }. */
function thParse(j, file) {
  if (!j || j.schema !== TH_SCHEMA) return { problem: `${file}: not a theme file (needs "schema": "${TH_SCHEMA}").` };
  const name = String(j.name || '').trim().slice(0, 40) || String(file || '').replace(/\.json$/i, '');
  const id = thSlug(j.id || name); if (!id) return { problem: `${file}: the theme needs a "name".` };
  const base = thBuiltin(j.base) ? j.base : 'tavern', colors = {}, refused = [];
  for (const [k, v] of Object.entries(j.colors || {})) {
    const d = TH_VAR.get(k); if (!d) { refused.push(k); continue; }
    const s = thSafeVal(v); if (s === null) refused.push(k); else colors[d[0]] = s;
  }
  const t = { schema: TH_SCHEMA, id, name, by: String(j.by || '').slice(0, 60), base, colors };
  if (typeof j.dark === 'boolean') t.dark = j.dark;
  return { theme: t, refused };
}
const thDark = t => t.dark ?? !!(THEMES.find(b => b[0] === t.base) || [])[2];
const thCssOf = t => `[data-theme][data-custom="c:${t.id}"]{color-scheme:${thDark(t) ? 'dark' : 'light'};` +
  Object.entries(t.colors).map(([k, v]) => `${TH_VAR.get(k)[1]}:${v}`).join(';') + '}';

/** Rebuilds the theme list: built-ins, then theme files added by hand, then the homebrew folder's (same id: the later
    wins). draft = the theme maker's unsaved theme, shown but not cached. */
function thRefresh(draft) {
  const st = thStore(), byId = new Map();
  for (const [from, list] of [['file', st.files], ['folder', st.folder]]) for (const t of list) { const r = thParse(t, t.name); if (r.theme) byId.set(r.theme.id, Object.assign(r.theme, { from, file: t.file })); }
  if (draft) byId.set(draft.id, Object.assign({}, draft, { from: 'draft' }));
  TH.list = [...THEMES.map(([k, n, dk]) => ({ key: k, name: n, builtin: true, dark: !!dk })), ...[...byId.values()].map(t => Object.assign(t, { key: 'c:' + t.id }))];
  TH.byKey = new Map(TH.list.map(t => [t.key, t]));
  const css = TH.list.filter(t => !t.builtin).map(thCssOf).join('\n');
  let el = document.getElementById('themeCustom'); if (!el) { el = document.createElement('style'); el.id = 'themeCustom'; document.head.appendChild(el); }
  if (el.textContent !== css) el.textContent = css;
  if (!draft) thCacheCss(PREFS.theme, css);
  thMenu();
}
function thCacheCss(key, css) {
  try {
    if (css === undefined) css = (JSON.parse(localStorage.getItem(TH_CSS_LS) || '{}').css) || '';
    localStorage.setItem(TH_CSS_LS, JSON.stringify({ key: key || '', base: (TH.byKey.get(key) || {}).base || 'tavern', css }));
  } catch (e) { }
}
/** The header menu: built-ins, "Your themes", then the way to the theme panel. */
function thMenu() {
  const s = document.getElementById('themeSel'); if (!s) return;
  const o = t => `<option value="${esc(t.key)}">${esc(t.name)}</option>`, mine = TH.list.filter(t => !t.builtin && t.from !== 'draft');
  s.innerHTML = TH.list.filter(t => t.builtin).map(o).join('') + (mine.length ? `<optgroup label="Your themes">${mine.map(o).join('')}</optgroup>` : '') +
    '<option value="__more">More themes, make your own…</option>' + (TH.list.some(t => t.from === 'draft') ? '<option value="" hidden>Previewing…</option>' : '');
  s.value = thCurrent();
}
const thCurrent = () => document.documentElement.dataset.custom || document.documentElement.dataset.theme;
/** Shows a theme. keep = false previews it without remembering it (the theme maker). */
function setTheme(k, keep = true) {
  if (!TH.byKey.has(k)) k = THEMES[0][0];
  const t = TH.byKey.get(k), h = document.documentElement;
  if (t.builtin) { h.dataset.theme = k; delete h.dataset.custom; } else { h.dataset.theme = t.base; h.dataset.custom = k; }
  if (keep) { PREFS.theme = k; savePrefs(); thCacheCss(k); }
  const s = document.getElementById('themeSel'); if (s) s.value = TH.byKey.get(k).from === 'draft' ? '' : k;
}

/* ---- adding and removing theme files ---- */
/** A theme file chosen or dropped on the page. Returns true when it was a theme file (so importFile stops there). */
function thTakeFile(j, file, quiet) {
  if (!j || j.schema !== TH_SCHEMA) return false;
  const r = thParse(j, file);
  if (!r.theme) { themePanel(`<div class="issue bad">${esc(r.problem)}</div>`); return true; }
  const st = thStore(); st.files = st.files.filter(t => thSlug(t.id || t.name) !== r.theme.id).concat(r.theme);
  if (!thStoreSet(st)) { themePanel('<div class="issue bad">This browser is out of storage space, so the theme could not be kept.</div>'); return true; }
  thRefresh(); setTheme('c:' + r.theme.id);
  if (!quiet) themePanel(`<div class="issue ok">Theme <b>${esc(r.theme.name)}</b> added and switched on. It stays in this browser; pick it any time from the theme menu at the top right.</div>` +
    (r.refused.length ? `<div class="issue warn">Left out (unknown name or not allowed): ${esc(r.refused.join(', '))}.</div>` : ''));
  return true;
}
/** Theme files in the homebrew folder (hbReadFolder passes every .json it finds): kept like the folder's packs and
    replaced on every read, so a file taken out of the folder takes its theme with it. */
function thFromFolder(files) {
  const found = [];
  for (const f of files) { if (!/"pf1-theme\/1"/.test(f.text)) continue; try { const r = thParse(JSON.parse(f.text), f.name); if (r.theme) found.push(Object.assign(r.theme, { file: f.name })); } catch (e) { } }
  const st = thStore(); if (JSON.stringify(st.folder) === JSON.stringify(found)) return;
  st.folder = found; thStoreSet(st); thRefresh(); setTheme(TH.byKey.has(PREFS.theme) ? PREFS.theme : THEMES[0][0]);
  if (document.querySelector('#rule.on .thlist')) themePanel();
}
function thRemove(id) {
  const st = thStore(); st.files = st.files.filter(t => thSlug(t.id || t.name) !== id); thStoreSet(st);
  thRefresh(); if (!TH.byKey.has(PREFS.theme)) setTheme(THEMES[0][0]); else setTheme(thCurrent() === 'c:' + id && !TH.byKey.has('c:' + id) ? THEMES[0][0] : PREFS.theme);
  themePanel();
}
/** Every variable's value in a theme, read from the page's CSS (a hidden element wearing that theme). */
function thValuesOf(k) {
  const t = TH.byKey.get(k) || TH.byKey.get('tavern'), el = document.createElement('div'); el.hidden = true;
  el.dataset.theme = t.builtin ? t.key : t.base; if (!t.builtin) el.dataset.custom = t.key; document.body.appendChild(el);
  const cs = getComputedStyle(el), out = {}; for (const [key, v] of THEME_VARS) { const x = cs.getPropertyValue(v).trim(); if (x) out[key] = x; }
  el.remove(); return out;
}
/** A theme as a file to keep or send. A built-in one is written out in full, as a starting point. */
function thFileOf(t) {
  if (t.builtin) return { schema: TH_SCHEMA, id: t.key + '-copy', name: t.name + ' (copy)', base: t.key, colors: thValuesOf(t.key) };
  const o = { schema: TH_SCHEMA, id: t.id, name: t.name }; if (t.by) o.by = t.by; o.base = t.base; if (typeof t.dark === 'boolean') o.dark = t.dark; o.colors = t.colors; return o;
}
const thFileName = t => (t.name || 'theme').replace(/[\\/:*?"<>|]+/g, '').trim() + ' theme.json';
function thDownload(t) {
  const file = thFileName(thFileOf(t));
  downloadFile(file, JSON.stringify(thFileOf(t), null, 2)); return file;
}

/* ---- the theme panel (in the side panel) ---- */
const thSwatch = t => `<span class="thsw" data-theme="${esc(t.builtin ? t.key : t.base)}"${t.builtin ? '' : ` data-custom="${esc(t.key)}"`} aria-hidden="true"><i></i><b></b><u></u></span>`;
function themePanel(msg = '') {
  const cur = thCurrent(), row = t => `<div class="throw${t.key === cur ? ' on' : ''}"><button class="btn thuse" data-act="thUse" data-k="${esc(t.key)}" aria-pressed="${t.key === cur}">${thSwatch(t)}<span>${esc(t.name)}</span></button>` +
    (t.builtin ? '' : `<span class="small mut">${t.from === 'folder' ? 'homebrew folder' : t.by ? 'by ' + esc(t.by) : ''}</span>`) +
    `<span class="thacts small"><a href="#" data-act="thEdit" data-k="${esc(t.key)}" title="${t.builtin ? 'Make a new theme starting from this one' : 'Change this theme'}">${t.builtin ? 'copy' : 'edit'}</a> · <a href="#" data-act="thFile" data-k="${esc(t.key)}" title="Save as a theme file to keep or send to a friend">save file</a>` +
    (!t.builtin && t.from === 'file' ? ` · <a href="#" data-act="thDel" data-k="${esc(t.key)}" title="Remove from this browser">remove</a>` : '') + '</span></div>';
  const mine = TH.list.filter(t => !t.builtin && t.from !== 'draft');
  const r = document.getElementById('rule');
  r.innerHTML = `<div class="row" style="justify-content:space-between"><b>Themes</b><button class="btn" data-close-rule>Close</button></div>${msg}
    <p class="small">Click a theme to use it, or press <kbd>T</kbd> to step through them. The character sheet stays paper in every theme.</p>
    <div class="thlist">${TH.list.filter(t => t.builtin).map(row).join('')}</div>
    <h3>Your themes</h3>${mine.length ? `<div class="thlist">${mine.map(row).join('')}</div>` : '<p class="small mut">None yet. Make one, or load a theme file someone sent you.</p>'}
    <p class="row"><button class="btn pri" data-act="thMake">Make a theme</button> <label class="btn">Load theme file…<input type="file" data-act-file="theme" accept=".json,application/json" multiple hidden></label></p>
    <p class="small">You can also drag a theme file onto the page.${FOLDER_OK ? ' Theme files in your homebrew folder (Homebrew tab) load by themselves every time the builder opens.' : ''}</p>`;
  r.classList.add('on'); document.getElementById('side').scrollTop = 0;
}
document.addEventListener('click', e => {
  const t = e.target.closest('[data-act]'); if (!t || !/^th(Use|Edit|File|Del|Make)$/.test(t.dataset.act)) return;
  e.preventDefault(); e.stopPropagation(); const a = t.dataset.act, th = TH.byKey.get(t.dataset.k);
  if (a === 'thUse') { setTheme(t.dataset.k); themePanel(); }
  else if (a === 'thMake') themeMaker(thCurrent(), true);
  else if (a === 'thEdit' && th) themeMaker(th.key, th.builtin);
  else if (a === 'thFile' && th) { const f = thDownload(th); themePanel(`<div class="issue ok">Saved <b>${esc(f)}</b> to your downloads. To share it, send the file: your friend drops it on their builder (or uses Load theme file).</div>`); }
  else if (a === 'thDel' && th) thRemove(th.id);
}, true);
document.addEventListener('change', e => {
  if (e.target.dataset?.actFile !== 'theme') return;
  const files = [...e.target.files]; e.target.value = '';
  Promise.all(files.map(f => f.text().then(s => { try { return thTakeFile(JSON.parse(s), f.name, files.length > 1) ? null : f.name + ': not a theme file'; } catch (err) { return f.name + ': ' + err.message; } })))
    .then(bad => { bad = bad.filter(Boolean); if (files.length > 1 || bad.length) themePanel((files.length - bad.length ? `<div class="issue ok">${files.length - bad.length} theme file(s) added.</div>` : '') + (bad.length ? `<div class="issue bad">${bad.map(esc).join('<br>')}</div>` : '')); });
});

(() => {
  thRefresh();
  const s = document.getElementById('themeSel');
  if (s) s.onchange = () => { if (s.value === '__more') { s.value = thCurrent(); themePanel(); } else setTheme(s.value); s.blur(); };
  setTheme(PREFS.theme || THEMES[0][0]);
})();
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.target.isContentEditable || e.ctrlKey || e.metaKey || e.altKey || (e.key !== 't' && e.key !== 'T')) return;
  if (document.querySelector('#rule.on .thmaker')) return; // the maker's preview is showing: T would leave it
  const keys = TH.list.filter(t => t.from !== 'draft').map(t => t.key), i = keys.indexOf(thCurrent()); setTheme(keys[(i + 1) % keys.length]);
  if (document.querySelector('#rule.on .thlist')) themePanel();
});
