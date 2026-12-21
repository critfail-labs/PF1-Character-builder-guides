"""Occultist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier occultist guide).

Rules text is from builder-ref: the class text (text/classes.json), the twelve entries of occultist-implements
(text/class-options.json: eight schools and four panoplies), archetypes, feats, spells and items. Focus powers are not separate
records in builder-ref; each one is rated under its own name and links to its implement school's entry (db=...)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, implements, options, feats, spells, play, more, paths, back

# Occultist-only entry kinds. Class features and capstones link to the Occultist class entry (db=Occultist).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'implement': ('option', 'occultist-implements'),
    'focus': ('option', 'occultist-implements'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and regional options',
        'Kitsune, ratfolk, vanara, samsaran, wayang and other non-core races need approval at many tables, and so do archetypes tied to '
        'an organization or place (Curator, Esoteric Initiate, Sha\'ir) and the Occult Origins sacred implements.')
    a['regional'] = a['races']
    a['psychic'] = g.ask_gm('Psychic magic details',
        'Not in the reference files: how armor interacts with psychic spells (the class grants medium armor and shields and states no spell '
        'failure). The files do give the thought component rule (+10 to concentration DCs unless you take a move action to center yourself) '
        'and the occult skill unlocks. Settle armor before you plan an armored caster.')
    a['arcane'] = g.ask_gm('Prestige classes that need arcane or divine spells',
        'Occultist spells are psychic (arcane for the Silksworn, divine for the Reliquarian). Reading arcane-only and divine-only classes as '
        'closed to a normal occultist is usual, but no rule in the files says so outright.')
    a['panoply'] = g.ask_gm('How a panoply is learned',
        'The four panoplies are in the reference files, but the general panoply rules are not. The Panoply Savant text shows a panoply is learned '
        'in place of an implement school; whether you must already know its component schools, and how many focus points each implement needs '
        'for the resonant power, are Psychic Anthology rules to check with your GM.')
    a['summon'] = g.ask_gm('Feats on servitor and shadow beast',
        'Servitor "functions as summon monster" and shadow beast "functions as shadow conjuration". Whether Augment Summoning, Superior Summoning '
        'and the conjuration resonant power apply to these spell-like abilities is a table call. This tome assumes yes for servitor.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or the feat) is banned or limited at many tables. Ask first.')
    a['deity'] = g.ask_gm('Deities, domains and sacred implements',
        'The reference files hold no deity records. The Reliquarian needs a deity and one of its domains, and each sacred implement names a deity '
        'and an opposition school. Check the deity, its alignment and its domains with your GM.')
    a['evil'] = g.ask_gm('Undead and evil acts',
        'Animate Dead and similar spells carry the evil descriptor, and some tables treat raising servants as an evil act. Agree how a '
        'necromancer occultist fits the campaign before you build one.')
    a['outsider'] = g.ask_gm('Outside contact in play',
        'The GM picks the outsider\'s answers (always correct, often cryptic) and decides what it resents. Agree which outsiders you know and '
        'how often you can call them.')
    a['haunt'] = g.ask_gm('Haunt Collector spirits',
        'The haunted implement uses a medium spirit\'s seance boon and haunt channeler from the medium class. Read those medium rules with your '
        'GM; they are not repeated here.')
    a['shair'] = g.ask_gm('Sha\'ir elemental school lists',
        'The Sha\'ir adds "all wizard spells of 6th level and lower" from the air, earth, fire or water school (Advanced Player\'s Guide 142). '
        'Those elemental school lists are not in the reference files: get the list from your GM before you pick spells.')
    a['trophy'] = g.ask_gm('Psychodermist trophies',
        'Trophies need Harvest Parts and a creature you were present to kill. Agree how often a fresh trophy is available.')
    a['legacy'] = g.ask_gm('Legacy weapon and aegis on one item',
        'Legacy weapon and aegis add up to a +5 total on one weapon or armor and last 1 minute. Whether a shield used as a weapon can take both, '
        'and how special abilities stack with existing ones, is worth agreeing.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('occultist'))
    n_impl = len(ref.options('occultist-implements'))
    g = Guide(
        cls='Occultist', title='Occultist',
        tagline='a tome for the relic-bearer, implement master and keeper of psychic history in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Occultist Guide',
        classes=['Occultist'],
        covers=['Every class feature and capstone', 'Mental focus: how to invest it, level by level',
                f'All {n_impl} implement schools and panoplies, every focus power and resonant power rated',
                f'All {n_arch} archetypes', 'Psychic spellcasting and the occultist spell list, 0 to 6th, by implement school',
                'Playing an occultist: action economy and tactics', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='occultist', arch_cls='occultist', cover_motif='book', has_samples=False,
        cover_topics='Implements · Mental Focus · Focus Powers · Spells · Archetypes · Build Paths',
        previous_version='MathFinder 1e Occultist Guide v1.2.pdf (v1.3 adds the two-handed condition to the Furious Focus note and lists the Silksworn\'s proficiency and class skill changes as changes, not replacements; v1.2 gives the thought component rule from the reference files, says the implement-less concentration DC is 20 + spell level, and corrects the legacy weapon stacking trap; v1.1 swapped Furious Focus for Step Up in the one-handed Battle Host and Panoply Warrior paths)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Mental focus, implements, focus powers and resonant powers', 'Spells',
                            'Archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    implements.mental_focus(g, ask)
    implements.schools(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    play.playing(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community occultist guide.',
                         ideas='Ideas for the paths came from the class, implement, archetype and prestige class texts; the rules are from the reference files.')
    return g
