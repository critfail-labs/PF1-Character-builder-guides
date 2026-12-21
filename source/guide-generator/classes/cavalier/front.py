"""Cavalier tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Class facts are from the cavalier class text and table (text/classes.json, Advanced Player's Guide). Race scores are from the race records in
builder-ref; favored class notes are the cavalier entries in the class text. Every array below was checked against the 25-point buy.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A cavalier is a knight with a cause: a full-BAB d10 warrior in heavy armor with a mount that grows like a druid\'s animal companion, a '
        'challenge that adds the cavalier\'s level to damage against one foe, an order that shapes what the cavalier fights for, and the tactician ability that '
        'hands its teamwork feats to the whole party. A cavalier charges harder than anyone on horseback (+4 to hit, doubled threat range at 11th), '
        'and the banner steadies allies from 5th. Off the horse a cavalier is a solid fighter with fewer feats. This tome is meant to be the one book '
        'you need to build any cavalier: every class feature and capstone, every order, the mount list, all 37 archetypes, feats by role with '
        'plans to 20th, and thirteen Build Paths, from the lance charger and the dragon tactician to the gendarme, the pistoleer, the halfling '
        'wolf rider, the field marshal, the beast knight and the monster pike.',
        'is the earliest cavalier level at which a single-classed cavalier can take or use the option. Feats come at odd levels, with a bonus '
        'combat feat at 6th, 12th and 18th and a teamwork feat from tactician at 1st, 9th and 17th.')


def glance(g):
    c = g.chapter('The Cavalier at a Glance', 'Who should play one, how a cavalier wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort', '4 + Int', 'None', 'Str (or Dex), Con, then Cha']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Mounted striker and battlefield leader. A charge with a lance hits harder than almost anything in the game; challenge, '
                     'order abilities, tactician and banner make the party better.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude only. Simple and martial weapons, all armor, shields (not tower shields). 4 + Int '
                        'skills: Ride, Handle Animal, Diplomacy, Intimidate, Sense Motive and Bluff are class skills.'],
        ['**Key abilities**', 'Strength for melee (Dexterity for a daring champion or musketeer). Constitution for hit points. Charisma for '
                              'many order abilities (lion, dragon, star, sword) and social skills: 12 to 14 is enough for most.'],
        ['**Strengths**', 'Challenge (+level damage against one foe), a mount at full level, cavalier\'s charge (+4 to hit mounted, no AC '
                          'penalty), mighty charge (doubled threat range and a free maneuver), teamwork feats for the whole party, a banner '
                          'and the strongest order abilities of any class.'],
        ['**Weaknesses**', 'Weak Reflex and Will. Few challenges a day early on. The mount needs room: dungeons, stairs and ships take it away '
                           '(see Ask Your GM). No spells and no self-healing.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a cavalier does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Mounted striker | A lance, Spirited Charge and challenge: double or triple damage on a charge, with your level added against the challenged foe. | ref=no
5 | Battlefield leader | Tactician hands your teamwork feats to every ally; the [[Order of the Dragon]] and lion add attack, AC and movement for the party. | ref=no
4 | Defender | The [[Honor Guard]], [[Knight of Hidden Name 147]] and order of the shield protect an ally and punish foes who ignore you. | ref=no
3 | Foot fighter | Off the horse you are a fighter with fewer feats but challenge damage; the [[Daring Champion]] and [[Castellan]] are built for it. | ref=no
3 | Ranged | The [[Musketeer]] and [[Luring Cavalier]] fight at range; most cavaliers don\'t. | ref=no
3 | Face | Charisma, Diplomacy, Sense Motive and Intimidate are class skills; the [[Courtly Knight]] adds more. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Mount up. Grant your teamwork feat with tactician (a standard action, from 9th a swift action) if you know a fight '
                             'is coming.'],
        ['Round 1', 'Challenge the biggest threat (a swift action), then charge it with your lance.'],
        ['Round 2+', 'Charge again if you can (Ride-By Attack lets you ride out and back in), or full attack from the saddle if your mount '
                     'only moved 5 feet.'],
        ['After the fight', 'You can\'t heal yourself or the mount: potions, wands used by others, or the party\'s healer.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength first; then Constitution and a little Charisma', key='abilities')
    c.bottom('Strength (or Dexterity for a daring champion or musketeer), then Constitution. Charisma 13 to 14 powers most order abilities; '
             'a dragon or lion leader wants 16. Dexterity helps Ride, but heavy armor caps it. Intelligence 10 keeps four skills a level.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage, and Power Attack.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A charging knight gets hit.'],
        ['3', '**Charisma**', 'Lion\'s call, for the king, strategy, calling, knight\'s challenge and more scale with it. Diplomacy, '
                              'Intimidate and Handle Animal.'],
        ['2', '**Dexterity**', 'Ride checks and AC, but full plate caps it at +1. 12 to 13 is enough.'],
        ['2', '**Intelligence**', 'Four skills a level is good; keep 10.'],
        ['1', '**Wisdom**', 'Weak Will save. Sense Motive.'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Lancer', '17', '12', '14', '10', '10', '14', 'Str 19 after a +2 race. Raise Str at every increase.'],
        ['Leader (dragon or lion)', '16', '12', '14', '10', '8', '16', 'Str 18 or Cha 18 after a +2 race.'],
        ['Small rider (halfling)', '17', '12', '14', '10', '8', '15', 'Str 15 and Cha 17 after the halfling\'s –2 Str, +2 Cha.'],
        ['Finesse champion', '12', '16', '14', '10', '8', '16', 'Dex 18 after a +2 race; Cha for panache.'],
        ['Musketeer', '13', '17', '14', '11', '8', '14', 'Dex 19 after a +2 race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'The cavalier has many favored class options in its class text; most add to the mount or the banner. At the Gambit you may take any '
        f'race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books or campaign guides are Ask Your GM '
        f'#{ask["races"]}. Ratings weigh the ability scores and the favored class option only.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1/4 to the banner bonus. | abilities=+2 any
4 | Half-Orc | A flexible +2. Favored class: +1 hit point for your mount. | abilities=+2 any
4 | Half-Elf | A flexible +2. Favored class: +1 ft. to your mount\'s speed (every 5 picks add 5 ft.). | abilities=+2 any
4 | Dwarf | Con and Wis. Favored class: +1/2 damage against your challenge target, the best damage option. Slow on foot, but you ride. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Halfling | Dex and Cha, Small: rides a Medium wolf or dog indoors. Favored class: +1/2 level for attack of opportunity damage against your challenge target. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Orc | +4 Str. Favored class: +1 CMB to bull rush or overrun a challenged foe. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
3 | Aasimar | Wis and Cha. Favored class: +1/4 damage against your challenge target. | abilities=+2 Wis, +2 Cha
3 | Gnome | Con and Cha, Small. Favored class: +1 ft. to your mounted speed. Weak Str. | abilities=+2 Con, +2 Cha, –2 Str
3 | Catfolk | Dex and Cha. Favored class: +1/4 to the banner bonus. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Hobgoblin | Dex and Con with no penalty. Favored class: +1/2 on Intimidate and Ride. | abilities=+2 Dex, +2 Con
3 | Nagaji | Str and Cha. Favored class: +1 ft. to your mount\'s speed. | abilities=+2 Str, +2 Cha, –2 Int
2 | Elf | Dex and Int. Favored class: +1 hit point for your mount. Weak Con. | abilities=+2 Dex, +2 Int, –2 Con
2 | Kitsune | Dex and Cha. Favored class: +1/4 to the banner bonus. Weak Str. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Vanara | Dex and Wis. Favored class: +1/2 level for tactician\'s duration. | abilities=+2 Dex, +2 Wis, –2 Cha
2 | Kobold | Dex, Small. Favored class: +5 ft. to your mount\'s speed when it charges or withdraws (max +15). Weak Str and Con. | abilities=+2 Dex, –4 Str, –2 Con
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Challenge and charge before the foe acts. |
3 | Armor Expert | –1 armor check penalty, including on Ride when you aren\'t on your own mount. |
3 | Deft Dodger | +1 Reflex, a weak save. |
3 | Indomitable Faith | +1 Will, a weak save. |
3 | Anatomist | +1 to confirm critical hits. Good with mighty charge\'s doubled threat range. |
2 | Killer | Extra damage equal to your weapon\'s critical multiplier on a confirmed critical hit. |
2 | Bully | +1 Intimidate. |
2 | Heirloom Weapon | Your family weapon: a small bonus with it. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Armor Expert, Deft Dodger, Anatomist and Killer are Combat; '
        'Indomitable Faith is Faith; Bully is Social.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort · 4 + Int skills · no spells', key='class-features')
    c.bottom('Four things make a cavalier: challenge (your level to damage against one foe), the mount (a full-level companion), the order '
             '(see [[ch:orders]]) and tactician (your teamwork feats for the whole party). Cavalier\'s charge at 3rd and mighty charge at 11th '
             'make the mounted charge the best attack in the game.')
    c.rated('feature', '''
5 | Challenge | A swift action: your melee attacks deal extra damage equal to your level against one foe, plus your order\'s challenge effect; –2 AC against everyone else. Lasts until it falls or the fight ends. Once a day, +1 at 4th and every 3 levels (7 at 19th). | lvl=1; db=Cavalier
5 | Mount | A mount that works as a druid\'s animal companion at your full level: combat trained, Light Armor Proficiency, no armor check penalty on Ride while riding it. No share spells. See [[ch:mount]]. | lvl=1; db=Cavalier
5 | Order | Your cause: a challenge bonus, two class skills and abilities at 2nd, 8th and 15th. Breaking an edict costs the challenge bonus for 24 hours. See [[ch:orders]]. | lvl=1; db=Cavalier
5 | Cavalier\'s charge | At 3rd, +4 on melee attacks on a mounted charge (not +2), and no AC penalty after a mounted charge. | lvl=3; db=Cavalier
5 | Mighty charge | At 11th, double the threat range of weapons used on a mounted charge (not stacking with Improved Critical or keen), and a free bull rush, disarm, sunder or trip when the charge hits. | lvl=11; db=Cavalier
4 | Tactician | A teamwork feat at 1st; a standard action grants it to all allies within 30 ft. for 3 rounds + 1 per two levels, without prerequisites. Once a day, +1 at 5th and every 5 levels. | lvl=1; db=Cavalier
4 | Greater tactician | At 9th, a second teamwork feat, and tactician becomes a swift action. | lvl=9; db=Cavalier
4 | Master tactician | At 17th, a third teamwork feat; tactician grants any two teamwork feats you know. | lvl=17; db=Cavalier
4 | Banner | At 5th, allies within 60 ft. who can see your banner get +2 morale on saves against fear and +1 morale on charge attacks; +1 at 10th and every 5 levels. | lvl=5; db=Cavalier
4 | Bonus feat | A combat feat at 6th, 12th and 18th. | lvl=6; db=Cavalier
4 | Demanding challenge | At 12th, your challenge target takes –2 AC against everyone else while it is in your reach. | lvl=12; db=Cavalier
3 | Greater banner | At 14th, +2 morale on saves against charm and compulsion; once a day per ally, a standard action gives allies within 60 ft. a new save against one effect. | lvl=14; db=Cavalier
3 | Expert trainer | At 4th, +1/2 level on Handle Animal with mounts, and much faster training. | lvl=4; db=Cavalier
1 | Weapon and armor proficiency | Simple and martial weapons, all armor, shields except tower shields. | lvl=1; db=Cavalier
''')
    c.callout('warning', 'A cavalier off the horse',
              'Cavalier\'s charge, mighty charge and supreme charge work only on a mounted charge, and the order of the sword\'s challenge only '
              'while you are astride your mount. Before you build around them, ask how often the campaign lets you ride '
              f'(Ask Your GM #{ask["indoors"]}). A Small cavalier on a Medium mount, or an archetype that drops the mount, avoids the problem.')
    c.h('Level table (cavalier 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Cavalier', casting=False))
    c.p('Source: the cavalier class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('A cavalier\'s capstone is supreme charge: double damage on a mounted charge (triple with a lance), and a confirmed critical on it '
        'stuns for 1d4 rounds (Will for staggered, DC 10 + BAB). Chronicle of Legends lets you take one of the capstones below in its place. '
        'A character who traded the capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Supreme charge | The cavalier\'s own capstone, for a mounted lancer. How it combines with Spirited Charge is Ask Your GM #{ask["charge"]}. | lvl=20; ref=no; ask={ask["charge"]}
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. | lvl=20; db=Cavalier; src=Chronicle of Legends
4 | Tactical Genius | A bonus teamwork feat, tactician grants up to three, and its range grows by 90 ft. For a leader. | lvl=20; db=Cavalier; src=Chronicle of Legends
4 | Great Beast | +4 Str, Dex, Con and Wis for your mount. | lvl=20; db=Cavalier; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Cavalier; src=Chronicle of Legends
3 | With This Sword | One item (your lance or banner) becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Cavalier; src=Chronicle of Legends
3 | The Boss | Leadership with ten times the followers. Fits a cavalier\'s order. | lvl=20; db=Cavalier; src=Chronicle of Legends; ask={ask["leadership"]}
''')
