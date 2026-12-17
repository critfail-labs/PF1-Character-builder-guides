"""Paladin tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref (bq.py race NAME); favored class bonuses are the paladin entries in the paladin class
text (text/classes.json). Every array below was checked against the 25-point buy (the build checks do it again).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A paladin is a full-BAB holy warrior: a d10 martial in heavy armor with good Fortitude and Will, smite evil that adds Charisma to hit and '
        'level to damage against evil foes, Charisma on every save from 2nd level, lay on hands that heals the paladin as a swift action, mercies that '
        'cure conditions, a divine bond with a weapon or a mount, auras that protect the party, and a few divine spells from 4th level, cast from '
        'Charisma. The paladin is the toughest martial in most parties and the one most able to heal. This tome is meant to be the one book you need to '
        'build any paladin: every class feature and capstone, every mercy, the divine bond and mounts, all 15 oaths, all 47 archetypes, rated '
        'spells from 1st to 4th, feats by role with plans to 20th, and twelve Build Paths, from the sword-and-board crusader and the two-handed '
        'smiter to the mounted knight, the healer, the archer and the holy gun.',
        'is the earliest paladin level at which a single-classed paladin can take or use the option. A paladin casts 1st-level spells from 4th, 2nd '
        'from 7th, 3rd from 10th and 4th from 13th (the class table gives 0 slots at the first of those levels, so you need a Charisma bonus spell).')


def glance(g):
    c = g.chapter('The Paladin at a Glance', 'Who should play one, how a paladin wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort, Will', '2 + Int', 'Prepared divine, 1st to 4th (from 4th level)', 'Str (or Dex), then Cha']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Defender and striker against evil. A paladin hits as hard as a fighter when smiting, survives almost anything, '
                     'heals self and others, and shields the party from fear, charms and compulsions with auras.'],
        ['**Chassis**', 'd10, full BAB, good Fortitude and Will, and Charisma on all saves from 2nd: the best saves of any martial. Simple and '
                        'martial weapons, all armor, shields (not tower shields). Only 2 + Int skills.'],
        ['**Key abilities**', 'Strength for melee (Dexterity for the Divine Hunter, Virtuous Bravo or Holy Gun). Charisma runs smite, divine '
                              'grace, lay on hands, channel energy and spells: 14 at least, 16 or more for a healer. Constitution for hit points.'],
        ['**Strengths**', 'Smite evil (Cha to hit, level to damage, bypasses all DR, deflection AC), divine grace, swift-action self-healing, '
                          'immunity to fear at 3rd and charm at 8th, a weapon that grows to +6 or a mount at full level, and evil-only damage '
                          'that ends fights against fiends, undead and evil dragons.'],
        ['**Weaknesses**', 'Smite does nothing against a foe that is not evil. Few skill points. The code of conduct can take everything away '
                           '(Ask Your GM). Spells start late and stop at 4th level. Needs both Strength and Charisma, so Dexterity and Intelligence '
                           'are low.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a paladin does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Front-line defender | Heavy armor, a shield, divine grace and swift lay on hands make a paladin very hard to kill. Smite gives you deflection AC against the target too. | ref=no
5 | Smiting striker | A two-handed weapon with Power Attack plus smite evil (Cha to hit, level to damage, double against evil outsiders, dragons and undead) is among the highest damage in the game against evil foes. | ref=no
4 | Mounted knight | A bonded mount at full paladin level, a lance and Spirited Charge. Great outdoors, hard in dungeons. | ref=no
4 | Healer and support | Lay on hands, mercies and channel energy heal and cure conditions; auras protect allies. The [[Hospitaler]] channels without spending lay on hands. | ref=no
3 | Archer | The [[Divine Hunter]] smites with a bow and shares Precise Shot. Strong, but needs Dex and Cha and loses heavy armor. | ref=no
3 | Face | Charisma and Diplomacy are high, but 2 + Int skills limit you to one or two social skills. | ref=no
2 | Caster | Four levels of short buff spells. A paladin casts to support the weapon, not instead of it. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Pray an hour to prepare spells. Pick a divine bond weapon property for the fight ahead once you know the foes (it lasts a '
                    'minute a level).'],
        ['Round 1', 'Smite evil (swift action) on the biggest evil threat, then attack or charge. Activate divine bond (standard action) if the '
                    'fight looks long and you are not yet in reach.'],
        ['Round 2+', 'Full attack the smite target. Lay on hands on yourself as a swift action when you drop below half. Use your mercies on '
                     'allies who are sickened, staggered or worse.'],
        ['After the fight', 'Lay on hands or channel energy to top the party up; a wand of [[Cure Light Wounds]] (on the paladin list, so no '
                            'Use Magic Device) saves your uses.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength and Charisma first; then Constitution', key='abilities')
    c.bottom('Strength (or Dexterity for an archer, bravo or gunslinger) and Charisma 14 to 16. Then Constitution. Charisma does more for a '
             'paladin than for any other martial: saves, smite, healing and spells. Intelligence and Wisdom can sit at 8 to 10.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength** (or **Dexterity** for a ranged or finesse build)', 'Attack and damage.'],
        ['5', '**Charisma**', 'Divine grace (all saves), smite (attack and deflection AC), lay on hands uses, channel energy DC, spell slots and DCs. '
                              '14 is the floor; 16 or more for a healer or a Sacred Shield.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. You are the one who stands in front.'],
        ['2', '**Dexterity** (melee)', 'Heavy armor caps it anyway. 12 to 13 is plenty; 13 opens Dodge.'],
        ['1', '**Wisdom**', 'Will is already good and divine grace adds Charisma. Perception and Sense Motive only.'],
        ['1', '**Intelligence**', 'Skill ranks. 2 + Int is tight, but a paladin rarely has the points to spare.'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-handed or mounted', '17', '12', '14', '8', '10', '15', 'Str 19 after a +2 race. Raise Str at every increase.'],
        ['Sword and board', '16', '12', '14', '8', '10', '16', 'Str 18 after a +2 race; Cha 16 for smite, saves and lay on hands.'],
        ['Healer', '14', '13', '14', '8', '11', '17', 'Cha 19 after a +2 race: Ultimate Mercy as soon as you have Greater Mercy (5th at the earliest).'],
        ['Archer (Divine Hunter)', '14', '17', '12', '8', '10', '15', 'Dex 19 after a +2 race; Str 14 for a composite bow.'],
        ['Finesse (Virtuous Bravo)', '11', '17', '14', '8', '8', '16', 'Dex 19 after a +2 race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the paladin entries in the paladin class text. A race with no paladin entry takes +1 hit point or +1 '
        f'skill rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). Races printed only in bestiaries, regional books '
        f'or campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: +1 to resistance against one energy type (max +10). | abilities=+2 any
5 | Aasimar | Wis and Cha with no penalty, darkvision, energy resistance and a spell-like ability. Favored class: +1/6 to the morale bonus of your auras. The classic paladin race. | abilities=+2 Wis, +2 Cha
4 | Half-Elf | A flexible +2, Skill Focus, low-light vision. Favored class: +1 ft. to all your auras (every 5 picks widen them by 5 ft.). | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/3 on critical confirmations while smiting (max +5). | abilities=+2 any
4 | Nagaji | Str and Cha, natural armor from scales. Favored class: +1/2 minute on your weapon bond. | abilities=+2 Str, +2 Cha, –2 Int
4 | Shabti | Con and Cha with no penalty. Favored class: +1/2 level for smite against incorporeal and ethereal foes. | abilities=+2 Con, +2 Cha
4 | Dwarf | Con and Wis, darkvision, defensive training, slow and steady. Favored class: +1 on concentration checks for paladin spells. The Cha penalty hurts. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Halfling | Dex and Cha, Small, luck on saves. Favored class: +1/2 hit point on lay on hands. Weak Str: a Divine Hunter or Virtuous Bravo. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Gnome | Con and Cha, Small. Favored class: +1/2 hit point on lay on hands. Weak Str. | abilities=+2 Con, +2 Cha, –2 Str
3 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. A Virtuous Bravo or Divine Hunter race. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Fetchling | Dex and Cha. Favored class: +1/4 to the morale bonus of aura of courage. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Drow | Dex and Cha, darkvision and immunities. Favored class: +1/2 sacred bonus on saves against shadow spells. Ask your GM. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Oread | Str and Wis, darkvision. Favored class: +1/4 to the bonus of aura of courage and aura of resolve. The Cha penalty hurts. | abilities=+2 Str, +2 Wis, –2 Cha
3 | Duskwalker | Dex and Wis. Favored class: +1/2 point on lay on hands. | abilities=+2 Dex, –2 Con, +2 Wis
3 | Elf | Dex and Int. Favored class: +1/2 hit point on lay on hands. | abilities=+2 Dex, +2 Int, –2 Con
2 | Wyvaran | Dex and Wis, flight. Favored class: +1/2 level for smite against evil dragons. | abilities=+2 Dex, +2 Wis, –2 Int
2 | Wyrwood | Dex and Int, construct traits. Favored class: 1/4 of a bonus spell of your highest level. The Cha penalty hurts. | abilities=+2 Dex, +2 Int, –2 Cha
2 | Wayang | Dex and Int, Small. Favored class: +1/3 hit point on channel energy and lay on hands. | abilities=+2 Dex, +2 Int, –2 Wis
2 | Kobold | Dex, Small. Favored class: +1/4 to smite\'s deflection bonus. Weak Str and Con. | abilities=+2 Dex, –4 Str, –2 Con
2 | Tiefling | Dex and Int, darkvision. Favored class: +1 hit point when you lay on hands on yourself. The Cha penalty hurts. | abilities=+2 Dex, +2 Int, –2 Cha
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Smite the first foe before it acts. |
4 | Magical Knack | +2 caster level in paladin (never above your Hit Dice). Your caster level is paladin level –3, so this fixes most of the gap. |
4 | Fate\'s Favored | +1 to every luck bonus you get: [[Divine Favor]], [[Prayer]] and luck items. |
4 | Blessed Touch | +1 hit point each time you lay on hands, channel energy or cast a cure spell. |
3 | Birthmark | +2 on saves against charm and compulsion, and your birthmark is a divine focus. |
3 | Divine Warrior | When you cast a divine spell that affects a melee weapon ([[Bless Weapon]], [[Magic Weapon]]), one of those weapons gets +1 damage while it lasts. Hidden Valor Goddess only. |
3 | Sacred Conduit | +1 to your channel energy save DC. For a channel-heavy paladin. |
3 | Armor Expert | –1 armor check penalty. For a full-plate paladin who climbs or swims. |
3 | Deft Dodger | +1 Reflex, your one weak save. |
2 | Indomitable Faith | +1 Will. Your Will is already good. |
2 | Heirloom Weapon | Your family weapon: a small bonus with it. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Armor Expert and Deft Dodger are Combat; Magical Knack is Magic; '
        'Fate\'s Favored, Blessed Touch, Birthmark, Sacred Conduit and Indomitable Faith are Faith; Divine Warrior is Religion.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Will · 2 + Int skills · spells 1st to 4th', key='class-features')
    c.bottom(f'Three things make a paladin: smite evil (save it for evil foes that matter), divine grace (Charisma on every save) and lay on '
             f'hands (a swift action on yourself). At 5th choose the divine bond: the weapon for most builds, the mount for a mounted knight '
             f'(see [[ch:divine-bond]]). The code of conduct is Ask Your GM #{ask["code"]}.')
    c.rated('feature', '''
5 | Smite evil | A swift action: against an evil target you add Cha to attacks and your level to damage (2 per level on the first hit against evil outsiders, evil dragons and undead), bypass all its DR, and add Cha as deflection AC against it. Lasts until it dies or you rest. Once a day, +1 at 4th and every 3 levels (7 at 19th). | lvl=1; db=Paladin
5 | Divine grace | Your Charisma bonus on all saves from 2nd. With Cha 16 to 20 your saves rival a monk\'s. | lvl=2; db=Paladin
5 | Lay on hands | From 2nd, 1/2 level + Cha uses a day; each heals 1d6 per two levels. A swift action on yourself, a standard action on others; needs one free hand. Damages undead with a touch attack. | lvl=2; db=Paladin
5 | Mercy | At 3rd and every 3 levels, add a condition cure to every lay on hands you use to heal. See [[ch:lay-on-hands]]. | lvl=3; db=Paladin
5 | Divine bond | At 5th, a weapon that gains +1 (rising to +6) or properties such as holy and speed for a minute a level, or a mount at your full level. See [[ch:divine-bond]]. | lvl=5; db=Paladin
5 | Aura of courage | At 3rd, immunity to fear and +4 for allies within 10 ft. against fear. | lvl=3; db=Paladin
4 | Aura of resolve | At 8th, immunity to charm and +4 for allies within 10 ft. against charm. | lvl=8; db=Paladin
4 | Aura of justice | At 11th, spend two smites as a free action to give every ally within 10 ft. smite evil with your bonuses. | lvl=11; db=Paladin
4 | Aura of righteousness | At 17th, DR 5/evil, immunity to compulsion and +4 for allies within 10 ft. against compulsion. | lvl=17; db=Paladin
4 | Spells | Prepared divine spells, 1st to 4th, from the paladin list, Cha-based. Caster level is paladin level –3. Buffs: [[Bless Weapon]], [[Divine Favor]], [[Litany of Righteousness]], [[Holy Sword]]. | lvl=4; db=Paladin
4 | Channel positive energy | At 4th, spend two lay on hands uses to channel as a cleric of your level. Weak as healing next to lay on hands, but it feeds [[Channel Smite]]. | lvl=4; db=Paladin
3 | Divine health | At 3rd, immune to all diseases, including magical ones and mummy rot. | lvl=3; db=Paladin
3 | Aura of faith | At 14th, your weapons and attacks against foes within 10 ft. count as good-aligned for DR. | lvl=14; db=Paladin
3 | Detect evil | At will as the spell, or a move action to check one creature within 60 ft. | lvl=1; db=Paladin
2 | Aura of good | Your aura of good is as strong as your paladin level. A ribbon, and it can give you away. | lvl=1; db=Paladin
1 | Weapon and armor proficiency | Simple and martial weapons, all armor, shields except tower shields. | lvl=1; db=Paladin
''')
    c.callout('warning', 'Smite only works on evil',
              'If the target is not evil, the smite is wasted. Use detect evil (a move action on one creature) before you smite anything you are '
              'not sure about. Against neutral foes a paladin fights as a fighter with fewer feats; the [[Gray Paladin]] and the [[Oath against Chaos|oath '
              'against chaos]] change who you can smite.')
    c.h('Level table (paladin 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Paladin', casting=True))
    c.p('Source: the paladin class table in the reference files. Spells per day only; your Charisma adds bonus spells. A 0 means you get only '
        'the bonus spells for that level.', 'small')
    c.h('Capstones')
    c.p('A paladin\'s capstone is holy champion: DR 10/evil, a banishment on evil outsiders you hit with a smite, and maximum healing from lay '
        'on hands and channel energy. Chronicle of Legends lets you take one of the capstones below in its place. A character who traded the '
        'capstone away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Str and +4 Cha, or +8 to one. | lvl=20; db=Paladin; src=Chronicle of Legends
4 | Holy champion | The paladin\'s own capstone. Maximum lay on hands healing is a big boost; banishment only matters against evil outsiders. | lvl=20; ref=no
4 | Crusader Champion | Every aura reaches 30 ft. farther: the whole party is immune to fear, charm and compulsion. | lvl=20; db=Paladin; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Paladin; src=Chronicle of Legends
3 | Great Beast | +4 Str, Dex, Con and Wis for your mount. Only with the mount bond. | lvl=20; db=Paladin; src=Chronicle of Legends
3 | Soul Channel | Six more channels a day and one more channel die. A paladin channels from lay on hands, so this matters less. | lvl=20; db=Paladin; src=Chronicle of Legends
3 | With This Sword | One item (your bonded weapon) becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Paladin; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Paladin; src=Chronicle of Legends; ask={ask["leadership"]}
''')
