"""Feats every character looks at: initiative, saves, hit points, proficiencies, traits, and the class-resource feats.
Row format: rating | Name | note | keys (see guidegen/dsl.py). @EITR and @LEAD are replaced with Ask Your GM numbers.
"""

EVERYONE = '''
5 | Improved Initiative | +4 on initiative. Acting first decides more fights than any other single number, for every class. | also=Casters, Martial
4 | Toughness | +3 hit points, then +1 per Hit Die past 3rd. Low-HD characters feel it most. | also=Casters
4 | Iron Will | +2 on Will saves. Failed Will saves (charm, dominate, fear, confusion) lose fights. Best on Fort/Ref-save classes. |
3 | Improved Iron Will | Reroll one Will save a day. A second chance against the save that ends adventures. |
3 | Great Fortitude | +2 on Fortitude saves: poison, disease, death effects and many save-or-die spells. Best on poor-Fort classes. |
2 | Improved Great Fortitude | Reroll one Fortitude save a day. |
3 | Lightning Reflexes | +2 on Reflex saves. Reflex failures usually cost hit points, not the fight, so it ranks below the other two. |
2 | Improved Lightning Reflexes | Reroll one Reflex save a day. |
4 | Combat Reflexes | Extra attacks of opportunity equal to your Dex bonus, and AoOs while flat-footed. The gate to the reach and bodyguard trees. | also=Reach, Defense
3 | Dodge | +1 dodge AC. A tax for Mobility, Spring Attack and the elemental and Wind Stance trees more than a pick in its own right. | eitr=3:Now also includes Mobility (+5 against AoOs from moving).
2 | Mobility | +4 dodge AC against attacks of opportunity from moving. Mostly a step toward Spring Attack and Combat Patrol. | eitr=X:Merged into Dodge.
3 | Blind-Fight | Reroll concealment misses in melee and keep your Dex vs invisible attackers. Invisible foes and darkness are common from mid levels. |
3 | Quick Draw | Draw a weapon as a free action. Required for thrown-weapon builds and anyone who swaps weapons mid-fight. It does not speed up drawing potions, scrolls or wands. | also=Thrown
2 | Endurance | +4 on checks against exhaustion, heat and cold, and sleep in armor. Mostly a tax for Diehard. |
2 | Diehard | Stay conscious and acting below 0 hit points. Strong with a healer nearby, dangerous without one. |
2 | Fleet | +5 ft. speed in light or no armor. Stackable, but each copy is a whole feat. |
2 | Alertness | +2 Perception and Sense Motive (+4 at 10 ranks). Ranks and Skill Focus usually do this better. |
4 | Additional Traits | Two more traits from different lists. Traits are strong: a +1 trait save, a class-skill trait, a magic-trait caster level. Great at 1st. | also=Skills, Casters
3 | Fey Foundling | +2 per die of magical healing received and +2 saves against death effects. 1st level only. Strong for frontliners healed by cure spells. |
3 | Eldritch Heritage | A sorcerer bloodline's 1st-level power, using level –2 as sorcerer level. Needs Skill Focus in the bloodline's skill. Pick a bloodline whose 1st-level power your build will use. |
3 | Improved Eldritch Heritage | At 11th, the bloodline's 3rd- or 9th-level power. A few (draconic wings, an arcane school power) are worth the chain. |
2 | Greater Eldritch Heritage | A 15th-level-or-lower bloodline power at 17th. Late, but a few powers are worth it. |
3 | Leadership | A cohort two levels below you and followers. One of the strongest feats in the game where the GM allows it; many tables ban it. | ask=@LEAD
2 | Exotic Weapon Proficiency | Proficiency with one exotic weapon. Worth it only when the weapon is the build (bastard sword one-handed, spiked chain, katana). | eitr=X:Removed. Exotic weapons belong to groups and Weapon Proficiency (group) covers them.
1 | Martial Weapon Proficiency | One martial weapon. A one-level dip in a martial class or a racial weapon trait is usually cheaper. | eitr=X:Removed. Take Weapon Proficiency for a whole weapon group.
2 | Armor Proficiency, Heavy | Heavy armor, needing light and medium first. A 1-level fighter or paladin dip is the cheap way in. | db=Armor Proficiency, Heavy
2 | Arcane Armor Training | Swift action: –10% arcane spell failure this round. Uses your swift action every round; mithral is usually better. |
3 | Steel Soul | Dwarves: +4 against spells and spell-like abilities instead of +2. A cheap big save buff for a dwarf. |
2 | Divine Protection | Once a day add Cha to one save. Weak for a paladin (already adds Cha), fine for a Cha caster. |
3 | Signature Skill | Unchained skill unlock for one skill at 5, 10, 15 and 20 ranks. Intimidate and Acrobatics unlocks are excellent. | also=Skills
2 | Heroic Recovery | Once a day, a new save against a Fort-based condition or affliction. |
2 | Heroic Defiance | Once a day, delay a harmful condition to the end of your next turn. Clutch against stun and paralysis. |
2 | Stalwart | Trade the dodge AC from fighting defensively, total defense or Combat Expertise for DR/—. For defenders who plan to fight defensively anyway. |
2 | Defensive Combat Training | Use Hit Dice instead of BAB for CMD. Helps casters and anyone with low BAB against grapples. |
3 | Fortified Armor Training | Turn a critical hit into a normal hit by breaking your armor or shield. A cheap emergency button for heavy hitters' targets. |
3 | Combat Stamina | Unchained stamina: spend points for +1 per point to hit, and combat tricks for your other combat feats. Only if your table uses stamina. | ask=@STAMINA
2 | Ironhide | +1 natural armor for dwarves, half-orcs and orcs. It stacks with an amulet of natural armor (an enhancement bonus) but not with other natural armor bonuses. |
'''

EXTRA = '''
4 | Extra Rage Power | One more rage power. Rage powers carry the barbarian; almost always a good pick. | also=Barbarian
4 | Extra Rogue Talent | One more rogue talent. A strong pick for a rogue who has run out of class talents. | also=Rogue
4 | Extra Revelation | One more oracle revelation. | also=Oracle
4 | Extra Hex | One more witch hex (not a major or grand hex). Slumber, misfortune and evil eye are worth a feat. | also=Witch
4 | Extra Arcana | One more magus arcana. | also=Magus
4 | Extra Mercy | One more paladin mercy. | also=Paladin
3 | Extra Lay On Hands | Two more uses of lay on hands a day. | also=Paladin
3 | Extra Channel | Two more uses of channel energy a day. | also=Cleric
3 | Extra Ki | Two more ki points. Stackable. |
3 | Extra Rage | Six more rounds of rage a day. |
3 | Extra Performance | Six more rounds of bardic performance a day. Helpful at low levels only. |
3 | Extra Grit | Two more grit points. |
3 | Extra Panache | Two more panache points. |
3 | Extra Discovery | One more alchemist discovery. |
3 | Extra Investigator Talent | One more investigator talent. |
3 | Extra Bombs | Two more bombs a day. |
3 | Extra Inspiration | Three more inspiration points. |
3 | Extra Arcane Pool | Two more points in the arcane pool. |
3 | Extra Reservoir | Three more points in an arcanist's arcane reservoir. Stackable. |
'''
