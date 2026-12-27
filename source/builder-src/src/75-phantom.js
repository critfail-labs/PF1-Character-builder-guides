/* ---------- phantom: the spiritualist's (and death druid's) spirit ----------
   Everything that is particular to a phantom. What it shares with an eidolon (ability scores, saves, attacks, skills) is petBlock
   in 75-pet-calc.js; the card is in 75-pet-view.js, its feats in 67-eidolon.js.
     PHANTOM_FOCUS   what an emotional focus changes besides the two skills and good saves, which are read from its text
     PHANTOM_ARCH    the archetypes that change the phantom (added to PET_ARCH, whose fields it uses, and those named there)
     FIGHT           powers that count only in a situation: the "In a fight" lines of the card
   A new focus = its text in the reference files and, if a number changes, a row here. Then tests/phantoms.js. */

/* Situations. at: class level it starts; fx(c, n): effects in the language of 20-effects.js; up: slam dice as so many sizes larger;
   grow: one size larger; dice(c, n): extra damage dice; alone: can't be counted together with the others ("All of it"). */
const FIGHT = {
  hated: { n: 'Hated target', at: 1, fx: c => `attack +2; damage +${Math.max(1, Math.floor(c.hd / 2))}`, dice: (c, n) => n >= 18 ? '5d6 sneak attack' : n >= 12 ? '3d6 sneak attack' : '' },
  fury: { n: 'Aura of fury', at: 7, fx: () => 'attack +2; ac -2' },
  mien: { n: 'Ferocious mien', at: 12, grow: 1, fx: () => 'Str size +2; Dex size -2; Str morale +2; Con morale +2; will morale +1; ac rage -2' }, // enlarge person and rage
  dutiful: { n: 'Against whoever attacked you (dutiful strike)', at: 1, up: 1, fx: () => 'attack +2' },
  defending: { n: 'Defending aura', at: 7, fx: () => 'ac deflection +2; cmd +2; saves +2' },
  despair: { n: 'Against the shaken or despairing', at: 1, fx: () => 'attack +2; damage +2' },
  retribution: { n: 'Against whoever attacked you (retribution)', at: 12, dice: () => '2d8 precision' },
  disregard: { n: 'Flagrant disregard', at: 1, fx: c => `attack +${2 + Math.floor(c.bab / 4)}; ac -${1 + Math.floor(c.bab / 4)}` },
  perfection: { n: 'Illusion of perfection', at: 17, fx: c => `damage +${Math.max(0, c.M.Cha)}` },
  determination: { n: 'Determination aura', at: 7, fx: () => 'attack competence +2; saves competence +2' },
  marked: { n: 'Against your marked target', at: 1, fx: () => 'attack +1', dice: (c, n) => `${1 + Math.floor(n / 5)}d6 negative energy` },
  usurp: { n: 'Usurp manifestation', at: 3, grow: 1, fx: (c, n) => `Str size +2; Dex size -2; ac natural +2${n >= 13 ? '; attack morale +2; saves morale +2; skills morale +2' : ''}` },
  triumph: { n: 'Triumphant spirit', at: 1, fx: () => 'attack competence +1; damage competence +1' },
  sneak: { n: 'Flanking (sneak attack)', at: 1, fx: () => 'attack +2', dice: c => `${Math.ceil(c.hd / 2)}d6 sneak attack` },
};
/* feat: a bonus feat; mind: the master has it too while the phantom is in their mind. abil, grows: ability changes at the start, and what grows
   in place of Dexterity. slamUp: slams as one size larger. crit: ruthless combatant. fx(hd): other numbers. more(c, n): lines of text.
   conduit: the spells of the Emotional Conduit feat, 1st to 6th level (Occult Adventures; Psychic Anthology, Occult Origins, Heroes from the Fringe). */
