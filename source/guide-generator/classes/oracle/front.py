"""Oracle tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Favored class bonuses are the oracle entries in the class text (text/classes.json index 39, dump in /tmp/ora/class.txt). Race ability
modifiers are from the race records in builder-ref. Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An oracle is a spontaneous divine caster with nine spell levels: the whole cleric list to choose from, cast from Charisma, with few '
        'spells known but more spells a day than a cleric. A mystery shapes everything else: its class skills, a bonus spell at every even '
        'level and a menu of revelations, powers that can make an oracle a healer, a front-line warrior, a blaster, a face or a seer. A curse '
        'comes with it, a drawback that grows into a benefit. This tome is meant to be the one book you need to build any oracle: every class '
        'feature and capstone, all 34 mysteries with their best revelations, all 41 curses, all 26 archetypes, feats with plans to 20th, rated '
        'spells from 0 to 9th, and thirteen Build Paths, from the life healer and the battle oracle to the heavens controller, the lore oracle '
        'who fights with Charisma, the wind oracle who flies, the bone caller and the dual-cursed fortune breaker.',
        'is the earliest oracle level at which a single-classed oracle can take or use the option. An oracle casts 1st-level spells from 1st, '
        'and each new spell level at every even level after that: 2nd from 4th, 3rd from 6th, up to 9th from 18th. Revelations come at 1st, '
        '3rd, 7th, 11th, 15th and 19th; a revelation marked 7th or 11th can\'t be taken before that level.')


def glance(g):
    c = g.chapter('The Oracle at a Glance', 'Who should play one, how an oracle wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Will', '4 + Int', 'Spontaneous divine, 0 to 9th', 'Charisma']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Whatever your mystery makes you: healer, buffer, front-line warrior, blaster, controller or face. The cleric list gives every '
                     'oracle healing and condition removal; the mystery gives the rest.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Will only. Simple weapons, light and medium armor, shields (not tower shields); some revelations add '
                        'martial weapons and heavy armor. 4 + Int skills, plus four or so class skills from the mystery.'],
        ['**Key abilities**', 'Charisma runs spells, bonus spells, DCs and almost every revelation. Constitution next (two bad saves). '
                              'Strength or Dexterity only for a battle oracle.'],
        ['**Strengths**', 'More spells a day than a cleric, and any spell known cast from any slot. Every cure (or inflict) spell is known free. '
                          'Revelations are strong from 1st: Charisma to AC, armor spells, an animal companion, martial weapons, flight at 7th.'],
        ['**Weaknesses**', 'Few spells known (two 1st-level spells at 1st, never more than five of a level): every pick must count. Spell levels '
                           'come a level later than a cleric\'s. Poor Fortitude and Reflex. The curse hurts at low level.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an oracle does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Healer and support caster | The cure spells are free, so every slot is a heal; the [[Life]] mystery adds channel, life link and the best healing revelations. Buffs and condition removal from the cleric list. | ref=no
5 | Charisma-armored caster | Sidestep secret ([[Lore]]) or prophetic armor ([[Lunar]]) put Charisma on AC and Reflex; with an armor revelation, an oracle in no armor has the best AC in the party. | ref=no
4 | Battle oracle | [[Battle]] gives martial weapons, heavy armor, Weapon Focus and better initiative; [[Divine Favor]], [[Divine Power]] and [[Righteous Might]] do the rest. | ref=no
4 | Controller | [[Heavens]] (color spray and pattern spells that beat high Hit Dice), [[Time]] (haste, slow, time hop) and [[Dark Tapestry]] (confusion). | ref=no
4 | Summoner or companion | [[Nature]] or [[Lunar]] give an animal companion at full level; [[Nature]] adds the summon nature\'s ally spells. | ref=no
3 | Blaster | [[Flame]], [[Wind]] and [[Waves]] add arcane blasts and spell riders; the cleric list itself is short on damage. | ref=no
3 | Face | Charisma is your casting score, so Diplomacy and Bluff come free; [[Intrigue]] and the [[Lore]] mystery\'s lore keeper add more. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Nothing to prepare. Use your hour-a-day armor revelation (coat of many stars, spirit shield, air barrier) in 1-hour blocks '
                    'when you expect a fight.'],
        ['Round 1', 'A party buff ([[Bless]], [[Prayer]], later [[Blessing of Fervor]]) or control ([[Color Spray]] for heavens, [[Command]]); a battle '
                    'oracle casts [[Divine Favor]] and closes in.'],
        ['Round 2+', 'Fix what went wrong ([[Remove Fear]], [[Breath of Life]], [[Freedom of Movement]]) or use your revelation. Any slot can '
                     'become a cure spell, because you know them all.'],
        ['After the fight', 'Heal with a wand of [[Cure Light Wounds]] or a channel (life). Keep your slots for the next fight.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first; then Constitution and Dexterity', key='abilities')
    c.bottom('Charisma 18 to 20 after race: it runs spells, DCs, bonus spells and almost every revelation, and with sidestep secret or '
             'prophetic armor it is your AC and Reflex too. Constitution 14 for two bad saves. A battle oracle wants Strength 16 and settles for '
             'Charisma 14 to 16. Intelligence and Wisdom are dump stats, but Wisdom is your Will and Perception.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs and bonus spells, revelation uses and DCs, Diplomacy and Bluff; AC and Reflex with sidestep secret or '
                              'prophetic armor.'],
        ['4', '**Constitution**', 'Hit points and your Fortitude, a bad save.'],
        ['3', '**Dexterity**', 'AC, initiative and Reflex. Skip it if your mystery gives Charisma to AC.'],
        ['3', '**Strength**', 'Only for a battle oracle: attacks, damage and carrying heavy armor.'],
        ['2', '**Wisdom**', 'Will (already good), Perception and Sense Motive. Spells that name Wisdom use it (Ask Your GM).'],
        ['1', '**Intelligence**', 'Skill ranks. 4 + Int is enough with Int 10.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Caster', '8', '14', '14', '10', '10', '18', 'Cha 20 after a +2 race.'],
        ['Charisma to AC', '8', '10', '16', '10', '10', '18', 'Cha 20 after a +2 race; Dex doesn\'t matter.'],
        ['Battle oracle', '16', '12', '14', '8', '10', '16', 'Str 18 or Cha 18 after a +2 race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.p(f'Your Wisdom-keyed spells such as [[Spiritual Weapon]] use Wisdom unless your GM lets an oracle use Charisma (Ask Your GM '
        f'#{ask["wisdom"]}).', 'small')
    c.h('Races')
    c.p(f'Favored class bonuses below are the oracle entries in the oracle class text. A race with no entry takes +1 hit point or +1 skill rank '
        f'a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books or '
        f'campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: one more spell known, at least one level below your highest. The best bonus for a class with few spells known. | abilities=+2 any
5 | Half-Elf | A flexible +2. Favored class: the same extra spell known as the human; or (Horror Adventures) +1/2 use a day of a revelation used 3 + Cha times a day. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision. Favored class: the human\'s extra spell known. | abilities=+2 any
4 | Aasimar | Wis and Cha. Favored class: +1/6 oracle level for one revelation. | abilities=+2 Wis, +2 Cha
4 | Merfolk | Dex, Con and Cha, but legs only by magic. Favored class: the extra spell known. Aquatic campaigns. | abilities=+2 Dex, +2 Con, +2 Cha
4 | Changeling | Wis and Cha. Favored class: +1/2 oracle level for your curse, so its benefits come sooner. | abilities=+2 Wis, +2 Cha, –2 Con
4 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat, or a smaller nonproficiency penalty with one weapon. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Ifrit | Dex and Cha. Favored class: +1/6 oracle level for one revelation. A flame oracle. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Catfolk | Dex and Cha. Favored class: the extra spell known. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Halfling | Dex and Cha, Small. Favored class: +1/2 oracle level for your curse. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Gnome | Con and Cha, Small. Favored class: +1/2 oracle level for your curse. | abilities=+2 Con, +2 Cha, –2 Str
3 | Nagaji | Str and Cha: a battle oracle. Favored class: +1/6 oracle level for one revelation. | abilities=+2 Str, +2 Cha, –2 Int
3 | Dhampir | Dex and Cha. Favored class: +1/2 damage on negative energy spells. Cure spells hurt a dhampir: take inflict spells. | abilities=+2 Dex, +2 Cha, –2 Con
2 | Elf | Dex and Int. Favored class: +1/6 oracle level for one revelation. No Charisma. | abilities=+2 Dex, +2 Int, –2 Con
2 | Dwarf | Con and Wis, –2 Cha. Favored class: a smaller nonproficiency penalty with one weapon. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Tengu | Dex and Wis. Favored class: +1/2 oracle level for your curse. | abilities=+2 Dex, +2 Wis, –2 Con
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Fate\'s Favored | +1 to every luck bonus: [[Divine Favor]], [[Divine Power]], [[Prayer]] and the luck spells. |
4 | Magical Lineage | Metamagic on one chosen spell costs one level less (not below the spell's own level, official FAQ). |
4 | Reactionary | +2 initiative. |
3 | Deft Dodger | +1 Reflex, a bad save. |
3 | Focused Mind | +2 on concentration checks. |
3 | Sacred Conduit | +1 on the DC of your channel energy. For a life oracle. |
3 | Armor Expert | –1 armor check penalty: for a battle oracle in heavy armor. |
3 | Heirloom Weapon | Proficiency with one weapon and a small bonus: a martial weapon for an oracle without skill at arms. |
2 | Indomitable Faith | +1 Will. Your Will is already good. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Deft Dodger and Armor Expert are Combat; Magical Lineage and Focused Mind '
        'are Magic; Fate\'s Favored, Sacred Conduit and Indomitable Faith are Faith; Heirloom Weapon is Equipment.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Will · 4 + Int skills · spells 0 to 9th', key='class-features')
    c.bottom('Everything an oracle does comes from three choices made at 1st level and never changed: the mystery (class skills, bonus spells and '
             'which revelations you can take), the curse (a drawback that grows into a benefit) and your first revelation. Pick the mystery for '
             'its revelations, the curse for the smallest drawback at your table, and spend spells known on spells that matter every day.')
    c.rated('feature', '''
5 | Spells | Spontaneous divine spells, 0 to 9th, from the cleric list, Charisma-based. Few known: 2 first-level spells at 1st, never more than 5 of a level. More spells a day than a cleric. | lvl=1; db=Oracle
5 | Cure or inflict spells | Choose at 1st: every cure spell (or every inflict spell) is added to your spells known as soon as you can cast it, free. | lvl=1; db=Oracle
5 | Revelation | A power from your mystery\'s list at 1st, 3rd, 7th, 11th, 15th and 19th. Most use Charisma. Rated in [[ch:mysteries]]. | lvl=1; db=Oracle
5 | Mystery | Class skills, a bonus spell known at 2nd and every even level, the revelation list and a final revelation. Rated in [[ch:mysteries]]. | lvl=1; db=Oracle
4 | Mystery spell | A bonus spell known from your mystery\'s list at 2nd and every even level. They can\'t be swapped. | lvl=2; db=Oracle
3 | Spell swap | At 4th and every even level, swap one spell known for another of the same level. | lvl=4; db=Oracle
3 | Oracle\'s curse | A drawback that grows into a benefit at 5th, 10th and 15th. It counts your oracle level plus half your other levels. Rated in [[ch:curses]]. | lvl=1; db=Oracle
4 | Final revelation | Your mystery\'s 20th-level power. Rated with each mystery. | lvl=20; db=Oracle
3 | Orisons | 0-level spells cast at will. | lvl=1; db=Oracle
3 | No divine focus | You never need a divine focus for spells that list one. | lvl=1; db=Oracle
2 | Weapon and armor proficiency | Simple weapons, light and medium armor and shields (not tower shields). Skill at arms (battle, metal) adds martial weapons and heavy armor. | lvl=1; db=Oracle
''')
    c.h('Level table (oracle 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Oracle', casting=True))
    c.p('Source: the oracle class table in the reference files. Spells per day; your Charisma adds bonus spells. Spells known are fixed by the '
        'class table and do not grow with Charisma.', 'small')
    c.table(['Oracle level', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '12', '14', '16', '18', '20'], [
        ['0-level known', '4', '5', '5', '6', '6', '7', '7', '8', '8', '9', '9', '9', '9', '9', '9'],
        ['Highest spell level known', '1st', '1st', '1st', '2nd', '2nd', '3rd', '3rd', '4th', '4th', '5th', '6th', '7th', '8th', '9th', '9th'],
        ['Spells known, 1st and up', '2', '2', '3', '4', '6', '7', '10', '11', '14', '15', '20', '24', '28', '31', '34'],
    ], [0.22] + [0.052] * 15, title='Spells known (before mystery spells and the free cures)')
    c.h('Capstones')
    c.p('An oracle\'s capstone is the final revelation of the mystery. Chronicle of Legends lets you take one of the capstones below in its place. '
        'A character who traded the capstone away through an archetype (cyclopean seer, elementalist, enlightened philosopher, planar oracle, '
        'river soul, shigenjo, tree soul) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +8 Charisma is +4 DC and AC for a sidestep oracle. | lvl=20; db=Oracle; src=Chronicle of Legends
4 | Final revelation | The oracle\'s own capstone. Strong for lore (wish once a day), heavens, life and time; weak for many others. | lvl=20; ref=no
4 | Deep Magics | One more spell known at each spell level. Big for a class with few spells known. | lvl=20; db=Oracle; src=Chronicle of Legends
4 | Diverse Mysteries | Two revelations from another mystery (you must meet their prerequisites). Wings, an armor revelation or sidestep secret. | lvl=20; db=Oracle; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Oracle; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Oracle; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Oracle; src=Chronicle of Legends; ask={ask["leadership"]}
''')
