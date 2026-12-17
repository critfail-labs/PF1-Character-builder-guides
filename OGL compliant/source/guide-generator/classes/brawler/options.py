"""Brawler tome: archetypes."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 19 brawler archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Martial flexibility is the brawler\'s best feature, so most archetypes that trade it away are a loss. The exceptions trade it for something '
             'as strong every fight: the Mutagenic Mauler\'s mutagen, the Snakebite Striker\'s sneak attack. The core brawler with no archetype is the default.')
    c.p('The Replaces column comes from the reference files. Two archetypes can be combined only if they do not replace or change the same class feature.', 'small')
    c.rated('archetype', '''
4 | Mutagenic Mauler | Alchemist mutagen at brawler level (+4 alchemical bonus to Str, Dex or Con, –2 to a mental score, +2 natural armor), +2 melee damage in mutagen form from 6th (+4 at 16th), a discovery at 10th and greater mutagen at 12th. Beastmorph adds speed, darkvision, climb and scent. Simple and strong; loses the toolbox. |
3 | Snakebite Striker | Sneak attack +1d6 rising to +5d6 by 20th on every flurry hit while flanking, move-and-feint at 3rd, extra flanking squares at 11th, opportunist at 11th. Needs a flanking partner. Loses martial flexibility and most maneuver training. |
3 | Exemplar | Inspiring prowess: inspire courage at brawler level –2 from 3rd, greatness at 11th, heroics at 15th; call to arms; field instruction hands a teamwork feat to the party. Loses the unarmed strike feature (and its free feat and damage), maneuver training, AC bonus and brawler\'s strike. A leader, not a striker. |
3 | Strangler | Strangle adds sneak attack dice to grapple checks to damage or pin; sleeper hold knocks out a pinned foe without a damage roll; neckbreaker at 16th. Loses the flurry and the bigger unarmed dice. A pure grappler. |
3 | Venomfist | Poison on your first hit each round: Con modifier damage that repeats on failed saves, a condition from 5th, 1d3 ability damage from 10th, dazed or stunned at 16th. Unarmed dice drop one size, and knockout is gone. |
3 | Verdant Grappler | Free Improved Grapple at 2nd; a pinned foe is tied up with vines that keep it held; thorns damage it each round from 5th; plant resistances at 11th. |
3 | Living Avalanche | Free Improved Overrun (2nd) and Improved Bull Rush (5th) without prerequisites, DR/adamantine in light armor in place of the AC bonus, and a mass overrun at 16th. Locks maneuver training into overrun and bull rush. |
3 | Shield Champion | Throws a light or heavy shield as a real thrown weapon from 3rd, with maneuvers at 7th and Shield Master at 11th; returning shield at 5th; champion defense at 15th. A ranged brawler. Loses close weapon proficiencies. |
3 | Winding Path Renegade | A monastery mystery at 2nd (speed, Deflect Arrows and range, or masterwork metal gear) and monk moves from 4th: martial flexibility can pick monk class abilities (at your brawler level as monk level) as well as feats. Loses three bonus feats and the AC bonus. |
3 | Constructed Pugilist | A prosthetic limb that counts as an unarmed strike, with modifications at 1st, 6th, 10th, 12th and 20th (reach, shield bonus, grapple bonus, blades or spikes). Loses martial flexibility. |
2 | Battle Dancer | Cha replaces Int for combat feats, Perform (dance) to feint, and a rolling flurry that forces a 5-ft. move before each attack. Dancing dodge spends attacks of opportunity for AC. The forced moves fight Pummeling Charge. |
2 | Hinyasi | Improvised weapons count as close weapons and deal unarmed damage; a free maneuver on an improvised hit from 4th; +2 with one improvised size at 5th. A tavern-brawl theme. |
2 | Feral Striker | Shifter minor aspects (bear, bull, falcon, snake, stag, tiger, wolf) in place of martial flexibility. Small static bonuses for the class\'s signature trick. |
2 | Strong-Side Boxer | Off hand as a buckler for natural armor (+1 to +5), bleed on unarmed strikes, a chain-wrapped leg that counts as a chain shirt at 5th. Loses AC bonus and maneuver training. |
2 | Steel-Breaker | Exploit weakness at 5th (swift action: a Wisdom check for +2 to hit and to ignore DR or hardness this turn), sunder and disarm training in place of maneuver training. Loses brawler\'s strike. |
2 | Turfer | Favored terrain: +2 initiative, +1 CMB and CMD, speed and endure elements there. Depends entirely on where the campaign goes. |
2 | Hidden Viking Beast-Wrestler | Beast training: +2 CMB and CMD against a chosen creature type, rising, and AC against them. Strong in a giant or dragon campaign. |
2 | Wild Child | An animal companion at your full brawler level, and hunter\'s tricks from 5th. Paid for with all seven bonus combat feats and close weapon mastery. |
1 | Bouncer | Only matters in the bar-fight subsystem. Martial flexibility drops to 2 + 1/2 level a day, and you lose the 2nd-level bonus feat. |
''', extra='replaces', sort=True)
