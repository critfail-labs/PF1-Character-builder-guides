"""Druid tome: wild shape rules and the best forms by druid level.

Form rows: the creature's size, attacks and special abilities are from its monster stat block in the reference files (monsters/);
what you get from them is from the beast shape, elemental body and plant shape spell texts. Forms are not builder-ref entries (ref=no).
"""


def wild_shape(g, ask):
    c = g.chapter('Wild Shape', 'How it works, what each druid level adds, and the best forms', key='wild-shape')
    c.bottom('Take [[Natural Spell]] at 5th if you will ever fight or cast in animal form. A form gives you only the abilities its spell lists '
             '(beast shape, elemental body or plant shape), never everything in the creature\'s stat block: a big cat gets pounce and grab only '
             'from 6th, and rake only from 8th. Large and Huge pouncers (tiger, dire tiger, allosaurus) are the brawler\'s forms; a bird is the '
             'scout\'s.')
    c.table(['Druid level', 'Animal', 'Elemental', 'Plant', 'Uses a day'], [
        ['4th', 'Small or Medium (beast shape I)', '-', '-', '1'],
        ['6th', 'Tiny to Large (beast shape II)', 'Small (elemental body I)', '-', '2'],
        ['8th', 'Diminutive to Huge (beast shape III)', 'Medium (elemental body II)', 'Small or Medium (plant shape I)', '3'],
        ['10th', 'as 8th', 'Large (elemental body III)', 'Large (plant shape II)', '4'],
        ['12th', 'as 8th', 'Huge (elemental body IV)', 'Huge (plant shape III)', '5'],
        ['14th to 18th', 'as 8th', 'as 12th', 'as 12th', '6 / 7 / 8'],
        ['20th', 'as 8th', 'as 12th', 'as 12th', 'at will'],
    ], [0.13, 0.27, 0.22, 0.24, 0.14], small=False)
    c.p('Source: the druid class text and the polymorph spell texts in the reference files. Each form lasts 1 hour per druid level and uses one '
        'daily use; changing (in or out) is a standard action that doesn\'t provoke. You must be familiar with the animal. You can\'t speak in '
        'animal form, so you need [[Natural Spell]] to cast.', 'small')
    c.h('What a form gives you')
    c.table(['Spell', 'Size bonuses', 'Abilities you can gain (if the form has them)'], [
        ['Beast shape I', 'Small: +2 Dex, +1 natural armor. Medium: +2 Str, +2 natural armor.', 'Climb, fly (average) and swim 30 ft.; darkvision, low-light vision, scent.'],
        ['Beast shape II', 'Tiny: +4 Dex, –2 Str, +1 NA. Large: +4 Str, –2 Dex, +4 NA.', 'Climb, fly (good) and swim 60 ft.; grab, pounce and trip.'],
        ['Beast shape III', 'Diminutive: +6 Dex, –4 Str, +1 NA. Huge: +6 Str, –4 Dex, +6 NA.', 'Burrow 30 ft., climb, fly and swim 90 ft.; blindsense; constrict, ferocity, grab, jet, poison, pounce, rake, trample, trip, web.'],
        ['Elemental body I to IV', 'Grows with size; earth and water add Str or Con and natural armor; air and fire add Dex.', 'Air: fly (perfect). Earth: earth glide. Fire: burn, fire resistance. Water: swim. From III, immune to bleed, critical hits and sneak attack; IV adds DR 5/—.'],
        ['Plant shape I to III', 'Large plant +4 Str, +2 Con, +4 NA; Huge +8 Str, +4 Con, +6 NA.', 'Constrict, grab, poison; resistances (II); DR, regeneration 5 and trample (III).'],
    ], [0.18, 0.37, 0.45])
    c.callout('warn', 'Gear and wild shape',
              'Your gear melds into the new form. Items with constant bonuses keep working (belts, headbands, a cloak of resistance); armor and shield '
              'bonuses stop unless the item has the [[Wild]] property, and items you must activate can\'t be used. Wild armor keeps its '
              'armor bonus, but then its armor check penalty, speed reduction and spell failure apply too (official FAQ). An [[Amulet of Mighty '
              'Fists]] works on your natural attacks.')
    c.h('The best forms, by the level you can take them')
    c.rated('form', f'''
4 | Eagle | Small: fly 30 ft. (average) at 4th, rising with beast shape II and III. The first scout form. | lvl=4; ref=no
4 | Deinonychus | Medium: 2 talons, bite and foreclaws, speed 60 ft. Its pounce is not passed on until beast shape II at 6th. | lvl=4; ref=no
3 | Leopard | Medium with a climb speed; bite and 2 claws. Grab, pounce and rake come only with beast shape II and III. | lvl=4; ref=no
2 | Wolf | Medium: one bite. Trip is not passed on until beast shape II at 6th. | lvl=4; ref=no
5 | Dire Tiger (Smilodon) | Large: 2 claws and a bite with grab, pounce at 6th, rake at 8th. The best brawler form. | lvl=6; ref=no
4 | Tiger | Large: the dire tiger's attacks with smaller dice. Pounce and grab at 6th, rake at 8th. | lvl=6; ref=no
4 | Giant Octopus | Large swimmer: a bite and 8 tentacles with grab; jet and constrict at 8th. | lvl=6; ref=no
3 | Dire Bear (Cave Bear) | Large: 2 claws with grab and a bite. | lvl=6; ref=no
3 | Pteranodon | Large flier (clumsy): a bigger scout and carrier. | lvl=6; ref=no
3 | Owl | Tiny flier: a quiet scout at night. | lvl=6; ref=no
5 | Allosaurus | Huge: bite with grab, 2 claws, pounce and rake; +6 Str and +6 natural armor. | lvl=8; ref=no
4 | Giant Squid | Huge swimmer: bite, arms and tentacles with grab, constrict. | lvl=8; ref=no
3 | Mastodon | Huge: gore, slam and trample. | lvl=8; ref=no
3 | Triceratops | Huge: gore and trample. Powerful charge is not on the beast shape lists. | lvl=8; ref=no
3 | Bat | Diminutive flier for scouting tight spaces (+6 Dex). | lvl=8; ref=no
3 | Mandragora | Small plant: bite with grab and slams with poison (plant shape I). | lvl=8; ref=no
4 | Shambling Mound | Large plant: 2 slams with grab and constrict; electricity immunity becomes resistance 20 (plant shape II). | lvl=10; ref=no
4 | Large Earth Elemental | Elemental body III: +6 Str, +2 Con, +6 natural armor, earth glide, immune to critical hits and sneak attack. | lvl=10; ref=no
4 | Treant | Huge plant: 2 slams, trample and DR 10/slashing; +8 Str, +4 Con, +6 natural armor (plant shape III). | lvl=12; ref=no
4 | Giant Flytrap | Huge plant: 4 bites with grab. | lvl=12; ref=no
4 | Huge Earth Elemental | Elemental body IV: +8 Str, +4 Con, +6 natural armor, earth glide, DR 5/—, immune to critical hits. | lvl=12; ref=no
4 | Huge Air Elemental | Elemental body IV: fly 120 ft. (perfect), +4 Str, +6 Dex, DR 5/—, immune to critical hits. | lvl=12; ref=no
''')
    c.p('Gargantuan creatures such as the tyrannosaurus and roc are too big for wild shape; a druid tops out at Huge. Forms are from the monster '
        'stat blocks in the reference files.', 'small')
    c.callout('ask', f'Ask Your GM #{ask["natural"]}: feats that need natural attacks',
              'Multiattack, Improved Natural Attack and similar feats need natural attacks you have only in some forms. Agree before you plan around them.')
