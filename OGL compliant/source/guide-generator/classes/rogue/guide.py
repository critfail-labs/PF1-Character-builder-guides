"""Rogue tome v2.0 (Rogue and Unchained Rogue): assembles the chapters into one Guide.

Replaces the Rogue Guide v1.1 (arcane trickster) and the Rogue Complete Guide v1.1. Their sample builds are kept in data/.
"""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, talents, options, feats, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
SABLE_JSON = os.path.join(HERE, 'data', 'rogue-complete-v1.1-builds.json')
NIX_JSON = os.path.join(HERE, 'data', 'rogue-v1.1-builds.json')
# Community ratings, extracted with tools/tools_community.py (colour format) from two guides in
# Reference files/guides/community/classes: "Never Tell Me the Odds" (rogue) and "One Thousand Years of Death" (rogue-unchained).
ODDS = os.path.join(HERE, 'data', 'community-odds.json')
THOUSAND = os.path.join(HERE, 'data', 'community-thousand.json')
COMMUNITY = [('Odds', ODDS), ('Thousand Years', THOUSAND)]

TALENT_GROUPS = ('rogue-unchained-talents', 'rogue-talents')


def find_talent(ref, name):
    """A rogue talent: the Unchained printing first (this tome's default class), then the Core list."""
    for grp in TALENT_GROUPS:
        for n in (name + ' (Unchained)', name):
            h = ref.find('option', n, group=grp)
            if h:
                return h
    return None


