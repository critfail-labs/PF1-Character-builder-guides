/* ---------- prestige class picks that change the numbers ----------
   Used by CLASS_CHOICES (66-class-choices.js). A record of a pick may carry, besides its name and text:
     fx    effects ("skill:Stealth competence +4"), or class level => effects; added to the character while it is picked
     vs    what overcomes a damage reduction in fx          cs     class skills it gives (18-class-skills.js)
     feat  a feat it grants (its name), or true for a feat slot of the player's choice
     need  Loremaster: class level + Intelligence modifier it asks for
   Bonuses that only count sometimes (against one kind of foe, in one terrain) are told in the text and not added. */
const optionText = (cls, n) => (new RegExp('(?:^|\\n)' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?: \\([^)\\n]*\\))?: ([^\\n]+)').exec(String((D.classes[cls] || {}).text || '')) || ['', ''])[1];
const pickList = (cls, rows) => { let made = null; return () => made || (made = rows.map(([n, more]) => Object.assign({ n, text: optionText(cls, n) }, more))); };

const skillRecs = (re, more) => D.skills.filter(s => !re || re.test(s.n)).map(s => Object.assign({ n: s.n, cs: { add: [s.n] } }, more && more(s.n)));
const CLASS_SKILL_PICK = (at, num, re) => ({ id: 'skill', at, num, from: () => skillRecs(re), label: 'New class skill' });

const SECRETS = pickList('Loremaster', [['Instant mastery', { need: 1, text: '4 ranks of a skill you have no ranks in: enter them on the Skills tab.' }], ['Secret health', { need: 2, feat: 'Toughness', text: 'Toughness as a bonus feat.' }],
  ['Secrets of inner strength', { need: 3, fx: 'will +2', text: '+2 on Will saves.' }], ['The lore of true stamina', { need: 4, fx: 'fort +2', text: '+2 on Fortitude saves.' }], ['Secret knowledge of avoidance', { need: 5, fx: 'ref +2', text: '+2 on Reflex saves.' }],
  ['Weapon trick', { need: 6, fx: 'attack +1', text: '+1 on attack rolls.' }], ['Dodge trick', { need: 7, fx: 'AC dodge +1', text: '+1 dodge bonus to AC.' }], ['Applicable knowledge', { need: 8, feat: true, text: 'Any one feat: its slot is on the Feats tab.' }],
  ['Newfound arcana', { need: 9, text: 'One more 1st-level spell a day.' }], ['More newfound arcana', { need: 10, text: 'One more 2nd-level spell a day.' }]]);
const secretFits = (r, s) => r.need <= s.k + mod(abilAtLevel('Int', C.level));

// Divine Scion domain specialization: spell-like ability, then the bonus (sacred, or profane for an evil scion)
const SCION = `Air: fly 1/day; skill:Fly +4|Animal: beast shape I 1/day; skill:Handle Animal +4|Artifice: crafter's fortune 3/day; skill:Craft +4|Chaos: detect law constant; will +2|Charm: beguiling gift 3/day; skill:Diplomacy +4|Community: tongues 1/day; skill:Diplomacy +4
Darkness: shadow weapon 3/day; skill:Perception +4|Death: murderous command 3/day; fort +2|Destruction: break 3/day; skill:Intimidate +4|Earth: stone fist 3/day; skill:Survival +4|Evil: detect good constant; will +2|Fire: flame arrow 1/day; skill:Acrobatics +4
Glory: archon's aura 1/day; skill:Intimidate +4|Good: detect evil constant; will +2|Healing: symbol of healing 1/day; skill:Heal +4|Knowledge: identify 3/day; |Law: detect chaos constant; will +2|Liberation: remove sickness 3/day; skill:Escape Artist +4|Luck: divine favor 3/day; ref +2
Madness: fumbletongue 3/day; skill:Bluff +4|Magic: detect magic constant; skill:Spellcraft +4|Nobility: command 1/day; skill:Diplomacy +4|Plant: speak with plants 1/day; fort +2|Protection: wrathful mantle 1/day; AC +1|Repose: sanctify corpse 3/day; fort +2|Rune: comprehend languages 3/day; skill:Linguistics +4
Scalykind: summon nature's ally III (reptilian creatures only) 1/day; ref +2|Strength: burst bonds 3/day; cmb +4|Sun: daylight 1/day; skill:Perception +4|Travel: expeditious retreat 3/day; skill:Acrobatics +4|Trickery: glibness 1/day; skill:Stealth +4|Void: deeper darkness 1/day; concentration +4
War: true strike 3/day; damage +1|Water: water walk 1/day; skill:Swim +4|Weather: cloak of winds 1/day; skill:Survival +4`.split(/[|\n]/).map(x => /^(\w+): (.*?); (.*)$/.exec(x)).map(([, n, spell, fx]) => ({ n, text: `${spell}. The bonus is counted.`, fx: () => scionBonus(fx) }));
const scionBonus = fx => fx.replace(/ ([+-]\d+)$/, ` ${/E$/.test(C.alignment || '') ? 'profane' : 'sacred'} $1`);
const SCION_KNOWLEDGE = () => skillRecs(/^Knowledge/).map(r => ({ n: r.n, text: '+4 on this Knowledge skill.', fx: () => scionBonus(`skill:${r.n} +4`) }));

