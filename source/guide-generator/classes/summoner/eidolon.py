"""Summoner tome: the eidolon. Base statistics (both versions), the eidolon's own abilities, base forms (Unchained and Core) and every
Unchained subtype, rated.

Base statistics are from the Eidolon and Eidolon (Unchained) class texts in builder-ref (Table 2-9 in the Advanced Player's Guide, Table 1-6 in
MathFinder Unchained); the two tables differ only in the evolution pool and in what counts against the maximum attacks. Base forms are from
the eidolon-base-forms and eidolon-unchained-base-forms groups; subtypes from eidolon-unchained-subtypes (each row summarises the subtype's
own text: alignment, base forms with their free evolutions, and the 1st/4th/8th/12th/16th/20th-level abilities).
"""

EU = 'db=Eidolon (Unchained)'

# Summoner level: HD, BAB, good save, bad save, skill ranks, feats, armor, Str/Dex, pool (Unchained), pool (Core), max attacks, special
BASE = [
    (1, 1, 2, 0, 4, 1, 0, 0, 1, 3, 3, 'Darkvision, link, share spells'),
    (2, 2, 3, 0, 8, 1, 2, 1, 2, 4, 3, 'Evasion'),
    (3, 3, 3, 1, 12, 2, 2, 1, 3, 5, 3, ''),
    (3, 3, 3, 1, 12, 2, 2, 1, 3, 7, 4, ''),
    (4, 4, 4, 1, 16, 2, 4, 2, 4, 8, 4, 'Ability score increase'),
    (5, 5, 4, 1, 20, 3, 4, 2, 5, 9, 4, 'Devotion'),
    (6, 6, 5, 2, 24, 3, 6, 3, 6, 10, 4, ''),
    (6, 6, 5, 2, 24, 3, 6, 3, 6, 11, 4, ''),
    (7, 7, 5, 2, 28, 4, 6, 3, 7, 13, 5, 'Multiattack'),
    (8, 8, 6, 2, 32, 4, 8, 4, 8, 14, 5, 'Ability score increase'),
    (9, 9, 6, 3, 36, 5, 8, 4, 9, 15, 5, ''),
    (9, 9, 6, 3, 36, 5, 10, 5, 9, 16, 5, ''),
    (10, 10, 7, 3, 40, 5, 10, 5, 10, 17, 5, ''),
    (11, 11, 7, 3, 44, 6, 10, 5, 11, 19, 6, 'Improved evasion'),
    (12, 12, 8, 4, 48, 6, 12, 6, 12, 20, 6, 'Ability score increase'),
    (12, 12, 8, 4, 48, 6, 12, 6, 12, 21, 6, ''),
    (13, 13, 8, 4, 52, 7, 14, 7, 13, 22, 6, ''),
    (14, 14, 9, 4, 56, 7, 14, 7, 14, 23, 6, ''),
    (15, 15, 9, 5, 60, 8, 14, 7, 15, 25, 7, ''),
    (15, 15, 9, 5, 60, 8, 16, 8, 15, 26, 7, ''),
]


def _ord(n):
    return f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'


