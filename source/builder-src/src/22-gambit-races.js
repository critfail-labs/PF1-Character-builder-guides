/* ---------- races and racial traits of the Gambit house rules ----------
   GAMBIT_TRAITS: racial traits any race can buy with race points: { n, rp, text, fx, pick }, in a section "Gambit" of their own.
   GAMBIT_RACES: one entry per race; everything the builder needs is made from it when the page loads:
     - the race in the race lists (D.races, RACE, D.racial_traits), offered while Gambit house rules are on (gambitFits);
     - its creature type in the race builder (RB.types) and its other traits in a section of their own there (RB.traits),
       marked "only" that race, with a reminder to ask the GM;
     - its price in race points (RACE_RP_MATCHED), added up from the `rp` of its parts. Change a price here and every total follows.
   Fields: n, only (who may take the parts), size, speed, abil { rp, label, n (the trait), pick (RACE_PICKS entry) },
     type { n, rp, text, fx, senses, sizes: the race builder sizes it qualifies for although they name other types }, traits [{ n, rp, text, fx (effect language, 20-effects.js), pick }].
   `text` is the owner's wording, unchanged. In a type's text the lines from "* " on are its features; "have the X racial
   trait" names a sense it brings (typeInfo, 15-race-rules.js).
   A character that already has such a race or trait keeps it when Gambit is switched off; the Rulings tab says so. */
const SOUL_WEAK_ASK = /^(Craft|Knowledge|Profession)\b/;
const GAMBIT_RACES = [{
  n: 'Greater Shade', only: 'greater shades only', size: 'Medium', speed: 30,
  about: 'A greater shade are seen as the holy slaves of summoners though some break away from this fate though most don\'t consider this freedom a positive thing as being stranded without purpose in such an ugly world is something of a downside, many carry "pets" so they may slaughter them for ebon when needed.',
  type: { n: 'Shadeborne', rp: 8, senses: [SEES_DARK], sizes: ['Tiny'], fx: 'immune:poison =1; immune:disease =1',
    text: 'Shadeborne creature type (8 RP), which has the following:\n\n* immunity to poison and disease\n* Shadeborne have the darkvision 60 feet racial trait\n* does not need to eat or breath but must consume a dose of Ebon once per week, you must still rest as normal' },
  abil: { rp: 2, label: 'Flexible', n: '+2 to Two Ability Scores', text: '+2 to any two ability score', pick: { n: 2, abil: {}, of: ABIL, v: 2 } },
  traits: [
    { n: 'Soul Purpose', rp: 2, text: 'Your soul is much more defining then a normal creature gaining a bonus depending on your soul kind\n\ngain +2 racial to two skills of your choice "but must thematically match the soul in some way" these also become class skills for you and -4 to two skills which can NEVER be class skills for you "this choice SHOULD effect your character in some way and cannot be a knowledge, craft or profession skills unless asked for permission from your GM"',
      pick: { n: 2, v: 2, cs: 1, hint: 'must match your soul kind', also: { as: 'weak skills', n: 2, v: -4, never: 1, ask: SOUL_WEAK_ASK, bar: /^(Lore|Artistry)\b/, hint: 'should affect your character' } } },
    { n: 'King of Shades', rp: 3, fx: 'skill:Diplomacy racial +5 when requesting something from a shade that is not a greater shade', text: 'Lesser shades are a degree friendlier to you and gain a +5 racial bonus on diplomacy checks to request something from a non greater shade' },
    { n: 'Ebon Vampire', rp: 5, text: 'You can extract more ebon from living creatures then a normal above tide, whenever you extract ebon, gain 1 and a half of Fresh ebon from a corpse instead of just one dose.\nif you had killed the creature being extracted with a critical hit gain 2 ebon doses instead.' },
    { n: 'Ebon Sense', rp: 1, text: 'you always know a creature\'s soul kind' },
  ],
}];
const GAMBIT_TRAITS = [
  { n: 'Occult Focus', rp: 6, text: 'You may meditate for 10 minutes once per day, after which you may do one of the following\n\n1: reprepare your spell list if you are a prepared caster, you do not gain spell slots back.\n\n2: gain a "hint" as per the hero point ability that must be used instantly, this does not cost a hero point.' },
];
const gambitCat = r => `${r.n} (Gambit)`, gambitPre = r => `you need to play a ${lc(r.n)}; ask your GM if you don't`;

