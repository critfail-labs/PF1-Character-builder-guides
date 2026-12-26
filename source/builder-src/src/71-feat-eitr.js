/* ---------- Feats under The Elephant in the Room (THIRD-PARTY house rules; only while C.eitr is on) ----------
   Data: D.eitr.feats (EitR's own version of each feat it keeps, alters or adds, with its rewritten prerequisites)
   and D.eitr.removed (removed feat -> the feat that took it over), from builder-ref eitr.json (build_data.py).
   While EitR is on:
   - findFeat (00-core.js) returns EitR's version of a feat when it has one, so prerequisites follow its feat tree;
     the feat list and browser offer EitR's new feats and leave out removed ones (featPool).
   - Free feats: Power Attack and Deadly Aim (Risky Strike) and Combat Expertise (Defensive Stance) are combat options
     anyone with BAB +1 has; Weapon Finesse is in every weapon (finesse weapons). They show as granted rows on the
     Feats tab from the level they apply, and count as held for other feats' prerequisites (eitrSlots).
   - A removed feat named as a prerequisite counts as held when the character has the feat that took it over
     (Improved Trip -> Deft Maneuvers, Mobility -> Dodge...); a removed or free feat put in a slot is flagged.
   - Weapon Focus, Weapon Specialization, their greater versions and Improved Critical count for a whole weapon group
     (weaponFeatFits); a feat that names a weapon counts for that weapon's group.
   - A class or race that gives Improved Unarmed Strike gives Unarmed Combatant (its class errata). */
const EITR_FREE = [
  { n: 'Power Attack', bab: 1, via: 'Risky Strike' },
  { n: 'Deadly Aim', bab: 1, via: 'Risky Strike' },
  { n: 'Combat Expertise', bab: 1, via: 'Defensive Stance' },
  { n: 'Weapon Finesse', bab: 0, via: 'finesse weapons (Equipment Errata)' },
];
const EITR_FREE_SET = new Set(EITR_FREE.map(x => lc(x.n)));
const EITR_REMOVED = new Map(Object.entries((D.eitr || {}).removed || {}).map(([k, v]) => [lc(k), v]));
const eitrOn = () => !!(C && C.eitr && D.eitr);
const featBase = n => lc(String(n || '').replace(/\s*\(.*\)$/, ''));
/** The feats a feat list offers: Official feats, or with EitR on its feat tree (its versions, its new feats, no removed ones). */
function featPool() {
  const paizo = D.feats.filter(f => techFits(f) && !(C.hide35 && (f.tags || []).includes('3.5e')));
  if (!eitrOn()) return paizo;
  return [...paizo.filter(f => !EITR_REMOVED.has(lc(f.n)) && !FEAT_E.has(lc(f.n))), ...D.eitr.feats.filter(techFits)];
}
/** Granted rows for the free feats, from the first level the character's BAB allows (featSlots, 30-calc.js). */
function eitrSlots(L) {
  if (!eitrOn()) return [];
  const out = [];
  for (const x of EITR_FREE) { let lvl = 0; for (let l = 1; l <= L; l++) if (baseAt(l).bab >= x.bab) { lvl = l; break; }
    if (lvl) out.push({ key: 'eitr' + lc(x.n).replace(/\W+/g, ''), lvl, why: `Elephant in the Room: free (${x.via})`, fixed: x.n, eitrFree: true }); }
  return out;
}
/** Problem with putting this feat in a slot while EitR is on, or ''. */
function eitrSlotIssue(name) {
  if (!eitrOn()) return '';
  const b = featBase(name);
  if (EITR_FREE_SET.has(b)) return 'Free under The Elephant in the Room: you already have it, so this slot can take another feat';
  if (EITR_REMOVED.has(b)) { const into = EITR_REMOVED.get(b); return `Removed by The Elephant in the Room${into ? `: ${into} covers it` : ''}`; }
  return '';
}
/** Does the feat that took over a removed feat count for it? hasF is checkFeat's own "held by then" test. */
function eitrHeldVia(n, hasF) { if (!eitrOn()) return false; const into = EITR_REMOVED.get(featBase(n)); return !!into && hasF(into); }

/* ---- weapon groups ---- */
const EITR_GROUP_FEATS = /^((greater )?weapon (focus|specialization)|improved critical)$/i;
const groupNamed = x => Object.keys(WGROUPS).find(g => lc(g) === lc(x)) || '';
/** The weapon group a feat's choice stands for: the group it names, else the first group of the weapon it names. */
const groupOfChoice = x => groupNamed(x) || groupsOf(x)[0] || '';
/** With EitR on, a choice of one weapon is a choice of its group (the feats above, an unchained rogue's finesse training). */
const choiceCovers = (choice, base) => sameWeapon(choice, base) || (eitrOn() && !!groupOfChoice(choice) && groupsOf(base).includes(groupOfChoice(choice)));
/** Does a feat taken for `choice` (a weapon, or with EitR on a weapon group) count for this weapon? */
const weaponFeatFits = (feat, choice, base) => EITR_GROUP_FEATS.test(feat) ? choiceCovers(choice, base) : sameWeapon(choice, base);
/** A prerequisite such as "Weapon Focus (rapier)" met by the same feat for a group with that weapon; prior: feats held by then. */
function eitrGroupHeld(n, prior) {
  const b = featBase(n), want = featParam(n); if (!eitrOn() || !want || !EITR_GROUP_FEATS.test(b)) return false;
  return prior.some(p => featBase(p) === b && featParam(p) && (groupNamed(want) ? groupOfChoice(featParam(p)) === groupNamed(want) : weaponFeatFits(b, featParam(p), want)));
}
/** Whether a class, archetype or race grants a removed feat that this feat took over (Improved Overrun -> Powerful Maneuvers). */
const EITR_INTO = new Set([...EITR_REMOVED.values()].map(lc));
const eitrGiven = (n, lvl) => eitrOn() && EITR_INTO.has(lc(n)) && featSlots().some(s => s.fixed && !s.eitrFree && s.lvl <= lvl && lc(EITR_REMOVED.get(featBase(s.fixed)) || '') === lc(n));
/** Unarmed Combatant from a class or race that grants Improved Unarmed Strike. */
const eitrUnarmed = lvl => eitrOn() && (featCounted('Improved Unarmed Strike', lvl) || featSlots().some(s => s.lvl <= lvl && lc(s.fixed || '') === 'improved unarmed strike'));
/** Attacks with an off-hand weapon. EitR's Greater Two-Weapon Fighting gives the second (BAB +6) and the third (BAB +11). */
function offHandAttacks(bab) {
  const improved = hasFeat('Improved Two-Weapon Fighting'), greater = hasFeat('Greater Two-Weapon Fighting');
  return 1 + (bab >= 6 && (improved || (greater && eitrOn())) ? 1 : 0) + (bab >= 11 && greater ? 1 : 0);
}
