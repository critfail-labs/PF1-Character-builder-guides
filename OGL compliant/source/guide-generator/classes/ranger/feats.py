"""Ranger tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref; lvl is the earliest single-class ranger level that meets
the prerequisites (full BAB; ability scores aside). Style feats ignore prerequisites, so they are marked only in the notes.
EitR lines are from The Elephant in the Room (Table 1-1, Appendices I to III).
"""

PLAN_COLUMNS = ['Archer', 'Two-weapon (Str)', 'Two-handed with companion']
# A ranger gets a normal feat at odd levels and a combat style feat at 2nd, 6th, 10th, 14th and 18th (marked "style").
# Endurance is free at 3rd. A human adds a feat at 1st (the second feat shown at 1st).
PLANS = [
    ('1', 'Point-Blank Shot · Precise Shot (human)', 'Power Attack · Weapon Focus (kukri) (human)', 'Power Attack · Improved Initiative (human)'),
    ('2', 'style: Rapid Shot', 'style: Two-Weapon Fighting', 'style: Cleave'),
    ('3', 'Deadly Aim', 'Improved Initiative', 'Weapon Focus (greatsword)'),
    ('5', 'Weapon Focus (composite longbow)', 'Combat Reflexes', 'Boon Companion'),
    ('6', 'style: Manyshot', 'style: Improved Two-Weapon Fighting', 'style: Furious Focus'),
    ('7', 'Clustered Shots', 'Iron Will', 'Iron Will'),
    ('9', 'Improved Initiative', 'Improved Critical (kukri)', 'Improved Critical (greatsword)'),
    ('10', 'style: Improved Precise Shot', 'style: Greater Two-Weapon Fighting', 'style: Dreadful Carnage'),
    ('11', 'Improved Critical (composite longbow)', 'Critical Focus', 'Critical Focus'),
    ('13', 'Snap Shot', 'Bleeding Critical', 'Staggering Critical'),
    ('14', 'style: Pinpoint Targeting', 'style: Double Slice', 'style: Great Cleave'),
    ('15', 'Improved Snap Shot', 'Staggering Critical', 'Improved Iron Will'),
    ('17', 'Critical Focus', 'Improved Iron Will', 'Sickening Critical'),
    ('18', 'style: Point-Blank Master', 'style: Two-Weapon Rend', 'style: Improved Sunder'),
    ('19', 'Iron Will', 'Sickening Critical', 'Cornugon Smash'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Ranger feats, then feats by style; feat plans to 20th', key='feats')
    c.bottom('Let the style cover its own chain and spend normal feats on what it lacks: [[Deadly Aim]] and [[Clustered Shots]] for an archer, '
             '[[Power Attack]] for a melee ranger, plus [[Improved Initiative]], [[Iron Will]] and the critical line. With a companion, '
             '[[Boon Companion]] is the best feat a ranger can take: the companion acts at your full level. [[Instant Enemy]] (a spell) makes '
             '[[Favored Defense]] and [[Slayer\'s Knack]] work against anything.')
    c.p(f'Lvl is the earliest ranger level that meets the prerequisites (ability scores aside). A feat you take as a style feat ignores its '
        f'prerequisites; one you take with a normal feat slot doesn\'t. Bonus-feat lists that name feats EitR removes are Ask Your GM #{ask["eitr"]}.',
        'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Boon Companion | Your companion\'s abilities are figured as if your class were 4 levels higher, never above your character level. For a ranger, that is a companion at full level. | lvl=4
4 | Favored Defense | Half your favored enemy bonus as dodge AC and CMD against one favored enemy type. Take it once for your main enemy. | lvl=1
4 | Slayer\'s Knack | Double threat range against one favored enemy type with any weapon (doesn\'t stack with Improved Critical or keen). BAB +6. | lvl=6
4 | Improved Hunter\'s Bond | Allies get your full favored enemy bonus, not half, from the bond to companions. Ranger 9. | lvl=9
3 | Greater Hunter\'s Bond | The bond to companions covers a number of targets equal to your Wis modifier. Ranger 12. | lvl=12
3 | Shared Quarry | Allies sharing your hunter\'s bond bonus get +1 insight on attacks against your quarry (+4 to confirm criticals). | lvl=11
3 | Monstrous Mount | An exotic mount (from the monstrous mounts list) as your companion. Handle Animal and Ride 4 ranks, effective druid level 4. | lvl=7
3 | Monstrous Companion | A magical beast cohort in place of your companion. Handle Animal 7 ranks, effective druid level 7; counts as Leadership. | lvl=10; ask={ask["leadership"]}
3 | Share Feature | Your companion gains camouflage, favored terrain, hide in plain sight, track or woodland stride. | lvl=4
3 | Focused Outsider Expertise | Ignore DR/alignment equal to half your favored enemy (outsider) bonus. | lvl=1
3 | Focused Construct Expertise | Ignore DR and hardness (adamantine and physical types) equal to half your favored enemy (construct) bonus. | lvl=1
3 | Focused Fey Expertise | Half your favored enemy (fey) bonus to confirm criticals, and your weapons count as cold iron against fey. | lvl=1
3 | Focused Undead Expertise | Half your favored enemy (undead) bonus on saves against drain, ability damage and negative energy. | lvl=1
3 | Foebane Magic | Favored enemies take –1 on saves against your spells. | lvl=4
3 | Earth Magic | +1 effective caster level for spell effects in your favored terrain. | lvl=4
3 | Terrain Celerity | +5 ft. speed in your favored terrains, +10 ft. if a favored enemy is in sight. | lvl=3
3 | Flexible Foe | Once a day, swap your favored enemy\'s humanoid or outsider subtype as a swift action. BAB +5. | lvl=5
2 | Natural Pathseeker | Half your favored terrain bonus on Acrobatics, Climb and Swim in that terrain. | lvl=3
2 | Advanced Ranger Trap | +1 DC on your traps\' saves and to find or disable them. Trap class feature and ranger 5. | lvl=5
2 | Learn Ranger Trap | One ranger trap Wis times a day. Survival 5 ranks. For a non-trapper. | lvl=5
2 | Live off the Land | Forage at full speed with +4 on Survival. | lvl=3
''', title='Ranger feats', sort=True)
    c.rated('feat', f'''
5 | Rapid Shot | One extra arrow in a full attack, all at –2. A style feat at 2nd. | lvl=1; eitr=5:Needs Dex 13 and Precise Shot.
5 | Manyshot | Your first full-attack shot fires two arrows. A style feat at 6th, without Dex 17. | lvl=6
5 | Deadly Aim | –1 attack for +2 ranged damage, rising with BAB. Not on the archery list: take it with a normal feat at 1st or 3rd. | lvl=1; eitr=X:Removed. Risky Strike works with bows too.
5 | Point-Blank Shot | +1 attack and damage within 30 ft. The gate to most archery feats. | lvl=1; eitr=5:Needs Precise Shot first.
5 | Precise Shot | No –4 for firing into melee. Every archer with a companion needs it. | lvl=1; eitr=5:No prerequisite.
4 | Clustered Shots | Total your full-attack damage against one foe before DR. | lvl=6
4 | Improved Precise Shot | Ignore cover and concealment short of total. A style feat at 6th, without Dex 19 or BAB +11. | lvl=11
3 | Pinpoint Targeting | One standard-action shot that ignores armor, natural armor and shield bonuses if you don\'t move. Style feat at 10th. | lvl=16
3 | Point-Blank Master | Fire one ranged weapon without provoking. An archery style feat from 6th with only Weapon Focus. | lvl=6; bonus=style; eitr=3:Works with a ranged weapon group, and is on the EitR archery list at 6th.
3 | Snap Shot | Threaten 5 ft. with your bow. | lvl=6
2 | Improved Snap Shot | Threaten 10 ft. with your bow. | lvl=9
3 | Bullseye Shot | A move action: +4 on your next ranged attack this turn. For a single big shot. | lvl=5
2 | Parting Shot | One shot during a withdraw, once an encounter. An archery style feat from 6th. | lvl=6
2 | Far Shot | Range penalties halved. | lvl=1; eitr=2:Needs Precise Shot.
2 | Shot on the Run | Move, shoot and move. | lvl=4
3 | Crossbow Mastery | Reload any crossbow as a free action and fire it as often as a bow. | lvl=1
''', title='Archery', sort=True)
    c.rated('feat', f'''
5 | Two-Weapon Fighting | An extra off-hand attack in each full attack. A style feat at 2nd. | lvl=1
5 | Improved Two-Weapon Fighting | A second off-hand attack at –5. A style feat at 6th, without Dex 17. | lvl=6; eitr=X:Removed, merged into Greater Two-Weapon Fighting (which is on the EitR two-weapon list at 6th).
4 | Greater Two-Weapon Fighting | A third off-hand attack at –10. A style feat at 10th. | lvl=11; eitr=4:Gives all your iterative off-hand attacks. On the EitR two-weapon list at 6th.
4 | Double Slice | Full Str bonus on off-hand damage. A style feat at 2nd. | lvl=1
3 | Two-Weapon Rend | Extra 1d10 + 1-1/2 Str when both weapons hit one foe. A style feat at 10th. | lvl=11
2 | Two-Weapon Defense | +1 shield AC while fighting with two weapons. | lvl=1
3 | Slashing Grace | Dex to damage with one one-handed slashing weapon and nothing in the other hand. Doesn\'t work with two weapons. | lvl=1; eitr=3:Prerequisite Weapon Finesse is removed by EitR. {E}
''', title='Two-weapon fighting', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% two-handed. On the two-handed list at 2nd. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. Style feat at 6th. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1
3 | Great Cleave | Cleave keeps going while you hit. | lvl=4
3 | Dreadful Carnage | Drop a foe and demoralize everyone within 30 ft. Style feat at 10th. | lvl=11
3 | Vital Strike | Double the weapon dice on a single attack-action attack. | lvl=6
2 | Shield of Swings | Halve your full-attack damage for +4 shield AC and CMD. | lvl=1
''', title='Two-handed weapons', sort=True)
    c.rated('feat', f'''
4 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. | lvl=1
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). Style feat at 6th. | lvl=1
4 | Ride-By Attack | Move before and after a mounted charge. | lvl=1
3 | Mounted Skirmisher | A full attack after your mount moves. Style feat at 10th, without Ride 14 ranks. | lvl=14
3 | Mounted Archery | Half the penalty for ranged attacks while mounted. | lvl=1
3 | Trick Riding | Most Ride checks automatic in light armor, and Mounted Combat twice a round. Style feat at 2nd, without Ride 9 ranks. | lvl=9
2 | Mounted Shield | Your shield bonus also protects your mount. | lvl=1
''', title='Mounted combat', sort=True)
    c.rated('feat', f'''
4 | Aspect of the Beast | Claws, low-light vision, a leap or wild instinct. Any natural weapon ranger can take it, even outside a style feat. | lvl=1
3 | Improved Natural Attack | One natural attack deals damage one size larger. | lvl=4
3 | Rending Claws | Extra 1d6 when both claws hit. | lvl=6
3 | Eldritch Claws | Natural attacks count as magic and silver for DR. | lvl=6
2 | Multiattack | –2 instead of –5 on secondary natural attacks. Style feat at 10th. | lvl=1
''', title='Natural weapons (Shapeshifter)', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative. | lvl=1
4 | Iron Will | +2 Will, your weak save. | lvl=1
4 | Improved Critical | Double the threat range of one weapon. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Weapon Focus | +1 attack with one weapon. | lvl=1; eitr=3:Applies to a whole weapon group.
3 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. | lvl=9
3 | Staggering Critical | Criticals stagger (Fortitude). | lvl=13
3 | Bleeding Critical | Criticals add 2d6 bleed. | lvl=11
3 | Sickening Critical | Criticals sicken for a minute, no save. | lvl=11
3 | Combat Reflexes | Extra attacks of opportunity. With a two-weapon ranger or Snap Shot. | lvl=1
3 | Improved Iron Will | Reroll one Will save a day. | lvl=1
3 | Outflank | +4 flanking bonus with an ally who also has it, and your crits provoke from them. Teamwork. | lvl=4
3 | Precise Strike | +1d6 precision damage when flanking with an ally who also has it. Teamwork. | lvl=1
2 | Pack Flanking | You and your companion flank a foe you both threaten while adjacent. Needs Int 13 and Combat Expertise, and the companion needs the feat too. | lvl=4; eitr=2:Its prerequisite Combat Expertise is removed by EitR. {E}
3 | Quick Draw | Draw a weapon as a free action. | lvl=1
3 | Toughness | +3 hp, +1 per Hit Die past 3rd. | lvl=1
3 | Combat Stamina | A stamina pool for Unchained combat tricks. | lvl=1; ask={ask["stamina"]}
2 | Stealth Synergy | You and allies with the feat all use the best Stealth roll. | lvl=1
2 | Lightning Reflexes | +2 Reflex. | lvl=1
2 | Skill Focus | +3 on one skill (Perception or Stealth). | lvl=1
2 | Amateur Gunslinger | One grit point and a 1st-level deed. Only if you use a firearm. | lvl=1
''', title='General and critical feats', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Style feats ignore prerequisites; normal feats are checked: Deadly Aim Dex 13 and BAB +1; Clustered Shots Point-Blank Shot, '
                 'Precise Shot and BAB +6; Improved Critical BAB +8; Critical Focus BAB +9; Bleeding and Sickening Critical BAB +11; Staggering '
                 'Critical BAB +13; Snap Shot Dex 13, Point-Blank Shot, Rapid Shot, Weapon Focus and BAB +6; Improved Snap Shot Dex 15 and BAB +9; '
                 'Boon Companion needs the companion (4th); Cornugon Smash Intimidate 6 ranks and Power Attack. Point-Blank Master as an archery '
                 'style feat needs Weapon Focus. A non-human drops the second 1st-level feat and moves the 3rd-level pick back. Under EitR, '
                 'drop Power Attack and Deadly Aim (Risky Strike is free), take Precise Shot before Point-Blank Shot, and use the EitR style lists '
                 '(see [[ch:the-elephant-in-the-room]]).')
