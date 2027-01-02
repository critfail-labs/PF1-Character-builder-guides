/* ---------- guided steps ----------
   Every tab is a step. For each step the builder lists what is still to fill in (todo) and how to decide
   (advice), and the tab bar shows ✓ or the number left.

   todo items: { tab, t: text, done: bool, focus?: CSS selector to jump to }
   - STEP_TODO[tab](R, O) gives the general items for a tab.
   - Class modules add their own with the hook todo(R, n) (items carry their tab). Keep class knowledge there.
   advice: STEP_ADVICE[tab](R, todo) returns HTML for the "How to decide" box. It uses, in order: the guide build
   path this character came from (its entry for this step), then the guide's top-rated options for the step.
   Only the current tab's advice is built, so the work per render stays small. */

const PREFS_KEY = 'pf1-builder-prefs';
const PREFS = (() => { try { return Object.assign({ howto: true }, JSON.parse(localStorage.getItem(PREFS_KEY) || '{}')); } catch (e) { return { howto: true }; } })();
const savePrefs = () => { try { putLocal(PREFS_KEY, JSON.stringify(PREFS)); } catch (e) { } };
/* The folds with data-keep that are open (65-ui-kit.js); the first time only the class buttons are. */
if (!Array.isArray(PREFS.folds)) PREFS.folds = ['classPick'];
for (const id of PREFS.folds) HELP_OPEN.add(id);
function keepFold(id, open) { if (PREFS.folds.includes(id) === open) return; PREFS.folds = open ? [...PREFS.folds, id] : PREFS.folds.filter(x => x !== id); savePrefs(); }

const pbSpent = pb => ABIL.reduce((t, a) => t + (D.pb_costs[+pb[a]] ?? 0), 0);
/** The point buy as it stands: { spent, over (points above the budget; below 0: still to spend), outside: abilities with a score no points can buy }. */
function pointBuyNow() {
  const spent = pbSpent(C.pointBuy), v = a => +C.pointBuy[a];
  return { spent, over: spent - C.pbBudget, outside: ABIL.filter(a => D.pb_costs[v(a)] == null) };
}
const openFeatSlots = () => featSlots().filter(s => s.bonus == null && !s.fixed && !C.feats[s.key]);
/** No attack at all: no weapon row, no fists or claws of its own, no blast. Who casts spells can do without. */
const unarmed = R => !R.attacks.length && !(R.casterCalc || []).length;
const nth = n => { const s = ['th', 'st', 'nd', 'rd'], v = n % 100; return n + (s[(v - 20) % 10] || s[v] || s[0]); };
// spell levels that still have open "known" (spontaneous) or "prepared" places: [{ s, have, of }]
function openSpellLevels(R) {
  const out = [];
  for (const K of R.casterCalc || []) {
    const book = C[K.SB.spont ? K.store.spells : K.store.prepared] || {};
    for (const s of Object.keys(K.spd).map(Number).sort((a, b) => a - b)) {
      const of = K.SB.spont ? (K.known[s] ? K.known[s].base + K.known[s].extra : 0) : (typeof K.spd[s].total === 'number' ? K.spd[s].total - (K.slotLabel === 'school' ? 0 : (K.spd[s].dom || 0)) : 0);
      const have = (book[s] || []).length; if (of > have) out.push({ s, have, of, cls: (R.casterCalc.length > 1 ? K.ci.cls + ' ' : '') });
    }
  }
  return out;
}

