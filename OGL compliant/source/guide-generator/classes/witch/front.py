"""Witch tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Favored class bonuses are the witch entries in the class record (builder-ref text/classes.json); race scores are from the race records.
Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A witch is a full nine-level prepared arcane caster who keeps her spells in her familiar instead of a spellbook, adds a patron\'s spells to '
        'her list every other level, and learns hexes: curses and blessings she can use again and again without spending a spell. She runs on '
        'Intelligence, has a d6 Hit Die, 1/2 BAB and no armor, and she wins fights by taking enemies out of them: slumber, misfortune, evil eye '
        'and the curse spells on her list. This tome is meant to be the one book you need to build any witch: every class feature, all the hexes, '
        'major hexes and grand hexes, every patron with its spells, the familiar, rated spells from 0 to 9th, every archetype, feats by role and '
        'fourteen Build Paths.',
        'is the earliest witch level at which a single-classed witch can take or use the option; for spells, the level at which a witch can cast '
        'that spell level (spell level N at witch level 2N – 1). Major hexes are 10th, grand hexes 18th.')


def glance(g):
    c = g.chapter('The Witch at a Glance', 'Who should play one, how a witch wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d6', '1/2', 'Will only', '2 + Int', 'Prepared arcane, 0 to 9th, from the familiar', 'Intelligence']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Debuffer and controller first; then healer, enchanter, necromancer, blaster or crafter by patron, hexes and archetype. The '
                     'hexes make her useful every round from 1st level to 20th.'],
        ['**Chassis**', 'd6 Hit Die, 1/2 BAB, good Will only, 2 + Int skills. Simple weapons, no armor. A familiar that holds every spell you '
                        'know: if it dies you lose access to those spells until you replace it.'],
        ['**Key abilities**', 'Intelligence runs the spells, the hex DCs (10 + 1/2 level + Int), skill points and most hex durations. '
                              'Constitution and Dexterity next. Strength and Charisma are dump scores for most witches.'],
        ['**Strengths**', 'Hexes with no daily limit: [[Slumber]] and [[Misfortune]] on each new foe, [[Evil Eye]] every round, [[Cackle]] to '
                          'stretch them. A strong curse-and-control list ([[Ill Omen]], [[Hold Person]], [[Stinking Cloud]], [[Baleful '
                          'Polymorph]]) plus healing. Nine spells from a patron of your choice.'],
        ['**Weaknesses**', 'The weakest chassis in the game: d6, no armor, poor Fortitude and Reflex. Most hexes reach only 30 feet, so you '
                           'stand closer to the fight than a wizard does. Your familiar is your spellbook and walks around on legs.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a witch does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Hexer and debuffer | Slumber, misfortune and evil eye every round without spending a spell; agony and retribution at 10th; Split Hex doubles the targets. The default witch. | ref=no
5 | Controller | [[Sleep]], [[Glitterdust]], [[Web]], [[Stinking Cloud]], [[Black Tentacles]], [[Solid Fog]] and the curse spells. | ref=no
4 | Healer | [[Healing]] and [[Major Healing]] hexes, cure spells on the list, the [[Hedge Witch]]'s spontaneous cures and [[Life Giver]] at 18th. | ref=no
4 | Enchanter | [[Charm Person]], [[Hold Person]], [[Suggestion]], [[Dominate Person]], the Enchantment patron and the [[Seducer]]. | ref=no
3 | Necromancer | The [[Gravewalker]] and the Plague or Occult patron: animate dead and control undead from the patron list. | ref=no
3 | Blaster | The [[Ley Line Guardian]], the Elements, Winter or Storms patron, or the [[Havocker]]'s kinetic blast. Thin until patron spells arrive. | ref=no
2 | Melee | Only the [[White-Haired Witch]] makes it work: a grappling hair attack with Int to damage. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Commune with your familiar (1 hour, after 8 hours of sleep). Prepare two control spells per level, [[Mage Armor]] for '
                    'yourself, one buff and one answer ([[Dispel Magic]], [[Remove Curse]]). Leave the healing to the healing hex and wands.'],
        ['Round 1', '[[Misfortune]] on the boss, then a save spell, or [[Slumber]] on the most dangerous foe. A controller opens with an area spell.'],
        ['Round 2+', 'A hex every round: [[Evil Eye]] on saves or AC, [[Cackle]] (move action) to keep misfortune and evil eye going, slumber on a '
                     'second foe.'],
        ['After the fight', 'The [[Healing]] hex on each ally (once a day each) and a wand of [[Cure Light Wounds]].'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; Constitution and Dexterity to survive', key='abilities')
    c.bottom('Intelligence runs everything: spell DCs, bonus spells, hex DCs, hex durations (charm, evil eye, waxen image) and skill points. '
             'Start at 18 to 20 after race. Then Constitution and Dexterity, because you have a d6 and no armor. Wisdom helps Will and Perception. '
             'Strength and Charisma can be 8, except for a [[Hex Channeler]] (channel uses Cha) or a [[Seducer]] (all witch features use Cha).')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Spells, hex DCs, bonus spells, skill points and the number of spells you start with.'],
        ['4', '**Constitution**', 'Hit points on a d6, and your poor Fortitude save.'],
        ['4', '**Dexterity**', 'AC without armor, initiative, Reflex and ranged touch attacks.'],
        ['2', '**Wisdom**', 'Will (already good) and Perception.'],
        ['1', '**Charisma**', 'Only for the Hex Channeler (3 + Cha channels), the Seducer (Cha replaces Int), Use Magic Device or a Ley Line Guardian\'s '
                              'conduit surge (3 + Cha a day).'],
        ['1', '**Strength**', 'Carrying capacity. The White-Haired Witch still uses Strength to hit with her hair.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Hexer or caster', '8', '14', '14', '18', '12', '8', 'Int 20 after a +2 race. Raise Int at every increase.'],
        ['Hex Channeler', '8', '14', '14', '16', '12', '14', 'Int 18 after race; five channels a day at 1st.'],
        ['Seducer', '8', '14', '14', '10', '10', '18', 'Cha 20 with a kitsune: Cha does Int\'s job for every witch feature.'],
        ['White-Haired Witch', '14', '14', '14', '16', '12', '8', 'Str to hit, Int to damage and grapple. Int 18 after race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the witch entries in the class record. The most common one adds a witch spell to your familiar each level '
        '(human, half-elf, elf, changeling, goblin, orc, strix, tengu): free spells known. The gnome and aphorite get 1/6 of a hex a level, three '
        'extra hexes by 18th. A race with no witch entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Human | A flexible +2, a bonus feat at 1st. Favored class: one extra witch spell in your familiar each level (at least 1 level below your highest). | abilities=+2 any
4 | Elf | Dex and Int. Con –2. Favored class: the same extra familiar spell as the human. | abilities=+2 Dex, +2 Int, –2 Con
4 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: the same extra familiar spell. The [[Bonded Witch]] text is written for half-elves. | abilities=+2 any
4 | Tiefling | Dex and Int, darkvision. Favored class: energy resistance for your familiar. Only tieflings can take the [[Steal Voice]] hex. | abilities=+2 Dex, +2 Int, –2 Cha; ask={ask["races"]}
4 | Half-Orc | A flexible +2, darkvision. Favored class: +1 skill rank for your familiar each level. | abilities=+2 any
4 | Samsaran | Int and Wis. Con –2. No witch favored class entry. | abilities=+2 Int, +2 Wis, –2 Con; ask={ask["races"]}
3 | Aphorite | Str and Int, Dex –2. Favored class: 1/6 of a new hex each level. | abilities=+2 Str, +2 Int, –2 Dex; ask={ask["races"]}
3 | Ratfolk | Dex and Int, Small. Favored class: +5 ft. range on one hex that isn't touch. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
3 | Sylph | Dex and Int. Favored class: +1/2 on your familiar's Stealth and Perception. | abilities=+2 Dex, +2 Int, –2 Con; ask={ask["races"]}
3 | Wayang | Dex and Int, Small, Wis –2. Favored class: a shadow or darkness sorcerer/wizard spell added to your spells known. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
3 | Gnome | No Int bonus. Favored class: 1/6 of a new hex each level. | abilities=+2 Con, +2 Cha, –2 Str
3 | Changeling | Wis and Cha. Favored class: the extra familiar spell. Hag heritage; the [[Dreamweaver]] is a changeling archetype. | abilities=+2 Wis, +2 Cha, –2 Con; ask={ask["races"]}
3 | Kitsune | Dex and Cha: the race for a [[Seducer]]. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
3 | Tengu | Dex and Wis. Favored class: the extra familiar spell. The [[Jinx Witch]] is a tengu archetype. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
2 | Halfling | No Int. Favored class: +1/4 caster level for your patron spells. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Goblin | Dex +4, no Int. Favored class: the extra familiar spell. | abilities=+4 Dex, –2 Str, –2 Cha; ask={ask["races"]}
2 | Wyrwood | Dex and Int, a construct. No witch favored class entry. | abilities=+2 Dex, +2 Int, –2 Cha; ask={ask["races"]}
2 | Kobold | Str –4, Con –2. Favored class: +5 ft. on the distance your familiar grants Alertness. | abilities=+2 Dex, –4 Str, –2 Con; ask={ask["races"]}
''', extra='abilities')
    c.p('Other witch favored class entries: aquatic elf (longer witch spells underwater), duskwalker (+1/4 caster level on necromancy), dwarf '
        '(familiar natural armor), gathlain (a druid spell in your familiar), ghoran (dispel checks), grippli (familiar poison DC), merfolk and '
        f'vanara (patron spell caster level), orc and strix (extra familiar spell). Races printed only in bestiaries, Adventure Paths or regional '
        f'books are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. Slumber before the enemy acts. [3.5e-era, reprinted] | ask={ask["old"]}
4 | Fey Hex | Hidden Winter Realm region. Once a day, retry a once-a-day hex the target just saved against, within 1 minute: a free [[Accursed Hex]] use. |
3 | Magical Lineage | One spell counts as 1 level lower for metamagic (not below its own level, by official FAQ). [3.5e-era, reprinted] | ask={ask["old"]}
3 | Focused Mind | +2 on concentration checks. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Fate's Favored | Every luck bonus you receive is 1 higher. |
3 | Pragmatic Activator | Use Int instead of Cha for Use Magic Device, a witch class skill. Wands and scrolls from any list. |
3 | Indomitable Faith | +1 Will. [3.5e-era, reprinted] | ask={ask["old"]}
2 | Starlit Hexer | Worshippers of an Outer God. Spells and spell-like abilities with the curse descriptor gain +1 DC. |
2 | Witch-Tongued | Hidden Winter Realm region. +1 Diplomacy, and +1 Intimidate against non-witches. |
2 | Hedge Magician | 5% off crafting costs. Pairs with [[Cauldron]]. [3.5e-era, reprinted] | ask={ask["old"]}
''')
    c.p('Two traits at 1st level, from different categories (Reactionary is Combat; Fate\'s Favored and Indomitable Faith are Faith; Magical '
        'Lineage, Focused Mind and Pragmatic Activator are Magic; Fey Hex and Witch-Tongued are Region).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd6 · 1/2 BAB · good Will · 2 + Int skills · 9 levels of spells, a patron and hexes',
                  key='class-features')
    c.bottom('Three things make a witch: the prepared spell list, the hexes, and the familiar. You pick a patron at 1st; it adds nine spells over '
             'your career. You learn a hex at 1st, 2nd and every even level after (eleven by 20th), major hexes from 10th and grand hexes from 18th. '
             'Your familiar holds every spell you know, so it is your spellbook: keep it alive.')
    c.rated('feature', f'''
5 | Spells | Full prepared arcane casting to 9th from the witch list, Intelligence-based, after 8 hours of sleep and 1 hour of communion with your familiar. You can prepare only spells your familiar stores. | lvl=1; db=Witch
5 | Hex | One at 1st, one at 2nd and one every 2 levels after: eleven by 20th. Standard action, no attack of opportunity unless the hex says otherwise; DC 10 + 1/2 level + Int. No hex twice. See [[ch:hexes]]. | lvl=1; db=Witch
4 | Major Hex | From 10th, any new hex can be a major hex (agony, retribution, ice tomb, waxen image and others). | lvl=10; db=Witch
4 | Grand Hex | From 18th, any new hex can be a grand hex (eternal slumber, death curse, life giver and others). | lvl=18; db=Witch
4 | Patron Spells | Your patron adds a spell to your list and your familiar at 2nd and every 2 levels after: nine spells by 18th. See [[ch:patrons]]. | lvl=2; db=Witch
4 | Witch's Familiar | A familiar on the wizard rules at your witch level. It stores your spells, and from 3rd delivers touch spells, and can make the touch for a hex you activate. See [[ch:familiar]]. | lvl=1; db=Witch
3 | Spells Gained at a New Level | Two witch spells of levels you can cast added to your familiar each level. Start with all cantrips, three 1st-level spells and Int-modifier more. | lvl=1; db=Witch
3 | Learn from a Scroll | Burn a scroll into a brew your familiar eats: 1 hour per spell level and a Spellcraft check (DC 15 + spell level). The scroll is used up either way. | lvl=1; db=Witch
2 | Familiar Teaching Familiar | Another witch's familiar can teach yours a spell: 1 hour per spell level and Spellcraft (DC 15 + spell level). | lvl=1; db=Witch
3 | Cantrips | Prepared 0-level spells, cast at will: [[Detect Magic]], [[Guidance]], [[Stabilize]], [[Daze]]. | lvl=1; db=Witch
1 | Weapon and armor proficiency | Simple weapons. No armor and no shields: armor gives arcane spell failure. | lvl=1; db=Witch
''')
    c.callout('warn', 'If your familiar dies',
              'You can replace it 1 day later with an 8-hour ritual costing 500 gp per witch level. The new familiar knows all cantrips and two spells '
              'of every level you can cast, plus your patron spells and favored class spells; every other spell is lost until you relearn it. '
              'Keep scrolls of your key spells, and keep the familiar out of melee and area spells.')
    c.h('Level table (witch 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Witch', casting=True))
    c.p('Source: the witch class table in the reference files. Hexes are at 1st, 2nd and every even level; the table marks major hex at 10th and '
        'grand hex at 18th.', 'small')
    c.h('Capstones')
    c.p('The witch\'s 20th level brings a hex, not a named capstone. Chronicle of Legends lets a 20th-level character take one of the capstones below '
        'in place of the class capstone, and gives the witch her own grand hex option, Witch\'s Dance. Whether a witch gives up her 20th-level hex '
        f'to take one is not stated (Ask Your GM #{ask["capstone"]}). An archetype that traded its 20th-level hex away (Hagbound, Medium) can\'t '
        'take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Int is +4 on every spell and hex DC and more bonus spells. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
4 | Arch-Familiar | +5 Int for your familiar and 12 spell levels of spell-like abilities from your own spells. Your spellbook becomes a second caster. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
3 | Witch's Dance | A grand hex in place of a capstone: once a day, allies within 30 ft. fly (as the flight hex), gain +2 dodge AC and take 10-ft. steps for 1 round, extended by cackle. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
3 | Walking Library | 100 spell levels added to your familiar and +4 insight on all Knowledge. For any class that prepares from a spellbook or familiar. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["capstone"]}
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Witch; ask={ask["leadership"]}
''')
