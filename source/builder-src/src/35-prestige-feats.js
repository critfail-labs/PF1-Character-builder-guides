/* ---------- bonus feats of prestige classes ----------
   PRESTIGE_FEATS: [class level, feat, more?] for feats the class text gives where the table has no "bonus feat". The feat is a
   name, an ALLOW key ('combat', 'teamwork'), true (any) or { names, txt } (pick one), as in 66-option-effects.js. more:
     free  true: prerequisites are waived        qual  class level => what counts for prerequisites ({ fighter: n })
     when  () => false hides it
   PRESTIGE_BONUS_FEATS: which feats fit where the table does say "bonus feat" (rows as CLASS_BONUS_FEATS, 35-class-bonus-feats.js). */
const PICK_FEAT = (names, txt) => ({ names: names.split(', '), txt });
const GARDENER = [[4, 'Enforcer, Gang Up, Sidestep, Vital Strike'], [8, 'Enforcer, Gang Up, Sidestep, Vital Strike, Dastardly Finish, Deadly Finish']].map(([l, n]) => [l, PICK_FEAT(n, 'execution feat')]);
const FEINTING = PICK_FEAT('Disengaging Feint, Disengaging Flourish, Feint Partner, Greater Feint, Improved Feint Partner, Passing Trick, Skill Focus (Bluff), Twinned Feint, Wave Strike', 'feinting feat');
const AEGIS = PICK_FEAT('Bashing Finish, Covering Defense, Greater Shield Focus, Greater Shield Specialization, Improved Shield Bash, Missile Shield, Ray Shield, Saving Shield, Shield Focus, Shield Master, Shield Slam, Shield Specialization', 'aegis feat');
const SURVIVOR = PICK_FEAT('Great Fortitude, Improved Great Fortitude, Improved Iron Will, Improved Lightning Reflexes, Iron Will, Lightning Reflexes', 'born survivor feat');
// Noble Scion: one list per region (all picks from the same one), and the general list for everyone
const SCION_REGIONS = { 'Hidden Divided Kingdom': 'Exotic Weapon Proficiency (Hidden Dueling School dueling sword), Flanking Foil, Step Up, Weapon Focus (Hidden Dueling School dueling sword)', 'Hidden Devil Empire': 'Careful Speaker, Enforcer, Intimidating Prowess, Skill Focus (Knowledge [planes])', 'Hidden Island of Monks': 'Improved Unarmed Strike, Skill Focus (Perform [dance]), Voice of the Sibyl, Weapon Focus (unarmed strike)',
  'Hidden Elf Kingdom': 'Agile Maneuvers, Breadth of Experience, Skill Focus (Knowledge [nature]), Weapon Focus (longbow)', 'Hidden Shadow Nation': 'Blind-Fight, Diehard, Shadow Strike, Stealthy', 'Hidden Pharaoh Land': 'Exotic Weapon Proficiency (khopesh), Self-Sufficient, Skill Focus (Knowledge [history]), Weapon Focus (khopesh)', 'Hidden Desert Satrapy': 'Animal Affinity, Quick Draw, Skill Focus (Appraise), Weapon Focus (scimitar)',
  'Hidden River Lands': 'Improved Dirty Trick, Improved Steal, Ironguts, Skill Focus (Knowledge [local])', 'Hidden Old Empire': 'Dazzling Display, Exotic Weapon Proficiency (falcata), Skill Focus (Bluff), Weapon Focus (falcata)', 'Hidden Gothic Kingdom': 'Combat Reflexes, Focused Discipline, Skill Focus (Knowledge [nobility]), Stoic' };
