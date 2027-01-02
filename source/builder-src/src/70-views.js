/* ---------- UI ---------- */
const BASE_TABS = [['start', 'Start'], ['race', 'Race'], ['abil', 'Abilities'], ['class', 'Class & levels'], ['skills', 'Skills'], ['feats', 'Feats'], ['traits', 'Traits'], ['spells', 'Spells'], ['gear', 'Gear & wealth'], ['homebrew', 'Homebrew'], ['rulings', 'Rulings'], ['story', 'Story']];
const TABS_NOW = () => {
  const t = BASE_TABS.filter(x => x[0] !== 'spells' || casterInfo() || daySpellOn());
  for (const [r] of CRS()) for (const [k, n, after] of (r.tabs || [])) if (!t.some(x => x[0] === k)) t.splice(t.findIndex(x => x[0] === after) + 1, 0, [k, n]);
  if (C.mythic && C.mythic.on && !t.some(x => x[0] === 'mythic')) t.splice(t.findIndex(x => x[0] === 'class') + 1, 0, ['mythic', 'Mythic']); // 99-mythic.js
  if (soulTab()) t.splice(t.findIndex(x => x[0] === 'class') + 1, 0, ['soulkind', 'SoulKind']); // 74-soul-view.js
  // Companion tab: animal companion or mount (75-druid-view.js), and the Leadership cohort (77-cohort.js)
  const coh = cohortTab();
  if ((compLevel() || coh) && !t.some(x => x[0] === 'bond')) t.splice(t.findIndex(x => x[0] === 'class') + 1, 0, ['bond', compLevel() ? (coh ? 'Companion & cohort' : 'Companion') : 'Cohort']);
  return t;
};
let tab = location.hash.slice(1) || 'start';
const AFTER_RENDER = []; // functions called with R at the end of every render
let R = null;
/* On a narrow window the tabs are one strip that slides sideways: after a redraw, put the open tab back in the middle. */
function keepTabInView() {
  const strip = document.getElementById('tabs'), on = strip.querySelector('button.on');
  if (on && strip.scrollWidth > strip.clientWidth) strip.scrollLeft = on.offsetLeft - strip.offsetLeft - (strip.clientWidth - on.offsetWidth) / 2;
}
/** Works everything out again and draws it. render() (86-safe-steps.js) is the one to call: it calls this, and steps back when a rule fails. */
function renderNow() {
  ensureLevels(); useClass(C.cls, C.guide);
  const news = profileSync(); // what the character's profile has that it doesn't yet (58-character-profiles.js)
  R = noting(calc); splitOldSlots(R); const text = save(); profileTell(news); inFrame(paint);
  for (const f of AFTER_RENDER) f(R); // side panels that follow the character (level up, play mode, ...)
  STEP.good = text; keepTexts();
}
/** Draws the header, the tabs, the open tab and the sheet for R. Inside Roll20 the sheet covers the rest, which then waits until
    the sheet is closed (setSheet). */
let VIEW_OWED = false;
function paint() {
  VIEW_OWED = EMBEDDED && SHEET.open; if (VIEW_OWED) return atTable(drawSheet);
  const O = noting(() => openItems(R)); const openCount = O.filter(o => !o.done).length;
  const TABS = TABS_NOW(); if (!TABS.some(t => t[0] === tab)) tab = 'start';
  const todos = noting(() => stepTodos(R, O));
  if (PREFS.mode === 'play') { // play mode (94-play.js): one Play screen, no build tabs
    document.getElementById('tabs').innerHTML = `<span class="playnote">Play mode: hit points, rolls and uses for the table. Switch to <button class="btn small" data-playmode="build">Build</button> to change the character.</span>`;
  } else document.getElementById('tabs').innerHTML = TABS.map(([k, n]) => `<button data-tab="${k}" class="${k === tab ? 'on' : ''}">${n}${k === 'rulings' && openCount ? `<span class="dot">${openCount}</span>` : tabBadge(k, todos)}</button>`).join('');
  if (STARTING) requestAnimationFrame(keepTabInView); else keepTabInView(); // measuring at the start costs a layout of its own
  document.getElementById('hsum').innerHTML = noting(() => atTable(R => `<span>${esc(C.name)}</span><span>${esc(classSummary())}</span><span>HP <b>${R.hp.main}</b></span><span>AC <b>${R.ac.total}</b></span><span>F/R/W <b>${sgn(R.save.fort.total)}/${sgn(R.save.ref.total)}/${sgn(R.save.will.total)}</b></span><span>Init <b>${sgn(R.init.total)}</b></span>` + (R.atTable ? `<span class="pill p-check" title="${esc(bfActive().map(e => e.n).join(', '))}">${bfActive().length} ON</span>` : ''))) + (C.gambit ? '<span class="pill p-house">GAMBIT</span>' : '') + (C.eitr ? '<span class="pill p-3p">EitR ON</span>' : '');
  const v = document.getElementById('view');
  const place = holdPlace(v); // 65-keep-place.js
  const draw = () => PREFS.mode === 'play' ? VIEWS.play(R) : (tab === 'start' ? campaignCard() : '') + stepCard(R, O, todos) + (VIEWS[tab] || VIEWS.start)(R, O);
  v.innerHTML = tab === 'start' || PREFS.mode === 'play' ? noting(draw) : draw();
  foldHints(v); stackTables(v); place(); restorePickerFocus(); paintTokens(v); // token canvases (Story tab, 74-story.js)
  if (FB.refocus) { FB.refocus = false; const q = document.getElementById('fbq'); if (q) { q.focus({ preventScroll: true }); document.getElementById('featBrowser').scrollIntoView({ block: 'nearest' }); } }
  atTable(drawSheet); // the sheet shows the numbers at the table: buffs, conditions and options that are on (38-table-effects.js)
}
/* Phones: a table with a heading row stands as one block per row, each cell with its column's heading before it, so nothing
   is cut off or squeezed (template.html, max-width:600px). A table that reads better whole and slides sideways has the class
   "slide"; "picks", "rated" and "fb" tables have a block layout of their own. */
const NARROW = matchMedia('(max-width:600px)');
function stackTables(view) {
  if (!NARROW.matches) return;
  for (const t of view.querySelectorAll('table:not(.slide):not(.picks):not(.rated):not(.fb)')) {
    const head = t.rows[0] && [...t.rows[0].cells]; if (!head || head.length < 3 || !head.every(c => c.tagName === 'TH') || head.some(c => c.colSpan > 1)) continue;
    t.classList.add('stack'); const names = head.map(c => c.textContent.trim());
    for (const r of [...t.rows].slice(1)) if (r.cells.length === names.length) for (const [i, c] of [...r.cells].entries()) {
      if (names[i] && (i || /^\d+$/.test(c.textContent.trim()))) c.dataset.l = names[i]; // the first cell is the row's name, or a number that needs its heading
      if (!i || c.querySelector('details') || (!c.querySelector('input,select') && c.textContent.length > 28)) c.classList.add('whole');
    }
  }
}
NARROW.addEventListener('change', () => stackTables(document.getElementById('view'))); // the classes do nothing on a wide screen
function set(path, val) { const ks = path.split('.'); let o = C; for (let i = 0; i < ks.length - 1; i++) { if (o[ks[i]] == null) o[ks[i]] = {}; o = o[ks[i]]; } o[ks[ks.length - 1]] = val; }
function get(path) { return path.split('.').reduce((o, k) => o == null ? o : o[k], C); }
const inp = (path, type = 'text', extra = '') => { const v = get(path); return type === 'checkbox' ? `<input type="checkbox" data-p="${esc(path)}" ${v ? 'checked' : ''} ${extra}>` : `<input type="${type}" data-p="${esc(path)}" value="${esc(v ?? '')}" ${extra}>`; };
const sel = (path, opts, extra = '') => { const v = get(path); if (v != null && v !== '' && !opts.some(o => String(Array.isArray(o) ? o[0] : o) === String(v))) opts = [...opts, v]; return `<select data-p="${esc(path)}" ${extra}>${opts.map(o => { const [val, lab] = Array.isArray(o) ? o : [o, o]; return `<option value="${esc(val)}" ${String(val) === String(v ?? '') ? 'selected' : ''}>${esc(lab)}</option>`; }).join('')}</select>`; };
/* A long list that stands on the page many times (a class for each of 20 levels: 2,000 lines to lay out): only the line that is chosen is
   written, and the rest comes when the pointer or the keyboard reaches the list. */
const LATE_OPTS = {}; // path -> its lines, as for sel
const lateSel = (path, opts, extra = '') => { LATE_OPTS[path] = opts; const v = String(get(path) ?? ''); return sel(path, opts.filter(o => String(o[0]) === v), extra + ' data-late'); };
function fillLate(e) {
  const s = e.target.closest && e.target.closest('select[data-late]'); if (!s) return; s.removeAttribute('data-late');
  const box = document.createElement('div'); box.innerHTML = sel(s.dataset.p, LATE_OPTS[s.dataset.p]); s.replaceChildren(...box.firstChild.children);
}
for (const ev of ['pointerover', 'pointerdown', 'focusin']) document.addEventListener(ev, fillLate, true);
function showRule(html) { const r = document.getElementById('rule'); r.innerHTML = `<div class="row" style="justify-content:space-between"><b>Rule</b><button class="btn" data-close-rule>Close</button></div>` + html; r.classList.add('on'); document.getElementById('side').scrollTop = 0; }
/** Rule text as written, with an official FAQ under it in its own box. */
function ruleText(text) { const parts = text.split(/\n(?=Q: |FAQ)/); return `<pre>${esc(parts[0])}</pre>` + (parts.length > 1 ? `<div class="faqbox"><b>Official FAQ</b><pre>${esc(parts.slice(1).join('\n'))}</pre></div>` : ''); }
function ruleHtml(rec, kind) {
  if (!rec) return '<p>Not in reference files.</p>';
  const u = url(rec); const r = kind ? rating(kind, rec.n) : null;
  let h = `<h3>${esc(rec.n)} ${tagPills(rec)}</h3><div class="small mut">${esc(books(rec.src))}${rec.cite ? ' · ' + esc([].concat(rec.cite).flat().join(' ')) : ''}</div>`;
  if (r) h += `<div class="issue ok">${sq(r)} <b>${ratingWords(r)}</b> ${esc(r.note || '')} ${r.page ? gLink(r.page, null, r.g) : ''}</div>`;
  h += tierBox(rec);
  if (rec.pre) h += `<p><b>Prerequisites:</b> ${esc(rec.pre)}</p>`;
  if (rec.sch) h += `<p class="small">${esc(rec.sch)}${rec.sub ? ' (' + esc(rec.sub) + ')' : ''}${rec.desc ? ' [' + esc(rec.desc) + ']' : ''}; ${rec.lv ? Object.entries(rec.lv).map(([k, v]) => esc(k) + ' ' + v).join(', ') : 'bard ' + rec.l}; ${esc(rec.ct || '')}; ${esc(rec.rng || '')}; ${esc(rec.tgt || rec.area || rec.eff || '')}; ${esc(rec.dur || '')}; save ${esc(rec.save || '—')}; SR ${esc(rec.sr || '—')}</p>`;
  if (rec.repl) h += `<p class="small"><b>Replaces:</b> ${esc((rec.repl || []).join(', ') || '— (not parsed: read the text)')}${rec.mod ? '<br><b>Modifies:</b> ' + esc(rec.mod.join(', ')) : ''}</p>`;
  if (rec.text) h += ruleText(rec.text);
  else if (rec.t) h += `<pre>${esc(rec.t)}</pre>`;
  else h += '<p class="mut small">Full text isn\'t bundled in this page. Open it on Archives of Nethys.</p>';
  if (u) h += `<p><a href="${esc(u)}" target="_blank" rel="noopener">Archives of Nethys ↗</a></p>`;
  return h;
}
const ruleLink = (kind, n, txt) => `<a class="rl" data-${kind}="${esc(n)}">${esc(txt || n)}</a>`;
/** A spell by the name a character or a rule writes, linked to its description when the reference files have it. */
const spellLink = n => { const { sp, base, tag } = spellParts(n); return sp ? ruleLink('spell', base, base + tag) : esc(n); };

