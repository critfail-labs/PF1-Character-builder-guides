/* ---------- drake companions (Legacy of Dragons pg. 20-25) ----------
   Five archetypes give a drake in place of an animal companion, mount or spirit animal. It is not an animal companion:
   the numbers use the block the eidolon and phantom share (petBlock, 75-pet-calc.js), with its own size steps, d12 Hit Dice
   and drake powers. petLike (67-eidolon.js) answers 'Drake' for a class with one, so its card, feats, skills, steps, sheet
   block and quick picks follow. Picks: C.choices[class].drakeType, drakePower, drakeBreath (rows below); name, ability
   increases, skills and other effects: C.pet[class]. */
const DRAKE_ARCH = {
  Drakerider: { cls: 'Cavalier', from: 1, level: n => n },
  'Draconic Druid': { cls: 'Druid', from: 1, level: n => n },
  'Draconic Shaman': { cls: 'Shaman', from: 1, level: n => n },
  'Silver Champion': { cls: 'Paladin', from: 5, level: n => n, mount: true, note: 'It gains the mount power as a bonus once it is at least one size larger than you.' },
  'Drake Warden': { cls: 'Ranger', from: 4, level: n => n - 3, powers: [3, 7], sizes: [5], note: 'A young drake: it counts your ranger level − 3, has powers only from charge levels 3 and 7, and grows only once.' },
};
/** The archetype row that gives this class a drake now, or null. */
const drakeOf = cls => { const a = C.archetypes.find(x => DRAKE_ARCH[x] && DRAKE_ARCH[x].cls === cls); return a && levelsIn(cls) >= DRAKE_ARCH[a].from ? DRAKE_ARCH[a] : null; };
const DRAKE_TYPES = [['Aether', 'Magic Attacks'], ['Air', 'Glide'], ['Cold', 'Breath Weapon'], ['Earth', 'Burrow'], ['Fire', 'Breath Weapon'], ['Water', 'Swim']]; // its free power; cold and fire from charge level 3
const DRAKE_POWER_LEVELS = [3, 7, 11, 15, 19], DRAKE_SIZE_LEVELS = [5, 9, 13, 17];
// what a power asks for: at (charge level), type (subtype), has (powers it already has)
const DRAKE_NEEDS = {
  'Aether Bite': { at: 7, type: ['Aether'] }, Blindsense: { at: 11, has: ['Scent'] }, 'Breath Weapon, Improved': { at: 11, has: ['Breath Weapon'] }, 'Breath Weapon, Greater': { at: 15, has: ['Breath Weapon', 'Breath Weapon, Improved'] },
  'Burrow, Improved': { at: 7, type: ['Earth'], has: ['Burrow'] }, 'Energy Bite': { at: 7, type: ['Cold', 'Fire'], has: ['Breath Weapon'] }, Flight: { at: 7, has: ['Glide'] }, 'Flight, Improved': { at: 11, has: ['Glide', 'Flight'] },
  'Flight, Greater': { at: 15, type: ['Air'], has: ['Glide', 'Flight', 'Flight, Improved'] }, 'Keen Mind': { has: ['Intellect'] }, Mount: { at: 7, has: ['Glide'] }, 'Mount, Improved': { at: 11, has: ['Glide', 'Mount'] }, 'Swim, Improved': { at: 7, type: ['Water'], has: ['Swim'] },
};
const drakeType = cls => pickedFor(cls, 'drakeType')[0] || '';
const drakeFree = (cls, l) => { const t = DRAKE_TYPES.find(x => x[0] === drakeType(cls)); return t && !(t[1] === 'Breath Weapon' && l < 3) ? [t[1]] : []; };
/** Powers the drake has when its charge is at class level k (the pick at k itself left out with before). */
const drakePowers = (cls, k, before) => { const r = drakeOf(cls); if (!r) return [];
  const own = [...drakeFree(cls, r.level(k)), ...Object.entries(((C.choices || {})[cls] || {}).drakePower || {}).filter(([l, v]) => v && (before ? parseInt(l, 10) < k : parseInt(l, 10) <= k)).map(x => x[1])];
  return drakeCarries(r, r.level(k)) && !own.includes('Mount') ? [...own, 'Mount'] : own; };
