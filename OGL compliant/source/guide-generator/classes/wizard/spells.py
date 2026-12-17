"""Wizard tome: spells 0 to 9. Rated spells first at each level, then every other spell on the wizard list by name."""

SM = 'db=Summon Monster {n} (Summon Monster {r})'


def spells(g):
    c = g.chapter('Spells, 0 to 9th Level', 'Every spell on the wizard list: the ones worth a slot rated, the rest listed', key='spells')
    c.bottom('Control spells that skip spell resistance win most fights: [[Grease]], [[Glitterdust]], [[Web]], [[Stinking Cloud]], [[Black Tentacles]], '
             '[[Wall of Force]]. Buffs ([[Haste]], [[Fly]]) and escapes ([[Dimension Door]], [[Teleport]]) come next. Blasting is for evokers and for '
             'finishing fights.')
    c.p('Each level starts with the rated spells, best first. School, save and "no SR" come from the reference data. After the table, every other spell on '
        'the wizard list at that level appears by name with a link to its rules, so nothing is missing: if your campaign needs it, look it up.', 'small')
    c.p('Build Path tags in the notes: **ctrl** controller, **buff** buffer, **sum** summoner, **blast** blaster, **snipe** ray sniper, **shape** shapechanger, '
        '**gish** weapon gish, **necro** necromancer, **ench** enchanter, **ill** illusionist, **craft** crafter.', 'small')

    c.spells(0, '''
4 | Detect Magic | Identify items, find auras and spot invisible casters' gear. You will cast it more than any other spell. | community=Professor Q 4/4
4 | Prestidigitation | Cleans, flavours, warms and colours: the utility cantrip that solves a dozen small problems a day. | community=Professor Q 4/4
3 | Mage Hand | Pull levers and spring traps from 25+ ft. away. | community=Professor Q 4/4
3 | Message | Silent party chatter in combat or on a stealth mission. **snipe** | community=Professor Q 3/4
3 | Light | Light without a torch in hand. | community=Professor Q 3/4
3 | Read Magic | Every wizard can prepare it from memory. Needed to read scrolls and spellbooks you find. | community=Professor Q 3/4
2 | Acid Splash | Ranged touch, no spell resistance. Your only damage when every slot is gone. | community=Professor Q 2/4
2 | Ray of Frost | A ranged touch cold ray every round. Rays count as weapons for ray feats. **snipe** | community=Professor Q 1/4
2 | Mending | Fixes broken gear, including a Spellslinger's battered gun between fights. |
2 | Ghost Sound | Cheap distraction noise. |
2 | Disrupt Undead | Ranged touch against undead only. |
1 | Open/Close | Opens a door or chest from a distance. Mage hand often does the job. |
''')
    c.spells(1, f'''
5 | Grease | No spell resistance, lasts minutes, and either knocks foes prone or makes them drop weapons. Also frees a grappled ally. **ctrl** | community=Professor Q 4/4
4 | Mage Armor | +4 armor AC for hours with no spell failure. Cast it before the dungeon and forget about it. |
4 | Shield | +4 shield AC (stacks with mage armor) and immunity to magic missile for minutes. | community=Professor Q 2/4
4 | Silent Image | Walls, fake allies, fake floors: an illusion limited only by your imagination and your GM. **ill** |
4 | Enlarge Person | Large size and reach for your melee ally for minutes. One of the best early buffs. **buff** |
4 | Summon Monster I | A flanking body or a celestial dog to absorb a hit. Weak alone; the start of the summoner path. **sum** | {SM.format(n=1, r='I')}
3 | Color Spray | Unconscious, blind and stunned at 1st level against low-HD groups. Falls off once foes have 5 HD. | community=Professor Q 4/4
3 | Sleep | Ends many 1st-level fights, but it takes a full round to cast and stops working past 4 HD. | community=Professor Q 4/4
3 | Vanish | A short invisibility at 1st level to escape or reposition. **snipe** | community=Professor Q 3/4
3 | Feather Fall | Immediate action: saves the party from a pit, a cliff or a collapsed bridge. |
3 | Ear-Piercing Scream | Damage and daze on a failed Fort save. Strong at 1st level. |
3 | Protection from Evil | Blocks mental control and gives AC and saves against evil foes. Keep one prepared when you fight charmers. |
3 | Liberating Command | Immediate action: a free Escape Artist check for an ally caught in a grapple or web. | community=Professor Q 2/4
3 | True Strike | +20 on your next attack. Pairs with a big ray or a mage-bullet shot. **snipe** |
3 | Reduce Person | Shrink a foe or make a small, hard-to-see ally. |
3 | Unseen Servant | A tireless helper for chores and trap-poking. |
3 | Identify | +10 on Spellcraft to identify magic items. |
3 | Shocking Grasp | Big touch damage at 1st level. The gish and shapechanger use it in melee. **gish** |
3 | Long Arm | Your reach grows by 5 ft. for touch spells and weapons. **gish** **shape** |
3 | Expeditious Retreat | Speed for running away or getting a charge lane. | community=Professor Q 2/4
2 | Comprehend Languages | Read and understand any language. Scroll it. | community=Professor Q 3/4
2 | Magic Missile | Never misses, but damage stops at 5d4+5. Fine against incorporeal foes and to break concentration. |
2 | Snapdragon Fireworks | A move action each round launches a firework: 1d4 fire and dazzled. Weak, but it leaves your standard action free. | community=Professor Q 1/4
2 | Burning Hands | A short cone of fire. Evokers use it to start; everyone else outgrows it fast. | community=Professor Q 1/4
2 | Ray of Enfeeblement | Strength penalty by ray: blunts one brute. **snipe** |
2 | Disguise Self | Change your look; illusion, not polymorph. Infiltration and the Deception school. |
2 | Obscuring Mist | Cuts sight lines around you. Blocks your own allies too. |
2 | Alarm | Wards a camp overnight. |
2 | Floating Disk | Carries loot and the downed fighter. |
2 | Endure Elements | All-day protection from heat and cold. |
2 | Jump | +10 Acrobatics for jumps, more as you level. |
2 | Cause Fear | Frightens one foe of 5 HD or fewer. |
2 | Charm Person | A friendly NPC for hours. Social, not combat. **ench** |
2 | Hypnotism | Fascinates a few low-HD creatures. **ench** |
2 | Mount | A riding horse for hours. |
2 | Magic Weapon | +1 on a weapon. The gish's early buff. **gish** |
2 | Chill Touch | Touch damage and Str damage. Necromancer's early melee. **necro** |
''')
    c.spells(2, f'''
5 | Glitterdust | Blinds a group and outlines invisible foes, with no spell resistance. The best 2nd-level spell. **ctrl** | community=Professor Q 4/4
5 | Mirror Image | Attackers must pick through images: the best defensive buff below 4th level. |
4 | Web | Area entangle with no spell resistance. Blocks corridors and pins archers. **ctrl** | community=Professor Q 4/4
4 | Invisibility | Scouting, escapes and free surprise rounds. Ends when you attack. **snipe** |
4 | Create Pit | Drops foes into a pit up to 30 ft. deep for rounds, no spell resistance. Climbing out costs them turns. **ctrl** | community=Professor Q 4/4
4 | Summon Monster II | Small elementals and lantern archons: real damage against low-AC foes. **sum** | {SM.format(n=2, r='II')}
3 | False Life | Temporary hit points for an hour per level. Pre-cast every morning. | community=Professor Q 3/4
3 | Blur | 20% miss chance for minutes; good when mirror image is spent. |
3 | Hideous Laughter | Prone and helpless for rounds on one foe. Good single-target lockdown. **ench** | community=Professor Q 3/4
3 | Scorching Ray | The standard ray: 4d6 at 3rd, 8d6 at 7th, 12d6 at 11th. A blaster's staple and the sniper's main gun. **snipe** **blast** | community=Professor Q 2/4
3 | Resist Energy | Blocks dragon breath and fireballs. Communal version covers the whole party. | community=Professor Q 4/4
3 | See Invisibility | Keep one ready against invisible foes. Lasts 10 minutes a level. | community=Professor Q 2/4
3 | Alter Self | Disguise, darkvision, a swim or climb speed, and small ability bonuses. The shapechanger's first form. **shape** | community=Professor Q 2/4
3 | Bull's Strength | +4 Str for the fighter; cast it before the fight. **buff** | community=Professor Q 3/4
3 | Cat's Grace | +4 Dex: the archer's and sniper's buff. **buff** |
3 | Bear's Endurance | +4 Con: hit points and Fortitude. **buff** |
3 | Fox's Cunning | +4 Int for a skill or crafting check. |
3 | Spider Climb | Walk on walls and ceilings: a sniper perch without flight. **snipe** |
3 | Darkvision | See 60 ft. in darkness for hours. |
3 | Knock | Opens locks, bars and stuck doors. |
3 | Glide | No falling damage and a slow forward glide. |
3 | Pyrotechnics | Blinds with fireworks or fills an area with smoke, from an existing fire. |
3 | Command Undead | Takes control of one undead creature. **necro** |
2 | Levitate | Move up and down. Fly does it better a level later. | community=Professor Q 4/4
2 | Acid Arrow | Damage over several rounds. Outclassed by scorching ray. | community=Professor Q 1/4
2 | Shatter | Breaks objects and hurts crystal creatures. |
2 | Flaming Sphere | A rolling ball of fire each round. Weak but lasting. **blast** |
2 | Ghoul Touch | Paralysis by touch. **necro** **gish** |
2 | Touch of Idiocy | Mental ability damage by touch; ruins an enemy caster. |
2 | Minor Image | Silent image with sound. **ill** |
2 | Phantom Trap | Makes a lock look trapped. |
2 | Rope Trick | A hidden extradimensional room for a short rest. |
2 | Whispering Wind | Sends a short message far away. |
2 | Locate Object | Find an item you know. |
2 | Detect Thoughts | Read surface thoughts. |
2 | Protection from Arrows | DR 10/magic against ranged weapons. |
2 | Continual Flame | A permanent light. |
2 | Darkness | Blocks light; works against you as often as for you. |
2 | Elemental Touch | An energy touch for your hands and natural weapons. **shape** |
''')
    c.spells(3, f'''
5 | Haste | An extra attack for every martial ally plus speed and AC. The best party buff in the game. **buff** |
5 | Fly | 60 ft. fly speed for minutes. Solves terrain and lets you stay out of reach. **snipe** |
4 | Slow | The reverse of haste on up to one foe per level: staggered and –1 on attacks and AC. Will negates. **ctrl** | community=Professor Q 4/4
4 | Stinking Cloud | Nauseated foes can only move. Lingers for rounds, and has no spell resistance. **ctrl** | community=Professor Q 3/4
4 | Dispel Magic | Ends foes' buffs and hostile magic. Keep one prepared at all times. | community=Professor Q 3/4
4 | Displacement | 50% miss chance for rounds: the best personal defence at 3rd. | community=Professor Q 1/4
4 | Summon Monster III | Flanking bodies and battlefield distraction. Great with Augment Summoning. **sum** | community=Professor Q 4/4; {SM.format(n=3, r='III')}
4 | Beast Shape I | Small or Medium animal: claws, bites, pounce and senses. The shapechanger's first real form. **shape** |
3 | Fireball | The classic area blast. Evokers love it; everyone else uses it to clear swarms. **blast** | community=Professor Q 2/4
3 | Lightning Bolt | Line instead of burst; same damage as fireball. A line can be fired through a Spellslinger's arcane gun: the sniper's area spell. **snipe** **blast** | community=Professor Q 2/4
3 | Heroism | +2 morale on attacks, saves and skills for 10 minutes a level. **buff** | community=Professor Q 3/4
3 | Tiny Hut | A safe place to rest anywhere. | community=Professor Q 3/4
3 | Sleet Storm | Blocks sight and movement in a huge area, no spell resistance. **ctrl** | community=Professor Q 4/4
3 | Major Image | Silent image with sound, smell and heat. Lasts after concentration ends. **ill** | community=Professor Q 2/4
3 | Arcane Sight | See every magic aura and spellcaster at a glance. | community=Professor Q 2/4
3 | Magic Circle against Evil | Protection from evil for the whole party, and a binding circle. |
3 | Vampiric Touch | Touch damage that becomes your temporary hit points. **gish** **necro** |
3 | Ray of Exhaustion | Exhausted (or fatigued) by ray. Good debuff for the sniper. **snipe** |
3 | Greater Magic Weapon | +1 per four levels on a weapon for hours. The gish and Spellslinger enchant their weapon with it. **gish** **snipe** | db=Magic Weapon, Greater
3 | Keen Edge | Doubles a slashing or piercing weapon's threat range. **gish** |
3 | Water Breathing | The party breathes underwater for hours. |
3 | Clairaudience/Clairvoyance | Scout a room before you enter. |
3 | Tongues | Speak any language. |
3 | Phantom Steed | A fast magical mount for hours. |
3 | Hold Person | Paralyses a humanoid; it saves every round. **ench** |
3 | Suggestion | A reasonable-sounding command the target follows. **ench** |
3 | Deep Slumber | Sleep for up to 10 HD. |
3 | Gentle Repose | Preserves a body for raising. |
3 | Halt Undead | Holds undead in place. **necro** |
3 | Protection from Energy | Absorbs a fixed amount of one energy type. |
3 | Explosive Runes | A trapped page. |
2 | Nondetection | Hides you from divination. |
2 | Secret Page | Hides spellbook text. |
2 | Flame Arrow | Fire damage on the party's arrows. |
''')
    c.spells(4, f'''
5 | Black Tentacles | A huge area grapple with no spell resistance. Ends whole encounters. **ctrl** | community=Professor Q 2/4
5 | Dimension Door | Short-range teleport: escape, flank or get the party past a chasm. |
5 | Greater Invisibility | Invisibility that lasts through attacks and spells. Foes lose their Dex bonus against you. The sniper's defining buff. **snipe** | community=Professor Q 3/4; db=Invisibility, Greater
4 | Resilient Sphere | Traps one foe (or protects one ally) in a force sphere. Splits fights. **ctrl** | community=Professor Q 3/4
4 | Summon Monster IV | Bigger summons with useful spell-like abilities. **sum** | community=Professor Q 4/4; {SM.format(n=4, r='IV')}
4 | Beast Shape II | Large or Tiny animal: size bonus to Str, more natural attacks, pounce and grab. The shapechanger's workhorse. **shape** |
4 | Enlarge Person, Mass | Every martial ally Large at once. **buff** | db=Enlarge Person, Mass
3 | Enervation | 1d4 negative levels on a ray, no save. Weakens enemy casters and big brutes. **snipe** |
3 | Stoneskin | DR 10/adamantine; costs 250 gp of diamond dust each casting. | community=Professor Q 2/4
3 | Solid Fog | Slows and blinds a whole area, no spell resistance. **ctrl** | community=Professor Q 2/4
3 | Wall of Fire | Damage and a barrier. Evocation, so it gets intense spells. **blast** | community=Professor Q 2/4
3 | Phantasmal Killer | Two saves to kill; unreliable, but scary for low-Will foes. | community=Professor Q 1/4
3 | Confusion | Wrecks groups for rounds, but confused foes may attack your allies. **ench** | community=Professor Q 4/4
3 | Fire Shield | Damages anything that hits you and resists fire or cold. **shape** **gish** | community=Professor Q 2/4
3 | Scrying | Look in on a foe before you go. Diviners and scryers live on it. | community=Professor Q 3/4
3 | Monstrous Physique II | Monstrous humanoid forms with flight, poison or extra attacks. Pairs with beast shape for the shapechanger. **shape** |
3 | Elemental Body I | Small elemental: earth for AC, air for flight. **shape** |
3 | Animate Dead | Raise skeletons and zombies that stay. The necromancer's engine (needs onyx). **necro** |
3 | Wall of Ice | A barrier or a hemisphere shelter. **ctrl** |
3 | Arcane Eye | An invisible scout eye. |
3 | Detect Scrying | Know when you are being watched. |
3 | Dimensional Anchor | Ray: stops a foe from teleporting away. |
3 | Remove Curse | Lifts curses. Keep a scroll. |
3 | Charm Monster | A friendly monster for days. **ench** |
3 | Globe of Invulnerability, Lesser | Blocks spells of 3rd level and lower. | db=Globe of Invulnerability, Lesser
2 | Ice Storm | Damage and a hard area; not much better than 3rd-level blasts. **blast** |
2 | Shout | Sonic cone with deafness. **blast** |
2 | Fear | A cone of panic; Will partial. |
2 | Bestow Curse | A permanent curse by touch. **gish** |
2 | Minor Creation | Temporary objects from nothing. |
2 | Secure Shelter | A cottage for the night. |
2 | Illusory Wall | A fake wall to hide behind. **ill** |
2 | Hallucinatory Terrain | Disguise an area for an ambush. **ill** |
2 | Fire Trap | A trapped container. |
''')
    c.spells(5, f'''
5 | Wall of Force | An unbreakable wall that blocks almost everything. Cuts a fight in half. **ctrl** | community=Professor Q 4/4
5 | Teleport | Cross a continent with the party. Changes how a campaign plays. | community=Professor Q 4/4
4 | Overland Flight | Fly for hours: travel and combat flight in one spell. The sniper's all-day perch. **snipe** | community=Professor Q 4/4
4 | Baleful Polymorph | Turns a foe into a squirrel on a failed Fort save. Two saves, but devastating. | community=Professor Q 2/4
4 | Wall of Stone | Permanent wall, bridge or cage; shapes the battlefield. **ctrl** | community=Professor Q 4/4
4 | Summon Monster V | Elementals and outsiders to hold the line. **sum** | community=Professor Q 3/4; {SM.format(n=5, r='V')}
4 | Beast Shape III | Huge animals and magical beasts: flight, pounce and big natural attacks. **shape** |
3 | Feeblemind | Ends an enemy caster (Int and Cha to 1). Arcane casters take –4 on the save. | community=Professor Q 3/4
3 | Cone of Cold | Big cold damage in a cone for blasters. A cone fits through a Spellslinger's gun. **blast** **snipe** | community=Professor Q 2/4
3 | Telekinesis | Combat maneuvers at range, or hurl objects. |
3 | Dominate Person | Take over a humanoid for days. Enchantment's best. **ench** | community=Professor Q 4/4
3 | Hold Monster | Paralyse any creature, but it saves every round. **ench** | community=Professor Q 3/4
3 | Planar Binding, Lesser | Call and bargain with a small outsider. **sum** | db=Planar Binding, Lesser
3 | Elemental Body II | Medium elementals: earth for AC, air for speed and flight. **shape** |
3 | Monstrous Physique III | Large monstrous forms. **shape** |
3 | Interposing Hand | A floating hand blocks one foe. |
3 | Prying Eyes | A swarm of scouting eyes. |
3 | Break Enchantment | Ends charms, curses and petrification. Keep a scroll. |
3 | Dismissal | Sends an outsider home. |
3 | Sending | Talk to anyone, anywhere. |
3 | Passwall | Walk through a wall. |
3 | Mage's Private Sanctum | Blocks scrying on your base. |
3 | Fabricate | Make finished goods from raw materials. **craft** |
2 | Cloudkill | A moving poison cloud; kills low-HD foes. |
2 | Magic Jar | Possess another body. Powerful but risky. |
2 | Waves of Fatigue | Fatigues everything in a cone, no save. |
2 | Mind Fog | –10 on Wisdom checks and Will saves in a fog. **ench** |
2 | Shadow Evocation | Copies an evocation of 4th level or lower. **ill** |
2 | Persistent Image | A long-lasting scripted illusion. **ill** |
2 | Contact Other Plane | Ask distant beings questions. |
2 | Symbol of Pain | A trap rune. |
''')
    c.spells(6, f'''
5 | Contingency | A spell on yourself (up to one-third your caster level) fires automatically when a condition you name happens. | community=Professor Q 4/4
4 | Disintegrate | Huge ranged-touch damage, Fort partial. Also deletes walls of force. **snipe** | community=Professor Q 3/4
4 | Greater Dispel Magic | Dispels several effects at once and works on areas. | db=Dispel Magic, Greater
4 | True Seeing | See through illusions, invisibility and shapeshifting. | community=Professor Q 3/4
4 | Mislead | You turn invisible and leave an illusory double to fight for you. **snipe** **ill** | community=Professor Q 2/4
4 | Summon Monster VI | Strong summons for flanking and soaking hits. **sum** | community=Professor Q 4/4; {SM.format(n=6, r='VI')}
4 | Form of the Dragon I | Become a Large dragon: flight, breath weapon, bite, claws and natural armor. The shapechanger's peak until 8th-level spells. **shape** |
4 | Beast Shape IV | Huge magical beasts and animals with more abilities. **shape** |
3 | Flesh to Stone | Petrifies a foe on a failed Fort save. | community=Professor Q 2/4
3 | Chain Lightning | A blaster's best single spell at this level. **blast** | community=Professor Q 3/4
3 | Acid Fog | Solid fog plus acid damage every round. **ctrl** | community=Professor Q 1/4
3 | Globe of Invulnerability | Blocks spells of 4th level and lower in an area. | community=Professor Q 2/4
3 | Transformation | Melee power for a wizard: +4 Str, Dex and Con, BAB equal to your level, martial proficiency. You cannot cast spells while it lasts. **gish** **shape** |
3 | Planar Binding | Call a Large outsider to serve. **sum** |
3 | Elemental Body III | Large elementals. **shape** |
3 | Create Undead | Ghouls and shadows that serve you. **necro** |
3 | Circle of Death | Kills low-HD creatures in an area. **necro** |
3 | Eyebite | A gaze that sickens, panics or puts foes to sleep. |
3 | Mage's Lucubration | Recall a spent spell of 5th level or lower. |
3 | Permanent Image | A permanent illusion. **ill** |
2 | Mass Bull's Strength | A party buff, but an action you could spend on control. **buff** | db=Bull's Strength, Mass
2 | Mass Cat's Grace | Dex for a party of archers. **buff** | db=Cat's Grace, Mass
2 | Mass Suggestion | Suggestion on a group. **ench** | db=Suggestion, Mass
2 | Antimagic Field | Shuts down magic in an area, including yours. |
2 | Legend Lore | Knowledge about a person, place or item. |
2 | Undeath to Death | Destroys low-HD undead in an area. |
2 | Move Earth | Reshape terrain slowly. |
2 | Repulsion | Keeps creatures away from you. |
2 | Symbol of Fear | A trap rune. |
''')
    c.spells(7, f'''
5 | Simulacrum | A permanent half-strength copy of a creature that obeys you. One of the strongest spells in the game. | community=Professor Q 4/4
4 | Plane Shift | Send a foe to another plane (Will negates) or move the party between planes. | community=Professor Q 3/4
4 | Greater Teleport | Teleport with no chance of error. | db=Teleport, Greater
4 | Forcecage | An inescapable prison for one foe or a group. **ctrl** | community=Professor Q 2/4
4 | Limited Wish | Copies many lower-level spells: your all-purpose answer. | community=Professor Q 3/4
4 | Summon Monster VII | Huge elementals and big outsiders. **sum** | {SM.format(n=7, r='VII')}
4 | Form of the Dragon II | A Huge dragon: bigger breath, more damage, faster flight. **shape** |
3 | Prismatic Spray | Random severe effects on everyone in a cone. | community=Professor Q 3/4
3 | Spell Turning | Bounces targeted spells back at their caster. |
3 | Waves of Exhaustion | Exhausts everything in a cone with no save. | community=Professor Q 4/4
3 | Elemental Body IV | Huge elementals with DR. **shape** |
3 | Giant Form I | Large giant forms with rock throwing and their special attacks. **shape** |
3 | Finger of Death | Single-target death, Fort for damage instead. **necro** |
3 | Control Undead | Command a group of undead. **necro** |
3 | Mage's Sword | A floating force sword attacks for you. |
3 | Project Image | An illusory double that can cast your spells. **ill** |
3 | Ethereal Jaunt | Become ethereal for rounds. |
3 | Phase Door | A private passage through a wall. |
3 | Banishment | Expel several outsiders. |
3 | Instant Summons | Call a prepared item to your hand. |
2 | Delayed Blast Fireball | A fireball you can hold. **blast** |
2 | Insanity | Permanent confusion. **ench** |
2 | Power Word Blind | Blinds a creature with low hit points. |
2 | Hold Person, Mass | Hold person on a group. **ench** | db=Hold Person, Mass
2 | Invisibility, Mass | Invisibility for the whole party. | db=Invisibility, Mass
2 | Mage's Magnificent Mansion | A luxurious extradimensional rest stop. |
''')
    c.spells(8, f'''
5 | Mind Blank | Immunity to mind-affecting effects and divination. Cast it on the party. | community=Professor Q 4/4
4 | Maze | Removes one foe from the fight for rounds, no save. **ctrl** | community=Professor Q 4/4
4 | Clone | Insurance against death. | community=Professor Q 4/4
4 | Summon Monster VIII | Elder elementals and powerful outsiders. **sum** | {SM.format(n=8, r='VIII')}
4 | Form of the Dragon III | A Gargantuan dragon. The shapechanger's best form before shapechange. **shape** |
3 | Greater Prying Eyes | Scout an entire dungeon with true-seeing eyes. | db=Prying Eyes, Greater
3 | Horrid Wilting | Massive damage to a group, Fort half. **blast** | community=Professor Q 2/4
3 | Moment of Prescience | A huge insight bonus on one roll when it matters most. | community=Professor Q 4/4
3 | Polar Ray | High single-target damage plus Dex drain. **snipe** | community=Professor Q 3/4
3 | Greater Planar Binding | Call a Huge outsider. **sum** | db=Planar Binding, Greater
3 | Prismatic Wall | A wall of seven deadly layers. **ctrl** |
3 | Temporal Stasis | Freezes a foe in time. |
3 | Power Word Stun | Stuns a creature with low hit points, no save. |
3 | Giant Form II | Huge giant forms. **shape** |
3 | Create Greater Undead | Mummies, wraiths and vampires. **necro** |
2 | Irresistible Dance | A foe dances helplessly. **ench** |
2 | Sunburst | Area blindness and damage to undead. **blast** |
2 | Discern Location | Find any creature or object. |
2 | Trap the Soul | Imprison a creature in a gem. |
2 | Antipathy | Repels a kind of creature from an area. |
''')
    c.spells(9, f'''
5 | Wish | Copies spells of 8th level or lower, and more. The pinnacle of arcane magic. | community=Professor Q 4/4
5 | Time Stop | Several rounds to buff, summon and set traps before anyone can react. |
4 | Gate | Call a powerful outsider or open a portal to another plane. | community=Professor Q 3/4
4 | Shapechange | Become a dragon, a giant or an elemental, and change form every round. The shapechanger's capstone. **shape** |
4 | Foresight | Never surprised, never flat-footed, +2 AC and Reflex. |
4 | Summon Monster IX | The strongest summons. **sum** | {SM.format(n=9, r='IX')}
3 | Dominate Monster | Take over any creature. **ench** | community=Professor Q 4/4
3 | Meteor Swarm | The biggest blast in the game. **blast** | community=Professor Q 1/4
3 | Mage's Disjunction | Strips magic from an area and items. |
3 | Power Word Kill | Kills a creature with low hit points, no save. |
3 | Prismatic Sphere | A sphere of seven deadly layers. |
3 | Astral Projection | Travel the planes in a safe astral body. |
3 | Etherealness | The party goes ethereal. |
3 | Hold Monster, Mass | Hold monster on a group. **ench** | db=Hold Monster, Mass
3 | Energy Drain | Ray: 2d4 negative levels. **snipe** **necro** |
2 | Soul Bind | Traps a soul to prevent raising. |
2 | Wail of the Banshee | Mass death effect. **necro** |
2 | Imprisonment | Entombs a foe far below ground. |
2 | Refuge | An escape magic item. |
''')
