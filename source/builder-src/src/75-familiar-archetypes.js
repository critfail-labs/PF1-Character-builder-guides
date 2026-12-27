/* ---------- familiar archetypes ----------
   D.fam_archetypes: the archetypes of the reference files (Familiar Folio, Ultimate Wilderness, Animal Archive...), each
   { n, text, abil, src, u }. C.fam.arch: the names picked; C.fam.archPick: { archetype: the choice inside it }.
   A familiar may have several, as long as no two take or change the same feature (FA_FEATURES). A school familiar takes
   no other.
   FAM_ARCH_RULES says what each one does ("lv" is the master level the familiar counts as). All fields optional:
     takes, alters → the FA_FEATURES it replaces or changes (what the text says under "This replaces / alters")
     req(F)        → '' or why this familiar can't take it
     pick          → [label, options or null for free text]: a choice inside the archetype
     cs            → class skills it adds ("Knowledge" and "Perform": all of them)
     feats(lv)     → bonus feats
     fx(lv, v, F)  → effects on the familiar (20-effects.js language); v = the pick
     abil(lv, own, usual) → scores it sets: { Int: 6 }; own = printed scores, usual = the Int a familiar of its level has
     armor(lv, adj)→ the natural armor adjustment in place of the usual one
     hp(R, usual)  → hit points in place of half the master's
     self          → true: Alertness and the kind's bonus are the familiar's own, not yours; 'alert': only Alertness is
     speed(text)   → its speed line
     lines(lv, v, F, now) → [[from level, text]] for the stat block; now(ability) = its modifier
     form(lv, F, total)   → another body with full numbers: { n, size, total: { Str, Dex } }, null before it has one
   Anything a rule doesn't put in numbers stays in the archetype text, one click away. */
