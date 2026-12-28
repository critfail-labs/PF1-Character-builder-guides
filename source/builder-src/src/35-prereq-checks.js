/* ---------- prerequisites that are not numbers ----------
   checkFeat (30-calc.js) decides ability scores, attack bonus, skills and feats itself. Everything else a feat can ask for
   is decided here: race, racial traits, deity, alignment, size, class features, spells, and the sentences build_data.py
   keeps as plain text (req_text). Every check answers [true | false | null, text for the player]:
   false is a prerequisite that is certainly missing, null one the builder can't know ("must have died at least once").
   When in doubt the answer is null: a wrong "not met" is worse than a question.
   `ctx` is what checkFeat knows: { at: character level, hasF(feat name), casters: casterInfos, ranks(skill) }. */

const BOOK_CODE = /(?<=[a-z\])])(?:OA|ACG|APG|ARG|UC|UCA|UI|UM|UE|UW|HA|ISWG)?†?(?=$|[\s,.;)])/g; // "stareOA": the book the text's link points to
const noBook = s => String(s).replace(/\[([^\]]+)\]\([^)]*\)/g, '$1').replace(BOOK_CODE, '').trim();
const either = list => list.some(x => x === true) ? true : list.every(x => x === false) ? false : null;
const eachOf = list => list.some(x => x === false) ? false : list.every(x => x === true) ? true : null;

