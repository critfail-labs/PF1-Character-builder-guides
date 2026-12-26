/* ---------- the animals Quick build picks ----------
   The companion or mount comes from the plan's Companion, Mount or bond entry, whichever class, archetype, domain or
   revelation gives it. An entry can name another animal for later levels ("Horse; from 7th: Triceratops", "Horse to 6th,
   then arsinoitherium at 7th") and how many a pack has ("Wolf ×4"). Without a name: the guide's best rated animal. */
const ANIMAL_ENTRY = "^((animal|vermin) )?companions?$|^mount$|^(nature|hunter's|divine) bond";
/** The animal a plan's text names for a level: { kind, later } (later: not the one it starts with), or null. */
function animalAt(text, level) {
  let got = null;
  text.split(/;|\.\s|,?\s+then\s+/).forEach((bit, i) => {
    const one = bit.split(/\s+or\s+/)[0], kind = companionIn(one) || companionIn(bit), m = /\b(?:from|at) (\d+)\w\w/.exec(one) || (i && /\b(?:from|at) (\d+)\w\w/.exec(bit)), lv = m ? +m[1] : 1;
    if (kind && lv <= level) got = { kind, later: lv > 1 };
  });
  return got;
}
const ridesIt = () => heldClasses().some(([c, n]) => choiceComp(c, n) === 'mount' || (bondGiven(c, n) || {}).kind === 'mount');
function quickAnimal(part, put) {
  const said = S(part(ANIMAL_ENTRY)), was = C.comp.kind, plan = animalAt(said, C.level), fits = n => { const r = companionList().find(r => r.n === n); return !!r && (!ridesIt() || mountFits(animalSize(r, C.level))); };
  if (plan && plan.kind !== was && (!was || plan.later) && fits(plan.kind)) { C.comp.kind = plan.kind; if (compLevel()) put('comp.kind', ridesIt() ? 'Mount' : 'Animal companion', plan.kind); else C.comp.kind = was; } // some archetypes only offer one
  if (!compLevel()) return;
  if (!C.comp.kind) {
    const ordinary = ridesIt() && !bondRules().some(r => r.is) ? steeds(4) : () => true, best = companionList().filter(r => fits(r.n) && ordinary(r, C.level)).map(r => [Math.max(...['companion', 'animal-companion'].map(k => rnum(rating(k, r.n)))), r.n]).sort((a, b) => b[0] - a[0] || ridesIt() * ((b[1] === 'Horse') - (a[1] === 'Horse')) || a[1].localeCompare(b[1]))[0];
    if (best) put('comp.kind', ridesIt() ? 'Mount' : 'Animal companion', best[1]);
  }
  quickPack(+(/×\s*(\d)/.exec(said) || [])[1] || 1);
}
/** Shares the druid level between the animals of the plan's pack: as many as get two levels each. */
function quickPack(count) {
  if (count < 2 || !compSplits() || !C.comp.kind || packAnimals().length) return;
  const pool = packPool(), n = Math.min(count, Math.max(1, Math.floor(pool / 2))), share = i => Math.floor(pool / n) + (i < pool % n ? 1 : 0); if (n < 2) return;
  C.comp.levels = share(0); C.comp.pack = Array.from({ length: n - 1 }, (_, i) => ({ kind: C.comp.kind, name: '', levels: share(i + 1), incs: {}, feats: [], skills: '', tricks: '', arch: [] }));
}
