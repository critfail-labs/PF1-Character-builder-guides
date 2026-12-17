"""Gunslinger tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier gunslinger guide).

Rules text is from builder-ref: the Gunslinger class record (text/classes.json), the gunslinger-deeds and gunslinger-dares option groups,
the 23 gunslinger archetypes, the feats, the weapons-firearm equipment group and the firearm magic items. v1.2: builder-ref now holds the general
firearm rules of Ultimate Combat (page 135, text/rules.json "Firearm Rules"); the Firearms chapter, the Deadly Aim rows and the Ask Your GM
items now quote them (advanced guns hit touch AC in the first five increments, explosion damage, one free hand to load, firearm shots are not
touch attacks for Deadly Aim).
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, deeds, firearms, options, feats, more, paths, back, extras

# Gunslinger-only entry kinds. Class features and capstones link to the Gunslinger class entry (db=Gunslinger).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'deed': ('option', 'gunslinger-deeds'),
    'dare': ('option', 'gunslinger-dares'),
    'firearm': ('item', None),
    'ammo': ('item', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['rules'] = g.ask_gm('The general firearm rules',
        'The Firearms chapter follows the firearm rules of Ultimate Combat (page 135): early guns hit touch AC in their first range increment '
        'and advanced guns in their first five, early guns reach five increments and advanced guns ten, loading needs a free hand and provokes, '
        'and a broken early gun that misfires explodes (damage as if hit by the gun, DC 12 Reflex for half). Firearms are an optional part of '
        'the game, so confirm your table uses these rules as written before you plan around them.')
    a['campaign'] = g.ask_gm('How common are guns in your campaign',
        'Whether firearms exist, how rare they are, and whether advanced firearms (revolver, rifle, shotgun) can be bought is a campaign choice. '
        'The Gambit makes them simple weapons at a tenth of the cost (R0002); confirm that advanced firearms are on sale before you plan around a revolver.')
    a['gambit'] = g.ask_gm('Gambit prices for ammunition and siege guns',
        'The Gambit house rule (R0002) makes firearms simple weapons at a tenth of the price. The summary this tome uses does not say whether the '
        'tenth also covers bullets, black powder, cartridges, masterwork upgrades and firearm siege engines. Ask before you budget.')
    a['daring'] = g.ask_gm('Daring acts',
        'The class text gives an optional rule: the GM may restore 1 grit for a risky, dramatic daring act. Agree whether your table uses it.')
    a['deadly'] = g.ask_gm('Deadly Aim and firearm touch attacks',
        'Deadly Aim says its damage does not apply to touch attacks, but the firearm rules (Ultimate Combat page 135) say a gun shot resolved '
        'against touch AC is not a touch attack for feats and abilities such as Deadly Aim, so Deadly Aim adds its damage. Most gunslinger '
        'builds lean on it; confirm your table reads it the same way.')
    a['dares'] = g.ask_gm('How a gunslinger gains a dare',
        'The four dares in the reference files give their effects and say they work for gunslingers (grit) and swashbucklers (panache), but the text '
        'that says how a character gains one is not there. Agree with your GM how and when you can take a dare.')
    a['reload'] = g.ask_gm('Reloading two guns, and stacked reload reductions',
        'The firearm rules say loading needs at least one free hand, so a gunslinger with a gun in each hand must free a hand to reload. Whether '
        'several one-step reductions (Rapid Reload, alchemical cartridges, Fast Musket) stack in the order this tome shows is not spelled out in '
        'the reference files. Agree both before you build a two-gun or musket-master path.')
    a['ewp'] = g.ask_gm('Simple-weapon firearms and "Exotic Weapon Proficiency (firearms)"',
        'Under the Gambit rule (R0002) firearms are simple weapons. Whether a character proficient with simple weapons meets a prerequisite that '
        'names Exotic Weapon Proficiency (firearms), such as Covering Fire, Protective Line or the Musketeer feats, is a ruling.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and firearms',
        'EitR removes Exotic Weapon Proficiency and Deadly Aim and rewrites Rapid Reload for the crossbows and thrown groups only; its Risky Strike '
        'excludes touch attacks. Agree whether firearms get Rapid Reload and whether Risky Strike works on firearm shots before you use EitR.')
    a['ap'] = g.ask_gm('Adventure Path, regional and technology archetypes',
        'Graveslinger (an Adventure Path), Gunner Squire, Thronewarden, Wyrm Sniper, Siege Gunner and Gun Scavenger are tied to a region, an order '
        'or special guns, and the Techslinger needs Technology Guide weapons. Ask whether they fit the campaign.')
    a['races'] = g.ask_gm('Uncommon races',
        'Kasatha, grippli, ratfolk, fetchling, kitsune and other races printed outside the core books need GM approval at many tables.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and its combat tricks (one of them speeds up reloading) are an optional Unchained system. The Gambit uses Unchained (R0004), '
        'but confirm that stamina is part of it.')
    a['prestige'] = g.ask_gm('Organization prestige classes',
        'The Shieldmarshal serves the Grand Duchy of Hidden Gun City. Ask whether its legal judgment and Hidden Gun City ties fit your campaign.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('gunslinger'))
    n_deeds = len(ref.options('gunslinger-deeds'))
    n_dares = len(ref.options('gunslinger-dares'))
    g = Guide(
        cls='Gunslinger', title='Gunslinger',
        tagline='a tome for the black-powder sharpshooter in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version="MathFinder 1e Gunslinger Guide v1.1.pdf (v1.2 uses the Ultimate Combat firearm rules, now in the reference files: "
                         "advanced guns hit touch AC in five increments, explosion damage, a free hand to load, and Deadly Aim works on gun shots)",
        file_stem='MathFinder 1e Gunslinger Guide',
        classes=['Gunslinger'],
        covers=['Every class feature and capstone', f'Grit and all {n_deeds} gunslinger deeds', f'The {n_dares} dares',
                'Firearm rules: touch attacks, misfires, reloading, cartridges', 'Every firearm, with Gambit prices',
                f'All {n_arch} gunslinger archetypes', 'Grit feats and firearm feats, plans to 20th', 'Multiclassing and the Shieldmarshal',
                'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules: firearms are simple and cheap'],
        arch_cls='gunslinger', cover_motif='sword', has_samples=False,
        granted_feats=['Gunsmithing'],
        cover_topics='Grit · Deeds · Firearms · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Grit, deeds and dares', 'Archetypes', 'Firearms and their rules', 'Races and traits',
                            'Prestige classes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    extras.level_by_level(g, ask)
    deeds.grit_and_deeds(g, ask)
    firearms.firearm_rules(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    extras.skills_and_crafting(g, ask)
    extras.spells_for_you(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ref, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community gunslinger guide.',
                         ideas='Ideas for the paths came from the deed, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
