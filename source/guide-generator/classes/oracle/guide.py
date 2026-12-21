"""Oracle tome v1.0: assembles the chapters into one Guide. The first oracle guide.

The oracle's class text, tables, favored class options, FAQs and the Chronicle of Legends capstones are in builder-ref text/classes.json
(index 39). Mysteries are class-option group oracle-mysteries (revelations live inside each mystery's text, so a revelation row links to
its mystery with db=); curses are oracle-curses; the 26 archetypes are in text/archetypes.json. Mystery deity lists are not used.
"""
from guidegen.dsl import Guide
from guidegen import chapters
from . import front, mysteries, options, feats, spells, more, paths, back

# Oracle-only entry kinds. Class features and capstones link to the Oracle class entry (db=Oracle); a revelation links to its mystery.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'mystery': ('option', 'oracle-mysteries'),
    'revelation': ('option', 'oracle-mysteries'),
    'curse': ('option', 'oracle-curses'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['wisdom'] = g.ask_gm('Charisma for Wisdom-keyed spells',
        'Cleric spells written before the oracle existed name Wisdom ([[Spiritual Weapon]], [[Spiritual Ally]] and others). As written an '
        'oracle uses Wisdom for them; official calls letting an oracle use Charisma instead a perfectly reasonable house rule. Agree which your '
        'table uses before you spend a spell known on one.')
    a['curse'] = g.ask_gm('Curses at the table',
        'A curse is a roleplaying hook as much as a rule. Several (lich, vampirism, site-bound, song-bound, wrecking mysticism, god-meddled) '
        'need a campaign that fits them or a race the curse names. Agree how your GM will run your curse, and how often it will bite.')
    a['races'] = g.ask_gm('Uncommon races',
        'Aasimar, ifrit, sylph, nagaji, samsaran, merfolk and other races from bestiaries, regional books or campaign guides need your GM\'s '
        'approval at many tables.')
    a['regional'] = g.ask_gm('Region- and people-bound options',
        'Several archetypes are tied to a people or a place (ancient lorekeeper, Hidden Sultanate prophet, ocean\'s echo, Pei Zin practitioner, '
        'inerrant voice, shigenjo) and some mysteries to an organization or a region (Hidden Five-Claw Order, juju, spellscar, outer rifts). They may need a '
        'background reason or GM approval.')
    a['deity'] = g.ask_gm('Deities for prestige classes',
        'An oracle needs no deity, but the Evangelist, Exalted and Divine Scion do, and they need the deity\'s alignment and sometimes its '
        'favored weapon. The reference files do not give deity alignments or weapons: agree them with your GM.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (from The Boss capstone or a feat) is banned or limited at many tables.')
    a['eitr'] = g.ask_gm('Feats under The Elephant in the Room',
        'EitR removes Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse and merges several feats. Feats that name a removed feat '
        'need a ruling. Agree replacements before you build.')
    a['pfs'] = g.ask_gm('Options with only a Society ruling',
        'The ascetic mystery prints no final revelation; a MathFinder Society clarification gives it the monk\'s perfect self, but that is '
        'not errata. The seeker archetype comes from a Society book. Agree both with your GM.')
    a['undead'] = g.ask_gm('Animating and commanding undead',
        '[[Animate Dead]], [[Create Undead]] and [[Desecrate]] carry the evil descriptor. Whether a non-evil oracle may cast them, and how '
        'many undead your table will let you keep, are table rulings. Agree both before you build a necromancer.')
    return a


def build(ref):
    g = Guide(
        cls='Oracle', title='Oracle',
        tagline='a tome for the cursed prophet, the battle seer and the healer touched by the gods in MathFinder 1st Edition',
        version='1.3', date='December 2026',
        file_stem='MathFinder 1e Oracle Guide',
        classes=['Oracle'],
        covers=['Every class feature and capstone', 'All 34 mysteries, and the best revelations', 'All 41 curses',
                'All 26 archetypes', 'Feats by role and feat plans to 20th', 'Cleric spells 0 to 9th, as an oracle learns them',
                'Multiclassing and prestige classes', 'Thirteen Build Paths', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='cleric', arch_cls='oracle', cover_motif='book', has_samples=False,
        cover_topics='Mysteries · Revelations · Curses · Spells Known · Archetypes · Build Paths',
        previous_version='MathFinder 1e Oracle Guide v1.2.pdf (v1.3 says Eagle\'s Splendor gives no extra bonus spells, and adds the 15th-level revelation to the Seeker\'s and the final revelation to the Divine Numerologist\'s replaced features; v1.2 adds three Build Paths, for thirteen in all, and fits the cover tagline; v1.1 has the Wild Herald take friend to the animals at 1st so its summon nature\'s ally spells work from the start, and completes three Feats lines)',
        community_sources=[],
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Class features and capstones', 'Mysteries, revelations and curses', 'Archetypes', 'Spells',
                            'Races and traits', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    mysteries.mysteries(g, ask)
    mysteries.curses(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='This tome has no community ratings: the reference library holds no community oracle guide.',
                         ideas='Ideas for the paths came from the mystery, revelation, curse, archetype and prestige class texts; the rules are from the reference files.')
    return g
