/* ---------- which feats a class's bonus feats may be ----------
   The class table only says "bonus feat"; the class text says which feats. One row per class, read by genericRules
   (12-classes.js) for each slot:
     types   feat types that fit ('Combat', 'Grit'...)          list    [[class level, names]]: the named feats, by the level that adds them
     from    'bloodline': the list in the picked bloodline       waive   true: the feats' prerequisites are not needed
     also    { test: name => bool }: more feats that fit
     arch    { archetype: what it changes }: add (more names), only (these names instead), then (types that open once all of those are held), types (more types), onlyTypes, at (extra
             slots at these class levels), match (a pattern for feat names, by class level), drop (names taken off the list), first
             ([class level, names, true: prerequisites waived]: that one bonus feat), needs (also every feat with this feat among its requirements),
             waive (as above), noBase (the class's own bonus feats are gone), swap ([class levels, ALLOW key]: those bonus feats are of this kind instead) */
const MANEUVER_KINDS = ['Bull Rush', 'Dirty Trick', 'Disarm', 'Drag', 'Grapple', 'Overrun', 'Reposition', 'Steal', 'Sunder', 'Trip'];
const MONK_FEATS = [[1, 'Catch Off-Guard, Combat Reflexes, Deflect Arrows, Dodge, Improved Grapple, Scorpion Style, Throw Anything'],
  [6, "Gorgon's Fist, Improved Bull Rush, Improved Disarm, Improved Feint, Improved Trip, Mobility"], [10, "Improved Critical, Medusa's Wrath, Snatch Arrows, Spring Attack"]];
