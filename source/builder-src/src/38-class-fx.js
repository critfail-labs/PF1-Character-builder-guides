/* ---------- what class and archetype features do to the numbers ----------
   One table, CLASS_FX, for every feature of the core, base and alternate classes that isn't a formula of its own (those are in
   32-class-bonuses.js, 33-archetype-bonuses.js and the class modules): immunities, damage reduction, bonuses against
   poison or in a forest, and what a class does while raging, smiting, judging...
   Row: [archetype ('' = the class itself), feature, class level it starts, effects, state, feature an archetype can replace].
     effects   text in the effects language (20-effects.js), or (n, M, R) => text: class level, ability modifiers, the numbers so far.
               "attack:melee", "attack:ranged", "damage:melee" and "damage:ranged" are for a state's attack rows.
     state     the row counts only while this is ticked on the Play screen ("Rage"); no state: always.
     replace   when it isn't the feature's own name. An archetype's row with the same feature and state as the class's
               stands in for it (an urban barbarian's rage).
   States join the Play screen's switches (38-table-effects.js) as classStates(); the sheet, the save and the exports keep the
   character's own numbers. Rogue talents: TALENT_FX. Advanced weapon and armor training: TRAINING_FX.
   More rows: 38-other-class-fx.js (hybrid, occult, unchained, prestige), CLASS_FX_MORE (39-archetype-fx.js), stateRows() (picks such as a favored enemy) and optionStates() (66-option-effects.js). */
