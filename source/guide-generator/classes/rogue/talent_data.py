"""Rogue tome: rogue talents (Core and Unchained lists), ninja tricks, rogue's edge skill unlocks, minor and major magic picks.

Rows came from the Rogue Complete Guide v1.1 ratings and were checked against the talent texts. Which list prints each talent, and
whether its text calls it an advanced talent, are read from builder-ref at build time (see mark_lists).
"""
import re


TALENT_GROUPS = [
    ('combat', 'Combat tricks and maneuvers', '''
4 | Combat Trick | A bonus combat feat. The most flexible talent; pick it whenever a feat chain is one short. |
4 | Feat | Any feat you qualify for in place of a talent. Use it for a non-combat feat such as Skill Focus or Iron Will. |
4 | Opportunist | An attack of opportunity against a foe an ally just hit in melee, once a round. A free extra sneak attack most rounds. |
4 | Weapon Training | Weapon Focus as a bonus feat. Fine on its own; a melee rogue wants it anyway. | eitr=4:EitR Weapon Focus covers a whole weapon group (e.g. light blades), so this talent is worth slightly more.
3 | Positioning Attack | Once a day after a melee hit, move up to 30 ft. without provoking to a square adjacent to the foe. Reach a flank. |
3 | Stalker Talent | A vigilante stalker talent as a 10th-level vigilante. Some are strong; read the list. |
3 | Surprise Attack | Foes are flat-footed to you all surprise round; Unchained also adds 1/2 rogue level to sneak damage then. |
3 | Unbalancing Trick | Improved Trip as a bonus feat without prerequisites; Greater Trip prerequisites counted at 6th. | eitr=3:EitR removes Improved Trip (folded into Deft Maneuvers), ASK YOUR GM what this grants.; ask={ASK_EITR}
3 | Underhanded Trick | Improved Dirty Trick as a bonus feat without prerequisites; Greater Dirty Trick prerequisites counted at 6th. Blind the foe for easy sneak attacks. | eitr=3:Dirty trick is an APG maneuver EitR does not reprint, ASK YOUR GM whether it stays.; ask={ASK_EITR}
3 | Unwitting Ally | Swift action: make an enemy count as your ally for flanking. Flank alone in a crowd. |
2 | Against the Wall | Count as flanking any foe adjacent to a stone wall. Great in dungeons. |
2 | Ambuscading Grapple | Sneak damage when you grapple an unaware foe. |
2 | Assault Leader | Once a day, a missed attack on a flanked foe lets a flanking ally attack. |
2 | Blinding Strike | Blinding Critical as a bonus feat at 15th; needs obscuring blow. |
2 | Bomber | Int-mod bombs a day dealing your sneak attack damage. Interesting at low level. |
2 | Bomber's Discovery | A bomb discovery. Needs bomber. |
2 | Card Sharp | Deadly Dealer: throw cards as darts. A theme pick. |
2 | Careful Stab | Leave a foe you drop with precision damage at -1 and stable. Taking prisoners. |
2 | Combat Swipe | Improved Steal as a bonus feat. | eitr=X:Removed. EitR removes this talent from the Unchained rogue.
2 | Dance of Disorienting Shadows | Perform (dance) in place of CMB to reposition. |
2 | Disabling Stunt | Disable Device against a construct's CMD to ignore its DR with sneak attack. |
2 | Finesse Rogue | Weapon Finesse as a bonus feat; the Unchained rogue gets it free. | eitr=X:Removed. EitR removes Weapon Finesse, finesse weapons use Dex to hit by default, so this talent does nothing.
2 | Firearm Training | Exotic Weapon Proficiency (firearms). | eitr=2:EitR replaces Exotic Weapon Proficiency with Weapon Proficiency (one group), ASK YOUR GM which group.; ask={ASK_EITR}
2 | Grit | Amateur Gunslinger and a grit feat. Needs firearm training. |
2 | Sleight of Hand Stunt | Use an attack of opportunity on a Sleight of Hand check against a foe who shoots near you. |
2 | Sneaky Maneuver | Trade sneak damage for a dirty trick, disarm, steal or trip in place of the hit. | eitr=2:EitR folds the Improved maneuver feats into Deft Maneuvers, ASK YOUR GM how this talent reads.; ask={ASK_EITR}
2 | Stealth Stunt | With concealment, trade an attack of opportunity for a Stealth check. |
2 | Underhanded | +4 to conceal a weapon; surprise-round bonus when you attack with it. Assassin flavour. |
2 | Weapon Snatcher | Sleight of Hand in place of CMB to disarm. |
'''),
    ('riders', 'Sneak attack riders', '''
5 | Dispelling Attack | Each sneak attack is a targeted dispel on the lowest-level spell on the foe. Strips buffs one hit at a time. Needs major magic. |
4 | Double Debilitation | Two debilitating injury penalties at once: bewildered plus disoriented is a huge defensive swing. |
4 | Hunter's Surprise | Once a day: sneak attack every attack against one adjacent foe until your next turn, with no flank needed. |
4 | Offensive Defense | +1 dodge AC per sneak attack die after a sneak attack. Official FAQ: only against that creature, and it does not stack with itself. |
3 | Befuddling Strike | Sneak-attacked foe takes -2 on attacks against you for 1d4 rounds. |
3 | Bleeding Attack | Bleed equal to your sneak dice each round. Does not stack with itself; stopped by DC 15 Heal or any healing. |
3 | Confounding Blades | No attacks of opportunity for 1d4+1 rounds after a melee sneak attack. Needs slow reactions. |
3 | Crippling Strike | 2 Strength damage per sneak attack. Stacks fast against brutes in a full attack. |
3 | Distracting Attack | Trade sneak damage to make the foe flat-footed against one ally. Good with a hard-hitting partner. |
3 | Knock-Out Blow | Once a day, trade sneak damage for a Fort save or unconscious. Strong at low level against one key foe. |
3 | Set-Up | Trade sneak damage to make the foe more vulnerable to an adjacent ally. |
3 | Slow Reactions | Foes hit by sneak attack cannot make attacks of opportunity for 1 round. Safe repositioning. |
2 | Aligned Sneak Attack | Sneak attacks reduce alignment-based DR. Planar campaigns. |
2 | Armor Piercer | Trade sneak dice to lower a foe's natural armor for a round. |
2 | Deadly Sneak | With powerful sneak, 1s and 2s count as 3s. Two talents for a modest damage boost. |
2 | Demand Attention | Trade sneak dice to distract a foe (Will save) so it focuses on you. |
2 | Emboldening Strike | Circumstance bonus on saves for 1 round after a melee sneak attack. |
2 | Entanglement of Blades | Sneak-attacked foe cannot 5-foot step. Debilitating injury (hampered) does more for an Unchained rogue. |
2 | Extinguishing Strike | Snuff the target's light sources. |
2 | Focusing Attack | End one chosen condition on yourself (confused, shaken or sickened) when you sneak attack. |
2 | Hamstring Strike | Trade sneak damage to cut a foe's speed. |
2 | Hidden Tarot Strike | Once a day, a Hidden Tarot card replaces sneak damage with a random effect. |
2 | Improved Shadow's Chill | All sneak damage becomes cold. |
2 | Mien of Despair | Demoralized or feinted foes lose morale bonuses. |
2 | Obscuring Blow | Once a day, trade sneak damage to cloud the foe's vision. |
2 | Petrifying Strike | 2 Dexterity damage per sneak attack. |
2 | Powerful Sneak | -2 on attacks during a full attack to reroll 1s on sneak dice. Small average gain. |
2 | Sacred Sneak Attack | Sneak damage counts as good against undead and evil outsiders' DR. |
2 | Sever Alignment | Trade sneak damage to scramble an aligned outsider's nature. |
2 | Shadow's Chill | Part of sneak damage becomes cold. |
2 | Silencing Strike | Sneak-attacked foe is mute for a round. Spoils a caster's verbal spells. |
2 | Stem the Flow | Trade 3d6 sneak damage to stop a foe channeling energy. |
1 | Resonating Rumbles | Trade 3 sneak dice to blind a foe's tremorsense. |
'''),
    ('defense', 'Defense and saves', '''
5 | Improved Evasion | Half damage even on a failed Reflex save. Turns your best save into near-immunity to area damage. |
4 | Slippery Mind | A second save a round later against enchantments. Covers your weak Will. |
3 | Defensive Roll | Once a day, Reflex save to halve a weapon blow that would drop you to 0 hp. |
3 | Resiliency | Once a day, temporary hp when dropped below 0 (Unchained: twice rogue level). Keeps you standing. |
3 | Shadow Duplicate | Once a day as an immediate action when hit: one mirror-image duplicate. |
2 | Another Day | Once a day, 5-foot step away from a melee blow that would drop you; staggered afterward. |
2 | Castling | Soft cover from creatures your size or larger counts as cover. |
2 | Fortified Position | Reflex bonus from cover also applies to Fortitude. |
2 | Hard Minded | Automatic disbelief saves against visible illusions each round. |
2 | Maneuvering Dodge | Bonus on movement skills after a foe of your size or larger misses you. |
2 | Redirect Attack | Once a day, redirect a melee hit to an adjacent creature. |
2 | Reflexive Shadow Shield | Once a day, brief cold or electricity resistance as an immediate action. |
2 | Stony Skin | DR 2/adamantine, up to three times. |
'''),
    ('magic', 'Magic', '''
4 | Major Magic | A 1st-level sorcerer/wizard spell, once a day per 2 rogue levels (Unchained; Core 2/day). Vanish, grease or shield. |
4 | Minor Magic | Unchained: an at-will sorcerer/wizard cantrip (Core: 3/day). Opens the magic chain; detect magic or prestidigitation. |
3 | Familiar | A familiar at rogue level -4. Needs minor and major magic. An extra scout and a UMD-friendly helper. |
3 | Gloom Magic | Darkness twice a day that does not impair your vision. Needs minor magic and Int 12. Pair with darkvision. |
3 | Hidden Mind | Permanent protection from divinations, as if from a spell. For intrigue campaigns. |
3 | Innocent Facade | Innocence (APG) once a day. A face rogue's lying tool. Needs minor magic. |
3 | Scrying Familiarity | Roll twice on saves against scrying and on Perception to notice sensors. |
3 | Shades of Gray | Undetectable alignment whenever you choose. |
3 | Spell Storing | Store a harmless 2nd-level spell in yourself for an ally to cast on you later. |
3 | Wild Magic | A druid cantrip three times a day as a spell-like ability. Guidance is the prize. |
2 | Aligned Disguise | Fake alignment aura while using disguise self. |
2 | Hidden Name 358's Mysticism | Psychic Sensitivity as a bonus feat. |
2 | Cloying Shades | Entangle adjacent foes when you dimension door. |
2 | Demon Lantern | A single-target hypnotic pattern from dancing lights once a day. |
2 | Eldritch Conduit | Use two potions, wands or scrolls as one full-round action. |
2 | Founders' Blessing | Once a day, a luck bonus equal to rogue level on a skill you have no ranks in. |
2 | Glib Facade | Glibness once a day. Needs innocent facade. |
2 | Greater Gloom Magic | Deeper darkness once a day. Needs gloom magic. |
2 | Grig Jig | Once a day, compel a humanoid to dance (Will negates). |
2 | Just a Face in the Crowd | Half class level on Disguise and Perception in crowds (Hidden Revolution Land). |
2 | Occult Dungeoneer | Occult help on locks and tools. |
2 | One of Those Faces | Disguise self in 10-minute blocks per character level a day. |
2 | Scry Slip | Scryers must beat a caster level check to see you. |
2 | Shrinewalk | Teleport between your marked urban shrines. |
2 | The Whole Time | Wand of invisibility tricks to hide where an attack came from. |
2 | Umbral Gear | Make a shadow crowbar, rope or similar in darkness. |
'''),
    ('mobility', 'Ranged, sniping and movement', '''
4 | Quick Shot | A free ranged attack as you roll initiative: a sneak attack against a flat-footed foe every fight. |
3 | Feint from Shadows | Feint with a ranged weapon within 30 ft. while you have concealment, denying Dex to your next attack. |
3 | Snap Shot | In the surprise round, treat initiative as 20 for one ranged attack action. |
3 | Sniper's Eye | Core rogue: ranged sneak attack against foes with concealment. Unchained rogues already ignore normal concealment (official FAQ). |
3 | Stealthy Sniper | Sniping Stealth penalty -10 instead of -20. Needed for repeated sniping. |
3 | Superior Sniper | Expert Sniper as a bonus feat (another -10 to the sniping penalty). |
3 | Fast Getaway | After a sneak attack or Sleight of Hand, withdraw as a move action. Hit and run. |
3 | Rogue Crawl | Move while prone; Unchained also reduces prone penalties by 2. |
3 | Wall Scramble | Roll twice on Climb checks. |
2 | Acrobatic Stunt | Once a day when flanked, tumble a 5-foot step as an immediate action. |
2 | Climbing Stunt | Climb at full speed at -10. |
2 | Eerie Disappearance | Move and break line of sight; observers lose track of you. |
2 | Escaping Stunt | Escape Artist in place of saves against entangle, and once a day against grapples. |
2 | Expert Leaper | Always a running start on jumps; ignore more falling damage. |
2 | Fast Tumble | No +10 DC for tumbling through threatened squares at full speed. |
2 | Flying Stunt | Extra precision damage on a charge from above. |
2 | Rope Master | Rope climbing at speed; take 10 on narrow surfaces. |
2 | Stand Up | Stand from prone as a free action (still provokes). |
2 | Strong Stroke | Roll twice on Swim checks. |
1 | Hold Breath | Hold breath 2 rounds longer. |
1 | Riding Stunt | Bareback riding and mount leaps. |
1 | Swimming Stunt | Underwater sneak attack rider. |
'''),
    ('skills', 'Skills and exploration', '''
4 | Certainty | Reroll checks with one rogue's-edge skill (more uses at 10th, 15th, 20th). Best on Stealth or Disable Device. |
4 | Fast Stealth | Move at full speed with Stealth. Essential for a scout who moves every round. |
4 | Skill Mastery | Take 10 on chosen skills under stress. Unchained adds every rogue's-edge skill. Reliable Acrobatics, Disable Device and UMD. |
4 | Trap Spotter | Automatic secret Perception check for traps within 10 ft. Best talent for a dungeon trapfinder. |
3 | Canny Observer | +4 Perception to overhear conversations or find concealed objects, doors and traps. |
3 | Cutting Edge | Two more rogue's-edge skills. Strong for a skill monkey. |
3 | Esoteric Scholar | Unchained: untrained Knowledge checks (Core: once a day). Covers monster identification. |
3 | Hide in Plain Sight | Stealth while observed in one favored terrain. Pick the terrain your campaign lives in (urban, underground). |
3 | Ledge Walker | Full speed on narrow surfaces; not flat-footed while balancing. Leads to light walker. |
3 | Light Walker | Full speed through difficult terrain and 5-foot steps into it. Needs ledge walker. |
3 | Peerless Maneuver | Roll Acrobatics twice once a day (more at higher levels). |
3 | Quick Disable | Disarm traps in half the time. |
3 | Thoughtful Reexamining | Once a day, reroll a Knowledge, Sense Motive or Perception check. |
2 | Camouflage | +4 Stealth in natural terrain after 1 minute of prep. Unchained version has no daily limit. |
2 | Dampen Presence | Dampen Presence feat without prerequisites. |
2 | Deft Palm | Conceal a weapon in plain sight while observed. |
2 | Expert Cypher | Fast deciphering; count as having the ability score for scrolls with UMD. |
2 | Fast Fingers | Roll Sleight of Hand twice once a day. |
2 | Fast Picks | Open a lock as a standard action. |
2 | Favored Terrain | A ranger favored terrain; must match hide in plain sight if you take both. |
2 | Follow Clues | Track with Perception. |
2 | Getaway Artist | Fly, Handle Animal and Ride become class skills; +2 driving. |
2 | Green Tongue | An extra language and basic talk with magical beasts. |
2 | Guileful Polyglot | More languages. |
2 | Hairpin Trick | No penalty for improvised thieves' tools. |
2 | Last Ditch Effort | Second disarm check after setting off a trap, once a day. |
2 | Papercraft Tools | Use a card as thieves' tools. |
2 | Philologist | Reroll Linguistics to decipher. |
2 | Quick Scrounge | Search in half the time. |
2 | Quick Trapsmith | Set a simple trap as a full-round action. |
2 | Rapid Boost | Roll Sleight of Hand twice once a day (harrow variant). |
2 | Rapid Perception | Searching for a specific item or creature with Perception is a swift action. |
2 | Scavenger | Pick up and stow as a swift action. |
2 | Survivalist | Heal and Survival become class skills. |
2 | Swift Tracker | Track at normal speed. |
2 | Terrain Mastery | A ranger favored terrain at +2. |
2 | Terrain Mastery, Greater | Raise one favored terrain to +4 (up to +8). |
2 | Thrill of the Chase | Bonuses during chases. |
2 | Without a Trace | Leave no trace for trackers. |
1 | Cunning Trigger | Set off your own trap as a swift action. |
1 | Frugal Trapsmith | Build traps at 75% cost. |
1 | Getaway Master | +10 on drive checks. |
'''),
    ('social', 'Social and intrigue', '''
3 | Black Market Connections | Treat settlements as one size larger for buying magic items. Big at low level. |
3 | Charmer | Roll Diplomacy twice once a day (more at higher levels). |
3 | Coax Information | Use Bluff or Diplomacy in place of Intimidate to make a foe friendly. Unchained: no attitude drop afterwards. |
3 | Honeyed Words | Roll Bluff twice once a day (more at higher levels). |
2 | Claimed Turf | The vigilante renown talent in one community. |
2 | Convincing Lie | Your lies hold up when the target is questioned later. |
2 | Face in the Crowd | Penalise observers when you blend into groups. |
2 | False Attacker | After striking from hiding, Bluff the foe into blaming someone else. |
2 | False Friend | +4 Bluff to claim acquaintance. |
2 | Follow Along | Know a resisted enchantment's effect and fake it. |
2 | Hard to Fool | Roll Sense Motive twice once a day. |
2 | Innocuous Servant | +2 Disguise and more as a servant. |
2 | Master of Disguise | +10 on one Disguise check once a day. |
2 | Obfuscate Story | Muddle another's account with Diplomacy. |
2 | Quick Disguise | Disguise much faster. |
2 | Rumormonger | Spread rumours through a settlement with Bluff. |
2 | Hidden Wanderer Gangs Smuggler | Forgeries and bribery tricks. |
2 | Strong Impression | Intimidating Prowess as a bonus feat. Weak for a Dex rogue (Str to Intimidate). |
1 | Steal the Story | Follow-up to obfuscate story. |
'''),
    ('team', 'Darkness and teamwork', '''
3 | See in Darkness | See through magical darkness. Needs darkvision; combos with gloom magic. |
2 | Pierce the Darkness | Blindsense 5 ft. against creatures concealed by darkness. |
2 | Acrobatic Assist | Aid an ally's Acrobatics as an attack of opportunity. |
2 | Got Your Back | Spend an attack of opportunity to aid a flanking ally's attack. |
2 | Heads Up | Share a Perception result with an adjacent ally. |
2 | Sacrifice Self | Give up evasion to halve area damage for an adjacent ally. |
2 | Shove Aside | Take -4 on your save to give an adjacent ally +4. |
'''),
    ('ki', 'Ninja, ki and poison', '''
4 | Ninja Trick | Opens the ninja trick list (see the Ninja Tricks table). Tricks that need ki need the ki pool talent. |
3 | Ki Pool | A small ki pool (Wis-based). Powers vanishing trick and other ninja tricks. |
2 | Master Tricks | A master ninja trick (such as [[Invisible Blade]]) in place of an advanced talent. | lvl=10
2 | Unlock Ki | Bigger ki pool from the ki pool talent. |
2 | Accurate Poisoner | Trade sneak damage for longer poison duration. |
2 | Deadly Cocktail | Two doses at once: stronger DC or two poisons. |
2 | Knockout Queen | Make drow poison cheaply once a day. |
2 | Lasting Poison | One application lasts two hits at reduced DC. |
2 | Lingering Poison | Delay a poison's onset. |
2 | Poison Use | Never poison yourself when applying poison. |
2 | Signature Poison | +2 DC with one chosen poison. |
2 | Suppress Poison | Reroll a failed save against poison. |
2 | Swift Poison | Apply poison as a move action. |
1 | Developed Poison Immunity | Immunity to one natural poison that nearly killed you. |
1 | Disease Use | Inflict filth fever with a dirtied weapon. |
1 | Iron Guts | Bonuses against ingested poison. |
1 | Toxic Regurgitation | Hold a swallowed poison to spit later. |
'''),
    ('boost', 'More talents and uses', '''
3 | Multitalented | Extra uses of once-per-day talents (more at 10th and 18th). |
2 | Multitalented, Greater | Lets multitalented refresh advanced talents too (defensive roll, for instance). |
2 | Sneak Training | Count as having sneak attack of your level for prestige requirements. |
1 | Bardic Pretender | Count as having inspire competence for prestige requirements. |
1 | Extra Earthcraft | More earthcraft points (earthshadow archetype only). |
'''),
    ('race', 'Race-locked talents', '''
2 | Deadly Scratch | Catfolk: poison your claws safely. |
2 | Disarming Luck | Catfolk: reroll a Disable Device check that failed by 5+. |
2 | Graceful Faller | Catfolk: land on your feet; shorter falls. |
2 | Grazing Shot | Drow: hand crossbow shot that strikes a foe and the one covering it. |
2 | Nimble Climber | Catfolk: +4 Climb, take 10 while climbing. |
2 | Vicious Claws | Catfolk: d8 sneak dice with claws. |
1 | Single-Minded Appraiser | Catfolk: take 10 appraising gems. |
'''),
]

