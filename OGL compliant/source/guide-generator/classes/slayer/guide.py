"""Slayer tome v1.0: assembles the chapters into one Guide. The first slayer guide.

The slayer's class text, table, favored class options and the Chronicle of Legends capstones are in builder-ref text/classes.json
(core class index 169, dump in /tmp/sla/class.txt). Slayer talents are class-option group slayer-talents; the rogue talents a slayer may
take (through the Rogue Talent and Rogue and Ninja Advanced Talents slayer talents) are rated from rogue-talents (evasion is printed with
the ninja tricks); ranger combat styles are ranger-combat-styles. The 26 archetypes are in text/archetypes.json. A slayer has no spells.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, talents, options, feats, more, paths, back

ROGUE_GROUPS = ('rogue-talents', 'ninja-tricks', 'rogue-unchained-talents')


def find_rogue_talent(ref, name):
    """A rogue talent or ninja master trick a slayer can take: the Core rogue list first (the slayer text names Core and APG talents),
    then ninja tricks (evasion from Ultimate Combat), then the Unchained list."""
    for grp in ROGUE_GROUPS:
        h = ref.find('option', name, group=grp)
        if h:
            return h
    return None


# Slayer-only entry kinds. Class features and capstones link to the Slayer class entry (db=Slayer).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'talent': ('option', 'slayer-talents'),
    'rtalent': find_rogue_talent,
    'style': ('option', 'ranger-combat-styles'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['style'] = g.ask_gm('How the ranger combat style talent reads',
        'The talent gives one combat feat from the first list of a ranger combat style, with no prerequisites; you may take it again at 6th '
        'and at 10th to open the style\'s later lists. This tome reads it as one feat per pick and three picks at most (2nd or later, 6th or '
        'later, 10th or later). Some tables also let later picks take a feat from the first list. Agree the reading before you plan a style.')
    a['advanced'] = g.ask_gm('Which Chronicle of Legends talents are advanced',
        'Armored marauder, armored swiftness, marksman\'s shot, reaping stalker and swallow reversal come from Chronicle of Legends, and the '
        'reference text does not say whether they are slayer talents or advanced talents (taken from 10th). This tome takes marksman\'s shot '
        'and swallow reversal at 10th or later, but the Iron Warden path takes armored marauder at 2nd. Confirm before you plan on it.')
    a['evil'] = g.ask_gm('Evil slayers',
        'The assassin prestige class, the bloody jake and the Hidden Wanderer Gangs executioner must be evil. Many tables bar evil characters or need the '
        'party to agree. The assassin also demands a killing done only to qualify.')
    a['races'] = g.ask_gm('Uncommon races',
        'Catfolk, tengu, kitsune, strix, nagaji, wayang, fetchling, samsaran and other races from bestiaries, regional books or campaign guides '
        'need your GM\'s approval at many tables.')
    a['regional'] = g.ask_gm('Setting-bound archetypes',
        'Several archetypes need a place or a campaign: the dune rider (warm deserts), spire diver (the sea), pureblade (aberrations), '
        'covenbane (hags and covens), family hunter (one bloodline) and the Hidden Wanderer Gangs executioner (a crime family). Check the campaign will use them.')
    a['deity'] = g.ask_gm('Deities and the deliverer',
        'The deliverer gains proficiency with their deity\'s favored weapon and serves that deity\'s code. The reference files do not list '
        'favored weapons, alignments or codes: agree them with your GM.')
    a['rogue'] = g.ask_gm('Rogue talents and feats that name a rogue',
        'The Rogue Talent slayer talent lets you take the listed rogue talents, using slayer level as rogue level. Whether feats that need the '
        '"rogue talent class feature" (Extra Rogue Talent) or rogue levels work for a slayer is not spelled out. Extra Slayer Talent is the '
        'safe feat.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats and talents under The Elephant in the Room',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise, Weapon Finesse, Improved Feint, Improved Trip and Mobility, and changes '
        'the ranger archery and two-weapon style lists. Talents that grant a removed feat (finesse rogue, unbalancing trick, sticks and stones) '
        'and feats that name one (Fencing Grace, Furious Focus, Greater Feint) need an agreed replacement before you build.')
    return a


def build(ref):
    g = Guide(
        cls='Slayer', title='Slayer',
        tagline='a tome for the hunter who studies the target and ends the chase in MathFinder 1st Edition',
        version='1.0', date='December 2026',
        file_stem='MathFinder 1e Slayer Guide',
        classes=['Slayer'],
        covers=['Every class feature and capstone', 'Studied target and sneak attack', 'All slayer talents, rated',
                'The rogue talents and ranger combat styles a slayer can take', 'All 26 archetypes', 'Feats by role; feat plans to 20th',
                'Multiclassing and prestige classes', 'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='slayer', cover_motif='sword', has_samples=False,
        cover_topics='Studied Target · Sneak Attack · Talents · Combat Styles · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Studied target and sneak attack', 'Most slayer talents', 'Archetypes',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.sneak_attack(g, ask)
    talents.talents(g, ask)
    talents.rogue_talents(g, ask)
    talents.styles(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings.',
                         ideas='Ideas for the paths came from the class, talent, archetype, combat style and prestige class texts; the rules '
                               'are from the reference files.')
    return g
