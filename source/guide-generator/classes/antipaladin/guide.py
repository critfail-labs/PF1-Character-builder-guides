"""Antipaladin tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier antipaladin guide).

The antipaladin is an alternate class of the paladin (Advanced Player's Guide). Its class text, table, favored class options and the
Chronicle of Legends capstones are in builder-ref text/classes.json; its nine archetypes are in text/archetypes.json.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, corruption, options, feats, spells, more, paths, back

# Antipaladin-only entry kinds. Class features, cruelties, boons and capstones link to the Antipaladin class entry (db=Antipaladin).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'cruelty': ('class', None),
    'boon': ('class', None),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['evil'] = g.ask_gm('An evil character in the party',
        'An antipaladin must be chaotic evil (lawful evil for the tyrant, any evil for the insinuator) and avoids good companions. Many tables '
        'don\'t allow evil player characters, or need a reason the party works together. Agree it before you build one.')
    a['code'] = g.ask_gm('The code of conduct',
        'An altruistic good act or a breach of the code costs every class feature except proficiencies. How strictly it is read varies by '
        'table.')
    a['patron'] = g.ask_gm('Patron, favored weapon and fiendish servants',
        'The reference files do not give deity favored weapons, alignments or portfolios, yet several archetypes, feats and prestige classes '
        'need a particular patron. Agree yours with your GM.')
    a['servant'] = g.ask_gm('The fiendish servant',
        'The servant is a chaotic evil creature or fiendish animal from summon monster III (rising to IX) that lasts until it dies. Settle '
        'which creatures are allowed at 5th level.')
    a['races'] = g.ask_gm('Uncommon races',
        'Races from bestiaries, regional books or campaign guides need your GM\'s approval at many tables.')
    a['regional'] = g.ask_gm('Regional and faith-bound options',
        'The rough rampager (Hidden World-Eater), seal-breaker (the Hidden Tyrant King) and some prestige classes are tied to MathFinder World faiths and orders.')
    a['leadership'] = g.ask_gm('Leadership',
        'Leadership (from The Boss capstone) is banned or limited at many tables, and an antipaladin may only accept chaotic evil followers.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse; feats that name a removed feat need a ruling.')
    a['self_heal'] = g.ask_gm('Healing an antipaladin',
        'The antipaladin has no cure spells. Whether a knight of the sepulcher (healed by negative energy) heals themself with their own touch '
        'of corruption is not stated.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is '
        'part of it.')
    a['interactions'] = g.ask_gm('Class feature interactions',
        'How a fearmonger delivers cruelties without touch of corruption, and whether Extra Channel (its Special line names only the paladin) '
        'works for an antipaladin, are not stated.')
    return a


def build(ref):
    g = Guide(
        cls='Antipaladin', title='Antipaladin',
        tagline='a tome for the fallen knight, the tyrant and the plague-bearer in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Antipaladin Guide',
        classes=['Antipaladin'],
        covers=['Every class feature and capstone', 'Smite good, touch of corruption and every cruelty', 'Channel negative energy',
                'Fiendish boon: the weapon and the servant', 'All 9 archetypes', 'Antipaladin spells 1st to 4th',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Thirteen Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='antipaladin', arch_cls='antipaladin', cover_motif='sword', has_samples=False,
        cover_topics='Smite Good · Touch of Corruption · Cruelties · Fiendish Boon · Archetypes · Build Paths',
        previous_version="MathFinder 1e Antipaladin Guide v1.2.pdf (v1.3 gives the Black Arrow bow-legal weapon properties, lists Extra Lay On Hands in the Smiling Tyrant's feats and names Deadly Aim in the EitR ask item; v1.2 adds three Build Paths, for thirteen in all; v1.1 fixed the capstone sources, the cruelty count, the Dread Vanguard's 12th level, the kitsune favored class note, two path level tables and a 4th-level spell that needed more Charisma, added an Ask Your GM item for feature interactions, and kept each Build Path on one page)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Smite good, touch of corruption and cruelties', 'Channel negative energy',
                            'Fiendish boon', 'Archetypes', 'Spells', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    corruption.touch_of_corruption(g, ask)
    corruption.fiendish_boon(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community antipaladin guide.',
                         ideas='Ideas for the paths came from the archetype, cruelty and prestige class texts; the rules are from the reference files.')
    return g
