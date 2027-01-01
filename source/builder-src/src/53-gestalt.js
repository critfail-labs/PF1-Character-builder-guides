/* ---------- Gestalt builds ----------
   Tested characters of two classes at once, suggested only while the Gestalt switch is on (12-classes.js has the rule).
   The data (53-gestalt-data.js, written by tools/gestalt_builds.py):
     GESTALT_PLANS  rows like WORKSHOP (53-workshop-data.js) with the second class beside the first:
                      cls   the side whose gear kit and guide the character follows: the one with the weapon
                      cls2  the other side; lv, lv2 [[class, levels]...] when a side isn't 20 levels of its class
                      arch  archetypes of both sides
                      kit   the class whose gear kit is bought, when it isn't cls
                      pk    what it picks up to 20th level, as in PLAN_PICKS (54-plan-picks.js)
                    A plan stands here once, and is listed under both of its classes. Its name is its key everywhere, so it
                    must not be one of WORKSHOP's.
     GESTALT_LIST   [{ n, mix, why, score, ranks, race }]: what is suggested, 'strong' or 'fun'; the score is the place among
                    all gestalt builds, ranks the same at each of RANK_LEVELS.
   A plan that leaves the list stays in GESTALT_PLANS, so that characters made from it still open. */

/** The gestalt builds a class is part of, the strongest first; every one without a class. */
function gestaltPlans(cls = '') {
  const root = c => classRoot(c), want = cls && root(cls);
  return strongestFirst(GESTALT_LIST.flatMap(b => {
    const w = GESTALT_PLANS.find(x => x.n === b.n); if (!w || want && root(w.cls) !== want && root(w.cls2) !== want) return [];
    return [{ key: 'gestalt|' + b.n, n: b.n, mix: b.mix, why: b.why || '', score: b.score, ranks: b.ranks, race: b.race || '', r: 0, g: workshopGuide(w), bp: workshopPlan(w), w }];
  }));
}
const gestaltTally = w => [w.lv || [[w.cls, 20]], w.lv2 || [[w.cls2, 20]]].map(classTally).join(' // ');
/** The card on the Start tab: builds with the class on screen, the button for all the others. Those of both classes held are marked, and found by "your two classes". */
const GSHOW = { all: false };
function gestaltBuildsCard() {
  if (!C.gestalt || plainMode() || !GESTALT_LIST.length) return '';
  const mine = gestaltPlans(C.cls), shown = GSHOW.all ? gestaltPlans() : mine, other = c => classRoot(c) === classRoot(C.cls);
  const row = p => { const text = p.why || p.bp.pitch || '', what = gestaltTally(p.w), fits = gestaltOn() && [p.w.cls, p.w.cls2].some(other) && [p.w.cls, p.w.cls2].some(c => classRoot(c) === classRoot(C.cls2));
    const rank = [`gestalt|${p.n}`, p.ranks, 'gestalt']; // 53-build-ranks.js
    return `<tr data-q="${esc(lc([p.n, p.mix, what, p.w.arch, text, p.bp.pitch, (p.bp.tags || []).join(' '), fits ? 'your two classes' : ''].join(' ')))}"><td><button class="btn pri" style="white-space:nowrap" data-act="gestaltBuild" data-n="${esc(p.n)}" title="Build it at level ${C.level}, ready to play">Build it</button></td><td><b>${esc(p.n)}</b> <span class="small mut">${p.mix}</span>${scoreText(p, 'gestalt')}${fits ? ' <span class="pill p-check">YOUR TWO CLASSES</span>' : ''}${rankBtn(...rank)}<div class="small mut">${esc(what)}${p.w.arch ? ` (${esc(p.w.arch)})` : ''} · ${esc(text)}</div>${rankBox(...rank)}</td><td class="small">${buildGuideBtn(p)}</td></tr>`; };
  const rows = shown.map(row);
  return section({ id: 'gestaltBuilds', name: `Gestalt builds ${GSHOW.all ? '' : `with ${esc(lc(C.cls))}`}`, pill: '<span class="pill p-house">VARIANT RULE</span>', now: `${shown.length} tested builds of two classes`, body: `
   <p class="small">Two classes at every level, tested against each other, the strongest first. ${GSHOW.all ? `<button class="btn" data-act="gestaltAll">Only with ${esc(lc(C.cls))} (${mine.length})</button>` : `<button class="btn" data-act="gestaltAll">All classes (${GESTALT_LIST.length})</button>`}</p>
   ${rows.length > 8 ? '<input type="search" data-gfilter placeholder="Search: a class, an archetype, archer, healer..." autocomplete="off" aria-label="Search the gestalt builds">' : ''}
   ${rows.length ? `<table>${rows.join('')}</table>` : `<p class="small">None with ${esc(lc(C.cls))} yet.</p>`}` });
}
function gestaltAct(t) {
  if (t.dataset.act === 'gestaltAll') { GSHOW.all = !GSHOW.all; return; }
  const p = gestaltPlans().find(x => x.n === t.dataset.n); if (p) qbBuildPlan(p.g, p.bp, PLAN_RACE + p.race);
}
document.addEventListener('input', e => { if (!e.target.matches || !e.target.matches('[data-gfilter]')) return;
  const words = lc(e.target.value).split(/\s+/).filter(Boolean); for (const tr of document.querySelectorAll('#gestaltBuilds tr[data-q]')) tr.hidden = !words.every(w => tr.dataset.q.includes(w)); });

