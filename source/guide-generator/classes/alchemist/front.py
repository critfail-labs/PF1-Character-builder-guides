"""Alchemist tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the alchemist entries in the alchemist class text
(bq.py class Alchemist --text). Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An alchemist is a 3/4-BAB Intelligence class with d8 hit points, 4 + Int skills and three tools no one else has: bombs (a ranged touch attack '
        'that scales by 1d6 every odd level and adds Int to damage), a mutagen (+4 to a physical score and natural armor for minutes per level) and '
        'extracts (personal spells from 1st to 6th level, drunk like potions). Every even level brings a discovery that changes one of the three. It '
        'can be the party\'s blaster, a mutated melee brute, a sneak-attacking vivisectionist, a healer, a summoner or a skill expert. This tome is meant '
        'to be the one book you need to build any alchemist: every class feature and capstone, how bombs, mutagens and extracts work, all '
        'discoveries and anointings, every archetype, extracts 1st to 6th, feats by role with plans to 20th, and thirteen Build Paths.',
        'is the earliest alchemist level at which a single-classed alchemist can take or use the option. Discoveries come at 2nd and every even level; a '
        'discovery\'s Lvl is its minimum level from the text, or 2nd. Extracts: 1st level from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th '
        'from 13th, 6th from 16th.')


def glance(g):
    c = g.chapter('The Alchemist at a Glance', 'Who should play one, how an alchemist wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Extracts', 'Key abilities'],
            [['d8', '3/4', 'Fort, Ref', '4 + Int', 'Prepared, personal, 1st to 6th (Int)', 'Int, then Dex or Str, then Con']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Ranged striker first: bombs hit touch AC, splash, and change damage type with discoveries. Then melee brute (mutagen and natural '
                     'attacks), sneak attacker (vivisectionist), healer (chirurgeon and infusions) or summoner. Out of combat: Craft (alchemy), '
                     'Disable Device, Perception, Use Magic Device, Knowledge and Spellcraft.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Reflex, 4 + Int skills. Simple weapons and bombs, light armor, no shields. Throw Anything '
                        'and Brew Potion free at 1st.'],
        ['**Key abilities**', 'Intelligence runs bombs (uses, damage and DC), extracts and skills. Dexterity aims bombs and gives AC. A melee '
                              'alchemist trades Dex for Strength. Constitution for hit points.'],
        ['**Strengths**', 'Damage from 1st level that hits touch AC, more bombs than most fights need, energy types for every resistance, self-buffs '
                          'from the wizard\'s best list ([[Shield]], [[Haste]], [[Greater Invisibility]], [[Polymorph]]), and discoveries that '
                          'reshape the class.'],
        ['**Weaknesses**', 'Extracts affect only you unless you take [[Infusion]]. One bomb a round until [[Fast Bombs]] at 8th. Medium BAB, '
                           'light armor, and few answers to spell resistance-free control the way a wizard has. Bombs provoke when thrown.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an alchemist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Bomber | Bombs are the best low-level damage in the game: a ranged touch attack for 1d6 + Int at 1st, 10d6 + Int at 19th, with [[Fast Bombs]] from 8th for a full attack of them. Discoveries add stagger, smoke, nausea and dispelling. | ref=no
4 | Mutagen brute | [[Feral Mutagen]] gives two claws and a bite, the mutagen gives +4 Str, and extracts like [[Enlarge Person]] and [[Haste]] stack on top. A real front-liner by 4th. | ref=no
4 | Sneak attacker | The [[Vivisectionist]] trades bombs for full sneak attack and keeps extracts like [[Greater Invisibility]] and [[Displacement]]. | ref=no
4 | Skill expert and face | Int-based skills, Disable Device, Use Magic Device, Knowledge with the [[Mindchemist]], and social skills with the [[Interrogator]]. | ref=no
3 | Healer | The [[Chirurgeon]] shares cure extracts, gets breath of life at 10th, and [[Infusion]] hands buffs to the party. Good, but slower than a cleric. | ref=no
3 | Controller | Smoke, stink, tanglefoot and confusion bombs. Works, but the saves are single-target or small areas, and the DCs grow slowly. | ref=no
3 | Summoner | The [[Preservationist]] adds summon nature\'s ally extracts that reach IV at 8th and IX at 18th. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'An hour to brew the day\'s extracts (1 minute each; keep some slots open to mix later). Brew a fresh mutagen if you used yours. '
                    'Drink the hour-long buffs: [[False Life]], later [[Greater False Life]] and [[Nondetection]].'],
        ['Round 1', 'A bomber throws: the first bomb often decides the fight. A brute drinks the mutagen (a standard action; with [[Persistent Mutagen]] '
                    'at 14th it lasts all day). Later: [[Haste]] or [[Greater Invisibility]] first.'],
        ['Round 2+', 'One bomb a round until [[Fast Bombs]] at 8th, then a full attack of them. A brute full-attacks with claws and bite.'],
        ['After the fight', 'Cure extracts on yourself, or infused ones for allies. A wand of [[Cure Light Wounds]] works for you without Use Magic '
                            'Device because the spell is on your formulae list.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first, then your weapon\'s ability, then Constitution', key='abilities')
    c.bottom('Intelligence 16 to 18 after race for every alchemist: it adds to bomb damage, bomb uses and DCs, gives bonus extracts and skill ranks. A bomber '
             'then wants Dex 14 to 16 and Con 14. A melee alchemist puts Str first and Int second. Wis and Cha can sit at 8 to 12.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Bomb damage, bombs per day, bomb and discovery DCs, bonus extracts, skill ranks, and the Int 10 + level needed to make an '
                                  'extract (Int 16 for 6th-level extracts).'],
        ['4', '**Dexterity** (bomber) or **Strength** (melee)', 'Bombs use Dex for attack rolls (ranged touch). A brute with feral mutagen wants Str for '
                                                                 'attack and damage; the mutagen adds +4 to one of them.'],
        ['4', '**Constitution**', 'Hit points on a d8, and Fortitude. Bombs provoke, so you will take hits.'],
        ['2', '**Wisdom**', 'Will (your weak save) and Perception. A Dex mutagen lowers Wis by 2.'],
        ['1', '**Charisma**', 'Use Magic Device is a class skill but Charisma-based. An interrogator or face keeps 12; others dump it.'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Bomber', '8', '16', '14', '17', '11', '8', 'Int 19 after a +2 race. Raise Int at every increase.'],
        ['Mindchemist or skill expert', '8', '14', '14', '18', '12', '8', 'Int 20 after a +2 race; the cognatogen adds more.'],
        ['Mutagen brute (Str)', '17', '13', '14', '14', '11', '8', 'Str 19 after a +2 race, Int 14 for bombs and extracts.'],
        ['Vivisectionist (Dex)', '12', '16', '14', '16', '10', '8', 'Dex 18 after a +2 race; finesse weapons.'],
        ['Interrogator or face', '8', '14', '14', '17', '12', '12', 'Int 19 after a +2 race; Cha for Use Magic Device and talk.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the alchemist entries in the reference files (the alchemist class text). A race with no alchemist entry takes '
        '+1 hit point or +1 skill rank a level. The extra formula (human, elf, halfling, svirfneblin) must be at least one level below your highest.',
        'small')
    c.rated('race', f'''
5 | Human | A bonus feat and a flexible +2 (put it in Int). Favored class: one extra formula a level, which fills your formula book for free. | abilities=+2 any
5 | Tiefling | Dex and Int, the two scores a bomber wants, and darkvision. Favored class: +1/2 bomb damage, so +10 by 20th. The bomber\'s race. | abilities=+2 Dex, +2 Int, –2 Cha
4 | Half-Orc | A flexible +2 and darkvision. Favored class: +1/2 bomb damage (or the Horror Adventures bonus to break objects in a Str mutagen). Good for a bomber or a brute. | abilities=+2 any
4 | Hobgoblin | Dex and Con with no penalty, darkvision. Favored class: +1/2 bomb a day. Strong bomber or brute chassis. | abilities=+2 Dex, +2 Con
4 | Ratfolk | Dex and Int, Small (+1 attack and AC). Favored class: 1/6 of a discovery a level, so three extra discoveries by 18th. | abilities=+2 Dex, +2 Int, –2 Str
3 | Elf | Dex and Int, but –2 Con on a d8 class. Favored class: an extra formula. | abilities=+2 Dex, +2 Int, –2 Con
3 | Half-Elf | A flexible +2. Favored class: +1 ft. bomb range, which only matters at 5 picks. Take the hit point or skill rank instead. | abilities=+2 any
3 | Ifrit | Dex and Cha, fire resistance. Favored class: +1/2 bomb damage. No Int bonus. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Vanara | Dex and Wis, climb speed. Favored class: +1/2 bomb damage. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Catfolk | Dex and Cha. Favored class: 1/6 of a discovery a level. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Gnome | Con and Cha, Small. Favored class: +1/2 bomb a day. | abilities=+2 Con, +2 Cha, –2 Str
3 | Kobold | Dex, Small. Favored class: +1/2 bomb a day. Weak Str and Con. | abilities=+2 Dex, –4 Str, –2 Con
3 | Goblin | +4 Dex, Small, and goblin-only discoveries ([[Rocket Bomb]], [[Fire Brand]]). Favored class: fire resistance (weak). | abilities=+4 Dex, –2 Str, –2 Cha
3 | Wyrwood | Dex and Int, Small construct. Favored class: lowers the mutagen\'s mental penalty by 1/5 a level. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Orc | +4 Str for a brute; –2 Int hurts. Favored class: +10 minutes of mutagen a level. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
3 | Sylph | Dex and Int. No alchemist favored class entry. | abilities=+2 Dex, +2 Int, –2 Con
2 | Dwarf | Con and Wis, slow speed. Favored class: +1/4 mutagen natural armor. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Halfling | Dex and Cha, Small. Favored class: an extra formula. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Grippli | Dex and Wis, Small, toxic skin. Favored class: +1/4 toxic skin use. The [[Bogborn Alchemist]]\'s race. | abilities=+2 Dex, +2 Wis, –2 Str
''', extra='abilities')
    c.p(f'Races printed only in bestiaries or regional books (ratfolk, catfolk, kobold, goblin, wyrwood, grippli, vanara) are Ask Your GM #{ask["races"]}.',
        'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Firebug | +1 trait bonus on attacks with thrown splash weapons and alchemist bombs. A bomber\'s first trait. |
4 | Reactionary | +2 initiative. Bombs reward acting first. |
4 | Focused Burn | +1 fire damage per 2d6 of fire on a direct hit. Only fire bombs. |
3 | Meticulous Concoction | Once a day, +2 DC on one bomb, or 2 more rounds on one extract. |
3 | Enduring Mutagen | +1 minute per level on your mutagen. Small. |
3 | Clever Wordplay | Use Int for one Cha skill: Diplomacy, Bluff or Intimidate for a face, or Use Magic Device. |
3 | Indomitable Faith | +1 Will, your weak save. |
3 | Deft Dodger | +1 Reflex. |
3 | Alchemical Prodigy | Your extracts last as if you were one level higher. Hidden Elixir Land only. | ask={ask['regional']}
2 | Cross-Knowledge | Once a day, +1 caster level on an extract that is also on the wizard list. |
2 | Accelerated Drinker | Drink a potion as a move action. An official FAQ says it does not work on extracts. |
2 | Magical Knack | +2 caster level in one class, never above your Hit Dice. Whether it applies to extracts is a GM call. | ask={ask['knack']}
2 | Unstable Mutagen | Once a day, a mutagen with a random benefit or drawback. |
''')
    c.p('Two traits at 1st level, from different categories: Firebug, Reactionary, Deft Dodger and Accelerated Drinker are Combat; Focused Burn, '
        'Meticulous Concoction, Enduring Mutagen, Cross-Knowledge, Magical Knack and Unstable Mutagen are Magic; Clever Wordplay is Social; Indomitable '
        'Faith is Faith; Alchemical Prodigy is Region.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Ref · 4 + Int skills · extracts 1st to 6th', key='class-features')
    c.bottom('Bombs, extracts and discoveries are the class; the mutagen decides whether you can fight in melee. Everything poison-related is minor, '
             'which is why so many archetypes trade it away. See [[ch:engine]] for how bombs, mutagens and extracts work in play.')
    c.rated('feature', '''
5 | Bomb | Class level + Int bombs a day. A standard action that provokes: a ranged touch attack (20 ft. range increment) for 1d6 fire + Int, +1d6 at every odd level, with splash equal to the minimum damage (Reflex half, DC 10 + 1/2 level + Int). Counts as a weapon for Point-Blank Shot and Weapon Focus. | lvl=1; db=Alchemist
5 | Alchemy | Extracts: prepared, Int-based, drunk as a standard action, affecting only you. Your level is the caster level. You need Int 10 + the extract\'s level. +class level on Craft (alchemy) for alchemical items, and you can identify potions. Spell-trigger items on your list work for you. | lvl=1; db=Alchemist
5 | Discovery | At 2nd and every even level to 18th. Bomb types, mutagen upgrades, infusion, extra limbs, wings and more. See [[ch:discoveries]]. | lvl=2; db=Alchemist
4 | Mutagen | +4 alchemical bonus to Str, Dex or Con and +2 natural armor for 10 minutes a level, with –2 to the paired mental score. 1 hour to brew, a standard action to drink, one dose at a time. Essential for a melee alchemist, a defensive boost for a bomber. | lvl=1; db=Alchemist
4 | Persistent mutagen | At 14th, the mutagen lasts 1 hour a level: one dose covers the adventuring day. | lvl=14; db=Alchemist
4 | Grand discovery | At 20th, two normal discoveries and one grand discovery. | lvl=20; db=Alchemist
3 | Throw Anything | The feat, free at 1st, and Int to damage with every splash weapon (already in bomb damage). Meets the prerequisite of several feats. | lvl=1; db=Alchemist
2 | Brew Potion | The feat, free, for any formula you know up to 3rd level, at your alchemist level. Useful for cheap cure potions; most archetypes trade it away happily. | lvl=1; db=Alchemist
2 | Poison resistance | +2 on saves against poison at 2nd, +4 at 5th, +6 at 8th, immunity at 10th. Immunity matters; the rest is minor. | lvl=2; db=Alchemist
2 | Poison use | At 2nd, never poison yourself when applying poison. | lvl=2; db=Alchemist
2 | Swift alchemy | At 3rd, alchemical items take half the time, and poison goes on a weapon as a move action. | lvl=3; db=Alchemist
2 | Swift poisoning | At 6th, apply poison as a swift action. Only for a poisoner. | lvl=6; db=Alchemist
1 | Instant alchemy | At 18th, craft an alchemical item as a full-round action and apply poison as an immediate action. | lvl=18; db=Alchemist
1 | Weapon and armor proficiency | Simple weapons and bombs, light armor, no shields. | lvl=1; db=Alchemist
''')
    c.callout('tip', 'Bomb damage, by level',
              'A direct hit deals 1d6 + Int at 1st, 2d6 at 3rd, 3d6 at 5th and so on to 10d6 at 19th. Only one die counts on a critical hit (the extra dice '
              'are not multiplied), and the same goes for Vital Strike. Splash is the minimum (2d6 + 4 splashes for 6). [[Point-Blank Shot]] adds +1 '
              'damage (an official FAQ confirms it) and +1 to hit within 30 ft.')
    c.h('Level table (alchemist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Alchemist', casting=True))
    c.p('Source: the alchemist class table in the reference files. Extracts per day only; your Intelligence adds bonus extracts as a wizard\'s does.',
        'small')
    c.h('Capstones')
    c.p('An alchemist\'s capstone is the grand discovery. Chronicle of Legends lets you take one of the capstones below in its place; the alchemist entry '
        'there also offers Vast Explosions. A character who traded a capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Int is +4 to bomb damage and +4 to every DC. | lvl=20; src=Chronicle of Legends; db=Alchemist
4 | Grand discovery | The class\'s own: two normal discoveries and a grand one ([[True Mutagen]], [[Philosopher\'s Stone]], [[Awakened Intellect]]). See [[ch:discoveries]]. | lvl=20; ref=no; ask={ask["grand"]}
4 | Vast Explosions | Bomb damage +3d6. A bomber\'s capstone: 13d6 + Int a bomb. | lvl=20; src=Chronicle of Legends; db=Alchemist
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Alchemist
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Alchemist
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Alchemist; ask={ask["leadership"]}
''')
