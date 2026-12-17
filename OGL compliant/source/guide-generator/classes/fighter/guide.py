"""Fighter tome v2.0: assembles the chapters into one Guide.

New in v2.0: there was no earlier Fighter guide. Rules text is from Reference files/classes/fighter-*.md and builder-ref; no sample builds
(the Build Paths take their place until builds are written and checked).
"""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, training, options, feats, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
# Community ratings, extracted with tools/tools_community.py (colour format) from two guides in
# Reference files/guides/community/classes/fighter: Marshmallow's fighter guide and Nightbringer's fighter guide.
COMMUNITY = [('Marshmallow', os.path.join(HERE, 'data', 'community-marshmallow.json')),
             ('Nightbringer', os.path.join(HERE, 'data', 'community-nightbringer.json'))]

# Fighter-only entry kinds. Class features and capstones link to the Fighter class entry.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'awt': ('option', 'fighter-adv-weapon-training'),
    'aat': ('option', 'fighter-adv-armor-training'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm('Hit points', 'RAW hit points are rolled after 1st level. Many tables (the Gambit among them) use the average rounded '
        'up instead. Confirm which your table uses.')
    a['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['trade'] = g.ask_gm('Advanced training in place of training increases',
        'This tome gains advanced weapon and armor training options only through the Advanced Weapon Training and Advanced Armor Training feats. '
        'Some tables also allow an option in place of a weapon or armor training increase; that rule is not in the reference files used here. '
        'Agree it before you plan around it.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and fighter feats',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise and the improved maneuver feats, but many later feats (Furious Focus, Felling '
        'Smash, Fencing Grace, Improved Dirty Trick, Unseat) still list them as prerequisites. Agree how each of those works before you pick it.')
    a['stamina'] = g.ask_gm('Unchained stamina and combat tricks',
        'Combat Stamina gives a stamina pool and a combat trick for every combat feat. It is an optional Unchained system; the Gambit uses '
        'Unchained (R0004), but confirm the stamina rules are in use.')
    a['ap'] = g.ask_gm('Archetypes and prestige classes from Adventure Paths and regional books',
        'Some archetypes (Hidden Frontier Free-Style Fighter, Armiger, Cavern Sniper) and prestige classes (Hidden Order Knight, Hidden Dueling School Swordlord) are printed '
        'in Adventure Paths or regional books, and some need membership in an order. Ask whether they are allowed.')
    a['races'] = g.ask_gm('Uncommon and monstrous races',
        'Races printed in bestiaries, Adventure Paths or regional books (kuru, orang-pendak, trox) are not allowed at every table, and trox '
        'is much stronger than the others. Ask first.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (and The Boss capstone, which grants it) is banned or limited at many tables. Ask first.')
    return a


def build(ref):
    g = Guide(
        cls='Fighter', title='Fighter',
        tagline='a tome for the master of arms in MathFinder 1st Edition',
        version='2.3', date='December 2026',
        file_stem='MathFinder 1e Fighter Guide',
        classes=['Fighter'],
        covers=['Every class feature and capstone', 'Weapon groups and weapon training', 'All 23 advanced weapon training and 12 advanced '
                'armor training options', 'All 67 fighter archetypes', 'Feats by fighting style, fighter-only feats marked', 'Feat plans to '
                '20th', 'Multiclassing and prestige classes', 'Twelve Build Paths', 'The Elephant in the Room (THIRD-PARTY)',
                'Gambit house rules, weapon talents included'],
        arch_cls='fighter', cover_motif='sword', has_samples=False,
        cover_topics='Weapon Training · Advanced Training · Combat Feats · Archetypes · Build Paths',
        previous_version='MathFinder 1e Fighter Guide v2.2.pdf (v2.3 credits the alternate capstones to Chronicle of Legends and corrects six garbled archetype "replaces" lines: Martial Master, Roughrider, Savage Warrior, Swarm Fighter, Hidden Imperial Province Defender, Lore Warden (PFS))',
        community_sources=COMMUNITY,
        community_note='Grey community ratings are colours from two fan guides: Marshmallow\'s fighter guide (Marshmallow: Purple amazing, Blue '
                       'pretty good, Green mediocre, Red worthless) and Nightbringer\'s fighter guide (Nightbringer: Pink best, Blue very good, '
                       'Green good, Orange examine, Red never).',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Weapon and armor training options', 'Archetypes', 'Races and traits',
                            'Prestige classes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    training.training(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='Grey community ratings come from Marshmallow\'s and Nightbringer\'s fighter guides, both in the reference '
                                   'library.',
                         ideas='Ideas for the paths came from the archetype, feat and training texts; the rules are from the reference files.')
    return g
