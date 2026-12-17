"""Vigilante tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/archetypes.json, text/feats.json).
FAQS = [
    ('Warlock mystic bolts are not weapons', 'Mystic bolts count as light one-handed weapons for the warlock\'s attacks, but they are not '
     'manufactured weapons: they are magical effects like scorching ray, and you don\'t add your Strength bonus on their damage.', ['Warlock']),
    ('Vital Strike only with the attack action', 'Vital Strike works only as part of an attack action, not on a charge or with Spring Attack. '
     'The vital punishment talent is the vigilante\'s way to use it outside your own turn.', ['Vital Strike']),
    ('Power Attack with a two-handed weapon in one hand', 'A two-handed weapon wielded in one hand (a lance while mounted) still gets the '
     '+50% Power Attack damage. A weapon that a feat or ability lets you treat as one-handed, and that you wield in one hand, uses one-handed '
     'Strength and Power Attack.', ['Power Attack']),
    ('Weapon Finesse and combat maneuvers', 'With Weapon Finesse (lethal grace gives it) you use Dex for disarm, sunder and trip with a '
     'finessable weapon; other maneuvers use Str.', ['Weapon Finesse']),
    ('Shield Master removes two-weapon penalties only', 'Shield Master ignores the Two-Weapon Fighting penalties on shield attacks while you '
     'wield another weapon, and no other penalties. A shield of fury vigilante still takes size or other penalties.', ['Shield Master']),
]

TRAPS = [
    ['A stalker\'s hidden strike works every round', 'Full d8s only against a foe unaware of you, who thinks you an ally, or flat-footed from '
     'startling appearance. Otherwise you need flanking or a foe denied its Dex, and the dice drop to d4s. Plan the setup (cunning feint, up '
     'close and personal, hide in plain sight, an ally to flank with).'],
    ['Casting archetypes keep their specialization', 'Warlock, zealot, cabalist, magical child, avenging beast, brute, gunmaster, mounted fury, '
     'mutated defender and experimenter replace specialization: no avenger BAB, no hidden strike, and no avenger- or stalker-only talents '
     'unless their text grants them.'],
    ['A hat of disguise speeds up the identity change', 'The class text says magic that changes your appearance does not shorten the 1-minute '
     'change. Only quick change, immediate change and transformation sequence do.'],
    ['Using a vigilante talent in public is free', 'In your social identity it calls for a Disguise check against every onlooker, without '
     'seamless guise. Beginner\'s luck helps if few people are watching.'],
    ['Renown works everywhere', 'Its bonuses apply in one community (two with later talents), and the Intimidate bonus only within a number of '
     'miles equal to your level. A travelling campaign gets little from the renown chain.'],
    ['Weapon Specialization is open at 4th', 'Only fighters meet fighter level 4. An avenger gets it from signature weapon at 8th or through '
     'combat skill (half vigilante level as fighter level) at 8th.'],
    ['Two alignments make prerequisites easier', 'It is the reverse: you qualify only if both alignments meet the requirement (the '
     'splintersoul is the exception).'],
    ['Stunning appearance every fight', 'Once per creature per 24 hours, and only on an unaware foe. Frightening appearance also needs an unaware foe, but has no daily limit.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. For a '
     'vigilante the biggest change is to the avenger: Power Attack and Furious Focus are gone (Risky Strike is free for anyone with BAB +1), '
     'so shield of blades loses its free feat, and the Weapon Focus that signature weapon grants covers a whole weapon group. Background '
     'skills add ranks for Craft, Perform, Profession and the Knowledge skills a social identity uses.'],
    ['Firearms are simple weapons at a tenth of the cost (R0002, adopted)', 'Every vigilante is proficient with simple weapons, so a pistol or '
     'musket is a cheap backup; the [[Gunmaster]]\'s +1 to +4 with firearms makes it a real ranged build.'],
    ['Any race\'s favored class bonus (R0002, adopted)', 'Take the halfling\'s 1/6 social talent whatever your race: three extra social talents '
     'by 18th. The duskwalker\'s startling appearance bonus is the only combat option.'],
    ['Extra spell known (R0002, adopted)', 'A zealot, magical child or avenging beast (spontaneous casters) gets one more spell known.'],
    ['Spontaneous progression option (R0005)', 'The zealot, magical child and avenging beast are spontaneous casters; check the Gambit text '
     'for whether the option covers an archetype that casts "as" another class.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The vigilante has no Unchained version, but the rogue talent vigilante talent can pick Unchained '
     'rogue talents, the magical child already casts as an unchained summoner, and [[Combat Stamina]] adds combat tricks to combat feats.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action (a '
     'chandelier, a rope, a rooftop), which suits a vigilante\'s rooftop chases. A special belt holds one nonmagical tool, explosive or potion '
     'usable as a swift action: a potion of [[Invisibility]] for a stalker who needs to vanish.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one) matters only if a caster in '
     'the party has it. The warlock, cabalist and zealot may learn world spells if the Gambit text allows their lists. HOUSE RULE: read the '
     'full text in the Gambit rules.'],
    weapon_talents('An avenger has full BAB, so weapon talents grow as fast for him as for a fighter; a stalker or a casting archetype '
                   'grows at 3/4 BAB.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no vigilante errata, so its effects come from its '
              'feat changes. Power Attack, Deadly Aim, Combat Expertise, Weapon Finesse and Improved Unarmed Strike are removed or merged, '
              'Weapon Focus covers a weapon group, and Dodge and Mobility merge. Several talents grant or name those feats, so their value '
              'changes (Ask Your GM). Dual identity, social talents, archetypes, spells and gear do not depend on it.')

EITR_ROWS = [
    ['Power Attack, Furious Focus, Deadly Aim', 'Removed; Risky Strike (–1 attack for +2 damage, rising, +50% two-handed) is free for anyone '
     'with BAB +1.', 'Two-handed avengers and archers save one or two feats. Shield of blades grants a removed feat: under EitR read it as '
     '"while using Risky Strike" and swap the feat (ASK YOUR GM). Cornugon Smash and Dreadful Carnage lose a prerequisite.', 'App. I, II'],
    ['Weapon Finesse', 'Removed; anyone uses Dex to attack with light and agile weapons.', 'Lethal grace keeps its damage bonus "when '
     'attacking with Dex", but its free feat is gone (ASK YOUR GM). The Duelist\'s Weapon Finesse requirement needs a ruling.', 'App. I, IV'],
    ['Combat Expertise, Improved Feint', 'Removed; Defensive Stance is free, and Deft Maneuvers (Dex 13) gives feint as a move action, trip '
     'and disarm.', 'The combat expertise talent loses its feat but its "Int counts as 13" line is still useful. Cunning feint duplicates '
     'Deft Maneuvers; Greater Feint needs Deft Maneuvers and BAB +6.', 'App. I'],
    ['Improved Unarmed Strike, Improved Grapple', 'Merged into Unarmed Combatant (Dex 13).', 'Fist of the avenger, the brute and the Chu Ye '
     'enforcer grant a removed feat: read it as Unarmed Combatant (ASK YOUR GM).', 'App. I'],
    ['Weapon Focus, Specialization and Greater versions', 'Apply to a whole fighter weapon group.', 'Signature weapon\'s free Weapon Focus and '
     'Specialization cover the whole group: a backup weapon shares them.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into Dodge; Spring Attack needs Dex 13, Dodge and BAB +4.', 'Shadowdancer and Duelist entry come a feat '
     'earlier (ASK YOUR GM for the Mobility requirement).', 'Table 1-1'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot has no prerequisite; Point-Blank Shot, Rapid Shot and Far Shot need it.', 'Archer and '
     'warlock paths take Precise Shot first.', 'Table 1-1'],
    ['Two-weapon feats', 'Improved Two-Weapon Fighting removed; Greater Two-Weapon Fighting (Dex 15, BAB +6) gives every off-hand attack.',
     'A two-weapon stalker saves a feat and Dex.', 'Table 1-1'],
    ['Nonlethal damage', 'No –4 for nonlethal damage with a lethal weapon, but no critical hits when you deal it.', 'Take \'em alive loses its '
     'first benefit; sucker punch builds lose crits on nonlethal attacks.', 'App. II'],
    ['Cleave', 'Needs only Str 13 and BAB +1.', 'Sweeping strike still saves the feats; Cleave alone is now cheap.', 'Table 1-1'],
]
