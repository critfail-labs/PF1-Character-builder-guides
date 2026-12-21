"""Bard tome v2.0: assembles the chapters into one Guide."""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, performance, options, feats, spells, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
V11_JSON = os.path.join(HERE, 'data', 'bard-v1.1-builds.json')
# Community ratings, extracted with tools/tools_community.py from the guides in Reference files/guides/community/classes/bard.
COMMUNITY = [('Iluzry', os.path.join(HERE, 'data', 'community-iluzry.json')),
             ('Treantmonk', os.path.join(HERE, 'data', 'community-treantmonk.json'))]

# Bard-only entry kinds. Class features, performances and versatile performance picks link to the Bard class entry (db=Bard).
LOOKUP = {
    'feature': ('class', None),
    'performance': ('class', None),
    'perform': ('class', None),
    'versatile': ('option', 'bard-adv-versatile-performances'),
    'masterpiece': ('option', 'bard-masterpieces'),
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('race', 'hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['eitr'] = g.ask_gm('Finesse feats when EitR removes Weapon Finesse',
        'The Elephant in the Room removes Weapon Finesse, but Dervish Dance, Fencing Grace and Slashing Grace still list it as a prerequisite. '
        'The usual ruling is that the prerequisite is met. Agree it before you build a dervish, duelist or Archaeologist with a rapier.')
    a['advvp'] = g.ask_gm('Advanced versatile performances',
        'Blood of the Beast\'s advanced versatile performances (Masterpiece, Expanded Versatility, Martial Performance) are in the reference files, but the '
        'rule for when a bard may take one is not. The usual reading is in place of a versatile performance pick from 6th level. Confirm before you plan on one.')
    a['obedience'] = g.ask_gm('Evangelist and Deific Obedience',
        'The Evangelist needs a deity and its Deific Obedience feat, and each deity grants different boons. Agree the deity, and how often the daily '
        'obedience is checked, before you plan the prestige class.')
    a['undead'] = g.ask_gm('Raising and keeping undead',
        'Dance of the dead and other animation effects raise undead, which slows play and may clash with your alignment or party. Agree how many you can '
        'control and whether they act on your turn.')
    assert a['race'] == 1, a
    return a


def samples(g, ask):
    chapters.samples(
        g, V11_JSON,
        'Orrin Vale is a core maestro built to the project standard (25 RP race, 25-point buy, 108,000 gp at 12th and 880,000 gp at 20th).',
        [
            ['Start [[Inspire Courage]], then [[Haste]] in round 1. From 7th, the performance is a move action: both in one turn.',
             '[[Hold Person]] and [[Confusion]] on the biggest threat once the party is buffed; [[Saving Finale]] when an ally fails a key save.',
             f'Crafting saves about half the gear budget; some items need a spell the bard lacks (+5 DC, Ask Your GM #{ask["crafting"]}).'],
            ['Quickened [[Haste]] from the rod plus [[Irresistible Dance]] or [[Brilliant Inspiration]] in round 1.',
             'Swift-action performance from 13th leaves your move action free; Discordant Voice adds 1d6 sonic to every ally hit.'],
        ])


def build(ref):
    g = Guide(
        cls='Bard', title='Bard',
        tagline='a tome for the party\'s voice in MathFinder 1st Edition',
        version='2.3', date='December 2026',
        file_stem='MathFinder 1e Bard Guide',
        classes=['Bard'],
        covers=['Every bardic performance', 'Versatile performance and skills', 'All 68 bardic masterpieces', 'All 73 archetypes',
                'Feats by role, with plans to 20th', 'Spells 0 to 6th', 'Thirteen Build Paths', 'Sample builds at 12th and 20th',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='bard', arch_cls='bard', cover_motif='book',
        cover_topics='Performances · Masterpieces · Archetypes · Feats · Spells · Build Paths',
        previous_version='MathFinder 1e Bard Guide v2.2.pdf (v2.3 fixes two archetype Replaces entries (Watersinger, Hidden Sun Goddess Dervish) and notes that Song of Extinction is learned only from its artifact; v2.2 fixes the cantrips line: a bard knows 4 to 6 cantrips and casts them at will, not unlimited cantrips; v2.1 fixed the ability arrays and Build Path scores, a path that took Greater Spell Focus before Spell Focus, and a level-19 pick; v2.0 replaced the Bard Guide v1.1)',
        community_sources=COMMUNITY,
        community_note="Grey community ratings are from Iluzry's bard guide (x/5) and Treantmonk's core-rules bard guide (stars, spells only).",
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Spell choices and spell ratings', 'Bardic performances and masterpieces', 'Performance and spellcasting feats',
                            'Archetypes', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g)
    front.class_features(g, ref)
    performance.performance(g, ask)
    performance.versatile(g, ask)
    performance.masterpieces(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    spells.spells(g, ask)
    more.multiclass(g, ask)
    more.gear(g)
    paths.build_paths(g, ask)
    samples(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community="Grey community ratings come from Iluzry's and Treantmonk's bard guides in the reference library; they are opinions, shown beside this tome's own ratings.",
                         ideas='Ideas for the paths came from the previous Bard guide (v1.1) and the archetype and masterpiece texts; the rules are from the reference files.')
    return g
