"""Arcanist tome: how to use, at a glance, abilities/races/traits, class features and capstones, playing the arcanist.

Race scores are from the race records in builder-ref; favored class bonuses are the arcanist entries in the race records (bq.py race NAME,
the same text as the arcanist class text). Every array below was checked with tools/tools_pointbuy.py (25, 20 and 15 points).
Class feature facts are from the arcanist class text (bq.py class Arcanist --text).
"""
from guidegen import chapters
from guidegen.dsl import Table


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An arcanist is a wizard and a sorcerer at once: she prepares a handful of spells from her spellbook each morning, then casts any of '
        'them, in any mix, until her slots run out. On top of that sits the arcane reservoir, a daily pool of points that raises a spell\'s '
        'caster level or DC and fuels her exploits, the class talents that bend magic: blasts, counterspells, a swift spell swap, temporary '
        'hit points, metamagic. This tome is meant to be the one book you need to build any arcanist: every class feature and capstone, the '
        'reservoir explained, every exploit and greater exploit, every archetype, the sorcerer/wizard spells by level as an arcanist uses '
        'them, feats by role with plans to 20th, and fourteen Build Paths, from the potent controller and the school savant to the white '
        'mage, the brown-fur transmuter and the blade adept.',
        'is the earliest arcanist level at which a single-classed arcanist can take or use the option. An arcanist casts 1st-level spells '
        'from 1st, 2nd from 4th, 3rd from 6th, 4th from 8th, 5th from 10th, 6th from 12th, 7th from 14th, 8th from 16th and 9th from 18th, '
        'a level behind a wizard. Greater exploits need 11th.')