# Rogue-only entry kinds. Class features and capstones link to the Unchained Rogue class entry (db=Rogue (Unchained)).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'talent': find_talent,
    'trick': ('option', 'ninja-tricks'),
    'unlock': ('option', 'rogue-unchained-skill-unlocks'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('race', 'hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['unchained'] = g.ask_gm('Core or Unchained rogue, and which talent list',
        'This tome assumes the Unchained rogue, which MathFinder Unchained offers as a replacement for the Core class. Ask whether your table uses it. '
        'Where both lists print a talent, this tome rates the Unchained version; whether an Unchained rogue may also take talents printed only for the '
        'Core rogue (most of the list) is not spelled out in the reference files. Confirm it.')
    a['fcb'] = g.ask_gm('Favored class bonuses for the Unchained rogue',
        'The reference files list the race favored class bonuses under the Core rogue; the Unchained entry lists only the kitsune one. Most tables let '
        'an Unchained rogue use the Core rogue options. Confirm it before you count on one.')
    a['archetypes'] = g.ask_gm('Core archetypes on the Unchained rogue',
        'The Unchained text lets an archetype feature that replaces trap sense replace danger sense instead. Whether other Core archetypes work on the '
        'Unchained rogue is a table call; most tables allow it where the replaced features still exist.')
    a['ninja'] = g.ask_gm('Ninja tricks for rogues',
        'The ninja trick talent opens the ninja list, but tricks that spend ki need the ki pool talent, and master tricks need the master tricks '
        'advanced talent. Confirm which tricks are allowed and where ki comes from.')
    a['offensive'] = g.ask_gm('Offensive defense',
        'Official\'s FAQ only leans toward a ruling: the dodge bonus applies only against the creature you sneak attacked, and does not stack with '
        'itself. Confirm the reading.')
    a['headband'] = g.ask_gm('Headband skill ranks',
        'A headband of vast intelligence grants skill ranks in skills fixed when it is first worn. The sample builds name their picks.')
    a['accomplished'] = g.ask_gm('Accomplished Sneak Attacker for early trickster entry',
        'Rogue 1 / wizard 3 into arcane trickster at 5th depends on this feat. Confirm Dirty Tactics Toolbox is allowed.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and rogue talents',
        'EitR removes or merges feats that some talents and archetypes grant (Weapon Finesse, Improved Trip, Improved Steal, Throw Anything). '
        'Agree what each of those talents gives instead before you pick it.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (and The Boss capstone, which grants it) is banned or limited at many tables. Ask first.')
    return a


def samples(g, ask):
    chapters.samples(
        g, [SABLE_JSON, NIX_JSON],
        'Two builds from the previous rogue guides. Sable Merrow is a single-classed Unchained rogue built for a general table (20-point buy, '
        'Official only). Nix Vantal is an arcane trickster (rogue 1 / wizard / arcane trickster) built to the level-12 standard of this project '
        '(25-point buy, 25 RP race, 108,000 gp at 12th and 880,000 gp at 20th).',
        [
            ['Before the fight: keep [[Vanish]] (major magic) ready; open with it to make the first full attack sneak attacks.',
             'Round 1: move to flank with the party\'s melee; full attack with both short swords from 2nd round on.',
             f'Every sneak attack: debilitating injury. Bewildered when you want to hit, disoriented when the foe hits back. Offensive Defense adds AC (Ask Your GM #{ask["offensive"]}).',
             'Dispelling Attack strips a buff with each sneak attack from 10th.'],
            ['From 14th, [[Opportunist]] adds a sneak attack each round when an ally hits.',
             'Master strike at 20th: every sneak attack can put the foe to sleep, paralyse it or kill it (Fort negates).'],
            ['Before the fight: [[Invisibility]] or [[Greater Invisibility]] from a wand or spell; every attack against a foe who can\'t see you is a sneak attack.',
             'Round 1: [[Scorching Ray]] or another ray at a flat-footed foe within 30 ft. is a ranged touch attack, so each ray adds sneak attack.'],
            ['Invisible thief (arcane trickster 9th): greater invisibility as a free action, rounds a day equal to trickster level.',
             'Tricky spells: still and silent with no level increase, so you can cast while hidden.'],
        ],
        subtitle='Two finished rogues at 12th and 20th level, as the builder shows them')


def build(ref):
    g = Guide(
        cls='Rogue', title='Rogue',
        tagline='a tome for the knife in the dark in MathFinder 1st Edition',
        version='2.4', date='December 2026',
        file_stem='MathFinder 1e Rogue Guide',
        classes=['Rogue (Unchained)', 'Rogue'],
        covers=['Unchained and Core rogue, side by side', 'Every class feature and capstone', 'How to get sneak attack', 'All rogue talents, rated, '
                'with which list prints each', 'Ninja tricks for rogues', 'Rogue\'s edge skill unlocks', 'Minor and major magic picks',
                'All 78 rogue archetypes', 'Feats by fighting style', 'Feat and talent plans to 20th', 'Twelve Build Paths',
                'Sample builds at 12th and 20th', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='rogue', cover_motif='sword',
        sample_choices=[('rogue_talents', 'Rogue talents'), ('finesse_training', 'Finesse training'), ('rogues_edge', 'Rogue\'s edge'),
                        ('minor_magic', 'Minor magic'), ('major_magic', 'Major magic'), ('wizard', 'Wizard')],
        cover_topics='Sneak Attack · Debilitating Injury · Talents · Skill Unlocks · Archetypes · Build Paths',
        previous_version='MathFinder 1e Rogue Guide v2.3.pdf (v2.4 gives the Unchained master strike DC (Dex, not Int) and tags the Chronicle of Legends capstones with that book; v2.3 fixed the Two-Weapon Feint note)',
        community_sources=COMMUNITY,
        community_note='Grey community ratings are colours from two fan guides: "Never Tell Me the Odds" (Odds: Blue amazing, Green good, Yellow '
                       'situational, Red poor) and "One Thousand Years of Death", an Unchained rogue guide (Thousand Years: Blue excellent, Green '
                       'good, Orange OK, Red bad).',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features (finesse training aside)', 'Most rogue talents', 'Skill unlocks', 'Ninja tricks', 'Archetypes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.sneak_attack(g, ask)
    talents.talents(g, ref, ask)
    talents.tricks(g, ask)
    talents.edge(g, ask)
    talents.magic(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    samples(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='Grey community ratings come from "Never Tell Me the Odds: A MathFinder Guide to the Rogue" and "One Thousand '
                                   'Years of Death: A Guide to the Unchained Rogue", both in the reference library.',
                         ideas='Ideas for the paths came from the previous Rogue guides (v1.1) and the talent, archetype and feat texts; the rules '
                               'are from the reference files.')
    return g
