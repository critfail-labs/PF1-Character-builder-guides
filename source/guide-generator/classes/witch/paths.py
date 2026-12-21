"""Witch tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Witch: 1/2 BAB (+1 at 2nd, +2 at 4th, +3 at 6th, +4 at 8th, +5 at 10th, +6 at 12th, +7 at 14th, +8 at 16th, +9 at 18th). Feats at odd
levels (a human adds one at 1st). Hexes at 1st, 2nd and every even level; major hexes from 10th, grand hexes from 18th. Spells: spell level
N from witch level 2N - 1 (the Ley Line Guardian casts as a sorcerer, spell level N from 2N, so its spells are named on even levels).
Ability increases at 4th, 8th, 12th, 16th and 20th. Every array was checked with tools/tools_pointbuy.py (25 points before racial
modifiers). Hexes are written in lower case on the level lines so the rules checks don't read them as spells.
"""

W = [['Witch', 20]]
HUMAN_INT = 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 12, Cha 8.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a witch, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, patron, archetype, hexes, feats and spells, then a level table. Use it with the rated chapters: '
        'every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Hexes are named on the level '
        'lines in lower case. The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Slumber Hexer', rating=5, tags=['hexer', 'control', 'default'],
           pitch='The classic witch: slumber and misfortune at 1st and 2nd, evil eye and cackle next, and a hex every round for the rest of your '
                 'career. Your spell slots back the hexes up with save-or-lose spells, and [[Accursed Hex]] gives each once-a-day hex a second try.',
           online='1st (misfortune or slumber); strong at 6th (cackle keeps hexes running) and 10th (agony, Split Hex at 11th).',
           round='Round 1: misfortune on the most dangerous foe, or slumber if it has a weak Will. Round 2+: evil eye (saves or AC) as a standard '
                 'action and cackle as a move action to extend misfortune and evil eye; slumber on a second foe. Use spell slots when a fight needs '
                 'an area: [[Sleep]], [[Stinking Cloud]], [[Confusion]].',
           build=[('Race', '[[Human]] (a bonus feat), or a [[Tiefling]] or [[Elf]] for Dex and Int.'),
                  ('Scores', HUMAN_INT + ' Every increase to Int.'),
                  ('Patron', '[[Time]] or [[Agility]] (haste at 6th).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]] and [[Fate\'s Favored]].'),
                  ('Hexes', '[[Misfortune]], [[Slumber]], [[Evil Eye]], [[Cackle]], [[Flight]], [[Fortune]], [[Ward]], then [[Agony]], '
                            '[[Retribution]], [[Ice Tomb]], [[Waxen Image]], [[Eternal Slumber]] and [[Death Curse]].'),
                  ('Feats', '[[Accursed Hex]], [[Improved Initiative]], [[Extra Hex]], [[Extend Spell]], [[Spell Focus]] (enchantment), '
                            '[[Split Hex]], [[Quicken Spell]], [[Greater Spell Focus]], [[Persistent Spell]], [[Split Major Hex]].'),
                  ('Spells', '[[Sleep]], [[Ill Omen]], [[Mage Armor]], [[Hold Person]], [[Stinking Cloud]], [[Confusion]], [[Baleful Polymorph]], '
                             '[[Flesh to Stone]], [[Irresistible Dance]], [[Dominate Monster]].')],
           levels=[(1, 'Accursed Hex, Improved Initiative (human); hex: misfortune; Sleep, Ill Omen'), (2, 'Hex: slumber'),
                   (3, 'Extra Hex (fortune); Hold Person'), (4, 'Hex: evil eye; Int +1'), (5, 'Extend Spell; Stinking Cloud'), (6, 'Hex: cackle'),
                   (7, 'Spell Focus (enchantment); Confusion'), (8, 'Hex: flight'), (9, 'Extra Hex (ward); Baleful Polymorph'),
                   (10, 'Major hex: agony'), (11, 'Split Hex; Flesh to Stone'), (12, 'Major hex: retribution'), (13, 'Quicken Spell'),
                   (14, 'Major hex: ice tomb'), (15, 'Greater Spell Focus (enchantment); Irresistible Dance'), (16, 'Major hex: waxen image'),
                   (17, 'Persistent Spell; Dominate Monster'), (18, 'Grand hex: eternal slumber'), (19, 'Split Major Hex'),
                   (20, 'Grand hex: death curse')],
           items=[('[[Headband of Vast Intelligence]]', 'every hex and spell DC'), ('[[Hexing Doll]]', '+2 DC against one foe'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Pearl of Power]]', 'your best spell twice'), ('[[Familiar satchel]]', 'protect the familiar')],
           weak=['Most hexes reach only 30 ft.: you stand close to the fight with a d6.', 'Mind-immune foes ignore slumber and evil eye; lean on '
                 'misfortune.', 'Your familiar holds every spell: keep it in the satchel.'],
           eitr='', ask=[ask['familiar']], classes=W)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Battlefield Controller', rating=5, tags=['control', 'caster'],
           pitch='Conjuration control that skips spell resistance: [[Web]], [[Glitterdust]], [[Stinking Cloud]], [[Black Tentacles]], [[Solid '
                 'Fog]] and [[Cloudkill]], backed by evil eye on the one foe who gets through. You shape the battlefield; the party cleans up.',
           online='3rd (web and glitterdust); strong at 7th (black tentacles) and 11th (cloak of dreams).',
           round='Round 1: an area spell on the enemy group, placed so the party can fight one foe at a time. Round 2+: evil eye (saves) on the foe '
                 'that is still acting, cackle to keep it going, a second area spell if the first fails.',
           build=[('Race', '[[Human]], or an [[Elf]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[Trickery]] (mirror image at 4th) or [[Occult]] (black tentacles early).'),
                  ('Archetype', 'None, or [[Season Witch]] (no hexes lost).'),
                  ('Traits', '[[Reactionary]] and [[Focused Mind]].'),
                  ('Hexes', '[[Evil Eye]], [[Cackle]], [[Misfortune]], [[Distraction]], [[Flight]], [[Waxen Image]], [[Agony]], [[Ice Tomb]], '
                            '[[Retribution]], [[Eternal Slumber]], [[Dire Prophecy]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Improved Initiative]], [[Extend Spell]], [[Persistent Spell]], [[Greater Spell '
                            'Focus]], [[Quicken Spell]], [[Split Hex]], [[Selective Spell]], [[Dazing Spell]], [[Spell Penetration]], '
                            '[[Spell Perfection]].'),
                  ('Spells', '[[Sleep]], [[Web]], [[Glitterdust]], [[Stinking Cloud]], [[Sleet Storm]], [[Black Tentacles]], [[Solid Fog]], '
                             '[[Cloudkill]], [[Cloak of Dreams]], [[Waves of Exhaustion]], [[Maze]], [[Polar Midnight]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); hex: evil eye; Sleep'), (2, 'Hex: cackle'),
                   (3, 'Extend Spell; Web, Glitterdust'), (4, 'Hex: misfortune; Int +1'), (5, 'Persistent Spell; Stinking Cloud, Sleet Storm'),
                   (6, 'Hex: distraction'), (7, 'Greater Spell Focus (conjuration); Black Tentacles, Solid Fog'), (8, 'Hex: flight'),
                   (9, 'Quicken Spell; Cloudkill'), (10, 'Major hex: waxen image'), (11, 'Split Hex; Cloak of Dreams'), (12, 'Major hex: agony'),
                   (13, 'Selective Spell; Waves of Exhaustion'), (14, 'Major hex: ice tomb'), (15, 'Dazing Spell; Maze'),
                   (16, 'Major hex: retribution'), (17, 'Spell Penetration; Polar Midnight'), (18, 'Grand hex: eternal slumber'),
                   (19, 'Spell Perfection (Black Tentacles)'), (20, 'Grand hex: dire prophecy')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Rod of Metamagic, Persistent]]', 'a second save'),
                  ('[[Rod of Metamagic, Extend]]', 'longer clouds'), ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Your clouds and fogs block your own party too: agree a plan before the fight.', 'Spell slots run out; hexes don\'t, so keep evil '
                 'eye going.', 'Black tentacles grapple your allies if they stand in them.'],
           eitr='', classes=W)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Hedge Healer', rating=4, tags=['healer', 'support'],
           pitch='A healer who casts like a witch: the [[Hedge Witch]] turns any prepared spell into a cure, the healing hex tops everyone up after '
                 'each fight, ward and fortune protect the front line, and [[Life Giver]] raises the dead at 18th.',
           online='1st (healing hex); strong at 10th (major healing) and 18th (life giver).',
           round='Round 1: ward on the front-liner, or fortune on the striker. Round 2+: a control spell, or turn a prepared spell into a cure. '
                 'After the fight, the healing hex on everyone (once a day each), then the wand.',
           build=[('Race', '[[Human]], or a [[Half-Elf]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[patron:Healing|Healing]] (restoration, greater restoration, true resurrection).'),
                  ('Archetype', '[[Hedge Witch]] (replaces the hexes at 4th and 8th).'),
                  ('Traits', '[[Fate\'s Favored]] and [[Reactionary]].'),
                  ('Hexes', '[[Healing]], [[Ward]], [[Fortune]], [[Flight]], [[Protective Luck]], [[Major Healing]], [[Misfortune]], [[Cackle]], '
                            '[[Agony]], [[Life Giver]], [[Death Interrupted]].'),
                  ('Feats', '[[Extend Spell]], [[Reach Spell]], [[Extra Hex]], [[Craft Wand]], [[Quicken Spell]], [[Split Hex]], [[Toughness]], '
                            '[[Selective Spell]], [[Iron Will]].'),
                  ('Spells', '[[Cure Light Wounds]], [[Mage Armor]], [[Cure Moderate Wounds]], [[Heroism]], [[Remove Disease]], [[Death Ward]], '
                             '[[Break Enchantment]], [[Heal]], [[Resurrection]], [[Foresight]].')],
           levels=[(1, 'Extend Spell, Reach Spell (human); hex: healing; Cure Light Wounds, Mage Armor'), (2, 'Hex: ward'),
                   (3, 'Extra Hex (flight); Cure Moderate Wounds'), (4, 'Spontaneous healing (archetype); Int +1'), (5, 'Craft Wand; Heroism, Remove Disease'),
                   (6, 'Hex: fortune'), (7, 'Extra Hex (protective luck); Death Ward'), (8, 'Empathic healing (archetype)'),
                   (9, 'Quicken Spell; Break Enchantment'), (10, 'Major hex: major healing'), (11, 'Split Hex'), (12, 'Hex: misfortune'),
                   (13, 'Toughness; Heal'), (14, 'Hex: cackle'), (15, 'Selective Spell; Resurrection'), (16, 'Major hex: agony'),
                   (17, 'Iron Will; Foresight'), (18, 'Grand hex: life giver'), (19, 'Extra Hex (slumber)'), (20, 'Grand hex: death interrupted')],
           items=[('Wand of [[Cure Light Wounds]]', 'healing between fights'), ('[[Headband of Vast Intelligence]]', 'DCs and spells'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Pearl of Power]]', 'more cures'), ('[[Belt of Mighty Constitution]]', 'hit points')],
           weak=['The healing hex works once a day on each creature: carry a wand.', 'Your offense is thin until major hexes.',
                 'Life Giver works once a day.'],
           eitr='', classes=W)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Hex Channeler', rating=4, tags=['healer', 'hexer'],
           pitch='Channel energy from 2nd level, from yourself or your familiar, three or more times a day, and still a full set of hexes. Every '
                 'time you could take a hex you may take +1d6 channel instead: a few late trades make your channel a real party heal.',
           online='2nd (channel); strong at 10th (agony) when the trades start.',
           round='Round 1: slumber or misfortune on the main foe. Round 2+: hexes, or channel when two or more allies are hurt. Your familiar can '
                 'channel from where it hides, so you need not stand in the middle.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14. Increases to Int.'),
                  ('Patron', '[[Ancestors]] (bless, prayer, greater heroism) or [[patron:Healing|Healing]].'),
                  ('Archetype', '[[Hex Channeler]] (replaces the hex at 2nd). A good witch channels positive energy.'),
                  ('Traits', '[[Reactionary]] and [[Indomitable Faith]].'),
                  ('Hexes', '[[Slumber]], [[Misfortune]], [[Evil Eye]], [[Cackle]], [[Fortune]], [[Agony]], [[Retribution]], [[Eternal Slumber]]; '
                            'take +1d6 channel at 12th, 16th and 20th.'),
                  ('Feats', '[[Accursed Hex]], [[Selective Channeling]], [[Extra Channel]], [[Improved Channel]], [[Extend Spell]], [[Extra Hex]], '
                            '[[Split Hex]], [[Quicken Spell]], [[Persistent Spell]], [[Toughness]].'),
                  ('Spells', '[[Sleep]], [[Ill Omen]], [[Hold Person]], [[Heroism]], [[Black Tentacles]], [[Baleful Polymorph]], [[Eyebite]], '
                             '[[Heal]], [[Irresistible Dance]], [[Foresight]].')],
           levels=[(1, 'Accursed Hex (human); hex: slumber; Sleep, Ill Omen'), (2, 'Channel energy 1d6 (archetype)'),
                   (3, 'Selective Channeling; Hold Person'), (4, 'Hex: misfortune; Int +1'), (5, 'Extra Channel; Heroism'), (6, 'Hex: evil eye'),
                   (7, 'Improved Channel; Black Tentacles'), (8, 'Hex: cackle'), (9, 'Extend Spell; Baleful Polymorph'), (10, 'Major hex: agony'),
                   (11, 'Split Hex; Eyebite'), (12, 'Channel +1d6 in place of a hex'), (13, 'Extra Hex (fortune); Heal'),
                   (14, 'Major hex: retribution'), (15, 'Quicken Spell; Irresistible Dance'), (16, 'Channel +1d6 in place of a hex'),
                   (17, 'Persistent Spell; Foresight'), (18, 'Grand hex: eternal slumber'), (19, 'Toughness'), (20, 'Channel +1d6 in place of a hex')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Familiar satchel]]', 'the familiar channels from safety')],
           weak=['Channel starts at 1d6 and grows only by trading hexes: it is a support heal, not a cleric\'s.', 'Cha 14 costs you 2 points of Int.',
                 'Two channel feats and Selective Channeling use three feats.'],
           eitr='', ask=[ask['familiar']], classes=W)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Scarred Witch Doctor', rating=4, tags=['hexer', 'no familiar'],
           pitch='No familiar to lose: a fetish mask holds your spells, and your Int counts 2 higher for spells, DCs and hex effects. You give up only '
                 'the 1st-level hex, and scarshield gives natural armor when you need it.',
           online='1st (Int 22 in effect); strong at 10th (agony at a higher DC).',
           round='Round 1: scarshield if melee is coming, then misfortune or slumber. Round 2+: evil eye and cackle, hexes on each new foe, save '
                 'spells for groups.',
           build=[('Race', '[[Human]] (Extra Hex at 1st buys back the lost hex) or a [[Half-Orc]].'),
                  ('Scores', HUMAN_INT + ' Counts as Int 22 for spells and hexes.'),
                  ('Patron', '[[Death]] or [[Jynx]] for curses; [[Time]] for haste.'),
                  ('Archetype', '[[Scarred Witch Doctor]] (replaces the familiar and the hex at 1st).'),
                  ('Traits', '[[Reactionary]] and [[Fate\'s Favored]].'),
                  ('Hexes', '[[Misfortune]] (Extra Hex), [[Slumber]], [[Evil Eye]], [[Cackle]], [[Flight]], [[Agony]], [[Retribution]], '
                            '[[Ice Tomb]], [[Waxen Image]], [[Eternal Slumber]], [[Death Curse]].'),
                  ('Feats', '[[Extra Hex]], [[Improved Initiative]], [[Accursed Hex]], [[Extend Spell]], [[Craft Wondrous Item]], [[Quicken Spell]], '
                            '[[Split Hex]], [[Persistent Spell]], [[Spell Focus]] (necromancy), [[Greater Spell Focus]], [[Split Major Hex]].'),
                  ('Spells', '[[Sleep]], [[Mage Armor]], [[Glitterdust]], [[Bestow Curse]], [[Enervation]], [[Feeblemind]], [[Flesh to Stone]], '
                             '[[Waves of Exhaustion]], [[Irresistible Dance]], [[Power Word Kill]].')],
           levels=[(1, 'Extra Hex (misfortune), Improved Initiative (human); scarshield; Sleep, Mage Armor'), (2, 'Hex: slumber'),
                   (3, 'Accursed Hex; Glitterdust'), (4, 'Hex: evil eye; Int +1'), (5, 'Extend Spell; Bestow Curse; the mask takes wondrous item powers'),
                   (6, 'Hex: cackle'), (7, 'Craft Wondrous Item; Enervation'), (8, 'Hex: flight'), (9, 'Quicken Spell; Feeblemind'),
                   (10, 'Major hex: agony'), (11, 'Split Hex; Flesh to Stone'), (12, 'Major hex: retribution'), (13, 'Persistent Spell; Waves of Exhaustion'),
                   (14, 'Major hex: ice tomb'), (15, 'Spell Focus (necromancy); Irresistible Dance'), (16, 'Major hex: waxen image'),
                   (17, 'Greater Spell Focus (necromancy); Power Word Kill'), (18, 'Grand hex: eternal slumber'), (19, 'Split Major Hex'),
                   (20, 'Grand hex: death curse')],
           items=[('Fetish mask', 'add wondrous powers to it from 5th'), ('[[Headband of Vast Intelligence]]', 'DCs'),
                  ('[[Hexing Doll]]', '+2 DC on one foe'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No familiar: no Alertness, master bonus or hex delivery by the familiar.', 'A destroyed mask costs as much to replace as a familiar.',
                 'Scarshield lasts minutes a day.'],
           eitr='', classes=W)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Ley Line Blaster', rating=4, tags=['blaster', 'spontaneous'],
           pitch='A spontaneous witch with sorcerer spells known and slots, an [[Elements]] patron for fireball and meteor swarm, and conduit surge '
                 'for extra caster levels when a spell has to land. Hexes still do the work between big spells.',
           online='6th (fireball from the patron); strong at 8th (conduit surge 1d4).',
           round='Round 1: conduit surge (swift) and an area spell on the group. Round 2+: evil eye or misfortune on the survivor, or another blast. '
                 'Save conduit surge for spells where caster level matters.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12. Int at every increase; Cha 12 for four surges a day.'),
                  ('Patron', '[[Elements]] (shocking grasp, fireball, wall of ice, fire storm, meteor swarm).'),
                  ('Archetype', '[[Ley Line Guardian]] (replaces the familiar and the hexes at 1st and 8th).'),
                  ('Traits', '[[Magical Lineage]] and [[Reactionary]].'),
                  ('Hexes', '[[Misfortune]], [[Evil Eye]], [[Flight]], [[Agony]], [[Cackle]], [[Ice Tomb]], [[Retribution]], [[Eternal Slumber]], '
                            '[[Death Curse]].'),
                  ('Feats', '[[Spell Focus]] (evocation), [[Improved Initiative]], [[Accursed Hex]], [[Spell Penetration]], [[Intensified Spell]], '
                            '[[Greater Spell Focus]], [[Split Hex]], [[Quicken Spell]], [[Greater Spell Penetration]], [[Empower Spell]], '
                            '[[Maximize Spell]].'),
                  ('Spells known', '[[Burning Hands]], [[Glitterdust]], [[Lightning Bolt]], [[Ice Storm]], [[Cloudkill]], [[Cone of Cold]], '
                                   '[[Chain Lightning]], [[Horrid Wilting]], [[Polar Midnight]], plus the patron list.')],
           levels=[(1, 'Spell Focus (evocation), Improved Initiative (human); conduit surge; Burning Hands'), (2, 'Hex: misfortune'),
                   (3, 'Accursed Hex'), (4, 'Hex: evil eye; Glitterdust; Int +1'), (5, 'Spell Penetration'), (6, 'Hex: flight; Lightning Bolt'),
                   (7, 'Intensified Spell'), (8, 'Conduit surge 1d4; Ice Storm'), (9, 'Greater Spell Focus (evocation)'),
                   (10, 'Major hex: agony; Cloudkill'), (11, 'Split Hex'), (12, 'Hex: cackle; Cone of Cold'), (13, 'Quicken Spell'),
                   (14, 'Major hex: ice tomb; Chain Lightning'), (15, 'Greater Spell Penetration'), (16, 'Major hex: retribution; Horrid Wilting'),
                   (17, 'Empower Spell'), (18, 'Grand hex: eternal slumber; Polar Midnight'), (19, 'Maximize Spell'), (20, 'Grand hex: death curse')],
           items=[('[[Runestone of Power]]', 'a spent slot back'), ('[[Headband of Vast Intelligence]]', 'DCs'),
                  ('[[Cloak of Resistance]]', 'Fortitude for conduit surge'), ('[[Rod of Metamagic, Quicken]]', 'metamagic without a full round')],
           weak=['Metamagic on a spontaneous spell takes a full round; use rods or Quicken Spell.', 'A failed conduit surge save staggers you for '
                 'minutes.', 'Few spells known: the patron list is half of your spells.'],
           eitr='', classes=W)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Winter Witch', rating=4, tags=['blaster', 'control', 'multiclass'],
           pitch='The [[Winter Witch]] archetype into the [[prestige:Winter Witch|Winter Witch]] prestige class. Your prestige levels stack with witch levels for hexes, the '
                 'familiar and major and grand hexes, so you lose almost nothing. In return you get +1 DC on cold spells, the winter hexes ice tomb, '
                 'hoarfrost and numbing chill, and cold that ignores half of resistance and then half of immunity.',
           online='6th (prestige entry); strong at 10th (ice tomb) and 13th (unearthly cold).',
           round='Round 1: a cold area spell, with numbing chill (swift) on the biggest foe it hits. Round 2+: hexes: misfortune and evil eye, ice tomb '
                 'from 10th. You can never cast fire spells.',
           build=[('Race', '[[Human]].'),
                  ('Scores', HUMAN_INT + ' Knowledge (arcana) and Spellcraft 1 rank a level.'),
                  ('Patron', '[[Winter]] (ice storm, wall of ice, cone of cold, polar midnight).'),
                  ('Archetype', '[[Winter Witch]] (replaces the hex at 4th; a cold familiar).'),
                  ('Traits', '[[Reactionary]] and [[Magical Lineage]].'),
                  ('Hexes', '[[Slumber]], [[Misfortune]], [[Evil Eye]], [[Cackle]], [[Flight]], then [[Ice Tomb]], numbing chill and [[Hoarfrost]] '
                            '(the winter hexes), [[Agony]], [[Eternal Slumber]].'),
                  ('Feats', '[[Accursed Hex]], [[Improved Initiative]], [[Extra Hex]], [[Extend Spell]], [[Spell Focus]] (evocation), '
                            '[[Persistent Spell]], [[Greater Spell Focus]], [[Spell Penetration]], [[Greater Spell Penetration]], [[Dazing Spell]], '
                            '[[Quicken Spell]].'),
                  ('Spells', '[[Frostbite]], [[Snowball]], [[Sleet Storm]], [[Ice Storm]], [[Cone of Cold]], [[Polar Midnight]], and the witch '
                             'list\'s control spells.')],
           levels=[(1, 'Witch 1: Accursed Hex, Improved Initiative (human); hex: slumber; Frostbite, Snowball'), (2, 'Witch 2: hex: misfortune'),
                   (3, 'Witch 3: Extra Hex (evil eye)'), (4, 'Witch 4: cold resistance (archetype)'),
                   (5, 'Witch 5: Extend Spell; Sleet Storm. Knowledge (arcana) and Spellcraft 5 ranks'),
                   (6, 'Winter Witch 1: hex: cackle'), (7, 'Winter Witch 2: Spell Focus (evocation)'), (8, 'Winter Witch 3: hex: flight'),
                   (9, 'Winter Witch 4: Persistent Spell'), (10, 'Winter Witch 5: winter hex: ice tomb'), (11, 'Winter Witch 6: Greater Spell Focus (evocation)'),
                   (12, 'Winter Witch 7: winter hex: numbing chill'), (13, 'Winter Witch 8: Spell Penetration; unearthly cold'),
                   (14, 'Winter Witch 9: winter hex: hoarfrost'), (15, 'Winter Witch 10: Greater Spell Penetration; inexorable cold'),
                   (16, 'Witch 6: major hex: agony'), (17, 'Witch 7: Dazing Spell'), (18, 'Witch 8: grand hex: eternal slumber'),
                   (19, 'Witch 9: Quicken Spell'), (20, 'Witch 10: grand hex or another hex')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Rod of Metamagic, Extend]]', 'longer control'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Familiar satchel]]', 'the familiar')],
           weak=['No fire spells, ever.', 'Split Hex needs witch level 10: this path never qualifies before 20th.',
                 'The prestige class needs a GM\'s blessing at some tables (Hidden Winter Realm ties).'],
           eitr='',
           multiclass='Witch 5 (Winter Witch archetype), Winter Witch 10, witch 5. Knowledge (arcana) 5 and Spellcraft 5 ranks and three cold '
                      'spells (one of 3rd level) by 5th. Prestige levels stack with witch levels for hexes and the familiar.',
           ask=[ask['regional']],
           classes=[['Witch', 10], ['Winter Witch', 10]],
           sequence=[['Witch', 5], ['Winter Witch', 10], ['Witch', 5]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Seducer', rating=3, tags=['enchanter', 'face'],
           pitch='A Charisma witch: the [[Seducer]] uses Cha for every witch feature, gets the charm hex at a higher DC, a kiss that staggers and '
                 'later stuns, and an [[Enchantment]] patron for dominate person and dominate monster. You are the party\'s face as well as its '
                 'enchanter.',
           online='1st (charm and sleep); strong at 9th (dominate person) and 10th (stunning kiss).',
           round='Round 1: slumber or a charm spell on the strongest humanoid. Round 2+: hexes; the kiss (melee touch) on a foe already next to you. '
                 'Out of combat, charm and Diplomacy.',
           build=[('Race', '[[Kitsune]] (Dex and Cha).'),
                  ('Scores', 'Str 8 (10 – 2), Dex 16 (14 + 2), Con 14, Int 10, Wis 12, Cha 19 (17 + 2). Every increase to Cha.'),
                  ('Patron', '[[Enchantment]] (or [[Deception]] or [[Trickery]], the other choices the archetype allows).'),
                  ('Archetype', '[[Seducer]] (alters the hex at 1st; replaces the hexes at 6th and 8th).'),
                  ('Traits', '[[Reactionary]] and [[Witch-Tongued]].'),
                  ('Hexes', '[[Charm]] (fey charm), [[Slumber]], [[Misfortune]], [[Cackle]], [[Agony]], [[Evil Eye]], [[Retribution]], '
                            '[[Waxen Image]], [[Eternal Slumber]], [[Death Curse]].'),
                  ('Feats', '[[Accursed Hex]], [[Extra Hex]], [[Spell Focus]] (enchantment), [[Extend Spell]], [[Greater Spell Focus]], [[Split Hex]], '
                            '[[Persistent Spell]], [[Quicken Spell]], [[Spell Penetration]].'),
                  ('Spells', '[[Charm Person]], [[Sleep]], [[Hold Person]], [[Suggestion]], [[Confusion]], [[Dominate Person]], [[Geas/Quest]], '
                             '[[spell:Insanity|Insanity]], [[Irresistible Dance]], [[Dominate Monster]].')],
           levels=[(1, 'Accursed Hex; fey charm; Charm Person, Sleep'), (2, 'Hex: slumber'), (3, 'Extra Hex (cackle); Hold Person'),
                   (4, 'Hex: misfortune; Cha +1'), (5, 'Spell Focus (enchantment); Suggestion'), (6, 'Seducer\'s kiss (archetype)'),
                   (7, 'Extend Spell; Confusion'), (8, 'Garden of delight (archetype)'), (9, 'Greater Spell Focus (enchantment); Dominate Person'),
                   (10, 'Major hex: agony; the kiss stuns'), (11, 'Split Hex; Geas/Quest'), (12, 'Hex: evil eye'), (13, 'Persistent Spell; Insanity'),
                   (14, 'Major hex: retribution'), (15, 'Quicken Spell; Irresistible Dance'), (16, 'Major hex: waxen image'),
                   (17, 'Spell Penetration; Dominate Monster'), (18, 'Grand hex: eternal slumber'), (19, 'Extra Hex (fortune)'),
                   (20, 'Grand hex: death curse')],
           items=[('Headband of alluring charisma', 'your casting score'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Ring of Mind Shielding]]', 'hide your intent')],
           weak=['Mind-immune foes (undead, constructs, oozes) shrug off most of your work.', 'Int 10 means few skill points.',
                 'Kitsune need GM approval at some tables.'],
           eitr='', ask=[ask['races']], classes=W)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Gravewalker', rating=3, tags=['necromancer', 'minions'],
           pitch='A necromancer witch: a skin poppet holds your spells, an aura of desecration grows to 70 ft., bonethrall controls undead by your '
                 'hex DC, and the archetype adds animate dead at 6th and create undead and create greater undead later. Your undead fight; you curse.',
           online='4th (bonethrall); strong at 6th (animate dead) and 12th (create undead).',
           round='Before the day: raise and command your undead. Round 1: send the undead in, then misfortune or evil eye on the main foe. Round 2+: '
                 'hexes and the occasional control spell; possess an undead minion (8th) to scout or fight.',
           build=[('Race', '[[Human]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[Plague]] or [[Occult]]; the archetype replaces several patron spells with undead spells.'),
                  ('Archetype', '[[Gravewalker]] (replaces the familiar, the hexes at 1st, 4th and 8th and five patron spells).'),
                  ('Traits', '[[Reactionary]] and [[Focused Mind]].'),
                  ('Hexes', '[[Evil Eye]], [[Cackle]], [[Misfortune]], [[Slumber]], [[Ice Tomb]], [[Waxen Image]], [[Agony]], [[Retribution]], '
                            '[[Death Curse]], [[Summon Spirit]].'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Improved Initiative]], [[Extra Hex]], [[Extend Spell]], [[Greater Spell Focus]], '
                            '[[Accursed Hex]], [[Split Hex]], [[Quicken Spell]], [[Persistent Spell]], [[Toughness]].'),
                  ('Spells', '[[Ray of Enfeeblement]], [[Mage Armor]], [[False Life]], [[Bestow Curse]], [[Enervation]], [[Waves of Fatigue]], '
                             '[[Eyebite]], [[Waves of Exhaustion]], [[Trap the Soul]], [[Wail of the Banshee]].')],
           levels=[(1, 'Spell Focus (necromancy), Improved Initiative (human); aura of desecration; Ray of Enfeeblement, Mage Armor'),
                   (2, 'Hex: evil eye'), (3, 'Extra Hex (cackle); False Life'), (4, 'Bonethrall (archetype); command undead; Int +1'),
                   (5, 'Extend Spell; Bestow Curse'), (6, 'Hex: misfortune; animate dead'), (7, 'Greater Spell Focus (necromancy); Enervation'),
                   (8, 'Possess undead (archetype)'), (9, 'Accursed Hex; Waves of Fatigue'), (10, 'Major hex: ice tomb'),
                   (11, 'Split Hex; Eyebite'), (12, 'Major hex: waxen image; create undead'), (13, 'Quicken Spell; Waves of Exhaustion'),
                   (14, 'Major hex: agony; control undead'), (15, 'Persistent Spell; Trap the Soul'), (16, 'Hex: slumber; create greater undead'),
                   (17, 'Toughness; Wail of the Banshee'), (18, 'Grand hex: death curse'), (19, 'Extra Hex (retribution)'),
                   (20, 'Grand hex: summon spirit')],
           items=[('Onyx for animate dead', 'your minions'), ('[[Headband of Vast Intelligence]]', 'DCs and bonethrall'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Animate dead is evil, and minions slow play: agree with your GM first.', 'The poppet delivers touch spells only as a full-round '
                 'action inside your aura.', 'No familiar: no Alertness or master bonus.'],
           eitr='', classes=W)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The White-Haired Witch', rating=3, tags=['melee', 'grappler'],
           pitch='The only melee witch: your hair is a primary natural attack (1d4 + Int) that grapples as a free action with Int, then constricts, '
                 'trips, pulls and strangles casters. Its reach grows by 5 ft. every four levels, to 30 ft. at 20th. You give up every hex.',
           online='2nd (constrict); strong at 8th (strangle stops verbal spells) and 12th (20-ft. reach).',
           round='Round 1: buff ([[Mage Armor]], [[False Life]], later [[Heroism]]). Round 2+: hit with the hair, grapple for free, constrict; trip or '
                 'pull a foe that you don\'t want to hold. Strangle the enemy caster.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 14, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 8. Str to hit (official FAQ), Int to damage and grapple.'),
                  ('Patron', '[[Strength]] (divine favor, divine power, righteous might).'),
                  ('Archetype', '[[White-Haired Witch]] (replaces all hexes; rogue talents from 10th).'),
                  ('Traits', '[[Reactionary]] and [[Fate\'s Favored]].'),
                  ('Rogue talents', 'Weapon training, combat trick, resiliency, surprise attack; then opportunist and defensive roll.'),
                  ('Feats', '[[Improved Initiative]], [[Combat Reflexes]], [[Weapon Focus]] (hair), [[Toughness]], [[Extend Spell]], '
                            '[[Improved Natural Attack]] (hair), [[Quicken Spell]], [[Lunge]], [[Persistent Spell]], [[Iron Will]], '
                            '[[Great Fortitude]].'),
                  ('Spells', '[[Mage Armor]], [[Enlarge Person]], [[False Life]], [[Heroism]], [[Fly]], [[Dimension Door]], [[Hold Monster]], '
                             '[[Heroism, Greater]], [[Hold Person, Mass]], [[Moment of Prescience]], [[Foresight]].')],
           levels=[(1, 'Improved Initiative, Combat Reflexes (human); white hair; Mage Armor, Enlarge Person'), (2, 'Constrict'),
                   (3, 'Weapon Focus (hair); False Life'), (4, 'Trip; 10-ft. reach; Int +1'), (5, 'Toughness; Heroism, Fly'), (6, 'Pull'),
                   (7, 'Extend Spell; Dimension Door'), (8, 'Strangle; 15-ft. reach'), (9, 'Improved Natural Attack (hair); Hold Monster'),
                   (10, 'Rogue talent: weapon training'), (11, 'Quicken Spell'), (12, 'Rogue talent: combat trick; 20-ft. reach'),
                   (13, 'Lunge; Hold Person, Mass'), (14, 'Rogue talent: resiliency'), (15, 'Persistent Spell; Moment of Prescience'),
                   (16, 'Rogue talent: surprise attack; 25-ft. reach'), (17, 'Iron Will; Foresight'), (18, 'Advanced talent: opportunist'),
                   (19, 'Great Fortitude'), (20, 'Advanced talent: defensive roll; 30-ft. reach')],
           items=[('[[Amulet of Natural Armor]]', 'AC in melee'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Vast Intelligence]]', 'damage and grapple'), ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['1/2 BAB: your attack bonus lags far behind a fighter\'s.', 'No hexes at all: Extra Hex and every hex feat are closed to you.',
                 'A d6 and no armor in melee: Mage Armor, False Life and Toughness are not optional.'],
           eitr='Weapon Focus covers a whole weapon group, and Combat Reflexes is unchanged. If your GM reads the hair as a finesse weapon, '
                'Dex can replace Str to hit with no feat (Ask Your GM).',
           ask=[ask['eitr']], classes=W)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Cauldron Crafter', rating=3, tags=['crafter', 'support'],
           pitch='The witch with a bubbling pot: the cauldron hex gives Brew Potion at 1st, witch\'s bottle stores a hex in a potion for an ally, '
                 'and witch\'s brew doubles your potion output at 10th. A [[Valet]] familiar shares your crafting feats. Make the whole party\'s gear '
                 'at half price.',
           online='3rd (Craft Wondrous Item); strong at 6th (witch\'s bottle) and 10th (witch\'s brew).',
           round='Before the day: hand out potions and a bottled hex. Round 1: slumber or misfortune. Round 2+: hexes, and potions handed to allies '
                 'by your familiar.',
           build=[('Race', '[[Human]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[Wisdom]] (shield of faith, globes of invulnerability) or [[patron:Healing|Healing]].'),
                  ('Archetype', 'None; [[Valet]] familiar archetype.'),
                  ('Traits', '[[Hedge Magician]] and [[Reactionary]].'),
                  ('Hexes', '[[Cauldron]], [[Slumber]], [[Misfortune]], [[Witch\'s Bottle]], [[Cackle]], [[Witch\'s Brew]], [[Agony]], [[Retribution]], '
                            '[[Major Healing]], [[Life Giver]], [[Eternal Slumber]].'),
                  ('Feats', '[[Scribe Scroll]], [[Accursed Hex]], [[Craft Wondrous Item]], [[Craft Wand]], [[Forge Ring]], [[Extend Spell]], '
                            '[[Craft Staff]], [[Quicken Spell]], [[Craft Magic Arms and Armor]], [[Extra Hex]], [[Split Hex]].'),
                  ('Spells', '[[Mage Armor]], [[Cure Light Wounds]], [[False Life]], [[Heroism]], [[Neutralize Poison]], [[Break Enchantment]], '
                             '[[Heroism, Greater]], [[Heal]], [[Mind Blank]], [[Foresight]].')],
           levels=[(1, 'Scribe Scroll, Accursed Hex (human); hex: cauldron; Brew Potion (free from the cauldron hex); Mage Armor, Cure Light Wounds'),
                   (2, 'Hex: slumber'), (3, 'Craft Wondrous Item; False Life'), (4, 'Hex: misfortune; Int +1'), (5, 'Craft Wand; Heroism'),
                   (6, 'Hex: witch\'s bottle'), (7, 'Forge Ring; Neutralize Poison'), (8, 'Hex: cackle'), (9, 'Extend Spell; Break Enchantment'),
                   (10, 'Major hex: witch\'s brew'), (11, 'Craft Staff; Heroism, Greater'), (12, 'Major hex: agony'), (13, 'Quicken Spell; Heal'),
                   (14, 'Major hex: retribution'), (15, 'Craft Magic Arms and Armor; Mind Blank'), (16, 'Major hex: major healing'),
                   (17, 'Extra Hex (evil eye); Foresight'), (18, 'Grand hex: life giver'), (19, 'Split Hex'), (20, 'Grand hex: eternal slumber')],
           items=[('[[Cauldron of Brewing]]', 'Craft (alchemy)'), ('[[Headband of Vast Intelligence]]', 'DCs and Spellcraft'),
                  ('Everything else', 'crafted at half price')],
           weak=['Crafting needs downtime: ask your GM how much you get.', 'Many feats go to crafting, so your combat lags a pure hexer.',
                 'A bottled hex can\'t be used until the potion is drunk.'],
           eitr='', ask=[ask['crafting']], granted=['Brew Potion'], classes=W)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Theurge', rating=2, tags=['caster', 'healer', 'multiclass'],
           pitch='Witch 3, cleric 3, then ten levels of [[Mystic Theurge]]: two spell lists, cures and buffs from the cleric, curses and control '
                 'from the witch, and combined spells to cast one list from the other\'s slots. You trade most of your hexes for raw spells.',
           online='7th (theurge entry); strong at 13th and up when both lists have high-level spells.',
           round='Round 1: a control spell from either list. Round 2+: a second spell, slumber or healing as needed. Before fights, cleric buffs.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 12, Con 14, Int 18 (16 + 2), Wis 16, Cha 10. Increases alternate Int and Wis.'),
                  ('Patron', '[[Portents]] or [[Time]].'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]] and [[Indomitable Faith]].'),
                  ('Hexes', '[[Healing]], [[Slumber]], then [[Misfortune]] and [[Evil Eye]] when you return to the witch class.'),
                  ('Feats', '[[Extend Spell]], [[Accursed Hex]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Persistent Spell]], '
                            '[[Quicken Spell]], [[Toughness]], [[Selective Spell]], [[Greater Spell Focus]], [[Spell Penetration]], [[Extra Hex]].'),
                  ('Spells', 'Witch: [[Sleep]], [[Hold Person]], [[Ill Omen]] and later control. Cleric: cures, buffs and removals.')],
           levels=[(1, 'Witch 1: Extend Spell, Accursed Hex (human); hex: healing'), (2, 'Witch 2: hex: slumber'),
                   (3, 'Witch 3: Improved Initiative'), (4, 'Cleric 1'), (5, 'Cleric 2: Spell Focus (enchantment)'),
                   (6, 'Cleric 3. Knowledge (arcana) and (religion) 3 ranks'), (7, 'Mystic Theurge 1: Persistent Spell; combined spells'),
                   (9, 'Mystic Theurge 3: Quicken Spell'), (11, 'Mystic Theurge 5: Toughness'), (13, 'Mystic Theurge 7: Selective Spell'),
                   (15, 'Mystic Theurge 9: Greater Spell Focus (enchantment)'), (16, 'Mystic Theurge 10'),
                   (17, 'Witch 4: Spell Penetration; hex: misfortune'), (19, 'Witch 6: Extra Hex (cackle); hex: evil eye'), (20, 'Witch 7')],
           items=[('[[Headband of Vast Intelligence]]', 'witch DCs'), ('Headband of inspired wisdom', 'cleric DCs'),
                  ('[[Pearl of Power]]', 'more spells'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Both lists lag a single-classed caster by three levels.', 'Hexes stop at your witch level: no major or grand hexes.',
                 'Two casting scores to raise.'],
           eitr='',
           multiclass='Witch 3, cleric 3, Mystic Theurge 10, witch 4. Knowledge (arcana) and (religion) 3 ranks by 6th.',
           classes=[['Witch', 7], ['Cleric', 3], ['Mystic Theurge', 10]],
           sequence=[['Witch', 3], ['Cleric', 3], ['Mystic Theurge', 10], ['Witch', 4]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Beast-Bonded', rating=3, tags=['familiar', 'hexer'],
           pitch='A witch whose familiar is her partner: it can take your feats in your place, counts one level higher from 4th, you take its shape '
                 'at 8th, and at 10th your souls share one body if either of you would die. Pick a sturdy familiar and give it the defensive feats.',
           online='4th (enhanced familiar); strong at 7th (Improved Familiar) and 10th (twin soul).',
           round='As the slumber hexer: misfortune, slumber, evil eye and cackle. Your familiar delivers touch hexes and spells from 3rd. Use familiar '
                 'form to scout or escape.',
           build=[('Race', '[[Human]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[Agility]] (haste) or [[Animals]].'),
                  ('Archetype', '[[Beast-Bonded]] (replaces the hexes at 4th and 8th and the major hex at 10th). Familiar: a toad, then an improved familiar.'),
                  ('Traits', '[[Reactionary]] and [[Fate\'s Favored]].'),
                  ('Hexes', '[[Slumber]], [[Misfortune]], [[Evil Eye]], [[Cackle]], [[Ward]], [[Fortune]], [[Agony]], [[Retribution]], '
                            '[[Forced Reincarnation]], [[Eternal Slumber]].'),
                  ('Feats', '[[Accursed Hex]], [[Toughness]], [[Extra Hex]], [[Improved Familiar]], [[Extend Spell]], [[Split Hex]], '
                            '[[Quicken Spell]], [[Persistent Spell]], [[Iron Will]], [[Split Major Hex]].'),
                  ('Spells', '[[Sleep]], [[Mage Armor]], [[Hold Person]], [[Stinking Cloud]], [[Confusion]], [[Baleful Polymorph]], [[Eyebite]], '
                             '[[Hold Person, Mass]], [[Irresistible Dance]], [[Dominate Monster]].')],
           levels=[(1, 'Accursed Hex, Toughness (human); hex: slumber; Sleep, Mage Armor'), (2, 'Hex: misfortune'), (3, 'Extra Hex (evil eye); Hold Person'),
                   (4, 'Enhanced familiar (archetype); Int +1'), (5, 'Extend Spell; Stinking Cloud'), (6, 'Hex: cackle'),
                   (7, 'Improved Familiar; Confusion'), (8, 'Familiar form (archetype)'), (9, 'Extra Hex (ward); Baleful Polymorph'),
                   (10, 'Twin soul (archetype)'), (11, 'Split Hex; Eyebite'), (12, 'Major hex: agony'), (13, 'Quicken Spell; Hold Person, Mass'),
                   (14, 'Major hex: retribution'), (15, 'Persistent Spell; Irresistible Dance'), (16, 'Hex: fortune'),
                   (17, 'Iron Will; Dominate Monster'), (18, 'Grand hex: forced reincarnation'), (19, 'Split Major Hex'),
                   (20, 'Grand hex: eternal slumber')],
           items=[('[[Familiar satchel]]', 'until it is tough enough'), ('[[Headband of Vast Intelligence]]', 'DCs'),
                  ('[[Amulet of Natural Armor]]', 'for the familiar, if it can wear one'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Three hexes lost, one of them a major hex.', 'A feat given to the familiar is a feat you don\'t have.',
                 'Improved Familiar needs a compatible alignment.'],
           eitr='', ask=[ask['familiar']], classes=W)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Luck Weaver', rating=4, tags=['support', 'buffer'],
           pitch='A support witch built on luck: fortune and protective luck for the party, misfortune and evil eye for the enemy, ward on the tank, '
                 'and an [[Ancestors]] patron for bless, prayer and greater heroism. You make every ally\'s rolls better and every foe\'s worse.',
           online='1st (fortune); strong at 6th (prayer from the patron) and 8th (fortune lasts 2 rounds).',
           round='Round 1: fortune on the striker, or ward on the tank. Round 2+: misfortune on the boss, protective luck on whoever it attacks, '
                 'cackle to keep it all running.',
           build=[('Race', '[[Human]].'),
                  ('Scores', HUMAN_INT),
                  ('Patron', '[[Ancestors]] (bless, aid, prayer, greater heroism) or [[Fate]].'),
                  ('Archetype', 'None, or [[Season Witch]] (a free fortune or misfortune hex at 1st).'),
                  ('Traits', '[[Fate\'s Favored]] and [[Reactionary]].'),
                  ('Hexes', '[[Fortune]], [[Misfortune]], [[Ward]], [[Cackle]], [[Protective Luck]], [[Evil Eye]], [[Healing]], [[Retribution]], '
                            '[[Major Healing]], [[Agony]], [[Flight]], [[Dire Prophecy]], [[Life Giver]].'),
                  ('Feats', '[[Accursed Hex]], [[Extend Spell]], [[Extra Hex]], [[Improved Initiative]], [[Reach Spell]], [[Split Hex]], '
                            '[[Quicken Spell]], [[Selective Spell]], [[Toughness]], [[Split Major Hex]].'),
                  ('Spells', '[[Ill Omen]], [[Mage Armor]], [[Unprepared Combatant]], [[Heroism]], [[Crushing Despair]], [[Mind Fog]], '
                             '[[Heroism, Greater]], [[Waves of Exhaustion]], [[Moment of Prescience]], [[Heroic Invocation]].')],
           levels=[(1, 'Accursed Hex, Extend Spell (human); hex: fortune; Ill Omen, Mage Armor'), (2, 'Hex: misfortune'),
                   (3, 'Extra Hex (ward); Unprepared Combatant'), (4, 'Hex: cackle; Int +1'), (5, 'Improved Initiative; Heroism'),
                   (6, 'Hex: protective luck'), (7, 'Reach Spell; Crushing Despair'), (8, 'Hex: evil eye'), (9, 'Extra Hex (healing); Mind Fog'),
                   (10, 'Major hex: retribution'), (11, 'Split Hex; Heroism, Greater'), (12, 'Major hex: major healing'),
                   (13, 'Quicken Spell; Waves of Exhaustion'), (14, 'Major hex: agony'), (15, 'Selective Spell; Moment of Prescience'),
                   (16, 'Hex: flight'), (17, 'Toughness; Heroic Invocation'), (18, 'Grand hex: dire prophecy'), (19, 'Split Major Hex'),
                   (20, 'Grand hex: life giver')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and durations'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Rod of Metamagic, Extend]]', 'longer buffs')],
           weak=['Fortune and misfortune work once a day per creature: spread them around.', 'Your own damage is low; you win through the party.',
                 'Luck bonuses don\'t stack with other luck bonuses.'],
           eitr='', classes=W)
