"""Mythic Feat Guide v1.1: every mythic feat in the reference files, rated by role, with plans by tier.

Ratings and notes come from classes/common/mythic_feat_rows.py, shared with the Mythic Champion guide.
"""
import json

from guidegen.dsl import Guide
from guidegen import chapters
from guidegen.extra import mythic
from classes.common import mythic_feat_rows, mythic_eitr

LOOKUP = {'mythic': mythic.find_feat}
NEW_PAGE = {'ranged', 'maneuver'}   # v1.1: keeps these role banners off the foot of a page (two were stranded in v1.0)

PLAN_COLUMNS = ['Two-handed melee', 'Archer', 'Arcane caster', 'Divine caster and channeler', 'Face and skills']
PLANS = [
    (1, '[[Mythic Power Attack]]', '[[Mythic Rapid Shot]]', '[[Mythic Spell Lore]]', '[[Mythic Spell Lore]]', '[[Mythic Persuasive]]'),
    (3, '[[Mythic Weapon Focus]]', '[[Mythic Deadly Aim]]', '[[Mythic Spell Focus]]', '[[Mythic Improved Channel]] or [[Mythic Spell Focus]]', '[[Mythic Magical Aptitude]]'),
    (5, '[[Mythic Improved Critical]]', '[[Mythic Manyshot]]', '[[Mythic Spell Penetration]]', '[[Mythic Selective Channeling]]', '[[Mythic Skill Focus]]'),
    (7, '[[Mythic Iron Will]]', '[[Mythic Weapon Focus]]', '[[Extra Mythic Power]]', '[[Extra Mythic Power]]', '[[Mythic Improved Initiative]]'),
    (9, '[[Mythic Weapon Specialization]]', '[[Mythic Point-Blank Shot]]', '[[Mythic Paragon]]', '[[Mythic Spell Penetration]]', '[[Extra Mythic Power]]'),
]


def ask_items(g):
    a = {}
    a['campaign'] = g.ask_gm('Mythic in your campaign',
        'Mythic is an optional rules layer. The GM decides when you ascend, how fast tiers come and whether every PC is mythic. Your number of '
        'mythic feat slots (tiers 1, 3, 5, 7 and 9) depends on it.')
    a['eitr'] = g.ask_gm('Mythic feats when EitR removes the base feat',
        'The Elephant in the Room removes or merges several feats that mythic feats build on (Power Attack, Deadly Aim, Weapon Finesse, the Improved maneuver '
        'feats, Improved Unarmed Strike, Scorpion Style and others). EitR never mentions mythic. Agree how each mythic feat is reached: the usual ruling is '
        'that the replacement (for example Risky Strike for Power Attack) counts as the base feat.')
    a['nonmythic'] = g.ask_gm('Feats for non-mythic characters',
        'Marked for Glory, Mythic Companion and Ascendant Spell are meant for characters without a tier, and Mythic Companion requires that you are non-mythic. '
        'Agree whether non-mythic characters in a mythic campaign can take them with normal feat slots.')
    assert a['eitr'] == 2, a
    return a


def how_to_use(g):
    c = g.chapter('How to Use This Guide', 'Ratings, labels and the assumptions behind them', key='how-to-use', numbered=False)
    c.p(f'Every mythic feat in the reference files ({len(mythic.feats())} of them) is rated here, grouped by the kind of character that takes it. '
        'Read [[ch:rules]] for how mythic feats work, then go straight to your role\'s chapter, or use the plans by tier in [[ch:plans]].', 'lead')
    chapters.ratings_and_labels(c, 'characters')
    c.callout('note', 'Standard assumptions',
              '**Rated for the role.** Each feat is rated for the characters its chapter is about: a channel feat for a channeler, a mounted feat for a rider.',
              '**Tier** under a name is the minimum mythic tier the feat states. Most mythic feats need only the normal feat of the same name.',
              '**Coverage.** These are the mythic feats in the reference files. Archives of Nethys may list a few more; they are not rated here.',
              '**Sources:** official material only for every main rating. Third-party material appears only in teal, labelled THIRD-PARTY.',
              '**No community ratings.** No community mythic feat guide was in the reference library; every rating is this guide\'s own.',
              'Rules text comes from the reference files. The Index gives the file and lines of every rated entry so you can check it.')