const PHANTOM_FOCUS = {
  Anger: { abil: { Str: 2, Dex: -2 }, grows: 'Str', feat: 'Power Attack', slamUp: true, fight: ['fury', 'mien'], conduit: ['Burst of Adrenaline', 'Rage', 'Howling Agony', 'Telekinetic Charge', 'Vengeful Outrage', 'Transformation'] },
  Dedication: { feat: 'Iron Will', mind: true, fight: ['dutiful', 'defending'], conduit: ['Invisibility Alarm', 'Spiritual Weapon', 'Cure Serious Wounds', 'Spell Immunity', 'Vampiric Shadow Shield', 'Greater Heroism'] },
  Despair: { fight: ['despair'], conduit: ['Touch of Gracelessness', 'Death Knell', 'Ray of Exhaustion', 'Crushing Despair', 'Suffocation', 'Eyebite'] },
  Desperation: { feat: 'Combat Reflexes', mind: true, more: c => [['Grapple', `${sgn(c.byDex)} with Dexterity (${sgn(c.byDex + 4)} below half its hit points)`]] },
  Fear: { feat: 'Stealthy', conduit: ['Heightened Awareness', 'Scare', 'Fear', 'Feast on Fear', 'Nightmare', 'Frightful Aspect'] },
  Greed: { crit: true, fx: hd => `skill:Appraise +${Math.max(1, Math.floor(hd / 2))}` },
  Hatred: { feat: 'Weapon Finesse', fight: ['hated'], conduit: ['Murderous Command', 'Disfiguring Touch', 'Bestow Curse', 'Debilitating Portent', 'Foster Hatred', 'Phantasmal Revenge'] },
  Jealousy: { feat: 'Deceitful', fight: ['retribution'], conduit: ['Compel Hostility', 'Life Pact', 'Ectoplasmic Snare', 'Entrap Spirit', 'Dominate Person', 'Unwilling Shield'] },
  Kindness: { conduit: ['Charm Person', 'Blessing of Courage and Life', 'Good Hope', 'Mass Charm Person', 'Waves of Ecstasy', 'Sympathy'],
    more: (c, n) => [['Aid another', `+3 for a friend, +4 for you${n >= 17 ? ', as a swift action' : n >= 12 ? ', as a move action' : ''}`], ...(n >= 7 ? [['Lay on hands', `${Math.floor(c.hd / 2)}d6, ${Math.max(1, Math.floor(c.hd / 2) + c.M.Cha)}/day${n >= 12 ? ', with four mercies' : ''}; a swift action on you`]] : [])] },
  Lust: { abil: { Con: 2, Dex: -2 }, grows: 'Con' },
  Pride: { fight: ['disregard', 'perfection'] },
  Remorse: { feat: 'Antagonize', conduit: ['Inflict Light Wounds', 'Disfiguring Touch', 'Howling Agony', 'Debilitating Portent', 'Nightmare', 'Harm'] },
  Suffering: { feat: 'Endurance', mind: true },
  Whimsey: { feat: 'Improved Dirty Trick', conduit: ['Color Spray', 'Hideous Laughter', 'Major Image', 'Hallucinatory Terrain', 'Baleful Polymorph', 'Mislead'], more: (c, n) => [['Dirty trick', `${sgn(c.cmb + 2)}${n >= 12 ? `; any maneuver from up to 15 ft. away, with Charisma ${sgn(c.byCha)} (dirty trick ${sgn(c.byCha + 2)})` : ''}`]] },
  Zeal: { crit: true, fight: ['determination'], fx: hd => `skill:Survival +${Math.max(1, Math.floor(hd / 2))} to follow tracks`, conduit: ['Delusional Pride', 'False Life', 'Heroism', 'Freedom of Movement', 'Joyful Rapture', 'Greater Heroism'] },
};
/** The mythic past of a priest of the fallen's phantom: what its number shows. sp: spell-like abilities. */
const FALLEN_HEROES = {
  Archmage: { text: (hd, n) => `Magic missile and sleep, each ${hd}/day${n >= 12 ? '; fireball and hold person, each 1/day' : ''} (caster level ${hd})` },
  Champion: { feats: n => ['Weapon Focus (slam)', ...(n >= 12 ? ['Greater Weapon Focus (slam)', 'Weapon Specialization (slam)'] : [])], fx: (hd, n) => n >= 12 ? 'attack +1' : '' },
  Guardian: { armor: 2, fx: (hd, n) => n >= 12 ? `hp +${2 * hd}` : '' },
  Hierophant: { text: (hd, n) => `Bane and bless, each ${hd}/day${n >= 12 ? '; prayer and searing light, each 1/day' : ''} (caster level ${hd})` },
  Marshal: { fight: ['triumph'], text: (hd, n) => `Triumphant spirit: allies get +1 on attack and damage rolls and on saves against charm and fear${n >= 12 ? '; when an attack of opportunity hits it, an ally may strike back' : ''}` },
  Trickster: { fight: ['sneak'], text: (hd, n) => `Sneak attack, as often a day as its Dexterity modifier${n >= 12 ? '; Stealth at full speed in dim light' : ''}` },
};
/** The skills of an involutionist's spirit phantom (Adventurer's Guide), by the shaman spirit. */
const SPIRIT_SKILLS = { battle: ['Intimidate', 'Sense Motive'], bones: ['Heal', 'Stealth'], flame: ['Acrobatics', 'Intimidate'], heavens: ['Acrobatics', 'Fly'], life: ['Diplomacy', 'Heal'], lore: ['Knowledge (arcana)', 'Linguistics'], nature: ['Knowledge (nature)', 'Survival'], stone: ['Appraise', 'Knowledge (engineering)'], waves: ['Diplomacy', 'Swim'], wind: ['Bluff', 'Sense Motive'] };
/* The archetypes, with the fields of PET_ARCH and: focus: in place of an emotional focus; foci: a choice of them on the card; onlyFoci: the emotional
   foci it may have; powers: { heading in the archetype's text: class level }, shown with the phantom's powers; fight: rows of FIGHT;
   less: levels it counts as fewer; swim: a swim speed; ownAbil: it uses its master's ability scores; noMagic: no magic attacks; gift: what its master
   gains from it (phantomGift): saves (against what), one (a single skill), near (only in some places). */
