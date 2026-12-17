"""Skald tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier skald guide).

The skald learns rage powers from the barbarian list the Core Rulebook prints (the class text cites "pages 32-34 of the Core Rulebook"),
so rage powers resolve against the barbarian-rage-powers group only. The bard masterpieces and the skald sagas are the other option lists.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, powers, options, feats, spells, more, paths, back

CORE_POWERS = 'barbarian-rage-powers'


def find_power(ref, name):
    """A rage power from the Core barbarian list (the list the skald text points to)."""
    return ref.find('option', name, group=CORE_POWERS)


# Skald-only entry kinds. Class features and capstones link to the Skald class entry (db=Skald).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'song': ('class', None),
    'power': find_power,
    'masterpiece': ('option', 'bard-masterpieces'),
    'saga': ('option', 'skald-sagas'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['unchained'] = g.ask_gm('Unchained rage powers for a skald',
        'The skald text says a skald learns a rage power "see pages 32-34 of the Core Rulebook", so this tome rates the Core barbarian list. '
        'Whether a skald may pick from the Unchained list (powerful stance and the other stances) is not in the reference files. Confirm it.')
    a['eligible'] = g.ask_gm('Which rage powers a skald can take',
        'A skald can\'t pick a power that needs a standard action or rounds of rage to activate. A few powers are unclear: moment of clarity '
        '(a swift action whose round "still counts" against the day), unrestrained rage and savage intuition (they start a rage), and powers '
        'written for a barbarian\'s own features (trap sense, a mount, an animal companion). Agree these before you plan on one.')
    a['masterpiece'] = g.ask_gm('Paying for a masterpiece',
        'A skald "may learn bard masterpieces". Each masterpiece costs a feat or a bard spell known of a set level. The reference files don\'t '
        'say whether a skald pays with a skald spell known of that level. Most tables allow it; confirm before you plan on one.')
    a['races'] = g.ask_gm('Uncommon races',
        'Suli, shabti, gathlain, grippli, kitsune, duskwalker, merfolk and other races outside the Core Rulebook need GM approval at many tables.')
    a['regional'] = g.ask_gm('Regional, faith and organization archetypes',
        'The Hidden Slaver Tribes demon dancer, Hidden Orc Hold war drummer, dragon skald, red tongue, sunsinger, totem channeler, twilight speaker and war painter are '
        'tied to a people, a place or a faith (the sunsinger and twilight speaker name their required deity and alignment in their text). Some '
        'tables ask for a background reason or a race.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from the warlord\'s minions and The Boss capstone) is banned or limited at many tables. Ask first.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and Power Attack',
        'EitR removes Power Attack (Risky Strike becomes a free option at BAB +1). Reckless Rage and Furious Focus still name Power Attack. Agree '
        'whether they work with Risky Strike before you take them.')
    a['furious'] = g.ask_gm('Furious weapons and inspired rage',
        'A furious weapon works "when the wielder is raging or under the effect of a rage spell". Inspired rage is neither by name, so whether it counts is up to your GM.')
    a['casters'] = g.ask_gm('Allies who cast and inspired rage',
        'Inspired rage stops allies other than the skald from using abilities that need patience or concentration. Each ally chooses every turn '
        'whether to accept the song, so a wizard can refuse it. Agree with the table how spellcasting allies handle the song before you lean on it.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('skald'))
    n_mp = len(ref.options('bard-masterpieces'))
    n_saga = len(ref.options('skald-sagas'))
    g = Guide(
        cls='Skald', title='Skald',
        tagline='a tome for the war-poet who sings the party into a rage, in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Skald Guide v1.1.pdf (v1.2 gives the air, earth, fire and water totem powers their 6th/12th-level and lesser-elemental-totem prerequisites from the lesser elemental totem text, and drops a lesser-totem prerequisite that celestial totem doesn\'t have; v1.1 swaps Furious Focus for Step Up in the sword-and-shield Spellbreaker path)',
        file_stem='MathFinder 1e Skald Guide',
        classes=['Skald'],
        covers=['Every class feature and capstone, raging song explained', 'Rage powers a skald can share, rated, and the ones he can\'t take',
                f'All {n_arch} skald archetypes, with what each one replaces', f'The {n_saga} skald sagas and the best of the {n_mp} bard masterpieces',
                'Bard spells 0 to 6th, rated for a skald', 'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes',
                'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='bard', arch_cls='skald', cover_motif='sword', has_samples=False,
        cover_topics='Raging Song · Rage Powers · Archetypes · Spells · Feats · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Raging song and rage powers', 'Archetypes', 'Spells', 'Races and traits', 'Gear'],
    )
    g.meta['counts'] = dict(archetypes=n_arch, masterpieces=n_mp, sagas=n_saga)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.playing(g, ask)
    powers.rage_powers(g, ref, ask)
    options.archetypes(g, ref, ask)
    options.songs(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community skald guide.',
                         ideas='Ideas for the paths came from the class, rage power, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