const skillsTo = (names, v, tail = '') => names.split(', ').map(s => `skill:${s} ${typeof v === 'number' ? sgn(v) : v}${tail ? ' ' + tail : ''}`).join('; ');
const RAGE_UP = n => n >= 20 ? 8 : n >= 11 ? 6 : 4;
const trapBonus = v => v ? `ref +${v} vs traps; ac dodge +${v} vs traps` : '', trapSense = n => trapBonus(everyFrom(3, 3, 6)(n)), trapSteps = cls => n => trapBonus(stepHeld(cls, 'trap sense')(n));
const poisonSteps = (cls, immune) => n => { const v = stepHeld(cls, 'poison resistance')(n); return n >= immune && !replacedBy('poison immunity') ? 'immune:poison =1' : v ? `saves +${v} vs poison` : ''; };
const trapFinding = n => `skill:Perception +${halfLevel(n)} when finding traps`;
/** The inspire courage bonus of a bard: a battle herald's levels stack with the bard's, here and for the cavalier's banner. */
const courageAt = n => stepHeld('Bard', 'inspire courage')(Math.min(20, n + levelsIn('Battle Herald')));
const bannerFx = lv => (n => (v => `saves morale +${v + 1} vs fear; attack morale +${v} when charging`)(n >= 10 ? Math.floor(n / 5) : 1))(lv + levelsIn('Battle Herald'));
const challengeFx = n => `damage:melee +${n + gearLevels('challenge')}`;
const smiteFx = (n, M) => [M.Cha > 0 && `attack +${M.Cha}; ac deflection +${M.Cha}`, `damage +${n + gearLevels('smite')}`].filter(Boolean).join('; ');
/** The rage power savage hurl for a melee weapon when it is thrown; thrown weapons have it on the Attacks table (WEAPON_BONUS, 33-class-attacks.js). */
const savageHurlThrown = (n, M) => `attack:ranged +${savageHurl(n, M)} when throwing a melee weapon`;
const CLASS_FX = {
  'Alchemist': [
    ['', 'poison resistance', 2, poisonSteps('Alchemist', 10)],
    ['', 'alchemy', 1, n => `skill:Craft (alchemy) competence +${n} when making alchemical items`],
  ],
  'Antipaladin': [
    ['', 'plague bringer', 3, 'immune:effects of disease =1'],
    ['', 'aura of depravity', 17, n => `dr =${n >= 20 && !replacedBy('unholy champion') ? 10 : 5} vs good`],
    ['', 'smite good', 1, smiteFx, 'Smite good'],
  ],
  'Paladin': [
    ['', 'divine health', 3, 'immune:disease =1'], ['', 'aura of courage', 3, 'immune:fear =1'], ['', 'aura of resolve', 8, 'immune:charm =1'],
    ['', 'aura of righteousness', 17, n => `immune:compulsion =1; dr =${n >= 20 && !replacedBy('holy champion') ? 10 : 5} vs evil`],
    ['', 'smite evil', 1, smiteFx, 'Smite evil'],
  ],
  'Barbarian': [
    ['', 'trap sense', 3, trapSteps('Barbarian')],
    ['', 'rage', 1, n => `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}; ac rage -2`, 'Rage'],
    ['', 'indomitable will', 14, 'will +4 vs enchantment', 'Rage'],
  ],
  'Bard': [
    ['', 'well-versed', 2, 'saves +4 vs bardic performance, sonic and language-dependent effects'],
    ['', 'inspire courage', 1, n => (v => v ? `attack competence +${v}; damage competence +${v}; saves morale +${v} vs charm and fear` : '')(courageAt(n)), 'Inspire courage'],
    ['', 'inspire greatness', 9, (n, M) => `attack competence +2; fort competence +1; hp +${11 + 2 * Math.max(0, M.Con)}`, 'Inspire greatness'],
    ['', 'inspire heroics', 15, 'saves morale +4; ac dodge +4', 'Inspire heroics'],
  ],
  'Cavalier': [
    ['', 'expert trainer', 4, n => `skill:Handle Animal +${halfLevel(n)} when training mounts`], ['', 'banner', 5, bannerFx],
    ['', 'greater banner', 14, 'saves morale +2 vs charm and compulsion'],
    ['', 'challenge', 1, challengeFx, 'Challenge'], ['', "cavalier's charge", 3, 'attack:melee +4', 'Mounted charge'],
  ],
  'Samurai': [
    ['', 'banner', 5, bannerFx], ['', 'greater banner', 14, 'saves morale +2 vs charm and compulsion'],
    ['', 'challenge', 1, challengeFx, 'Challenge'],
  ],
  'Legendary Samurai': [['', 'challenge', 1, challengeFx, 'Challenge']],
  'Druid': [["", "resist nature's lure", 4, 'saves +4 vs the magic of fey, and effects on or of plants'], ['', 'venom immunity', 9, 'immune:poison =1']],
  'Fighter': [
    ['', 'bravery', 2, () => `will +${braveryBonus()} vs fear`],
    ['', 'armor mastery', 19, (n, M, R) => R.armor || shieldInUse(R.E) ? 'dr =5 vs —' : ''],
  ],
  'Gunslinger': [['', 'gunslinger initiative', 3, 'init +2']],
  'Inquisitor': [
    ['', 'monster lore', 1, (n, M) => M.Wis > 0 ? `skill:Knowledge +${M.Wis} when identifying creatures` : ''], ['', 'track', 2, n => `skill:Survival +${halfLevel(n)} when following tracks`],
    ['', 'judgment', 1, n => `damage sacred +${1 + Math.floor(n / 3)}`, 'Judgment: destruction'], ['', 'judgment', 1, n => `attack sacred +${1 + Math.floor(n / 5)}`, 'Judgment: justice'],
    ['', 'judgment', 1, n => `ac sacred +${1 + Math.floor(n / 5)}`, 'Judgment: protection'], ['', 'judgment', 1, n => `saves sacred +${1 + Math.floor(n / 5)}`, 'Judgment: purity'],
    ['', 'judgment', 1, n => `concentration sacred +${1 + Math.floor(n / 3)}`, 'Judgment: piercing'], ['', 'judgment', 1, n => `dr =${1 + Math.floor(n / 5)} vs ${n >= 10 ? opposedAlignment() || 'magic' : 'magic'}`, 'Judgment: resiliency'],
    ['', 'judgment', 1, n => `resist:one energy =${2 + 2 * Math.floor(n / 3)}`, 'Judgment: resistance'],
    ['', 'bane', 5, 'attack +2; damage +2', 'Bane'],
  ],
  'Magus': [
    ['', 'arcane pool', 1, n => `attack:melee +${everyFrom(1, 4, 5)(n)}; damage:melee +${everyFrom(1, 4, 5)(n)}`, 'Arcane pool: weapon'],
    ['', 'spell combat', 1, 'attack:melee -2', 'Spell combat'],
  ],
  'Monk': [
    ['', 'still mind', 3, 'saves +2 vs enchantment'], ['', 'purity of body', 5, 'immune:disease =1'], ['', 'high jump', 5, n => `skill:Acrobatics +${n} when jumping`],
    ['', 'diamond body', 11, 'immune:poison =1'], ['', 'diamond soul', 13, n => `sr =${n + 10}`], ['', 'perfect self', 20, 'dr =10 vs chaotic'],
    ['', 'ki pool', 4, 'ac dodge +4', 'Ki: dodge'], ['', 'ki pool', 4, 'speed +20', 'Ki: speed'],
  ],
  'Ninja': [
    ['', 'no trace', 3, n => (v => `skill:Disguise insight +${v}; skill:Stealth insight +${v} when you stood still for a round`)(everyFrom(3, 3)(n))],
    ['', 'ki pool', 2, 'speed +20', 'Ki: speed'], ['', 'ki pool', 2, 'skill:Stealth insight +4', 'Ki: stealth'],
  ],
  'Ranger': [['', 'track', 1, n => `skill:Survival +${halfLevel(n)} when following tracks`], ['', 'quarry', 11, n => `attack insight +${n >= 19 && !replacedBy('improved quarry') ? 4 : 2}`, 'Quarry']],
  'Rogue': [['', 'trap sense', 3, trapSteps('Rogue')], ['', 'trapfinding', 1, trapFinding]],
  'Rogue (Unchained)': [['', 'trapfinding', 1, trapFinding]],
  'Shifter': [['', 'track', 2, n => `skill:Survival +${halfLevel(n)} when following tracks`]],
  'Summoner': [['', 'shield ally', 4, n => (v => `ac shield +${v}; saves circumstance +${v}`)(n >= 12 && !replacedBy('greater shield ally') ? 4 : 2), 'Beside your eidolon']],
};
/** The alignment an inquisitor's resiliency is overcome by: opposite to the character's own (good for evil). '' when neutral. */
const opposedAlignment = () => { const a = String(C.alignment || '').toUpperCase(); return /E/.test(a) ? 'good' : /G/.test(a) ? 'evil' : /^L/.test(a) ? 'chaotic' : /^C/.test(a) ? 'lawful' : ''; };

