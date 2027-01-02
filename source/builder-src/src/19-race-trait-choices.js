/* ---------- racial traits with a choice that is no skill ----------
   More rows of RACE_PICKS (19-race-picks.js): a terrain, a kind of foe, an energy, a venom... Besides the fields explained there:
     names    a choice that is only named: the list, or () => list. It changes no number by itself
     word     [pattern, picks => words]: words of the trait's own effect that the picks take the place of, so that
              "Stealth +4 when within that terrain type" says which terrain (raceWording)
     first    what Quick build picks, best first; without it the class's key ability or the first of the list
     few      how many picks are enough, when not all n are needed
     unless   alternate traits that are themselves one of the options: with one of them there is nothing to choose
     lose     a standard trait whose bonuses stop once the choice is made
     prof     { option: what it makes the character proficient with }, as profSource() takes it
   `also` may be a list of more sets. */
{
  const terrain = (re, no = []) => ({ n: 1, names: () => FAVORED_TERRAINS.filter(t => !no.some(x => t.startsWith(x))), first: ['Underground'], ...(re && { word: [re, ([t]) => `in chosen terrain (${lc(t)})`] }) });
  const foes = () => CLS('Ranger').enemies || [], humanoids = () => foes().filter(f => /^Humanoid/.test(f)), foeWord = re => [re, picks => lc(picks.join(' or '))];
  const ENERGIES = ['Acid', 'Cold', 'Electricity', 'Fire'], energy = { n: 1, names: ENERGIES, first: ['Fire'] };
  const druid = lv => () => D.spells.filter(s => s.lv && s.lv.druid === lv).map(s => s.n).sort();
  const feyMagic = { ...terrain(), also: [{ as: '0-level druid spells', n: 3, names: druid(0), first: ['Guidance', 'Detect Magic', 'Stabilize'] }, { as: '1st-level druid spell', n: 1, names: druid(1), first: ['Entangle'] }] };
  Object.assign(RACE_PICKS, {
    // the race builder
    'custom|Camouflage': terrain(/within that terrain type/), 'custom|Terrain Stride': terrain(),
    'custom|Bond to the Land': terrain(/in a specific terrain type[^;]*/),
    'custom|Ancient Foe': { n: 1, names: () => [...foes().filter(f => !/^Outsider/.test(f)), 'Outsider'].sort(), first: ['Undead'], word: foeWord(/(?:monsters|creatures) of that type/g) },
    'custom|Defensive Training, Lesser': { n: 1, names: humanoids, first: ['Humanoid (giant)'], word: foeWord(/humanoids of the chosen subtype/) },
    'custom|Hatred': { n: 2, few: 1, names: foes, first: ['Humanoid (orc)', 'Humanoid (goblinoid)'], word: foeWord(/creatures of these subtypes or this type/), hint: 'two subtypes of humanoids or outsiders, or one other type alone' },
    'custom|Elemental Assault': energy, 'custom|Elemental Weapons': energy,
    'custom|Elemental Summoner': { n: 1, names: ['Air', 'Earth', 'Fire', 'Water'] },
    'custom|Constant Spell-Like Divination': { n: 1, names: ['Detect Magic', 'Detect Poison', 'Detect Secret Doors', 'Detect Undead'] },
    'custom|Toxic': { n: 1, names: ['Life-Stealing Venom', 'Paralytic Venom', 'Weakening Venom'], first: ['Paralytic Venom'] },
    // standard races
    '*|Fey Magic': feyMagic, 'Gnome|Fey Magic (HotW)': feyMagic,
    'Ghoran|Natural Camouflage': terrain(/in their chosen terrain/, ['Planes', 'Urban', 'Water']),
    'Gnome|Bond to the Land': terrain(/in a specific terrain type[^;]*/),
    'Aphorite|Eternal Smith': { n: 1, names: ['Craft (armor)', 'Craft (bows)', 'Craft (weapons)'], first: ['Craft (weapons)'] },
    'Dwarf|Surface Survivalist': { n: 1, names: ['Hot climates', 'Cold climates'] },
    'Dwarf|Breath Weapon': { n: 1, names: ['Cold', 'Electricity', 'Fire'].flatMap(e => [`${e}, 15-foot cone`, `${e}, 20-foot line`]), first: ['Fire, 15-foot cone'] },
    'Tiefling|Scaled Skin': { n: 1, opts: energies(['Cold', 'Electricity', 'Fire']), first: ['Fire'] },
    'Suli|Energy Strike (Su)': { n: 1, opts: Object.fromEntries([['Earthfoot', 'acid'], ['Firehand', 'fire'], ['Icewalk', 'cold'], ['Shockshield', 'electricity']].map(([k, e]) => [`${k} (${e})`, `resist:${e} =5`])), first: ['Firehand (fire)'], lose: 'Energy Resistance' },
    'Wyrwood|Experimental Body': { n: 1, names: ['Blessed', 'Enchanted', 'Fey-Touched', 'Scorched'] },
    'Changeling|Hag Racial Trait': { n: 1, first: ['Hulking Changeling (annis hag)'], unless: ['Pyrophile', 'Mist Child', 'Object of Desire', "Ocean's Daughter"], opts: {
      'Crawling Skin (blood hag)': 'skill:Disguise +2 when made to look like a specific individual', 'Dead Eyes (mute hag)': 'saves +2 vs gaze attacks and visual illusions', 'Frostlaced Flesh (winter hag)': 'saves racial +2 vs cold effects',
      'Green Widow (green hag)': 'skill:Bluff racial +2 vs creatures that are sexually attracted to you', 'Hulking Changeling (annis hag)': 'damage:melee racial +1', 'Into the Wind (storm hag)': 'damage:ranged racial +1',
      'Moon Daughter (moon hag)': 'AC insight +1; will -2', 'Sea Lungs (sea hag)': '' } },
    'Ganzi|Ganzi Oddity': { n: 1, first: ['Quibble'], opts: {
      'Chaos Champion': '', 'Entropic Flesh': 'skill:Escape Artist +2; cmd +2 vs grapple', 'Prehensile Tail': '', 'Quibble': '',
      ...Object.fromEntries(['alter self', 'blur', 'detect thoughts', 'hideous laughter', 'minor image', 'shatter', 'spider climb'].map(s => [`Spell-like ability: ${s}`, ''])), 'Weaponplay': '' }, prof: { 'Weaponplay': { simple: true, martial: true } } },
  });
}
const raceChoiceOnly = sp => !!(sp.opts || sp.names);
const raceChoiceNames = sp => sp.opts ? Object.keys(sp.opts) : typeof sp.names === 'function' ? sp.names() : sp.names;
/** (trait name, its effect) => the effect with the picked terrain, foe... in its words. Read the picks once, use it for many traits. */
function raceWording() {
  const said = racePicks().filter(p => p.sp.word && p.picks.some(Boolean));
  return (n, fx) => { const p = fx && said.find(x => x.of === n); return p ? fx.replace(p.sp.word[0], () => p.sp.word[1](p.picks.filter(Boolean))) : fx; };
}
/** Standard traits whose bonuses stop because of a choice (`lose`). */
const raceTraitsLost = () => racePicks().filter(p => p.sp.lose && p.picks.some(Boolean)).map(p => p.sp.lose);
const racePickProfs = () => racePicks().flatMap(p => p.picks.filter(k => p.sp.prof && p.sp.prof[k]).map(k => profSource(`${k} (${p.of})`, p.sp.prof[k])));

/* Race builder traits that name an energy beside the pick (RB_REPEAT, param ENERGY): what each one gives. */
const ENERGY_NAMES = ['acid', 'cold', 'electricity', 'fire'];
const ENERGY_TRAITS = { 'Energy Resistance': e => `resist:${e} =5`, 'Improved Resistance': e => `resist:${e} =10`, 'Elemental Immunity': e => `immune:${e} =1` };
const raceEnergyEffects = () => builtTraits().flatMap(t => ENERGY_TRAITS[t.n] ? ENERGY_NAMES.filter(e => lc(t.param || '').includes(e)).flatMap(e => parseEffects(ENERGY_TRAITS[t.n](e), `Race: ${t.n} (${e})`)) : []);