def glance(g):
    c = g.chapter('The Arcanist at a Glance', 'Who should play one, how an arcanist wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good save', 'Skills', 'Spells', 'Key abilities'],
            [['d6', '1/2', 'Will', '2 + Int', 'Arcane, 0 to 9th: prepared, then cast spontaneously', 'Int, then Con and Dex; Cha for exploits']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Battlefield controller, buffer and problem solver, like a wizard, with a sorcerer\'s freedom to cast the same spell four '
                     'times if that is what the fight needs. Exploits add a blaster, a counterspeller, a healer or a sword fighter on top.'],
        ['**Chassis**', 'd6, 1/2 BAB, good Will, 2 + Int skills. Simple weapons and no armor: armor causes arcane spell failure.'],
        ['**Key abilities**', 'Intelligence sets spell DCs, bonus spells and the highest spell you can cast. Charisma sets exploit DCs and the '
                              'daily uses of consume spells. Constitution keeps a d6 caster alive.'],
        ['**Strengths**', 'The whole sorcerer/wizard list in your book, cast spontaneously from what you prepared; metamagic either way; the '
                          'reservoir\'s +1 caster level or DC on any spell; ten exploits; [[Potent Magic]] and [[Quick Study]].'],
        ['**Weaknesses**', 'Few spells prepared (only three 1st-level spells at 3rd), new spell levels a level after a wizard, and fewer slots '
                           'than a sorcerer. Exploit DCs need Charisma, a second casting score.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an arcanist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Battlefield controller | [[Grease]], [[Glitterdust]], [[Web]], [[Slow]], [[Black Tentacles]] and [[Wall of Force]], with the reservoir adding +1 (or +2 with Potent Magic) to the DC of the one that matters. The default. | ref=no
5 | Buffer and utility caster | [[Haste]], [[Fly]], [[Dimension Door]] and [[Teleport]], cast as often as the day needs. [[Quick Study]] swaps in the odd spell you forgot. | ref=no
4 | Summoner | The [[Occultist]] summons monsters for reservoir points that stay a minute a level. [[Augment Summoning]] works on them. | ref=no
4 | Healer | The [[White Mage]] casts cleric cure spells from its slots and [[Breath of Life]] at 10th. The [[Unlettered Arcanist]] casts from the witch list, cure spells and [[Heal]] included. | ref=no
3 | Exploit blaster | [[Flame Arc]], [[Ice Missile]] or the [[Elemental Master]]: 1d6 per two levels for 1 point, without a spell slot, plus spell blasts. | ref=no
3 | Shapechanger and transmuter | The [[Brown-Fur Transmuter]] adds +2 to a transmutation\'s ability bonus and shares personal spells. | ref=no
3 | Mage hunter | [[Counterspell]], [[Spell Disruption]] and the greater exploits strip enemy magic for a point at a time. | ref=no
2 | Weapon gish | The [[Blade Adept]] gets a black blade and magus arcana, but 1/2 BAB holds it back. | ref=no
1 | Skill monkey | 2 + Int skills, and the class skills are lore and crafting. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Prepare your spells (an hour with the spellbook after 8 hours of sleep). The reservoir refills to 3 + 1/2 your level. Pick '
                    'spells you will cast more than once: you can repeat any of them.'],
        ['Before the fight', '[[Mage Armor]] (or [[Armored Mask]]), [[False Life]], [[Overland Flight]] later. Long buffs cost slots, not points.'],
        ['Round 1', 'The biggest control spell you have prepared, with 1 point for +1 DC (+2 with [[Potent Magic]]). Or [[Haste]] if the party '
                    'is in melee range.'],
        ['Round 2+', 'Repeat what worked: cast the same spell again if a second group needs it. [[Quick Study]] (a full round) swaps in a spell '
                     'you didn\'t prepare.'],
        ['When slots run dry', 'Consume spells (a move action) turns a low slot into points for exploits; an exploit blast costs 1 point and '
                               'no slot.'],
    ], [0.2, 0.8], small=False)
    c.h('Level by level: what you get and what to do')
    c.table(['Level', 'New for you', 'Do this'], [
        ['1st', 'Reservoir, exploit, consume spells, 1st-level spells', '[[Grease]] and [[Mage Armor]] prepared; [[Potent Magic]] or an '
                                                                       'archetype feature; one point a fight on a DC.'],
        ['3rd', 'Second exploit', '[[Quick Study]] or [[Arcane Barrier]]; [[Color Spray]] and [[Sleep]] still win fights.'],
        ['4th', '2nd-level spells', '[[Glitterdust]] and [[Mirror Image]]; one prepared at first, two at 5th.'],
        ['6th', '3rd-level spells', '[[Haste]], [[Slow]] or [[Fly]]. Five 1st-level spells prepared from 7th.'],
        ['8th', '4th-level spells', '[[Black Tentacles]] and [[Dimension Door]].'],
        ['10th', '5th-level spells', '[[Wall of Force]], [[Teleport]]; [[Overland Flight]] for travel.'],
        ['11th', 'Greater exploits', '[[Greater Spell Disruption]] or [[Greater Metamagic Knowledge]].'],
        ['12th', '6th-level spells', '[[Contingency]], [[Disintegrate]], [[True Seeing]].'],
        ['14th', '7th-level spells', '[[Simulacrum]], [[Forcecage]], [[Plane Shift]].'],
        ['16th / 18th', '8th / 9th-level spells', '[[Mind Blank]] and [[Maze]]; then [[Wish]] and [[Time Stop]].'],
        ['20th', 'Capstone', 'Magical supremacy, [[Deep Reservoir]] or another Chronicle of Legends capstone.'],
    ], [0.12, 0.33, 0.55], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; then Con and Dex; Charisma if you use exploits with DCs', key='abilities')
    c.bottom('Intelligence 18 after race, Constitution and Dexterity 14, and the rest where your exploits need it. A controller who uses the '
             'reservoir only on spells can dump Charisma to 10 (consume spells still gets one use). An exploit blaster or an archetype with '
             'Charisma-based DCs wants Cha 14 to 16.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Spell DCs, bonus spells, skill ranks and the highest spell you can cast (10 + spell level). Every increase goes here.'],
        ['4', '**Constitution**', 'Hit points and Fortitude on a d6. 14 is the usual minimum.'],
        ['3', '**Dexterity**', 'Initiative, AC, Reflex and rays. 14 is enough.'],
        ['3', '**Charisma**', 'Exploit save DCs (10 + 1/2 level + Cha), consume spells uses a day, and several exploit durations. A blaster or '
                              'exploit-heavy build wants 14 to 16; a pure caster takes 10.'],
        ['2', '**Wisdom**', 'Will is already good. Perception is the only skill that cares.'],
        ['1', '**Strength**', 'Carrying capacity. Only a Strength blade adept wants it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy unless named)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Controller (25-point buy)', '8', '14', '14', '18', '10', '10', 'Int 20 after a +2 race. The default.'],
        ['Exploit user (25-point buy)', '8', '14', '14', '16', '10', '15', 'Int 18 after race; Cha for exploit DCs and consume spells.'],
        ['Exploit blaster (25-point buy)', '8', '14', '12', '16', '10', '16', 'The Elemental Master: Cha drives every blast.'],
        ['Blade adept (25-point buy)', '8', '16', '14', '16', '12', '10', 'Dex for Weapon Finesse and AC.'],
        ['Controller (20-point buy)', '8', '14', '14', '17', '10', '9', 'Int 19 after race; first increase to 20.'],
        ['Controller (15-point buy)', '8', '13', '13', '17', '10', '8', 'Thin; take [[Toughness]] or [[Arcane Barrier]].'],
    ], [0.3, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.34], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the arcanist entries in the race records. A race with no arcanist entry takes +1 hit point or +1 skill '
        f'rank a level. Races beyond the Core Rulebook are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Elf | Dex and Int. Favored class: +1 to the total points in your arcane reservoir each level. Elven magic adds +2 on caster level checks against spell resistance. | abilities=+2 Dex, +2 Int, –2 Con
