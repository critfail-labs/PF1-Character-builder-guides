"""Mythic feat ratings shared by every guide that rates mythic feats (Mythic Feat Guide, Mythic Champion Guide, ...).

One row per mythic feat in data/mythic-feats.json, grouped by role. Rows use the DSL in guidegen/dsl.py; {A} is the
guide's Ask Your GM number for "mythic feats when EitR removes the base feat". A guide picks rows with lines(A, names)
or whole groups with groups(A). tools check: every feat in the data file must appear exactly once (see check()).
"""

GROUPS = [
    ('melee', 'Melee damage and weapon feats', 'Two-handers, sword-and-board, two-weapon fighters and duelists.', '''
5 | Mythic Power Attack | Power Attack gives +3 damage per step instead of +2, that bonus is doubled on a critical hit before the multiplier, and 1 use removes the attack penalty for a minute. The best damage feat in the game. | eitr=5:Power Attack is removed. Risky Strike is free at BAB +1. If Risky Strike counts as Power Attack for this feat, it is just as strong (Ask Your GM #{A}).; ask={A}
4 | Mythic Weapon Focus | Doubles your Weapon Focus and Greater Weapon Focus bonuses; swift action, 1 use: + half your tier on attacks that turn. | 
3 | Mythic Weapon Specialization | + half your tier damage with the weapon, stacking with Weapon and Greater Weapon Specialization. | 
4 | Mythic Improved Critical | +1 to the weapon's critical multiplier (maximum x6). Needs BAB +8. | 
4 | Mythic Critical Focus | Automatically confirm critical threats against non-mythic foes; fortification rolls twice and takes the worse. The crit build's first mythic feat. | 
3 | Mythic Critical Mastery | One more critical feat on each critical for every 3 tiers. Needs Mythic Critical Focus. | 
3 | Mythic Bleeding Critical | Bleed rises by your tier and is harder to stop. Needs Mythic Critical Focus. | 
4 | Mythic Vital Strike | Vital Strike multiplies your Str bonus, magic bonus and other crit-multiplied bonuses by the dice it rolls. Rated for single-attack builds (amazing initiative, Fleet Charge, mounted). | 
5 | Mythic Weapon Finesse | Add Dex instead of Str to damage with finesse attacks, and a shield's armor check penalty doesn't apply. Makes a Dex warrior work. Rated for finesse builds. | eitr=5:Weapon Finesse is removed (finesse weapons always use Dex to hit). Agree that finesse users qualify (Ask Your GM #{A}).; ask={A}
4 | Mythic Combat Reflexes | Any number of attacks of opportunity a round; 1 use (swift) lets you hit foes again when they move. Rated for reach lockdown. | 
3 | Mythic Cleave | Cleave and Great Cleave reach any foe in reach, and 1 use keeps cleaving as long as you hit. | 
2 | Mythic Furious Focus | No Power Attack penalty on attacks of opportunity; 1 use removes the penalty for a round. Mythic Power Attack already does this for a minute. | eitr=2:Its prerequisite Power Attack is removed (Ask Your GM #{A}).; ask={A}
4 | Mythic Two-Weapon Fighting | Immediate action, 1 use: no two-weapon attack penalties for tier rounds. Rated for two-weapon fighters. | eitr=4:EitR changes Two-Weapon Fighting itself. The mythic feat still removes whatever attack penalties remain.
3 | Mythic Two-Weapon Rend | Rend damage becomes 2d8 + double Str, and 1 use adds double your tier. | 
2 | Mythic Two-Weapon Defense | Add the better weapon enhancement bonus to the shield bonus. | 
3 | Mythic Lunge | No AC penalty against a creature you hit with Lunge; 1 use removes it either way. | 
3 | Mythic Spring Attack | No 10-ft. minimum move before the attack, and 1 use stops the move provoking. Needs BAB +6. | 
3 | Mythic Strike Back | A readied attack against a foe out of reach lets you step, or move your speed for 1 use. | 
3 | Mythic Deadly Stroke | 1 use: a Deadly Stroke can kill a living non-mythic foe outright unless it saves. | 
3 | Mythic Penetrating Strike | Ignore 1 more point of DR per 3 tiers, and DR/— too. | 
3 | Mythic Spellbreaker | Non-mythic foes you threaten provoke whenever they cast, even defensively or quickened. | 
2 | Mythic Disruptive | + half your tier to the DC to cast defensively near you. | 
3 | Mythic Arcane Strike | Arcane Strike lasts a minute, and 1 use adds a weapon special ability. Rated for magi and bloodragers. | 
3 | Mythic Guided Hand | Add Wis instead of Str or Dex to damage with your deity's favored weapon. Rated for warpriests and Wis-based fighters. | 
3 | Mythic Death from Above | Charging from above or higher ground raises the critical multiplier by 2 (max x6), and a hit allows a free trip. | 
3 | Mythic Dastardly Finish | Coup de grace dazed and staggered non-mythic foes, and any creature's Fortitude save against your coup de grace takes a penalty equal to your tier. | 
2 | Mythic Catch Off-Guard | + tier damage with improvised weapons. | eitr=2:EitR changes Catch Off-Guard (it absorbs Throw Anything). The mythic feat's damage still applies.
2 | Mythic Blind-Fight | Swift action, 1 use: ignore concealment miss chances for tier rounds. | 
2 | Mythic Combat Expertise | Combat Expertise gives +2 more dodge AC; 1 use removes its penalty for a minute. | eitr=2:Combat Expertise is removed. Defensive Stance is free at BAB +1 (Ask Your GM #{A}).; ask={A}
3 | Mythic Shield Focus | Shield and its enhancement bonus apply to touch AC; 1 use adds them to a Fort or Reflex save. Rated for shield users. | eitr=3:EitR changes Shield Focus itself. The mythic feat still adds the shield to touch AC.
2 | Mythic Shield Slam | A foe slammed into a wall takes 1d6 per 2 tiers. | 
2 | Mythic Saving Shield | Saving Shield grants +3, and a negated attack lets you make an attack of opportunity. | 
3 | Mythic Charge Through | Ignore allies in your charge path, and 1 use for another overrun against a second foe in the same charge. Rated for chargers. | 
'''),
    ('fear', 'Fear and intimidation', 'Demoralize and frighten: strong with Shatter Defenses.', '''
3 | Mythic Dazzling Display | Use Dazzling Display as a move or swift action at a penalty; 1 use makes foes frightened. | 
3 | Mythic Intimidating Prowess | + tier to Intimidate against non-mythic foes. | 
3 | Mythic Shatter Defenses | A foe you shatter is flat-footed to everyone, not just you. | 
3 | Mythic Dreadful Carnage | Demoralize non-mythic foes out to 60 ft., and 1 use makes them frightened. | 
'''),
    ('ranged', 'Ranged and thrown', 'Archers, gunslingers, crossbows and throwers.', '''
5 | Mythic Rapid Shot | Ignore Rapid Shot's -2 penalty, or make two extra attacks instead of one. Rated for archers. | 
4 | Mythic Manyshot | Two arrows with both your first and second attacks on a full attack. Rated for archers. | 
4 | Mythic Deadly Aim | Deadly Aim gives +3 damage per step instead of +2. Rated for archers. | eitr=4:Deadly Aim is removed. Risky Strike is free at BAB +1. Agree whether Risky Strike counts (Ask Your GM #{A}).; ask={A}
3 | Mythic Point-Blank Shot | +2 instead of +1 within 30 ft., and 1 use (swift) adds half your tier. | eitr=3:EitR is inconsistent: its feat table keeps Point-Blank Shot (needing Precise Shot) but Appendix IV says it is gone (Ask Your GM #{A}).; ask={A}
3 | Mythic Shot on the Run | Two ranged attacks at your highest bonus during the move. Needs BAB +6. | 
3 | Mythic Rapid Reload | Rapid Reload for every crossbow and firearm; 1 use for a free-action reload. Rated for gunslingers and crossbows. | 
2 | Mythic Far Shot | Swift action, 1 use: ignore range increment penalties for a turn. | 
3 | Mythic Elven Accuracy | With a bow, ignore concealment and reroll total-concealment misses. Elves only. | 
3 | Mythic Pinpoint Targeting | Use Pinpoint Targeting after moving up to 5 ft. per tier. | 
3 | Mythic Distance Thrower | Thrown weapons have double range. Rated for throwers. | 
3 | Mythic Quick Draw | Draw any item, not just weapons; 1 use retrieves hidden items. | 
2 | Mythic Throw Anything | +2 attack and damage with improvised thrown and splash weapons. | eitr=2:Throw Anything is folded into Catch Off-Guard (Ask Your GM #{A}).; ask={A}
1 | Mythic Eagle Eyes | Ignore up to -10 distance penalties on visual Perception, or all of them for a round for 1 use. | 
2 | Mythic Deflect Arrows | Deflect half your tier more ranged attacks a round, and 1 use to deflect a ray. | eitr=2:EitR changes Deflect Arrows itself. The mythic feat still adds its extra deflections.
2 | Mythic Snatch Arrows | Catch a thrown melee weapon and attack with it at once; 1 use makes it free. | 
2 | Mythic Missile Shield | Deflect half your tier more ranged attacks a round, and 1 use to deflect a ray. | 
'''),
    ('maneuver', 'Maneuvers and unarmed combat', 'Grapplers, trippers, monks and brawlers.', '''
4 | Mythic Improved Grapple | + half your tier to grapple and to CMD against grapples, and attacks of opportunity on creatures that try to grapple you. Rated for grapplers. | eitr=4:Improved Grapple is replaced by Deft and Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
3 | Mythic Improved Trip | + half your tier to trip and to CMD against trips, and attacks of opportunity on creatures that try to trip you. | eitr=3:Improved Trip is replaced by Deft and Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
3 | Mythic Improved Bull Rush | + half your tier to bull rush and CMD against it, and attacks of opportunity on creatures that try. | eitr=3:Improved Bull Rush is replaced by Deft and Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
3 | Mythic Improved Dirty Trick | + half your tier to dirty tricks and CMD against them, and attacks of opportunity on creatures that try them on you. | eitr=3:Improved Dirty Trick is replaced by Deft Maneuvers (Ask Your GM #{A}).; ask={A}
2 | Mythic Improved Disarm | + half your tier to disarm and CMD against it, and attacks of opportunity on creatures that try. | eitr=2:Improved Disarm is replaced by Deft and Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
2 | Mythic Improved Drag | + half your tier to drag and CMD against it, and attacks of opportunity on creatures that try. | 
2 | Mythic Improved Overrun | + half your tier to overrun and CMD against it, and attacks of opportunity on creatures that try. | eitr=2:Improved Overrun is replaced by Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
2 | Mythic Improved Reposition | + half your tier to reposition and CMD against it, and attacks of opportunity on creatures that try. | eitr=2:Improved Reposition is replaced by Deft Maneuvers (Ask Your GM #{A}).; ask={A}
2 | Mythic Improved Steal | + half your tier to steal and CMD against it, and attacks of opportunity on creatures that try. | eitr=2:Improved Steal is replaced by Deft Maneuvers (Ask Your GM #{A}).; ask={A}
2 | Mythic Improved Sunder | + half your tier to sunder and CMD against it, and attacks of opportunity on creatures that try. | eitr=2:Improved Sunder is replaced by Powerful Maneuvers (Ask Your GM #{A}).; ask={A}
3 | Mythic Improved Unarmed Strike | + half your tier to unarmed damage, and 1 use lets unarmed strikes ignore hardness up to 15 for tier rounds. Opens Titan Strike. | eitr=3:Improved Unarmed Strike is replaced by Unarmed Combatant (Ask Your GM #{A}).; ask={A}
4 | Titan Strike | Unarmed strikes deal damage as one size larger, plus +1 per size the target is larger on bull rush, drag, grapple, overrun, sunder and trip. Needs Mythic Improved Unarmed Strike. Rated for unarmed builds. | eitr=4:Its prerequisite rests on Improved Unarmed Strike, which EitR replaces (Ask Your GM #{A}).; ask={A}
3 | Mythic Stunning Fist | + half your tier to the DC, use it more than once a round, and 1 use for a free attempt. | 
3 | Mythic Gorgon's Fist | The target is dazed instead of staggered; 1 use to raise the DC by half your tier. | 
3 | Mythic Medusa's Wrath | Trade the extra unarmed strikes for one hit that staggers on a failed Fort save; 1 use makes it last longer. | eitr=3:Its chain rests on Improved Unarmed Strike and Scorpion Style, which EitR replaces (Ask Your GM #{A}).; ask={A}
2 | Mythic Scorpion Style | Speed reduction lasts tier rounds longer, and 1 use slows the target as the spell. | eitr=2:Scorpion Style is removed. Scorpion Stance is the EitR feat (Ask Your GM #{A}).; ask={A}
2 | Mythic Elemental Fist | Elemental Fist deals 1d8, you get tier more uses a day, and 1 use adds it after a hit. | eitr=2:Its chain rests on Improved Unarmed Strike, which EitR replaces with Unarmed Combatant (Ask Your GM #{A}).; ask={A}
2 | Mythic Knockout Artist | d8s instead of d6s for nonlethal unarmed sneak attack. | 
2 | Mythic Monastic Legacy | Half your other class levels count for monk AC, and 1 use adds half your tier to monk level for damage and AC. | 
2 | Mythic Tripping Staff | + half your tier to trip and CMD against trips with a quarterstaff, and failed trips against you provoke. | 
2 | Mythic Defensive Combat Training | + half your tier to CMD. Needs 4th tier. | lvl=4
'''),
    ('mounted', 'Mounted combat', 'Cavaliers, mounted paladins and anyone who rides.', '''
4 | Mythic Spirited Charge | A mounted charge hit staggers for tier rounds unless the foe makes a Fortitude save. Rated for mounted builds. | 
3 | Mythic Ride-By Attack | Keep attacking new targets during a Ride-By Attack, one more per 3 tiers. | 
3 | Mythic Mounted Combat | Negate more hits on your mount, and 1 use to roll Ride for its Reflex save. | 
3 | Valiant Vault | Your mount always has a running start to jump and gets big jump bonuses for 1 use. Needs Mounted Combat, Ride-By Attack, 5 ranks of Ride. | 
2 | Mythic Trample | Your mount makes two hoof attacks on a foe you overrun. | 
3 | Mythic Mounted Archery | Use your mount as cover and still shoot, and 1 use removes mounted ranged penalties for a round. | 
1 | Mythic Unseat | A foe knocked off its mount takes 1d6 falling damage per 2 tiers. | 
'''),
    ('defence', 'Defence, saves and movement', 'Feats any mythic character can use to stay alive and act first.', '''
4 | Mythic Improved Initiative | + your tier to initiative on top of Improved Initiative, and 1 use to treat your roll as a natural 20. With amazing initiative you act first almost always. | 
3 | Mythic Toughness | Toughness gives twice its hit points, and below 0 hit points you have DR 10/epic. | 
3 | Mythic Iron Will | Roll Will saves twice against non-mythic spells and abilities. Covers a martial character's weakest save. | 
2 | Mythic Great Fortitude | Roll Fortitude saves twice against non-mythic spells and abilities. | 
2 | Mythic Lightning Reflexes | Roll Reflex saves twice against non-mythic spells and abilities. | 
3 | Mythic Dodge | +1 more dodge AC, and immediate action, 1 use: +10 dodge AC against one attack. | eitr=3:EitR's Dodge also covers Mobility. The mythic feat works the same.
2 | Mythic Mobility | Mobility gives +6, and a missed attack of opportunity lets you move 5 ft. free. | eitr=2:Mobility is merged into Dodge. Agree whether Dodge qualifies (Ask Your GM #{A}).; ask={A}
3 | Mythic Heroic Defiance | A separate once-a-day immediate action: Will save with + tier against the original DC negates the condition; failure still delays it a round. | 
2 | Mythic Heroic Recovery | 1 use for more Heroic Recovery uses, adding your tier to the save. | 
2 | Mythic Strong Comeback | Rerolled ability checks, skill checks and saves roll two dice and take the higher. | 
3 | Mythic Lucky Halfling | Add your tier to the shared save, and 1 use lets an ally take no effect on a successful save. | 
2 | Mythic Endurance | Bigger Endurance bonus and half damage from forced marches and the like. | 
2 | Mythic Fleet | +5 ft. speed in any armor; as many times as you took Fleet. | 
1 | Mythic Run | Run at seven times speed (six in heavy armor), and longer running jumps. | 
1 | Mythic Nimble Moves | Move through 5 ft. of difficult terrain per 2 tiers each round. | 
'''),
    ('power', 'Mythic power, surge and paths', 'Mythic-only feats that change the mythic system itself.', '''
4 | Extra Mythic Power | +2 uses of mythic power a day. | 
4 | Dual Path | Add a second path: its 1st-tier ability (such as the guardian's or trickster's) and its path ability list for every later pick. A champion/guardian is a strong tank. | 
3 | Extra Path Ability | One more path ability (needs 3rd tier). | lvl=3
3 | Mythic Paragon | Your tier counts as 2 higher for the strength of mythic abilities, feats and spells (not for access, power or surge dice). | 
3 | Lucky Surge | Roll surge dice twice, take the higher. Needs Potent Surge and 3rd tier. | lvl=3
2 | Potent Surge | +1 to every surge. Mostly a step to Lucky Surge. | 
2 | Maximize Surge | Once a day, 2 uses to treat a surge die as its maximum (needs 6th tier). | lvl=6
3 | Marked for Glory | Surge once a day (1d6) even without mythic power, and once more if you are or become mythic. Needs Great Fortitude, Iron Will or Lightning Reflexes. | 
2 | Mythic Companion | A non-mythic creature (an animal companion or cohort, for example) counts as mythic for mythic spells and effects. | 
2 | Legendary Teamwork | Fixed numeric bonuses from your teamwork feats rise by 1. Needs any two teamwork feats. | 
2 | Mythic Crafter | Craft mythic magic items for which you have the item creation feat, and +5 on checks to craft normal items. | 
2 | Drink Is Life | Drink alcohol as a swift action for a polypurpose panacea benefit, and 1 use heals ability damage or removes a condition. Needs Con 19 and 3rd tier. | lvl=3
2 | Two-Fisted Drinker | Draw two potions as a move action and drink two as a standard action. Needs Quick Draw. | 
'''),
    ('arcane', 'Spellcasting: DCs, arcane and occult', 'Wizards, sorcerers, witches, magi, bards and other casters.', '''
5 | Mythic Spell Lore | Learn tier mythic spells (one more each tier) and cast them for 1 use of mythic power. The spellcaster's most important mythic feat. | 
5 | Mythic Spell Focus | +1 more DC for one school, and 1 use makes the targets roll their saves twice and take the lower. Rated for save-DC casters. | 
4 | Mythic Elemental Focus | +1 more DC for one energy type, and 1 use makes the targets roll their saves twice and take the lower. Rated for blasters. | 
4 | Mythic Spell Penetration | + half your tier to caster level checks against spell resistance (full tier with Greater Spell Penetration). | 
3 | Mythic Augment Summoning | Summoned creatures count as 1st-tier mythic creatures for mythic effects, and their DR becomes DR/epic. | 
3 | Mythic Eschew Materials | Ignore material components up to 10 gp per tier, and more for 1 or 2 uses (50 or 100 gp per tier). | 
2 | Ascendant Spell (Metamagic) | A non-mythic way to cast a spell's mythic version, at a slot 5 levels higher; no augmented version or power-spending effects. Better to take Mythic Spell Lore if you are mythic. | 
3 | Fabulous Figments | Non-mythic creatures can't identify your illusions, and allies can't help them disbelieve. Needs Spell Focus (illusion). | 
2 | Mythic Spell Mastery | Prepare mastered spells as a full-round action, or all of them at once for 1 use. | 
3 | Mythic Spontaneous Metafocus | Change which spell Spontaneous Metafocus applies to each morning. | 
2 | Mythic Improved Counterspell | Counter with any spell of the same school of the same or higher level. | 
3 | Mythic Arcane Armor Training | No swift action needed for Arcane Armor Training, and 20% less spell failure in light armor. Rated for armored arcane casters. | 
2 | Mythic Arcane Shield | + half your tier to Arcane Shield's deflection bonus, and 1 use makes it last tier rounds. | 
2 | Mythic Arcane Blast | Arcane Blast can trip or bull rush (using Int or Cha for the check) at half damage. | 
3 | Mythic Eldritch Heritage | Your Eldritch Heritage bloodline powers work at character level - 2 (the 1st-level power at full level). | 
2 | Mythic Improved Familiar | Your familiar gets +2 to an ability per 3 tiers, and your tier to natural armor and spell resistance. | 
4 | Mythic Accursed Hex | A second hex attempt on a creature with Accursed Hex: it rolls the save twice and takes the lower. Rated for witches. | 
3 | Mythic Witch Knife | Your witch knife adds 1 to the DC of all your witch spells, and its hand still counts as free. | 
2 | Mythic Fire Music | Bard fire spells ignore fire resistance up to your tier. | 
2 | Mythic Gnome Trickster | More uses of your gnome spell-like abilities, at caster level character level + tier. | 
'''),
    ('divine', 'Divine casting, channel and nature', 'Clerics, warpriests, druids, oracles and paladins who channel.', '''
3 | Mythic Improved Channel | Non-mythic creatures harmed by your channel roll their saves twice and take the lower. | 
3 | Mythic Selective Channeling | Channel heals or harms 2 more points for each target excluded, and 1 use excludes more. | 
2 | Mythic Alignment Channel | Channel affects every creature of the chosen alignment (half effect), or 2 uses to treat them all as having the alignment subtype. | 
2 | Mythic Elemental Channel | Elemental Channel affects any elemental subtype, and 1 use adds a second. | 
3 | Mythic Channel Smite | Add your channel dice as a bonus on the Channel Smite attack, and 1 use to release the channel around the target if you miss. | 
3 | Mythic Turn Undead | Longer range, non-mythic undead take your tier as a save penalty, and 1 use can destroy undead instead of turning them. | 
3 | Mythic Command Undead | + half your tier to the Will DC, intelligent undead get no extra saves, and non-mythic creatures can't take your undead. | 
3 | Mythic Undead Master | Add your tier to caster level for the Hit Dice of undead you can animate and control. | 
3 | Mythic Divine Interference | The penalty from Divine Interference doubles (triples for 1 use). | 
2 | Mythic Warrior Priest | + half your tier on initiative and on concentration to cast defensively or while grappled. | 
3 | Mythic Natural Spell | Use spell completion and spell trigger items, and speak, while in wild shape. | eitr=3:EitR changes Natural Spell itself. The mythic feat still applies.
3 | Mythic Powerful Shape | Apply the giant simple template to wild shape forms, and 1 use to combine it with Powerful Shape for tier rounds. | 
2 | Mythic Aspect of the Beast | Upgrades your chosen manifestation: longer darkvision, stronger claws, and so on. | 
1 | Mythic Fast Empathy | Wild empathy as a swift action. | 
2 | Mythic Prophetic Visionary | Augury at will in a 10-minute trance, with a better chance and a guidance bonus equal to your tier. | 
1 | Mythic Detect Expertise | Detect Expertise works at once, and non-mythic creatures get no save. | 
'''),
    ('skills', 'Skills and social', 'Faces, scouts and skill monkeys: most double a skill feat and let 1 use turn a check into a natural 20.', '''
3 | Mythic Persuasive | +2 more on Diplomacy and Intimidate, and 1 use to treat a check as a natural 20. Rated for faces. | 
2 | Mythic Magical Aptitude | +2 more on Spellcraft and Use Magic Device, and 1 use to treat a check as a natural 20: a guaranteed wand activation (DC 20), not always a scroll (DC 20 + caster level). | 
3 | Mythic Skill Focus | Always take 10 or 20 with the chosen skill, even when rushed or threatened. One skill per feat. | 
2 | Mythic Deceitful | +2 more on Bluff and Disguise, and 1 use to treat a check as a natural 20. | 
2 | Mythic Stealthy | +2 more on Escape Artist and Stealth, and 1 use to treat a check as a natural 20. | 
2 | Mythic Acrobatic | +2 more on Acrobatics and Fly, and 1 use to treat a check as a natural 20 (decide before rolling). | 
2 | Mythic Alertness | +2 more on Perception and Sense Motive, and 1 use to treat a check as a natural 20. | 
2 | Mythic Athletic | +2 more on Climb and Swim, and 1 use to treat a check as a natural 20. | 
2 | Mythic Deft Hands | +2 more on Disable Device and Sleight of Hand, and 1 use to treat a check as a natural 20. | 
2 | Mythic Self-Sufficient | +2 more on Heal and Survival, and 1 use to treat a check as a natural 20. | 
2 | Mythic Animal Affinity | +2 more on Handle Animal and Ride, and 1 use to speak with animals (caster level double your tier). | 
2 | Mythic Rhetorical Flourish | Rhetorical Flourish adds your tier (half against mythic creatures) to Diplomacy. | 
2 | Mythic Voice of the Sibyl | +1 per 3 tiers on Bluff, Diplomacy and Perform (oratory); with 10 ranks in two of them, +2 DC on language-dependent spells. | 
1 | Mythic Sociable | Sociable's +2 is constant, and a move action raises it to +4 for tier rounds. | 
2 | Mythic Racial Heritage | One racial trait (not size or ability scores) and the languages of your heritage race. | 
1 | Mythic Deepsight | +10 ft. darkvision per tier. | 
1 | Mythic Improved Stonecunning | Stone tell once a day (caster level double your tier). | 
'''),
]


def _fmt(text, A):
    return text.replace('{A}', str(A))


def groups(A):
    """[(key, title, intro, rows text)] with the EitR Ask Your GM number filled in."""
    return [(k, t, i, _fmt(r, A)) for k, t, i, r in GROUPS]


def lines(A, names):
    """Rows text for the named feats, in the order given."""
    by = {}
    for _, _, _, r in GROUPS:
        for line in r.strip().splitlines():
            by[line.split('|')[1].strip()] = line
    missing = [n for n in names if n not in by]
    if missing: raise KeyError(f'no mythic feat row for {missing}')
    return _fmt('\n'.join(by[n] for n in names), A)


def check(all_names):
    """Every mythic feat in the data file is rated exactly once."""
    seen = [l.split('|')[1].strip() for _, _, _, r in GROUPS for l in r.strip().splitlines()]
    dup = {n for n in seen if seen.count(n) > 1}
    return sorted(set(all_names) - set(seen)), sorted(dup), sorted(set(seen) - set(all_names))
