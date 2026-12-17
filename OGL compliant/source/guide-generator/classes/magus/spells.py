"""Magus tome: spells 0 to 6th. Rated spells first at each level, then every other spell on the magus list by name (added by the generator).

Each note was written from the spell's text in builder-ref (bq.py get NAME --type spell --text). Spell levels are the magus levels.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'The magus list: touch spells for spellstrike, then defenses, movement and control',
                  key='spells')
    c.bottom('Your bread and butter is a touch spell delivered through spell combat and spellstrike: [[Shocking Grasp]] (intensified from 6th), '
             '[[Frigid Touch]], [[Vampiric Touch]], [[Corrosive Consumption]]. Your defenses are [[Shield]], [[Mirror Image]], [[Blur]] and '
             '[[Displacement]]; your big buffs [[Haste]], [[Fly]] and [[Dimension Door]]. An archer magus wants ranged-attack spells instead: '
             '[[Snowball]], [[Scorching Ray]], [[Hellfire Ray]].')
    c.p('Each level starts with the rated spells, best first; after the table, every other spell on the magus list at that level appears by name with '
        'a link to its rules. A magus casts 1st-level spells from 1st, 2nd from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. '
        'Only spells with a range of touch work with spellstrike (rays too with the close range arcana; any ranged-attack spell for the '
        'eldritch archer and card caster; single-target ranged touch spells for the myrmidarch). Tags: **strike** delivers through spellstrike, '
        '**range** works with ranged spellstrike, **def** defense, **buff** buff, **move** movement, **ctrl** control, **blast** area damage, '
        '**util** utility. *Self* means only you.', 'small')
    c.spells(0, '''
4 | Detect Magic | Find magic items and identify auras. Every adventurer\'s cantrip. **util** |
3 | Prestidigitation | Clean, warm, flavor and small tricks all day. **util** |
3 | Light | Light at will; a dwarf\'s or human\'s torch. **util** |
3 | Ray of Frost | 1d3 cold by ranged touch: an at-will ray for ranged spellstrike (eldritch archer, or close range for a melee magus). **range** |
3 | Acid Splash | 1d3 acid by ranged touch, no spell resistance. The same use as ray of frost. **range** |
3 | Read Magic | Read scrolls and other spellbooks you find. **util** |
2 | Disrupt Undead | 1d6 to an undead by ranged touch. **range** |
2 | Daze | One humanoid of 4 HD or fewer loses its turn (Will negates). Falls off fast. **ctrl** |
2 | Mage Hand | Move a small object 15 ft. a round. **util** |
2 | Arcane Mark | Mark your gear and your spellbook. **util** |
1 | Flare | Dazzle one creature (Fortitude negates). **ctrl** |
1 | Open/Close | Open a door or chest from a distance. **util** |
''')
    c.spells(1, '''
5 | Shocking Grasp | 1d6 electricity per level (max 5d6, 10d6 intensified), and +3 to hit a foe in metal armor or holding a metal weapon (the official FAQ says the bonus applies through spellstrike). The magus spell. **strike** |
5 | Shield | +4 shield AC for a minute a level, and immune to magic missile. You can\'t carry a shield; this is your shield. *Self*. **def** |
4 | Frostbite | 1d6 + 1 per level nonlethal cold and fatigue, with one touch per level: keep delivering it through every hit for rounds. **strike** |
4 | Corrosive Touch | 1d4 acid per level (max 5d4, 10d4 intensified). For foes immune to electricity. **strike** |
4 | Grease | A slippery area: Reflex or fall, and Acrobatics to move. Early control, no spell resistance. **ctrl** |
4 | Enlarge Person | Large size: reach 10 ft. and +2 Str for a minute a level. For a Strength magus. **buff** |
4 | Snowball | 1d6 cold per level (max 5d6) by ranged touch: the eldritch archer\'s and myrmidarch\'s shocking grasp. **range** |
3 | Chill Touch | 1d6 negative energy and Str damage, one touch per level. A multi-touch spell, like frostbite. **strike** |
3 | True Strike | +20 on your next attack. A sure hit for a big spellstrike, but it costs the round. *Self*. **buff** |
3 | Vanish | Invisibility for up to 5 rounds. Escape, or close in on a caster. **def** |
3 | Expeditious Retreat | +30 ft. speed for a minute a level. *Self*. **move** |
3 | Long Arm | +5 ft. reach for a minute a level. Threaten more squares with spell combat. *Self*. **buff** |
3 | Blurred Movement | Blur (20% miss chance) while you move 10 ft. or more on your turn. *Self*. **def** |
3 | Mirror Strike | Your next melee attack is compared to two foes\' AC and hits both if it beats them. *Self*. **buff** |
3 | Warding Weapon | Your weapon parries for you: casting in melee doesn\'t provoke for a round a level. *Self*. **def** |
3 | Color Spray | Unconscious, blinded or stunned in a cone by Hit Dice. Wins fights at 1st and 2nd level. **ctrl** |
3 | Magic Missile | Unerring force damage. A ranged option when you can\'t reach. **blast** |
3 | Blade Lash | Trip a foe up to 20 ft. away with +10 on the roll. **ctrl** |
2 | Burning Hands | 1d4 fire per level in a 15-ft. cone. Low-level area damage. **blast** |
2 | Feather Fall | An immediate action to stop a fall. **util** |
2 | Unerring Weapon | +2 or more to confirm critical hits. For a crit-fisher. **buff** |
2 | Ray of Enfeeblement | Str penalty by ranged touch (Fortitude half). **range** |
2 | Touch of Combustion | 1d6 fire and the target may catch fire. **strike** |
2 | Line in the Sand | Extra attacks of opportunity (your Int modifier) against foes in the area. **ctrl** |
2 | Infernal Healing | Fast healing 1 for a minute. Cheap healing between fights. **util** |
2 | Obscuring Mist | Concealment fog around you. **def** |
''')
    c.spells(2, '''
5 | Frigid Touch | 4d6 cold and staggered for a round (a minute on a crit). Staggered foes can\'t full attack. **strike** |
5 | Mirror Image | 1d4 + 1 per three levels images that absorb attacks. Your best defense for six levels. *Self*. **def** |
4 | Blur | 20% miss chance for a minute a level. **def** |
4 | Glitterdust | Blinds (Will negates) and outlines invisible foes, no spell resistance. **ctrl** |
4 | Scorching Ray | 4d6 fire per ray, a second ray at 7th. A close range or eldritch archer staple. **range** |
4 | Bull\'s Strength | +4 Str. Cheaper as a potion or belt, but useful early. **buff** |
4 | Cat\'s Grace | +4 Dex for a Dex magus. **buff** |
3 | Web | Entangling webs; Reflex or stuck. **ctrl** |
3 | Invisibility | Scout or get the first strike. **def** |
3 | Elemental Touch | Your touch or one natural or unarmed attack deals +1d6 energy damage with a rider for a round a level. Personal, not a touch spell, so it doesn\'t spellstrike; works for a natural-attack magus. *Self*. **buff** |
3 | Defensive Shock | Creatures that hit you take electricity damage. *Self*. **def** |
3 | Bladed Dash | Move 30 ft. without provoking and attack one creature along the line. **move** |
3 | Force Sword | A +1 longsword of force (better at 8th and 13th) for a minute a level. A free magic weapon at low levels. **buff** |
3 | Alter Self | Small or Medium humanoid forms with darkvision, scent or a swim speed. **util** |
3 | Spider Climb | Climb speed 20 ft.; needs free hands. **move** |
3 | Levitate | Up and down, but not sideways. **move** |
3 | Acid Arrow | Acid damage over several rounds by ranged touch, long range. **range** |
3 | Ablative Barrier | +2 armor AC and the first 5 points of each hit become nonlethal, for an hour a level. **def** |
3 | Effortless Armor | Your armor doesn\'t slow you, and less armor check penalty. For medium or heavy armor. *Self*. **buff** |
2 | Bear\'s Endurance | +4 Con. **buff** |
2 | Brow Gasher | A slashing weapon\'s next hit can blind the target with blood. **buff** |
2 | Twisted Space | One creature\'s melee attacks go to a nearby creature it threatens. **ctrl** |
2 | Molten Orb | Fire splash weapon that keeps burning. **blast** |
2 | Flaming Sphere | A rolling ball of fire you steer. **blast** |
2 | Shatter | Breaks objects or hurts crystalline creatures. **util** |
2 | Pouncing Fury | A full claw attack after a charge, for a natural-weapon magus. *Self*. **buff** |
''')
    c.spells(3, '''
5 | Haste | An extra attack (spell combat counts as a full attack, official FAQ), +1 to hit and AC, +30 ft. speed, for the whole party. **buff** |
5 | Displacement | 50% miss chance for a round a level. **def** |
4 | Vampiric Touch | 1d6 per two levels (max 10d6) and the damage as temporary hit points. Damage and defense in one spellstrike. **strike** |
4 | Fly | Fly 60 ft. (40 in medium armor) for a minute a level. **move** |
4 | Force Punch | 1d4 force per level (max 10d4) and pushes the target back (Fortitude partial). Force damage ignores most resistances. **strike** |
4 | Slow | Up to one target per level are staggered (Will negates). **ctrl** |
4 | Keen Edge | Doubles a weapon\'s threat range for 10 minutes a level, freeing your pool from keen. Doesn\'t stack with keen. **buff** |
3 | Fireball | 1d6 fire per level in a 20-ft. burst. **blast** |
3 | Lightning Bolt | 1d6 electricity per level in a line. **blast** |
3 | Dispel Magic | Ends a spell on a foe or ally, or counters one. **util** |
3 | Stinking Cloud | Nauseated creatures (Fortitude negates) for a round a level. **ctrl** |
3 | Phase Step | Dimension door within line of sight at close range. **move** |
3 | Locate Weakness | Roll critical damage dice twice and take the higher. For a crit-fisher. *Self*. **buff** |
3 | Ray of Exhaustion | Exhausted (fatigued on a save) by ranged touch. **range** |
3 | Blink | 50% miss chance for most attacks against you, but you also miss sometimes. *Self*. **def** |
3 | Monstrous Physique I | Monstrous humanoid forms with claws, climb or darkvision. **util** |
3 | Beast Shape I | Small or Medium animal forms. **util** |
3 | Magic Weapon, Greater | +1 per four levels for an hour a level. Frees pool points for properties. **buff** |
3 | Sleet Storm | Blocks sight and slows movement in a big area. **ctrl** |
3 | Burst of Speed | +20 ft. this turn without provoking for moving. *Self*. **move** |
2 | Elemental Aura | Damages creatures adjacent to you each round. *Self*. **blast** |
2 | Sickening Strikes | Creatures you hit must save or be sickened. *Self*. **buff** |
2 | Wind Wall | Blocks arrows and gases. **def** |
2 | Arcane Sight | See magic auras and which creatures cast spells. *Self*. **util** |
''')
    c.spells(4, '''
5 | Dimension Door | Teleport up to long range. Escape, reach a caster, or start the Dimensional Agility chain. **move** |
4 | Invisibility, Greater | Invisible even while you attack: foes lose their Dex bonus to AC against you. **def** |
4 | Black Tentacles | Grapples everything in a 20-ft. radius, no spell resistance. **ctrl** |
4 | Stoneskin | DR 10/adamantine. Pricey component. **def** |
4 | Fire Shield | Creatures that hit you in melee take fire or cold damage, and you resist the other. *Self*. **def** |
3 | Wall of Fire | A burning wall. **ctrl** |
3 | Solid Fog | Slows and blinds in an area. **ctrl** |
3 | Ice Storm | 3d6 bludgeoning and 2d6 cold, and the area hampers movement. **blast** |
3 | Dragon\'s Breath | 1d6 per level (max 12d6) in a cone or line. **blast** |
3 | Forceful Strike | Cast with a weapon hit: extra force damage and a bull rush. **strike** |
3 | Monstrous Physique II | Large monstrous humanoids: reach and Str. **buff** |
3 | Beast Shape II | Large animals: reach, pounce and more. **buff** |
3 | Elemental Body I | Small elemental forms with immunities. **buff** |
3 | Controlled Fireball | Fireball that skips squares (your Int bonus) and starts anywhere you see. **blast** |
3 | Phantasmal Killer | Kills on two failed saves. **ctrl** |
3 | Shout | 5d6 sonic and deafened in a cone. **blast** |
2 | Wall of Ice | A wall that blocks movement. **ctrl** |
2 | Ball Lightning | Globes of lightning you steer. **blast** |
2 | Wreath of Blades | Spinning blades damage foes who start next to you. *Self*. **def** |
2 | Enlarge Person, Mass | Enlarge the whole party. **buff** |
2 | Flash Forward | A charge attack, then back where you were. *Self*. **move** |
2 | Ethereal Fists | Your hands and touch spells hit ethereal foes. *Self*. **util** |
''')
    c.spells(5, '''
5 | Corrosive Consumption | Acid over three rounds, up to 15d6 on the last. A big spellstrike spell. **strike** |
4 | Teleport | Long-distance travel for the party. **move** |
4 | Wall of Force | An unbreakable wall. Split the fight in half. **ctrl** |
4 | Overland Flight | Fly for an hour a level. *Self*. **move** |
4 | Cone of Cold | 1d6 cold per level (max 15d6) in a cone. **blast** |
3 | Interposing Hand | A Large hand that blocks one foe. **def** |
3 | Baleful Polymorph | Turns a foe into a small animal (Fortitude negates). **ctrl** |
3 | Telekinesis | Combat maneuvers or a violent thrust at long range. **ctrl** |
3 | Cloudkill | Poison fog that kills weak foes and hurts the rest. **blast** |
3 | Acidic Spray | 1d6 acid per level in a cone, burning on. **blast** |
3 | Elemental Body II | Medium elemental forms. **buff** |
3 | Beast Shape III | Huge animals and small magical beasts. **buff** |
3 | Ether Step | Step into the Ethereal Plane to dodge an attack or spell after it targets you. *Self*. **def** |
3 | Bladed Dash, Greater | Move 30 ft. and attack every creature you pass. **move** |
2 | Wall of Stone | A permanent wall. **ctrl** |
2 | Fire Snake | Fire in a line you shape square by square. **blast** |
2 | Dimensional Blade | Your weapon resolves as touch attacks for a round. *Self*. **buff** |
2 | Cosmic Ray | 1d6 per level by ranged touch, and more over time. **range** |
''')
    c.spells(6, '''
5 | Disintegrate | 2d6 per level by ranged touch (Fortitude partial). A close range or archer finisher. **range** |
4 | Hellfire Ray | Rays of 1d6 per level (max 15d6), half unholy. **range** |
4 | Chain Lightning | 1d6 per level on one target and arcs to others. **blast** |
4 | Dispel Magic, Greater | Ends several spells or hits several targets. **util** |
4 | True Seeing | See through invisibility, illusions and darkness. **util** |
3 | Walk through Space | Teleport 30 ft. as a move action each round. *Self*. **move** |
3 | Mislead | Greater invisibility and an illusory double. **def** |
3 | Contagious Flame | Three or more fire rays that keep burning. **range** |
3 | Acid Fog | Solid fog that burns. **ctrl** |
3 | Forceful Hand | A Large hand that bull rushes a foe. **ctrl** |
3 | Freezing Sphere | 1d6 cold per level in a 40-ft. burst. **blast** |
3 | Flesh to Stone | Turns a foe to stone (Fortitude negates). **ctrl** |
3 | Form of the Dragon I | A Medium dragon: Str, natural armor, flight and a breath weapon. **buff** |
3 | Umbral Strike | 1d6 per level by ranged touch, ignoring concealment. **range** |
3 | Decapitate | Cast in response to a slashing crit: +4d6, a bigger multiplier, and maybe a beheading. **strike** |
2 | Elemental Body III | Large elemental forms. **buff** |
2 | Bull\'s Strength, Mass | +4 Str for the party. **buff** |
2 | Cat\'s Grace, Mass | +4 Dex for the party. **buff** |
1 | Transformation | Full BAB and physical boosts, but no spellcasting at all, so no spell combat. Not for you. *Self*. **buff** |
''')
