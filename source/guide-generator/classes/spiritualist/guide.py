"""Spiritualist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier spiritualist guide).

Rules text comes from builder-ref: the Spiritualist and Phantom class records (text/classes.json; the Phantom record holds Table 1-11,
the phantom's base statistics and both manifestation forms), the 16 records of class-option group phantom-focus (15 emotional foci and
one overview record), the 24 spiritualist archetypes, feats, spells and races. Counts are printed from the data."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, phantom, foci, playing, options, feats, spells, more, paths, back

# Spiritualist-only entry kinds. Class features and capstones link to the Spiritualist class entry (db=Spiritualist); phantom features
# link to the Phantom class entry (db=Phantom). Focus powers live inside each focus record, so each power row links to its focus
# (db=<Focus>). Phantom feats get their own kind, so the build checks never test them against the spiritualist's 3/4 BAB.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'phantom-feature': ('class', None),
    'focus': ('option', 'phantom-focus'),
    'focus-power': ('option', 'phantom-focus'),
    'phantom-feat': ('feat', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm('Hit points',
        'RAW hit points are rolled, for you and for the phantom (d10 Hit Dice). Many tables use the average; agree which before you count '
        'the phantom\'s hit points, because they matter more than yours.')
    a['crafting'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['races'] = g.ask_gm('Uncommon races and regional or faith options',
        'Bestiary and regional races (duskwalker, ratfolk, shabti, tengu, kitsune, changeling, samsaran, oread, undine) and archetypes tied to a '
        'region or faith (Grim Apostle, Scourge, Fated Guide, Priest of the Fallen, Plague Eater, Involutionist, Totem Spiritualist, Phantom Blade, '
        'Ward Spiritualist, Zeitgeist Binder) need approval at many tables.')
    a['regional'] = a['races']
    a['psychic'] = g.ask_gm('Psychic magic and armor',
        'The psychic magic rules in the reference files say thought components add 10 to concentration DCs (a move action to center yourself '
        'avoids it) and fear or emotion effects block emotion components. They don\'t say whether arcane spell failure applies to psychic spells: '
        'most tables say no. Agree it before a spiritualist puts on medium or heavy armor.')
    a['arcane'] = g.ask_gm('Prestige classes that need arcane or divine spells',
        'Spiritualist spells are psychic. Prestige classes that ask for arcane or divine spells are usually read as closed; the Hag-Haunted '
        '(arcane), Onmyoji and Involutionist (divine) change that. Agree it before you plan one.')
    a['size'] = g.ask_gm('Small and Large phantoms',
        'A Small spiritualist may have a Large phantom, and any spiritualist a phantom one size smaller. Table 1-12 (slam damage for Small and Large '
        'phantoms) is not in the reference files; the usual reading steps the Medium damage down or up one size. Agree it first.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or the feat) is banned or limited at many tables. Ask first.')
    a['evil'] = g.ask_gm('Evil phantoms and evil archetypes',
        'The Necrologist must be evil, the Hag-Haunted\'s phantom is always evil with its own agenda, and the Grim Apostle serves the Four Horsemen. '
        'Agree what an evil companion means for the party before play.')
    a['totem'] = g.ask_gm('Phantom animals',
        'The Totem Spiritualist\'s phantom animal "uses the statistics of an animal companion" but the archetype names no list and says nothing '
        'about an emotional focus. Usual reading: the druid animal companion list, no emotional focus. Agree both.')
    a['exciter'] = g.ask_gm('Rapture and bloodrage details',
        'The Exciter\'s rapture works "similarly to a bloodrager\'s bloodrage". The reference files hold the bloodrager text; agree which parts '
        '(the Will bonus, the AC penalty, spell restrictions beyond perfect passion) apply before play.')
    a['blade'] = g.ask_gm('Black blade rules for the phantom weapon',
        'The Phantom Blade\'s weapon works like the bladebound magus\'s black blade "except as noted"; its progression table is in the reference '
        'files, but the black blade\'s own rules (ego conflicts, hit points, hardness) come from the magus text. Agree how strict the ego is.')
    a['fractured'] = g.ask_gm('Fractured Mind with an archetype that removes the emotional focus',
        'Emotional power is tied to the phantom\'s emotional focus. With an archetype that has no phantom or no focus (Phantom Blade, Geist Channeler) '
        'the spell-like abilities have nothing to key on. The usual reading keeps Charisma casting and grants no spell-like abilities.')
    a['eitr'] = g.ask_gm('Phantom bonus feats under The Elephant in the Room',
        'EitR removes Power Attack and Weapon Finesse, which the anger and hatred foci grant. EitR\'s own errata swaps a druid companion\'s Power '
        'Attack for Powerful Maneuvers and its Weapon Finesse for Agile Combatant; using the same swap for phantoms is the usual reading.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('spiritualist'))
    n_focus = len(ref.options('phantom-focus')) - 1
    g = Guide(
        cls='Spiritualist', title='Spiritualist',
        tagline='a tome for the psychic who shares her mind with a phantom of the dead in MathFinder 1st Edition',
        version='1.0', date='December 2026',
        file_stem='MathFinder 1e Spiritualist Guide',
        classes=['Spiritualist'],
        covers=['Every class feature and the Chronicle of Legends capstones', 'The phantom: base statistics, Table 1-11 level by level, '
                'ectoplasmic and incorporeal forms, and phantom feats', f'All {n_focus} emotional foci: skills, saves and every ability by level',
                'Bonded manifestation, both forms, turn by turn', f'All {n_arch} archetypes', 'Psychic spellcasting and the spiritualist spell list, 0 to 6th',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Fourteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='spiritualist', arch_cls='spiritualist', cover_motif='book', has_samples=False,
        cover_topics='Phantom · Emotional Focus · Bonded Manifestation · Archetypes · Build Paths',
        previous_version='',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'The phantom\'s base statistics and Table 1-11', 'Emotional focus abilities (except the '
                            'anger and hatred bonus feats)', 'Spells', 'Archetypes (except the Phantom Blade\'s Improved Unarmed Strike and martial '
                            'weapons)', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    phantom.phantom(g, ref, ask)
    foci.foci(g, ref, ask)
    playing.playing(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community spiritualist guide.',
                         ideas='Ideas for the paths came from the class, phantom, emotional focus, archetype and prestige class texts; the rules are '
                               'from the reference files.')
    return g