/* Horizon Walker. Mastery counts everywhere; dominance adds to it, or gives another mastery ("Mastery: Forest"). */
const MASTERY = { 'Astral Plane': {}, 'Cold': { fx: () => dominated('Cold') ? '' : 'resist:cold =10' }, 'Desert': {}, 'Ethereal Plane': {}, 'Forest': { fx: 'skill:Stealth competence +4' }, 'Jungle': { fx: 'skill:Escape Artist competence +4' }, 'Mountain': { fx: 'skill:Climb competence +4' }, 'Plains': {},
  'Plane of Air': { fx: 'skill:Fly competence +4' }, 'Plane of Earth': { fx: 'dr =1', vs: 'adamantine' }, 'Plane of Fire': { fx: () => dominated('Plane of Fire') ? '' : 'resist:fire =10' }, 'Plane of Water': { fx: 'skill:Swim competence +4' }, 'Plane, aligned': {},
  'Swamp': { fx: 'skill:Perception competence +4' }, 'Underground': { feat: 'Blind-Fight' }, 'Urban': { fx: 'skill:Diplomacy competence +4' }, 'Water': { fx: 'skill:Swim competence +4' } };
const DOMINANCE = { 'Cold': { fx: 'resist:cold =20' }, 'Desert': { fx: 'resist:fire =10' }, 'Mountain': { fx: 'dr =2', vs: 'adamantine' }, 'Plains': { fx: 'speed +10' }, 'Plane of Fire': { fx: 'resist:fire =20' }, 'Water': { fx: 'speed:swim =20' }, 'Ethereal Plane': { min: 7 }, 'Plane of Earth': { min: 5 }, 'Swamp': { min: 5 } };
const dominated = n => pickedFor('Horizon Walker', 'dominance', levelsIn('Horizon Walker')).some(x => lc(x) === lc(n));
const WALKER_TEXT = new Map(); // "Cold|0" (mastery) or "Cold|1" (dominance) -> its text, read once
function walkerText(n, part) {
  const key = n + '|' + part; if (WALKER_TEXT.has(key)) return WALKER_TEXT.get(key);
  const t = String(D.classes['Horizon Walker'].text), at = t.indexOf('\nTerrain Dominance:'), m = new RegExp('\\n' + n + ': ([^\\n]+)').exec(part ? t.slice(at) : t.slice(0, at));
  WALKER_TEXT.set(key, m ? m[1] : ''); return WALKER_TEXT.get(key);
}
const terrainMastery = () => Object.entries(MASTERY).map(([n, more]) => Object.assign({ n, text: walkerText(n, 0) }, more));
const terrainDominance = s => { const have = pickedFor('Horizon Walker', 'mastery', s ? s.k : 20).map(lc);
  return [...Object.keys(MASTERY).filter(n => have.includes(lc(n))).map(n => Object.assign({ n, text: walkerText(n, 1) }, DOMINANCE[n])), ...terrainMastery().map(r => Object.assign({}, r, { n: 'Mastery: ' + r.n }))]; };

const FIELD_TRAINING = pickList('MathFinder Field Agent', [['Animal Magnetism'], ['Deft Defender'], ['Eidetic Memory'], ['Greater Casting'], ['Know Thy Enemy'], ['Rogue Talent'], ['Skill Specialization'], ['Sneak Attack +1d6', { fx: 'sneak +1', min: 3 }], ['Trapfinding', { fx: n => `skill:Disable Device +${halfLevel(n)}` }]]);
const agentSkills = () => skillRecs(null, n => ({ text: 'A class skill, and half your field agent level on its checks.', fx: k => `skill:${n} +${halfLevel(k)}` }));
const DILETTANTE = pickList('Noble Scion', [['Dilettante Performer'], ['Dilettante Scholar'], ['Dilettante Scoundrel', { fx: 'sneak +1' }], ['Dilettante Warrior', { fx: 'attack +1; damage +1' }]]);
const ARCANA = pickList('Stargazer', [['The Bridge', { fx: 'resist:cold =5' }], ['The Daughter'], ['The Follower'], ['The Hidden Lantern Bearer'], ['The Mother'], ['The Newlyweds'], ['The Pack', { fx: 'skill:Handle Animal +2' }], ['The Patriarch'], ['The Rider'], ['The Stargazer', { fx: 'init insight +2' }], ['The Stranger'],
  ['The Thrush', { fx: n => `skill:Diplomacy +${halfLevel(n)}; skill:Perform (sing) +${halfLevel(n)}` }], ['The Wagon', { fx: 'speed enhancement +10' }]]);
