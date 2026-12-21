"""Mesmerist tome: spells 0 to 6th. Rated spells first at each level, then every other spell on the mesmerist list by name.

Every rated name was checked against the mesmerist list in builder-ref (bq.py spells --class mesmerist --level N); the level each
spell sits at on that list is the level it is rated at. Notes were written from each spell's text in builder-ref."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'Psychic casting, choosing spells known, and every spell on the mesmerist list', key='spells')
    c.bottom('Spend most spells known on Will-save control that your stare makes land: [[Hideous Laughter]] and [[Sleep]] at 1st, [[Hold Person]] '
             'and [[Hypnotic Pattern]] at 2nd, [[Confusion]] at 3rd, [[Dominate Person]] and [[Hold Monster]] at 4th, [[Feeblemind]] and [[Mind Fog]] '
             'at 5th, [[Irresistible Dance]] at 6th. Keep one or two answers for mindless foes ([[Glitterdust]], [[Grease]], [[Shadow Conjuration]]) '
             'and one defence ([[Mirror Image]], [[Displacement]], [[Invisibility, Greater|greater invisibility]]).')
    c.callout('note', 'Psychic spellcasting in short',
              'Mesmerist spells are psychic spells: thought and emotion components replace verbal and somatic ones, and material components are unchanged. '
              'The reference files show what that means: a thought component raises concentration DCs (the exact increase is not quoted); you can\'t cast while under a fear or non-harmless emotion effect (an official '
              'FAQ says the shaken condition from Intimidate counts). Silence, gags and manacles don\'t stop you; fear does. [[Intuitive Spell]] and '
              '[[Logical Spell]] remove one component type for +1 level. Your 0-level spells are knacks: cast at will. You learn 2nd-level spells at '
              f'4th and each new spell level every three levels; a new spell known can be swapped at 5th and every 3 levels. Armor and the occult skill '
              f'unlocks are not covered in the reference files: Ask Your GM #{ask["psychic"]}.')
    c.callout('tip', 'Choosing spells known',
              'A mesmerist knows few spells (two to six per level), so each must work in most fights. Prefer one strong single-target control spell '
              'and one area control spell per level, plus one defence. Buy situational spells as scrolls and wands: Use Magic Device is a class skill '
              'and Charisma-based. Spells that depend on the target\'s mind (charms, compulsions, fear, phantasms) fail against undead, constructs, '
              'oozes and vermin unless you have [[Psychic Inception]] or are a [[Spirit Walker]].')
    c.p('Each level starts with the rated spells, best first; the rest of the mesmerist list at that level follows by name with a link to its rules. '
        'Tags in the notes: **ench** enchanter, **ill** illusionist, **sup** support and trick paths, **face** social and spy paths, **fight** feint '
        'and weapon paths.', 'small')

    c.spells(0, '''
4 | Daze | One humanoid of 4 HD or fewer loses its action, at will. Strong for the first levels, useless later. **ench** |
4 | Detect Magic | Finds auras and items. You will cast it every day. |
4 | Prestidigitation | Small conveniences and a cover for a face or spy. **face** |
3 | Message | Silent talk across the battlefield or the ballroom. **face** |
3 | Mage Hand | Fetch keys and spring traps from range. |
3 | Unwitting Ally | A foe counts as your ally for flanking for a round (Will negates). Sets up a rogue. **fight** |
3 | Ghost Sound | Cheap distractions. **ill** |
3 | Read Magic | Read scrolls of the spells you don\'t know. |
2 | Light | Light without a torch. |
2 | Lullaby | –5 Perception and –2 Will against sleep. Pairs with [[Sleep]] and [[Deep Slumber]]. |
2 | Dancing Lights | Light at range, or a fake torch bearer. **ill** |
2 | Detect Psychic Significance | Spots strong psychic auras for occult investigations. |
2 | Bleed | Keeps a dying foe dying. |
1 | Flare | Dazzles one creature (Fort negates). |
1 | Touch of Fatigue | Touch, Fortitude negates. |
''')
    c.spells(1, '''
5 | Hideous Laughter | Prone and helpless for rounds on one foe, as a 1st-level spell for you. Your stare makes it land. **ench** |
5 | Sleep | Ends low-level fights; mental potency raises its HD cap. Falls off after 5th level. **ench** |
4 | Color Spray | Unconscious, blind and stunned against low-HD groups, and mental potency moves the HD bands up. Illusion, so it isn\'t mind-affecting. **ill** |
4 | Grease | No spell resistance, no mind: works on the foes your charms can\'t touch. |
4 | Command | One word, one round, at 1st level: "fall", "flee", "drop". **ench** |
4 | Confusion, Lesser | One round of confusion, no HD cap. A cheap opener on your stare target. **ench** |
3 | Charm Person | A friend for hours. Social, and a way to end a fight before it starts. **face** |
3 | Silent Image | Walls, fake allies, fake floors. **ill** |
3 | Disguise Self | Change your look for minutes a level. **face** |
3 | Vanish | A short invisibility at 1st level. |
3 | Ill Omen | The target rolls twice and takes the worse on its next d20 roll (more rolls every 5 levels), no save. Then hit it with a save spell. **ench** |
3 | Forbid Action | Bans one action (attack, move, cast) for a round. **ench** |
3 | Murderous Command | The target attacks its nearest ally on its turn. **ench** |
3 | Unprepared Combatant | –4 initiative and Reflex for rounds. **ench** |
3 | Remove Fear | Ends fear on a group and protects against it. Fear stops your casting, so keep it ready. **sup** |
3 | Anticipate Peril | A bonus on the next initiative roll for an ally. **sup** |
2 | Hypnotism | Fascinates low-HD creatures; mental potency adds HD. Social more than combat. **face** |
2 | Bungle | –20 on the target\'s next attack or check, 10 HD or fewer. |
2 | Blurred Movement | Concealment while you move. |
2 | Obscuring Mist | Cuts sight lines. |
2 | Ray of Enfeeblement | Strength penalty by ray, for a non-mind answer. |
2 | Remove Sickness | Suppresses nausea and sickness. **sup** |
2 | Expeditious Retreat | Speed for escaping. |
2 | Paranoia | The target treats everyone as an enemy and takes attacks of opportunity on all of them. **ench** |
2 | Memory Lapse | The target forgets the last round. Spy work. **face** |
2 | Comprehend Languages | Read and understand any language. Scroll it. |
2 | Unseen Servant | Chores and trap-poking. |
2 | Cause Fear | Frightens one weak foe for a few rounds (Will partial). **ench** |
2 | Doom | Shaken, no HD cap (Will negates). Stacks with your stare for a fear build. **ench** |
2 | Bane | Enemies nearby take –1 on attacks and on saves against fear. |
2 | Ventriloquism | Throw your voice. **face** |
2 | Magic Aura | Disguise an item\'s aura. **face** |
''')
    c.spells(2, '''
5 | Hold Person | Paralysis on a humanoid: allies kill it with coup de grace. With the stare, the classic mesmerist win. **ench** |
5 | Hypnotic Pattern | Fascinates 2d4 + caster level (up to 10) HD of creatures, and mental potency adds more. An illusion that is still mind-affecting. **ill** |
5 | Mirror Image | The best defence below 4th level. |
5 | Glitterdust | Blinds a group and reveals invisible foes; no spell resistance and works on mindless foes. |
4 | Invisibility | Scouting, escape, a free opening attack. **face** |
4 | Suggestion | One reasonable course of action for hours. Ends fights and opens doors. **face** |
4 | Daze Monster | One creature of 6 HD or fewer loses its turn; works on any type. **ench** |
4 | Castigate | Cowering on a failed save (a new save each round), shaken for a round on a success. The nightmare bold stare makes it land. **ench** |
4 | Restoration, Lesser | Removes ability damage and fatigue: the closest the list has to healing. **sup** |
3 | Blur | 20% concealment for minutes. |
3 | Oppressive Boredom | The target must save again before each action or lose it, until it saves. No HD cap. **ench** |
3 | Babble | Nauseated and babbling for the duration, and creatures within 30 ft. that hear it can be fascinated. **ench** |
3 | Calm Emotions | Stops a rage or a fight; suppresses fear on your allies. **sup** |
3 | Haunting Mists | An illusory mist that blocks sight beyond 5 ft. and harms those inside who fail a save. **ill** |
3 | Mad Hallucination | –2 on Will saves, caster level checks and Int and Wis skill checks; stacks with your stare. **ench** |
3 | Eagle\'s Splendor | +4 Cha for you or the party face. **sup** |
3 | Cat\'s Grace | +4 Dex for the fighter or archer. **sup** |
3 | Alter Self | Darkvision, a climb or swim speed and a +2 to Str or Dex. **fight** |
3 | Silence | Shuts down verbal casters; you don\'t care, your spells have no verbal component. |
3 | Minor Image | Silent image with sound. **ill** |
3 | Tongues | Speak with anything. **face** |
3 | Detect Thoughts | Read surface thoughts. **face** |
2 | Scare | Frightens several low-HD foes. |
2 | Rage | Morale bonuses for the barbarian-minded party. **sup** |
2 | Euphoric Cloud | A fog cloud that fascinates living creatures inside (Fortitude). |
2 | Misdirection | Fools divinations on you. **face** |
2 | Pyrotechnics | Blinding fireworks or smoke from a fire. |
2 | Levitate | Moves one creature or object up and down. |
2 | Enthrall | Captivates a crowd that listens to you. **face** |
2 | Locate Object | Find a lost item. |
2 | Whispering Wind | Send a message on the wind. **face** |
2 | Hold Animal | Hold Person for animals. **ench** |
''')
    c.spells(3, '''
5 | Confusion | Area confusion for rounds a level. Your stare target saves at –3. **ench** |
5 | Displacement | 50% miss chance on you or an ally. **sup** |
4 | Deep Slumber | Sleep for 10 HD (more with mental potency). **ench** |
4 | Dispel Magic | Removes buffs and enchantments; every party needs one. |
4 | Charm Monster | Charm Person for any creature, for days. **face** |
4 | Crushing Despair | –2 on attacks, saves, checks and damage in a cone, no HD cap. **ench** |
4 | Fear | Panicked or shaken in a cone. A fear stack opens with this. **ench** |
4 | Synaptic Pulse | Stuns every creature around you for a round (Will negates). Your allies too, so step away first. **ench** |
4 | Invisibility Sphere | The whole party invisible. **sup** |
3 | Major Image | A sound-and-light illusion that lasts 3 rounds past concentration. **ill** |
3 | Hostile Levitation | Lifts a foe out of reach. |
3 | Glibness | +20 on Bluff to convey lies. Stacks with consummate liar for absurd numbers. **face** |
3 | Seek Thoughts | Find who is thinking of a topic. **face** |
3 | Bestow Curse | A permanent curse; enigmas deliver it by touch treatment. |
3 | Vampiric Touch | Touch damage and temporary hit points. **fight** |
3 | Ray of Exhaustion | Exhausted or fatigued, Fort partial. A non-mind option. |
3 | Remove Curse | Remove one curse. Scroll it. **sup** |
3 | Nondetection | Hides you from divinations for hours. **face** |
3 | Geas, Lesser | A task on a low-HD creature for days. **face** |
3 | Clairaudience/Clairvoyance | Scout a room unseen. |
3 | See Invisibility | Answer invisible foes. |
3 | Overwhelming Grief | One foe takes no actions and loses its Dex bonus (a new save each round). **ench** |
3 | Shadow Enchantment | Casts a lower enchantment from another list, partly real. **ill** |
2 | False Life, Greater | Temporary hit points for hours. |
2 | Fearsome Duplicate | A larger, menacing double of you to send and speak through. **ill** |
2 | Sending | Talk to an ally anywhere. **face** |
2 | Scrying | Spy on a creature from afar. **face** |
2 | Remove Blindness/Deafness | Cures blindness from foes\' spells. **sup** |
2 | Tongues, Communal | Tongues for the party. **face** |
2 | Isolate | The target becomes invisible and silent to its own allies, so they can\'t aid or heal it. **ench** |
''')
    c.spells(4, '''
5 | Dominate Person | A humanoid serves you for days. The mesmerist\'s signature spell. **ench** |
5 | Hold Monster | Hold Person for any living creature. **ench** |
5 | Invisibility, Greater | Invisible while you attack and cast. |
4 | Shadow Conjuration | Many sorcerer/wizard conjurations at partial strength: [[Grease]], [[Web]], [[Black Tentacles]], summons. Covers mindless foes. **ill** |
4 | Phantasmal Killer | A Will save then a Fortitude save or die. Two saves, your stare helps the first. **ill** |
4 | Daze, Mass | Daze on a group for a round. **ench** |
4 | Dimension Door | The escape spell. |
4 | Freedom of Movement | Grapples and paralysis don\'t stop you. **sup** |
4 | Break Enchantment | Removes curses and enchantments. Touch treatment does this at 14th. **sup** |
4 | Restoration | Removes ability drain and negative levels. **sup** |
4 | Solid Fog | Slows and blinds an area, no mind needed. |
4 | Charm Person, Mass | Charm a crowd. **face** |
4 | Command, Greater | Command on a group for several rounds. **ench** |
3 | Modify Memory | Rewrite five minutes of memory. **face** |
4 | Synapse Overload | 1d6 electricity per caster level (up to 15d6) with no save for damage, and staggered for a minute (Fort negates). The list\'s best damage spell. |
3 | Synaptic Pulse, Greater | Stuns creatures around you for 1d4 rounds (sickened on a save). Allies too. **ench** |
3 | Mindwipe | Negative levels on a failed Will save. |
3 | Telepathy | Talk mind to mind with any creature. **face** |
3 | Dream | Send a message to anyone, anywhere, while they sleep. **face** |
3 | Shadowform | Foes must disbelieve (Will) before they can attack the target. **sup** |
3 | Forgetful Slumber | Deeper sleep on one creature of 10 HD or fewer, and it forgets the last 5 minutes. **ench** |
3 | Hallucinatory Terrain | Hide a camp or a path. **ill** |
3 | Illusory Wall | A permanent fake wall. **ill** |
3 | Locate Creature | Track a person. |
2 | Arcane Eye | An invisible scout. |
2 | Poison | 1d3 Con by touch. **fight** |
2 | Enervation | Negative levels by ray. |
2 | Telepathic Bond | A telepathic link for the whole party. **sup** |
2 | Detect Scrying | Know when you are watched. **face** |
2 | Nondetection, Communal | Nondetection for the party. **face** |
''')
    c.spells(5, '''
5 | Feeblemind | Int and Cha drop to 1: a caster is finished. Arcane casters save at –4. **ench** |
5 | Mind Fog | –10 on Wisdom checks and Will saves in a fog. Then your other spells land. **ench** |
4 | Mislead | Greater invisibility and a decoy figment of you. **ill** |
4 | Shadow Evocation | Sorcerer/wizard evocations at partial strength: a real blast for a mesmerist. **ill** |
4 | Suggestion, Mass | One suggestion to a group. **face** |
4 | Castigate, Mass | Castigate on several foes. **ench** |
4 | Possession | Take over a body. **ench** |
3 | Nightmare | 1d10 damage and fatigue from afar, and no arcane spells regained. |
3 | Shadow Walk | Fast travel through the Plane of Shadow. |
3 | Persistent Image | A long, scripted illusion. **ill** |
3 | Seeming | Disguise the whole party. **face** |
3 | Phantasmal Web | Entangling phantasm on a group. **ill** |
3 | Foe to Friend | An enemy\'s attack goes to a target you choose or is negated. **sup** |
3 | Waves of Fatigue | Fatigues every living creature in a cone. |
3 | Symbol of Sleep | A sleep trap. |
3 | Mind Swap | Swap bodies with a creature. |
2 | False Vision | Fools scrying on an area. **face** |
2 | Passwall | A hole through a wall. Scroll it. |
2 | Prying Eyes | Many scouting eyes. |
2 | Mage\'s Private Sanctum | Blocks spying on a room. **face** |
2 | Secret Chest | Hide gear on the Ethereal Plane. |
2 | Mirage Arcana | Disguise an area, buildings and all. **ill** |
''')
    c.spells(6, '''
5 | Irresistible Dance | Dances, with no save to avoid the first round, AC and Reflex penalties. **ench** |
5 | Hold Person, Mass | Hold Person on a group. **ench** |
4 | Eyebite | Sicken, panic or put to sleep one creature a round for rounds. **ench** |
4 | Insanity | Permanent confusion. **ench** |
4 | Charm Monster, Mass | A crowd of friends. **face** |
4 | Invisibility, Mass | Hide an army or the party. **sup** |
4 | True Seeing | See through illusions and invisibility. |
4 | Shadow Enchantment, Greater | Casts a lower enchantment from any list, partly real. **ill** |
3 | Project Image | Cast through a projected double. **ill** |
3 | Geas/Quest | A long command. **face** |
3 | Veil | Disguise many creatures. **face** |
3 | Programmed Image | A triggered illusion. **ill** |
3 | Permanent Image | A lasting scene. **ill** |
4 | Overwhelming Presence | Foes that fail fall prostrate and helpless for rounds. **ench** |
3 | Power Word Blind | Blinds without a save. |
3 | Waves of Exhaustion | Exhausts a cone. |
3 | Song of Discord, Greater | Turns a group against itself. **ench** |
2 | Demand | Sending plus suggestion. **face** |
2 | Getaway | A prepared group escape. |
2 | Scrying, Greater | Longer, faster scrying. **face** |
2 | False Vision, Greater | Stronger protection against scrying. **face** |
2 | Symbol of Persuasion | A trap that charms. |
''')
    c.table(['Level', 'Lock down one foe', 'Control a group', 'Protect the party', 'Words and secrets'], [
        ['1st', 'Hideous Laughter, Command', 'Sleep, Color Spray, Grease', '-', 'Charm Person'],
        ['2nd', 'Hold Person, Daze Monster', 'Hypnotic Pattern, Glitterdust', 'Mirror Image, Lesser Restoration', 'Suggestion, Invisibility'],
        ['3rd', 'Charm Monster, Crushing Despair', 'Confusion, Deep Slumber, Fear', 'Displacement, Invisibility Sphere', 'Dispel Magic'],
        ['4th', 'Dominate Person, Hold Monster', 'Mass Daze, Greater Command, Solid Fog', 'Freedom of Movement, Break Enchantment', 'Mass Charm Person'],
        ['5th', 'Feeblemind, Possession', 'Mind Fog, Mass Castigate', 'Mislead', 'Mass Suggestion'],
        ['6th', 'Eyebite, Insanity', 'Irresistible Dance, Mass Hold Person, Overwhelming Presence', 'Mass Invisibility, True Seeing', 'Mass Charm Monster, Geas/Quest'],
    ], [0.07, 0.22, 0.27, 0.24, 0.20], title='Top spells by job')
