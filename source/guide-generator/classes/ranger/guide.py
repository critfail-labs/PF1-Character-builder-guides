"""Ranger tome v1.0: assembles the chapters into one Guide. New in this release (there was no earlier ranger guide)."""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, styles, bond, options, feats, spells, more, paths, back

# Ranger-only entry kinds. Class features and capstones link to the Ranger class entry (db=Ranger).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'style': ('option', 'ranger-combat-styles'),
    'trap': ('option', 'ranger-traps'),
    'companion': ('option', 'companion-druid-companions'),
    'companion-archetype': ('archetype', 'companion'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['races'] = g.ask_gm('Uncommon races',
        'Kasatha, vanara, tengu, strix, vine leshy and other races printed in bestiaries or regional books need your GM\'s approval at many tables, '
        'and so do options locked to them (the Bow Nomad needs four arms).')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or Monstrous Companion) is banned or limited at many tables. Ask first.')
    a['faithful'] = g.ask_gm('Faithful combat styles',
        'The faithful styles from Hidden Middle Sea Combat are named for deities. The reference files give only their feat lists, so whether you must '
        'worship that deity, and how strictly, is up to your GM.')
    a['eitr'] = g.ask_gm('Style lists under The Elephant in the Room',
        'EitR rewrites only the archery and two-weapon style lists. Every other style, and archetype bonus-feat lists, may name feats EitR removes '
        '(Power Attack, Deadly Aim, Combat Expertise, Improved Bull Rush, Improved Sunder). Agree replacements, such as Powerful Maneuvers, '
        'before you build.')
    a['traps'] = g.ask_gm('Ranger trap details',
        'Some general trap rules (how many traps can be active, setting a trap in an occupied square, how extraordinary and supernatural traps '
        'differ) are not in the reference files. Agree them before you build a trapper.')
    a['enemies'] = g.ask_gm('Which favored enemies matter',
        'Favored enemy is only as good as the creatures you meet. Ask your GM which creature types are common in the campaign before you pick, '
        'without asking for spoilers.')
    a['slots'] = g.ask_gm('Item slots for companions',
        'Which magic item slots a companion with an odd body (a snake, a bird, a fish) can use is a GM call. Agree it before buying gear for one.')
    a['regional'] = g.ask_gm('Regional and organization options',
        'Archetypes and prestige classes tied to a region or order (Hidden Name 170, Hidden Forest Rebels, Sable Company, the Hidden Order Knights, the Hidden Lantern Bearer) '
        'may need a background reason or GM approval.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is part of it.')
    a['menagerie'] = g.ask_gm('Several companions',
        'A beast master can split its effective druid level across several companions. Each one takes a turn, which slows play; agree a practical limit.')
    a['deity'] = g.ask_gm('Divine tracker deity, weapon and blessings',
        'A divine tracker\'s weapon proficiency and blessings come from its deity. Deity favored weapons are not in the reference files, so agree '
        'your deity\'s weapon and blessings with your GM.')
    return a


def build(ref):
    g = Guide(
        cls='Ranger', title='Ranger',
        tagline='a tome for the archer, beast companion and wilderness hunter in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Ranger Guide',
        classes=['Ranger'],
        covers=['Every class feature and capstone', 'All 29 combat styles', 'Favored enemies, favored terrains and hunter\'s bond',
                'The ranger companion list, rated, and companion archetypes', 'All 62 archetypes', 'All 41 ranger traps and the hunter\'s tricks',
                'Ranger spells 1st to 4th', 'Feats by style and feat plans to 20th', 'Multiclassing and prestige classes', 'Twelve Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='ranger', arch_cls='ranger', cover_motif='leaf', has_samples=False,
        cover_topics='Combat Styles · Favored Enemy · Animal Companions · Traps · Archetypes · Build Paths',
        previous_version="MathFinder 1e Ranger Guide v1.2.pdf (v1.3 adds improved quarry to what the Hidden Name 170 Archer replaces and favored terrain to the Hidden Forest Rebels Irregular's, and corrects the Abundant Ammunition note (no special materials); v1.2 tags the Chronicle of Legends capstones with that book and quotes the Skirmisher and Trapper texts that bar spell trigger and spell completion items; v1.1 fixed the Trapper's trap names, the Point-Blank Master level note, the wand rule for skirmishers and trappers, the quarry wait after a kill and the Mammoth Rider entry level)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Favored enemies and terrains', 'Companions', 'Archetypes', 'Ranger traps and hunter\'s '
                            'tricks', 'Spells', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    styles.combat_styles(g, ask)
    bond.hunters_bond(g, ask)
    bond.companions(g, ask)
    options.archetypes(g, ask)
    styles.traps_and_tricks(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community ranger guide.',
                         ideas='Ideas for the paths came from the style, archetype, trap and prestige class texts; the rules are from the reference files.')
    return g
