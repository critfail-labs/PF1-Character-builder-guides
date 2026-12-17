"""MathFinder 1e Feat Guide: the general feat guide, for any character.

Not a class guide. Feats are grouped by what you are building (two-handed, archer, caster, face...) so a reader can go
straight to one chapter. Each feat appears once: in the build chapter where it matters most, or else in the Every Feat A to Z
chapters (compendium.py), which rate every remaining feat in builder-ref so the guide is complete. Under each name the build prints the source, the earliest character level (from builder-ref prerequisites)
and the prerequisites in short, so the reader never has to look a feat up to know whether it fits.

Content lives in rows_*.py (one row per feat, format in guidegen/dsl.py) and front.py (the opening chapters). The
"Feats by class" chapter reads data/class-tome-feats.json, made from the class tome .json files by tools_xref.py.
"""
import json, os, re

from guidegen.dsl import Guide
from guidegen import chapters
from . import front, rows_core, rows_martial, rows_magic, rows_other, back, plans, compendium
from .prereq import Prereqs, find_feat

# Feats may also be looked up by record index ('#123'): see prereq.find_feat and compendium.py
LOOKUP = {'feat': find_feat}

HERE = os.path.dirname(os.path.abspath(__file__))

# (key, title, subtitle, rows, role tag for the builder json)
ROLE_CHAPTERS = [
    ('everyone', 'Feats for Everyone', 'Initiative, saves, hit points, traits and proficiency', rows_core.EVERYONE, 'general'),
    ('class-resources', 'More Class Resources', 'The "Extra" feats: one more talent, hex, rage power or pool point', rows_core.EXTRA, 'class'),
    ('weapon', 'Weapon Feats', 'Weapon Focus and the feats every armed fighter shares', rows_martial.WEAPON, 'melee'),
    ('two-handed', 'Two-Handed and Power Melee', 'Power Attack, Vital Strike, Cleave and big weapons', rows_martial.TWO_HANDED, 'two-handed'),
    ('dex', 'Dex Melee and Finesse', 'Weapon Finesse and the Dex-to-damage feats', rows_martial.DEX, 'dex-melee'),
    ('twf', 'Two-Weapon Fighting', 'Extra attacks with an off-hand weapon', rows_martial.TWF, 'two-weapon'),
    ('ranged', 'Archery, Thrown and Firearms', 'Bows, crossbows, thrown weapons and guns', rows_martial.RANGED, 'ranged'),
    ('crits', 'Critical Hits', 'Improved Critical and the critical feats', rows_martial.CRITS, 'critical'),
    ('maneuvers', 'Combat Maneuvers', 'Trip, disarm, bull rush, dirty trick, grapple and feint', rows_martial.MANEUVERS, 'maneuvers'),
    ('reach', 'Reach, Mobility and Control', 'Attacks of opportunity, Step Up and holding the line', rows_martial.REACH, 'control'),
    ('defense', 'Shields and Defense', 'Shield, armor and bodyguard feats', rows_martial.DEFENSE, 'defense'),
    ('mounted', 'Mounted Combat', 'Lances, charges and keeping your mount alive', rows_martial.MOUNTED, 'mounted'),
    ('unarmed', 'Unarmed and Style Feats', 'Monks, brawlers and the martial-arts styles', rows_martial.UNARMED, 'unarmed'),
    ('fear', 'Fear and Intimidation', 'Demoralize, Shatter Defenses and the Intimidate feats', rows_martial.FEAR, 'intimidate'),
    ('casting', 'Spellcasting', 'Save DCs, spell resistance, concentration and hexes', rows_magic.CASTING, 'caster'),
    ('metamagic', 'Metamagic', 'Every metamagic feat worth a slot, with its level cost', rows_magic.METAMAGIC, 'metamagic'),
    ('summoning', 'Summoning, Companions and Familiars', 'Better summons, companions, eidolons and familiars', rows_magic.SUMMON, 'summoner'),
    ('channel', 'Channel Energy', 'Feats for clerics, oracles, paladins and other channelers', rows_magic.CHANNEL, 'channel'),
    ('wild', 'Wild Shape and Dispelling', 'Druid shapes and dispel feats', rows_other.WILD, 'wild-shape'),
    ('crafting', 'Item Creation', 'Making magic items at half price', rows_magic.CRAFT, 'crafting'),
    ('skills', 'Skills and Exploration', 'Skill feats and moving through rough ground', rows_other.SKILLS, 'skills'),
    ('teamwork', 'Teamwork Feats', 'Feats that work when an ally has them too', rows_other.TEAMWORK, 'teamwork'),
    ('racial', 'Racial Feats', 'The best feat for each common race', rows_other.RACIAL, 'racial'),
]

