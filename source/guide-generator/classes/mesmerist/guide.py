"""Mesmerist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier mesmerist guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, stares, tricks, options, feats, spells, more, paths, back

# Mesmerist-only entry kinds. Class features and capstones link to the Mesmerist class entry (db=Mesmerist).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'stare': ('option', 'mesmerist-stares'),
    'trick': ('option', 'mesmerist-tricks'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and regional options',
        'Bestiary and regional races, options locked to them (the Aromaphile is ghoran only) and regional options (the Chart Caster '
        'is from Hidden Name 158) need approval at many tables.')
    a['regional'] = a['races']
    a['psychic'] = g.ask_gm('Psychic magic details',
        'Not in the reference files: how much a thought component raises concentration DCs, armor and psychic spells, and occult skill unlocks.')
    a['arcane'] = g.ask_gm('Prestige classes that need arcane or divine spells',
        'Mesmerist spells are psychic; reading such classes as closed is usual, but no rule here says so outright.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from the Cult Master, The Boss capstone or a feat) is banned or limited at many tables. Ask first.')
    a['devilbane'] = g.ask_gm('Devilbane bold stares',
        'The six devilbane stares refer to a devilbane gaze rule not in the reference files. Agree it with your GM.')
    a['feint'] = g.ask_gm('Feint feats under The Elephant in the Room',
        'EitR removes Combat Expertise and Improved Feint, which consummate liar and the Vexing Daredevil name. Agree Deft Maneuvers as the stand-in.')
    a['evil'] = g.ask_gm('Evil archetypes, evil spells and undead',
        'The Gaslighter must be evil and the Hate-Monger nongood; mind control can be an evil act at some tables. The Spirit Walker can keep undead: agree a limit.')
    a['obedience'] = g.ask_gm('Deific Obedience and the Evangelist',
        'The Evangelist needs Deific Obedience; the reference files hold no deity records.')
    a['manipulator'] = g.ask_gm('Material Manipulator spell levels',
        'The archetype does not say when an added spell is learned; this tome uses the sorcerer/wizard level.')
    a['fey'] = g.ask_gm('Fey Trickster casting ability',
        'The Fey Trickster casts druid and ranger spells "in just the same way as a hunter does" (Wisdom), but does not say whether Charisma still applies.')
    a['undead'] = a['evil']
    a['tricks'] = g.ask_gm('Trick timing at the table',
        'Tricks trigger as a free action, even off your turn. Agree how you announce triggers.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('mesmerist'))
    n_trick = len(ref.options('mesmerist-tricks'))
    n_stare = len(ref.options('mesmerist-stares'))
    g = Guide(
        cls='Mesmerist', title='Mesmerist',
        tagline='a tome for the hypnotist, trickster and master of minds in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        file_stem='MathFinder 1e Mesmerist Guide',
        classes=['Mesmerist'],
        covers=['Every class feature and the Chronicle of Legends capstones', f'All {n_stare} bold stares, and the stare feats',
                f'All {n_trick} mesmerist tricks and masterful tricks', f'All {n_arch} archetypes', 'Psychic spellcasting and the mesmerist spell list, 0 to 6th',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Fifteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='mesmerist', arch_cls='mesmerist', cover_motif='book', has_samples=False,
        cover_topics='Hypnotic Stare · Tricks · Enchantment · Illusion · Archetypes · Build Paths',
        previous_version="MathFinder 1e Mesmerist Guide v1.0.pdf (v1.1 credits the Chronicle of Legends capstones to that book)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Bold stares and stare feats', 'Mesmerist tricks', 'Spells', 'Archetypes (except the feint and '
                            'Combat Expertise grants of the Vexing Daredevil and Vexing Trickster)', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    stares.stares(g, ref, ask)
    tricks.tricks(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community mesmerist guide.',
                         ideas='Ideas for the paths came from the class, archetype, trick and prestige class texts; the rules are from the reference files.')
    return g
