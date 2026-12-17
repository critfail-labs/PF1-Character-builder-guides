"""Alchemist tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (bq.py get NAME --type feat --text). The build fills
lvl= with the earliest single-class alchemist level that meets them (3/4 BAB: +1 at 2nd, +4 at 6th, +6 at 8th, +8 at 11th, +11 at 15th),
so Power Attack, Weapon Focus and Quick Draw can't come before 3rd (feats come at odd levels). EitR lines are from The Elephant in the
Room (Table 2-2, Appendices I to III).
"""

PLAN_COLUMNS = ['Bomber (Dex)', 'Mutagen brute (Str)', 'Vivisectionist (Dex, two weapons)']
# An alchemist gets a feat at every odd level; a human adds one at 1st (the second feat shown at 1st). Throw Anything and Brew Potion are free.
PLANS = [
    ('1', 'Point-Blank Shot · Precise Shot (human)', 'Toughness · Improved Initiative (human)', 'Weapon Finesse · Two-Weapon Fighting (human)'),
    ('3', 'Weapon Focus (bomb)', 'Power Attack', 'Weapon Focus (kukri)'),
    ('5', 'Extra Discovery', 'Extra Discovery', 'Improved Initiative'),
    ('7', 'Rapid Shot', 'Improved Natural Attack (bite)', 'Combat Reflexes'),
    ('9', 'Improved Initiative', 'Rending Claws', 'Improved Two-Weapon Fighting'),
    ('11', 'Concentrated Splash', 'Eldritch Claws', 'Improved Critical (kukri)'),
    ('13', 'Extra Discovery', 'Iron Will', 'Iron Will'),
    ('15', 'Iron Will', 'Lunge', 'Greater Two-Weapon Fighting'),
    ('17', 'Extra Bombs', 'Extra Discovery', 'Extra Discovery'),
    ('19', 'Toughness', 'Improved Natural Attack (claw)', 'Toughness'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Alchemist feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('A bomber takes [[Point-Blank Shot]] and [[Precise Shot]] at 1st, [[Weapon Focus]] (bomb) at 3rd, and [[Rapid Shot]] for when '
             '[[Fast Bombs]] arrives at 8th. Everyone loves [[Extra Discovery]]. A brute takes [[Power Attack]] at 3rd (it needs BAB +1, so not '
             'at 1st) and [[Improved Natural Attack]] from 7th. Skip [[Deadly Aim]]: its damage does not apply to touch attacks, and bombs are '
             'touch attacks.')
    c.p(f'Lvl is the earliest alchemist level that meets the prerequisites (ability scores aside). An alchemist is 3/4 BAB, so a feat that needs '
        f'BAB +1 comes at 3rd, BAB +6 at 9th and BAB +11 at 15th (feats arrive at odd levels). Bombs count as weapons for [[Point-Blank Shot]] and '
        f'[[Weapon Focus]]. EitR changes to these feats are in the teal notes; EitR\'s Throw Anything and weapon-group questions are Ask Your GM '
        f'#{ask["eitr"]}.', 'small')
    E = f'ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Extra Discovery | One more discovery (you must meet its prerequisites). Take it as often as you like; the best feat for most alchemists. |
4 | Extra Bombs | Two more bombs a day. Good at low levels, when you run out; less needed after 10th. |
3 | Throw Anything | Free at 1st: no penalty with improvised thrown weapons and +1 with splash weapons, including bombs. The key to several splash feats. | eitr=X:Removed. Catch Off-Guard takes its place (it needs Unarmed Combatant and Dex 13). {E}
3 | Brew Potion | Free at 1st: brew potions of formulae you know up to 3rd level, at your alchemist level. Cure potions for the party. |
3 | Concentrated Splash | Give up the splash on a direct hit for +50% bomb damage (multiplied on a critical). Strong single-target damage. Needs Throw Anything or Precise Shot. |
3 | Master Alchemist | +2 Craft (alchemy) and fast mundane crafting (and many poison doses at once). Craft (alchemy) 5 ranks. |
2 | Alchemical Strike | Throw one alchemical item as a full attack for +DC and more damage. Weaker than throwing bombs once you have [[Fast Bombs]]. |
2 | Ricochet Splash Weapon | A missed splash weapon that lands on a creature gets a second attack at –5. Dex 13, Throw Anything. |
2 | Arcing Lob | Against Large or bigger targets, choose who takes splash. Dex 15, Point-Blank Shot, Precise Shot, Throw Anything. |
2 | Hidden Elixir Land Grenadier | Exclude one creature from your splash (teamwork). [[Precise Bombs]] does more. |
2 | Splash Weapon Mastery | Far Shot for splash weapons, one extra splash square, and steer your misses. |
2 | Deafening Explosion | Hobgoblin. One die less bomb damage to deafen the target. | {f'ask={ask["races"]}'}
2 | Distracting Explosion | Hobgoblin. One die less bomb damage to stop the target making attacks of opportunity. | {f'ask={ask["races"]}'}
2 | Implant Bomb | Put a delayed bomb inside a willing or helpless creature. Heal 5 ranks and [[Delayed Bomb]]. Grim. | {f'ask={ask["evil"]}'}
2 | Vaporous Potion | Brew potions that can be thrown as a vapor. Needs Brew Potion (free). |
1 | Grenade Expert | Set the fuse on alchemical grenades and +4 to craft them. Not for bombs. |
1 | Mud in Your Eye | Throw mud to blind a foe briefly in towns and caves. |
''', title='Alchemist and splash feats', sort=True)
    c.rated('feat', f'''
5 | Point-Blank Shot | +1 attack and damage within 30 ft. on a direct hit (an official FAQ: not on splash). The gate to every ranged feat. | eitr=5:Needs Precise Shot first.
5 | Precise Shot | No –4 for throwing into melee. Every bomber needs it at 1st or 3rd. | eitr=5:No prerequisite.
4 | Rapid Shot | One extra bomb in a full attack, all at –2. Works with [[Fast Bombs]] from 8th (an official FAQ), so take it at 7th or 9th. Dex 13. | eitr=4:Needs Dex 13 and Precise Shot (no Point-Blank Shot).
4 | Weapon Focus | +1 attack with one weapon: choose bomb. BAB +1, so 3rd. | eitr=2:Covers a fighter weapon group, and bombs belong to none. {E}
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19 and BAB +11 (15th). |
2 | Far Shot | Halves range penalties. Bombs have a 20-ft. increment, so this matters more than for archers. | eitr=2:Needs Precise Shot.
2 | Clustered Shots | Total full-attack damage before DR. Bombs deal energy damage, which DR doesn\'t stop, so it rarely helps. |
1 | Deadly Aim | Its bonus damage does not apply to touch attacks, and bombs are ranged touch attacks. Only for a grenadier with a bow. | eitr=X:Removed. Risky Strike also skips touch attacks.
1 | Quick Draw | Making a bomb already includes drawing it (an official FAQ), so this adds nothing for bombs. |
''', title='Bombing and ranged', sort=True)
    c.rated('feat', f'''
4 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, on every claw and bite. Str 13 and BAB +1: 3rd at the earliest. | eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Improved Natural Attack | One natural attack (the bite, then a claw) deals damage as one size larger. BAB +4 (7th). |
3 | Rending Claws | +1d6 when both claws hit. Str 13, two claws (feral mutagen) and BAB +6 (9th). |
3 | Eldritch Claws | Natural attacks count as magic and silver against DR. Str 15 and BAB +6. |
3 | Lunge | +5 ft. reach for a round at –2 AC. BAB +6. |
3 | Weapon Finesse | Dex to attack with light weapons. A vivisectionist\'s first feat if Dex is high. | eitr=X:Removed. Finesse weapons always use Dex.
3 | Two-Weapon Fighting | Off-hand attacks at a lower penalty. Dex 15. For a vivisectionist, more attacks mean more sneak attack dice. |
3 | Improved Two-Weapon Fighting | A second off-hand attack. Dex 17 and BAB +6 (9th). | eitr=X:Removed, merged into Greater Two-Weapon Fighting.
2 | Greater Two-Weapon Fighting | A third off-hand attack. Dex 19 and BAB +11 (15th). | eitr=3:Gives all your iterative off-hand attacks.
2 | Multiattack | Only secondary natural attacks get better, and feral mutagen\'s claws and bite are all primary. Skip unless you have secondary attacks. |
2 | Combat Reflexes | More attacks of opportunity. With reach from enlarge person or a tentacle. |
2 | Precise Strike | +1d6 precision damage while flanking with an ally who also has it. Teamwork; Dex 13, BAB +1. |
2 | Improved Critical | Double the threat range of one weapon. BAB +8 (11th). | eitr=4:Applies to a whole weapon group.
1 | Combat Expertise | Int 13: you have it. –1 attack for +1 dodge AC; mostly a gate to maneuver feats. | eitr=X:Removed. Defensive Stance is free.
''', title='Melee, natural attacks and sneak attack', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative: act before foes and bomb first. |
4 | Iron Will | +2 Will, your weak save. |
3 | Toughness | +3 hp, +1 per Hit Die past 3rd. A d8 class that provokes needs it. |
3 | Dodge | +1 dodge AC. Dex 13. | eitr=3:Includes Mobility.
3 | Skill Focus | +3 (later +6) on one skill: Heal for a chirurgeon, Knowledge for a mindchemist, Disable Device for a trapper. |
3 | Evolved Familiar | One 1-point eidolon evolution for your familiar. Int 13, Cha 13 and a familiar (homunculist, tumor familiar). |
2 | Lightning Reflexes | +2 Reflex. |
2 | Alertness | +2 Perception and Sense Motive. |
2 | Persuasive | +2 Diplomacy and Intimidate for an interrogator or face. |
1 | Spell Mastery | An official FAQ says alchemists can\'t take it (it needs wizard 1st level) but calls allowing it a reasonable house rule. Ask your GM. |
''', title='General feats', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Prerequisites by level: Power Attack Str 13 and BAB +1 (3rd); Weapon Focus BAB +1 (3rd); Rapid Shot Dex 13 and Point-Blank Shot; '
                 'Improved Natural Attack BAB +4 (7th) and a natural weapon (feral mutagen at 2nd); Rending Claws and Eldritch Claws BAB +6 (9th) '
                 'and Str 13 or 15; Improved Two-Weapon Fighting Dex 17 and BAB +6 (9th); Improved Critical BAB +8 (11th); Greater Two-Weapon '
                 'Fighting Dex 19 and BAB +11 (15th); Lunge BAB +6. A non-human drops the second 1st-level feat. Under EitR, take Precise Shot '
                 'before Point-Blank Shot, drop Power Attack and Weapon Finesse (Risky Strike is free; finesse weapons use Dex), and see '
                 '[[ch:the-elephant-in-the-room]] for Throw Anything.')
