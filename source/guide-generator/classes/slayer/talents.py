"""Slayer tome: slayer talents, the rogue talents a slayer may take, and ranger combat styles.

Talent facts come from the talent texts in builder-ref (dump in /tmp/sla/talents.txt). Which talents are advanced: assassinate says so
itself; slayer camouflage, woodland stride and rogue and ninja advanced talents are listed as advanced in the archetype texts (bounty
hunter, cleaner, cutthroat). The Chronicle of Legends talents are not marked either way (Ask Your GM). Rogue talent texts are from the
rogue-talents group (evasion from the ninja tricks); combat style lists are from ranger-combat-styles.
"""


def talents(g, ask):
    c = g.chapter('Slayer Talents', 'Every slayer talent, rated, with the advanced talents from 10th', key='talents')
    c.bottom('Take a [[Ranger Combat Style]] for your fighting style\'s feats, one sneak attack rider ([[Slowing Strike]], or [[Bleeding Attack]] '
             'from the rogue list), and [[Rogue Talent]] for weapon training or a combat trick. From 10th, [[Assassinate]] for a hidden killer or '
             '[[Rogue and Ninja Advanced Talents]] for opportunist. Talents marked * add to sneak attack: only one applies to each attack.')
    c.p(f'A talent at 2nd and every even level; from 10th an advanced talent (Lvl 10) can replace one. You can\'t take a talent twice unless it '
        f'says so. Talents from Chronicle of Legends are not marked as advanced or not in the reference text (Ask Your GM #{ask["advanced"]}). '
        f'Samsaran-only talents are left out of the ratings: see the note below the table.', 'small')
    A = f'ask={ask["advanced"]}'
    E = f'ask={ask["eitr"]}'
    c.rated('talent', f'''
5 | Ranger Combat Style | One combat feat from a ranger combat style\'s first list, with no prerequisites. Again at 6th for the 6th-level list, and at 10th for the 10th-level list. The way a slayer gets Rapid Shot, Improved Feint, Two-Weapon Fighting and their follow-ups early. See [[ch:styles]]. | lvl=2; ask={ask["style"]}
5 | Rogue Talent | One rogue talent from the slayer\'s list (weapon training, combat trick, bleeding attack, surprise attack and others), using slayer level as rogue level. Take it as often as you like. See [[ch:rogue-talents]]. | lvl=2
5 | Assassinate | Advanced. Study a foe for 1 round (standard action); next round, a sneak attack on it while it is denied Dex and doesn\'t know you are an enemy can kill it (Fort DC 10 + 1/2 level + Int). Then it is immune for 24 hours. | lvl=10
4 | Rogue and Ninja Advanced Talents | Advanced. One of opportunist, evasion, hunter\'s surprise, knock-out blow, deadly sneak, stealthy sniper, master of disguise or a feat. Take it again for another. | lvl=10
4 | Slowing Strike | * A sneak attack halves the foe\'s speed for 1d4 rounds (Fort negates). A flying foe loses a step of maneuverability and may fall. Keeps foes in your flank. | lvl=2
4 | Deadly Range | +10 ft. on the range for ranged sneak attacks; take it again and it stacks. An archer takes it two to four times. 4th level. | lvl=4
4 | Marksman\'s Shot | An attack action: one ranged attack on your studied target; if it is a sneak attack, roll double the sneak attack dice. The sniper\'s big shot. | lvl=10; {A}
3 | Studied Ally | Study an ally instead of a foe: your studied target bonus on aid another for its attacks, AC or skills. Counts against your targets. | lvl=2
3 | Swallow Reversal | An attack action: one melee attack on your studied target, rolling twice and taking the better. Once a day per target. | lvl=10; {A}
3 | Unbalancing Trick | [[Improved Trip]] as a bonus feat without prerequisites; from 6th you count as meeting the prerequisites of [[Greater Trip]]. | lvl=2; eitr=3:Improved Trip is folded into Deft Maneuvers. Agree what this talent grants (Deft Maneuvers is the natural swap). ASK YOUR GM.; {E}
3 | Armored Marauder | Heavy armor proficiency, and –1 armor check penalty in heavy armor per 6 levels. | lvl=2; {A}
3 | Armored Swiftness | Full speed in heavy armor, and +1 max Dex in heavy armor per 6 levels. Needs armored marauder. | lvl=2; {A}
3 | Trapfinding | Disable Device as a class skill, trapfinding and trap sense as a rogue of your level. The slayer\'s answer to traps. | lvl=2
3 | Jaguar\'s Grace | No –4 for dealing nonlethal damage with a lethal weapon, and nonlethal sneak attack with it. 4th level. | lvl=4; eitr=2:EitR already removes the –4 penalty (you can\'t confirm critical hits instead), so this only adds nonlethal sneak attack.
3 | Jaguar\'s Pounce | When you deal sneak attack, an immediate-action disarm or trip against the foe as if flat-footed, without provoking. Needs jaguar\'s grace. | lvl=4
3 | Foil Scrutiny | +2 on Bluff and Disguise, and on Will saves against mind-reading. | lvl=2
3 | Poison Use | You never poison yourself when applying poison. The step to focused poison and toxin training. | lvl=2
3 | Slayer Camouflage | Advanced. Stealth in your favored terrains without cover or concealment. Needs terrain mastery. | lvl=10
2 | Jaguar\'s Protection | A sneak attack makes the foe take –2 on attacks against anyone but you for 1 minute. Needs jaguar\'s pounce. | lvl=4
2 | Blood Reader | You know exactly how many hit points your living studied target has left. | lvl=2
2 | Sticks and Stones | [[Catch Off-Guard]] as a bonus feat. | lvl=2; eitr=2:Catch Off-Guard now includes Throw Anything but needs Unarmed Combatant and Dex 13. ASK YOUR GM whether the talent waives them.; {E}
2 | Woodland Stride | Advanced. Move through natural undergrowth at full speed without harm. | lvl=10
2 | Reaping Stalker | A sickle or scythe deals damage as one size larger and threatens one more number. A scythe build only. | lvl=2; {A}
2 | Focused Poison | Give up extra studied targets to raise the DC of poisons on your studied target by 1 each. Needs poison use, 6th level. | lvl=6
2 | Toxin Training | +4 on saves against poisons that damage one ability score; take again for another. Needs poison use, 4th level. | lvl=4
2 | Castling | Soft cover from creatures your size or larger counts as cover (no Stealth from it). | lvl=2
2 | Sunlight Strike | A swift action dazzles an adjacent foe for 1 round in bright light. | lvl=2
2 | Aligned Sneak Attack | Sneak attack lowers alignment-based damage reduction by the number of sneak attack dice until your turn ends. | lvl=2
2 | Sever Alignment | * Trade sneak attack for a Fort save that strips aligned DR, aligned regeneration and alignment spells for rounds. Needs aligned sneak attack. | lvl=2
2 | One of Those Faces | Disguise self as a spell-like ability for 10 minutes a level a day, if you have one of the listed traits. | lvl=2
2 | Scrying Familiarity | Roll twice on saves and Perception against scrying. | lvl=2
2 | Redirect Poison | When a poisoned manufactured weapon misses you, an immediate-action attack redirects the poison to another creature. | lvl=2
1 | Sure Footing | +5 Acrobatics on narrow or uneven ground. | lvl=2
1 | Fortified Position | Your cover bonus on Reflex also applies to Fortitude. | lvl=2
1 | Extra Earthcraft | Two more earthcraft points a day. Only for a class or archetype with earthcraft. | lvl=2
1 | Catfolk Rogue Talent | Catfolk only: one of four catfolk rogue talents (deadly scratch, graceful faller, nimble climber, vicious claws). | lvl=2
''', title='Slayer talents', sort=True)
    c.p('Samsaran slayers may also take eternal opposition, experience across ages, inured to terror, mountainside ambush, mystic veil and '
        'recall training (Martial Arts Handbook). They are race-only and are not rated here.', 'small')


