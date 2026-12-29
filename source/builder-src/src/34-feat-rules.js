/* ---------- what feats do to the numbers ----------
   build_data.py reads the plainest feats ("You get a +2 bonus on X and Y checks") into D.feats[].fx. This module holds
   the feats whose text needs a reader: every row was checked against the feat's text in the reference files. Only what is
   always on is here; a bonus that needs a foe, a terrain, a round or a style stance stays in the feat's text.

   FEAT_FX_BY_NAME  feat name (lower case) -> effect string (20-effects.js), or (picks, ranksOf) => string
   FEAT_PICKS       what a feat makes the player choose. The choice is written in the feat's name, as everywhere in the
                    builder: "City Born (Hidden Crown City)", "Cosmopolitan (Bluff, Stealth)". { n: how many, of: () => options, what }
                    Choices that change no number, and what each choice does: 34-feat-choices.js
   FEAT_CLASS_SKILLS feat name -> skills it makes class skills, or picks => skills
   FEAT_WORN        feats that depend on the armor or shield in use, the size of another number or an ability modifier:
                    (R, picks, L) => effects, asked by featBonuses() once ability scores and armor are known
   Feats that change one weapon's attacks are in DEX_DAMAGE and featWeaponMods() below. */
const upAt10 = (sk, ranksOf, type = '') => `skill:${sk} ${type ? type + ' ' : ''}+${ranksOf(sk) >= 10 ? 4 : 2}`;
const abilSkillFx = (a, v, but = []) => allSkillNames().filter(n => skillAbil(n) === a && !but.includes(n)).map(n => `skill:${n} ${sgn(v)}`).join('; ');
const TOTEMS = { 'Hidden Name 80': 'will +1; skill:Perception +2', 'Hidden Name 81': 'skill:Intimidate +2', 'Hidden Name 82': 'init +2; skill:Ride +2', 'Hidden Name 83': 'fort +1; skill:Perception +2', 'Hidden Name 79': 'ref +1; skill:Acrobatics +2', 'Hidden Name 84': 'skill:Heal +2', 'Hidden Name 85': 'speed +5; skill:Acrobatics +2' };
const SCARS = { Bearpelt: 'fort +1; skill:Intimidate +2', Greattusk: 'skill:Ride +2', 'Ice Chasm': 'ref +1; skill:Climb +2', 'Night Hunt': 'skill:Perception +2; skill:Survival +2', Raptorscale: 'speed +5; skill:Acrobatics +2', Slothjaw: 'will +1; skill:Handle Animal +2' };
const CITY_BORN = { 'Hidden Monument City': 'Diplomacy', 'Hidden Crown City': 'Intimidate', 'Hidden Pirate Port': 'Bluff' };
const CRANIUM = { 'Fronto-Occipital Elongation': 'Cha', 'Ovoid Compression': 'Int', 'Sagittal Elongation': 'Wis' };
const GRAY_MAIDEN = { 'Avenging Knight': '', 'Deeper Indoctrination': 'will +1', 'Faceless Maiden': '', 'Hidden Maiden Guard Adept': '', 'Hidden Maiden Guard Endurance': 'hp +2', 'Hidden Crown City Acceptance': 'skill:Diplomacy +1; skill:Knowledge (local) +1', Scarred: 'skill:Diplomacy -1; skill:Disguise -1; skill:Intimidate +2', 'Tamed and Broken': '' };
const pickOf = (table, p) => table[Object.keys(table).find(k => lc(k) === lc(p[0] || ''))] || '';
const pickedFx = (p, ranksOf, n = 1, small = 2, big = 4) => p.map(x => matchSkillName(x)).filter(Boolean).slice(0, n).map(sk => `skill:${sk} +${big && ranksOf(sk) >= 10 ? big : small}`).join('; ');
const BIRTH_OMENS = { 'Apparent Retrograde': 'ref luck +1', Conjunction: '', Eclipse: '', 'Meteor Shower': 'AC dodge +1 vs each ranged attack after the first in a round (maximum +4)', 'Passing Comet': '', 'Sun Sign': '' };
const FEAT_FX_BY_NAME = {
  'city born': p => ['ref +1', CITY_BORN[Object.keys(CITY_BORN).find(k => lc(k) === lc(p[0] || ''))]].filter(Boolean).map((x, i) => i ? `skill:${x} +2` : x).join('; '),
  'country born': 'will +1', 'unforgotten': 'will +1', 'lone wolf': 'fort +1',
  'religious pilgrim': () => { const t = /evil/i.test(C.alignment || '') || /^(LE|NE|CE)$/.test(C.alignment || '') ? 'profane' : 'sacred'; return `will ${t} +1; skill:Diplomacy ${t} +1; skill:Survival ${t} +1`; },
  'warped mind': () => ['init +2; will +1', abilSkillFx('Int', -1)].join('; '),
  'veiled vileness': 'skill:Diplomacy +1; skill:Intimidate +1; will +1',
  'twisted flesh': () => ['AC natural +1; fort -1; skill:Intimidate +1; resist:cold =2; resist:electricity =2; resist:fire =2', abilSkillFx('Cha', -1, ['Intimidate'])].join('; '),
  'history of scars': () => ['AC natural +2', abilSkillFx('Cha', -2)].join('; '),
  'stone soul': 'AC natural +1', 'improved natural armor': 'AC natural +1',
  'lost legacy': () => abilSkillFx('Cha', 1), 'fascinated by the mundane': () => abilSkillFx('Cha', 2, ['Diplomacy']),
  'breadth of experience': () => ['skill:Knowledge +2', ...allSkillNames().filter(n => /^Profession/.test(n)).map(n => `skill:${n} +2`)].join('; '),
  'dilettante': (p, ranksOf) => allSkillNames().filter(n => /^Knowledge/.test(n) && ranksOf(n) >= 1 && ranksOf(n) <= 5 && !hasFeat(`Skill Focus (${n})`)).map(n => `skill:${n} +2`).join('; '),
  'improvisation': (p, ranksOf) => allSkillNames().filter(n => !ranksOf(n)).map(n => `skill:${n} +2`).join('; '),
  'elongated cranium': p => { const up = pickOf(CRANIUM, p); return up ? ['Int', 'Wis', 'Cha'].map(a => abilSkillFx(a, a === up ? 2 : -1)).join('; ') : ''; },
  'fabulist': () => ['act', 'comedy', 'oratory', 'sing'].map(k => `skill:Perform (${k}) +1`).join('; '),
  'master delver': 'skill:Knowledge (dungeoneering) +2', 'noble impostor': 'skill:Bluff +2; skill:Knowledge (nobility) +2', 'self-exiled noble': 'skill:Disguise +2', "planewalker's insight": 'skill:Knowledge (planes) +2',
  'street smarts': (p, r) => [upAt10('Knowledge (local)', r), hasFeat('Alertness') ? '' : upAt10('Sense Motive', r)].filter(Boolean).join('; '),
  'true love': (p, r) => upAt10('Sense Motive', r), 'truth-seeker': (p, r) => upAt10('Knowledge (history)', r), 'forgotten past': (p, r) => upAt10('Perception', r), 'eldritch researcher': (p, r) => upAt10('Spellcraft', r),
  'uncanny alertness': 'skill:Perception +1; skill:Sense Motive +1', 'seen and unseen': 'skill:Stealth +2', 'bag of bones': 'skill:Escape Artist competence +5', 'nightmare fist': 'skill:Acrobatics morale +2; skill:Intimidate morale +2', 'aquatic combatant': 'skill:Swim +2', 'nightmare scars': 'skill:Intimidate +2',
  'derro magister': () => `sr =${C.level + 10}; skill:Heal racial +4`, 'possessed hand': 'concentration -2; skill:Disable Device insight +1; skill:Sleight of Hand insight +1', 'ancestral scorn': '',
  'conceal aura': '', 'criminal reputation': '', 'flame-tested survivor': 'resist:fire =5', 'touched by sacred fire': 'resist:fire =5', 'born of frost': '',
  'angelic flesh': p => ['skill:Disguise -2; skill:Stealth -2', { brazen: 'resist:fire =5', steel: 'AC natural +1' }[lc(p[0] || '')]].filter(Boolean).join('; '),
  "mother's gift": p => ({ 'surprisingly tough': 'AC natural +1', 'uncanny resistance': `sr =${C.level + 6}` })[lc(p[0] || '')] || '',
  'totem spirit': p => pickOf(TOTEMS, p), 'tribal scars': p => pickOf(SCARS, p),
  'hidden maiden guard initiate': p => p.map(x => pickOf(GRAY_MAIDEN, [x])).filter(Boolean).join('; '),
  'cunning': 'ranks +1',
  'favored prestige class': (p, r) => pickedFx(p.filter(x => matchSkillName(x)), r), 'exotic heritage': (p, r) => p[0] && hasFeat(`Skill Focus (${p[0]})`) ? '' : pickedFx(p, r), 'master craftsman': (p, r) => pickedFx(p, r, 1, 2, 0),
  'damned disciple': p => p.map(x => matchSkillName(x)).filter(Boolean).slice(0, 2).map(s => `skill:${s} profane +2`).join('; '),
  'ironclad logic': (p, r) => hasFeat('Skill Focus (Diplomacy)') ? '' : `skill:Diplomacy +${r('Diplomacy') >= 10 && abilAtLevel('Int', C.level) >= 27 ? 8 : 4}`,
  // plain bonuses the reader in build_data.py missed
  'warrior priest': 'init +1', 'jackal heritage': 'skill:Perception racial +2', 'lifeless gaze': 'skill:Bluff insight +2', 'no name': 'skill:Bluff +2', 'twilight tattoo': 'skill:Disguise +2', 'glimpse beyond': 'will -2', 'firesight': 'immune:dazzled =1',
  'flame heart': 'resist:fire =5', 'indigestible': 'resist:acid =5', 'frozen skin': 'resist:cold +3 stacks', 'mark of the devoted': 'will morale +1; resist:fire =2', 'swamper': 'skill:Climb +2; skill:Swim +2',
  'shingle runner': (p, r) => `${upAt10('Acrobatics', r)}; ${upAt10('Climb', r)}`, 'light gravity acclimation': (p, r) => hasFeat('Acrobatic') ? '' : upAt10('Acrobatics', r), 'child of two worlds': () => raceSpeeds().swim ? '' : 'skill:Swim racial +4',
  'master of the ledger': (p, r) => ['skill:Appraise +2', pickedFx(p, r, 1, 2, 0)].filter(Boolean).join('; '), 'auspicious birth': p => pickOf(BIRTH_OMENS, p),
  // speeds
  'climbing vine': () => raceSpeeds().climb ? 'speed:climb +10' : 'speed:climb =10', 'stone clinger': 'speed:climb =10', 'warren digger': 'speed:burrow =10', 'swift swimmer': () => raceSpeeds().swim ? 'speed:swim +15' : '', 'aquatic ancestry': () => raceSpeeds().swim ? 'speed:swim +10' : '', 'stretched wings': 'speed:fly =60',
  // mythic feats (Mythic Adventures; picked on the Mythic tab)
  'mythic dodge': 'AC dodge +1', 'mythic improved initiative': () => hasFeat('Improved Initiative') ? `init +${mythicTier()}` : '', 'mythic toughness': () => hasFeat('Toughness') ? `hp +${Math.max(3, C.level)}` : '', 'mythic fleet': 'speed +5',
  'mythic intimidating prowess': () => `skill:Intimidate +${Math.floor(mythicTier() / 2)}`,
  ...Object.fromEntries(Object.entries({ acrobatic: ['Acrobatics', 'Fly'], alertness: ['Perception', 'Sense Motive'], 'animal affinity': ['Handle Animal', 'Ride'], athletic: ['Climb', 'Swim'], deceitful: ['Bluff', 'Disguise'], 'deft hands': ['Disable Device', 'Sleight of Hand'], 'magical aptitude': ['Spellcraft', 'Use Magic Device'], persuasive: ['Diplomacy', 'Intimidate'], 'self-sufficient': ['Heal', 'Survival'], stealthy: ['Escape Artist', 'Stealth'] })
    .map(([k, v]) => ['mythic ' + k, () => hasFeat(k) ? v.map(s => `skill:${s} +2`).join('; ') : ''])),
  'mythic spell focus': p => p[0] ? `spelldc:${lc(p[0])} +1` : '',
};
/** The effect string this module gives a feat, or null when it has none of its own. */
function featOwnEffect(name, ranksOf) {
  const k = lc(name.replace(/\s*\(.*\)$/, '')), f = FEAT_FX_BY_NAME[lc(name)] != null ? FEAT_FX_BY_NAME[lc(name)] : FEAT_FX_BY_NAME[k];
  return f == null ? null : typeof f === 'function' ? f(featPicked(name), ranksOf) : f;
}
/** The mythic feats taken, as effects (they aren't feat slots). */
const mythicFeatEffects = () => (mythicTier() ? mythicCalc().feats : []).flatMap(n => parseEffects(featOwnEffect(n, ranksIn) || '', 'Mythic feat: ' + n));
const hasMythicFeat = n => mythicTier() > 0 && mythicCalc().feats.some(f => lc(f.replace(/\s*\(.*\)$/, '')) === lc(n));