const VIEWS = {};
/* Start tab. Class buttons switch class in one click. "Start from a guide" lists the guides' full sample builds
   (Load) and build paths (Quick start: a skeleton with race, scores, archetype, class choices and feats filled
   in). The list shows the current class; the search box filters it as you type (no re-render). */
let TPL_ALL = false;
function tplRows() {
  const listed = classBuildsShown(C.cls), rows = listed ? classBuildRows(C.cls) : []; // 53-class-builds.js
  rows.push(...(TPL_ALL ? READY_BUILDS : readyFor(C.cls).filter(r => !listed || !classList(C.cls).some(b => b.n === r.n))).map(readyRow)); // 51-ready-builds.js
  const paths = []; // [stars, row]: the guides' own plans were never tested, so the best rated come first
  D.guide_list.forEach((g, gIdx) => {
    const gcls = (g.classes || []).find(c => D.classes[c]); if (!gcls || !classOffered(gcls)) return;
    // prestige guides: their build paths show under each base class the path uses (entry routes for that class)
    const pre = g.kind === 'prestige'; const usesMe = p => Array.isArray(p.classes) && p.classes.some(x => x[0] === C.cls);
    if (!TPL_ALL && !pre && !(g.classes || []).includes(C.cls)) return;
    const gi = (D.guides[gcls] || []).indexOf(g); const mine = (g.classes || []).includes(C.cls);
    const cls = b => Array.isArray(b.classes) ? b.classes.map(x => x[0] + ' ' + x[1]).join(' / ') : gcls;
    (g.builds || []).forEach((b, i) => { if (b.summary_only || pre) return; rows.push(`<tr data-q="${esc(lc(b.name + ' ' + cls(b) + ' ' + g.title))}"><td><button class="btn ${mine ? 'pri' : ''}" data-act="tpl" data-cls="${esc(gcls)}" data-g="${gi}" data-i="${i}">Load</button></td><td><b>${esc(b.name)}</b><div class="small mut">${esc(cls(b))} · full stat block, checked against the guide's numbers</div></td><td class="n">${b.level}</td><td class="small">${gLink(b.page, g.title.replace(/ \(MF1\)$/, '') + ' p.' + b.page, g)}</td></tr>`); });
    (g.build_paths || []).forEach((p, i) => (TPL_ALL || (pre ? usesMe(p) : !listed)) && paths.push([+p.rating || 0, `<tr data-q="${esc(lc(p.name + ' ' + (p.tags || []).join(' ') + ' ' + cls(p) + ' ' + p.pitch))}"><td><button class="btn" data-act="path" data-g="${gIdx}" data-i="${i}" title="Fills race, scores, archetype, class choices and feats from the build path">Quick start</button></td><td>${p.rating ? sq({ rating: p.rating, note: '' }) : ''}<b>${esc(p.name)}</b><div class="small mut">${esc(cls(p))} · ${esc(p.pitch || '')}</div></td><td class="n">1–20</td><td class="small">${buildGuideBtn({ g, bp: p })} ${gLink(p.page, g.title.replace(/ \(MF1\)$/, '') + ' p.' + p.page, g)}</td></tr>`]));
  });
  return rows.concat(paths.sort((a, b) => b[0] - a[0]).map(x => x[1])).join('');
}
// Prestige guides with an entry route from this class, and the mythic guides (links only: no mythic tiers in the builder yet)
function otherGuides() {
  const pre = D.guide_list.filter(g => g.kind === 'prestige' && (g.build_paths || []).some(p => Array.isArray(p.classes) && p.classes.some(x => x[0] === C.cls)));
  const link = g => `<a href="${encodeURI(guidePdf(g))}" target="_blank">${esc(g.title.replace(/ Guide \(MF1\)$| \(MF1\)$/, ''))}</a>`;
  return (pre.length ? `<details><summary>Prestige classes with a route from ${esc(lc(C.cls))} (${pre.length})</summary><p class="small">${pre.map(link).join(' · ')}</p><p class="small mut">Their build paths are in the list on the left: Quick start fills the whole route.</p></details>` : '')
    + ((D.mythic_guides || []).length ? `<details><summary>Mythic guides (${D.mythic_guides.length})</summary><p class="small">${D.mythic_guides.map(link).join(' · ')}</p><p class="small mut">The builder doesn't track mythic tiers yet.</p></details>` : '');
}
function filterRows(table, q) { const l = lc(q); for (const tr of document.querySelectorAll(table + ' tr[data-q]')) tr.hidden = !!l && !l.split(/\s+/).every(w => tr.dataset.q.includes(w)); }
/** Its rows come with the play styles the first time (countStyles, 52-play-styles.js). */
const tplTable = () => `<tr><th></th><th>Build</th><th class="n">Lvl</th><th>Guide</th></tr>${PSTYLE.counted ? unnoted(tplRows) || '<tr><td colspan="4" class="mut">No guide for this class yet.</td></tr>' : '<tr><td colspan="4" class="mut">Looking up the tested builds…</td></tr>'}`;
const filterTpl = q => filterRows('#tplTable', q);
function eitrCard() {
  const e = G.eitr || G.elephant_in_the_room; if (!e) return '';
  const dep = (e.dependent_keys || e.dependent || []).map(String); const by = {};
  for (const k of dep) { const i = k.indexOf(':'); const kind = i > 0 ? k.slice(0, i) : 'other'; (by[kind] = by[kind] || []).push(i > 0 ? k.slice(i + 1) : k); }
  return section({ id: 'eitrGuide', name: 'The Elephant in the Room in this guide', pill: '<span class="pill p-3p">THIRD-PARTY</span>', now: `${C.eitr ? '<span class="ok">ON</span>' : 'Off'}${dep.length ? ` · ${dep.length} option${dep.length > 1 ? 's' : ''} depend on it` : ''}`,
   body: `<p class="small">${esc(e.source || '')}. ${gLink(e.depends_page || e.page, 'Guide chapter')}. Turn it on under Campaign settings, House rules. While it is on, ratings that change show <b class="eitr-tag">EitR</b> on their squares and feats show their EitR note; official rules text never changes.</p>
   ${dep.length ? `<h3>What depends on it</h3><div class="small">${Object.entries(by).map(([k, ns]) => `<p><b>${esc(k)}</b>: ${ns.map(esc).join(', ')}</p>`).join('')}</div>` : ''}` });
}
/* Campaign settings: first on the Start tab, above the steps, because they decide what every later list shows. They
   belong to the table, not to one character: newCharacter() and both ways to load a preset keep them (keepHouseRules).
   Four drop-downs, one per kind of setting; shut, each names what is on. A new setting goes into the one it belongs to. */