const STEP_TODO = {
  start(R) { return [
    { t: 'Choose a class', done: true },
    ...(C.gestalt ? [{ t: 'Choose the gestalt second class', done: gestaltOn(), focus: '[data-p="cls2"]' }] : []),
    { t: 'Name the character', done: !!C.name && !/^New /.test(C.name), focus: '[data-p="name"]' },
    { t: 'Set an alignment', done: !!C.alignment, focus: '[data-p="alignment"]' },
  ]; },
  race(R) {
    const r = C.race, open = racePicksOpen(), skills = racePicks().some(p => p.sp.n) ? [{ t: 'Make the choices of your racial traits', done: !open.length, focus: open.length ? `[data-p^="race.picks.${open[0].n}"]` : '' }] : [];
    if (r.mode === 'standard') return [{ t: 'Choose a race', done: !!r.std, focus: '[data-p="race.std"]' }, ...skills, ...(pointsOn() ? [{ t: `Stay within ${raceLimit()} RP (now ${rpTotal().tot})`, done: rpTotal().tot <= raceLimit() }] : [])];
    const rp = rpTotal().tot, lim = +r.rpLimit || 25;
    return [{ t: 'Choose a standard race, or build a custom one', done: r.traits.length > 0 || rp > 0 }, ...skills, { t: `Stay within ${lim} RP (now ${rp})`, done: rp <= lim }];
  },
  abil() { const pb = pointBuyNow(); return [{ t: pb.over > 0 ? `Too many points spent: ${pb.over} over the budget (${pb.spent} of ${C.pbBudget})` : `Spend the point buy (${pb.spent} of ${C.pbBudget})`, done: !pb.over },
    ...(pb.outside.length ? [{ t: `Not a score points can buy: ${pb.outside.join(', ')} (7 to 18 before race)`, done: false }] : [])]; },
  class() { return prestigeEntries().filter(E => E.bad.length).map(E => ({ t: `${E.cls}: you don't qualify yet (${E.bad.length} requirement${E.bad.length > 1 ? 's' : ''} missing)`, done: false })); },
  skills(R) { const left = ranksLeftText(R); return [{ t: `Spend skill ranks (${left || '0 left'})`, done: !left }, languageTodo()]; },
  feats(R, O) {
    const open = openFeatSlots(); const bad = O.filter(o => o.bad && /^feat:/.test(o.id)).length;
    return [
      { t: open.length ? `Fill ${open.length} feat slot${open.length > 1 ? 's' : ''} (first at level ${open[0].lvl})` : 'Fill the feat slots', done: !open.length },
      { t: bad ? `${bad} feat${bad > 1 ? 's' : ''} with prerequisites not met` : 'Feat prerequisites met', done: !bad },
      ...repeatedFeats().map(l => ({ t: `${l.n} is taken ${l.copies.length} times: swap one for another feat`, done: false })),
      ...bareWeaponFeats().map(f => ({ t: `Choose the weapon for ${f.n}`, done: false, focus: '[data-wfeat]' })),
      ...featPicksOpen().map(f => ({ t: `Make the choice for ${f.n.replace(/\s*\(.*\)$/, '')} (${featPickSpec(f.n).what})`, done: false, focus: '.issue [data-fpick],.issue [data-fpopen]' })),
    ];
  },
  traits() {
    const S = traitSummary();
    return [{ t: S.over ? `${S.n - S.of} trait${S.n - S.of > 1 ? 's' : ''} too many (${S.of} allowed)` : `Pick ${S.of} traits (${S.n} chosen)`, done: S.n === S.of, focus: '#tbq' },
      { t: S.bad ? `${S.bad} trait problem${S.bad > 1 ? 's' : ''} (category, race or repeat)` : 'Trait rules met', done: !S.bad }];
  },
  spells(R) { const open = openSpellLevels(R); return [{ t: open.length ? `Choose spells: ${open.map(o => `${o.cls}${nth(o.s)}-level ${o.have}/${o.of}`).join(', ')}` : 'Choose spells for each level', done: !open.length }, ...daySpellTodo(),
    ...(R.casterCalc || []).map(K => [K, offListSpells(K)]).filter(([, l]) => l.length).map(([K, l]) => ({ t: `${l.map(([n]) => n).join(', ')}: not a spell your ${lc(K.ci.cls)} can have there`, done: false }))]; },
  gear(R) {
    const w = R.wealth, left = w.left;
    return [{ t: left < 0 ? `Over budget by ${gp(-left)}` : `Spend wealth (${gp(left)} left)`, done: left >= 0 && left <= Math.max(1000, w.budget * 0.05) },
      ...(unarmed(R) ? [{ t: 'Choose a weapon: there is no attack on the sheet yet', done: false }] : []), ...itemSkillTodo()];
  },
  bond() { return []; },
  rulings(R, O) { const n = O.filter(o => !o.done).length; return [{ t: n ? `Record a decision for ${n} open item${n > 1 ? 's' : ''}` : 'Every open item has a decision', done: !n }]; },
};

// all todo items, grouped by tab
function stepTodos(R, O) {
  const by = {}; for (const [k] of TABS_NOW()) by[k] = STEP_TODO[k] ? STEP_TODO[k](R, O) : [];
  hookAll('todo', (f, n) => { for (const it of f(R, n) || []) (by[it.tab] = by[it.tab] || []).push(it); });
  return by;
}