def rogue_talents(g, ask):
    c = g.chapter('Rogue Talents for Slayers', 'The rogue talents and advanced talents a slayer may take, rated for a slayer', key='rogue-talents')
    c.bottom('[[Weapon Training]] (Weapon Focus) and [[Combat Trick]] (a combat feat) are the safe picks. [[Bleeding Attack]] is the best '
             'sneak attack rider for a melee slayer. From 10th, [[Opportunist]] gives a free attack most rounds, and [[Powerful Sneak]] with '
             '[[Deadly Sneak]] raises your average sneak attack damage.')
    c.p(f'Each pick of the Rogue Talent slayer talent gives one of the talents in the first table, using slayer level as rogue level; each pick '
        f'of Rogue and Ninja Advanced Talents gives one of the second table (10th level). You must meet each talent\'s prerequisites. The slayer '
        f'text also opens the rogue talents of Blood of Shadows, which are not rated here. Ask Your GM #{ask["rogue"]} covers feats that name '
        f'the rogue talent class feature.', 'small')
    E = f'ask={ask["eitr"]}'
    c.rated('rtalent', f'''
5 | Weapon Training | [[Weapon Focus]] as a bonus feat. The opener for Dazzling Display and Shatter Defenses. | lvl=2; eitr=4:EitR Weapon Focus covers a whole fighter weapon group.
4 | Combat Trick | A bonus combat feat; you must meet its prerequisites. | lvl=2
4 | Bleeding Attack | * A sneak attack adds 1 bleed a round per sneak attack die, until healed. | lvl=2
4 | Surprise Attack | Foes are flat-footed to you all surprise round, even after they act. | lvl=2
3 | Powerful Sneak | On a full attack, take –2 on all attacks to treat 1s on sneak attack dice as 2s. | lvl=2
3 | Finesse Rogue | [[Weapon Finesse]] as a bonus feat. A fencer\'s first talent. | lvl=2; eitr=X:Weapon Finesse is removed and finesse weapons use Dex to hit anyway, so this talent does nothing.
3 | Unwitting Ally | A swift action and a Bluff check make an enemy count as your ally for flanking until your next turn. | lvl=2
3 | Fast Stealth | Stealth at full speed without penalty. | lvl=2
3 | Camouflage | Once a day, 1 minute of work gives +4 on Stealth in matching terrain for the day. | lvl=2
3 | Sniper\'s Eye | Ranged sneak attacks against foes within 30 ft. with concealment (not total). | lvl=2
3 | Snap Shot | You act at initiative 20 in a surprise round, with an attack action using a ranged weapon. | lvl=2
3 | Slow Reactions | * Foes your sneak attack damages can\'t make attacks of opportunity for 1 round. | lvl=2
3 | Terrain Mastery | A favored terrain as a ranger, which doesn\'t grow. Needed for slayer camouflage. | lvl=2
3 | Trap Spotter | An automatic Perception check to notice any trap within 10 ft. | lvl=2
2 | Hard to Fool | Once a day (more every 5 levels), roll Sense Motive twice. | lvl=2
2 | Demand Attention | Trade sneak attack dice to distract a foe (Will negates) so your allies can sneak past it. | lvl=2
2 | Rogue Crawl | Move at half speed while prone, with a 5-foot step. | lvl=2
2 | Swift Poison | Apply poison as a move action. | lvl=2
2 | Lasting Poison | One dose of poison lasts two hits, at a weaker DC. | lvl=2
2 | Firearm Training | Exotic Weapon Proficiency (firearms). | lvl=2; eitr=2:Exotic Weapon Proficiency is removed. Agree the matching Weapon Proficiency group. ASK YOUR GM.; {E}
2 | Grit | Amateur Gunslinger and one grit feat. Needs firearm training. | lvl=2
''', title='Rogue talents (through the Rogue Talent slayer talent)', sort=True)
    c.rated('rtalent', '''
5 | Opportunist | Once a round, an attack of opportunity on a foe an ally just hit in melee. A free sneak attack most rounds with a flanking partner. | lvl=10
4 | Evasion | No damage on a successful Reflex save against area effects, in light or no armor. Printed as a ninja master trick. | lvl=10
4 | Deadly Sneak | With powerful sneak, 1s and 2s on sneak attack dice count as 3s. Needs powerful sneak. | lvl=10
4 | Hunter\'s Surprise | Once a day, one adjacent foe takes sneak attack on all your attacks until the end of your next turn. | lvl=10
3 | Feat (advanced) | Any feat you qualify for in place of the talent. | lvl=10; db=Feat
3 | Stealthy Sniper | Sniping costs only –10 on Stealth instead of –20. | lvl=10
3 | Knock-Out Blow | Once a day, trade sneak attack damage to knock a foe out for 1d4 rounds (Fort: staggered 1 round instead). | lvl=10
2 | Master of Disguise | Once a day, +10 on one Disguise check. | lvl=10
''', title='Rogue advanced talents (through Rogue and Ninja Advanced Talents, 10th)', sort=True)


