/* ---------- Search everything ----------
   Ctrl+K (or the header search button) opens one search box over the whole builder:
   - Your character: feats, traits, spells, gear, skills and class choices already on it (Enter goes to that tab).
   - Go to: every tab and the main actions (Level up, Quick build, Compare, Play mode, One-page summary...).
   - Rules: every feat, spell, trait, archetype, magic item, equipment and rule by name (Enter shows its text and
     goes to the tab where it is picked).
   Typing filters as you go; Up/Down move, Enter opens, Esc closes. Matches at the start of a word come first. */
const SR = { q: '', hi: 0, rows: [] };
const SR_ACTIONS = () => [
  ['Level up', () => levelUp()], ['Quick build', () => qbShow()], ['Compare with another character', () => cmpShow()],
  ['Play mode', () => setMode('play')], ['Build mode', () => setMode('build')], ['One-page summary', () => onePageShow()],
  ['Frustration notes', () => frusShow()], ['Character sheet', () => setSheet(true)], ['Save', () => saveChar()], ['Open a saved character', () => openPanel(true)],
  ['Send to Roll20', () => roll20Button()], ['Print sheet', () => printSheet()],
];
function srIndex() {
  if (SR.base && SR.baseKey === USED) return SR.base;
  const out = [];
  const add = (kind, n, tabKey, show) => out.push({ kind, n, l: lc(n), tab: tabKey, show });
  for (const f of D.feats) add('Feat', f.n, 'feats', () => showRule(featRuleHtml(f.n)));
  for (const s of D.spells) add('Spell', s.n, 'spells', () => showRule(ruleHtml(s, 'spell')));
  for (const t of D.traits) add('Trait', t.n, 'traits', () => showRule(ruleHtml(t, 'trait')));
  for (const a of D.archetypes) add('Archetype (' + a.cls + ')', a.n, 'class', () => showRule(ruleHtml(a, 'archetype')));
  for (const i of D.items) add('Magic item', i.n, 'gear', () => showRule(ruleHtml(i)));
  for (const e of D.equipment) add('Equipment', e.n, 'gear', () => showRule(ruleHtml(e)));
  for (const [k, r] of Object.entries(D.rules)) add('Rule', r.n || k, '', () => document.querySelector(`[data-rule="${CSS.escape(k)}"]`)?.click() || showRule(`<h3>${esc(r.n || k)}</h3><pre>${esc(r.t || '')}</pre>`));
  SR.baseKey = USED; return SR.base = out;
}
function srMine() {
  const out = []; const add = (kind, n, tabKey) => out.push({ kind: 'On your character: ' + kind, n, l: lc(n), tab: tabKey, mine: true });
  for (const f of chosenFeats()) add('feat', f.n, 'feats');
  for (const t of C.traits || []) add('trait', t.n, 'traits');
  for (const g of C.gear || []) if (g.item) add('gear', g.item, 'gear');
  for (const [s, list] of Object.entries(C.spells || {})) for (const n of list || []) if (n) add('spell (' + s + ')', n, 'spells');
  for (const [s, list] of Object.entries(C.prepared || {})) for (const n of list || []) if (n) add('spell (' + s + ')', n, 'spells');
  for (const [n, r] of Object.entries(C.skills || {})) if (+r) add('skill, ' + r + ' ranks', n, 'skills');
  for (const p of choicePicks()) add(p.label, p.n, 'class');
  for (const a of C.archetypes || []) add('archetype', a, 'class');
  return out;
}
function srSearch(q) {
  const l = lc(q.trim()); if (!l) return [];
  const score = r => r.l === l ? 0 : r.l.startsWith(l) ? 1 : new RegExp('\\b' + l.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(r.l) ? 2 : r.l.includes(l) ? 3 : 9;
  const tabs = TABS_NOW().map(([k, n]) => ({ kind: 'Go to tab', n, l: lc(n), tab: k, go: true }));
  const acts = SR_ACTIONS().map(([n, f]) => ({ kind: 'Action', n, l: lc(n), act: f }));
  const pick = (list, max) => list.map(r => [score(r), r]).filter(x => x[0] < 9).sort((a, b) => a[0] - b[0] || a[1].n.length - b[1].n.length).slice(0, max).map(x => x[1]);
  return [...pick(srMine(), 8), ...pick([...tabs, ...acts], 6), ...pick(srIndex(), 30)];
}
function srRows() { return SR.rows.map((r, i) => `<div class="sr-row ${i === SR.hi ? 'hi' : ''}" data-sr="${i}"><span class="sr-kind">${esc(r.kind)}</span> ${esc(r.n)}</div>`).join('') || (SR.q ? '<p class="small mut">Nothing found.</p>' : '<p class="small mut">Type a feat, spell, trait, item, tab or action.</p>'); }
function srShow() {
  let el = document.getElementById('srBox');
  if (!el) { el = document.createElement('div'); el.id = 'srBox'; el.className = 'noprint'; el.setAttribute('role', 'dialog'); el.innerHTML = '<input id="srq" placeholder="Search everything (feats, spells, traits, items, tabs, actions)" autocomplete="off"><div id="srList"></div>'; document.body.appendChild(el); }
  el.hidden = false; const q = document.getElementById('srq'); q.value = SR.q; SR.rows = srSearch(SR.q); document.getElementById('srList').innerHTML = srRows(); q.focus(); q.select();
}
function srClose() { const el = document.getElementById('srBox'); if (el) el.hidden = true; }
function srOpen(r) {
  srClose(); if (!r) return;
  if (r.act) return r.act();
  if (PREFS.mode === 'play' && r.tab) setMode('build');
  if (r.tab) { tab = r.tab; location.hash = tab; render(); window.scrollTo(0, 0); }
  if (r.show) r.show();
  else if (r.mine) { const sel = r.tab === 'feats' ? '[data-feat]' : r.tab === 'spells' ? '[data-spell]' : r.tab === 'traits' ? '[data-trait]' : null;
    const el = sel && [...document.querySelectorAll('#view ' + sel)].find(x => lc(x.textContent) === r.l); if (el) { el.scrollIntoView({ block: 'center' }); el.click(); } }
}
document.addEventListener('input', e => { if (e.target.id === 'srq') { SR.q = e.target.value; SR.hi = 0; SR.rows = srSearch(SR.q); document.getElementById('srList').innerHTML = srRows(); } });
document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); srShow(); return; }
  if (e.target.id !== 'srq') return;
  if (e.key === 'Escape') { srClose(); return; }
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); SR.hi = Math.max(0, Math.min(SR.rows.length - 1, SR.hi + (e.key === 'ArrowDown' ? 1 : -1))); document.getElementById('srList').innerHTML = srRows(); document.querySelector('.sr-row.hi')?.scrollIntoView({ block: 'nearest' }); }
  if (e.key === 'Enter') { e.preventDefault(); srOpen(SR.rows[SR.hi]); }
});
document.addEventListener('click', e => {
  const r = e.target.closest('[data-sr]'); if (r) { srOpen(SR.rows[+r.dataset.sr]); return; }
  const box = document.getElementById('srBox'); if (box && !box.hidden && !e.target.closest('#srBox') && !e.target.closest('#bSearch')) srClose();
});
document.getElementById('bSearch').onclick = srShow;

