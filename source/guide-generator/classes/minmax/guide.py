"""MathFinder 1e Min-Max Tome v1.2: how to make every number on your sheet go up.

Not a class guide. It is organized by the number you want to raise (each ability score, AC, saves, attack, damage, CMB/CMD,
initiative, hit points, skills, caster level and DCs, crafting). Each number chapter lists its sources by bonus type, with how to get
each one and how long it lasts, so you can pick one source per type and stack them. The opening chapters cover stacking rules, action
economy and the expected-value math for valuing a buff against the Critical Fail Labs table baseline (3 to 5 rounds a combat, 2 to 4 combats a day).

Rules text comes from builder-ref; every linked spell, feat, item and trait is checked by the build. Source rows live in the chapter
modules as `type | Source | bonus | note | keys` lines (see src.py); they are also exported to the .json as meta.bonus_sources.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import theory, targets, survive, economy, abilities, defense, offense, skills, magic, plans, back


def build(ref):
    g = Guide(
        cls='Min-Maxer', title='Min-Max Tome', plural='min-maxers',
        tagline='number go up: every bonus type, every number on your sheet, and how to stack them in MathFinder 1st Edition',
        version='1.5', date='December 2026',
        previous_version='MathFinder 1e Min-Max Tome v1.4.pdf (v1.5: the Target Numbers callout no longer says Fort is rarely the weakest save, and Persistent Spell is worth about +4 to +5 DC; v1.4 matched the crit-fisher callout to the crit table)',
        file_stem='MathFinder 1e Min-Max Tome',
        classes=[],
        covers=['Stacking rules: every bonus type and what stacks', 'Action economy and buff timing',
                'Expected-value math: hit chance, damage per round, save DCs', 'Valuing a buff: duration against 3 to 5 round combats and 2 to 4 combats a day',
                'Buying numbers: gold per +1 for every item bonus', 'Ability scores, one section per score',
                'Armor Class, saving throws, hit points', 'Attack rolls, damage, combat maneuvers, initiative',
                'Skill checks', 'Caster level, spell DCs, spell penetration and concentration', 'Crafting: mundane and magic',
                'Ready-made stacks', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        cover_motif='book', lvl_label='Lvl', package='minmax', has_samples=False,
        cover_topics='Stacking · Action economy · Buff math · AC · Saves · Attack · Damage · Skills · Spell DCs · Crafting',
        community_note='',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['The stacking rules and bonus types', 'Every spell, magic item, trait and class feature in the number chapters',
                            'The action economy and buff-value math', 'Item prices and the wealth tables', 'Crafting rules',
                            'Feats EitR keeps unchanged (Weapon Focus, Toughness, Improved Initiative, Skill Focus, Spell Focus and the save feats)'],
    )
    g._ref = ref
    chapters.contents(g)
    ask = {}
    ask['custom'] = g.ask_gm('Custom magic items',
        'The pricing table (Core Rulebook Table 15-29) is a guideline for the GM, not a shopping list: a custom "+2 insight to AC" item or an '
        'extra ability added to a slotted item needs the GM\'s approval. This tome prices custom items from that table only to show the '
        'gold cost of each bonus type. Agree before you plan around one.')
    ask['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    ask['hero'] = g.ask_gm('Hero points',
        'Hero points are an optional rule (Advanced Player\'s Guide). A hero point spent before a roll is a +8 luck bonus, so it does not '
        'stack with other luck bonuses on that roll. The Gambit uses hero points (R0001); confirm at any other table.')
    ask['abp'] = g.ask_gm('Automatic Bonus Progression',
        'If your table uses Automatic Bonus Progression (MathFinder Unchained), the "big six" items (resistance, deflection, natural armor, '
        'ability and weapon/armor enhancement) are replaced by level-based bonuses and wealth is halved. The bonus types in this tome still '
        'apply; only where the enhancement, resistance, deflection and natural armor numbers come from changes.')
    ask['source'] = g.ask_gm('Same source, different names',
        'Untyped bonuses stack unless they come from the same source, and the rules don\'t define "source" tightly. Two castings of one spell '
        'are one source; two different spells usually are not. A few cases (an ability modifier added twice, two feats that say they don\'t '
        'stack, two class features with the same name from two classes) need a ruling. Official\'s FAQ answers the ability modifier case: '
        'the same ability bonus is one source.')
    ask['availability'] = g.ask_gm('What you can buy',
        'Buying any item at its listed price assumes a settlement and a GM that sell it. Big cities sell most things; villages don\'t. Ask '
        'what is for sale before you plan a build around an item, and whether crafting is allowed.')
    ask['eitr'] = g.ask_gm('The Elephant in the Room',
        'EitR is a third-party rework of the feat tree, used at the Gambit table. It removes Power Attack, Deadly Aim, Combat Expertise and '
        'Weapon Finesse (everyone gets the options instead) and merges the maneuver feats. Confirm whether your table uses it.')
    ask['polymorph'] = g.ask_gm('Polymorph and size stacking',
        'Size changes don\'t stack with each other, and polymorph effects don\'t stack (only the newest applies). Official\'s FAQ lets one actual '
        'size change and one "effective size" increase work together. Tables differ on combining polymorph with enlarge-type effects; ask.')
    theory.how_to_use(g, ask)
    theory.stacking(g, ask)
    theory.math(g, ask)
    targets.targets(g, ask)
    economy.economy(g, ask)
    abilities.abilities(g, ask)
    defense.ac(g, ask)
    defense.saves(g, ask)
    defense.hp(g, ask)
    survive.defenses(g, ask)
    survive.healing(g, ask)
    offense.attack(g, ask)
    offense.damage(g, ask)
    offense.crits(g, ask)
    offense.extra_attacks(g, ask)
    offense.maneuvers(g, ask)
    offense.initiative(g, ask)
    survive.speed(g, ask)
    skills.skills(g, ask)
    magic.casting(g, ask)
    magic.spells_per_day(g, ask)
    magic.crafting(g, ask)
    plans.plans(g, ask)
    plans.crossref(g, ask)
    back.back(g, ask)
    return g