def styles(g, ask):
    c = g.chapter('Ranger Combat Styles', 'Which style to open with the combat style talent, and its feats at 2nd, 6th and 10th', key='styles')
    c.bottom('[[Archery]] for a bow slayer (Rapid Shot, then Manyshot), [[Deceptive]] for a fencer (Improved Feint, then Greater Feint, with no '
             'Combat Expertise or Int 13), [[Two-Weapon Combat]] for a two-weapon slayer, [[Thrown Weapon]] for a knife thrower. A two-handed '
             'slayer gains little from a style: take rogue talents instead.')
    c.p(f'Each pick of the talent gives one feat from the lists open to you, ignoring its prerequisites. How many picks and which lists is Ask '
        f'Your GM #{ask["style"]}. Faithful styles need a particular deity and are not rated.', 'small')
    E = f'ask={ask["eitr"]}'
    c.rated('style', f'''
5 | Archery | Far Shot, Point-Blank Shot, Precise Shot, Rapid Shot; at 6th Crossbow Mastery, Improved Precise Shot, Manyshot; at 10th Pinpoint Targeting, Shot on the Run. | eitr=5:EitR\'s ranger errata changes the lists: Far Shot, Point-Blank Shot, Precise Shot, Rapid Reload, Rapid Shot. At 6th Improved Precise Shot, Manyshot, Parting Shot, Point-Blank Master. At 10th Pinpoint Targeting, Shot on the Run.
5 | Deceptive | Disengaging Feint, Improved Feint, Ranged Feint, Two-Weapon Feint; at 6th Greater Feint, Misdirection Tactics; at 10th Disengaging Shot, Passing Trick. | eitr=4:Improved Feint is folded into Deft Maneuvers, which needs only Dex 13. Agree that the style gives Deft Maneuvers and Greater Feint. ASK YOUR GM.; {E}
4 | Two-Weapon Combat | Double Slice, Improved Shield Bash, Quick Draw, Two-Weapon Fighting; at 6th Improved Two-Weapon Fighting, Two-Weapon Defense; at 10th Greater Two-Weapon Fighting, Two-Weapon Rend. | eitr=4:EitR\'s ranger errata: Double Slice, Improved Shield Bash, Quick Draw, Shield Focus, Two-Weapon Fighting. At 6th Greater Two-Weapon Fighting (both extra attacks), Two-Weapon Defense. At 10th Shield Slam, Two-Weapon Rend.
4 | Thrown Weapon | Distance Thrower, Precise Shot, Quick Draw, Two-Weapon Fighting; at 6th Close-Quarters Thrower, False Opening; at 10th Pinpoint Targeting, Shot on the Run. |
3 | Underhanded | Combat Expertise (counting Int as 13), Dodge, Improved Dirty Trick, Improved Steal; at 6th Greater Dirty Trick, Greater Steal; at 10th Quick Dirty Trick, Quick Steal. |
3 | Menacing | Dazzling Display, Enforcer, Gory Finish, Intimidating Prowess; at 6th Martial Dominance, Shatter Defenses; at 10th Dreadful Carnage, Improved Critical. A shortcut to Shatter Defenses. |
3 | Crossbow | Deadly Aim, Focused Shot, Precise Shot, Rapid Reload; at 6th Crossbow Mastery, Improved Precise Shot; at 10th Pinpoint Targeting, Shot on the Run. |
3 | Mounted Combat | Mounted Combat, Mounted Archery, Ride-By Attack, Trick Riding; at 6th Mounted Shield, Spirited Charge; at 10th Mounted Skirmisher, Unseat. |
2 | Two-Handed Weapon | Cleave, Power Attack, Pushing Assault, Shield of Swings; at 6th Furious Focus, Great Cleave; at 10th Dreadful Carnage, Improved Sunder. Most of these you would take anyway. |
2 | Weapon and Shield | Improved Shield Bash, Shield Focus, Shield Slam, Two-Weapon Fighting; at 6th Saving Shield, Shield Master; at 10th Bashing Finish, Greater Shield Focus. |
2 | Natural Weapon | Aspect of the Beast, Improved Natural Attack, Rending Claws, Weapon Focus; at 6th Eldritch Claws, Vital Strike; at 10th Multiattack, Improved Vital Strike. For a race with natural attacks. |
1 | Elemental | Aquadynamic Focus, Scorching Weapons, Stony Step, Wind Stance; at 6th Inner Flame, Lightning Stance; at 10th Blazing Aura, Whirlwind Attack. An elemental theme only. |
1 | Underwater | Aquadynamic Focus, Aquadynamic Shot, Dolphin Style, Shark Style; at 6th Dolphin Dart, Shark Tear; at 10th Dolphin Circle, Shark Leap. Sea campaigns only. |
''', title='Ranger combat styles', sort=True)
