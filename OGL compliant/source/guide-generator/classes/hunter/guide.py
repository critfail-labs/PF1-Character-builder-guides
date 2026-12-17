"""Hunter tome v1.0: assembles the chapters into one Guide. The first hunter guide.

The hunter's class text, tables, favored class options and the Chronicle of Legends capstones are in builder-ref text/classes.json
(index 22; the reference files hold no hunter FAQ). Animal foci are class-option group hunter-animal-focus; companions are
companion-druid-companions (a hunter's effective druid level is their hunter level, so the druid's ratings apply unchanged and are shared
through classes/common/companion_rows.py); the 21 archetypes are in text/archetypes.json. The hunter list is spell class 'hunter'.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, focus, options, feats, spells, more, paths, back

# Hunter-only entry kinds. Class features and capstones link to the Hunter class entry (db=Hunter).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'focus': ('option', 'hunter-animal-focus'),
    'trap': ('option', 'ranger-traps'),   # the Patient Ambusher's ranger traps
    'companion': ('option', 'companion-druid-companions'),
    'companion-archetype': ('archetype', 'companion'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['teamwork'] = g.ask_gm('Teamwork feats with only your companion',
        'Hunter tactics gives your teamwork feats to your companion, so the two of you meet "an ally who also has this feat" with no one else '
        'taking them. Some feats name an ally who is adjacent, flanking or charging: check that the companion\'s position counts at your table, '
        'and whether a feat that needs both of you to act (Coordinated Charge) uses the companion\'s immediate action.')
    a['ap'] = g.ask_gm('Companions from Adventure Paths and regional books',
        'Several strong companions (marax, warcat of Rull, yolubilis heron, griffon) come from Adventure Paths, regional books or Hidden Middle Sea '
        'Combat. Many tables allow only the Bestiary and Ultimate Wilderness lists.')
    a['slots'] = g.ask_gm('Magic items on a companion',
        'Animals can wear some items in some slots. Which slots a quadruped, a bird or a snake has, and whether barding counts as armor for '
        'it, are table rulings. Agree them before you buy the companion an amulet of mighty fists or a collar.')
    a['races'] = g.ask_gm('Uncommon races',
        'Catfolk, kitsune, vanara, strix, tengu, fetchling and other races from bestiaries, regional books or campaign guides need your GM\'s '
        'approval at many tables.')
    a['regional'] = g.ask_gm('Setting-bound archetypes',
        'Several archetypes need a place or a campaign (Uprooter scout fights demons in the Hidden Demon Rift, scarab stalker serves in Hidden Pharaoh Land, '
        'pelagic and aquatic hunters need the sea, the flood flourisher needs swamps). Check that the campaign will use them.')
    a['deity'] = g.ask_gm('Deities and the divine hunter',
        'A divine hunter takes a domain from their deity, and their alignment must be within one step of the deity\'s. The reference files give the '
        'alignment and domains of the 20 core deities (Planar Adventures stat blocks); for any other deity, agree them with your GM.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse and merges several feats. Pack Flanking names Combat '
        'Expertise, and the companion feat list loses Power Attack. Agree replacements before you build.')
    return a


def build(ref):
    g = Guide(
        cls='Hunter', title='Hunter',
        tagline='a tome for the beast-bonded warrior and the wild shapechanger in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Hunter Guide',
        classes=['Hunter'],
        covers=['Every class feature and capstone', 'All 12 animal foci', 'Animal companions and companion archetypes',
                'All 21 archetypes', 'Teamwork feats and feats by role; feat plans to 20th', 'Hunter spells 0 to 6th',
                'Multiclassing and prestige classes', 'Twelve Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='hunter', arch_cls='hunter', cover_motif='leaf', has_samples=False,
        cover_topics='Animal Focus · Companions · Teamwork Feats · Archetypes · Spells · Build Paths',
        previous_version='MathFinder 1e Hunter Guide v1.2.pdf (v1.3: the reference files do list the core deities\' domains (Ask Your GM item and Celestial Warden path), and the Celestial Warden gains its first domain spell at 3rd, not 1st)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Animal foci', 'Archetypes', 'Spells', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    focus.animal_focus(g, ask)
    focus.companions(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community hunter guide.',
                         ideas='Ideas for the paths came from the class, animal focus, archetype, companion and prestige class texts; the rules are from the reference files.')
    return g
