"""Fighter tome: feats by fighting style and feat plans 1 to 20."""
from .feat_data import FEAT_GROUPS

PLAN_COLUMNS = ['Two-handed', 'Archer', 'Reach and trip']
# A fighter gets a feat at every level: a normal feat at odd levels and a bonus combat feat at 1st and even levels, so 1st shows two.
# AWT = Advanced Weapon Training (the option chosen in brackets).
PLANS = [
    ('1', 'Power Attack · Furious Focus', 'Point-Blank Shot · Precise Shot', 'Combat Expertise · Improved Trip'),
    ('2', 'Weapon Focus (greatsword)', 'Rapid Shot', 'Combat Reflexes'),
    ('3', 'Improved Initiative', 'Weapon Focus (composite longbow)', 'Power Attack'),
    ('4', 'Weapon Specialization', 'Weapon Specialization', 'Weapon Focus (glaive)'),
    ('5', 'AWT (Trained Initiative)', 'Deadly Aim', 'Weapon Specialization'),
    ('6', 'Vital Strike', 'Manyshot', 'Greater Trip'),
    ('7', 'Iron Will', 'Clustered Shots', 'Iron Will'),
    ('8', 'Greater Weapon Focus', 'Greater Weapon Focus', 'Greater Weapon Focus'),
    ('9', 'Improved Critical', 'Improved Initiative', 'Felling Smash'),
    ('10', 'AWT (Weapon Specialist)', 'AWT (Trained Initiative)', 'AWT (Trained Initiative)'),
    ('11', 'Critical Focus', 'Improved Precise Shot', 'Disruptive'),
    ('12', 'Greater Weapon Specialization', 'Greater Weapon Specialization', 'Spellbreaker'),
    ('13', 'Staggering Critical', 'Iron Will', 'Stand Still'),
    ('14', 'Sickening Critical', 'Improved Critical', 'Greater Weapon Specialization'),
    ('15', 'AWT (Warrior Spirit)', 'AWT (Weapon Specialist)', 'AWT (Weapon Specialist)'),
    ('16', 'Critical Mastery', 'Pinpoint Targeting', 'Improved Initiative'),
    ('17', 'Penetrating Strike', 'Critical Focus', 'Improved Critical'),
    ('18', 'Dreadful Carnage', 'Snap Shot', 'Critical Focus'),
    ('19', 'Improved Iron Will', 'Improved Snap Shot', 'Penetrating Strike'),
    ('20', 'AWT (Fighter\'s Reflexes)', 'AWT (Fighter\'s Reflexes)', 'AWT (Fighter\'s Reflexes)'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Weapon feats, fighter-only feats and every fighting style', key='feats')
    c.bottom('Every fighter takes [[Weapon Focus]], [[Weapon Specialization]] (4th) and [[Advanced Weapon Training]] (5th, 10th, 15th, 20th) '
             'with his main weapon. Then pick one style and finish its chain early: [[Power Attack]] and [[Furious Focus]] for two-handed, the '
             '[[Point-Blank Shot]] chain for archery, [[Combat Reflexes]] and [[Improved Trip]] for reach. Add [[Iron Will]] and [[Improved '
             'Initiative]] by 9th. A human adds a third feat at 1st.')
    c.p(f'Lvl is the earliest fighter level that meets the prerequisites (ability scores aside). Feats from The Elephant in the Room that have no '
        f'Official version (Powerful Maneuvers, Deft Maneuvers, Weapon Proficiency, Iron Guard, Whirling Cleave and others) are listed in '
        f'[[ch:the-elephant-in-the-room]]. With Unchained stamina, each combat feat also gains a combat trick (Ask Your GM #{ask["stamina"]}).',
        'small')
    for title, rows in FEAT_GROUPS:
        c.h(title)
        c.rated('feat', rows.replace('{ASK_EITR}', str(ask['eitr'])).replace('{ASK_LEAD}', str(ask['leadership']))
                .replace('{ASK_STAMINA}', str(ask['stamina'])), sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites are checked: Furious Focus needs Str 13 and Power Attack; Weapon Specialization fighter 4; Greater Weapon Focus '
                 'fighter 8; Greater Weapon Specialization fighter 12; Advanced Weapon Training fighter 5 and once per 5 levels; Manyshot Dex 17 '
                 'and BAB +6; Improved Precise Shot Dex 19 and BAB +11; Pinpoint Targeting BAB +16; Critical Focus BAB +9; Staggering Critical '
                 'BAB +13; Critical Mastery fighter 14 and two critical feats; Penetrating Strike fighter 12; Disruptive fighter 6; Spellbreaker '
                 'fighter 10; Felling Smash Int 13, Combat Expertise, Improved Trip, Power Attack and BAB +6; Dreadful Carnage Str 15 and BAB +11. '
                 'A human adds one feat at 1st: Weapon Focus for the two-handed and reach plans (move the 2nd- and 4th-level picks earlier), '
                 'Rapid Shot for the archer. Under EitR, drop Power Attack, Deadly Aim and Combat Expertise (Risky Strike and Defensive Stance are '
                 'free), take Deft Maneuvers in place of Improved Trip, Precise Shot before Point-Blank Shot, and use the freed slots for Iron Will '
                 'and Improved Initiative early.')
