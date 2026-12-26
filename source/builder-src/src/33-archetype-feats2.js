/* ---------- bonus feats archetypes of the core, base and alternate classes give ----------
   More rows for ARCH_FEAT_PICKS (33-archetype-feats.js has the format): [class level, feat or list, more?]. "Even if she does
   not meet the prerequisites" is { free: true }; a class level that counts as fighter level or base attack for them is qual.
   Bonus feats that change what a class's own bonus feat slots accept are in CLASS_BONUS_FEATS (35-class-bonus-feats.js). */
const NO_REQ = { free: true }, AS_FIGHTER = { qual: k => ({ fighter: k + levelsIn('Fighter') }) };
const featAt = (levels, f, more) => levels.map(l => [l, f, more]); // the same choice at each of these class levels
ALLOW.combatOrGrit = { txt: 'combat or grit feat', ok: f => (f.ft || []).some(t => t === 'Combat' || t === 'Grit') };
ALLOW.combatTeamwork = { txt: 'teamwork feat that is also a combat feat', ok: f => ALLOW.teamwork.ok(f) && ALLOW.combat.ok(f) };
ALLOW.combatOrFocus = { txt: 'combat feat or Skill Focus', ok: f => ALLOW.combat.ok(f) || /^Skill Focus\b/.test(f.n) };
ALLOW.armorShield = { txt: 'combat feat for armor or a shield', ok: f => ALLOW.combat.ok(f) && (/armou?r|shield/i.test(f.n) || (f.ft || []).some(t => /^(Armor|Shield) (Mastery|Style)$/.test(t))) };
ALLOW.itemCreation = { txt: 'item creation feat', ok: f => (f.ft || []).includes('Item Creation') };
ALLOW.craftOrMeta = { txt: 'item creation or metamagic feat', ok: f => (f.ft || []).some(t => t === 'Item Creation' || t === 'Metamagic') };
/** A new ALLOW key: named feats, or any teamwork feat. */
const teamworkOr = (key, names, txt) => { const l = ALLOW.list(names.split(', ')); ALLOW[key] = { txt, ok: f => l.ok(f) || ALLOW.teamwork.ok(f) }; };
teamworkOr('hidden crusader land', 'Alignment Channel, Greater Spell Penetration, Leadership, Spell Penetration', 'teamwork or Hidden Crusader Land priest feat');
teamworkOr('warden', 'Alertness, Endurance, Great Fortitude, Improved Great Fortitude, Leadership, Self-Sufficient, Skill Focus (Survival), Toughness', 'teamwork or arcane warden feat');
const CRUSADER_FEATS = [[1, ['Armor Proficiency, Heavy', 'Improved Shield Bash', 'Martial Weapon Proficiency', 'Saving Shield', 'Shield Focus', 'Tower Shield Proficiency', 'Weapon Focus']],
  [10, ['Exotic Weapon Proficiency', 'Greater Shield Focus', 'Greater Weapon Focus', 'Improved Critical', 'Shield Slam', 'Shield Specialization', 'Weapon Specialization']], [20, ['Greater Shield Specialization', 'Greater Weapon Specialization']]];
