/* ---------- themes ----------
   The look is a set of CSS variables per theme (template.html, "themes"). The choice is kept in PREFS (this browser),
   picked from the header menu or cycled with the T key. The character sheet keeps its paper look in every theme. */
const THEMES = [['tavern', 'Tavern'], ['night', 'Night'], ['arcane', 'Arcane'], ['parchment', 'Parchment'], ['classic', 'Classic']];
function setTheme(k) {
  if (!THEMES.some(t => t[0] === k)) k = THEMES[0][0];
  document.documentElement.dataset.theme = k; PREFS.theme = k; savePrefs();
  const s = document.getElementById('themeSel'); if (s) s.value = k;
}
(() => {
  const s = document.getElementById('themeSel');
  if (s) { s.innerHTML = THEMES.map(([k, n]) => `<option value="${k}">${n}</option>`).join(''); s.onchange = () => { setTheme(s.value); s.blur(); }; }
  setTheme(PREFS.theme || THEMES[0][0]);
})();
document.addEventListener('keydown', e => {
  if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.ctrlKey || e.metaKey || e.altKey || (e.key !== 't' && e.key !== 'T')) return;
  const i = THEMES.findIndex(t => t[0] === document.documentElement.dataset.theme); setTheme(THEMES[(i + 1) % THEMES.length][0]);
});
