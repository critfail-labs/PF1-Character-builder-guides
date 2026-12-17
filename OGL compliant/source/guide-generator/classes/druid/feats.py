"""Druid tome: feats by role, the companion's own feats, and feat plans 1 to 20."""
from .feat_data import FEAT_GROUPS, COMPANION_FEATS

PLAN_COLUMNS = ['Controller (sample Build A)', 'Wild shape brawler (sample Build B)', 'Companion master']
# Druid feats come at odd levels; a human adds one at 1st (shown after the dot).
PLANS = [
    ('1', 'Spell Focus (conjuration) · Augment Summoning (human)', 'Improved Initiative', 'Improved Initiative · Spell Focus (conjuration) (human)'),
    ('3', 'Improved Initiative', 'Power Attack', 'Totem Beast'),
    ('5', 'Natural Spell', 'Natural Spell', 'Natural Spell'),
    ('7', 'Superior Summoning', 'Planar Wild Shape', 'Extend Spell'),
    ('9', 'Quicken Spell', 'Powerful Shape', 'Quicken Spell'),
    ('11', 'Extend Spell', 'Mutated Shape', 'Improved Share Spells'),
    ('13', 'Spell Penetration', 'Lunge', 'Persistent Spell'),
    ('15', 'Greater Spell Penetration', 'Quicken Spell', 'Spell Penetration'),
    ('17', 'Persistent Spell', 'Combat Reflexes', 'Greater Spell Penetration'),
    ('19', 'Selective Spell', 'Improved Natural Attack (bite)', 'Dazing Spell'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Wild shape, casting, summoning, your companion, teamwork and item creation', key='feats')
    c.bottom('Every druid who wild shapes takes [[Natural Spell]] at 5th. A caster wants [[Augment Summoning]] (through [[Spell Focus]] '
             '(conjuration)), [[Superior Summoning]], [[Quicken Spell]] and [[Extend Spell]]. A brawler wants [[Power Attack]], [[Powerful Shape]] '
             'and the wild shape feats that need Wis 19 ([[Mutated Shape]], [[Energized Wild Shape]]). A druid gets only the normal feats '
             '(1st and every odd level), so pick one role first.')
    c.p(f'Lvl is the earliest druid level that meets the prerequisites. Feats that need a natural attack or a body part work only in forms that have '
        f'it (Ask Your GM #{ask["natural"]}).', 'small')
    for title, rows in FEAT_GROUPS:
        c.h(title)
        c.rated('feat', rows.replace('{ASK_EITR}', str(ask['eitr'])).replace('{ASK_LEAD}', str(ask['leadership'])))
    c.h('Feats your companion takes')
    c.p('The companion gets its own feats as it gains Hit Dice (see the companion progression table in Nature Bond). An animal with Int 1 or 2 '
        'picks from the companion feat list in the rules; at Int 3 or more it can take any feat it qualifies for. Under EitR the list is shorter: '
        'Acrobatic, Armor Proficiency, Athletic, Blind-Fight, Combat Reflexes, Diehard, Dodge, Endurance, Great Fortitude, Improved Initiative, '
        'Improved Natural Attack, Intimidating Prowess, Iron Will, Lightning Reflexes, Powerful Maneuvers, Run, Skill Focus, Spring Attack, '
        'Stealthy, Toughness and Weapon Focus.', 'small')
    c.rated('cfeat', COMPANION_FEATS.replace('{ASK_EITR}', str(ask['eitr'])))
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites are checked: Natural Spell needs Wis 13 and wild shape (4th); Superior Summoning caster level 3; Planar Wild Shape '
                 'Knowledge (planes) 5 ranks; Powerful Shape druid 8; Mutated Shape Wis 19 and BAB +6 (the half-orc has Wis 19 by 8th); Improved '
                 'Share Spells and Selective Spell Spellcraft 10 ranks; Lunge BAB +6; Improved Natural Attack BAB +4. Under EitR the brawler '
                 'takes Powerful Maneuvers at 3rd instead of Power Attack.')
