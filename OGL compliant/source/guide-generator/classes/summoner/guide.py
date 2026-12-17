"""Summoner tome v1.0 (Unchained and Core summoner, and the eidolon, in one tome): assembles the chapters into one Guide.
New in this release (there was no earlier summoner guide). The Gambit uses MathFinder Unchained (R0004), so the Unchained summoner and
its eidolon are the default wherever the two versions differ; the Core (Advanced Player's Guide) summoner is covered beside it.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, eidolon, evolutions, options, feats, spells, more, paths, back

CORE_EVO, UNCH_EVO = 'eidolon-summoner-evolutions', 'eidolon-unchained-summoner-ucevolutions'


def _first(ref, group, names):
    for n in names:
        h = ref.find('option', n, group=group)
        if h:
            return h
    return None


def find_uevo(ref, name):
    """An Unchained evolution: stored as "Name (Ex) (Unchained)", "Flight (Ex or Su) (Unchained)" or a plain name (Horror Realms)."""
    return _first(ref, UNCH_EVO, [name + ' (Unchained)', name + ' (Ex or Su) (Unchained)', name, name + ' (Ex)', name + ' (Su)'])


def find_evo(ref, name):
    """A Core (APG and later) evolution: stored as "Name (Ex)", "Name (Su)", "Name (Sp)" or "Flight (Ex or Su)"."""
    return _first(ref, CORE_EVO, [name, name + ' (Ex or Su)'])


def find_uform(ref, name):
    return _first(ref, 'eidolon-unchained-base-forms', [name + ' (Unchained)', name])


# Summoner-only entry kinds. Class features and capstones link to the class entry named in each row's db=.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'eidolon-feature': ('class', None),
    'uevolution': find_uevo,
    'evolution': find_evo,
    'form': ('option', 'eidolon-base-forms'),
    'uform': find_uform,
    'subtype': ('option', 'eidolon-unchained-subtypes'),
    'uarchetype': ('archetype', 'summoner-unchained'),
    'efeat': ('feat', None),
    'cspell': ('spell', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm('Hit points',
        'RAW hit points are rolled, for you and for the eidolon (d10 Hit Dice). The Gambit HOUSE RULE takes the average rounded up after 1st. '
        'Confirm which your table uses, and whether it applies to the eidolon too.')
    a['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['unchained'] = g.ask_gm('Core or Unchained summoner',
        'This tome assumes the Unchained summoner, which MathFinder Unchained offers as a replacement for the Advanced Player\'s Guide class (the '
        'Gambit uses Unchained, R0004). An Unchained eidolon takes evolutions from the Unchained list and needs a subtype. Whether an Unchained '
        'eidolon may take evolutions printed only on the Core list (basic magic, celestial appearance, undead appearance, shadow form and others) '
        'is not spelled out in the reference files. Confirm it.')
    a['fcb'] = g.ask_gm('Favored class bonuses for the Unchained summoner',
        'The reference files list the race favored class bonuses under the Core summoner; the Unchained entry lists only the kitsune one. Most '
        'tables let an Unchained summoner use the Core options, but a +1/4 evolution point is worth far more on the small Unchained pool. '
        'Confirm it before you count on one.')
    a['archetypes'] = g.ask_gm('Core archetypes on the Unchained summoner',
        'Most summoner archetypes were printed for the Core class. The god caller says any summoner may take it, and the leshy caller, morphic '
        'savant, unwavering conduit and twinned summoner give Unchained instructions. Every other Core archetype (synthesist, master summoner, '
        'broodmaster, evolutionist and the rest) needs a ruling for the Unchained class.')
    a['costs'] = g.ask_gm('Evolution point costs',
        'The reference files print an evolution\'s point cost only where another rule names it (the wild caller list, the feats that copy '
        '1-point evolutions, a few subtype texts). This tome gives a cost only where the reference files state it. For the rest, use the cost '
        'in the evolution\'s heading in the book or on its Archives of Nethys page, and settle any doubt with your GM before you spend points.')
    a['hordes'] = g.ask_gm('Many creatures in one turn',
        'The master summoner and broodmaster texts warn that they can put five, ten or more creatures on the table and slow play, and recommend '
        'them for experienced players only. Agree how you will run them quickly (premade stat cards, another player running some) before you '
        'pick one. The same goes for any summoner who summons every fight.')
    a['synthesist'] = g.ask_gm('The synthesist',
        'The synthesist is a Core archetype with ten official FAQ answers. Many tables ban or limit it, and it was not reprinted for Unchained. '
        'Ask before you build one, and agree whether it works with the Unchained summoner.')
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Races outside the Core Rulebook (vanara, gathlain, aasimar, kitsune, nagaji and others) need GM approval at many tables, and so do '
        'archetypes written for a race (the blood god disciple text names half-orcs and the Advanced Race Guide wild caller names half-elves; '
        'the shadow caller and shaitan binder are printed in race sections of the Advanced Race Guide).')
    a['regional'] = g.ask_gm('Regional and organization options',
        'Archetypes, traits and prestige classes tied to a place or order (the devil binder for Hidden Order Knights, the god caller from Hidden Lost Kingdom, the '
        'Genie-Caller and Demonbane Summoner traits) may need a background reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['eidolon_gear'] = g.ask_gm('Gear on an eidolon',
        'An eidolon can\'t wear armor, shares magic item slots with you (your item wins a conflict), and needs the right limbs to use an item. '
        'Whether force effects such as bracers of armor or mage armor count as "armor" for an eidolon, and which slots a quadruped or serpent '
        'can use, is a GM call. Settle it before you buy.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and eidolon feats',
        'EitR removes Power Attack (Risky Strike is a free option), Weapon Finesse and Improved Grapple, and merges Dodge and Mobility. Eidolons '
        'and synthesists that took those feats need a ruling on what replaces them. A sensible default is the EitR swap table: Power Attack to '
        'Powerful Maneuvers, Improved Grapple to Greater Grapple, Weapon Finesse to Agile Combatant.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some traits were first printed for D&D 3.5 and later reprinted (marked [3.5e-era, reprinted]), such as Magical Lineage, Reactionary and '
        'Focused Mind. Confirm your GM allows them.')
    a['third'] = g.ask_gm('Horror Realms and Plane-Hopper\'s Handbook subtypes',
        'The aberrant, aeon, astral, radiant, storykin and void subtypes and the psychic magic evolutions come from later official books. They are '
        'official, but some texts lean on other books (Occult Adventures psychic magic, Bestiary universal abilities). Check that your table has them.')
    return a


def build(ref):
    n_core = len(ref.archetypes('summoner'))
    n_unch = len(ref.archetypes('summoner-unchained'))
    n_sub = len(ref.options('eidolon-unchained-subtypes'))
    n_uevo = len(ref.options('eidolon-unchained-summoner-ucevolutions'))
    n_evo = len(ref.options('eidolon-summoner-evolutions'))
    g = Guide(
        cls='Summoner', title='Summoner',
        tagline='a tome for the summoner and his eidolon, Unchained and Core, in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        previous_version='MathFinder 1e Summoner Guide v1.0.pdf (v1.1 gives the ability increase evolution its extra use per 6 summoner levels and moves an orphaned spell-level heading)',
        file_stem='MathFinder 1e Summoner Guide',
        classes=['Summoner (Unchained)', 'Summoner'],
        covers=['Unchained and Core summoner, side by side', 'Every class feature and capstone',
                f'The eidolon in full: base statistics, every base form and all {n_sub} Unchained subtypes',
                f'All {n_uevo} Unchained and {n_evo} Core evolutions, rated',
                f'All {n_core} Core and {n_unch} Unchained archetype records', 'Summoner spells 0 to 6th, rated by level, with the Core list\'s differences',
                'Feats for you and for your eidolon, with feat plans to 20th', 'Multiclassing and prestige classes',
                'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='summoner (unchained)', arch_cls='summoner', cover_motif='book', has_samples=False,
        cover_topics='Eidolon · Evolutions · Subtypes · Summon Monster · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Eidolon base forms, subtypes and evolutions', 'Archetypes', 'Spells',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g, ask)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    eidolon.eidolon(g, ref, ask)
    evolutions.evolutions(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.summoning(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community summoner guide.',
                         ideas='Ideas for the paths came from the subtype, evolution, archetype, spell and feat texts; the rules are from the reference files.')
    return g
