"""Paladin tome v1.2: assembles the chapters into one Guide.

v1.2: one-block Build Path layout (generator), Core Rulebook mercy levels printed in Ask Your GM (marked as not in the reference
files), and a new Ask Your GM item on Extra Channel for a hospitaler, linked from the feat row and the Healer path.
v1.1: fixes to the human favored class bonus, Ultimate Mercy, oath of vengeance, undead criticals, the free-hand trap and capstone sources.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, healing, bond, options, feats, spells, more, paths, back

# Paladin-only entry kinds. Class features and capstones link to the Paladin class entry (db=Paladin).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'mercy': ('option', 'paladin-mercies'),
    'oath': ('option', 'paladin-oaths'),
    'bond': ('option', 'paladin-divine-bonds'),
    'mount': ('option', 'companion-druid-companions'),
    'companion-archetype': ('archetype', 'companion'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['code'] = g.ask_gm('The code of conduct',
        'A paladin loses the class\'s powers for a willing evil act or a breach of the code (respect legitimate authority, act with honor, help those '
        'in need, punish those who harm innocents). How strictly it is read varies more than any other rule. Agree it, '
        'and how atonement works, with your GM before play.')
    a['deity'] = g.ask_gm('Deity, favored weapon and domains',
        'The reference files do not give deity favored weapons, alignments or portfolios. Weapon of the Chosen, Hedging Weapons, the Sacred '
        'Servant\'s domain and some archetypes (Sword of Valor, Hidden Name 6\'s Seeker, Silver Champion, Scion of Hidden Unicorn Lord) depend on your '
        'deity. Agree it with your GM.')
    a['mercy_lvl'] = g.ask_gm('Mercy levels',
        'The reference files list every mercy without the paladin level it needs. From the Core Rulebook (not in the reference files), '
        'its mercies come in tiers. 3rd: fatigued, shaken, sickened. 6th: dazed, diseased, staggered. 9th: cursed, exhausted, frightened, '
        'nauseated, poisoned. 12th: blinded, deafened, paralyzed, stunned. Mercies from other books set their own level: check the book, or '
        'agree with your GM, before you plan them.')
    a['races'] = g.ask_gm('Uncommon races',
        'Aasimar, nagaji, duskwalker, shabti, wyrwood, wayang, wyvaran and other races from bestiaries, regional books or campaign guides need '
        'your GM\'s approval at many tables.')
    a['regional'] = g.ask_gm('Regional and faith-bound options',
        'Archetypes, oaths and prestige classes tied to a deity, a region or an order (Hidden Name 884 Enforcer, Sword of Valor, Oath of the '
        'Skyseeker, the Hidden Order Knights, the Hidden Watch Knights) may need a background reason or GM approval.')
    a['leadership'] = g.ask_gm('Leadership',
        'Leadership (from The Boss capstone) is banned or limited at many tables. Ask first.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Combat Expertise and Weapon Finesse and merges or changes several feats. Furious Focus, Dazing Assault and '
        'other feats that name a removed feat need a ruling. Agree replacements before you build.')
    a['mount_slots'] = g.ask_gm('Item slots and spells for a mount',
        'Which magic item slots a bonded mount can use, and whether spells that target an animal companion also work on it, are GM calls in '
        'places. Agree them before you buy gear for your steed.')
    a['stamina'] = g.ask_gm('Unchained stamina',
        'Combat Stamina and the stamina tricks are an optional Unchained system. The Gambit uses Unchained (R0004), but confirm that stamina is '
        'part of it.')
    a['guns'] = g.ask_gm('Firearms',
        'Firearms are rare or banned in many campaigns. The Gambit treats them as simple weapons at a tenth of the price (R0002), which makes '
        'the Holy Gun easy to run there. Confirm at any other table.')
    a['hosp_channel'] = g.ask_gm('Extra Channel on a hospitaler',
        'Extra Channel gives two more channels a day, and its Special gives a paladin four more lay on hands uses that can only channel. A '
        'hospitaler channels from its own pool (3 + Cha a day) without spending lay on hands, so neither reading fits cleanly. Agree with your '
        'GM whether the feat adds two uses to the hospitaler\'s pool (the likely reading) or four lay on hands uses.')
    return a


def build(ref):
    g = Guide(
        cls='Paladin', title='Paladin',
        tagline='a tome for the holy warrior, the healer and the mounted knight in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Paladin Guide',
        classes=['Paladin'],
        covers=['Every class feature and capstone', 'Smite evil, lay on hands and every mercy', 'Divine bond: weapon, mount and the spirit bonds',
                'The paladin mount list, rated, and companion archetypes', 'All 15 oaths', 'All 47 archetypes', 'Paladin spells 1st to 4th',
                'Feats by role and feat plans to 20th', 'Multiclassing and prestige classes', 'Twelve Build Paths',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='paladin', arch_cls='paladin', cover_motif='sword', has_samples=False,
        cover_topics='Smite Evil · Lay on Hands · Mercies · Divine Bond · Oaths · Archetypes · Build Paths',
        previous_version="MathFinder 1e Paladin Guide v1.2.pdf (v1.3 adds channel positive energy and aura of justice to what the Gray Paladin replaces; v1.2 uses the one-block Build Path layout, prints the Core Rulebook mercy levels in Ask Your GM, and adds an Ask Your GM item on Extra Channel for a hospitaler)",
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Smite evil, lay on hands and mercies', 'Divine bond and the mount', 'Oaths',
                            'Archetypes', 'Spells', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    healing.lay_on_hands(g, ask)
    bond.divine_bond(g, ask)
    bond.oaths(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community paladin guide.',
                         ideas='Ideas for the paths came from the archetype, oath, mercy and prestige class texts; the rules are from the reference files.')
    return g
