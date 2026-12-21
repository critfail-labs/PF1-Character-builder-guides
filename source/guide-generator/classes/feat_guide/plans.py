"""Feat plans by level for six common builds, and the cross-reference to the class tomes."""
import json

PLAN_COLUMNS = ['Two-handed (full BAB)', 'Archer (full BAB)', 'Dex duelist (3/4 BAB)', 'Prepared caster', 'Spontaneous caster', 'Healer (cleric)']
# Only the feats every character gets (1st and odd levels). Class bonus feats come on top; see the class tomes.
PLANS = [
    (1, '[[Power Attack]]', '[[Point-Blank Shot]]', '[[Weapon Finesse]]', '[[Improved Initiative]]', '[[Improved Initiative]]', '[[Selective Channeling]]'),
    (3, '[[Furious Focus]]', '[[Precise Shot]]', '[[Weapon Focus]] (rapier)', '[[Spell Focus]]', '[[Spell Focus]]', '[[Extend Spell]]'),
    (5, '[[Improved Initiative]]', '[[Rapid Shot]]', '[[Fencing Grace]]', '[[Extend Spell]]', '[[Expanded Arcana]]', '[[Quick Channel]]'),
    (7, '[[Cornugon Smash]]', '[[Deadly Aim]]', '[[Shadow Strike]]', '[[Craft Wondrous Item]]', '[[Spell Penetration]]', '[[Craft Wondrous Item]]'),
    (9, '[[Iron Will]]', '[[Manyshot]]', '[[Iron Will]]', '[[Spell Penetration]]', '[[Heighten Spell]]', '[[Improved Initiative]]'),
    (11, '[[Improved Critical]]', '[[Clustered Shots]]', '[[Improved Critical]]', '[[Quicken Spell]]', '[[Preferred Spell]]', '[[Divine Interference]]'),
    (13, '[[Critical Focus]]', '[[Improved Precise Shot]]', '[[Critical Focus]]', '[[Persistent Spell]]', '[[Quicken Spell]]', '[[Quicken Spell]]'),
    (15, '[[Staggering Critical]]', '[[Improved Initiative]]', '[[Toughness]]', '[[Greater Spell Focus]]', '[[Greater Spell Focus]]', '[[Reach Spell]]'),
    (17, '[[Improved Iron Will]]', '[[Iron Will]]', '[[Bleeding Critical]]', '[[Spell Perfection]]', '[[Persistent Spell]]', '[[Iron Will]]'),
    (19, '[[Blind-Fight]]', '[[Pinpoint Targeting]]', '[[Improved Iron Will]]', '[[Greater Spell Penetration]]', '[[Greater Spell Penetration]]', '[[Persistent Spell]]'),
]

NOTE = ('Only the ten feats every character gets; class bonus feats come on top. Prerequisites are met at each level: Furious Focus needs Str 13 '
        'and Power Attack; Cornugon Smash Intimidate 6 ranks; Improved Critical BAB +8 (11th for 3/4 BAB); Critical Focus BAB +9; Staggering '
        'Critical BAB +13; Bleeding Critical BAB +11 (15th for 3/4 BAB); Manyshot Dex 17 and BAB +6; Clustered Shots BAB +6; Improved Precise '
        'Shot Dex 19 and BAB +11; Pinpoint Targeting BAB +16; Fencing Grace Dex 13, Weapon Finesse and Weapon Focus (rapier); Quick Channel '
        'Knowledge (religion) 5 ranks; Preferred Spell Spellcraft 5 and Heighten Spell; Divine Interference CL 10; Spell Perfection Spellcraft '
        '15 and three metamagic feats (Extend, Quicken, Persistent). A human adds one more feat at 1st: Weapon Focus for the two-handed plan, '
        'Precise Shot for the archer (move each later pick earlier), Improved Initiative for the duelist. Under EitR, see the EitR chapter: '
        'the two-handed and archer plans free up two to three slots.')


def plans(g, ask):
    c = g.chapter('Feat Plans, 1st to 19th', 'Six common builds, feat by feat', key='plans')
    c.p('A starting point, not a rule. Swap in the feats your class tome or your party needs; keep the order of each chain.', 'small')
    c.plans(PLAN_COLUMNS, [(lvl, list(p)) for lvl, *p in PLANS], note=NOTE)
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'tier_based': False,
                    'rows': [{'lvl': lvl, 'plans': list(p)} for lvl, *p in PLANS]}


def by_class(g, path):
    c = g.chapter('Feats by Class', 'What each class tome rates Essential and Great', key='by-class')
    c.p('Each class tome rates feats for its own class, so the same feat can be a 5 there and a 3 here. This table lists the feats each '
        'tome rates 5 and 4, so you can see at once what your class wants. Every name links to its entry in this guide; '
        'the class tome has the full list with notes, and the character builder shows the class tome\'s ratings first.', 'small')
    with open(path, encoding='utf-8') as fh:
        tomes = json.load(fh)
    # every feat is rated in this guide (build chapters or A to Z), so every name the reference files know links to its entry
    known = lambda n: g._ref.find('feat', n) is not None
    fmt = lambda names: ', '.join(f'[[{n}]]' if known(n) else n for n in names) or '—'
    rows = [[f'**{t["tome"].replace(" Guide (MF1)", "")}**', fmt(t['five']), fmt(t['four'])] for t in tomes]
    c.table(['Class tome', 'Essential (5)', 'Great (4)'], rows, [0.15, 0.33, 0.52])
