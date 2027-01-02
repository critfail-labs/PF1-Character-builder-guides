/* ---------- the ways around the builder inside Roll20 ----------
   Only in the copy that the Roll20 Helper lays over a sheet (EMBEDDED, 89-roll20-link.js). There the character sheet covers
   the whole window, so one strip stays at the top of every screen: Character sheet, Builder, Hit points & conditions.
   It takes the place of the Build/Play switch in the header and of the floating Sheet button, which the bottom of a
   Roll20 window can hide. body.embedded and --strip in template.html make the room for it. */
const EMBED_VIEWS = [['sheet', 'Character sheet', 'Roll and post from the sheet (S)'], ['build', 'Builder', 'Change the character: class, feats, spells, gear'], ['play', 'Hit points & conditions', 'Hit points, conditions, attack options, dice and uses per day (P)']];
const embedView = () => SHEET.open ? 'sheet' : playing() ? 'play' : 'build';
function goEmbedView(v, draw = true) { if (v !== 'sheet') return setMode(v); if (playing()) setMode('build'); setSheet(true, draw); }
/** Called whenever the sheet opens or closes and when Build or Play is chosen. */
function paintEmbedViews() {
  const el = document.querySelector('#embedViews span'); if (!el) return; const at = embedView();
  el.innerHTML = EMBED_VIEWS.map(([v, name, tip]) => `<button data-view="${v}" class="${v === at ? 'on' : ''}" aria-pressed="${v === at}" title="${esc(tip)}">${esc(name)}</button>`).join('');
}
/** Something on a tab was asked for: the sheet must not stay in front of it. Whoever calls this draws the tab next. */
function uncoverTabs() { if (EMBEDDED && SHEET.open) setSheet(false, false); }
if (EMBEDDED) {
  document.body.classList.add('embedded');
  document.body.insertAdjacentHTML('afterbegin', '<div id="embedViews" class="noprint" role="group" aria-label="What to show"><span></span></div>');
  document.getElementById('embedViews').append(document.getElementById('bLink')); // how the link is doing shows on every screen
  document.body.classList.add('unlinked'); // until a linked character is open (lkPaint): the blank one the page starts with never shows
  document.querySelector('main').insertAdjacentHTML('afterbegin', `<div id="embedNone" class="card"><h2>No character is open here yet</h2><p>This Roll20 sheet isn't linked to the builder, or it couldn't be read. Nothing on it was changed.</p>
    <p><button class="btn pri" data-act="lkStart">Read this sheet</button></p><p class="small mut">"Roll20 sheet" at the top shows the normal one. If you link this sheet in the builder's own tab, the character opens here by itself.</p></div>`);
  document.getElementById('embedViews').addEventListener('click', e => { const b = e.target.closest('[data-view]'); if (b) goEmbedView(b.dataset.view); });
}
