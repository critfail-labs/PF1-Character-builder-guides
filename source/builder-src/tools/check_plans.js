// How far is a build planned? Makes builds at high levels and lists what their plan names nowhere (Quick build picked it), what
// doesn't work of what it names, and every rule problem. Format of the picks: src/54-plan-picks.js.
// Usage: node check_plans.js <page.html> <out folder> [--only=<text or file>] [--picks=<file.json>] [--levels=16,20] [--draft] [--legacy] [--workers=4]
//   --only    builds with this text in their name, class or play style, or a file with one build name a line; left out: every listed build
//   --picks   try { "workshop" or guide file: { plan name: {...} } } without building the page again; it takes the place of those entries
//   --legacy  the legacy builds (53-legacy.js) instead of the listed ones
//   --draft   also writes draft.json: the plan's entry with everything Quick build picks today filled in, to correct by hand
// Writes open.md (to read) and open.json: one row a build and level. Ends with 1 when a pick doesn't work or a rule is broken.
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright'), fs = require('fs'), path = require('path');
const args = process.argv.slice(2).filter(a => !a.startsWith('--')), opt = (n, d) => { const a = process.argv.find(a => a === `--${n}` || a.startsWith(`--${n}=`)); return a ? a.split('=').slice(1).join('=') || true : d; };
const [pageFile, outDir] = args, draft = opt('draft', false), levels = String(opt('levels', '16,20')).split(',').map(Number), workers = +opt('workers', 4);
const picks = opt('picks', '') ? JSON.parse(fs.readFileSync(opt('picks'), 'utf8')) : {}, only = opt('only', ''), names = only && fs.existsSync(only) ? fs.readFileSync(only, 'utf8').split('\n').map(s => s.trim()).filter(Boolean) : null;
const made = [...new Set(draft ? [5, 8, 12, 16, 20, ...levels] : levels)].sort((a, b) => a - b);

