"""Ranger tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the ranger entries in the ranger class text
(bq.py class Ranger --text). Every array below was checked with tools/tools_pointbuy.py (25 points).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A ranger is a full-BAB hunter: a d10 martial with 6 + Int skills, a combat style whose bonus feats ignore prerequisites, a favored enemy '
        'bonus on attack and damage, an animal companion or a party buff at 4th, and divine spells from 1st to 4th level cast from Wisdom. It shoots, '
        'fights with two weapons or a big weapon, rides, scouts, tracks and traps. This tome is meant to be the one book you need to build any '
        'ranger: every class feature and capstone, all 29 combat styles, favored enemies and terrains, hunter\'s bond and the companions a ranger '
        'can take, all 62 archetypes, the 41 ranger traps and the hunter\'s tricks, rated spells from 1st to 4th, feats by style with plans to 20th, '
        'and twelve Build Paths, from the archer and the companion hunter to the skirmisher, the trapper, the horse lord and the shapeshifter.',
        'is the earliest ranger level at which a single-classed ranger can take or use the option. A ranger casts 1st-level spells from 4th, 2nd from '
        '7th, 3rd from 10th and 4th from 13th (the class table gives 0 slots at the first of those levels, so you need a Wisdom bonus spell).')


def glance(g):
    c = g.chapter('The Ranger at a Glance', 'Who should play one, how a ranger wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort, Ref', '6 + Int', 'Prepared divine, 1st to 4th (from 4th level)', 'Dex or Str, then Wis']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Striker and scout. Ranged damage first (the archery style is the best in the class); two-weapon, two-handed, mounted and '
                     'companion builds all work. Out of combat: tracking, Perception, Stealth, Survival and the wilderness.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude and Reflex, 6 + Int skills. Simple and martial weapons, light and medium armor, shields. '
                        'Combat style feats work only in light, medium or no armor.'],
        ['**Key abilities**', 'Dexterity for an archer or a finesse fighter, Strength for a two-handed or a mounted fighter. Wisdom runs spells, '
                              'hunter\'s bond duration, Will and Perception; 14 is enough for most rangers. Constitution for hit points.'],
        ['**Strengths**', 'Bonus feats that skip prerequisites (Manyshot without Dex 17, Improved Two-Weapon Fighting without Dex 17), a big '
                          'bonus against favored enemies, a companion or party buff, buff spells such as [[Gravity Bow]], [[Instant Enemy]] '
                          'and [[Barkskin]], and evasion at 9th.'],
        ['**Weaknesses**', 'Favored enemy and terrain only help some of the time. Fewer combat feats than a fighter. The companion lags three '
                           'levels behind a druid\'s. Spells start late and stop at 4th level.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a ranger does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Archer | The archery style gives Rapid Shot, Manyshot and Improved Precise Shot early and without their Dex prerequisites. Add [[Gravity Bow]], [[Instant Enemy]] and a companion, and the ranger is one of the best archers in the game. | ref=no
4 | Companion hunter | A companion that flanks, trips and shares your favored enemy and terrain bonuses. Weaker than a druid\'s, but [[Boon Companion]] closes the gap. | ref=no
4 | Two-weapon fighter | The two-weapon style hands out the whole Two-Weapon Fighting chain with no Dex prerequisites; a Str ranger with two weapons hits hard with favored enemy on every attack. | ref=no
4 | Two-handed fighter | The two-handed style gives Power Attack, Furious Focus and Great Cleave. Simple and strong. | ref=no
4 | Scout and skirmisher | Stealth, Perception, Survival, camouflage and hide in plain sight. The [[Skirmisher]] trades spells for hunter\'s tricks. | ref=no
3 | Mounted fighter | The mounted combat style and a horse or the [[Horse Lord]]\'s mount at full level from 12th. Great outdoors, hard in dungeons. | ref=no
3 | Trapper | The [[Trapper]] trades spells for ranger traps: battlefield control without a caster level. | ref=no
2 | Healer or caster | A few cure spells from 7th and a short buff list. A ranger supports with buffs, not as a caster. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Meditate an hour to prepare spells. Cast hour-long buffs: [[Longstrider]], and later [[Barkskin]] on the companion and '
                    '[[Magic Fang, Greater|greater magic fang]].'],
        ['Round 1', 'Buff or open: [[Gravity Bow]] or [[Lead Blades]], or [[Instant Enemy]] on the biggest threat from 10th. The companion closes in.'],
        ['Round 2+', 'Full attack every round. An archer stays still and shoots; a melee ranger stays next to the companion to flank.'],
        ['After the fight', 'Track the survivors. Cure spells from 7th, or a wand of [[Cure Light Wounds]] (it is on the ranger list, so you need no '
                            'Use Magic Device to use the wand).'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Your weapon\'s ability first; then Constitution and Wisdom', key='abilities')
    c.bottom('Dexterity for an archer or a finesse two-weapon fighter, Strength for a two-handed or Str two-weapon fighter. Then Constitution, and '
             'Wisdom 14 for spells and hunter\'s bond. Intelligence buys skills (you get 6 + Int). Charisma can be dumped unless you rely on wild empathy.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Dexterity** (archer) or **Strength** (melee)', 'Attack and damage. An archer still wants Str 14 for a composite bow\'s damage.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. You fight on the front line or draw fire.'],
        ['4', '**Wisdom**', 'Bonus spells (you get 0 slots at the first level of each spell level), DCs, hunter\'s bond rounds, Will, Perception and '
                            'Survival. 14 to 16 is plenty unless you trap or use hunter\'s tricks, which scale with Wisdom.'],
        ['3', '**Dexterity** (melee) or **Strength** (archer)', 'AC and Reflex for a melee ranger; damage on a composite bow for an archer.'],
        ['2', '**Intelligence**', 'More skill ranks. 6 + Int is already generous.'],
        ['1', '**Charisma**', 'Wild empathy and Handle Animal only. Dump it.'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Archer', '14', '17', '14', '11', '14', '7', 'Dex 19 after a +2 race. Raise Dex at every increase.'],
        ['Two-weapon (Str)', '16', '15', '14', '10', '14', '8', 'Str 18 after a +2 race; Dex 15 for AC.'],
        ['Two-handed', '17', '13', '14', '11', '14', '8', 'Str 19 after a +2 race.'],
        ['Finesse two-weapon', '12', '17', '14', '12', '14', '8', 'Dex to damage needs a feat or archetype (see [[ch:feats]]).'],
        ['Companion, mounted or trapper (Wis)', '15', '14', '14', '10', '16', '8', 'Wis 18 for more traps, tricks or spells.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the ranger entries in the reference files. A race with no ranger entry takes +1 hit point or +1 skill '
        'rank a level. The companion bonuses (half-orc, human, half-elf, gnome) only matter if you take an animal companion.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1 hit point or +1 skill rank for the companion each level. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus, low-light vision, and Multitalented. Favored class: +1 skill rank for the companion. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1 hit point for the companion. | abilities=+2 any
4 | Elf | Dex and Int, longbow proficiency, low-light vision. Favored class: +1/2 on critical confirmations with a longbow, shortbow or elven weapon (max +4). An archer\'s race. | abilities=+2 Dex, +2 Int, –2 Con
4 | Hobgoblin | Dex and Con with no penalty, darkvision. Favored class: +1/4 to one favored enemy bonus (max +1 per enemy). | abilities=+2 Dex, +2 Con
4 | Kasatha | Dex and Wis with no penalty, four arms. The [[Bow Nomad]]\'s race. | abilities=+2 Dex, +2 Wis
3 | Vanara | Dex and Wis, a prehensile tail, climb speed. Favored class: +1/4 dodge AC against favored enemies. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Tengu | Dex and Wis, swordtrained, gifted linguist. No ranger favored class entry. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Halfling | Dex and Cha, Small (+1 AC and attack), luck on saves. Favored class: +1/4 dodge AC against favored enemies. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Catfolk | Dex and Cha. Favored class: +1/2 on critical confirmations with claws, kukri, longbow, longsword, shortspear or shortbow. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Dwarf | Con and Wis. Favored class: wild empathy underground only (weak). Slow speed. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Gnome | Con and Cha, Small. Favored class: DR 1/magic for the companion, +1/2 per later pick (max 10). | abilities=+2 Con, +2 Cha, –2 Str
3 | Kobold | Dex, Small. Favored class: +1/4 extra target for hunter\'s bond (allies). Weak Str and Con. | abilities=+2 Dex, –4 Str, –2 Con
3 | Strix | Dex, flight from birth. Favored class: +1/2 round on the hunter\'s bond buff. | abilities=+2 Dex, –2 Cha
3 | Vine Leshy | Con and Wis, Small, plant traits. Favored class: +1/2 on Knowledge (nature) in your favored terrain. | abilities=+2 Con, +2 Wis, –2 Int
2 | Orc | +4 Str, but –2 to three mental scores. Favored class: +1 hit point for the companion. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
2 | Ratfolk | Dex and Int, Small. Favored class: +1 CMD for the companion when adjacent. | abilities=+2 Dex, +2 Int, –2 Str
''', extra='abilities')
    c.p(f'Races printed only in bestiaries or regional books (kasatha, vanara, tengu, strix, vine leshy) are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Archers want the first volley. |
4 | Magical Knack | +2 caster level in ranger (never above your Hit Dice). Your caster level is ranger level –3, so this fixes most of it. |
4 | Indomitable Faith | +1 Will, your weak save. |
3 | Killer | Add your weapon\'s critical multiplier to damage on a critical hit. Good with a scimitar, kukri or a keen weapon. |
3 | Deft Dodger | +1 Reflex. |
3 | Warrior of Old | +2 initiative. Elf only. |
3 | Elven Reflexes | +2 initiative. Half-elf only. |
3 | Hunter\'s Knack | +1 on readied attacks against favored enemies. For an archer who readies against casters. |
3 | Wisdom in the Flesh | Use Wis for one Str, Dex or Con skill (Stealth or Acrobatics). Needs a religion requirement in the trait text. |
2 | Beast Bond | +1 Handle Animal and Ride. Both are already class skills. |
2 | Armor Expert | –1 armor check penalty. For a ranger in a breastplate. |
2 | Heirloom Weapon | Your family weapon: +1 on attacks of opportunity or another small benefit. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Killer, Deft Dodger and Hunter\'s Knack are Combat; Magical Knack is '
        'Magic; Indomitable Faith is Faith.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Ref · 6 + Int skills · spells 1st to 4th', key='class-features')
    c.bottom('Three choices define a ranger: the combat style at 2nd (bonus feats with no prerequisites, see [[ch:combat-styles]]), hunter\'s bond '
             'at 4th (a companion or a party buff, see [[ch:hunters-bond]]) and your favored enemies. Choose favored enemies from what your campaign '
             'fights most; ask your GM. Humanoid (human) and outsider (evil) are the safest picks in most campaigns.')
    c.rated('feature', '''
5 | Combat style feat | Bonus feats at 2nd, 6th, 10th, 14th and 18th from your style\'s list, ignoring prerequisites. Lost in heavy armor. See [[ch:combat-styles]]. | lvl=2; db=Ranger
5 | Favored enemy | +2 on weapon attack and damage and on Bluff, Knowledge, Perception, Sense Motive and Survival against one creature type. A new enemy and +2 to one existing enemy at 5th, 10th, 15th and 20th. See [[ch:hunters-bond]]. | lvl=1; db=Ranger
5 | Hunter\'s bond | At 4th, an animal companion at ranger level –3 that shares your favored enemy and terrain bonuses, or a move action to give allies half your favored enemy bonus against one target for Wis rounds. Fixed once chosen. | lvl=4; db=Ranger
4 | Spells | Prepared divine spells, 1st to 4th, from the ranger list, Wisdom-based. Caster level is ranger level –3. Buffs: [[Gravity Bow]], [[Instant Enemy]], [[Barkskin]]. | lvl=4; db=Ranger
4 | Quarry | At 11th, a standard action to mark one favored enemy in sight: +2 insight on attacks against it and every critical threat confirms. | lvl=11; db=Ranger
4 | Evasion | At 9th, no damage on a successful Reflex save in light, medium or no armor. Improved evasion at 16th. | lvl=9; db=Ranger
3 | Favored terrain | +2 initiative and Knowledge (geography), Perception, Stealth and Survival in one terrain, and no trail. New terrains at 8th, 13th and 18th. | lvl=3; db=Ranger
3 | Improved quarry | At 19th, quarry as a free action and +4 insight on attacks. | lvl=19; db=Ranger
3 | Camouflage | At 12th, hide in your favored terrains with no cover or concealment. | lvl=12; db=Ranger
3 | Hide in plain sight | At 17th, Stealth while observed in your favored terrains. | lvl=17; db=Ranger
3 | Track | +1/2 level on Survival to follow tracks. | lvl=1; db=Ranger
2 | Wild empathy | Improve an animal\'s attitude (d20 + ranger level + Cha). | lvl=1; db=Ranger
2 | Endurance | The feat, free at 3rd. Needed for the Horizon Walker and Stalwart Defender. | lvl=3; db=Ranger
2 | Swift tracker | At 8th, track at full speed with no penalty. | lvl=8; db=Ranger
2 | Woodland stride | At 7th, move through nonmagical undergrowth at full speed. | lvl=7; db=Ranger
1 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields except tower shields. Heavy armor turns off your style feats. | lvl=1; db=Ranger
''')
    c.callout('tip', 'Favored enemy is a choice you make five times',
              'At 5th, 10th, 15th and 20th you take a new enemy and add +2 to any one enemy, so you can stack +6 or +8 on your main enemy or '
              'spread the bonus. A creature with two types uses only the higher bonus. [[Instant Enemy]] (3rd-level spell) makes any foe count as '
              'a favored enemy for a minute a level, which lets you stack all your +2 picks on one type and still use it against anything.')
    c.h('Level table (ranger 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Ranger', casting=True))
    c.p('Source: the ranger class table in the reference files. Spells per day only; your Wisdom adds bonus spells. A 0 means you get only the '
        'bonus spells for that level.', 'small')
    c.h('Capstones')
    c.p('A ranger\'s capstone is master hunter: track at full speed, and once a day per favored enemy type, a standard-action attack that forces a '
        'Fortitude save (DC 10 + 1/2 level + Wis) or the target dies. Chronicle of Legends lets you take one of the capstones below in its place. '
        'A character who traded a capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Dex and +4 Wis, or +8 to your weapon ability. | lvl=20; db=Ranger; src=Chronicle of Legends
4 | Great Beast | +4 Str, Dex, Con and Wis for your animal companion. Only with a companion. | lvl=20; db=Ranger; src=Chronicle of Legends
4 | Old Dog, New Tricks | Four combat feats. A ranger has five style feats, so it qualifies. | lvl=20; db=Ranger; src=Chronicle of Legends
4 | Seen It Before | Your favored enemy bonus as an insight bonus on saves against your favored enemies\' spells and abilities. | lvl=20; db=Ranger; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Ranger; src=Chronicle of Legends
3 | Master hunter | The ranger\'s own capstone. A save-or-die once a day per enemy type, but only against favored enemies, and many 20th-level foes make the save. | lvl=20; ref=no
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Ranger; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Ranger; src=Chronicle of Legends; ask={ask["leadership"]}
''')
