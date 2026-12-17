"""Inquisitor tome: how to use, at a glance, abilities/races/traits, class features, judgments and capstones.

Favored class bonuses are the inquisitor entries in the class text (text/classes.json index 23, dump in /tmp/inq/class.txt). Judgment
numbers are from the class text. Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'An inquisitor is a 3/4-BAB divine hunter: a d8 warrior in medium armor with good Fortitude and Will, 6 + Int skills, spontaneous '
        'divine spells to 6th level cast from Wisdom, and judgment, a swift-action buff that lasts the whole fight and grows to three at once. '
        'Bane adds +2 attack and 2d6 damage against the creature type you name, teamwork feats work alone thanks to solo tactics, and Wisdom '
        'goes on initiative and monster lore. This tome is meant to be the one book you need to build any inquisitor: every class feature, '
        'judgment and capstone, domains and all 39 inquisitions, all 38 archetypes, teamwork feats and feats by role with plans to 20th, rated '
        'spells from 0 to 6th, and thirteen Build Paths, from the judge with a greatsword and the bow inquisitor to the face, the hunter with an '
        'animal companion, the tactician, the living grimoire who fights with a holy book and the hexenhammer.',
        'is the earliest inquisitor level at which a single-classed inquisitor can take or use the option. An inquisitor casts 1st-level spells '
        'from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th.')


def glance(g):
    c = g.chapter('The Inquisitor at a Glance', 'Who should play one, how an inquisitor wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Fort, Will', '6 + Int', 'Spontaneous divine, 0 to 6th', 'Wis, then Str (or Dex)']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A striker who also scouts, talks and buffs. Judgment and bane make an inquisitor hit like a fighter in a long fight; '
                     '6 + Int skills and Wisdom on initiative, Perception and Sense Motive make one the party\'s eyes.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Will. Simple weapons, the hand crossbow, longbow, repeating crossbow, shortbow and '
                        'the deity\'s favored weapon; light and medium armor, shields (not tower shields). A long skill list.'],
        ['**Key abilities**', 'Wisdom runs spells, initiative, monster lore and most inquisition and domain powers: 14 to 16 to start. Strength '
                              'for melee (Dexterity for a bow). Constitution for hit points.'],
        ['**Strengths**', 'Judgment (a free buff that lasts the fight, two at 8th, three at 16th), bane (+2 attack, +2d6 damage, 4d6 from '
                          '12th), solo tactics, cunning initiative, stalwart at 11th, and the best skills of any divine class.'],
        ['**Weaknesses**', '3/4 BAB and few feats. Judgment uses are few early (1 a day at 1st). Bane lasts only rounds equal to your level a '
                           'day. Spells known are few, so pick carefully. Proficient with few martial weapons unless your deity\'s weapon is one '
                           f'(Ask Your GM).'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What an inquisitor does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Melee striker | Judgment of destruction, bane and a two-handed weapon. Divine Favor and Divine Power push accuracy to fighter levels. | ref=no
5 | Archer | A longbow is on the proficiency list, bane works on arrows, and judgment of destruction adds to every arrow. | ref=no
4 | Skill monkey and scout | 6 + Int skills, Wisdom on Perception and Sense Motive, stern gaze on Intimidate and Sense Motive. | ref=no
4 | Face | Stern gaze and a Wisdom-for-Charisma inquisition ([[Conversion Inquisition|conversion]], [[Heresy Inquisition|heresy]]) make a strong face. | ref=no
4 | Teamwork leader | Solo tactics gives you your teamwork feats alone; the [[Tactical Leader]] and [[Vigilant Defender]] share them with the party. | ref=no
3 | Off-healer | Healing judgment, cure spells and a few condition removers. Not a main healer. | ref=no
3 | Caster | Spontaneous 6th-level divine spells with few known. Buffs and debuffs, not blasts. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Spells are spontaneous: no preparation. Cast long buffs (Magic Weapon, Greater) in the morning once you can.'],
        ['Round 1', 'Pronounce judgment (a swift action) and act on high initiative (Wisdom adds to it). From 5th, bane on your weapon (a swift '
                    'action) against the creature type in front of you: plan your first two rounds\' swift actions.'],
        ['Round 2+', 'Full attack, or cast Divine Favor or a debuff. Switch judgments as a swift action as the fight changes (healing when hurt, '
                     'protection when focused).'],
        ['After the fight', 'Judgment and bane end. Count your judgment uses; bane rounds are per day.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Wisdom first; then Strength or Dexterity, then Constitution', key='abilities')
    c.bottom('Wisdom 14 to 16 (spells, initiative, inquisition powers), Strength 16 to 17 (or Dexterity for a bow), Constitution 14. '
             'Intelligence 10 to 12 for skills. Charisma is the dump stat unless you face without a Wisdom inquisition.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Wisdom**', 'Spell DCs and bonus spells, cunning initiative, monster lore, Perception, Sense Motive, and most inquisition and '
                            'domain power uses.'],
        ['5', '**Strength** (or **Dexterity** for a bow)', 'Attack and damage.'],
        ['4', '**Constitution**', 'Hit points on a d8.'],
        ['3', '**Intelligence**', 'More skills on a 6 + Int class.'],
        ['2', '**Dexterity** (melee)', 'AC in medium armor (max Dex +3 in a breastplate). 12 to 13.'],
        ['1', '**Charisma**', 'Bluff, Diplomacy and Intimidate, which conversion and heresy move to Wisdom. Dump it.'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Melee', '17', '12', '14', '10', '14', '10', 'Str 19 or Wis 16 after a +2 race.'],
        ['Archer', '12', '17', '14', '12', '14', '8', 'Dex 19 after a +2 race; Str 12 for a composite bow.'],
        ['Caster or face', '14', '13', '14', '11', '17', '8', 'Wis 19 after a +2 race, for conversion or heresy.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the inquisitor entries in the inquisitor class text. A race with no entry takes +1 hit point or +1 '
        f'skill rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional '
        f'books or campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: one more spell known (at least one level below your highest). The best bonus on the list. | abilities=+2 any
4 | Half-Elf | A flexible +2. Favored class: +1/4 to the times a day you can change your newest teamwork feat. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision. Favored class: +1/2 on Intimidate and on Knowledge to identify creatures. | abilities=+2 any
4 | Dwarf | Con and Wis, darkvision. Favored class: +1/2 level for one judgment\'s effects. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Aasimar | Wis and Cha. Favored class: +1/2 on Intimidate, Knowledge and Sense Motive against outsiders. | abilities=+2 Wis, +2 Cha
4 | Elf | Dex and Int, for an archer. Favored class: one more spell known, as the human\'s. Weak Con. | abilities=+2 Dex, +2 Int, –2 Con
3 | Duergar | Con and Wis. Favored class: +1/6 judgment a day. Cha –4 doesn\'t matter much. | abilities=+2 Con, +2 Wis, –4 Cha
3 | Hobgoblin | Dex and Con. Favored class: +1 on concentration for inquisitor spells. | abilities=+2 Dex, +2 Con
3 | Drow | Dex and Cha. Favored class: 1/4 of a teamwork feat. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Halfling | Dex and Cha, Small. Favored class: +1/4 teamwork feat changes a day. Weak Str: an archer. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Tiefling | Dex and Int. Favored class: +1/2 on Intimidate and Knowledge to identify creatures. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Ratfolk | Dex and Int, Small. Favored class: +1/2 on Sense Motive and Knowledge (dungeoneering) to identify creatures. | abilities=+2 Dex, +2 Int, –2 Str
3 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gnome | Con and Cha, Small. Favored class: +1 on concentration for inquisitor spells. Weak Str. | abilities=+2 Con, +2 Cha, –2 Str
2 | Catfolk | Dex and Cha. Favored class: +1/2 to your track bonus. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Dhampir | Dex and Cha. Favored class: +1/2 on Intimidate to demoralize humanoids. | abilities=+2 Dex, +2 Cha, –2 Con
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative, on top of cunning initiative. Judge first. |
4 | Magical Lineage | Metamagic on one chosen spell costs one level less (not below the spell's own level, official FAQ). Quicken Divine Favor sooner. |
4 | Fate\'s Favored | +1 to every luck bonus: [[Divine Favor]], [[Divine Power]] and [[Prayer]]. |
3 | Indomitable Faith | +1 Will. |
3 | Deft Dodger | +1 Reflex, your weak save. |
3 | Armor Expert | –1 armor check penalty, for Stealth in medium armor. |
3 | Heirloom Weapon | Proficiency with one weapon and a small bonus: a martial weapon if your deity\'s isn\'t useful. |
2 | Anatomist | +1 to confirm critical hits. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Deft Dodger, Armor Expert and Anatomist are Combat; Magical Lineage is '
        'Magic; Fate\'s Favored and Indomitable Faith are Faith; Heirloom Weapon is Equipment.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 6 + Int skills · spells 0 to 6th', key='class-features')
    c.bottom('Judgment is the class: a swift action at the start of each fight for a buff that lasts until it ends. Pick destruction for '
             'damage, then switch to healing or protection when the fight turns. Bane at 5th adds +2 attack and 2d6 damage for rounds equal '
             'to your level a day. Solo tactics makes your teamwork feats work without a trained party.')
    c.rated('feature', '''
5 | Judgment | A swift action: a bonus that lasts until the combat ends. 1 a day at 1st, +1 at 4th and every 3 levels (7 at 19th). Change the type as a swift action. The judgments are rated below. | lvl=1; db=Inquisitor
5 | Bane | From 5th, a swift action gives one weapon bane (+2 attack, +2d6 damage) against one creature type (and subtype for humanoids and outsiders) for rounds equal to your level a day; change the type as a swift action. | lvl=5; db=Inquisitor
5 | Spells | Spontaneous divine spells, 0 to 6th, from the inquisitor list, Wisdom-based. Few known (rated in [[ch:spells]]). | lvl=1; db=Inquisitor
5 | Solo tactics | From 3rd, allies count as having your teamwork feats for your benefit. | lvl=3; db=Inquisitor
4 | Teamwork feat | A bonus teamwork feat at 3rd and every 3 levels. Swap the newest one as a standard action, Wis-modifier times a day. | lvl=3; db=Inquisitor
4 | Second judgment | From 8th, each judgment use gives two judgments; three at 16th (third judgment). | lvl=8; db=Inquisitor
4 | Cunning initiative | From 2nd, add Wisdom to initiative as well as Dexterity. | lvl=2; db=Inquisitor
4 | Greater bane | From 12th, bane deals 4d6. | lvl=12; db=Inquisitor
4 | Stalwart | From 11th, a successful Fortitude or Will save against an effect that is reduced on a save avoids it entirely, in light, medium or no armor. | lvl=11; db=Inquisitor
4 | Domain | One domain from your deity: its powers at your inquisitor level, but no domain spells or slots. Or an inquisition (see [[ch:faith]]). | lvl=1; db=Inquisitor
3 | Stern gaze | +1/2 level (min +1) morale bonus on Intimidate and Sense Motive. | lvl=1; db=Inquisitor
3 | Monster lore | Add Wisdom to Knowledge checks to identify creatures. | lvl=1; db=Inquisitor
3 | Discern lies | From 5th, discern lies for rounds equal to your level a day, as an immediate action. | lvl=5; db=Inquisitor
3 | Exploit weakness | From 14th, your critical hits ignore DR and stop regeneration for a round; +1 damage per die against energy vulnerability. | lvl=14; db=Inquisitor
3 | Slayer | From 17th, one judgment each use counts as 5 levels higher, but can\'t be changed. | lvl=17; db=Inquisitor
2 | Track | From 2nd, +1/2 level on Survival to follow tracks. | lvl=2; db=Inquisitor
2 | Detect alignment | At will: detect chaos, evil, good or law, one at a time. | lvl=2; db=Inquisitor
3 | Weapon and armor proficiency | Simple weapons, hand and repeating crossbows, longbow, shortbow and your deity\'s favored weapon; light and medium armor and shields. | lvl=1; db=Inquisitor
''')
    c.h('Judgments, rated')
    c.p('Bonuses are sacred (profane if you are evil; a neutral inquisitor picks one, once). From 8th you hold two at once, from 16th three, '
        'and you can change one as a swift action. A dwarf\'s favored class bonus raises one judgment\'s level.', 'small')
    c.rated('judgment', '''
5 | Destruction | +1 sacred bonus on weapon damage, +1 per 3 levels (+7 at 18th). Your default. | lvl=1; db=Inquisitor
5 | Justice | +1 on attack rolls, +1 per 5 levels; doubled to confirm criticals from 10th. Your second judgment at 8th. | lvl=1; db=Inquisitor
4 | Healing | Fast healing 1, +1 per 3 levels. Switch to it when the fight is won but not over, or to stay up. | lvl=1; db=Inquisitor
4 | Protection | +1 AC, +1 per 5 levels; doubled against critical confirmations from 10th. | lvl=1; db=Inquisitor
4 | Purity | +1 on all saves, +1 per 5 levels; doubled against curses, diseases and poisons from 10th. Your third judgment at 16th. | lvl=1; db=Inquisitor
3 | Smiting | Weapons count as magic for DR; aligned from 6th; adamantine from 10th. Bane makes up for little. | lvl=1; db=Inquisitor
3 | Resistance | Energy resistance 2 against one type, +2 per 3 levels. Against a dragon or an elemental. | lvl=1; db=Inquisitor
2 | Resiliency | DR 1/magic, +1 per 5 levels; DR/alignment from 10th. Small. | lvl=1; db=Inquisitor
2 | Piercing | +1 on concentration and caster level checks against spell resistance, +1 per 3 levels. For a caster build. | lvl=1; db=Inquisitor
''')
    c.h('Level table (inquisitor 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Inquisitor', casting=True))
    c.p('Source: the inquisitor class table in the reference files. Spells per day; your Wisdom adds bonus spells. Spells known are fixed by the '
        'class table and do not grow with Wisdom.', 'small')
    c.h('Capstones')
    c.p('An inquisitor\'s capstone is true judgment: once a judgment is active, a swift action and one attack force a Fortitude save or die (DC '
        '10 + 1/2 level + Wis), usable every 1d4 rounds. Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded the capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +4 Wis and +4 Str, or +8 to one. | lvl=20; db=Inquisitor; src=Chronicle of Legends
4 | True judgment | The inquisitor\'s own capstone: save-or-die every few rounds at 20th, but many foes resist. | lvl=20; ref=no
4 | Deep Magics | One more spell known at each spell level. Big for a class with few spells known. | lvl=20; db=Inquisitor; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Inquisitor; src=Chronicle of Legends
3 | Team Leader | Each day, train up to Wis-modifier characters: they gain three of your teamwork feats for 24 hours. | lvl=20; db=Inquisitor; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Inquisitor; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Inquisitor; src=Chronicle of Legends; ask={ask["leadership"]}
''')
