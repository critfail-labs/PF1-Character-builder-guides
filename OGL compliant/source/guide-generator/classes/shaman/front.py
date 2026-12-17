"""Shaman tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the shaman entries in the class record (builder-ref
text/classes.json). Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A shaman is a full nine-level prepared divine caster who prepares from her own list like a cleric, adds a spontaneous "spirit magic" slot '
        'of every level from her spirit, and learns hexes like a witch. Her main spirit shapes her powers for the whole campaign; from 4th level a '
        'wandering spirit, picked each morning, adds a second set. She heals, curses, controls the field, summons, blasts or fights in the front rank, '
        'and her spirit animal (a familiar) is the conduit for all of it. This tome is meant to be the one book you need to build any shaman: every '
        'class feature, all 17 spirits with their hexes, abilities and manifestations, the general hexes and the witch hexes worth taking, the spirit '
        'animal, rated spells from 0 to 9th, every archetype, feats by role and thirteen Build Paths.',
        'is the earliest shaman level at which a single-classed shaman can take or use the option; for spells, the level at which a shaman can cast '
        'that spell level (spell level N at shaman level 2N – 1).')


def glance(g):
    c = g.chapter('The Shaman at a Glance', 'Who should play one, how a shaman wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Will only', '4 + Int', 'Prepared divine, 0 to 9th, plus spirit magic', 'Wisdom (Cha for spirit abilities)']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Debuffer, buffer and healer first; a blaster, summoner, necromancer or front-line fighter by spirit. Few classes change their '
                     'whole toolbox as often: the wandering spirit swaps every morning.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Will only, 4 + Int skills. Simple weapons, light and medium armor, no shields. A familiar-style '
                        'spirit animal you must keep alive to prepare spells.'],
        ['**Key abilities**', 'Wisdom runs the spells, the hex DCs and Will. Charisma sets the daily uses of most spirit abilities (3 + Cha) and some '
                              'hex durations. Constitution next; Strength only for a melee shaman.'],
        ['**Strengths**', 'Hexes with no daily limit ([[Evil Eye]] every round; [[Misfortune]] and [[Slumber]] on each new foe), a full prepared list, a free spontaneous slot of every '
                          'level from the spirit, and a second spirit that fixes whatever the day needs. Strong at every level from 1st.'],
        ['**Weaknesses**', 'Poor Fortitude and Reflex, no shield, and a fragile spirit animal: if it dies you can\'t prepare spells until you replace '
                           'it (500 gp per level and a day). The shaman list lacks several cleric and druid staples, so read [[ch:spells]] first.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a shaman does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Hexer and debuffer | Misfortune, evil eye, slumber and the spirit curses, every round, never running out. Lore, Heavens and Slums add the strongest curses. The default shaman. | ref=no
5 | Buffer and healer | [[Bless]], [[Aid]], the Life spirit's channel and [[Enhanced Cures]], fortune and ward. Spirit magic gives the Life spirit [[Breath of Life]] and [[Heal]] spontaneously. | ref=no
4 | Controller | [[Hold Person]], [[Stinking Cloud]], [[Solid Fog]], the Heavens patterns and the Overseer's enchantments. | ref=no
4 | Summoner | The Nature spirit's [[Friend to Animals]] casts any summon nature's ally spontaneously; [[Augment Summoning]] and [[Summon Nature's Ally I|summon nature\'s ally]] on the list. | ref=no
4 | Battle shaman | The Battle spirit's aura and [[Battle Master]], or the Mammoth spirit's Strength: medium armor and a two-handed weapon, plus 9th-level spells. | ref=no
3 | Blaster | The elemental spirits add [[Fireball]], [[Wall of Fire]] and the greater-spirit breath and burst powers. | ref=no
3 | Necromancer | The Bones spirit's [[Animate Dead]] as spirit magic and its fear hexes. Strong, slow and table-dependent. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Commune with your spirit animal (1 hour). Pick the wandering spirit for the day\'s threat (Life for a dungeon full of poison, Battle '
                    'for a war, Wind or Heavens for flight) and the wandering hex. Prepare buffs, two control spells and one answer per level; leave '
                    'healing to spirit magic and wands.'],
        ['Round 1', 'Misfortune on the boss, [[Bless]] for the party, or a control spell on a group. A battle shaman starts her battle spirit aura.'],
        ['Round 2+', 'A hex every round when no spell is needed (evil eye on the same foe\'s AC, then its saves). Spirit magic fills the gap when the '
                     'wrong spell is prepared.'],
        ['After the fight', 'Healing hex on each ally (once a day each), a wand of [[Cure Light Wounds]], and [[Restoration, Lesser|lesser restoration]] '
                            'for ability damage.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Wisdom first; Charisma for spirit abilities; Constitution to survive', key='abilities')
    c.bottom('Wisdom runs everything that matters: spell DCs, bonus spells, hex DCs, Will and Perception. Start at 17 or 18 after race. Charisma sets the '
             'daily uses of most spirit abilities (3 + Cha) and a few hex durations, so 12 to 14 is worth it for a Battle, Life or elemental shaman; a '
             'pure hexer can leave it at 10. Constitution 14, Dexterity 12 to 14 for AC in medium armor. Strength only for a melee shaman.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Wisdom**', 'Spell DCs, bonus spells, concentration, hex DCs (10 + 1/2 level + Wis) and Will.'],
        ['4', '**Constitution**', 'Hit points and your poor Fortitude save.'],
        ['3', '**Charisma**', 'Uses a day of most spirit abilities (3 + Cha), the Life spirit\'s channel (1 + Cha), and hexes such as entangling curse and '
                              'confusion curse that last Cha rounds. Arcane Enlightenment adds Cha spells.'],
        ['3', '**Dexterity**', 'AC in light or medium armor, initiative and your poor Reflex save.'],
        ['2', '**Strength**', 'Only for a Battle or Mammoth shaman with a two-handed weapon.'],
        ['2', '**Intelligence**', '4 + Int skills is already decent. The Lore spirit\'s arcane enlightenment needs Int 10 + the spell\'s level to cast '
                                  'its wizard spells, and [[Wisdom of the Ages]] or [[Benefit of Wisdom]] replace Int on skills with Wis.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Hexer or caster', '10', '14', '14', '10', '17', '12', 'Wis 19 after a +2 race. Raise Wis at every increase.'],
        ['Spirit-ability shaman', '8', '12', '14', '10', '17', '15', 'Cha 17 with an aasimar: six uses a day of the spirit ability.'],
        ['Battle shaman', '16', '12', '14', '8', '16', '10', 'Str or Wis +2 from race; alternate increases.'],
        ['Lore shaman', '8', '12', '14', '14', '17', '12', 'Int 14 casts the arcane enlightenment spells up to 4th; raise it later or keep them low.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the shaman entries in the class record. Four races share the strongest one: an extra cleric spell added to '
        'your list each level (human, half-elf, half-orc, vanara), which puts [[Prayer]], [[Shield of Faith]], [[Divine Favor]] and other cleric staples '
        'the shaman list lacks within reach. A race with no shaman entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Human | A flexible +2, a bonus feat at 1st. Favored class: add one cleric spell that isn\'t on the shaman list (at least 1 level below your highest), every level. | abilities=+2 any
5 | Aasimar | Wis and Cha: the best spirit-ability race. Darkvision, energy resistances. No shaman favored class entry. | abilities=+2 Wis, +2 Cha; ask={ask["races"]}
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: the same cleric spell as the human. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: the same cleric spell as the human. | abilities=+2 any
4 | Dwarf | Con and Wis, darkvision, stability; speed never reduced by armor. Favored class: +1/4 natural armor for the spirit animal. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Vanara | Dex and Wis, climb speed. Favored class: the same cleric spell as the human. | abilities=+2 Dex, +2 Wis, –2 Cha; ask={ask["races"]}
4 | Oread | Str and Wis: the natural battle shaman. Slow (20 ft.), acid resistance. No shaman favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha; ask={ask["races"]}
4 | Grippli | Dex and Wis, Small, climb speed. Favored class: add one druid spell that isn\'t on the shaman list. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
4 | Vine Leshy | Con and Wis, Small, plant traits. Favored class (Nature or Wood spirit only): add one druid spell to your list. | abilities=+2 Con, +2 Wis, –2 Int; ask={ask["races"]}
3 | Halfling | No Wisdom, Str –2. Favored class: +1/2 effective level for the spirit animal\'s natural armor, Intelligence and abilities. Halfling luck opens the [[Serendipity Shaman]]. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Changeling | Wis and Cha, natural claws; Con –2. No shaman favored class entry. | abilities=+2 Wis, +2 Cha, –2 Con; ask={ask["races"]}
3 | Kasatha | Dex and Wis with no penalty, four arms. No shaman favored class entry. | abilities=+2 Dex, +2 Wis; ask={ask["races"]}
3 | Undine | Dex and Wis, swim speed, cold resistance. Fits the Waves spirit. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
3 | Tengu | Dex and Wis, a bite, skills. Con –2. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Samsaran | Int and Wis: good for a Lore shaman. Con –2. | abilities=+2 Int, +2 Wis, –2 Con; ask={ask["races"]}
3 | Gnome | No Wisdom. Favored class: 1/6 of a new hex each level (three extra hexes by 18th). | abilities=+2 Con, +2 Cha, –2 Str
2 | Strix | No Wisdom, Cha –2. Favored class: +1/2 effective level for the spirit animal (as the halfling). | abilities=+2 Dex, –2 Cha; ask={ask["races"]}
2 | Shabti | Con and Cha, no Wisdom. Favored class: add one psychic spell to your list. | abilities=+2 Con, +2 Cha; ask={ask["races"]}
2 | Kitsune | No Wisdom. Favored class: 1/6 of a Magical Tail feat, or one sorcerer/wizard enchantment spell added to your list. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
2 | Elf | No Wisdom, Con –2. Favored class: +5 ft. range on one hex (up to +30 ft.). | abilities=+2 Dex, +2 Int, –2 Con
2 | Catfolk | Wis –2. Favored class: +1/6 level for one hex. Cat\'s luck opens the [[Serendipity Shaman]]. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
1 | Wayang | Wis –2. Favored class: an illusion (shadow) or darkness sorcerer/wizard spell. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
''', extra='abilities')
    c.p('Gathlain and ghoran also have a shaman favored class bonus (a druid spell added to the list), but neither has a Wisdom bonus. Races printed only '
        f'in bestiaries, Adventure Paths or regional books are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. A misfortune before the enemy acts is worth twice as much. [3.5e-era, reprinted] | ask={ask["old"]}
4 | Fate's Favored | Every luck bonus you receive is 1 higher. Good with [[Divine Favor]] (from a cleric favored class spell) and a luckstone. |
3 | Magical Lineage | One spell counts as 1 level lower when you add metamagic (not below its own level, by official FAQ). Quickened or extended spirit magic. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Focused Mind | +2 on concentration checks. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Indomitable Faith | +1 Will. Your Will is already good; this makes it great. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Inspired | Once a day, roll twice on a skill or ability check and take the better. |
3 | Fey Hex | Hidden Winter Realm region. Once a day, retry a hex the target just saved against, within 1 minute. A free [[Accursed Hex]] use. |
2 | Starlit Hexer | Worshippers of an Outer God. +1 DC on curse spells. Few shaman staples are curses. |
2 | Spirit Guide | Hidden Fate Goddess only. +2 Knowledge (religion) and it becomes a class skill. Helps toward the Hidden Name 90 Emissary. |
2 | Hedge Magician | 5% off crafting costs. [3.5e-era, reprinted] | ask={ask["old"]}
''')
    c.p('Two traits at 1st level, from different categories (Reactionary is Combat; Fate\'s Favored, Inspired and Indomitable Faith are Faith; Magical '
        'Lineage and Focused Mind are Magic).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Will · 4 + Int skills · 9 levels of spells, spirits and hexes', key='class-features')
    c.bottom('Three things make a shaman: the prepared spell list, the hexes, and the spirits. Your main spirit is permanent and gives hexes, a spirit '
             'ability, greater and true abilities and spirit magic. The wandering spirit (4th) changes every morning and adds a second spirit ability and '
             'spirit magic list, and the wandering hex (6th) borrows one of its hexes. Keep the spirit animal safe: without it you can\'t prepare spells.')
    c.rated('feature', f'''
5 | Spells | Full prepared divine casting to 9th from the shaman list, Wisdom-based, after 1 hour of communion with your spirit animal. | lvl=1; db=Shaman
5 | Hex | A hex at 2nd, 4th, 8th, 10th, 12th, 16th, 18th and 20th, from the general shaman hexes or your spirit\'s list. Standard action, no attack of opportunity; DC 10 + 1/2 level + Wis. See [[ch:hexes]]. | lvl=2; db=Shaman
5 | Spirit | One spirit for life: its spirit ability at 1st, greater version at 8th, true version at 16th, its hexes and its spirit magic spells. See [[ch:spirits]]. | lvl=1; db=Shaman
4 | Spirit magic | One spontaneous slot of each spell level you can cast, for any spell on your spirits\' spirit magic lists (main and wandering). Metamagic lengthens casting time. | lvl=1; db=Shaman
4 | Wandering spirit | Each morning, bond a second spirit: its spirit ability and spirit magic list (not its hexes). Greater version at 12th, true version at 20th. | lvl=4; db=Shaman
4 | Wandering hex | Each morning, borrow one hex from your spirit or wandering spirit; two at 14th. Lost if you change the wandering spirit it came from. | lvl=6; db=Shaman
3 | Spirit animal | A familiar (wizard familiar rules, your shaman level as wizard level) that gains an ability from your spirit and delivers touch spells and hexes from 3rd. You need it to prepare spells. See [[ch:spirit-animal]]. | lvl=1; db=Shaman
3 | Manifestation | At 20th you become your spirit: immunities, resistance 30, free metamagic on your element\'s spells, a daily wish (Lore) or similar. Read your spirit\'s entry. | lvl=20; db=Shaman
3 | Orisons | Prepared 0-level spells, cast at will: [[Guidance]], [[Detect Magic]], [[Stabilize]]. | lvl=1; db=Shaman
2 | Weapon and armor proficiency | Simple weapons, light and medium armor. No shields. | lvl=1; db=Shaman
''')
    c.callout('warn', 'If your spirit animal dies',
              'You can\'t prepare new spells or use spirit magic until it is replaced: a ritual of 8 hours, after 24 hours, with 500 gp of components per '
              'shaman level. The new animal must be the same kind of creature. Spend on its defence ([[ch:spirit-animal]]) and keep it out of area '
              'spells.')
    c.callout('note', 'Spirits and oracle mysteries',
              'If you also take levels in a class with a mystery (the oracle), your spirit and mystery must match. With GM approval you may change one of '
              'them to make them conform.')
    c.h('Level table (shaman 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Shaman', casting=True))
    c.p('Source: the shaman class table in the reference files. Spirit magic adds one slot of each spell level you can cast on top of these numbers.',
        'small')
    c.h('Capstones')
    c.p('Your class capstone is manifestation. Chronicle of Legends lets a 20th-level character take one of the capstones below in its place. A character '
        'who traded the capstone away through an archetype (the Animist and Crystal Tender replace manifestation) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Wis is +4 on every spell and hex DC and more bonus spells. Beats most manifestations. | lvl=20; db=Shaman; src=Chronicle of Legends
4 | Hex Mastery | One grand witch hex (eternal slumber, forced reincarnation, death curse and others). Strong, but the right manifestation may be better. | lvl=20; db=Shaman; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Shaman; src=Chronicle of Legends
3 | Arch-Familiar | +5 Int for your spirit animal and 12 spell levels of spell-like abilities from your own spells (three daily greater invisibility, say). | lvl=20; db=Shaman; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Shaman; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Shaman; src=Chronicle of Legends; ask={ask["leadership"]}
''')
    c.p('The best manifestations (Lore: a wish a day; Life: immunities and no death until twice Con; Heavens: Wis on all saves and automatic crit '
        'confirmation; Battle: full attack and move) compete with Perfect Body. The elemental manifestations (resistance 30 and free metamagic on one '
        'element) are weaker.', 'small')
