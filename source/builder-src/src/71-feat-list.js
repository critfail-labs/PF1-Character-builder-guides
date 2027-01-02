/* ---------- Feats tab on a narrow screen: a list of feats ----------
   Up to 800 px the table of feat slots (VIEWS.feats, 70-views.js) has no room and the rules panel would cover it. There each slot is one
   line of a list: the feat, where it comes from, its rating, and only what needs a look (a prerequisite not met, a choice still open).
   A tap on the line opens it: what the feat does, then everything that can be changed. One line is open at a time.
   Both layouts are drawn from the same featRow(s), and share the feat box, the choices and the free feats' switch.
   FL.open  key of the open slot; page state, not part of the character. */
const FL = { open: null };
const FEATS_NARROW = matchMedia('(max-width:800px)');
FEATS_NARROW.addEventListener('change', () => { if (tab === 'feats' && PREFS.mode !== 'play') render(); });

/** What both layouts show of a slot. n: its feat, f: the record, ck: checkFeat(), path: where the name is kept, asks: the choices it still needs or offers (HTML). */
function featRow(s) {
  const n = s.bonus != null ? C.bonusFeats[s.bonus].n : (!s.eitrFree && C.feats[s.key]) || s.fixed; // granted feats (s.fixed) show their name
  const f = findFeat(n), path = s.bonus != null ? `bonusFeats.${s.bonus}.n` : 'feats.' + s.key;
  return { s, n, f, path, ck: n ? checkFeat(n, s.lvl, s) : null, eitr: C.eitr && n && EITR() && EITR().note(f ? f.n : n), asks: weaponFeatBox(s, n, path) + featPickBox(s, n, path) };
}
const featStatus = ck => !ck ? '' : ck.bad.length ? `<span class="bad">✗ ${ck.bad.map(esc).join('; ')}</span>` : ck.check.length ? `<span class="warn">? ${ck.check.map(esc).join('; ')}</span>` : '<span class="ok">✓ met</span>';
const featFxInput = (n, extra = '') => `<input data-p="featFx.${esc(n)}" value="${esc((C.featFx || {})[n] ?? '')}" placeholder="${esc(featEffect(n, ranksIn) || '—')}" ${extra}>`;

/* ---- the feats everyone has for free with The Elephant in the Room (PREFS.eitrFree: shown; kept in this browser) ---- */
/** The line that stands for them, with the switch. They count the same whether they are shown or not. */
function eitrFreeSwitch(slots) {
  const n = slots.filter(s => s.eitrFree).length; if (!n) return '';
  return `<div class="eitrfree"><span><span class="pill p-3p">EitR</span> ${n} free feat${n > 1 ? 's' : ''} from The Elephant in the Room</span><button class="btn" data-act="eitrFree" aria-pressed="${!!PREFS.eitrFree}">${PREFS.eitrFree ? 'Hide' : 'Show'}</button></div>`;
}
const featSlotsShown = slots => PREFS.eitrFree ? slots : slots.filter(s => !s.eitrFree);