def rules(g, ask):
    c = g.chapter('How Mythic Feats Work', 'Slots, prerequisites and planning', key='rules')
    c.bullets([
        'A mythic character gets a mythic feat slot at tiers **1, 3, 5, 7 and 9**. The slot can take a mythic feat or a normal feat (you must qualify).',
        'Mythic feats can be taken **only** in those slots, or through abilities that grant one (such as the universal path ability Extra Mythic Feat), '
        'never with normal feat slots or class bonus feats.',
        'Most need the normal feat of the same name and make it far stronger. If you have nothing to upgrade, you may wait and take the mythic feat at your '
        'next tier or level.',
        'A bonus based on a fraction of your tier (such as +1 per 3 tiers) is always at least 1.',
        'If you stop being mythic you keep the feats but lose their benefits until you are mythic again.',
        'Many mythic feats spend **mythic power** (3 + double your tier uses a day). Count those costs against your path abilities and surge.',
        f'Three feats here are for **non-mythic** characters: [[Marked for Glory]], [[Mythic Companion]] and [[Ascendant Spell (Metamagic)]] (Ask Your GM #{ask["nonmythic"]}).',
    ])
    c.h('Planning your five slots')
    c.table(['Step', 'What to do'], [
        ['**1. Find your engine feat**', 'The normal feat your build uses every round: Power Attack, Rapid Shot, Spell Focus, a channel feat, a skill feat. Its mythic version is slot 1.'],
        ['**2. Take the normal feats early**', 'Your mythic slots can only upgrade feats you already have, so plan your normal feats around the mythic ones you want.'],
        ['**3. Cover your weak save**', '[[Mythic Iron Will]], [[Mythic Great Fortitude]] or [[Mythic Lightning Reflexes]]: roll twice against non-mythic effects.'],
        ['**4. Fuel the pool**', '[[Extra Mythic Power]] if your path abilities and feats spend power every fight.'],
        ['**5. Check EitR**', f'If your table uses The Elephant in the Room, agree the feats whose base feat it removes (Ask Your GM #{ask["eitr"]}).'],
    ], [0.28, 0.72], small=False)
    c.h('The best mythic feat for each role')
    c.table(['Role', 'First pick', 'Then'], [
        ['Two-handed or one-handed melee', '[[Mythic Power Attack]]', '[[Mythic Weapon Focus]], [[Mythic Improved Critical]]'],
        ['Dex melee', '[[Mythic Weapon Finesse]]', '[[Mythic Critical Focus]], [[Mythic Dodge]]'],
        ['Archer', '[[Mythic Rapid Shot]]', '[[Mythic Manyshot]], [[Mythic Deadly Aim]]'],
        ['Grappler or unarmed', '[[Mythic Improved Unarmed Strike]]', '[[Titan Strike]], [[Mythic Improved Grapple]]'],
        ['Mounted', '[[Mythic Spirited Charge]]', '[[Mythic Ride-By Attack]], [[Mythic Mounted Combat]]'],
        ['Any spellcaster', '[[Mythic Spell Lore]]', '[[Mythic Spell Focus]], [[Mythic Spell Penetration]]'],
        ['Channeler', '[[Mythic Improved Channel]]', '[[Mythic Selective Channeling]]'],
        ['Witch', '[[Mythic Accursed Hex]]', '[[Mythic Witch Knife]], [[Mythic Spell Focus]]'],
        ['Face', '[[Mythic Persuasive]]', '[[Mythic Skill Focus]], [[Mythic Magical Aptitude]]'],
        ['Anyone', '[[Extra Mythic Power]]', '[[Mythic Improved Initiative]], a mythic save feat'],
    ], [0.26, 0.28, 0.46], small=False)


def plans(g):
    c = g.chapter('Plans by Tier', 'Five mythic feat plans, tier 1 to 9', key='plans')
    c.p('One plan per common role. Each needs the matching normal feat first. The Mythic Champion Guide has twelve champion Build Paths with full tier plans.', 'small')
    c.plans(PLAN_COLUMNS, [(t, list(p)) for t, *p in PLANS],
            note='Under EitR, Mythic Power Attack and Mythic Deadly Aim need a ruling (Ask Your GM #2).')
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'tier_based': True,
                    'rows': [{'lvl': t, 'plans': list(p)} for t, *p in PLANS]}


