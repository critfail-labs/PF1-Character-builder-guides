"""Medium tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier medium guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, spirits, playing, options, feats, spells, more, paths, back

# Medium-only entry kinds. Class features and capstones link to the Medium class entry (db=Medium). Spirit powers live inside each
# spirit's record, so each power row links to its legend (db=<Legend>). Spells a spirit adds from another list get their own kinds,
# so they are not checked against the medium list.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'spirit': ('option', 'medium-spirits'),
    'power': ('option', 'medium-spirits'),
    'arcane-pick': ('spell', None),
    'divine-pick': ('spell', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and regional options',
        'Bestiary and regional races (gillman, grippli, shabti, wayang, catfolk, tengu) and regional or faith-locked archetypes (Storm Dreamer, '
        'Uda Hidden Name 93, Spirit Eater, Hidden Name 90 Spirit Channeler, Fiend Keeper) need approval at many tables.')
    a['regional'] = a['races']
    a['psychic'] = g.ask_gm('Psychic magic details',
        'Not in the reference files: how much a thought component raises concentration DCs, armor and psychic spells, and occult skill unlocks.')
    a['cl'] = g.ask_gm('Medium caster level',
        'The medium class text in the reference files gives spells per day but no caster level line. Many tables use the medium level; '
        'the build checks in this tome use medium level minus 3 (as for a paladin), so feats that need a caster level are placed late on purpose.')
    a['arcana'] = g.ask_gm('Archmage arcana and divine surge spell levels',
        'Both powers swap your spells per day for the mesmerist table, which has 5th- and 6th-level slots at 13th and 16th, and add one spell '
        '"for each level of spell you can now cast". The plain reading is that you then cast one 5th- and one 6th-level sorcerer/wizard (or cleric) '
        'spell, and wild arcana can fill those slots. Some tables cap it at 4th, the medium list\'s top. Agree it before you build an archmage.')
    a['font'] = g.ask_gm('How much energy font heals',
        'The hierophant\'s energy font gives 1 + Cha channels a day, but the reference text gives no dice. Most tables use a cleric of your '
        'medium level; agree it with your GM.')
    a['arcane'] = g.ask_gm('Prestige classes that need arcane or divine spells',
        'Medium spells are psychic. Archmage arcana spells "count as arcane (though not for the purpose of fulfilling prerequisites)", so they '
        'never open arcane prestige classes. Reading such classes as closed is usual.')
    a['location'] = g.ask_gm('Seance locations',
        'A spirit must be channeled from an appropriate location. The official FAQ lets a medium use any location with a good conceptual tie, even '
        'one he sets up himself. Agree with your GM how easy that is in a dungeon or on the road.')
    a['taboo'] = g.ask_gm('Taboos at the table',
        'Each spirit lists three example taboos and the GM may allow others. Agree what counts as breaking a taboo before play.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables. Ask first.')
    a['nex'] = g.ask_gm('Missing spirit and outsider texts',
        'The Hidden Wizard Nation Channeler\'s Hidden Wizard Nation spirit and the Outer Channeler\'s outsider subtype lists (Psychic Anthology pages 13 to 15) are not in the '
        'reference files. This tome rates only what the archetype text says.')
    a['reanimated'] = g.ask_gm('Becoming a reanimated medium',
        'After 1st level the archetype can be taken only after dying, at the GM\'s discretion.')
    a['evil'] = g.ask_gm('Evil acts and alignment archetypes',
        'The Fiend Keeper must be nonevil and gains influence for evil acts; the Outer Channeler\'s alignment must be within one step of its '
        'outsider. Agree what counts as an evil act.')
    a['exotic'] = g.ask_gm('Exotic weapons and EitR',
        'The Elephant in the Room removes Exotic and Martial Weapon Proficiency and uses weapon groups. The champion\'s prowess and its exotic weapon '
        'need a ruling under EitR (usual reading: all martial groups plus one exotic weapon).')
    a['obedience'] = g.ask_gm('Deific Obedience and the Evangelist',
        'The Evangelist needs Deific Obedience and a deity with obedience entries, and its aligned class grants "all the class features" of the '
        'medium. The reference files hold no deity records, and whether aligned class advances spells per day is a reading: check with your GM.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('medium'))
    n_spirit = len(ref.options('medium-spirits'))
    g = Guide(
        cls='Medium', title='Medium',
        tagline='a tome for the vessel of legends, who channels a different hero every day in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        file_stem='MathFinder 1e Medium Guide',
        classes=['Medium'],
        covers=['Every class feature and the Chronicle of Legends capstones', f'All {n_spirit} legends: spirit bonus, seance boon, influence, '
                'taboos and every spirit power', 'Influence and spirit surge, turn by turn', f'All {n_arch} archetypes',
                'Psychic spellcasting and the medium spell list, 0 to 4th, plus archmage and hierophant picks',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Fourteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='medium', arch_cls='medium', cover_motif='book', has_samples=False,
        cover_topics='Seance · Spirits · Influence · Spirit Surge · Archetypes · Build Paths',
        previous_version='MathFinder 1e Medium Guide v1.1.pdf (v1.2 adds to the haunt channeler row that funnelling a whole haunt gives it control of your body for 24 hours)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Spirits and spirit powers (except legendary champion\'s feat choices and the champion\'s '
                            'exotic weapon)', 'Spells', 'Archetypes (except the Medium of the Master\'s Improved Unarmed Strike)', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    spirits.spirits(g, ref, ask)
    playing.playing(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community medium guide.',
                         ideas='Ideas for the paths came from the class, spirit, archetype and prestige class texts; the rules are from the reference files.')
    return g