const PHANTOM_ARCH = {
  Ectoplasmatist: { gone: true }, 'Phantom Blade': { gone: true }, Exciter: { gone: true }, 'Soul Warden': { gone: true }, 'Totem Spiritualist': { gone: true },
  'Death Druid': { of: 'Druid', as: 'Spiritualist' },
  'Drowned Channeler': { swim: 30, gift: { near: true }, note: 'Water subtype. Its tether reaches twice as far under water and half as far above. It helps you from inside your mind only within 25 feet of a large body of water.' },
  'Fated Guide': { onlyFoci: ['Remorse'], feat: 'Deific Obedience', powers: { 'Divine Purpose': 1 } },
  'Geist Channeler': { focus: { n: 'Emotionless', feat: 'Iron Will', skills: ['Knowledge (arcana)', 'Knowledge (religion)'], good: ['ref', 'will'] }, abil: { Str: null, Wis: 12 }, slams: 1, slam: n => n >= 20 ? '2d10' : n >= 15 ? '2d8' : n >= 10 ? '2d6' : n >= 5 ? '1d10' : '1d8', only: 'incorporeal', noMagic: true,
    powers: { 'Unnerving Touch': 1, "Poltergeist's Knack": 7, 'Spectral Protection': 12, 'Malevolent Possession': 17 }, special: [[5, n => n >= 10 ? 'Swift action: its slam hurts solid creatures for 1 round' : 'Swift action: its slam hurts solid creatures for 1 round (half damage)']], note: 'It manifests only as an incorporeal phantom.' },
  'Grim Apostle': { foci: { Death: { feat: 'Fleet', skills: ['Knowledge (history)', 'Stealth'], good: ['fort', 'will'], fight: ['marked'], powers: { 'Marked for Death': 1, 'Fatal Aura': 7, 'No Escape': 12, 'Killing Word': 17 } },
    Famine: { feat: 'Weapon Finesse', feat2: 'Power Attack', skills: ['Perception', 'Sense Motive'], good: ['ref', 'will'], slamUp: true, bite: true, powers: { 'Ravenous Bite': 1, 'Aura of Starvation': 7, 'Wail of the Hungry': 12, 'Distended Gullet': 17 } },
    Pestilence: { feat: 'Great Fortitude', skills: ['Acrobatics', 'Heal'], good: ['fort', 'will'], powers: { 'Weakening Strike': 1, 'Aura of Flies': 7, 'Contagious Touch': 12, 'Virulent Attack': 17 } },
    War: { abil: { Str: 2, Dex: -2 }, grows: 'Str', crit: true, skills: ['Intimidate', 'Survival'], good: ['fort', 'ref'], fight: ['fury'], powers: { 'Ruthless Combatant': 1, 'Aura of Fury': 7, Bloodlust: 12, Juggernaut: 17 } } } },
  'Hag-Haunted': { onlyFoci: ['Anger', 'Hatred', 'Jealousy', 'Zeal'], abil: { Str: 14, Int: 9 }, powers: { 'Death Curse': 4 }, note: 'A hag\'s spirit: always evil, with an agenda of her own.' },
  Haunted: { fight: ['usurp'], powers: { 'Usurp Manifestation': 3, 'Usurp Spell': 8, 'Teleplasmic Surge': 13, 'Usurped Bond': 17, 'Ferocious Phantom': 18 } },
  Involutionist: { focus: { n: 'Spirit', skills: [], good: ['fort', 'ref'] }, note: 'It has one hex of its spirit, another at 7th, 12th and 17th level, and the special ability of a shaman\'s spirit animal.' },
  Necrologist: { undead: true, gift: { saves: 'death effects, energy drain and negative energy' }, powers: { 'Cling of the Grave': 1, 'Unnatural Aura': 5, 'Channel Resistance': 6, Lifedrinker: 13 }, note: 'An undead phantom: no Constitution, d8 Hit Dice with its Charisma modifier. Its slam damage misses the increases at 5th and 13th level.' },
  'Plague Eater': { less: 1, gift: { saves: 'disease', one: true }, note: 'You may choose another focus each morning. The phantom counts as one level lower.' },
  'Priest of the Fallen': { hero: true, note: 'It is always manifested, never in your mind. You call one hero a day.' },
  Quintessentialist: { ownAbil: true, note: 'Your exemplar has your own ability scores, casts your spells and may borrow your gear and feats. While it is out you have -2 on all ability scores and lose 1d6 hit points a round.' },
  Scourge: { powers: { 'Spell Scourge': 4, 'Endure Torment': 6, 'Inflict Pain': 7, 'Ectoplasmic Swarm': 12 } },
  'Shadow Caller': { pet: 'phantom', focus: { n: 'Shade', feat: 'Lightning Reflexes', skills: ['Intimidate', 'Stealth'], good: ['ref', 'will'] }, powers: { 'Weakening Touch': 1, 'Umbral Shroud': 7, 'Shadow Caster': 12, 'Midnight Shroud': 17, 'Shadow Bound': 1 } },
  'Usher of Lost Souls': { powers: { 'Disrupting Phantom': 4 } },
  'Ward Spiritualist': { die: 8, bab: hd => Math.floor(hd * 0.75), only: 'ectoplasmic', note: 'A kami phantom: d8 Hit Dice, attack bonus three-quarters of its Hit Dice, ectoplasmic form only.' },
  'Zeitgeist Binder': { powers: { 'Settlement Avatar': 2 } },
};
for (const [n, a] of Object.entries(PHANTOM_ARCH)) { a.n = n; a.pet = a.pet || (a.of ? undefined : 'phantom'); if (a.less) a.level = l => Math.max(1, l - a.less); }
Object.assign(PET_ARCH, PHANTOM_ARCH);