function campaignCard() {
  return `<div class="card" id="campaign"><h2>Campaign settings <span class="small mut">Open a line and tick what your table uses. Kept for new characters.</span></h2>
   <div class="setcols"><div>${houseRulesCard()}${optionalRulesCard()}</div><div>${listRulesCard()}${techCard()}</div></div></div>`;
}
function houseRulesCard() {
  const packs = HBP.packs.length, tab = (id, t) => `<a href="#" data-tab="${id}">${t}</a>`, who = C.gambit && profileOf();
  const packsLink = tab('homebrew', `Homebrew tab (${packs} pack${packs === 1 ? '' : 's'})`);
  const on = [C.gambit && `Gambit${who ? ` (${esc(who.name)})` : ''}`, C.eitr && 'The Elephant in the Room', C.thirdParty && 'Third-party material'].filter(Boolean);
  return settingFold({ id: 'houseRules', on: on.length, name: 'House rules and other publishers', now: on.join(', ') || 'None on', body:
    settingRow({ id: 'gambit', on: C.gambit, box: inp('gambit', 'checkbox', TICK), name: 'Gambit house rules', pill: '<span class="pill p-house">HOUSE RULE</span>', short: 'The house rules of the Gambit table.',
     help: `Background skills, an extra spell known per level (spontaneous casters), any favored class bonus, hero points and SoulKinds. Open Gambit questions show on the Rulings tab. House items and packs are on the ${packsLink}.`,
     more: C.gambit ? `${profileCard()}<div class="setlinks">${tab('soulkind', 'SoulKind tab')}${packsLink}</div>` : '' })
    + settingRow({ id: 'eitr', on: C.eitr, box: inp('eitr', 'checkbox', TICK), name: 'The Elephant in the Room', pill: '<span class="pill p-3p">THIRD-PARTY</span>', short: 'Fewer feat taxes.',
     help: 'Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse come free, and some feats are merged or changed. It changes the feat list, prerequisites and slots, and the guide ratings that depend on it. Changes show in their own labelled notes, never in official rules text.' })
    + settingRow({ id: 'thirdParty', on: C.thirdParty, box: inp('thirdParty', 'checkbox', TICK), name: 'Third-party material', pill: '<span class="pill p-3p">THIRD-PARTY</span>', short: 'Classes and archetypes from other publishers. Ask your GM first.', help: thirdPartyHint() }) });
}
function listRulesCard() {
  const on = [C.hide35 && '3.5e-era material hidden', plainMode() && 'Plain mode'].filter(Boolean);
  return settingFold({ id: 'listRules', on: on.length, name: 'What the lists show', now: on.join(', ') || 'Everything', body:
    settingRow({ id: 'hide35', on: C.hide35, box: inp('hide35', 'checkbox', TICK), name: 'Hide 3.5e-era material', short: 'Leaves out what was never reprinted in MF1.' })
    + settingRow({ id: 'plain', on: plainMode(), box: `<input type="checkbox" ${TICK} data-plain ${plainMode() ? 'checked' : ''}>`, name: 'Plain mode', short: 'No guide suggestions, for building on your own.',
     help: 'Hides star ratings, the guides\' build paths and pre-made builds, Quick build plans and the "How to decide" advice. Kept in this browser.' }) });
}
/* The class buttons by the kind of book the class is from. A class in no group stands under "More". */
const CLASS_GROUPS = [
  ['Core', ['Barbarian', 'Bard', 'Cleric', 'Druid', 'Fighter', 'Monk', 'Paladin', 'Ranger', 'Rogue', 'Sorcerer', 'Wizard']],
  ['Base', ['Alchemist', 'Antipaladin', 'Cavalier', 'Gunslinger', 'Inquisitor', 'Magus', 'Ninja', 'Oracle', 'Samurai', 'Shifter', 'Summoner', 'Vigilante', 'Witch']],
  ['Hybrid', ['Arcanist', 'Bloodrager', 'Brawler', 'Hunter', 'Investigator', 'Shaman', 'Skald', 'Slayer', 'Swashbuckler', 'Warpriest']],
  ['Occult', ['Kineticist', 'Medium', 'Mesmerist', 'Occultist', 'Psychic', 'Spiritualist']],
  ['Unchained', ['Barbarian (Unchained)', 'Monk (Unchained)', 'Rogue (Unchained)', 'Summoner (Unchained)']],
  ['NPC', ['Adept', 'Aristocrat', 'Commoner', 'Expert', 'Warrior']],
];
function classButtons() {
  const btn = c => `<button class="btn ${c === C.cls ? (plainMode() || styleClass() ? 'pri' : 'mine') : ''} ${techClassState(c) === 'out' ? 'techout' : ''}" ${techClassState(c) === 'out' ? `title="Not in this campaign (${esc(techWhy(TECH_CLASSES[c]))})"` : ''} data-act="cls" data-cls="${esc(c)}"${c === C.cls ? ` aria-pressed="${!!styleClass()}"` : ''}>${esc(c)}</button>`;
  const all = CLASSES.filter(classOffered), placed = new Set(CLASS_GROUPS.flatMap(g => g[1]));
  return [...CLASS_GROUPS.map(([n, l]) => [n, l.filter(c => all.includes(c))]), ['More', all.filter(c => !placed.has(c))]].filter(([, l]) => l.length)
    .map(([n, l]) => `<div class="clsgroup" role="group" aria-label="${n} classes"><span class="clskind">${n}</span><div class="row clsbar">${l.map(btn).join('')}</div></div>`).join('');
}
function characterCard() {
  const tab = (id, t) => `<a href="#" data-tab="${id}">${t}</a>`, plain = plainMode();
  return `<div class="card" id="character"><h2>Character</h2>
   <div class="row"><label>Name ${inp('name', 'text', 'style="width:220px"')}</label><label>Level ${sel('level', Array.from({ length: 20 }, (_, i) => i + 1))}</label><label>Alignment ${inp('alignment', 'text', 'style="width:60px"')}</label>
    <span class="setnum"><label>Wealth ${inp('wealth', 'number')} gp</label>${helpBtn('wealth', 'wealth')}</span><button class="btn" data-act="new">New blank ${esc(lc(C.cls))}</button></div>
   ${helpText('wealth', `The usual amount for the level until you type your own. Largest item: at most half of it. Point buy (now ${esc(C.pbBudget)} points, scores ${esc(C.pbMin)} to ${esc(C.pbMax)} before race) is set on the ${tab('abil', 'Abilities tab')}, and the race point limit of a custom race on the ${tab('race', 'Race tab')}. They start at a common table standard; change them to what your GM uses.`)}
   ${secondClass()}
   ${settingFold({ id: 'classPick', on: true, name: `Class: ${esc(C.cls)}`, now: 'Another class keeps race, abilities, feats and gear.', body: classButtons() })}
   <p class="hint">A class button changes class and keeps race, abilities, feats and gear (class-only picks are cleared; Undo in the header goes back). New blank starts over at the chosen level.${plain ? '' : ' The picked class also filters the play styles below; click it again to see the styles of every class. That changes nothing on your character.'}</p>
   ${C.template ? `<p class="small">${C.template.skeleton ? 'Quick start from' : 'Loaded from'} ${gLink(C.template.page, (C.template.guideTitle || G.title) + ': ' + C.template.build)}.${C.template.skeleton ? ' <span class="warn">Skeleton: race, scores, archetype, class choices and feats were matched by name from the build path. Check the Rulings tab, then add skills, spells and gear.</span>' : ''} Every field is editable.</p>` : ''}
  </div>`;
}
const classBuildsCard = () => section({ id: 'classBuilds', name: `Builds for ${esc(lc(C.cls))}`, now: 'Tested builds and the guide\'s own, ready to play', body: `<p class="secnote small">Build it, Load and Quick start replace the current character.</p>
   <div class="row"><input id="tplq" placeholder="Filter, e.g. archer, grapple, summoner…" style="width:260px" autocomplete="off"><label class="small"><input type="checkbox" data-act="tplAll" ${TPL_ALL ? 'checked' : ''}> every class, every plan</label></div>
   <table id="tplTable">${tplTable()}</table>
   <p class="hint">Load and Quick start replace the current character (Undo in the header) and keep the campaign settings; with The Elephant in the Room on, the feats are fitted to it. Quick start uses the level set above. A newer guide JSON can be added with Import JSON in the header; its builds appear here. Your work saves automatically in this browser; Export JSON keeps a copy file.</p>` });
VIEWS.start = (R) => {
  const gs = D.guides[C.cls] || [];
  const secs = Object.entries(G.sections || {}).map(([k, p]) => `<li>${gLink(p, k)} <span class="mut small">p.${p}</span></li>`).join('');
  const roles = Object.entries(G.ratings).filter(([k]) => k.startsWith('role:')).map(([k, v]) => `<li>${sq(v)}<b>${esc(k.slice(5))}</b>: ${esc(v.note)}</li>`).join('');
  const plans = (G.feat_plans && G.feat_plans.plans) || {};
  if (plainMode()) return `${characterCard()}<div class="card"><h2>Plain mode</h2><p class="small">Guide ratings, build paths, pre-made builds and "How to decide" advice are off. Lists are in alphabetical order. Turn them back on under Campaign settings, What the lists show.</p>${eitrCard()}</div>`;
  return `${characterCard()}<div class="cols"><div><div class="card" id="builds"><h2>Ready-made builds</h2>
  ${planCard(profileOf())}${gestaltBuildsCard()}${classBuildsCard()}${playStyleCard()}
  </div></div><div><div class="card" id="guideCard"><h2>Guide</h2>
  ${section({ id: 'classGuide', name: `Your ${esc(lc(C.cls))} guide`, now: G.guide ? `${esc(G.title)} v${esc(G.version)}` : 'No guide for this class yet: ratings are not shown.', body: `
   ${G.guide ? `<p><a href="${encodeURI(GUIDE_PDF)}" target="_blank"><b>${esc(G.title)} v${esc(G.version)}</b></a> <span class="mut small">(opens the PDF in the ${esc(G.folder || 'Class Guides')} folder next to this page)</span></p>` : ''}
   ${gs.length > 1 ? `<p><label>Guide used for ratings ${sel('guide', gs.map((g, i) => [i, `${g.title} v${g.version}${i === 0 ? ' (bundled)' : ''}`]))}</label></p>` : ''}
   ${secs ? `<details><summary>Sections</summary><ul class="small">${secs}</ul></details>` : ''}
   ${G2 ? `<p class="small">Gestalt: ratings also come from <a href="${encodeURI(guidePdf(G2))}" target="_blank">${esc(G2.title)} v${esc(G2.version)}</a>. Where both guides rate an option, the higher rating counts.</p>` : ''}
   ${roles ? `<h3>Roles the guide rates</h3><ul class="small">${roles}</ul>` : ''}
   ${otherGuides()}
   ${Object.keys(plans).length ? `<h3>Feat plans in the guide</h3>${Object.entries(plans).map(([k, p]) => `<details><summary class="small">${esc(k)}</summary><div class="small">${Object.entries(p).map(([l, fs]) => `${l}: ${[].concat(fs).map(esc).join(', ')}`).join('<br>')}</div></details>`).join('')}` : ''}` })}
  ${settingRow({ id: 'focus', name: 'Build focus', box: '', short: 'Sorts every list.', more: focusSelect(), help: `Feats, spells, traits, archetypes and talents named in this build path show <b class="fit">BUILD</b> and come first; then the guide's 5, 4 and 3-star options; then the rest. Spells whose guide role tags fit the path's roles show <b class="fit role">role</b>.` })}
  ${eitrCard()}</div></div></div>`;
};
document.addEventListener('change', e => { if (e.target.dataset && 'plain' in e.target.dataset) { PREFS.plain = e.target.checked; savePrefs(); document.body.classList.toggle('plain', PREFS.plain); render(); } });
// Gestalt: its line under Variant and optional rules (38-optional-rules.js), and the second class in the Character card
const gestaltRow = () => settingRow({ id: 'gestalt', on: C.gestalt, box: inp('gestalt', 'checkbox', TICK), name: 'Gestalt', pill: '<span class="pill p-house">VARIANT RULE</span>', short: 'For this character. Two classes at every level.',
  help: "Each level you gain both classes' features. BAB, each save and the Hit Die use the better of the two; skill points use the class with more; class skills and proficiencies combine; each class casts its own spells. Feats, traits and ability increases come at the normal levels. Change single levels of either side on the Class tab.",
  more: C.gestalt && !C.cls2 ? '<a href="#" data-focus="[data-p=&quot;cls2&quot;]">Choose the second class</a>' : '' });
const secondClass = () => C.gestalt ? `<p id="secondClass"><label>Second class ${sel('cls2', [['', '— choose —'], ...CLASSES.filter(c => c !== C.cls && classOffered(c)).map(c => [c, c + techClassName(c)])])}</label> <span class="pill p-house">VARIANT RULE</span>${C.cls2 ? '' : ' <b class="warn small">Choose the second class.</b>'}</p>` : '';
VIEWS.abil = (R) => {
  const costs = D.pb_costs; let spent = 0; const bad = [];
  for (const a of ABIL) { const s = +C.pointBuy[a]; if (costs[s] == null) bad.push(a); else spent += costs[s]; if (s < C.pbMin || s > C.pbMax) bad.push(a); }
  const rm = raceMods();
  let h = `<div class="card"><h2>Point buy <span class="${spent > C.pbBudget || bad.length ? 'bad' : spent === C.pbBudget ? 'ok' : 'warn'}">${spent} / ${C.pbBudget}</span> ${ruleLink('rule', 'Generating Ability Scores', 'rule')}</h2>
  <div class="row small"><label>Budget ${inp('pbBudget', 'number')}</label><label>Min ${inp('pbMin', 'number')}</label><label>Max ${inp('pbMax', 'number')}</label><span class="mut">Set what your GM uses: 15, 20 or 25 points are common. The rules allow 7 as the lowest score.</span></div>
  <table class="mid"><tr><th>Ability</th><th class="n">Bought</th><th class="n">Cost</th><th class="n">Race</th><th class="n">Level ups</th><th class="n" title="Manuals and tomes; the highest applies, up to +5">Inherent</th><th class="n">Gear / other</th><th class="n">Score</th><th class="n">Mod</th></tr>`;
  for (const a of ABIL) {
    const s = R.abil[a]; const inc = Object.entries(C.increases).filter(([l, ab]) => +l <= C.level && l % 4 === 0 && ab === a).length + abilityBoost(a, C.level);
    const other = s.none ? 0 : s.total - (+C.pointBuy[a]) - rm[a] - inc - ageMod(a) - inherentBonus(a);
    h += `<tr><td><b>${a}</b></td><td class="n">${sel('pointBuy.' + a, Object.keys(costs).map(Number))}</td><td class="n ${bad.includes(a) ? 'bad' : ''}">${costs[+C.pointBuy[a]] ?? '?'}</td><td class="n">${sgn(rm[a])}</td><td class="n">${inc ? '+' + inc : ''}</td><td class="n">${inp('inherent.' + a, 'number', 'min="0" max="5" style="width:46px" placeholder="0"')}</td><td class="n"><a class="rl" data-bd="abil.${a}">${other ? sgn(other) : '—'}</a></td><td class="n"><b>${abilText(s)}</b></td><td class="n">${sgn(R.mod[a])}</td></tr>`;
  }
  h += `</table>${R.abil.Con.none ? `<p class="hint">${esc(R.abil.Con.none)} races have no Constitution score: points bought there do nothing.${bodyAbility() === 'Con' ? '' : ' Charisma counts for hit points and Fortitude instead.'}</p>` : ''}</div><div class="cols"><div><div class="card"><h2>Ability increases (every 4th level)</h2><div class="row">${[4, 8, 12, 16, 20].filter(l => l <= C.level).map(l => `<label>Level ${l} ${sel('increases.' + l, ABIL)}</label>`).join('') || '<span class="mut">None before 4th level.</span>'}</div>
  <p class="hint">Feat prerequisites use the permanent score at the level the feat is taken (point buy + race + increases), not gear or inherent bonuses, since the level they were gained isn't recorded.</p></div>`;
  return h + `</div><div>${lookCard()}</div></div>` + abpCard(); // 38-optional-rules.js
};
/* Archetypes, one collapsible section per class the character has (multiclass and gestalt), each with its own
   search box. Archetypes that fit none of the classes (class dropped later) are listed at the end to remove. */