/* ---- advice ---- */
// the guide build path this character was started from, if any
function followedPath() {
  const t = C.template; if (!t || t.path == null) return null;
  const g = fullGuide(D.guide_list.find(x => x.guide === t.guide)); return g ? (g.build_paths || []).find(b => b.n === t.path) || workshopByKey(t.path) : null;
}
const pathSays = (re) => { const bp = followedPath(); if (!bp) return ''; const txt = (bp.build || []).filter(x => re.test(x.what)).map(x => `<b>${esc(x.what)}:</b> ${esc(x.text)}`).join('<br>'); return txt ? `<p class="small"><span class="pill p-check">YOUR BUILD PATH</span> ${esc(bp.name)}<br>${txt}</p>` : ''; };
// the guide's best-rated options of some kinds: [{ kind, n, r }]
// the best options of some kinds, in list order (build-path picks first, then by stars; 25-ratings.js): [{ kind, n, r }]
function topRated(kinds, { n = 5, skip = () => false } = {}) {
  const out = []; if (plainMode()) return out;
  for (const x of RLIST) {
    if (!kinds.includes(x.kind)) continue;
    const r = rating(x.kind, x.n); if (!r || !r.rating || r.removed || skip(x.n, x.kind) || adviceBarred(x.kind, x.n)) continue;
    out.push({ kind: x.kind, n: x.n, r });
  }
  const sc = new Map(out.map(x => [x, rankInfo(x.kind, x.n).score]));
  return out.sort((a, b) => sc.get(a) - sc.get(b) || a.n.localeCompare(b.n)).slice(0, n);
}
const ratedList = (list, btn) => list.length ? `<ul class="small picksrow">${list.map(x => `<li>${sq(x.r)} ${abilityFold(x.n, x.r.note, ' ' + fitTag(x.kind, x.n))} ${btn ? btn(x) : ''}</li>`).join('')}</ul>` : '';
const useBtn = (act, attrs) => `<button class="btn use" data-act="${act}" ${Object.entries(attrs).map(([k, v]) => `data-${k}="${esc(v)}"`).join(' ')}>Use</button>`;

// best-rated feats the character qualifies for at a slot, not already taken
function featSuggestions(slot, n = 5) {
  // feats whose every prerequisite the builder can confirm come first; ones with a "?" check come after
  const sure = [], maybe = [], held = new Set(chosenFeats().flatMap(f => [lc(f.n), lc(f.n.replace(/\s*\(.*\)$/, ''))])); let tried = 0; // read once: hasFeat goes through every slot again
  for (const x of topRated(['feat'], { n: 80, skip: nm => held.has(lc(nm)) })) {
    const f = findFeat(x.n); if (!f || ++tried > 60) continue;
    const c = checkFeat(f.n, slot.lvl, slot); if (!c.bad.length) (c.check.length ? maybe : sure).push(x); if (sure.length >= n) break;
  }
  return sure.concat(maybe).slice(0, n);
}

// an item that can go on the gear list as it is (not a weapon/armor special ability or a material)
const buyable = n => { const f = findItem(n); return f && lc(f.n) === lc(n) && !/quality/.test(f.slot || '') && !/special material/i.test(f.cat || '') ? f : null; };