const DEDICATIONS = pickList('Hidden Viking Guard', [['Alert Guardian'], ['Clothed in Civilization'], ['Curiosity', { fx: n => `skill:Diplomacy +${n}` }], ['Deflect Arrows', { feat: 'Deflect Arrows' }], ['Formal Training', { feat: 'combat', min: 3 }], ['Greater Rage', { min: 7 }], ['Rage Power'], ['Teamwork'], ['Uncanny Dodge']]);

const DANGERS = ['Charms and compulsions', 'Curses', 'Diseases', 'Fear', 'Poisons', 'Traps', 'Innate magical powers of one creature type'];
const WILL_AGAINST = ['Charm', 'Compulsion', 'Glamer', 'Fear', 'Figment', 'Pattern', 'Phantasm'];
const EVIL_SUBTYPES = ['Asura', 'Daemon', 'Demodand', 'Demon', 'Devil', 'Div', 'Kyton', 'Oni', 'Qlippoth', 'Rakshasa'];
const PRESTIGE_CHOICES = {
  'Loremaster': [{ id: 'secret', re: /^secret$/i, from: SECRETS, fit: secretFits, label: 'Secret' }],
  'Divine Scion': [{ id: 'against', at: 1, names: ['Chaotic', 'Evil', 'Good', 'Lawful'], label: 'Opposition alignment', info: (R, n) => `+1 on caster level checks against spell resistance of these creatures${n >= 7 ? `, and DR ${n >= 10 ? 5 : 2} that only their attacks overcome` : ''}.` },
    { id: 'domain', at: 3, from: () => SCION, label: 'Domain specialization' }, { id: 'domainSkill', at: 3, from: SCION_KNOWLEDGE, hide: () => pickedFor('Divine Scion', 'domain')[0] !== 'Knowledge', under: { id: 'domain' }, label: 'Knowledge skill' }],
  'Horizon Walker': [{ id: 'terrain', re: /^favored terrain$/i, from: () => (CLS('Ranger').terrains || []).map(n => ({ n })), optional: true, label: 'Favored terrain (or raise one you have)', info: () => '+2 on initiative and on Knowledge (geography), Perception, Stealth and Survival there.' },
    { id: 'mastery', re: /^terrain mastery$/i, from: terrainMastery, label: 'Terrain mastery' }, { id: 'dominance', re: /^terrain dominance$/i, from: terrainDominance, label: 'Terrain dominance' }],
  'MathFinder Field Agent': [{ id: 'training', re: /^mathfinder training$/i, from: FIELD_TRAINING, label: 'MathFinder training' },
    { id: 'trainSkill', re: /^mathfinder training$/i, from: agentSkills, hide: s => ((((C.choices || {})[s.cls] || {}).training || {})[s.key] || '') !== 'Skill Specialization', under: { id: 'training' }, label: 'Specialized skill' }],
  'Noble Scion': [{ id: 'studies', re: /^dilettante studies$/i, num: 2, from: DILETTANTE, label: 'Dilettante study' }],
  'Stargazer': [{ id: 'hex', at: [1, 9], from: () => (COPT.get('witch-hexes') || []).filter(r => (r.min || 1) < 10), label: 'Stargazer hex' }, { id: 'arcana', re: /^sidereal arcana$/i, from: ARCANA, label: 'Sidereal arcana' }],
  'Hidden Viking Guard': [{ id: 'dedication', re: /^guard dedication$/i, from: DEDICATIONS, label: 'Guard dedication' }],
  'Hidden Order Knight': [{ id: 'force', at: [3, 6, 9], names: WILL_AGAINST, label: 'Force of will', info: (R, n, v, s) => `+${2 + 2 * [6, 9].filter(l => l > s.k && l <= n).length} on Will saves against ${v ? lc(v) : 'these'} spells.` }],
  'Hidden Golden Legionnaire': [{ id: 'danger', at: [1, 5, 9], names: DANGERS, label: 'Defy danger', info: () => '+2 on saves against it; the same danger picked again adds 2 more.' }],
  'Blackfire Adept': [{ id: 'pact', at: 3, names: EVIL_SUBTYPES, label: 'Blackfire pact', info: () => '+1 profane against these outsiders on saves, caster level checks and Charisma checks.' }],
  'Evangelist': [CLASS_SKILL_PICK(1, 2)], 'Exalted': [CLASS_SKILL_PICK(1, 1, /^Knowledge/)], 'Student of War': [CLASS_SKILL_PICK([1, 3, 5, 7, 9], 1)],
};