const ARCH_CLOSED = new Set();
function archSections() {
  const lv = new Map(); for (const [c, n] of heldClasses(C.level)) lv.set(archKey(c), [c, (lv.get(archKey(c)) || [c, 0])[1] + n]);
  if (!lv.has(archKey(C.cls))) lv.set(archKey(C.cls), [C.cls, 0]);
  if (gestaltOn() && C.cls2 && !lv.has(archKey(C.cls2))) lv.set(archKey(C.cls2), [C.cls2, 0]);
  const chip = (a, i) => { const ar = ARCH.get(lc(a)); const rt = rating('archetype', a); return `<span class="chip">${sq(rt)}${ar ? ruleLink('arch', ar.n) : esc(a)} ${tagPills(ar)}<button class="btn x" data-del="archetypes" data-i="${i}" aria-label="Remove ${esc(a)}">×</button></span>`; };
  const mine = C.archetypes.map((a, i) => [a, i, (ARCH.get(lc(a)) || {}).cls || archKey(C.cls)]);
  let h = '';
  for (const [key, [cls, n]] of lv) {
    const here = mine.filter(([, , k]) => k === key);
    h += `<details class="archsec" data-key="${esc(key)}" ${ARCH_CLOSED.has(key) ? '' : 'open'}><summary><b>${esc(cls)}</b> <span class="small mut">${n ? n + ' level' + (n > 1 ? 's' : '') : ''}${here.length ? ' · ' + here.map(([a]) => esc(a)).join(', ') : ' · no archetype'}</span></summary>
      <div class="row">${here.map(([a, i]) => chip(a, i)).join('') || `<span class="mut small">Core ${esc(lc(cls))}</span>`}</div>
      ${picker('arch-' + key.replace(/\W+/g, '_'), PICK.archetype(x => C.archetypes.push(x), key))}</details>`;
  }
  const stray = mine.filter(([, , k]) => !lv.has(k));
  if (stray.length) h += `<div class="issue warn">Not one of your classes: ${stray.map(([a, i]) => chip(a, i)).join('')}</div>`;
  return h;
}
document.addEventListener('toggle', e => { const d = e.target; if (d.classList && d.classList.contains('archsec')) { if (d.open) ARCH_CLOSED.delete(d.dataset.key); else ARCH_CLOSED.add(d.dataset.key); } }, true);
VIEWS.class = (R) => {
  const L = C.level;
  const conf = archConflicts(C.archetypes);
  let h = (vmcClass() ? '' : vmcPickCard()) + `<div class="card"><h2>Archetypes</h2>${archSections()}
   ${conf.map(c => `<div class="issue ${c.hard.length ? 'bad' : ''}">${c.hard.length ? '✗ Conflict' : '? Possible overlap'}: ${esc(c.a)} + ${esc(c.b)}. ${c.hard.length ? 'Both change ' + c.hard.map(esc).join(', ') : c.soft.length ? 'Similar: ' + c.soft.map(esc).join('; ') : 'One has no parsed "replaces" list'} ${ruleLink('rule', 'Archetype Stacking and Altering', '(FAQ)')}</div>`).join('')}
   ${C.archetypes.map(a => { const ar = ARCH.get(lc(a)); return ar ? `<p class="small"><b>${esc(ar.n)}</b> gains ${esc((ar.abil || []).join(', '))}. Replaces: ${esc((ar.repl || []).join(', ') || 'not parsed')}${ar.mod ? '. Modifies: ' + esc(ar.mod.join(', ')) : ''}.</p>` : ''; }).join('')}
   <p class="hint">Conflicts compare the parsed "replaces / modifies" lists. Bardic performance sub-features can differ (FAQ), so near-matches are shown as questions, not errors.</p></div>`;
  const multi = heldClasses().length > 1 || C.classLevels.some(c => c !== C.cls); const gst = gestaltOn();
  const clsOpts = Object.keys(D.classes).filter(classOffered).map(c => [c, c + (CLS(c).kind === 'prestige' ? ' (prestige)' : CLS(c).npc ? ' (NPC class)' : '') + techClassName(c)]);
  h += `<div class="card"><h2>Levels 1–${L} <span class="small mut">${esc(classSummary())}</span></h2>
  ${everyLevelFavored() ? '<p class="small" id="favEvery"><span class="pill p-house">HOUSE RULE</span> Gambit gestalt: every level gives a favored class bonus, whichever classes you take. Pick each level\'s bonus in the table, or "Use" one below for all of them.</p>' : ''}<p class="small">Favored class ${sel('favored', [['', 'Main class (' + C.cls + ')'], ...Object.keys(D.classes).filter(c => CLS(c).kind !== 'prestige' && c !== C.cls && classOffered(c)).map(c => [c, c])])}${twoFavored() ? ` and ${sel('favored2', [['', favored2() && !C.favored2 ? `Next class (${favored2()})` : 'Next class you take'], ...Object.keys(D.classes).filter(c => CLS(c).kind !== 'prestige' && c !== favored()).map(c => [c, c])])} <span class="mut">(Multitalented)</span>` : ''} · Pick a different class on any level to multiclass or take a prestige class.</p>
  ${C.favored && !everyLevelFavored() && !heldClasses().some(([c]) => c === C.favored) ? `<p class="small" id="favNone"><span class="pill p-check">CHECK</span> You have no ${esc(C.favored)} levels yet, so your levels get no bonus from it. <button class="btn small" data-act="favMain">Use main class (${esc(C.cls)})</button></p>` : ''}
  <table><tr><th class="n">Lvl</th><th>Class</th>${gst ? '<th>Gestalt class</th>' : ''}<th class="n">BAB</th><th class="n">F/R/W</th><th>Features</th><th>Favored class</th><th class="n">HP roll</th></tr>`;
  const featTxt = (c, p) => String(p[5]).split(/,\s*/).filter(x => x && x !== '—').map(x => { const by = replacedBy(x, c); return by ? `<span class="strike" title="Replaced by ${esc(by)}">${esc(x)}</span>` : featureLink(c, x); }).join(', ');
  const given = archFeatures(), archTxt = (c, n) => given.filter(f => f.cls === c && f.n0 === n).map(f => `<a class="rl" data-arch="${esc(f.arch)}" title="From ${esc(f.arch)}">${esc(f.n)}</a>`).join(', ');
  for (let l = 1; l <= L; l++) {
    const sides = SIDES().map(s => { const [c, n] = classLevelAt(l, s); return { s, c, n, p: progRow(c, n) }; });
    const bs = baseAt(l); const hd = hdAt(l);
    const cell = x => `<td class="small">${lateSel((x.s ? 'classLevels2.' : 'classLevels.') + (l - 1), clsOpts, 'style="width:150px"')} <span class="mut">${x.n}</span>${CLS(x.c).kind === 'prestige' && x.n === 1 ? prestigeCheck(x.c, l - 1) : ''}${gst && sides[0].c === sides[1].c ? '<div class="bad">✗ same class on both sides</div>' : ''}</td>`;
    const feats = sides.map(x => { const f = [featTxt(x.c, x.p), archTxt(x.c, x.n)].filter(Boolean).join(', '); return gst && f ? `<b>${esc(x.c)}:</b> ${f}` : f; }).filter(Boolean).join(gst ? '<br>' : ', ');
    const fav = sides.some(x => isFavored(x.c));
    h += `<tr><td class="n">${l}</td>${sides.map(cell).join('')}<td class="n">+${bs.bab}</td><td class="n">+${bs.fort}/+${bs.ref}/+${bs.will}</td><td class="small">${feats || '—'}${l % 4 === 0 ? ` <span class="mut">· ability +1 (${esc(C.increases[l] || '?')})</span>` : ''}</td><td>${fav ? fcbSelect(l) : '<span class="mut small">not favored</span>'}</td><td class="n">${l === 1 ? `<span class="mut">${hd} (max)</span>` : inp('hpRolls.' + l, 'number', `min="1" max="${hd}" style="width:52px" placeholder="d${hd}"`)}</td></tr>`;
  }
  h += `</table>${gst ? '<p class="hint"><span class="pill p-house">VARIANT RULE</span> Gestalt: each side adds up its own BAB and saves, then the better side counts for each number; the larger Hit Die and the higher skill points apply each level. The same class can\'t be on both sides at once, and two prestige classes can\'t share a level.</p>' : ''}${multi && !gst ? '<p class="hint">Multiclass: BAB and base saves add up across classes, HP and skill ranks use each level\'s class, class skills are the union. Prestige class requirements are checked at the level before you enter.</p>' : ''}${fcbCard()}
   <p class="hint">Hit points after 1st level: ${sel('hpView', Object.entries(HP_WAYS))} Now <b>${R.hp.main}</b>${R.hp.how === 'rolled' ? `, from your rolls${R.hp.open ? ` (${R.hp.open} level${R.hp.open > 1 ? 's' : ''} not rolled yet: average)` : ''}` : ''}. Typing a roll above switches to rolled hit points; the sheet, Play mode and the exports follow. ${ruleLink('rule', 'Favored Class', 'Favored class rule')}</p></div>`;
  h += hookAll('classCard', (f, n) => f(R, n)).join('');
  return h;
};
/* Skills tab ability column: a drop-down per skill (C.skillAbil). Blank = the default, the skill's own ability or the one
   a trait swaps in (traitAbilSwap, 73-traits.js); a pick overrides both, for any other rule that swaps it. */
