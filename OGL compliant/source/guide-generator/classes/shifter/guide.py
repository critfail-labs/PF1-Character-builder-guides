"""Shifter tome v1.0: assembles the chapters into one Guide. The first shifter guide.

The shifter's class text, table, favored class options, alternate natural attacks and the Chronicle of Legends capstones are in builder-ref
text/classes.json (index 167, with four official FAQ entries). That text already carries the Ultimate Wilderness errata the FAQs announced
(wild shape in hours a day, shifter's fury at 6th, a thousand faces and timeless body at 18th, final aspect at will, claws that count as
magic at 3rd). Aspects are class-option group shifter-aspects; the 14 archetypes are in text/archetypes.json. The shifter casts no spells.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, aspects, options, feats, more, paths, back

# Shifter-only entry kinds. Class features and capstones link to the Shifter class entry (db=Shifter).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'aspect': ('option', 'shifter-aspects'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['armor'] = g.ask_gm('Armor, bracers and defensive instinct',
        'Defensive instinct adds your Wisdom bonus to AC only while you wear no armor and carry no shield (half of it in nonmetal armor). '
        'Bracers of armor and mage armor give an armor bonus without being armor, and the class text does not say whether they count as '
        '"armored". Agree it before you buy bracers.')
    a['natural'] = g.ask_gm('Claws, weapons and natural attacks',
        'Shifter claws are primary natural attacks, secondary when used beside a weapon in the other hand. How many claws you get in a form '
        'with no claws, which natural attacks of a major form can take your shifter claws damage, and how alternate natural attacks change '
        'damage types are read differently at some tables. The tome follows the class text: confirm the full-attack line of your form.')
    a['forms'] = g.ask_gm('Major forms and missing statistics',
        'A major form gives only the abilities it lists plus the size changes of beast shape II (or vermin shape II); a form with no listed '
        'land speed uses 30 feet (official FAQ). Aspects from Heroes of MathFinder World and Wilderness Origins (boar, crocodile, elephant, giant wasp, '
        'horse, lion, peafowl, snapping turtle and others) are not in Ultimate Wilderness; check that they are allowed.')
    a['regional'] = g.ask_gm('Setting-bound archetypes and races',
        'The holy beast needs a deity and Hidden Eastern Empire flavor; the style shifter comes from Hidden Far East\'s martial schools; races from bestiaries, '
        'regional books or campaign guides need approval at many tables.')
    a['deity'] = g.ask_gm('Deities and the holy beast',
        'A holy beast must worship a deity and picks an aligned claw type within one step of the deity\'s alignment. The reference files do not '
        'list deity alignments or sacred animals: agree them with your GM.')
    a['ooze'] = g.ask_gm('Oozemorph items and forms',
        'The oozemorph has no item slots in its ooze form; official\'s FAQ lets it carry attuned items in its mass and equip them when it takes a '
        'humanoid form. Agree how your table handles donning armor, held items and polymorph limits before you build one.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Weapon Finesse, Combat Expertise, Mobility and Improved Unarmed Strike, and folds the trip feats into Deft '
        'Maneuvers. Shifter\'s Edge names Weapon Finesse and Feral Combat Training names Improved Unarmed Strike: agree what they need before '
        'you build.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some traits and items were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    return a


def build(ref):
    g = Guide(
        cls='Shifter', title='Shifter',
        tagline='a tome for the clawed warrior who wears the shapes of the wild in MathFinder 1st Edition',
        version='1.1', date='December 2026',
        file_stem='MathFinder 1e Shifter Guide',
        classes=['Shifter'],
        covers=['Every class feature and capstone', 'Shifter claws and alternate natural attacks', 'All 30 aspects, minor and major forms',
                'Wild shape and chimeric aspects', 'All 14 archetypes', 'Natural attack and wild shape feats; feat plans to 20th',
                'Multiclassing and prestige classes', 'Fifteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        arch_cls='shifter', cover_motif='leaf', has_samples=False,
        cover_topics='Claws · Aspects · Wild Shape · Chimeric Forms · Archetypes · Build Paths',
        previous_version='MathFinder 1e Shifter Guide v1.0.pdf (v1.1 corrects the defensive instinct trap (a nonmetal shield halves the Wisdom bonus, it does not remove it) and the wolverine major form\'s bite (1d6))',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Aspects and major forms', 'Archetypes', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    aspects.claws(g, ask)
    aspects.aspects(g, ask)
    aspects.wild_shape(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community shifter guide.',
                         ideas='Ideas for the paths came from the class, aspect, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
