/* ---------- companion guides (Companion tab) ----------
   Tested builds and a guide for a class's creature. The records come from companion-guides/ (tools/companion_guides.py has the
   text format) and lie beside the build guides (53-build-guides.js), whose layout they share. The small part in the index,
   bgIndex().comp, is enough for the card:
     { key: { at, kind: a row of GUIDE_KINDS (none: animal), for: [classes] (none: all), role, profile: only while this
       character is picked (58-character-profiles.js), builds: [{ n, on: the creature, say, feats: [[level, name, name with The
       Elephant in the Room]], raises: { level: ability }, tricks, arch: [archetypes], picks: [[level, field, value]], cast }],
       cast: [[from, to, when, spells]], foe: only when not bgIndex().foe } }
   Guides of a character come first, each with its own card. All others share one box: a drop-down with every ready build this
   character may have, one press to use it, what to cast now, and yours beside the guide's numbers.

   GUIDE_KINDS: one row for each kind of creature; a new kind = one row in its own file, and guideCards(kind, R) in its card.
     word           what the page calls it
     level(R)       its level (0: this character has none)
     now()          the creature chosen, as the guides name it ('' none yet)
     may(build)     whether this character may have the build's creature
     lend()         the class whose guides are shown too, after those for the character's own classes (left out or '': none)
     state()        its part of the character (a plain object), put(state) sets it
     make(build, level, was)   that part with the build on it; what the player owns (name, gear) stays
     calc(R)        its numbers as it is now
     rows(c, foe)   the comparison: [[label, text]]
     picksText(build)   its picks as HTML for the guide's page (left out: "level value" for each) */
const GUIDE_KINDS = {
  animal: {
    word: 'companion', level: R => (R.comp && R.comp.eff) || 0, now: () => C.comp.kind || '',
    may: b => { const r = COMP.get(lc(b.on)); return !!r && !compBarred(r) && companionUsual(r) && (b.arch || []).every(n => !((COMP_ARCH_RULES[n] || {}).req || (() => ''))(parseComp(r))); },
    lend: () => anyAnimal() ? 'Druid' : '', state: () => C.comp, put: v => { C.comp = v; }, make: animalBuild, calc: R => companionCalc(R),
    rows: (c, foe) => [['Attacks', compAttackText(c)], [`Full attack against AC ${foe[0]}`, fullAttackAverage(c.attacks, foe[0]).toFixed(1) + ' damage'], ['AC / hit points', `${c.ac.total} / ${c.hp.faq}`],
      ['Fort / Ref / Will', ['fort', 'ref', 'will'].map(k => sgn(c.save[k].total)).join(' / ')], ['Initiative', sgn(c.init.total)], ['Maneuvers (CMB / CMD)', `${sgn(c.cmb)} / ${c.cmd}`]],
  },
};
const companionGuides = () => Object.entries(bgIndex().comp || {}).map(([key, g]) => ({ key, kind: 'animal', ...g }));
/** The class levels a guide's spells go by, and whether it is written for this character. */
const guideOwner = g => (g.for || []).reduce((t, c) => Math.max(t, levelsOf(c)), 0);
/** The guides open to this character. */
const companionGuidesHere = kind => { const p = profileOf(); const all = companionGuides().filter(g => g.kind === kind), K = GUIDE_KINDS[kind], lent = K.lend && K.lend();
  return [...all.filter(g => g.profile ? p && p.id === g.profile : !g.for || guideOwner(g)), ...(lent ? all.filter(g => !g.profile && g.for && g.for.includes(lent) && !guideOwner(g)).map(g => ({ ...g, lent, role: `More: ${lc(g.role || guideName(g))} (written for ${lc(lent)}s)` })) : [])]; };
