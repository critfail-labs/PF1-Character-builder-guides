"""Antipaladin tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Class facts are from the antipaladin class text and table (text/classes.json, Advanced Player's Guide). Race scores are from the race records
in builder-ref; the only antipaladin favored class options in the reference files are the drow and duskwalker entries (the kitsune's is its all-class option). Every array
below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An antipaladin is the paladin turned inside out: a full-BAB d10 warrior in heavy armor with good Fortitude and Will, smite good that adds '
        'Charisma to hit and level to damage against good foes, Charisma on every save from 2nd level, a touch of corruption that wounds the '
        'living and carries a cruelty (sickened, staggered, frightened, stunned), channel negative energy, auras that strip enemies of their '
        'courage and their saves, a fiendish weapon or servant, and a few dark spells from 4th level, cast from Charisma. You hit hard and '
        'shut foes down, but you can\'t heal yourself or anyone living. This tome is meant to be the one book you need to build any antipaladin: '
        'every class feature and capstone, every cruelty, the fiendish boon, all 9 archetypes, rated spells from 1st to 4th, feats by role with '
        'plans to 20th, and thirteen Build Paths, from the two-handed reaver and the fearmonger to the dread vanguard, the knight of the sepulcher, '
        'the insinuator, the reach-weapon reaping hand, the tyrant and the archer.',
        'is the earliest antipaladin level at which a single-classed antipaladin can take or use the option. An antipaladin casts 1st-level '
        'spells from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th (the class table gives 0 slots at the first of those levels, so you '
        'need a Charisma bonus spell).')


def glance(g):
    c = g.chapter('The Antipaladin at a Glance', 'Who should play one, how an antipaladin wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort, Will', '2 + Int', 'Prepared divine, 1st to 4th (from 4th level)', 'Str (or Dex), then Cha']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Striker against good foes and a debuffer against everyone. Smite good, cruelties and fear auras take enemies apart; the '
                     'class has no way to heal the living.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude and Will, and Charisma on all saves from 2nd (unholy resilience). Simple and martial '
                        'weapons, all armor, shields (not tower shields). 2 + Int skills, but Bluff, Intimidate, Disguise and Stealth are '
                        'class skills.'],
        ['**Key abilities**', 'Strength for melee. Charisma runs smite, unholy resilience, touch of corruption uses and cruelty DCs, channel, '
                              'and spells: 14 at least, 16 or more for a corruptor. Constitution for hit points.'],
        ['**Strengths**', 'Smite good (Cha to hit, level to damage, bypasses all DR, deflection AC), unholy resilience, cruelties that impose '
                          'conditions with a Fortitude save, aura of cowardice (enemies lose fear immunity) and aura of despair, channel '
                          'negative energy that feeds Channel Smite against the living, and a weapon that grows to +6.'],
        ['**Weaknesses**', 'No healing for yourself or allies: you rely on potions, wands used by others, or a healer. Smite only works on good '
                           'foes. Touch of corruption is a standard action. Evil alignment and the code are a table issue (Ask Your GM).'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an antipaladin does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Smiting striker | A two-handed weapon with Power Attack plus smite good (Cha to hit, level to damage, double on the first hit against good outsiders, good dragons and good clerics or paladins). | ref=no
4 | Debuffer | Touch of corruption with a cruelty imposes a condition on a failed Fortitude save; aura of cowardice and aura of despair make every save worse. | ref=no
4 | Fear specialist | Aura of cowardice removes immunity to fear and adds –4 on fear saves. Intimidate feats and the [[Fearmonger]] turn fear into damage and healing. | ref=no
3 | Front-line tank | Heavy armor and unholy resilience make you hard to hurt, but you can\'t heal yourself. The [[Knight of the Sepulcher]] and [[Iron Tyrant]] fix part of that. | ref=no
3 | Summoner | The fiendish servant is a permanent summoned monster that grows from summon monster III to IX. | ref=no
3 | Party buffer | The [[Dread Vanguard]] trades spells for an aura that gives allies attack, damage and AC bonuses and, later, fast healing. | ref=no
2 | Face | Charisma, Bluff and Intimidate are strong; Diplomacy is a class skill only for the [[Tyrant]]. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Pray an hour to prepare spells. Call the fiendish weapon (it lasts a minute a level) when you know a fight is coming.'],
        ['Round 1', 'Smite good (swift action) on the biggest good threat, or a swift litany on anyone. Then attack or charge.'],
        ['Round 2+', 'Full attack the smite target. When a foe needs to be shut down, touch of corruption with a cruelty (a standard action, so '
                     'it costs your full attack).'],
        ['After the fight', 'You can\'t heal yourself: drink potions, let the party\'s healer work, or carry a wand for an ally to use.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength and Charisma first; then Constitution', key='abilities')
    c.bottom('Strength (or Dexterity for an insinuator duelist) and Charisma 14 to 16. Then Constitution: you have no self-healing, so hit '
             'points matter more than for a paladin. Intelligence and Wisdom can sit at 8 to 10.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage.'],
        ['5', '**Charisma**', 'Unholy resilience (all saves), smite (attack and deflection AC), touch of corruption uses and cruelty DCs, channel '
                              'DC, spell slots and DCs, Intimidate. 14 is the floor; 16 or more for a corruptor or fearmonger.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. Without healing of your own, you need the buffer.'],
        ['2', '**Dexterity**', 'Heavy armor caps it. 12 to 13 is plenty; 13 opens Dodge.'],
        ['1', '**Wisdom**', 'Will is already good and unholy resilience adds Charisma. Perception and Sense Motive only.'],
        ['1', '**Intelligence**', 'Skill ranks. 2 + Int is tight.'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed reaver', '17', '12', '14', '8', '10', '15', 'Str 19 after a +2 race. Raise Str at every increase.'],
        ['Sword and board or tank', '16', '12', '14', '8', '10', '16', 'Str 18 after a +2 race; Cha 16 for smite, saves and touch uses.'],
        ['Corruptor or fearmonger', '15', '12', '14', '8', '10', '17', 'Cha 19 after a +2 race: high cruelty DCs and many touches.'],
        ['Orc reaver', '17', '13', '14', '7', '8', '16', 'Str 21, Cha 14 after the orc\'s +4 Str and –2 Cha.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Only two races have an antipaladin favored class option in the reference files (drow and duskwalker); the kitsune\'s Magical Tail '
        f'option works for any class. Any other race takes +1 hit point or +1 skill rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in '
        f'bestiaries, regional books or campaign guides are Ask Your GM #{ask["races"]}. Ratings below weigh the ability scores and the favored '
        f'class option only.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2 on Str or Cha. | abilities=+2 any
5 | Half-Orc | A flexible +2. A classic antipaladin race. | abilities=+2 any
4 | Half-Elf | A flexible +2. | abilities=+2 any
4 | Drow | Dex and Cha. Favored class: +1/4 to the number of cruelties (one extra cruelty every four levels). Weak Con. | abilities=+2 Dex, +2 Cha, –2 Con
4 | Nagaji | Str and Cha, the two scores you need. | abilities=+2 Str, +2 Cha, –2 Int
4 | Orc | +4 Str. The Cha penalty hurts smite and saves, but the damage is huge. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
3 | Duskwalker | Dex and Wis. Favored class: +1/2 point of touch of corruption damage (to harm or heal). | abilities=+2 Dex, –2 Con, +2 Wis
3 | Kitsune | Dex and Cha. Favored class (any class): 1/6 of a Magical Tail feat. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Dhampir | Dex and Cha. Weak Con. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Hobgoblin | Dex and Con with no penalty. | abilities=+2 Dex, +2 Con
3 | Fetchling | Dex and Cha. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Tiefling | Dex and Int. The Cha penalty hurts. | abilities=+2 Dex, +2 Int, –2 Cha
2 | Dwarf | Con and Wis. The Cha penalty hurts. | abilities=+2 Con, +2 Wis, –2 Cha
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Smite or touch before the foe acts. |
4 | Magical Knack | +2 caster level in antipaladin (never above your Hit Dice). Your caster level is antipaladin level –3, so this fixes most of the gap. |
3 | Bully | +1 Intimidate. For a fearmonger. |
3 | Birthmark | +2 on saves against charm and compulsion, and your birthmark is a divine focus. |
3 | Sacred Conduit | +1 to your channel energy save DC. For a channel-heavy antipaladin. |
3 | Armor Expert | –1 armor check penalty. For a full-plate antipaladin who climbs or swims. |
3 | Deft Dodger | +1 Reflex, your one weak save. |
3 | Anatomist | +1 to confirm critical hits. |
2 | Killer | Extra damage equal to your weapon's critical multiplier on a confirmed critical hit. |
2 | Indomitable Faith | +1 Will. Your Will is already good. |
2 | Heirloom Weapon | Your family weapon: a small bonus with it. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Armor Expert, Deft Dodger, Anatomist and Killer are Combat; Magical '
        'Knack is Magic; Birthmark, Sacred Conduit and Indomitable Faith are Faith; Bully is Social.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Will · 2 + Int skills · spells 1st to 4th', key='class-features')
    c.bottom(f'Three things make an antipaladin: smite good (save it for good foes that matter), unholy resilience (Charisma on every save) and '
             f'touch of corruption with its cruelties (see [[ch:touch-of-corruption]]). At 5th choose the fiendish boon: the weapon for most '
             f'builds, the servant for a summoner (see [[ch:fiendish-boon]]). Playing evil is Ask Your GM #{ask["evil"]}, and the code is '
             f'#{ask["code"]}.')
    c.rated('feature', '''
5 | Smite good | A swift action: against a good target you add Cha to attacks and your level to damage (2 per level on the first hit against good outsiders, good dragons and good creatures with cleric or paladin levels), bypass all its DR, and add Cha as deflection AC against it. Lasts until it dies or you rest. Once a day, +1 at 4th and every 3 levels (7 at 19th). | lvl=1; db=Antipaladin
5 | Unholy resilience | Your Charisma bonus on all saves from 2nd. | lvl=2; db=Antipaladin
5 | Touch of corruption | From 2nd, 1/2 level + Cha uses a day; a standard-action touch attack that deals 1d6 per two levels and doesn\'t provoke. Heals undead instead. Works with anything that boosts lay on hands, such as [[Extra Lay On Hands]]. | lvl=2; db=Antipaladin
5 | Cruelty | At 3rd and every 3 levels, add a condition to touch of corruption (Fortitude negates the condition, DC 10 + 1/2 level + Cha). See [[ch:touch-of-corruption]]. | lvl=3; db=Antipaladin
5 | Fiendish boon | At 5th, a weapon that gains +1 (rising to +6) or unholy properties for a minute a level, or a fiendish servant that lasts until slain. See [[ch:fiendish-boon]]. | lvl=5; db=Antipaladin
5 | Aura of cowardice | At 3rd, enemies within 10 ft. take –4 on saves against fear, and creatures immune to fear lose that immunity there. | lvl=3; db=Antipaladin
4 | Aura of despair | At 8th, enemies within 10 ft. take –2 on all saves (not stacking with aura of cowardice against fear). Every cruelty and spell DC gets better. | lvl=8; db=Antipaladin
4 | Aura of vengeance | At 11th, spend two smites as a free action to give every ally within 10 ft. smite good with your bonuses. | lvl=11; db=Antipaladin
4 | Channel negative energy | At 4th, spend two touch of corruption uses to channel as a cleric of your level. It harms the living and feeds [[Channel Smite]]. | lvl=4; db=Antipaladin
4 | Spells | Prepared divine spells, 1st to 4th, from the antipaladin list, Cha-based. Caster level is antipaladin level –3. Buffs and litanies: [[Litany of Sloth]], [[Bull\'s Strength]], [[Litany of Vengeance]], [[Unholy Sword]]. | lvl=4; db=Antipaladin
4 | Aura of depravity | At 17th, DR 5/good, and enemies within 10 ft. take –4 on saves against compulsion. | lvl=17; db=Antipaladin
3 | Aura of sin | At 14th, your weapons and attacks against foes within 10 ft. count as evil-aligned for DR. | lvl=14; db=Antipaladin
3 | Plague bringer | At 3rd, diseases don\'t harm you, though you can still carry and spread them. Pairs with the diseased cruelty. | lvl=3; db=Antipaladin
3 | Detect good | At will as the spell, or a move action to check one creature within 60 ft. | lvl=1; db=Antipaladin
2 | Aura of evil | Your aura of evil is as strong as your level; a paladin\'s smite deals double damage to you on the first hit. | lvl=1; db=Antipaladin
1 | Weapon and armor proficiency | Simple and martial weapons, all armor, shields except tower shields. | lvl=1; db=Antipaladin
''')
    c.callout('warning', 'Smite only works on good',
              'If the target is not good, the smite is wasted. Use detect good (a move action on one creature) before you smite anything you are '
              'not sure about. Against neutral and evil foes, your tools are cruelties, auras, litanies and Power Attack. The [[Insinuator]] and '
              '[[Blighted Myrmidon]] change who you can smite, and the Tip of the Spear capstone lets you smite anyone.')
    c.h('Level table (antipaladin 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Antipaladin', casting=True))
    c.p('Source: the antipaladin class table in the reference files. Spells per day only; your Charisma adds bonus spells. A 0 means you get '
        'only the bonus spells for that level.', 'small')
    c.h('Capstones')
    c.p('An antipaladin\'s capstone is unholy champion: DR 10/good, a banishment on good outsiders you hit with a smite, and maximum damage from '
        'touch of corruption and channel negative energy. Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded the capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Tip of the Spear | Three more smites a day, and you can smite any foe regardless of alignment. Fixes the class\'s biggest weakness. | lvl=20; db=Antipaladin; src=Chronicle of Legends
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Str and +4 Cha, or +8 to one. | lvl=20; db=Antipaladin; src=Chronicle of Legends
4 | Unholy champion | The antipaladin\'s own capstone. Maximum touch of corruption and channel damage; banishment only matters against good outsiders. | lvl=20; ref=no
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Antipaladin; src=Chronicle of Legends
3 | With This Sword | One item (your fiendish weapon) becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Antipaladin; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers (all chaotic evil). | lvl=20; db=Antipaladin; src=Chronicle of Legends; ask={ask["leadership"]}
''')
