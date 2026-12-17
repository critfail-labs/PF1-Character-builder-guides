"""Swashbuckler tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json, text/feats.json).
FAQS = [
    ('Nimble in mithral armor', 'Mithral armor counts as one category lighter for class features that need lighter armor: a swashbuckler keeps '
     'her nimble bonus in a mithral breastplate. The armor\'s category itself does not change.', ['Mithral']),
    ('Slashing Grace with a buckler, and thrown', 'Bucklers work with Slashing Grace because they don\'t occupy the hand; most shields don\'t. '
     'Two-weapon fighting, flurries and spell combat don\'t work with it, and it works only in melee, not on thrown attacks. Fencing Grace and '
     'Starry Grace share the "another hand is otherwise occupied" wording, so most GMs read them the same way.', ['Slashing Grace']),
    ('Swordmaster\'s flair counts as a free hand', 'Carrying a swordmaster\'s flair counts as having that hand free for abilities that need a '
     'free hand, though you can\'t hold another object in it.', ['Swordmaster\'s Flair']),
    ('Charmed life and divine grace don\'t stack', 'The same ability bonus can\'t be added twice to one roll. The paladin\'s divine grace counts '
     'as a "Charisma bonus", so a swashbuckler-paladin can\'t add Cha to a save twice with divine grace and charmed life.', []),
    ('Weapon Finesse and combat maneuvers', 'With Weapon Finesse (swashbuckler finesse counts) you use Dex for disarm, sunder and trip with a '
     'finessable weapon; other maneuvers use Str unless you have Agile Maneuvers.', []),
    ('Greater Feint helps everyone', 'A foe you feint with Greater Feint loses its Dex bonus against all melee attacks by anyone until the start '
     'of your next turn.', ['Greater Feint']),
    ('Spring Attack through an ally\'s square', 'You can move through an ally\'s square, attack from it and move back, because Spring Attack is '
     'one full-round action and you don\'t end your movement there.', ['Spring Attack']),
    ('Vital Strike only with the attack action', 'Not on a charge or with Spring Attack.', ['Vital Strike']),
    ('Bodyguard needs aid another\'s conditions', 'You must threaten the attacker; the attack doesn\'t provoke from you, and you aren\'t making an '
     'attack of opportunity (so Paired Opportunists doesn\'t trigger).', ['Bodyguard']),
    ('Canny defense and armor', 'The Duelist\'s Int bonus to AC adds to CMD and touch AC and ignores armor\'s maximum Dex bonus, but is lost '
     'whenever you are denied your Dex bonus.', ['Duelist']),
]

TRAPS = [
    ['Swashbuckler finesse gives Dex to damage', 'It gives Dex to attack only. Dex to damage needs [[Fencing Grace]], [[Slashing Grace]], '
     '[[Dervish Dance]], [[Starry Grace]], an [[Agile]] weapon or an archetype.'],
    ['Improved Critical and keen are good buys', 'Weapon training gives Improved Critical at 5th with light or one-handed piercing weapons, and '
     'threat-range effects don\'t stack. Spend the feat and the gold elsewhere.'],
    ['Precise strike works on everything', 'Creatures immune to sneak attacks (oozes, elementals and incorporeal creatures such as ghosts) take none of it, '
     'and fortification blocks it. [[Structural Strike]] or the Hilt Hammer renowned deed are your answers.'],
    ['Two weapons are fine', 'Precise strike switches off on any turn you attack with an off-hand weapon, and the Grace feats switch off when '
     'the other hand is busy. Use a buckler or a swordmaster\'s flair in the off hand.'],
    ['Spend your last panache', 'Precise strike, swashbuckler initiative, evasive, subtle blade and kip-up work only while you hold 1 point. '
     'Your last point is worth more than any deed you could spend it on.'],
    ['A heavy shield is extra AC', 'Any shield but a buckler turns off precise strike.'],
    ['Signature Deed on precise strike or parry', 'Neither can be reduced (both say so). Pick targeted strike, bleeding wound or stunning stab.'],
    ['Panache from every crit', 'No panache from helpless or unaware foes, or from foes with fewer Hit Dice than half your character level.'],
    ['Amateur Swashbuckler for a swashbuckler', 'A character with levels in a panache class can\'t take it. Take [[Extra Panache]] instead.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. For a '
     'swashbuckler the change is small: Weapon Finesse is gone (the rapier is agile and anyone uses it with Dex), Weapon Focus and '
     'Specialization cover all light blades, and Dodge includes Mobility. The Grace feats still name Weapon Finesse, which swashbuckler '
     'finesse gives you anyway. Background skills add ranks for Perform and Knowledge.'],
    ['Firearms are simple weapons at a tenth of the cost (R0002, adopted)', 'A swashbuckler is proficient with simple weapons, so a pistol is '
     'a cheap backup ranged attack for anyone. Firearms are not piercing melee weapons: they earn no panache and get no precise strike. The '
     '[[Picaroon]] and [[Musketeer]] lose less than they did.'],
    ['Any race\'s favored class bonus (R0002, adopted)', 'The human, elf and kitsune +1/4 panache point, the half-elf, halfling and gnome +1/4 '
     'charmed life use, and the half-orc\'s critical confirmation bonus are the best (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The swashbuckler has no Unchained version. [[Combat Stamina]] adds a combat trick to each combat '
     'feat (Amateur Swashbuckler\'s trick gives a second deed); ask whether stamina is used.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action (a '
     'chandelier, a rope, a table to vault), which suits a swashbuckler\'s derring-do. A special belt holds one nonmagical tool, explosive or '
     'potion usable as a swift action: a potion of [[Cure Light Wounds]] is a good default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one) matters only if a caster in '
     'the party has it. HOUSE RULE: read the full text in the Gambit rules.'],
    weapon_talents('A swashbuckler has full BAB, so weapon talents grow as fast for her as for a fighter. Light blades (basic fencing) suits a '
                   'rapier swashbuckler.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no swashbuckler errata, so its effects come from its '
              'feat changes. Weapon Finesse is removed (finesse and agile weapons such as the rapier use Dex to attack for anyone), Weapon Focus '
              'covers a weapon group, Dodge and Mobility merge, and Combat Expertise, Improved Feint and Exotic Weapon Proficiency are replaced. '
              'Panache, deeds, class features, archetypes and gear do not depend on it.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; anyone uses Dex to attack with finesse and agile weapons.', 'Swashbuckler finesse loses most of its value. The '
     'Grace feats still list Weapon Finesse: swashbuckler finesse still counts as it, so they stay open. Whether an archetype that trades '
     'finesse away keeps that access is ASK YOUR GM.', 'App. I; App. IV'],
    ['Weapon Focus, Specialization and Greater versions', 'Apply to a whole fighter weapon group (light blades: rapier, dagger, short sword, '
     'starknife).', 'One feat covers your rapier and your thrown daggers. Fencing Grace names Weapon Focus (rapier): light blades covers it.',
     'Table 1-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Spring Attack and the Duelist come a feat earlier; the Duelist\'s Mobility requirement '
     'is met by Dodge (ASK YOUR GM).', 'Table 2-2'],
    ['Combat Expertise, Improved Feint', 'Removed; Defensive Stance is a free option, and Deft Maneuvers (Dex 13) gives feint as a move action '
     'with trip and disarm.', 'Feint paths save a feat. Greater Feint needs Deft Maneuvers and BAB +6. Dastardly Trick and Student of War '
     'name Combat Expertise (ASK YOUR GM).', 'App. I; App. II'],
    ['Exotic Weapon Proficiency', 'Removed; Weapon Proficiency gives a whole fighter weapon group.', 'Estoc, wakizashi and Hidden Dueling School dueling sword '
     'builds take Weapon Proficiency (heavy or light blades) instead.', 'Table 2-1'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike (–1 attack for +2 damage, rising) is free for anyone with BAB +1.', 'A swashbuckler '
     'never wanted Power Attack, but Risky Strike is a free damage option on a rapier too. Piranha Strike gives a similar trade and is worth '
     'less.', 'App. II'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot has no prerequisite; Point-Blank Shot needs it.', 'Thrown and bow paths take Precise '
     'Shot first.', 'Table 1-1'],
]
