"""Bloodrager tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier bloodrager guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, bloodlines, options, feats, spells, more, paths, back

# Bloodrager-only entry kinds. Class features and capstones link to the Bloodrager class entry (db=Bloodrager).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'bloodline': ('option', 'bloodrager-bloodlines'),
    'mutation': ('option', 'bloodrager-bloodline-mutations'),
    'ragepower': ('option', 'barbarian-rage-powers'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races',
        'Shabti, wyvaran, strix, gathlain, kitsune and other races printed in bestiaries or regional books need your GM\'s approval at many tables.')
    a['caster'] = g.ask_gm('Bloodrager caster level',
        'The bloodrager text gives spells from 4th level but never says your caster level is lower than your class level (the ranger and '
        'paladin texts say "class level - 3"). Caster level sets durations, damage dice, dispel checks and Arcane Strike. Agree the number first.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a bloodline feat list) is banned or limited at many tables. Ask first.')
    a['primalist'] = g.ask_gm('Which rage power list a primalist uses',
        'The reference files hold Core and Unchained rage power lists; agree which one a primalist picks from. This tome rates the Core list.')
    a['superstition'] = g.ask_gm('Superstition and your own spells',
        'Superstition makes you save against every spell while raging. Whether that blocks your own buffs and the greater bloodrage spell is not '
        'spelled out.')
    a['rage_traits'] = g.ask_gm('Traits and items that name rage',
        'Bloodrage counts as rage for feats, magic items and spells, but traits are not on that list, so a rage trait may not apply.')
    a['crossblood'] = g.ask_gm('Crossblooded rager pairings',
        'Some crossblooded powers build on a lower one you may have skipped (abyssal claws). Agree how the upgrade works.')
    a['regional'] = g.ask_gm('Regional and campaign options',
        'Options tied to a place or group (Enlightened Bloodrager, Symbol Striker, Hag-Riven, Black Blood, Kyton, Hidden Order Knight) may need GM approval.')
    a['urban'] = g.ask_gm('Urban bloodrager and bloodline powers',
        'A controlled bloodrage "still counts as a bloodrage for the purposes of any spells, feats, and other effects". Agree with your GM that '
        'bloodline powers and greater bloodrage work in it, as most readings of that line say.')
    a['eitr'] = g.ask_gm('Bloodline feat lists under The Elephant in the Room',
        'EitR has no bloodrager errata, and bloodline lists name feats it removes (Power Attack, Improved Bull Rush, Mobility and others). '
        'Agree the swaps, and how Power Attack feats work with Risky Strike.')
    a['summons'] = g.ask_gm('How many summons',
        'Greenragers and ancestral harbingers summon often, and every summoned creature takes a turn. Agree a practical limit.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('bloodrager'))
    n_bl = len([r for r in ref.options('bloodrager-bloodlines') if r['n'] != 'Bloodrager Bloodlines'])
    n_mut = len(ref.options('bloodrager-bloodline-mutations'))
    g = Guide(
        cls='Bloodrager', title='Bloodrager',
        tagline='a tome for the raging arcane warrior and bloodline champion in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        previous_version='MathFinder 1e Bloodrager Guide v1.0.pdf (v1.1 fixes the capstone sources (Chronicle of Legends) and shorter Ask Your GM items)',
        file_stem='MathFinder 1e Bloodrager Guide',
        classes=['Bloodrager'],
        covers=['Every class feature and the Chronicle of Legends capstones', f'All {n_bl} bloodlines and {n_mut} bloodline mutations',
                'Crossblooded pairings', 'Rage powers for the primalist', f'All {n_arch} archetypes', 'Bloodrager spells 1st to 4th',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Fifteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='bloodrager', arch_cls='bloodrager', cover_motif='sword', has_samples=False,
        cover_topics='Bloodrage · Bloodlines · Arcane Spells · Archetypes · Dragon Disciple · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Bloodline powers and mutations', 'Rage powers', 'Archetypes', 'Spells',
                            'Races and traits', 'Gear'],
    )
    g.meta['counts'] = dict(archetypes=n_arch, bloodlines=n_bl, mutations=n_mut)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    bloodlines.bloodlines(g, ref, ask)
    bloodlines.rage_powers(g, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    more.tactics(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community bloodrager guide.',
                         ideas='Ideas for the paths came from the bloodline, archetype and prestige class texts; the rules are from the reference files.')
    return g