/** Puts a racial trait into the race builder: t from one of the lists above, more: what else its record says. */
function addGambitTrait(t, more) {
  RB.traits.set(lc(t.n), { n: t.n, rp: t.rp, var: false, pre: '', tier: 'Standard', text: t.text, hb: true, ...more });
  RACE_FX['*|' + t.n] = t.fx || ''; if (t.pick) RACE_PICKS['*|' + t.n] = t.pick;
}
for (const t of GAMBIT_TRAITS) addGambitTrait(t, { cat: 'Gambit', gambit: 'Gambit' });
for (const r of GAMBIT_RACES) {
  const A = r.abil, T = r.type, mark = { gambit: r.n, hb: true }, std = (n, text) => ({ n, race: r.n, kind: 'standard', text, ...mark });
  const rows = [std(A.n, A.text), std(T.n, T.text), std(r.size, r.size), std(r.speed === 30 ? 'Normal Speed' : 'Slow Speed', `speed ${r.speed}`), ...r.traits.map(t => std(t.n, t.text))];
  const rec = { n: r.n, abil: 'picks', size: r.size, speed: r.speed, type: T.n, traits: rows.map(t => t.n), alts: [], fcb: [], only: r.only, about: r.about, ...mark };
  const at = D.races.findIndex(x => x.n.localeCompare(r.n) > 0); D.races.splice(at < 0 ? D.races.length : at, 0, rec); RACE.set(lc(r.n), rec);
  D.racial_traits.push(...rows);
  RB.types.push({ n: T.n, rp: T.rp, text: T.text, fx: T.fx, sizes: T.sizes || [], only: r.only, pre: gambitPre(r), ...mark });
  for (const t of r.traits) addGambitTrait(t, { pre: gambitPre(r), cat: gambitCat(r), only: r.only, ...mark });
  RACE_SENSES[`${r.n}|${T.n}`] = T.senses; RACE_FX[`${r.n}|${T.n}`] = T.fx; RACE_PICKS[`${r.n}|${A.n}`] = A.pick;
  RACE_RP_MATCHED[r.n] = { type: [T.rp, T.n], abil: [A.rp, A.label], lang: [0, 'not given'], total: T.rp + A.rp + r.traits.reduce((s, t) => s + t.rp, 0), t: Object.fromEntries(r.traits.map(t => [t.n, `${t.rp} ${t.n}`])) };
}

/** Is the character of this Gambit race? One built by hand counts when its name says so. */
const isGambitRace = n => customRace() ? lc(C.race.name).includes(lc(n)) : C.race.std === n;
/** The Gambit race parts the character has: records of D.races, RB.types and RB.traits. */
const gambitPartsHeld = () => [customRace() ? null : RACE.get(lc(C.race.std)), RB.types.find(t => t.n === raceQ('type')), ...builtTraits().map(t => RB.traits.get(lc(t.n)))].filter(x => x && x.gambit);
/** Is a record of a Gambit race offered? bookFits() (17-third-party.js) asks. */
const gambitFits = rec => !!C.gambit || gambitPartsHeld().includes(rec);
/** The effects of a creature type picked in the race builder that has some of its own. */
const raceTypeEffects = () => { const t = raceQ('type') && RB.types.find(x => x.n === raceQ('type')); return t && t.fx ? parseEffects(t.fx, 'Race: ' + t.n) : []; };
/** "(greater shades only)", beside a name in a list. */
const onlyNote = rec => rec && rec.only ? ` <span class="warn small">(${esc(rec.only)})</span>` : '';

/** The Rulings tab: parts of a Gambit race on another race, Gambit switched off, and skills only the GM can allow. */
function gambitRaceOpen(O) {
  const held = gambitPartsHeld(); if (!held.length) return;
  if (!C.gambit) O.push({ id: 'gambit-race-off', label: 'CHECK', title: `${[...new Set(held.map(x => x.n))].join(', ')}: from the Gambit house rules, which are off`, body: 'The switch is under Campaign settings on the Start tab. Ask your GM before you use this in another campaign.' });
  for (const r of GAMBIT_RACES) { const l = held.filter(x => x.gambit === r.n && x.n !== r.n); if (!l.length || isGambitRace(r.n)) continue;
    O.push({ id: 'gambit-race:' + r.n, label: 'ASK YOUR GM', title: `${r.n} traits on another race`, body: `${esc(l.map(x => x.n).join(', '))}: you need to play a ${esc(lc(r.n))} to have ${l.length > 1 ? 'these' : 'this'}. Ask your GM if you don't.` }); }
  const ask = racePicks().filter(p => p.sp.ask).flatMap(p => p.picks.filter(k => p.sp.ask.test(k)).map(k => [p, k]));
  if (ask.length) O.push({ id: 'gambit-weak', label: 'ASK YOUR GM', title: `${ask[0][0].of}: ${ask.map(x => x[1]).join(', ')} as a weak skill`, body: 'A Knowledge, Craft or Profession skill can only be a weak skill with your GM\'s permission.' });
}
