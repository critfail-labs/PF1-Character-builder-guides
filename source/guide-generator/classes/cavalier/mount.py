"""Cavalier tome: the mount, the cavalier mount list rated, mounted combat basics, and companion archetypes.

The mount rules and list are from the cavalier class text (text/classes.json). Mount statistics are from each companion's record (class-option
group companion-druid-companions). Mounted combat facts are from the Ride skill and mounted feat texts in builder-ref.
"""
from classes.common.companion_rows import COMPANION_ARCHETYPES


def mount(g, ask):
    c = g.chapter('The Mount', 'A war-horse at your full level, and how to fight from the saddle', key='mount')
    c.bottom('A Medium cavalier rides a [[Horse]]: Large from 1st, 50 ft., combat trained. A Small cavalier rides a [[Wolf]] or [[Wolfdog]] '
             '(Medium, trips or bleeds) and fits through any door. Take [[Mounted Combat]] at 1st, then [[Ride-By Attack]] and [[Spirited '
             'Charge]]. Put barding on the mount and keep its hit points up: if it dies you wait a week for a new one.')
    c.table(['', 'How it works'], [
        ['**What you get**', 'A mount that works as a druid\'s animal companion at your full cavalier level: bonus Hit Dice, natural armor, '
                             'Str and Dex, tricks, evasion and devotion. It is combat trained, starts with Light Armor Proficiency, and you '
                             'take no armor check penalty on Ride while riding it. It has no share spells.'],
        ['**If it dies**', 'After a week of mourning you may take a new mount. It lacks link, evasion, devotion and improved evasion until '
                           'you next gain a level.'],
        ['**Size**', 'The mount must be able to carry you: Large for a Medium rider, Medium for a Small one. Some Medium-list animals start '
                     'smaller and grow at 4th- or 7th-level advancement; ride them once they do.'],
        ['**Druid levels**', 'Official FAQ: druid (or ranger) and cavalier levels stack only if the animal is on both lists, such as a horse. '
                             'Otherwise you keep two animals.'],
        ['**Upgrades**', f'[[Monstrous Mount]] (Handle Animal and Ride 4 ranks) opens exotic mounts; [[Horse Master]] uses your character '
                         f'level for the mount. Item slots and companion spells are Ask Your GM #{ask["mount_slots"]}.'],
    ], [0.18, 0.82], small=False)
    c.table(['', 'Fighting from the saddle'], [
        ['**Charge**', 'Your mount moves and you attack at the end: +2 to hit (+4 with cavalier\'s charge from 3rd), and with a lance double '
                       'damage. Spirited Charge makes it double, triple with a lance (Ask Your GM #' + str(ask["charge"]) + ').'],
        ['**Full attack**', 'Only if the mount moved 5 feet or less (Mounted Skirmisher changes that). Plan to charge, not to full attack.'],
        ['**Ride-By Attack**', 'Move before and after the charge attack, so you ride past and out of reach.'],
        ['**Mounted Combat**', 'Once a round, a Ride check negates a hit on your mount. Take it at 1st.'],
        ['**Lance**', 'Reach, and double damage on a mounted charge. A one-handed weapon while mounted, so a shield fits too.'],
    ], [0.18, 0.82], small=False, title='Mounted combat basics')
    c.h('Cavalier mounts')
    c.p('The mount list in the cavalier class text. Medium cavaliers choose from axe beak, camel, elk, giraffe, horse, giant seahorse, giant '
        'tortoise and zebra; Small cavaliers from antelope, boar and dog (4th level), capybara, kangaroo, giant gecko, pony, ram, reindeer, '
        f'stag, giant weasel, wolf and wolfdog. The GM may allow others (Ask Your GM #{ask["indoors"]} for where you can ride).', 'small')
    c.rated('mount', '''
5 | Horse | Large, 50 ft., +4 natural armor, bite and two hooves; combat trained. The standard Medium mount. |
4 | Camel | Large, 50 ft., Str 18 and a sickening spit. Desert campaigns. |
4 | Zebra | Large, 50 ft., primary hooves. A horse with a different look. |
4 | Wolf | Medium, 50 ft., a bite that trips; Large at 7th-level advancement. The best Small mount. |
4 | Wolfdog | Medium, 40 ft., a bite that adds bleed at 4th-level advancement. A strong Small mount. |
4 | Axe Beak | Medium, 50 ft.; Large with +8 Str and sudden charge at 4th-level advancement, so a Medium rider waits until then. |
3 | Pony | Medium, 40 ft. The plain Small mount. |
3 | Elk | Medium, 50 ft.; Large with +8 Str at 7th-level advancement. |
3 | Giraffe | Medium, 50 ft.; Large at 7th-level advancement. |
3 | Boar | Small, Medium at 4th-level advancement, +6 natural armor and ferocity. A Small mount from 4th. |
3 | Dog | Small, Medium at 4th-level advancement, 40 ft. A Small mount from 4th. |
3 | Lizard (Giant Gecko) | Small, Medium at 4th-level advancement, expert climber. Rides up walls. |
3 | Ram | Small, Medium at 4th-level advancement with powerful charge and Improved Bull Rush. |
3 | Kangaroo | Medium, 40 ft. (50 ft. at 4th-level advancement), a kick. |
3 | Seahorse, Giant | Large, swim only. Underwater campaigns. |
2 | Tortoise, Giant | Medium, 10 ft., +6 natural armor; Large at 7th-level advancement. Very slow. |
2 | Antelope | Small, 60 ft., Dex 17. Fast but fragile. |
2 | Stag | Small, Medium at 4th-level advancement with gore and hooves. |
2 | Reindeer | Medium, 50 ft. Cold campaigns. |
2 | Weasel, Giant | Small, Medium at 4th-level advancement, grab and blood drain. |
2 | Capybara | Medium, 30 ft., swim 20 ft. |
''', title='Mounts on the cavalier list')
    c.p('Mounts are animal companions, so companion archetypes apply to them. The most useful for a mount:', 'small')
    c.rated('companion-archetype', COMPANION_ARCHETYPES, title='Companion archetypes')