function skillAbilCell(n, s) {
  const own = (C.skillAbil || {})[n];
  return sel('skillAbil.' + n, [['', s.aSrc ? `${s.aDef} (${s.aSrc})` : s.aDef], ...ABIL.filter(a => a !== s.aDef || s.aSrc).map(a => [a, a + (a === skillAbil(n) ? ' (normal)' : '')])],
    `title="Ability used for ${esc(n)}. Change it when a trait, feat or class feature lets you use another ability." class="${own ? 'warn' : ''}" style="max-width:190px"`);
}
VIEWS.skills = (R) => {
  const A = R.ranksAvail; const L = C.level;
  let h = `<div class="card"><h2>Skill ranks: <span class="${R.ranksUsed > A.total ? 'bad' : R.ranksUsed === A.total ? 'ok' : 'warn'}">${R.ranksUsed} / ${A.total}</span>${bgOn() ? ` · Background: <span class="${R.bgUsed === A.bg ? 'ok' : 'warn'}">${R.bgUsed} / ${A.bg}</span> ${C.gambit ? '<span class="pill p-house">HOUSE RULE</span>' : ''}<span class="pill p-ask">ASK YOUR GM</span>` : ''}</h2>
  <p class="hint">Class skill points + Int modifier per level (${esc(String(A.perLevel))}) × ${L}${A.fcb ? ` + ${A.fcb} favored class` : ''}${A.race ? ` + ${A.race} race` : ''}. Max ${L} ranks per skill. The Abil column picks the ability a skill uses (for Wisdom in the Flesh and the like). ${bgOn() ? `Skills marked ⓑ are background skills: their ranks come from your ${A.bg} background ranks (2 per level) first, and from the normal ones once those are gone.` : ''}</p>
  <div class="skhalves">`;
  const names = allSkillNames(), vp = names.some(n => R.vpSub[n]), rated = names.some(n => rating('perform', n)); // the last two columns stand there only for a class that fills them
  const row = n => {
    const s = R.skill[n]; const over = ranksIn(n) > L; const vs = R.vpSub[n];
    return `<tr><td>${s.cs ? '<b>' + esc(n) + '</b>' : esc(n)} ${s.cs ? '<span class="small mut">class</span>' : ''}${bgOn() && isBgSkill(n) ? ' <span class="small" title="Background skill (Unchained)">ⓑ</span>' : ''}</td><td class="n">${inp('skills.' + n, 'number', `min="0" max="${L}" style="width:52px" class="${over ? 'bad' : ''}"`)}</td><td class="small">${skillAbilCell(n, s)}</td><td class="n"><a class="rl" data-bd="skill.${esc(n)}"><b>${sgn(s.total)}</b></a></td>${vp ? `<td class="small">${vs ? `uses ${esc(vs.perf)}: <b>${sgn(vs.v)}</b>` : ''}</td>` : ''}${rated ? `<td>${sq(rating('perform', n))}</td>` : ''}</tr>`;
  };
  const half = Math.ceil(names.length / 2);
  for (const list of [names.slice(0, half), names.slice(half)]) h += `<table class="mid"><tr><th>Skill</th><th class="n">Ranks</th><th>Abil</th><th class="n">Total</th>${vp ? '<th>Versatile performance</th>' : ''}${rated ? '<th>Guide</th>' : ''}</tr>${list.map(row).join('')}</table>`;
  h += `</div>${datalist('skillKinds', 'v1', () => Object.values(SKILL_KINDS).flat().map(k => `<option value="${esc(k)}">`).join(''))}<div class="row" style="margin-top:8px"><input id="addSkill" list="skillKinds" placeholder="Add skill, e.g. Perform (sing), Craft (alchemy)" style="width:300px"><button class="btn" data-act="addSkill">Add</button></div>
  ${R.acp ? `<p class="small warn">Armor check penalty ${R.acp} applies to Str and Dex skills${R.acpAttack ? `, and ${R.acpAttack} to attack rolls: you aren't proficient with ${esc(armorNotHeld().join(' or '))}` : ''}.</p>` : ''}</div>`;
  h += hookAll('skillsCard', (f, n) => f(R, n)).join('');
  h += miscBonusCard('skills');
  h += itemSkillCard(); // 36-gear-skills.js
  h += languageCard(); // 73-languages-view.js
  return h;
};
/* Feat browser (Feats tab): every feat in list order (25-ratings.js) with stars, BUILD badges and the prerequisite
   check at the target slot; Take puts it in that slot. Typing filters without a full re-render; Up and Down move
   the highlight, Enter takes it. FB is page state, not part of the character. */
