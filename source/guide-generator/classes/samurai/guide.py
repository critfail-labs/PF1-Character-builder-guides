"""Samurai tome v1.2: assembles the chapters into one Guide. v1.2: five more Build Paths (thirteen). v1.1: order of the songbird 8th/15th abilities, Warrior Poet 13th-level feat.
v1.0 was the first samurai guide.

The samurai is the cavalier's alternate class from Ultimate Combat. Its class text, table and the Chronicle of Legends capstones are in
builder-ref text/classes.json (index 165); its own orders (warrior, ronin) are in class-option group cavalier-orders with the cavalier's,
and its 7 archetypes are in text/archetypes.json.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from classes.cavalier.guide import LOOKUP  # same entry kinds: feature, capstone, order, mount, companion-archetype
from . import front, orders, options, feats, more, paths, back


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['edicts'] = g.ask_gm('Order edicts and cavalier orders',
        'Breaking an edict costs your order\'s challenge benefit for 24 hours, and what counts as a breach is the GM\'s call. The class text '
        'calls samurai in cavalier orders rare, so agree with your GM before you take one. Ronin write their own edicts, subject to approval.')
    a['indoors'] = g.ask_gm('Mounts in the campaign',
        'A Large horse can\'t follow you through most dungeons, doors and stairs. Ask how much of the campaign is indoors before you build '
        'around the mount; most samurai paths here fight on foot.')
    a['defeat'] = g.ask_gm('What counts as defeating your challenge target',
        'You regain a use of resolve when you defeat your challenge target. The class text says this is usually dropping it to 0 hit points or '
        'fewer, but the GM might count a foe that surrenders or flees. Agree on it, since resolve is your lifeline.')
    a['races'] = g.ask_gm('Uncommon races',
        'Races from bestiaries, regional books or campaign guides need your GM\'s approval at many tables.')
    a['regional'] = g.ask_gm('Hidden Far East and setting-bound options',
        'Most samurai archetypes come from Hidden Far East books (Hidden Elf Isle, Lung Wa, Hidden Island Empire). Outside a Hidden Far East campaign they may need a background '
        'reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership and followers',
        'Leadership (from The Boss capstone) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Combat Expertise, Weapon Finesse and more; feats and class features that name a removed feat need a ruling.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is '
        'part of it.')
    a['cavalier_text'] = g.ask_gm('Rules that name the cavalier',
        'The samurai is the cavalier\'s alternate class, but some items and prestige classes name only the cavalier (the valiant weapon '
        'property, the battle herald\'s banner). Agree with your GM whether they work for a samurai\'s challenge and banner.')
    a['bow'] = g.ask_gm('Weapon expertise and the composite longbow',
        'Weapon expertise lists the longbow. The reference files don\'t say whether that covers a composite longbow, the bow an archer '
        'wants for Strength to damage. Agree with your GM before you build an archer.')
    return a


def build(ref):
    g = Guide(
        cls='Samurai', title='Samurai',
        tagline='a tome for the sworn blade, the ronin and the sword saint in MathFinder 1st Edition',
        version='1.4', date='December 2026',
        file_stem='MathFinder 1e Samurai Guide',
        classes=['Samurai'],
        covers=['Every class feature and capstone', 'Challenge and resolve', 'The order of the warrior, ronin and the cavalier orders',
                'The mount', 'All 7 archetypes', 'Feats by role', 'Feat plans to 20th', 'Multiclassing and prestige classes',
                'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='samurai', cover_motif='sword', has_samples=False,
        cover_topics='Challenge · Resolve · Orders · Weapon Expertise · Archetypes · Build Paths',
        previous_version='MathFinder 1e Samurai Guide v1.3.pdf (v1.4 adds the 6th-, 12th- and 18th-level bonus feats to what the Sovereign Blade replaces and notes that the Ward Speaker changes honorable stand; v1.3 makes the Mounted Lancer\'s bonus feats combat feats and fills its 19th-level feat; v1.2 adds five Build Paths, for thirteen in all; v1.1 added the order of the songbird\'s 8th- and 15th-level abilities and fills the Warrior Poet\'s 13th-level feat)',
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
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community samurai guide.',
                         ideas='Ideas for the paths came from the order, archetype and prestige class texts; the rules are from the reference files.')
    return g
