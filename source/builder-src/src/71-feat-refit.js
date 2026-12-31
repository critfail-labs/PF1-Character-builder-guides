/* ---------- Fitting a feat plan to The Elephant in the Room ----------
   Guides plan by the published feats. eitrRefit() rewrites the character's feats for the house rules (only while C.eitr
   is on), over all 20 levels:
   1. a removed feat becomes the feat that took it over (Improved Trip -> Deft Maneuvers); a slot spent on a free feat, on
      a feat the class already gives, or on one held twice that way, comes free;
   2. each slot that came free takes the next later feat of the plan that is legal there, so the plan comes online sooner. A feat
      the plan could not fit into a slot ("From the build path") goes first;
   3. a feat whose new prerequisites the plan doesn't meet gets them (refitRepair): Precise Shot moves before Point-Blank Shot,
      Scorpion Stance is added before Gorgon's Fist and the feats after it move back a slot. What can't be had at all is left out.
   Used by Quick build, Quick start from a build path and the button on the Feats tab. Slots at the end can stay empty: the
   step list asks for those as usual. */
const FROM_PLAN = 'From the build path';
/** What a feat is worth in a slot under EitR: the feat itself, the one that took it over, or '' (free or gone). */
function eitrFeatNow(n) {
  if (!eitrSlotIssue(n)) return n;
  return EITR_FREE_SET.has(featBase(n)) ? '' : EITR_REMOVED.get(featBase(n)) || '';
}
/** "Weapon Focus (bastard sword)" for someone who can only use one as a two-handed martial weapon: exotic proficiency is no
    feat here, and the focus is for a whole weapon group anyway, so the group is named. */