const MANEUVER_LISTS = Object.fromEntries(['Improved', 'Greater'].map(w => [w, ['Bull Rush', 'Dirty Trick', 'Disarm', 'Drag', 'Feint', 'Grapple', 'Overrun', 'Reposition', 'Steal', 'Sunder', 'Trip'].map(k => `${w} ${k}`)]));
const STRIKE_FEATS = ['Bull Rush Strike', 'Disarming Strike', 'Repositioning Strike', 'Sundering Strike', 'Tripping Strike'];
const oneOf = (names, txt) => ({ names, txt });
// the totem shamans of the druid: one of these at 9th level and every four levels after
const SHAMAN_FEATS = {
  Ape: 'Diehard, Endurance, Great Fortitude, Improved Bull Rush, Toughness', Bat: 'Acrobatic, Agile Maneuvers, Improved Initiative, Lightning Reflexes, Skill Focus (Perception)',
  Bear: 'Diehard, Endurance, Great Fortitude, Improved Great Fortitude, Toughness', Boar: 'Bleeding Critical, Blind-Fight, Diehard, Improved Overrun',
  Dragon: 'Combat Casting, Dazzling Display, Magical Aptitude, Skill Focus (Knowledge [arcana]), Spell Penetration', Eagle: 'Flyby Attack, Improved Lightning Reflexes, Lightning Reflexes, Skill Focus (Perception), Wind Stance',
  Lion: 'Dodge, Lunge, Improved Iron Will, Iron Will, Skill Focus (Acrobatics)', Saurian: 'Improved Overrun, Nimble Moves, Power Attack, Skill Focus (Intimidate), Vital Strike',
  Serpent: 'Combat Expertise, Improved Feint, Skill Focus (Bluff), Stealthy, Strike Back', Shark: 'Bleeding Critical, Improved Initiative, Lightning Reflexes, Self-Sufficient, Skill Focus (Swim)',
  Wolf: 'Greater Trip, Improved Trip, Mobility, Skill Focus (Stealth), Spring Attack',
};
Object.assign(ARCH_FEAT_PICKS, Object.fromEntries(Object.entries(SHAMAN_FEATS).map(([n, l]) => [`${n} Shaman`, featAt([9, 13, 17], namedFeats(l, `${lc(n)} shaman feat`))])), {
  // antipaladin, barbarian, bard
  'Insinuator': featAt([4, ...everyN(7, 3)], 'combatOrFocus'), 'Iron Tyrant': featAt(everyN(3, 3), 'armorShield'), 'Pack Rager': featAt(everyN(2, 4), 'combatTeamwork'),
  'Arcane Duelist': [[2, 'Combat Casting', NO_REQ], [6, 'Disruptive', NO_REQ], [10, 'Spellbreaker', NO_REQ], [14, 'Penetrating Strike', NO_REQ], [18, 'Greater Penetrating Strike', NO_REQ]],
  'Dwarven Scholar': featAt(everyN(2, 4), 'combat', { qual: k => ({ bab: k }) }), 'Hoaxer': featAt(everyN(5, 6), 'itemCreation'), 'Phrenologist': [[1, 'Psychic Sensitivity'], [10, namedFeats('Psychic Maestro, Psychic Virtuoso', 'Psychic Maestro or Psychic Virtuoso')]],
  'Hidden Bandit Kingdom: Academy of Grand Arts': featAt([2, ...everyN(8, 6)], 'Extra Performance'),
  // cavalier, samurai
  'Emissary': [[9, 'Trick Riding'], [14, 'Mounted Skirmisher']], 'Honor Guard': [[3, 'Bodyguard']], 'Musketeer|cavalier': [[4, namedFeats('Rapid Reload (musket), Rapid Reload (pistol)', 'Rapid Reload (musket or pistol)')]],
  'Hidden Name 164 Outrider': [[1, oneOf(MANEUVER_LISTS.Improved, 'improved combat maneuver feat')], [9, oneOf([...MANEUVER_LISTS.Improved, ...MANEUVER_LISTS.Greater], 'improved or greater combat maneuver feat')], [17, oneOf([...MANEUVER_LISTS.Improved, ...MANEUVER_LISTS.Greater, ...STRIKE_FEATS], 'improved, greater or strike combat maneuver feat')]],
  "First Mother's Fang": [[2, 'combat'], [8, 'combat'], [15, 'combat']], 'Huntmaster': [[12, 'Following Step'], [18, 'Step Up and Strike']],
  'Warrior Poet': [[1, 'Weapon Finesse'], [18, 'Greater Spring Attack']], 'Yojimbo': [[4, 'Bodyguard']], 'Yojimbo|legendary samurai': [],
  // cleric, inquisitor, paladin
  'Crusader': [1, 5, 10, 15, 20].map(l => [l, oneOf(CRUSADER_FEATS.filter(([at]) => at <= l).flatMap(([, n]) => n), 'crusader bonus feat'), NO_REQ]), 'Divine Paragon': [[1, 'Deific Obedience']],
  'Hidden Crusader Land Priest': featAt([4, 8], 'hidden crusader land'),
  'Undead Lord': [[10, namedFeats('Channel Smite, Extra Channel, Improved Channel, Quick Channel, Skeleton Summoner, Undead Master', 'undead lord feat')]],
  'Cloaked Wolf': featAt(everyN(6, 3), namedFeats('Alertness, Catch Off-Guard, Deceitful, Deft Hands, Dodge, Improved Initiative, Improved Unarmed Strike, Improvised Weapon Mastery, Lookout, Mobility, Spring Attack, Stunning Fist, Throw Anything', 'cloaked wolf feat')),
  'Tactical Leader': featAt([3, 9, 18], 'teamwork'), 'Holy Tactician': featAt(everyN(3, 4, 19), 'teamwork'), 'Holy Guide': [[6, 'teamwork']],
  'Divine Guardian': featAt([7, 10, 13], namedFeats('Diehard, Endurance, Greater Shield Focus, Greater Shield Specialization, Heroic Defiance, Heroic Recovery, Missile Shield, Ray Shield, Saving Shield, Shield Focus, Shield Specialization, Tower Shield Proficiency', 'divine guardian feat'), AS_FIGHTER),
  'Divine Hunter|paladin': [[1, 'Precise Shot']], 'Dusk Knight': [[5, 'Blind-Fight'], [10, 'Improved Blind-Fight']],
  'Tempered Champion': featAt(everyN(4, 4), namedFeats('Disruptive, Divine Fighting Technique, Greater Penetrating Strike, Greater Weapon Focus, Greater Weapon Specialization, Penetrating Strike, Weapon Focus, Weapon Specialization, Weapon Trick', 'tempered champion feat'), AS_FIGHTER),
  'Vindictive Bastard': [[2, namedFeats('Great Fortitude, Iron Will, Lightning Reflexes', 'Great Fortitude, Iron Will or Lightning Reflexes')], ...featAt(everyN(3, 6), 'teamwork')],
  // fighter, gunslinger, magus
  'High Guardian': [[4, 'Bodyguard'], [4, "In Harm's Way"]], 'Opportunist': [[1, 'Improved Dirty Trick']], 'Spear Fighter': [[1, 'Dodge']],
  'Swarm Fighter': [[1, 'Mobility'], [17, 'Following Step']], 'Unarmed Fighter': [[1, 'style', NO_REQ]], 'Unbreakable': [[5, 'Heroic Recovery'], [9, 'Heroic Defiance']],
  'Buccaneer|gunslinger': [[1, 'Sea Legs'], [9, 'Sword and Pistol']], 'Spire Defender': [[1, 'Combat Expertise'], [1, 'Dodge']], 'Staff Magus': [[1, 'Quarterstaff Master']], 'Kensai': [[1, namedFeats('Weapon Focus', 'Weapon Focus (your chosen weapon)'), NO_REQ]],
  // monk
  'Black Asp': [[3, 'Adder Strike']], 'Elemental Monk': [[1, 'Elemental Fist']], 'Lifting Hand': [[1, 'Savage Slam']], 'Sage Counselor': [[1, 'Combat Expertise'], [2, 'Improved Feint'], [6, 'Greater Feint']], 'Underfoot Adept': [[1, 'Improved Trip']],
  'Tetori': [[1, 'Improved Grapple'], [2, 'Stunning Pin'], [6, 'Greater Grapple'], [10, 'Pinning Knockout'], [14, 'Chokehold'], [18, 'Neckbreaker']],
  // ranger, rogue
  'Dragon Hunter': [[5, 'Dragoncrafting']], 'Hidden Name 170 Archer': [[8, 'Weapon Focus (longsword)']], 'Witchguard': [[7, "In Harm's Way"]],
  'Construct Saboteur': [[1, 'Arcane Strike']], 'Filcher': [[4, 'Improved Steal']], 'Fey Prankster|rogue': [[6, 'Greater Dirty Trick']], 'Gun Smuggler': [[1, 'Gunsmithing']], 'Pirate': [[1, 'Sea Legs']], 'Snare Setter': [[1, 'Learn Ranger Trap']],
  // sorcerer, vigilante, witch, wizard
  'Sorcerer of Sleep': [[1, 'Hidden Name 92']], 'Cabalist': [[1, 'Spell Focus (necromancy)']], 'Half-Elf Double Scion': [[1, namedFeats('Weapon Focus', 'Weapon Focus (an "elven" weapon)'), NO_REQ]], 'Warlock': [[1, 'Arcane Strike']], 'Brute': [[1, 'Throw Anything']],
  'Cartomancer': [[2, 'Deadly Dealer']], 'Hidden Capital City: Hidden Arcane Academy Crafter': [[3, 'craftOrMeta']], 'Clocksmith': [[1, 'Craft Construct']],
  'Arcane Warden': featAt([1, 5, 10, 15, 20], 'warden'),
});
