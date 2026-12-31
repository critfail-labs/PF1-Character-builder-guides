/* ---------- The workshop: tuned plans and plans of our own ----------
   Under Play style (52-play-styles.js) stand two sorts of builds beside the guides' own:
     tuned plans   a guide's plan with one or two changes the fight simulations liked better: tunedPlan(bp, tune), with
                   tune = { w: 'Nodachi', sharp: true, race: 'tank' }: another weapon, sharper ability scores, another
                   kind of race (PLAN_RACES, 52-plan-race.js). The guide itself stays as written.
     workshop plans  whole plans that are in no guide (WORKSHOP, 53-workshop-data.js), written short and turned into the
                   shape of a guide's build path by workshopPlan(), so Quick build, the ratings and the step list treat
                   them like any other plan. */

/** The plan's scores with the points where they count: 18 in the best, 14 in Constitution and the second best, 12 in the
    next, 8 in the two lowest (25 points). '' when the plan doesn't give all six. */
function sharpScores(text) {
  const v = {}; for (const m of S(text).matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) (\d+)/g)) if (!(m[1] in v)) v[m[1]] = +m[2];
  if (Object.keys(v).length < 6) return '';
  const order = ABIL.slice().sort((a, b) => v[b] - v[a]), best = order[0], rest = order.slice(1); if (best !== 'Con') { rest.splice(rest.indexOf('Con'), 1); rest.unshift('Con'); }
  const buy = Object.fromEntries([best, ...rest].map((a, i) => [a, [18, 14, 14, 12, 8, 8][i]]));
  return `${ABIL.map(a => `${a} ${buy[a]}`).join(', ')} before racial changes. Every increase to ${best}.`;
}
/** A copy of a guide's plan with a tune's weapon and scores. The race is the caller's (qbBuildPlan). */
function tunedPlan(bp, tune) {
  let build = (bp.build || []).slice(), levels = bp.levels || [];
  if (tune.sharp) { const at = build.findIndex(x => /^(scores|abilit)/i.test(x.what)), text = at >= 0 && sharpScores(build[at].text); if (text) build[at] = { what: build[at].what, text }; }
  if (tune.w) {
    const was = planWeapons(bp).map(lc), swap = t => S(t).replace(WEAPON_FEAT_TEXT, (all, w) => was.includes(lc(weaponWritten(w))) ? all.replace(`(${w})`, `(${lc(tune.w)})`) : all);
    build = [{ what: 'Weapon', text: tune.w }, ...build.filter(x => !/^weapon/i.test(x.what)).map(x => ({ what: x.what, text: swap(x.text) }))]; levels = levels.map(l => ({ lvl: l.lvl, text: swap(l.text) }));
  }
  return Object.assign({}, bp, { name: `${bp.name}, tuned`, build, levels });
}
const workshopGuide = w => (D.guides[w.cls] || []).find(g => g.kind !== 'prestige') || D.guides[w.cls][0];
/** A plan of our own by its name: a workshop plan or a gestalt one (53-gestalt.js). */
const ownPlan = n => WORKSHOP.find(x => x.n === n) || GESTALT_PLANS.find(x => x.n === n);
/** A workshop plan by its key ("workshop:The Puddle", what C.template.path remembers), or null. */
const workshopByKey = key => { const w = ownPlan(S(key).replace(/^workshop:/, '')); return w && S(key).startsWith('workshop:') ? workshopPlan(w) : null; };
/** A workshop plan written out as a guide's build path. */
function workshopPlan(w) {
  const order = w.s.split(' '), spread = w.even ? [16, 16, 14, 12, 10, 8] : [18, 14, 14, 12, 8, 8], buy = w.buy || Object.fromEntries(order.map((a, i) => [a, spread[i]]));
  return { n: 'workshop:' + w.n, name: w.n, rating: 0, pitch: w.p, online: '', round: w.r, tags: w.st, multiclass: null, items: [], weak_points: [], eitr: '', ask_your_gm: [], page: 0, classes: w.lv || [[w.cls, 20]], ...(w.cls2 ? { classes2: w.lv2 || [[w.cls2, 20]], kitClass: w.kit || '' } : {}),
    build: [{ what: 'Race', text: w.std || 'Human' }, { what: 'Scores', text: `${ABIL.map(a => `${a} ${buy[a]}`).join(', ')} before racial changes. Every increase to ${order[0]}.` }, w.arch && { what: 'Archetype', text: w.arch }, w.w && { what: 'Weapon', text: w.w },
      { what: 'Traits', text: w.t || 'Reactionary' }, ...Object.entries(w.o || {}).map(([what, text]) => ({ what, text }))].filter(Boolean),
    levels: Object.entries(w.f).map(([lvl, text]) => ({ lvl: +lvl, text })) };
}