const guideName = g => g.key.split('|')[1];
/** A build's feats at a level, with those The Elephant in the Room makes better picks while it is on. */
const guideFeats = (b, level) => b.feats.filter(([l]) => l <= level).map(([, n, eitr]) => C.eitr && eitr || n);
/** The companion with a build at a level. Gear, tricks and the name stay. */
function animalBuild(b, level, was = C.comp) {
  const same = was.kind === b.on, raises = Object.fromEntries(Object.entries(b.raises).filter(([l]) => +l <= level)), may = D.companion_table[level - 1][7];
  return { ...was, kind: b.on, arch: b.arch || (same && was.arch) || [], incs: raises, feats: guideFeats(b, level).slice(0, may), tricks: was.tricks || b.tricks };
}
/** What a kind's numbers would be with another creature in the place of this one. */
function calcWith(state, R, K = GUIDE_KINDS.animal, f = c => c) {
  const { art, token, ...rest } = C; // on a copy: looking at a build must not change the character
  return withChar(structuredClone(rest), () => { const was = K.state(); K.put(state); try { return f(K.calc(R)); } finally { K.put(was); } }); // put back too: a cohort's state isn't in the character
}
/** Average damage of one full attack against an armor class: natural 1 and 20, a critical hit on a 20. */
function fullAttackAverage(attacks, ac) {
  const one = a => {
    const m = /^(\d+)d(\d+) ([+−-]\d+)/.exec(a.dmg); if (!m) return 0;
    const p = Math.min(.95, Math.max(.05, (21 + a.atk - ac) / 20)), hit = Math.max(1, m[1] * (+m[2] + 1) / 2 + +m[3].replace('−', '-'));
    return (/^\d+/.exec(a.n) || [1])[0] * hit * p * (1 + .05);
  };
  let sum = 0, last = 0; // "gore or 2 hooves": the better of the two
  for (const a of attacks) if (!a.ranged && a.dmg) { const v = one(a); if (a.or) { sum += Math.max(0, v - last); last = Math.max(v, last); } else { sum += v; last = v; } }
  return sum;
}
/** Yours and the build's side by side; '' while it is another creature. */
function guideCompare(g, b, K, R, level) {
  if (K.now() !== b.on) return '';
  const foe = (g.foe || bgIndex().foe)[level], now = K.rows(K.calc(R), foe), then = calcWith(K.make(b, level, K.state()), R, K, c => K.rows(c, foe)), all = now.map(([n, v], i) => [n, v, then[i][1]]);
  if (all.every(r => r[1] === r[2])) return '<p class="small"><b>Yours has the same numbers as the guide\'s build.</b></p>';
  return `<table class="cmp small"><tr><th></th><th>Yours now</th><th>The guide's build</th></tr>${all.map(([n, a, x]) => `<tr${a === x ? '' : ' class="diff"'}><th>${esc(n)}</th><td>${a}</td><td>${x}</td></tr>`).join('')}</table>
    <p class="small mut">Both with the gear you marked for the ${K.word}, without your spells and without Risky Strike. AC ${foe[0]} is the usual monster of this level.</p>`;
}
const guideCast = (g, b, level) => { const L = guideOwner(g) || level, of = guideOwner(g) ? `${lc(g.for.find(c => levelsOf(c) === L))} level ${L}` : `level ${level}`;
  return `<div class="small">${g.lent ? `A ${lc(g.lent)} casts` : 'Cast'} on it at ${of}: ${(b.cast || g.cast || []).filter(([a, z]) => a <= L && L <= z).map(([, , when, what]) => `<b>${esc(lc(when))}</b> ${esc(what)}`).join(' · ')}</div>`; };