/* ----- feats with something to choose ----- */
const skillsWith = ok => () => allSkillNames().filter(ok), ANY_SKILL = skillsWith(() => true);
const FEAT_ENERGIES = ['Acid', 'Cold', 'Electricity', 'Fire'];
const schoolsHeld = () => { const have = chosenFeats().filter(f => /^spell focus \(/i.test(f.n)).map(f => lc(featParam(f.n))); return have.length ? SCHOOLS.filter(s => have.includes(lc(s))) : SCHOOLS; };
const FEAT_PICKS = {
  'skill focus': { n: 1, of: ANY_SKILL, what: 'skill' }, 'exotic heritage': { n: 1, of: ANY_SKILL, what: 'skill' }, 'signature skill': { n: 1, of: ANY_SKILL, what: 'skill' }, 'favored prestige class': { n: 1, of: ANY_SKILL, what: 'skill of the prestige class' },
  'scholar': { n: 2, of: skillsWith(n => /^Knowledge/.test(n)), what: 'Knowledge skill' }, 'prodigy': { n: 2, of: skillsWith(n => /^(Craft|Perform|Profession)/.test(n)), what: 'Craft, Perform or Profession skill' },
  'master craftsman': { n: 1, of: skillsWith(n => /^(Craft|Profession)/.test(n)), what: 'Craft or Profession skill' },
  'cosmopolitan': { n: 2, of: skillsWith(n => ['Int', 'Wis', 'Cha'].includes(skillAbil(n))), what: 'Int, Wis or Cha skill' },
  'hidden name 24 blood': { n: 2, of: ANY_SKILL, what: 'skill (both of one ability score)' }, 'damned disciple': { n: 2, of: ANY_SKILL, what: 'skill' },
  "hand's knowledge": { n: 2, of: skillsWith(n => /^Knowledge/.test(n) || ['Disable Device', 'Escape Artist', 'Heal', 'Sleight of Hand', 'Use Magic Device'].includes(n)), what: 'skill (a Knowledge, then one other)' },
  'peerless courtier': { n: 1, of: () => ['Bluff', 'Diplomacy', 'Sense Motive'], what: 'skill' }, 'spirit of the river': { n: 1, of: () => ['geography', 'history', 'local', 'nature'].map(k => `Knowledge (${k})`), what: 'skill' },
  'armored athlete': { n: 1, of: skillsWith(n => ARMOR_CHECK.has(skillAbil(n))), what: 'skill' },
  'spell focus': { n: 1, of: () => SCHOOLS, what: 'school of magic' }, 'greater spell focus': { n: 1, of: schoolsHeld, what: 'school of magic' }, 'hidden frontier tattoo': { n: 1, of: () => schoolsHeld().filter(s => s !== 'Divination'), what: 'school of magic' }, 'bloatmage initiate': { n: 1, of: schoolsHeld, what: 'school of magic' },
  'elemental focus': { n: 1, of: () => FEAT_ENERGIES, what: 'energy type' }, 'greater elemental focus': { n: 1, of: () => FEAT_ENERGIES, what: 'energy type' },
  'city born': { n: 1, of: () => Object.keys(CITY_BORN), what: 'home city' }, 'totem spirit': { n: 1, of: () => Object.keys(TOTEMS), what: 'tribe' }, 'tribal scars': { n: 1, of: () => Object.keys(SCARS), what: 'following' }, 'elongated cranium': { n: 1, of: () => Object.keys(CRANIUM), what: 'shape' },
  'auspicious birth': { n: 1, of: () => Object.keys(BIRTH_OMENS), what: 'omen' }, 'master of the ledger': { n: 1, of: () => skillsWith(n => /^Profession/.test(n))(), what: 'Profession skill' },
  'angelic flesh': { n: 1, of: () => ['Brazen', 'Golden', 'Silver', 'Steel'], what: 'metal' }, "mother's gift": { n: 1, of: () => ['Hag Claws', 'Surprisingly Tough', 'Uncanny Resistance'], what: 'gift' }, 'hidden maiden guard initiate': { n: 2, of: () => Object.keys(GRAY_MAIDEN), what: 'benefit' },
  'kobold confidence': { n: 1, of: () => ['Charisma', 'Intelligence', 'Wisdom'], what: 'ability score' },
  'armor focus': { n: 1, of: () => [...new Set(D.equipment.filter(e => /^armor-(light|medium|heavy)$/.test(e.g || '')).map(e => lc(e.n)))], what: 'armor' },
  'shield specialization': { n: 1, of: () => ['Buckler', 'Light', 'Heavy', 'Tower shield'], what: 'shield' },
  'slashing grace': { n: 1, of: () => [...new Set(D.equipment.filter(e => /^weapons-(simple|martial|exotic)$/.test(e.g || '') && ['Light', 'One-Handed'].includes(e.cat) && /\bS\b/.test(e.type || '')).map(e => lc(e.n)))], what: 'light or one-handed slashing weapon' },
};
const featPickSpec = n => { const k = lc(String(n || '').replace(/\s*\(.*\)$/, '')); return FEAT_PICKS[k] || (/^noble scion \((mathfinder|war for)/i.test(n) ? null : FEAT_CHOICES[k]) || null; }; // 34-feat-choices.js; two feats have brackets in their own name
/** The choices made so far. One choice may have a comma in its name ("Blades, Heavy"). */
const featChosen = (n, sp) => sp.n === 1 ? [featParam(n)].filter(Boolean) : featPicked(n);
/** What was chosen for a feat, from its name: "Scholar (arcana, history)" -> ["arcana", "history"], "Skill Focus (Craft (bows))" -> ["Craft (bows)"]. */
function featPicked(name) {
  const m = /^[^(]*\((.*)\)\s*$/.exec(name || ''); if (!m) return [];
  const out = []; let depth = 0, cur = ''; for (const ch of m[1]) { if (ch === '(') depth++; if (ch === ')') depth--; if (ch === ',' && !depth) { out.push(cur.trim()); cur = ''; } else cur += ch; }
  return [...out, cur.trim()].filter(Boolean);
}
/** A pick as one of the options: "arcana" is Knowledge (arcana), "Bluff" is Bluff. */
const pickOption = (p, opts) => opts.find(o => lc(o) === lc(p)) || opts.find(o => lc((/\((.*)\)$/.exec(o) || [])[1]) === lc(p)) || '';
/** The feats in slots that still need a choice that changes numbers (FEAT_PICKS): [{ n, lvl, slot }]. */
const featPicksOpen = () => chosenFeats().filter(f => { const sp = FEAT_PICKS[featBase(f.n)]; return sp && featPicked(f.n).length < sp.n; });
/** The drop-downs under a feat's name on the Feats tab: with what each choice does where the rules say it (34-feat-choices.js), else plain ones. */
function featPickBox(s, n, path) {
  const sp = featPickSpec(n); if (!sp || s.fixed) return '';
  const had = featChosen(n, sp), at = Array.from({ length: sp.n }, (_, i) => i), must = !!FEAT_PICKS[featBase(n)];
  if (hasOptionTexts(n)) return `<div class="${must && had.length < sp.n ? 'issue ' : ''}small">${at.map(i => fpDrop(path, i, n, sp, had[i] || '')).join('')}</div>`;
  if (sp.list) return `<div class="small"><label class="mut">${esc(cap(sp.what))}: <input list="${sp.list}" data-fpick="${esc(path)}" data-i="0" value="${esc(had[0] || '')}" placeholder="type to choose" autocomplete="off"></label>${sp.list === 'weaponList' ? weaponDatalist() : featSpellList()}</div>`;
  const opts = sp.of(); // none: a skill the character's list doesn't have yet
  if (!opts.length) return `<div class="small"><label class="mut">${esc(cap(sp.what))}: <input data-fpick="${esc(path)}" data-i="0" value="${esc(had[0] || '')}" placeholder="e.g. Craft (bows)" autocomplete="off"></label></div>`;
  const picks = at.map(i => had[i] ? pickOption(had[i], opts) || had[i] : ''), open = picks.includes('');
  return `<div class="${open && must ? 'issue ' : ''}small">${open ? `<b>Choose the ${esc(sp.what)}:</b> ` : ''}${picks.map((v, i) => `<select data-fpick="${esc(path)}" data-i="${i}" aria-label="${esc(cap(sp.what))} for ${esc(n)}" style="max-width:200px"><option value="">choose…</option>${(v && !opts.includes(v) ? [v, ...opts] : opts).map(o => `<option${o === v ? ' selected' : ''}>${esc(o)}</option>`).join('')}</select>`).join(' ')}</div>`;
}
/** Writes choice i of a feat into its name. */
function setFeatPick(path, i, v) {
  const p = path.split('.'), row = p[0] === 'bonusFeats' ? C.bonusFeats[+p[1]] : null, n = row ? row.n : C.feats[p[1]]; if (!n) return;
  const sp = featPickSpec(n), had = sp ? featChosen(n, sp) : featPicked(n); had[i] = v; const next = n.replace(/\s*\(.*\)$/, '') + (had.filter(Boolean).length ? ` (${had.filter(Boolean).join(', ')})` : '');
  if (C.featFx && C.featFx[n]) { C.featFx[next] = C.featFx[n]; delete C.featFx[n]; }
  if (row) row.n = next; else C.feats[p[1]] = next;
}

/* ----- class skills ----- */
const pickSkills = p => p.map(x => matchSkillName(x) || matchSkillName(`Knowledge (${x})`)).filter(Boolean);
const FEAT_CLASS_SKILLS = {
  'angel wings': ['Fly'], 'expert boarder': ['Acrobatics', 'Climb'], 'fabulist': ['Perform'], 'jumper': ['Acrobatics'], 'lector priest': ['Spellcraft'], 'master delver': ['Knowledge (dungeoneering)'], 'noble impostor': ['Bluff', 'Knowledge (nobility)'],
  'noble scion': ['Knowledge (nobility)'], 'self-exiled noble': ['Disguise'], 'street smarts': ['Knowledge (local)'], 'warmonger': ['Bluff', 'Diplomacy'], 'wolf rider': ['Knowledge (nature)'], 'derro magister': ['Heal'], "planewalker's insight": ['Knowledge (planes)'],
  'cosmopolitan': pickSkills, 'hidden name 24 blood': pickSkills, "hand's knowledge": pickSkills, 'peerless courtier': pickSkills, 'spirit of the river': pickSkills,
};
const featClassSkills = () => chosenFeats().flatMap(f => { const x = FEAT_CLASS_SKILLS[lc(f.n.replace(/\s*\(.*\)$/, ''))]; return !x ? [] : typeof x === 'function' ? x(featPicked(f.n)) : x; });

/* ----- feats that need finished numbers ----- */
const gearFx = re => C.gear.filter(g => !g.off && !g.forComp && re.test(g.effects || ''));
const enhOf = g => +((/^\+(\d)/.exec(String(g.item).trim()) || [])[1] || 0);
const abilSrc = (n, a) => `Feat: ${n} (${a})`;
/** Skills whose ranks base attack bonus can stand in for. */
const babForRanks = (R, n, sk) => { const have = Math.min(R.L, ranksIn(sk)); return R.bab > have ? [{ t: 'skill:' + sk, type: 'untyped', v: R.bab - have, src: `Feat: ${n} (base attack bonus in place of ranks)` }] : []; };
const FEAT_WORN = {
  'monkey style': R => R.mod.Wis > 0 ? [{ t: 'skill:Acrobatics', v: R.mod.Wis, src: abilSrc('Monkey Style', 'Wis') }] : [],
  'dragonfly style': R => hasFeat('Monkey Style') ? [] : [{ t: 'skill:Acrobatics', v: R.mod.Wis, src: abilSrc('Dragonfly Style', 'Wis') }],
  'barracuda style': R => [{ t: 'skill:Swim', v: R.mod.Wis, src: abilSrc('Barracuda Style', 'Wis') }],
  'graceful athlete': R => R.mod.Dex > Math.max(0, R.mod.Str) && R.size[0] < 2 ? ['Climb', 'Swim'].map(s => ({ t: 'skill:' + s, v: R.mod.Dex - Math.max(0, R.mod.Str), src: 'Feat: Graceful Athlete (Dex in place of Str)' })) : [],
  'martial dominance': R => babForRanks(R, 'Martial Dominance', 'Intimidate'),
  'peerless courtier': (R, p) => pickSkills(p).flatMap(s => babForRanks(R, 'Peerless Courtier', s)),
  'human spirit': R => [{ t: 'oneranks', v: Math.min(4, R.L), src: 'Feat: Human Spirit' }],
  'armor focus': (R, p) => { const g = gearFx(/\bac armor \+/i).find(g => !p[0] || lc(g.item).includes(lc(p[0]).replace(/ armor$/, ''))); return g && !/bracers/i.test(g.item) ? [{ t: 'ac', type: 'armor', v: 1, own: true, src: 'Feat: Armor Focus' }] : []; },
  'sprightly armor': () => { const v = Math.max(0, ...gearFx(/\bac armor \+/i).filter(g => !/bracers/i.test(g.item)).map(enhOf)); return v ? [{ t: 'init', v, src: 'Feat: Sprightly Armor (armor enhancement)' }] : []; },
  'bravery in action': () => braveryBonus() ? [{ t: 'init', v: braveryBonus(), src: 'Feat: Bravery in Action (bravery)' }] : [],
  'undaunted bravery': () => braveryBonus() ? [{ t: 'skill:Intimidate', v: braveryBonus(), src: 'Feat: Undaunted Bravery (bravery)' }] : [],
  'shield specialization': (R, p) => { if (p[0] && !gearFx(/\bac shield \+/i).some(g => lc(g.item).includes(lc(p[0]).replace(/ shield$/, '')))) return []; const v = R.ac.parts.filter(p => p.on && p.type === 'shield').reduce((t, p) => t + p.v, 0) - Math.max(0, ...gearFx(/\bac shield \+/i).map(enhOf)); return v > 0 && shieldGear() ? [{ t: 'cmd', v, src: 'Feat: Shield Specialization (base shield bonus)' }] : []; },
  'armored athlete': (R, p) => { const gone = Math.min(armorPenalty(), ranksIn(pickSkills(p)[0]) >= 10 ? 6 : 3); return gone && (R.armor !== 'heavy' || R.armorTraining >= 2) ? pickSkills(p).slice(0, 1).map(s => ({ t: 'skill:' + s, v: gone, src: 'Feat: Armored Athlete (check penalty reduced)' })) : []; },
  // speeds that follow land speed: counted from the race's base speed plus bonuses, before armor slows it
  'barracuda dash': R => [{ t: 'speed:swim', set: landBase(R), src: 'Feat: Barracuda Dash' }], 'oread burrower': R => [{ t: 'speed:burrow', set: 5 * Math.floor(landBase(R) / 10), src: 'Feat: Oread Burrower' }], 'burrowing teeth': R => [{ t: 'speed:burrow', set: 5 * Math.floor(landBase(R) / 10), src: 'Feat: Burrowing Teeth' }],
  'fiendish wings': R => [{ t: 'speed:fly', set: landBase(R), src: 'Feat: Fiendish Wings' }], 'angel wings': R => [{ t: 'speed:fly', set: ['medium', 'heavy'].includes(R.armor) ? 20 : 30, src: 'Feat: Angel Wings' }],
  'wings of air': R => ['medium', 'heavy'].includes(R.armor) ? [] : [{ t: 'speed:fly', set: landBase(R), src: 'Feat: Wings of Air' }],
  'graceful flier': R => ['medium', 'heavy'].includes(R.armor) || !raceSpeeds().fly ? [] : [{ t: 'speed:fly', v: 5, src: 'Feat: Graceful Flier' }],
  // "doesn't stack with the fast movement class feature or similar effects, unless that provides an enhancement bonus"
  'wilding stride': R => R.E.some(e => e.t === 'speed' && e.type === 'untyped' && /fast movement|swiftness|fleet of foot|courser/i.test(e.src)) ? [] : [{ t: 'speed', v: 10, src: 'Feat: Wilding Stride' }],
};
const braveryBonus = () => { const n = levelsIn('Fighter', C.level); return n && !replacedBy('bravery') ? lastNum('Fighter', Math.min(20, n + gearLevels('bravery')), /bravery \+(\d)/i) || 0 : 0; };
const landBase = R => R.speed.parts.filter(p => p.on !== false && p.type !== 'armor').reduce((t, p) => t + p.v, 0);
const armorPenalty = () => Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp && /\bac armor \+/i.test(g.effects || '')).map(g => Math.abs(+((/acp =-?(\d+)/i.exec(g.effects) || [])[1] || 0))));
/** The FEAT_WORN rows of the feats held. when: 'ac' and 'init' (before those are totalled), 'speed' (land speed), 'move' (the other speeds, once land speed is known), or everything else. */
const FEAT_WHEN = { ac: ['armor focus'], init: ['sprightly armor', 'bravery in action'], speed: ['wilding stride'], move: ['barracuda dash', 'oread burrower', 'burrowing teeth', 'fiendish wings', 'angel wings', 'wings of air', 'graceful flier'] };
function featWorn(R, when = '') {
  const out = [], all = Object.values(FEAT_WHEN).flat();
  for (const f of countedFeats()) { const k = lc(f.n.replace(/\s*\(.*\)$/, '')), row = FEAT_WORN[k];
    if (!row || (C.featFx || {})[f.n] || (when ? !FEAT_WHEN[when].includes(k) : all.includes(k))) continue;
    out.push(...row(R, featPicked(f.n), R.L).map(e => e.set != null ? e : Object.assign({ type: 'untyped' }, e))); }
  return out;
}
/** Armor and shield limits feats change: Improved Shield Focus and Tower Shield Specialist (check penalty), Shielded Mage (spell failure), Bloatmage Initiate (a medium load). */
function featArmorLimits(R, shield) { // shield: { acp, asf } of the shield in use
  if (hasFeat('Improved Shield Focus') && shield.acp) { R.acp += 1; shield.acp--; }
  if (hasFeat('Tower Shield Specialist') && shield.acp && gearFx(/\bac shield \+/i).some(g => /tower/i.test(g.item))) R.acp += Math.min(3, shield.acp);
  if (hasFeat('Shielded Mage')) R.asf -= Math.min(15, shield.asf);
  if (hasFeat('Bloatmage Initiate')) { R.acp = Math.min(R.acp, -3); R.maxdex = R.maxdex == null ? 3 : Math.min(3, R.maxdex); }
}
/** The ability a feat puts in place of the usual one: Fortitude (Kobold Confidence). null when none does. */
const fortAbility = () => { const f = chosenFeats().find(x => /^kobold confidence \(/i.test(x.n)); return f ? { charisma: 'Cha', intelligence: 'Int', wisdom: 'Wis' }[lc(featParam(f.n))] || null : null; };
/** Skills a feat bases on another ability: Diabolical Negotiator (Diplomacy), Noble Scion of Clement (Diplomacy with Wisdom). */
function featAbilSwap(n, M) {
  if (n !== 'Diplomacy') return null;
  if (hasFeat('Diabolical Negotiator')) { const a = M.Int > M.Wis ? 'Int' : 'Wis'; if (M[a] > M.Cha) return { a, src: 'Diabolical Negotiator' }; }
  return hasFeat('Noble Scion (Clement)') && M.Wis > M.Cha ? { a: 'Wis', src: 'Noble Scion (Clement)' } : null;
}

/* ----- weapons ----- */
/* Dexterity in place of Strength on damage. fits(weapon, base, row): the weapon and the grip the feat asks for. "One-handed"
   means the other hand is free: a row set to two hands or two weapons doesn't get it, nor does one with a shield in use. */
const oneHandFree = row => !['two', 'main', 'off'].includes(row.hand || 'one') && !gearFx(/\bac shield \+/i).some(g => !/buckler/i.test(g.item));
const gracefulGrip = row => oneHandFree(row) && !/^Flurry/.test(row.weapon || '');
const DEX_DAMAGE = {
  'Slashing Grace': (w, base, row) => gracefulGrip(row) && featParamFor('Slashing Grace', base),
  'Fencing Grace': (w, base, row) => gracefulGrip(row) && sameWeapon('rapier', base),
  'Starry Grace': (w, base, row) => gracefulGrip(row) && sameWeapon('starknife', base),
  'Dervish Dance': (w, base, row) => gracefulGrip(row) && sameWeapon('scimitar', base) && !gearFx(/\bac shield \+/i).length,
  'Dance of Chains': (w, base, row) => gracefulGrip(row) && sameWeapon('spiked chain', base),
};
/** Whether Weapon Finesse covers a weapon: light, natural or unarmed, rapier, whip, spiked chain, elven curve blade..., and what feats add. */
function finesseFits(w, base, row = {}) {
  if (row.natural || /^nat/.test(row.hand || '') || /unarmed|\b(claw|bite|slam|gore|talon|tail|hoof|wing)s?\b/i.test(base)) return true;
  if (!w || !isMelee(w, 'Light', 'One-Handed', 'Two-Handed')) return false;
  return w.cat === 'Light' || w.finesse || /weapon finesse/i.test(w.text || '') || (hasFeat('Bladed Brush') && sameWeapon('glaive', base)) || (hasArch('Warrior Poet') && ['glaive', 'katana', 'naginata'].some(n => sameWeapon(n, base)))
    || (hasArch("Alternate feature: Samurai's Finesse") && (['longspear', 'naginata', 'spear'].some(n => sameWeapon(n, base)) || (w.cat === 'One-Handed' && /[SP]/.test(w.type || ''))));
}
/* Class features that give Weapon Finesse's benefit with some weapons only. fits(weapon, base). Slashing Grace's weapon counts as piercing here. */
const lightOr1h = (w, type, base) => isMelee(w, 'Light', 'One-Handed') && (W_IS.dmg(w, type) || (type === 'P' && featParamFor('Slashing Grace', base)));
const FINESSE_FEATURES = [
  { cls: 'Swashbuckler', n: 'Swashbuckler Finesse', fits: (w, base) => lightOr1h(w, 'P', base) },
  { cls: 'Swashbuckler', arch: 'Inspired Blade', n: 'Inspired Finesse', fits: (w, base) => sameWeapon('rapier', base) }, { cls: 'Swashbuckler', arch: 'Musketeer', n: 'Musketeer Instruction', fits: (w, base) => sameWeapon('rapier', base) },
  { cls: 'Swashbuckler', arch: 'Picaroon', n: 'Two-Weapon Finesse', fits: (w, base) => lightOr1h(w, 'P', base) }, { cls: 'Swashbuckler', arch: 'Hidden Name 153 Corsair', n: 'Hidden Name 153 Finesse', fits: (w, base) => isMelee(w, 'Light', 'One-Handed') && groupsOf(base).some(g => /monk/i.test(g)) },
  { cls: 'Cavalier', arch: 'Daring Champion', n: "Champion's Finesse", fits: (w, base) => lightOr1h(w, 'P', base) }, { cls: 'Paladin', arch: 'Virtuous Bravo', n: "Bravo's Finesse", fits: (w, base) => lightOr1h(w, 'P', base) },
  { cls: 'Ranger', arch: 'Sword-Devil', n: 'Slashing Fury', fits: (w, base) => { const blades = pickedFor('Ranger', 'blade'); return blades.length ? blades.some(b => sameWeapon(b, base)) : lightOr1h(w, 'S', base); } },
];
const finesseFeature = (w, base) => (FINESSE_FEATURES.find(f => levelsIn(f.cls, C.level) && (f.arch ? hasArch(f.arch) : !replacedBy('swashbuckler finesse')) && w && f.fits(w, base)) || {}).n || '';
const isRangedWeapon = w => !!w && (W_IS.firearm(w) || w.cat === 'Ranged');
/* Strength on a ranged weapon's damage (Core Rulebook, Combat): thrown weapons and slings add it; bows take a penalty but no
   bonus, a composite bow adds a bonus up to its rating ("Composite longbow (+3 Str)"), an adaptive one all of it; crossbows, guns, nets and the like add nothing. */
function rangedDamageAbil(w, name, M) {
  if (W_IS.bow(w)) { if (M.Str < 0 || adaptiveBow(w, name)) return { abil: 'Str' }; const m = /composite/i.test(w.n) && /(?:\+(\d+) str|str(?:ength)?(?: rating)? \+(\d+))/i.exec(name); return m ? { abil: 'Str', cap: +(m[1] || m[2]) } : { abil: 'none' }; }
  return W_IS.firearm(w) || /bow\b|launcher|gastraphetes|blowgun|tube|flask|\bnet\b|lasso|arrow cord/i.test(w.n) ? { abil: 'none' } : { abil: 'Str' };
}
/** The abilities of a row left on "auto": Dexterity to hit at range or where a feat allows it and it is better, else Strength. */
function autoAbils(a, w, base, M) {
  if (isRangedWeapon(w)) { const d = rangedDamageAbil(w, a.weapon || '', M); return { abil: 'Dex', dmgAbil: d.abil, cap: d.cap }; }
  return { abil: M.Dex > M.Str && finesseBy(w, base, a) ? 'Dex' : 'Str', dmgAbil: 'Str' };
}
/** Why a melee row attacks with Dexterity: the feat's name, or ''. */
const finesseBy = (w, base, row) => hasFeat('Dervish Dance') && DEX_DAMAGE['Dervish Dance'](w, base, row) ? 'Dervish Dance' : hasFeat('Weapon Finesse') && finesseFits(w, base, row) ? 'Weapon Finesse' : finesseFeature(w, base);
/** The feat that adds Dexterity to a row's damage, or ''. */
const dexDamageFeat = (w, base, row) => Object.keys(DEX_DAMAGE).find(n => hasFeat(n) && DEX_DAMAGE[n](w, base, row)) || (hasMythicFeat('Mythic Weapon Finesse') && hasFeat('Weapon Finesse') && finesseFits(w, base, row) && row.abil !== 'Str' ? 'Mythic Weapon Finesse' : '');
/** What feats add to one row: [{ src, atk, dmg, multi }], beyond Weapon Focus and its kin (attackRows). */
/** What feats and the weapon itself add to one attack row. M: the ability modifiers of this calculation; R still holds the last one here (none at start-up). */
function featWeaponMods(w, base, row, M) {
  const out = [], add = (n, atk, dmg, multi) => out.push({ src: n, atk, dmg, multi });
  if (hasFeat('Gnome Weapon Focus') && /\bgnome\b/i.test(base)) add('Gnome Weapon Focus', 1);
  if (hasFeat('Halfling Slinger') && /\bsling\b/i.test(base)) add('Halfling Slinger', 1);
  if (hasFeat('Improvisational Focus') && /improvised/i.test(base)) add('Improvisational Focus', 1);
  if (hasFeat('Hard-Headed') && /\bhelmet?\b/i.test(base)) add('Hard-Headed', 1);
  if (hasFeat('Throw Anything') && w && /splash/i.test((w.spec || '') + (w.g || ''))) add('Throw Anything', 1);
  if (w && /composite/i.test(w.n) && !adaptiveBow(w, row.weapon || '') && M.Str < (rangedDamageAbil(w, row.weapon || '', M).cap || 0)) add("Strength below the bow's rating", -2); // Core Rulebook: composite bows
  if (hasFeat("Mother's Gift (Hag Claws)") && /^claws?\b/i.test(base)) add("Mother's Gift", 1, 1);
  if (hasFeat('Martial Focus') && groupsOf(base).some(g => hasFeat(`Martial Focus (${g})`))) add('Martial Focus', 0, 1);
  if (hasMythicFeat('Mythic Weapon Focus') && featParamFor('Weapon Focus', base)) add('Mythic Weapon Focus', featParamFor('Greater Weapon Focus', base) ? 2 : 1);
  if (hasMythicFeat('Mythic Weapon Specialization') && featParamFor('Weapon Specialization', base)) add('Mythic Weapon Specialization', 0, Math.floor(mythicTier() / 2));
  if (hasMythicFeat('Mythic Improved Critical') && featParamFor('Improved Critical', base)) add('Mythic Improved Critical', 0, 0, 1);
  return out;
}
