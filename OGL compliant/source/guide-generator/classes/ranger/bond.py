"""Ranger tome: favored enemies and terrains, hunter's bond, the ranger's animal companions and companion archetypes.

The companion list is the one in the ranger's hunter's bond text (bq.py class Ranger --text); statistics are from the companion entries in
builder-ref (group companion-druid-companions). A ranger's effective druid level is ranger level -3, so "4th-level advancement" in a
companion entry arrives at ranger 7th, and "7th-level advancement" at ranger 10th.
"""
from classes.common.companion_rows import COMPANION_ARCHETYPES


def hunters_bond(g, ask):
    c = g.chapter('Favored Enemies, Terrains and Hunter\'s Bond', 'What to hunt, where, and with whom', key='hunters-bond')
    c.bottom('Ask your GM what the campaign fights most, then take that as your first favored enemy and stack your +2 picks on it. '
             'Humanoid (human) and outsider (evil) fit most campaigns. For hunter\'s bond, take the animal companion unless you play an archer '
             'in a party of martials who all benefit from the bond to companions; the companion is a second body every round.')
    c.p(f'Which creature types show up is a campaign question, so the ratings below assume a typical MathFinder World campaign of mixed adventures '
        f'(Ask Your GM #{ask["enemies"]}). A creature that fits two of your favored enemies uses only the higher bonus.', 'small')
    c.rated('enemy', '''
5 | Humanoid (human) | The most common foe in most campaigns, from bandits to cultists to wizards. | ref=no
5 | Outsider (evil) | Demons, devils, daemons and many native outsiders. Covers most fiends in one pick. | ref=no
4 | Undead | Common in most campaigns at every level, from zombies to liches. | ref=no
4 | Magical beast | A large, varied type that shows up at every level. | ref=no
4 | Humanoid (giant) | Ogres, trolls and giants at mid levels: big targets that hit hard. | ref=no
3 | Dragon | Rare, but usually the biggest fight of the adventure. The [[Dragon Hunter]] takes it automatically. | ref=no
3 | Aberration | Common underground and in horror campaigns. | ref=no
3 | Monstrous humanoid | Medusas, minotaurs, harpies and many others at mid levels. | ref=no
3 | Fey | Common in forest and first world adventures. | ref=no
3 | Construct | Golems and guardians. The [[Galvanic Saboteur]] takes it automatically. | ref=no
3 | Humanoid (orc), (goblinoid) or (reptilian) | Strong early, rarer later. Pick the one your campaign uses. | ref=no
3 | Outsider (native) | Tieflings, aasimars, rakshasas and many planar-touched foes. | ref=no
2 | Animal | Common at low levels and as summons; rarer later. | ref=no
2 | Vermin | Giant insects and swarms; mostly low levels. | ref=no
2 | Plant | Rare outside forest campaigns. | ref=no
2 | Outsider (chaotic), (lawful), (good) or an elemental subtype | Narrower than outsider (evil). | ref=no
1 | Ooze | Rare, and oozes rarely last long enough to matter. | ref=no
''', title='Favored enemies')
    c.rated('terrain', '''
4 | Urban | Most campaigns spend time in cities; initiative and Stealth there. | ref=no
4 | Underground | Caves and dungeons: where many adventures are. | ref=no
4 | Forest | The classic ranger terrain, and common outdoors. | ref=no
3 | Mountain | Includes hills. | ref=no
3 | Plains | Open land; good for a mounted ranger. | ref=no
3 | Planes | One plane other than the Material Plane. Strong for a planar campaign. | ref=no
3 | Water | Above and below the surface. | ref=no
2 | Jungle, swamp, desert or cold | Strong only if the campaign goes there. | ref=no
''', title='Favored terrains')
    c.p('The +2 initiative from favored terrain is the most useful part. [[Terrain Bond]] (4th-level spell) makes any terrain your best favored '
        'terrain for an hour per 2 levels.', 'small')
    c.h('Hunter\'s bond')
    c.rated('bond', '''
5 | Animal companion | At ranger level –3, from the ranger list below. It shares your favored enemy and favored terrain bonuses, flanks for you and carries you. Take [[Boon Companion]] to raise it to your full level. | lvl=4; ref=no
3 | Bond to companions | A move action: allies within 30 ft. get half your favored enemy bonus against one target for Wis rounds (min 1). Strong with a party of archers or martials; [[Improved Hunter\'s Bond]] gives them the full bonus. | lvl=4; ref=no
''')
    c.h('What your companion gets, by ranger level')
    c.table(['Ranger level', 'What changes'], [
        ['4th', 'The companion arrives (effective druid level 1). Link and share spells: you can cast a spell with a target of "you" on it instead.'],
        ['5th', 'Evasion. From here it gains Hit Dice, BAB, saves, skill ranks and feats as the companion table shows.'],
        ['7th or 10th', 'Size and ability advancement: its entry says "4th-level advancement" (ranger 7th) or "7th-level advancement" (ranger 10th).'],
        ['9th', 'Devotion: +4 morale on Will saves against enchantments.'],
        ['12th', 'Multiattack as a bonus feat if it has three or more natural attacks (otherwise a second attack at –5).'],
        ['18th', 'Improved evasion.'],
    ], [0.18, 0.82], small=False)
    c.p('Source: the animal companion rules and the ranger\'s hunter\'s bond text in the reference files. With [[Boon Companion]], add 4 to the '
        'effective druid level (never above your character level), so a 4th-level ranger\'s companion acts as a 4th-level druid\'s.', 'small')