/* More menu (header): closes after a pick or a click elsewhere. Keyboard shortcuts list. */
document.getElementById('bCompare').onclick = () => cmpShow();
document.getElementById('bOnePage').onclick = () => onePageShow();
const KEYS_HELP = [['Ctrl+K', 'Search everything'], ['P', 'Build / Play mode'], ['Q', 'Quick build'], ['L', 'Level up'], ['C', 'Compare characters'], ['O', 'One-page summary'], ['S', 'Character sheet'],
  ['F', 'Frustration note'], ['T', 'Next theme'], ['[ and ]', 'Previous / next tab'], ['/', 'Jump to the search box on the tab'], ['Ctrl+S / Ctrl+O', 'Save / Open'], ['?', 'This list']];
function keysShow() { showRule(`<h3>Keyboard shortcuts</h3><table class="small">${KEYS_HELP.map(([k, t]) => `<tr><td><kbd>${esc(k)}</kbd></td><td>${esc(t)}</td></tr>`).join('')}</table><p class="small mut">Letter keys work when you're not typing in a box.</p>`); }
document.getElementById('bKeys').onclick = keysShow;
document.addEventListener('keydown', e => { if (e.key === '?' && !/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) { e.preventDefault(); keysShow(); } });
document.addEventListener('click', e => { const m = document.getElementById('moreMenu'); if (m && m.open && (!e.target.closest('#moreMenu') || e.target.closest('.menu button'))) m.open = false; });
// Export to VTT menu: Roll20 (87/88-roll20) and Forge / Foundry VTT (98-foundry.js when present).
document.getElementById('bForge').onclick = () => typeof foundryExport === 'function' ? foundryExport() : showRule('<h3>Forge / Foundry VTT</h3><p>The Foundry export is still being built. It will make an actor file you import on The Forge (Foundry\'s MathFinder 1e system), with gestalt, mythic and homebrew included.</p>');
document.addEventListener('click', e => { const m = document.getElementById('vttMenu'); if (m && m.open && (!e.target.closest('#vttMenu') || e.target.closest('.menu button'))) m.open = false; });
