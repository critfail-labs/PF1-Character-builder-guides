"""Mythic Player's Guide v1.0: how mythic changes a character, mythic power and how it resets, surge, the base abilities, choosing a path,
universal and godling path abilities, mythic feats, spells, legendary items, flaws and starter Build Paths for every path.

Each path has its own tome (mythic_archmage, mythic_champion, ...). Rules text comes from the reference files; tier groups from
data/mythic-tiers.json (see classes/common/mythic_tiers.py).
"""
from guidegen.dsl import Guide
from guidegen import chapters
from guidegen.extra import mythic
from classes.common import mythic_rules
from . import front, power, paths, abilities, more, plans, back

# Path abilities of every path can be linked as [[champion:Fleet Warrior]] etc.
LOOKUP = {k.lower(): mythic.path_ability(k) for k in ('Archmage', 'Champion', 'Guardian', 'Hierophant', 'Marshal', 'Trickster', 'Universal', 'Godling')}
LOOKUP['starstone'] = mythic.path_ability('Hierophant (Hidden Ascension Stone)')
LOOKUP['mythic'] = mythic.find_feat


def build(ref):
    g = Guide(
        cls='Mythic Hero', title='Mythic Player\'s Guide', plural='mythic heroes',
        tagline='how mythic power changes your character in MathFinder 1st Edition, for every path',
        version='1.4', date='December 2026',
        previous_version='MathFinder 1e Mythic Player\'s Guide v1.3.pdf (v1.4 corrects five mythic feat notes, and the Miracle Worker and War Bard paths no longer take the Extra Mythic Power feat twice; v1.3 noted the artifact requirement of two legendary abilities)',
        file_stem='MathFinder 1e Mythic Player\'s Guide',
        classes=['Archmage', 'Champion', 'Guardian', 'Hierophant', 'Marshal', 'Trickster'],
        covers=['What mythic is and how you ascend', 'How mythic modifies your character, tier by tier', 'Mythic power: how much, what spends it, when it resets',
                'Surge and every base mythic ability', 'Choosing a path: all six, and which suits each class', 'All 18 tier-1 path choices rated',
                'All 50 universal path abilities', 'Godling and Hidden Ascension Stone abilities', 'Mythic feats, spells and legendary items', 'Mythic flaws',
                'Eight starter Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        cover_motif='book', lvl_label='Tier', package='mythic_guide',
        cover_topics='Mythic power · Surge · Paths · Path abilities · Feats · Legendary items',
        community_note='',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['The mythic rules, tiers, mythic power and the base mythic abilities', 'Every path feature and path ability',
                            'Godling and Hidden Ascension Stone abilities', 'Mythic spells and legendary items', 'Mythic feats whose base feat EitR keeps unchanged'],
    )
    chapters.contents(g)
    ask = mythic_rules.ask_items(g, [
        ('dual', 'Dual Path and Path Dabbling',
         'Dual Path gives a second path\'s tier-1 ability and its whole list. Some tables limit which pairs are allowed, or ban taking the same ability twice '
         'through two paths. Agree the pairing before you plan around it.'),
        ('godling', 'Godling abilities',
         'Godling path abilities are tied to a deity and suit a character whose ascension is godling (the child of a god). The rules let you take only one '
         'unless an ability says otherwise. Agree with your GM that your origin allows them.'),
        ('flaws', 'Mythic flaws',
         'Flaws are optional and give no benefit. The GM picks them at ascension, or lets players choose. Agree whether your table uses them.'),
    ])
    front.how_to_use(g)
    front.glance(g, ask)
    front.becoming(g, ask)
    front.character(g, ask)
    power.power(g, ask)
    paths.choosing(g, ask)
    abilities.path_abilities(g, ask)
    abilities.godling(g, ask)
    more.feats(g, ask)
    more.spells_items(g, ask)
    more.flaws(g, ask)
    plans.build_paths(g, ask)
    back.back(g, ask)
    return g
