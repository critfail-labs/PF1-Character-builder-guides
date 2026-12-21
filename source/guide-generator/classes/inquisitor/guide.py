"""Inquisitor tome v1.1: assembles the chapters into one Guide. v1.0 was the first inquisitor guide; v1.1 adds exploit weakness to the
level tables of the paths that keep it and words the vigilant defender's true vengeance as a change to true judgment.

The inquisitor's class text, table, favored class options and the Chronicle of Legends capstones are in builder-ref text/classes.json
(index 23). Inquisitions are class-option group inquisitor-inquisitions; domains are cleric-domains; the 38 archetypes are in
text/archetypes.json. Deity favored weapons, alignments and portfolios are not in the reference files, so this tome never states them.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, faith, options, feats, spells, more, paths, back

# Inquisitor-only entry kinds. Class features, judgments and capstones link to the Inquisitor class entry (db=Inquisitor).
LOOKUP = {
    'feature': ('class', None),
    'judgment': ('class', None),
    'capstone': ('class', None),
    'inquisition': ('option', 'inquisitor-inquisitions'),
    'domain': ('option', 'cleric-domains'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['deity'] = g.ask_gm('Deity, favored weapon and domains',
        'An inquisitor is proficient with the deity\'s favored weapon and picks a domain (or inquisition) from the deity\'s list. The reference '
        'files do not give deity favored weapons, alignments or domain lists. Agree your deity, its weapon and its domains with your GM; with '
        'approval you can serve an ideal instead and pick any one domain that fits it.')
    a['inquisition'] = g.ask_gm('Inquisitions and deities',
        'Each inquisition names the deities that grant it. Pick one your deity grants, or agree it with your GM if you serve an ideal or a '
        'deity the list does not name.')
    a['races'] = g.ask_gm('Uncommon races',
        'Aasimar, duergar, aphorite, dhampir and other races from bestiaries, regional books or campaign guides need your GM\'s approval at many '
        'tables.')
    a['regional'] = g.ask_gm('Faith- and region-bound archetypes',
        'Several archetypes require one deity (reaper of secrets), a region or a people (royal accuser, exarch, kinslayer, ravener hunter). '
        'They may need a background reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or the Nobility domain) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse and merges several feats. Feats that name a removed feat '
        'need a ruling. Agree replacements before you build.')
    a['teamwork'] = g.ask_gm('Solo tactics and the party',
        'Solo tactics treats allies as having your teamwork feats for your benefit only. Agree with your GM how often allies will stand where '
        'your teamwork feats need them (flanking, adjacent), since a ranged party gets less from them.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is '
        'part of it.')
    a['guns'] = g.ask_gm('Firearms',
        'Firearms are rare or banned in many campaigns. The Gambit treats them as simple weapons at a tenth of the price (R0002). Confirm at any '
        'other table before you take the black powder inquisition.')
    a['grimoire'] = g.ask_gm('The living grimoire\'s holy book and weapon feats',
        'The holy book deals damage as a cold iron light mace and you are proficient with it, but the archetype does not say whether Weapon '
        'Focus, Improved Critical and similar feats chosen for "light mace" or for "holy book" apply to it. Agree the name the feats use before '
        'you take them.')
    a['hexenhammer'] = g.ask_gm('Hexenhammer hexes, feats and pride and penance',
        'Hexcrafter grants witch hexes, but the archetype does not say whether it counts as the hex class feature for Extra Hex or Accursed '
        'Hex. Withering gaze uses the evil eye as a 1st-level witch, whose duration names Intelligence. Pride and penance suspends "domain '
        'abilities": agree whether an inquisition taken in place of a domain is suspended too.')
    return a


def build(ref):
    g = Guide(
        cls='Inquisitor', title='Inquisitor',
        tagline='a tome for the hunter of heretics, the judge and the zealot in MathFinder 1st Edition',
        version='1.4', date='December 2026',
        file_stem='MathFinder 1e Inquisitor Guide',
        classes=['Inquisitor'],
        covers=['Every class feature, judgment and capstone', 'Domains and all 39 inquisitions', 'All 38 archetypes',
                'Teamwork feats and feats by role', 'Feat plans to 20th', 'Inquisitor spells 0 to 6th', 'Multiclassing and prestige classes',
                'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='inquisitor', arch_cls='inquisitor', cover_motif='sword', has_samples=False,
        cover_topics='Judgment · Bane · Teamwork Feats · Inquisitions · Archetypes · Build Paths',
        previous_version='MathFinder 1e Inquisitor Guide v1.3.pdf (v1.4 corrects 20 archetype "replaces" lines, mostly the missing discern lies, and the exact judgments lost)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features, judgments and capstones', 'Domains and inquisitions', 'Archetypes', 'Spells',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    faith.faith(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community inquisitor guide.',
                         ideas='Ideas for the paths came from the archetype, inquisition, domain and prestige class texts; the rules are from the reference files.')
    return g
