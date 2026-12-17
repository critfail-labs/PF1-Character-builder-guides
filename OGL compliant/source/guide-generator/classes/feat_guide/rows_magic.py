"""Spellcasting, metamagic, summoning, companions, channel and item creation rows. Metamagic slot costs are read from
builder-ref by guide.py (metamagic_cost) and shown under the name, so notes don't repeat them.
"""

CASTING = '''
4 | Spell Focus | +1 save DC for one school. Pick the school of your save-or-lose spells (enchantment, necromancy, conjuration for summoners). | also=Casters
3 | Greater Spell Focus | Another +1 DC for the same school. Worth it for a caster built around one school. |
3 | Spell Penetration | +2 on caster level checks against spell resistance. Take it by 7th to 9th if your spells allow SR. |
3 | Greater Spell Penetration | Another +2 against SR. For blasters and enchanters facing outsiders and dragons. |
3 | Combat Casting | +4 to concentration when casting defensively or while grappled. Strong at low levels, falls off once concentration outscales the DCs. |
3 | Spell Specialization | +2 caster level for one spell, changeable as you level. Strong on a signature blast or buff; you can swap the spell at even levels. |
3 | Hidden Frontier Tattoo | +1 caster level for one school you have Spell Focus in. |
4 | Spell Perfection | One spell: apply one metamagic feat free and double your feat bonuses to it. Spellcraft 15 and three metamagic feats. A capstone pick. |
3 | Eschew Materials | Cast without cheap material components. Less bookkeeping, one fewer thing to lose. Sorcerers get it free. |
3 | Expanded Arcana | One more spell known (two if below your highest level). Spontaneous casters want it. |
3 | Spell Mastery | Wizards: prepare Int-modifier spells without your spellbook. Insurance against losing the book. |
4 | Divine Interference | Divine casters, CL 10: sacrifice a spell to make a foe reroll an attack on an adjacent ally. |
4 | Accursed Hex | A once-a-day hex that a target saves against can be tried once more before the end of your next turn. Witches and shamans should take it. |
5 | Split Hex | Witch 10: one hex hits two targets. |
4 | Split Major Hex | A major hex hits two targets. Caster level 18. |
3 | Improved Counterspell | Counter with any spell of the same school one level higher. Counterspelling is rare in play. |
3 | Preferred Spell | Cast one spell spontaneously from any slot of its level or higher, like a cleric's cures. |
3 | Natural Spell | Cast while wild shaped. Every wild-shaping druid needs it. | eitr=3:Needs only Wis 13 and change shape or wild shape (no druid level).
2 | Ability Focus | +2 DC for one special attack. For monsters, eidolons and companions with a breath weapon or poison. |
'''

METAMAGIC = '''
5 | Quicken Spell | Cast as a swift action, so two spells a turn. The best metamagic feat in the game. |
4 | Extend Spell | Double the duration. Turns 1-minute and 10-minute buffs into whole-dungeon buffs. Cheap at +1. |
4 | Persistent Spell | Foes must save twice. A real boost to save-or-lose spells. |
4 | Dazing Spell | A damaging spell dazes a creature that takes damage for rounds equal to the spell level (save negates). Lock-down on a blast. |
3 | Selective Spell | Exclude a few targets (your casting-stat modifier) from an instantaneous area spell. Needs Spellcraft 10. |
3 | Reach Spell | Touch to close, close to medium, medium to long. Cure spells at range for healers; touch attacks for casters. |
3 | Heighten Spell | Cast a spell as a higher level for higher DC and to beat level-based defenses. Spontaneous casters need Preferred Spell to make it easy. |
3 | Intensified Spell | +5 levels to a damage-dice cap. For blasting spells that hit their cap. |
3 | Empower Spell | +50% to variable numbers. For blasts and cures. |
2 | Maximize Spell | Maximum variable numbers. Empower usually does more per slot level. |
3 | Silent Spell | No verbal component: cast while silenced or gagged. |
3 | Still Spell | No somatic component: cast while grappled or bound, and armor spell failure ignored. |
3 | Toppling Spell | A force spell that hits makes a trip check (caster level + casting stat). Magic missile becomes a trip. |
3 | Rime Spell | A cold spell entangles for spell-level rounds. |
2 | Bouncing Spell | A single-target spell that fails on its target jumps to another. |
3 | Elemental Spell | Change a spell's energy type, or split it half and half. Gets around energy resistance. | eitr=3:EitR reprints it as a feat with the same effect.
2 | Sickening Spell | A damaging spell sickens. |
2 | Thundering Spell | A damaging spell deafens. |
2 | Flaring Spell | A fire, electricity or light spell dazzles. |
2 | Burning Spell | Acid or fire keeps burning next round. |
2 | Concussive Spell | A sonic spell gives –2 to attack and saves. |
2 | Lingering Spell | An instantaneous area spell stays in place a round. |
3 | Ectoplasmic Spell | Full effect on incorporeal and ethereal creatures. Ghosts and shadows. |
2 | Piercing Spell | Treat the target's SR as 5 lower. |
3 | Echoing Spell | Cast the same spell once more later that day. Expensive, but strong on low-level utility. |
2 | Fearsome Spell | A damaging spell shakes the target on a failed save. |
2 | Furious Spell | A damaging spell adds twice its original level to damage. |
2 | Widen Spell | Double the area. Rarely worth three levels. |
1 | Enlarge Spell | Double the range. Reach Spell does it better. |
1 | Merciful Spell | Nonlethal damage. Useful only when you need prisoners. |
2 | Focused Spell | One target of a multi-target spell takes +2 DC. |
2 | Disruptive Spell | Targets must make concentration checks to cast for a round. |
2 | Seeking Spell | Bend a ray or effect around obstacles to reach the target. |
2 | Tenacious Spell | Harder to dispel. |
2 | Logical Spell | Drop the emotion component of an occult spell. |
2 | Intuitive Spell | Drop the thought component of an occult spell. |
2 | Familiar Spell | Your familiar casts a prepared spell later. |
'''

