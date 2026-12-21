"""Ranger tome: combat styles, ranger traps and hunter's tricks.

Style feat lists were read from each style's text in builder-ref (group ranger-combat-styles); trap effects from each trap's text
(group ranger-traps); hunter's tricks from the Skirmisher archetype text. EitR lines are from The Elephant in the Room, Appendix III
(ranger errata: the archery and two-weapon lists only).
"""


def combat_styles(g, ask):
    c = g.chapter('Combat Styles', 'All 29 styles, with the feats each one opens at 2nd, 6th and 10th', key='combat-styles')
    c.bottom('[[Archery]] is the best style: Rapid Shot at 2nd and Manyshot and Improved Precise Shot at 6th, none of which need their Dex. '
             'For melee, [[Two-Weapon Combat]] and [[Two-Handed Weapon]] are the strong, simple picks. [[Natural Weapon]] belongs to the '
             '[[Shapeshifter]], [[Mounted Combat]] to the [[Horse Lord]]. The style is fixed once chosen.')
    c.p(f'Each row lists the style\'s feats: the first four from 2nd level, then the two added at 6th and the two added at 10th. You take one style '
        f'feat at 2nd, 6th, 10th, 14th and 18th, and ignore its prerequisites. The feats work only in light, medium or no armor. The Faithful '
        f'styles (Hidden Middle Sea Combat) are named for deities; the reference text gives only their feat lists, so whether you must worship the deity '
        f'is Ask Your GM #{ask["faithful"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('style', f'''
5 | Archery | Far Shot, Point-Blank Shot, Precise Shot, Rapid Shot. 6th: Crossbow Mastery, Improved Precise Shot, Manyshot. 10th: Pinpoint Targeting, Shot on the Run. [[Point-Blank Master]] and [[Parting Shot]] can also be taken from 6th (their own text). The best style in the class. | lvl=2; eitr=5:EitR rewrites the list: Far Shot, Point-Blank Shot, Precise Shot, Rapid Reload, Rapid Shot. 6th: Improved Precise Shot, Manyshot, Parting Shot, Point-Blank Master. 10th: Pinpoint Targeting, Shot on the Run.
4 | Two-Weapon Combat | Double Slice, Improved Shield Bash, Quick Draw, Two-Weapon Fighting. 6th: Improved Two-Weapon Fighting, Two-Weapon Defense. 10th: Greater Two-Weapon Fighting, Two-Weapon Rend. The whole chain with no Dex prerequisites. | lvl=2; eitr=4:EitR rewrites the list: Double Slice, Improved Shield Bash, Quick Draw, Shield Focus, Two-Weapon Fighting. 6th: Greater Two-Weapon Fighting, Two-Weapon Defense. 10th: Shield Slam, Two-Weapon Rend.
4 | Two-Handed Weapon | Cleave, Power Attack, Pushing Assault, Shield of Swings. 6th: Furious Focus, Great Cleave. 10th: Dreadful Carnage, Improved Sunder. | lvl=2; eitr=3:Power Attack is removed by EitR, and the book gives no new list for this style. {E}
4 | Natural Weapon | Aspect of the Beast, Improved Natural Attack, Rending Claws, Weapon Focus. 6th: Eldritch Claws, Vital Strike. 10th: Multiattack, Improved Vital Strike. For a ranger with claws or a bite (the [[Shapeshifter]], a catfolk or a tiefling). |
4 | Mounted Combat | Mounted Combat, Mounted Archery, Ride-By Attack, Trick Riding. 6th: Mounted Shield, Spirited Charge. 10th: Mounted Skirmisher, Unseat. Trick Riding and Mounted Skirmisher normally need Ride 9 and 14 ranks. | lvl=2
3 | Crossbow | Deadly Aim, Focused Shot, Precise Shot, Rapid Reload. 6th: Crossbow Mastery, Improved Precise Shot. 10th: Pinpoint Targeting, Shot on the Run. Weaker than archery: no Rapid Shot or Manyshot. | lvl=2; eitr=2:Deadly Aim is removed by EitR, and the book gives no new list for this style. {E}
3 | Weapon and Shield | Improved Shield Bash, Shield Focus, Shield Slam, Two-Weapon Fighting. 6th: Saving Shield, Shield Master. 10th: Bashing Finish, Greater Shield Focus. A sturdier melee ranger. | lvl=2
3 | Thrown Weapon | Distance Thrower, Precise Shot, Quick Draw, Two-Weapon Fighting. 6th: Close-Quarters Thrower, False Opening. 10th: Pinpoint Targeting, Shot on the Run. Needs a [[Blinkback Belt]] or returning weapons. | lvl=2
3 | Menacing | Dazzling Display, Enforcer, Gory Finish, Intimidating Prowess. 6th: Martial Dominance, Shatter Defenses. 10th: Dreadful Carnage, Improved Critical. An Intimidate fighter. | lvl=2
3 | Underhanded | Combat Expertise (counting Int 13), Dodge, Improved Dirty Trick, Improved Steal. 6th: Greater Dirty Trick, Greater Steal. 10th: Quick Dirty Trick, Quick Steal. | lvl=2; eitr=2:Combat Expertise is removed by EitR. {E}
3 | Faithful (Hidden Hunt God) | Deadly Aim, Far Shot, Point-Blank Shot, Precise Shot. 6th: Clustered Shots, Snap Shot. 10th: Improved Snap Shot, Pinpoint Targeting. An archer\'s list without Rapid Shot or Manyshot. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Monster Mother) | Cleave, Furious Focus, Power Attack, Pushing Assault. 6th: Bloody Assault, Vital Strike. 10th: Dreadful Carnage, Improved Vital Strike. A two-handed list with Furious Focus at 2nd. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Mantis God) | Double Slice, Exotic Weapon Proficiency (sawtooth sabre), Two-Weapon Feint, Two-Weapon Fighting. 6th: Improved Two-Weapon Feint, Two-Weapon Defense. 10th: Greater Two-Weapon Fighting, Two-Weapon Rend. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Revenge Goddess) | Combat Reflexes, Exotic Weapon Proficiency (whip), Weapon Finesse, Whip Mastery. 6th: Improved Trip, Improved Whip Mastery. 10th: Greater Trip, Greater Whip Mastery. A whip tripper. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Valor Goddess) | Bodyguard, Improved Shield Bash, Step Up, Two-Weapon Fighting. 6th: In Harm\'s Way, Shield Slam. 10th: Bashing Finish, Shield Master. A protector. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Battle God) | Cleave, Improved Bull Rush, Power Attack, Shield of Swings. 6th: Cleaving Finish, Vital Strike. 10th: Death or Glory, Improved Vital Strike. | lvl=2; ask={ask["faithful"]}
3 | Faithful (Hidden Forge God) | Bludgeoner, Improved Sunder, Power Attack, Shield Focus. 6th: Felling Smash, Greater Sunder. 10th: Greater Shield Focus, Sundering Strike. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Star Goddess) | Quick Draw, Point-Blank Shot, Rapid Shot, Weapon Finesse. 6th: Distance Thrower, Opening Volley. 10th: Close-Quarters Thrower, Shot on the Run. A starknife thrower. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Storm God) | Deadly Aim, Distance Thrower, Point-Blank Shot, Two-Handed Thrower. 6th: Lunge, Precise Shot. 10th: Impaling Critical (trident), Strike Back. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Strongman God) | Charging Hurler, Deadly Aim, Improved Grapple, Opening Volley. 6th: Improved Charging Hurler, Greater Grapple. 10th: Pinning Knockout, Shot on the Run. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Perfection God) | Improved Grapple, Improved Unarmed Strike, Monastic Legacy, Two-Weapon Fighting. 6th: Improved Trip, Spring Attack. 10th: Ki Throw, Stunning Fist. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Pirate Queen) | Agile Maneuvers, Improved Dirty Trick, Improved Feint, Weapon Finesse. 6th: Greater Feint, Quick Dirty Trick. 10th: Critical Focus, Disengaging Flourish. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Ale God) | Catch Off-Guard, Combat Expertise, Combat Reflexes, Weapon Finesse. 6th: Improved Disarm, Lunge. 10th: Disarming Strike, Improved Critical (rapier). | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Secrets God) | Blind-Fight, Quick Draw, Wave Strike, Weapon Finesse. 6th: Improved Critical (short sword), Improved Feint. 10th: Deadly Finish, Greater Blind-Fight. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Sun Goddess) | Improved Initiative, Mobility, Nimble Moves, Sidestep. 6th: Whirlwind Attack, Wind Stance. 10th: Lightning Stance, Spring Attack. | lvl=2; ask={ask["faithful"]}
2 | Faithful (Hidden Pain God) | Agile Maneuvers, Disruptive, Exotic Weapon Proficiency (spiked chain), Weapon Finesse. 6th: Bloody Assault, Improved Trip. 10th: Bleeding Critical, Pin Down. | lvl=2; ask={ask["faithful"]}
2 | Deceptive | Disengaging Feint, Improved Feint, Ranged Feint, Two-Weapon Feint. 6th: Greater Feint, Misdirection Tactics. 10th: Disengaging Shot, Passing Trick. Feinting is weak without sneak attack. | lvl=2
2 | Elemental | Aquadynamic Focus, Scorching Weapons, Stony Step, Wind Stance. 6th: Inner Flame, Lightning Stance. 10th: Blazing Aura, Whirlwind Attack. Required by the [[Elemental Envoy]]. | lvl=2
2 | Underwater | Aquadynamic Focus, Aquadynamic Shot, Dolphin Style, Shark Style. 6th: Dolphin Dart, Shark Tear. 10th: Dolphin Circle, Shark Leap. For an aquatic campaign. | lvl=2
''')
    c.callout('tip', 'Taking feats from outside your style',
              'Style feats skip prerequisites only for the style\'s own picks. A feat outside the list (Deadly Aim for an archer, Weapon Focus) '
              'costs a normal feat, and you must meet its prerequisites. Plan the normal feats you need early: an archer takes Deadly Aim at 1st '
              'and Point-Blank Shot or Precise Shot with the 1st- or 3rd-level feat so the 2nd-level style feat can be Rapid Shot.')


def traps_and_tricks(g, ask):
    c = g.chapter('Traps and Hunter\'s Tricks', 'For the Trapper and the Skirmisher, who trade spells for these', key='traps-and-tricks')
    c.bottom('A [[Trapper]] knows snare plus one trap at 5th and one more every odd level, and sets them 1/2 level + Wis times a day. Take '
             'area traps that end fights: [[Sleet Trap|sleet]], [[Smoke Trap|smoke]] with [[Toxic Fumes Trap|toxic '
             'fumes]], and [[Firework Trap|firework]]. A [[Skirmisher]] gets a trick at 5th and every odd level after, 1/2 level + Wis '
             'uses a day: take Upending Strike or Distracting Attack for a melee ranger, Trick Shot for an archer, and Sic \'Em with a companion.')
    c.p(f'Trap entries marked * are augmentations added to another trap. The general ranger trap rules (how long a trap takes to set, its save DC '
        f'and how extraordinary and supernatural traps differ) are not in the reference files; read them in Ultimate Magic or agree them with your '
        f'GM (Ask Your GM #{ask["traps"]}). From 10th a trapper can fire a trap on an arrow or bolt (launch trap), at DC –5 when shot at a square.', 'small')
    c.rated('trap', '''