function focusByGroup(n, s) {
  if (!WEAPON_CHOICE.test(featBase(n)) || !featParam(n) || !checkFeat(n, s.lvl, s).bad.some(x => /^Proficient/.test(x))) return n;
  return groupsOf(featParam(n)).map(g => `${n.replace(/\s*\(.*$/, '')} (${lc(g)})`).find(x => !checkFeat(x, s.lvl, s).bad.some(y => /^Proficient/.test(y))) || n;
}
/** Runs f on the whole 20-level plan of the character, whatever its level. */
function atFullLevel(f) {
  const l = C.level, outer = PLAN_FROM; C.level = 20; PLAN_FROM = outer || l;
  try { ensureLevels(); return f(); } finally { C.level = l; PLAN_FROM = outer; }
}
/** Returns { swapped: [[was, now]], freed: [names], moved: count, added, dropped: [names] }, or null when EitR is off. */
function eitrRefit() { return eitrOn() ? atFullLevel(eitrRefitPlan) : null; }
function eitrRefitPlan() {
  const out = { swapped: [], freed: [], moved: 0, added: [], dropped: [] }, open = () => featSlots().filter(s => !s.fixed).sort((a, b) => a.lvl - b.lvl);
  const nameIn = s => s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key] || '';
  const put = (s, n) => { if (s.bonus != null) C.bonusFeats[s.bonus].n = n; else if (n) C.feats[s.key] = n; else delete C.feats[s.key]; };
  const own = s => s.bonus != null && C.bonusFeats[s.bonus].why !== FROM_PLAN; // a bonus feat the player added stays theirs
  const wrongBefore = withPublishedFeats(() => new Set(open().filter(s => nameIn(s) && checkFeat(nameIn(s), s.lvl, s).bad.length).map(s => lc(nameIn(s))))); // the guide's own exceptions stay
  const held = new Set(featSlots().filter(s => s.fixed && !s.eitrFree).map(s => lc(s.fixed))), took = new Set(), empty = new Set();
  for (const s of open()) {
    const was = nameIn(s); if (!was || own(s)) continue;
    let now = focusByGroup(eitrFeatNow(was), s);
    if (now && now !== was) { // the feat that took over: once, and only where it is legal
      put(s, now); if (held.has(lc(now)) || checkFeat(now, s.lvl, s).bad.length) now = '';
      else { out.swapped.push([was, now]); took.add(lc(now)); }
    } else if (now && (took.has(lc(now)) || featGivenBy(now, 20))) now = '';
    put(s, now); if (now) held.add(lc(now)); else { out.freed.push(was); if (s.bonus == null) empty.add(s.key); }
  }
  const fill = () => { for (const s of open()) { if (!empty.has(s.key) || nameIn(s)) continue; // a slot the plan itself leaves open stays open
    const later = open().filter(x => x.key !== s.key && nameIn(x) && !own(x) && (x.lvl > s.lvl || (x.bonus != null && x.lvl === s.lvl))).sort((a, b) => a.lvl - b.lvl || (b.bonus != null) - (a.bonus != null));
    const from = later.find(x => { const n = nameIn(x), c = checkFeat(n, s.lvl, s); return !c.bad.length && c.check.length <= checkFeat(n, x.lvl, x).check.length; });
    if (from) { const n = nameIn(from); put(from, ''); put(s, n); if (from.bonus == null) empty.add(from.key); out.moved++; } } };
  fill();
  if (refitRepair({ open, nameIn, put, own, empty, wrongBefore, out })) fill();
  C.bonusFeats = C.bonusFeats.filter(b => b.n || b.why !== FROM_PLAN);
  return out;
}
/** Runs f with the published feats, as the guides' plans are written. */
function withPublishedFeats(f) { C.eitr = false; try { return f(); } finally { C.eitr = true; } }
/** The feats a checkFeat complaint asks for, as the house rules know them: "Improved Trip" -> [Deft Maneuvers]. */
const feasible = msg => (/^One of: /.test(msg) ? msg.slice(8).split(' / ').map(x => x.replace(/^feat /, '')) : [msg]).map(n => (eitrOn() && EITR_REMOVED.get(featBase(n))) || n).filter(n => findFeat(n) && !eitrSlotIssue(n));
/** Step 3: gives the plan the prerequisites it lacks under the house rules. Returns whether feats were left out. */
function refitRepair({ open, nameIn, put, own, empty, wrongBefore, out }) {
  const broken = () => open().filter(s => nameIn(s) && !own(s) && !wrongBefore.has(lc(nameIn(s))) && checkFeat(nameIn(s), s.lvl, s).bad.length);
  const save = () => JSON.stringify([C.feats, C.bonusFeats]), load = t => { [C.feats, C.bonusFeats] = JSON.parse(t); };
  /** Puts a feat into a slot; what stood there takes the next slot it may take, and so on. */
  const push = (s, n) => {
    for (let at = s, carry = n; carry;) {
      const was = nameIn(at); put(at, carry); carry = was; if (!carry) return true;
      const last = at.lvl; at = open().find(x => x.key !== at.key && !own(x) && x.lvl >= last && (x.lvl > last || !nameIn(x)) && (!x.allow || x.allow.ok(findFeat(carry) || { n: '' }, carry)) && (nameIn(x) || !checkFeat(carry, x.lvl, x).bad.length));
      if (!at) { out.dropped.push(carry); return true; }
    }
  };
  /** Puts a feat the plan lacks into the last slot up to level lvl that can take it, an empty one first, with its own
      prerequisites before it. Returns whether it worked; if not, nothing changed. */
  const ensure = (need, lvl, depth = 0) => {
    const before = save(), lost = out.dropped.length, slots = open().filter(x => x.lvl <= lvl && !own(x)).reverse();
    for (const at of [...slots.filter(x => !nameIn(x)), ...slots.filter(nameIn)]) {
      const bad = checkFeat(need, at.lvl, at).bad;
      if (!bad.length || (depth < 3 && bad.every(b => feasible(b).some(m => ensure(m, at.lvl, depth + 1))) && !checkFeat(need, at.lvl, at).bad.length)) { push(at, need); out.added.push(need); return true; }
      load(before); out.dropped.length = lost;
    }
    return false;
  };
  /** One repair for the feat in slot s: swap it with its prerequisite later in the plan, or add that prerequisite. */
  const mend = s => {
    const n = nameIn(s), before = save(), count = broken().length, was = [out.dropped.length, out.added.length];
    for (const need of checkFeat(n, s.lvl, s).bad.flatMap(feasible)) {
      const later = open().find(x => nameIn(x) && lc(nameIn(x)) === lc(need) && x.lvl >= s.lvl && x.key !== s.key && !own(x));
      if (later) { const m = nameIn(later); put(later, n); put(s, m); if (broken().length < count) { out.moved++; return true; } load(before); continue; }
      if (ensure(need, s.lvl) && broken().length < count) return true;
      load(before); [out.dropped.length, out.added.length] = was;
    }
    return false;
  };
  let left = 0;
  for (let guard = 0; guard < 40; guard++) {
    const bad = broken(); if (!bad.length) break;
    if (bad.some(mend)) continue;
    const s = bad[0]; out.dropped.push(nameIn(s)); put(s, ''); if (s.bonus == null) empty.add(s.key); left++;
  }
  const held = new Set(open().map(s => lc(nameIn(s)))), once = l => [...new Set(l)]; // a feat pushed out and put back is neither
  const added = once(out.added).filter(n => !out.dropped.includes(n)), dropped = once(out.dropped).filter(n => !held.has(lc(n)));
  out.added = added.filter(n => held.has(lc(n))); out.dropped = dropped;
  return left > 0;
}
/** One line for the player, or ''. */
function eitrRefitText(r) {
  if (!r || !(r.swapped.length + r.freed.length + r.moved + r.added.length + r.dropped.length)) return '';
  return 'Feats fitted to The Elephant in the Room: ' + [r.swapped.length && r.swapped.map(([a, b]) => `${a} is now ${b}`).join(', '), r.freed.length && `no slot needed for ${[...new Set(r.freed)].join(', ')}`, r.moved && `${r.moved} feat${r.moved > 1 ? 's' : ''} moved`, r.added.length && `added ${r.added.join(', ')}, which the plan now needs`, r.dropped.length && `left out ${r.dropped.join(', ')}`].filter(Boolean).join('; ') + '.';
}
