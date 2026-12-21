"""Shifter tome: shifter and wild shape feats, natural attack feats, general combat feats, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (featb.py). EitR notes come from The Elephant in the
Room feat list (data/eitr.json). Shifter BAB equals shifter level. Feats that need the wild shape class feature are given lvl=4 by hand:
the build checks don't count class features. A shifter's effective druid level for feats is the shifter level (class text), so Powerful
Shape and Wild Speech open at 8th and 6th; Quick Wild Shape needs caster level 8th, which a shifter never has.
"""

PLAN_COLUMNS = ['Strength claws (natural form)', 'Finesse claws (Shifter\'s Edge)', 'Wild shape pouncer']
PLANS = [
    ('1', 'Power Attack · Improved Initiative (human)', 'Weapon Finesse · Shifter\'s Edge (human)', 'Power Attack · Improved Initiative (human)'),
    ('3', 'Weapon Focus (claw)', 'Weapon Focus (claw)', 'Weapon Focus (claw)'),
    ('5', 'Improved Natural Attack (claw)', 'Improved Natural Attack (claw)', 'Shifter\'s Rush'),
    ('7', 'Rending Claws', 'Rending Claws', 'Toughness'),
    ('9', 'Improved Critical (claw)', 'Improved Critical (claw)', 'Chimeric Adept'),
    ('11', 'Critical Focus', 'Critical Focus', 'Raking Claws'),
    ('13', 'Dazing Assault', 'Improved Initiative', 'Improved Natural Attack (claw)'),
    ('15', 'Staggering Critical', 'Staggering Critical', 'Chimeric Master'),
    ('17', 'Iron Will', 'Iron Will', 'Improved Critical (claw)'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Critical Focus'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Shifter and wild shape feats first, then natural attacks and combat; feat plans to 20th', key='feats')
    c.bottom('Strength shifters take [[Power Attack]], [[Weapon Focus]] and [[Improved Natural Attack]] for the claws. Dexterity shifters take '
             '[[Weapon Finesse]] and [[Shifter\'s Edge]] at 1st (a human gets both). Wild shapers take [[Shifter\'s Rush]] at 5th and [[Chimeric '
             'Adept]] at 9th. Everyone wants [[Improved Initiative]] and, with a bad Will, [[Iron Will]].')
    c.p(f'Lvl is the earliest shifter level that meets the prerequisites (ability scores aside). Your effective druid level for feats that need '
        f'wild shape is your shifter level. Feats that name a feat EitR removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Shifter\'s Edge | With Weapon Finesse (Dex to hit) and Strength to damage, add half your shifter level to damage with claws or any natural attack your claws augment (official FAQ wording). +10 damage a hit at 20th. Dex 13. | lvl=1; eitr=4:Names Weapon Finesse, which EitR removes (natural attacks use Dex to hit by default): agree that the feat works with that. {E}
5 | Shifter\'s Rush | When you move 10 ft. or more as a move action, or charge, you can wild shape as a free action during the move. Charge as yourself, arrive as a pouncing tiger. Shifter 4th. | lvl=4
4 | Chimeric Adept | In a major form, also keep the minor form of another aspect: a dire tiger with the bull\'s Strength. Chimeric aspect. | lvl=9
4 | Extended Aspects | Wis bonus (minimum 1) more minutes of minor form a day. For a natural-form fighter at low level. | lvl=1
4 | Raking Claws | Your primary natural attacks that deal piercing or slashing damage add 1d6 bleed. BAB +8, wild shape. | lvl=8
3 | Chimeric Master | In a major form, add a second major form\'s abilities (not its attacks or movement). Chimeric Adept, greater chimeric aspect. | lvl=14
3 | Powerful Shape | In wild shape, count as one size larger for CMB, CMD and size-based attacks such as grab and trample. A grappler\'s feat. Druid level 8th (your shifter level). | lvl=8
3 | Mutated Shape | In wild shape, grow one more natural attack (bite, claw, gore, slam, sting or talons) usable at your highest BAB. Wis 19, BAB +6. A Wisdom shifter can reach it. | lvl=6
3 | Wild Vigor | Wis bonus times a day, gain temporary hit points equal to your BAB when you wild shape. | lvl=4
2 | Elemental Claws | One natural attack a round deals +1d6 energy, once a day per 4 levels. Con 13, Wis 13, BAB +8. | lvl=8
2 | Energized Wild Shape | Resistance 10 to one energy and +1d6 of it on one natural attack. Wis 19, BAB +6. | lvl=6
2 | Frightful Shape | Attacking in wild shape can shake or panic weaker foes. Wis 19, BAB +9; the DC uses Charisma. | lvl=9
2 | Weapon Shift | Your natural attacks in wild shape take a melded weapon\'s damage type and properties (trip, disarm). | lvl=4
2 | Improved Weapon Shift | They also take the weapon\'s special abilities (flaming, holy). Expensive. Weapon Shift, BAB +6. | lvl=6
2 | Aspect of the Beast | Night senses, claws, a leap or wild instinct. Your class gives better versions of most of them. | lvl=4
1 | Voice of Beasts | Speak with animals while in wild shape. | lvl=4
1 | Wild Speech | Speak while in wild shape. You cast no spells. Druid level 6th. | lvl=6
1 | Natural Spell | You cast no spells. |
1 | Quick Wild Shape | Needs caster level 8th, which a shifter never has. |
''', title='Shifter and wild shape feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage on every claw, growing every 4 BAB. Str 13, BAB +1. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade free from BAB +1, at +50% with a primary natural attack that adds 1-1/2 Str.
5 | Weapon Finesse | Dex to hit with your claws and natural attacks; the gate to Shifter\'s Edge. | lvl=1; eitr=X:Removed. Natural attacks are finesse weapons, so Dex to hit is free.
4 | Improved Natural Attack | One natural attack (claw) deals damage one size step higher: 1d4 claws become 1d6, and 1d10 claws (13th) become 2d8. Take it once for claws, again for a form\'s bite. Natural weapon, BAB +4. | lvl=4
4 | Weapon Focus | +1 to hit with claws (choose claw). BAB +1. | lvl=1; eitr=4:Covers a whole weapon group: agree which group your claws are in. {E}
4 | Rending Claws | Hit with both claws in a turn and the second adds 1d6 precision damage, once a round. Str 13, two claws, BAB +6. | lvl=6
3 | Multiattack | Secondary natural attacks take –2 instead of –5. Only for secondary attacks: the other claw under shifter\'s fury, or a form with a secondary tail. Three or more natural attacks. | lvl=4
''', title='Natural attack feats', sort=True)
    c.rated('feat', f'''
5 | Improved Initiative | +4 initiative: shift and charge first. | lvl=1
4 | Iron Will | +2 Will, your bad save. | lvl=1
4 | Improved Critical | Doubles the claws\' threat range (19–20). BAB +8. | lvl=8
3 | Critical Focus | +4 to confirm critical hits. BAB +9. | lvl=9
3 | Staggering Critical | A confirmed crit staggers. Critical Focus, BAB +13. | lvl=13
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. Good when you fight unarmored. | lvl=1
3 | Combat Reflexes | More attacks of opportunity: with the snake and mantis aspects. | lvl=1
3 | Lunge | +5 ft. reach until your turn ends for –2 AC. The mantis aspect gives it free. BAB +6. | lvl=6
3 | Dodge | +1 dodge AC. Dex 13. | lvl=1; eitr=4:EitR Dodge also gives +5 against attacks of opportunity for moving (Mobility is folded in).
3 | Spring Attack | Move, attack once and keep moving without provoking from that foe. For a skirmisher; the deinonychus form gives it free at 15th. Dex 13, Dodge, Mobility, BAB +4. | lvl=4
2 | Mobility | +4 AC against attacks of opportunity for moving. Dex 13, Dodge. | lvl=1; eitr=X:Merged into Dodge.
3 | Combat Expertise | Only as the step to the trip feats. Int 13. | lvl=1; eitr=X:Removed. Defensive Stance is free.
3 | Improved Trip | Trip without provoking, +2 on trips. With the wolf\'s bite. Int 13, Combat Expertise. | lvl=1; eitr=X:Merged into Deft Maneuvers (Dex 13).
3 | Greater Trip | A tripped foe provokes attacks of opportunity. Improved Trip, BAB +6. | lvl=6; eitr=3:Still names Improved Trip and Combat Expertise. {E}
3 | Dazing Assault | Trade –5 attack for a daze on each hit (Fort). Power Attack, BAB +11. | lvl=11; eitr=3:Names Power Attack. Agree it works with Risky Strike. {E}
3 | Blind-Fight | Reroll concealment misses: you cast nothing to see invisible foes. | lvl=1
3 | Step Up | Follow a foe who 5-foot steps away. Keeps a full-attack shifter in reach. BAB +1. | lvl=1
2 | Improved Iron Will | Reroll a Will save once a day. Iron Will. | lvl=1
2 | Great Fortitude | +2 Fortitude, already a good save. | lvl=1
2 | Diehard | Stay up below 0 hit points. The boar and wolverine aspects give it free. Endurance. | lvl=1
2 | Vital Strike | One big hit when you can\'t full attack. Not on a charge (official FAQ). BAB +6. | lvl=6
2 | Improved Unarmed Strike | Only for Feral Combat Training or style feats. | lvl=1; eitr=X:Merged into Unarmed Combatant (Dex 13).
2 | Feral Combat Training | Apply Improved Unarmed Strike feats (style feats) to one natural weapon. Improved Unarmed Strike, Weapon Focus. The style shifter doesn\'t need it. | lvl=1; eitr=3:Names Improved Unarmed Strike, which EitR replaces with Unarmed Combatant. {E}
2 | Leadership | A cohort and followers. Character level 7th. | lvl=7; ask={ask["leadership"]}
''', title='Combat and general feats', sort=True)
    c.p('Monster feats such as Flyby Attack, Hover, Awesome Blow and Snatch come with some major forms at 8th or 15th (see [[ch:aspects]]); '
        'you don\'t take them yourself.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Check every prerequisite against your own scores: Shifter\'s Edge needs Dex 13 '
                 'and Weapon Finesse, Rending Claws Str 13, and Chimeric Master greater chimeric aspect (14th). Under EitR, drop Power Attack '
                 'and Weapon Finesse and spend those feats elsewhere.')
