"""Kineticist tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier kineticist guide).
Rules text is from builder-ref (class text, kineticist-elements, kineticist-talents-a-s and -t-w, archetypes, feats, items).
The simple and composite blast damage rules (Occult Adventures pg. 15-16) are not in builder-ref and are printed marked UNVERIFIED."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, talents, options, feats, more, paths, back


def find_talent(ref, name):
    """A wild talent: either of the two builder-ref talent groups."""
    for grp in ('kineticist-talents-a-s', 'kineticist-talents-t-w'):
        h = ref.find('option', name, group=grp)
        if h:
            return h
    return None


# Kineticist-only entry kinds. Class features and capstones link to the Kineticist class entry (db=Kineticist).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'element': ('option', 'kineticist-elements'),
    'talent': find_talent,
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['blast'] = g.ask_gm('Blast damage and attack type',
        'The simple and composite blast rules (damage dice, Con to damage, ranged attack or ranged touch attack) are on pages 15 to 16 of Occult '
        'Adventures and are not in the reference files used for this tome. The numbers printed here are marked UNVERIFIED: check them in the book.')
    a['races'] = g.ask_gm('Uncommon races',
        'Duergar, vine leshy, vanara, tengu, kitsune, gathlain, duskwalker, wayang and ganzi come from bestiaries, Player Companions or regional '
        'books and need your GM\'s approval at many tables, and so do the wild talents locked to them.')
    a['sla'] = g.ask_gm('Wild talents as spells',
        'Most wild talents are spell-like abilities, but a kineticist has no spells and no stated caster level outside the talents. Whether '
        'Magical Knack, Spell Penetration and similar options that name spells or caster level apply is a table call.')
    a['feats'] = g.ask_gm('Feats that name ranged or melee attacks',
        'Kinetic blasts count as weapons for feats such as Weapon Focus. Feats that name "ranged attacks" or "melee attacks" (Deadly Aim, Power '
        'Attack with kinetic blade) are not settled by the class text. Agree them before you build around them.')
    a['eitr'] = g.ask_gm('Weapon Focus and Weapon Finesse under The Elephant in the Room',
        'EitR Weapon Focus covers a fighter weapon group, and kinetic blast is in none; EitR removes Weapon Finesse and lets finesse weapons use '
        'Dex. Agree that Weapon Focus (kinetic blast) still works and whether a light kinetic blade counts as a finesse weapon.')
    a['regional'] = g.ask_gm('Regional, organization and Player Companion options',
        'Archetypes and talents tied to a region, monastery or plane (Hidden Ash Plains Adept, Psammokinetic, the monastery infusions, Planar Infusion '
        'talents, primal magic) may need a background reason or GM approval.')
    a['evil'] = g.ask_gm('Evil archetypes',
        'The Blighted Defiler and Dark Elementalist must be evil to use their main abilities, and their powers (blighting land, torturing souls) '
        'are vile acts. Many tables don\'t allow evil characters.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['esoteric'] = g.ask_gm('Esoteric Knight details',
        'The Esoteric Knight text in the reference files stops partway through its psychic esoterica list. Read the full list in Chronicle of '
        'Legends and agree which esoterica a kineticist can pay for with burn.')
    return a


def build(ref):
    g = Guide(
        cls='Kineticist', title='Kineticist',
        tagline='a tome for the elemental blaster, defender and blade in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        previous_version="MathFinder 1e Kineticist Guide v1.0.pdf (v1.1 credits the Chronicle of Legends capstones to that book)",
        file_stem='MathFinder 1e Kineticist Guide',
        classes=['Kineticist'],
        covers=['Every class feature and capstone', 'Burn, gather power and elemental overflow explained', 'The seven elements and every '
                'simple and composite blast', f'All {talents.count("infusion")} infusions and {talents.count("utility")} utility wild talents, '
                'rated', f'All {len(ref.archetypes("kineticist"))} archetypes', 'Kineticist feats and the ranged-attack feats that work with '
                'blasts', 'Feat plans to 20th', 'Multiclassing and the Esoteric Knight', 'Fourteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='kineticist', cover_motif='book', has_samples=False,
        cover_topics='Elements · Blasts · Infusions · Wild Talents · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Elements, blasts and defenses', 'Infusions and utility wild talents', 'Archetypes',
                            'Races and traits', 'Prestige classes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g, ask)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    talents.elements(g, ask)
    talents.infusions(g, ask)
    talents.utility(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community kineticist guide.',
                         ideas='Ideas for the paths came from the element, talent, archetype and prestige class texts; the rules are from the '
                               'reference files.')
    return g