/** One build of a guide: its line, buttons, spells and comparison. id: how a press finds it again, "place in builds;guide key". */
const guideId = (g, i) => `${i};${g.key}`, guideById = id => { const [, i, key] = /^(\d+);(.*)$/.exec(id) || [], g = companionGuides().find(x => x.key === key); return g && g.builds[i] ? { g, b: g.builds[i], K: GUIDE_KINDS[g.kind] } : null; };
const guideButtons = (g, i, K) => `<button type="button" class="btn small pri" data-compuse="${esc(guideId(g, i))}" title="Puts this build on the ${K.word}, up to its present level. Its gear and name stay. Undo takes it back.">Use this build</button> <button type="button" class="btn small" data-bguide="${esc(g.key)}">Guide</button>`;
let GUIDE_SEEN = {}; // kind -> the build looked at in the drop-down
/** The build the box starts with: the one looked at last, else the one closest to the creature there is, else the first. */
function guideStart(kind, list, K, level) {
  const seen = list.find(x => guideId(x.g, x.i) === GUIDE_SEEN[kind]); if (seen) return seen;
  const has = new Set((K.state().feats || []).map(lc)), near = x => (x.b.on === K.now()) * 100 + guideFeats(x.b, level).filter(n => has.has(lc(n))).length;
  return list.reduce((a, x) => near(x) > near(a) ? x : a, list[0]);
}
function guideCards(kind, R) {
  const K = GUIDE_KINDS[kind], level = K.level(R); if (!level) return '';
  const all = companionGuidesHere(kind), own = all.filter(g => g.profile), rest = all.filter(g => !g.profile).flatMap(g => g.builds.map((b, i) => ({ g, b, i })).filter(x => K.may(x.b)));
  let h = own.map(g => `<div class="issue ok" data-compguide="${esc(g.key)}"><b>${esc(guideName(g))}</b> <span class="small mut">written for ${esc(profileOf().name)}</span> ${guideButtons(g, 0, K)}${guideCast(g, g.builds[0], level)}${guideCompare(g, g.builds[0], K, R, level)}</div>`).join('');
  if (!rest.length) return h;
  const x = guideStart(kind, rest, K, level), roles = [...new Set(rest.map(y => y.g.role || guideName(y.g)))];
  return h + `<div class="issue ok" data-compguide="${kind}"><b>Ready builds</b> <select data-guidepick="${kind}" aria-label="Ready builds">${roles.map(r => `<optgroup label="${esc(r)}">${rest.filter(y => (y.g.role || guideName(y.g)) === r).map(y => `<option value="${esc(guideId(y.g, y.i))}"${y === x ? ' selected' : ''}>${esc(y.b.n)} (${esc(y.b.on)})</option>`).join('')}</optgroup>`).join('')}</select>
    ${guideButtons(x.g, x.i, K)}<div class="small">${esc(x.b.say || '')} <span class="mut">Guide: ${esc(guideName(x.g))}.</span></div>${guideCast(x.g, x.b, level)}${guideCompare(x.g, x.b, K, R, level)}</div>`;
}
/** The builds of a guide, for its page (53-build-guides.js); '' for a guide made for one creature. */
function guideBuildsHtml(g, T) {
  if ((g.builds || []).length < 2) return ''; const feats = (b, name) => b.feats.map(x => `${x[0]} ${esc(name(x))}`).join(', '), own = GUIDE_KINDS[g.kind || 'animal'].picksText;
  return `<h2>The ready builds</h2><div class="bg-wide"><table class="bg-set">${g.builds.map(b => `<tr><th>${esc(b.n)}<br><span class="small">${esc(b.on)}</span></th><td>${b.say ? T(b.say) + (/[.!?]$/.test(b.say) ? ' ' : '. ') : ''}${b.feats.length ? `<b>Feats:</b> ${feats(b, x => x[1])}.` : ''}${b.feats.some(x => x[2]) ? ` <b>With The Elephant in the Room:</b> ${feats(b, x => x[2] || x[1])}.` : ''}${Object.keys(b.raises).length ? ` <b>Raises:</b> ${Object.entries(b.raises).map(([l, a]) => `${l} ${a}`).join(', ')}.` : ''}${b.arch ? ` <b>Archetype:</b> ${esc(b.arch.join(', '))}.` : ''}${own ? own(b) : (b.picks || []).length ? ` <b>Picks:</b> ${b.picks.map(([l, f, v]) => `${l} ${esc(v)}`).join(', ')}.` : ''}</td></tr>`).join('')}</table></div>`;
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-compuse]'); if (!b) return; const x = guideById(b.dataset.compuse); if (!x) return;
  confirmReplace(); x.K.put(x.K.make(x.b, x.K.level(R), x.K.state())); render();
});
document.addEventListener('change', e => { const s = e.target.closest('[data-guidepick]'); if (s) { GUIDE_SEEN[s.dataset.guidepick] = s.value; render(); } });
