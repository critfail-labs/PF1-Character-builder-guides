"""Kineticist tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Class features, burn, gather power and the favored class bonuses are from the kineticist class text in builder-ref
(bq.py class Kineticist --text). Race scores are from the race records. Every array was checked for 25 points.
The blast damage formula (Occult Adventures pg. 15-16) is NOT in the reference files: it is printed here marked UNVERIFIED.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A kineticist is a blaster with no spell slots: a d8, 3/4-BAB class with good Fortitude and Reflex that throws an at-will kinetic '
        'blast every round, shapes it with infusions (cones, lines, walls, blades) and pays for big effects with burn, nonlethal damage that '
        'only a night\'s rest removes. Constitution runs damage, save DCs and how much burn you can take. This tome is meant to be the one book '
        'you need: every class feature and capstone, the seven elements, all 278 wild talents (blasts, defenses, infusions and utility talents) '
        'rated in compact tables, all 19 archetypes, feats (kinetic feats and the ranged-attack feats that work with blasts), multiclassing '
        'and the Esoteric Knight, gear, and fourteen Build Paths, one or more for every element plus composite, blade, knight, ascetic, healer '
        'and Charisma builds.',
        'is the earliest kineticist level at which a single-classed kineticist with that element as her primary element can take the option. '
        'A wild talent of level N needs kineticist level 2N (1st-level talents at 1st). Talents of an expanded element come 4 levels later.')


def glance(g, ask):
    c = g.chapter('The Kineticist at a Glance', 'Who should play one, how burn works, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Fort, Ref', '4 + Int', 'None: wild talents at will', 'Con, then Dex']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Ranged striker first: an unlimited blast every round, area damage from 1st (fan of flames, torrent, impale), control '
                     'infusions (entangling, pushing, chilling), and defensive utility for the party (kinetic healer, celerity, slick, flight).'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Reflex, 4 + Int skills. Simple weapons and light armor; no shields. Wild talents are '
                        'spell-like (Sp) or supernatural (Su) abilities you can use at will.'],
        ['**Key abilities**', 'Constitution adds to blast damage, sets most save DCs, sets your burn limit (3 + Con modifier) and gives the hit points '
                              'that absorb burn. Dexterity adds to blast attack rolls and form infusion DCs. Wisdom for Will and Perception.'],
        ['**Strengths**', 'Never runs out of attacks. Touch-AC energy blasts hit almost always. Strong defenses (flesh of stone, shroud of water), '
                          'flight by 6th to 10th, and big area damage at no daily cost once infusion specialization and gather power make it free.'],
        ['**Weaknesses**', 'One blast a round (no full attacks with blasts until metakinesis twice at 17th), low damage per round compared with a '
                           'full-attacking martial, few utility picks, and little to do against foes immune to your energy type. Burn hurts: '
                           'every point costs hit points equal to your character level until you rest.'],
    ], [0.16, 0.84], small=False)
    c.h('Burn in one paragraph')
    c.p('Burn is your resource. Each point is 1 nonlethal damage per character level that no healing removes before a full night\'s rest. You can '
        'accept 1 point a round (2 from 6th, +1 every 3 levels), and never more than 3 + Con modifier in total. Your elemental overflow bonus '
        '(from 3rd) is your current burn up to level/3, added to blast attacks and double to blast damage, and from 6th, 3 or more burn gives '
        'size bonuses to physical scores. So most kineticists take 1 to 3 burn early each day on purpose (on their defense, which lasts until '
        'they rest) and then use gather power and infusion specialization to keep every blast at 0 burn after that.', 'small')
    c.callout('ask', 'Blast damage (UNVERIFIED: not in the reference files)',
              'The simple and composite blast rules (Occult Adventures pg. 15 to 16) are missing from the reference data. As commonly printed: a '
              'simple physical blast deals 1d6+1 damage, plus 1d6+1 for every 2 kineticist levels beyond 1st, plus your Con modifier, and is a '
              'ranged attack; a simple energy blast deals 1d6 plus 1d6 per 2 levels beyond 1st, plus half your Con modifier, and is a ranged '
              'touch attack. A composite blast deals double the dice (and double the +1s for physical). The Interweave Composite Blast feat text '
              '(an 8th-level steam blast deals 4d6+4 fire and 4d6+4 bludgeoning) agrees with this. Check your book before you rely on the '
              f'numbers (Ask Your GM #{ask["blast"]}).')
    c.h('Roles, ranked')
    c.p('What a kineticist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Ranged blaster | An unlimited blast every round, touch AC for energy blasts, and area infusions from 1st. The class\'s purpose. | ref=no
4 | Area controller | Entangling, slick, wall, deadly earth, cloud and pushing or bowling infusions make the field yours. Earth, water and wood do it best. | ref=no
4 | Defender | Flesh of stone, shroud of water or force ward with burn invested, plus a d8 and Con: a kineticist is hard to kill. | ref=no
3 | Melee blade | Kinetic blade and kinetic whip put blast damage on every hit of a full attack. The [[Kinetic Knight]] adds armor and a shield. | ref=no
3 | Healer | Kinetic healer heals blast damage and can hand the burn to the healed ally. The [[Kinetic Chirurgeon]] adds paladin mercies. | ref=no
3 | Skill monkey and utility | Few skill points, but telekinetic finesse, flight, invisibility and stone shape cover a lot of ground. | ref=no
2 | Face | Charisma is dumped by most kineticists. The [[Overwhelming Soul]] runs on Charisma, but it can\'t accept burn. | ref=no
''')
    c.h('A typical day and round')
    c.table(['When', 'What to do'], [
        ['Morning', 'Accept 1 to 3 burn into your defense (flesh of stone, shroud of water, force ward): it lasts until you rest and turns on '
                    'elemental overflow. Fill your internal buffer (from 6th) if it is empty.'],
        ['Round 1', 'Gather power as a move action (one less burn), then blast with an infusion. Against a group, an area form; against one big foe, '
                    'a control substance (entangling, chilling, pushing).'],
        ['Round 2+', 'Keep blasting. Gather power for a full round only when you need a 3- or 4-burn blast and nobody can hit you (taking damage '
                     'while gathering can cost you burn).'],
        ['After the fight', 'Kinetic healer if you have it (the ally can take the burn). Never end the day near your burn limit: you take nonlethal '
                            'damage equal to your level for every point.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Constitution first, Dexterity second', key='abilities')
    c.bottom('Constitution 16 to 18 after race, Dexterity 14 to 16, Wisdom for Will. Strength only for a blade build that does not take Weapon '
             'Finesse. Intelligence and Charisma can be dumped (an Overwhelming Soul uses Charisma instead of Constitution). The best races raise '
             'Con or Dex: human, half-elf, half-orc and hobgoblin; the elf and half-elf favored class bonus adds blast damage.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Constitution**', 'Blast damage (full Con on physical blasts, half on energy blasts), substance and utility DCs, concentration, '
                                  'your burn limit, and hit points to absorb burn. Raise it at every increase.'],
        ['4', '**Dexterity**', 'Attack rolls with blasts, AC in light armor, Reflex, and form infusion DCs (fan of flames, torrent, cyclone).'],
        ['3', '**Wisdom**', 'Will, your weak save, and Perception. 12 to 14 is enough.'],
        ['2', '**Strength**', 'Melee attack rolls with kinetic blade (it adds no Strength to damage). Dump it on a ranged blaster.'],
        ['1', '**Intelligence**', 'Skill ranks: 4 + Int is little, but most kineticists live with it.'],
        ['1', '**Charisma**', 'Intimidate only. Dump it (unless you are an Overwhelming Soul).'],
    ], [0.08, 0.26, 0.66], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Blaster', '10', '16', '17', '11', '14', '7', 'Con 19 after a +2 race. Raise Con at every increase.'],
        ['Blade (Str)', '15', '14', '17', '11', '13', '7', 'Kinetic blade attacks with Strength. Con for damage.'],
        ['Blade (Dex, Weapon Finesse)', '8', '17', '17', '10', '14', '7', 'Weapon Finesse with a light kinetic blade.'],
        ['Elemental Ascetic', '15', '15', '15', '8', '16', '7', 'Wisdom to AC; Con for damage.'],
        ['Overwhelming Soul (Cha)', '8', '16', '14', '10', '9', '17', 'Charisma replaces Con for damage and DCs.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the kineticist entries in the class text in the reference files (an official FAQ says the dwarf and half-orc '
        'bonuses apply only with elemental overflow, like the elf\'s). A race with no kineticist entry takes +1 hit point or +1 skill rank a level.',
        'small')
    c.rated('race', f'''
5 | Human | A bonus feat and a flexible +2 to Con. Favored class: 1/6 of an Extra Wild Talent feat each level (an extra talent every 6 levels). | abilities=+2 any
4 | Half-Elf | A flexible +2 to Con, Skill Focus. Favored class: +1/4 damage on blasts that apply elemental overflow. | abilities=+2 any
4 | Half-Orc | A flexible +2 to Con, darkvision, orc ferocity. Favored class: +1/3 damage on fire blasts that apply elemental overflow. | abilities=+2 any
4 | Hobgoblin | Dex and Con with no penalty, darkvision. No kineticist favored class entry. | abilities=+2 Dex, +2 Con
4 | Dwarf | Con and Wis, darkvision, stability. Favored class: +1/3 damage on earth blasts that apply elemental overflow. Slow speed. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Duergar | Con and Wis. Favored class: 1/5 of an Extra Wild Talent feat for an earth talent. Light sensitivity, –4 Cha. | abilities=+2 Con, +2 Wis, –4 Cha; ask={ask["races"]}
3 | Elf | Dex, but –2 Con. Favored class: +1/4 damage on blasts that apply elemental overflow. | abilities=+2 Dex, +2 Int, –2 Con
3 | Vine Leshy | Con and Wis, Small. Favored class: 1/5 of an Extra Wild Talent feat for a wood talent. The [[Leshykineticist]]\'s race. | abilities=+2 Con, +2 Wis, –2 Int; ask={ask["races"]}
3 | Gnome | Con, Small. Favored class: social bonuses against elementals of your element (weak). | abilities=+2 Con, +2 Cha, –2 Str
3 | Halfling | Dex, Small. Favored class: +1/6 internal buffer capacity. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Vanara | Dex and Wis. Favored class: +1/3 to your maximum burn. | abilities=+2 Dex, +2 Wis, –2 Cha; ask={ask["races"]}
3 | Undine | Dex and Wis, water-flavoured. No kineticist favored class entry. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Ganzi | Con and Cha. No kineticist favored class entry. | abilities=+2 Con, +2 Cha, –2 Int; ask={ask["races"]}
3 | Tengu | Dex and Wis, but –2 Con. Favored class: 1/6 of an Extra Wild Talent feat. Opens tengu blade lore. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. Opens nine-tailed kineticist. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
2 | Gathlain | Dex, Small, flight. Favored class: +1/6 burn reduction from gather power. –2 Con hurts. | abilities=+2 Dex, +2 Cha, –2 Con; ask={ask["races"]}
2 | Duskwalker | Dex and Wis, –2 Con. Favored class: +1/6 internal buffer capacity. Opens turning blast. | abilities=+2 Dex, –2 Con, +2 Wis; ask={ask["races"]}
2 | Wayang | Dex, Small. Favored class: +1/4 to the DC of void talents. Opens kinetic dissolution. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
2 | Ifrit | Dex and Cha, fire-flavoured, –2 Wis. No kineticist favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Oread | Str and Wis: neither helps a blaster. No kineticist favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha
1 | Sylph | Dex and Int, –2 Con. Thematic for air, but the Con penalty hurts every blast. | abilities=+2 Dex, +2 Int, –2 Con
''', extra='abilities', sort=True)
    c.p(f'Races printed in bestiaries, regional books or Player Companions (duergar, vine leshy, vanara, tengu, kitsune, gathlain, duskwalker, '
        f'wayang, ganzi) are Ask Your GM #{ask["races"]}.', 'small')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. A blaster wants to act first. |
4 | Focused Mind | +2 on concentration checks, which also protects gathered power when you are hit (DC 10 + damage + the blast's level). |
4 | Indomitable Faith | +1 Will, your weak save. |
3 | Deft Dodger | +1 Reflex. |
3 | Resilient | +1 Fortitude. |
2 | Pragmatic Activator | Int for Use Magic Device (a class skill). Only if your Int is higher than your Cha. |
2 | Magical Knack | +2 caster level in one class (not above your Hit Dice). Whether a kineticist has a caster level for it is a GM call. | ask={ASK_KNACK}
2 | Courageous | +2 on saves against fear. |
'''.replace('{ASK_KNACK}', str(ask['sla'])))
    c.p('Two traits at 1st level, from different categories: Reactionary, Deft Dodger, Resilient and Courageous are Combat; Focused Mind, Magical '
        'Knack and Pragmatic Activator are Magic; Indomitable Faith is Faith.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Ref · 4 + Int skills · wild talents at will', key='class-features')
    c.bottom('Three choices define a kineticist: your primary element and first blast at 1st (see [[ch:elements]]), your infusions (one at 1st and '
             'seven more) and your expanded element at 7th and 15th. The rest is automatic. Learn the burn rules and gather power first: a kineticist '
             'who gathers as a move action every turn pays almost nothing for big blasts from 5th on.')
    c.rated('feature', '''
5 | Kinetic blast | At will, a standard action: one target within 30 ft. Physical blasts are ranged attacks, energy blasts ranged touch (UNVERIFIED, see [[ch:glance]]). Counts as a weapon for Weapon Focus and similar feats, never wielded, no Vital Strike, full damage to swarms, magic for DR. A readied blast counterspells a spell of its descriptor. | lvl=1; db=Kineticist
5 | Elemental focus | Your primary element: two class skills, its basic utility talent free, its simple blast and its talent list. See [[ch:elements]]. | lvl=1; db=Kineticist
5 | Burn | Accept burn for bigger effects: 1 nonlethal damage per character level per point, healed only by a full night\'s rest. 1 point a round (2 at 6th, +1 every 3 levels), never above 3 + Con modifier. | lvl=1; db=Kineticist
5 | Gather power | A move action with both hands free: blasts used this round cost 1 burn less. A full round: 2 less next turn (3 with another move action). Taking damage meanwhile needs a concentration check or the gathered power becomes burn. Loud and visible. | lvl=1; db=Kineticist
5 | Infusion | One form and one substance infusion per blast. An infusion at 1st, 3rd, 5th, 9th, 11th, 13th, 17th and 19th, and swap one at 5th, 11th and 17th. Form DCs use Dex. See [[ch:infusions]]. | lvl=1; db=Kineticist
5 | Infusion specialization | Infusions on a blast cost 1 less burn at 5th, and 1 less again at 8th, 11th, 14th, 17th and 20th. Makes most infusions free. | lvl=5; db=Kineticist
5 | Elemental overflow | Your current burn (up to +1 per 3 levels) to blast attacks and double to blast damage. From 6th, 3+ burn: +2 size bonus to two physical scores and a fortification chance (5% per burn); bigger at 11th and 16th. | lvl=3; db=Kineticist
4 | Elemental defense | Your element\'s defense wild talent at 2nd. See [[ch:elements]]. | lvl=2; db=Kineticist
4 | Utility wild talents | One at 2nd and every even level, from your elements and the universal list. Swap one at 6th, 10th and 16th. See [[ch:utility]]. | lvl=2; db=Kineticist
4 | Expanded element | At 7th, another element (simple blast, basic talent and every composite you qualify for, talents 4 levels late, no defense) or your own (its composite and an extra talent). Again at 15th; own element twice gives +1 attack, damage, caster level and DCs. | lvl=7; db=Kineticist
4 | Metakinesis | Burn to empower (1, 5th), maximize (2, 9th), quicken (3, 13th) or double (4, 17th: two blasts with one action, or swift with quicken) your blast. Gather power reduces this burn too (official FAQ). | lvl=5; db=Kineticist
4 | Supercharge | At 11th, gather power as a move action cuts 2 burn, a full round 3. | lvl=11; db=Kineticist
4 | Internal buffer | From 6th, store burn as a full-round action (1 point, 2 at 11th, 3 at 16th) and spend it later: buffer points don\'t count toward elemental overflow but let you exceed the burn-per-round limit, and pay for utility talents. | lvl=6; db=Kineticist
3 | Composite specialization | At 16th, composite blasts cost 1 burn less. | lvl=16; db=Kineticist
3 | Metakinetic master | At 19th, one metakinesis costs 1 burn less. Pick quicken or double. | lvl=19; db=Kineticist
1 | Weapon and armor proficiency | Simple weapons and light armor, no shields. You rarely use a weapon. | lvl=1; db=Kineticist
''')
    c.callout('tip', 'Gather power is your main action economy',
              'Gathering as a move action takes 1 off the whole blast\'s burn (2 from 11th with supercharge), and infusion specialization takes '
              'more off the infusions. A 9th-level kineticist using a 2-burn form and a 2-burn substance pays 4 - 2 (specialization) - 1 (gather) '
              '= 1 burn. The official FAQ confirms gather power reduces infusions, metakinesis and omnikinesis\'s extra burn, but never utility '
              'talents; use the internal buffer for those.')
    c.h('Level table (kineticist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Kineticist', casting=False))
    c.p('Source: the kineticist class table in the reference files.', 'small')
    c.h('Wild talent and burn progression')
    c.table(['Lvl', 'Infusions', 'Utility talents', 'Highest talent level', 'Burn per round', 'Max overflow', 'Buffer', 'Infusion spec.'], [
        ['1', '1', '0', '1', '1', '+0', '0', '0'],
        ['2', '1', '1', '1', '1', '+0', '0', '0'],
        ['3', '2', '1', '1', '1', '+1', '0', '0'],
        ['4', '2', '2', '2', '1', '+1', '0', '0'],
        ['5', '3', '2', '2', '1', '+1', '0', '1'],
        ['6', '3', '3', '3', '2', '+2', '1', '1'],
        ['7', '3', '3', '3', '2', '+2', '1', '1'],
        ['8', '3', '4', '4', '2', '+2', '1', '2'],
        ['9', '4', '4', '4', '3', '+3', '1', '2'],
        ['10', '4', '5', '5', '3', '+3', '1', '2'],
        ['11', '5', '5', '5', '3', '+3', '2', '3'],
        ['12', '5', '6', '6', '4', '+4', '2', '3'],
        ['13', '6', '6', '6', '4', '+4', '2', '3'],
        ['14', '6', '7', '7', '4', '+4', '2', '4'],
        ['15', '6', '7', '7', '5', '+5', '2', '4'],
        ['16', '6', '8', '8', '5', '+5', '3', '4'],
        ['17', '7', '8', '8', '5', '+5', '3', '5'],
        ['18', '7', '9', '9', '6', '+6', '3', '5'],
        ['19', '8', '9', '9', '6', '+6', '3', '5'],
        ['20', '8', '10', '9', '6', '+6', '3', '6'],
    ], [0.08, 0.12, 0.14, 0.16, 0.14, 0.13, 0.1, 0.13], title='Worked out from the class text (bonus talents from your element and archetype not counted)')
    c.p('Burn limit: never more than 3 + Con modifier points in total. Highest talent level is half your kineticist level (1st-level talents '
        'from 1st); an expanded element\'s talents count you 4 levels lower. Infusions and utility talents exclude Extra Wild Talent and the '
        'extra talent for expanding into your own element.', 'small')
    c.h('Capstones')
    c.p('A kineticist\'s capstone is omnikinesis: for 1 extra burn use any blast you don\'t know, and for 1 burn as a standard action swap any '
        'wild talent for another of the same category for 24 hours, ignoring elements. Chronicle of Legends lets you take one of the capstones '
        'below in its place. A character who traded the capstone away through an archetype (Blighted Defiler, Blood Kineticist, Elemental '
        'Annihilator, Elemental Purist, Leshykineticist, Terrakineticist) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Omnikinesis | The kineticist\'s own capstone. Every blast in the game for 1 extra burn, and any talent of any element for a day. Huge flexibility. | lvl=20; ref=no
4 | Unbridled Power | One blast deals +2d6+2 (physical) or +2d6 (energy) and ignores the first 10 points of DR or energy resistance. | lvl=20; db=Kineticist; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +8 Con is +4 damage on physical blasts and +4 to every DC. | lvl=20; db=Kineticist; src=Chronicle of Legends
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Kineticist; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Kineticist; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Kineticist; src=Chronicle of Legends; ask={ask["leadership"]}
''')
