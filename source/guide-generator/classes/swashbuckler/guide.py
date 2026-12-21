"""Swashbuckler tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier swashbuckler guide).

Rules text is from builder-ref: the Swashbuckler class record (text/classes.json), the swashbuckler-deeds and gunslinger-dares option groups,
the swashbuckler archetypes (text/archetypes.json), the feats, the equipment records and the magic items.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, deeds, play, options, feats, more, paths, back

# Swashbuckler-only entry kinds. Class features and capstones link to the Swashbuckler class entry (db=Swashbuckler).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'deed': ('option', 'swashbuckler-deeds'),
    'dare': ('option', 'gunslinger-dares'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races',
        'Kitsune, vishkanya, tengu, grippli, ratfolk, catfolk, fetchling and other races printed in bestiaries or regional books need GM approval '
        'at many tables, and so do archetypes locked to them (the Courser is a tengu archetype).')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and the Grace feats',
        'EitR removes Weapon Finesse and Combat Expertise, but Fencing Grace, Slashing Grace, Dervish Dance, Starry Grace and the feint and dirty '
        'trick feats still name them. A swashbuckler already counts as having Weapon Finesse (swashbuckler finesse), so the Grace feats stay open, '
        'but agree how each of the others works before you pick it.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and its combat tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is part of it.')
    a['ap'] = g.ask_gm('Adventure Path and regional archetypes',
        'The Azatariel, Hidden Name 94 Swashbuckler, Hidden South Lands Bravo and Shackles Corsair are printed in regional books or Adventure Paths and tied to '
        'a place or faith. Ask whether they fit the campaign.')
    a['renowned'] = g.ask_gm('Renowned deeds and archetypes',
        'The renowned deeds of Chronicle of Legends each replace a named deed plus one more of the same level. Which second deed you give up, and '
        'whether an archetype that changed the named deed can still take one, is a ruling.')
    a['dares'] = g.ask_gm('How a swashbuckler gains a dare',
        'The four dares in the reference files give their effects and say they work for grit and panache users, but the text that says how a '
        'character gains one is not there. Agree with your GM how and when you can take a dare.')
    a['thrown'] = g.ask_gm('Starry Grace and thrown starknives',
        'Starry Grace does not say whether it works on thrown attacks, and the Slashing Grace FAQ makes that feat melee only. Agree it before you '
        'build a starknife thrower around it.')
    a['ptype'] = g.ask_gm('Weapons with more than one damage type',
        'A dagger deals piercing or slashing damage, a morningstar bludgeoning and piercing. The reference files do not say whether such a weapon '
        'counts as a piercing weapon for panache, precise strike and swashbuckler weapon training. Most tables allow it; confirm before you build '
        'around one.')
    a['prestige'] = g.ask_gm('Two kinds of precise strike',
        'The Duelist prestige class has its own precise strike (+duelist level). The reference files do not say whether it stacks with the '
        'swashbuckler deed of the same name. Agree it before you plan a swashbuckler-duelist.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('swashbuckler'))
    n_deeds = len(ref.options('swashbuckler-deeds'))
    n_dares = len(ref.options('gunslinger-dares'))
    g = Guide(
        cls='Swashbuckler', title='Swashbuckler',
        tagline='a tome for the daring duelist in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Swashbuckler Guide v1.1.pdf (v1.2 corrects which creatures are immune to precision damage and critical hits; v1.1 credited the Chronicle of Legends capstones)',
        file_stem='MathFinder 1e Swashbuckler Guide',
        classes=['Swashbuckler'],
        covers=['Every class feature and capstone', f'Panache and all {n_deeds} swashbuckler deeds', f'The {n_dares} dares',
                'Precise strike: which weapons qualify', 'Dexterity to damage: Fencing Grace, Slashing Grace and the rest',
                f'All {n_arch} swashbuckler archetypes', 'Panache feats and feats by role, plans to 20th', 'Multiclassing and prestige classes',
                'Fifteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='swashbuckler', cover_motif='sword', has_samples=False, granted_feats=['Weapon Finesse'],
        bonus_feat_bab='level', feat_ability_floor={'Int': 13},
        cover_topics='Panache · Deeds · Precise Strike · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Panache, deeds and dares', 'Archetypes', 'Races and traits', 'Prestige classes',
                            'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ref, ask)
    front.class_features(g, ref, ask)
    deeds.deeds(g, ref, ask)
    play.play(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ref, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community swashbuckler guide.',
                         ideas='Ideas for the paths came from the deed, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
