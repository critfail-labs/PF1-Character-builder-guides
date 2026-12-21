"""Monk tome v1.0 (Unchained Monk and Core Monk): assembles the chapters into one Guide. New in this release (there was no earlier monk guide).

The Unchained monk is the default (the Gambit uses MathFinder Unchained, R0004); the Core monk is covered beside it, and every row
says which version it is for. Class features and capstones link to the class entries in builder-ref.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, ki, options, feats, more, paths, back

# Monk-only entry kinds.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'kipower': ('option', 'monk-unchained-ki-powers'),
    'strike': ('option', 'monk-unchained-style-strikes'),
    'vow': ('option', 'monk-vows'),
    'uarchetype': ('archetype', 'monk-unchained'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    a['hp'] = g.ask_gm(*chapters.STANDARD_ASK['hp'])
    a['unchained'] = g.ask_gm('Core or Unchained monk, and Core archetypes on the Unchained monk',
        'This tome assumes the Unchained monk. Ask which one your table uses. Only 14 archetypes are printed for the Unchained monk. Whether a '
        'Core-only archetype (zen archer, qinggong monk, sohei) works with it is not in the reference files; many tables allow it where every '
        'feature it replaces still exists.')
    a['fcb'] = g.ask_gm('Favored class bonuses for the Unchained monk',
        'The reference files list the race favored class bonuses under the Core monk; the Unchained entry lists only the kitsune one. Most tables '
        'let an Unchained monk use the Core monk options. Confirm it before you count on one (the human +1/4 ki point is the usual pick).')
    a['vows'] = g.ask_gm('Monk vows',
        'The reference files hold the eight vows and the ki each one adds, but not the general vow rules from Ultimate Magic (who may take a vow, '
        'when, and what happens when one is broken). Whether an Unchained monk may take vows is not stated either. Agree both before you take one.')
    a['fury'] = g.ask_gm('Elemental fury on unarmed strikes',
        'The elemental fury ki power imbues "natural attacks". A monk\'s unarmed strike counts as a natural weapon for effects that improve natural '
        'weapons, so most tables let fury work on unarmed strikes. Confirm it before you pick fury (and elemental burst, which needs it).')
    a['agile'] = g.ask_gm('The agile property on an amulet of mighty fists',
        'An amulet of mighty fists can carry melee special abilities that can apply to unarmed attacks. Whether the agile property (Dex to damage '
        'with Weapon Finesse) counts is a common table question. A Dexterity monk depends on the answer.')
    a['qinggong'] = g.ask_gm('Qinggong powers for the Unchained monk',
        'The Qinggong Power ki power lets an Unchained monk pick qinggong monk powers by monk level. The full qinggong list is in the qinggong monk '
        'text; agree which powers your table allows, and that spell-like ones use your monk level as caster level, as the archetype says.')
    a['oldmaster'] = g.ask_gm('Old Master and the monk\'s AC bonus',
        'The Old Master capstone raises "his dodge bonus to AC" by 2. The monk\'s AC bonus is not called a dodge bonus. Ask whether it raises the '
        'monk AC bonus, or only a dodge bonus you have from elsewhere.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and the monk',
        'EitR gives errata only for the Unchained monk (Unarmed Combatant, a new bonus feat list). Style and archetype feats that name removed feats '
        'need a ruling; EitR\'s replacement table is a fair start.')
    a['regional'] = g.ask_gm('Regional, faith and organization options',
        'Options tied to a region, faith or order (Houses of Perfection, Hidden Perfection God, Hidden Island of Monks, MathFinder Society) may need GM approval.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['stamina'] = g.ask_gm('Combat Stamina',
        'Stamina and combat tricks are an optional subsystem from MathFinder Unchained. Confirm your table uses it before taking the feat.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some traits and options were first printed for D&D 3.5 and later reprinted (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    return a


def build(ref):
    n_core = len(ref.archetypes('monk'))
    n_unch = len(ref.archetypes('monk-unchained'))
    n_ki = len(ref.options('monk-unchained-ki-powers'))
    n_strike = len(ref.options('monk-unchained-style-strikes'))
    n_vow = len(ref.options('monk-vows'))
    g = Guide(
        cls='Monk', title='Monk',
        tagline='a tome for the unarmed master, Unchained and Core, in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Monk Guide v1.1.pdf (v1.2: the Jingasa of the Fortunate Soldier negates one critical hit ever, not one a day; the Stunning Fist trap gives the levels of each condition)',
        file_stem='MathFinder 1e Monk Guide',
        classes=['Monk (Unchained)', 'Monk'],
        covers=['Unchained and Core monk, side by side', 'Every class feature and capstone, for both versions',
                f'All {n_ki} ki powers and {n_strike} style strikes (Unchained)', f'The {n_vow} monk vows and the qinggong ki powers',
                f'All {n_core} Core and {n_unch} Unchained archetypes', 'Style feats rated, and monk feats by role', 'Feat plans to 20th',
                'Multiclassing and prestige classes', 'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='monk', cover_motif='book', has_samples=False,
        granted_feats=['Improved Unarmed Strike', 'Stunning Fist'],
        cover_topics='Flurry · Ki Powers · Style Strikes · Style Feats · Archetypes · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features other than the free feats and the bonus feat list', 'Ki powers and style strikes', 'Vows',
                            'Archetypes (bar their bonus feat lists)', 'Races and traits', 'Gear'],
    )
    g.meta['counts'] = dict(core=n_core, unch=n_unch, ki=n_ki, strike=n_strike, vow=n_vow)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    ki.ki_powers(g, ask)
    ki.style_strikes(g, ask)
    ki.vows_and_qinggong(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    more.tactics(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community monk guide.',
                         ideas='Ideas for the paths came from the class, ki power, style strike, archetype and feat texts; the rules are from the reference files.')
    return g
