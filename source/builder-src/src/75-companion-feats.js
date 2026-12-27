/* ---------- the feats of an animal companion (Companion tab) ----------
   companionFeatIssues(c): what is wrong with the picks, in words. An animal takes feats from the list of the Core Rulebook until its
   Intelligence is 3; the first feat can't be one that asks for a base attack bonus; ability scores, base attack bonus and feats that a
   feat asks for are read from its prerequisites, as they were at the level the animal got it. Vermin have no feats while they are mindless. */
const ANIMAL_FEATS = new Set(['acrobatic', 'agile maneuvers', 'armor proficiency, light', 'armor proficiency, medium', 'armor proficiency, heavy', 'light armor proficiency', 'medium armor proficiency', 'heavy armor proficiency', 'athletic', 'blind-fight', 'combat reflexes', 'diehard', 'dodge', 'endurance', 'great fortitude',
  'improved bull rush', 'improved initiative', 'improved natural armor', 'improved natural attack', 'improved overrun', 'intimidating prowess', 'iron will', 'lightning reflexes', 'mobility', 'power attack', 'run', 'skill focus', 'spring attack', 'stealthy', 'toughness', 'weapon finesse', 'weapon focus', 'multiattack']);
const BEAST_FEAT_BAB = { 'improved natural attack': 4 }; // Bestiary; the feat records leave it out
/** The druid level at which an animal gets its feat number i (0 = the first). */
const companionFeatLevel = i => (D.companion_table.find(r => r[7] > i) || [21])[0];
/** Mindless vermin: no Intelligence, none from an ability increase or an archetype. */
const isMindless = (P, abil) => P.start.abil.Int === null && !(abil.Int && abil.Int.total);
function companionFeatIssues(c) {
  const out = [], own = C.comp.feats || [], given = [...c.X.feats, ...c.G.feats].map(f => featBase(f[0])), extra = c.X.featList.map(f => featBase(f[0]));
  if (c.mindless) return own.length ? [`${c.P.n} is mindless and has no feats. An ability increase put into Intelligence changes that.`] : out;
  if (own.length > c.feats) out.push(`${own.length} feats, but it has ${c.feats} at this level.`);
  own.forEach((f, i) => {
    const base = featBase(f), rec = findFeat(f), L = companionFeatLevel(i), bab = (D.companion_table[L - 1] || [])[2], why = [];
    if (!ANIMAL_FEATS.has(base) && !extra.includes(base) && !(rec && rec.eitr) && (c.abil.Int.total || 0) < 3) why.push('not on the list of feats for animals (from Intelligence 3 it may take any)');
    const req = rec ? [].concat(rec.req_text || rec.pre || []).join(', ') : '', need = Math.max(BEAST_FEAT_BAB[base] || 0, +(/base attack bonus \+(\d+)/i.exec(req) || [0, 0])[1]);
    if (need && i === 0) why.push('its first feat can\'t be one that asks for a base attack bonus'); else if (need > bab) why.push(`needs base attack bonus +${need}, and it had +${bab} when it got this feat (level ${L})`);
    for (const m of req.matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) (\d+)/g)) if ((c.abil[m[1]].total || 0) < +m[2]) why.push(`needs ${m[1]} ${m[2]}`);
    for (const x of req.replace(/\.$/, '').split(/,\s*/)) { const f2 = FEAT.get(lc(x)); if (f2 && !given.includes(lc(x)) && !own.slice(0, i).some(o => featBase(o) === lc(x)) && !(eitrOn() && !eitrFeatNow(f2.n))) why.push(`needs ${f2.n} first`); }
    if (why.length) out.push(`${f}: ${why.join('; ')}.`);
  });
  return out;
}
