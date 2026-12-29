/* ---------- Play styles ----------
   "What do you want to do?" instead of "which class?": a button for each style on the Start tab, and under it builds of
   every class that do that job. The lists are data (52-play-style-data.js): every plan was built at levels 5, 8, 12, 16 and 20
   with a race of 25 race points and tested at the style's own job. About half of a list is strong (the top quarter of
   the builds tried), the other half fun: unusual ideas from the rest that still work.
     PLAY_STYLES       [{ id, n, hint, test, race }]: the name, one line for the button's tooltip, what the test measured, and the
                       kind of race its builds get (PLAN_RACES in 52-plan-race.js; none: by the plan's best score)
     PLAY_STYLE_BUILDS { style id: [[from, name, score, ranks, more]...] }: the strong ones best first, then the fun ones.
                       from   a guide's id, 'workshop' (53-workshop-data.js) or 'ready' (51-ready-data.js)
                       score  percentile in its style, over all levels
                       ranks  the percentile at each of RANK_LEVELS
                       more   left out, or { fun: what is fun about it (true: the plan's own words say it), w, sharp, race: how the plan was tuned (53-workshop.js) }
   The class picked above filters the card: only styles that have a build with that class show, multiclass builds included.
   Unpicking it (PREFS.styleCls, remembered) shows every style and leaves the character as it is. The search box filters on top of that.
   "Build it" runs Quick build with that plan at the chosen level, so every option it has applies here too. */
/** The levels a listed build's ranks (here and in CLASS_BUILDS) stand for. */
const RANK_LEVELS = [5, 8, 12, 16, 20];
const PSTYLE = { open: '', lists: {}, q: '', counted: false };

/** Where a listed build comes from: { n, cls, pitch, page, g, bp, ready }, or null when this copy doesn't have it (a renamed path). */
function styleSource(from, name) {
  if (from === 'ready') { const r = readyBuild(name); return r && { n: r.n, cls: classTally(r.pick.classLevels), pitch: r.pitch, ready: r }; }
  const w = from === 'workshop' && WORKSHOP.find(x => x.n === name), g = w ? workshopGuide(w) : D.guide_list.find(x => x.guide === from), bp = w ? workshopPlan(w) : g && (g.build_paths || []).find(p => p.name === name); if (!bp) return null;
  const base = w ? w.cls : (g.classes || []).find(c => D.classes[c] && D.classes[c].pick), cls = Array.isArray(bp.classes) && bp.classes.length ? classTally(bp.classes) : base || '';
  return { n: bp.name, cls, pitch: bp.pitch || '', page: w ? 0 : bp.page, g, bp, race: w ? w.race : undefined };
}
/** A style's builds that this copy has: [{ score, ranks, fun, race, note, ...styleSource }]. The lists never change, so they are made
    once. legacy: those that were listed before (53-legacy.js). */