const SCION_GENERAL = 'Acrobatic, Additional Traits, Alertness, Antagonize, Athletic, Cosmopolitan, Deceitful, Deft Hands, Fleet, Improved Initiative, Persuasive, Prodigy, Rhetorical Flourish, Run, Scholar';
const scionFeats = () => { const r = SCION_REGIONS[pickedFor('Noble Scion', 'region')[0]]; return PICK_FEAT([SCION_GENERAL, ...(r ? [r] : Object.values(SCION_REGIONS))].join(', '), 'regional expertise feat'); };
const knightLevels = k => ({ fighter: k + levelsIn('Fighter') }); // class levels count as fighter levels
const featTaken = n => [...Object.values(C.feats || {}), ...(C.bonusFeats || []).map(f => f.n)].includes(n); // read from the character: a slot must not ask for the slots
const PRESTIGE_FEATS = {
  'Hidden Dueling School Swordlord': [[1, 'Quick Draw']], 'Blackfire Adept': [[1, 'Sacred Summons']], 'Brother of the Seal': [[4, 'Awesome Blow']], 'Crimson Templar': [[1, 'Deific Obedience']], 'Hidden Sun Goddess Dissident': [[1, 'Eschew Materials']],
  'Death Slayer': [[1, 'Channel Smite']], 'Devoted Muse': [3, 6, 9].map(l => [l, FEINTING]), 'Diabolist': [[3, 'Augment Summoning']], 'Duelist': [[4, 'Combat Reflexes'], [9, 'Deflect Arrows']],
  'Esoteric Knight': [1, 3, 5, 7, 9].map(l => [l, 'combat', { qual: knightLevels }]), 'Hidden Golden Legionnaire': [[2, 'Stand Still'], [4, 'Bodyguard'], [6, "In Harm's Way"], [8, 'Swift Aid']],
  'Gray Corsair': [2, 4, 6, 8, 10].map(l => [l, 'combat', { when: () => /^(Fighter|Gunslinger|Swashbuckler)$/.test(pickedFor('Gray Corsair', 'focus')[0] || '') }]),
  'Hidden Revolution Executioner': [4, 6, 8, 10].map(l => [l, GARDENER[l >= 8 ? 1 : 0][1], { free: true }]), 'Hidden Order Knight Signifer': [[2, 'Arcane Armor Mastery', { when: () => featTaken('Arcane Armor Training') }]], 'Heritor Knight': [[6, 'Vital Strike'], [6, 'Improved Vital Strike']],
  'Holy Vindicator': [[5, 'Channel Smite']], 'Knight of Hidden Watch': [3, 6, 9].map(l => [l, AEGIS, { qual: knightLevels }]), 'Hidden Lantern Bearer': [[3, PICK_FEAT('Eagle Eyes, Elven Accuracy, Sharp Senses', 'Eagle Eyes, Elven Accuracy or Sharp Senses'), { free: true }]],
  'Living Monolith': [[1, 'Toughness', { when: () => pickedFor('Living Monolith', 'stone')[0] !== 'Ib stone' }]], 'Mammoth Rider': [[2, SURVIVOR], [6, SURVIVOR]], 'Mortal Usher': [[1, 'Vital Strike']],
  'Noble Scion': [[2, 'Leadership'], ...[4, 6, 8].map(l => [l, scionFeats, { free: true }])], 'Pain Taster': [[1, 'Weapon Focus (whip)']], 'Pit Fighter': [[3, 'Improved Dirty Trick'], [6, 'Quick Dirty Trick'], [9, 'Greater Dirty Trick']],
  'Hidden Mantis Order Assassin': [[1, 'Weapon Specialization (sawtooth sabre)'], [5, 'Greater Weapon Focus (sawtooth sabre)'], [7, 'Greater Weapon Specialization (sawtooth sabre)']], 'Sanguine Angel': [[5, 'Alertness'], [9, 'Diehard']], 'Sentinel': [[8, 'Leadership']],
  'Sphere Singer': [[1, 'Starry Grace'], [4, 'Lucid Dreamer']], 'Hidden Republic Agent': [[3, 'Learn Ranger Trap']], 'Student of War': [2, 5, 8].map(l => [l, 'combat']), 'Tattooed Mystic': [[3, 'Inscribe Magical Tattoo']],
  'Twilight Talon': [[5, 'Critical Focus'], [9, 'Staggering Critical']], 'Umbral Court Agent': [[1, 'Tenebrous Spell']],
};
/** The feat slots PRESTIGE_FEATS gives at class level n. */
const prestigeFeatSlots = (cls, n) => (PRESTIGE_FEATS[cls] || []).map(([at, f, more = {}], i) => n < at || (more.when && !more.when()) ? null : Object.assign({ key: `pf${cls.replace(/\W/g, '')}${i}`, lvl: charLevelOf(cls, at), why: `${cls} ${at}` },
  featOfPick(typeof f === 'function' ? f() : f), more.free && { noPrereq: 'Prerequisites waived' }, more.qual && { qual: more.qual(at) })).filter(Boolean);

const HOUSE_FEATS = [[1, 'Unblinking Flame Feint, Unfolding Wind Strike, Untwisting Iron Strength'], [7, 'Unblinking Flame Fist, Unfolding Wind Rush, Untwisting Iron Skin']];
const otherBonusFeats = cls => ({ test: n => { const f = findFeat(n); return heldClasses().some(([c]) => c !== cls && CLASS_BONUS_FEATS[c] && ((classBonusFeat(c, levelsIn(c) + levelsIn(cls)).allow || { ok: () => false }).ok(f))) || (levelsIn('Fighter') > 0 && (f.ft || []).includes('Combat')); } });
Object.assign(CLASS_BONUS_FEATS, {
  'Hidden Name 195 Warden': { list: [[1, 'Broken Wing Gambit, Combat Expertise, Combat Patrol, Delayed Spell, Greater Dirty Trick, Improved Dirty Trick, Learn Ranger Trap, Overwatch Style, Overwatch Tactician, Overwatch Vortex, Paired Opportunists, Quick Trapper, Shot on the Run, Silent Spell, Spring Attack, Still Spell, Target of Opportunity, Weapon Trick, Whirlwind Attack']] },
  'Crimson Templar': { types: ['Combat'] }, 'Sentinel': { types: ['Combat'] },
  'Death Slayer': { list: [[1, 'Extra Channel, Greater Channel Smite, Guided Hand, Improved Channel, Life Lure, Quick Channel, Shatter Control, Thanatopic Spell, Threnodic Spell']] },
  'Dragon Disciple': { list: [[1, 'Blind-Fight, Great Fortitude, Improved Initiative, Power Attack, Quicken Spell, Skill Focus (Fly), Skill Focus (Knowledge [arcana]), Toughness']] },
  'Hinterlander': { waive: true, list: [[1, "Hidden Hunt God's Blessing, Far Shot, Focused Shot, Point-Blank Shot, Rapid Shot"], [3, 'Improved Precise Shot, Parting Shot, Point-Blank Master, Manyshot'], [5, 'Pinpoint Targeting, Shot on the Run']] },
  'Liberator': { list: [[1, 'Blind-Fight, Iron Will, Skill Focus']] }, 'MathFinder Field Agent': { list: [[1, 'Skill Focus']], types: ['Teamwork'] },
  'Soul Warden': { list: [[1, 'Channel Smite, Ectoplasmic Spell, Greater Channel Smite, Quick Channel, Threnodic Spell, Turn Undead, Undead Master']] },
  'Student of Perfection': { waive: true, list: HOUSE_FEATS, also: otherBonusFeats('Student of Perfection') }, // or a bonus feat of an earlier class
});
