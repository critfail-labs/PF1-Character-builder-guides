"""Bloodrager tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the bloodrager entries in the bloodrager class text
(bq.py class Bloodrager --text). Every array below costs 25 points (checked by the build).
"""
from guidegen import chapters


def how_to_use(g):
    n = g.meta['counts']
    chapters.how_to_use(
        g,
        'A bloodrager is a full-BAB warrior whose rage wakes the magic in his blood: a d10 front-liner with 4 + Int skills, a bloodrage that adds '
        '+4 Str and Con, a bloodline that grows claws, wings, size or spell-like buffs while he rages, and a few spontaneous arcane spells from '
        f'4th level, cast from Charisma and castable while raging. This tome is meant to be the one book you need to build any bloodrager: every '
        f'class feature and capstone, all {n["bloodlines"]} bloodlines and {n["mutations"]} bloodline mutations, crossblooded pairings, rage powers '
        f'for the primalist, all {n["archetypes"]} archetypes, rated spells from 1st to 4th, feats by role with plans to 20th, and fifteen Build '
        'Paths, from the abyssal brute and the spell-breaker to the dragon disciple, the spelleater and the mounted bloodrider.',
        'is the earliest bloodrager level at which a single-classed bloodrager can take or use the option. A bloodrager casts 1st-level spells '
        'from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th.')


