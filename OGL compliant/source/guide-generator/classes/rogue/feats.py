"""Rogue tome: feats by fighting style, and feat and talent plans 1 to 20."""
from .feat_data import FEAT_GROUPS

PLAN_COLUMNS = ['Two-weapon (sample build)', 'Sniper (shortbow)', 'Feint duelist (rapier)']
PLANS = [
    ('1', 'Two-Weapon Fighting · Improved Initiative (human); Weapon Finesse (free)', 'Point-Blank Shot · Precise Shot (human)', 'Combat Expertise · Improved Feint (human)'),
    ('2', 'Weapon Training (T)', 'Weapon Training (T)', 'Weapon Training (T)'),
    ('3', 'Dodge; finesse training: short sword', 'Rapid Shot', 'Dodge; finesse training: rapier'),
    ('4', 'Minor Magic (T)', 'Minor Magic (T)', 'Minor Magic (T)'),
    ('5', 'Combat Reflexes; edge: Stealth', 'Improved Initiative; edge: Stealth', 'Improved Initiative; edge: Bluff'),
    ('6', 'Major Magic (T)', 'Major Magic (T)', 'Major Magic (T)'),
    ('7', 'Iron Will', 'Deadly Aim', 'Iron Will'),
    ('8', 'Offensive Defense (T)', 'Stealthy Sniper (T)', 'Offensive Defense (T)'),
    ('9', 'Improved Two-Weapon Fighting', 'Manyshot', 'Greater Feint'),
    ('10', 'Dispelling Attack (T); edge: Acrobatics', 'Dispelling Attack (T); edge: Perception', 'Dispelling Attack (T); edge: Stealth'),
    ('11', 'Improved Critical', 'Clustered Shots', 'Improved Critical'),
    ('12', 'Improved Evasion (T)', 'Improved Evasion (T)', 'Improved Evasion (T)'),
    ('13', 'Critical Focus', 'Iron Will', 'Critical Focus'),
    ('14', 'Opportunist (T)', 'Superior Sniper (T)', 'Opportunist (T)'),
    ('15', 'Greater Two-Weapon Fighting; edge: Perception', 'Improved Precise Shot; edge: Acrobatics', 'Combat Reflexes; edge: Acrobatics'),
    ('16', 'Slippery Mind (T)', 'Slippery Mind (T)', 'Slippery Mind (T)'),
    ('17', 'Bleeding Critical', 'Toughness', 'Toughness'),
    ('18', 'Defensive Roll (T)', 'Defensive Roll (T)', 'Defensive Roll (T)'),
    ('19', 'Great Fortitude; finesse training: dagger', 'Great Fortitude', 'Great Fortitude'),
    ('20', 'Crippling Strike (T); edge: Disable Device', 'Crippling Strike (T); edge: Use Magic Device', 'Crippling Strike (T); edge: Perception'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Sneak attack, two-weapon, feinting, ranged, maneuvers, defense and skills', key='feats')
    c.bottom('A rogue gets only the normal feats (1st and every odd level), so spend them on your style\'s core chain: [[Two-Weapon Fighting]] '
             'for most melee rogues, [[Point-Blank Shot]] and [[Rapid Shot]] for a sniper, [[Improved Feint]] and [[Greater Feint]] for a duelist. '
             '[[Improved Initiative]] pays for itself in flat-footed sneak attacks. Talents like [[Combat Trick]] and [[Weapon Training]] add feats.')
    c.p('The Unchained rogue gets [[Weapon Finesse]] free and Dex to damage from finesse training, so the Core rogue\'s Dex-to-damage feats '
        '([[Fencing Grace]], [[Slashing Grace]]) matter only to a Core rogue.', 'small')
    for title, rows in FEAT_GROUPS:
        c.h(title)
        c.rated('feat', rows.replace('{ASK_EITR}', str(ask['eitr'])))
    c.h('Feat and talent plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Unchained rogue, human, 25-point buy, Dex 18 before race. (T) marks a rogue talent; "edge" is the rogue\'s edge skill. '
                 'Prerequisites are checked: Greater Feint and Manyshot need BAB +6 (9th), Improved Precise Shot and Greater Two-Weapon Fighting '
                 'need BAB +11 and Dex 19 (15th), Bleeding Critical BAB +11.')