TRICKS = '''
5 | Vanishing Trick | 1 ki, swift action: invisibility for 1 round per level. Your next attack is a sneak attack. The reason to take ki pool. | db=Vanishing Trick (Su)
4 | Invisible Blade | Master trick (via the master tricks advanced talent): vanishing trick becomes greater invisibility. Every attack is a sneak attack. | db=Invisible Blade (Su)
3 | Shadow Clone | 1 ki, standard action: mirror image. Strong defense for a d8 melee rogue. | db=Shadow Clone (Su)
3 | See the Unseen | 1 ki, swift action: see invisibility. | db=See the Unseen (Su)
3 | Smoke Bomb | 1 ki: a 15-ft. smoke cloud you can throw (ranged touch). Escape, or concealment for Stealth. | db=Smoke Bomb (Ex)
3 | Acceleration of Form | 1 ki, standard action: displacement and haste for 1 round per 2 levels. | db=Acceleration of Form (Su)
3 | Deadly Range | +10 ft. sneak attack range; stackable. Good for archers. | db=Deadly Range (Ex)
2 | Acrobatic Master | 1 ki, swift: +20 on one Acrobatics check. | db=Acrobatic Master (Su)
2 | Wall Climber | Climb speed 20 ft. on vertical surfaces. | db=Wall Climber (Su)
2 | Feather Fall | 1 ki, immediate action: feather fall. | db=Feather Fall (Su)
2 | Darkvision | 1 ki: darkvision 60 ft. for an hour. | db=Darkvision (Su)
2 | Sudden Disguise | 1 ki, swift: disguise self. | db=Sudden Disguise (Su)
2 | Hidden Weapons | Add your level to conceal weapons; draw hidden weapons as a move action. | db=Hidden Weapons (Ex)
2 | Pressure Points | 1 Str or Dex damage on each sneak attack. | db=Pressure Points* (Su)
2 | Style Master | A style feat you qualify for. |
2 | Forgotten Trick | Borrow another ninja trick briefly (ki). | db=Forgotten Trick (Ex)
2 | Hidden Name 859 | Once a day, 1 ki: Stealth to dodge a hit you just took. | db=Hidden Name 859 (Su)
2 | Occulted Soul | 1 ki: nondetection on yourself. | db=Occulted Soul (Su)
2 | Ghost Step | Master trick: pass through walls for a turn (ki). | db=Ghost Step (Su)
2 | Assassinate | Master trick: study then sneak attack for a death effect. | db=Assassinate (Ex)
1 | Flurry of Stars | Shuriken builds only. | db=Flurry of Stars (Ex)
1 | Unarmed Combat Training | Improved Unarmed Strike. |
'''

