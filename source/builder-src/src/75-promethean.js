/* ---------- the homunculus companion of a promethean alchemist (Occult Adventures pg. 112-114) ----------
   A construct that grows with the alchemist's level. Its Hit Dice, feats and skill points follow the table the eidolon and phantom
   share, so petBlock (75-pet-calc.js) works it out; PET_ARCH makes petLike() answer 'Homunculus' for the class, and its card, feats,
   skills, steps, sheet block and quick picks follow. Picks: C.pet.Alchemist = { name, incs, skills, classSkills: [two names], effects }. */
PET_ARCH['Promethean Alchemist'] = { of: 'Alchemist', as: 'Homunculus', hp: CONSTRUCT_HP }; // CONSTRUCT_HP: 19-race-body.js
PETS.Homunculus = 'homunculus';
const HOMUNCULUS_GROWS = [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6]; // Str/Dex bonus by alchemist level
const HOMUNCULUS_SKILLS = ['Bluff', 'Craft', 'Fly', 'Knowledge (arcana)', 'Perception', 'Sense Motive', 'Stealth'];
function homunculusCalc(R, cls, n0) {
  const n = petLevel(cls, n0), big = n >= 4, size = big ? 'Medium' : 'Small', grow = HOMUNCULUS_GROWS[n - 1];
  const own = byPosition(petSet(cls).classSkills).slice(0, 2).filter(Boolean);
  const parts = [...(grow ? ['Str', 'Dex'].map(a => ({ a, src: `Str/Dex bonus (level ${n})`, v: grow })) : []), ...(big ? [['Str', 4], ['Dex', -2]].map(([a, v]) => ({ a, src: '4th-level advancement', v })) : [])];
  const c = petBlock(R, cls, n, { size, incs: [5, 10, 15, 20], abil: { Str: 10, Dex: 15, Con: null, Int: 10, Wis: 12, Cha: 7 }, parts, good: [], feats: [], freeSkills: [], perHD: 2, extraClassSkills: 0, classSkills: [...HOMUNCULUS_SKILLS, ...own],
    attacks: [{ k: 'bite', count: 1, dice: big ? '1d6' : '1d4', note: big ? 'plus poison' : '' }, ...(big ? [{ k: 'claws', count: 2, dice: '1d6' }] : [])],
    fx: [...(size === 'Small' ? [{ t: 'skill:Fly', type: 'size', v: SIZE_FLY.Small, src: 'Size' }] : []), ...(big ? [] : [{ t: 'skill:Fly', type: 'untyped', v: -4, src: 'Maneuverability' }])] });
  c.ac = c.armorClass(() => [{ src: 'Starting natural armor', v: 2, type: 'natural' }]);
  c.speed = big ? '30 ft., fly 40 ft. (average)' : '20 ft., fly 30 ft. (poor)';
  c.special = [[1, 'Darkvision 60 ft., low-light vision'], [1, 'Construct: immune to mind-affecting effects, poison, disease, sleep, paralysis, stunning, fatigue, ability damage and drain, and most effects that ask for a Fortitude save'], [1, 'Sympathetic alchemy: your extracts work on it without the infusion discovery'], [1, 'Telepathic link 1,500 ft.'],
    [3, n >= 15 ? 'Improved evasion' : 'Evasion'], [4, `Poison: bite, Fortitude DC ${10 + Math.floor(c.hd / 2) + 2 + abilityFocus(c, /poison/i)}, 1/minute for 60 minutes, sleep for 1 minute, cure 1 save`], [6, 'Speech'], [9, `Spell resistance ${11 + n}`]].filter(([l]) => l <= n).map(x => x[1]);
  c.notes.push('It has no Constitution: no natural healing. At 0 hit points it is destroyed; a 1-hour ritual brings it back for 100 gp for each Hit Die.', 'It may use simple weapons, but is not proficient with armor or shields.');
  return c;
}
PET_CALC.homunculus = (...a) => homunculusCalc(...a);
PET_LOOK.homunculus = { name: () => 'Homunculus', kind: () => 'homunculus companion', shares: false,
  hint: 'Its size, feats and items are counted. Extracts and other effects that last can go under Other effects.',
  row: S => [0, 1].map(k => `<label>${k ? 'Second extra' : 'Extra'} class skill ${sel(`${S}.classSkills.${k}`, [['', 'choose…'], ...D.skills.map(s => s.n)])}</label>`).join('') };
