"""Warpriest tome v2.0: assembles the chapters into one Guide."""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, blessings, options, feats, spells, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
V13_JSON = os.path.join(HERE, 'data', 'warpriest-v1.3-builds.json')
# Community ratings, extracted with tools/tools_community.py from N. Jolly's warpriest guide
# (Reference files/guides/community/classes/warpriest). Blessings are rated by power name; see blessings.community().
NJOLLY = os.path.join(HERE, 'data', 'community-njolly.json')
COMMUNITY = [('N. Jolly', NJOLLY)]

# Warpriest-only entry kinds. Class features and capstones link to the Warpriest class entry (db=Warpriest).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'blessing': ('option', 'warpriest-blessings'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('race', 'hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['deity'] = g.ask_gm('Blessings without a deity',
        'A warpriest with no deity picks two blessings "to represent his spiritual inclinations", subject to GM approval; the alignment blessings '
        'still need a matching alignment. Agree the pair, and what replaces "your deity\'s favored weapon" for feats like Weapon of the Chosen.')
    a['fighter'] = g.ask_gm('Bonus feats and fighter levels',
        'Warpriest level counts as BAB and as fighter level only for the bonus combat feats gained at 3rd, 6th, 9th and so on, not for feats taken '
        'in normal slots. So Weapon Specialization, Greater Weapon Focus and Pin Down must go in bonus slots. Weapon mastery feats such as Ricochet '
        'Toss are not combat feats. Confirm this reading.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership is banned or limited at many tables. Ask before you plan a cohort.')
    a['racelock'] = g.ask_gm('Race-locked feats and spells',
        'Cleave Through and Steel Soul (dwarf), Beast Rider (half-orc or orc) and paragon surge (half-elf) need the right race. Custom races '
        'need a ruling.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]); the guided weapon ability appears only in a 3.5-era book. '
        'Confirm your GM allows them.')
    a['conductive'] = g.ask_gm('Conductive weapons and blessings',
        'A conductive weapon delivers a touch spell-like or supernatural ability through a weapon hit. Ask whether blessings with a touch (Death\'s '
        'Touch, Gentle Rest, Airless Touch) count.')
    a['objects'] = g.ask_gm('Fervor and spells that target objects',
        'Fervor lets you cast a prepared spell as a swift action, but "the spell can target only the warpriest". Spells that target a weapon or '
        'armor (magic weapon, weapon of awe, magic vestment, instrument of agony) probably can\'t be cast this way. This tome casts them before the fight.')
    a['self'] = g.ask_gm('Blessings that "touch an ally"',
        'War Mind, Destructive Attacks, Increased Defense and similar blessings say "touch an ally" or "touch one weapon". Communal Aid says you '
        'can target yourself, which suggests the others don\'t. Ask whether an ally can be you; the sample builds\' best damage assumes yes.')
    a['obedience'] = g.ask_gm('Deific Obedience',
        'Not every deity has obedience and boon entries, and the obedience needs an hour of ritual each day. Check your deity before planning '
        'around the boons (Divine Champion depends on them).')
    a['eitr'] = g.ask_gm('Sacred weapon under The Elephant in the Room',
        'EitR makes Weapon Focus apply to a whole fighter weapon group. Sacred weapon works with "each weapon you select with Weapon Focus". '
        'Agree whether sacred weapon damage then covers the whole group (a big boost to switch-hitters) or only one chosen weapon.')
    assert a['race'] == 1, a
    return a


def samples(g, ask):
    chapters.samples(
        g, V13_JSON,
        'Brannoc Ironvow is a Large two-handed critical striker of Hidden Battle God built to the project standard (25 RP custom race, 25-point buy, '
        '108,000 gp at 12th and 880,000 gp at 20th). Blessings: War and Destruction.',
        [
            ['Before the fight: [[Magic Vestment]] and [[Magic Weapon, Greater|greater magic weapon]] are cast in the morning; they last hours.',
             'Round 1: fervor for [[Divine Favor]] (swift) and move or charge. With [[Quicken Blessing]] (Destruction), Destructive Attacks as a swift action next round.',
             f'Round 2+: full attack with [[Power Attack]] and [[Furious Focus]]. Ask Your GM #{ask["self"]} decides whether War Mind and Destructive Attacks can target you.'],
            ['Open with fervor for [[Divine Power]] (swift): +6 luck and an extra attack at full BAB. Then [[Righteous Might]] if the fight is long.',
             'Aspect of war once a day: BAB 20, DR 10/–, and blessings cost no uses for 1 minute. Use it for the boss fight.'],
        ])


def build(ref):
    g = Guide(
        cls='Warpriest', title='Warpriest',
        tagline='a tome for the armored faithful in MathFinder 1st Edition',
        version='2.5', date='December 2026',
        file_stem='MathFinder 1e Warpriest Guide',
        granted_feats=['Weapon Focus'],   # focus weapon (1st)
        bonus_feat_bab='level',           # bonus combat feats use warpriest level as BAB and fighter level
        classes=['Warpriest'],
        covers=['Every class feature and capstone', 'All 42 blessings, with the deities that grant them', 'Fervor: which spells to cast as a swift action',
                'All 18 archetypes', 'Combat, blessing and channel feats by fighting style', 'Feat plans to 20th', 'Spells 0 to 6th',
                'Twelve Build Paths', 'Sample builds at 12th and 20th', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='warpriest', arch_cls='warpriest', cover_motif='book',
        sample_choices=[('deity', 'Deity'), ('blessings', 'Blessings'), ('focus_weapon', 'Focus weapon')],
        cover_topics='Fervor · Sacred Weapon · Blessings · Spells · Archetypes · Build Paths',
        previous_version='MathFinder 1e Warpriest Guide v2.4.pdf (v2.5 says the reference files now give the favored weapons of the 20 core deities; v2.4 tags the alternate capstones Chronicle of Legends, not ACG; v2.3 gave the Sacred Archer the Dex for Improved Precise Shot at 12th)',
        community_sources=COMMUNITY,
        community_note="Grey community ratings are from N. Jolly's warpriest guide (x/5). Blessings show his ratings for the minor and major powers.",
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features (except how Weapon Focus feeds sacred weapon)', 'Blessings', 'Spells and fervor', 'Archetypes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    blessings.blessings(g, ref, ask, NJOLLY)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    samples(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community="Grey community ratings come from N. Jolly's warpriest guide, \"Piercing the Heavens\", in the reference library.",
                         ideas='Ideas for the paths came from the previous Warpriest guide (v1.3) and the archetype, blessing and feat texts; the rules are from the reference files.')
    return g
