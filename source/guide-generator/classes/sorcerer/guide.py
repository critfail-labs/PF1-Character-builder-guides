"""Sorcerer tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier sorcerer guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, bloodlines, options, spells, feats, more, paths, back

# Sorcerer-only entry kinds. Class features and capstones link to the Sorcerer class entry (db=Sorcerer).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'bloodline': ('option', 'sorcerer-bloodlines'),
    'wildblooded': ('option', 'sorcerer-wildblooded'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Kitsune, gillmen, nagaji and other uncommon races, and options locked to them (the Nine-Tailed Heir, the Wayang Spellhunter trait), '
        'need your GM\'s approval at many tables.')
    a['stack'] = g.ask_gm('Stacking two "+1 damage per die" arcanas',
        'A crossblooded Orc and Draconic sorcerer has two arcanas that each add +1 damage per die. The reference files have no official ruling on whether '
        'they stack. Many tables allow it (they come from different sources); agree before you build the Crossblooded Blaster.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a bloodline feat list) is banned or limited at many tables. Ask first.')
    a['pfs'] = g.ask_gm('MathFinder Society-only options',
        'The Seeker archetype comes from the MathFinder Society Field Guide. Home games usually allow it, but ask.')
    a['obedience'] = g.ask_gm('Deific Obedience and the Evangelist',
        'The Evangelist needs Deific Obedience, a daily ritual, and a deity with obedience and boon entries. Check your deity before you plan around it.')
    a['undead'] = g.ask_gm('How many undead',
        'Animate dead and Undead Master can build a large band, which slows play. Agree a practical limit, and whether evil spells fit the campaign.')
    return a


def build(ref):
    g = Guide(
        cls='Sorcerer', title='Sorcerer',
        tagline='a tome for the born caster, blaster and bloodline champion in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        file_stem='MathFinder 1e Sorcerer Guide',
        classes=['Sorcerer'],
        covers=['Every class feature and the Chronicle of Legends capstones', 'All 51 bloodlines and 24 wildblooded mutations, with crossblooded pairings',
                'All 13 archetypes', 'Spells 0 to 9th, with advice on spells known', 'Feats by role and feat plans to 20th',
                'Multiclassing and prestige classes, from the Dragon Disciple to the Mystic Theurge', 'Twelve Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='sorcerer', arch_cls='sorcerer', cover_motif='book', has_samples=False,
        cover_topics='Bloodlines · Spells Known · Metamagic · Archetypes · Dragon Disciple · Build Paths',
        previous_version="MathFinder 1e Sorcerer Guide v1.1.pdf (v1.2 drops a spell-swap level limit the sorcerer doesn't have, tags the alternate capstones Chronicle of Legends and corrects the Orc and Solar bloodline power levels; v1.1 fixed Hold Person a level early in three paths, the Arcane Trickster's caster level and the Dragon Disciple scores)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Bloodlines and wildblooded mutations', 'Spells', 'Archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    bloodlines.bloodlines(g, ref, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community sorcerer guide.',
                         ideas='Ideas for the paths came from the bloodline, archetype and prestige class texts; the rules are from the reference files.')
    return g
