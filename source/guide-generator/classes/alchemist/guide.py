"""Alchemist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier alchemist guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, discoveries, options, feats, spells, more, paths, back

# Alchemist-only entry kinds. Class features and capstones link to the Alchemist class entry (db=Alchemist).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'discovery': ('option', 'alchemist-discoveries'),
    'anointing': ('option', 'alchemist-annointings'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and race-locked discoveries',
        'Ratfolk, catfolk, kobolds, goblins, grippli, wyrwoods and other bestiary or regional races need GM approval at many tables, and so do the '
        'options locked to them (rocket bomb for goblins, void bomb for drow, the bogborn alchemist).')
    a['grand'] = g.ask_gm('Which discoveries are grand discoveries',
        'The grand discovery list is not in the reference files. Other texts name eternal youth, true mutagen and poison touch; this tome also treats '
        'awakened intellect, fast healing and philosopher\'s stone as grand. Confirm the list.')
    a['knack'] = g.ask_gm('Caster-level traits and alchemists',
        'An official FAQ says an alchemist is not a spellcaster for crafting magic items other than potions. Whether traits and items that raise "caster '
        'level" for a class (Magical Knack, for example) work on extracts is not stated. Agree it before you take one.')
    a['regional'] = g.ask_gm('Regional, organization and Adventure Path options',
        'Archetypes tied to a place, faith or organization (the crimson chymist of the Hidden Mantis Order, the Hidden Name 181 researcher, the sacrament alchemist, the '
        'Hidden Poisoners Guild poisoner prestige class) and options from Adventure Path books may need a background reason or GM approval.')
    a['prestige'] = g.ask_gm('Prestige classes that add "arcane spellcasting"',
        'Extracts are not arcane spells, so whether Hidden Elixir Land alchemist or Brewkeeper levels advance extracts is a GM call.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['summons'] = g.ask_gm('Bottled allies, homunculi and mounts',
        'Summoned specimens, a homunculus, a construct mount or a familiar each take a turn, which slows play. Agree a practical limit.')
    a['eitr'] = g.ask_gm('Throw Anything and bombs under The Elephant in the Room',
        'EitR folds Throw Anything into Catch Off-Guard, and bombs belong to no weapon group. Agree both swaps before you build.')
    a['anoint'] = g.ask_gm('Anointings: how to gain them and how long they last',
        'The reference files give the four Arcane Anthology anointings only as effects (with an 8th-level minimum for essence booster). How an alchemist '
        'gains one, whether it costs a discovery, and how long an anointing lasts are not in the files. Agree it with your GM before you plan on one.')
    a['evil'] = g.ask_gm('Evil and unsettling options',
        'The blood alchemist only works if evil, and change alignment, sleeper agent, the reanimator and the vivisectionist\'s surgery are grim. Check '
        'that the campaign welcomes them.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('alchemist'))
    n_disc = len(ref.options('alchemist-discoveries'))
    g = Guide(
        cls='Alchemist', title='Alchemist',
        tagline='a tome for the bomber, mutagen brute and extract-drinking support in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Alchemist Guide v1.1.pdf (v1.2 fixes the mutagen stacking note: an alchemical mutagen bonus does stack with an enhancement bonus from bull\'s strength or cat\'s grace; v1.1 fixed the capstone sources (Chronicle of Legends) and shortened Ask Your GM items)',
        file_stem='MathFinder 1e Alchemist Guide',
        classes=['Alchemist'],
        covers=['Every class feature and capstone', 'Bombs, mutagens and extracts explained', f'All {n_disc} discoveries and the 4 anointings',
                f'All {n_arch} archetypes', 'Extracts 1st to 6th', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='alchemist', arch_cls='alchemist', cover_motif='book', has_samples=False,
        cover_topics='Bombs · Mutagens · Extracts · Discoveries · Archetypes · Build Paths',
        community_sources=[],
        granted_feats=['Throw Anything', 'Brew Potion'],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Discoveries and anointings', 'Archetypes', 'Extracts', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    discoveries.engine(g, ask)
    discoveries.discoveries(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community alchemist guide.',
                         ideas='Ideas for the paths came from the discovery, archetype and prestige class texts; the rules are from the reference files.')
    return g