/* ----- states that depend on what was picked ----- */
/** More functions like stateRows(), from other files (38-other-class-fx.js). */
const STATE_ROWS = [
  () => ['Barbarian', 'Barbarian (Unchained)'].filter(cls => levelsIn(cls) && hasOption(cls, 'Savage Hurl')).map(cls => [cls, 'savage hurl', savageHurlThrown]),
];
/** [[class, feature, class level, effects, state]] for the picks held: favored enemies and terrains, the mutagens an alchemist can brew. */
function stateRows() {
  const out = [], n = levelsIn('Ranger'), r = CLASS_RULES.Ranger;
  const terrain = (cls, src, pick, v) => out.push([cls, src, `init +${v}; ${skillsTo('Knowledge (geography), Perception, Stealth, Survival', v)}`, `In your terrain: ${lc(pick)}`]);
  if (n && !replacedBy('favored enemy')) for (const x of r.picks(n, /favored enemy/i, 'fe', 'feInc')) if (x.pick) out.push(['Ranger', 'favored enemy', `attack +${x.bonus}; damage +${x.bonus}; ${skillsTo('Bluff, Knowledge, Perception, Sense Motive, Survival', x.bonus)}`, `Favored enemy: ${lc(x.pick)}`]);
  if (n && !replacedBy('favored terrain')) for (const x of r.picks(n, /favored terrain/i, 'ftr', 'ftrInc')) if (x.pick) terrain('Ranger', 'favored terrain', x.pick, x.bonus);
  for (const [cls, from, arch] of BREWERS) { const n = levelsIn(cls); if (n >= from && (!arch || hasArch(arch))) out.push(...brews(new Set(pickedFor(cls, 'disc', n).map(tkey)), n).map(([fx, state]) => [cls, 'mutagen', fx, state])); }
  return out;
}
const BREWERS = [['Alchemist', 1], ['Fighter', 3, 'Mutation Warrior']]; // [class, from level, archetype]: who brews mutagens and picks discoveries for them
/* What a dose gives by the strongest discovery held (none, greater, grand, true): natural armor, and the ability bonuses from the
   first score to the third; every score raised costs -2 to its partner. BREW_AS: archetypes with a mutagen of their own. */