ROLE_INTRO = {
    'everyone': 'Feats any character can use. Most builds take two or three of these, usually Improved Initiative and a save feat. '
                'Traits ([[Additional Traits]]) and [[Toughness]] are the cheapest ways to fix a weak spot.',
    'class-resources': 'Each needs the class feature it extends. One more talent, hex, revelation, arcana or rage power is almost always '
                       'worth a feat; more uses of a pool are best at low levels, before the pool grows.',
    'weapon': 'Feats tied to one weapon. [[Weapon Focus]] is cheap and opens more feats than any other; the rest of this chapter is mostly '
              'for fighters, whose class levels meet the "fighter level" prerequisites.',
    'two-handed': 'The highest damage in the game comes from a two-handed weapon with [[Power Attack]]. Take Power Attack at 1st and '
                  '[[Furious Focus]] soon after; take the rest only for the build they serve.',
    'dex': 'Dex to attack used to need [[Weapon Finesse]]; Dex to damage needs one of the Grace feats or [[Dervish Dance]]. Read each one\'s '
           'weapon and hand rules: [[Slashing Grace]] has an official FAQ on what your other hand may hold.',
    'twf': 'Two-weapon fighting trades feats and Dex for attacks. It pays off with extra damage on every hit (sneak attack, bane, '
           'the warpriest\'s sacred weapon) and is weak without it.',
    'ranged': 'Archery needs a long chain, but at the end an archer full-attacks every round from safety. [[Precise Shot]] and '
              '[[Rapid Shot]] come first; take [[Deadly Aim]] as soon as your attack bonus can carry it.',
    'crits': 'Critical feats need a high threat range ([[Improved Critical]] or keen on an 18–20 weapon) and many attacks. '
             'Only one critical feat applies to each critical hit unless you have [[Critical Mastery]].',
    'maneuvers': 'Combat maneuvers provoke without the matching Improved feat. Trip is the strongest (prone foes lose their next turn\'s '
                 'full attack); dirty trick works on foes that can\'t be tripped. The Int 13 maneuvers all need [[Combat Expertise]].',
    'reach': 'Feats that make your threatened area matter: more attacks of opportunity, foes who can\'t get away and casters who can\'t cast. '
             'Pair them with a reach weapon and [[Combat Reflexes]].',
    'defense': 'Shield feats add AC that never runs out. The bodyguard feats make you useful to the party without killing anything.',
    'mounted': 'The mounted chain is short and strong: [[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]]. Check that the '
               'campaign has room for a horse before you start.',
    'unarmed': 'Style feats need Improved Unarmed Strike (monks and brawlers have it free). Only one style is active at a time unless a '
               'class feature says otherwise; entering a style is a swift action.',
    'fear': 'A shaken foe takes –2 on attacks, saves and checks; [[Shatter Defenses]] also makes it flat-footed. These feats pay off for '
            'a build that already raises Intimidate.',
    'casting': 'The feats that make your spells land. A save-or-lose caster wants [[Spell Focus]] first; a caster who faces SR wants '
               '[[Spell Penetration]] by mid levels.',
    'metamagic': 'The number under each name is how many levels higher the slot is. Spontaneous casters cast metamagic spells as a '
                 'full-round action (except [[Quicken Spell]]); prepared casters prepare them ahead. Metamagic rods let you try one before '
                 'you spend a feat.',
    'summoning': '[[Augment Summoning]] is the single strongest feat for a summoner of any class. Companion feats are best on a '
                 'companion that is behind on levels.',
    'channel': 'Channel energy is a burst of healing or harm. [[Selective Channeling]] makes it usable in combat; the rest add new uses.',
    'wild': 'Wild shape feats for druids and shifters, and two feats for casters who dispel a lot.',
    'crafting': 'Crafting saves half the gold, so it effectively doubles what you can buy. How much it is worth depends on downtime and on '
                'what your GM sells (Ask Your GM).',
    'skills': 'The +2/+2 skill feats are weak next to a trait or a few ranks. [[Skill Focus]] is the exception when it opens '
              '[[Eldritch Heritage]] or lifts a skill your build lives on.',
    'teamwork': 'A teamwork feat works only when an ally has it too. They shine for inquisitors, hunters, cavaliers and anyone with a '
                'companion that can share them; otherwise agree on them with the party first.',
    'racial': 'Only your race can take these. This chapter rates the strongest few for the most common races. The table at the end of '
              'the chapter lists every racial feat by race, linked to its rating here or in the A to Z chapters.',
}


def ask_items(g):
    a = {}
    a['eitr'] = g.ask_gm('Feats built on feats that EitR removes',
        'The Elephant in the Room removes Power Attack, Deadly Aim, Combat Expertise, Weapon Finesse, Improved Unarmed Strike and the '
        'Improved maneuver feats, but never says what happens to the many official feats that list them as prerequisites (Furious Focus, '
        'the Grace feats, Cornugon Smash, Felling Smash and others). The usual ruling is that Risky Strike counts as Power Attack, '
        'Defensive Stance or Deft Maneuvers as Combat Expertise, the free finesse rule as Weapon Finesse and Unarmed Combatant as Improved '
        'Unarmed Strike. Agree it before you plan a build.')
    a['lead'] = g.ask_gm('Leadership',
        'Leadership adds a whole extra character to the party. Many GMs ban it or limit the cohort. Ask before you plan a build around it.')
    a['craft'] = g.ask_gm(*chapters.STANDARD_ASK['crafting'])
    a['stamina'] = g.ask_gm('Stamina and combat tricks',
        'Combat Stamina and the combat tricks are an optional rule from MathFinder Unchained. Without it, Combat Stamina does nothing.')
    a['retrain'] = g.ask_gm('Retraining feats',
        'Ultimate Campaign has optional rules for swapping a feat you no longer want, at a cost in time and gold. Ask whether your table '
        'uses them before you take a feat you plan to replace (a low-level feat tax, for example).')
    return a


