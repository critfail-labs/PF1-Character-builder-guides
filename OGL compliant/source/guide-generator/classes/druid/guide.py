"""Druid tome v2.1: assembles the chapters into one Guide.

Replaces the Druid Guide v1.1, the Druid Complete Guide v1.1 and the Druid Feat Guide v2. The Complete guide's two sample builds
(12th and 20th level) are kept in data/.
"""
import os

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, bond, wildshape, spells, options, feats, more, paths, back

HERE = os.path.dirname(os.path.abspath(__file__))
BUILDS_JSON = os.path.join(HERE, 'data', 'druid-complete-v1.1-builds.json')
# Community ratings, extracted with tools/tools_community.py from two guides in Reference files/guides/community/classes/druid:
# Iluzry's "Becoming A Force of Nature" (slash format) and Treantmonk's Guide to Druids (colour format).
COMMUNITY = [('Iluzry', os.path.join(HERE, 'data', 'community-iluzry.json')),
             ('Treantmonk', os.path.join(HERE, 'data', 'community-treantmonk.json'))]

DOMAIN_GROUPS = ('druid-domains', 'cleric-domains')


def find_domain(ref, name):
    """A druid nature-bond domain: the druid-only terrain and animal domains first, then the cleric domains and subdomains."""
    for grp in DOMAIN_GROUPS:
        h = ref.find('option', name, group=grp)
        if h:
            return h
    return None


# Druid-only entry kinds. Class features and capstones link to the Druid class entry.
LOOKUP = {
    'feature': ('class', None),
    'capstone': ('class', None),
    'companion': ('option', 'companion-druid-companions'),
    'domain': find_domain,
    'bond': ('option', 'druid-herbalism'),
    'companion-archetype': ('archetype', 'companion'),
    'cfeat': ('feat', None),          # feats the companion takes (kept apart from the druid's own feat rows)
}


def ask_items(g):
    """Ask Your GM items. The numbers are used in rows (ask=N), so keep the order."""
    a = {}
    for key in ('hp', 'crafting'):
        a[key] = g.ask_gm(*chapters.STANDARD_ASK[key])
    a['natural'] = g.ask_gm('Feats that need a form you are not in',
        'Multiattack, Improved Natural Attack, Rending Claws and Eldritch Claws need natural attacks (or a Strength) you have only in some wild '
        'shapes. A feat whose prerequisite you lose stops working until you meet it again; whether you can take it at all in your normal form is a '
        'table call. Agree it before you plan a brawler.')
    a['slots'] = g.ask_gm('Magic item slots for your animal companion',
        'Which slots a big cat, a dinosaur or a bird can use is not spelled out for every body shape in the reference files. Agree the slots before '
        'you buy a cloak, amulet or belt for the companion.')
    a['gmf'] = g.ask_gm('Greater magic fang: one attack or all',
        'Greater magic fang gives either +1 per four caster levels to one natural attack, or +1 to all of them. Most tables read it this way; the '
        'sample build puts the bigger bonus on the bite.')
    a['ap'] = g.ask_gm('Companions and races from Adventure Paths and regional books',
        'Some strong companions (marax, warcat of Rull, yolubilis heron) and races are printed in Adventure Paths or regional books. Ask whether '
        'they are allowed before you pick one.')
    a['eitr'] = g.ask_gm('The Elephant in the Room and druid options',
        'EitR removes feats that some archetypes, domains and companions grant (Improved Trip, Power Attack, Improved Unarmed Strike, Mobility). '
        'Its swap table names a replacement; agree what each of those options gives instead before you pick it.')
    a['old'] = g.ask_gm('3.5e-era material',
        'Some options were first printed for D&D 3.5 (marked [3.5e-era, reprinted]). Confirm your GM allows them.')
    a['leadership'] = g.ask_gm('Leadership', 'Leadership (and The Boss capstone, which grants it) is banned or limited at many tables. Ask first.')
    a['pfs'] = g.ask_gm('MathFinder Society-only options',
        'A few options (the Beast of the Society trait) need MathFinder Society membership in their own text. Ask before you take one at a home table.')
    a['giant'] = g.ask_gm('Weapons and armor in giant form',
        'The Goliath druid\'s giant forms are humanoid shapes. Whether your gear melds or stays usable, and whether a weapon grows with you, is '
        'not spelled out in the archetype text. Agree it before you build around a weapon in giant form.')
    return a