const BREW = { natural: [2, 4, 6, 8], ups: [[4], [6, 4], [8, 6, 4], [8, 8, 8]] };
const BREW_AS = {
  'Bramble Brewer': { name: 'Dendrite mutagen', natural: [4, 4, 6, 8], ups: [[2], [4, 2], [6, 4, 2], [6, 6, 6]] },
  'Hidden Name 181 Researcher': { also: true, at: 2, name: 'Experimental mutagen', natural: [1, 1, 1, 1], ups: [[2], [2], [2], [2]] },
  'Crimson Chymist': { name: 'Mantis mutagen', only: ['Dex'] }, 'Ragechemist': { at: 2, name: 'Rage mutagen', str: 2, more: n => `ac natural +${n >= 6 ? 4 : 0} stacks` },
};
const MUTAGEN_BODY = [['Str', 'Int'], ['Dex', 'Wis'], ['Con', 'Cha']], MUTAGEN_MIND = MUTAGEN_BODY.map(([a, b]) => [b, a]);
/** The mutagens and cognatogens on offer: [[effects, state]]. held: names of the discoveries. */
function brews(held, n) {
  const out = [], tier = s => s === 'mutagen' && held.has('true mutagen') ? 3 : held.has('grand ' + s) ? 2 : held.has('greater ' + s) ? 1 : 0;
  const mix = (name, pairs, t, { natural = BREW.natural, ups = BREW.ups, only, str = 0, more } = {}) => {
    const say = list => [...list.map(([a], i) => `${a} alchemical +${ups[t][i] + (a === 'Str' ? str : 0)}`), ...list.map(([, d]) => `${d} mutagen -2`), `ac natural +${natural[t]} stacks`,
      pairs === MUTAGEN_BODY && held.has('bone-spike mutagen') && 'ac natural +2 stacks', pairs === MUTAGEN_BODY && held.has('feral mutagen') && 'skill:Intimidate competence +2', more && more(n)].filter(Boolean).join('; ');
    const from = only ? pairs.filter(p => only.includes(p[0])) : pairs, k = only ? 1 : ups[t].length;
    if (k === 3 && ups[t][0] === ups[t][2]) return out.push([say(pairs), name]);
    for (const a of from) { if (k === 1) { out.push([say([a]), only ? name : `${name}: ${a[0]}`]); continue; }
      for (const b of pairs.filter(p => p !== a)) out.push([say(k === 2 ? [a, b] : [a, b, pairs.find(p => p !== a && p !== b)]), `${name}: ${a[0]}, then ${b[0]}`]); }
  };
  const own = Object.entries(BREW_AS).find(([a, r]) => hasArch(a) && n >= (r.at || 1));
  if (held.has('mutagen') || (!replacedBy('mutagen') && !(own && !own[1].also))) mix('Mutagen', MUTAGEN_BODY, tier('mutagen'));
  if (own) mix(own[1].name, MUTAGEN_BODY, tier('mutagen'), own[1]);
  if (held.has('cognatogen') || hasArch('Mindchemist')) mix('Cognatogen', MUTAGEN_MIND, tier('cognatogen'));
  if (hasArch('Mnemostiller')) { const t = tier('hidden name 102'); out.push([`saves alchemical +${2 + 2 * t}; hp +${(2 + t) * n}; Int mutagen -${2 + 2 * t}${t ? '; immune:mind-affecting =1' : ''}${t > 1 ? '; Wis mutagen -2; Cha mutagen -2; immune:disease =1; immune:poison =1' : ''}`, 'Hidden Name 102']); }
  if (held.has('inspiring cognatogen')) { const t = tier('inspiring cognatogen'); out.push([`ac dodge +${[2, 2, 4][t]}; Str mutagen -${2 + 2 * t}; Con mutagen -${2 + 2 * t}${t ? `; ref +${2 * t}` : ''}`, 'Inspiring cognatogen']); }
  if (held.has('fey mutagen')) { const [v, dr] = held.has('grand fey mutagen') ? [6, 10] : held.has('greater fey mutagen') ? [4, 5] : [2, 2]; out.push([`Dex alchemical +${v}; Cha alchemical +${v}; Str mutagen -2; dr =${dr} vs cold iron`, 'Fey mutagen']); }
  return out;
}

