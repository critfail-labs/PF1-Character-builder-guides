"""Gunslinger tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. Lvl is the earliest single-class gunslinger level that meets
the prerequisites (full BAB, ability scores aside); the build fills it in where a row leaves it out. EitR lines are from The Elephant in the
Room (Table 1-1, Appendices I and II). A gunslinger gets a feat at odd levels (a human adds one at 1st) and a combat or grit bonus feat at
4th, 8th, 12th, 16th and 20th, marked (B).
"""

PLAN_COLUMNS = ['Pistol (Pistolero, human)', 'Musket (Musket Master, human)', 'Charisma pistol (Mysterious Stranger, human)']
PLANS = [
    ('1', 'Rapid Reload (pistol) · Point-Blank Shot (human)', 'Point-Blank Shot · Precise Shot (human). Rapid Reload (musket) free',
     'Rapid Reload (pistol) · Point-Blank Shot (human)'),
    ('3', 'Precise Shot', 'Rapid Shot', 'Precise Shot'),
    ('4', '(B) Rapid Shot', '(B) Deadly Aim', '(B) Rapid Shot'),
    ('5', 'Deadly Aim', 'Extra Grit', 'Deadly Aim'),
    ('7', 'Extra Grit', 'Weapon Focus (musket)', 'Extra Grit'),
    ('8', '(B) Weapon Focus (pistol)', '(B) Clustered Shots', '(B) Weapon Focus (pistol)'),
    ('9', 'Snap Shot', 'Improved Initiative', 'Snap Shot'),
    ('11', 'Signature Deed (targeting)', 'Signature Deed (targeting)', 'Signature Deed (focused aim)'),
    ('12', '(B) Improved Critical (pistol)', '(B) Improved Critical (musket)', '(B) Clustered Shots'),
    ('13', 'Clustered Shots', 'Iron Will', 'Improved Critical (pistol)'),
    ('15', 'Impressive Grit (targeting)', 'Impressive Grit (targeting)', 'Impressive Grit (dead shot)'),
    ('16', '(B) Improved Snap Shot', '(B) Critical Focus', '(B) Critical Focus'),
    ('17', 'Iron Will', 'Extra Grit', 'Toughness'),
    ('19', 'Extra Grit', 'Snap Shot', 'Extra Grit'),
    ('20', '(B) Critical Focus', '(B) Improved Snap Shot', '(B) Improved Snap Shot'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Grit feats, firearm feats and the rest, by role; feat plans to 20th', key='feats')
    c.bottom('Every gunslinger takes [[Rapid Reload]], [[Point-Blank Shot]], [[Precise Shot]] and [[Rapid Shot]] early, then [[Deadly Aim]], '
             '[[Extra Grit]] and [[Weapon Focus]] for [[Snap Shot]]. At 11th, [[Signature Deed]] makes your favorite deed cheaper, and '
             '[[Impressive Grit]] at BAB +11 gives free uses of targeting or dead shot. Bonus feats must be combat or grit feats.')
    c.p(f'Lvl is the earliest gunslinger level that meets the prerequisites (ability scores aside). Feats that name Exotic Weapon Proficiency '
        f'(firearms) are Ask Your GM #{ask["ewp"]} at the Gambit, where guns are simple weapons. Under EitR several prerequisites change; see the '
        f'teal lines and [[ch:the-elephant-in-the-room]].', 'small')
    E = f'ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Extra Grit | +2 grit at the start of each day and +2 maximum. A gunslinger can take it more than once. Your pool doubles or more. |
5 | Impressive Grit | Pick dead shot, startling shot or targeting: use it your highest mental modifier times a day with no grit, and it costs 1 less otherwise (as Signature Deed). A gunslinger ignores the weapon training prerequisite. Take it up to three times. | lvl=11
4 | Signature Deed | One deed you pay grit for costs 1 less, once a round, while you have 1 grit. Targeting, deadeye or a Mysterious Stranger\'s focused aim. Not slinger\'s luck. | lvl=11
4 | Deft Shootist | No attacks of opportunity for shooting or reloading while you have 1 grit. The fix for fighting in melee, but it needs Dodge and Mobility. | eitr=5:Dodge includes Mobility, so it needs one feat, not two. {E}
3 | Musketeer\'s Dodge | Your gunslinger\'s dodge move doesn\'t provoke, and its bonus is +4 dodge. Gunslinger 3rd. | lvl=3; ask={ask["ewp"]}
3 | Leaping Shot | A full-round action: move your speed and fire each loaded gun once at your highest BAB, then fall prone. 1 grit. Two-gun builds. | eitr=3:Dodge includes Mobility. {E}
3 | Ricochet Shot Deed | Bank a shot off a wall to change the origin square, and for 1 grit ignore all cover and concealment. Needs Blind-Fight. |
3 | Named Bullet | Bake bane against one named creature into a bullet or cartridge you craft. 1 grit and -1 maximum grit until fired. For the recurring villain. |
3 | Sizzling Shot | While you have grit, half your firearm damage can be fire; for 1 grit, one shot gains flaming. |
3 | Redirected Shot | While you have grit, replace an ally\'s ranged attack roll with your own, Wis times a round. Needs Deadly Aim. | eitr=2:Its prerequisite Deadly Aim is removed by EitR. {E}
3 | Secret Stash Deed | 1 grit in combat: find a forgotten normal bullet and powder, or a cartridge. +4 Sleight of Hand when gambling. |
2 | Casterbane Shot | A readied shot that hits a caster raises the concentration DC by 5 for 1 grit. |
2 | Dragon Shot | 1 grit: your gun deals acid, cold, electricity or fire for a round. Needs Spellcraft 5 ranks. |
2 | Recall Ammunition | 2 grit after a miss: the bullet reloads itself. Spellcraft 5 ranks. |
2 | No Name | +2 Bluff, and 1 grit for +10 Disguise. Bluff 4 ranks. |
2 | Fabulist | Perform as a class skill, and 1 grit back when a far-fetched Bluff succeeds. A Charisma gunslinger\'s grit refill. |
2 | Gun Twirling | 1 grit: feint with a one-handed firearm from 30 ft.; with Quick Draw, holster as a free action. Needs Dazzling Display. |
2 | Musketeer\'s Reposition | Pistol-whip with a two-handed gun repositions instead of tripping, without provoking. Gunslinger 6th. | lvl=6; ask={ask["ewp"]}
2 | Whip-Shot Deed | For 2 grit, fire a bullet (a ranged touch attack) as you pistol-whip. |
2 | Battering Ram | Pistol-whip with a broken gun, and 1 grit on a hit fixes a misfire. Craft (alchemy) 3 ranks and quick clear. |
2 | Blowout Shot Deed | 1 grit: a concussive load that pushes back what you hit (Reflex). Craft (alchemy) 3 ranks. |
2 | Poison Shot Deed | 1 grit: load an inhaled or ingested poison and spray it in a 15-ft. cone. |
2 | Black Powder Spectacle | Burn a cartridge for +4 Intimidate or Perform for a round during performance combat. |
''', title='Grit feats', sort=True)
    c.rated('feat', f'''
5 | Rapid Reload | Pistol: a move action, a free action with paper cartridges. Musket: a standard action. Advanced firearms: a free action (official FAQ). Take it at 1st for your main gun. | eitr=X:Rewritten for the crossbow and thrown groups only, so as written firearms lose it. Most tables give it the firearms group. {E}
5 | Point-Blank Shot | +1 attack and damage within 30 ft. Nearly every shot you take is that close, and it opens the archery tree. | eitr=5:Needs Precise Shot first.
5 | Precise Shot | No -4 for shooting into melee. Your targets are always in melee with someone. | eitr=5:No prerequisite.
5 | Rapid Shot | One extra shot in a full attack, all at -2. With a free-action reload, this is your damage. | eitr=5:Needs Dex 13 and Precise Shot.
4 | Deadly Aim | -1 attack for +2 damage, rising with BAB. Its text excludes touch attacks, but the firearm rules say gun shots against touch AC are not touch attacks for it, so it works. | ask={ask["deadly"]}; eitr=X:Removed. Risky Strike is free, and also excludes touch attacks.
4 | Clustered Shots | Total a full attack\'s damage against one foe before damage reduction. Most of your damage is small dice plus Dex, so DR hurts you. |
4 | Quick Draw | Draw as a free action, and with gunslinger initiative draw a gun as part of initiative. Needed for two guns. | lvl=1
3 | Weapon Focus | +1 attack with one gun. Required for Snap Shot and Covering Fire. | eitr=4:Covers the whole firearms group.
3 | Snap Shot | Threaten 5 ft. with a gun you have Weapon Focus in, and shooting as an attack of opportunity doesn\'t provoke. With Combat Reflexes and a free-action reload, several shots (official FAQ). |
2 | Improved Snap Shot | Threaten 10 ft. |
3 | Improved Critical | 19-20 with a x4 gun: more critical hits, more grit back. | eitr=3:Applies to the firearms group.
3 | Critical Focus | +4 to confirm criticals: grit comes back from confirmed criticals. |
3 | Bullseye Shot | A move action: +4 on your next shot this turn. For a single big shot from a musket. |
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19. | eitr=3:Needs Precise Shot only.
3 | Gunslinger | [3.5e-era] MathFinder Campaign Setting, never reprinted. No attacks of opportunity for firing a firearm. BAB +4 and Weapon Focus (a firearm). ASK YOUR GM. | ask={ask["rules"]}
2 | Far Shot | Range penalties halved: deadeye shots hit more often. | eitr=2:Needs Precise Shot.
2 | Shot on the Run | Move, shoot once, move. A [[Black Powder Vaulter]] gets it free while she has grit. | eitr=2:Needs Dex 13, Dodge and Precise Shot.
2 | Vital Strike | Double the weapon dice on one standard-action attack: a musket\'s 2d12 when you must move. |
2 | Prone Shooter | Prone: only -2 AC against melee and +6 against ranged. For a musket sniper. |
2 | Covering Fire | Two feats share this name. Ranged Tactics Toolbox: aid another with a ranged attack, +2 AC for an ally. Villain Codex (teamwork, needs Exotic Weapon Proficiency (firearms) and Weapon Focus): a foe you hit takes -2 on attacks against allies with the feat. | ask={ask["ewp"]}
2 | Protective Line | Teamwork: no attacks of opportunity for reloading next to an ally with the feat. | ask={ask["ewp"]}
2 | Grand Duchy Familiarity | Once a day, reroll a misfire. |
2 | Overwatch Style | Ready two shots with separate triggers at -2. |
2 | Signature Strike Style | Targeting shots can shake (Will) and leave a scar for 1 grit. Intimidate 7 ranks. |
1 | Pinpoint Targeting | A shot that ignores armor: your shots already hit touch AC. |
''', title='Firearm and ranged feats', sort=True)
    c.rated('feat', f'''
3 | Two-Weapon Fighting | An extra shot with a second pistol, or a blade and a gun. Dex 15. Loading needs a free hand, so two guns are slow to reload. | ask={ask["reload"]}
3 | Sword and Pistol | With Two-Weapon Fighting, a sword and a gun: your shots don\'t provoke from foes you threaten with the blade. Needs Snap Shot. A [[Buccaneer]] gets it free at 9th. |
2 | Improved Two-Weapon Fighting | A second off-hand attack at -5. Dex 17. | eitr=X:Removed, merged into Greater Two-Weapon Fighting (BAB +6).
2 | Stock-Striker Style | Pistol-whip with +1 (+2 two-handed) and treat one-handed guns as light for it; no AoO from the prone foe. |
2 | Stock-Striker Sweep | After a pistol-whip trips, push 5 ft. or pistol-whip a second foe for free. |
2 | Stock-Striker Takedown | After a pistol-whip trips, fire one barrel as a move action with +1 critical multiplier. |
''', title='Two guns, sword and pistol, pistol-whip', sort=True)
    c.rated('feat', f'''
4 | Improved Initiative | +4 initiative, on top of gunslinger initiative. |
4 | Iron Will | +2 Will, your weak save. |
3 | Combat Reflexes | Extra attacks of opportunity with Snap Shot. |
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. |
3 | Dodge | +1 dodge AC, and the gate to Deft Shootist and Leaping Shot. | eitr=4:Includes Mobility.
2 | Mobility | +4 AC against attacks of opportunity for moving. A step to Deft Shootist. | eitr=X:Merged into Dodge.
2 | Lightning Reflexes | +2 Reflex. |
2 | Blind-Fight | Reroll concealment misses. Gate to Ricochet Shot Deed. |
3 | Combat Stamina | A stamina pool for combat tricks; Rapid Reload\'s trick speeds any reload by a step. | ask={ask["stamina"]}
3 | Goblin Gunslinger | Goblins only: Medium guns without the size penalty, so a goblin deals pistol damage of 1d8. |
2 | Field Repair | Fix a misfire-broken gun with a DC 20 Craft check and no tools. Craft 4 ranks. |
2 | Create Enhanced Firearm | -1 misfire on firearms you craft, for 10% more cost. Needs Craft Magic Arms and Armor. |
2 | Siege Engineer | Proficient with all siege weapons. Knowledge (engineering) 5 ranks. A Siege Gunner gets it free at 4th. |
2 | Master Siege Engineer | Load and aim siege engines with move actions. Knowledge (engineering) 10 ranks. |
2 | Siege Gunner | No size penalty for aiming big direct-fire siege weapons. The feat, not the archetype. |
1 | Amateur Gunslinger | For non-gunslingers: 1 grit and a 1st-level deed. A gunslinger can trade it for Extra Grit. |
''', title='Defense, general and siege feats', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='(B) marks the combat or grit bonus feats. Prerequisites checked: Rapid Shot Dex 13 and Point-Blank Shot; Deadly Aim Dex 13; '
                 'Clustered Shots BAB +6; Snap Shot Dex 13, Rapid Shot, Weapon Focus and BAB +6; Improved Critical BAB +8; Critical Focus BAB +9; '
                 'Improved Snap Shot Dex 15 and BAB +9; Signature Deed gunslinger 11th; Impressive Grit BAB +11. A non-human drops the second '
                 '1st-level feat and moves each later pick back one slot. Under EitR, drop Deadly Aim (Risky Strike is free), take Precise '
                 'Shot before Point-Blank Shot, and agree how Rapid Reload works with guns (see [[ch:the-elephant-in-the-room]]).')