SUMMON = '''
5 | Augment Summoning | Summoned creatures get +4 Str and Con. Needs Spell Focus (conjuration). The summoner's core feat. |
4 | Superior Summoning | One extra creature whenever you summon more than one. |
3 | Summon Good Monster | Good casters add a list of good monsters to summon monster, and those summons gain Diehard. |
3 | Summon Evil Monster | Evil casters add a list of evil monsters to summon monster. |
4 | Boon Companion | Companion or familiar treated as 4 class levels higher (up to your character level). Fixes a dipped or delayed companion. |
3 | Evolved Companion | Give an animal companion a 1-point eidolon evolution (not pounce or reach). |
5 | Extra Evolution | One more evolution point for an eidolon. Summoners want several. |
3 | Improved Familiar | A better familiar (imp, pseudodragon, faerie dragon) from 3rd to 7th level. |
3 | Improved Spell Sharing | Cast a spell of 2+ rounds on yourself and split its duration with your adjacent companion. The companion must have the feat too. |
'''

CHANNEL = '''
4 | Selective Channeling | Exclude Cha-modifier targets from your channel. Lets a healer channel in a melee. |
3 | Quick Channel | Channel as a move action for two uses. Healing burst and a spell in one round. |
3 | Improved Channel | +2 to the channel save DC. For negative energy channelers and Turn/Command Undead. |
3 | Channel Smite | Spend a channel to add its damage to a melee hit. |
3 | Alignment Channel | Channel to hurt or heal outsiders of one alignment. Strong in a planar campaign. |
3 | Command Undead | Control undead with channel. A necromancer's army in a feat. |
2 | Turn Undead | Make undead flee with channel. |
2 | Elemental Channel | Channel to hurt or heal elementals of one type. |
2 | Versatile Channeler | Channel both positive and negative at a –2 level penalty. |
2 | Guided Hand | Attack with Wis instead of Str or Dex with your deity's favored weapon. |
3 | Channeled Shield Wall | Swift action, one channel: +2 deflection AC for you and adjacent shield-bearing allies for minutes per level. |
'''

CRAFT = '''
4 | Craft Wondrous Item | Make belts, cloaks, headbands and more at half price. The most useful crafting feat by far. | ask=@CRAFT
3 | Craft Magic Arms and Armor | Make magic weapons and armor at half price. Strong for any party with a martial. | ask=@CRAFT
3 | Scribe Scroll | Make scrolls at half price. Wizards get it free. | ask=@CRAFT
3 | Brew Potion | Make potions at half price. Cheap healing and buffs in a bottle. | ask=@CRAFT
3 | Craft Wand | Make wands at half price. Wands of cure light wounds keep a party alive. | ask=@CRAFT
3 | Forge Ring | Make rings at half price. Rings of protection and freedom of movement. | ask=@CRAFT
2 | Craft Rod | Make rods, including the metamagic rods. | ask=@CRAFT
2 | Craft Staff | Make staves; a staff recharges with your spell slots. | ask=@CRAFT
2 | Craft Construct | Build golems and other constructs. | ask=@CRAFT
2 | Master Craftsman | +2 to one Craft or Profession, and its ranks count as caster level for Craft Wondrous Item and Craft Magic Arms and Armor. Lets non-casters craft magic. |
2 | Inscribe Magical Tattoo | Make magical tattoos, which use no item slot. |
'''
