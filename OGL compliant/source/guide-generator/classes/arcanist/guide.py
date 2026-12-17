"""Arcanist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier arcanist guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, exploits, options, feats, spells, more, paths, back
from .exploits import find_exploit, find_arcana

# Arcanist-only entry kinds. Class features and capstones link to the Arcanist class entry (db=Arcanist).
# Exploits are stored in builder-ref as "Name (Su)", "Name (Ex)" or "Name (Sp)"; find_exploit tries the plain name, then each suffix.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'exploit': find_exploit,
    'arcana': find_arcana,
    'school': ('option', 'wizard-schools'),
    'bloodline': ('option', 'sorcerer-bloodlines'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races',
        'Ratfolk, wyrwoods, vanaras, tieflings, samsarans and other races outside the Core Rulebook need GM approval at many tables.')
    a['regional'] = g.ask_gm('Regional and organization options',
        'The Hidden Jungle Academy Initiate, Harrowed Society Student and Twilight Sage, the Hidden University City, Hidden Shadow Nation and First-World exploits, the Outer '
        'Rifts exploits and Eye of the Hidden Arcane Lord are tied to a place or group. Some tables ask for a background reason.')
    a['items'] = g.ask_gm('Items written for wizards or spontaneous casters',
        'An arcanist prepares spells but casts them without losing them. A pearl of power recalls a spell "prepared and then cast", a runestone '
        'of power and a ring of spell knowledge are for spontaneous casters, and a blessed book names wizards. Agree which work for you.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['blade'] = g.ask_gm('The blade adept\'s black blade',
        'A black blade has its own ego and a mission chosen by the GM, and it can try to take control of you. Agree how often the GM will use '
        'that before you build around it.')
    a['mastery'] = g.ask_gm('Spell Mastery and Expanded Arcana',
        'Spell Mastery needs 1st-level wizard (official calls allowing it for other book casters a reasonable house rule; only the Hidden Jungle Academy '
        'Initiate gets it by the rules). Expanded Arcana needs a class with a limited list of spells known. Agree whether an arcanist qualifies.')
    a['primal'] = g.ask_gm('Primal magic events',
        'Primal magic exploits use primal magic events and the Sample Primal Magic Events table (Hidden Middle Sea Magic), which are not in the reference '
        'files. They need a campaign that uses primal magic and the table itself.')
    a['corruption'] = g.ask_gm('Exploits of the Outer Rifts',
        'Draining your reservoir to 0 with one of these exploits gives a 24-hour corruption stain that the GM picks. Agree what stains look '
        'like at your table before you take one.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('arcanist'))
    n_exp = len([r for r in ref.options('arcanist-exploits') if r['n'] not in exploits.HEADINGS])
    g = Guide(
        cls='Arcanist', title='Arcanist',
        tagline='a tome for the reservoir-fuelled arcane scholar in MathFinder 1st Edition',
        version='1.0', date='December 2026',
        file_stem='MathFinder 1e Arcanist Guide',
        classes=['Arcanist'],
        covers=['Every class feature, the arcane reservoir explained, and the Chronicle of Legends capstones',
                f'All {n_exp} arcanist exploits and greater exploits', f'All {n_arch} archetypes, with what each one replaces',
                'Sorcerer/wizard spells 0 to 9th, rated for an arcanist', 'Feats by role and feat plans to 20th',
                'Multiclassing and prestige classes', 'Fourteen Build Paths, from the potent controller to the blade adept',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='arcanist', arch_cls='arcanist', has_samples=False,
        cover_topics='Arcane Reservoir · Exploits · Archetypes · Spells · Metamagic · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Arcanist exploits', 'Archetypes', 'Spells', 'Races and traits', 'Gear'],
    )
    g.meta['counts'] = dict(archetypes=n_arch, exploits=n_exp)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.playing(g, ask)
    exploits.exploits(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community arcanist guide.',
                         ideas='Ideas for the paths came from the exploit, archetype, spell and prestige class texts; the rules are from the reference files.')
    # chapters.gambit() writes "for a <Class>"; the arcanist needs "an" (generator fix suggested in the report).
    for ch in g.chapters:
        if ch.key == 'sec-gambit':
            ch.title = 'Gambit House Rules for an Arcanist'
    return g