/* ----- rogue talents (C.talents) ----- */
const TALENT_FX = {
  'canny observer': 'skill:Perception +4 when overhearing a conversation or finding concealed objects', 'camouflage': 'skill:Stealth +4 when camouflaged for the terrain',
  'false friend': 'skill:Bluff +4 when posing as someone the target knows', 'innocuous servant': n => skillsTo('Disguise, Bluff, Diplomacy', n >= 8 ? 4 : 2, 'when posing as a servant'),
  'iron guts': 'saves +1 vs ingested poison; saves +4 vs nausea and sickness', 'just a face in the crowd': n => skillsTo('Disguise, Perception', halfLevel(n), 'when in a crowd'),
  'nimble climber': 'skill:Climb +4 when catching yourself or another', 'riding stunt': 'skill:Ride +5 when fast mounting or dismounting', 'stony skin': 'dr =2 vs adamantine', 'underhanded': 'skill:Sleight of Hand +4 when hiding a weapon',
  'see in darkness': 'sense:see in darkness =0', 'pierce the darkness': 'sense:blindsense (in darkness) =5', 'rope master': 'cmb +4 when tying up a creature', 'hidden wanderer gangs smuggler': 'skill:Linguistics +8 when forging a document without a signature',
};
/** Bonus feats of talents: the feat, or what it may be. */
const TALENT_FEATS = {
  'blinding strike': 'Blinding Critical', 'card sharp': 'Deadly Dealer', 'combat swipe': 'Improved Steal', 'dampen presence': 'Dampen Presence', 'strong impression': 'Intimidating Prowess', 'superior sniper': 'Expert Sniper',
  'thrill of the chase': 'Run', 'unbalancing trick': 'Improved Trip', 'underhanded trick': 'Improved Dirty Trick', "hidden name 358's mysticism": 'Psychic Sensitivity',
  'finesse rogue': 'Weapon Finesse', 'firearm training': 'Exotic Weapon Proficiency (firearms)',
  'combat trick': () => ALLOW.combat, 'weapon training': () => ALLOW.list(['Weapon Focus'], 'Weapon Focus'),
};
const TALENT_SKILLS = { 'getaway artist': ['Fly', 'Handle Animal', 'Ride'], 'survivalist': ['Heal', 'Survival'] };
const talentsHeld = n => Object.entries(C.talents || {}).filter(([k, v]) => v && parseInt(k, 10) <= n).map(([, v]) => tkey(v));
const talentEffects = (cls, n) => talentsHeld(n).flatMap(t => { const fx = TALENT_FX[t]; return fx ? parseEffects(typeof fx === 'function' ? fx(n) : fx, `Rogue talent: ${t}`) : []; });

/* ----- a fighter's advanced weapon and armor training (C.adv) ----- */
const ARMOR_STEP = { light: 1, medium: 2, heavy: 3 };
const upFrom7 = n => n < 7 ? 0 : 1 + Math.floor((n - 7) / 4);
/** The highest weapon training bonus, gloves of dueling included: advanced options use the bonus of their weapon group. */
const weaponTraining = n => { const v = CLASS_RULES.Fighter.wtBonus(n); return v ? v + (wearing('Gloves of Dueling') ? 2 : 0) : 0; };
const TRAINING_FX = {
  'armed bravery': n => braveryBonus() ? `will +${braveryBonus()}` : '',
  'combat maneuver defense': n => `cmd +${weaponTraining(n)}`, 'dazzling intimidation': n => `skill:Intimidate +${weaponTraining(n)}`,
  "fighter's reflexes": n => `ref +${weaponTraining(n)}`, 'trained initiative': n => `init +${weaponTraining(n)}`,
  'defensive weapon training': n => `ac shield +${(weaponTraining(n) >= 4 ? 2 : 1) + Math.floor(Math.max(0, ...C.attacks.map(a => +a.enh || 0)) / 2)}`,
  'armor specialization': (n, M, R) => R.armor ? `ac armor +${Math.min(2 + ARMOR_STEP[R.armor], Math.floor(n / 4))} stacks` : '',
  'armored confidence': (n, M, R) => R.armor ? `skill:Intimidate +${ARMOR_STEP[R.armor] + upFrom7(n)}` : '',
  'armored juggernaut': (n, M, R) => { const v = R.armor ? ARMOR_STEP[R.armor] - 2 + (n >= 11 ? 2 : n >= 7 ? 1 : 0) : 0, m = n >= 19 && !replacedBy('armor mastery'); return v > 0 ? `dr =${v + (m ? 5 : 0)} vs —` : ''; },
  'critical deflection': (n, M, R) => R.armor || shieldInUse(R.E) ? `ac +${2 + upFrom7(n)} vs rolls to confirm a critical hit` : '',
  'unmoving': (n, M, R) => R.armor ? `cmd +${ARMOR_STEP[R.armor] + upFrom7(n)} vs one chosen combat maneuver` : '',
};
const isFeatKind = (re, txt) => ({ txt, ok: f => (f.ft || []).some(t => re.test(t)) });
const TRAINING_FEATS = { "fighter's stamina": 'Combat Stamina', 'armored sprint': 'Run', 'item mastery': isFeatKind(/item mastery/i, 'item mastery feat'), 'weapon mastery': isFeatKind(/weapon mastery/i, 'weapon mastery feat'), 'armored master': isFeatKind(/(armor|shield) mastery/i, 'armor mastery or shield mastery feat') };
const trainingHeld = () => (C.adv || []).map(tkey);