/* ---------- race ---------- */
const HALF_BLOODS = { 'half-elf': ['elf', 'human'], 'half-orc': ['orc', 'human'] }; // elf blood, orc blood: count as both
/** Every race the character counts as, in small letters. */
function racesCountedAs() {
  const r = C.race, own = lc(r.mode === 'custom' ? r.name : r.std), out = [own, ...(HALF_BLOODS[own] || [])];
  out.push(...String(raceQ('subtype') || '').split(/,\s*/).map(x => lc(x).replace(/ subtype$/, '')));
  if ((r.alts || []).some(a => lc(a.n) === 'scion of humanity')) out.push('human');
  for (const f of chosenFeats()) { const m = /^racial heritage \(([^)]+)\)/i.exec(f.n); if (m) out.push(lc(m[1])); }
  return out.filter(Boolean);
}
/** Is the character one of this race? A race made in the race builder may stand for another one, so it is never a plain no. */
function isOfRace(x) {
  const want = lc(noBook(x)), ethnic = /^(.*?) \((.*)\)$/.exec(want), base = ethnic ? ethnic[1] : want, counts = racesCountedAs();
  if (counts.includes(want)) return true;
  if (counts.includes(base)) return null; // "human (Hidden Frontier)": the right race, the people is for the player to say
  return C.race.mode === 'custom' ? null : false;
}
const traitWords = s => lc(noBook(s)).replace(/\((?:ex|su|sp|\d+ rp)\)/g, '').replace(/[’‘]/g, "'").replace(/[^a-z' -]/g, ' ').replace(/\s+/g, ' ').trim();
function hasRacialTrait(x) {
  const want = traitWords(x).replace(/ racial traits?$/, ''), held = [...heldRaceTraits().map(t => traitWords(t.n)), ...racesCountedAs().map(r => r + ' ')];
  if (want === 'luck') return held.some(t => /luck/.test(t));
  if (held.some(t => t === want || (want.length > 5 && (t.startsWith(want) || t.endsWith(want))))) return true;
  return C.race.mode === 'custom' || !RACE_TRAIT_NAMES.get().has(want) ? null : false;
}
const once = make => { let v; return { get: () => v || (v = make()) }; };
const RACE_TRAIT_NAMES = once(() => new Set([...(D.racial_traits || []).map(t => traitWords(t.n)), ...D.races.flatMap(r => (r.traits || []).map(traitWords))]));
const RACE_NAMES = once(() => new Set(D.races.map(r => lc(r.n))));
/* Creatures that are not player races: feats from monster books ask for them. */
const CREATURES = new Set(('urdefhan,ghoul,vampire,werebat-kin,troll,frost giant,stone giant,fire giant,nabasu,ogre,roper,babau,bunyip,derro,demon,half-demon,girtablilu,magical beast,animal,animal or magical beast,'
  + 'dragon type,moroi or nosferatu,shadow demon,centaur,horse,true dragon,half-ogre or ogre,roc,linnorm,serpentfolk,naga').split(','));
/** A creature a player character isn't, unless its race or template has the name. */
function isCreature(x) {
  const mine = [...racesCountedAs(), lc(JSON.stringify(C.template || ''))].join(' ');
  return x.split(' or ').some(w => mine.includes(w)) ? true : archetypesMention(x) || C.race.mode === 'custom' ? null : false;
}
function sizeFits(x) {
  const m = /(fine|diminutive|tiny|small|medium|large|huge|gargantuan|colossal)(?:.*?\b(smaller|larger))?/i.exec(x); if (!m) return null;
  const d = SIZE_ORDER.indexOf(sizeNameNow()) - SIZE_ORDER.findIndex(s => lc(s) === lc(m[1]));
  return !m[2] ? d === 0 : lc(m[2]) === 'smaller' ? d <= 0 : d >= 0;
}
function hasSubtype(x) {
  const want = lc(noBook(x)); if (/evil/.test(want)) return C.race.mode === 'custom' ? null : false;
  const r = RACE.get(lc(C.race.std)) || {}, text = lc([raceQ('type'), raceQ('subtype'), ...builtTraits().map(t => t.n), ...(customRace() ? [] : [r.type, r.subtype, r.text, ...(r.traits || [])])].join(' '));
  return text.includes(want) || racesCountedAs().includes(want) ? true : C.race.mode === 'custom' || !r.n ? null : false;
}

/* ---------- alignment and faith ---------- */
const ALIGN_TEST = { lawful: a => a[0] === 'L', chaotic: a => a[0] === 'C', good: a => a.endsWith('G'), evil: a => a.endsWith('E'), neutral: a => a.includes('N') };
/** "nongood", "lawful evil", "chaotic good or neutral good", "any neutral": null while no alignment is chosen. */
function alignFits(x, mine = C.alignment) {
  const t = lc(x).replace(/^(must be |any )+/, '').replace(/ alignment$/, '').trim(), a = mine;
  const one = w => { const exact = ALIGN_WORDS[w === 'neutral' ? 'neutral' : w]; if (exact) return a === exact;
    const m = /^(non-?)?(lawful|chaotic|good|evil|neutral)$/.exec(w); return m ? ALIGN_TEST[m[2]](a) !== !!m[1] : null; };
  const parts = t.split(/,? or |, /).filter(Boolean), end = / (good|evil)$/.exec(t); // "neutral or chaotic evil"
  const read = parts.map(p => one(p) === null && end ? one(p + end[0]) : one(p));
  return read.includes(null) ? null : a ? read.includes(true) : null;
}
const isAlignText = x => /^(?:must be |any )*(?:non-?)?(?:lawful|chaotic|good|evil|neutral)(?: (?:good|evil|neutral))?(?:,? or (?:lawful|chaotic|good|evil|neutral)(?: (?:good|evil|neutral))?)*(?: alignment)?$/i.test(x);
const DEITY_NAMES = once(() => new Set(D.feats.flatMap(f => (f.req || {}).deity || []).map(x => lc(x)).filter(x => !/^(a|an|one|the) /.test(x))));
function worships(x) {
  const want = lc(noBook(x)), mine = lc(C.deity || '').trim();
  if (/^a good deity/.test(want)) return !mine ? null : deityAlign() ? deityAlign().endsWith('G') : null;
  if (/^(a|an|one|the|any) /.test(want)) return null;
  if (worshipsNamed(want) !== null) return worshipsNamed(want); // 66-deities.js
  return !mine ? null : mine.startsWith(want) || want.startsWith(mine);
}

/* ---------- class features ---------- */
const DICE_FEATURES = [ // features whose dice count: [name, dice at this level]
  [/^sneak attack$/, at => sneakDice(at, null).total + archetypeSneak(at)], [/^channel (?:positive |negative )?energy$/, at => channelDiceAt(at)]];
function channelDiceAt(at) {
  let best = 0;
  for (const [c, n] of heldClasses(at)) for (let k = 1; k <= n; k++) for (const m of String((progRow(c, k) || [])[5] || '').matchAll(/channel (?:positive |negative )?energy (\d+)d6/gi)) best = Math.max(best, +m[1]);
  if (best) return best;
  if (![...tableFeatures(at)].some(k => /^channel (positive |negative )?energy$/.test(k))) return 0;
  return Math.max(1, ...heldClasses(at).map(([, n]) => Math.ceil(n / 2)));
}
/** Energy font: a medium channeling a hierophant channels energy from 6th level on. With another legend it is for the player to say. */
const energyFont = at => levelsIn('Medium', at) >= 6 && (pickedFor('Medium', 'spirit')[0] ? pickedFor('Medium', 'spirit')[0] === 'Hierophant' || null : null);
/* What gives a feature under another name, asked in this order after the class table. */
const FEATURE_ALSO = [
  [/^hex$/, at => (hasArch('Hexcrafter') && levelsIn('Magus', at) >= 4) || (hasArch('Hexenhammer') && levelsIn('Inquisitor', at) >= 3) ? null : false], // real hexes under another feature's name: for the GM to say
  [/^(animal companion|mount|special mount|hunter's bond \(hunting companions\))$/, at => hookAll('companionLevel', (h, n, cls) => h(levelsIn(cls, at)) || 0).some(v => v > 0)],
  [/^familiar$|^summon familiar$/, at => familiarSources().length > 0 || (levelsIn('Wizard', at) && !C.arcaneBond ? null : false)],
  [/^channel (?:(?:positive|negative) )?energy$/, at => energyFont(at) || false],
  [/^channel (positive|negative) energy$/, (at, m) => tableFeatures(at).has('channel energy') && (C.channel ? C.channel === m[1] : null)],
  [/^channel energy$/, at => ['positive', 'negative'].some(k => tableFeatures(at).has(`channel ${k} energy`)) || (levelsIn('Oracle', at) || levelsIn('Shaman', at) ? pickedWords().includes('channel') || null : false)], // the life mystery's revelation, the life spirit
  [/^domain$/, at => ['Cleric', 'Inquisitor', 'Druid'].some(c => levelsIn(c, at) && domainsOf(c).length)],
  [/^(bloodline|sorcerer bloodline)$/, at => !!levelsIn('Sorcerer', at)],
  [/^bardic performance$/, at => ['raging song', 'sermonic performance'].some(k => tableFeatures(at).has(k))], // both count as it for feats
  [/^armor training$/, at => chosenFeats().some(f => f.lvl <= at && /^Armor Focus/i.test(f.n))], // Armor Focus counts as it for armor mastery feats
  [/^weapon training$/, at => levelsIn('Swashbuckler', at) >= 5 || levelsIn('Gunslinger', at) >= 5 ? null : false], // swashbuckler weapon training, gun training: ask the GM
  [/^(greater )?rage$/, (at, m) => tableFeatures(at).has((m[1] || '') + 'bloodrage')], // bloodrage and touch of corruption count as these for feats, by their own text
  [/^lay on hands$/, at => tableFeatures(at).has('touch of corruption')],
  [/^(grit|panache)$/, (at, m) => tableFeatures(at).has(m[1] === 'grit' ? 'panache' : 'grit')], // either counts as the other for feats (Swashbuckler: Grit and Panache)
  [/^ki strike$/, at => tableFeatures(at).has('ki pool')],
  [/^trap$/, at => archFeatures().some(f => f.l <= at && /trap/i.test(f.n))],
];
/** A class table entry without its numbers: "sneak attack +3d6", "1st favored enemy" and "smite evil 2/day" are the features' names. */
const featureKey = x => normFeature(lc(x).replace(/\s*\([^)]*\)/g, '').replace(/\b\d+(?:st|nd|rd|th) (?!level)/g, '').replace(/\b\d+\/day\b|\+?\b\d+d\d+\b|\+\d+|\b\d+ (?:ft|feet)\b\.?/g, ' ').replace(/ \d+\s*$/, '')).replace(/ \d+$/, '');
/** The features the class tables have given by this level, archetypes taken into account. */
function tableFeatures(at) {
  const out = new Set();
  for (const ft of featuresUpTo(at)) for (const x of ft.text.split(/,\s*(?![^(]*\))/)) if (!replacedBy(x) && !takenAt(ft.cls, x, ft.n) && !(featureKey(x) === 'bardic performance' && !hasFeature(x, at))) out.add(featureKey(x));
  for (const f of archFeatures()) if (f.l <= at) out.add(featureKey(f.n));
  for (const f of vmcFeatures(at)) out.add(featureKey(f.n)); // variant multiclassing
  return out;
}
/* Deeds are not in the class tables: the class level each comes at (Ultimate Combat, Advanced Class Guide). */
const DEEDS = {
  Gunslinger: { 1: 'deadeye,dodge,quick clear', 3: 'initiative,pistol whip,utility shot', 7: 'dead shot,startling shot,targeting', 11: 'bleeding wound,expert loading,lightning reload', 15: 'evasive,menacing shot,luck', 19: "cheat death,death's shot,stunning shot" },
  Swashbuckler: { 1: 'derring do,dodging panache,opportune parry and riposte,riposte', 3: 'kip up,menacing swordplay,precise strike,initiative', 7: 'grace,superior feint,targeted strike', 11: 'bleeding wound,evasive,subtle blade', 15: 'dizzying defense,perfect thrust,edge', 19: 'cheat death,deadly stab,stunning stab' },
};
/** true or false for a deed ("pistol-whip deed", "gunslinger's dodge deed"), undefined for anything else. Amateur feats give one deed: null. */
function deedHeld(name, at) {
  const key = normFeature(name.replace(/ deed$/, '')).replace(/^(gunslinger|swashbuckler) /, ''); let found;
  for (const [cls, by] of Object.entries(DEEDS)) for (const [lv, list] of Object.entries(by)) if (list.split(',').includes(key) && !(cls === 'Gunslinger' && /^swashbuckler/.test(name)) && !(cls === 'Swashbuckler' && /^gunslinger/.test(name))) found = found || (levelsIn(cls, at) >= +lv && !replacedBy(name));
  return found === false && chosenFeats().some(f => /^amateur (gunslinger|swashbuckler)/i.test(f.n)) ? null : found;
}
/** Every feature name some class table gives. */
const CLASS_FEATURES = once(() => { const out = new Set();
  for (const c of Object.keys(D.classes)) for (let n = 1; n <= 20; n++) for (const x of String((progRow(c, n) || [])[5] || '').split(/,\s*(?![^(]*\))/)) { const k = featureKey(x); if (k.length > 2) out.add(k); }
  return out; });
/** What the player picked by name (talents, hexes, rage powers, domains...): a prerequisite may be one of them. */
const pickedWords = () => lc(JSON.stringify([C.talents, C.choices, C.school, C.bloodline, C.domains, C.domain, C.blessings]));
/** An archetype's text that names the feature may give it, or something that counts as it: then it is a question, never a no. */
const archetypesMention = word => word.length > 3 && C.archetypes.some(an => { const a = ARCH.get(lc(an)); return a && lc(a.text).replace(/[-–]/g, ' ').replace(/’/g, "'").includes(word); });
/** Does the character have this class feature (or, for a feature no class has, this racial ability)? false only when a class
    table or racial trait has the name and nothing on the character could give it. */
/** An archetype that gives this feature at a level not reached yet: a sky druid's wild shape at 6th. */
const givenLater = (plain, at) => C.archetypes.some(n => { const a = ARCH.get(lc(n)), cls = a && archClassOf(a); return cls && (a.gives || []).some(([f, k]) => featureKey(f) === plain && levelsIn(cls, at) < k); });
function featureHeld(x, at) {
  const known = CLASS_FEATURES.get(), nameIt = s => s.replace(/(?: (?:class|alchemist|rogue|magus|witch|gunslinger|swashbuckler|shadowdancer|paladin|prestige|feature|ability|discovery|talent|arcana|hex|deed))+s?$/, '');
  let name = nameIt(lc(noBook(x)).replace(/’/g, "'").replace(/†/g, '')); if (!known.has(featureKey(name))) name = name.replace(/(oa|acg|apg|uc)$/, ''); // req's own words are in small letters: "painful stareoa"
  if (/spell-like$|universal monster$/.test(name)) return hasSpellLike() || casterInfos(at).length ? null : false;
  const deed = deedHeld(name, at); if (deed !== undefined) return deed;
  const plain = featureKey(name), mine = tableFeatures(at), has = [plain, plain + 's', plain.replace(/s$/, '')].some(k => mine.has(k));
  const dice = /^(.*?) \+?(\d+)d6(?: \((?:positive|negative) energy\))?$/.exec(name), row = dice && DICE_FEATURES.find(([re]) => re.test(dice[1]));
  if (row) { const base = featureHeld(dice[1], at); return base === true ? row[1](at) >= +dice[2] : base; }
  if (has) return /\(/.test(name) ? null : true; // "favored enemy (dragon)": which one is the player's to say
  const rows = FEATURE_ALSO.filter(([re]) => re.test(name)), also = rows.length;
  for (const [re, held] of rows) { const r = held(at, re.exec(name)); if (r !== false) return r; }
  if (plain.length > 3 && pickedWords().includes(plain)) return true;
  if (givenLater(plain, at)) return false;
  if (archetypesMention(plain)) return null;
  if (also || [plain, plain + 's', plain.replace(/s$/, '')].some(k => known.has(k))) return false;
  return hasRacialTrait(name);
}

/* ---------- spells ---------- */
const spellTop = c => { const row = c.active ? c.SB.spd[c.lv] || [] : []; let top = -1; row.forEach((v, i) => { if (v != null) top = i + c.SB.spd_from; }); return top; };
const hasSpellLike = () => customRace() || /spell-like|magic|arcana/i.test(heldRaceTraits().map(t => t.n).join(' '));
/** "arcane spells", "3rd-level divine spells", "bard spells", "dispel magic": what the held classes can cast. */
function canCast(x, ctx) {
  const t = lc(noBook(x)).replace(/’/g, "'").replace(/^(?:the |able to |ability to )*(?:prepare or cast |spontaneously cast |cast |prepare )?/, '').replace(/ (?:as a spell|known|per day)$/, '');
  const m = /^(?:(?:a |at least one )?(\d)\w\w-level (?:or higher )?)?(?:(\w+) )?spells?$/.exec(t), casters = ctx.casters.filter(c => spellTop(c) >= 0);
  if (m && (!m[2] || /^(arcane|divine|psychic)$/.test(m[2]) || CLS(titled(m[2])))) {
    const fits = casters.filter(c => !m[2] || c.kind === m[2] || lc(c.cls).replace(/ \(unchained\)$/, '') === m[2]);
    return fits.some(c => spellTop(c) >= (+m[1] || 1));
  }
  return casters.length || hasSpellLike() ? null : false; // one named spell: a caster may know it
}
const titled = s => s.replace(/\b\w/g, c => c.toUpperCase());

/* ---------- sentences ---------- */
const countFeats = (type, n) => chosenFeats().filter(f => { const r = findFeat(f.n); return r && (r.ft || []).some(t => lc(t).includes(type)); }).length >= n;
const NUMBER_WORDS = { any: 1, one: 1, 'at least one': 1, two: 2, 'any one': 1, 'any two': 2, 'two or more': 2, 'at least two': 2, three: 3, 'at least three': 3 };
/* [what the clause looks like, (match, ctx) => true | false | null], first match decides. */
const CLAUSES = [
  [/^(?:you may only (?:select|gain|take) this feat at|may only be taken at|you must select this feat at) (?:1st|first) level$/, (m, ctx) => ctx.at === 1],
  [/^(?:character level )?(\d+)(?:st|nd|rd|th)(?: character)? level$|^character level (\d+)(?:st|nd|rd|th)?(?: or higher)?$/, (m, ctx) => ctx.at >= +(m[1] || m[2])],
  [/^(\d+)(?:st|nd|rd|th) mythic tier$/, m => !!(C.mythic && C.mythic.on !== false && (+C.mythic.tier || 0) >= +m[1])],
  [/^you must be non-mythic$/, () => !(C.mythic && +C.mythic.tier > 0)],
  [/^spell-like ability at caster level .*$/, () => hasSpellLike() ? null : false],
  [/^base attack bonus \+(\d+)$/, (m, ctx) => ctx.bab >= +m[1]],
  [/^weapon focus with .*weapons?$/, () => chosenFeats().some(f => /^weapon focus/i.test(f.n)) ? null : false],
  [/^(\d+)(?: or more)? (?:hd|hit dice)$/, (m, ctx) => ctx.at >= +m[1]],
  [/^(?:you have )?no levels in a class that (?:has|grants) the (.+?) class feature$/, (m, ctx) => !tableFeatures(ctx.at).has(featureKey(m[1]))],
  [/^cannot be an? (\w+)$/, (m, ctx) => CLS(titled(m[1])) ? !levelsIn(titled(m[1]), ctx.at) : null],
  [/^hidden sin empire specialization/, () => sinMage() && !!levelsIn('Wizard')],
  [/^cannot have a patron deity$/, () => !C.deity],
  [/^must worship (?:a|a single patron) deity.*$|^must worship and receive spells from a deity$/, () => C.deity ? true : null],
  [/^worship+ers? of (.+)$|^must worship (.+)$|^(.+) as patron deity$|^(.+) worshiper$/, m => { const n = m[1] || m[2] || m[3] || m[4]; return DEITY_NAMES.get().has(n) ? worships(n) : null; }],
  [/^(?:your )?alignment must be within one step of your deity's$/, () => { const d = deityAlign(), a = C.alignment; if (!d || !a) return null; const s = x => x === 'N' ? 'NN' : x, far = i => Math.abs('LNC'.indexOf(s(a)[0]) - 'LNC'.indexOf(s(d)[0])) * (1 - i) + i * Math.abs('GNE'.indexOf(s(a)[1]) - 'GNE'.indexOf(s(d)[1])); return far(0) + far(1) <= 1; }],
  [/^(?:alignment must match that of your worshiped deity|same alignment as patron deity)$/, () => deityAlign() && C.alignment ? deityAlign() === C.alignment : null],
  [/^(an arcane|arcane|a divine|divine|psychic) spellcaster$/, (m, ctx) => canCast(m[1].replace(/^an? /, '') + ' spells', ctx)],
  [/^(?:able|ability) to (?:cast|prepare|prepare or cast|spontaneously cast) (.+?)(?: as a spell(?: or spell-like ability)?)?$/, (m, ctx) => canCast(m[1], ctx)],
  [/^ability to channel energy$/, (m, ctx) => featureHeld('channel energy', ctx.at)],
  [/^(any|one|two|any one|any two|two or more|at least one|at least two|at least three|three) (?:other )?(item creation|metamagic|teamwork|critical|style|performance|combat|achievement) feats?$/, m => countFeats(m[2], NUMBER_WORDS[m[1]])],
  [/^(.+?) (?:rank )?(\d+)(?: ranks?)?$|^(\d+)(?: or more)? ranks? (?:in |each in )?(?:the )?(.+)$/, (m, ctx) => skillClause(m[1] || m[4], +(m[2] || m[3]), ctx)],
  [/^(str|dex|con|int|wis|cha|charisma)(?: or (str|dex|con|int|wis|cha))? (\d+)\+?$/, (m, ctx) => [m[1], m[2]].filter(Boolean).some(a => abilAtLevel(titled(a.slice(0, 3)), ctx.at) >= +m[3])],
  [/^(light|medium|heavy) armor proficiency$/, (m, ctx) => proficientWith(m[1] + ' armor', ctx.hasF)],
  [/^(?:proficient with|proficiency with|proficient in) (?:a |an |the )?(light|medium|heavy) or (light|medium|heavy) (armor|shields)$/, (m, ctx) => m[3] === 'shields' ? proficientWith('shield', ctx.hasF) : proficientWith(m[1] + ' armor', ctx.hasF) || proficientWith(m[2] + ' armor', ctx.hasF)],
  [/^(?:proficient with|proficiency with|proficient in) (?:a |an |the )?(.+)$/, (m, ctx) => either(m[1].split(/,? or |, /).map(w => proficientWith(w, ctx.hasF)))],
  [/^(darkvision|low-light vision)(?: 60 (?:feet|ft))?$/, m => m[1] === 'darkvision' ? seesDark() || null : seesLow() || null],
  [/^(?:racial )?fly speed$/, () => raceFlies() || null],
  [/^(?:must have |you must have )?(?:a |an )?familiar$/, (m, ctx) => featureHeld('familiar', ctx.at)],
  [/^must have an animal companion$/, (m, ctx) => featureHeld('animal companion', ctx.at)],
];
function skillClause(skill, n, ctx) {
  const list = /^knowledge \((?:any)\)$/.test(skill) ? [] : [skill], names = allSkillNames();
  const known = s => names.some(x => lc(x) === lc(s) || lc(x).startsWith(lc(s) + ' ('));
  const m = /^(\w[\w ]*?) \(([^)]+)\)$/.exec(skill), alts = m && /,| or /.test(m[2]) ? m[2].split(/,? or |, /).map(x => `${m[1]} (${x.trim()})`) : list;
  if (/^at least one knowledge skill$|^any (?:craft|profession|knowledge)|^knowledge$/.test(skill)) { const kinds = ['craft', 'profession', 'knowledge'].filter(k => skill.includes(k)); return names.some(x => kinds.some(k => lc(x).startsWith(k)) && ctx.ranks(x) >= n); }
  return alts.length && alts.every(known) ? alts.some(a => ctx.ranks(a) >= n) : null;
}
/** One clause of a prerequisite written out in words. */
function clauseHeld(text, ctx) {
  const plain = noBook(text).replace(/^and /, '').replace(/\.$/, '').trim(), t = lc(plain).replace(/’/g, "'");
  if (isAlignText(t)) return alignFits(t);
  for (const [re, test] of CLAUSES) { const m = re.exec(t); if (m) { const r = test(m, ctx); if (r !== null) return r; } }
  if (CREATURES.has(t)) return isCreature(t);
  const bare = plain.replace(/ (?:class features?|class ability|feats?|racial traits?|(?:(?:gunslinger|panache) )?deeds?)$/i, '').trim(), kind = lc(plain.slice(bare.length));
  if (RACE_NAMES.get().has(lc(bare).replace(/ \(.*\)$/, ''))) return isOfRace(bare);
  if (/racial trait/.test(kind)) return eachOf(bare.split(/ and /).map(hasRacialTrait));
  if (!/feature|ability|deed/.test(kind) && findFeat(bare) && lc(findFeat(bare).n) === lc(bare).replace(/\s*\(.*\)$/, '')) return ctx.hasF(bare);
  if (/feature|ability|deed/.test(kind) || CLASS_FEATURES.get().has(normFeature(bare)) || / \+?\d+d6/.test(bare)) return /deed/.test(kind) ? featureHeld(bare + ' deed', ctx.at) : eachOf(bare.split(/ and /).map(x => featureHeld(x, ctx.at)));
  return null;
}
/** Splits at `mark` (a sticky pattern) outside brackets. */
function splitOutside(s, mark) {
  const out = []; let depth = 0, from = 0;
  for (let i = 0; i < s.length; i++) { depth += s[i] === '(' ? 1 : s[i] === ')' ? -1 : 0; mark.lastIndex = i; const m = !depth && mark.exec(s); if (m) { out.push(s.slice(from, i)); from = i + m[0].length; i = from - 1; } }
  return [...out, s.slice(from)].map(x => x.trim()).filter(Boolean);
}
/** req_text clause by clause, each with its alternatives: [[true | false | null, text], ...]. build_data.py joins clauses with a bare comma. */
function textPrereqs(text, ctx) {
  const parts = []; for (const p of splitOutside(noBook(text), /,(?! )/y)) if (/^or\b/.test(p) && parts.length) parts.push(parts.pop() + ' ' + p); else parts.push(p);
  return parts.map(p => {
    const whole = clauseHeld(p, ctx); if (whole !== null || !/ or /.test(p)) return [whole, p];
    const tail = (/ (class features?|racial traits?|feats?)$/i.exec(p) || [''])[0], alts = splitOutside(p.replace(/^either (the )?/i, ''), /,? or (?:the )?|, /y);
    return [either(alts.map(a => clauseHeld(/(feature|trait|feat)s?$/i.test(a) || findFeat(a) ? a : a + tail, ctx))), p]; });
}

/** The kinds of req checkFeat leaves to this file. */
const PREREQ_KINDS = {
  race: (x) => [isOfRace(x), 'Race: ' + titled(noBook(x))],
  racial: x => [hasRacialTrait(x), 'Racial trait: ' + noBook(x)],
  deity: x => [worships(x), 'Worships ' + titled(noBook(x))],
  align: x => [alignFits(x), titled(x.slice(0, 1)) + x.slice(1) + (C.alignment ? '' : ' (choose an alignment on the Start tab)')],
  size: x => [sizeFits(x), noBook(x).replace(/^size /i, '') + (/ size/i.test(x) ? '' : ' size') + ` (you are ${sizeNameNow()})`],
  subtype: x => [hasSubtype(x), 'Subtype: ' + noBook(x)],
  trait: x => [C.traits.some(t => lc(t.n) === lc(x)), 'Trait: ' + titled(noBook(x))],
  channel: (x, ctx) => [featureHeld('channel energy', ctx.at) === false ? false : channelDiceAt(ctx.at) >= +x, `Channel energy ${x}d6`],
  casts: (x, ctx) => [canCast(x, ctx), 'Casts: ' + noBook(x)],
  feature: (x, ctx) => [/^(the|a special|special)$/.test(x) ? null : featureHeld(x, ctx.at), 'Class feature: ' + noBook(x)],
};