function styleBuilds(id, legacy = false) {
  const key = id + (legacy ? ' legacy' : '');
  return PSTYLE.lists[key] = PSTYLE.lists[key] || ((legacy ? LEGACY_STYLE_BUILDS : PLAY_STYLE_BUILDS)[id] || []).flatMap(([from, name, score, ranks, more = {}]) => {
    const b = styleSource(from, name); if (!b) return [];
    const kind = more.race ?? b.race ?? ((PLAY_STYLES.find(s => s.id === id) || {}).race || ''); // the race it was tested with
    return [Object.assign(b, { score, ranks, fun: more.fun || '', race: kind, note: more.note || '' }, (more.w || more.sharp) && { bp: Object.assign(tunedPlan(b.bp, more), { name: b.n }), tuned: [more.w && `with ${lc(more.w)}`, more.sharp && 'sharper ability scores'].filter(Boolean).join(', ') })]; });
}
/** The class the card is filtered by, or '' for every class (until a class button is clicked, and after it is unpicked). */
const styleClass = () => PREFS.styleCls ? C.cls : '';
const setStyleClass = on => { PREFS.styleCls = on; savePrefs(); };
/** The classes of a listed build; chained and unchained count as one: ["rogue", "assassin"]. */
const styleKeys = b => b.keys = b.keys || b.cls.split(' / ').map(x => archKey(x.replace(/ \d+$/, '')));
/** Whether the campaign has the classes of a build (17-third-party.js). */
const styleOffered = b => styleKeys(b).every(k => THIRD_CLASSES.every(c => archKey(c) !== k || classOffered(c)));
/** What the search box reads for a build: its style, name, classes, archetypes and pitch. */
const styleText = (s, b) => b.words = b.words || lc([s.n, s.hint, b.n, b.cls, ...(b.bp && b.bp.build || []).filter(x => /^archetype/i.test(x.what)).map(x => x.text), b.pitch, typeof b.fun === 'string' ? b.fun : ''].join(' '));
/** Test for the builds of a style that the picked class and the search box leave. */
function styleFits(id) {
  const s = PLAY_STYLES.find(x => x.id === id), cls = styleClass(), key = cls && archKey(cls), words = lc(PSTYLE.q).split(/\s+/).filter(Boolean);
  return b => styleOffered(b) && (!key || styleKeys(b).includes(key)) && words.every(w => styleText(s, b).includes(w));
}
function styleRow(b, id, i, legacy = false) {
  const from = b.g && b.page ? gLink(b.page, b.g.title.replace(/ \(MF1\)$/, '') + ' p.' + b.page, b.g) : 'Tested build', rank = [`style|${id}|${legacy ? 'L' : ''}${i}`, b.ranks, (PLAY_STYLES.find(s => s.id === id) || {}).n]; // 53-build-ranks.js
  return `<tr><td><button class="btn pri" style="white-space:nowrap" data-act="styleBuild" data-s="${id}" data-i="${i}"${legacy ? ' data-legacy="1"' : ''} title="Build it at level ${C.level}, ready to play">Build it</button></td><td><b>${esc(b.n)}</b>${b.fun ? ' <span class="chip">Fun pick</span>' : ''}${legacy ? LEGACY_CHIP : ''}${rankBtn(...rank)}<div class="small mut">${esc(b.cls)}${b.tuned ? `, ${esc(b.tuned)}` : ''} · ${esc(b.pitch)}</div>${typeof b.fun === 'string' && b.fun ? `<div class="small">${esc(b.fun)}</div>` : ''}${legacyNote(b)}${rankBox(...rank)}</td>${b.score == null ? '<td class="n" title="Not in the latest tests">–</td>' : `<td class="n" title="Better at this style's test than ${Math.min(99, b.score)}% of the builds tried">${b.score}</td>`}<td class="small">${buildGuideBtn(b)} ${from}</td></tr>`;
}
/** The list of the open style: the strong half, then the fun half under its own heading, then the legacy builds if they are shown. */
function styleRows(id) {
  const fits = styleFits(id), listed = old => styleBuilds(id, old).map((b, i) => [b, i]).filter(([b]) => fits(b)); // i: its place in the whole list, which "Build it" uses
  const rows = listed(false).map(([b, i]) => [b, styleRow(b, id, i)]), part = fun => rows.filter(([b]) => !!b.fun === fun).map(x => x[1]).join(''), fun = part(true);
  return part(false) + (fun ? `<tr class="styleFun"><th colspan="4">Fun picks: less powerful, more unusual</th></tr>${fun}` : '') + legacyRows(listed(true).length, () => listed(true).map(([b, i]) => styleRow(b, id, i, true)));
}
/** The Start tab's card: whose builds it shows, the search box, the style buttons, and the builds of the one that is open. */
function playStyleCard() {
  const cls = styleClass(), name = esc(C.cls);
  return `<div class="card" id="playStyles"><h2>Play style <span class="small mut">Pick what you want to do, not which class</span></h2>
   <div class="row"><input type="search" id="styleq" value="${esc(PSTYLE.q)}" placeholder="Search play styles and builds…" aria-label="Search play styles and builds" style="width:260px" autocomplete="off">
   ${cls ? `<span class="small">Builds with <b>${name}</b></span> <button class="btn" data-act="styleAll" title="Your character stays as it is">Show every class</button>` : `<span class="small">Builds of every class</span> <button class="btn" data-act="styleAll">Only ${esc(lc(C.cls))}</button>`}</div>
   <div id="styleBody">${PSTYLE.counted ? unnoted(styleBody) : countStyles()}</div></div>`;
}
/** The first time, going through all the builds is the slowest part of opening the page: everything else is shown before that. */
function countStyles() {
  readAhead(['PLAY_STYLES', 'PLAY_STYLE_BUILDS', 'CLASS_BUILDS', 'LEGACY_CLASS_BUILDS', 'WORKSHOP', 'buildguides'], () => { PSTYLE.counted = true; for (const [id, make] of [['styleBody', styleBody], ['tplTable', tplTable]]) { const el = document.getElementById(id); if (el) { el.innerHTML = make(); foldHints(document.getElementById('view')); stackTables(el.parentElement); } } });
  return '<p class="small mut" style="min-height:11em">Looking up the tested builds…</p>';
}
/** The part of the card under the search box. Styles without a build that fits are left out; a search that only finds legacy builds shows their styles. */
function styleBody() {
  const count = old => PLAY_STYLES.map(s => [s, styleBuilds(s.id, old).filter(styleFits(s.id)).length, old]).filter(([, n]) => n);
  let shown = count(false); if (!shown.length && PSTYLE.q.trim()) shown = count(true);
  const open = (shown.find(([s]) => s.id === PSTYLE.open) || [])[0];
  if (!shown.length) return `<p class="small mut">${PSTYLE.q.trim() ? `Nothing found for "${esc(PSTYLE.q.trim())}"${styleClass() ? ` among the ${esc(lc(C.cls))} builds. "Show every class" looks through all of them` : ''}.` : `No tested build with ${esc(lc(C.cls))} yet.`}</p>`;
  return `<div class="row clsbar">${shown.map(([s, n, old]) => `<button class="btn ${s === open ? 'pri' : ''}" data-act="style" data-s="${s.id}" aria-expanded="${s === open}" title="${esc(s.hint)}">${esc(s.n)} <span class="small">${n}${old ? ' legacy' : ''}</span></button>`).join('')}</div>
   ${open ? `<p class="small"><b>${esc(open.n)}:</b> ${esc(open.hint)} <span class="mut">Tested on: ${esc(open.test)}.</span></p>
   <table id="styleTable"><tr><th></th><th>Build</th><th class="n">Score</th><th>Guides</th></tr>${styleRows(open.id)}</table>
   <p class="hint">First the strong ones, best first: the top quarter of the builds tried for this style. Then about as many fun picks from the rest: unusual ideas that still work. The score is the share of that style's builds it did as well as or better than, over levels 5, 8, 12, 16 and 20 (100 = the best); the small graph button beside a name shows it level by level. Each build comes with a race made for it from 25 race points; a plan that needs its own race keeps it. "Build it" uses level ${C.level} from above and replaces the current character (Undo in the header).</p>` : ''}`;
}
/** Typing in the search box: only the part under it is written anew, so the box keeps its cursor. */
function styleSearch(q) { PSTYLE.q = q; const body = document.getElementById('styleBody'); body.innerHTML = styleBody(); foldHints(body.parentElement); stackTables(body); }
/** Clicks on the card (90-events.js). styleAll: pick or unpick the class. */
function playStyleAct(a, t) {
  if (a === 'styleAll') { setStyleClass(!styleClass()); render(); const b = document.querySelector(t.closest('#playStyles') ? '#playStyles [data-act="styleAll"]' : `[data-act="cls"][data-cls="${CSS.escape(C.cls)}"]`); if (b) b.focus({ preventScroll: true }); return; }
  if (a === 'style') { PSTYLE.open = PSTYLE.open === t.dataset.s ? '' : t.dataset.s; render(); const b = document.querySelector(`#playStyles [data-act="style"][data-s="${t.dataset.s}"]`); if (b) b.focus({ preventScroll: true }); return; }
  const b = styleBuilds(t.dataset.s, !!t.dataset.legacy)[+t.dataset.i]; if (!b) return;
  if (b.ready) loadReady(b.ready); else qbBuildPlan(b.g, b.bp, PLAN_RACE + b.race);
}