const drakeGrown = (r, n) => (r.sizes || DRAKE_SIZE_LEVELS).filter(l => l <= n).length;
/** A silver champion's drake has the mount power for free once it is bigger than its rider. */
const drakeCarries = (r, n) => !!r.mount && SIZE_ORDER.indexOf(DRAKE_SIZES[drakeGrown(r, n)]) > SIZE_ORDER.indexOf(sizeNameNow());
const drakePowerFits = (rec, s) => { const need = DRAKE_NEEDS[rec.n] || {}, r = drakeOf(s.cls), had = drakePowers(s.cls, s.k, true);
  return !!r && r.level(s.k) >= (need.at || 1) && (!need.type || need.type.includes(drakeType(s.cls))) && (need.has || []).every(p => had.includes(p)) && !had.includes(rec.n); };
for (const [arch, r] of Object.entries(DRAKE_ARCH)) {
  const at = l => { let k = r.from; while (r.level(k) < l) k++; return k; }, powers = (r.powers || DRAKE_POWER_LEVELS).map(at); // several powers can arrive together (a paladin's drake)
  (CLASS_CHOICES[r.cls] = CLASS_CHOICES[r.cls] || []).push(
    { id: 'drakeType', arch, at: r.from, from: () => DRAKE_TYPES.map(([n, p]) => ({ n, text: `Free power: ${p}${p === 'Breath Weapon' ? ` (${lc(n)}), from charge level 3` : ''}.` })), label: 'Drake subtype' },
    { id: 'drakePower', arch, at: powers, grp: 'drake-powers', fit: drakePowerFits, label: 'Drake power' },
    { id: 'drakeBreath', arch, at: r.from, hide: s => /^(Cold|Fire)$/.test(drakeType(s.cls)) || !drakePowers(s.cls, 20).includes('Breath Weapon'), names: ['Acid', 'Cold', 'Electricity', 'Fire'], under: s => drakeFree(s.cls, 20).includes('Breath Weapon') ? { id: 'drakeType' } : { id: 'drakePower', option: 'Breath Weapon' }, label: 'Breath weapon energy' });
}
const DRAKE_SIZES = ['Tiny', 'Small', 'Medium', 'Large', 'Huge'], DRAKE_DICE = ['1d3', '1d4', '1d6', '1d8', '2d6'];
const DRAKE_SKILLS = ['Appraise', 'Bluff', 'Climb', 'Craft', 'Diplomacy', 'Fly', 'Heal', 'Intimidate', 'Knowledge', 'Linguistics', 'Perception', 'Sense Motive', 'Spellcraft', 'Stealth', 'Survival', 'Swim', 'Use Magic Device'];
function drakeCalc(R, cls, n0) {
  const r = drakeOf(cls), n = petLevel(cls, n0), type = drakeType(cls); if (!type) return { cls, pet: 'drake', none: true, n };
  const grown = drakeGrown(r, n), size = DRAKE_SIZES[grown], nat = 2 * Math.floor(n / 3), had = drakePowers(cls, n0), has = p => had.includes(p);
  const energy = /^(Cold|Fire)$/.test(type) ? type : pickedFor(cls, 'drakeBreath')[0] || 'energy';
  const parts = [...(grown ? [['Str', 4], ['Dex', -2], ['Con', 2]].map(([a, v]) => ({ a, src: `Size: ${size}`, v: v * grown })) : []), ...(has('Intellect') ? [{ a: 'Int', src: 'Drake power: Intellect', v: 4 }] : []), ...(has('Keen Mind') ? ['Int', 'Wis', 'Cha'].map(a => ({ a, src: 'Drake power: Keen Mind', v: 2 })) : [])];
  const reach = size === 'Huge' ? 'reach 10 ft.' : '', fly = has('Flight, Greater') ? [80, 'good', 4] : has('Flight, Improved') ? [60, 'average', 0] : has('Flight') ? [40, 'clumsy', -8] : null, swim = has('Swim, Improved') ? 60 : has('Swim') ? 20 : 0, burrow = has('Burrow, Improved') ? 30 : has('Burrow') ? 10 : 0;
  const c = petBlock(R, cls, n, { size, die: 12, incs: [5, 10, 15, 20], abil: { Str: 8, Dex: 17, Con: 11, Int: 4, Wis: 10, Cha: 7 }, parts, good: ['fort', 'ref', 'will'], feats: [], freeSkills: [], perHD: 6, extraClassSkills: 0, classSkills: DRAKE_SKILLS,
    attacks: [{ k: 'bite', count: 1, dice: DRAKE_DICE[grown], heavy: has('Aether Bite'), note: [has('Energy Bite') && `plus 1d6 ${lc(energy)}`, has('Aether Bite') && 'full damage to incorporeal creatures', reach].filter(Boolean).join(', ') }, { k: 'tail slap', count: 1, dice: DRAKE_DICE[grown], secondary: true, note: reach }],
    fx: [...(fly && fly[2] ? [{ t: 'skill:Fly', type: 'untyped', v: fly[2], src: 'Maneuverability' }] : []), ...(fly || has('Glide') ? [{ t: 'skill:Fly', type: 'size', v: SIZE_FLY[size] || 0, src: 'Size' }] : []), ...(swim ? [{ t: 'skill:Swim', type: 'racial', v: 8, src: 'Swim speed' }] : [])] });
  c.ac = c.armorClass(() => [...(nat ? [{ src: `Natural armor (level ${n})`, v: nat, type: 'natural' }] : []), ...(grown ? [{ src: `Natural armor (size ${size})`, v: 2 * grown, type: 'natural' }] : [])]);
  c.type = type; c.speed = [`${grown >= 2 ? 30 : 20} ft.`, burrow && `burrow ${burrow} ft.`, fly && `fly ${fly[0]} ft. (${fly[1]})`, swim && `swim ${swim} ft.`].filter(Boolean).join(', ');
  const tier = has('Breath Weapon, Greater') ? ['8d6', 20, 5] : has('Breath Weapon, Improved') ? ['6d6', 15, 3] : has('Breath Weapon') ? ['4d6', 10, 1] : null;
  c.special = ['Darkvision 60 ft., low-light vision', 'Immune to sleep and paralysis', `${type} subtype`, tier && `Breath weapon ${tier[2]}/day: ${tier[0]} ${lc(energy)}, 60 ft. range, ${tier[1]}-ft. radius, Reflex DC ${10 + Math.floor(c.hd / 2) + c.M.Con + abilityFocus(c, /breath/i)} half`, has('Scent') && 'Scent', has('Blindsense') && 'Blindsense 10 ft.', has('Magic Attacks') && 'Magic attacks', has('Glide') && !fly && 'Glide',
    has('Mount, Improved') ? 'Carries any rider you choose' : has('Mount') ? 'Lets you ride it' : ''].filter(Boolean);
  c.lines = had.map((p, i) => [i && !(p === 'Mount' && r.mount && i === had.length - 1 && drakeCarries(r, n)) ? `Power ${i}` : 'Free power', `${p}: ${(optionNamed('drake-powers', p) || {}).text || ''}`]); c.notes = [r.note, 'Not an animal companion: no tricks, no armor or barding, and only one amulet or ring.'].filter(Boolean);
  return c;
}
const SIZE_FLY = { Tiny: 4, Small: 2, Medium: 0, Large: -2, Huge: -4 };
