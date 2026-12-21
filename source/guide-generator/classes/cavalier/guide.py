"""Cavalier tome v1.3: assembles the chapters into one Guide. v1.3 adds three Build Paths (thirteen). v1.2 uses EitR's revised Unseat (Powerful Maneuvers, data/eitr.json).
v1.1 fixed the Pistoleer's far challenge wording, the Fell Rider's
replaced features and feat order (Weapon Focus first, for braggart's Dazzling Display), and keeps the banners on the orders pages.

The cavalier is a base class from the Advanced Player's Guide. Its class text, table, favored class options and the Chronicle of Legends
capstones are in builder-ref text/classes.json; the orders are class-option group cavalier-orders (shared with the samurai), the
Chronicle of Legends banners are group cavalier-banners, and the 37 archetypes are in text/archetypes.json.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, orders, mount, options, feats, more, paths, back

# Cavalier-only entry kinds. Class features and capstones link to the Cavalier class entry (db=Cavalier).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'order': ('option', 'cavalier-orders'),
    'banner': ('option', 'cavalier-banners'),
    'mount': ('option', 'companion-druid-companions'),
    'companion-archetype': ('archetype', 'companion'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['edicts'] = g.ask_gm('Order edicts',
        'Breaking an edict costs your order\'s challenge benefit for 24 hours, and what counts as a breach is the GM\'s call. Changing order '
        'takes a full level with no order benefits. Agree what your edicts mean in play before you pick an order.')
    a['indoors'] = g.ask_gm('Mounts in the campaign',
        'A Large horse can\'t follow you through most dungeons, doors and stairs. Ask how much of the campaign is indoors, underground or '
        'aboard ship before you build around the mount; a Small cavalier on a Medium mount fits far more places.')
    a['charge'] = g.ask_gm('Damage multipliers on a charge',
        'Spirited Charge doubles damage on a mounted charge (triple with a lance) and supreme charge does the same at 20th. Which bonuses that '
        'multiplies (challenge damage, Power Attack), and how two multipliers combine, follow the core rules on multiplying damage; agree them '
        'with your GM before you rely on the numbers.')
    a['mount_slots'] = g.ask_gm('Item slots and spells for a mount',
        'Which magic item slots a mount can use, and whether spells that target an animal companion also work on it, are GM calls at many tables.')
    a['races'] = g.ask_gm('Uncommon races',
        'Races from bestiaries, regional books or campaign guides need your GM\'s approval at many tables.')
    a['regional'] = g.ask_gm('Regional and setting-bound options',
        'Many orders and archetypes come from MathFinder World regional books (Hidden Desert Satrapy, the Hidden Order Knights, the Hidden Maiden Guard, the Hidden Scarred Desert Desert, '
        'the Hidden Underworld). They may need a background reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership and followers',
        'Leadership (from The Boss capstone, the daring general\'s aides-de-camp and the esquire\'s aide) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Combat Expertise and Weapon Finesse; feats that name a removed feat need a ruling.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is '
        'part of it.')
    a['beast'] = g.ask_gm('Beast rider mounts at 4th',
        'The beast rider lists big mounts (tiger, arsinoitherium, triceratops and others) from 4th, but their companion entries stay Medium '
        'until 7th-level advancement, and a Medium rider needs a Large or Huge mount. This tome rides a horse until 7th; agree with your GM '
        'whether a 4th-level pick is Large at once.')
    return a


def build(ref):
    g = Guide(
        cls='Cavalier', title='Cavalier',
        tagline='a tome for the knight, the lancer and the battlefield leader in MathFinder 1st Edition',
        version='1.5', date='December 2026',
        file_stem='MathFinder 1e Cavalier Guide',
        classes=['Cavalier'],
        covers=['Every class feature and capstone', 'Challenge, tactician and banner', 'Every cavalier order, rated',
                'The mount list, rated, and companion archetypes', 'All 37 archetypes', 'Feats by role, teamwork feats included',
                'Feat plans to 20th', 'Multiclassing and prestige classes', 'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)',
                'Gambit house rules'],
        arch_cls='cavalier', cover_motif='sword', has_samples=False,
        cover_topics='Challenge · Orders · Mount · Teamwork · Archetypes · Build Paths',
        previous_version='MathFinder 1e Cavalier Guide v1.4.pdf (v1.5 fixes the Replaces entries of four archetypes (Hidden Desert Satrapy Horselord, Hidden Scarred Desert Drifter, Charger, Saurian Champion) and the Saurian Champion\'s titanic challenge; v1.4 makes the Beast Knight\'s bonus feats combat feats; v1.3 adds three Build Paths, for thirteen in all: the Field Marshal, the Beast Knight '
                         'and the Monster Pike; v1.2 used EitR\'s revised Unseat; v1.1 fixed the Pistoleer and the Fell Rider)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Orders', 'The mount', 'Archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    orders.orders(g, ask)
    mount.mount(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community cavalier guide.',
                         ideas='Ideas for the paths came from the order, archetype and prestige class texts; the rules are from the reference files.')
    return g
