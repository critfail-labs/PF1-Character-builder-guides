"""Druid tome: spells 0 to 9. Rated spells first at each level, then every other spell on the druid list by name (added by the generator).

Rows came from the Druid Complete Guide v1.1 and were checked against the spell texts; notes the old guide got wrong were rewritten
(snowball, pouncing fury, tar ball, vine strike, ash storm, slowing mud, obsidian flow, blessing of the salamander, Hidden Name 159's ire and others).
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 9th Level', 'The druid list: control first, then buffs, summons and utility', key='spells')
    c.bottom('Prepare control spells and buffs, never summons: any prepared spell converts to a summon nature\'s ally of its level. The core '
             'controller line is [[Entangle]], [[Sleet Storm]], [[Spike Growth]], [[Wall of Stone]] and [[Baleful Polymorph]]; the companion '
             'line is [[Barkskin]], [[Greater Magic Fang|greater magic fang]] and [[Strong Jaw]]. Always carry [[Dispel Magic]] and '
             '[[Freedom of Movement]] once you can.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the druid list at that level appears by '
        'name with a link to its rules. Tags: **ctrl** control, **buff** buff, **comp** companion buff, **sum** summoning, **heal** healing, '
        '**util** utility, **dmg** damage. A spell marked *self* targets only you; cast it on the companion with share spells. The summon '
        'nature\'s ally spells are listed in the builder\'s reference data as "Summon Nature\'s Ally 1 (Summon Nature\'s Ally I)" and so on.', 'small')
    c.spells(0, '''
4 | Guidance | +1 competence on one attack, save or skill check. Cast it before every check that matters. **buff** |
4 | Detect Magic | Find auras and identify items. Prepare it every day. **util** |
3 | Create Water | Water for the party and mounts. **util** |
3 | Stabilize | Save a dying ally at range. **heal** |
''')
    c.spells(1, '''
5 | Entangle | 40-ft. radius at long range, no spell resistance, lasts minutes. The best 1st-level control spell in the game. **ctrl** |
4 | Faerie Fire | Outlines foes and defeats invisibility, blur and displacement; no save. **ctrl** |
4 | Obscuring Mist | Instant concealment around you against archers and gazes. **ctrl** |
4 | Summon Nature's Ally I | Cast spontaneously from any 1st-level slot, so never prepare it. **sum** | db=Summon Nature's Ally 1 (Summon Nature's Ally I)
3 | Cure Light Wounds | You have healing spells; a wand is cheaper between fights. **heal** |
3 | Endure Elements | Ignore heat and cold for a day. **util** |
3 | Feather Step | Ignore difficult terrain, including your own entangle, for 10 minutes a level. **buff** |
3 | Goodberry | A day of food and 1 hp per berry; good between fights at low level. **heal** |
3 | Hydraulic Push | A bull rush at range using caster level plus your casting modifier. Pushes foes off ledges. **ctrl** |
3 | Longstrider | +10 ft. speed for hours (self). **buff** |
3 | Magic Fang | +1 on one natural attack; the low-level companion buff. **comp** |
3 | Mudball | Ranged touch: blinded until it makes a Reflex save at the start of a later turn. **ctrl** |
3 | Produce Flame | A thrown fire touch attack every round for minutes: your early ranged attack. **dmg** |
3 | Snowball | Ranged touch: 1d6 cold per level (max 5d6). Your best early damage. **dmg** |
3 | Speak with Animals | Animals become witnesses and scouts. **util** |
3 | Stone Shield | Cover (+4 AC) against one opponent until your next turn. **buff** |
''')
    c.spells(2, '''
5 | Barkskin | Natural armor enhancement that scales to +5; 10 minutes a level. Cast it on yourself and the companion. **comp** |
4 | Burst of Radiance | Blinds a 10-ft. burst for 1d4 rounds (dazzled on a save) and damages evil creatures. **ctrl** |
4 | Sickening Entanglement | Entangle that also sickens creatures in it (Fortitude negates). **ctrl** |
4 | Stone Call | 2d6 to everyone in the area, then difficult terrain for rounds; no save. **ctrl** |
4 | Resist Energy | Resistance 10 to one energy, rising with level. **buff** |
4 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
4 | Summon Nature's Ally II | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 2 (Summon Nature's Ally II)
4 | Alter Summoned Monster | Swap a summoned creature for another option of the same or lower level (Will negates on an enemy's summon). **sum** |
3 | Lockjaw | The target gains grab with one natural attack for rounds per level: most companions become grapplers. **comp** |
3 | Aggressive Thundercloud | A flying storm cloud that deals electricity to what it touches each round (Reflex negates). **dmg** |
3 | Frost Fall | 2d6 cold in an area and staggered for 1 round on a failed Fortitude save; the area stays cold for rounds. **ctrl** |
3 | Flurry of Snowballs | 4d6 cold in an area (Reflex half). **dmg** |
3 | Flaming Sphere | A rolling fire sphere you move each round. **dmg** |
3 | Binding Earth | Fortitude or the earth drags at the target and damages it when it moves. **ctrl** |
3 | Winter Grasp | Ice on the ground: difficult terrain and Acrobatics DCs up, plus cold. **ctrl** |
3 | Hold Animal | Paralyse an animal (Will negates). **ctrl** |
3 | Fog Cloud | Concealment at medium range; splits the battlefield. **ctrl** |
3 | Gust of Wind | Knocks small fliers down and blows out fog. **ctrl** |
3 | Heat Metal | Burns a foe in metal armor each round. **dmg** |
3 | Chill Metal | The cold version of heat metal. **dmg** |
3 | Steal Breath | 2d6 damage, and the target can't speak or cast verbal spells (Fortitude negates). **ctrl** |
3 | Tar Ball | A thrown ball of burning tar: 1d4 fire + Str, more fire for 1d4 rounds and –2 Dex. **dmg** |
3 | Vine Strike | *Self*: one natural attack or unarmed strike deals +1d6 and entangles (Reflex negates). For a brawler. **buff** |
3 | Pouncing Fury | *Self*: pounce, but only with your claws (one attack per claw). For a clawed wild shape before 6th. **buff** |
3 | Ironskin | *Self*: +4 enhancement to natural armor (+7 at 15th); doesn't stack with barkskin. Dismiss it to negate a crit or sneak attack. **buff** |
3 | Animal Aspect | *Self*: one animal trait (claws, climb, trip bonus and others) for minutes. **buff** |
3 | Bull's Strength | +4 Str for the companion or a brawler. **comp** |
3 | Bear's Endurance | +4 Con. **buff** |
3 | Cat's Grace | +4 Dex. **buff** |
3 | Owl's Wisdom | +4 Wis before your headband. **buff** |
3 | Celestial Companion | The companion gets spell resistance against evil creatures' spells and save bonuses. **comp** |
3 | Gird Ally | Your summons gain a deflection bonus to AC. **sum** |
3 | Carry Companion | Turns a helpful animal into a figurine you carry into towns. **util** |
3 | Spider Climb | Climb walls and ceilings. **util** |
3 | Summon Swarm | A swarm that distracts casters. **sum** |
3 | Wilderness Soldiers | Nearby plants attack foes for you each round (swift or standard action to direct). **dmg** |
''')
    c.spells(3, '''
5 | Sleet Storm | Blocks sight and makes the ground treacherous in a huge area; no spell resistance. Ends fights. **ctrl** |
4 | Ash Storm | Blocks all sight (even darkvision) and makes difficult terrain. A second sleet storm. **ctrl** |
4 | Call Lightning | A 3d6 bolt each round for minutes from one slot. Your backbone damage spell. **dmg** |
4 | Spike Growth | Damages and slows anyone moving through it; hard to spot; lasts hours. **ctrl** |
4 | Greater Magic Fang | +1 per four caster levels on one natural attack, or +1 on all, for hours. The companion's main buff. **comp** |
4 | Dominate Animal | Command an enemy animal for rounds (Will negates). **ctrl** |
4 | Protection from Energy | Absorbs a lot of one energy type. **buff** |
4 | Summon Nature's Ally III | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 3 (Summon Nature's Ally III)
3 | Thorny Entanglement | Entangle whose plants also attack creatures nearby with thorns. **ctrl** |
3 | Burning Entanglement | Entangle that burns: 4d6 to the entangled each turn (Reflex half). **ctrl** |
3 | Animal Aspect, Greater | Two animal aspects, or one stronger one. **buff** |
3 | Anthropomorphic Animal | The companion becomes a humanoid hybrid with hands; it keeps only its bite. **comp** |
3 | Aqueous Orb | A rolling water sphere that engulfs foes. **ctrl** |
3 | Bite the Hand | An enemy's summoned creature attacks its summoner (Will negates). **ctrl** |
3 | Cloak of Winds | Ranged attacks against the target take –4. **buff** |
3 | Earth Tremor | Damage and dense rubble in a line, cone or burst. **ctrl** |
3 | Ice Spears | Spears of ice that damage, knock down and block. **ctrl** |
3 | Feather Step, Mass | Ignore difficult terrain for the party; pairs with your own control. **buff** |
3 | Plant Growth | Thick overgrowth slows everything in a huge area. **ctrl** |
3 | Shifting Sand | Difficult terrain that sweeps creatures along (Reflex). **ctrl** |
3 | Spit Venom | Ranged touch: blinded 1 round and black adder venom. **ctrl** |
3 | Rain of Frogs | A poisonous frog swarm (Con damage). **sum** |
3 | Swarm of Fangs | A flying swarm of teeth you move each round. **dmg** |
3 | Neutralize Poison | Ends poison. **heal** |
3 | Daylight | Bright light against light-sensitive foes and darkness. **util** |
3 | Resist Energy, Communal | Resist energy for the party. **buff** |
3 | Stone Shape | Doors, walls and stairs from stone. **util** |
3 | Water Breathing | Water breathing for the party, split duration. **util** |
3 | Wind Wall | Stops arrows and gases. **buff** |
''')
    c.spells(4, '''
5 | Dispel Magic | Strips enemy buffs, ends effects on allies, counters spells. Always prepare one. **util** |
5 | Freedom of Movement | Immune to grapples, paralysis and movement penalties for 10 minutes a level. **buff** |
4 | Strong Jaw | Natural attacks deal damage as if two sizes larger. The best companion damage buff. **comp** |
4 | Slowing Mud | Slowed and blinded (Fortitude negates) for rounds. **ctrl** |
4 | Spike Stones | Spike growth in stone that lasts hours. **ctrl** |
4 | Reincarnate | Brings a dead ally back in a new body. **heal** |
4 | Summon Nature's Ally IV | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 4 (Summon Nature's Ally IV)
3 | Obsidian Flow | Fire damage and entangled in the area (Reflex half and not entangled). **ctrl** |
3 | Aggressive Thundercloud, Greater | A 6d6 storm cloud; the first creature hit may be stunned. **dmg** |
3 | Atavism | A summoned or companion animal gains the advanced template. **sum** |
3 | Ball Lightning | Two or more lightning globes you move each round. **dmg** |
3 | Cape of Wasps | *Self*: a wasp swarm in your space protects you. **buff** |
3 | Earth Glide | The target moves through stone and earth. **util** |
3 | Explosion of Rot | 1d6 per level and staggered, even against constructs and undead. **dmg** |
3 | Flame Strike | A column of fire and divine damage (Reflex half). **dmg** |
3 | Geyser | Boiling water that knocks over and scalds. **ctrl** |
3 | Ice Storm | 5d6 with no save, then hail hampers movement and Perception. **dmg** |
3 | Air Walk | Walk on air for 10 minutes a level: flight for the companion or a brawler. **buff** |
3 | Life Bubble | Breathe anywhere and ignore harsh environments. **util** |
3 | Protection from Energy, Communal | Protection from energy split among the party. **buff** |
3 | River of Wind | A line of wind that damages and pushes. **ctrl** |
3 | Scrying | See and hear a distant creature. **util** |
3 | Thirsting Entanglement | Entangle that deals Con damage to those caught. **ctrl** |
3 | Thorn Body | *Self*: spines damage creatures that hit you. **buff** |
3 | Volcanic Storm | Bludgeoning and fire in an area, then heavy ash. **dmg** |
''')
    c.spells(5, '''
5 | Baleful Polymorph | Fortitude or become a small animal, permanently. A save-or-lose that ends fights. **ctrl** |
5 | Stoneskin | DR 10/adamantine until it absorbs 10 points per level (max 150). Huge for you or the companion. **buff** |
4 | Animal Growth | The companion or your summoned animals grow one size. **comp** |
4 | Call Lightning Storm | Call lightning with bigger bolts. **dmg** |
4 | Wall of Thorns | A wall of thorns that blocks and damages. **ctrl** |
4 | Summon Nature's Ally V | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 5 (Summon Nature's Ally V)
3 | Blessing of the Salamander | Fast healing 5, fire resistance 20 and +2 CMD for rounds. **heal** |
3 | Hungry Earth | The ground grapples every creature in the area each round. **ctrl** |
3 | Sawtooth Terrain | Blades erupt from the ground: damage and hazardous terrain. **ctrl** |
3 | Fickle Winds | A wind wall around chosen allies that stops ranged attacks against them only. **buff** |
3 | Fire Snake | A line of fire you shape around allies. **dmg** |
3 | Insect Plague | Swarms over a big area. **ctrl** |
3 | Release the Hounds | A pack of wolves that fights as a swarm. **sum** |
3 | Air Walk, Communal | Air walk for the party. **buff** |
3 | Awaken | An animal or tree becomes intelligent. **util** |
3 | Death Ward | Protection against death effects and negative energy. **buff** |
3 | Raise Animal Companion | Raise dead for a companion. **heal** |
3 | Transmute Rock to Mud | Turns stone to mud. **ctrl** |
3 | Tree Stride | Teleport through trees. **util** |
3 | Wall of Fire | A wall that burns those passing through. **ctrl** |
''')
    c.spells(6, '''
5 | Wall of Stone | A permanent wall you shape: split fights, build bridges, trap foes. One of the best spells you get. **ctrl** |
4 | Antilife Shell | Keeps living creatures out of a 10-ft. radius. **buff** |
4 | Dispel Magic, Greater | Dispel several effects or an area. **util** |
4 | Transport via Plants | Teleport between plants. **util** |
4 | Summon Nature's Ally VI | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 6 (Summon Nature's Ally VI)
3 | Binding Earth, Mass | Binding earth on several targets. **ctrl** |
3 | Bite the Hand, Mass | Several enemy summons turn on their summoners. **ctrl** |
3 | Eagle Aerie | Giant eagles (one per three levels) carry the party for hours. **util** |
3 | Fire Seeds | Acorn grenades or holly berry bombs. **dmg** |
3 | Flash Flood | A wave that batters, bull rushes and floods the area. **ctrl** |
3 | Hidden Name 159's Ire | Gargantuan vines grapple evil creatures and damage structures (as black tentacles). **ctrl** |
3 | Plague Storm | A cloud that gives diseases (Fortitude negates). **ctrl** |
3 | Roaming Pit | A pit that moves 20 ft. a round. **ctrl** |
3 | Sirocco | Fire damage and knocked prone (Fortitude half and stays up); grounds fliers. **ctrl** |
3 | Stoneskin, Communal | Stoneskin split among the party. **buff** |
3 | Summon Stampede | A herd stampedes along a line. **dmg** |
3 | Tar Pool | Fire damage and entangled in an area. **ctrl** |
3 | Ironwood | Wood as strong as steel: druid-legal armor and shields. **util** |
''')
    c.spells(7, '''
5 | Heal | Full healing and condition removal. **heal** |
4 | Fire Storm | A huge fire area you shape around allies. **dmg** |
4 | True Seeing | See through illusions and invisibility. **util** |
4 | Summon Nature's Ally VII | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 7 (Summon Nature's Ally VII)
3 | Creeping Doom | Moving insect swarms. **sum** |
3 | Legendary Proportions | An ally grows one size with big ability boosts. **buff** |
3 | Rampart | A massive earth wall that blocks a passage. **ctrl** |
3 | Scouring Winds | A moving sandstorm: blocks vision and deals 3d6 a round. **ctrl** |
3 | Scrying, Greater | Longer, faster scrying. **util** |
3 | Sunbeam | Beams of light that blind and burn undead and oozes. **dmg** |
3 | Transmute Metal to Wood | Turns enemy metal gear to wood. **ctrl** |
3 | Vortex | A whirlpool that traps swimmers. **ctrl** |
3 | Wind Walk | Travel as wind. **util** |
''')
    c.spells(8, '''
4 | Reverse Gravity | Foes fall up. **ctrl** |
4 | Sunburst | Blinds a big area; deadly to undead. **ctrl** |
4 | Summon Nature's Ally VIII | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 8 (Summon Nature's Ally VIII)
3 | Euphoric Tranquility | The target won't attack and moves at half speed. **ctrl** |
3 | Stormbolts | Lightning in a burst that stuns. **dmg** |
3 | Animal Shapes | Turn allies into animals. **util** |
3 | Atavism, Mass | Several animals gain the advanced template. **sum** |
3 | Earthquake | Devastating area damage and collapse. **ctrl** |
3 | Finger of Death | Save-or-die for one target. **dmg** |
3 | Frightful Aspect | *Self*: a Large, frightening form with defensive bonuses. **buff** |
3 | Wall of Lava | A wall of lava that damages. **ctrl** |
3 | Whirlwind | A cyclone that picks up foes. **ctrl** |
3 | Word of Recall | Instant teleport home. **util** |
''')
    c.spells(9, '''
5 | Shapechange | Any form you can name, changing as a free action each round. The druid's capstone spell. **buff** |
4 | Foresight | Never surprised, +2 AC and Reflex for hours. **buff** |
4 | Storm of Vengeance | A storm that grows worse each round. **ctrl** |
4 | Summon Nature's Ally IX | Cast spontaneously; never prepare it. **sum** | db=Summon Nature's Ally 9 (Summon Nature's Ally IX)
3 | Clashing Rocks | Two colossal rocks crush one creature (ranged touch). **dmg** |
3 | Elemental Swarm | Many elementals over several rounds. **sum** |
3 | Polar Midnight | Darkness, cold and Dex damage in a big area. **ctrl** |
3 | Regenerate | Restores lost limbs. **heal** |
3 | Summon Elder Worm | A giant purple worm. **sum** |
3 | Summon Froghemoth | A froghemoth. **sum** |
3 | Temporal Regression | Return yourself to an earlier condition and place later. **buff** |
3 | Tsunami | A huge wave. **dmg** |
3 | Winds of Vengeance | *Self*: flight and wind attacks. **buff** |
''')
