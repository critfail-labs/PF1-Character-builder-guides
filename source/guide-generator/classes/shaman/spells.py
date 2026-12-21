"""Shaman tome: spells 0 to 9. Rated spells first at each level, then every other spell on the shaman list by name (spell_list='shaman').

Every rated name was checked against the shaman list at that level in builder-ref. The shaman list puts several cleric staples at a different
level (heal at 7th, raise dead and slay living at 6th, resurrection at 8th), and lacks others (prayer, shield of faith, divine favor, flame strike
comes at 5th). Spirit magic spells that are not on the list are rated with their spirit in the Spirits chapter.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 9th Level', 'The whole shaman list: what to prepare, and what spirit magic covers for you', key='spells')
    c.bottom('The shaman list mixes the druid\'s nature and summoning spells with the witch\'s curses and the cleric\'s healing, and leaves out '
             'prayer, shield of faith and divine favor. The core of most days: [[Bless]] and [[Entangle]], [[Hold Person]] and [[Aid]], [[Fly]] and '
             '[[Dispel Magic]], [[Solid Fog]] and [[Restoration]], [[Breath of Life]], [[Planar Ally]], [[Heal]], [[Discern Location]] and '
             '[[Foresight]]. Let spirit magic carry the spells you only need now and then.')
    c.callout('tip', 'How to prepare',
              'Prepare buffs and control; let spirit magic hold the emergency spell of each level (Life: restoration and breath of life; Slums: hold '
              'person and confusion; Heavens: patterns). The human, half-elf, half-orc and vanara favored class bonus adds one cleric spell a level '
              'to your list: [[Prayer]], [[Shield of Faith]], [[Divine Favor]] and [[Righteous Might]] are the first picks.')
    c.p('Each level starts with the rated spells, best first, then every other spell on the shaman list by name. A spell named here is castable at '
        'shaman level 2N – 1 (2nd-level spells at 3rd). Tags: **buff** self or ally buff, **party** party buff, **heal** healing and condition '
        'removal, **ctrl** control or debuff, **dmg** damage, **util** utility, **sum** summoning.', 'small')
    c.spells(0, '''
4 | Guidance | +1 competence on one attack, save or check. |
4 | Detect Magic | Find auras and identify items. **util** |
3 | Stabilize | Save a dying ally from range. **heal** |
3 | Create Water | Water in the wilderness. **util** |
3 | Light | A light without a torch. **util** |
2 | Virtue | 1 temporary hit point. |
2 | Daze | One round lost for a foe of 4 HD or fewer. **ctrl** |
2 | Resistance | +1 on saves for a minute. |
2 | Read Magic | Read unknown scrolls. **util** |
''')
    c.spells(1, '''
5 | Bless | +1 morale on attacks and saves against fear for the party, for minutes. **party** |
4 | Entangle | Entangle everything in a 40-ft. spread at long range (Reflex partial). The best 1st-level control. **ctrl** |
4 | Sleep | Put 4 HD of foes to sleep (Will). Wins fights at 1st and 2nd. **ctrl** |
4 | Protection from Evil | +2 AC and saves against evil, and blocks mind control. **buff** |
4 | Hex Vulnerability | A target can be hit again by your once-a-day hexes. A second slumber or misfortune on the boss. **ctrl** |
3 | Charm Person | A humanoid friend for hours (Will). **ctrl** |
3 | Cure Light Wounds | Healing. A wand is cheaper unless you have Enhanced Cures. **heal** |
3 | Obscuring Mist | Concealment to escape or block archers. **util** |
3 | Summon Nature's Ally I | A flanker or distraction. **sum** | db=Summon Nature's Ally 1 (Summon Nature's Ally I)
3 | Barbed Chains | A chain that attacks or trips using your BAB plus Wis. **ctrl** |
3 | Remove Fear | Suppress fear and +4 against it. **party** |
2 | Endure Elements | Weather protection. **util** |
2 | Burning Hands | A small fire cone. **dmg** |
2 | Doom | Shaken (Will). **ctrl** |
2 | Bane | –1 on foes' attacks. **ctrl** |
''')
    c.spells(2, '''
5 | Hold Person | Paralysis on a failed Will save. **ctrl** |
4 | Aid | +1 morale on attacks, temporary hit points. **party** |
4 | Barkskin | +2 natural armor (rising), minutes per level. **buff** |
4 | Resist Energy | Energy resistance 10, then 20 and 30. **buff** |
4 | Spiritual Weapon | A force weapon that attacks at your BAB plus Wis. **dmg** |
3 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
3 | Remove Paralysis | Ends paralysis and slow. **heal** |
3 | Delay Poison | Stops poison for hours. **heal** |
3 | Bull's Strength | +4 Str. **buff** |
3 | Owl's Wisdom | +4 Wis: higher spell DCs (no extra bonus spells). **buff** |
3 | Fog Cloud | Total concealment and cover at medium range. **ctrl** |
3 | Summon Nature's Ally II | Small elementals and wolves. **sum** | db=Summon Nature's Ally 2 (Summon Nature's Ally II)
3 | Alter Self | A small form: darkvision, swim or climb. **buff** |
3 | Augury | Weal or woe for a plan. **util** |
2 | Cure Moderate Wounds | Healing. **heal** |
2 | Levitate | Up and down movement. **util** |
''')
    c.spells(3, '''
5 | Fly | Flight for a minute per level. **buff** |
4 | Dispel Magic | Essential utility. **util** |
4 | Stinking Cloud | Nauseated foes in a 20-ft. spread (Fort). **ctrl** |
4 | Magic Vestment | +1 armor enhancement per 4 levels for hours. **buff** |
4 | Protection from Energy | Absorbs energy damage. **buff** |
3 | Bestow Curse | A strong debuff on a touch; your spirit animal delivers it. **ctrl** |
3 | Deep Slumber | Sleep for 10 HD. **ctrl** |
3 | Call Lightning | Repeated bolts for minutes. **dmg** |
3 | Remove Curse | Ends a curse. **heal** |
3 | Remove Disease | Ends a disease. **heal** |
3 | Remove Blindness/Deafness | Ends blindness or deafness. **heal** |
3 | Speak with Dead | Questions for a corpse. **util** |
3 | Water Breathing | The party breathes water. **util** |
3 | Summon Nature's Ally III | Several smaller summons. **sum** | db=Summon Nature's Ally 3 (Summon Nature's Ally III)
3 | Animate Dead | Undead minions. Evil. **sum** |
2 | Cure Serious Wounds | Healing. **heal** |
''')
    c.spells(4, '''
5 | Solid Fog | Slows and blinds a whole area. **ctrl** |
4 | Restoration | Ends negative levels and ability drain. **heal** |
4 | Divine Power | Luck bonus on attack and damage, temporary hit points, an extra attack. The battle shaman's buff. **buff** |
4 | Neutralize Poison | Ends poison. **heal** |
4 | Slowing Mud | Slow and blind several targets until they clean off. **ctrl** |
4 | Scrying | Spy from afar. **util** |
3 | Fear | Panic in a cone (Will). **ctrl** |
3 | Ice Storm | Damage and a slowing storm. **dmg** |
3 | Dismissal | Banish an outsider. **ctrl** |
3 | Spike Stones | Damaging, slowing terrain. **ctrl** |
3 | Sending | Long-range message. **util** |
3 | Reincarnate | Bring back the dead in a new body. **heal** |
3 | Summon Nature's Ally IV | Bigger bodies. **sum** | db=Summon Nature's Ally 4 (Summon Nature's Ally IV)
2 | Cure Critical Wounds | Healing. **heal** |
''')
    c.spells(5, '''
5 | Breath of Life | Heals and revives a creature dead for under a round. **heal** |
4 | Break Enchantment | Ends curses and enchantments. **heal** |
4 | Baleful Polymorph | Turn a foe into a small animal (Fort). **ctrl** |
4 | Befuddled Combatant | A foe's DCs drop by 4 and its attacks deal minimum damage. **ctrl** |
4 | True Seeing | See through illusions and invisibility. **buff** |
4 | Stoneskin | DR 10/adamantine. **buff** |
4 | Overland Flight | Flight for hours. **buff** |
3 | Wall of Thorns | A slow wall of damage. **ctrl** |
3 | Wall of Fire | A damaging wall. **dmg** |
3 | Dominate Person | A humanoid servant (Will). **ctrl** |
3 | Insect Plague | Swarms that drive off the weak. **ctrl** |
3 | Cure Light Wounds, Mass | Party healing. **heal** |
3 | Commune with Nature | Scout a wide area. **util** |
3 | Summon Nature's Ally V | Larger elementals and animals. **sum** | db=Summon Nature's Ally 5 (Summon Nature's Ally V)
2 | Flame Strike | Area fire and divine damage. **dmg** |
''')
    c.spells(6, '''
4 | Planar Ally | Call an outsider to serve for a price. **sum** |
4 | Dispel Magic, Greater | Better dispel. **util** |
4 | Wall of Stone | A permanent wall to split a fight. **ctrl** |
4 | Raise Dead | Bring back a fallen ally. **heal** |
4 | Find the Path | Know the way to any place. **util** |
3 | Antilife Shell | Keep living creatures away. **ctrl** |
3 | Bull's Strength, Mass | +4 Str for the party. **party** |
3 | Owl's Wisdom, Mass | +4 Wis for the party. **party** |
3 | Flesh to Stone | Petrify one foe (Fort). **ctrl** |
3 | Slay Living | A death touch (Fort for damage). **dmg** |
3 | Cone of Cold | A big cold cone. **dmg** |
3 | Summon Nature's Ally VI | Strong animals and elementals. **sum** | db=Summon Nature's Ally 6 (Summon Nature's Ally VI)
3 | Create Undead | Ghouls and shadows. Evil. **sum** |
2 | Cure Moderate Wounds, Mass | Party healing. **heal** |
''')
    c.spells(7, '''
5 | Heal | Heals 10 per level and ends most conditions. **heal** |
4 | Restoration, Greater | Ends nearly every condition. **heal** |
4 | Plane Shift | Travel, or banish a foe (Will). **util** |
4 | Regenerate | Regrow limbs. **heal** |
4 | Scrying, Greater | Better scrying. **util** |
3 | Control Weather | Change the weather. **util** |
3 | Creeping Doom | Swarms that chase foes. **dmg** |
3 | Sunbeam | Blinding beams that burn undead. **dmg** |
3 | Wind Walk | Fast travel. **util** |
3 | Summon Nature's Ally VII | Huge elementals and dire animals. **sum** | db=Summon Nature's Ally 7 (Summon Nature's Ally VII)
2 | Harm | A big negative-energy touch. **dmg** |
2 | Cure Serious Wounds, Mass | Party healing. **heal** |
''')
    c.spells(8, '''
4 | Discern Location | Find any creature or object. **util** |
4 | Irresistible Dance | No save beyond a short dance (Will partial). **ctrl** |
4 | Resurrection | Raise the dead with a small part of the body. **heal** |
4 | Animal Shapes | Turn the party into animals. **buff** |
3 | Horrid Wilting | Big area damage. **dmg** |
3 | Earthquake | Knocks down and buries. **dmg** |
3 | Fire Storm | Shaped fire around allies. **dmg** |
3 | Sunburst | Blinding area damage. **dmg** |
3 | Whirlwind | A cyclone that carries foes. **ctrl** |
3 | Summon Nature's Ally VIII | The strongest bodies. **sum** | db=Summon Nature's Ally 8 (Summon Nature's Ally VIII)
2 | Cure Critical Wounds, Mass | Party healing. **heal** |
''')
    c.spells(9, '''
5 | Foresight | Never surprised, +2 AC and Reflex. **buff** |
4 | Heal, Mass | Heal the party. **heal** |
4 | Shapechange | Any form, changing each round. **buff** |
4 | Etherealness | The party becomes ethereal. **util** |
4 | Elemental Swarm | Many elementals for a long fight. **sum** |
3 | Energy Drain | Negative levels on a foe. **dmg** |
3 | Storm of Vengeance | A storm that worsens each round. **ctrl** |
3 | Wail of the Banshee | A death area. **dmg** |
3 | Summon Nature's Ally IX | The top list. **sum** | db=Summon Nature's Ally 9 (Summon Nature's Ally IX)
3 | Soul Bind | Trap a soul. Evil. **util** |
''')