UNLOCKS = '''
5 | Stealth | 5: sniping penalty -10. 10: moving-fast penalties halved. 15: after attacking from Stealth, the foe is denied Dex against all your attacks that turn. 20: until your next turn. |
4 | Acrobatics | 5: tumble at full speed for only +5 DC; not denied Dex on easy checks. 10: Acrobatics in place of CMD against trips and in place of saves against falling. |
4 | Disable Device | 5: faster disarms at a penalty, down to a swift action. 10: never trigger magic traps you disable if you succeed. |
4 | Use Magic Device | 5: aid another on UMD. 10: a natural 1 is only a -10 penalty for 24 hours. 15: emulate two races or alignments. 20: reroll natural 1s. |
4 | Perception | 5: halved distance penalty. 10: +5 to notice invisible creatures; better distance. |
3 | Bluff | 5-10: failed lies cost less. 15: mind-reading must beat a caster level check. 20: suggestion as a full-round action. |
3 | Intimidate | 5: exceed the demoralize DC by 10 for frightened. 10: panicked or frightened. Pairs with Shatter Defenses. |
3 | Sense Motive | 5: bonus on initiative when you saw a fight coming. 10: read surface thoughts after a minute. |
3 | Escape Artist | 5: faster escapes; a grapple is a move action at -10. 10: escape any entangle as a standard action. |
3 | Climb | 5: keep Dex while climbing. 10+: a climb speed that grows. |
3 | Diplomacy | 5: halve the time. 10+: change attitudes in a round. |
3 | Knowledge | 5: an extra fact per 5 ranks on monster ID. 10: +1 competence against that kind of creature. |
2 | Sleight of Hand | 5: Sleight of Hand helps disarm and steal. 10+: draw hidden weapons faster. |
2 | Disguise | Faster disguises at each step. |
2 | Swim | 5+: a swim speed that grows. |
2 | Fly | Better turns and climbs while flying. |
2 | Linguistics | Read secret messages; better deciphering. |
2 | Spellcraft | Faster item identification. |
2 | Survival | Resist the elements; track the untrackable at 10. |
2 | Heal | Faster recovery when treating deadly wounds. |
2 | Appraise | Identify magic with Appraise; find the most valuable item. |
2 | Perform | Perform helps social skills (5), raises emotion spell DCs (10). |
1 | Craft | Faster crafting; magic items with Craft at 20. |
1 | Handle Animal | Animal bonuses. |
1 | Profession | Better income. |
1 | Ride | Mount bonuses. |
'''
