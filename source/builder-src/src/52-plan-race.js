/* ---------- A race made for a plan ----------
   Quick build's "a 25-point race made for the plan", and what "Build it" under Play style uses: a custom race of 25 race
   points (Advanced Race Guide, race builder) around the plan's own best score. PLAN_RACES has one recipe per kind of
   build; the ability scores follow from the plan (planAbilities). A plan that lives off its race (a racial archetype, a
   feat only that race can take, a race in its name) keeps that race, with the alternate racial traits it names. */
const PLAN_RACE = 'custom:'; // QB.race: this and a kind of PLAN_RACES
/* 17 points are the same for all: the Advanced ability modifiers (4), +2 twice more to the best score (4 + 5) and a bonus
   feat (4), which also keeps the slot of a plan written for a human. The other 8, by kind; "best" = a third +2 to the best score (6). */
const PLAN_RACES = {
  '': { n: 'Made to fight', size: 'Medium', traits: ['best', 'Darkvision 60 Feet'] },
  magic: { n: 'Made for magic', size: 'Medium', traits: ['best', 'Quick Reactions'] },
  tank: { n: 'Made to stand', size: 'Medium', traits: ['Natural Armor', 'Improved Natural Armor', 'Improved Natural Armor', 'Lucky, Lesser', 'Low-Light Vision'] },
  stealth: { n: 'Made for shadows', size: 'Small', traits: ['Swift as Shadows', 'Stalker', 'Quick Reactions', 'Darkvision 60 Feet'] },
  skill: { n: 'Made to know and talk', size: 'Medium', traits: ['Skilled', 'Silver Tongued', 'Stalker'] },
};

/** The best score of the plan and the modifiers that suit it: { best, mods }. Advanced gives +2 to all scores of one sort,
    and to the other sort +4 to one and -2 to another. */
function planAbilities(bp) {
  const was = raceMods(), score = a => +C.pointBuy[a] + (was[a] || 0), most = l => l.slice().sort((a, b) => score(b) - score(a) || (b === keyAbil(C.cls)) - (a === keyAbil(C.cls)))[0], least = l => l.slice().sort((a, b) => score(a) - score(b))[0];
  const top = most(ABIL), said = bp ? planBest(bp) : '', best = said && score(said) >= score(top) - 2 ? said : top, mods = {}, all = l => l.forEach(a => mods[a] = 2), one = (l, up) => { const down = least(l.filter(a => a !== up)); for (const a of l) mods[a] = a === up ? 4 : a === down ? -2 : 0; };
  if (best === 'Dex' && +C.pointBuy.Str <= 10) { all(MENTAL); mods.Dex = 4; mods.Str = -2; mods.Con = 0; } // Strength does nothing for it
  else { const mind = MENTAL.includes(best) ? best : score(most(MENTAL)) >= 13 ? most(MENTAL) : 'Wis'; all(PHYSICAL); one(MENTAL, mind); }
  return { best, mods };
}
/** Books with archetypes only one race may take; such an archetype's text opens with that race. */
const RACE_BOOKS = /Advanced Race Guide|\b(?:Kobolds|Goblins|Orcs|Dwarves|Elves|Gnomes|Halflings|Humans|Blood of|Bastards|People of) /;
const racePlural = n => lc(n).replace(/f$/, 'ves').replace(/man$/, 'men'), mentionsRace = (text, n) => new RegExp(`\\b(?:${lc(n)}s?|${racePlural(n)})\\b`, 'i').test(text);
/** Does the plan need the race it has? */
function planNeedsRace(bp) {
  const own = C.race.mode === 'standard' ? C.race.std : ''; if (!own) return false;
  if (own !== 'Human' && mentionsRace(bp.name, own)) return true;
  if (C.archetypes.some(n => { const t = S((ARCH.get(lc(n)) || {}).text).slice(0, 900); return RACE_BOOKS.test(t.split('\n')[0]) && mentionsRace(t, own); })) return true;
  return [...Object.values(C.feats), ...C.bonusFeats.map(b => b.n)].some(n => { const q = (findFeat(n) || {}).req || {}; return (q.race || []).length || (q.racial || []).length; });
}
/** Gives the character on screen the race for its plan. */
function givePlanRace(kind, bp) {
  if (planNeedsRace(bp)) {
    const said = (bp.build || []).filter(x => /^race/i.test(x.what)).map(x => x.text).join(' '), alts = raceTraitsOf(C.race.std).filter(t => t.kind === 'alternate'), gone = new Set();
    for (const n of namesIn(said, alts.map(a => a.n))) { const r = altRec(C.race.std, n), repl = (r.repl || []).map(lc); if (repl.some(x => gone.has(x)) || C.race.alts.some(x => x.n === n)) continue; repl.forEach(x => gone.add(x)); C.race.alts.push({ n, effect: altEffect(r) }); }
    return;
  }
  const { best, mods } = planAbilities(bp), K = PLAN_RACES[kind || (MENTAL.includes(best) ? 'magic' : '')], up = `Advanced ${cap(Object.keys(ABIL_FULL).find(k => ABIL_FULL[k] === best))}`, count = {};
  const has = [...Object.values(C.feats), ...C.bonusFeats.map(b => b.n)].map(lc), fits = n => n === 'Quick Reactions' && has.includes('improved initiative') ? ['Natural Armor'] : n === 'Swift as Shadows' && !(mods.Dex >= 2) ? ['Natural Armor', 'Improved Natural Armor'] : [n];
  const list = [up, up, 'Flexible Bonus Feat', ...K.traits.flatMap(n => n === 'best' ? [up] : fits(n))];
  Object.assign(C.race, { mode: 'custom', name: `${K.n} (25 RP)`, power: 'monstrous', rpLimit: 25, type: 'Humanoid', subtype: '', size: K.size, speed: 'Normal Speed', abilQ: 'Advanced', abilMods: mods, lang: 'Standard', special: '', alts: [], picks: {}, points: null,
    traits: list.map(n => { const d = RB.traits.get(lc(n)); count[n] = (count[n] || 0) + 1; return { n: d.n, param: '', effect: rbPickEffect(d, count[n]), note: '', lvl: '' }; }) });
}
