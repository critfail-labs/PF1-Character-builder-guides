"""Warpriest tome: how to use, at a glance, abilities/races/traits, class features and capstones."""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A warpriest is a three-quarter-BAB fighter with a cleric\'s spell list to 6th level, two blessings from its god, and fervor: the power to '
        'cast its own buffs as a swift action. This tome is meant to be the one book you need to build any warpriest: every class feature, all 42 '
        'blessings and all 18 archetypes are rated, the feats and spells a warpriest cares about are rated by fighting style, and the Build Paths '
        'chapter shows how to put the pieces together for twelve different kinds of warpriest, from the two-handed crit machine to an archer, a '
        'monk-like Sacred Fist, a mounted commander and a sneak-attacking cult leader.',
        'is the earliest warpriest level at which a single-classed warpriest can take the option. For combat feats it counts the bonus feat slots, '
        'where warpriest level stands in for BAB and fighter level.')


def glance(g):
    c = g.chapter('The Warpriest at a Glance', 'Who should play one, and how a warpriest wins fights', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Fort, Will', '2 + Int', 'Cleric list, 0 to 6th, prepared', 'Str (or Dex), Wis']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Self-buffing front-liner. A warpriest spends its swift actions turning spells and blessings into attack and damage, wears '
                     'heavy armor, and still has a cleric\'s utility and healing spells for after the fight.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Fortitude and Will, 2 + Int skills. All simple and martial weapons, your deity\'s weapon, all '
                        'armor and shields (not tower shields). Bonus combat feats at 3rd and every 3 levels, with warpriest level as BAB and '
                        'fighter level for them.'],
        ['**Key abilities**', 'Strength (or Dexterity for a finesse or archer build) for attacks; Wisdom for spells, fervor uses, blessing DCs '
                              'and Will. Constitution third. Int, Cha are dump stats.'],
        ['**Strengths**', 'Fervor casts [[Divine Favor]], [[Divine Power]] or [[Righteous Might]] as a swift action. Sacred weapon dice make '
                          'any weapon hit hard and scale with level. Heavy armor, good Fort and Will, and a full healer\'s toolkit.'],
        ['**Weaknesses**', 'Swift actions are scarce: fervor, sacred weapon, sacred armor and Quicken Blessing all compete for one each round. '
                           '3/4 BAB, 2 skill ranks a level, and only 6th-level spells.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a warpriest does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed striker | [[Power Attack]], [[Furious Focus]], an 18–20 weapon and [[Improved Critical]], buffed by fervor every fight. The sample build. | ref=no
4 | Archer | Bonus feats with warpriest level as BAB give [[Deadly Aim]] at 3rd, [[Manyshot]] at 6th and [[Clustered Shots]] at 9th. | ref=no
4 | Dex melee | [[Slashing Grace]] (scimitar) or [[Fencing Grace]] (rapier) adds Dex to damage; Power Attack still works one-handed. | ref=no
4 | Unarmed (Sacred Fist) | A monk\'s flurry and AC bonus with a warpriest\'s spells and fervor. | ref=no
3 | Vital Striker | Sacred weapon dice double with [[Vital Strike]]; [[Greater Weapon of the Chosen]] rolls the attack twice. | ref=no
3 | Sword and board | Shield as a sacred weapon and [[Shield Master]] later; the Shieldbearer archetype does it best. | ref=no
3 | Battle healer | Fervor heals as a swift action on yourself and channel energy heals the party, between big buffs. | ref=no
3 | Mounted commander | The Divine Commander\'s mount advances as an animal companion; [[Spirited Charge]] doubles charge damage. | ref=no
2 | Two-weapon | [[Dual Enhancement]] helps, but 3/4 BAB and Dex 15 make it weaker than two-handed. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the day', 'Cast long buffs with normal actions: [[Magic Vestment]] and [[Magic Weapon, Greater|greater magic weapon]] last hours. '
                           'Choose sacred weapon and sacred armor abilities the first time you use them each day; they can\'t change until tomorrow.'],
        ['Round 1', 'Swift: fervor for [[Divine Favor]] (to 7th), [[Divine Power]] (from 7th) or [[Righteous Might]] (from 13th). '
                    'Move or charge, or cast a standard-action buff.'],
        ['Round 2+', 'Swift: sacred weapon enhancement (from 4th) or a quickened blessing. Full attack.'],
        ['When hurt', 'Swift: fervor heals you. Standard: two fervor uses for channel energy to heal the party.'],
        ['After the fight', 'Count fervor (1/2 level + Wis a day), blessing uses (3 + 1/2 level), sacred weapon rounds (level a day) and '
                            'sacred armor minutes (level a day).'],
    ], [0.18, 0.82], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength and Wisdom; Constitution third', key='abilities')
    c.bottom('Strength (or Dexterity for archers and finesse builds) sets your attacks. Wisdom sets spell DCs, bonus spells, fervor uses and '
             'blessing DCs, but 14 at 1st is enough; raise it with a headband. Constitution keeps a d8 front-liner standing. Int and Cha are '
             'dump stats unless you need Combat Expertise or play a Champion of the Faith (smite uses Cha).')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage for most builds; composite bow damage for archers; CMB.'],
        ['4', '**Wisdom**', 'Spell DCs and bonus spells, fervor uses (1/2 level + Wis), blessing DCs, Will. 6th-level spells need Wis 16.'],
        ['4', '**Constitution**', 'Hit points on a d8 front-liner, and Fortitude.'],
        ['3', '**Dexterity**', 'AC up to your armor\'s max Dex, Reflex (your weak save), initiative. The main score for archers and finesse builds.'],
        ['1', '**Intelligence**', 'Only 2 + Int skills. 13 only if you need Combat Expertise.'],
        ['1', '**Charisma**', 'Dump it, unless you play a Champion of the Faith (smite) or want Intimidate.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed (25-point buy)', '18', '12', '14', '8', '15', '7', 'Wis 15 + 2 racial = 17; a headband takes it to 6th-level spells.'],
        ['Two-handed (20-point buy)', '17', '13', '14', '8', '14', '7', 'Str 17 + 2 racial = 19; first level-up makes it 20.'],
        ['Two-handed (15-point buy)', '16', '13', '13', '8', '14', '7', 'Raise Strength at every 4th level.'],
        ['Archer (25-point buy)', '14', '17', '13', '8', '16', '7', 'Dex 19 by 12th for [[Improved Precise Shot]].'],
        ['Dex melee (25-point buy)', '13', '17', '14', '8', '16', '7', 'Str 13 for Power Attack.'],
        ['Sacred Fist (25-point buy)', '17', '14', '13', '8', '16', '7', 'Wis adds to AC; Str 15 for Dragon Style.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the warpriest entries in the reference files. Races with no warpriest entry there take +1 hit point or '
        '+1 skill rank per level.', 'small')
    c.rated('race', f'''
5 | Human | A bonus feat at 1st. Favored class: 1/6 of a bonus combat feat per level, so two extra combat feats by 12th. | abilities=+2 any
4 | Half-Orc | +2 to any score, darkvision and orc ferocity. Favored class only helps you stabilize, so take hit points. | abilities=+2 any
4 | Dwarf | Con and Wis, stability, hardy, and dwarf-only [[Steel Soul]] and [[Cleave Through]] (Ask Your GM #{ask["racelock"]}). Favored class: +1/3 blessing use a day for weapon or armor blessings. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Oread | Strength and Wisdom: exactly the stats a two-handed warpriest wants. Speed 20 ft. No warpriest favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha
4 | Hobgoblin | Dex and Con with no penalty: good for archers and Dex builds. No warpriest favored class entry. | abilities=+2 Dex, +2 Con
3 | Aasimar | Wisdom and resistances; the Charisma is wasted unless you are a Champion of the Faith. No warpriest favored class entry. | abilities=+2 Wis, +2 Cha
3 | Duergar | Tough and wise; light sensitivity hurts in daylight. No warpriest favored class entry. | abilities=+2 Con, +2 Wis, –4 Cha
3 | Half-Elf | +2 to any score and the [[Paragon Surge]] spell (3rd level, half-elf only) for a feat you lack. Favored class: +1/3 to channel energy. | abilities=+2 any
3 | Tengu | Dex and Wis for archers or finesse builds. No warpriest favored class entry. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Drow | Dex and Cha; spell resistance. Favored class: +1/2 to fervor healing or damage. | abilities=+2 Dex, +2 Cha, –2 Con
2 | Halfling | Small and –2 Str. Favored class: +1/4 level for sacred weapon damage. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gnome | Small and –2 Str. Favored class: +1/2 channel healing for animals, fey and plants. | abilities=+2 Con, +2 Cha, –2 Str
1 | Elf | –2 Con. Favored class: +1/2 blessing use a day for Air, Animal, Charm, Magic, Plant or Sun blessings. The Calamity Caller archetype is elf-only. | abilities=+2 Dex, +2 Int, –2 Con
''', extra='abilities')
    c.callout('tip', 'Custom races (25 RP)',
              'The sample builds use a Large 25 RP custom race at the monstrous power level, as the level-12 standard allows. Large size raises '
              f'sacred weapon damage to the Large column (2d8 at 10th instead of 1d10) and gives 10-ft. reach. Confirm custom races at any other table (Ask Your GM #{ask["race"]}).')
    c.h('Traits')
    c.rated('trait', '''
5 | Fate's Favored | +1 to every luck bonus you have. [[Divine Favor]], [[Divine Power]] and [[Deadly Juggernaut]] are luck bonuses, so this is +1 attack and damage most rounds. |
4 | Reactionary | +2 initiative: cast your fervor buff before the enemy acts. |
3 | Heirloom Weapon | For a specific weapon: proficiency, +1 on attacks of opportunity, or +2 on one combat maneuver. |
3 | Defensive Strategist | Hidden Forge God only: not flat-footed in a surprise round or before you act. |
3 | Wisdom in the Flesh | Hidden Perfection God only: use Wis for one Str, Dex or Con skill, which becomes a class skill. Good for a Sacred Fist. |
2 | Deft Dodger | +1 Reflex, your weak save. |
2 | Armor Expert | Armor check penalty reduced by 1. |
2 | Indomitable Faith | +1 Will. A faith trait, so it competes with Fate's Favored. |
''')
    c.p('Two traits at 1st level, from different categories: Fate\'s Favored is a faith trait and Reactionary a combat trait, so they pair.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 2 + Int skills', key='class-features')
    c.bottom('Fervor, sacred weapon and the bonus combat feats are the class. Blessings add a power you use every fight. Channel energy costs two '
             'fervor uses, so most warpriests use fervor for buffs and channel only after the fight. Archetypes trade these away; check the cost in '
             '[[ch:archetypes]].')
    c.rated('feature', f'''
5 | Fervor | 1/2 level + Wis uses a day. Swift action: cast a prepared spell with a casting time of 1 round or less on yourself, with no somatic component and no attack of opportunity. Or heal yourself (swift) or another (standard) for 1d6 per 3 levels above 2nd. The class's engine. | lvl=2; db=Warpriest
5 | Sacred weapon | Weapons you have Weapon Focus with (and your deity's weapon) deal damage by level: 1d6, 1d8 at 5th, 1d10 at 10th, 2d6 at 15th, 2d8 at 20th (Medium). From 4th, a swift action adds +1 to +5 enhancement or abilities for rounds equal to your level each day. | lvl=1; db=Warpriest
5 | Bonus feats | A combat feat at 3rd and every 3 levels, with warpriest level as BAB and fighter level for its prerequisites (Ask Your GM #{ask["fighter"]}). Weapon Specialization at 6th. | lvl=3; db=Warpriest
5 | Spells | Prepared from the whole cleric list up to 6th level, Wis-based. Divine Favor, Divine Power and Righteous Might are the reasons to play the class. | lvl=1; db=Warpriest
4 | Blessings | Two blessings from your deity: a minor power at 1st and a major one at 10th, 3 + 1/2 level uses a day in any mix. See [[ch:blessings]]. | lvl=1; db=Warpriest
4 | Focus weapon | Weapon Focus free at 1st, in any weapon. That weapon becomes a sacred weapon. | lvl=1; db=Warpriest
3 | Sacred armor | From 7th, a swift action gives your armor +1 enhancement (+5 at 19th) or abilities such as fortification or energy resistance, for minutes equal to your level each day. Using it lets you start sacred weapon as a free action for one fervor use. | lvl=7; db=Warpriest
3 | Spontaneous casting | Good warpriests (or neutral ones of good deities) convert prepared spells into cure spells; evil ones into inflict spells. | lvl=1; db=Warpriest
2 | Channel energy | Two fervor uses for a 30-ft. burst of fervor dice. Out-of-combat party healing, or against undead. | lvl=4; db=Warpriest
2 | Aura | An aura of your deity's alignment, as a cleric. It matters for spells like protection from evil and some feats. | lvl=1; db=Warpriest
''')
    c.callout('note', 'One swift action a round',
              'Fervor, starting sacred weapon, sacred armor, Quicken Blessing and swift-action blessings all need a swift action. Plan which one each '
              'round: fervor for the big buff in round 1, sacred weapon in round 2. Sacred armor (from 7th) lets you add sacred weapon for one fervor '
              'use as a free action, which saves a round.')
    c.h('Level table (warpriest 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Warpriest', casting=True))
    c.p('Sacred weapon damage: Medium 1d6 (1st), 1d8 (5th), 1d10 (10th), 2d6 (15th), 2d8 (20th); Small 1d4, 1d6, 1d8, 1d10, 2d6; Large 1d8, 2d6, 2d8, '
        '3d6, 3d8. Source: the Warpriest class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of the class capstone (aspect of war). None of these '
        'name a different replacement. A character who traded the capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', '''
4 | Aspect of war (default) | Once a day for 1 minute: BAB equals your level (one more iterative attack), DR 10/–, full speed in any armor, and blessings cost no uses. | lvl=20; db=Warpriest
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. Strength and Wisdom. Always on, unlike aspect of war. | lvl=20; db=Warpriest; src=Chronicle of Legends
4 | Old Dog, New Tricks | Four combat feats. | lvl=20; db=Warpriest; src=Chronicle of Legends
3 | Hammer of God | Two more blessings from your deity's list and two more blessing uses a day. | lvl=20; db=Warpriest; src=Chronicle of Legends
2 | Soul Channel | Six more channels a day and bigger channel dice. Only for a channel-focused healer. | lvl=20; db=Warpriest; src=Chronicle of Legends
2 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Warpriest; src=Chronicle of Legends
''')