/* ----- the gear of two classes ----- */
/** Whose kit is bought: the plan's word, else the monk's (armor ends its powers), else the first side's. '' for one class. */
function gestaltKitClass() {
  if (!gestaltOn()) return ''; const bp = followedPath(), held = [C.cls, C.cls2].filter(c => CLASS_KITS[c]);
  return bp && CLASS_KITS[bp.kitClass] ? bp.kitClass : held.find(c => /^Monk/.test(c)) || held[0] || '';
}
/* Armor each arcane class casts in without spell failure (class texts, "Weapon and Armor Proficiency"); the others not at all
   (full casters) or in light armor. sh: a shield as well. Alchemists' extracts, psychic and divine spells never fail. */
const CASTS_IN = { Wizard: 0, Sorcerer: 0, Witch: 0, Arcanist: 0, Bard: 1, Summoner: 1, Skald: 2, Bloodrager: () => hasArch('Steelblood') ? 3 : 2, Magus: () => (n => n >= 13 ? 3 : n >= 7 ? 2 : 1)(levelsIn('Magus')) }, CASTS_WITH_SHIELD = ['Bard', 'Skald'];
const arcaneSides = () => (R.casterCalc || []).filter(K => K.ci.kind === 'arcane').map(K => classRoot(K.ci.cls));
const castsIn = () => Math.min(3, ...arcaneSides().map(c => { const v = CASTS_IN[c] ?? 1; return typeof v === 'function' ? v() : v; }));
const castsWithShield = () => arcaneSides().every(c => CASTS_WITH_SHIELD.includes(c));
/** The armor set for a gestalt character whose other side can't use the kit's: '' none, 'light', 'medium', or null when the kit's is fine. */
function castingArmor(kit) {
  if (monkLevels() && !hasArch('Sohei')) return '';
  if (hasArch('Kensai') && levelsIn('Magus')) return Array(4).fill('Haramaki'); // fails spells in any other armor (Ultimate Combat pg. 55)
  const suit = kit.lines.find(l => l.arms === 'armor' && l.rec), kind = suit && (/^armor-(light|medium|heavy)/.exec(suit.rec.g) || [])[1], most = castsIn(); if (!kind || ['', 'light', 'medium', 'heavy'].indexOf(kind) <= most) return null;
  return most && Object.keys(NO_METAL).some(c => levelsIn(c, C.level)) ? Array(4).fill('Leather') : ['', 'light', 'medium'][most];
}