const MONK_BONUS = { list: MONK_FEATS, waive: true, arch: {
  'Far Strike Monk': { add: [[1, 'Far Shot, Point-Blank Shot, Precise Shot']], types: ['Targeting'] },
  'Brazen Disciple': { noBase: true, at: [2, 10, 14, 18], only: [[1, 'Catch Off-Guard, Combat Reflexes, Deceitful, Dodge, Elemental Fist, Improved Initiative'], [6, 'Efreeti Style, Improved Dirty Trick, Improved Disarm, Improved Steal, Improved Trip, Mobility'], [10, 'Efreeti Stance, Efreeti Touch, Improved Critical, Spring Attack']] },
  'Hellcat': { only: [[1, 'Aspect of the Beast, Blind-Fight, Combat Reflexes, Dodge, Diehard, Improved Grapple, Power Attack']] },
  'Ironskin Monk': { add: [[1, 'Power Attack']], drop: 'Dodge, Mobility, Spring Attack' },
  'Lifting Hand': { add: [[1, 'Whirling Hold']] },
  'Maneuver Master': { match: k => new RegExp(`^((Improved${k >= 6 ? '|Greater' : ''}) (${MANEUVER_KINDS.join('|')})${k >= 10 ? '|\\w+ing Strike' : ''})$`, 'i') },
  'Martial Artist': { at: [12] },
  'Master of Many Styles': { only: [[1, 'Elemental Fist']], types: ['Style'], match: k => k >= 6 ? STYLE_CHAIN : null },
  'Monk of the Empty Hand': { add: [[6, 'Improved Dirty Trick, Improved Steal, Improvised Weapon Mastery']] },
  'Monk of the Seven Forms': { add: [[1, 'Nimble Moves'], [6, 'Acrobatic Steps, Wind Stance'], [10, 'Lightning Stance']] },
  'Scaled Fist': { add: [[1, 'Dragon Style, Intimidating Prowess']] },
  'Sohei': { add: [[1, 'Mounted Combat, Ride-By Attack, Spirited Charge, Trample, Unseat, Mounted Archery, Mounted Shield, Mounted Skirmisher, Trick Riding']] },
  'Student of Stone': { add: [[6, 'Elemental Fist'], [10, 'Shaitan Style'], [14, 'Shaitan Skin'], [18, 'Shaitan Earthblast']] },
  'Tetori': { noBase: true }, // its feats: 33-archetype-feats2.js
  'Wildcat': { add: [[6, 'Improved Dirty Trick, Improved Reposition, Improved Steal'], [10, 'Quick Dirty Trick, Quick Reposition, Quick Steal']] },
  'Zen Archer': { only: [[1, 'Combat Reflexes, Deflect Arrows, Dodge, Far Shot, Point-Blank Shot, Precise Shot, Rapid Shot'], [6, "Focused Shot, Improved Precise Shot, Manyshot, Mobility, Parting Shot"], [10, 'Improved Critical, Pinpoint Targeting, Shot on the Run, Snatch Arrows']] },
} };
const CLASS_BONUS_FEATS = {
  'Fighter': { types: ['Combat'], arch: { // slots: CLASS_RULES.Fighter (63-martial.js)
    'Airborne Ambusher': { add: [[2, 'Flyby Attack, Hover']] }, 'Armiger': { match: () => /Hidden Order Knight/ }, 'Hidden Merchant Land Hidden Rebel Hero': { types: ['Teamwork'], add: [[1, 'Iron Will, Improved Iron Will']] }, 'Gladiator': { types: ['Performance'] },
    'Siegebreaker': { first: [4, 'Disruptive, Step Up', true] }, 'Swarm Fighter': { swap: [[2, 6, 10, 14, 18], 'teamwork'] }, 'Tactician': { types: ['Teamwork'], add: [[1, 'Skill Focus']] }, 'Venomblade': { first: [1, 'Spit Venom'] } } },
  'Monk': MONK_BONUS, 'Monk (Unchained)': MONK_BONUS,
  'Swashbuckler': { types: ['Combat'], arch: { 'Dashing Thief': { noBase: true }, 'Azatariel': { noBase: true }, 'Daring Infiltrator': { add: [[1, 'Alertness, Antagonize, Cosmopolitan, Deceitful, Deft Hands, Disarming Threat Deed, Persuasive, Prodigy, Skill Focus']] } } },
  'Cavalier': { types: ['Combat'], arch: { 'Emissary': { add: [[1, 'Endurance, Fleet, Run']] }, 'Gendarme': { only: [[1, 'Improved Bull Rush, Mounted Combat, Power Attack, Ride-By Attack, Spirited Charge, Spring Attack, Unseat']], then: ['Combat'], at: [1, 5, 8, 11, 14, 17, 20], noBase: true }, 'Hidden Scarred Desert Drifter': { types: ['Grit'] } } },
  'Samurai': { types: ['Combat'], arch: { 'Warrior Poet': { noBase: true } } },
  'Gunslinger': { types: ['Combat', 'Grit'], arch: { 'Buccaneer': { add: [[1, 'Expert Driver, Master Siege Engineer, Siege Engineer, Siege Gunner, Skilled Driver']] }, 'Siege Gunner': { noBase: true, at: [12, 16, 20] }, 'Techslinger': { add: [[1, 'Technologist']] } } },
  'Magus': { types: ['Combat', 'Item Creation', 'Metamagic'], arch: { 'Iron-Ring Striker': { first: [5, 'Improved Bull Rush, Improved Disarm, Improved Sunder, Improved Trip', true] } } },
  'Warpriest': { types: ['Combat'], arch: { 'Disenchanter': { waive: true, only: [[1, 'Great Fortitude, Improved Counterspell, Iron Will, Lightning Reflexes, Skill Focus (Spellcraft), Spell Focus (abjuration)'], [6, 'Dispel Synergy, Improved Great Fortitude, Improved Iron Will, Improved Lightning Reflexes'], [12, 'Destructive Dispel, Dispelling Critical, Parry Spell, Ray Shield']] }, 'Forgepriest': { types: ['Item Creation'] } } },
  'Brawler': { types: ['Combat'], arch: { 'Constructed Pugilist': { add: [[1, 'Craft Magic Arms and Armor, Master Craftsman, Skill Focus']] } } },
  'Bloodrager': { from: 'bloodline', arch: {
    'Blood Conduit': { add: [[1, 'Improved Bull Rush, Improved Grapple, Improved Reposition, Improved Trip, Improved Unarmed Strike']] },
    'Enlightened Bloodrager': { add: [[1, 'Expanded Arcana, Nameless One']], needs: 'Nameless One' }, 'Metamagic Rager': { types: ['Metamagic'] },
    'Id Rager': { only: [[1, 'Combat Casting, Empath, Extra Rage, Intuitive Spell, Logical Spell, Psychic Combatant, Psychic Defender, Psychic Healing, Psychic Maestro, Psychic Virtuoso, Raging Concentration, Spell Focus, Spell Penetration']] } } },
};
// feats further along a style ("Crane Wing" needs Crane Style): a master of many styles may take them from 6th level
const STYLE_CHAIN = { test: n => { const f = findFeat(n); return !!f && ((f.req || {}).feats || []).some(x => (((findFeat(x) || {}).ft) || []).includes('Style')); } };
const listedAt = (rows, k) => rows.filter(([at]) => k >= at).flatMap(([, l]) => l.split(', '));
/** The feats named in the bloodrager bloodline picked ("Bonus Feats: Cleave, Great Fortitude, ..."), [] before one is. */
function bloodlineFeats() {
  const m = choicesHeld('Bloodrager', 1).filter(r => r.grp === 'bloodrager-bloodlines').map(r => /Bonus Feats?:\s*([^\n]+)/.exec(r.text || '')).filter(Boolean);
  return m.flatMap(x => x[1].replace(/\*/g, '').split(/\.(?: |$)/)[0].split(/,\s*(?:and )?(?![^(]*\))/)).map(n => n.trim().replace(/’/g, "'").replace(/^Greater Fortitude$/, 'Great Fortitude')).filter(Boolean); // the medusa bloodline's text says "Greater"
}
/** What fits one bonus feat of a class at class level k: { allow, noPrereq? } ({} = any feat). */
function classBonusFeat(cls, k) {
  const r = CLASS_BONUS_FEATS[cls]; if (!r) return {};
  const arch = Object.entries(r.arch || {}).filter(([a]) => hasArch(a)).map(([, x]) => x), only = arch.filter(x => x.only), waive = r.waive || arch.some(x => x.waive) ? { noPrereq: 'Prerequisites waived (class bonus feat)' } : {};
  const first = arch.find(x => x.first && x.first[0] === k); if (first) return { allow: ALLOW.list(first.first[1].split(', '), first.first[1].replace(', ', ' or ')), ...(first.first[2] ? { noPrereq: 'Prerequisites waived' } : {}) };
  const swap = arch.find(x => x.swap && x.swap[0].includes(k)); if (swap) return { allow: ALLOW[swap.swap[1]] };
  const drop = arch.flatMap(x => (x.drop || '').split(', '));
  const names = [...(only.length ? only.flatMap(x => listedAt(x.only, k)) : [...listedAt(r.list || [], k), ...(r.from ? bloodlineFeats() : [])]), ...arch.flatMap(x => listedAt(x.add || [], k))].filter(n => !drop.includes(n)).map(n => eitrOn() && EITR_REMOVED.get(lc(n)) || n); // Improved Bull Rush on a list is Powerful Maneuvers under EitR
  const then = arch.flatMap(x => x.then || []), listDone = f => (f.ft || []).some(t => then.includes(t)) && names.every(n => hasFeat(n)); // a gendarme with the whole list picks among combat feats
  const types = [...(only.length ? [] : r.types || []), ...arch.flatMap(x => x.types || [])], match = [r.also, ...arch.map(x => x.match && x.match(k))].filter(Boolean), needs = arch.map(x => x.needs).filter(Boolean);
  if (r.from && !names.length && !types.length) return {}; // no bloodline picked yet
  const byName = ALLOW.list(names, names.length > 8 || types.length ? '' : names.join(', '));
  const txt = [types.map(lc).join(', '), names.length ? (types.length ? 'or a listed feat' : `${lc(cls)} bonus feat list`) : 'feat'].filter(Boolean).join(' ');
  return { allow: { txt, names: byName.names, ok: (f, name) => byName.ok(f, name) || (f.ft || []).some(t => types.includes(t)) || listDone(f) || match.some(m => m.test(f.n)) || needs.some(n => ((f.req || {}).feats || []).includes(n)) }, ...waive };
}
const noBaseBonusFeats = cls => Object.entries((CLASS_BONUS_FEATS[cls] || {}).arch || {}).some(([a, x]) => x.noBase && hasArch(a));
/** More bonus feats at class levels where only an archetype gives one. */
const archetypeBonusLevels = (cls, n) => Object.entries((CLASS_BONUS_FEATS[cls] || {}).arch || {}).filter(([a, x]) => x.at && hasArch(a)).flatMap(([a, x]) => x.at.filter(k => k <= n).map(k => ({ a, k })));
/** Feats the class itself gives ("gains Scribe Scroll as a bonus feat"), each in a filled slot of its own. */
function classGivenFeats(cls, n, had) {
  if (D.classes[cls].kind === 'prestige') return [];
  return (D.classes[cls].grants_feats || []).filter(g => n >= g.from && !had.some(h => lc(h) === lc(g.feat)) && !(g.feature && replacedBy(g.feature, cls)) && !replacedBy(g.feat, cls))
    .map(g => ({ key: `gv${cls.replace(/\W/g, '')}_${g.feat.replace(/\W/g, '')}`, lvl: charLevelOf(cls, g.from), why: `${cls} ${g.from}`, fixed: g.feat }));
}