5 | Sleet Trap | A 20-ft. burst with the effect of sleet storm for 1 round, and icy ground for 1 round per level. Area control. | db=Sleet Trap (Su)
5 | Smoke Trap | Thick smoke in the trap square and all adjacent squares: no sight through it, and –4 Str and Dex on a failed Fortitude save. | db=Smoke Trap (Ex or Su)
4 | Toxic Fumes Trap | Augments a smoke trap: nauseated on a second failed Fortitude save. | db=Toxic Fumes Trap* (Ex or Su)
4 | Firework Trap | Augments a fire or smoke trap: everyone within 10 ft. blinded for 1d4+1 rounds on a failed save. | db=Firework Trap* (Ex or Su)
4 | Snare Trap | The target can\'t leave the square (Reflex avoids) until it escapes. Free at 5th. | db=Snare Trap (Ex or Su)
4 | Summoned Ally Trap | Summons as summon nature\'s ally I at caster level = ranger level –3, rising to IV at 14th. Minimum 8th level. | lvl=8; db=Summoned Ally Trap (Su)
3 | Freezing Trap | Cold damage and entangled and stuck to the ground (Reflex halves and frees). | db=Freezing Trap (Su)
3 | Tar Trap | Entangled (Reflex negates); burns for 2d6 if lit. | db=Tar Trap (Ex or Su)
3 | Quicksand Trap | The trap and adjacent squares become quicksand for rounds equal to your level. | db=Quicksand Trap (Su)
3 | Tripwire | Knocks the target prone (Reflex negates; –6 if running or charging). | db=Tripwire (Ex or Su)
3 | Pit Trap | A pit 5 ft. deep plus 5 ft. per 4 levels (Reflex avoids). | db=Pit Trap (Ex or Su)
3 | Limning Trap | Glowing dust in the trap and adjacent squares: outlines invisible creatures and –20 Stealth. | db=Limning Trap (Ex or Su)
3 | Distraction Trap | –2 on Perception, initiative and Reflex saves for 10 minutes per level. | db=Distraction Trap (Ex or Su)
3 | Swarm Trap | Releases a bat, rat or spider swarm into the area. | db=Swarm Trap (Ex or Su)
3 | Dirty Trick Trap | Augments a trap: a dirty trick maneuver on the triggering creature. | db=Dirty Trick Trap* (Ex or Su)
3 | Selective Trigger | Augments a trap: it triggers only for a race, type, alignment or weight you choose (weight only if extraordinary). | db=Selective Trigger* (Ex or Su)
3 | Transdimensional Trap | Augments a trap: it affects incorporeal and ethereal creatures. | db=Transdimensional Trap* (Su)
3 | Exploding Trap | Augments a fire trap: fire damage to every adjacent square (Reflex negates). | db=Exploding Trap* (Ex or Su)
3 | Spell-Storing Trap | Works like a greater glyph of warding holding a 1st-level spell; spend more trap uses for a higher level. | db=Spell-Storing Trap (Su)
3 | Spell-Stealing Trap | The target loses 1d4+1 levels of prepared or unused spells. | db=Spell-Stealing Trap (Su)
2 | Fire Trap | 1d6 + 1/2 level fire (Reflex negates). The base for burning, exploding and firework. | db=Fire Trap (Ex or Su)
2 | Acid Trap | 1d6 + 1/2 level acid (Reflex negates). | db=Acid Trap (Ex or Su)
2 | Poison Trap | 1d2 Con damage a round for 6 rounds (supernatural), or the poison you supply. | db=Poison Trap (Ex or Su)
2 | Wounding Trap | A melee attack at BAB + Wis for 1d6 + 1/2 level. | db=Wounding Trap (Ex or Su)
2 | Bludgeoning Trap | An attack at character level + Wis for 1d6 per 4 levels. | db=Bludgeoning Trap (Ex or Su)
2 | Burning Trap | Augments a fire trap: the target catches fire. | db=Burning Trap* (Ex or Su)
2 | Penetrating Trap | Augments a wounding trap: 1d8 and counts as adamantine, cold iron or silver. | db=Penetrating Trap* (Ex or Su)
2 | Channeled Energy Trap | 1d8 + level positive or negative energy (Will half). | db=Channeled Energy Trap (Ex or Su)
2 | Marking Trap | Augments a trap: dyes or scents the target; tracking it by scent is 4 easier. | db=Marking Trap* (Ex or Su)
2 | Alarm Trap | Augments a trap: a loud alarm. | db=Alarm Trap* (Ex or Su)
2 | Decoy Trap | A shadowy figment that leads the triggering creature away. | db=Decoy Trap (Su)
2 | Transpositional Trap | A pair of traps: a creature in one is teleported to the other (Will negates). | db=Transpositional Trap (Su)
2 | Telepathy Trap | Staggers a telepathic creature for 1d4 rounds (Will negates). | db=Telepathy Trap (Su)
2 | Anchoring Trap | Augments a supernatural snare: a called creature can\'t leave the square for 1d4 rounds. | db=Anchoring Trap* (Su)
2 | Rust Monster Trap | 1d4 damage to metal armor and weapons (Reflex negates). | db=Rust Monster Trap (Ex or Su)
2 | Oversized Barbs | 1d4+1 barbs: penalties on Climb, Swim and squeezing. | db=Oversized Barbs (Ex or Su)
2 | Infected Snare Trap | Augments a snare: Con damage from a blight. | db=Infected Snare Trap (Ex or Su)
1 | Blightburn Trap | Fire and Con and Cha damage, but you must supply blightburn, which is dangerous to carry. | db=Blightburn Trap (Ex)
1 | Blighted Mark Trap | –2 AC and saves against creatures tied to one blight. Campaign-specific. | db=Blighted Mark Trap (Ex or Su)
1 | Lazurite Trap | –2 AC and saves against undead. Campaign-specific. | db=Lazurite Trap (Ex or Su)
1 | Cleansing Trap | Suppresses one disease or poison attack for rounds. Narrow. | db=Cleansing Trap (Ex or Su)
''')
    c.h('Hunter\'s tricks (Skirmisher)')
    c.p('From the [[Skirmisher]] text. Most are swift, immediate or free actions, so they add to a full attack. A trick can\'t be retrained, '
        'and each can be taken once.', 'small')
    c.rated('trick', '''