def samples(g, ask):
    chapters.samples(
        g, BUILDS_JSON,
        'Two builds from the Druid Complete Guide, each at 12th and 20th level. Both use a general table: 20-point buy, Core races and Core '
        'Rulebook wealth at full price. Build A is a human caster who controls the field and summons, with a tiger companion. Build B is a half-orc '
        'who fights in wild shape, with the Plains domain instead of a companion; it is shown in summary (feats, scores and gear).',
        [
            ['Before the fight: [[Barkskin]] on you and the tiger, [[Greater Magic Fang|greater magic fang]] on the tiger in the morning '
             f'(Ask Your GM #{ask["gmf"]}).',
             'Round 1: [[Sleet Storm]] or [[Entangle]] on the enemy group; the tiger pounces any foe that gets out.',
             'Round 2+: drop a prepared spell you don\'t need into a [[Summon Nature\'s Ally III]] or IV; Superior Summoning adds one more creature.'],
            ['Open with [[Wall of Stone]] to split the fight, or [[Baleful Polymorph]] on the leader.',
             'Quicken [[Barkskin]] or a summon when you need two spells in a round; [[Heal]] to end conditions.',
             'At 17th, [[Shapechange]] for any form you need, cast with Natural Spell.'],
            ['Before the fight: wild shape into a Large or Huge animal (a tiger or allosaurus has pounce, grab and rake under beast shape III).',
             'Round 1: charge and pounce for a full attack; Powerful Shape counts you one size larger for grab.',
             'Between fights: [[Barkskin]] and your own buffs, cast in animal form with Natural Spell.'],
            ['From 12th, Huge earth elemental or plant forms when DR, trample or immunity to critical hits matter.',
             f'Mutated Shape adds an extra natural attack; Improved Natural Attack works only in forms that have that attack (Ask Your GM #{ask["natural"]}).'],
        ],
        subtitle='Two finished druids at 12th and 20th level, as the builder shows them')


def build(ref):
    g = Guide(
        cls='Druid', title='Druid',
        tagline='a tome for the shapeshifter, summoner and storm-caller in MathFinder 1st Edition',
        version='2.4', date='December 2026',
        file_stem='MathFinder 1e Druid Guide',
        classes=['Druid'],
        covers=['Every class feature and capstone', 'Nature bond: companion, domain or herbalism', 'The best animal companions, rated, and every '
                'other one named', 'Companion archetypes and companion feats', 'All druid domains and subdomains', 'Wild shape rules and the best '
                'forms by level', 'Druid spells 0 to 9th', 'All 75 druid archetypes', 'Feats by role', 'Feat plans to 20th', 'Twelve Build Paths',
                'Sample builds at 12th and 20th', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        spell_list='druid', arch_cls='druid', cover_motif='leaf',
        sample_choices=[('nature_bond', 'Nature bond'), ('companion', 'Companion')],
        cover_topics='Wild Shape · Animal Companions · Summoning · Control Spells · Domains · Build Paths',
        previous_version='MathFinder 1e Druid Guide v2.3.pdf (v2.4 fixes the Replaces entries of seven archetypes (Goliath Druid, Feyspeaker, Halcyon Druid, Kraken Caller, Skinshaper, Tempest Tamer, Planar Extremist), adds Feyspeaker\'s half BAB and late wild shape, and tags the Chronicle of Legends capstones; v2.3 fixes gear in wild shape: melded items with constant bonuses keep working, only armor and shield bonuses stop without Wild; v2.2 moved the Build Paths to 25-point buy and fixed ability arrays, Power Attack at 1st, the Bully Breed level and a source name; v2.1 linked the summon nature\'s ally spells; v2.0 replaced the Druid Guide v1.1, the Druid Complete Guide v1.1 and the Druid Feat Guide v2)',
        community_sources=COMMUNITY,
        community_note='Grey community ratings are from two fan guides: Iluzry\'s "Becoming A Force of Nature" (Iluzry: out of 5) and Treantmonk\'s '
                       'Guide to Druids (Treantmonk: Blue must have, Green recommended, Orange OK, Red poor).',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Spells', 'Domains', 'Animal companion choice', 'Class features and capstones', 'Races and traits', 'Casting, summoning '
                            'and item creation feats', 'Gear'],
    )
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.glance(g)
    front.abilities(g, ask)
    front.class_features(g, ref, ask)
    bond.nature_bond(g, ask)
    bond.companions(g, ask)
    bond.domains(g, ask)
    wildshape.wild_shape(g, ask)
    spells.spells(g, ask)
    options.archetypes(g, ask)
    feats.feats(g, ask)
    more.multiclass(g, ask)
    more.gear(g, ask)
    paths.build_paths(g, ask)
    samples(g, ask)
    chapters.back_matter(g, back.FAQS, back.TRAPS, back.GAMBIT, back.EITR_INTRO, back.EITR_ROWS,
                         community='Grey community ratings come from Iluzry\'s "Becoming A Force of Nature: Iluzry\'s Guide to the MathFinder 1e '
                                   'Druid" and "Treantmonk\'s Guide to Druids, Parts 1, 2 and 3", both in the reference library.',
                         ideas='Ideas for the paths came from the previous Druid guides (v1.1 and the Feat Guide v2) and the archetype, spell and '
                               'feat texts; the rules are from the reference files, and wild shape forms from the monster stat blocks there.')
    return g