/** In the page: every listed build once, { from, name, race, w, sharp, says }. */
function listedBuilds(legacy) {
  const out = new Map(), add = (from, name, more, says) => { if (from === 'ready') return; const k = [from, name, more.w || '', !!more.sharp, more.race || ''].join('|'); const had = out.get(k); if (had) had.says += ' ' + says; else out.set(k, { from, name, race: more.race || '', w: more.w, sharp: more.sharp, says }); };
  for (const s of PLAY_STYLES) for (const [from, name, , , more = {}] of (legacy ? LEGACY_STYLE_BUILDS : PLAY_STYLE_BUILDS)[s.id] || []) { const src = styleSource(from, name); if (src) add(from, name, { w: more.w, sharp: more.sharp, race: more.race ?? src.race ?? s.race ?? '' }, `${s.id} ${s.n} ${src.cls}`); }
  for (const [cls, l] of Object.entries(legacy ? LEGACY_CLASS_BUILDS : CLASS_BUILDS)) for (const b of l) add(b.from, b.n, b, cls);
  return [...out.values()];
}
/** In the page: listens to the quick steps, so it is known what they picked. */
function listen() {
  render = () => { R = calc(); }; showRule = () => {}; window.LOG = {};
  for (const n of ['quickFeats', 'quickPicks', 'quickSpells', 'planRepair', 'buyPlanned', 'castIncreases']) { const was = window[n]; window[n] = (...a) => { const r = was(...a); (LOG[n] = LOG[n] || []).push(r); return r; }; }
}
/** In the page: one build at one level. */
function lookAt([b, L]) {
  window.LOG = {}; const src = styleSource(b.from, b.name), g = fullGuide(src.g), whole = b.from === 'workshop' ? src.bp : g.build_paths.find(p => p.name === b.name), bp = b.w || b.sharp ? Object.assign(tunedPlan(whole, b), { name: b.name }) : whole;
  C = blankFor('Bard'); C.gambit = C.eitr = true; C.level = L; QB.name = b.name; qbBuildPlan(g, bp, PLAN_RACE + b.race); R = calc();
  const P = planPicks(), plain = n => lc(String(n)).replace(/’/g, "'").replace(/\s*\(.*$/, '').replace(/[*]/g, '').trim();
  const words = lc([...(bp.levels || []).map(x => x.text), ...(bp.build || []).map(x => x.text), ...(bp.items || []).map(x => x.item), JSON.stringify(P)].join(' ; ')).replace(/’/g, "'");
  const said = n => { const p = plain(n), m = /^(.+), (lesser|greater|improved|mass)$/.exec(p); return words.includes(p) || !!m && words.includes(`${m[2]} ${m[1]}`); };
  const flat = n => (LOG[n] || []).flat().filter(x => x && x.n), pets = /companion|eidolon|phantom|familiar|evolution|mount|drake|^Deity|^Arcane bond|^Trait|^Feat|^Weapon of/i; // a companion's own picks aren't asked for; a god is the player's choice, an amulet as a bonded object needs none
  const slots = {}; for (const s of featSlots()) if (!s.fixed) slots[s.key] = s.lvl;
  const feats = flat('quickFeats').filter(x => x.label === 'Feat').map(x => ({ lvl: slots[x.key], n: C.feats[x.key] || x.n })), chosen = flat('quickPicks').filter(x => !pets.test(x.label) && typeof x.n === 'string').map(x => ({ label: x.label, n: x.n }));
  const books = {}; for (const K of R.casterCalc || []) withCaster(K, () => { const known = Object.fromEntries(Object.entries(spellBook()).filter(([, l]) => l && l.length)); books[K.ci.cls] = known; });
  const setOf = cls => typeof P.use === 'string' ? SPELL_SETS[P.use] : P.use && SPELL_SETS[P.use[cls]], inSet = (cls, s, n) => pickNames((setOf(cls) || {})[s]).some(m => plain(m) === plain(n));
  const spells = {}; for (const [cls, book] of Object.entries(books)) for (const [s, l] of Object.entries(book)) { const free = l.filter(n => !said(spellParts(n).base) && !inSet(cls, s, spellParts(n).base)); if (+s && free.length) spells[`${cls} ${s}`] = `${free.length} of ${l.length}`; }
  // names of the entry that didn't end up on the character
  const has = lc(JSON.stringify([C.feats, C.choices, C.talents, C.bonusFeats, C.finesse, C.edge, C.wt, C.vp, C.mt, C.fe, C.ftr, C.style, C.gear.map(x => x.item)])).replace(/’/g, "'"), holds = n => has.includes(plain(n)) || chosen.some(x => planName(x.n) === planName(n)), lost = [];
  for (const [l, t] of Object.entries(P.f || {})) if (+l <= L) for (const n of pickNames(t)) if (!hasFeat(n)) lost.push(`feat at ${l}: ${n}${findFeat(n) ? '' : ' (no such feat)'}`);
  for (const [k, t] of Object.entries(P.o || {})) { const l = pickNames(t).filter(n => !holds(n)); if (l.length && L === 20) lost.push(`${k}: ${l.join('; ')}`); }
  for (const cls of Object.keys(books)) for (let s = 1; s <= 9; s++) { const list = plannedSpells(cls, s).filter(n => !withCaster((R.casterCalc || []).find(K => K.ci.cls === cls), () => listSpells(s).some(x => lc(x.n) === lc(n)))); if (list.length) lost.push(`${cls} spells of level ${s}, not on the list: ${list.join('; ')}`); }
  const kin = n => lc((weaponOf(n).w || {}).n || S(n).replace(/ \+\d+/, '')), bought = new Set((LOG.buyPlanned || []).flat().map(x => kin(x.item))); // Quick build may have made it better since
  for (const [l, t] of Object.entries(P.g || {})) if (+l <= L) for (const n of pickNames(t)) { const x = plannedItem(n); if (x.bad) lost.push(`gear: ${n} (${x.bad})`); else if (!bought.has(kin(x.row.item)) && !Object.entries(P.g).some(([k]) => +k > +l && +k <= L)) lost.push(`gear: ${n} (too dear at this level)`); }
  if (typeof P.use === 'string' && !SPELL_SETS[P.use]) lost.push(`no spell set "${P.use}"`);
  const O = openItems(R).filter(o => !/3pp|unchained/.test(o.id)), gold = R.wealth.left / (+C.wealth || 1);
  return { from: b.from, name: b.name, cls: classTally(heldClasses()), L, feats: feats.filter(x => !said(x.n)), picks: chosen.filter(x => !said(x.n)), spells, gold: gold > 0.1 ? Math.round(gold * 100) : 0, lost, empty: O.filter(o => !o.bad && /not chosen|not found|no \w+ chosen|^fill|slot/i.test(o.title)).map(o => o.title), bad: O.filter(o => o.bad).map(o => o.title), dropped: [...new Set((LOG.planRepair || []).flatMap(x => x.dropped || []))], all: { feats, picks: chosen, books } };
}
/** The entry that names what was picked at the lowest level each slot, talent and spell showed up at. */
function draftOf(rows) {
  const f = {}, o = {}, sp = {}, classes = [...new Set(rows.flatMap(r => Object.keys(r.all.books)))], count = (l, n) => l.filter(x => x === n).length;
  let from = 0; for (const r of rows) { for (const x of r.all.feats) if (x.lvl > from) (f[x.lvl] = f[x.lvl] || []).push(x.n); from = r.L; }
  const byLabel = r => r.all.picks.reduce((m, x) => ((m[x.label] = m[x.label] || []).push(x.n), m), {});
  for (const r of rows) for (const [k, l] of Object.entries(byLabel(r))) { o[k] = o[k] || []; for (const n of new Set(l)) while (count(o[k], n) < count(l, n)) o[k].push(n); }
  const last = byLabel(rows[rows.length - 1]); for (const k of Object.keys(o)) if (last[k]) o[k] = o[k].slice(0, last[k].length); // names a later level would have changed
  for (const cls of classes) { const to = classes.length > 1 ? (sp[cls] = {}) : sp; for (const r of rows) for (const [s, l] of Object.entries(r.all.books[cls] || {})) if (+s) { to[s] = to[s] || []; for (const n of new Set(l)) while (count(to[s], n) < count(l, n)) to[s].push(n); } }
  const text = x => Object.fromEntries(Object.entries(x).map(([k, v]) => [k, Array.isArray(v) ? v.join('; ') : text(v)])); return text(Object.assign({}, Object.keys(f).length && { f }, Object.keys(o).length && { o }, Object.keys(sp).length && { sp }));
}
async function openPage(browser) {
  const page = await browser.newPage(); await page.goto('file://' + path.resolve(pageFile)); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(listen); await page.evaluate(picks => { if (picks.sets) { Object.assign(SPELL_SETS, picks.sets); } for (const [from, l] of Object.entries(picks)) if (from !== 'sets') PLAN_PICKS[from] = Object.assign({}, PLAN_PICKS[from], l); }, picks); return page;
}
(async () => {
  const start = () => chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), first = await start(), page = await openPage(first), every = await page.evaluate(listedBuilds, opt('legacy', false)); await first.close();
  const wanted = every.filter(b => !only || (names ? names.includes(b.name) : lc(`${b.name} ${b.says}`).includes(lc(only)))), seen = new Set(), builds = wanted.filter(b => { const k = b.from + '|' + b.name + '|' + (b.w || '') + '|' + !!b.sharp; return !seen.has(k) && seen.add(k); }); // the race changes no pick worth a second look
  const done = []; let errors = 0;
  await Promise.all(Array.from({ length: Math.min(workers, builds.length) }, async (_, w) => { const browser = await start(), p = await openPage(browser);
    for (let i = w; i < builds.length; i += workers) { const rows = []; for (const L of made) try { rows.push(await p.evaluate(lookAt, [builds[i], L])); } catch (e) { errors++; console.log('ERROR', builds[i].name, L, String(e).slice(0, 300)); } if (rows.length) done.push([i, builds[i], rows]); }
    await browser.close(); }));
  done.sort((a, b) => a[0] - b[0]); fs.mkdirSync(outDir, { recursive: true });
  const rows = done.flatMap(d => d[2]).filter(r => levels.includes(r.L)), list = l => l.join(', '), say = r => [r.bad.length && `RULES: ${list(r.bad)}`, r.lost.length && `doesn't work: ${list(r.lost)}`, r.empty.length && `empty: ${list(r.empty)}`, r.dropped.length && `planned feats left out: ${list(r.dropped)}`, r.feats.length && `feats: ${list(r.feats.map(x => `${x.lvl} ${x.n}`))}`, r.picks.length && `picks: ${list(r.picks.map(x => `${x.label}: ${x.n}`))}`, Object.keys(r.spells).length && `spells: ${list(Object.entries(r.spells).map(([k, v]) => `${k}: ${v}`))}`, r.gold && `gold not spent: ${r.gold}%`].filter(Boolean);
  const full = r => !say(r).length, top = Math.max(...levels), ends = rows.filter(r => r.L === top);
  fs.writeFileSync(path.join(outDir, 'open.md'), `# What the plans leave open\n\n${ends.filter(full).length} of ${ends.length} builds are planned to level ${top}. What stands here was picked by Quick build, or needs a correction.\n\n` + done.map(([, b, rs]) => [b, rs.filter(r => levels.includes(r.L) && !full(r))]).filter(x => x[1].length).map(([b, rs]) => `## ${b.name} (${b.from})\n${rs.map(r => `- level ${r.L}\n${say(r).map(t => `  - ${t}`).join('\n')}`).join('\n')}\n`).join('\n'));
  fs.writeFileSync(path.join(outDir, 'open.json'), JSON.stringify(rows.map(({ all, ...r }) => r), null, 1));
  if (draft) { const out = {}; for (const [, b, rs] of done) (out[b.from] = out[b.from] || {})[b.name] = draftOf(rs); fs.writeFileSync(path.join(outDir, 'draft.json'), '{\n' + Object.entries(out).map(([from, l]) => `${JSON.stringify(from)}: {\n${Object.entries(l).map(([n, p]) => `  ${JSON.stringify(n)}: ${JSON.stringify(p)}`).join(',\n')}\n}`).join(',\n') + '\n}\n'); }
  const wrong = rows.filter(r => r.bad.length || r.lost.length).length; console.log(`${builds.length} builds, ${ends.filter(full).length} planned to level ${top}, ${wrong} rows with something that doesn't work, ${errors} errors`); process.exit(wrong || errors ? 1 : 0);
})();
function lc(s) { return String(s).toLowerCase(); }