5 | Upending Strike | Free action before a melee attack: on a hit, a free trip. The best melee trick. | ref=no
4 | Distracting Attack | Free action before an attack: on a hit, –2 on all the target\'s attacks for a round. Works with a bow. | ref=no
4 | Trick Shot | A standard-action ranged attack that ignores concealment and soft and partial cover. | ref=no
4 | Sic \'Em | Swift action: your companion makes one melee attack. | ref=no
4 | Hateful Attack | Free action: double the threat range on one attack against a favored enemy (doesn\'t stack with Improved Critical or keen). | ref=no
4 | Tangling Attack | Free action: on a hit, the target is entangled for a round. | ref=no
3 | Rattling Strike | Free action before a melee attack: on a hit, shaken for 1d4 rounds. | ref=no
3 | Hobbling Attack | Free action on a hit: the target\'s land speed is halved for 1d4 rounds. Keeps foes from reaching your archer. | ref=no
3 | Defensive Bow Stance | Swift action: your ranged attacks don\'t provoke until your next turn. | ref=no
3 | Surprise Shift | Swift action: move 5 ft. without provoking, and still take a 5-foot step. | ref=no
3 | Vengeance Strike | Immediate action: one melee attack on an adjacent foe that hits an ally. | ref=no
3 | Bolster Companion | Immediate action: +4 AC and CMD for your companion against one attack, and half damage if it still hits. | ref=no
3 | Aiding Attack | Free action on a hit: the next ally to attack the target gets +2. | ref=no
3 | Skill Sage | Free action: roll a skill check twice and take the better. | ref=no
3 | Uncanny Senses | Immediate action: +10 Perception for a round. | ref=no
3 | Ranger\'s Counsel | Swift action: +2 on one skill for allies within 30 ft. | ref=no
2 | Second Chance Strike | Immediate action: reroll a missed melee attack at –5. | ref=no
2 | Chameleon Step | Move action: twice your speed with no Stealth penalty for moving. | ref=no
2 | Quick Healing | Swift action: first aid on a dying ally, or feed a potion to an unconscious one as a move action. | ref=no
2 | Heel | Immediate action: your companion\'s first square doesn\'t provoke when it moves. | ref=no
2 | Deft Stand | Move action: stand up without provoking. | ref=no
2 | Cunning Pantomime | Communicate with one creature as tongues for 10 minutes, with a penalty. | ref=no
1 | Catfall | Ignore the first 20 ft. of a fall. | ref=no
1 | Quick Climb | Climb at full speed as a move action. | ref=no
1 | Quick Swim | Swim at full speed as a move action. | ref=no
1 | Stag\'s Leap | A running jump without the 10-ft. run-up. | ref=no
''')