def eidolon(g, ref, ask):
    n_sub = len(ref.options('eidolon-unchained-subtypes'))
    c = g.chapter('The Eidolon', f'Base statistics, base forms and all {n_sub} Unchained subtypes', key='the-eidolon')
    c.bottom('Unchained: pick the subtype first, because it fixes the alignment, the base forms, the free evolutions and which attack evolutions '
             'the eidolon may ever buy. [[Demon]] and [[Elemental]] are the strongest all-rounders (natural attacks of every kind, a quadruped '
             'form for pounce, and a bonus evolution point), [[Azata]] and [[Genie]] the best weapon users, [[Shadow]] the best defender, and '
             '[[Protean]] the grappler. Angels, archons, azatas, inevitables and most later subtypes can\'t buy claws, bites or other natural '
             'attacks at all: they fight with a slam and weapons. Core: a [[Quadruped]] with pounce from 1st is the classic striker.')
    c.h('How the eidolon works')
    c.p('The eidolon is an outsider (for spells) built on its own table. Its Hit Dice are d10s and its BAB equals its Hit Dice, but it never gains '
        'extra attacks from a high BAB with natural weapons. It has two good saves and one bad save set by its base form, 6 + Int skill ranks a Hit '
        'Die (4 at the base Int 7), and can\'t wear armor: its armor bonus column is split between armor and natural armor as you like. It shares '
        'your magic item slots, and your item wins any conflict. Its evolutions are rebuilt every time you gain a level (or with '
        '[[Transmogrify]]); its skills and feats are set once chosen.', 'small')
    rows = []
    for lvl, (hd, bab, gs, bs, sk, ft, ar, sd, pu, pc, mx, sp) in enumerate(BASE, 1):
        rows.append([_ord(lvl), str(hd), f'+{bab}', f'+{gs}/+{bs}', str(sk), str(ft), f'+{ar}', f'+{sd}', f'**{pu}**', str(pc), str(mx), sp or '—'])
    c.table(['Lvl', 'HD', 'BAB', 'Saves', 'Skills', 'Feats', 'Armor', 'Str/Dex', 'Pool (U)', 'Pool (C)', 'Max att.', 'Special'], rows,
            [0.05, 0.05, 0.06, 0.08, 0.07, 0.06, 0.07, 0.08, 0.08, 0.08, 0.08, 0.24],
            title='Eidolon base statistics (Lvl is your summoner level; Pool U = Unchained, Pool C = Core)')
    c.p('Both tables are identical except the evolution pool. On the Unchained table, weapon attacks (including extra attacks from a high BAB) '
        'count against the maximum attacks; on the Core table only natural attacks do. The subtype\'s free abilities make up most of the smaller '
        'Unchained pool. Feats count the eidolon\'s feats; it gains them as its Hit Dice rise, so its BAB (not yours) sets feat timing: an '
        'eidolon has BAB +1 at your 1st level and +6 at your 7th.', 'small')
    c.h('The eidolon\'s own abilities')
    c.rated('eidolon-feature', f'''
5 | Share spells | Cast any summoner spell with a target of "you" on the eidolon as a touch spell, even spells that don't affect outsiders. Only summoner-list spells. | lvl=1; {EU}
4 | Link | Free-action telepathic orders at any distance on the same plane. The cost: you and the eidolon share magic item slots. | lvl=1; {EU}
4 | Evasion | No damage on a successful Reflex save against half-damage effects. | lvl=2; {EU}
4 | Multiattack | Multiattack as a bonus feat with 3 or more natural attacks (secondary attacks at –2); with fewer, a second attack with one natural weapon at –5. | lvl=9; {EU}
3 | Ability score increase | +1 to one ability score at 5th, 10th and 15th. Strength (or Dex for a finesse eidolon). | lvl=5; {EU}
3 | Devotion | +4 morale bonus on Will saves against enchantments: harder to turn against you. | lvl=6; {EU}
3 | Improved evasion | Half damage even on a failed Reflex save. | lvl=14; {EU}
2 | Darkvision | 60 ft. | lvl=1; {EU}
''')
    c.p('Class skills: Bluff, Craft, Knowledge (planes), Perception, Sense Motive and Stealth, plus four of your choice at 1st level (Fly is free for an '
        'eidolon that will fly). Good picks: Acrobatics, Climb, Intimidate, Swim or Diplomacy. Put ranks in Perception and Stealth first.', 'small')
    c.callout('tip', 'Eidolon ability scores',
              'Every base form starts at Int 7, Wis 10, Cha 11. The Str/Dex column adds to both physical scores as you level, and three +1 '
              'increases (5th, 10th, 15th) go where you like. An Unchained Large evolution adds +4 Str and +2 Con (Core: +8 and +4), and an '
              'ability increase evolution on Str or Con of a Large or Huge Unchained eidolon costs 4 points instead of 2. Raise Cha only for '
              'spell-like ability evolutions, which key off it.')

    c.h('Base forms (Unchained)')
    c.p('An Unchained eidolon\'s subtype lists the base forms it may take and the free evolutions that come with each one (for example a demon '
        'quadruped gets limbs (legs) twice and a bite). The base form sets size, speed, starting natural armor, saves and starting scores.', 'small')
    c.rated('uform', '''
5 | Quadruped | Medium, speed 40 ft., Str 14, Dex 14, Con 13. Good Fort and Ref. The only Unchained form that can take pounce (summoner 7th) and rake (4th). Demon, daemon, elemental, agathion, psychopomp, shadow and aberrant offer it. | db=Quadruped (Unchained)
4 | Biped | Medium, speed 30 ft., Str 16, Dex 12, Con 13. Good Fort and Will. Hands for weapons, wands and items, and 10 ft. reach once Large. Every subtype except protean and deepwater can be one. | db=Biped (Unchained)
4 | Serpentine | Medium, speed 20 ft., climb 20 ft., Str 12, Dex 16, Con 13. Good Ref and Will. Bite and tail slap, with reach on the bite; the protean's grab and constrict build on it. | db=Serpentine (Unchained)
3 | Aberrant | Medium, speed 20 ft., swim 20 ft., Str 12, Dex 13, Con 16. Good Fort and Will. Bite and tentacles (an aberrant tentacle mass with grab). For the aberrant, daemon, demon and elemental subtypes. |
''')
    c.h('Base forms (Core)')
    c.p('A Core eidolon takes any base form and its free evolutions. Avian and tauric start Small unless you spend 2 points to make them Medium.',
        'small')
    c.rated('form', '''
5 | Quadruped | Medium, speed 40 ft., bite 1d6, Str 14, Dex 14, Con 13. Good Fort and Ref. Free: bite, limbs (legs) twice. Pounce has no level requirement on the Core list: a pouncing striker from 1st. |
4 | Biped | Medium, speed 30 ft., two claws, Str 16, Dex 12, Con 13. Good Fort and Will. Free: claws, limbs (arms), limbs (legs). Weapons and items in hand. |
3 | Serpentine | Medium, speed 20 ft., climb 20 ft., bite and tail slap, Str 12, Dex 16, Con 13. Good Ref and Will. Free: bite, climb, reach (bite), tail, tail slap. A grappler with grab and constrict. |
3 | Avian | Small (Medium for 2 points), speed 30 ft., fly 30 ft. (good) from 1st, two claws, Str 12, Dex 16. At 5th a Medium avian's fly speed rises by 40 ft. Flight at 1st level is rare. |
3 | Tauric | Small (Medium for 2 points), speed 40 ft., two claws, Str 14, Dex 14. Free: claws, limbs (arms), limbs (legs) twice. Arms for weapons and four legs for speed. |
2 | Aquatic | Medium, speed 20 ft., swim 40 ft., bite, +4 natural armor. Good Fort and Ref. Free: bite, improved natural armor, gills, swim twice. Only for a water campaign. |
''')

    c.h(f'Subtypes (Unchained), all {n_sub}')
    c.p(f'The subtype is chosen when the eidolon is first summoned and can\'t be changed. It must be within one step of your alignment (the '
        f'[[Tempting Bargain]] feat lifts that). Abilities named in each row arrive at the summoner level given. "Attack evolutions" means the '
        f'bite, claws, gore, pincers, tail, tail slap, sting and swallow whole evolutions, which only the agathion, daemon, demon, devil, div, '
        f'elemental, protean and psychopomp subtypes may buy (tentacles: daemon, demon and protean). The aberrant, aeon, astral, radiant, '
        f'storykin and void subtypes come from later books (Ask Your GM #{ask["third"]}).', 'small')
    T = f'ask={ask["third"]}'
    c.rated('subtype', f'''
5 | Demon | Chaotic evil. Aberrant, biped, quadruped or serpentine. Attack evolutions. Fire and electricity resistance at 1st, acid and cold 10 at 4th, poison immunity and +1 evolution point at 8th, DR 5/good and an ability increase at 12th, electricity immunity and telepathy at 16th, constant true seeing at 20th. The strongest striker: a pouncing quadruped with claws, bite and gore. | alignment=CE
5 | Elemental | Neutral (air, earth, fire or water). Aberrant, biped, quadruped or serpentine. Attack evolutions. Immunity to one energy, paralysis and sleep at 1st, +1 evolution point at 4th, flight (air), burrow (earth), +20 ft. speed (fire) or swim (water) at 8th, immune to bleed, poison and stun and can't be flanked at 12th, immune to critical hits and sneak attack at 16th. Neutral fits five summoner alignments. | alignment=N
4 | Daemon | Neutral evil. Aberrant, biped, quadruped or serpentine (with a sting). Attack evolutions. Acid resistance and +4 against death, disease and poison at 1st, three resistances 10 at 4th, +1 evolution point at 8th, DR 5/good and immunity to death, disease and poison at 12th, soul-devouring bonus at 20th. | alignment=NE
4 | Protean | Chaotic neutral. Serpentine only, with grab free and changeable each level. Acid resistance at 1st, electricity and sonic 10 at 4th, constrict at 8th, DR 5/lawful, blindsense and perfect flight at 12th, amorphous anatomy at 16th, freedom of movement and change shape at 20th. The grappler. | alignment=CN
4 | Azata | Chaotic good. Biped or serpentine. Free martial weapon training (the 4-point weapon training evolution) and electricity resistance at 1st, cold and fire 10 at 4th, wings and flight at 8th, DR 5/evil at 12th, an ability increase at 16th, an incorporeal energy form at 20th. The best weapon eidolon: give it a reach weapon. No attack evolutions. | alignment=CG
4 | Genie | CG, CN, LE, LN or N. Biped. Free martial weapon training and one energy resistance at 1st, grows Large twice a day for rounds equal to its Hit Dice at 4th, flight, burrow or swim at 8th, energy immunity and plane shift at 12th, a wished-for spell-like boost at 16th. Large at 4th is huge for a weapon eidolon. | alignment=CG, CN, LE, LN, N
4 | Shadow | Any nongood. Biped, quadruped or serpentine. Cold and electricity resistance and darkness three times a day at 1st, concealment (20%, or 50% in dim light or darkness) at 4th, DR 5/magic, darkvision 90 ft. and +1 evolution point at 8th, deeper darkness and see in darkness at 12th, DR 10/magic and spell resistance at 16th. The hardest eidolon to hit. | alignment=any nongood
4 | Psychopomp | Neutral. Biped, quadruped or serpentine. Attack evolutions. Immune to death, disease and poison at 1st, cold and electricity 10 at 4th, spirit touch and +1 evolution point at 8th, DR 5/adamantine at 12th, an ability increase and at-will invisibility (self) at 16th. | alignment=N
4 | Agathion | Neutral good. Biped or quadruped. Attack evolutions. Electricity resistance at 1st, cold and sonic 10 at 4th, lay on hands as a paladin of its Hit Dice at 8th, DR 5/evil and truespeech at 12th, electricity immunity at 16th. A good-aligned pouncer that heals. | alignment=NG
4 | Aberrant | CE, CN, N or NE. Aberrant (tentacle mass and grab), biped, quadruped or serpentine. Counts as an aberration too, +4 against mind-affecting effects, +1 evolution point at 4th, immunity to mind-affecting effects at 8th, DR 5/slashing and blindsense at 12th, blindsight at 16th. Psychic magic evolutions open to it. | alignment=CE, CN, N, NE; {T}
3 | Archon | Lawful good. Biped (slam). Electricity resistance and skilled (Intimidate) at 1st, +1 evolution point at 4th, an ability increase at 8th, DR 5/evil at 12th, aura of menace at 16th, self-only greater teleport at will at 20th. No attack evolutions: a slam and weapons. | alignment=LG
3 | Angel | Any good. Biped (slam). Acid and cold resistance at 1st, electricity and fire 10 at 4th, wings and flight at 8th, DR 5/evil at 12th, protective aura at 20th. No attack evolutions and no free weapon training. | alignment=LG, NG, CG
3 | Devil | Lawful evil. Biped (claws). Attack evolutions. Fire resistance and skilled (Bluff) at 1st, acid and cold 10 at 4th, skilled (Diplomacy) and poison immunity at 8th, DR 5/good and see in darkness at 12th, regeneration 5 at 20th. | alignment=LE
3 | Div | Neutral evil. Biped (claws). Attack evolutions. Fire resistance at 1st, acid and electricity 10 at 4th, +1 evolution point and poison immunity at 8th, DR 5/good at 12th, self-only greater teleport at will at 20th. | alignment=NE
3 | Kyton | Lawful evil. Biped. Cold resistance, skilled (Heal) and spiked chain proficiency (a reach weapon) at 1st, +1 evolution point at 4th, a sickening gaze at 8th that later staggers, regeneration 5 at 20th. | alignment=LE
3 | Inevitable | Lawful neutral. Biped (slam). Counts as a construct too, +4 against death, disease, paralysis, poison, sleep and stun at 1st, immune to nonlethal damage, fatigue and exhaustion at 4th, immunities grow every four levels. Very hard to disable, weak offense. | alignment=LN
3 | Kami | Any non-evil, native. Biped (slam). Free martial weapon training and fire resistance at 1st, acid and cold 10 at 4th, a ward for +2 sacred on saves at 8th, fast healing at 12th. | alignment=any non-evil
3 | Radiant | Neutral. Biped (bite) or quadruped (claws). Immune to death effects and energy drain, extra healing from magic, ghost touch attacks at 4th, flight at 8th, fast healing at 12th, cure serious wounds and a sacrifice to save you at 16th. | alignment=N; {T}
3 | Void | Neutral or NE. Biped with a bite and wing buffets. Negative energy affinity and many immunities at 1st, cold resistance and ghost touch at 4th, flight at 8th, an energy-draining bite at 12th. | alignment=N, NE; {T}
3 | Aeon | Neutral. Biped or serpentine. Half its armor and natural armor become deflection (which works against touch attacks), moderate fortification and can't be tripped at 4th, flight at 8th, a slow-and-haste or despair-and-hope burst at 12th, immune to criticals at 16th. | alignment=N; {T}
3 | Astral | Neutral. Biped or serpentine. Melds into your summoned monsters to grant evolutions and hit points (4th), flight at 8th, more aspect points at 16th. Its Str and Dex grow at half rate: for a summoner who summons. | alignment=N; {T}
3 | Twinned | Any. Biped. Only for the twinned summoner archetype: weapon training, skilled (Disguise), one of your spells as a spell-like ability at 4th, shared slot at 8th, an extra feat at 12th. | alignment=any
2 | Ancestor | Any. Biped. Gains your race's standard racial traits and a fighter, rogue or sorcerer simple class template at 4th (improving at 12th and 20th), skilled at 8th, a bonus feat at 16th. A humanoid companion rather than a monster. | alignment=any
2 | Plant | Any. Cactus, conifer, fungus, leaf or seaweed base forms (the leshy caller's). Low-light vision and two resistances at 1st, pass without trace and tree shape at 4th, speak with plants at 8th, plant immunities at 12th. | alignment=any
2 | Deepwater | CE, CN, N or NE. Serpentine with grab and reach on a tail slap. Gills, swim and cold resistance at 1st, jet and darkvision 120 ft. at 4th, poison at 8th. Only for a water campaign. | alignment=CE, CN, N, NE
2 | Storykin | Varies with a chosen Hidden Tarot card, which you can change each level. Sonic resistance and +2 on one save at 1st, cold and electricity 10 at 4th, ability increases at 8th and 20th. For the story summoner. | alignment=varies; {T}
''', extra='alignment', sort=True)
    c.h('Which subtype for which build')
    c.table(['Build', 'Subtype and form', 'Why'], [
        ['Pouncing striker', 'Demon, elemental, daemon, agathion or psychopomp quadruped', 'Pounce from 7th, claws, bite and gore, rake from 4th.'],
        ['Weapon eidolon', 'Azata or genie biped', 'Free martial weapon training. A reach weapon and Large size (genie at 4th, the evolution at 8th).'],
        ['Grappler', 'Protean serpentine', 'Free grab, constrict at 8th, reach on the bite, then blindsense and flight.'],
        ['Tank', 'Shadow or inevitable biped', 'Concealment or immunities; stand in front and use shield ally.'],
        ['Good-aligned striker', 'Agathion quadruped', 'The only good subtype with natural attack evolutions and a quadruped form.'],
        ['Lawful summoner', 'Archon, devil, kyton or inevitable', 'Archon and kyton gain an extra evolution point at 4th.'],
        ['Summoning focus', 'Astral, or any eidolon left at home', 'The astral eidolon boosts summoned monsters; the master summoner halves the eidolon.'],
    ], [0.22, 0.36, 0.42])