def build(ref):
    g = Guide(
        cls='Character', plural='characters', title='Feats', noun='guide',   # the page header adds 'GUIDE' (as Mythic Feats)
        tagline='every feat in MathFinder 1st Edition, rated: by build first, then A to Z',
        version='1.4', date='December 2026', file_stem='MathFinder 1e Feat Guide', classes=[],
        previous_version='MathFinder 1e Feat Guide v1.3.pdf (v1.4: the racial-feats-by-race table now includes the 75 feats open to a choice of races or to an ethnic or regional group, such as Ironhide, Fight On, Keen Scent, Arcane Talent, Elemental Strike and the human (Hidden Far East) teamwork feats, and the JSON role of those in the A to Z is racial; 53 prerequisite lines that builder-ref cut at a line break are now complete (Underhanded Teamwork, Covering Shield, the story feats), which also fixes the earliest level of Snoutgrip (1 to 10), Town Tamer (1 to 5) and Versatile Spontaneity (1 to 3); a shortened prerequisite line keeps its "BAB +N or monk level M" choice, and the Lvl note explains how such choices count; prerequisite lines no longer cut inside brackets or "1,000"; metamagic feats that cost no higher slot (Merciful, Centered, Brisk and 5 more) show +0; achievement feats get their own JSON role)',
        covers=['How feats work: slots, bonus feats, prerequisites, feat types',
                'The best feats at a glance, and where to start for each build',
                'The big feat chains, with the level each step comes online',
                'Over 400 feats rated, by build: melee, ranged, maneuvers, styles, casting, metamagic, summoning, crafting, skills, teamwork, races',
                'Every other feat, A to Z: all 3,457 feats in the reference files rated, with every racial feat listed by race',
                'Feat plans 1st to 19th for six common builds',
                'What every class tome rates Essential and Great',
                'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        cover_motif='sword', lvl_label='Lvl', package='feat_guide', has_samples=False,
        cover_topics='Melee · Archery · Maneuvers · Styles · Casting · Metamagic · Summoning · Crafting · Skills · Teamwork',
        community_note='',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Every spellcasting, metamagic, summoning, channel and item creation feat', 'Skill, racial and teamwork feats',
                            'The save feats, Improved Initiative and Toughness', 'Critical feats (apart from Improved Critical applying to a group)',
                            'The rules for feat slots and class bonus feats'],
    )
    g._ref = ref
    P = Prereqs(ref)
    chapters.contents(g)
    ask = ask_items(g)
    front.how_to_use(g)
    front.TITLES.update({k: t for k, t, *_ in ROLE_CHAPTERS})
    front.glance(g, ask)
    front.how_feats_work(g, ref, ask)
    front.chains(g, ask)
    sub = {'@EITR': str(ask['eitr']), '@LEAD': str(ask['lead']), '@CRAFT': str(ask['craft']), '@STAMINA': str(ask['stamina'])}
    first = True
    curated, by_key = {}, {}
    for key, title, subtitle, rows, role in ROLE_CHAPTERS:
        for k, v in sub.items(): rows = rows.replace(k, v)
        c = g.chapter(title, subtitle, key=key, new_page=first)
        first = False
        c.room = 2.8
        c.p(ROLE_INTRO[key], 'small')
        es = c.rated('feat', rows, sort=True, extra='need')
        by_key[key] = c
        for e in es:
            e.opts['role'] = role
            P.annotate(e)
            h = P.hit(e.opts.get('db') or e.name)
            if h: curated[h['idx']] = (e.name, e.rating)
    best = []
    for ch in g.chapters:
        for b in ch.blocks:
            for e in getattr(b, 'entries', []) or []:
                if e.rating == 5:
                    why = re.split(r'(?<=[.!?])\s', e.note, 1)[0]
                    best.append([f'[[{e.name}]]', f'[[ch:{ch.key[4:]}]]', why])
    g._best_table.rows = best
    plans.plans(g, ask)
    plans.by_class(g, os.path.join(HERE, 'data', 'class-tome-feats.json'))
    shown = compendium.build(g, ref, P, curated, ask)
    shown.update({i: nm for i, (nm, _) in curated.items()})
    compendium.racial_table(by_key['racial'], ref, shown)
    back.back(g, ask)
    return g