def glance(g):
    c = g.chapter('The Bloodrager at a Glance', 'Who should play one, how a bloodrager wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort', '4 + Int', 'Spontaneous arcane, 1st to 4th (from 4th level)', 'Str, Con, then Cha']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Melee striker. Two-handed weapon, claws or a polearm, with bloodline powers and a few self-buff spells on top. Out of '
                     'combat: Intimidate, Perception, Survival and athletics, and little else.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude only, 4 + Int skills. Simple and martial weapons, light and medium armor, shields. '
                        'Bloodrager spells ignore arcane spell failure in light or medium armor.'],
        ['**Key abilities**', 'Strength for attack and damage, Constitution for hit points and bloodrage rounds, Charisma 12 to 14 for spells and '
                              'some bloodline DCs. Dexterity 12 to 14 for AC. Most bloodline power DCs use Constitution.'],
        ['**Strengths**', 'A bloodrage that is a free action with no daily-use limit except rounds, blood casting (spells while raging), bloodline '
                          'powers that rival a sorcerer\'s, greater bloodrage at 11th (a free buff spell each rage), uncanny dodge, DR and the '
                          'best self-buffs in the game: [[Enlarge Person]], [[Shield]], [[Blood Armor]], [[Haste]], [[Stoneskin]].'],
        ['**Weaknesses**', 'Weak Reflex and Will outside a rage, few skills, few spells known, and you lose Int, Dex and Cha skills and anything '
                           'needing patience while raging. Fatigue after the rage (until 17th). Spells only reach 4th level.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a bloodrager does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed striker | Power Attack, a big weapon, +4 Str from bloodrage and a size increase from [[Abyssal Bloodline|Abyssal]] or [[Enlarge Person]]. Simple and one of the strongest melee builds in the game. | ref=no
5 | Natural attacker | Claws from [[Abyssal Bloodline|Abyssal]], [[Draconic Bloodline|Draconic]] or [[Sphinx Bloodline|Sphinx]], or rage powers on a [[Primalist]]. Two claws at full BAB, and pounce later for a primalist. | ref=no
4 | Spell-breaker | The [[Arcane Bloodline|Arcane]] bloodline: blur or protection from arrows, then haste or displacement, every time you rage, and punishing enemy casters. | ref=no
4 | Tank and survivor | DR, uncanny dodge, a [[Spelleater]]\'s fast healing or the [[Steelblood]]\'s heavy armor, plus [[Stoneskin]] and [[False Life, Greater|greater false life]]. | ref=no
3 | Mounted charger | The [[Bloodrider]] gives a mount at level –4. Fine outdoors, slow to come online. | ref=no
3 | Grappler and maneuver fighter | A [[Blood Conduit]] delivers touch spells through grapples and trips. | ref=no
2 | Blaster or support caster | Four spell levels, few spells known and Charisma as a third priority. A bloodrager casts to buff himself. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Choose nothing: you are a spontaneous caster. Cast long buffs only if you have slots to spare ([[False Life]], '
                    '[[Ablative Barrier]] or [[Mage Armor]] at an hour a level).'],
        ['Round 1', 'Enter bloodrage as a free action. Cast your round-1 buff ([[Enlarge Person]] takes a full round; [[Shield]] or [[Blood Armor]] '
                    'a standard action), or charge if the foe is close. From 11th, greater bloodrage applies a 2nd-level touch or personal spell '
                    'as you enter the rage, so you can charge at once.'],
        ['Round 2+', 'Full attack. Move only to reach a new target; end the rage as a free action when the fight is won to save rounds.'],
        ['After the fight', 'You are fatigued for twice the rounds you raged (until 17th). Rest a minute before the next fight if you can. A wand of '
                            '[[Cure Light Wounds]] needs Use Magic Device or a friend.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength and Constitution first; Charisma 12 to 14 for spells', key='abilities')
    c.bottom('Strength first, then Constitution (hit points, bloodrage rounds and most bloodline DCs), then Charisma 12 to 14 so you can cast '
             '2nd-level spells and get bonus slots. Dexterity 12 to 14 for AC. Intelligence and Wisdom can sit at 8 to 12.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage. Bloodrage adds +4 (+6 at 11th, +8 at 20th) on top.'],
        ['4', '**Constitution**', 'Hit points, Fortitude, rounds of bloodrage (4 + Con modifier + 2 a level after 1st) and the save DC of most '
                                  'bloodline powers (breath weapon, staggering strike, confusing critical).'],
        ['3', '**Charisma**', 'Spells: you need Cha 11 for 1st-level spells and Cha 14 for 4th. Bonus spells per day. Some bloodline DCs (evil '
                              'eye, roar, unnerving gaze) and Intimidate.'],
        ['3', '**Dexterity**', 'AC and Reflex. Medium armor caps it; 12 to 14 is enough.'],
        ['2', '**Wisdom**', 'Will (your weak save outside a rage) and Perception.'],
        ['1', '**Intelligence**', 'Skill ranks only. 8 is fine; 10 if you want Knowledge (arcana) for the Dragon Disciple.'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Standard', '17', '14', '14', '8', '12', '12', 'Str 19 after a +2 race. The default for most paths.'],
        ['Strength first', '18', '12', '14', '8', '11', '12', 'Str 20 after a +2 race. Raise Str at every increase.'],
        ['Raging Vitality', '16', '14', '15', '8', '12', '13', 'Con 15 for Raging Vitality; Cha 13 rounds to 14 at 4th.'],
        ['Caster-leaning', '16', '13', '14', '8', '9', '16', 'For the Dragon Disciple, a metamagic rager or a hag-blooded caster.'],
        ['Controlled rage (urban)', '14', '16', '14', '10', '10', '14', 'For an urban bloodrager who puts the bonus where it is needed.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the bloodrager entries in the reference files. A race with no bloodrager entry takes +1 hit point or '
        '+1 skill rank a level. Ability changes are from each race record.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1 round of bloodrage a level. | abilities=+2 any
5 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1 round of bloodrage a level. | abilities=+2 any
4 | Orc | +4 Str, but –2 to three mental scores (Cha hurts your spells). No bloodrager favored class entry. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
4 | Hobgoblin | Dex and Con with no penalty, darkvision. No bloodrager favored class entry. | abilities=+2 Dex, +2 Con
4 | Shabti | Con and Cha with no penalty. Favored class: +1/4 bloodrager level for bloodline powers (the same as the gnome). | abilities=+2 Con, +2 Cha
3 | Dwarf | Con and Wis, slow and steady. Favored class: +1 round of bloodrage a level. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Half-Elf | A flexible +2, low-light vision, Multitalented. Favored class: +1/4 to the blood sanctuary bonus. | abilities=+2 any
3 | Aasimar | Wis and Cha, darkvision. No bloodrager favored class entry; good for a celestial bloodrager. | abilities=+2 Wis, +2 Cha
3 | Oread | Str and Wis; slow speed. No bloodrager favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha
3 | Aphorite | Str and Int; –2 Dex. No bloodrager favored class entry. | abilities=+2 Str, +2 Int, –2 Dex
3 | Strix | Dex, darkvision and low-light vision, but –2 Cha. Favored class: +1 round of bloodrage a level. | abilities=+2 Dex, –2 Cha
3 | Wyvaran | Dex and Wis, a flight racial trait, darkvision. Favored class: +1 round of bloodrage a level. | abilities=+2 Dex, +2 Wis, –2 Int
2 | Gnome | Con and Cha, Small, –2 Str. Favored class: +1/4 bloodrager level for bloodline powers. | abilities=+2 Con, +2 Cha, –2 Str
2 | Elf | Dex and Int, –2 Con. Favored class: +1 foot of speed (it matters every 5 picks). | abilities=+2 Dex, +2 Int, –2 Con
2 | Catfolk | Dex and Cha. Favored class: +1 foot of speed, as the elf. The race the [[Prowler at World's End]] is written for. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Halfling | Dex and Cha, Small, –2 Str. Favored class: +1/4 dodge AC while bloodraging against larger foes. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gathlain | Dex and Cha, Small, –2 Con. Favored class: +1 round of bloodrage a level. | abilities=+2 Dex, +2 Cha, –2 Con
1 | Tiefling | Dex and Int, –2 Cha. No bloodrager favored class entry. | abilities=+2 Dex, +2 Int, –2 Cha
1 | Drow | Dex and Cha, –2 Con. Favored class: +1/2 on concentration checks when taking damage. | abilities=+2 Dex, +2 Cha, –2 Con
1 | Kitsune | Dex and Cha, –2 Str. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
''', extra='abilities')
    c.p(f'Races printed only in bestiaries or regional books (shabti, wyvaran, strix, gathlain, kitsune, aphorite) are Ask Your GM #{ask["races"]}. '
        'The extra-rounds favored class bonus (human, half-orc, dwarf, strix, wyvaran, gathlain) is the safe default; the shabti and gnome bonus '
        'raises bloodline power numbers (claw damage steps, breath dice, fast healing) and is the stronger pick once you have Con 14.', 'small')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. A bloodrager wants to rage and charge first. |
4 | Indomitable Faith | +1 Will, your weak save outside a rage. |
4 | Fate's Favored | Every luck bonus you have is 1 higher. With the [[Destined Bloodline|Destined]] bloodline that is +1 AC and saves from 4th. |
3 | Unscathed | Each energy resistance you have rises by 2. Most bloodlines give one or two resistances from 4th or 8th. |
2 | Magical Knack | +2 caster level for one class, never above your Hit Dice. Useful for a multiclassed bloodrager, or if your GM sets your caster level below your level. | ask={ask["caster"]}
3 | Killer | Add your weapon\'s critical multiplier to critical hit damage. Good with a scythe, greataxe or pick. |
3 | Deft Dodger | +1 Reflex. |
3 | Anatomist | +1 to confirm critical hits. For aberrant, fey and kyton bloodlines, whose 1st-level power triggers on a critical. |
2 | Draconic Lineage | Race trait: +1 on saves against fear and against dragons\' effects. You must take the draconic bloodline. |
2 | Cruel Rager | Half-orc race trait: regain 1 round of rage when you confirm a critical hit while raging, once per rage. Whether bloodrage counts is a GM call. | ask={ask["rage_traits"]}
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Killer, Deft Dodger, Anatomist are Combat; Magical Knack '
        'and Unscathed are Magic; Indomitable Faith and Fate\'s Favored are Faith.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort · 4 + Int skills · spells 1st to 4th', key='class-features')
    c.bottom('Bloodrage and your bloodline are the class. Pick the bloodline for its 1st, 4th and 8th-level powers (you live with them all '
             'campaign); see [[ch:bloodlines]]. Greater bloodrage at 11th is the class\'s big spike: a free 2nd-level self-buff every time you '
             'rage. Bloodrage counts as rage for feats, magic items and spells, so [[Extra Rage]], [[Raging Vitality]] and a [[Furious]] weapon '
             'all work. It is not the rage power class feature, so [[Extra Rage Power]] is closed to you unless an archetype says otherwise.')
    c.rated('feature', f'''
5 | Bloodrage | A free action: +4 morale to Str and Con, +2 morale on Will, –2 AC, for 4 + Con modifier rounds a day plus 2 a level after 1st. No Int, Dex or Cha skills (except Acrobatics, Fly, Intimidate, Ride) and nothing that needs patience while raging. Fatigued afterwards for twice the rounds raged. Counts as rage for feats, items and spells. | lvl=1; db=Bloodrager
5 | Bloodline | One bloodline at 1st, fixed for life: powers at 1st, 4th, 8th, 12th, 16th and 20th (most work only while bloodraging), a bonus feat from its list at 6th and every 3 levels (you must meet the prerequisites), and a bonus spell known at 7th, 10th, 13th and 16th. See [[ch:bloodlines]]. | lvl=1; db=Bloodrager
5 | Greater bloodrage | At 11th, bloodrage gives +6 Str and Con and +3 Will, and as you enter it you can apply a bloodrager spell of 2nd level or lower with a range of touch or personal to yourself, at the cost of a slot. It lasts the whole rage. Counts as greater rage. | lvl=11; db=Bloodrager
5 | Blood casting | At 4th, cast bloodrager spells while bloodraging, cast defensively and make concentration checks. Spells from other classes still can\'t be cast in a rage. | lvl=4; db=Bloodrager
4 | Spells | Spontaneous arcane spells from the bloodrager list, 1st to 4th level, Charisma-based (Cha 10 + spell level to cast). Two spells known at 4th, rising to six each of 1st to 3rd and five of 4th; a spell swap at 8th and every 3 levels. No arcane spell failure in light or medium armor. See [[ch:spells]]. | lvl=4; db=Bloodrager; ask={ask["caster"]}
4 | Uncanny dodge | At 2nd, never flat-footed and you keep your Dex bonus against invisible attackers. Improved uncanny dodge at 5th: you can\'t be flanked except by a rogue four levels higher. | lvl=2; db=Bloodrager
4 | Damage reduction | DR 1/— at 7th, rising by 1 at 10th, 13th, 16th and 19th (DR 5/—). | lvl=7; db=Bloodrager
4 | Fast movement | +10 ft. land speed in light or medium armor without a heavy load. A free charge range boost. | lvl=1; db=Bloodrager
4 | Tireless bloodrage | At 17th, no fatigue when the bloodrage ends: rage, stop and rage again. | lvl=17; db=Bloodrager
3 | Blood sanctuary | At 3rd, +2 on saves against spells you or an ally cast: stand in your wizard\'s fireball. | lvl=3; db=Bloodrager
3 | Indomitable will | At 14th, +4 on Will saves against enchantment spells while bloodraging. | lvl=14; db=Bloodrager
3 | Improved uncanny dodge | At 5th, you can\'t be flanked (see uncanny dodge). | lvl=5; db=Bloodrager
2 | Eschew Materials | The feat, free at 4th. You rarely need spell components anyway. | lvl=4; db=Bloodrager
1 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields except tower shields. A shield or heavy armor brings back arcane spell failure for spells with somatic components. | lvl=1; db=Bloodrager
''')
    c.callout('tip', 'Greater bloodrage: which spells work',
              'Only touch or personal spells of 2nd level or lower qualify, so [[Enlarge Person]] (close range) and [[Haste]] (3rd level, close '
              'range) do not. Good picks: [[Blood Armor]], [[False Life]], [[Mirror Image]], [[Bull\'s Strength]] (if you have no belt), '
              '[[Ironskin]], [[Protection from Arrows]], [[Resist Energy]], [[Long Arm]] and [[Shield]]. Mighty bloodrage at 20th lifts the '
              'level limit (4th-level [[Stoneskin]] is touch).')
    c.h('Level table (bloodrager 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Bloodrager', casting=True))
    c.p('Source: the bloodrager class table in the reference files. Spells per day only; your Charisma adds bonus spells. You know 2 1st-level '
        'spells at 4th, and up to 6 of each level by 15th to 18th, plus your bloodline spells.', 'small')
    c.h('Capstones')
    c.p('A bloodrager\'s capstone is mighty bloodrage: +8 Str and Con and +4 Will in a rage, and the greater bloodrage spell can be of any level. '
        'Chronicle of Legends lets you take one of the capstones below in its place. A character who traded a capstone away through an archetype '
        'can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Mighty bloodrage | The bloodrager\'s own capstone: +8 Str and Con and +4 Will, and the greater bloodrage spell is no longer limited to 2nd level or lower (it still costs a slot). | lvl=20; ref=no
4 | Empowered Bloodrage | Apply two spells as you enter a bloodrage instead of one. It replaces mighty bloodrage, so you stay at +6 Str and Con and the 2nd-level limit. | lvl=20; src=Chronicle of Legends; db=Bloodrager
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +4 Str and +4 Con, or Str and Cha. | lvl=20; src=Chronicle of Legends; db=Bloodrager
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Bloodrager
3 | Deep Magics | One more spell known of each level you can cast. | lvl=20; src=Chronicle of Legends; db=Bloodrager
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Bloodrager
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Bloodrager; ask={ask["leadership"]}
''')
