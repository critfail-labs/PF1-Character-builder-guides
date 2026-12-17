"""Barbarian tome v1.0 (Unchained and Core barbarian in one tome): assembles the chapters into one Guide.

New in this release (there was no earlier barbarian guide). The Gambit uses MathFinder Unchained (R0004), so the Unchained barbarian is
the default wherever the two versions differ; the Core barbarian is covered beside it.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, powers, options, feats, more, paths, back

POWER_GROUPS = ('barbarian-unchained-rage-powers', 'barbarian-rage-powers')


def find_power(ref, name):
    """A rage power: the Unchained printing first (this tome's default class), then the Core list."""
    for grp in POWER_GROUPS:
        for n in (name + ' (Unchained)', name):
            h = ref.find('option', n, group=grp)
            if h:
                return h
    return None


# Barbarian-only entry kinds. Class features and capstones link to the class entry named in each row's db=.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'power': find_power,
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm('Hit points',
        'RAW hit points are rolled. The Gambit HOUSE RULE takes the average rounded up after 1st (7 a level on a d12). Confirm which your table uses.')
    a['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['unchained'] = g.ask_gm('Core or Unchained barbarian, and which rage power list',
        'This tome assumes the Unchained barbarian (Gambit R0004). Whether it may take Core-only rage powers is not in the reference files.')
    a['fcb'] = g.ask_gm('Favored class bonuses for the Unchained barbarian',
        'Race favored class bonuses are listed under the Core barbarian only. Confirm an Unchained barbarian can use them.')
    a['archetypes'] = g.ask_gm('Core archetypes on the Unchained barbarian',
        'Every barbarian archetype was printed for Core. Unchained lets a trap sense swap replace danger sense; archetypes that rewrite Core rage '
        '(urban barbarian, savage technologist, dreadnought, geminate invoker) need a ruling.')
    a['blood'] = g.ask_gm('Blood rage powers',
        'The 21 blood rage powers are on both lists, but their texts give no level or prerequisite. Confirm the order and when the greater ones open.')
    a['feats'] = g.ask_gm('Core feats with Unchained rage',
        'Raging Vitality and Blood Vengeance assume Core rage\'s Str and Con bonuses. Agree how they work with Unchained rage.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and barbarian options',
        'EitR removes Power Attack and Throw Anything. Feats that name Power Attack, and archetypes that grant Throw Anything, need a swap (Risky Strike, Catch Off-Guard).')
    a['races'] = g.ask_gm('Uncommon races',
        'Races from bestiaries or regional books, and archetypes locked to them (feral gnasher, hateful rager), need GM approval at many tables.')
    a['regional'] = g.ask_gm('Regional and organization options',
        'Options tied to a region, tribe or order may need a background reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Stamina is an optional Unchained system. Confirm your table uses it.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some traits and items were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['companion'] = g.ask_gm('Companions and mounts',
        'An animal\'s extra turn slows play. Agree how it acts, and its magic item slots, before you build one.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('barbarian'))
    g = Guide(
        cls='Barbarian', title='Barbarian',
        tagline='a tome for the raging warrior, Unchained and Core, in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Barbarian Guide v1.1.pdf (v1.2 no longer calls reach and Combat Reflexes prerequisites of taunting stance; v1.1 fixed the capstone sources (Chronicle of Legends) and shortened Ask Your GM items)',
        file_stem='MathFinder 1e Barbarian Guide',
        classes=['Barbarian (Unchained)', 'Barbarian'],
        covers=['Unchained and Core barbarian, side by side', 'Every class feature and capstone', 'Every rage power, rated, with which list prints it',
                'Stances and totems explained', f'All {n_arch} barbarian archetypes', 'Feats by role and feat plans to 20th',
                'Multiclassing and prestige classes', 'Fifteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='barbarian', cover_motif='sword', has_samples=False,
        cover_topics='Rage · Rage Powers · Stances · Totems · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Most rage powers', 'Most archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    powers.rage_powers(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    more.tactics(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community barbarian guide.',
                         ideas='Ideas for the paths came from the rage power, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
