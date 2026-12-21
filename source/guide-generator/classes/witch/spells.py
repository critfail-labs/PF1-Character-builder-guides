"""Witch tome: spells 0 to 9th. Rated spells first at each level, then every other spell on the witch list by name (added by the generator).

Every name was checked against the witch list in builder-ref (bq.py spells --class witch --level N); notes were written from each spell's text.
Haste, slow, invisibility, mirror image, grease, color spray and fireball are NOT on the witch list: patrons or scrolls supply them.
"""

SM = 'db=Summon Monster {n} (Summon Monster {r})'


def spells(g, ask):
    c = g.chapter('Spells, 0 to 9th Level', 'The witch list: curses, control, enchantment and healing, rated level by level', key='spells')
    c.bottom('Your slots back up your hexes. Take control that ends fights ([[Sleep]], [[Glitterdust]], [[Web]], [[Stinking Cloud]], [[Black '
             'Tentacles]], [[Baleful Polymorph]]), curses that set up a save ([[Ill Omen]] before a save-or-lose spell), and a few utility spells '
             '([[Fly]], [[Dispel Magic]], [[Remove Curse]], [[Teleport]]). Healing is on the list too, but the healing hex does most of it.')
    c.callout('tip', 'Spells known and spells prepared',
              'Your familiar learns two witch spells each level for free, plus patron spells, favored class spells and anything you learn from '
              'scrolls (Spellcraft DC 15 + spell level, 1 hour a level). Use the free picks on spells you will prepare often: control, curses and '
              'buffs. Buy scrolls of narrow answers and teach them to your familiar when you need them. The witch list lacks haste, invisibility '
              'and mirror image: an [[Agility]] or [[Time]] patron gives haste, and [[Trickery]] or [[Deception]] give the others.')
    c.p('Each level starts with the rated spells, best first; after the table, every other spell on the witch list at that level appears by name '
        'with a link to its rules. A witch casts spell level N from witch level 2N – 1 (1st-level spells at 1st, 9th-level spells at 17th). '
        'Tags: **ctrl** control, **curse** curse or debuff, **ench** enchantment, **heal** healing, **buff** buff, **blast** damage, '
        '**sum** summoning, **util** utility. *Self* means only you.', 'small')
    c.spells(0, '''
4 | Detect Magic | Find and identify magic. Every caster's cantrip. **util** |
4 | Guidance | +1 on one attack, save or check. Cast it on the skill monkey before every check. **buff** |
3 | Stabilize | Saves a dying ally from 25 ft. or more away. **heal** |
3 | Daze | A humanoid of 4 HD or fewer loses its turn (Will negates). Useful for two or three levels. **ctrl** |
3 | Touch of Fatigue | Fatigue by touch: –2 Str and Dex. The familiar can deliver it from 3rd. **curse** |
3 | Resistance | +1 on saves for a minute. **buff** |
3 | Message | Whisper to allies across the room. **util** |
3 | Light | Light at will. **util** |
2 | Spark | Light a fire at range. **util** |
2 | Mending | Repair small breaks. **util** |
2 | Read Magic | Read scrolls before you teach them to your familiar. **util** |
2 | Bleed | Makes a dying foe lose a hit point. Rarely matters. **curse** |
2 | Dancing Lights | Light that you can move, for scouting dark rooms. **util** |
1 | Putrefy Food and Drink | Spoils food and drink. Flavor. **util** |
''')
    c.spells(1, f'''
5 | Sleep | 4 HD of creatures fall asleep (Will negates). Ends fights at 1st and 2nd level. **ctrl** |
5 | Ill Omen | No save: the target rolls its next d20 twice and takes the worse (one more roll every 5 caster levels). Cast it before slumber or a save spell. **curse** |
5 | Mage Armor | +4 armor AC for an hour a level. You wear no armor: this is your armor. **buff** |
4 | Cure Light Wounds | Healing in a slot. Mostly from wands; the healing hex covers the rest. **heal** |
4 | Hex Vulnerability | Lets you use a harmful hex again on a target that already took it today. Slumber or charm a second time. **curse** |
4 | Unprepared Combatant | –4 on initiative and Reflex saves for a minute a level. Sets up Reflex spells. **curse** |
4 | Charm Person | A humanoid becomes friendly for an hour a level. **ench** |
4 | Command | One word, one round: fall, flee, drop or halt. **ench** |
4 | Ray of Enfeeblement | Str penalty by ranged touch (Fortitude half). Cripples brutes. **curse** |
4 | Summon Monster I | A flanking body or a meat shield. **sum** | {SM.format(n=1, r='I')}
3 | Bungle | –20 on the target's next attack or check (Will negates; 10 HD or fewer). A sure miss at the right moment. **curse** |
3 | Murderous Crow | A templated crow fights for you for a round a level and can blind a foe it hits with both claws. No spell resistance. **sum** |
3 | Hypnotism | Fascinates 2d4 HD of creatures; better out of combat. **ench** |
3 | Burning Hands | 1d4 fire a level in a cone. Your only area damage at 1st. **blast** |
3 | Obscuring Mist | Concealment around you. Escape and defense. **ctrl** |
3 | Enlarge Person | Large size and +2 Str for an ally. **buff** |
3 | Ray of Sickening | Sickened by ranged touch: –2 on attacks, saves and checks. **curse** |
3 | Infernal Healing | Fast healing 1 for a minute: cheap healing between fights. **heal** |
3 | Cause Fear | One creature of 5 HD or fewer is frightened. **curse** |
3 | Identify | +10 Spellcraft to identify items. **util** |
2 | Comprehend Languages | Read and understand any language. **util** |
2 | Frostbite | Nonlethal cold and fatigue by touch, one touch a level. The familiar can deliver it. **blast** |
2 | Unseen Servant | Carries and fetches. **util** |
2 | Chill Touch | Negative energy and Str damage, one touch a level. **blast** |
''')
    c.spells(2, f'''
5 | Glitterdust | Blinds in an area (Will negates) and outlines invisible creatures. No spell resistance. **ctrl** |
5 | Web | Entangles an area; Reflex or stuck. No spell resistance. **ctrl** |
5 | Hold Person | A humanoid is paralyzed (Will negates, a new save each round). Coup de grace. **ench** |
4 | Blindness/Deafness | Permanent blindness (Fortitude negates). **curse** |
4 | False Life | 1d10 + level temporary hit points for an hour a level. Hit points on a d6. *Self*. **buff** |
4 | Cure Moderate Wounds | Healing in a slot. **heal** |
4 | Levitate | Up and down: escape a pit or a melee brute. **util** |
4 | See Invisibility | See invisible foes. **util** |
4 | Fester | The target heals less from spells and effects for a round a level (Fortitude: 1 round). Stops an enemy healer. **curse** |
4 | Touch of Idiocy | –1d6 Int, Wis and Cha by touch, no save. Ruins an enemy caster. **curse** |
3 | Alter Self | Small or Medium humanoid forms: darkvision, swim, disguise. *Self*. **util** |
3 | Euphoric Cloud | A fog bank that fascinates the living (Fortitude negates, saved each round). No spell resistance. **ctrl** |
3 | Mad Hallucination | –2 on Will saves, caster level checks and Int and Wis skills for minutes. Stacks with evil eye. **curse** |
3 | Spectral Hand | Deliver touch spells up to medium range. Your familiar does this too from 3rd. **util** |
3 | Summon Monster II | Small elementals and lantern archons. **sum** | {SM.format(n=2, r='II')}
3 | Daze Monster | Any living creature of 6 HD or fewer loses its turn. **ctrl** |
3 | Augury | Weal or woe for an action in the next half hour. **util** |
3 | Fog Cloud | Concealment over an area. **ctrl** |
3 | Death Knell | Kill a dying foe for temporary hit points, +2 Str and +1 caster level. **buff** |
2 | Detect Thoughts | Read surface thoughts. **util** |
2 | Feast of Ashes | A starvation curse for days. Out of combat. **curse** |
2 | Gentle Repose | Keep a body fresh for raising. **util** |
2 | Delay Poison | Holds off poison for an hour a level. **heal** |
2 | Zone of Truth | No lies inside the zone. **util** |
''')
    c.spells(3, f'''
5 | Stinking Cloud | Nauseated in a 20-ft. cloud (Fortitude negates): foes can only move. **ctrl** |
5 | Fly | Fly speed 60 ft. for a minute a level. Keep away from melee. **buff** |
5 | Bestow Curse | A permanent curse by touch (–6 on a score, –4 on rolls, or 50% lose their action). The familiar delivers it. **curse** |
4 | Dispel Magic | Removes spells and suppresses items. **util** |
4 | Remove Curse | Lifts curses. **util** |
4 | Heroism | +2 on attacks, saves and skill checks for 10 minutes a level. **buff** |
4 | Deep Slumber | Sleep for 10 HD of creatures. **ctrl** |
4 | Suggestion | A reasonable course of action. **ench** |
4 | Ray of Exhaustion | Exhausted by ranged touch (Fortitude: fatigued). **curse** |
4 | Sleet Storm | Blocks sight and slows movement over a large area. No spell resistance. **ctrl** |
3 | Howling Agony | Several targets take –2 on AC, attacks, damage and Reflex and need concentration to cast. **curse** |
3 | Vampiric Touch | 1d6 per 2 levels and temporary hit points by touch. **blast** |
3 | Lightning Bolt | 1d6 a level in a line. **blast** |
3 | Pain Strike | 1d6 nonlethal a round and sickened for a round a level. **curse** |
3 | Isolate | The target can't be seen or heard by its allies (Will: 1 round). **ctrl** |
3 | Summon Monster III | Flanking bodies and distraction. **sum** | {SM.format(n=3, r='III')}
3 | Tongues | Speak and understand any language. **util** |
3 | Clairaudience/Clairvoyance | Scout a known place. **util** |
3 | Remove Disease | Cures diseases. **heal** |
3 | Remove Blindness/Deafness | Cures blindness and deafness. **heal** |
3 | Arcane Sight | See magic auras, and who casts. **util** |
2 | Speak with Dead | Question a corpse. **util** |
2 | Water Walk | The party walks on water. **util** |
''')
    c.spells(4, f'''
5 | Black Tentacles | Grapples everything in a 20-ft. area each round. No save, no spell resistance. **ctrl** |
5 | Confusion | Confused in a burst (Will negates). Breaks enemy groups. **ench** |
4 | Solid Fog | Slows movement to 5 ft. and blocks sight. No spell resistance. **ctrl** |
4 | Dimension Door | Teleport yourself and allies up to long range. Your escape. **util** |
4 | Enervation | 1d4 negative levels by ray, no save. **curse** |
4 | Charm Monster | Charm any creature for a day a level. **ench** |
4 | Crushing Despair | –2 on attacks, saves, checks and damage in a cone. Stacks with evil eye. **curse** |
4 | Phantasmal Killer | Will disbelief, then Fortitude or die. **curse** |
4 | Cure Serious Wounds | Healing in a slot. **heal** |
4 | Fear | Panic in a cone (Will: shaken). **curse** |
4 | Geas, Lesser | A long command on a creature of 7 HD or fewer. **ench** |
4 | Debilitating Portent | The target must save each time it attacks the ally you name, or deal half damage. **curse** |
3 | Ice Storm | 5d6 damage and slippery ground in a cylinder. **blast** |
3 | Scrying | Spy on a creature anywhere. **util** |
3 | Arcane Eye | An invisible eye scouts for you. **util** |
3 | Neutralize Poison | Ends poison. **heal** |
3 | Death Ward | Immune to death effects and negative levels. **buff** |
3 | False Life, Greater | More temporary hit points for an hour a level. *Self*. **buff** |
3 | Daze, Mass | Daze on several creatures at once. **ctrl** |
3 | Summon Monster IV | Bigger summons with spell-like abilities. **sum** | {SM.format(n=4, r='IV')}
3 | Forgetful Slumber | One creature of 10 HD or fewer sleeps and forgets the last five minutes. **ench** |
2 | Divination | A useful answer about a goal within a week. **util** |
2 | Minor Creation | Make a nonmagical object of cloth or wood. **util** |
''')
    c.spells(5, f'''
5 | Baleful Polymorph | Turns a creature into a harmless animal for good (Fortitude negates, then Will). Ends fights. **curse** |
5 | Feeblemind | Int and Cha become 1 (Will negates; arcane casters take –4). Ends an enemy caster. **curse** |
5 | Dominate Person | Control a humanoid for a day a level. **ench** |
4 | Hold Monster | Hold person on any creature. **ench** |
4 | Cloudkill | Kills low-HD creatures and damages Con in a moving cloud. **ctrl** |
4 | Teleport | Party travel anywhere you know. **util** |
4 | Overland Flight | Fly for an hour a level. *Self*. **buff** |
4 | Suffocation | Fortitude or fall unconscious, then dying, then dead over 3 rounds. **curse** |
4 | Waves of Fatigue | A cone of fatigue, no save. **curse** |
4 | Mind Fog | –10 on Will saves and Wisdom checks in a fog. Then a save spell. **curse** |
4 | Break Enchantment | Ends curses, enchantments and transmutations. **util** |
3 | Curse, Major | Bestow curse at close range, harder to remove. **curse** |
3 | Cure Critical Wounds | Healing in a slot. **heal** |
3 | Symbol of Sleep | A trap that puts creatures of 10 HD or fewer into a long sleep. **ctrl** |
3 | Magic Jar | Possess another creature's body. **ench** |
3 | Summon Monster V | Elementals and outsiders. **sum** | {SM.format(n=5, r='V')}
3 | Reincarnate | Return a dead ally in a new body. **heal** |
3 | Telepathic Bond | The party talks mind to mind. **util** |
3 | Contact Other Plane | Ask questions of an outer plane. **util** |
3 | Wracking Ray | Ability damage by ranged touch (Fortitude half). **curse** |
2 | Charm Person, Mass | Charm several humanoids. **ench** |
2 | Prying Eyes | Many floating eyes scout for you. **util** |
2 | Secret Chest | Hide a chest on the Ethereal Plane. **util** |
''')
    c.spells(6, f'''
5 | Flesh to Stone | Fortitude or turned to stone. **curse** |
5 | Cloak of Dreams | Every creature that starts its turn or ends its move next to you saves or falls asleep, each time. **ctrl** |
4 | Eyebite | A round a level: sicken, panic or put to sleep one creature each round. **curse** |
4 | Dispel Magic, Greater | Better dispelling, several targets. **util** |
4 | Heroism, Greater | +4 on attacks, saves and checks, immune to fear, temporary hit points. **buff** |
4 | Cure Light Wounds, Mass | Party healing. **heal** |
4 | True Seeing | See through illusions, invisibility and shapes. **util** |
4 | Suggestion, Mass | Suggestion on a group. **ench** |
4 | Geas/Quest | A command that lasts until done. **ench** |
3 | Cone of Cold | 1d6 a level in a cone. **blast** |
3 | Unwilling Shield | You take half damage; the target takes the rest. +1 luck on AC and saves. **curse** |
3 | Plague Storm | A cloud of disease, no spell resistance. **curse** |
3 | Slay Living | Touch: heavy negative energy damage, less on a Fortitude save. **blast** |
3 | Mind Swap | Trade bodies with the target. **ench** |
3 | Legend Lore | Learn the history of a person, place or item. **util** |
3 | Raise Dead | Returns the dead. **heal** |
3 | Animate Objects | Objects fight for you. **sum** |
3 | Summon Monster VI | Strong summons. **sum** | {SM.format(n=6, r='VI')}
3 | Find the Path | Always know the way. **util** |
2 | Touch of Slumber | A non-hostile creature you touch sleeps for 2d6 hours (Will negates). Out of combat. **ench** |
2 | Epidemic | Contagious disease. Out of combat. **curse** |
2 | Analyze Dweomer | Read every property of an item. **util** |
''')
    c.spells(7, f'''
5 | Hold Person, Mass | Hold person on every humanoid you pick in range. **ench** |
5 | Waves of Exhaustion | A cone of exhaustion, no save. **curse** |
5 | Insanity | Permanent confusion (Will negates). **ench** |
4 | Heal | Heals 10 a level and nearly every condition. **heal** |
4 | Harm | 10 damage a level by touch. **blast** |
4 | Bestow Curse, Greater | A stronger permanent curse by touch. **curse** |
4 | Teleport, Greater | Teleport anywhere, no error. **util** |
4 | Plane Shift | Travel to other planes or banish a foe. **util** |
4 | Waves of Ecstasy | Stunned for a round, then staggered for a round a level (Will: staggered 1 round). **ctrl** |
4 | Power Word Blind | Blinds creatures with low hit points, no save. **curse** |
3 | Chain Lightning | Lightning that leaps between foes. **blast** |
3 | Regenerate | Regrow limbs. **heal** |
3 | Scrying, Greater | Longer, better scrying. **util** |
3 | Control Weather | Weather over 2 miles. **util** |
3 | Phase Door | A passage through a wall. **util** |
3 | Vision | Legend lore, fast. **util** |
3 | Symbol of Stunning | A stunning trap. **ctrl** |
3 | Summon Monster VII | Huge elementals and big outsiders. **sum** | {SM.format(n=7, r='VII')}
2 | Cure Moderate Wounds, Mass | Party healing. **heal** |
2 | Temporary Resurrection | A dead ally fights for a short while. **heal** |
''')
    c.spells(8, f'''
5 | Irresistible Dance | Touch: the target dances for 1d4 + 1 rounds (Will: 1 round), with –4 AC and –10 Reflex, and can do nothing else. **ench** |
5 | Power Word Stun | Stuns a creature with 150 hit points or fewer, no save. **ctrl** |
5 | Moment of Prescience | A big insight bonus on one roll. *Self*. **buff** |
4 | Mind Blank | Immune to mind-affecting and divination. **buff** |
4 | Maze | Removes a foe for rounds, no save. **ctrl** |
4 | Horrid Wilting | 1d6 a level to everyone in the area. **blast** |
4 | Demand | Sending plus suggestion at any distance. **ench** |
4 | Charm Monster, Mass | Charm many creatures. **ench** |
3 | Trap the Soul | Imprisons a creature in a gem. **curse** |
3 | Antipathy | Keeps a creature type out of an area. **ctrl** |
3 | Clone | A spare body for when you die. **util** |
3 | Resurrection | Returns the dead with full hit points. **heal** |
3 | Symbol of Death | A death trap. **curse** |
3 | Cure Serious Wounds, Mass | Party healing. **heal** |
3 | Summon Monster VIII | Elder elementals. **sum** | {SM.format(n=8, r='VIII')}
''')
    c.spells(9, f'''
5 | Dominate Monster | Control any creature for a day a level. **ench** |
5 | Foresight | You or an ally can't be surprised and gains +2 on AC and Reflex. **buff** |
4 | Power Word Kill | Kills a creature with 100 hit points or fewer, no save. **curse** |
4 | Hold Monster, Mass | Hold monster on a group. **ench** |
4 | Wail of the Banshee | Mass death effect. **blast** |
4 | Heroic Invocation | +4 morale on attacks and damage, temporary hit points and immunity to fear and charm for the party. **buff** |
4 | Polar Midnight | 5d6 cold and 1d6 Dex damage a round in an area. **blast** |
3 | Massacre | A line that kills low-HD creatures. **blast** |
3 | Storm of Vengeance | A storm of acid, lightning and hail. **blast** |
3 | Cure Critical Wounds, Mass | Party healing. **heal** |
3 | Summon Monster IX | The strongest summons. **sum** | {SM.format(n=9, r='IX')}
''')