/* ---- the list ---- */
/** Where a slot comes from, short: "Level 3", "Druid 4 bonus feat · level 4", "Bought for 2,000 gp · level 7". */
function featFrom(s) {
  if (/^c\d+$/.test(s.key)) return `Level ${s.lvl}`;
  const b = s.bonus != null ? C.bonusFeats[s.bonus] : null, own = b && b.why && b.why !== 'Bonus feat' ? b.why : '';
  const why = !b ? s.why.replace(/^Elephant in the Room: free \((.*)\)$/, 'Free with Elephant in the Room: $1') : b.bought ? `Bought for ${gp(boughtPrice(s.bonus))}${own ? ', ' + own : ''}` : own ? `Bonus feat: ${own}` : 'Bonus feat';
  return `${esc(why)} · level ${s.lvl}`;
}
/** What the feat does: its own text without the source line; the whole rule with rating, FAQ and link is a tap away. */
function featSays(n, f) {
  if (!f) return `<p class="flsay">${esc((C.featDesc || {})[n] || 'A feat of your own. Say below what it does.')}</p>`;
  return `<div class="flsay">${esc(ownFeatText(f).split(/\n(?=Q: |FAQ)/)[0].replace(/^Source [^\n]*\n+/, '').trim())}</div><p>${ruleLink('feat', n, 'Full rule, rating and link')} ${tagPills(f)}</p>`;
}
function featLineEdit({ s, n, f, path, ck, eitr }) {
  const free = s.eitrFree, field = (name, html) => `<label><span>${name}</span>${html}</label>`, b = s.bonus != null ? C.bonusFeats[s.bonus] : null;
  const others = movableSlot(s) ? featSlots().filter(x => movableSlot(x) && x.key !== s.key) : [];
  return `<div class="invedit">${featSays(n, f)}${eitr ? `<p class="small">${EITR_PILL} ${esc(eitr)}</p>` : ''}<p class="small">Prerequisites: ${featStatus(ck)}</p>
    ${free ? '' : `<div class="flbox"><span>Change the feat</span>${featBox(s, n, path)}</div>${customFeatBox(n)}`}
    <div class="invlong">${b ? field('Where it came from', `<input data-p="bonusFeats.${s.bonus}.why" value="${esc(b.why === 'Bonus feat' ? '' : b.why || '')}" placeholder="archetype, item, GM…">`) + field('Level', inp(`bonusFeats.${s.bonus}.lvl`, 'number', 'min="1"')) : ''}${field('Effect used in numbers', featFxInput(n))}${others.length ? field('Move to another slot (the two swap)', `<select data-flmove="${esc(s.key)}"><option value="">Stay here</option>${others.map(x => `<option value="${esc(x.key)}">Level ${x.lvl}: ${esc(slotFeat(x) || 'empty')}</option>`).join('')}</select>`) : ''}</div>
    <div class="row"><button class="btn pri" data-act="flOpen" data-k="${esc(s.key)}">Done</button>${s.bonus == null && !s.fixed ? `<button class="btn" data-act="fbSlot" data-k="${esc(s.key)}">Best feats for this slot</button>` : ''}${b ? `<button class="btn" data-del="bonusFeats" data-i="${s.bonus}">Remove slot</button>` : ''}${movableSlot(s) ? `<button class="btn" data-act="clrFeat" data-k="${esc(s.key)}">Clear</button>` : ''}</div></div>`;
}
/** Is a choice of this feat still open? Then its line shows it without being opened. */
const featAsks = ({ n, asks }) => { const sp = featPickSpec(n); return /class="issue/.test(asks) || (!!sp && featChosen(n, sp).length < sp.n); };
function featLine(s, target) {
  const row = featRow(s), { n, ck, asks } = row, open = !!n && FL.open === s.key, at = `data-fbox="${esc(s.key)}"`, from = `${featFrom(s)}${s.allow ? ` · ${esc(s.allow.txt)}` : ''}`;
  if (!n) return `<li class="inv flempty${target ? ' target' : ''}" ${at}><div class="small mut">${from}</div><div class="flpick">${featBox(s, n, row.path)}${s.bonus == null ? `<button class="btn" data-act="fbSlot" data-k="${esc(s.key)}">Best feats</button>` : `<button class="btn x" data-del="bonusFeats" data-i="${s.bonus}" aria-label="Remove this bonus feat slot">×</button>`}</div></li>`;
  const look = ck.bad.length || ck.check.length ? `<div class="small flook">${featStatus(ck)}</div>` : '';
  return `<li class="inv${open ? ' open' : ''}" ${at}><div class="invrow"><button class="invname" data-act="flOpen" data-k="${esc(s.key)}" aria-expanded="${open}"><b>${esc(n)}</b><span class="small mut">${from}</span></button>${fitTag('feat', n)}${sq(rating('feat', n))}</div>${look && !open ? look : ''}${asks && (open || featAsks(row)) ? `<div class="flasks">${asks}</div>` : ''}${open ? featLineEdit(row) : ''}</li>`;
}
/** The slots by level; the free feats at the end, under their switch. */
function featList(slots, target) {
  const lines = l => l.map(s => featLine(s, !!target && target.key === s.key)).join(''), free = slots.filter(s => s.eitrFree);
  return `<ul class="invlist flist">${lines(slots.filter(s => !s.eitrFree))}</ul>${eitrFreeSwitch(slots)}${PREFS.eitrFree && free.length ? `<ul class="invlist flist">${lines(free)}</ul>` : ''}`;
}
/** Opens the line that has the control a reminder points to (as gearReveal does on the Gear tab), and returns the control. */
function featReveal(sel) {
  if (tab === 'feats' && gemsOn()) return gemReveal(sel);
  if (tab !== 'feats' || !FEATS_NARROW.matches) return null; const box = document.createElement('template');
  const s = featSlots().find(s => { const row = featRow(s); if (!row.n) return false; box.innerHTML = featLineEdit(row); return box.content.querySelector(sel); }); if (!s) return null;
  FL.open = s.key; render(); return document.querySelector(sel);
}
document.addEventListener('change', e => { const k = e.target.dataset && e.target.dataset.flmove; if (k && e.target.value) { const to = e.target.value; if (swapFeatSlots(k, to)) { FL.open = to; render(); } } });
