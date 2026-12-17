"""Brawler tome v2.0: assembles the chapters into one Guide."""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, flexibility, options, feats, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
V11_JSON = os.path.join(HERE, 'data', 'brawler-v1.1-builds.json')
# Community ratings, extracted with tools/tools_community.py from Reference files/guides/community/classes/brawler.
COMMUNITY = [('Debuffing with Style', os.path.join(HERE, 'data', 'community-debuffing.json'))]

# Brawler-only entry kinds. Class features and capstones link to the Brawler class entry (db=Brawler).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('race', 'hp'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['flurryfeats'] = g.ask_gm('Flurry feats as prerequisites',
        'Brawler\'s flurry gives you Two-Weapon Fighting (and later Improved and Greater) only while you flurry. Most tables do not let it count '
        'as a prerequisite for feats like Double Slice or Two-Weapon Rend. Confirm before you plan around it.')
    a['offhand'] = g.ask_gm('Power Attack on off-hand flurry attacks',
        'Power Attack halves its damage bonus on off-hand attacks. Brawler\'s flurry gives full Strength on every attack, not full Power Attack, '
        'so this tome counts half on the off-hand attacks. Some tables give the full bonus.')
    a['jabbing'] = g.ask_gm('How Jabbing Master adds up',
        'This tome reads it as +2d6 on the second hit and +4d6 on each later hit against the same foe in a round. A stricter reading gives +4d6 once. '
        'Agree on one before the first fight.')
    a['feral'] = g.ask_gm('Feral Combat Training with brawler\'s flurry',
        'The feat\'s official FAQ lets a monk use the chosen natural attack in a flurry as if it were a monk weapon. Brawler\'s flurry allows monk weapons, '
        'but also says a brawler can\'t use natural weapons as part of it. Ask before you take the feat for a flurry.')
    a['robe'] = g.ask_gm('Monk\'s robe on a brawler',
        'Martial training names the monk\'s robe. Ask whether you get the unarmed damage of a 5th-level monk (lower than yours) or of a monk 5 levels '
        'higher than your brawler level, and whether the robe\'s AC bonus applies.')
    a['maneuver'] = g.ask_gm('Amulet and Weapon Focus on flurry maneuvers',
        'When a trip, disarm or sunder replaces an unarmed attack in a flurry, ask whether the amulet of mighty fists, brawling armor and Weapon Focus '
        'add to the check. This tome doesn\'t add them.')
    a['stamina'] = g.ask_gm('Combat Stamina',
        'Stamina and combat tricks are an optional subsystem from MathFinder Unchained. Confirm your table uses it before taking the feat.')
    a['eitr'] = g.ask_gm('The brawler under The Elephant in the Room',
        'EitR rewrites Core feats but not the brawler. Agree whether unarmed strike grants Unarmed Combatant (as EitR does for the monk), what brawler\'s '
        'flurry grants at 8th now that Improved Two-Weapon Fighting is gone, and how feats that still name removed feats (Jabbing Master, Pummeling Bully, '
        'Quick Dirty Trick) are met.')
    assert a['race'] == 1, a
    return a


def samples(g, ask):
    chapters.samples(
        g, V11_JSON,
        'Brakka Vold is a Large Jabbing and Pummeling striker built to the project standard (25 RP custom race, 25-point buy, 108,000 gp at 12th and 880,000 gp at 20th).',
        [
            ['Round 1: charge with Pummeling Style and [[Pummeling Charge]]: a full flurry at the end of the charge, all hits totalled before DR.',
             'Round 2+: swap to [[Jabbing Style]] with martial flexibility (swift action from 6th) and full attack. Every hit after the first adds dice.',
             f'Knockout on the first flurry attack against a caster or a brute with a weak Fortitude save. Flex [[Improved Grapple]] and [[Chokehold]] against a caster you can reach.'],
            ['Flurry with seven attacks (eight with haste from the boots): Greater Two-Weapon Fighting joins the flurry at 15th. Jabbing Master adds +4d6 to each hit after the second.',
             'Martial flexibility now picks any number of feats as a swift action: rebuild the whole toolbox for each fight.'],
        ])


def build(ref):
    g = Guide(
        cls='Brawler', title='Brawler',
        tagline='a tome for the unarmed fighter in MathFinder 1st Edition',
        version='2.3', date='December 2026',
        file_stem='MathFinder 1e Brawler Guide',
        classes=['Brawler'],
        covers=['Every class feature and capstone', 'Martial flexibility, with ready-made packages', 'Combat maneuvers', 'All 19 archetypes',
                'Style, flurry, maneuver and defence feats', 'Feat plans to 20th', 'Twelve Build Paths', 'Sample builds at 12th and 20th',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        granted_feats=['Improved Unarmed Strike'], feat_ability_floor={'Int': 13},   # brawler's cunning
        arch_cls='brawler', cover_motif='book',
        cover_topics='Flurry · Flexibility · Styles · Maneuvers · Archetypes · Build Paths',
        previous_version='MathFinder 1e Brawler Guide v2.2.pdf (v2.3 tags the Chronicle of Legends capstones with their book; v2.2 fixes close weapon mastery, which works with any close weapon, not only a cestus, spiked gauntlet or shield; v2.1 fixed the ability arrays and Build Path scores, Stunning Fist with too little Wis, a feat level, and named the weapon for each Weapon Focus line; v2.0 replaced the Brawler Guide v1.1)',
        community_sources=COMMUNITY,
        community_note='Grey community ratings are colours from the guide "Brawlers: Debuffing with Style" (Red poor, Orange OK, Green recommended, Blue must-have).',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features other than the free feats', 'Martial flexibility (it lends whatever feats exist at your table)',
                            'Style feat benefits', 'Archetypes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g)
    front.class_features(g, ref, ask)
    flexibility.flexibility(g, ask)
    flexibility.maneuvers(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    samples(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='Grey community ratings come from "Brawlers: Debuffing with Style" in the reference library (the library\'s other brawler guide, "Happy Feet, Wombo Combo", has no ratings).',
                         ideas='Ideas for the paths came from the previous Brawler guide (v1.1) and the archetype and feat texts; the rules are from the reference files.')
    return g
