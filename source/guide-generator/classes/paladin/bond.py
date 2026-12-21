"""Paladin tome: divine bond (weapon, mount and the Healer's Handbook spirit bonds), the paladin mount list, and oaths.

The weapon bond, mount list and mount rules are from the paladin class text (text/classes.json). Weapon property costs are from each
property's item record in builder-ref. Mount statistics are from the companion entries in builder-ref (group companion-druid-companions);
a bonded mount uses the paladin's full level as its effective druid level. Oath notes are from each oath's text (group paladin-oaths).
"""
from classes.common.companion_rows import COMPANION_ARCHETYPES


def divine_bond(g, ask):
    c = g.chapter('Divine Bond and Mounts', 'A weapon that grows to +6, a mount at full level, or a celestial spirit', key='divine-bond')
    c.bottom('Take the weapon bond unless you want to ride. It adds up to +6 of enhancement or properties for a minute a level, which saves '
             'thousands of gold and adapts to each fight: holy against evil, speed for an extra attack, disruption against undead. A mounted '
             'knight takes the mount: a [[Horse]] for a Medium paladin or a [[Pony]] or [[Wolfdog]] for a Small one, at your full level as '
             'a druid\'s companion.')
    c.table(['Paladin level', '5', '8', '9', '11', '13', '14', '17', '20'], [
        ['Weapon bonus', '+1', '+2', '+2', '+3', '+3', '+4', '+5', '+6'],
        ['Uses a day (weapon or mount call)', '1', '1', '2', '2', '3', '3', '4', '4'],
    ], [0.30] + [0.0875] * 8, small=True, title='Divine bond by level')
    c.table(['', 'Weapon bond'], [
        ['**Action and duration**', 'A standard action calls a celestial spirit into the weapon for 1 minute per paladin level. It sheds torchlight.'],
        ['**Bonus**', 'Add the bonus as enhancement (to a maximum of +5) or spend it on properties: axiomatic (+2), brilliant energy (+4), '
                      'defending (+1), disruption (+2), flaming (+1), flaming burst (+2), holy (+2), keen (+1), merciful (+1), speed (+3). '
                      'A nonmagical weapon needs +1 enhancement before any property. Duplicate properties don\'t stack.'],
        ['**Two weapons**', 'Each use enhances one weapon or one end of a double weapon. Official FAQ: you can spend two daily uses to enhance two '
                            'weapons or both ends. [[Dual Enhancement]] does both with one use.'],
        ['**If it breaks**', 'Lose the bond for 30 days or until you gain a level, with –1 on attack and weapon damage meanwhile.'],
        ['**Good picks**', 'Against evil: holy (+2d6 against evil). Against anything: speed (an extra attack in a full attack) from 11th, or '
                           'keen on a high-threat weapon. Against undead: disruption. Put the rest into enhancement only when your weapon is '
                           'below +5.'],
    ], [0.18, 0.82], small=False)
    c.table(['', 'Mount bond'], [
        ['**What you get**', 'A mount that functions as a druid\'s animal companion at your full paladin level, with Intelligence 6 or more. '
                             'A full-round action calls it to your side (once a day at 5th, +1 use every 4 levels, as a spell of 1/3 your level).'],
        ['**Later**', 'At 11th it gains the celestial template and counts as a magical beast for spells; at 15th it has spell resistance equal '
                      'to your level + 11.'],
        ['**If it dies**', 'No new mount for 30 days or until you gain a level, with –1 on attack and weapon damage meanwhile. '
                           '[[Raise Animal Companion]] is on your list at 4th level.'],
        ['**Upgrades**', '[[Monstrous Mount]] (Handle Animal and Ride 4 ranks) for an exotic steed; [[Huntmaster]] (human) treats you as a '
                         'level higher for a horse. Item slots and companion spells are Ask Your GM #' + str(ask['mount_slots']) + '.'],
    ], [0.18, 0.82], small=False)
    c.h('Paladin mounts')
    c.p('The mount list in the paladin class text. Medium paladins choose from camel, elk, giraffe, horse, giant seahorse, yak and zebra; Small '
        'paladins from antelope, boar, capybara, dog, eohippus, pony, ram, reindeer, stag, giant weasel and wolfdog. "4th-level advancement" in a '
        'companion entry arrives at paladin 4th, before the bond itself, so your mount starts advanced at 5th.', 'small')
    c.rated('mount', '''
5 | Horse | Large, 50 ft., +4 natural armor, bite and two hooves; combat trained at 4th-level advancement. The standard Medium mount. |
4 | Camel | Large, 50 ft., Str 18 and a sickening spit. Desert campaigns. |
4 | Zebra | Large, 50 ft., primary hooves. A horse with a different look. |
4 | Wolfdog | Medium, 40 ft., a bite that adds 1d4 bleed at 4th-level advancement. The best Small paladin mount. |
4 | Pony | Medium, 40 ft., combat trained at 4th-level advancement. The plain Small mount. |
3 | Elk | Medium, 50 ft.; Large with +8 Str at paladin 7th. |
3 | Giraffe | Medium, 50 ft., two hooves; Large at paladin 7th. |
3 | Yak | Large, 30 ft., gore, and a pack animal at 4th-level advancement. Slow. |
3 | Boar | Small, Medium at 4th-level advancement, +6 natural armor and ferocity. A tough Small mount. |
3 | Dog | Small, Medium at 4th-level advancement, 40 ft. |
3 | Ram | Small, Medium at 4th-level advancement with powerful charge and Improved Bull Rush. |
3 | Seahorse, Giant | Large, swim 30 ft. only. Underwater campaigns. |
2 | Antelope | Small, 60 ft., Dex 17. Fast but fragile. |
2 | Stag | Small, Medium at 4th-level advancement with gore and hooves. |
2 | Reindeer | Medium, 50 ft., ignores ice and snow terrain. Cold campaigns. |
2 | Weasel, Giant | Small, Medium at 4th-level advancement, grab and blood drain. |
2 | Capybara | Medium, 30 ft., swim 20 ft. |
2 | Eohippus | Small, 40 ft., no size increase. |
''', title='Mounts on the paladin list')
    c.p('Mounts are animal companions, so companion archetypes apply to them. The most useful for a mount:', 'small')
    c.rated('companion-archetype', COMPANION_ARCHETYPES, title='Companion archetypes')
    c.h('Spirit bonds (Healer\'s Handbook)')
    c.p('Three more divine bond options. Each is a standard action that lasts a minute per paladin level, with the same uses a day as the '
        'weapon bond (once at 5th, up to four at 17th).', 'small')
    c.rated('bond', '''
4 | Angelic Bond | A halo: allies within 20 ft. gain protection from evil with +3 deflection and resistance bonuses, rising +1 every 3 levels past 5th (+8 at 20th). A strong party defense. |
3 | Archon Bond | Hostile creatures within 10 ft. (35 ft. at 20th) that look at you save or take –2 on attacks, saves and AC for 24 hours. |
3 | Agathion Bond | Add Cha to the hit points you restore with spells, lay on hands and channel energy, +1 every 3 levels past 5th. For a healer. |
''', title='Spirit bonds')


