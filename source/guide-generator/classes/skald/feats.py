"""Skald tome: raging song feats, combat feats, spellcasting feats, teamwork feats for the battle scion, and feat plans 1 to 20.

Prerequisites were checked against each feat's record and text in builder-ref. Lvl is the earliest single-class skald level that meets
the prerequisites (3/4 BAB: +1 at 2nd, +4 at 5th, +6 at 8th, +8 at 11th, +10 at 14th; caster level equals skald level). A skald has no
bonus feats of his own beyond Scribe Scroll at 1st: feats come at odd levels and a human adds one at 1st. Power Attack needs BAB +1, so it
comes at 3rd at the earliest. EitR notes come from The Elephant in the Room (Table 1-1, Appendices I and II).
"""

PLAN_COLUMNS = ['War chanter (greatsword)', 'Spirit chorus (spear and shield)', 'Urban archer (longbow)']
# Feats at every odd level; a human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Lingering Performance · Improved Initiative (human)', 'Lingering Performance · Extra Performance (human)',
     'Point-Blank Shot · Precise Shot (human)'),
    ('3', 'Power Attack', 'Skald\'s Vigor', 'Rapid Shot'),
    ('5', 'Furious Focus', 'Improved Initiative', 'Deadly Aim'),
    ('7', 'Skald\'s Vigor', 'Extend Spell', 'Lingering Performance'),
    ('9', 'Toughness', 'Shield Focus', 'Improved Initiative'),
    ('11', 'Discordant Voice', 'Discordant Voice', 'Discordant Voice'),
    ('13', 'Greater Skald\'s Vigor', 'Greater Skald\'s Vigor', 'Manyshot'),
    ('15', 'Improved Critical (greatsword)', 'Toughness', 'Improved Critical (longbow)'),
    ('17', 'Reckless Rage', 'Iron Will', 'Skald\'s Vigor'),
    ('19', 'Extra Performance', 'Extra Performance', 'Toughness'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Raging song feats, combat feats, then spellcasting and teamwork; feat plans to 20th', key='feats')
    c.bottom('[[Lingering Performance]] works with raging song (the class text says it counts as bardic performance): stop singing every '
             'third round and save a third of your rounds. Then [[Power Attack]] at 3rd for a front-liner, [[Improved Initiative]], '
             '[[Skald\'s Vigor]] and, from 10th, [[Discordant Voice]] (+1d6 sonic on every ally\'s weapon hits) and [[Greater Skald\'s Vigor]].')
    c.p(f'Lvl is the earliest skald level whose BAB, caster level, skill ranks and earlier feats meet the prerequisites (ability scores aside). '
        f'Feats that name bardic performance work with raging song for any effect that affects bardic performances (class text); whether a '
        f'feat whose prerequisite names "bardic performance class feature" is open to a skald is a table call when the feat doesn\'t also name '
        f'raging song.', 'small')
    c.rated('feat', '''
5 | Lingering Performance | Song bonuses last 2 rounds after you stop. Sing one round, rest two: a third of the rounds for the same effect. A new song ends the old one. | lvl=1
4 | Discordant Voice | While you run a supernatural performance, allies within 30 ft. deal +1d6 sonic with weapon hits (projectiles only within 30 ft.). Inspired rage is supernatural. Perform (oratory or sing) 10 ranks. | lvl=10
4 | Greater Skald\'s Vigor | Your allies share the fast healing from Skald\'s Vigor while you sing. Needs Perform 10 ranks (the feat says "song": sing). | lvl=10
3 | Skald\'s Vigor | Fast healing equal to your song\'s Str bonus (2, 4 at 8th, 6 at 16th) while you keep singing. | lvl=1
3 | Extra Performance | +6 raging song rounds a day. Take it if Lingering Performance isn\'t enough. | lvl=1
2 | Recovered Rage | Regain a round of song when you drop a foe of at least half your Hit Dice. | lvl=1
2 | Stouthearted | While singing, spend a round of song to reroll a failed save against fear. | lvl=1
2 | Intimidating Performance | When you start the song as a move or swift action (from 7th), demoralize a foe with a Perform check as a standard action. | lvl=7
2 | Extra Rage Power | One more rage power, for you only: the official FAQ says powers from another source aren\'t shared with your allies. | lvl=3
''', title='Raging song feats', sort=True)
    c.rated('feat', '''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), rising with BAB. Inspired rage\'s Str covers the penalty. BAB +1: 3rd at the earliest. | lvl=2; eitr=X:Removed. Risky Strike gives the same trade free at BAB +1.
4 | Improved Initiative | +4 initiative: the song starts before the enemy acts. | lvl=1
3 | Furious Focus | No Power Attack penalty on the first attack each round, with a two-handed weapon (or a one-handed weapon in two hands). No help with a weapon and shield. | lvl=2
3 | Reckless Rage | While raging or singing, Power Attack takes 1 more off attack and adds 2 more damage. | lvl=2
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
3 | Combat Reflexes | More attacks of opportunity; with a reach weapon and the quick reflexes power. | lvl=1
3 | Improved Critical | Double threat range with one weapon; name it: Improved Critical (greatsword). BAB +8: 11th. | lvl=11
3 | Arcane Strike | A swift action: +1 weapon damage (+1 per five caster levels) and magic for DR. Competes with Power Attack for value. | lvl=1
2 | Weapon Focus | +1 attack with one weapon; name it: Weapon Focus (greatsword). BAB +1. | lvl=2; eitr=3:Covers a whole weapon group.
2 | Vital Strike | Extra weapon dice on a single attack. Pounce makes full attacks easy instead. |
2 | Cleave | A second attack when the first hits. Needs Power Attack. | lvl=2; eitr=3:Needs Str 13 and BAB +1, not Power Attack.
2 | Dazzling Display | Demoralize every foe within 30 ft.; needs Weapon Focus. | lvl=2
2 | Shield Focus | +1 shield AC. | lvl=2
2 | Combat Casting | +4 on concentration to cast defensively. | lvl=1
2 | Intimidating Prowess | Str on Intimidate. The warlord gets it free. | lvl=1
2 | Iron Will | +2 Will. | lvl=1
2 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
''', title='Combat and defensive feats', sort=True)
    c.rated('feat', '''
4 | Point-Blank Shot | +1 attack and damage within 30 ft. | lvl=1; eitr=2:Needs Precise Shot first.
4 | Precise Shot | No –4 for shooting into melee. | lvl=1; eitr=3:No prerequisite.
4 | Rapid Shot | One more arrow on a full attack. Dex 13 and Point-Blank Shot. | lvl=1
3 | Deadly Aim | Power Attack for bows. Dex 13, BAB +1. | lvl=2; eitr=X:Removed.
3 | Manyshot | Two arrows with the first attack. BAB +6. | lvl=8
''', title='Archery feats (urban skald)', sort=True)
    c.rated('feat', '''
4 | Outflank | Flanking gives +4, and your crits let a flanking ally make an attack of opportunity. BAB +4.
4 | Precise Strike | +1d6 precision damage when you and an ally with it flank. Dex 13, BAB +1. | lvl=2
3 | Paired Opportunists | +4 on attacks of opportunity beside an ally with it, and foes who provoke from them provoke from you. | lvl=1
3 | Coordinated Charge | Charge as an immediate action when an ally with it charges. Two other teamwork feats and BAB +10. | lvl=14
''', title='Teamwork feats (battle scion)', sort=True)
    c.rated('feat', '''
3 | Extend Spell | +1 level: double duration. Extended [[Heroism]] lasts 20 minutes a level. Lengthens casting time when cast spontaneously. | lvl=1
3 | Craft Wondrous Item | Your headband, cloak and belt at half price. Caster level 3. | lvl=3
2 | Spell Focus | +1 DC in one school (enchantment for [[Hideous Laughter]] and [[Hold Person]]). | lvl=1
2 | Quicken Spell | +4 levels for a swift-action spell. Costly with few high slots; a lesser rod is cheaper. | lvl=1
2 | Craft Magic Arms and Armor | Your weapon and armor at half price. Caster level 5. | lvl=5
2 | Spellsong | Hide casting in a performance, or keep a performance going while you cast. Needs Cha 13 and "bardic performance class ability". | lvl=1
2 | Armor Proficiency, Heavy | Heavy armor, but somatic skald spells then risk spell failure. Rarely worth it. | lvl=1
''', title='Spellcasting, crafting and armor feats', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='A skald gets a feat at odd levels; a human adds one at 1st; Scribe Scroll is free at 1st. Checked: Power Attack and Furious '
                 'Focus need BAB +1 (2nd, so the 3rd-level feat); Rapid Shot needs Dex 13 and Point-Blank Shot; Deadly Aim BAB +1; Discordant '
                 'Voice and Greater Skald\'s Vigor 10 Perform ranks; Manyshot BAB +6 (8th); Improved Critical BAB +8 (11th). A non-human '
                 'drops the second 1st-level feat. Under EitR, drop Power Attack and Deadly Aim (Risky Strike is free) and take Precise Shot '
                 'before Point-Blank Shot (see [[ch:the-elephant-in-the-room]]).')
