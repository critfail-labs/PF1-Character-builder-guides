"""Closing chapters: FAQs, traps, Gambit, EitR, Ask Your GM, sources. No Index: the A to Z chapters are the lookup."""
from guidegen import chapters
from . import compendium

FAQS = [
    ('Power Attack with a two-handed weapon in one hand',
     'Using a two-handed weapon in one hand (a lance while mounted) still gets the +50% Power Attack damage. But when a feat or ability lets you '
     'treat a two-handed weapon as one-handed and you wield it in one hand, it counts as one-handed for Strength and Power Attack.', ['Power Attack']),
    ('Vital Strike with Spring Attack or a charge',
     'Not allowed. Vital Strike needs the attack action, a specific standard action; Spring Attack and a charge are different actions.', ['Vital Strike']),
    ('Manyshot and moving after your first shot',
     'Once Manyshot fires two arrows, you are locked into the full attack and cannot cancel it to move.', ['Manyshot']),
    ('Slashing Grace and your other hand',
     'No shield except a buckler, no two-weapon fighting, flurry of blows, brawler\'s flurry or spell combat, and melee attacks only.', ['Slashing Grace']),
    ('Weapon Finesse and combat maneuvers',
     'With a finessable weapon you may use Dex for disarm, sunder and trip, the maneuvers made with the weapon. Other maneuvers use Str; Agile '
     'Maneuvers covers them all.', ['Weapon Finesse', 'Agile Maneuvers']),
    ('Cleave and moving',
     'You cannot take a 5-foot step during Cleave; targets are checked when the action begins. You cannot cleave to or from a mirror image.', ['Cleave']),
    ('Quicken Spell on 1-round casting times',
     'Spells with a casting time of 1 round, and spontaneous metamagic spells that take a full round, can both be quickened.', ['Quicken Spell']),
    ('Augment Summoning on spell-like abilities',
     'It also applies to creatures summoned with summon monster or summon nature\'s ally as spell-like abilities.', ['Augment Summoning']),
    ('Improved Familiar for non-arcane casters',
     'Use your effective wizard level for the familiar in place of "arcane spellcaster level" when checking which improved familiar you can take.', ['Improved Familiar']),
]

TRAPS = [
    ['Feats stack with themselves', 'A feat taken twice applies to a new choice each time unless it says its effects stack (Extra Ki and Fleet do; Weapon Focus does not).'],
    ['Improved Critical stacks with keen', 'It does not. Threat-range doublers never stack.'],
    ['Two critical feats on one crit', 'Only one critical feat applies to each critical hit unless you have Critical Mastery.'],
    ['Vital Strike works on a charge', 'It needs the attack action (official FAQ). Not on a charge, not with Spring Attack.'],
    ['Dodge stacks only once', 'Dodge bonuses stack with each other; Dodge and Mobility both add dodge AC. What does not stack is two copies of the same named bonus.'],
    ['Style feats stack', 'You can be in only one style at a time unless a class feature or feat lets you combine them.'],
    ['Teamwork feats work alone', 'Your ally must have the same feat, unless a class feature (tactician, solo tactics) says otherwise.'],
    ['Spontaneous metamagic is free', 'A sorcerer, oracle or bard casting a metamagic spell takes a full-round action (Quicken Spell excepted).'],
    ['Combat Expertise is a good feat', 'It is mostly a tax. Take it for the maneuver feats behind it, or not at all.'],
    ['Toughness is only for wizards', 'A flat 20 hit points by 20th is good for anyone who is hit often, especially low-HD martials.'],
    ['Skill Focus is a waste', 'Weak alone, but it is the gate to Eldritch Heritage and a big boost to a skill you roll every session.'],
]

GAMBIT = [
    ['**Firearms need no Exotic Weapon Proficiency**', 'Firearms are simple weapons at the Gambit table, so a gun user does not spend a feat on proficiency.'],
    ['**EitR changes the martial chapters**', 'Read every teal line as the live rating. Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse are free options.'],
]

EITR_ROWS = [
    ['Risky Strike and Defensive Stance', 'Anyone with BAB +1 can trade attack for damage, or attack for dodge AC, without a feat.',
     'Power Attack, Deadly Aim and Combat Expertise are removed. Two-handed fighters, archers and trippers each save one or two feats; feats that list them need a ruling.', 'Combat Errata, pg. 33'],
    ['Weapon Finesse removed', 'Anyone may use Dex to hit with finesse weapons; the rapier, whip, spiked chain and elven curve blade become agile.',
     'Dex melee builds save a feat; the Grace feats and Dervish Dance need a ruling for their Weapon Finesse prerequisite.', 'Equipment Errata, pg. 35–36'],
    ['Maneuver feats merged', 'Deft Maneuvers (trip, disarm, feint), Powerful Maneuvers (bull rush, overrun, sunder, hamstring), Unarmed Combatant (unarmed and grapple).',
     'One feat replaces three. The Greater maneuver feats now need the merged feat. Stand Still and Scorpion Style become the hamstring maneuver.', 'pg. 14, 23, 29, 33'],
    ['Weapon feats by group', 'Weapon Focus, Weapon Specialization, their Greater versions and Improved Critical apply to a fighter weapon group.',
     'Weapon swaps cost nothing; Martial Versatility does little.', 'Feats, pg. 17–29'],
    ['Proficiency by group', 'Martial and Exotic Weapon Proficiency are removed; Weapon Proficiency covers one weapon group.', 'Exotic weapons cost no extra feat once you have the group.', 'pg. 29'],
    ['Archery and two-weapon chains', 'Precise Shot has no prerequisite and Point-Blank Shot needs it; Two-Weapon Fighting (still Dex 15) has new penalties; Improved Two-Weapon Fighting merges into Greater (BAB +6).',
     'Archers take Precise Shot at 1st; two-weapon fighters get the second and third off-hand attacks from one feat.', 'pg. 18, 28'],
    ['Dodge, shields and new feats', 'Dodge includes Mobility; Shield Focus is +5 against ranged attacks; new feats such as Iron Guard (evasion with a heavy shield) and Whirling Cleave.',
     'Defensive feats are stronger. Elemental Focus and Elemental Spell are reprinted from other books.', 'pg. 14, 20, 25, 31'],
]


def back(g, ask):
    # chapters.back_matter() minus its Index, which would repeat the 3,457-feat A to Z
    chapters.faqs(g, FAQS)
    chapters.traps(g, TRAPS)
    chapters.gambit(g, GAMBIT)
    ec = chapters.eitr(g,
        'EitR rewrites the feat taxes: Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse become free options, the maneuver feats '
        'merge, and the weapon feats apply to weapon groups. Spellcasting, skill, racial, teamwork and item creation feats are untouched. '
        f'Official feats that list a removed feat as a prerequisite need a ruling (Ask Your GM #{ask["eitr"]}).',
        EITR_ROWS)
    compendium.eitr_table(ec, g, ask)
    chapters.ask_gm(g)
    chapters.sources(g,
        'No community feat guide was used; every rating is this guide\'s own, checked against the ratings in the class tomes.',
        'Plans are built from the feat texts in the reference files. The A to Z notes quote the start of each feat\'s Benefit text '
        'from the reference files.')
    src = g.chapters[-1].blocks[-1]          # the standard bullets: this guide has no Index and no Build Paths
    src.items[0] = src.items[0].replace("the Index gives each entry\'s file and lines", "the .json file gives each entry\'s file and lines")
    src.items[2] = ('**Feat plans** were checked against the reference files for every feat they name. The A to Z notes quote the start of '
                    'each feat\'s Benefit text from the reference files.')