/* ----- adding them up ----- */
const tableState = name => (typeof TABLE !== 'undefined' && !!TABLE && TABLE.opts.includes(name)) || (!!FORM && (FORM.states || []).includes(name)); // switched on, or part of the form being worked out (37-wild-shape.js)
/** The rows that count for the levels, archetypes and picks held: [{ cls, n, src, fx, state }]. */
function classFxRows() {
  const out = [], names = new Set(C.archetypes.map(a => lc(a)));
  for (const [cls, n] of featureClasses()) {
    const all = [...(CLASS_FX[cls] || []), ...((typeof CLASS_FX_MORE !== 'undefined' && CLASS_FX_MORE[cls]) || [])];
    const mine = all.filter(r => r[0] && names.has(lc(r[0])) && hasArch(r[0])), same = r => mine.some(m => m[1] === r[1] && !m[4] === !r[4]);
    for (const r of [...all.filter(r => !r[0] && !same(r) && !replacedBy(r[5] || r[1], cls)), ...mine]) if (n >= r[2]) out.push({ cls, n, feat: r[1], src: `${r[0] || cls}: ${r[1]}`, fx: r[3], state: r[4], lv: featureLevel(cls, featKey(r[1])) });
  }
  for (const [cls, name, fx, state] of [stateRows, ...STATE_ROWS].flatMap(f => f())) out.push({ cls, n: levelsIn(cls), src: `${cls}: ${name}`, fx, state });
  out.push(...borrowedRows()); // the Orthodoxy Soul's class ability (57-soul-orthodoxy.js)
  if (typeof optionStates === 'function') for (const r of optionStates()) out.push({ cls: '', n: C.level, src: r.src, fx: r.fx, state: cap(r.when) }); // rage powers, hexes... (66-option-effects.js)
  return sharedRage(out);
}
/** A rage that comes in versions ("Rage: Dex", an urban barbarian's) has no plain "Rage" switch: what counts while raging goes with each version. */
function sharedRage(rows) {
  const versions = [...new Set(rows.map(r => r.state).filter(s => /^Rage: /.test(s || '')))]; if (!versions.length) return rows;
  return rows.flatMap(r => r.state === 'Rage' ? versions.map(state => ({ ...r, state })) : [r]);
}
const EARLY = t => ABIL.includes(t) || /^(maxdex|acp|asf)$/.test(t); // calc() needs these before the ability modifiers
const readFx = (r, M, R) => parseEffects(typeof r.fx === 'function' ? ofClass(r.cls || '', () => r.fx(r.lv || r.n, r.cls ? modsFor(r.cls, M) : M, R)) : r.fx, r.src).map(e => r.feat ? Object.assign(e, { cls: r.cls, feat: r.feat }) : e);
const NO_MODS = Object.fromEntries(ABIL.map(a => [a, 0]));
/** Effects of class features. early: those on ability scores (collectEffects); then, with the modifiers known, all others (calc). */
function classFx(early, R) {
  const out = [], rows = classFxRows(), M = early ? NO_MODS : R.mod, now = early ? { armor: armorWorn(), E: [] } : R;
  const seen = new Set(), again = r => { const k = r.state && /^Rage: /.test(r.state) && `${r.src}|${r.fx}`; return k && (seen.has(k) || !seen.add(k)); }; // two versions of a rage switched on
  for (const r of rows) if (!r.state || (tableState(r.state) && !again(r))) out.push(...readFx(r, M, now).filter(e => !r.state || !/^(attack|damage):/.test(e.t))); // a state's attack:melee... goes on the rows (classStates)
  const n = levelsIn('Fighter');
  if (n) for (const t of trainingHeld()) { const fx = TRAINING_FX[t]; if (fx) out.push(...parseEffects(fx(n, M, now), `Advanced training: ${t}`)); }
  for (const cls of ['Rogue', 'Rogue (Unchained)']) if (levelsIn(cls)) out.push(...talentEffects(cls, levelsIn(cls)));
  return sharedFx(out.filter(e => EARLY(e.t) === !!early));
}
/** "+4 Str, +4 Con, +2 Will, -2 AC" */
const fxWords = E => E.filter(e => e.v || e.set || /^(cond:)?sense:/.test(e.t)).map(e => { const [t, k] = e.t.replace(/^cond:/, '').split(/:(.*)/); const v = e.set != null ? e.set : sgn(e.v);
  return (t === 'dr' ? `DR ${v}${e.vs ? '/' + e.vs : ''}` : t === 'sr' ? `SR ${v}` : t === 'spelldc' ? `${v} save DC of ${k} spells` : t === 'sense' ? `${k}${e.set ? ` ${v} ft.` : e.v ? ` ${v} ft.` : ''}` : t === 'speed' && k ? `${k} speed ${v} ft.` : t === 'resist' ? `resist ${k} ${v}` : t === 'immune' ? `immune to ${k}` : `${v} ${COND_NAMES[t] || (k && !/^(melee|ranged)$/.test(k) ? k : t)}${/^(melee|ranged)$/.test(k) ? ` (${k})` : ''}`) + (e.cond ? ' ' + e.cond : ''); }).join(', ');
