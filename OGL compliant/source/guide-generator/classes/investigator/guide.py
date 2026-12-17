"""Investigator tome v1.0: assembles the chapters into one Guide. The first investigator guide.

The investigator's class text, table, favored class options, official FAQ and the Chronicle of Legends capstones are in builder-ref
text/classes.json (core class index 24; dump in /tmp/inv/class.txt). Talents are class-option group investigator-talents; the alchemist
discoveries an investigator may take are in alchemist-discoveries and the rogue talents in rogue-talents. The 37 archetypes are in
text/archetypes.json. The extract list is spell class 'investigator' (the alchemist formula list, 1st to 6th level).
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, talents, options, feats, spells, more, paths, back

# Investigator-only entry kinds. Class features and capstones link to the Investigator class entry (db=Investigator).
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'talent': ('option', 'investigator-talents'),
    'discovery': ('option', 'alchemist-discoveries'),   # the ten discoveries the alchemist discovery talent opens
    'rtalent': ('option', 'rogue-talents'),             # the rogue talents the rogue talent talent opens
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['mutagen'] = g.ask_gm('The mutagen discovery on an investigator',
        'The alchemist discovery talent lets you take mutagen, which "gives the alchemist the mutagen class ability", and you use your investigator '
        'level as your alchemist level to qualify. The text does not say outright that your investigator level sets the mutagen\'s duration '
        '(10 minutes per alchemist level) and its DC. Most tables read it that way: confirm it.')
    a['infusion'] = g.ask_gm('Infused extracts of personal spells',
        'Official\'s FAQ says an infusion of a personal-range formula (true strike, for example) can be drunk by someone else, and adds that the design '
        'team may close this loophole. Agree whether your table allows it.')
    a['wands'] = g.ask_gm('Wands, staves and scrolls',
        'Official\'s FAQ says investigators cannot use spell trigger items through their class: the sentence the alchemist has was left out on purpose. '
        'You can still use them with Use Magic Device. Talents such as occult dungeoneer and the whole time grant spell-trigger use for a few named '
        'spells; agree how they read with the FAQ.')
    a['firearms'] = g.ask_gm('Firearms in the campaign',
        'The steel hound and the firearm training rogue talent need guns. Whether firearms exist, and whether they are early or advanced, is a '
        'campaign choice.')
    a['luck'] = g.ask_gm('Sleuth\'s luck "while on an investigation"',
        'A sleuth regains luck from natural 20s on Knowledge or Sense Motive and from inspiration rolls of 6 or more, but only while actively '
        'investigating; the GM decides which rolls qualify. Agree what counts before the sleuth relies on it.')
    a['regional'] = g.ask_gm('Setting-bound archetypes',
        'Several archetypes belong to a place or group: the jinyiwei (Lung Wa), the Hidden Name 160 demolitionist, the Hidden Law Monitor arbiter, the guardian of '
        'immortality (Hidden Elixir Land), the Hidden University City inspector and the cryptid scholar (Hidden Gothic Kingdom), the antiquarian (Hidden Ancient Imperium). Check that the campaign will use them.')
    a['races'] = g.ask_gm('Uncommon races',
        'Catfolk, ratfolk, kitsune, tengu, samsaran, duskwalker and other races from bestiaries, regional books or campaign guides need your GM\'s '
        'approval at many tables.')
    a['chymist'] = g.ask_gm('Investigators and the master chymist',
        'The master chymist needs the mutagen class feature and the feral mutagen or infuse mutagen discovery. An investigator can take mutagen '
        'through a talent but not the other two discoveries, so as written an investigator does not qualify. Agree it first if you want the route.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Weapon Finesse (finesse weapons use Dexterity to hit by default), Power Attack, Deadly Aim, Combat Expertise and the Improved '
        'maneuver feats, and merges Mobility into Dodge. Fencing Grace still names Weapon Finesse, and the Improved Dirty Trick line has no clear '
        'replacement. Agree each one before you build.')
    return a


def build(ref):
    g = Guide(
        cls='Investigator', title='Investigator',
        tagline='a tome for the alchemist detective who solves every mystery in MathFinder 1st Edition',
        version='1.2', date='December 2026',
        file_stem='MathFinder 1e Investigator Guide',
        classes=['Investigator'],
        covers=['Every class feature and capstone', 'Inspiration and studied combat', 'All investigator talents, rated',
                'The alchemist discoveries and rogue talents you can take', 'All 37 archetypes', 'Feats by role; feat plans to 20th',
                'Extracts 1st to 6th', 'Multiclassing and prestige classes', 'Fourteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)',
                'Gambit house rules'],
        spell_list='investigator', arch_cls='investigator', cover_motif='book', has_samples=False,
        cover_topics='Inspiration · Studied Strike · Talents · Extracts · Archetypes · Build Paths',
        previous_version='MathFinder 1e Investigator Guide v1.1.pdf (v1.2 completes the "replaces" lines of the Jinyiwei, Natural Philosopher and Toxin Codexer)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Investigator talents', 'Archetypes', 'Extracts', 'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    talents.talents(g, ask)
    talents.discoveries(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings.',
                         ideas='Ideas for the paths came from the class, talent, archetype, feat and prestige class texts; the rules are from the reference files.')
    return g
