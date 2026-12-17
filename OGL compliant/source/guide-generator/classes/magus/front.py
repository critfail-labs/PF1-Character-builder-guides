"""Magus tome: how to use, at a glance, abilities/races/traits, class features and capstones, spell combat and spellstrike.

Race scores are from the race records in builder-ref; favored class bonuses are the magus entries in the magus class text
(bq.py class Magus --text). Every array below was checked with tools/tools_pointbuy.py (25 points). FAQ notes are from the
Official FAQ text attached to the magus class record.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A magus is a sword in one hand and a spell in the other: a d8 arcane warrior with 3/4 BAB, prepared spells from 0 to 6th level cast from '
        'Intelligence, and spell combat, which lets him cast a spell and make his full set of weapon attacks in the same round. Spellstrike, at '
        '2nd, delivers touch spells through the weapon, so one hit can carry a [[Shocking Grasp]] and a critical hit doubles both. The arcane pool '
        'makes his weapon magic on demand and fuels the magus arcana. This tome is meant to be the one book you need to build any magus: every '
        'class feature and capstone, spell combat and spellstrike explained, every magus arcana, every archetype, the magus spells by level, bonus '
        'feats and feats by role with plans to 20th, and fourteen Build Paths, from the shocking grasp crit-fisher and the kensai to the '
        'hexcrafter, the bladebound, the myrmidarch archer and the eldritch archer.',
        'is the earliest magus level at which a single-classed magus can take or use the option. A magus casts 1st-level spells from 1st, 2nd '
        'from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. BAB is +1 at 2nd, +6 at 8th, +9 at 12th, +11 at 15th and +15 at 20th.')


def glance(g):
    c = g.chapter('The Magus at a Glance', 'Who should play one, how a magus wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Fort, Will', '2 + Int', 'Prepared arcane, 0 to 6th (spellbook)', 'Int, then Dex or Str, then Con']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Melee striker with a burst of arcane damage. The best single-target nova of any 6-level caster, plus buffs ([[Haste]], '
                     '[[Mirror Image]], [[Blur]]), mobility ([[Dimension Door]], [[Fly]]) and some battlefield control.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Will, 2 + Int skills. Simple and martial weapons; light armor at 1st, medium at 7th and '
                        'heavy at 13th with no spell failure for magus spells. No shields: spell combat needs a free hand.'],
        ['**Key abilities**', 'Intelligence first: spells, DCs, the arcane pool, [[Arcane Accuracy]], skills. Then Dexterity (with Dervish Dance '
                              'and a scimitar) or Strength (with any one-handed weapon). Constitution for hit points.'],
        ['**Strengths**', 'Spell combat gives a spell and a full attack in one round. Spellstrike crits double spell damage. The arcane pool adds '
                          'keen, flaming or speed for a swift action. Spell recall turns pool points back into spells.'],
        ['**Weaknesses**', 'Low hit points and AC for a front-liner until medium armor at 7th. Few spells per day early. 3/4 BAB delays Power '
                           'Attack (BAB +1), Critical Focus (+9) and the critical feats. Spell combat is a full-round action, so you must stand still.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a magus does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Spellstrike nova | Spell combat plus spellstrike: a full attack and a [[Shocking Grasp]] or [[Frigid Touch]] in the same round, with a keen scimitar to crit and double the spell. The magus's signature. | ref=no
4 | Buffed duelist | [[Haste]], [[Mirror Image]], [[Blur]] and [[Displacement]] on yourself, Int to AC from [[Spell Shield]] or the kensai, and a weapon that hits every round. | ref=no
4 | Archer | The myrmidarch and eldritch archer deliver ray spells through arrows. Strong, but they give up part of the class to get there. | ref=no
3 | Blaster | [[Fireball]], [[Lightning Bolt]], [[Cone of Cold]] and [[Chain Lightning]] are on the list, but your DCs trail a wizard's. | ref=no
3 | Controller | [[Grease]], [[Glitterdust]], [[Web]], [[Slow]], [[Black Tentacles]] and [[Wall of Force]] are on the list. A hexcrafter adds hexes. | ref=no
3 | Skill monkey | 2 + Int skills with a high Int gives plenty of ranks, and Knowledge (arcana), Spellcraft and Use Magic Device are class skills. | ref=no
1 | Healer | Almost nothing on the list heals. Buy a wand and Use Magic Device. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Prepare spells (an hour with your spellbook). With knowledge pool from 7th, spend pool points to prepare spells you haven\'t '
                    'copied. Keep at least half your pool for weapon enhancement and arcana.'],
        ['Round 1', 'Swift: enhance your weapon (keen at 5th, then flaming or speed). Then spell combat if a foe is adjacent, or a buff '
                    '([[Shield]], [[Mirror Image]], [[Haste]]) while foes close.'],
        ['Round 2+', 'Spell combat every round: cast a touch spell, deliver it with the first attack through spellstrike, then make your other '
                     'attacks. A swift action on [[Arcane Accuracy]] if you need to hit.'],
        ['After the fight', 'Spell recall (4th) restores a used spell for a swift action and pool points equal to its level (half from 11th). '
                            'Spend leftover pool before resting.'],
    ], [0.2, 0.8], small=False)
    c.h('Level by level: what you get and what to do')
    c.table(['Level', 'New for you', 'Do this'], [
        ['1st', 'Spell combat, arcane pool, 1st-level spells', '[[Shocking Grasp]] and [[Shield]] prepared; a scimitar or longsword; Perform (dance) 1 rank for a Dex magus.'],
        ['2nd', 'Spellstrike, BAB +1', 'Every spell combat round now delivers a touch spell with a weapon hit.'],
        ['3rd', 'First arcana', '[[Arcane Accuracy]]; Dervish Dance or Power Attack with your feat.'],
        ['4th', 'Spell recall, 2nd-level spells', '[[Frigid Touch]] and [[Mirror Image]]; keep pool points for recall.'],
        ['5th', 'Bonus feat, pool +2 and properties', 'Keen on the pool weapon; [[Intensified Spell]] or a combat feat.'],
        ['7th', '3rd-level spells, medium armor, knowledge pool', '[[Haste]] and [[Vampiric Touch]]; a mithral breastplate.'],
        ['8th', 'Improved spell combat, BAB +6/+1', 'Two attacks plus the spell; +2 concentration.'],
        ['10th', '4th-level spells, fighter training', '[[Dimension Door]]; Weapon Specialization becomes legal at 11th.'],
        ['11th', 'Bonus feat, improved spell recall', 'Recall costs half; swap in any spell of a level from your book.'],
        ['13th', '5th-level spells, heavy armor', '[[Corrosive Consumption]]; quickened shocking grasp with Quicken Spell.'],
        ['14th', 'Greater spell combat', 'Concentration takes care of itself.'],
        ['16th', '6th-level spells, counterstrike', '[[Disintegrate]] or [[Hellfire Ray]] with close range.'],
        ['19th', 'Greater spell access', 'Fourteen wizard spells added to your book.'],
        ['20th', 'Capstone', 'True magus or a Chronicle of Legends capstone.'],
    ], [0.08, 0.36, 0.56], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Intelligence first; then your weapon ability and Constitution', key='abilities')
    c.bottom('Intelligence 16 to 18 after race, Dexterity or Strength high enough to hit, and Constitution 14 for hit points. A Dex magus needs '
             'Dervish Dance and a scimitar to add Dex to damage; a Str magus uses any one-handed weapon and Power Attack from 3rd (BAB +1 at 2nd, and feats come at odd levels). Wisdom and '
             'Charisma can be 8 to 10.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Intelligence**', 'Spell DCs, bonus spells, the arcane pool (1/2 level + Int), [[Arcane Accuracy]], [[Spell Shield]], knowledge '
                                  'pool and skill ranks. Every increase goes here unless your weapon ability lags.'],
        ['5', '**Dexterity** (Dex build) or **Strength** (Str build)', 'Attack and damage. A Dex magus also gets AC from it; light armor keeps the '
                                                                        'Dex bonus high.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. You stand in melee on a d8.'],
        ['3', '**Dexterity** (Str build)', 'AC and Reflex. 12 to 14 is enough in medium armor from 7th.'],
        ['1', '**Wisdom**', 'Will is already good. 8 to 10.'],
        ['1', '**Charisma**', 'Use Magic Device is a class skill, but Pragmatic Activator moves it to Int. Dump it. (The Eldritch Scion casts from '
                              'Charisma instead of Intelligence.)'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Dex scimitar (Dervish Dance)', '10', '16', '14', '16', '10', '10', 'Dex 18 after a +2 race. Increases to Int and Dex.'],
        ['Dex, low Cha', '10', '16', '14', '17', '9', '8', 'Int 19 with an elf or tiefling\'s +2 Int.'],
        ['Strength blade', '16', '12', '14', '16', '10', '8', 'Str 18 after a +2 race; Dex 12 for medium armor.'],
        ['Kensai (no armor)', '10', '16', '12', '17', '10', '10', 'Int adds to AC through canny defense: push Int.'],
        ['Archer (myrmidarch or eldritch archer)', '12', '16', '14', '16', '10', '8', 'Str 12 for a composite bow\'s damage.'],
        ['Eldritch Scion (Cha caster)', '16', '12', '14', '10', '8', '16', 'Charisma replaces Intelligence for spells and pool.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the magus entries in the reference files. A race with no magus entry takes +1 hit point or +1 skill rank '
        f'a level. Races beyond the Core Rulebook are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2 (Int or your weapon ability). Favored class: +1/4 point to the arcane pool. The bonus feat lets you take Weapon Finesse and Dervish Dance by 3rd with a spare. | abilities=+2 any
5 | Tiefling | Dex and Int, the two scores a Dex magus wants. Darkvision. Favored class: +1/4 point to the arcane pool. Required for the [[Fiend Flayer]]. | abilities=+2 Dex, +2 Int, –2 Cha
5 | Elf | Dex and Int. Low-light vision. Favored class: 1/6 of a new magus arcana. The Con penalty hurts on a d8; the [[Spell Dancer]] and [[Spire Defender]] are elven. | abilities=+2 Dex, +2 Int, –2 Con
4 | Half-Elf | A flexible +2 and low-light vision. Favored class: +1/4 point to the arcane pool. | abilities=+2 any
4 | Wyrwood | Dex and Int with no Con penalty. Favored class: 2 rounds longer on arcane pool weapon enhancements. Small. | abilities=+2 Dex, +2 Int, –2 Cha
4 | Aphorite | Str and Int for a Strength magus. Darkvision. Favored class: one extra magus spell in your book, a level below your highest. | abilities=+2 Str, +2 Int, –2 Dex
3 | Half-Orc | A flexible +2 and darkvision. Favored class: +1/2 fire damage on your fire spells (a flaming-spell magus). | abilities=+2 any
3 | Hobgoblin | Dex and Con with no penalty. No magus favored class entry. | abilities=+2 Dex, +2 Con
3 | Aquatic Elf | Dex and Int, amphibious. Favored class: water spells from other lists in your book. | abilities=+2 Dex, +2 Int, –2 Con
3 | Halfling | Dex and Cha, Small (+1 to hit and AC). Favored class: 1/6 of a new magus arcana. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Samsaran | Int and Wis. No magus favored class entry. | abilities=+2 Int, +2 Wis, –2 Con
2 | Fetchling | Dex and Cha. Darkvision and low-light vision. Favored class: +1/4 point to the arcane pool. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Suli | Str and Cha, but –2 Int. Favored class: +1/4 point to the arcane pool. Required for the [[Elemental Knight]]. | abilities=+2 Str, +2 Cha, –2 Int
2 | Gnome | Con and Cha, Small. Favored class: one more weapon ability for the arcane pool (defending, ghost touch, merciful, vicious and others). | abilities=+2 Con, +2 Cha, –2 Str
2 | Dwarf | Con and Wis, slow speed. Favored class: more daily uses of a once-a-day arcana. Most [[Deep Marshal]]s are dwarves. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Kobold | Dex, Small. Favored class: +1/2 on concentration checks to cast defensively. Weak Str and Con. | abilities=+2 Dex, –4 Str, –2 Con
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
''', extra='abilities')
    c.h('Skills')
    c.p('2 + Int skill ranks a level, so an Int 18 magus has 6 a level (7 for a human). Class skills from the class text: Climb, Craft, Fly, '
        'Intimidate, Knowledge (arcana), Knowledge (dungeoneering), Knowledge (planes), Profession, Ride, Spellcraft, Swim and Use Magic Device.',
        'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Spellcraft**', 'Identify spells and magic items, learn spells for your book. Spellcraft 5 and 8 ranks open magus feats.'],
        ['4', '**Use Magic Device**', 'Wands of cure spells. Use Int for it with [[Pragmatic Activator]].'],
        ['4', '**Knowledge (arcana)**, **(planes)**, **(dungeoneering)**', 'Monster lore for three common creature types; your Int makes them '
                                                                          'cheap.'],
        ['3', '**Perform (dance)**', 'Not a class skill, but 2 ranks open [[Dervish Dance]] (1 rank at 1st and 2nd).'],
        ['3', '**Fly**', 'You will cast [[Fly]] from 7th.'],
        ['3', '**Intimidate**', 'Demoralize; Int-based with [[Bruising Intellect]].'],
        ['3', '**Perception**', 'Not a class skill (the eldritch archer adds it), but everyone needs it.'],
        ['2', '**Acrobatics**', 'Not a class skill; for a Spire Defender (arcane augmentation) or a Duelist entry.'],
        ['2', '**Climb**, **Swim**', 'Class skills, but light on use in armor.'],
    ], [0.08, 0.3, 0.62], small=False)
    c.h('Traits')
    c.rated('trait', '''
5 | Magical Lineage | Pick one spell: metamagic that adds a level treats it as 1 level lower. Intensified [[Shocking Grasp]] in a 1st-level slot from 6th. |
4 | Wayang Spellhunter | The same benefit for one spell of 3rd level or below. A Region trait (Hidden Name 46), so you can take it beside Magical Lineage. |
4 | Reactionary | +2 initiative. Spell combat wants the first round. |
3 | Arcane Temper | +1 on concentration and initiative. |
3 | Focused Mind | +2 on concentration checks. Casting defensively in melee is your job until improved spell combat. |
3 | Pragmatic Activator | Use Int for Use Magic Device. With a class skill, wands of cure spells become yours to use. |
3 | Bladed Magic | Your arcane pool weapon bonus lasts 2 minutes instead of 1, and +1 on Craft for magic weapons. |
3 | Killer | Add your weapon\'s critical multiplier to damage on a critical hit. A crit-fisher crits often. |
3 | Indomitable Faith | +1 Will. |
3 | Resilient | +1 Fortitude. |
2 | Deft Dodger | +1 Reflex, your weak save. |
2 | Armor Expert | –1 armor check penalty. For a magus in a breastplate from 7th. |
2 | Bruising Intellect | Intimidate from Int, and always a class skill (it already is for a magus). |
2 | Dangerously Curious | +1 Use Magic Device. Pragmatic Activator is better. |
2 | Magical Knack | +2 caster level in one class, not above your Hit Dice. Only useful after a dip or prestige class. |
''')
    c.p('Two traits at 1st level, from different categories: Magical Lineage, Arcane Temper, Focused Mind, Pragmatic Activator, Bladed Magic, '
        'Dangerously Curious and Magical Knack are Magic; Reactionary, Killer, Resilient, Deft Dodger and Armor Expert are Combat; Indomitable '
        'Faith is Faith; Bruising Intellect is Social; Wayang Spellhunter is Region (Hidden Name 46).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 2 + Int skills · spells 0 to 6th', key='class-features')
    c.bottom('Spell combat (1st), spellstrike (2nd) and the arcane pool make the class. Spell recall (4th) and improved spell recall (11th) turn '
             'pool points into extra spells, and medium armor at 7th fixes your AC. Plan your arcana (see [[ch:arcana]]) and your bonus feats '
             'at 5th, 11th and 17th (see [[ch:feats]]).')
    c.rated('feature', '''
5 | Spell combat | A full-round action: all your weapon attacks at –2 and a magus spell of 1 standard action, like two-weapon fighting with the spell as the off hand. Needs a free hand and a light or one-handed melee weapon. See [[ch:spell-combat-and-spellstrike]]. | lvl=1; db=Magus
5 | Spellstrike | Deliver a magus touch spell through your weapon: a free weapon attack at your highest BAB in place of the touch attack. The weapon\'s threat range applies, and a crit doubles the spell\'s damage. | lvl=2; db=Magus
5 | Arcane pool | 1/2 level (min 1) + Int points a day. A swift action and 1 point gives your weapon +1 for a minute (+2 at 5th, up to +5 at 17th), spent on keen, flaming, speed and others from 5th. Fuels arcana and spell recall. | lvl=1; db=Magus
5 | Spells | Prepared arcane spells, 0 to 6th, from the magus list and a spellbook, Int-based. No spell failure in light armor (medium at 7th, heavy at 13th). | lvl=1; db=Magus
4 | Magus arcana | One at 3rd and every three levels: your class talents. See [[ch:arcana]]. | lvl=3; db=Magus
4 | Spell recall | A swift action and pool points equal to the spell\'s level: one spent spell is prepared again. Your best use of spare pool. | lvl=4; db=Magus
4 | Improved spell recall | At 11th, recall costs half the spell\'s level, or prepare any spell of that level from your book for its full level in points. | lvl=11; db=Magus
4 | Medium armor | At 7th, medium armor proficiency and no spell failure for magus spells in it. A mithral breastplate is your armor from here. | lvl=7; db=Magus
3 | Knowledge pool | At 7th, spend pool points when you prepare (up to your Int bonus) to prepare any magus spell you haven\'t copied. Saves gold on scrolls. | lvl=7; db=Magus
3 | Bonus feats | At 5th, 11th and 17th: a combat, item creation or metamagic feat whose prerequisites you meet. See [[ch:feats]]. | lvl=5; db=Magus
3 | Heavy armor | At 13th, heavy armor proficiency and no spell failure in it. A mithral full plate is an option, but Dex magi stay light. | lvl=13; db=Magus
3 | Greater spell access | At 19th, fourteen wizard spells (two each of 0 to 6th) added to your book as magus spells, somatic components ignored. | lvl=19; db=Magus
3 | True magus | At 20th, no concentration check in spell combat, and +2 to the spell\'s DC, to beat spell resistance, or on attacks against the target. | lvl=20; db=Magus
3 | Cantrips | Three to five 0-level spells a day, cast at will. Spell combat works with cantrips (official FAQ). | lvl=1; db=Magus
3 | Weapon and armor proficiency | Simple and martial weapons, light armor with no spell failure for magus spells. No shields. | lvl=1; db=Magus
2 | Fighter training | At 10th, half your magus level counts as fighter level for feats: Weapon Specialization with your 11th-level bonus feat, Disruptive from 12th. | lvl=10; db=Magus
2 | Improved spell combat | At 8th, +2 on concentration checks in spell combat. | lvl=8; db=Magus
2 | Greater spell combat | At 14th, each point of attack penalty you take adds +2 on the concentration check. Casting defensively rarely fails from here. | lvl=14; db=Magus
2 | Counterstrike | At 16th, an enemy within reach who casts defensively provokes an attack of opportunity after the spell. | lvl=16; db=Magus
''')
    c.callout('tip', 'Spend the arcane pool on what you need today',
              'At 5th the pool gives +2: make it keen (+1) and +1, or keep +2 to beat damage reduction. At 9th, +3: keen and flaming. At 13th, '
              '+4: keen, flaming and +2, or speed (+3) for an extra attack. If your weapon is already +1 or better, the pool adds on top up to +5. '
              'Plan to have 2 or 3 points left for spell recall or an arcana such as [[Arcane Accuracy]].')
    c.h('Arcane pool properties')
    c.p('From 5th, pool bonuses can buy weapon properties at their base price modifier (the cost below is from each property\'s entry). The total '
        'enhancement stays at +5 or less, a weapon needs +1 before any property, and duplicates don\'t stack. The class list: dancing, flaming, '
        'flaming burst, frost, icy burst, keen, shock, shocking burst, speed, vorpal; arcana and archetypes add others.', 'small')
    c.rated('item', '''
5 | Keen | +1 cost. Doubles a slashing or piercing weapon\'s threat range: 15 to 20 on a scimitar. The crit-fisher\'s first pick at 5th. Doesn\'t stack with Improved Critical or keen edge. |
4 | Speed | +3 cost. One extra attack in a full attack, and spell combat counts (official FAQ). Doesn\'t stack with haste. |
4 | Flaming | +1 cost. +1d6 fire on every hit. Frost and shock are the same for cold and electricity. |
3 | Flaming Burst | +2 cost. Flaming plus extra fire dice on a critical. Good with keen. |
3 | Bane | +1 cost (bane blade arcana, 15th). +2 and +2d6 against one creature type. |
3 | Holy | +2 cost (devoted blade arcana, 12th, if you are good). +2d6 against evil. |
3 | Brilliant Energy | +4 cost (ghost blade arcana, 9th). Ignores armor and shield bonuses to AC. |
2 | Dancing | +4 cost. The weapon fights alone for 4 rounds, but your hand is then empty and spell combat needs a weapon in hand. |
2 | Ghost Touch | Ghost blade arcana (9th). Hit incorporeal foes fully. |
1 | Vorpal | +5 cost. Beheads on a natural 20 confirmed critical, but uses your whole +5 at 17th. |
''', sort=True)
    c.table(['Magus level', 'Pool bonus', 'A sensible setting (on a +1 weapon)'], [
        ['1st to 4th', '+1', '+1 (a +2 weapon in total).'],
        ['5th to 8th', '+2', 'Keen and +1 more, or flaming.'],
        ['9th to 12th', '+3', 'Keen and flaming and +1, or keen and flaming burst.'],
        ['13th to 16th', '+4', 'Keen and speed, or keen, flaming and +2.'],
        ['17th to 20th', '+5', 'Keen, speed and flaming. Never past +5 total enhancement.'],
    ], [0.18, 0.14, 0.68], title='Pool bonus by level (+1 at 1st, +1 per four levels after)')
    c.h('Level table (magus 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Magus', casting=True))
    c.p('Source: the magus class table in the reference files. Spells per day only; your Intelligence adds bonus spells.', 'small')
    c.h('Capstones')
    c.p('A magus\'s own capstone is true magus (above). Chronicle of Legends lets you take one of the capstones below in its place. A character who '
        'traded the capstone away through an archetype (the kensai, myrmidarch and puppetmaster all replace true magus) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Int and +4 Dex covers both your casting and your sword. | lvl=20; src=Chronicle of Legends; db=Magus
4 | Legendary Blade | Your arcane pool weapon enhancement gets +2 more, up to +7 in total: keen, flaming burst and speed at once. | lvl=20; src=Chronicle of Legends; db=Magus
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Magus
3 | True magus | The magus\'s own capstone: no concentration check in spell combat and a +2 on DC, spell resistance or attacks against your target. | lvl=20; ref=no
3 | With This Sword | One item, ideally your sword, becomes a minor artifact with 100,000 gp of new powers chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Magus
2 | Walking Library | 100 spell levels added to your spellbook and +4 on Knowledge checks. A magus prepares from a spellbook, so it qualifies. | lvl=20; src=Chronicle of Legends; db=Magus
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Magus; ask={ask["leadership"]}
''')


def spell_combat(g, ask):
    c = g.chapter('Spell Combat and Spellstrike', 'How the two features work together, round by round, and the rulings that matter',
                  key='spell-combat-and-spellstrike')
    c.bottom('In one full-round action: cast a touch spell (spell combat), deliver it with a free weapon attack (spellstrike), then make your '
             'normal attacks, all at –2. With a keen scimitar you threaten a critical on 15 to 20, and a crit doubles the spell\'s damage dice '
             'too. Cast defensively, or take a 5-foot step first, so you don\'t provoke.')
    c.table(['Step', 'What happens'], [
        ['1. Swift action', 'Enhance your weapon with the arcane pool (if not already), or [[Arcane Accuracy]] for Int to hit this turn.'],
        ['2. Cast', 'Spell combat: cast a magus spell with a casting time of 1 standard action, usually defensively. The –2 applies to the spell\'s '
                    'attack roll too. You may take an extra penalty, up to your Int bonus, for the same bonus on the concentration check.'],
        ['3. Spellstrike', 'A touch spell is delivered by a free weapon attack at your highest BAB (with the spell combat penalty). A hit deals '
                           'weapon damage and the spell; a miss keeps the charge.'],
        ['4. Full attack', 'Make all your other weapon attacks. Any of them can discharge a held touch spell. You can\'t cast between weapon '
                           'attacks: cast first or after all of them.'],
    ], [0.18, 0.82], small=False)
    c.h('The numbers that matter')
    c.table(['Level', 'Concentration (cast defensively)', 'Typical attack routine'], [
        ['1st', 'd20 + 1 + Int vs DC 15 + 2 x spell level. With Int 18 and Combat Casting: +9 vs 17.', 'Spell, then one attack at –2.'],
        ['8th', 'Improved spell combat adds +2. Taking –2 more on attacks adds +2 more.', 'Spell, then two attacks (BAB +6/+1) at –2; '
                                                                                         '[[Haste]] or [[Hasted Assault]] adds one.'],
        ['14th', 'Greater spell combat: each point of attack penalty you take adds +2.', 'Spell, then three attacks with haste.'],
        ['20th', 'True magus: no concentration check at all.', 'Spell, then three or four attacks.'],
    ], [0.1, 0.48, 0.42], small=False)
    c.h('Rulings from the official FAQ')
    c.bullets([
        'Spell combat works with cantrips.',
        'You can cast a touch spell with spellstrike, move, then make the free weapon attack to deliver it, all in the same round. Touching your '
        'own weapon doesn\'t discharge the spell, and you keep the charge if you are disarmed.',
        'The weapon in your other hand can be an unarmed strike or a natural weapon associated with that hand (a claw or a slam), but not a tail '
        'slap. You must attack with the weapon in that hand, not a mix of armor spikes and bites.',
        'Spell combat counts as a full attack for [[Haste]]: you get the extra attack. You make as many weapon attacks as a full attack allows.',
        'A spell with several touches ([[Chill Touch]], [[Frostbite]]) can deliver one touch per weapon attack, round after round.',
        'The spell in spell combat must be a magus spell prepared in a magus slot, unless an ability says otherwise (broad study).',
        '[[Shocking Grasp]]\'s +3 against metal applies when you deliver it through spellstrike.',
        '[[Slashing Grace]] doesn\'t work with spell combat; [[Fencing Grace]] has the same wording. [[Dervish Dance]] needs only that your other hand '
        f'hold no weapon or shield (Ask Your GM #{ask["dex"]}).',
    ])
    c.h('Which spells work with spellstrike')
    c.p('Only magus spells with a range of "touch": [[Shocking Grasp]], [[Corrosive Touch]], [[Chill Touch]], [[Frostbite]], [[Frigid Touch]], '
        '[[Vampiric Touch]], [[Force Punch]], [[Corrosive Consumption]] and more. Personal spells ([[Elemental Touch]], [[Defensive Shock]]) and '
        'rays don\'t, unless you take [[Close Range]] for rays. A hexcrafter can spellstrike curse spells, and Intensified Spell keeps '
        'shocking grasp and corrosive touch growing past 5 dice.', 'small')
    c.callout('tip', 'Shocking grasp, keen scimitar, critical hit',
              'A keen scimitar threatens on 15 to 20 (30% of rolls). At 7th, an intensified [[Shocking Grasp]] deals 7d6, 14d6 on a crit, plus '
              'the scimitar\'s doubled damage. That is why the crit-fisher is the default magus: [[Dervish Dance]] for Dex to damage, the arcane '
              'pool for keen, and [[Critical Strike]] at 12th for a second spell on a crit.')