const FAM_ARCHETYPE = byName(D.fam_archetypes || []);
const FA_FEATURES = ['Alertness', 'Improved evasion', 'Share spells', 'Empathic link', 'Deliver touch spells', 'Speak with master', 'Speak with animals of its kind', 'Spell resistance', 'Scry on familiar', 'Intelligence', 'Natural armor', "Master's skill ranks", "Kind's bonus"];
const [FA_AL, FA_IE, FA_SH, FA_EL, FA_DT, FA_SM, FA_SA, FA_SR, FA_SC, FA_INT, FA_NA, FA_RANKS, FA_GIFT] = FA_FEATURES;
const famHalf = lv => Math.max(1, Math.floor(lv / 2));
const FA_ENERGY = ['acid', 'cold', 'electricity', 'fire'];
const spellGiver = F => F.cls === 'Witch' || F.cls === 'Shaman'; // familiars that hold the master's magic
// "40 ft., climb 20 ft." with a new or faster way to move
const famMove = (s, mode, ft, more, note = '') => { const re = new RegExp(`\\b${mode} (\\d+) ft\\.`); return re.test(s) ? s.replace(re, (_, n) => `${mode} ${+n + more} ft.`) : `${s}, ${mode} ${ft} ft.${note}`; };
/* A mauler's battle form: Medium, +2 size bonus to Str, after the score changes for its own size (Core Rulebook, Polymorph). */
const POLY_SIZE = { Fine: [6, -6], Diminutive: [6, -4], Tiny: [4, -2], Small: [0, 0] };
/* What a school, a bloodline or a patron gives its familiar: { name: (lv, now, v) => [[level, text]] }. */
const SCHOOL_FAM = {
  Abjuration: lv => [[1, `Energy resistance ${famHalf(lv)} to one energy type (standard action to change it), shared with one ally within 5 ft.; immune to magic missile`], ['G', 'Its natural attacks carry a targeted dispel magic at your caster level (each creature once a day)']],
  Conjuration: (lv, now) => [[1, `Dimension door back to your side ${Math.max(1, 3 + now('Int'))}/day`], ['G', 'It can inhabit a creature you summon']],
  Divination: () => [[1, 'You may trade initiative results with it; it always acts in the surprise round'], ['G', 'You can scry on it at will, as greater scrying']],
  Enchantment: () => [[1, '+2 to the DC of your enchantment spell when it shares the target\'s square'], ['G', 'Once per day its touch works as charm monster (Will negates)']],
  Evocation: () => [[1, 'Energy resistance 10 to one energy type; allies within 5 ft. add the spell level to the damage of evocations of that type'], ['G', 'Immune to that energy; it can absorb your evocation and cast it once at half caster level']],
  Illusion: () => [[1, 'It can concentrate on your illusions (move action to hand over); their DC is 1 higher while it does'], ['G', 'Phantom swarm: 1d6 swarm damage (Tiny or smaller)']],
  Necromancy: lv => [[1, `Its aid another lets an attack deal full damage to incorporeal creatures; touch against haunts ${famHalf(lv)}d6`], ['G', 'Healed by negative energy, immune to energy drain, hide from undead; its natural attacks give a negative level']],
  Transmutation: () => [[1, 'Dispel bait: spend a spell slot, and it can save one of your transmutations within 10 ft. from being dispelled'], ['G', 'Once per day it turns into another kind of familiar']],
};
const BLOODLINE_FAM = {
  Aberrant: () => [[1, 'Compression: squeezes through a quarter of its space']], Abyssal: () => [[1, 'The damage dice of its natural attacks are one step bigger']], Arcane: () => [[1, 'Your spells that target it have +2 caster level']],
  Celestial: lv => [[1, `Gives an ally it touches fast healing ${lv >= 20 ? 3 : lv >= 10 ? 2 : 1} for ${Math.max(1, R_CHA())} rounds, ${Math.max(0, 3 + R_CHA())}/day`]], Destined: lv => [[1, `+${1 + (lv >= 10) + (lv >= 20)} luck on attack rolls to deliver touch spells, and to the DC of touch spells it delivers`]],
  Draconic: lv => [[1, `Sprouts wings ${famHalf(lv)} minutes/day: fly ${lv >= 20 ? 90 : lv >= 10 ? 60 : 30} ft. (${lv >= 10 ? 'good' : 'average'})`]], Elemental: () => [[1, 'Touch spells it delivers may deal half their energy damage as your bloodline\'s type']],
  Fey: () => [[1, 'Fascinates creatures, as the bardic performance']], Infernal: lv => [[1, `Animals won't come near it (DC ${lv >= 20 ? 25 : lv >= 10 ? 20 : 15} Handle Animal, Ride or wild empathy)`]], Undead: () => [[1, 'Alive, but treated as undead by cure spells, channeled energy and the like']],
};
const PATRON_FAM = {
  Agility: () => [], Animals: () => [[1, 'Speaks with animals of its kind'], [7, 'Speaks with all animals']], Deception: () => [[10, 'Ventriloquism at will']], Elements: (lv, now, v) => [[1, `Resistance 5 to ${v || 'one energy type'}; touch spells it delivers can deal that type instead`]],
  Endurance: lv => [[1, `+2 resistance on saves against ${lv >= 20 ? 'poison, disease and curses' : lv >= 10 ? 'poison and disease' : 'nonmagical poison and disease'}, for it and an ally touching it`]], Plague: lv => [[1, `Once per day its natural attacks carry ${lv >= 20 ? 'demon fever' : lv >= 10 ? 'red ache' : 'filth fever'} for 1 round`]],
  Shadow: () => [[1, 'Cause fear 1/day in dim or normal light, on creatures with Hit Dice up to its Intelligence']], Strength: lv => [[1, `Swaps its Strength and Intelligence for ${famHalf(lv)} rounds, ${Math.max(1, (R_MOD.Int || 0))}/day`]], Transformation: lv => [[1, `Looks like another creature of its type and size, ${lv * (lv >= 16 ? 3 : lv >= 8 ? 2 : 1)} minutes/day`]],
  Trickery: lv => [[1, `A ${lv >= 20 ? '0-, a 1st- and a 2nd' : lv >= 10 ? '0- and a 1st' : '0'}-level illusion of your list, each 1/day`]], Water: lv => [[1, `Breathes water ${famHalf(lv)} minutes/day${lv >= 10 ? ', with swim 30 ft.' : ''}${lv >= 20 ? ' and freedom of movement in water' : ''}`]], Wisdom: () => [],
};
let R_MOD = {}; const R_CHA = () => R_MOD.Cha || 0; // the master's modifiers while a familiar is worked out
const famTitled = s => s ? cap(lc(s)) : '';
const famSchool = () => famTitled(String(C.school || '').replace(/ school$/i, '')), famBloodline = () => (/^(\w+)/.exec(bloodlineName()) || [])[1] || '';
const bloodlineName = () => C.bloodline || Object.values(((C.choices || {}).Bloodrager || {}).bloodline || {})[0] || '';
const famPatron = () => famTitled(Object.values(((C.choices || {}).Witch || {}).patron || {})[0]);
const heldRow = (table, k) => table[k] || null;
const FAM_ARCH_RULES = {
  'Ambassador': { takes: [FA_AL, FA_INT], cs: ['Bluff', 'Diplomacy', 'Intimidate'], feats: () => ['Persuasive'], fx: () => 'skill:Diplomacy +2; skill:Intimidate +2',
    abil: (lv, own, usual) => ({ Int: Math.max(6, own.Int || 0), Cha: Math.max(usual, own.Cha || 0) }), req: F => F.rec.min || /raven|thrush|parrot|toucan/i.test(F.rec.n) ? '' : 'needs a familiar that can speak a language (raven, thrush, an improved familiar)' },
  'Animal Exemplar': { takes: [FA_DT, FA_SR, FA_SC], alters: [FA_SA], cs: ['Handle Animal'], req: F => !F.rec.min && F.rec.type === 'animal' ? '' : 'needs an ordinary animal, not an improved familiar, plant or vermin',
    lines: (lv, v, F, now) => [[3, 'Speaks with animals of its kind'], [7, `Wild empathy with its own kind +${lv + now('Cha') + 4}`], [11, 'Charm animal 3/day on its own kind'], [13, 'Dominate animal 1/day on its own kind']] },
  'Arcane Amplifier': { takes: [FA_AL, FA_IE, FA_SA, FA_SR, FA_SC], lines: lv => [[1, `Echo ${lv >= 13 ? 3 : lv >= 8 ? 2 : 1}/day: Extend Spell on a touch spell it delivers`], [7, `Reverberate ${lv >= 11 ? 2 : 1}/day: Empower Spell, or Heighten Spell by 2 levels`], [13, 'Resonate 1/day: Maximize Spell']] },
  'Bloodline Familiars': { req: F => heldRow(BLOODLINE_FAM, famBloodline()) ? '' : `needs one of these bloodlines: ${Object.keys(BLOODLINE_FAM).join(', ')}`, lines: (lv, v, F, now) => (heldRow(BLOODLINE_FAM, famBloodline()) || (() => []))(lv, now, v) },
  'Decoy': { takes: [FA_AL, FA_SM, FA_SA, FA_SR], cs: ['Bluff'], feats: () => ['Deceitful'], fx: () => 'skill:Bluff +2; skill:Disguise +2', lines: lv => [[5, `Speaks your languages${lv >= 7 ? ' in your own voice' : ''}`], [11, `Takes your likeness (alter self) up to ${lv} minutes`]] },
  'Egotist': { takes: [FA_DT, FA_SC], alters: [FA_AL, FA_GIFT, FA_SM], self: true, cs: ['Intimidate'], lines: () => [[3, 'Speak with master'], [5, 'Asks for a touch spell: you can cast it on the egotist as a ranged touch at close range'], [11, 'Scries on you 1/day']] },
  'Elemental Familiar': { takes: [FA_IE, FA_SA], pick: ['Element', ['air', 'earth', 'fire', 'water']], armor: (lv, adj, v) => v === 'earth' ? adj + Math.max(1, Math.floor(adj / 2)) : adj,
    speed: (s, v) => v === 'air' ? famMove(s, 'fly', 20, 10, ' (good)') : v === 'water' ? famMove(s, 'swim', 20, 10) : s,
    lines: (lv, v) => [[1, { air: 'Air subtype; speaks Auran; counts as three sizes larger against wind', earth: 'Earth subtype; speaks Terran', fire: `Fire subtype; speaks Ignan; spits fire every 1d4 rounds: ranged touch, 30 ft., ${Math.max(1, Math.floor(C.level / 3))}d4`, water: `Water subtype; speaks Aquan; breathes water; +${Math.ceil(lv / 2)} CMD against bull rush, drag, reposition and trip` }[v] || 'Choose its element']] },
  'Emissary': { takes: [FA_AL, FA_SH, FA_DT], cs: ['Heal', 'Knowledge (religion)', 'Sense Motive'], pick: ['Domain of your deity', null], lines: (lv, v) => [[1, 'Guidance at will'], [1, 'Share will: when one of you fails a save against a mind-affecting effect, the other may try it too (after a success, not again for 24 hours)'], [3, `1st-level power of the ${v ? v + ' domain' : 'domain you choose'}, 1/day`]] },
  'Figment': { takes: [FA_IE, FA_DT, FA_SA, FA_SC], hp: R => Math.floor(R.hp.main / 4), req: F => spellGiver(F) ? 'a witch\'s or shaman\'s familiar can\'t be a figment' : '',
    lines: lv => [[1, 'Vanishes if it dies, and is back with 1 hit point after your night\'s sleep; gone while more than 100 ft. from you or while you are unconscious'], [3, `Each morning: ${lv >= 13 ? 3 : lv >= 7 ? 2 : 1} evolution point${lv >= 7 ? 's' : ''} of eidolon evolutions`]] },
  'Infiltrator': { takes: [FA_IE, FA_SA, FA_SR], alters: [FA_AL, FA_SH], self: 'alert', cs: ['Bluff', 'Disguise'], lines: lv => [[1, 'Shares only divination spells'], [1, `Uncanny dodge and improved uncanny dodge (rogue level ${lv})`], [7, `You scry on it ${lv} minutes/day`], [11, 'Permanent telepathic bond with you']] },
  'Mascot': { takes: [FA_AL, FA_IE, FA_SM, FA_SA, FA_SR, FA_SC], alters: [FA_EL, FA_SH, FA_DT], cs: ['Perform'],
    lines: lv => [[1, `Its team: you${lv >= 3 ? ` and ${Math.floor(lv / 3)} more` : ''}; the empathic link reaches all of them`], [1, 'Its aid another also gives a team member +1 luck to AC for 1 round'], [3, 'Shares spells of its team at caster level −2'], [5, 'Delivers touch spells of its team at caster level −2'], [7, 'Speaks with its team'], [13, 'Once per day any team member counts as its master for its numbers']] },
  'Mauler': { takes: [FA_SM, FA_SA, FA_DT, FA_SR], alters: [FA_INT], cs: ['Intimidate'], abil: (lv, own) => ({ Int: 6, ...(lv >= 3 && own.Str != null ? { Str: own.Str + Math.floor((lv - 1) / 2) } : {}) }),
    form: (lv, F, total) => { const s = POLY_SIZE[F.rec.size]; return lv >= 3 && s && total.Str != null ? { n: 'Battle form', uses: '3/day, standard action', size: 'Medium', total: { Str: total.Str + s[0] + 2, Dex: total.Dex + s[1] } } : null; },
    lines: () => [[1, 'Can\'t speak'], [3, 'Battle form 3/day (standard action, until it changes back)'], [5, 'When you drop a foe of at least half your level: +2 morale on attack and damage rolls for you both, 1 round'], [11, 'DR 5/magic']] },
  'Occult Messenger': { takes: [FA_AL, FA_DT], lines: lv => [[1, 'Within arm\'s reach you have the Psychic Sensitivity feat'], [1, `Within arm's reach: +${Math.floor(lv / 2)} competence on your occult skill unlocks`]] },
  'Parasite': { takes: [FA_IE, FA_SH, FA_DT, FA_SA, FA_SR, FA_SC], lines: lv => [[1, 'Infests a willing or helpless creature two sizes larger (full round, 1d6 Con damage) and shares its senses'], [3, `Controls its host 1/day, as ${lv >= 15 ? 'dominate monster' : lv >= 7 ? 'dominate person' : 'suggestion'}`]] },
  'Patron Familiars': { req: F => F.cls !== 'Witch' ? 'needs a witch\'s familiar' : heldRow(PATRON_FAM, famPatron()) ? '' : `needs one of these patrons: ${Object.keys(PATRON_FAM).join(', ')}`, pick: () => famPatron() === 'Elements' ? ['Energy', FA_ENERGY] : null,
    cs: () => famPatron() === 'Deception' ? ['Bluff', 'Sense Motive'] : [], abil: lv => famPatron() === 'Wisdom' ? { Wis: 5 + Math.ceil(lv / 2) } : {}, speed: (s, v, lv) => famPatron() === 'Agility' ? s.replace(/(\d+) ft\./g, (_, n) => `${+n + (lv >= 20 ? 30 : lv >= 10 ? 20 : 10)} ft.`) : s,
    lines: (lv, v, F, now) => (heldRow(PATRON_FAM, famPatron()) || (() => []))(lv, now, v) },
  'Pilferer': { takes: [FA_AL, FA_IE, FA_DT, FA_SA], cs: ['Disable Device', 'Escape Artist', 'Sleight of Hand'], feats: lv => ['Improved Steal', ...(lv >= 9 ? ['Greater Steal'] : [])], fx: lv => lv >= 3 ? `skill:Sleight of Hand competence +${famHalf(lv)}; skill:Stealth competence +${famHalf(lv)}` : '', lines: lv => [[1, `Constant nondetection (DC 15 + your caster level)`]] },
  'Prankster': { takes: [FA_AL, FA_IE, FA_SH, FA_DT, FA_SR], alters: [FA_EL, FA_SC], cs: ['Bluff', 'Disguise', 'Perform (comedy)', 'Sleight of Hand'], feats: lv => ['Improved Dirty Trick', ...(lv >= 11 ? ['Greater Dirty Trick'] : [])],
    fx: lv => lv >= 3 ? ['Bluff', 'Disguise', 'Perform (comedy)'].map(s => `skill:${s} competence +${famHalf(lv)}`).join('; ') : '', lines: () => [[1, 'Ghost sound, mage hand and prestidigitation at will'], [13, 'Can fool your scrying on it with false vision']] },
  'Protector': { takes: [FA_AL, FA_IE, FA_DT, FA_SA, FA_SR], feats: lv => ['Bodyguard', 'Combat Reflexes', ...(lv >= 11 ? ["In Harm's Way"] : [])], req: F => F.tumor ? 'a tumor familiar can\'t be a protector' : '', hp: (R, usual, lv) => lv >= 11 ? R.hp.main : usual,
    lines: () => [[1, 'Sharing your square, it can use Bodyguard for you even if it doesn\'t threaten the attacker'], [5, 'While you touch, damage to either of you can be split evenly']] },
  'Sage': { takes: [FA_AL, FA_RANKS], alters: [FA_INT, FA_NA], cs: ['Knowledge'], abil: lv => ({ Int: 5 + lv }), armor: lv => Math.ceil(famHalf(lv) / 2), pick: ['Skills it studies, up to two (full ranks in each)', null], fx: lv => `skill:Knowledge +${Math.floor(lv / 2)}`,
    lines: lv => [[1, `Has ${2 * lv} skill ranks of its own, not yours, and can try every Knowledge check`]] },
  'School Familiar': { alone: true, alters: [FA_SH, FA_DT], req: F => heldRow(SCHOOL_FAM, famSchool()) ? '' : 'needs a wizard with a specialized school',
    lines: (lv, v, F, now) => [[1, `Shares and delivers only ${lc(famSchool())} spells; one ${lc(famSchool())} cantrip at will; can use your school powers at twice the cost`], ...(heldRow(SCHOOL_FAM, famSchool()) || (() => []))(lv, now, v).flatMap(([l, t]) => l === 'G' ? (hasFeat('Greater School Familiar') ? [[1, t]] : famAdept() ? [[8, t]] : []) : [[famAdept() ? 4 : l, t]])] },
  'Soulbound Familiar': { takes: [FA_AL, FA_SA, FA_SC], pick: ['Skill Focus in', null], feats: (lv, v) => [`Skill Focus${v ? ` (${v})` : ''}`], req: F => spellGiver(F) ? 'a witch\'s or shaman\'s familiar can\'t be soulbound' : '',
    fx: (lv, v) => v ? `skill:${v} +${ranksIn(v) >= 10 ? 6 : 3}` : '', lines: lv => [[1, 'Its soul lives in a focus crystal (hardness 8, 12 hp) and can move to a new body'], [8, `1/day by its alignment: CN rage, LN suggestion, N deep slumber, NE inflict serious wounds, NG heroism (caster level = yours${lv >= 13 ? '' : ' − 3'})`]] },
  'Valet': { takes: [FA_AL, FA_SH, FA_IE, FA_SA, FA_SC], alters: [FA_DT], cs: ['Craft', 'Perform', 'Profession'],
    lines: () => [[1, 'You treat it as having Cooperative Crafting, your Craft skills and your item creation feats'], [1, 'Open/close and prestidigitation at will'], [1, 'Counts as having your teamwork feats'], [3, 'Moves before and after delivering a harmless touch spell'], [7, 'Moves before and after it uses aid another'], [13, 'Aid another for up to three adjacent creatures (full round)']] },
};
/** Archetypes a class archetype gives by itself: a familiar adept's school familiar, a chosen one's emissary. */
const famAdept = () => hasArch('Familiar Adept') && levelsIn('Wizard') > 0;
const famArchPick = (rule, n) => { const p = typeof rule.pick === 'function' ? rule.pick() : rule.pick; return p ? { label: p[0], opts: p[1], v: ((C.fam || {}).archPick || {})[n] || '' } : null; };
/** The bloodline familiar is taken either as an archetype of the familiar a bloodline already gives (arcane), or by choosing an animal where the bloodline offers one. */
const isBloodlineFam = F => !!F && ((C.fam || {}).arch || []).includes('Bloodline Familiars') || !!F && F.sources.length === 1 && !!F.sources[0].bloodlineFam;
const famArchNames = F => [...new Set([...(isBloodlineFam(F) ? ['Bloodline Familiars'] : []), ...(famAdept() ? ['School Familiar'] : []), ...(hasArch('Chosen One') && levelsIn('Paladin') ? ['Emissary'] : []), ...((C.fam || {}).arch || [])])];
/** Why this familiar can't take an archetype: its own rule, or a feature to trade away that it never had (Familiar Bond, buccaneer). */
function famArchBar(rule, F) { const own = rule.req ? rule.req(F) : '', gone = [...(rule.takes || []), ...(rule.alters || [])].filter(f => (F.lacks || []).includes(f)); return own || (gone.length ? `trades away ${lc(gone[0])}, which this familiar doesn't have` : ''); }
/** The archetypes held: { list: [{ n, a, rule, v, why, given }], took: { feature: archetype }, clash: [text], lacks: [features gone], self, cs, feats }. */
function famArchCalc(F) {
  const X = { list: [], took: F.rec && F.rec.min ? { [FA_SA]: 'Improved Familiar' } : {}, clash: [], lacks: [], self: '', cs: [], feats: [] }; // official FAQ: Improved Familiar counts as an archetype that takes "speak with animals of its kind"
  for (const n of famArchNames(F)) {
    const a = FAM_ARCHETYPE.get(lc(n)), rule = FAM_ARCH_RULES[a && a.n]; if (!rule) continue;
    const p = famArchPick(rule, a.n), v = p ? p.v : ''; X.list.push({ n: a.n, a, rule, pick: p, v, why: famArchBar(rule, F), given: !((C.fam || {}).arch || []).includes(a.n) });
    for (const f of [...(rule.takes || []), ...(rule.alters || [])]) { if (X.took[f]) X.clash.push(`${X.took[f]} and ${a.n} both change ${lc(f)}`); else X.took[f] = a.n; }
    X.lacks.push(...(rule.takes || [])); if (rule.self) X.self = X.self === true ? true : rule.self;
    X.cs.push(...(typeof rule.cs === 'function' ? rule.cs() : rule.cs || [])); X.feats.push(...(rule.feats ? rule.feats(F.lv, v) : []));
  }
  // features it has at another level or in another form are told by the archetype's own lines
  for (const x of X.list) X.lacks.push(...{ 'Animal Exemplar': [FA_SA], 'Egotist': [FA_SM], 'Mascot': [FA_EL, FA_SH, FA_DT], 'Infiltrator': [FA_SH], 'School Familiar': [FA_SH, FA_DT], 'Valet': [FA_DT] }[x.n] || []);
  const alone = X.list.find(x => x.rule.alone); if (alone && X.list.length > 1) X.clash.push(`${alone.n} can't be combined with another archetype`);
  return X;
}
const famIsClassSkill = (X, s) => X.cs.some(c => lc(c) === lc(s) || (/^(Knowledge|Perform|Craft|Profession)$/.test(c) && s.startsWith(c)));
/** A bloodline or patron familiar delays the bonus spells of its bloodline or patron by one class level. */
function famSpellDelay(cls) {
  const F = familiarOf(); if (!F || !F.rec) return 0;
  return F.cls === cls && ((['Sorcerer', 'Bloodrager'].includes(cls) && isBloodlineFam(F)) || (cls === 'Witch' && famArchNames(F).includes('Patron Familiars'))) ? 1 : 0;
}

