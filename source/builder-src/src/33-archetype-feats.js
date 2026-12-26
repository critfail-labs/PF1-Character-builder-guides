/* ---------- bonus feats an archetype gives as a choice ----------
   ARCH_FEAT_PICKS: archetype (or 'archetype|class') -> [class level, feat, more?], read like PRESTIGE_FEATS (35-prestige-feats.js): the feat is a name, an ALLOW key
   ('combat', 'teamwork'), true (any) or { names, txt }; more: free (prerequisites waived), qual, when. Feats an archetype
   simply gives ("gains Endurance as a bonus feat at 2nd level") are read from its text or stand in ARCH_GIVES (33-archetype-bonuses.js). */
const MANEUVER_FEATS = 'Improved Bull Rush, Improved Dirty Trick, Improved Disarm, Improved Grapple, Improved Trip', URBAN_LATE = 'Combat Patrol, Combat Reflexes, Disarming Strike, Greater Bull Rush, Greater Dirty Trick, Greater Disarm, Greater Grapple, Greater Trip, Lunge';
const ANNIHILATOR = 'Deadly Aim, Double Slice, Point-Blank Shot, Power Attack, Precise Shot, Rapid Shot, Two-Weapon Fighting, Weapon Finesse, Weapon Focus';
const everyN = (from, by, to = 20) => { const l = []; for (let k = from; k <= to; k += by) l.push(k); return l; };
const namedFeats = (names, txt) => ({ names: names.split(', '), txt });
ALLOW.trick = { txt: 'trick feat', ok: f => (f.ft || []).includes('Trick') };
ALLOW.endurance = { txt: 'Endurance, Great Fortitude, Improved Great Fortitude or a feat that needs Endurance', ok: f => ['Endurance', 'Great Fortitude', 'Improved Great Fortitude'].includes(f.n) || ((f.req || {}).feats || []).includes('Endurance') };
ALLOW.styleChain = { txt: 'style feat or a feat that needs one', ok: f => (f.ft || []).includes('Style') || STYLE_CHAIN.test(f.n) };
const LOYALIST = { 'Hidden Name 574': 'Sure Grasp', 'Hidden Name 521': 'Skill Focus (Appraise)', 'Hidden Name 518': 'Sea Legs', 'Hidden Name 507': 'Endurance', 'Hidden Bear House': 'Call Truce', 'Hidden Name 377': 'Skill Focus (Knowledge [history])', 'Hidden Name 267': 'Persuasive' };
const ARCH_FEAT_PICKS = {
  'Blood Conduit': [[1, namedFeats('Improved Bull Rush, Improved Grapple, Improved Reposition, Improved Trip, Improved Unarmed Strike', 'contact specialist feat'), { free: true }]],
  'Bloody-Knuckled Rowdy': [[2, 'styleChain']], 'Id Rager': [[4, namedFeats('Great Fortitude, Iron Will, Lightning Reflexes', 'Great Fortitude, Iron Will or Lightning Reflexes'), { free: true }], [12, 'Skill Focus']],
  'Hinyasi': [[1, namedFeats('Catch Off-Guard, Throw Anything', 'Catch Off-Guard or Throw Anything'), { free: true }]],
  'Flood Flourisher': [[3, namedFeats('Athletic, Stealthy', 'Athletic or Stealthy'), { free: true }]], 'Forester': [2, 7, 13, 19].map(l => [l, 'combat']),
  'Urban Hunter': everyN(6, 3).map(l => [l, namedFeats(l >= 12 ? `${MANEUVER_FEATS}, ${URBAN_LATE}` : MANEUVER_FEATS, 'captor feat'), { free: true }]),
  'Majordomo': everyN(1, 3).map(l => [l, 'teamwork']), 'Psychokineticist': [[1, 'Psychic Sensitivity']], 'Harrowed Society Student': [[1, 'Psychic Sensitivity']],
  'Elemental Annihilator': [2, 8, 10, 14, 18].map(l => [l, namedFeats([ANNIHILATOR, l >= 8 && 'Improved Two-Weapon Fighting, Weapon Specialization', l >= 10 && 'Greater Weapon Focus, Improved Critical, Improved Precise Shot, Two-Weapon Rend'].filter(Boolean).join(', '), 'annihilator bonus feat'), { free: true }]),
  'Vexing Trickster': [3, 10].map(l => [l, 'trick']), 'Battle Host': [4, 8, 12, 16].map(l => [l, 'combat']), 'Psychodermist': [[1, 'Harvest Parts']],
  'Visionary': [[4, "Diviner's Delving"]], 'Name-Keeper': [[12, 'Skill Focus'], [20, 'Skill Focus']],
  'Hidden Orc Hold War Drummer': [[6, namedFeats('Improved Critical (club), Improved Critical (greatclub)', 'Improved Critical (club or greatclub)'), { free: true }]], 'Boaster': [[6, true]], 'Undying Word': everyN(1, 6).map(l => [l, 'endurance']),
  'Covenbane': [[11, 'Blind-Fight']], 'Vanguard': [[2, 'teamwork']], 'Velvet Blade': [[7, 'Betrayer']], 'Toxic Sniper': [[1, 'Gunsmithing']],
  'Phantom Blade': everyN(3, 5).map(l => [l, 'combat', { qual: k => ({ fighter: k + levelsIn('Fighter'), bab: k }) }]),
  'Guiding Blade': [1, ...everyN(4, 4)].map(l => [l, 'teamwork']), 'Musketeer|swashbuckler': [[1, 'Rapid Reload (musket)'], [1, 'Gunsmithing']],
  'Agathiel': [[2, 'Aspect of the Beast']], 'Ferocious Hunter': [[1, 'Pass for Human']], 'Dragonscale Loyalist': [[5, () => { const h = pickedFor('Vigilante', 'house')[0]; return LOYALIST[h] || namedFeats(Object.values(LOYALIST).join(', '), "feat of the great house you pick"); }, { free: true }]],
  'Style Shifter': [1, 5, 10, 15, 20].map(l => [l, 'style', { free: true }]),
  'Divine Commander': [3, 12].map(l => [l, 'teamwork']), 'Hidden Imperial Province Arsenal Chaplain': [[7, 'Quicken Blessing']], 'Sacred Fist': [[6, 'style']],
};
const archPickRows = a => ARCH_FEAT_PICKS[`${a.n}|${lc(a.cls)}`] || ARCH_FEAT_PICKS[a.n] || [];
/** The feat slots an archetype record gives at class level n of class cls. */
const archetypePickSlots = (a, cls, n) => archPickRows(a).flatMap(([at, f, more = {}], i) => n < at || (more.when && !more.when()) ? [] : [Object.assign({ key: `ap${lc(a.n).replace(/\W+/g, '')}${i}`, lvl: charLevelOf(cls, at), why: `${a.n} ${at}`, arch: a.n, cls, clsLvl: at },
  featOfPick(typeof f === 'function' ? f() : f), more.free && { noPrereq: 'Prerequisites waived' }, more.qual && { qual: more.qual(at) })]);