5 | Human | A bonus feat and a flexible +2. Favored class: one extra arcanist spell in your book, at least a level below your highest. The bonus feat buys [[Expanded Preparation]] at 1st. | abilities=+2 any
4 | Halfling | Dex and Cha, Small. Favored class: 1/6 of a new exploit, so an extra exploit every six levels. No Int bonus, but the exploits make up for it. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Gnome | Con and Cha, Small. Favored class: +1/6 point gained in the reservoir each day. No Int bonus. | abilities=+2 Con, +2 Cha, –2 Str
4 | Half-Elf | A flexible +2 and Skill Focus. Favored class: +1/3 caster level for the duration of enchantment spells. | abilities=+2 any
4 | Tiefling | Dex and Int, darkvision and resistances. No arcanist favored class entry. | abilities=+2 Dex, +2 Int, –2 Cha
4 | Ratfolk | Dex and Int, Small. Favored class: +1/3 use a day of [[Consume Magic Items]]. | abilities=+2 Dex, +2 Int, –2 Str
4 | Wyrwood | Dex and Int with no Con penalty, Small construct. Favored class: +1/4 level for the [[Spell Resistance]] exploit. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Samsaran | Int and Wis. No arcanist favored class entry. | abilities=+2 Int, +2 Wis, –2 Con
3 | Aquatic Elf | Dex and Int, amphibious. Favored class: +1/4 caster level for water spells. | abilities=+2 Dex, +2 Int, –2 Con
3 | Half-Orc | A flexible +2 and darkvision. Favored class: +1 on concentration checks for taking damage while casting. | abilities=+2 any
3 | Vanara | Dex and Wis. Favored class: +1/4 level for the effects of two exploits you have (an Elemental Master's blast and one more). | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat, or +1/3 caster level for enchantment durations. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Fetchling | Dex and Cha. Favored class: +2% to the shadow share of shadow illusions. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Dwarf | Con and Wis. Favored class: +1/4 level for [[Arcane Barrier]] and [[Arcane Weapon]]. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Duskwalker | Dex and Wis. Favored class: +1/4 caster level for necromancy spells. | abilities=+2 Dex, +2 Wis, –2 Con
1 | Ganzi | –2 Int. Favored class: +1/2 caster level for chaotic spells. | abilities=+2 Con, +2 Cha, –2 Int
''', extra='abilities')
    c.h('Skills')
    c.p('2 + Int skill ranks a level, so an Int 18 arcanist has 6 a level (7 for a human). Class skills from the class text: Appraise, Craft, Fly, '
        'Knowledge (all), Linguistics, Profession, Spellcraft and Use Magic Device.', 'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Spellcraft**', 'Identify spells (needed for [[Counterspell]]) and magic items, and learn spells for your book.'],
        ['4', '**Knowledge (arcana)**, **(planes)**, **(religion)**, **(dungeoneering)**', 'Monster lore for the creature types a caster must '
                                                                                         'know. All Knowledge skills are class skills.'],
        ['4', '**Use Magic Device**', 'Wands of cure spells. Int-based with [[Pragmatic Activator]].'],
        ['3', '**Fly**', 'You will cast [[Fly]] from 6th.'],
        ['3', '**Perception**', 'Not a class skill, but every character needs it.'],
        ['2', '**Linguistics**', 'Languages and forgeries. A rank or two.'],
        ['2', '**Craft**, **Appraise**', 'For a crafter with [[Item Crafting]].'],
    ], [0.08, 0.34, 0.58], small=False)
    c.h('Traits')
    c.rated('trait', '''
5 | Magical Lineage | Pick one spell: metamagic that adds a level treats it as 1 level lower (never below its own level). A persistent [[Glitterdust]] in a 3rd-level slot. |
4 | Wayang Spellhunter | The same for one spell of 3rd level or lower. A Region trait (Hidden Name 46), so it pairs with Magical Lineage. |
4 | Reactionary | +2 initiative. A controller wins by acting first. |
3 | Arcane Temper | +1 on concentration and initiative. |
3 | Focused Mind | +2 on concentration checks. |
3 | Pragmatic Activator | Int for Use Magic Device. Wands of cure spells become yours. |
3 | Gifted Adept | +1 caster level with one spell. Pick one whose numbers grow, such as [[Scorching Ray]]. |
3 | Classically Schooled | +1 Spellcraft, always a class skill (it already is). |
2 | Hedge Magician | 5% off magic item creation costs. |
2 | Magical Knack | +2 caster level in one class, up to your Hit Dice. Only after a dip or prestige class. |
2 | Indomitable Faith | +1 Will. |
2 | Resilient | +1 Fortitude, your weak save. |
''')
    c.p('Two traits at 1st level, from different categories. Magical Lineage, Arcane Temper, Focused Mind, Pragmatic Activator, Gifted Adept, '
        'Classically Schooled, Hedge Magician and Magical Knack are Magic; Reactionary and Resilient are Combat; Indomitable Faith is Faith; '
        'Wayang Spellhunter is Region (Hidden Name 46).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd6 · 1/2 BAB · good Will · 2 + Int skills · spells 0 to 9th', key='class-features')
    c.bottom('The arcanist prepares like a wizard and casts like a sorcerer. The arcane reservoir (3 + 1/2 level points a day) pays for a +1 '
             'caster level or DC on a spell and for exploits; consume spells turns spare slots into points. Your exploits at 1st, 3rd and '
             'every odd level are your class talents: plan them with [[ch:exploits]].')
    c.rated('feature', '''
5 | Spells | Arcane spells 0 to 9th from the sorcerer/wizard list, Int-based. Prepare a few each day from your book, then cast any prepared spell with any open slot of its level; casting doesn\'t use up the prepared spell. | lvl=1; db=Arcanist
5 | Arcane reservoir | Up to 3 + level points; refills to 3 + 1/2 level each morning (yesterday\'s points are lost). A free action and 1 point as you cast an arcanist spell: +1 caster level or +1 DC (one point a spell). Fuels most exploits. | lvl=1; db=Arcanist
5 | Arcanist exploits | One at 1st and every two levels after (ten by 19th), each once, never changed. DC 10 + 1/2 level + Cha. See [[ch:exploits]]. | lvl=1; db=Arcanist
4 | Greater exploits | From 11th, any exploit you gain can be a greater exploit instead. | lvl=11; db=Arcanist
4 | Metamagic, two ways | Apply a metamagic feat as you cast (casting time grows as for a sorcerer), or prepare the spell with it and cast at normal speed. Not both on one spell without [[Metamixing]]. | lvl=1; db=Arcanist
3 | Consume spells | A move action: spend an open arcanist slot (1st level or higher) as if cast, and gain points equal to its level. Cha modifier times a day (at least once). | lvl=1; db=Arcanist
3 | Cantrips | Four to nine 0-level spells prepared, cast at will. | lvl=1; db=Arcanist
3 | Spellbooks | All sorcerer/wizard cantrips, three 1st-level spells plus your Int modifier, and two new spells a level. Copy spells from wizards' and arcanists' books. [[Read Magic]] is always available. | lvl=1; db=Arcanist
3 | Magical supremacy | At 20th, cast a prepared spell for 1 + its level in points instead of a slot, at +2 caster level and +2 DC. | lvl=20; db=Arcanist
1 | Weapon and armor proficiency | Simple weapons; no armor or shields. | lvl=1; db=Arcanist
''')
    c.callout('tip', 'Prepared, then spontaneous',
              'At 7th you might prepare [[Grease]], [[Mage Armor]], [[Silent Image]], [[Enlarge Person]] and [[Vanish]], and have four 1st-level '
              'slots (more with Int). Cast grease four times, or each spell once: the slots are the limit, not the preparations. That is why '
              'every prepared spell should be one you might cast twice, and narrow spells belong on scrolls.')
    c.h('Spells prepared by level (not raised by Intelligence)')
    k = ref.klass('Arcanist')['rec']
    ords = ['0', '1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th']
    rows = []
    for lvl in range(1, 21):
        row = k['known'][str(lvl)]
        rows.append([str(lvl)] + [('—' if v is None else str(v)) for v in row])
    c.blocks.append(Table(['Lvl'] + ords, rows, [0.1] + [0.09] * 10, title='Spells prepared each day (the class\'s Table 1–2)'))
    c.p('Feats and effects that add spells known add spells prepared instead (class text). Source: the arcanist class table in the reference files.', 'small')
    c.h('Level table (arcanist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Arcanist', casting=True))
    c.p('Spells per day before bonus spells from Intelligence. Source: the arcanist class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('The arcanist\'s own capstone is magical supremacy. Chronicle of Legends lets you take one of the capstones below in its place. A '
        'character who traded the capstone away through an archetype (the blood arcanist, brown-fur transmuter, eldritch font, occultist and '
        'twilight sage all replace magical supremacy) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Int and +4 Con, or +4 Cha for an exploit user. | lvl=20; src=Chronicle of Legends; db=Arcanist
4 | Deep Reservoir | The arcanist's own Chronicle capstone: the reservoir holds 10 more points and gains 5 more each morning. Blast or boost all day. | lvl=20; src=Chronicle of Legends; db=Arcanist
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Arcanist
3 | Magical supremacy | The class capstone: points become spells, at +2 caster level and DC. With 13 points a morning, two or three extra high spells a day. | lvl=20; ref=no
3 | Walking Library | 100 spell levels added to your spellbook and +4 on Knowledge checks. You prepare from a book, so it qualifies. | lvl=20; src=Chronicle of Legends; db=Arcanist
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Arcanist
2 | Deep Magics | One more spell known of each level. For an arcanist that reads as one more spell prepared of each level (feats and effects that add spells known add spells prepared). | lvl=20; src=Chronicle of Legends; db=Arcanist
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Arcanist; ask={ask["leadership"]}
''')


def playing(g, ask):
    c = g.chapter('Playing the Arcanist', 'Budgeting the reservoir, metamagic on the fly, and problem foes', key='playing')
    c.bottom('Spend points where they swing a fight: +1 DC (or +2 with [[Potent Magic]]) on the save-or-lose spell that opens it, not on every '
             'cast. Keep two points for an emergency exploit ([[Arcane Barrier]], [[Dimensional Slide]], [[Counterspell]]). Refill with '
             'consume spells on your lowest slots once the fight is won.')
    c.h('Reservoir points by level')
    c.table(['Level', 'Points each morning', 'Most it can hold', 'What it means'], [
        ['1st', '3', '4', 'Three boosted spells or three exploit uses. Consume spells adds 1 per 1st-level slot.'],
        ['5th', '5', '8', 'A point a fight, and consume spells for the rest.'],
        ['10th', '8', '13', 'Two points a fight. Consumed 3rd and 4th-level slots refill quickly.'],
        ['15th', '10', '18', 'Greater exploits that cost 2 points ([[Icy Tomb]], [[Burning Flame]]) become routine.'],
        ['20th', '13', '23', 'Magical supremacy turns 4 to 10 points into a spell; [[Deep Reservoir]] adds 5 a morning and 10 to the cap.'],
    ], [0.1, 0.18, 0.16, 0.56], small=False)
    c.p('The morning fill is 3 + 1/2 your arcanist level; the cap is 3 + your level. Points above the cap are lost. [[Extra Reservoir]] adds 3 to '
        'both. An elf\'s favored class bonus adds 1 to the reservoir\'s total each level.', 'small')
    c.h('Metamagic, prepared or on the fly')
    c.bullets([
        '**Prepared:** a quickened, persistent or dazing spell prepared in the morning casts at normal speed, like a wizard\'s.',
        '**On the fly:** any metamagic feat you know added as you cast. A standard-action spell takes a full-round action, as for a sorcerer '
        '(Core Rulebook pg. 113). The official FAQ on [[Quicken Spell]] says quicken still makes such a spell a swift action.',
        '**Not both:** a spell prepared with metamagic can\'t take more as you cast, unless you spend 1 point on [[Metamixing]], which also '
        'adds the feat at normal casting time.',
        '**Free feats:** [[Metamagic Knowledge]] and [[Greater Metamagic Knowledge]] give metamagic feats; the greater one can be swapped each morning.',
    ])
    c.h('Problem foes')
    c.table(['Problem', 'The arcanist\'s answer'], [
        ['**Spell resistance**', 'Conjuration (creation) spells that ignore it, 1 point for +1 caster level (+2 with Potent Magic), and '
                                 '[[Spell Penetration]].'],
        ['**Enemy casters**', '[[Counterspell]] with a slot and a point, [[Spell Disruption]] to suppress a buff, [[Greater Spell Disruption]] '
                              'to dispel one by touch, and [[Dispel Magic]].'],
        ['**High saves**', 'Spells that target a weak save, +2 DC from Potent Magic, and [[Persistent Spell]].'],
        ['**Getting hit**', '[[Mirror Image]], [[Displacement]], [[Arcane Barrier]] (temporary hit points as a swift action) and [[Armored Mask]].'],
        ['**Out of slots**', 'Consume spells, then exploits for 1 point each. [[Force Strike]] never misses.'],
        ['**Wrong spells prepared**', '[[Quick Study]]: a full round and 1 point swaps a prepared spell for another of the same level.'],
    ], [0.22, 0.78], small=False)