/* ----- which phantom ----- */
/** The class whose phantom this is, or ''. */
const phantomClass = () => (heldClasses().find(([cls]) => PETS[petLike(cls)] === 'phantom') || [''])[0];
/** Whether the character's archetypes leave the choice of this emotional focus; whether there is one to choose at all. */
const phantomMay = focus => petArchs('Spiritualist').every(a => !a.onlyFoci || a.onlyFoci.includes(focus));
const phantomHasFocus = () => !petArchs('Spiritualist').some(a => a.focus || a.foci);
/** The class levels a phantom counts as: with Phantom Ally four more, at most the character level. */
const phantomLevel = l => featWritten('Phantom Ally') ? Math.max(l, Math.min(l + 4, C.level)) : l;
const phantomSpirit = cls => coptKey(pickedFor(cls, 'spirit')[0] || '').replace(/ spirit$/, '');
/** The emotional focus, or what the archetype has in its place: { n, text, skills, good, ... as in PHANTOM_FOCUS }; null: none chosen. */
function phantomFocus(cls) {
  const archs = petArchs(cls), foci = archs.find(a => a.foci)?.foci, own = archs.find(a => a.focus)?.focus, S = petSet(cls);
  if (foci) { const n = S.focus in foci ? S.focus : 'War'; return { n, ...foci[n] }; }
  if (own) { const sp = own.n === 'Spirit' && phantomSpirit(cls); return sp ? { ...own, n: cap(sp) + ' spirit', skills: SPIRIT_SKILLS[sp] || [] } : own; }
  const rec = optionNamed('phantom-focus', pickedFor(cls, 'phantom')[0]); if (!rec) return null;
  const text = rec.text || '', sk = /ranks in ([A-Z][\w ()]*?) and (?:in )?([A-Z][\w ()]*?) equal/.exec(text), sv = /Good Saves: (\w+) and (\w+)/.exec(text), SAVES = { Fortitude: 'fort', Reflex: 'ref', Will: 'will' };
  return { n: rec.n, text, ...PHANTOM_FOCUS[rec.n], skills: sk ? [sk[1], sk[2]] : [], good: sv ? [SAVES[sv[1]], SAVES[sv[2]]] : ['fort', 'will'] };
}
/** The powers in a focus's text: [[class level, name, text]]. A paragraph without a heading belongs to the one before. */
function emotionPowers(text) {
  const out = []; for (const p of String(text || '').split(/\n+Other \w+-Focused Abilities/i)[0].split(/\n+/).slice(1)) {
    const m = /^([^\n:]{3,60}?)(?: \((?:Su|Ex|Sp)\))?: (.+)/.exec(p);
    if (m) out.push([+(/^(?:When [\w' -]*? reaches|At) (\d+)\w\w level/.exec(m[2]) || [0, 1])[1], m[1], m[2]]); else if (out.length) out[out.length - 1][2] += ' ' + p;
  }
  return out.filter(([, name]) => !/^(Skills|Good Saves)$/.test(name));
}
/** The same from an archetype's text, by the headings listed with their levels. */
function archPowers(arch, powers) {
  const text = '\n' + String((D.archetypes.find(a => a.n === arch && archKey(a.cls) === 'spiritualist') || {}).text || '').replace(/’/g, "'");
  return Object.entries(powers || {}).map(([name, l]) => { const m = new RegExp(`\\n${name}(?: \\([^)\\n]*\\))?:? ([^\\n]+)`).exec(text); return [l, name, m ? m[1] : '']; });
}

/* ----- the numbers ----- */
const SMALL_SLAM = { '1d6': '1d4', '1d8': '1d6', '1d10': '1d8', '2d6': '1d10', '2d8': '2d6' }; // table 1-12
/** Slam damage of a Medium phantom, by class level; an undead one misses the steps at 5th and 13th. */
const phantomSlam = (n, undead) => ['1d6', '1d8', '1d10', '2d6', '2d8'][undead ? [9, 17].filter(l => n >= l).length : Math.floor((n - 1) / 4)];
const slamAs = (dice, steps) => steps < 0 ? SMALL_SLAM[dice] || dice : steps ? slamAs(DIE_UP[dice] || dice, steps - 1) : dice;
/** sit: a situation to count in, { fx: effects as text, up: slam dice as so many sizes larger, grow: sizes larger } (phantomFight). */
function phantomCalc(R, cls, n0, sit = {}) {
  const n = petLevel(cls, n0), archs = petArchs(cls), S = petSet(cls), F = phantomFocus(cls); if (!F) return { cls, pet: 'phantom', none: true };
  const hd = petHD(n), grow = PET_TABLE.phantom[n - 1], armor = PET_TABLE.armor[n - 1], undead = archs.some(a => a.undead), swap = F.grows || 'Dex', hero = archs.some(a => a.hero) ? FALLEN_HEROES[pickedFor(cls, 'hero')[0]] || {} : {};
  const size0 = ['Small', 'Large'].includes(S.size) ? S.size : 'Medium', size = SIZE_ORDER[SIZE_ORDER.indexOf(size0) + (sit.grow || 0)], steps = SIZE_ORDER.indexOf(size) - SIZE_ORDER.indexOf('Medium');
  const asIf = Math.max(F.slamUp ? 1 : 0, sit.up || 0); // "as if larger" doesn't add up with more of its kind, only with real growth
  const mine = archs.some(a => a.ownAbil) && R.abil ? Object.fromEntries(ABIL.map(a => [a, (R.abil[a] || {}).total ?? 10])) : {};
  const own = archs.find(a => a.slam), swim = archs.find(a => a.swim)?.swim, feats = [archs.find(a => a.feat)?.feat || F.feat, F.feat2, ...(hero.feats ? hero.feats(n) : [])].filter(Boolean);
  const c = petBlock(R, cls, n, { size, undead, abil: Object.assign({ Str: 12, Dex: 14, Con: 13, Int: 7, Wis: 10, Cha: 13 }, archs.find(a => a.abil)?.abil, mine, undead && { Con: null }),
    parts: [...Object.entries(F.abil || {}).map(([a, v]) => ({ a, src: `Focus: ${F.n}`, v })), ...(grow ? [swap, 'Cha'].map(a => ({ a, src: `${swap}/Cha bonus (level ${n})`, v: grow })) : [])],
    good: F.good, feats, attacks: [{ k: F.bite ? 'bite' : 'slam', count: archs.find(a => a.slams)?.slams || 2, asIf, dice: slamAs(own ? own.slam(n) : phantomSlam(n, undead), steps + asIf), note: F.crit ? n >= 11 ? '19–20/×3' : '19–20' : '' }],
    freeSkills: F.skills, perHD: 4, extraClassSkills: 1, classSkills: ['Bluff', 'Craft', 'Fly', 'Intimidate', 'Knowledge (planes)', 'Perception', 'Sense Motive', 'Stealth'],
    fx: parseEffects([F.fx && F.fx(hd), hero.fx && hero.fx(hd, n), swim && 'skill:Swim racial +8', sit.fx].filter(Boolean).join('; '), 'Phantom') });
  const only = archs.find(a => a.only)?.only, plus = type => hero.armor ? [{ src: 'Guardian', v: hero.armor, type }] : [], up = type => armor ? [{ src: `Armor bonus (level ${n})`, v: armor, type }] : [];
  c.n0 = n0; c.focus = F; c.only = only; c.incLv = PET_INCREASES.filter(l => l <= n);
  // the armor bonus is an increase of the form's own natural armor or deflection, so they add up; two different deflection bonuses don't
  c.ecto = only === 'incorporeal' ? null : c.armorClass(() => [{ src: 'Ectoplasmic form', v: 2, type: 'natural' }, ...up('natural'), ...plus('natural')]);
  c.incorp = only === 'ectoplasmic' ? null : c.armorClass(M => [{ src: 'Incorporeal form', v: 2, type: 'dodge' }, { src: 'Cha (incorporeal)', v: Math.max(0, M.Cha), type: 'deflection' }, ...up('deflection'), ...plus('deflection')]);
  c.ac = c.ecto || c.incorp; c.dr = c.ecto ? n >= 20 ? 'DR 15/—' : n >= 15 ? 'DR 15/magic' : n >= 10 ? 'DR 10/magic' : n >= 5 ? 'DR 5/magic' : 'DR 5/slashing' : '';
  if (sit.fx != null) return c; // only the numbers of a situation
  const sz = (SIZES[size] || [0, 0])[1], land = 30 + c.fcb.speed + 5 * c.feats.filter(f => /^fleet\b/i.test(f)).length; c.byDex = c.bab + c.M.Dex + sz; c.byCha = c.bab + c.M.Cha + sz; c.dc = 10 + Math.floor(hd / 2) + c.M.Cha;
  c.speed = `${land} ft.` + (swim ? `, swim ${swim} ft.` : '') + (n >= 9 && c.incorp ? ', fly 40 ft. (good; incorporeal form)' : '');
  c.special = [[1, 'Darkvision 60 ft., link, share spells'], [1, c.ecto ? 'Phase lurch (solid form walks through walls at half speed)' : ''], [1, c.incorp && !archs.some(a => a.noMagic) ? 'As a ghost its slams hurt only other incorporeal creatures' : ''], [3, `Deliver touch spells (${(n >= 12 ? 50 : 30) + (hasFeat('Distant Delivery') ? 20 : 0)} ft.)`],
    [4, archs.some(a => a.noMagic) ? '' : 'Magic attacks' + (n >= 10 ? ' (and its alignment)' : '') + (hasFeat('Phantom Fighter') ? ', ghost touch' : '')], [6, replacedBy('devotion') || undead ? '' : 'Devotion (+4 morale on Will saves against enchantment)'], [9, c.incorp ? 'Incorporeal flight' : ''], [9, c.ecto && hasFeat('Phantom Fortification') ? '50% to ignore critical hits and sneak attacks (solid form)' : ''],
    [1, hero.text ? hero.text(hd, n) : ''], ...archs.flatMap(a => a.special || []).map(([l, t]) => [l, t(n)])].filter(([l, t]) => t && l <= n).map(x => x[1]);
  c.lines = [...emotionPowers(F.text), ...archs.flatMap(a => archPowers(a.n, a.foci ? F.powers : a.powers)), ...spiritPowers(cls, F)].filter(([l]) => l <= n).sort((a, b) => a[0] - b[0]).map(([l, name, t]) => [l, `${name}: ${t}`]);
  if (archs.some(a => a.feat && F.feat)) c.lines = c.lines.filter(([, t]) => !/^Antagonistic:/.test(t)); // a fated guide's divine purpose stands in its place
  c.fight = [...(F.fight || []), ...(hero.fight || []), ...archs.flatMap(a => a.fight || [])].map(k => FIGHT[k]).filter(x => x.at <= n);
  c.more = () => phantomRows(R, cls, c);
  return c;
}
/** What the spirit of an involutionist gives: the hexes are the player's choice, so they stand together. */
function spiritPowers(cls, F) {
  if (!/ spirit$/.test(F.n) || !phantomSpirit(cls)) return []; const rec = optionNamed('shaman-spirits', phantomSpirit(cls) + ' spirit'), t = String((rec || {}).text || '').replace(/’/g, "'"), animal = /Spirit Animal:?\s*([^\n]+)/i.exec(t);
  const picked = pickedFor(cls, 'phantomhex'); return [...(animal ? [[1, 'Spirit animal', animal[1]]] : []), ...(rec ? optionsInText(rec, 'Hexes') : []).filter(h => picked.some(p => coptKey(p) === coptKey(h.n))).map(h => [1, h.n, h.text])];
}
/** What it can do in a fight: Power Attack, the feat Spiritualist's Call and the powers of its focus, as rows like those of FIGHT. */
function phantomSits(c) {
  const has = f => c.feats.some(x => lc(x) === f), pa = 1 + Math.floor(c.bab / 4), call = c.M.Dex > c.M.Str && (has('weapon finesse') || eitrOn()) ? 'Dex' : 'Str', solid = c.abil.Str.total != null;
  return [...(solid && (has('power attack') || eitrOn()) ? [{ n: 'Power Attack', fx: () => `attack -${pa}; damage +${2 * pa}` }] : []), ...(solid && hasFeat("Spiritualist's Call") ? [{ n: "First 10 minutes (Spiritualist's Call)", fx: () => `${call} enhancement +2` }] : []), ...c.fight];
}
/** Its numbers with some of these rows counted in; dice: the extra damage dice. */
function phantomWith(R, c, list) {
  const most = k => list.reduce((t, s) => Math.max(t, s[k] || 0), 0), x = phantomCalc(R, c.cls, c.n0, { fx: list.map(s => s.fx ? s.fx(c, c.n) : '').filter(Boolean).join('; '), up: most('up'), grow: most('grow') });
  x.dice = list.map(s => s.dice && s.dice(c, c.n)).filter(Boolean); return x;
}
/** Average damage of a full attack with all of it against an armor class; Power Attack only when it helps. */
function phantomAverage(R, c, ac) {
  const roll = d => (m => m ? m[1] * (+m[2] + 1) / 2 : 0)(/(\d+)d(\d+)/.exec(d)), of = x => x.attacks.reduce((t, a) => {
    const p = Math.min(.95, Math.max(.05, (21 + a.atk - ac) / 20)), crit = /19/.test(a.note) ? .1 : .05, more = /×3/.test(a.note) ? 2 : 1, hit = Math.max(1, roll(a.dmg) + +(/[+−-]\d+$/.exec(a.dmg) || ['0'])[0].replace('−', '-'));
    return t + (/^\d+/.exec(a.n) || [1])[0] * p * (hit * (1 + crit * more) + x.dice.reduce((s, d) => s + roll(d), 0)); }, 0);
  const all = phantomSits(c); return Math.max(of(phantomWith(R, c, all)), of(phantomWith(R, c, all.filter(s => s.n !== 'Power Attack'))));
}
/** The lines under the stat block: the save DC of its powers and what its numbers are in a fight. */
function phantomRows(R, cls, c) {
  const out = [], n = c.n, sits = phantomSits(c);
  if (c.lines.some(([, t]) => /\bDC (?:=|for these|of the effect)|must succeed at a (?:Will|Fortitude)/.test(t))) out.push(['Save DC of its powers', `${c.dc} <span class="mut">(10 + half its Hit Dice + Charisma)</span>`]);
  for (const [l, t] of (c.focus.more ? c.focus.more(c, n) : [])) out.push([l, esc(t)]);
  const line = list => { const x = phantomWith(R, c, list);
    const dice = x.dice.map(d => ` + ${d}`).join(''), ac = f => c[f] && x[f].total !== c[f].total ? `AC ${x[f].total}${f === 'incorp' && c.ecto ? ' as a ghost' : ''}` : '';
    const same = !dice && x.attacks.every((a, i) => a.atk === c.attacks[i].atk && a.dmg === c.attacks[i].dmg);
    return [same ? '' : x.attacks.map(a => `${a.n} ${sgn(a.atk)} (${a.dmg}${dice}${a.note ? ', ' + a.note : ''})`).join(', '), ac('ecto'), c.ecto ? '' : ac('incorp'), x.hp.total !== c.hp.total ? `${x.hp.total} hit points` : ''].filter(Boolean).join(', '); };
  if (sits.length) out.push(['In a fight', [...sits.map(s => [s.n, line([s])]), ...(sits.length > 1 ? [['All of it', line(sits)]] : [])].map(([name, t]) => `<br>${esc(name)}: ${esc(t)}`).join('')]);
  if (n >= 8 && c.ecto && !replacedBy('bonded manifestation') && petArchs(cls).every(a => !NO_ECTO.includes(a.n)) && cls === 'Spiritualist') out.push(['Your own tendrils (bonded manifestation)', compAttackText(c)]);
  return out;
}
/** Warnings for a phantom that can't be (petOpen, 75-pet-view.js). */
function phantomOpen(c, O) {
  if (c.size === 'Large' && raceSizeName() !== 'Large') O.push({ id: 'phsize', label: 'CHECK', bad: true, title: 'A Large phantom needs a Large master', body: 'A phantom is as big as you or one size smaller; only a Small character may have one that is a size bigger. Change its size on the Class tab.' });
  if (phantomHasFocus() && !phantomMay(c.focus.n)) O.push({ id: 'phfocus', label: 'CHECK', bad: true, title: `Your archetype doesn't allow the ${c.focus.n} focus`, body: `Choose ${petArchs(c.cls).map(a => a.onlyFoci).find(Boolean).join(', ')} on the Class tab.` });
  if (c.focus.slamUp && c.feats.some(f => /^improved natural attack/i.test(f))) O.push({ id: 'phina', label: 'CHECK', title: `Improved Natural Attack does nothing for a phantom of ${c.focus.n}`, body: 'Its slams already count as one size larger, and two effects of that kind don\'t add up. Another feat is worth more.' });
}

/* ----- what the phantom does for its master ----- */
const IN_MIND = 'Phantom in your mind', NO_ECTO = ['Necrologist', 'Geist Channeler', 'Ward Spiritualist'];
const ownSkillFocus = s => hasFeat(`Skill Focus (${s})`) && chosenFeats().some(f => lc(f.n) === lc(`Skill Focus (${s})`)) ? '' : featEffect(`Skill Focus (${s})`, ranksIn);
const lentFeat = f => hasFeat(f) ? '' : featEffect(f, ranksIn);
/** Shared consciousness: Skill Focus in the focus's two skills and the bonus against mind-affecting effects. always: from fused consciousness on. */
function phantomGift(n, always) {
  const F = phantomFocus('Spiritualist'), gift = Object.assign({}, ...petArchs('Spiritualist').map(a => a.gift || {})), fused = n >= 10 && !gift.near && !replacedBy('fused consciousness') && !hasArch('Shadow Caller');
  if (always !== fused && !(always === false && F && F.mind)) return '';
  const skills = F ? gift.one ? F.skills.filter(s => pickedFor('Spiritualist', 'keptskill').includes(s)) : F.skills : [];
  return [...(always === fused ? [`saves +${n >= 12 ? 8 : 4} vs ${gift.saves || 'mind-affecting effects'}`, ...skills.map(ownSkillFocus)] : []), !always && F && F.mind ? lentFeat(F.feat) : ''].filter(Boolean).join('; ');
}
/** Spiritual interference: beside the phantom. */
const besidePhantom = n => { const v = n >= 12 && !replacedBy('greater spiritual interference') ? 4 : 2; return `ac shield +${v}; saves circumstance +${v}`; };
const hagGift = n => [ownSkillFocus('Bluff'), 'spelldc:necromancy +' + ((hasFeat('Spell Focus (necromancy)') ? 0 : 1) + (n >= 12 && !hasFeat('Greater Spell Focus (necromancy)') ? 1 : 0))].filter(t => t && !/\+0$/.test(t)).join('; ');
const manifestation = at => n => n < at || NO_ECTO.some(hasArch) ? '' : `ac shield +4${n >= 13 ? '; ac armor +6' : ''}${hasArch('Drowned Channeler') ? '; speed:swim =30' : ''}`;
addClassFx({
  Spiritualist: [
    ['', 'shared consciousness', 1, n => phantomGift(n, false), IN_MIND], ['', 'fused consciousness', 10, n => phantomGift(n, true)], ['', 'empowered consciousness', 20, 'immune:mind-affecting effects =1', IN_MIND],
    ['', 'spiritual interference', 4, besidePhantom, 'Beside your phantom'], ['', 'bonded manifestation', 3, manifestation(3), 'Bonded manifestation: solid'], ['', 'bonded manifestation', 18, 'speed:fly =30', 'Bonded manifestation: ghostly'],
    ['Plague Eater', 'spiritual interference', 4, n => n >= 12 ? 'immune:disease =1' : 'saves circumstance +4 vs disease', 'Beside your phantom'],
    ['Grim Apostle', 'hardened soul', 1, n => `saves +${4 + 2 * Math.floor(n / 6)} vs death effects, possession and soul magic`, IN_MIND],
    ['Shadow Caller', 'inhabit shadow', 1, n => [`skill:Stealth circumstance +${n >= 12 ? 8 : 4}; sense:darkvision =60`, ownSkillFocus('Intimidate'), ownSkillFocus('Stealth')].filter(Boolean).join('; '), 'Shade in your shadow'],
    ['Exciter', 'emotional focus', 7, () => { const F = phantomFocus('Spiritualist'), k = F && (F.fight || []).find(x => /^(fury|defending|determination)$/.test(x)); return k ? FIGHT[k].fx() : ''; }, 'Aura of your emotional focus'],
    ['Hag-Haunted', 'hag phantom', 1, n => n < 10 ? hagGift(n) : '', IN_MIND], ['Hag-Haunted', 'hag phantom', 10, hagGift],
    ['Onmyoji', 'spiritual resistance', 1, saveVs(n => 2 + Math.min(3, Math.floor(n / 6)), 'the magic of fey, outsiders and incorporeal undead'), IN_MIND],
    ['Seeker of Enlightenment', 'echoes of expertise', 1, n => { const F = phantomFocus('Spiritualist'); return F ? F.skills.map(s => `skill:${s} +${n}`).join('; ') : ''; }],
    ['Seeker of Enlightenment', 'echoes of expertise', 1, n => n < 10 ? 'saves +2 vs mind-affecting effects' : '', IN_MIND], ['Seeker of Enlightenment', 'echoes of mastery', 10, n => `saves +${n >= 12 ? 4 : 2} vs mind-affecting effects`],
  ],
  Druid: [['Death Druid', 'bonded manifestation', 4, manifestation(4), 'Bonded manifestation: solid'], ['Death Druid', 'bonded manifestation', 18, 'speed:fly =30', 'Bonded manifestation: ghostly']],
});

/* ----- choices and spells ----- */
Object.assign(CLASS_CHOICES.Spiritualist.find(s => s.id === 'phantom'), { fit: r => phantomMay(r.n), hide: () => !phantomHasFocus() });
asPick('Druid', 'Death Druid', 'phantom', 1, 'Phantom emotional focus', { grp: 'phantom-focus' });
asPick('Spiritualist', 'Plague Eater', 'keptskill', 1, 'Skill Focus from your phantom (one of its two skills)', { from: () => ((phantomFocus('Spiritualist') || {}).skills || []).map(n => ({ n, text: '' })) });
asPick('Spiritualist', 'Priest of the Fallen', 'hero', 1, 'Mythic past of your phantom', { names: Object.keys(FALLEN_HEROES) });
Object.assign(CLASS_CHOICES.Spiritualist.find(s => s.id === 'spirit'), { fit: r => coptKey(r.n).replace(/ spirit$/, '') in SPIRIT_SKILLS });
asPick('Spiritualist', 'Involutionist', 'phantomhex', [1, 7, 12, 17], 'Hex of the phantom', { from: () => { const s = phantomSpirit('Spiritualist'), rec = s && optionNamed('shaman-spirits', s + ' spirit'); return rec ? optionsInText(rec, 'Hexes') : []; } });
ARCH_SPELLS.push(...Object.entries(PHANTOM_FOCUS).filter(([, f]) => f.conduit).map(([focus, f]) => ({ cls: 'Spiritualist', arch: 'Emotional Conduit', when: () => featWritten('Emotional Conduit') && phantomHasFocus() && coptKey(pickedFor('Spiritualist', 'phantom')[0] || '') === lc(focus),
  known: f.conduit.map((n, i) => [at6(i + 1), i + 1, n]) })));
