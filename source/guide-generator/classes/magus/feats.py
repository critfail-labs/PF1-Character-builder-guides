"""Magus tome: bonus feats, feats by role, and feat plans 1 to 20.

Prerequisites were checked against each feat's record and text in builder-ref. Lvl is the earliest single-class magus level that meets
the prerequisites with 3/4 BAB (BAB +1 at 2nd, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +13 at 18th) and a feat at odd levels.
The generator does not model fighter training (half magus level as fighter level from 10th), so feats that need fighter levels carry
bonus= with the level fighter training reaches them. EitR notes come from The Elephant in the Room (Table 1-1, Appendices I and II).
"""

PLAN_COLUMNS = ['Dex crit-fisher (scimitar)', 'Strength blade (longsword)', 'Archer (eldritch archer, longbow)']
# A magus gets a feat at every odd level, a bonus feat (combat, item creation or metamagic) at 5th, 11th and 17th,
# and a human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Weapon Finesse · Combat Casting (human)', 'Combat Casting · Improved Initiative (human)',
     'Point-Blank Shot · Precise Shot (human)'),
    ('3', 'Dervish Dance', 'Power Attack', 'Rapid Shot'),
    ('5', 'Intensified Spell · bonus: Arcane Strike', 'Intensified Spell · bonus: Weapon Focus (longsword)',
     'Combat Casting · bonus: Deadly Aim'),
    ('7', 'Improved Initiative', 'Extra Arcana', 'Intensified Spell'),
    ('9', 'Extra Arcana', 'Toughness', 'Manyshot'),
    ('11', 'Toughness · bonus: Weapon Specialization (scimitar)', 'Quicken Spell · bonus: Weapon Specialization (longsword)',
     'Clustered Shots · bonus: Weapon Focus (longbow)'),
    ('13', 'Critical Focus', 'Critical Focus', 'Improved Initiative'),
    ('15', 'Quicken Spell', 'Dimensional Agility', 'Quicken Spell'),
    ('17', 'Bleeding Critical · bonus: Greater Weapon Focus (scimitar)', 'Dazing Spell · bonus: Greater Weapon Focus (longsword)',
     'Extra Arcana · bonus: Improved Critical (longbow)'),
    ('19', 'Dimensional Agility', 'Staggering Critical', 'Toughness'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Bonus feats, magus feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('A Dex magus needs [[Weapon Finesse]] and [[Dervish Dance]] (Perform (dance) 2 ranks, so 3rd at the earliest). A Strength magus '
             'takes [[Power Attack]] at 3rd, not 1st: 3/4 BAB means BAB +1 only at 2nd. Everyone wants [[Intensified Spell]] by 5th, '
             '[[Extra Arcana]] for a second key arcana, [[Combat Casting]] until improved spell combat, and [[Quicken Spell]] once you have '
             'the high slots. Keen from the pool doesn\'t stack with [[Improved Critical]], so crit-fishers skip that feat.')
    c.h('What the bonus feats allow')
    c.p('At 5th, 11th and 17th a magus gains a bonus feat that must be a **combat**, **item creation** or **metamagic** feat, and he must meet its '
        'prerequisites as normal. That rules out [[Extra Arcana]], [[Extra Arcane Pool]], [[Combat Casting]], [[Toughness]], [[Spell Penetration]] '
        'and the save feats: take those with normal feats. Good bonus picks: [[Intensified Spell]], [[Arcane Strike]], [[Weapon Focus]], '
        '[[Weapon Specialization]] at 11th (fighter training makes you a 5th-level fighter for feats), [[Quicken Spell]], [[Critical Focus]] '
        '(12th at the earliest, so 17th as a bonus feat), [[Greater Weapon Focus]] at 17th (fighter level 8), [[Craft Magic Arms and Armor]].',
        'small')
    c.p(f'Lvl is the earliest magus level whose BAB, caster level, skill ranks and earlier feats meet the prerequisites (ability scores aside). '
        f'Fighter-level feats show the level fighter training reaches them (Weapon Specialization at 11th, Disruptive at 12th, Greater Weapon '
        f'Focus at 17th). Feats whose prerequisites EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
4 | Extra Arcana | One more magus arcana. A general feat, so not a bonus feat pick. Take it for Arcane Accuracy plus Spell Shield early. | lvl=3
3 | Extra Arcane Pool | +2 arcane pool points. More spell recall and arcana uses. A general feat. | lvl=1
3 | Accursed Hex | A hexcrafter can retry a once-a-day hex (misfortune, slumber, evil eye) on a creature that saved, before the end of his next turn. | lvl=4
3 | Extra Hex | One more witch hex for a hexcrafter. | lvl=4
2 | Maximized Spellstrike | 3 points to maximize a spellstrike spell against a foe denied its Dex bonus. Needs the maximized magic arcana (12th) and Quick Draw. | lvl=12
2 | Disruptive Recall | When your attack disrupts an enemy arcane caster\'s spell, recall one of your spells for free. Spellcraft 5 ranks. | lvl=5
1 | Banishing Critical | A confirmed critical with Arcane Strike or a pool weapon can send an identified summoned creature home (Will negates). Spellcraft 8 ranks. | lvl=8
''', title='Magus feats', sort=True)
    c.rated('feat', f'''
5 | Weapon Finesse | Dex to hit with light weapons, rapiers and the like. The gate to Dervish Dance for a Dex magus. | lvl=1; eitr=X:Removed. Finesse weapons use Dex to hit with no feat.
5 | Dervish Dance | Dex to attack and damage with a one-handed scimitar and nothing in your off hand: it works with spell combat\'s empty hand. Needs Dex 13, Weapon Finesse and Perform (dance) 2 ranks, so 3rd at the earliest. | lvl=2; eitr=4:Its Weapon Finesse prerequisite is removed by EitR. {E}
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB. Needs BAB +1: 3rd at the earliest for a magus (BAB +1 at 2nd, no feat at 2nd). | lvl=2; eitr=X:Removed. Risky Strike is free at BAB +1, but its bonus never applies to touch attacks.
4 | Arcane Strike | A swift action: +1 weapon damage (+1 per five caster levels) and magic for DR. A cheap combat feat for your 5th-level bonus slot, and the gate to Riving Strike. | lvl=1
3 | Riving Strike | A foe you hit with Arcane Strike takes –2 on saves against spells for a round. Helps a hexcrafter or a magus with save spells. | lvl=1
4 | Weapon Focus | +1 attack with one weapon. Name the weapon: Weapon Focus (scimitar). | lvl=2; eitr=3:Covers a whole weapon group.
3 | Weapon Specialization | +2 damage with one weapon. Fighter level 4: fighter training makes it legal at 11th, your bonus feat level. | lvl=11; bonus=fighter training
2 | Greater Weapon Focus | Another +1 attack. Fighter level 8: magus 16th through fighter training, so the 17th-level bonus feat. | lvl=17; bonus=fighter training
3 | Critical Focus | +4 to confirm critical hits, and the gate to the critical feats. BAB +9: 12th, so your 13th-level feat. | lvl=12
3 | Bleeding Critical | Crits with a slashing or piercing weapon add 2d6 bleed. BAB +11. | lvl=15
3 | Staggering Critical | Crits stagger (Fortitude negates). BAB +13. | lvl=18
2 | Sickening Critical | Crits sicken for a minute, no save. BAB +11. | lvl=15
2 | Improved Critical | Doubles the threat range, but doesn\'t stack with keen from your pool or [[Keen Edge]]. Take it only for a bow, or if you spend the pool on other properties. BAB +8: 11th. | lvl=11; eitr=4:Covers a whole weapon group.
4 | Improved Initiative | +4 initiative. You want spell combat or a buff before the enemy acts. | lvl=1
3 | Dimensional Agility | Act after casting [[Dimension Door]] (10th), and +4 on concentration for teleport spells. The start of the teleport chain. | lvl=10
3 | Dimensional Assault | Dimension door as a charge, teleporting up to double your speed. | lvl=10
3 | Dimensional Dervish | A full attack with dimension door as a swift action, teleporting between attacks. Needs BAB +6 and the chain: a spell combat round of teleporting strikes from 11th. | lvl=10
3 | Quick Draw | Draw a weapon as a free action. Needed for Maximized Spellstrike. | lvl=2
2 | Combat Reflexes | More attacks of opportunity. For a kensai (superior reflexes) or a reach magus with [[Long Arm]]. | lvl=1
2 | Dodge | +1 dodge AC. Gate to Mobility and to the Spire Defender\'s free feats. | lvl=1; eitr=2:Merged with Mobility.
2 | Lunge | +5 ft. reach for –2 AC. BAB +6. | lvl=8
2 | Fencing Grace | Dex to damage with a rapier, but official\'s FAQ says Slashing Grace\'s identical wording doesn\'t allow spell combat. Use Dervish Dance instead. | lvl=2; eitr=2:Its Weapon Finesse prerequisite is removed by EitR. {E}
1 | Slashing Grace | Dex to damage with a slashing weapon, but the official FAQ says it doesn\'t work with spell combat. | lvl=2; eitr=1:Its Weapon Finesse prerequisite is removed by EitR. {E}
2 | Disruptive | Foes you threaten take +4 on the DC to cast defensively. Fighter level 6 (12th through fighter training) or the arcana at 6th. | lvl=12; bonus=fighter training or the disruptive arcana
''', title='Melee and combat feats', sort=True)
    c.rated('feat', f'''
5 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate to the archery feats. | lvl=1; eitr=5:Needs Precise Shot first.
5 | Precise Shot | No –4 for shooting into melee. Your foes are always in melee with someone. | lvl=1; eitr=5:No prerequisite.
4 | Rapid Shot | One extra arrow in a full attack (and in ranged spell combat). | lvl=1
4 | Deadly Aim | –1 attack for +2 ranged damage, rising with BAB. BAB +1. | lvl=2; eitr=X:Removed. Risky Strike works with bows too, but not on touch attacks.
4 | Manyshot | Two arrows with the first shot of a full attack. Dex 17 and BAB +6: 8th, your 9th-level feat. | lvl=8
3 | Clustered Shots | Total your full-attack damage before DR. BAB +6. | lvl=8
''', title='Archery (eldritch archer and myrmidarch)', sort=True)
    c.rated('feat', f'''
5 | Intensified Spell | +5 to a damage spell\'s dice cap for +1 level. [[Shocking Grasp]] keeps growing past 5d6 from 6th. With [[Magical Lineage]] it stays a 1st-level spell. | lvl=1
4 | Quicken Spell | A spell as a swift action for +4 levels: a quickened [[Shocking Grasp]] (5th-level slot, 13th) plus spell combat is two spells in a round. | lvl=1
3 | Empower Spell | +50% damage for +2 levels. Empowered magic (the arcana) does it once a day for free. | lvl=1
3 | Dazing Spell | A creature damaged by the spell is dazed for rounds equal to the spell\'s level (save negates; a Will save if the spell has none). +3 levels: a dazing shocking grasp is a 4th-level slot, castable from 10th. | lvl=1
3 | Extend Spell | Double duration for +1 level. Extended [[Mirror Image]] or [[Haste]] before a fight. | lvl=1
2 | Maximize Spell | Maximum damage for +3 levels. The maximized magic arcana is cheaper. | lvl=1
2 | Reach Spell | A touch spell becomes close range for +1 level, but then it isn\'t a touch spell for spellstrike. | lvl=1
2 | Elemental Spell | Change a spell\'s energy type for +1 level, to get past resistances. | lvl=1; eitr=3:Costs no spell level under EitR.
2 | Persistent Spell | A foe who saves must save again, +2 levels. For a hexcrafter\'s or controller\'s save spells. | lvl=1
3 | Spell Perfection | One spell gets one metamagic for free. Spellcraft 15 ranks and three metamagic feats: an intensified, quickened shocking grasp. | lvl=15
''', title='Metamagic', sort=True)
    c.rated('feat', f'''
4 | Combat Casting | +4 on concentration to cast defensively. Spell combat lives on concentration until improved spell combat at 8th. A general feat: not a bonus feat. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. You are on a d8 in melee. | lvl=1
3 | Spell Penetration | +2 to beat spell resistance. Your touch spells allow SR. | lvl=1
2 | Greater Spell Penetration | Another +2 against spell resistance. | lvl=1
2 | Iron Will | +2 Will. Will is already good. | lvl=1
2 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
2 | Magical Aptitude | +2 Spellcraft and Use Magic Device. | lvl=1
1 | Spell Focus | +1 DC in one school. Your best spells use attack rolls, not saves. | lvl=1
1 | Arcane Armor Training | 10% less spell failure. A magus casts in his own armor with no failure; only a shield user needs it. | lvl=3
''', title='Spellcasting and general feats', sort=True)
    c.rated('feat', f'''
3 | Craft Magic Arms and Armor | Your own +1 scimitar and mithral breastplate at half price. An item creation feat, so a legal bonus feat. Caster level 5. | lvl=5
3 | Craft Wondrous Item | Belts, headbands and cloaks at half price. Caster level 3. | lvl=3
2 | Craft Wand | Wands of [[Shocking Grasp]] for a wand wielder, or [[Shield]]. Caster level 5. | lvl=5
2 | Scribe Scroll | Scrolls of the spells you want once a day. | lvl=1
''', title='Item creation', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='A magus gets a feat at odd levels and a combat, item creation or metamagic bonus feat at 5th, 11th and 17th. Checked: Dervish Dance '
                 'needs Perform (dance) 2 ranks (3rd); Power Attack and Deadly Aim BAB +1 (3rd, as feats come at odd levels); Manyshot Dex 17 and '
                 'BAB +6; Clustered Shots BAB +6; Weapon Specialization fighter level 4 (fighter training at 10th makes it legal for the 11th-level '
                 'bonus feat); Critical Focus BAB +9 (12th, so the 13th-level feat); Bleeding Critical BAB +11; Staggering Critical BAB +13; '
                 'Greater Weapon Focus fighter level 8 (magus 16); Improved Critical BAB +8; Dimensional Agility needs [[Dimension Door]] (10th). '
                 'A non-human drops the second 1st-level feat. Under EitR, drop Weapon Finesse and Power Attack (Risky Strike is free), and take '
                 'Precise Shot before Point-Blank Shot (see [[ch:the-elephant-in-the-room]]).')