GAMBIT = [
    ['**Mythic is not in the Gambit home rules**', 'The home rules say nothing about mythic tiers or feats. Agree with the GM before planning mythic feats (Ask Your GM #1).'],
    ['**EitR is in use, and EitR never mentions mythic**', 'Every mythic feat built on a feat EitR removes needs a ruling before you take it (Ask Your GM #2).'],
]
FAQS = [
    ('How do the mythic rules work?', 'You pick a mythic path, gain mythic power to alter d20 rolls after you roll them, and become more durable. Tiers come from '
     'GM-set goals, not experience; you keep gaining XP and levels as normal. There are 10 tiers.', []),
]
TRAPS = [
    ['Mythic feats can go in normal feat slots', 'Only in the mythic feat slots of tiers 1, 3, 5, 7 and 9, or through abilities that grant one.'],
    ['A mythic feat replaces the normal one', 'You keep the normal feat; the mythic feat adds to it. Most need the normal feat first.'],
    ['Mythic Critical Focus confirms every critical', 'Only against non-mythic foes.'],
    ['Mythic save feats work against everything', 'They roll twice only against non-mythic spells, spell-like and supernatural abilities.'],
    ['Mythic Spell Lore gives new spells known', 'It lets you cast mythic versions of spells you can already cast, for 1 use of mythic power each.'],
    ['Mythic Paragon gives more mythic power or bigger surge dice', 'It raises your tier by 2 only for the strength of mythic effects, not for access, power or surge dice.'],
    ['Taking a mythic feat twice stacks', 'Feats that can be taken again (Mythic Improved Critical, Mythic Spell Focus) apply each time to a different normal feat.'],
]


def build(ref):
    g = Guide(
        cls='Mythic Hero', plural='mythic heroes', title='Mythic Feats',
        tagline='every mythic feat rated by role, for any mythic hero in MathFinder 1st Edition',
        version='1.2', date='December 2026', file_stem='MathFinder 1e Mythic Feat Guide', classes=['Champion'],
        previous_version='MathFinder 1e Mythic Feat Guide v1.1.pdf (v1.2 corrects the notes on Mythic Voice of the Sibyl, Magical Aptitude, Gorgon\'s Fist, Heroic Defiance and Dastardly Finish; v1.1 moved two stranded role headings)',
        covers=[f'All {len(mythic.feats())} mythic feats in the reference files', 'How mythic feats work', 'The best pick for every role',
                'Plans by tier for five roles', 'The Elephant in the Room (THIRD-PARTY)', 'Gambit house rules'],
        cover_motif='sword', lvl_label='Tier', package='mythic_feats',
        cover_topics='Melee · Ranged · Maneuvers · Casting · Channel · Skills · Mythic power',
        eitr_source='The Elephant in the Room: Feat Taxes in MathFinder (Mammoth Island, 2021)',
        eitr_not_dependent=['Mythic feats whose base feat EitR keeps unchanged', 'Spellcasting, channel and skill mythic feats', 'The mythic rules'],
    )
    missing, dup, extra = mythic_feat_rows.check([f['n'] for f in mythic.feats()])
    assert not (missing or dup or extra), (missing, dup, extra)
    chapters.contents(g)
    ask = ask_items(g)
    how_to_use(g)
    rules(g, ask)
    for i, (key, title, intro, rows) in enumerate(mythic_feat_rows.groups(ask['eitr'])):
        # role chapters run on, so short ones share a page; NEW_PAGE starts the ones whose banner would sit alone at a page foot
        c = g.chapter(title, intro, key=key, new_page=(i == 0 or key in NEW_PAGE))
        c.rated('mythic', rows, sort=True)
    plans(g)
    chapters.back_matter(
        g, FAQS, TRAPS, GAMBIT,
        'EitR never mentions mythic. It matters here through the normal feats that mythic feats build on: several are removed or merged, so the '
        f'matching mythic feats need a ruling (Ask Your GM #{ask["eitr"]}).',
        mythic_eitr.ROWS + [['Mythic rules', 'Not mentioned anywhere in EitR.', 'Mythic-only feats and the mythic rules are unchanged.', '—']],
        'No community mythic feat guide was in the reference library used for this guide.',
        'Plans are built from the feat texts in the reference files.')
    return g
