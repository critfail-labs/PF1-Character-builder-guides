"""Psychic tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier psychic guide).

Rules text is from builder-ref: the class text (text/classes.json), the 24 entries of psychic-disciplines (23 disciplines and a summary
table), the 31 phrenic and major amplifications (psychic-phrenic-amplifications), the 9 psi-tech discoveries (psychic-psi-tech), archetypes,
feats, spells, items and the psychic magic rules (text/rules.json, Occult Adventures 144). Discipline powers are not separate records in
builder-ref; each one is rated under its own name and links to its discipline's entry (db=...)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, disciplines, amps, options, feats, spells, play, more, paths, back

# Psychic-only entry kinds. Class features and capstones link to the Psychic class entry (db=Psychic).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'discipline': ('option', 'psychic-disciplines'),
    'dpower': ('option', 'psychic-disciplines'),
    'amp': ('option', 'psychic-phrenic-amplifications'),
    'psitech': ('option', 'psychic-psi-tech'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and regional options',
        'Ratfolk, drow, wyrwood, samsaran, wayang, android and other non-core races need approval at many tables, and so do options tied to a '
        'place or people: the Warp discipline (ratfolk ranatagi), Bleaching (gnomes), Hag-Called (changelings), Hidden Name 90 (dwarves), the '
        'Hidden Jungle Academy Telepath and the Terror Weaver (Hidden Underworld half-orcs).')
    a['regional'] = a['races']
    a['armor'] = g.ask_gm('Armor and psychic spells',
        'Psychic spells have no somatic components (Occult Adventures 144), and arcane spell failure is a rule for arcane spells with somatic '
        'components. No rule in the reference files says armor hampers a psychic\'s casting, so most tables let a psychic who gains armor '
        'proficiency (a feat, a dip or EitR\'s free Light Armor Proficiency) cast in armor. Confirm it before you plan an armored psychic.')
    a['arcane'] = g.ask_gm('Prestige classes that need arcane or divine spells',
        'Psychic spells are neither arcane nor divine, and the psychic magic rules say psychic casters can\'t use feats or items limited to '
        'arcane or divine casters. Reading arcane-only and divine-only prestige classes (Eldritch Knight, Arcane Trickster, Mystic Theurge, '
        'Dragon Disciple) as closed is the usual reading.')
    a['psitech'] = g.ask_gm('How psi-tech discoveries are gained',
        'The nine psi-tech discoveries (Occult Realms 12) are in the reference files, but the rule that says how a psychic gains one is not. '
        'The Mindtech discipline names them, and they are usually read as an option in place of a phrenic amplification. They also need '
        'Technology Guide rules (cybertech, robots, batteries, radiation). Agree both with your GM.')
    a['duel'] = g.ask_gm('Psychic duels',
        'The Psychic Duelist, Instigate Psychic Duel and the duel feats use the psychic duel rules (Occult Adventures 202), which are not in the '
        'reference files. Read them with your GM before you build a duelist.')
    a['deity'] = g.ask_gm('Deities and the Faith discipline',
        'The reference files hold no deity records. The Faith discipline needs a deity within one step of your alignment, and its divine energy '
        'converts to cure or inflict spells by alignment. Check the deity with your GM.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or the feat) is banned or limited at many tables. Ask first.')
    a['drugs'] = g.ask_gm('Drugs and the Psychedelia discipline',
        'Psychedelia is built around drugs and addiction (GameMastery Guide rules, partly in the reference files as drug records). Agree how '
        'drugs are handled before you take it; the cognatogen itself needs no drugs.')
    a['tech'] = g.ask_gm('Technology and the Mindtech discipline',
        'Mindtech\'s pool recovery needs batteries or generators, attune implants needs cybertech, and dominate technology needs constructs. '
        'All are Technology Guide items: take it only in a campaign with technology.')
    a['undercast'] = g.ask_gm('Undercast spells and spells known',
        'Undercasting lets you cast mind thrust III as mind thrust I or II, and a spontaneous caster who learns a higher version can swap each '
        'lower version for another spell (Occult Adventures 144). Agree with your GM when that swap happens (at once, as the rules say) and keep a note.')
    a['amnesiac'] = g.ask_gm('Amnesiac spell recollection',
        'The Amnesiac\'s daily spells known, amnesia slots and recollection table are fiddly and depend on what she knew yesterday. Agree how '
        'to track them, and whether the 96+ result can recall a spell above your normal maximum, before play.')
    a['pageantry'] = g.ask_gm('Discipline spells above your level',
        'Pageantry lists overwhelming presence as its 8th-level bonus spell, but overwhelming presence is a 9th-level psychic spell (official FAQ, '
        'and the psychic list in the reference files). A spell known that you can\'t cast yet is dead weight until 18th. Agree a 4th-level '
        'replacement with your GM.')
    a['evil'] = g.ask_gm('Evil and cruel options',
        'Hag-Called regains points from acts of cruelty, Abomination draws on dark forces, and mind control can be an evil act at some tables. '
        'Agree what fits the campaign.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('psychic'))
    n_disc = len([r for r in ref.options('psychic-disciplines') if r['n'] != 'Psychic Disciplines'])
    n_amp = len(ref.options('psychic-phrenic-amplifications'))
    n_tech = len(ref.options('psychic-psi-tech'))
    g = Guide(
        cls='Psychic', title='Psychic',
        tagline='a tome for the mind-reader, telekinetic and master of thought in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        file_stem='MathFinder 1e Psychic Guide',
        classes=['Psychic'],
        covers=['Every class feature and capstone', 'Psychic magic: thought and emotion components, undercasting',
                f'All {n_disc} psychic disciplines, every discipline power and bonus spell list rated',
                f'The phrenic pool and all {n_amp} phrenic and major amplifications', f'The {n_tech} psi-tech discoveries',
                f'All {n_arch} archetypes', 'The psychic spell list, 0 to 9th, rated',
                'Playing a psychic: action economy and tactics', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='psychic', arch_cls='psychic', cover_motif='book', has_samples=False,
        cover_topics='Disciplines · Phrenic Amplifications · Spells · Archetypes · Build Paths',
        previous_version='MathFinder 1e Psychic Guide v1.0.pdf (v1.1 adds Ride to the skills dark half allows and says a subordinate spell must be at least 5 levels lower than the linked spell)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Disciplines, phrenic pool and amplifications', 'Spells', 'Archetypes',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    disciplines.disciplines(g, ref, ask)
    amps.amplifications(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    play.playing(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community psychic guide.',
                         ideas='Ideas for the paths came from the class, discipline, amplification, archetype and prestige class texts; the rules are '
                               'from the reference files.')
    return g