def companions(g, ask):
    c = g.chapter('Animal Companions', 'The companions on the ranger list, rated, and companion archetypes', key='companions')
    c.bottom('Take a [[Wolf]] (trip on every bite, Large at ranger 10th) or a [[Cat, Small (Cheetah, Leopard)|small cat]] (trip, 50 ft. speed, '
             'three attacks) for a fighting companion. A mounted ranger takes a [[Horse]] (Medium rider) or a [[Pony]] (Small rider). A '
             '[[Bird (Eagle/Hawk/Owl)|bird]] or [[Falcon]] scouts from the air. A [[Beast Master]] or [[Dungeon Rover]] can choose from wider lists.')
    c.p(f'This is the list in the ranger\'s hunter\'s bond text. In an aquatic campaign the ranger may choose from armorfish, reef snake, shark '
        f'and stingray instead. Advancement levels below are already converted to ranger levels. Item slots for odd body shapes are Ask Your GM '
        f'#{ask["slots"]}.', 'small')
    c.rated('companion', '''
4 | Wolf | Medium from the start, 50 ft. speed, trip on the bite. Large at ranger 10th with a 1d8 bite. The best fighting companion on the list. |
4 | Cat, Small (Cheetah, Leopard) | 50 ft. speed, Dex 21, a bite with trip and two claws. Medium with sprint at ranger 7th. |
4 | Horse | Large, 50 ft. speed, +4 natural armor; combat trained at ranger 7th. The mount for a Medium ranger. |
3 | Pony | Medium, 40 ft. speed; combat trained at ranger 7th. The mount for a Small ranger. |
3 | Dog | Small, 40 ft., Str 13 and Con 15. Medium at ranger 7th. Cheap, reliable and welcome in town. |
3 | Badger (Wolverine) | Bite and two claws, rage 6 rounds a day, burrow and climb. Medium at ranger 7th. | db=Badger (Wolverine)
3 | Snake, Constrictor | Grab on the bite, climb and swim. Large with constrict at ranger 7th. A grappler. |
3 | Wolfdog | Medium, Str 15. Its bite adds 1d4 bleed at ranger 7th. |
3 | Thylacine | Con 16, powerful jaws. Medium at ranger 7th. |
3 | Camel | Large, 50 ft., Str 18. Spit sickens. A desert mount. |
3 | Zebra | Large, 50 ft., primary hooves. A mount that also fights. |
3 | Elk | Medium, 50 ft. speed; Large at ranger 10th with Str +8. A mount once it grows. |
3 | Bird (Eagle/Hawk/Owl) | Fly 80 ft. A scout and flanker that ignores terrain. |
3 | Falcon | Fly 90 ft. (good). The best flier on the list; the [[Falconer]]\'s companion. |
3 | Shark | Swim 60 ft., +4 natural armor. Medium with blindsense at ranger 7th. The aquatic fighter. |
2 | Antelope | 60 ft. speed; powerful charge at ranger 7th. |
2 | Armorfish | Swim 30 ft., +6 natural armor. Aquatic. |
2 | Ram | Powerful charge and Improved Bull Rush at ranger 7th. |
2 | Snake, Viper | Poison (Con damage). Small, Str 8. |
2 | Spitting Cobra | A ranged spit that blurs and later blinds. Small and fragile. |
2 | Reef Snake | Swim 40 ft.; poison (Str damage). Aquatic. |
2 | Stingray | Swim 40 ft.; poison sting. Aquatic. |
2 | Dire Rat | Climb and swim; disease at ranger 7th. |
2 | Lizard (Giant Gecko) | Expert climber; Medium with a 2d4 bite at ranger 7th. |
2 | Kangaroo | Medium; +4 Str and 50 ft. at ranger 7th. |
2 | Marsupial Devil | Str 15 and a 1d6 bite; slow (20 ft.). |
2 | Hobbe Hound | Medium, allergic reaction on the bite. |
2 | Reindeer | 50 ft.; ignores ice and snow. A cold-terrain mount. |
2 | Yak | Large pack animal; speed never reduced by load from ranger 7th. |
2 | Stag | Dex 19; Medium with gore and hooves at ranger 7th. |
2 | Baboon | Small; climbs. |
2 | Bustard | Medium bird; fly 50 ft. (poor). |
2 | Swan, Trumpeter | Fly 80 ft.; a bite and two wing attacks. |
1 | Capybara | Swim 20 ft.; one bite. |
''')
    c.callout('tip', 'Wider companion lists',
              'The [[Beast Master]] chooses from every druid companion (big cats, dinosaurs, rocs). The [[Dungeon Rover]] adds a giant slug, '
              'giant centipede, goblin dog, giant scorpion or any poisonous snake. [[Monstrous Mount]] (effective druid level 4, Handle Animal '
              'and Ride 4 ranks) and [[Monstrous Companion]] (effective druid level 7) open exotic mounts and magical beasts.')
    c.h('Companion archetypes')
    c.p('A companion archetype replaces some of the companion\'s own features and is chosen when you gain the companion. Levels in these rows are the '
        'companion\'s effective druid level (your ranger level –3).', 'small')
    c.rated('companion-archetype', COMPANION_ARCHETYPES)
