"""Wizard tome v2: assembles the chapters into one Guide."""
import json, os

from guidegen.dsl import Guide
from . import front, options, feats, spells, more, paths, back

# Chronicle of Legends capstones link to the Wizard class entry (db=Wizard), where builder-ref keeps them.
LOOKUP = {'capstone': ('class', None)}

HERE = os.path.dirname(os.path.abspath(__file__))
V11_JSON = os.path.join(HERE, 'data', 'wizard-v1.1-builds.json')


def ask_items(g):
    """Ask Your GM items. Order matters: discoveries rows use ask=3, gear uses ask=6 and ask=7."""
    a = {}
    a['race'] = g.ask_gm('Custom races and the level-12 standard',
        'The sample builds use a 25 RP custom race with the Advanced ability score quality, which needs the advanced or monstrous power level. Confirm custom races at any other table.')
    a['hp'] = g.ask_gm('Hit points',
        'RAW hit points are rolled. The samples show the d6 average rounded down (RAW) and the Gambit HOUSE RULE value (average rounded up after 1st). Confirm which your table uses.')
    a['discoveries'] = g.ask_gm('Arcane discoveries in place of feats',
        'The access rule (a discovery in place of a feat or wizard bonus feat) is in Ultimate Magic but not in the reference files. Confirm your table allows it.')
    a['contingency'] = g.ask_gm('Contingent dimension door',
        'Contingency needs a companion spell that affects you. Most tables allow dimension door; agree the trigger and destination in advance.')
    a['crafting'] = g.ask_gm('Crafting time and discounts',
        'The level-12 standard ignores crafting time. In a normal campaign crafting takes 1 day per 1,000 gp of price; agree how much downtime you get and whether crafted items cost half price.')
    a['headband'] = g.ask_gm('Headband skills',
        'A headband of vast intelligence grants ranks in skills fixed when it is made. Agree the skills when you buy or craft it.')
    a['amulet'] = g.ask_gm('Bonded amulet enhancement',
        'A wizard can enchant a bonded object as if he had the creation feat. An amulet of natural armor needs barkskin, which is not on the wizard list: +5 crafting DC.')
    a['natural'] = g.ask_gm('Natural-weapon feats in polymorph forms',
        'Feats such as Improved Natural Attack and Multiattack need natural weapons when you take them. A wizard has them only while polymorphed. Agree whether you can take them (and use them) for your forms.')
    a['gun'] = g.ask_gm('Firearms in your campaign',
        'Firearms availability is a campaign choice (Ultimate Combat). The Spellslinger path needs guns in the setting; at Gambit they are simple weapons at a tenth of the price (HOUSE RULE).')
    a['asa'] = g.ask_gm('Arcane Strike and spell-like gish rulings',
        'The Eldritch Knight and Arcane Trickster paths lean on rulings about which spells can be delivered by weapon or sneak attack. Agree on them before you build.')
    a['undead'] = g.ask_gm('Raising and keeping undead',
        'Animate dead is an evil spell, and undead minions can slow play. Agree alignment rules, how many minions you can control and whether they act on your turn.')
    a['illusion'] = g.ask_gm('Adjudicating illusions',
        'Illusions depend on the GM: when a creature interacts with one, what counts as interacting, and how a figment can be disbelieved. Agree a working rule before you play an illusionist.')
    assert a['discoveries'] == 3 and a['headband'] == 6 and a['amulet'] == 7, a
    return a


def samples(g, ask):
    c = g.chapter('Sample Builds', 'A finished wizard at 12th and 20th level, as the builder shows it', key='samples')
    c.p('Maelis Corvane is a teleportation-school controller built to the project standard (25 RP race, 25-point buy, 108,000 gp at 12th '
        'and 880,000 gp at 20th). Load either build in the character builder from its Start tab. For other builds, start from a Build Path.', 'small')
    with open(V11_JSON, encoding='utf-8') as fh:
        builds = json.load(fh)
    g.builds = builds
    tactics12 = [
        'Open with a control spell (**[[Black Tentacles]]**, **[[Slow]]** or **[[Wall of Stone]]**) on the clump of enemies; save single-target spells for what gets through.',
        'Use the teleportation school\'s shift to get out of reach rather than casting defensively in melee.',
        f'Contingent dimension door (Ask Your GM #{ask["contingency"]}) is the panic button: agree the trigger in advance.',
    ]
    tactics20 = [
        'Quickened control plus a standard-action save-or-suck each round; the bonded object holds the spell you need once a day.',
        'Pre-cast the long-duration defences each morning; spend the first round on the biggest threat, not the biggest group.',
    ]
    for b, t in zip(builds, (tactics12, tactics20)):
        c.sample(b, t)


def build(ref):
    g = Guide(
        cls='Wizard', title='Wizard',
        tagline='a tome for the arcane school master in MathFinder 1st Edition',
        version='2.3', date='December 2026',
        file_stem='MathFinder 1e Wizard Guide',
        classes=['Wizard'],
        covers=['Every arcane school and focused school', 'All 35 archetypes', 'Every arcane discovery',
                'Feats by role, with plans to 20th', 'Spells 0 to 9th', 'Fifteen Build Paths',
                'Sample builds at 12th and 20th', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='wizard', arch_cls='wizard',
        cover_topics='Schools · Archetypes · Discoveries · Feats · Spells · Build Paths',
        previous_version="MathFinder 1e Wizard Guide v2.2.pdf (v2.3 rates the mnemonic vestment 1, since it works only for spontaneous casters, and gives the robe of the archmagi its real numbers; v2.2 adds the Chronicle of Legends capstones a wizard may take, tags the focused schools with their own books and corrects what the foresight school replaces; v2.1 fixed the ability arrays and four Build Path scores, Spell Specialization without Spell Focus, Arcane Strike before any arcane spells, the multiclass paths' level order and the Mystic Theurge's spell levels; v2.0 replaced the Wizard Guide v1.1)",
        community_note="Grey community ratings are from Iluzry's and Professor Q's wizard guides.",
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Spell choices and spell ratings', 'Arcane schools, bond and discoveries',
                            'Metamagic and item creation feats (their Core prerequisites are unchanged)',
                            'Archetypes', 'Gear'],
    )
    g.chapter('Contents', '', key='contents', numbered=False, in_json=False)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g)
    front.class_features(g, ref)
    options.schools(g)
    options.bond(g)
    options.discoveries(g)
    options.archetypes(g)
    feats.feats(g, ask)
    spells.spells(g)
    more.multiclass(g, ask)
    more.gear(g)
    paths.build_paths(g, ask)
    samples(g, ask)
    back.faqs(g)
    back.traps(g)
    back.gambit(g, ask)
    back.eitr(g)
    back.ask_gm(g)
    back.sources(g)
    back.index(g)
    return g