const STEP_ADVICE = {
  start() { return `<p class="small">Fastest: open the campaign settings and tick the rules your table uses, pick a class, then open a list under <b>Ready-made builds</b> and press <b>Build it</b>. Every later step shows that build's plan. Or press <b>New blank</b> and go through the steps.</p>`; },
  race() {
    return pathSays(/^race/i) + `<p class="small">Look for a +2 to your key ability (${keyAbil(C.cls)}) and a bonus that matches your role. The guide rates:</p>`
      + ratedList(topRated(['race']), x => D.races.some(r => r.n === x.n) ? useBtn('useRace', { n: x.n }) : '');
  },
  abil() {
    const k = keyAbil(C.cls);
    return pathSays(/score|abilit/i) + `<ul class="small tight"><li><b>${k}</b> is your key ability: 17 or 18 before racial bonus, and put every 4th-level increase here.</li><li>Con 12–14 for hit points and Fortitude.</li><li>Dex 12–14 for AC, Reflex and initiative unless you wear heavy armor.</li><li>Lower only what your class and role don't use (down to ${C.pbMin}).</li></ul>`;
  },
  class() {
    const kinds = [...new Set(RLIST.map(x => x.kind))].filter(k => !['race', 'trait', 'feat', 'spell', 'item', 'role', 'archetype', 'feature', 'prestige', 'multiclass', 'capstone', 'masterpiece', 'variant', 'trap', 'tactic', 'companion', 'companion-feat', 'companion-archetype', 'trick', 'form', 'familiar', 'familiar-archetype', 'bond', 'perform', 'performance'].includes(k));
    const KN = { domain: 'Domains', blessing: 'Blessings', bloodline: 'Bloodlines', wildblooded: 'Wildblooded', school: 'Schools', style: 'Combat styles', talent: 'Talents', discovery: 'Discoveries', edge: "Rogue's edge", awt: 'Advanced weapon training', aat: 'Advanced armor training', enemy: 'Favored enemies', terrain: 'Favored terrains', maneuver: 'Maneuver training', versatile: 'Versatile performance',
      amp: 'Phrenic amplifications', 'arcane-pick': 'Arcane spells', 'divine-pick': 'Divine spells', 'dazzling-feint': 'Dazzling feints', dipin: 'Dips into this class', dpower: 'Discipline powers', psitech: 'Psi-tech discoveries', cspell: 'Spells', efeat: 'Eidolon feats', 'eidolon-feature': 'Eidolon features', evolution: 'Evolutions', uevolution: 'Evolutions (unchained)', uform: 'Base forms (unchained)', subtype: 'Eidolon subtypes', uarchetype: 'Archetypes (unchained)',
      injection: 'Injections', kipower: 'Ki powers', strike: 'Style strikes', 'phantom-feat': 'Phantom feats', 'phantom-feature': 'Phantom features', power: 'Powers', ragepower: 'Rage powers', rtalent: 'Rogue talents', stare: 'Bold stares', ammo: 'Ammunition', mercy: 'Mercies', mystery: 'Mysteries', cruelty: 'Cruelties', hex: 'Hexes', 'shaman-hex': 'Shaman hexes', 'spirit-hex': 'Spirit hexes', anointing: 'Anointings', focus: 'Focus' };
    const kindName = k => KN[k] || k[0].toUpperCase() + k.slice(1).replace(/-/g, ' ') + (/s$/.test(k) ? '' : 's');
    let h = pathSays(/archetype|deity|domain|bless|school|bloodline|style|training|enem|terrain|talent|edge|performance/i);
    h += `<p class="small"><b>Archetype</b> (optional; core is fine):</p>` + ratedList(topRated(['archetype'], { n: 4, skip: n => C.archetypes.includes(n) || !ARCH.get(lc(n)) }));
    for (const k of kinds) { const l = topRated([k], { n: 3 }); if (l.length) h += `<p class="small"><b>${esc(kindName(k))}</b></p>` + ratedList(l); }
    return h;
  },
  bond() { return pathSays(/bond|companion/i) + `<p class="small">The guide rates these companions:</p>` + ratedList(topRated(['companion'], { n: 5 })); },
  skills(R) {
    return pathSays(/skill/i) + `<ul class="small tight"><li>One rank in a class skill gives +3 more, so spread ranks over the class skills you will use before stacking a cross-class skill.</li><li>Perception is the most rolled skill in most games.</li><li>${R.ranksAvail.perLevel} ranks per level from your class, plus Int modifier${R.ranksAvail.fcb ? ', plus favored class' : ''}.</li></ul>`;
  },
  feats(R) {
    const open = openFeatSlots(); let h = pathSays(/^feats/i);
    const bp = followedPath(); if (bp && open.length) { const lv = (bp.levels || []).find(l => l.lvl === open[0].lvl); if (lv) h += `<p class="small"><b>Path at level ${lv.lvl}:</b> ${esc(lv.text)}</p>`; }
    if (open.length) { const s = open[0]; const l = featSuggestions(s); if (l.length) h += `<p class="small">Best-rated feats you qualify for in the <b>${esc(s.why)}</b> slot:</p>` + ratedList(l, x => useBtn('putFeat', { k: s.key, n: findFeat(x.n).n })); }
    return h;
  },
  traits() {
    let h = pathSays(/^traits/i);
    if (traitSummary().n < traitAllowance().n) h += `<p class="small"><b>Traits</b> the guide rates:</p>` + ratedList(topRated(['trait'], { n: 4, skip: n => C.traits.some(t => lc(t.n) === lc(n)) }), x => TRAIT.get(lc(x.n)) ? useBtn('takeTrait', { n: x.n }) : '');
    return h;
  },
  spells(R) { const o = openSpellLevels(R)[0]; return pathSays(/spell/i) + `<p class="small">${o ? `Start with ${nth(o.s)} level. ` : ''}The guide's rated spells for each level are in the <b>Guide picks</b> card on this tab: press + to add one.</p>`; },
  gear(R) {
    const own = new Set(C.gear.map(g => lc(g.item)));
    return `<p class="small">Common order of buys: weapon or armor enhancement, cloak of resistance, ring of protection, amulet of natural armor, then a headband or belt for your key ability. Keep a few hundred gp for consumables.</p>`
      + `<p class="small">Items the guide rates:</p>` + ratedList(topRated(['item'], { n: 6, skip: n => own.has(lc(n)) }), x => buyable(x.n) ? useBtn('addItem', { n: buyable(x.n).n }) : '');
  },
  rulings() { return `<p class="small">Each item needs a decision you can show your GM: RAW, a house rule, or a GM ruling. <b>ASK YOUR GM</b> items are questions for the table.</p>`; },
};

