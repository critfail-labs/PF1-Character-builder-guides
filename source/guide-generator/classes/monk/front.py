"""Monk tome: how to use, at a glance (with Unchained vs Core), abilities/races/traits, class features and capstones.

Class features are from the Monk and Monk (Unchained) class texts in builder-ref (bq.py class "Monk (Unchained)" --text). Race scores are
from the race records; favored class bonuses are the monk entries in the Core monk class text (the Unchained entry lists only the kitsune
one, see Ask Your GM). Every array below costs 25 points (guidegen/checks.py checks it on every build).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A monk is an unarmored martial artist: Wisdom to AC, a flurry of unarmed strikes, good saves, fast movement and a pool of ki for '
        'supernatural tricks. MathFinder has two versions. The **Unchained monk** (MathFinder Unchained) has a d10 Hit Die, full BAB, a simple '
        'flurry that adds attacks at full bonus, ki powers you choose every even level and style strikes from 5th; the Gambit table uses it '
        '(R0004), so it is this tome\'s default. The **Core monk** (Core Rulebook) has a d8, 3/4 BAB, three good saves, a two-weapon-style flurry '
        'that uses monk level as BAB, and fixed abilities in place of ki powers; most of the 56 older archetypes, such as the zen archer, are '
        'written for it. This tome covers both: every class feature and capstone, all ki powers, style strikes and vows, every archetype, style '
        'feats and the feats a monk wants, multiclassing, gear, and fourteen Build Paths, ten Unchained and four Core.',
        'is the earliest monk level at which a single-classed monk can take or use the option. For feats it is worked out for the Unchained '
        'monk (full BAB); a Core monk, with 3/4 BAB, often needs more levels (BAB +6 at 8th, +11 at 15th), and the notes say so where it matters. '
        'Monk bonus feats ignore prerequisites, so a feat on the monk list can come earlier as a bonus feat; those rows say so.',
        extra_assumptions=['**Version:** Unchained monk unless a row, archetype or path says Core. Rows tagged Core apply only to the Core monk.'])


def glance(g):
    c = g.chapter('The Monk at a Glance', 'Unchained or Core, what a monk does well, and which path to pick', key='glance')
    c.table(['', 'Unchained monk (default)', 'Core monk'], [
        ['**Hit Die, BAB**', 'd10, full BAB (+20 at 20th)', 'd8, 3/4 BAB (+15 at 20th)'],
        ['**Good saves**', 'Fort and Ref (Will is poor)', 'Fort, Ref and Will'],
        ['**Flurry of blows**', 'One extra attack at your highest BAB, a second from 11th. No penalty. Full BAB for everything.',
         'Works like Two-Weapon Fighting: –2 on all attacks, but flurry uses your monk level as BAB. Extra attacks at 8th and 15th, as Improved and Greater Two-Weapon Fighting.'],
        ['**Ki pool**', 'From 3rd: 1/2 level + Wis. 1 ki for one more flurry attack. Ki strike (magic) from 3rd.',
         'From 4th: 1/2 level + Wis. 1 ki for an extra flurry attack, +20 ft. speed or +4 dodge AC.'],
        ['**Choices**', 'A ki power at 4th and every even level; a style strike at 5th, 9th, 13th and 17th.', 'Fixed abilities: wholeness of body, abundant step, quivering palm and more.'],
        ['**Capstone**', 'Perfect self, plus ki recovery while at calm.', 'Perfect self.'],
        ['**Archetypes**', f'{g.meta["counts"]["unch"]} printed for it (most are rewrites of Core ones).', f'{g.meta["counts"]["core"]}, including zen archer, qinggong, sohei and tetori.'],
    ], [0.16, 0.42, 0.42], small=False, title='Unchained and Core, side by side')
    c.p('Both: 4 + Int skills, Wisdom to AC and CMD with no armor or shield and a light load, +1 AC at 4th and every 4 levels, bonus feats '
        'at 1st, 2nd, 6th, 10th, 14th and 18th that ignore prerequisites, Stunning Fist and Improved Unarmed Strike free at 1st, unarmed damage '
        '1d6 rising to 2d10, fast movement to +60 ft., evasion and improved evasion, and any lawful alignment.', 'small')
    c.table(['', 'In short'], [
        ['**Role**', 'Mobile melee striker and skirmisher. A monk reaches anyone fast, hits several times a round, and shrugs off area spells. '
                     'Archetypes turn it into an archer (zen archer), a grappler (tetori), a caster of ki spells (qinggong) and more.'],
        ['**Key abilities**', 'Strength for attack and damage, Wisdom for AC, ki and DCs, then Dexterity for AC and Constitution for hit points. '
                              'A monk needs four good scores, so the arrays below are tight.'],
        ['**Strengths**', 'High AC with no armor, fast movement, evasion, many attacks with no weapon to lose, Stunning Fist, and (Unchained) '
                          'a d10 with full BAB and a menu of ki powers: abundant step, quivering palm, sudden speed.'],
        ['**Weaknesses**', 'MAD (many ability scores). Damage falls behind a fighter\'s without Power Attack and a big Strength. Needs full '
                           'attacks. The Unchained monk\'s Will save is poor; the Core monk\'s attack bonus is low.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a monk does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
4 | Flurry striker | Unchained flurry and ki give an extra attack or two at full BAB every round; Jabbing Style or Dragon Style and Power Attack make it hurt. | ref=no
4 | Archer (zen archer, Core) | Wisdom to hit with a bow, flurry with arrows, and archery feats as bonus feats. One of the best monk archetypes. | ref=no
4 | Controller and debuffer | Stunning Fist, the Medusa\'s Wrath chain, Leg Sweep and Knockback Kick style strikes, and trips. | ref=no
4 | Mobile skirmisher | Fast movement, sudden speed, abundant step, Flying Kick and Spring Attack: the monk is where it needs to be. | ref=no
3 | Defender | Crane Style, Snake Style and ki AC boosts make a monk hard to hit; it draws attacks instead of dealing big damage. | ref=no
3 | Grappler (tetori, Core) | Grapple bonus feats in place of flurry. Pins and ties up a single foe. | ref=no
3 | Ki caster (qinggong) | Spell-like ki powers: scorching ray, barkskin, gaseous form and more, by monk level. | ref=no
2 | Weapon monk | A temple sword or quarterstaff with Ascetic Style. Works, but unarmed strikes scale better. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Enter your style feat\'s stance (a swift action) as combat starts. Keep a few ki points for the extra flurry attack.'],
        ['Round 1', 'Close the distance: fast movement, sudden speed or abundant step. If you can reach a foe and still full attack, flurry.'],
        ['Round 2+', 'Flurry every round you can (Unchained: one style strike per flurry, two from 15th). Spend 1 ki for one more attack.'],
        ['Hard targets', 'Stunning Fist on the first hit against a weak Fortitude save; Shattering Punch against DR; Spin Kick against high armor.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength and Wisdom first; a monk needs four good scores', key='abilities')
    c.bottom('Strength 16 to 17 and Wisdom 14 to 16 after race for a striker; Dexterity 14 and Constitution 12 to 14 for AC and hit points. '
             'Dump Charisma, and Intelligence unless you trip with Combat Expertise. A zen archer or ki caster puts Wisdom first. A Dexterity monk '
             'needs the agile property on its amulet (Ask Your GM).')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack, damage on every flurry hit and CMB. Dragon Style needs Str 15.'],
        ['5', '**Wisdom**', 'AC and CMD, ki pool, Stunning Fist and ki power DCs, and Will (the Unchained monk\'s weak save). A zen archer uses it to hit.'],
        ['4', '**Dexterity**', 'AC, Reflex and initiative. 13 opens Dodge and Improved Grapple for normal feats; 15 for Snatch Arrows.'],
        ['3', '**Constitution**', 'Hit points and Fortitude. 12 to 14; the Unchained d10 helps.'],
        ['2', '**Intelligence**', 'Skills (4 + Int), and Int 13 for Combat Expertise and the trip and feint feats.'],
        ['1', '**Charisma**', 'Dump it, unless a Scaled Fist (Cha replaces Wis for class features) or a Water Dancer, Nornkith or Kata Master.'],
    ], [0.08, 0.2, 0.72], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Striker (Str)', '17', '14', '14', '9', '15', '7', 'Str 19 after a +2 race. Raise Str and Wis.'],
        ['Balanced', '16', '14', '14', '9', '16', '7', 'Wis 18 with a Wis race; the safe default.'],
        ['Tripper (Int 13)', '17', '13', '14', '13', '14', '7', 'Combat Expertise, Improved Trip and Greater Trip.'],
        ['Defender (Wis and Dex)', '14', '15', '14', '9', '17', '7', 'Crane and Snake Style; Wis 19 after race.'],
        ['Zen archer or ki caster (Wis)', '14', '13', '14', '9', '18', '7', 'Wis 20 after race. Str 14 for a composite bow.'],
        ['Dexterity monk', '12', '17', '14', '9', '16', '7', 'Needs the agile amulet for damage (Ask Your GM).'],
        ['Scaled Fist (Cha)', '15', '14', '12', '8', '10', '17', 'Cha replaces Wis for class features.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the monk entries in the reference files, printed under the Core monk; using them on the Unchained '
        f'monk is Ask Your GM #{ask["fcb"]}. A race with no monk entry takes +1 hit point or +1 skill rank a level. Races printed only in '
        f'bestiaries or regional books are Ask Your GM #{ask["regional"]}.', 'small')
    c.rated('race', '''
5 | Human | A flexible +2 and a bonus feat: a monk wants both. Favored class: +1/4 ki point. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision. Favored class: +1 CMD against grapples and +1/2 Stunning Fist use a day. | abilities=+2 any
4 | Oread | Str and Wis, the two scores a monk wants most. Slow speed (20 ft.), but fast movement adds to it. Favored class: +1/3 on critical confirmations with unarmed strikes (max +5). | abilities=+2 Str, +2 Wis, –2 Cha
4 | Dwarf | Con and Wis, darkvision, Stability. Slow speed. Favored class: unarmed strikes reduce the hardness of stone, clay and metal objects by 1. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Tengu | Dex and Wis. Favored class: +1/4 ki point. | abilities=+2 Dex, +2 Wis, –2 Con
4 | Kasatha | Dex and Wis with no penalty, always a running start to jump. No monk favored class entry. | abilities=+2 Dex, +2 Wis
4 | Nagaji | Str and Cha with +1 natural armor: the Scaled Fist\'s race. Favored class: +1/4 ki point. | abilities=+2 Str, +2 Cha, –2 Int
3 | Half-Elf | A flexible +2, low-light vision, Multitalented. Favored class: +1/2 on Escape Artist and on Acrobatics to cross narrow surfaces. | abilities=+2 any
3 | Aasimar | Wis and Cha with no penalty, darkvision. No monk favored class entry. | abilities=+2 Wis, +2 Cha
3 | Vanara | Dex and Wis, a prehensile tail. Favored class: +1 on Acrobatics to jump. The Treetop Monk\'s race. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Duskwalker | Dex and Wis. Favored class: +1/4 ki point. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Undine | Dex and Wis. Favored class: +1 CMD against grapples and +1/3 Stunning Fist use a day. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Hobgoblin | Dex and Con with no penalty. Favored class: +1/4 on grapple and trip checks. | abilities=+2 Dex, +2 Con
3 | Suli | Str and Cha. Favored class: +1/2 damage on elemental assault. | abilities=+2 Str, +2 Cha, –2 Int
3 | Strix | Dex, flight. Favored class: +1/4 ki point. | abilities=+2 Dex, –2 Cha
2 | Halfling | Dex and Cha, Small. Favored class: +1 CMD against grapples and +1/2 Stunning Fist use a day. The Underfoot Adept\'s race. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gnome | Con and Cha, Small. Favored class: +1 on the ki jump bonus (from 5th). | abilities=+2 Con, +2 Cha, –2 Str
2 | Elf | Dex and Int, poor Con. Favored class: +1 ft. base speed (counts in fives). | abilities=+2 Dex, +2 Int, –2 Con
2 | Samsaran | Int and Wis. Favored class: +1/2 on saves against death attacks. | abilities=+2 Int, +2 Wis, –2 Con
2 | Catfolk | Dex and Cha, but –2 Wis. Favored class: +1/2 damage with claws and claw blades (style strikes with claw blades for the Unchained monk). The Nimble Guardian\'s race. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat (listed for both monks). | abilities=+2 Dex, +2 Cha, –2 Str
1 | Kobold | –4 Str. Favored class: +1/3 to the monk AC bonus. | abilities=+2 Dex, –4 Str, –2 Con
1 | Orc | +4 Str but –2 Wis and two more penalties. No monk favored class entry. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', f'''
4 | Reactionary | +2 initiative. A monk who acts first reaches the caster first. | ask={ask["old"]}
4 | Indomitable Faith | +1 Will. The Unchained monk\'s weak save. | ask={ask["old"]}
3 | Monastic | Once a day, a swift action for +1 trait AC for a minute with no armor, no shield and empty hands. |
3 | Martial Manuscript | +2 to confirm critical hits with unarmed strikes or monk weapons. |
3 | Honored Fist of the Society | +1 ki point. Needs monk levels and MathFinder Society membership. | ask={ask["regional"]}
3 | Hidden River Empire Martial Artist | +1 trait damage with unarmed strikes. Regional (Hidden River Empire). | ask={ask["regional"]}
3 | Wisdom in the Flesh | Use Wis for one Str, Dex or Con skill, which becomes a class skill. Needs a faith requirement (Hidden Perfection God). | ask={ask["regional"]},{ask["old"]}
3 | Deft Dodger | +1 Reflex. | ask={ask["old"]}
3 | Martial Performer | Take a performance feat in place of a monk bonus feat. For a monk who fights in arenas. |
2 | Candidate for Perfection | +1 on attacks of opportunity with unarmed strikes. Regional (Hidden Island of Monks). | ask={ask["regional"]}
2 | Open Palm of Hidden Perfection God | +1 Acrobatics and Knowledge (religion), and +2 precision damage once a day with ki. Hidden Eastern Empire humans only. | ask={ask["regional"]}
2 | Child of the Temple | +1 Knowledge (nobility) and (religion), one a class skill. | ask={ask["old"]}
2 | Fate\'s Favored | +1 to every luck bonus you get. Good with a luck stone or the like. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Deft Dodger, Martial Performer and Honored Fist are Combat traits; '
        'Monastic, Martial Manuscript, Indomitable Faith and Fate\'s Favored are Faith traits.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'Unchained: d10 · full BAB · good Fort and Ref · Core: d8 · 3/4 BAB · three good saves',
                  key='class-features')
    c.bottom('The Unchained monk\'s power is in flurry at full BAB, the ki pool, and the ki powers you pick: take [[Sudden Speed]] or '
             '[[High Jump]] early, [[Abundant Step]] at 8th, and [[Quivering Palm]] at 16th. Style strikes ([[Flying Kick]], [[Leg Sweep]], '
             '[[Shattering Punch]]) add an effect to one flurry attack a round. The Core monk gets fixed abilities instead, and its flurry '
             'treats monk level as BAB, so it attacks like a full-BAB class only when it flurries.')
    U, C = 'db=Monk (Unchained)', 'db=Monk'
    c.h('Unchained monk (default)')
    c.rated('feature', f'''
5 | Flurry of blows (Unchained) | A full attack with one extra attack at your highest BAB (a second from 11th), with no penalty, using unarmed strikes and monk weapons in any mix. Stacks with haste. Lost in armor, with a shield or a medium load. | lvl=1; {U}
5 | Ki pool (Unchained) | From 3rd: 1/2 monk level + Wis points, back after 8 hours of rest. A swift action and 1 ki for one more unarmed strike at your highest bonus in a flurry. While you have 1 ki, ki strike: magic at 3rd, cold iron and silver at 7th, lawful at 10th, adamantine (and hardness) at 16th. | lvl=3; {U}
5 | Ki powers (Unchained) | One at 4th and every 2 levels after, from the list in [[ch:ki-powers]]. Fixed once chosen. The class\'s best choices live here. | lvl=4; {U}
5 | AC bonus (Unchained) | Wis to AC and CMD with no armor, no shield and a light load, even against touch attacks and when flat-footed; +1 at 4th and every 4 levels (+5 at 20th). | lvl=1; {U}
4 | Unarmed strike (Unchained) | Improved Unarmed Strike free; full Str on every hit, no off-hand; counts as manufactured and natural weapon for spells and effects. 1d6 rising to 2d10 (Medium). | lvl=1; {U}
4 | Style strike (Unchained) | From 5th, one flurry attack a round can be a style strike (two from 15th); a new strike at 5th, 9th, 13th and 17th. See [[ch:style-strikes]]. | lvl=5; {U}
4 | Bonus feats (Unchained) | At 1st, 2nd, 6th, 10th, 14th and 18th, from the monk list, ignoring prerequisites (see [[ch:feats]]). | lvl=1; {U}
4 | Evasion (Unchained) | No damage on a successful Reflex save against area damage (light or no armor). Improved evasion at 9th: half damage on a failed save. | lvl=2; {U}
4 | Fast movement (Unchained) | +10 ft. at 3rd, rising by 10 ft. every 3 levels to +60 ft. at 18th. Lost in armor or with a medium load. | lvl=3; {U}
4 | Stunning Fist (Unchained) | The feat free at 1st, one use per monk level a day (feat text). Fatigue at 4th, sickened at 8th, staggered at 12th, blind or deaf at 16th, paralysis at 20th as alternatives to stun. | lvl=1; {U}
3 | Flawless mind (Unchained) | At 19th, roll every Will save twice and take the better; a new save each hour against long effects. Fixes the weak Will save, late. | lvl=19; {U}
3 | Purity of body (Unchained) | At 5th, immune to all diseases. | lvl=5; {U}
3 | Still mind (Unchained) | At 4th, +2 on saves against enchantments. | lvl=4; {U}
2 | Tongue of the sun and moon (Unchained) | At 13th, a permanent tongues effect with living creatures. | lvl=13; {U}
2 | Timeless body (Unchained) | At 17th, no aging penalties. | lvl=17; {U}
1 | Weapon and armor proficiency (Unchained) | Simple monk weapons and any weapon with the monk special quality; no armor or shields. A temple sword or other martial monk weapon needs no feat. | lvl=1; {U}
''')
    c.h('Core monk')
    c.p('A Core monk\'s BAB is +0 at 1st, +3 at 4th, +6 at 8th, +11 at 15th and +15 at 20th. It counts when you qualify for feats, so Power Attack '
        'waits for 2nd and Stunning-Fist-style feats that need BAB +8 wait for 11th unless they are bonus feats.', 'small')
    c.rated('feature', f'''
4 | Flurry of blows (Core) | A full attack with one extra attack, all at –2, as Two-Weapon Fighting; your monk BAB counts as your monk level while flurrying BAB from other classes adds on top (official FAQ). More attacks at 8th and 15th. Full Str on every hit. | lvl=1; {C}
4 | Ki pool (Core) | From 4th: 1/2 level + Wis points. A swift action and 1 ki for one more flurry attack, +20 ft. speed or +4 dodge AC for a round. Ki strike magic at 4th, cold iron and silver at 7th, lawful at 10th, adamantine at 16th. | lvl=4; {C}
5 | AC bonus (Core) | As the Unchained monk: Wis to AC and CMD, +1 at 4th and every 4 levels. | lvl=1; {C}
4 | Unarmed strike (Core) | As the Unchained monk; 1d6 rising to 2d10. | lvl=1; {C}
4 | Bonus feats (Core) | As the Unchained monk, at 1st, 2nd, 6th, 10th, 14th and 18th, ignoring prerequisites. | lvl=1; {C}
4 | Stunning Fist (Core) | As the Unchained monk. | lvl=1; {C}
4 | Evasion and improved evasion (Core) | As the Unchained monk, at 2nd and 9th. | lvl=2; {C}
4 | Fast movement (Core) | As the Unchained monk. | lvl=3; {C}
3 | Maneuver training (Core) | At 3rd, monk level replaces BAB for CMB. Fixes the 3/4 BAB for combat maneuvers. | lvl=3; {C}
4 | Abundant step (Core) | At 12th, dimension door as a move action for 2 ki. | lvl=12; {C}
3 | Quivering palm (Core) | At 15th, once a day: hit and deal damage, then the foe makes a Fortitude save (10 + 1/2 level + Wis) or dies whenever you choose. | lvl=15; {C}
3 | Diamond soul (Core) | At 13th, spell resistance 10 + monk level, always on. | lvl=13; {C}
3 | Wholeness of body (Core) | At 7th, heal monk level hit points for 2 ki as a standard action. | lvl=7; {C}
3 | Empty body (Core) | At 19th, etherealness on yourself for a minute for 3 ki. | lvl=19; {C}
3 | Still mind (Core) | At 3rd, +2 on saves against enchantments. | lvl=3; {C}
3 | Purity of body and diamond body (Core) | Immune to disease at 5th and poison at 11th. | lvl=5; {C}
2 | High jump (Core) | At 5th, monk level on jump checks and always a running start; 1 ki for +20 for a round. | lvl=5; {C}
2 | Slow fall (Core) | From 4th, near a wall a fall counts as 20 ft. shorter, rising to any distance at 20th. | lvl=4; {C}
2 | Timeless body and tongue of the sun and moon (Core) | At 17th: no aging penalties, and speak with any living creature. | lvl=17; {C}
''')
    c.callout('tip', 'Unchained or Core?',
              'Use the Unchained monk unless you want a Core-only archetype (zen archer, qinggong, sohei, tetori, master of many styles, '
              'maneuver master) and your GM does not allow it on the Unchained monk (Ask Your GM #' + str(ask['unchained']) + '). The Unchained '
              'monk hits more often, has more hit points and picks its ki powers; the Core monk keeps a good Will save.')
    c.h('Level table: Unchained monk 1 to 20')
    c.blocks.append(chapters.progression_table(ref, 'Monk (Unchained)', casting=False))
    c.h('Level table: Core monk 1 to 20')
    c.blocks.append(chapters.progression_table(ref, 'Monk', casting=False))
    c.p('Source: the two monk class tables in the reference files. The Core flurry attack bonus runs from –1/–1 at 1st to '
        '+18/+18/+13/+13/+8/+8/+3 at 20th (before Str and other bonuses).', 'small')
    c.h('Capstones')
    c.p('Both monks end with perfect self: treated as an outsider for spells and effects, and DR 10/chaotic; the Unchained one also regains '
        '1 ki per 10 minutes spent at calm. Chronicle of Legends lets you take one of the capstones below in its place. A character who traded '
        'perfect self away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Old Master | One more flurry attack at your highest BAB, and +2 to your dodge bonus to AC (Ask Your GM #{ask["oldmaster"]}). Monk only. | lvl=20; src=Chronicle of Legends; {U}
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +4 Str and +4 Wis. | lvl=20; src=Chronicle of Legends; {U}
4 | Ki Sage | Two Unchained ki powers and +4 ki. Any class with a ki pool. | lvl=20; src=Chronicle of Legends; {U}
4 | Old Dog, New Tricks | Four combat feats. A monk gets six bonus combat feats, so it qualifies. | lvl=20; src=Chronicle of Legends; {U}
3 | Perfect self (Unchained) | DR 10/chaotic and outsider for spells (no more charm person or hold person). Ki back at calm. | lvl=20; {U}
3 | Perfect self (Core) | The Core version, without ki recovery. | lvl=20; {C}
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; {U}
3 | With This Sword | One item (your amulet of mighty fists) becomes a minor artifact with 100,000 gp of powers, chosen with the GM. | lvl=20; src=Chronicle of Legends; {U}
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; {U}; ask={ask["leadership"]}
''')
