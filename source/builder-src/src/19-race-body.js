/* ---------- what a race's body gives: speeds, class skills, no Constitution ----------
   Standard races: read from their racial traits by build_data.py (race_moves.py). A trait record may carry
     mv     { climb, swim, burrow, fly (feet), man (fly maneuverability), land, lose: [modes] }
     cs     class skills it always gives
     noCon  the race is a construct, without a Constitution score
   Custom races: speeds come from the traits' effects (deriveEffect), Constitution from the creature type.
   Traits where the player picks a skill: 19-race-picks.js. */

/** The alternate traits taken by a standard race, as data records. */
const altTraitsHeld = () => C.race.mode === 'standard' ? (C.race.alts || []).map(a => altRec(C.race.std, a.n)).filter(Boolean) : [];

/** The race's speeds: { swim: { ft, src }, fly: { ft, src, man }, land... }. An alternate trait's speed takes the place of the standard one. */
function raceSpeeds() {
  const out = {};
  for (const t of [...stdTraitsHeld(), ...altTraitsHeld()]) { if (!t.mv) continue;
    for (const k of t.mv.lose || []) delete out[k];
    for (const [k, ft] of Object.entries(t.mv)) if (typeof ft === 'number') out[k] = { ft, src: 'Race: ' + t.n, ...(k === 'fly' && { man: t.mv.man }) }; }
  return out;
}
/** Those speeds as effects; walking speed is landSpeed's (31-speed.js). */
const raceMoveEffects = () => Object.entries(raceSpeeds()).filter(([k]) => k !== 'land').map(([k, o]) => ({ t: 'speed:' + k, set: o.ft, src: o.src }));

/* Skills that follow from a speed (Core Rulebook, Climb, Fly and Swim): +8 racial on Climb or Swim with such a speed;
   on Fly a bonus or penalty for how well the creature flies, and Fly as a class skill, when its race flies. */
const MAN_FLY = { clumsy: -8, poor: -4, average: 0, good: 4, perfect: 8 };
const raceFlies = () => !!raceSpeeds().fly || builtTraits().some(t => parseEffects(t.effect).some(e => e.t === 'speed:fly' && e.set > 0));
function moveSkillEffects(moves) {
  const out = [], ft = k => (moves.find(m => m.mode === k) || {}).ft;
  for (const [k, n] of [['climb', 'Climb'], ['swim', 'Swim']]) if (ft(k)) out.push({ t: 'skill:' + n, type: 'racial', v: 8, src: `Has a ${k} speed` });
  const man = (formNow() || raceFlies()) && (moves.find(m => m.mode === 'fly') || {}).man; if (MAN_FLY[man]) out.push({ t: 'skill:Fly', type: 'untyped', v: MAN_FLY[man], src: `Flies with ${man} maneuverability` });
  return out;
}
const raceClassSkills = () => [...[...stdTraitsHeld(), ...altTraitsHeld()].flatMap(t => t.cs || []), ...(raceFlies() ? ['Fly'] : [])];

/** null, or for a race without a Constitution score { type, use, hp }: `use` is the ability that takes its place for hit points
    and Fortitude (undead: Charisma; constructs: none, the score counts as 10), `hp` a construct's bonus hit points for its size. */
const CONSTRUCT_HP = { Small: 10, Medium: 20, Large: 30, Huge: 40, Gargantuan: 60, Colossal: 80 };
function noConstitution() {
  if (hasArch('Knight of the Sepulcher') && levelsIn('Antipaladin') >= 20) return { type: 'Undead', use: 'Cha', hp: 0 }; // undying champion
  const type = raceQ('type') ? raceQ('type') : customRace() ? '' : stdTraitsHeld().some(t => t.noCon) && !altTraitsHeld().some(t => (t.repl || []).some(r => /^type$/i.test(r))) ? 'Construct' : '';
  return type === 'Construct' ? { type, use: 'Con', hp: CONSTRUCT_HP[sizeNameNow()] || 0 } : type === 'Undead' ? { type, use: 'Cha', hp: 0 } : null;
}
/** The ability that counts for hit points and Fortitude saves. */
const bodyAbility = () => (noConstitution() || { use: 'Con' }).use;
/** A score as shown: "—" when the race has none (the exports carry 10, which gives the same numbers). */
const abilText = s => s.none ? '—' : s.total;