/* ----- the picker on the familiar's card ----- */
function famArchPicker(F) {
  if (!F.rec || !FAMILIAR_ARCHES().length) return ''; const X = F.X, picked = new Set(X.list.map(x => x.n));
  const chips = X.list.map(x => `<span class="chip"><a class="rl" data-farch="${esc(x.n)}">${esc(x.n)}</a>${x.why ? ` <span class="pill p-ask">${esc(x.why)}</span>` : ''}${x.given ? '' : `<button class="btn x" data-del="fam.arch" data-i="${C.fam.arch.indexOf(x.n)}" aria-label="Remove ${esc(x.n)}">×</button>`}</span>`).join('');
  const opts = FAMILIAR_ARCHES().filter(a => !picked.has(a.n)).map(a => { const rule = FAM_ARCH_RULES[a.n], why = famArchBar(rule, F), clash = X.list.length && (rule.alone || X.list.some(x => x.rule.alone)) ? ['another archetype'] : [...(rule.takes || []), ...(rule.alters || [])].filter(f => X.took[f]);
    return { n: a.n, off: why || (clash.length ? `clashes with ${X.took[clash[0]] || clash[0]}` : '') }; }).sort((p, q) => !!p.off - !!q.off || p.n.localeCompare(q.n));
  const picks = X.list.filter(x => x.pick).map(x => { const path = `fam.archPick.${x.n}`; return `<label>${esc(x.pick.label)} ${x.pick.opts ? sel(path, [['', 'choose…'], ...x.pick.opts]) : inp(path, 'text', `style="width:220px" placeholder="${x.n === 'Sage' ? 'Knowledge (arcana), Knowledge (planes)' : x.n === 'Emissary' ? 'Protection' : 'Perception'}"`)}</label>`; }).join('');
  return `<div class="row" style="margin-top:6px"><b>Archetype</b> ${chips || '<span class="small mut">none (optional)</span>'} <select data-farch-add aria-label="Add a familiar archetype"><option value="">Add a familiar archetype…</option>${opts.map(o => `<option value="${esc(o.n)}" ${o.off ? 'disabled' : ''}>${esc(o.n)}${o.off ? ` (${esc(o.off)})` : ''}</option>`).join('')}</select>${picks}</div>${X.clash.map(t => `<div class="issue">${esc(t)}: these can't be combined.</div>`).join('')}`;
}
const FAMILIAR_ARCHES = () => (D.fam_archetypes || []).filter(a => FAM_ARCH_RULES[a.n]);
function famArchOpen(F, O) {
  if (!F.X) return;
  for (const x of F.X.list) { if (x.why) O.push({ id: 'farch:' + x.n, label: 'CHECK', bad: true, title: `Familiar archetype ${x.n}: ${x.why}`, body: 'Change it on the familiar\'s card (Class tab).' });
    if (x.pick && x.pick.opts && !x.v) O.push({ id: 'farchpick:' + x.n, label: 'CHECK', title: `${x.n} familiar: choose its ${lc(x.pick.label)}`, body: 'On the familiar\'s card (Class tab).' }); }
  for (const t of F.X.clash) O.push({ id: 'farchclash', label: 'CHECK', bad: true, title: 'Familiar archetypes: ' + t, body: 'Two archetypes can\'t replace or change the same feature.' });
}
document.addEventListener('change', e => {
  const t = e.target; if (!t.matches || !t.matches('[data-farch-add]') || !t.value) return;
  (C.fam.arch = C.fam.arch || []).push(t.value); render(); document.querySelector('[data-farch-add]')?.focus({ preventScroll: true });
});
document.addEventListener('click', e => { const t = e.target.closest('[data-farch]'); if (!t) return; e.preventDefault(); const a = FAMILIAR_ARCHES().find(x => x.n === t.dataset.farch); if (a) showRule(ruleHtml(a)); });
