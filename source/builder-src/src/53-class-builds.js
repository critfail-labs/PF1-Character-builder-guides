/* ---------- Class builds: the suggested builds of a class ----------
   Under a class stand about as many strong builds as fun ones, not every plan of its guide: the top quarter of the class in
   the simulations (each build measured at its own job), and unusual ones from the rest. The lists are data
   (53-class-builds-data.js, written by tools/class_builds.py):
     CLASS_BUILDS { class: [{ n, from, mix, why, score, ranks, race, w, sharp }] }, strong ones first
                    from: the guide's file name, 'workshop' (53-workshop-data.js) or 'ready' (51-ready-data.js)
                    mix: 'strong' or 'fun'; why: one line for the player; score: percentile in the class; ranks: the same at each of RANK_LEVELS; race: kind of made race (52-plan-race.js); w, sharp: tunedPlan()
     PLAN_FIXES   { guide file: { plan: { levels: { 9: text }, build: { Race: text }, say: [[was, now]] } } }: picks and sentences
                    of a guide's plan that the rules don't allow, set right when the guide is opened (fullGuide): levels and build rows are replaced, say swaps a wording in the
                    build rows, items and running text. The PDF stays as printed.
   Plans that are on the list no more are its legacy builds (53-legacy.js); a character made from one still opens with its plan. A class without a list shows its guide's plans, as before. */

/** The class a list is written under: the versions of one class share it (Barbarian, Barbarian (Unchained)). */
function listClass(cls) {
  if (CLASS_BUILDS[cls]) return cls;
  const g = (D.guides[cls] || []).find(g => g.kind !== 'prestige'); return g && (g.classes || []).find(c => CLASS_BUILDS[c]);
}
/** The list for a class. */
const classList = cls => CLASS_BUILDS[listClass(cls)] || [];
/** Its builds as this copy has them: [{ key, n, mix, why, note, score, ranks, race, g, bp } or the same with ready]; one that is missing is
    left out. list: other rows of the same format (legacyList). */
function classPlans(cls, list = classList(cls)) {
  return list.flatMap(b => {
    const own = { key: 'class|' + b.n, n: b.n, mix: b.mix, why: b.why || '', note: b.note || '', score: b.score, ranks: b.ranks, race: b.race || '', r: 0 };
    if (b.from === 'ready') { const ready = readyBuild(b.n); return ready ? [{ ...own, ready, bp: { name: ready.n, pitch: ready.pitch } }] : []; }
    const w = b.from === 'workshop' && WORKSHOP.find(x => x.n === b.n), g = w ? workshopGuide(w) : D.guide_list.find(x => x.guide === b.from); if (!g || (b.from === 'workshop' && !w)) return [];
    const plan = w ? workshopPlan(w) : (fullGuide(g).build_paths || []).find(p => p.name === b.n); if (!plan) return [];
    return [{ ...own, g, bp: b.w || b.sharp ? tunedPlan(plan, b) : plan }];
  });
}
const planClasses = (bp, cls) => Array.isArray(bp.classes) && bp.classes.length ? classTally(bp.classes) : cls;
/** Rows for the Start tab's list: strong ones, then fun ones, then the legacy builds if they are shown. */
function classBuildRows(cls) {
  const row = p => { const text = p.why || p.bp.pitch || '', what = p.ready ? classTally(p.ready.pick.classLevels) : planClasses(p.bp, cls), rank = [`class|${cls}|${p.n}`, p.ranks, cls]; // 53-build-ranks.js
    return `<tr data-q="${esc(lc([p.n, p.mix || 'legacy', what, text, p.bp.pitch, (p.bp.tags || []).join(' ')].join(' ')))}"><td><button class="btn pri" style="white-space:nowrap" data-act="classBuild" data-cls="${esc(cls)}" data-n="${esc(p.n)}" title="Build it at level ${C.level}, ready to play">Build it</button></td><td><b>${esc(p.n)}</b> <span class="small mut">${p.mix || ''}</span>${p.mix ? '' : LEGACY_CHIP}${rankBtn(...rank)}<div class="small mut">${esc(what)} · ${esc(text)}</div>${legacyNote(p)}${rankBox(...rank)}</td><td class="n">1–20</td><td class="small">${buildGuideBtn(p)} ${p.g && p.bp.page ? gLink(p.bp.page, p.g.title.replace(/ \(MF1\)$/, '') + ' p.' + p.bp.page, p.g) : 'Tested build'}</td></tr>`; };
  const all = classPlans(cls); return [...['strong', 'fun'].flatMap(m => all.filter(p => p.mix === m).map(row)), legacyRows((LEGACY_CLASS_BUILDS[listClass(cls)] || []).length, () => legacyPlans(cls).map(row))];
}
/** The class's own plans in the "Start from a guide" list are replaced by its class builds, unless every plan is asked for. */
const classBuildsShown = cls => !TPL_ALL && classList(cls).length > 0;
function classBuildAct(t) {
  const p = [...classPlans(t.dataset.cls), ...legacyPlans(t.dataset.cls)].find(x => x.n === t.dataset.n); if (!p) return;
  if (p.ready) loadReady(p.ready); else qbBuildPlan(p.g, p.bp, PLAN_RACE + p.race);
}
/** A guide's plans with PLAN_FIXES put in; called once per guide, when its full text is unpacked. */
function fixPlans(g) {
  const fixes = PLAN_FIXES[g.guide]; if (!fixes) return;
  for (const bp of g.build_paths || []) { const f = fixes[bp.name]; if (!f) continue;
    const say = t => (f.say || []).reduce((s, [was, now]) => s.replace(was, () => now), t);
    const put = (rows, at, name) => { for (const [k, text] of Object.entries(at || {})) { const had = rows.find(x => String(x[name]) === k); if (had) had.text = text; else rows.push({ [name]: name === 'lvl' ? +k : k, text }); } };
    if (f.levels) { put(bp.levels = bp.levels || [], f.levels, 'lvl'); bp.levels.sort((a, b) => a.lvl - b.lvl); }
    put(bp.build = bp.build || [], f.build, 'what');
    for (const k of ['pitch', 'round', 'online', 'eitr']) if (typeof bp[k] === 'string') bp[k] = say(bp[k]);
    for (const x of bp.build) if (typeof x.text === 'string') x.text = say(x.text);
    for (const x of bp.items || []) if (typeof x.why === 'string') x.why = say(x.why);
    if (Array.isArray(bp.weak_points)) bp.weak_points = bp.weak_points.map(x => typeof x === 'string' ? say(x) : x);
  }
}