def oaths(g, ask):
    c = g.chapter('Oaths', 'Fifteen oaths that trade class features for a cause, more spells and a stricter code', key='oaths')
    c.bottom(f'An oath adds one spell to your list at each spell level and swaps a few class features for abilities aimed at one foe or ideal. '
             f'The strong ones: [[Oath of Vengeance|oath of vengeance]] (extra smites from lay on hands), [[Oath against Fiends|oath against '
             f'fiends]] (anchoring aura, and your bond enhances armor too), [[Oath of Chastity|oath of chastity]] (fortification and Will) and '
             f'[[Oath against Undeath|oath against undeath]] for an undead campaign. Faith-bound oaths are Ask Your GM #{ask["regional"]}.')
    c.p('You can take several oaths, but no two may replace or alter the same class feature, and an oath can\'t share a feature with your '
        'archetype either. Each oath adds its own code of conduct to your god\'s. Oath spells count as paladin spells of that level.', 'small')
    c.rated('oath', f'''
5 | Oath of Vengeance | Channel wrath: two lay on hands uses buy an extra smite (replaces channel positive energy). Powerful justice at 11th: one smite gives allies within 10 ft. your smite damage (replaces aura of justice). Spells: wrath, confess, blessing of fervor, order\'s wrath. |
4 | Oath against Fiends | Anchoring aura at 8th: evil outsiders within 20 ft. save to teleport in or out (replaces aura of resolve). Holy vessel at 9th: your weapon bond can split its bonus among weapon, armor and shield, including fortification (replaces the 9th-level mercy). Spells: resist energy, detect thoughts, invisibility purge, plane shift. |
4 | Oath of Chastity | Pure of mind: +4 against charm and figments and Cha on Will saves (replaces divine grace: you keep Cha on Will only). Pure of body at 8th: 50% fortification (replaces aura of resolve). Spells: remove fear, confess, heroism, freedom of movement. Code: no romance at all. |
4 | Oath against Undeath | Detect undead; ghost touch armor at 3rd (shield at 9th; replaces the 3rd and 9th mercies); aura of life at 8th; channel to harm undead for one lay on hands use at 11th. Spells: sanctify corpse, darkvision, searing light, halt undead. |
4 | Oath of Loyalty | Loyal oath: a sacred bonus to saves and AC for one adjacent ally (replaces smite evil); take hits for that ally at 8th. A pure bodyguard oath, but you lose smite. Spells: wrath, aid, helping hand, sending. |
3 | Oath against the Wyrm | Evasion against dragon breath at 4th (replaces channel); bane against dragons on your bond; a holy word on dragons you smite at 20th. Spells: enlarge person, bear\'s endurance, fly, stoneskin. |
3 | Oath against Savagery | Holy reach: spend a smite for +5 ft. reach for a minute (replaces divine grace, a heavy cost); hordebreaker at 11th: extra attacks of opportunity. Spells: deathwatch, protection from arrows, haste, divine power. |
3 | Oath against Corruption | Aura of purity against aberrations (replaces aura of courage); cleansing flame at 11th; aberrations you smite at 20th save or are banished for a century. Spells: true strike, acute senses, touch of idiocy, spell immunity. |
3 | Oath of Charity | Lay on hands heals others for 50% more and you for 50% less; choose your mercies anew each day (replaces divine bond). A healer\'s oath. Spells: magic stone, make whole, magic vestment, imbue with spell ability. |
3 | Oath of the Hidden Crusader Land Crusade | As the oath against fiends, plus evil outsider bane in place of flaming on your bond and the possessed mercy at 12th (a new save against control by an evil outsider). | ask={ask["regional"]}
3 | Oath of the Skyseeker | Your smite jumps to a new foe of the same type when the target falls; mighty cleaving on your bond; stalwart at 14th. Dwarven deities. | ask={ask["regional"]}
3 | Oath against Chaos | Detect chaos and smite chaos (replace detect evil and smite evil); spend a lay on hands use to smite evil instead (replaces channel). Hidden Order Knight paladins. Spells: command, calm emotions, suggestion, order\'s wrath. | ask={ask["regional"]}
2 | Oath of the People\'s Council | Stirring monologue: bardic performance from Perform (oratory) in place of smite evil; aura of truth at 11th. Hidden Republic. | ask={ask["regional"]}
2 | Oath against Grotesquery | Spell resistance against transmutation (replaces divine health); break transmutations at 14th. Hidden Beauty Goddess\'s paladins. | ask={ask["regional"]}
2 | Oath against the Hidden Whispering Cult | As the oath against undeath, with an aura against necromancy at 8th in place of aura of life. | ask={ask["regional"]}
''', title='Oaths, rated')