const FB = { q: '', mode: 'top', slot: null, shown: 30, hi: 0, refocus: false };
const FB_MODES_ALL = [['build', 'Your build'], ['top', '3★ and up'], ['qualify', 'You qualify'], ['all', 'All feats']];
// Plain mode: no guide-based modes (and a guide-based mode in use falls back to "You qualify")
const fbModes = () => plainMode() ? FB_MODES_ALL.slice(2) : FB_MODES_ALL;
function fbTarget() { const open = openFeatSlots(); return featSlots().find(x => x.key === FB.slot && x.bonus == null && !x.fixed) || open[0] || null; }
function fbRows() {
  if (plainMode() && (FB.mode === 'top' || FB.mode === 'build')) FB.mode = 'qualify';
  const slot = fbTarget(); const words = lc(FB.q).split(/\s+/).filter(Boolean);
  const have = heldFeats(), done = f => { const h = have.get(baseName(f.n)); return !!h && !h.again; }; // 34-feat-repeats.js
  let list = featPool();
  if (words.length) list = list.filter(f => { const r = rating('feat', f.n); const hay = lc(f.n + ' ' + (f.ft || []).join(' ') + ' ' + ((r && r.note) || '') + ' ' + (plainMode() ? '' : featWords(f.n))); return words.every(w => hay.includes(w)); });
  const info = new Map(list.map(f => [f, rankInfo('feat', f.n)]));
  if (FB.mode === 'top') list = list.filter(f => { const x = info.get(f); return x.named || (x.r && !x.r.removed && rnum(x.r) >= 3); });
  if (FB.mode === 'build') list = list.filter(f => info.get(f).named);
  const order = new Map(list.map(f => [f, listScore('feat', f.n, info.get(f))]));
  list.sort((a, b) => order.get(a) - order.get(b) || a.n.localeCompare(b.n));
  const rows = []; let more = false;
  for (const f of list) {
    const ck = slot ? checkFeat(f.n, slot.lvl, slot) : null;
    if (FB.mode === 'qualify' && (!ck || ck.bad.length || done(f))) continue;
    if (rows.length >= FB.shown) { more = true; break; }
    rows.push({ f, x: info.get(f), ck });
  }
  FB.hi = Math.min(FB.hi, Math.max(0, rows.length - 1));
  const body = rows.map(({ f, x, ck }, i) => {
    const r = x.r, held = have.get(baseName(f.n));
    const st = !ck ? '' : ck.bad.length ? `<span class="bad" title="${esc(ck.bad.join('; '))}">✗ ${esc(ck.bad[0])}${ck.bad.length > 1 ? ' …' : ''}</span>` : ck.check.length ? `<span class="warn" title="${esc(ck.check.join('; '))}">? check</span>` : '<span class="ok">✓ qualify</span>';
    const note = (r && r.note) || briefText(f.text, 110);
    return `<tr class="${i === FB.hi ? 'hi' : ''}"><td style="white-space:nowrap">${r ? sq(r) : '<span class="mut small">unrated</span>'} ${fitTag('feat', f.n, x)}</td><td>${ruleLink('feat', f.n)} ${tagPills(f)}<div class="small mut">${[esc((f.ft || []).join(', ')), r && r.min_level ? 'from level ' + r.min_level : ''].filter(Boolean).join(' · ')}</div></td><td class="small">${esc(note || '')} ${r && r.page ? gLink(r.page, 'p.' + r.page, r.g) : ''}</td><td class="small">${st}</td><td>${done(f) ? '<span class="ok small">✓ taken</span>' : slot ? `<button class="btn use" data-act="putFeat" data-k="${esc(slot.key)}" data-n="${esc(f.n)}" data-fb="1">Take${held ? ' again' : ''}</button>` : ''}${held && !done(f) ? `<div class="ok small">✓ taken${held.times > 1 ? ` ${held.times} times` : ''}</div>` : ''}</td></tr>`;
  }).join('');
  return (body || `<tr><td colspan="5" class="mut small">${FB.mode === 'build' && !focusInfo().fp ? 'No build focus: pick one on the Start tab, or quick start a build path.' : 'Nothing matches. Try another filter or fewer letters.'}</td></tr>`)
    + (more ? `<tr><td colspan="5"><button class="btn" data-act="fbMore">Show more</button></td></tr>` : '');
}
function featBrowser() {
  const slot = fbTarget(); const fp = focusInfo().fp;
  return `<div class="card" id="featBrowser"><h2>Choose a feat ${slot ? `<span class="small">for <b>${esc(slot.why)}</b> (level ${slot.lvl})${slot.allow ? ' · ' + esc(slot.allow.txt) : ''}</span>` : '<span class="small mut">(every slot is filled: press Choose on a slot to replace its feat)</span>'}</h2>
   <div class="row"><input id="fbq" value="${esc(FB.q)}" placeholder="Search: a name, trip, extra attack, reach…" style="width:280px" autocomplete="off">
   ${fbModes().map(([m, t]) => `<button class="btn ${FB.mode === m ? 'pri' : ''}" data-act="fbMode" data-m="${m}">${t}</button>`).join('')}</div>
   <p class="hint">Build focus: ${fp ? `<b>${esc(fp.bp.name)}</b>` : 'none'} (change it on the Start tab). Order: <b class="fit">BUILD</b> picks from that path, then by stars for your class, and among equals by place in the ranking of all feats. ↑ ↓ to move, Enter to take.</p>
   <table class="fb"><tbody id="fbList">${fbRows()}</tbody></table></div>`;
}
/* A weapon feat with no weapon named: one button per weapon on the Attacks table, plus a box for any other weapon. */
function weaponFeatBox(s, n, path) {
  const groups = eitrOn() && EITR_GROUP_FEATS.test(featBase(n)); // Elephant in the Room: the choice is a weapon group
  if (groups && featParam(n) && !groupNamed(featParam(n)) && !s.fixed) {
    const all = groupsOf(featParam(n)); if (!all.length) return '';
    return `<div class="small">Counts for the whole group ${all.length > 1 ? `<b>${esc(all[0])}</b>. Choose: ${all.map(g => `<button class="btn use" data-act="featWeapon" data-p="${esc(path)}" data-w="${esc(g)}">${esc(g)}</button>`).join('')}` : `<b>${esc(all[0])}</b>.`}</div>`;
  }
  if (!n || !WEAPON_CHOICE.test(n) || s.fixed) return '';
  const main = mainWeapon(), have = [...new Set(C.attacks.map(a => weaponOf(a.base || a.weapon || a.name).w).filter(Boolean).map(w => lc(w.n)))];
  if (groups) { const mine = [...new Set(have.flatMap(groupsOf))], list = [...mine, ...Object.keys(WGROUPS).filter(g => !mine.includes(g))];
    return `<div class="issue small"><b>Which weapon group?</b> ${main ? `Counted for the group of ${esc(main)} until you choose.` : 'No bonus until you choose.'} ${mine.map(g => `<button class="btn use" data-act="featWeapon" data-p="${esc(path)}" data-w="${esc(g)}">${esc(g)}</button>`).join('')}
      <select data-wfeat="${esc(path)}" aria-label="Weapon group for ${esc(n)}"><option value="">another group…</option>${list.map(g => `<option>${esc(g)}</option>`).join('')}</select></div>`; }
  return `<div class="issue small"><b>Which weapon?</b> ${main ? `Counted for ${esc(main)} until you choose.` : 'No bonus until you choose.'} ${have.map(w => `<button class="btn use" data-act="featWeapon" data-p="${esc(path)}" data-w="${esc(w)}">${esc(w)}</button>`).join('')}
    <input data-wfeat="${esc(path)}" list="weaponList" placeholder="another weapon…" aria-label="Weapon for ${esc(n)}" style="width:150px">${weaponDatalist()}</div>`;
}
/** Writes the weapon (or weapon group) into a feat slot: "Weapon Focus" -> "Weapon Focus (greatsword)". */
function setFeatWeapon(path, w) {
  const p = path.split('.'), put = n => `${n.replace(/\s*\([^)]*\)$/, '')} (${w})`; w = lc(w); if (!w) return;
  if (p[0] === 'bonusFeats') { const b = C.bonusFeats[+p[1]]; if (b) b.n = put(b.n); } else if (C.feats[p[1]]) C.feats[p[1]] = put(C.feats[p[1]]);
}
/** The feat slots as a table, for screens wide enough (71-feat-list.js has the list for narrow ones). */
function featTable(slots, target) {
  let h = `<table><tr><th>Slot</th><th class="n">Lvl</th><th>Feat</th><th>Prerequisites</th><th>Effect used in numbers</th><th></th></tr>`;
  for (const s of featSlotsShown(slots)) {
    const { n, f, ck, path, eitr, asks } = featRow(s);
    const pick = s.bonus == null && !s.fixed ? `<button class="btn use" data-act="fbSlot" data-k="${esc(s.key)}" title="Show the best feats for this slot below">Choose</button>` : '';
    h += `<tr class="${target && target.key === s.key ? 'target' : ''}" data-fbox="${esc(s.key)}"${movableSlot(s) ? ` data-fslot="${esc(s.key)}"` : ''}><td class="small">${featDragHandle(s)}${pick}${s.bonus != null ? bonusSlotCell(s) : esc(s.why)}${s.allow ? ` <span class="mut">(${esc(s.allow.txt)})</span>` : ''}</td><td class="n">${s.bonus != null ? inp(`bonusFeats.${s.bonus}.lvl`, 'number', 'style="width:46px" min="1"') : s.lvl}</td>
     <td>${sq(n ? rating('feat', n) : null)}${n ? fitTag('feat', n) : ''}${s.eitrFree ? `<b>${ruleLink('feat', n)}</b>${eitr ? '' : ' ' + EITR_PILL}` : featBox(s, n, path)}${featClearBtn(s, n)} ${s.eitrFree ? '' : f ? ruleLink('feat', n, 'rule') : n ? ruleLink('feat', n, 'custom') : ''} ${f ? tagPills(f, eitr || s.eitrFree) : ''}${eitr ? `<div class="small">${EITR_PILL} ${esc(eitr)}</div>` : ''}${customFeatBox(n)}${asks}</td>
     <td class="small">${featStatus(ck)}</td><td>${n ? featFxInput(n, 'style="width:150px"') : ''}</td><td>${s.bonus != null ? `<button class="btn x" data-del="bonusFeats" data-i="${s.bonus}" title="Remove this bonus feat slot">×</button>` : ''}</td></tr>`;
  }
  return h + '</table>' + eitrFreeSwitch(slots);
}
VIEWS.feats = (R) => {
  const slots = featSlots(), target = fbTarget(), narrow = FEATS_NARROW.matches;
  const stones = gemsOn(); if (stones) gemStyle(); // 71-feat-stones.js
  let h = stones ? gemFeats(slots) + '<div class="card gemrest">' : `<div class="card"><h2>Feats</h2>${document.getElementById('gemCss') ? '<p><button class="btn" data-gem-look="1">Show as rune stones</button></p>' : ''}${narrow ? featList(slots, target) : featTable(slots, target)}`;
  if (slots.some(s => { const n = s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]; return !s.fixed && n && (eitrSlotIssue(n) || (eitrOn() && featGivenBy(n, s.lvl))); })) h += `<div class="issue small">Some of these feats are free, merged or already yours under The Elephant in the Room. <button class="btn use" data-act="eitrRefit">Adjust my feats</button></div>`; // 71-feat-refit.js
  if (stones) return h + obedienceCard() + featBuyCard() + '</div>';
  h += `<p><button class="btn" data-act="addBonusFeat">Add bonus feat slot</button> <span class="hint">For archetype, item or other bonus feats.</span></p>${obedienceCard()}${featBuyCard()}
  <details class="hint"><summary>How this tab works</summary><p>${narrow ? 'Tap a feat to read what it does and to change, move or clear it. Type in a box to list the feats that fit; an empty box lists the best ones you qualify for. ' : 'Click a feat to read what it does on the right. Type in a box to list the feats that fit (↑ ↓ to move, Enter to take); an empty box lists the best ones you qualify for. To move a feat to another level, drag it by its name (or its ⠿ handle) onto another slot: the two swap, or an empty slot just takes it (keyboard: Alt+↑ / Alt+↓ in the feat box). "clear" empties a slot. '}A name that isn't in the reference files is a custom feat: describe it in the box under it and put what it does to your numbers under "Effect used in numbers". Prerequisites are checked at the level the feat is taken: BAB, permanent ability scores, earlier feats, caster level, class features (with archetype replacements) and skill ranks (assumes ranks were maxed as you levelled). "?" items need a ruling and appear on the Rulings tab. The effect shown is what the numbers use; type over it to change it.</p></details></div>`;
  h += featBrowser();
  h += `<p class="hint">Traits have their own tab: <a data-tab="traits">Traits</a>.</p>`;
  return h;
};
// The spell's level on this caster's list. Some prestige classes cast only certain schools, plus a few spells of their own;
// archetypes add, swap and take away spells (addArchetypeSpells, 14-archetype-spells.js).
function spellLv(sp, sb = SB) {
  if (!sp || !sp.lv || !sb) return undefined;
  const own = sb.added && sb.added[lc(sp.n)]; if (own != null) return own;
  if (sb.onlyAdded || (sb.schools && !sb.schools.includes(lc(sp.sch)))) return undefined;
  let lv = sp.lv[sb.list]; if (sb.zeroList && (lv === 0 || sp.lv[sb.zeroList] === 0)) lv = sp.lv[sb.zeroList];
  if (sb.removed && sb.removed(sp)) lv = undefined;
  for (const a of sb.also || []) if (!a.is || a.is(sp)) { const v = lowestOn(sp, a.lists); if (v != null && !(v >= lv)) lv = v; } // the lower level counts
  return sb.maxLevel != null && lv > sb.maxLevel ? undefined : lv;
}
const listSpells = s => D.spells.filter(x => spellLv(x) === s && techFits(x) && !(C.hide35 && (x.tags || []).includes('3.5e')));
const spellChip = (n, s, i, path) => `<span class="chip">${spellChipBody(n, s)}<button class="btn x" data-del="${path}" data-i="${i}">×</button></span>`;
/** A spell on the Spells tab, without the button that takes it out: stars, name, what is wrong with it, a save DC or caster level of its own. */
function spellChipBody(n, s) {
  const { sp, base, tag } = spellParts(n); const rt = rating('spell', base); const lv = spellLv(sp);
  const off = sp && lv != null && lv !== s && !tag, no = lv == null && offListWhy(sp, s, R, tag); // 69-spells-off-list.js
  return `${sq(rt)}${sp ? ruleLink('spell', sp.n, base + tag) : esc(n) + ' <span class="warn small">not found</span>'}${tagPills(sp)}${spellBarred(sp, R.ci.cls) ? ` <span class="bad small" title="${esc(spellBarred(sp, R.ci.cls))}">${sinBarred(sp, R.ci.cls) ? 'prohibited school' : 'opposed alignment'}</span>` : ''}${no ? ` <span class="bad small">${esc(no)}</span>` : ''}${off ? ` <span class="${lv > s ? 'bad' : 'mut'} small">${SB.list} ${lv}</span>` : ''}${sp && (spellDcMore(R, sp) || castLevel(R, n, s) !== s) && slotDc(R, n, s) ? ` <span class="small mut">DC ${slotDc(R, n, s)}</span>` : ''}${spellClMore(R, sp) ? ` <span class="small mut">CL ${R.cl + spellClMore(R, sp)}</span>` : ''}`;
}
// Guide spell ratings (both guides with gestalt), grouped by spell level on this caster's list, one collapsible
// section per level, in list order: build-path spells first, then by stars.
function spellRatingsCard(R) {
  const rows = {}; let off = 0; const seen = new Set();
  for (const x of RLIST) {
    if (x.kind !== 'spell') continue; const v = rating('spell', x.n); if (!v) continue;
    const sp = spellNamed(v.db) || spellNamed(x.n); if (!sp || seen.has(sp.n)) { if (!sp) off++; continue; } seen.add(sp.n);
    const lv = spellLv(sp); if (lv == null) { off++; continue; }
    if (!techFits(sp)) continue;
    (rows[lv] = rows[lv] || []).push({ n: x.n, v, sp, x: rankInfo('spell', sp.n), bar: spellBarred(sp, R.ci.cls) });
  }
  if (!Object.keys(rows).length) return '';
  const have = new Set(Object.values(spellBook()).flat().map(x => lc(spellParts(x).base)));
  const lvls = Object.keys(rows).map(Number).sort((a, b) => a - b); const bk = spellBookKey();
  const src = [G, G2].filter(g => g && Object.keys(g.ratings).some(k => k.startsWith('spell:'))).map(g => esc(g.title)).join(' + ');
  return `<div class="card"><h2>Guide spell ratings <span class="small mut">${src}, ${esc(SB.list)} list</span></h2>${lvls.map(l => {
    const list = rows[l].sort((a, b) => !!a.bar - !!b.bar || a.x.score - b.x.score || a.n.localeCompare(b.n)); const can = R.spd[l] != null; const fit = list.filter(y => y.x.named).length;
    return `<details${can && l === R.maxSpell ? ' open' : ''}><summary><b>Level ${l}</b> <span class="small mut">${list.length} rated${fit ? ` · ${fit} in your build` : ''}${can ? '' : ' · not castable yet'}</span></summary><table class="bd rated">${list.map(({ n, v, sp, x, bar }) => `<tr><td style="white-space:nowrap">${sq(v)} ${fitTag('spell', sp.n, x)}</td><td>${ruleLink('spell', sp.n, n)}</td><td class="small">${bar ? `<div class="bad">You can't cast this: ${esc(bar)}.</div>` : ''}${esc(v.note || briefText(sp && sp.text, 140) || (sp ? [sp.sch, sp.rng, sp.dur].filter(Boolean).join(' · ') : ''))}</td><td class="small">${have.has(lc(sp.n)) ? '<span class="ok" title="On your list">✓ chosen</span>' : bar ? '<span class="bad" title="You cannot cast this">✗</span>' : can ? `<button class="btn" data-act="addRatedSpell" data-s="${l}" data-n="${esc(sp.n)}" data-bk="${bk}" title="Add to level ${l}">+ add</button>` : '<span class="bad" title="Spell level not reached">✗</span>'}</td><td>${gLink(v.page, 'p.' + v.page, v.g)}</td></tr>`).join('')}</table></details>`;
  }).join('')}${off ? `<p class="hint">${off} rated spell(s) are not on the ${esc(SB.list)} list and are left out.</p>` : ''}</div>`;
}
/* Spells tab: one block per casting class (two with gestalt). Each is drawn through withCaster(), so R, SB and
   the spell book (spellBook(), SK) are that caster's. */
VIEWS.spells = (R) => {
  if (!R.casterCalc.length) return daySpellCard(R) + '<div class="card"><p class="mut">No spellcasting class at this level.</p></div>';
  const many = R.casterCalc.length > 1;
  return (many ? `<div class="card"><p class="small">${gestaltOn() ? '<span class="pill p-house">VARIANT RULE</span> Gestalt: ' : 'Multiclass: '}${R.casterCalc.map(K => `<a href="#caster-${K.ci.idx}">${esc(K.ci.cls)}</a>`).join(' and ')} keep their spells per day, caster level and spells separately.</p></div>` : '') + daySpellCard(R) // 69-occult-focus.js
    + R.casterCalc.map(K => withCaster(K, () => casterBlock(many))).join('');
};
function casterBlock(many) { // reads the global R, which withCaster() set to this caster's numbers
  const lvls = Object.keys(R.spd).map(Number).sort((a, b) => a - b);
  const CA = R.ca; const idx = R.ci.idx; const book = spellBook(); const bk = spellBookKey(); const ek = SK.extraKnown;
  const here = (f, n, c) => c === R.ci.cls ? f(R, n) : ''; // class notes for this caster's class only
  let h = `<div class="card" id="caster-${idx}"><h2>${many ? esc(R.ci.cls) + ': s' : 'S'}pells per day and DCs</h2><table class="slide"><tr><th>Spell level</th>${lvls.map(s => `<th class="n">${s}</th>`).join('')}</tr>
  <tr><td>Per day (class + ${CA} bonus${R.domainSlots ? ' + ' + (R.slotLabel || 'domain') : ''})</td>${lvls.map(s => typeof R.spd[s].total === 'string' ? '<td class="n">at will</td>' : `<td class="n"><b>${R.spd[s].total}</b> <span class="small mut">${R.spd[s].base}+${R.spd[s].bonus}${R.spd[s].dom ? `+${R.spd[s].dom}d` : ''}</span></td>`).join('')}</tr>
  ${SB.spont ? `<tr><td>Known</td>${lvls.map(s => R.known[s] ? `<td class="n">${(book[s] || []).length} / ${R.known[s].base + R.known[s].extra}</td>` : '<td class="n mut">—</td>').join('')}</tr>` : `<tr><td title="A prepared list may repeat a spell">Prepared</td>${lvls.map(s => `<td class="n">${filled(book[s])} / ${ownCount(R, s)}</td>`).join('')}</tr>`}
  <tr><td>Save DC</td>${lvls.map(s => `<td class="n">${R.dcBase + s}</td>`).join('')}</tr></table>
  <p class="small">Caster level ${R.cl}${R.clParts && R.clParts.length > 1 ? ' (' + R.clParts.map(p => esc(p.src) + ' ' + p.v).join(' + ') + ')' : ''} · Concentration <a class="rl" data-bd="conc${idx ? idx : ''}">${sgn(R.conc.total)}</a> · DC = 10 + spell level + ${CA} ${sgn(R.mod[CA])}${Object.entries(R.dcSchool).map(([k, v]) => ` · ${esc(k)} +${v}`).join('')}${spellClText(R)} ${ruleLink('rule', 'Bonus Spells from a High Ability Score', '(bonus spells FAQ)')}</p>
  ${lvls.some(s => !scoreAllows(R, s)) ? `<p class="small bad">✗ ${CA} ${castScore(R)} is too low for ${nth(lvls.find(s => !scoreAllows(R, s)))}-level spells${lvls.filter(s => !scoreAllows(R, s)).length > 1 ? ' and higher' : ''}: a spell takes ${CA} 10 + its level.</p>` : ''}
  ${C.gambit && SB.spont ? `<p class="small"><span class="pill p-house">HOUSE RULE</span><span class="pill p-ask">ASK YOUR GM</span> Gambit R0002 extra spells known: ${lvls.filter(s => R.known[s]).map(s => `<label>${s}: ${inp(ek + '.' + s, 'number', 'min="0" style="width:46px"')}</label>`).join(' ')}</p>` : ''}
  ${R.fcbKnown && R.fcbKnown.of ? `<p class="small">Favored class bonus: ${R.fcbKnown.of} extra spell${R.fcbKnown.of > 1 ? 's' : ''} known, ${R.fcbKnown.used} used. Add them at any level below your highest; the limit there goes up by itself.</p>` : ''}
  ${R.expanded && R.expanded.length ? `<p class="small">Expanded Arcana: one more spell known of the highest level you could cast when you took the feat, or two of lower levels. Add them; the limit there goes up by itself.${R.expanded.some(x => x.left) ? ' <span class="warn">Not all used yet.</span>' : ''}</p>` : ''}
  ${hookAll('spellsNote', here).join('')}${archSpellsNote(R.ci.cls)}
  ${C.gambit && !SB.spont ? '<p class="small"><span class="pill p-house">HOUSE RULE</span> Gambit R0005: a prepared caster may elect sorcerer spell progression instead. Not modelled here; record it under Rulings if you use it.</p>' : ''}</div>`;
  const doms = slotSpells(R); h += '<div class="splevels">';
  for (const s of lvls) {
    const path = bk + '.' + s; const list = book[s] || [];
    const max = SB.spont ? R.known[s] ? R.known[s].base + R.known[s].extra : 0 : ownCount(R, s), have = filled(list);
    const dopts = doms.filter(([, sp]) => sp[s]);
    const dom = (SB.spont && R.spd[s].dom && dopts.length ? `<div class="small" style="margin-bottom:4px">${esc(cap(R.slotLabel || 'domain'))} slot: ${dopts.map(([d, sp]) => `${spellLink(sp[s])} <span class="mut">(${esc(d.n)})</span>`).join(' or ')} <span class="mut">· not used for spontaneous casting</span></div>` : '')
      + (R.bonusKnown && R.bonusKnown[s] ? `<div class="small" style="margin-bottom:4px">${bonusSpellLabel(R.ci.cls)} spell (${SB.spont ? 'known, not counted' : 'added to your list and stored by your familiar'}): ${spellLink(R.bonusKnown[s])}</div>` : '')
      + (R.archKnown && R.archKnown[s] ? `<div class="small" style="margin-bottom:4px">From your class or archetype (${SB.spont ? 'known, not counted' : 'yours without learning it; prepare it as usual'}): ${R.archKnown[s].map(n => ruleLink('spell', n)).join(', ')}</div>` : '');
    h += `<div class="card"><h2>${many ? esc(R.ci.cls) + ' l' : 'L'}evel ${s} <span class="${have > max ? 'bad' : have === max ? 'ok' : 'warn'} small">${have} / ${max} ${SB.spont ? 'known' : 'prepared'}</span></h2>${dom}${SB.spont ? `<div>${list.map((n, i) => spellChip(n, s, i, path)).join('')}</div>` : slotRows(R, s)}
    ${picker('sp' + (idx ? idx + '_' : '') + s, SB.spont ? PICK.spell(s, list, n => { const o = C[bk] = C[bk] || {}; (o[s] = o[s] || []).push(n); }) : slotPicker(R, s))}</div>`;
  }
  return h + '</div>' + spellRatingsCard(R);
}
// Under an item: what it is (slot, caster level, first lines of its text; click for all of it), the reference price
// if the market price differs, and what the builder applies.
function gearInfo(g, it) {
  if (g.made) return `<div class="small">${isArmsMode(g.made.mode) ? `<a class="rl" data-item="${esc(g.item)}">What it does</a> · ` : ''}<a class="rl" data-act="mkEdit" data-i="${C.gear.indexOf(g)}">Open in the item maker</a>${g.made.abil && g.made.abil.length ? ' · ' + g.made.abil.map(n => abilityLink(n, g.made.mode)).join(', ') : ''}${g.made.spell ? ` · <a class="rl" data-spell="${esc(g.made.spell)}">${esc(g.made.spell)}</a>` : ''}${g.made.full ? ` · crafting pays ${gp(g.made.full)} of it in full` : ''}</div>`
    + (g.effects ? `<div class="small">Applies: ${fxSummary(g.effects)}</div>` : '');
  const A = readArms(g.item), arms = isSpecialArms(A) && !(it && it.text && ITEM.get(lc(it.n)) === it) ? A : null; // "+1 reliable pistol", typed or from a guide
  if (arms) {
    const price = armsPrice(arms), parts = [arms.enh ? `+${arms.enh}` : arms.mw && 'masterwork', ...arms.abil.map(x => x.n), arms.mat, arms.e.n].filter(Boolean).join(' · ');
    return `<div class="small"><a class="rl" data-item="${esc(g.item)}">What it does</a> · ${esc(parts)}${arms.left ? ` · <span class="warn">not in the reference files: ${esc(arms.left)}</span>` : ''}</div>`
      + (price != null && Math.abs(+g.market - price * gearQty(g)) > 0.005 ? `<div class="small mut">reference price ${gp(price * gearQty(g))}</div>` : '') + (g.effects ? `<div class="small">Applies: ${fxSummary(g.effects)}</div>` : '');
  }
  if (!it) return itemKnown(g.item) ? gearTierSelect(g, C.gear.indexOf(g)) + `<div class="small"><a class="rl" data-item="${esc(g.item)}">What it does</a>${g.effects ? ' · Applies: ' + fxSummary(g.effects) : ''}</div>` : '';
  const what = [it.slot && 'slot ' + it.slot, it.cl && 'CL ' + it.cl].filter(Boolean).join(' · ');
  const fx = g.effects ? fxSummary(g.effects) : '';
  const needs = /^(belt of physical might|headband of mental prowess)/i.test(g.item) && !/\(\w+, \w+\)/.test(g.item) ? ' <span class="warn">Add its two abilities to the name, e.g. "(Str, Con)", to apply it.</span>' : '';
  const tiers = gearTierSelect(g, C.gear.indexOf(g)); // sold in tiers: 68-item-tiers-view.js
  return tiers
    + `<div class="small"><a class="rl" data-item="${esc(g.item)}">What it does</a>${what ? ' · ' + esc(what) : ''}${it.sum ? ': ' + esc(it.sum) : lateBrief(it, 140, armsProse, ': ')}</div>`
    + (it.kind ? `<div class="small"><span class="pill p-ask">ASK YOUR GM</span> ${it.kind === 'artifact' ? 'An artifact: it is never for sale and can\'t be crafted.' : 'A cursed item: nobody sells one knowingly. Its drawbacks are in its text; type any number it changes.'}</div>` : '')
    + (it.gp != null && Math.abs(+g.market - priceOf(it) * gearQty(g)) > 0.005 ? `<div class="small mut">reference price ${gp(priceOf(it) * gearQty(g))}</div>` : '')
    + `<div class="small">${fx ? 'Applies: ' + fx : it.holds ? '' : '<span class="mut">Applies nothing automatic: type its effect if it changes a number.</span>'}${needs}</div>`;
}
// Items sold in grades (Belt of Mighty Constitution +2/+4/+6): every grade of one base item, cheapest first.
let GRADES = null;
const gradesOf = base => { if (!GRADES) { GRADES = new Map(); for (const x of D.items) if (x.grade) (GRADES.get(x.grade) || GRADES.set(x.grade, []).get(x.grade)).push(x); for (const l of GRADES.values()) l.sort((a, b) => (a.gp || 0) - (b.gp || 0)); } return GRADES.get(base) || []; };
VIEWS.gear = (R) => {
  const W = R.wealth; const half = W.budget / 2;
  let h = `<div class="card"><h2>Wealth: spent ${gp(W.spent)} of <span>${inp('wealth', 'number', 'style="width:100px"')}</span> gp <button class="btn small" data-bd="wbl">Gold by level</button></h2>
  <p class="${W.left < 0 ? 'bad' : 'ok'}">${W.left < 0 ? 'Over budget by ' + gp(-W.left) : gp(W.left) + ' left'}${W.feats ? ` · gear ${gp(W.paid)} + bought feats ${gp(W.feats)}` : ''} · market value ${gp(W.market)} · sells for ${gp(W.sell)} (half of market)</p>
  <p class="${W.largest && +W.largest.market > half ? 'bad' : 'small'}">Largest item: ${W.largest ? esc(W.largest.item) + ' ' + gp(+W.largest.market || 0) : '—'} (limit ${gp(half)}, half of the budget)</p>
  <p class="hint">The budget follows the usual wealth for your level (Core Rulebook table 12-4) until you type your own; guide sample builds set theirs. Half-price crafting needs the matching item creation feat.</p></div>
  ${kitsCard(R)}<div class="card" id="gearList">${gearCard(R)}${datalist('itemList', techKey() + '|' + HBP.vis, () => [...D.items, ...D.equipment].filter(techFits).map(x => `<option value="${esc(x.n)}">${x.gp != null ? priceOf(x) + ' gp' : ''}</option>`).join(''))}
  <p class="hint">Picking a listed item fills its market price and, for common items, its effect; items sold in tiers (Pearl of Power, metamagic rods, Belt of Mighty Constitution) have a drop-down that changes price, effect and description. Bought pays full price, crafted half, found nothing, custom what you type; anything sells for half its market price. Effects feed the sheet, e.g. <code>Cha enhancement +6</code>, <code>AC deflection +2</code>, <code>saves resistance +4</code>, <code>AC armor +4; maxdex =6; acp =0</code>.</p></div>
  ${makerCard()}${homebrewCard(R)}<div class="card"><h2>Attacks</h2><table><tr><th>Weapon</th><th>Attack</th><th>Damage</th><th>Hand / type</th><th class="n">Enh.</th><th>Attack bonus</th><th>Damage</th><th>Crit</th><th></th></tr>`;
  R.attacks.forEach((x, i) => { if (x.a.homebrew || x.a.cls) { h += `<tr><td>${esc(x.label)} ${x.a.cls ? `<span class="pill p-raw">${esc(x.a.cls)}</span>` : '<span class="pill p-house">HOMEBREW</span>'}<div class="small mut">${esc(x.a.note || '')}</div></td><td class="small">${esc(x.abil)}</td><td class="small">${esc(x.a.dmgAbil)}${x.a.mult ? ' ×' + x.a.mult : ''}</td><td class="small">${x.a.hand === 'nat1' ? 'natural, primary' : x.a.hand === 'nat2' ? 'natural, secondary' : x.a.single ? 'single attack' : ''}</td><td></td><td>${x.its[0] === 'auto' ? 'hits automatically' : `<a class="rl" data-bd="atk.${i}"><b>${x.its.map(sgn).join('/')}</b></a>`}</td><td>${esc(x.dmg)}${optionLines(x).map(t => `<div class="small mut">${esc(t)}</div>`).join('')}${R.sneak.total && !x.a.noSneak ? `<div class="small mut">+${R.sneak.total}d6 sneak</div>` : ''}</td><td>${esc(x.crit)}</td><td></td></tr>`; return; }
h += `<tr><td><input list="itemList" data-p="attacks.${i}.weapon" value="${esc(x.a.weapon || x.a.name || '')}" style="width:170px">${x.prof === false ? ' <span class="bad small">not proficient (−4)</span>' : ''}${x.a.homebrew ? ' <span class="pill p-house">HOMEBREW</span>' : ''}</td><td>${sel(`attacks.${i}.abil`, [['', 'auto: ' + x.abil], 'Str', 'Dex'])}${x.a.row && !x.a.row.abil ? '' : x.abil !== (x.a.abil || 'Str') ? `<div class="small ok">${esc(x.abil)} used</div>` : ''}</td><td>${sel(`attacks.${i}.dmgAbil`, [['', 'auto: ' + x.dmgAbil], 'Str', 'Dex', 'none'])}</td>
    <td>${sel(`attacks.${i}.hand`, [['one', 'one hand'], ['two', isRangedWeapon(x.w) ? 'two hands' : 'two hands (1.5× Str)'], ['main', 'main hand (TWF)'], ['off', 'off hand (TWF)'], ['nat1', 'natural, primary'], ['nat2', 'natural, secondary']].map(o => o), 'style="max-width:130px"')}</td><td class="n">${inp(`attacks.${i}.enh`, 'number', 'style="width:46px" placeholder="auto"')}</td>
    <td><a class="rl" data-bd="atk.${i}"><b>${x.its.map(sgn).join('/')}</b></a>${R.courage ? `<div class="small mut">inspire courage: ${x.its.map(v => sgn(v + R.courage)).join('/')}</div>` : ''}</td><td>${esc(x.dmg)}${optionLines(x).map(t => `<div class="small mut">${esc(t)}</div>`).join('')}${R.sneak.total && !x.a.noSneak ? `<div class="small mut">+${R.sneak.total}d6 sneak</div>` : ''}</td><td>${esc(x.crit)}</td><td><button class="btn x" data-del="attacks" data-i="${i}">×</button></td></tr>`; });
  h += `</table><p><button class="btn" data-act="addAttack">Add attack</button> <span class="hint">"auto" picks Strength or Dexterity from the weapon and your feats. Click an attack bonus for its breakdown. Weapon Focus, Weapon Specialization, Improved Critical and two-weapon penalties come from your feats; enhancement is read from a "+N" weapon name unless you type one.</span></p></div>
  ${miscBonusCard('gear')}`;
  return h;
};
function statBox(k, label, v, guideKey, sub) {
  const exp = C.expected && guideKey != null ? C.expected[guideKey] : undefined;
  const same = (a, b) => String(a).replace(/^\+/, '') === String(b).replace(/^\+/, '');
  // HP guides use different "average" conventions; say which one the guide's number matches.
  const alt = k === 'hp' && exp !== undefined && !same(exp, v) && R.hp.avg != null && same(exp, R.hp.avg) ? `<div class="g warn">guide ${esc(exp)} uses the average with the half point kept, rounded once at the end (${R.hp.avg}). RAW rounds each level down.</div>` : '';
  const m = exp === undefined ? '' : alt || (same(exp, v) ? `<div class="g ok">✓ guide ${esc(exp)}</div>` : `<div class="g bad">guide says ${esc(exp)}</div>`);
  return `<div class="stat" data-bd="${k}"><div class="k">${label}</div><div class="v">${v}</div>${sub ? `<div class="g mut">${sub}</div>` : ''}${m}</div>`;
}
VIEWS.rulings = (R, O) => {
  let h = `<div class="card"><h2>Open items</h2><p class="hint">Things the builder won't decide for you. Record a ruling and it moves to the list below.</p>`;
  for (const o of O) {
    h += `<div class="issue ruling ${o.bad ? 'bad' : o.done ? 'ok' : ''}">${pill(o.label)}<b>${esc(o.title)}</b>${o.done ? ' <span class="ok small">✓ ruling recorded</span>' : ''}<div class="small">${o.body}</div>${o.done ? '' : `<div class="row small noprint rulefor"><select data-rl-label="${esc(o.id)}">${['RAW', 'FAQ', 'HOUSE RULE', 'GM RULING', 'ASK YOUR GM'].map(l => `<option>${l}</option>`).join('')}</select><input data-rl-text="${esc(o.id)}" placeholder="Your ruling"><button class="btn" data-rl-save="${esc(o.id)}" data-title="${esc(o.title)}">Record</button></div>`}</div>`;
  }
  h += `</div><div class="card"><h2>Rulings on this character</h2><table><tr><th>Label</th><th>Ruling</th><th>Date</th><th></th></tr>${C.rulings.map((r, i) => `<tr><td>${sel(`rulings.${i}.label`, ['RAW', 'FAQ', 'HOUSE RULE', 'GM RULING', 'ASK YOUR GM'])}</td><td><input data-p="rulings.${i}.text" value="${esc(r.text)}" style="width:100%"></td><td>${inp(`rulings.${i}.date`, 'text', 'style="width:100px"')}</td><td><button class="btn x" data-del="rulings" data-i="${i}">×</button></td></tr>`).join('')}</table><p><button class="btn" data-act="addRuling">Add ruling</button></p></div>`;
  const gr = (G.ask_your_gm || []).map(a => `<li><b>${esc(a.title)}</b>: ${esc(a.text)}</li>`).join('');
  h += `<div class="card"><h2>Ask-your-GM list from the guide</h2><ul class="small">${gr}</ul>${gLink((G.sections || {})['Ask Your GM'], 'Guide section')}</div>`;
  if (C.gambit) h += `<div class="card"><h2>Gambit house rules used here <span class="pill p-house">HOUSE RULE</span></h2><ul class="small"><li>R0001: hero points, The Elephant in the Room, background skills; race points limited to 25.</li><li>R0002: third-party banned until asked; extra spell known per level; any favored class bonus "within reason".</li>${hasArch(SKIN_ARCH) ? '<li>Skinshaper: you improve your own body, no other race; ability bonuses are untyped; one ability at a time from each of the 8th, 12th and 16th-level lists.</li>' : ''}<li>R0006: 25-point buy. R0008: 2 traits, a third with a drawback.</li><li>Sigils (runes) replace enhancement bonuses and special abilities on weapons and armor and go on any masterwork one. Magic weapons and armor with a name of their own (Celestial Armor, Flame Tongue) are sigils too: all they do goes along, as a change to the item they are put on. The resistance cloak and the belts and headbands that raise ability scores are sigils too and lie on top of another item in their slot.</li><li>R0122 (UNRESOLVED): HP on level-up.</li></ul><p class="hint">From Gambit-Home-Rules.pdf. GM identity is still marked unconfirmed in that handbook.</p></div>`;
  return h;
};
