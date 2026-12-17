"""Magus tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier magus guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, arcana, options, feats, spells, more, paths, back
from .arcana import find_arcana, find_hex

# Magus-only entry kinds. Class features and capstones link to the Magus class entry (db=Magus).
# Arcana are stored in builder-ref as "Name (Ex)"; find_arcana tries the plain name, then each suffix.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'arcana': find_arcana,
    'hex': find_hex,
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races and race-locked options',
        'Tieflings, kitsune, suli, fetchlings, wyrwoods, aphorites and other races outside the Core Rulebook need your GM\'s approval at many tables, '
        'and so do options locked to them (the Fiend Flayer is for tieflings, the Elemental Knight for suli, the Spell Dancer for elves).')
    a['regional'] = g.ask_gm('Regional and organization archetypes',
        'Archetypes and prestige classes tied to a place or order (Spire Defender, Magic Warrior, Sigilus, Deep Marshal, Armored Battlemage, '
        'Greensting Slayer, Hidden Name 103 Dancer, the Hidden Order Knight Signifer) may need a background reason or GM approval. The Spire Defender text says '
        'non-elves need GM approval.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['blade'] = g.ask_gm('Black blade personality and mission',
        'A bladebound magus\'s black blade has its own ego and a mission chosen by the GM, and it can try to dominate you. Agree how often the '
        'GM will use that before you build around the blade.')
    a['dex'] = g.ask_gm('Dexterity to damage with a scimitar',
        'Dervish Dance gives Dex to damage with a scimitar in one hand and nothing in the other hand, so it works with spell combat. Some GMs '
        'rule the free hand used for casting counts as "occupied". Official\'s FAQ says Slashing Grace does not work with spell combat; it does not '
        'rule on Dervish Dance. Confirm before you build a Dex magus around it.')
    a['hexes'] = g.ask_gm('Hexes that scale with witch level',
        'A hexcrafter uses hexes "as if he were a witch of a level equal to his magus level". Hexes that use a witch-only number (such as the '
        'witch\'s Intelligence-based DC) work the same for a magus, but agree any hex that names a witch class feature (cauldron, patron, familiar '
        'spells) with your GM.')
    a['spellmastery'] = g.ask_gm('Spell Mastery for a magus',
        'Official\'s FAQ says a magus can\'t take Spell Mastery as written (it needs 1st-level wizard), but calls it a reasonable house rule to allow '
        'it for a magus spellbook. Ask before you take it.')
    a['eitr'] = g.ask_gm('Magus options under The Elephant in the Room',
        'EitR has no magus errata. Archetypes that grant removed feats (Spire Defender\'s Combat Expertise, the Esoteric and Hidden Ancient Imperium Artificer\'s '
        'Improved Unarmed Strike, the Iron-Ring Striker\'s maneuver feats) and feats whose prerequisite EitR removed (Dervish Dance, Slashing '
        'Grace and Fencing Grace need Weapon Finesse) need a GM ruling. A sensible default is the EitR swap table: Combat Expertise to Deft '
        'Maneuvers, Improved Unarmed Strike to Unarmed Combatant, Weapon Finesse to Agile Combatant.')
    a['thirdparty'] = g.ask_gm('Ranged spellstrike and harrow cards',
        'Eldritch archer, myrmidarch and card caster rules leave some interactions open (which ranged spells count as "touch attack ranged" for a '
        'myrmidarch, whether a whole Hidden Tarot deck is one piece of ammunition for the arcane pool). Agree them before you build.')
    return a


def build(ref):
    n_arch = len(ref.archetypes('magus'))
    n_arc = len(ref.options('magus-arcana'))
    g = Guide(
        cls='Magus', title='Magus',
        tagline='a tome for the spellblade, crit-fisher and arcane warrior in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        previous_version='MathFinder 1e Magus Guide v1.1.pdf (v1.2: the Eldritch Knight also gains a bonus combat feat at 9th)',
        file_stem='MathFinder 1e Magus Guide',
        classes=['Magus'],
        covers=['Every class feature, spell combat and spellstrike explained, and the Chronicle of Legends capstones',
                f'All {n_arc} magus arcana', f'All {n_arch} archetypes, with what each one replaces',
                'Magus spells 0 to 6th, rated by level', 'Bonus feats at 5th, 11th and 17th; feats by role and feat plans to 20th',
                'Multiclassing and prestige classes', 'Fourteen Build Paths, from the shocking grasp crit-fisher to the eldritch archer',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='magus', arch_cls='magus', cover_motif='sword', has_samples=False,
        cover_topics='Spell Combat · Spellstrike · Arcana · Archetypes · Crit-Fishing · Build Paths',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Magus arcana', 'Spells', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    front.spell_combat(g, ask)
    arcana.arcana(g, ref, ask)
    options.archetypes(g, ref, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community magus guide.',
                         ideas='Ideas for the paths came from the arcana, archetype, spell and prestige class texts; the rules are from the reference files.')
    return g