/** What a state does to an attack besides adding numbers: { state: { plus: extra dice (R => text), note: a line for the row (damage it adds => text), fits: rows it works on } }. */
const STATE_ROW = {
  'Bane': { plus: () => levelsIn('Inquisitor') >= 12 && !replacedBy('greater bane') ? '4d6' : '2d6', note: () => "Bane's extra dice are not multiplied on a critical hit" },
  'Precise strike': { fits: x => !!x.w && x.a.hand !== 'two' && piercingFinesse(x.w, weaponOf(x.a.base || x.a.weapon || x.a.name).base, x.a), note: v => `Precise strike: ${v} of this damage is precision damage, not multiplied on a critical hit` },
};
const stateFx = (rows, now = R || { mod: NO_MODS, armor: '', E: [] }) => sharedFx(rows.flatMap(r => readFx(r, now.mod, now)));
/** The states on offer (one that changes nothing now, such as sacred armor without armor, isn't), in the shape of the Play screen's switches (ATTACK_OPTIONS in 38-table-effects.js). */
function classStates() {
  const by = new Map(); for (const r of classFxRows()) if (r.state) by.set(r.state, [...(by.get(r.state) || []), r]);
  return [...by].filter(([, rows]) => !R || stateFx(rows).length).map(([n, rows]) => ({ n, cls: true, has: () => true, get t() { return fxWords(stateFx(rows)) || 'raises your base attack bonus'; },
    row: (x, R) => { const kind = rowMelee(x) ? 'melee' : rowRanged(x) ? 'ranged' : ''; const more = STATE_ROW[n] || {}; if (!kind || (more.fits && !more.fits(x))) return null; const E = stateFx(rows, R), sum = t => E.filter(e => e.t === `${t}:${kind}`).reduce((s, e) => s + e.v, 0);
      const atk = sum('attack'), dmg = sum('damage'); return atk || dmg || more.plus ? { atk, dmg, plus: more.plus && more.plus(R), note: more.note && more.note(dmg) } : null; } }));
}
