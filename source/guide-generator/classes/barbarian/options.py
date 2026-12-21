"""Barbarian tome: every barbarian archetype, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json); the Replaces column is read from builder-ref unless a row gives replaces= (where the stored list is garbled or empty).
The archetype count is read from the data at build time."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('barbarian'))
    c = g.chapter('Archetypes', f'All {n} barbarian archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Most barbarian archetypes trade the ribbons (fast movement, uncanny dodge, trap sense, damage reduction) for a theme. The strong '
             'trades: [[Invulnerable Rager]] (DR equal to half your level from 2nd), [[Urban Barbarian]] (a controlled rage with no AC or skill '
             'penalty), [[Mad Dog]] and [[Mounted Fury]] (an animal companion or mount), [[Pack Rager]] (teamwork feats for the whole party), '
             '[[Wild Rager]] (an extra attack in every full attack) and [[Titan Mauler]] (a two-handed weapon in one hand). Archetypes stack if '
             'they don\'t replace or change the same feature.')
    c.p(f'Every archetype here was printed for the Core barbarian. MathFinder Unchained lets a feature that replaces trap sense replace danger '
        f'sense instead, and the [[Deepwater Rager]] says it works with both versions. Archetypes that rewrite rage itself ([[Urban Barbarian]], '
        f'[[Dreadnought]], [[Geminate Invoker]], [[Savage Technologist]], [[Mooncursed]], [[Primal Hunter]]) are written in Core terms: Ask Your '
        f'GM #{ask["archetypes"]} before you use one with Unchained rage. Regional and race-locked archetypes are Ask Your GM #{ask["regional"]} '
        f'and #{ask["races"]}.', 'small')
    A = f'ask={ask["archetypes"]}'
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
4 | Invulnerable Rager | DR/— equal to half your barbarian level from 2nd (doubled against nonlethal), far more than the class's DR. Endure hot or cold climates and a little fire or cold resistance. Increased damage reduction doesn't add to it (official FAQ). |
4 | Urban Barbarian | Controlled rage: +4 morale split among Str, Dex and Con in steps of +2 (+6, then +8), with no AC penalty and full use of skills, but no Will bonus. +1 attack and dodge AC when next to two or more foes. Loses medium armor and the wilderness class skills. | {A}
4 | Mad Dog | An animal companion at your full level from 1st, +4 flanking with it, and a free drag by the companion at 5th. Rage arrives at 4th as barbarian level –3. Loses five rage powers (2nd, 6th, 10th, 14th, 18th). Brings its own ferocious beast powers. |
4 | Pack Rager | A teamwork combat feat at 2nd and every 4 levels, and from 7th every ally within 30 ft. gets one of your teamwork feats while you rage (two at 13th, 60 ft. at 16th, three at 19th). Loses five rage powers and damage reduction. |
3 | Wild Rager | One extra attack at your best bonus in every full attack, raging or not, at –2 attack and –4 AC. But dropping a foe while raging can leave you confused (Will negates) and attacking the nearest creature. |
3 | Titan Mauler | Jotungrip: a two-handed weapon in one hand at –2 (it counts as one-handed for Str and Power Attack), so you can add a shield. +1 attack and dodge AC against larger creatures. Enlarge person while raging at 14th. |
3 | Mounted Fury | +10 ft. to any mount you ride, and a bestial mount (camel or horse, or pony, wolf, dog or boar if Small) at barbarian level –4 from 5th, +2 Str while you rage on it. Pairs with the mount rage powers. |
3 | Hidden Plateau Clans Burn Rider | A horse or pony at barbarian level –3 from 4th, a burst of mount speed once per rage, see through smoke and fire, and dodge fire. Loses four rage powers (4th, 8th, 12th, 16th). | {R}
3 | Superstitious | +1 initiative and insight AC in surprise rounds from 3rd (rising every 3 levels), and low-light vision, darkvision, scent, blindsense and finally blindsight 30 ft. in place of DR. |
3 | Savage Barbarian | No armor: +1 dodge AC and fear saves at 3rd, natural armor from 7th that reaches +5 at 19th. In place of trap sense and DR. With the beast totem, an unarmored barbarian with good AC. |
3 | Armored Hulk | Heavy armor proficiency, +5 ft. speed in medium or heavy armor at 2nd and +10 ft. in any armor at 5th, and AC against critical confirmation in heavy armor. A sturdy front-liner. |
3 | Drunken Rager | Drink while raging for drunken rage points: evasion at 2nd and improved evasion at 5th while you hold them, extra rounds of rage or speed, and a wider threat range from 12th. Drinking is a standard action. |
3 | Untamed Rager | Improved Dirty Trick at 2nd and Greater Dirty Trick at 5th as bonus feats, +1 Intimidate rising every 3 levels, and dirty trick bonuses from 7th in place of DR. A dirty-trick specialist. |
3 | Brutal Pugilist | Half and then no penalties while grappled, an attack of opportunity against grapplers, and +1 (or +2 with no armor) on one combat maneuver at 3rd and another every 3 levels. For a grappler. |
3 | Beastkin Berserker | Turn into an animal you have bonded with when you rage: beast shape I at 4th, II at 8th, III at 12th. Loses three rage powers. Natural attacks and movement modes from the form. |
3 | Mooncursed | Shifting rage: become a Medium bear, boar, crocodile, shark, tiger or wolf (beast shape I) instead of rage's bonuses, a hybrid form with hands at 5th, Large at 11th and Huge at 20th. Loses greater and mighty rage. Official FAQ on size. | {A}
3 | Dreadnought | Dead calm: half the rage bonuses, but no AC penalty, full skills and concentration, and no fatigue (you can't charge or run). Immune to fear while raging at 14th. | {A}
3 | Geminate Invoker | Can be neutral lawful. A trance in place of rage: +4 Con, +2 Reflex and Will, no AC or skill penalty and Diehard. A lesser totem power of your choice each trance from 4th, building to a greater totem at 12th. | {A}; {R}
3 | Primal Hunter | Exceptional Pull as a bonus feat and +2 on ranged attacks while raging (+4 at 20th), and Stealth while raging, but no Will bonus. An archer barbarian. | {A}
3 | Pack Hunter | A teamwork feat in place of any rage power, +1 dodge AC against attacks of opportunity from 3rd, and stay raging while unconscious if an ally rages near you. |
3 | Deepwater Rager | Works with both versions. Charge in curves at 2nd, grapples that sicken and trip at 5th, constrict at 14th. Hold your breath for a long time and add Con to Intimidate. |
3 | Drunken Brute | Drink a potion or a tankard as a move action without provoking, and each alcoholic drink keeps your rage going without spending a round (nauseated afterwards). Only fast movement is lost. |
2 | Scarred Rager | +1/2 level on Intimidate against non-tribal humanoids, a second save against nausea, sickness, fatigue (and at 5th, fear, daze and stun), and ignore bleed. |
2 | Breaker | +1/2 level damage against objects and on sunder, and no penalty with improvised or broken weapons. |
2 | Hurler | +10 ft. range increment on thrown weapons and objects. Only fast movement is lost. For a thrower. |
2 | Sea Reaver | Hold your breath, ignore weather concealment, bonuses aboard ships and along shores, and sure footing on ice and grease. Loses medium armor. |
2 | Sharptooth | A swim speed, scent and keen scent, and 3 bleed on your attacks while raging from 6th (Con modifier from 12th). Loses two rage powers. | replaces=fast movement, uncanny dodge, improved uncanny dodge, trap sense, rage powers at 6th and 12th
2 | Hateful Rager | Half-orc only. Ranger favored enemy at 2nd, 8th, 14th and 20th in place of rage powers, but you must attack a favored enemy in sight (DC 20 Will) and gain only 1 round of rage a level. | ask={ask["races"]}
2 | Feral Gnasher | Goblin only. A primary bite with grab, Throw Anything at 2nd and Improvised Weapon Mastery at 5th. Loses most martial weapons and medium armor. | replaces=fast movement, 2nd-level rage power, trap sense, improved uncanny dodge; ask={ask["races"]}
2 | Flesheater | Eat a fallen creature to take on one of its beast shape abilities while raging, enlarge at 11th, assume its form at 20th. Costs Int, two rage powers, greater and mighty rage. | replaces=uncanny dodge, improved uncanny dodge, 2nd-, 8th- and 14th-level rage powers, greater rage, mighty rage
2 | Elemental Kin | Gain extra rounds of rage when energy damage of at least your level hits you while raging. Only trap sense is lost. |
2 | Giant Stalker | Speak Giant while raging, scent for giants, and bait a giant to attack you (with dodge AC against it). Extra rage powers against giants. For a giant campaign. | {R}
2 | Savage Technologist | Firearm proficiency, a rage that adds to Str and Dex with no AC penalty, Two-Weapon Fighting with a pistol and blade, and Dex to firearm damage at 5th. Loses medium armor. | replaces=uncanny dodge, improved uncanny dodge; {A}; {R}
2 | Fearsome Defender | +2 on saves against pain, harder to demoralize, draw a weapon as you rage, Intimidate bonuses, and Cha to initiative with a surprise-round action at 5th. |
2 | Wildborn | Leather and hide, primitive weapons, Improved Unarmed Strike and Catch Off-Guard at 1st, survival bonuses, and a bonus feat in place of the rage powers at 4th, 10th and 16th. Illiterate. |
2 | Hidden Star-Metal Land Liberator | Ignore hardness equal to half your level at 2nd, harder defensive casting near you at 5th, hidden from constructs at 14th. | {R}
2 | True Primitive | Ranger favored terrain, trophy fetishes for morale damage or saves with primitive weapons and armor. Illiterate, a short weapon list. |
2 | Jungle Rager | Better cover and concealment in one terrain, woodland stride there at 5th, Fortitude against heat and disease. DR a level late. | {R}
2 | Brutish Swamper | Initiative and skill bonuses in swamps, hard to persuade, and grapple bonuses at 6th in place of a rage power. For a swamp campaign. |
2 | Cave Dweller | Darkvision at 3rd, squeeze and turn while running in tunnels, and defense against light effects in place of DR. For an underground campaign. |
1 | Raging Cannibal | Must take animal fury. Extra rounds of rage, Intimidate and temporary hit points from biting creatures of your own type, and bleed on your bite. Loses DR. |
1 | Totem Warrior | Changes nothing: it lists the totem rage powers and suggests a few others. Any barbarian can take those. | replaces=none (a list of suggested rage powers)
''', extra='replaces', sort=True)
    c.h('Archetypes that combine')
    c.p('Two archetypes combine only if they don\'t replace or change the same class feature. These pairs pass that test, from the replaced '
        'features listed above (Ask Your GM if either archetype changes rage).', 'small')
    c.table(['Pair', 'Why it works'], [
        ['[[Invulnerable Rager]] + [[Hurler]] or [[Drunken Brute]]', 'The invulnerable rager keeps fast movement, which the other two replace.'],
        ['[[Wild Rager]] + [[Superstitious]] or [[Savage Barbarian]]', 'The wild rager trades only the uncanny dodges; the other two trade trap '
                                                                       'sense and DR.'],
        ['[[Mounted Fury]] + [[Superstitious]] or [[Savage Barbarian]]', 'The mounted fury trades fast movement and the uncanny dodges.'],
        ['[[Mad Dog]] + [[Hurler]], [[Drunken Brute]] or [[Elemental Kin]]', 'The mad dog keeps fast movement and trap sense.'],
        ['[[Pack Rager]] + [[Hurler]], [[Drunken Brute]] or [[Elemental Kin]]', 'The pack rager trades rage powers and DR only.'],
        ['[[Primal Hunter]] + [[Invulnerable Rager]] or [[Superstitious]]', 'The primal hunter trades fast movement and changes rage only.'],
        ['[[Breaker]] + [[Wild Rager]]', 'Fast movement and trap sense, then the uncanny dodges.'],
        ['[[Untamed Rager]] + [[Hurler]] or [[Drunken Brute]]', 'The untamed rager keeps fast movement.'],
    ], [0.42, 0.58], small=False)
