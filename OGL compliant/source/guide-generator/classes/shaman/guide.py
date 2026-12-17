"""Shaman tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier shaman guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, spirits, hexes, animal, options, feats, spells, more, paths, back

# Shaman-only entry kinds. Class features and capstones link to the Shaman class entry (db=Shaman).
# 'hex' stays the shared witch-hex lookup (for the Witch Hex picks); shaman hexes have their own kind.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'spirit': ('option', 'shaman-spirits'),
    'spirit-hex': ('option', 'shaman-spirits'),
    'shaman-hex': ('option', 'shaman-hexes'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm('Hit points',
        'RAW hit points are rolled; many tables use the average (the Gambit rounds up after 1st). Confirm which your table uses.')
    a['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Aasimars, oreads, catfolk, grippli, vine leshies and other uncommon races, and options locked to them (the Serendipity Shaman needs a racial '
        '"luck" trait), need your GM\'s approval at many tables.')
    a['witchhex'] = g.ask_gm('Witch hexes through the Witch Hex hex',
        'The Witch Hex shaman hex takes any witch hex except major and grand hexes and those that share a name with a shaman hex. The reference files '
        'don\'t mark which witch hexes are major or grand, so confirm each pick in [[ch:hexes]] against its source before you plan around it.')
    a['runestone'] = g.ask_gm('Spirit magic and spontaneous-caster items',
        'Spirit magic is cast spontaneously by a prepared caster. Whether a runestone of power or a pearl of power works on spirit magic slots is not '
        'settled in the reference files.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['deity'] = g.ask_gm('Deities and obedience',
        'The Evangelist, Exalted and Divine Scion need a deity; the reference files list no deity weapons, alignments or portfolios.')
    a['dark'] = g.ask_gm('The Dark Tapestry spirit for a player',
        'Its own text calls it best for NPC villains, and its greater ability can drop your Int and Cha to 8 for five weeks.')
    a['companion'] = g.ask_gm('A spirit animal that becomes an animal companion',
        'The Nature and Mammoth spirits\' true abilities turn the spirit animal into an animal companion at 16th. Agree how familiar and companion '
        'abilities combine (share spells, touch spells, tricks).')
    a['pfs'] = g.ask_gm('Organization-bound archetypes',
        'The Name-Keeper is bound to the MathFinder Society\'s Wall of Names and the True Silvered Throne to the Esoteric Order of the Palatine Eye. Both '
        'need a campaign where that membership makes sense.')
    a['undead'] = g.ask_gm('How many undead',
        'Animate dead from the Bones spirit and Command Undead can build a large band, which slows play. Agree a practical limit, and whether evil spells '
        'fit the campaign.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('shaman'))
    g = Guide(
        cls='Shaman', title='Shaman',
        tagline='a tome for the spirit-bound caster, hexer and healer in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Shaman Guide',
        classes=['Shaman'],
        covers=['Every class feature and the Chronicle of Legends capstones',
                'All 17 spirits: spirit magic, hexes, spirit animal, spirit abilities and manifestations',
                'Wandering spirit and wandering hex picks', 'All 17 general shaman hexes, and the best witch hexes for Witch Hex',
                'The spirit animal: familiars, improved familiars and familiar archetypes', f'All {n_arch} archetypes',
                'Spells 0 to 9th', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='shaman', arch_cls='shaman', cover_motif='leaf', has_samples=False,
        cover_topics='Spirits · Hexes · Spirit Animal · Spells · Archetypes · Build Paths',
        previous_version="MathFinder 1e Shaman Guide v1.2.pdf (v1.3 says Owl's Wisdom gives no extra bonus spells; v1.2 lists all seven shaman hexes a Witch Hex pick can't copy, adding charm and tongues; v1.1 credited the Chronicle of Legends capstones to that book)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Spirits, spirit abilities and manifestations', 'Hexes (except the few that grant removed feats)',
                            'The spirit animal and familiar archetypes', 'Spells', 'Archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    spirits.spirits(g, ask)
    hexes.hexes(g, ask)
    animal.spirit_animal(g, ask, ref)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community shaman guide.',
                         ideas='Ideas for the paths came from the spirit, hex, archetype and prestige class texts; the rules are from the reference files.')
    return g