/* ---- the step card and tab badges ---- */
function stepCard(R, O, todos) {
  const T = TABS_NOW(); const i = T.findIndex(t => t[0] === tab); if (i < 0) return '';
  const items = todos[tab] || []; const left = items.filter(x => !x.done).length;
  const prev = T[i - 1], next = T[i + 1];
  let h = `<div class="card steps"><div class="row"><b>Step ${i + 1} of ${T.length}: ${esc(T[i][1])}</b> <span class="${left ? 'warn' : 'ok'}">${left ? left + ' to do' : '✓ done'}</span>
    <span style="margin-left:auto"></span>${clearTabBtn(tab)}${fillButton(tab, left)}${prev ? `<button class="btn" data-tab="${prev[0]}" title="Previous step ( [ )">← ${esc(prev[1])}</button>` : ''}${next ? `<button class="btn ${left ? '' : 'pri'}" data-tab="${next[0]}" title="Next step ( ] )">Next: ${esc(next[1])} →</button>` : ''}</div>`;
  if (tab === 'start') return h + startSteps(todos, items.filter(x => !x.done)) + '</div>';
  else if (items.length) h += `<ul class="todo">${items.map(x => `<li class="${x.done ? 'done' : ''}">${x.done ? '✓' : '○'} ${x.focus && !x.done ? `<a href="#" data-focus="${esc(x.focus)}">${esc(x.t)}</a>` : esc(x.t)}</li>`).join('')}</ul>`;
  const adv = STEP_ADVICE[tab] && !plainMode() ? STEP_ADVICE[tab](R, items) : '';
  if (adv) h += `<details class="howto" ${PREFS.howto ? 'open' : ''}><summary>How to decide</summary>${adv}</details>`;
  return h + '</div>';
}
// the Start tab names the steps that are open, each a link; what is left in them and how to go about it is in a fold
function startSteps(todos, here) {
  const left = TABS_NOW().filter(([k]) => k !== 'start' && (todos[k] || []).some(x => !x.done)), adv = plainMode() ? '' : STEP_ADVICE.start();
  return `<p class="small stepline">${here.length + left.length ? `<b>Still open:</b> ${here.map(x => `<a href="#" data-focus="${esc(x.focus)}">${esc(x.t)}</a>`).join('')}${left.map(([k, n]) => `<a href="#" data-tab="${k}">${esc(n)}</a>`).join('')}` : '<span class="ok">✓ Every step is done.</span>'}</p>
   <details class="howto" data-fold="allSteps" data-keep ${HELP_OPEN.has('allSteps') ? 'open' : ''}><summary>What is left in each step</summary>${overview(todos)}${adv}</details>`;
}
function overview(todos) {
  const T = TABS_NOW().filter(t => t[0] !== 'start');
  return `<ul class="todo stepgrid">${T.map(([k, n]) => { const l = (todos[k] || []).filter(x => !x.done); return `<li class="${l.length ? '' : 'done'}"><a href="#" data-tab="${k}">${l.length ? '○' : '✓'} ${esc(n)}</a>${l.length ? `<span class="small">${l.map(x => esc(x.t)).join('; ')}</span>` : ''}</li>`; }).join('')}</ul>`;
}
const tabBadge = (k, todos) => { if (k === 'start' || k === 'rulings') return ''; const l = (todos[k] || []).filter(x => !x.done).length; return l ? `<span class="dot warn">${l}</span>` : (todos[k] || []).length ? '<span class="tick">✓</span>' : ''; };
