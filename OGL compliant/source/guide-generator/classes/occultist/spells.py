"""Occultist tome: spells 0 to 6th. Rated spells first at each level, then every other spell on the occultist list by name.

Every rated name was checked against the occultist list in builder-ref (bq.py spells --class occultist --level N); the level each
spell sits at on that list is the level it is rated at. Notes were written from each spell's text in builder-ref. The school tag on
each note matters more than for any other caster: an occultist can learn a spell only from a school he knows."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'Psychic casting, spells known by school, and every spell on the occultist list', key='spells')
    c.bottom('You learn one spell of each level from each school you know, so pick schools for their spells as much as for their powers. '
             'The best spells known by school: transmutation [[Enlarge Person]], [[Haste]], [[Fly]], [[Slow]], [[Disintegrate]]; conjuration '
             '[[Glitterdust]], [[Dimension Door]], [[Teleport]], [[Heal]]; abjuration [[Shield]], [[Dispel Magic]], [[Freedom of Movement]]; '
             'evocation [[Fireball]], [[Wall of Force]], [[Chain Lightning]]; illusion [[Mirror Image]], [[Displacement]], '
             '[[Invisibility, Greater|greater invisibility]]; enchantment [[Hold Person]], [[Confusion]], [[Dominate Person]]; necromancy '
             '[[False Life]], [[Death Ward]], [[Harm]]; divination [[See Invisibility]], [[True Seeing]].')
    c.callout('note', 'Psychic spellcasting in short',
              'Occultist spells are psychic: thought and emotion components replace verbal and somatic ones, material components are unchanged, and '
              'each spell also needs the implement of its school in your possession (or a DC 20 + spell level concentration check, and the spell '
              'is cast at its minimum caster level). Fear and emotion effects stop emotion-component spells (an official FAQ counts the shaken '
              'condition); silence and gags don\'t. Your 0-level spells are knacks: one per school you pick, cast at will. You learn 2nd-level '
              'spells at 4th and a new spell level every three levels; one spell can be swapped at 5th and every 3 levels, for one from the same '
              'school. Thought components add 10 to concentration DCs unless you take a move action to center yourself first. '
              f'How armor interacts with psychic spells is not covered in the reference files: Ask Your GM #{ask["psychic"]}.')
    c.callout('tip', 'Choosing spells known',
              'A school gives exactly one spell of each level, so each pick must earn its place. Take the spell you will cast in most fights '
              '([[Haste]], [[Fireball]], [[Glitterdust]]), not the clever one. Your focus powers already cover many effects: don\'t learn '
              '[[Cure Light Wounds]] if you have flesh mend, or [[Invisibility]] if you have unseen. Situational spells go on scrolls and wands, '
              'which magic item skill makes easy to use. A school picked twice gives two spells a level: worth it only for transmutation or '
              'conjuration, whose lists are deep.')
    c.p('Each level starts with the rated spells, best first; the rest of the occultist list at that level follows by name with a link to its rules. '
        'Tags give the school, since that decides who can learn it: **abj**, **conj**, **div**, **ench**, **evo**, **ill**, **necro**, **trans**.', 'small')

    c.spells(0, '''
4 | Detect Magic | Finds auras and items. You will cast it every day. **div** |
4 | Guidance | +1 on one roll for an ally, at will. **div** |
4 | Mage Hand | Fetch keys and spring traps from range. **trans** |
3 | Telekinetic Projectile | A thrown object for 1d6 at range: a fallback attack with no focus spent. **evo** |
3 | Resistance | +1 on saves for a minute. Doesn\'t stack with warding talisman. **abj** |
3 | Message | Silent talk across the room. **trans** |
3 | Stabilize | Saves a dying ally at range. **conj** |
3 | Read Magic | Read scrolls of spells you don\'t know. **div** |
3 | Daze | One humanoid of 4 HD or fewer loses its action. Strong for three levels, then useless. **ench** |
3 | Mending | Repairs gear and implements. **trans** |
2 | Light | Light without a torch. **evo** |
2 | Detect Psychic Significance | Spots strong psychic auras: object reading targets. **div** |
2 | Ghost Sound | Cheap distractions. **ill** |
2 | Spark | Lights fires at range. **evo** |
2 | Bleed | Keeps a dying foe dying. **necro** |
1 | Touch of Fatigue | Touch, Fortitude negates. **necro** |
''')
    c.spells(1, '''
5 | Enlarge Person | Large size, reach and +2 Str for 1 minute a level: the gish\'s first spell, and a strong buff on the party fighter. **trans** |
5 | Shield | +4 shield AC and immunity to magic missile for minutes a level. Stacks with armor (not with a real shield). **abj** |
4 | Sleep | Ends fights at 1st to 3rd level. Falls off fast. **ench** |
4 | Barbed Chains | A chain hits or trips with your BAB plus Int, and can hold the foe in place (Will partial). A real 1st-level control spell. **conj** |
4 | Mage Armor | +4 armor AC for hours, for an occultist who drops armor. **conj** |
4 | Magic Weapon | +1 on your weapon before legacy weapon\'s levels catch up. **trans** |
4 | Abjuring Step | Two 5-foot steps a round and cast without provoking, until you attack. A caster\'s escape. **abj** |
4 | Murderous Command | The target attacks its nearest ally on its next turn (Will negates). **ench** |
4 | Forbid Action | Bans attacking, moving or casting for 1 round (Will negates). **ench** |
3 | Command | One word, one round: "fall", "flee", "drop". **ench** |
3 | Charm Person | A friend for hours; social and pre-fight. **ench** |
3 | Lead Blades | Your melee weapons hit as one size larger for minutes a level. **trans** |
3 | Gravity Bow | The same for arrows and bolts: a ranged occultist\'s buff. **trans** |
3 | Shock Shield | +2 shield AC and magic missile immunity, and a burst of electricity when you dismiss it. **abj** |
3 | Burning Hands | A 15-ft. cone at 1st level. Energy ray and energy blast do this job better later. **evo** |
3 | Silent Image | Walls, fake allies and fake floors. **ill** |
3 | Vanish | A short invisibility at 1st level. **ill** |
3 | Disguise Self | Change your look for minutes a level. **ill** |
3 | Heightened Awareness | +2 Perception and trained Knowledges; dismiss it for a bonus on initiative. **div** |
3 | Anticipate Peril | A bonus on the next initiative roll for an ally. **div** |
3 | Expeditious Retreat | +30 ft. speed for minutes a level. **trans** |
3 | Reduce Person | Small size for a Dex fighter or a scout. **trans** |
2 | Cure Light Wounds | Healing, if you have no flesh mend yet. **conj** |
2 | Cause Fear | Frightens one weak foe (Will partial). **necro** |
2 | Comprehend Languages | Read and understand any language. Scroll it. **div** |
2 | Identify | Object reading already identifies items. **div** |
2 | Feather Fall | Saves the party from a fall, as an immediate action. **trans** |
2 | Unseen Servant | Chores and trap-poking. **conj** |
2 | Mount | A horse for hours. **conj** |
2 | Shocking Grasp | Touch damage for a melee gish who needs it before energy ray grows. **evo** |
2 | Icicle Dagger | A masterwork cold dagger, +1 frost at 6th. **conj** |
2 | Warding Weapon | A floating weapon lets you cast in melee without provoking. **abj** |
1 | Inflict Light Wounds | Touch damage. Flesh rot is better. **necro** |
''')
    c.spells(2, '''
5 | Glitterdust | Blinds a group (Will negates each round) and outlines invisible foes. No SR. The best 2nd-level spell you can know. **conj** |
5 | Mirror Image | Images soak attacks: the best defence for a melee or back-line occultist. **ill** |
4 | Invisibility | Scouting and opening moves; unseen does it for focus later. **ill** |
4 | Blur | 20% miss chance for minutes a level. **ill** |
4 | False Life | 1d10 + level temporary hit points for hours. **necro** |
4 | See Invisibility | The answer to invisible foes. Third eye gives it at 7th with 9 points. **div** |
4 | Resist Energy | 10 resistance to one energy for 10 minutes a level. **abj** |
4 | Ablative Barrier | +2 armor AC and the first 5 damage of each hit becomes nonlethal, for an hour a level. **conj** |
4 | Spider Climb | Walk on walls and ceilings. **trans** |
4 | Flaming Sphere | Rolling fire you move each round. **evo** |
4 | Inflict Pain | –4 on attacks, skill and ability checks for rounds (Will: 1 round). **ench** |
3 | Daze Monster | One creature of 6 HD or fewer loses its turn. **ench** |
3 | Levitate | Rise and hover; a ranged attacker\'s perch. **trans** |
3 | Knock | Opens locks, if the rogue fails. **trans** |
3 | Darkvision | Darkvision for hours. **trans** |
3 | Shatter | Breaks objects and hurts crystal creatures. **evo** |
3 | Sound Burst | Damage and a stun in a small area. **evo** |
3 | Force Sword | A +1 force longsword (+2 at 8th, +3 at 13th) for minutes a level. **evo** |
3 | Augury | A yes or no on a plan. Future gaze does it for focus. **div** |
3 | Locate Object | Finds a lost item. **div** |
3 | Effortless Armor | No speed loss in armor and a smaller check penalty. **trans** |
3 | Allied Cloak | +2 shield AC and a free aid another each round. **abj** |
3 | Spectral Hand | Delivers touch spells at range. **necro** |
3 | Animate Dead, Lesser | One small undead servant. **necro** |
3 | Cure Moderate Wounds | Healing, for an occultist without flesh mend. **conj** |
3 | Invisibility Bubble | Invisibility for one creature in an air or water bubble. **ill** |
2 | Calm Emotions | Ends rage and fear effects (including those that stop your casting). **ench** |
2 | Tactical Acumen | +1 insight to attack and AC from flanking, cover and higher ground for the party. **ench** |
2 | Unerring Weapon | Bonus to confirm critical hits. **trans** |
2 | Versatile Weapon | Your weapon bypasses one DR type. Philosopher\'s touch does more for focus. **trans** |
2 | Darkness | Shadowy light for misdirection. **evo** |
2 | Scare | Frightens a few weak foes. **necro** |
2 | Mindshock | Your weapon attacks deal extra nonlethal psychic damage for rounds. **div** |
2 | Rope Trick | A safe place to rest. **trans** |
1 | Ghost Whip | A ghost touch whip for incorporeal foes. **evo** |
''')
    c.spells(3, '''
5 | Haste | An extra attack, +1 attack and AC and +30 ft. speed for the whole party. The reason to know transmutation. **trans** |
5 | Fireball | 1d6 a level in a 20-ft. burst. Energy blast copies it for focus; know both for a blaster. **evo** |
5 | Displacement | 50% miss chance for rounds a level. **ill** |
5 | Dispel Magic | Ends buffs, curses and summons. Every party needs one. **abj** |
4 | Fly | 60 ft. fly speed for minutes a level. **trans** |
4 | Slow | Staggers a group (Will negates each), no HD cap. **trans** |
4 | Hold Person | Paralyzes a humanoid (Will each round). **ench** |
4 | Lightning Bolt | A 120-ft. line of damage. **evo** |
4 | Protection from Energy | Absorbs 12 points a level of one energy. Energy shield does this for focus. **abj** |
4 | Magic Circle against Evil | Protection from evil for the party and blocks summoned evil creatures. **abj** |
4 | Deep Slumber | Sleep for up to 10 HD. **ench** |
4 | Suggestion | One reasonable order for hours. **ench** |
4 | Bestow Curse | A permanent penalty or a lost turn half the time. **necro** |
4 | Animate Dead | Your undead army. Necromantic focus raises the HD you can control. **necro** |
4 | Magic Weapon, Greater | +1 per 4 levels on a weapon for hours: stack it with legacy weapon\'s special abilities. **trans** |
3 | Major Image | A convincing illusion with sound, smell and heat. **ill** |
3 | Invisibility Sphere | Invisibility for the party. **ill** |
3 | Arcane Sight | See auras and spellcasting. **div** |
3 | Clairaudience/Clairvoyance | Scout a room. **div** |
2 | Threefold Sight | Roll three d20 and keep the middle one for 3 minutes: steadier rolls, not better ones. **div** |
3 | Cure Serious Wounds | Healing at range of touch. **conj** |
3 | Phantom Steed | A fast mount for hours that gains travel powers as you level. **conj** |
3 | Gaseous Form | Escape through cracks. **trans** |
3 | Keen Edge | Double threat range on a slashing or piercing weapon. **trans** |
3 | Talismanic Implement | A contingency stored in an implement with 2 or more focus points, for a spell of the same school up to 1/4 your level. Occultist only. **evo** |
3 | Daylight | Bright light and ends magical darkness. **evo** |
3 | Tiny Hut | A safe camp. **evo** |
3 | Hostile Levitation | Halves a foe\'s speed and wrecks its attacks (Will negates). **trans** |
3 | Wind Wall | Blocks arrows and gases. **evo** |
2 | Nondetection | Hides you from divination. **abj** |
2 | Gentle Repose | Preserves a body for raising. **necro** |
2 | Stone Shape | Doors and stairs out of rock. **trans** |
2 | Secret Page | Hide notes. **trans** |
2 | Seek Thoughts | Scan surface thoughts for an answer. **div** |
2 | Healing Thief | Halves healing on the target and gives you the rest. **necro** |
''')
    c.spells(4, '''
5 | Dimension Door | Escape, ambush or cross a chasm with the party, 400 ft. or more. **conj** |
5 | Confusion | Area confusion, no HD cap. **ench** |
5 | Freedom of Movement | Immunity to grapple and paralysis for 10 minutes a level. **abj** |
5 | Invisibility, Greater | Invisible while attacking: miss chance and denied Dex for rounds. **ill** |
4 | Stoneskin | DR 10/adamantine for 10 minutes a level (expensive). **abj** |
4 | Wall of Fire | Damage wall that splits a fight. **evo** |
4 | Hold Monster | Hold person for any creature. Binding pattern does it for focus. **ench** |
4 | Death Ward | Immunity to death effects and negative levels. **necro** |
4 | Fear | Panics a cone of foes (Will: shaken). **necro** |
4 | Dimensional Anchor | Stops teleporting foes. **abj** |
4 | Cure Critical Wounds | Healing. **conj** |
4 | Air Walk | Walk on air for 10 minutes a level, with your horse. **trans** |
4 | Ice Storm | Damage and slows in a cylinder. **evo** |
4 | Resilient Sphere | Traps a foe or protects an ally. **evo** |
4 | Controlled Fireball | Fireball from anywhere you can see, with Int-modifier squares softened. **evo** |
4 | Ball Lightning | Two or more lightning globes you steer each round. **evo** |
4 | Scrying | Spy on a foe from afar. **div** |
4 | Charm Monster | Charm for any creature. **ench** |
4 | Break Enchantment | Ends curses and petrification. **abj** |
4 | Dismissal | Sends an outsider home. **abj** |
3 | Arcane Eye | A floating scout. Mind eye does it for focus. **div** |
3 | Illusory Wall | A fake wall to hide behind. **ill** |
3 | Straitjacket | A grapple at caster level + 5 for rounds, no save. **conj** |
3 | Flash Forward | Charge as part of casting, then return to your square. A gish trick. **conj** |
3 | Planar Aegis | A force shield with an energy trait. **abj** |
3 | Fire Shield | Damage to melee attackers and resistance. **evo** |
3 | Shout | Sonic cone that deafens. **evo** |
3 | False Life, Greater | More temporary hit points. **necro** |
3 | Possession | Take over a body. **necro** |
3 | Rigor Mortis | Nonlethal damage per level, –4 Dex and slower speed. **trans** |
3 | Mind Probe | Interrogate a captive. **div** |
2 | Wall of Ice | A wall that blocks. **evo** |
2 | Spellcurse | 1d6 per spell on the target. **abj** |
2 | Sending | A message to anyone, anywhere. **evo** |
2 | Mind Swap | Switch bodies. Risky. **ench** |
''')
    c.spells(5, '''
5 | Teleport | Party travel across a continent. **conj** |
5 | Wall of Force | An unbreakable wall that splits a fight in two. **evo** |
5 | Dominate Person | A humanoid servant for days. **ench** |
4 | Cone of Cold | 1d6 a level in a cone. **evo** |
4 | Overland Flight | Fly for hours: the whole day\'s travel. **trans** |
4 | Telekinesis | Hurl objects or foes, or move things. **trans** |
4 | Spell Resistance | SR 12 + level on an ally. **abj** |
4 | Dispel Magic, Greater | Area dispel and higher caster level checks. **abj** |
4 | Wall of Stone | Permanent walls, bridges and cages. **conj** |
4 | Mind Fog | –10 on Wisdom checks and Will saves in a fog. Pair with enchantments. **ench** |
4 | True Seeing | Sees through illusions and invisibility. **div** |
4 | Mislead | Invisibility and a decoy image. **ill** |
4 | Planar Binding, Lesser | Bind an outsider for service. **conj** |
4 | Cure Light Wounds, Mass | Group healing. **conj** |
3 | Commune | Several yes-no answers from a deity. **div** |
3 | Command, Greater | Command on many targets for rounds. **ench** |
3 | Suffocation | Kill in three rounds (Fort partial). **necro** |
3 | Curse, Major | A curse that is harder to remove. **necro** |
3 | Fire Snake | Fire in a winding line you shape. **evo** |
3 | Interposing Hand | Cover from one foe. **evo** |
3 | Battlemind Link | Share initiative and fight in tandem with an ally. **div** |
3 | Particulate Form | Fast healing 1 and immunity to critical hits and precision damage for the party. **trans** |
3 | Persistent Image | A long, scripted illusion. **ill** |
3 | Seeming | Disguise the party for 12 hours. **ill** |
2 | Fabricate | Build things from raw materials. **trans** |
2 | Cold Iron Fetters | Halves a foe\'s speeds (Reflex negates). **conj** |
2 | Prying Eyes | Many scouting eyes. **div** |
''')
    c.spells(6, '''
5 | Disintegrate | 2d6 a level by ray, and it erases walls of force. **trans** |
5 | Heal | Full healing and condition removal. **conj** |
5 | Chain Lightning | Big damage that skips your allies. **evo** |
4 | Antimagic Field | Shuts off magic around you; you need weapons. **abj** |
4 | Transformation | Bonuses to Str, Dex, Con and natural armor, and full BAB, for rounds; you can\'t cast while it lasts. A melee finisher. **trans** |
4 | Blade Barrier | A wall of blades that cuts a fight in two. **evo** |
4 | Find the Path | Leads you through mazes and to any place. **div** |
4 | Repulsion | Foes can\'t approach you for rounds a level (Will negates). **abj** |
4 | Getaway | A prepared teleport home for you and allies, triggered as a standard action. **conj** |
4 | Harm | 10 a level by touch to the living; heals undead. **necro** |
3 | Contingency | A spell that fires on a trigger, for a day a level. **evo** |
3 | Planar Binding | Bind a 12-HD outsider for service. **conj** |
3 | Wall of Iron | A permanent iron wall or a crushing tip-over. **conj** |
3 | Charm Monster, Mass | Charm many creatures. **ench** |
3 | Cold Ice Strike | A line of 1d6 cold a level (max 15d6). **evo** |
3 | Freezing Sphere | A 40-ft. burst of 1d6 cold a level. **evo** |
3 | Contagious Flame | Three 4d6 fire rays by ranged touch (five at 19th). **evo** |
3 | Project Image | A double you cast through. **ill** |
3 | Legend Lore | Lore about a person, place or item. **div** |
3 | Animate Objects | Objects fight for you. **trans** |
3 | Enemy Hammer | Hurl one foe at others each round. **trans** |
3 | Cloak of Dreams | Living creatures near you fall asleep (Will negates). **ench** |
3 | Symbol of Death | A deadly trap rune. **necro** |
2 | Prediction of Failure | Shaken and sickened permanently (Will: rounds). **div** |
2 | Statue | Turn to stone and back at will. **trans** |
2 | Permanent Image | A lasting illusion. **ill** |
2 | Antipathy | Repels one kind of creature from an area. **ench** |
''')
