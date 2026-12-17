"""Psychic tome: spells 0 to 9th. Rated spells first at each level, then every other spell on the psychic list by name.

Every rated name was checked against the psychic list in builder-ref (bq.py spells --class psychic --level N); the level each spell
sits at on that list is the level it is rated at. Notes were written from each spell's text in builder-ref. The psychic list has no
fireball, lightning bolt, grease, glitterdust or web: psychic damage is mind thrust, psychic crush and force."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 9th Level', 'The psychic list: the spells worth a slot rated, the rest listed', key='spells')
    c.bottom('Control first: [[Color Spray]], [[Hold Person]], [[Id Insinuation I|id insinuation]], [[Synaptic Pulse]], [[Slow]], [[Black '
             'Tentacles]], [[Confusion]], [[Hold Monster]], [[Feeblemind]], [[Mind Fog]], [[Insanity]], [[Dominate Monster]]. Then defence and '
             'mobility ([[Shield]], [[Mirror Image]], [[Displacement]], [[Dimension Door]], [[Teleport]], [[Mind Blank]]) and the mind thrust '
             'family for damage. You know few spells: pick ones you will cast every day, and let the undercast families cover several levels.')
    c.callout('note', 'Choosing spells known',
              'A psychic knows about as many spells as a sorcerer. Your discipline adds nine, so check its list before you pick: a Lore psychic '
              'gets dispel magic and moment of prescience free, a Self-Perfection psychic haste and freedom of movement. An undercast spell '
              f'(mind thrust, ego whip, psychic crush, thought shield, mental barrier) covers every lower version, and learning a higher one lets '
              f'you swap the lower ones you know (Ask Your GM #{ask["undercast"]}). Leave situational spells (water breathing, tongues) to scrolls '
              'and wands of psychic spells, and to party members. Many of your best spells are mind-affecting: keep one or two that hit undead '
              'and constructs (black tentacles, telekinesis, wall of force, disintegrate) or take [[Will of the Dead]].')
    c.p('Each level starts with the rated spells, best first; the rest of the psychic list at that level follows by name with a link to its rules. '
        'Tags: **ctrl** control, **blast** damage, **tk** telekinetic or force, **def** defence, **buff** buff, **move** mobility, **info** '
        'information, **face** social. "Mind" marks a mind-affecting spell that undead, constructs and vermin ignore.', 'small')

    c.spells(0, '''
4 | Detect Magic | Finds auras and items. You will cast it every day. **info** |
4 | Mage Hand | Fetch keys and spring traps from range. **tk** |
4 | Telekinetic Projectile | Throw a 5-lb. object for 1d6 at range (a normal ranged attack): your at-will attack. **tk** **blast** |
3 | Message | Silent talk across the room, until telepathic bond at 9th. |
3 | Prestidigitation | A dozen small chores. |
3 | Daze | One humanoid of 4 HD or fewer loses its action. Strong for three levels. Mind. **ctrl** |
3 | Resistance | +1 on saves for a minute. |
3 | Stabilize | Saves a dying ally at range: you have no healing. |
3 | Light | Light without a torch. |
2 | Detect Psychic Significance | Spots strong psychic auras. **info** |
2 | Ghost Sound | Cheap distractions. |
2 | Mending | Repairs gear. |
2 | Virtue | 1 temporary hit point for a minute. |
2 | Sift | Search an area from 30 ft. away with Perception. **info** |
2 | Read Magic | Read scrolls and magical writing. |
2 | Dancing Lights | Light that moves where you want it. |
1 | Bleed | Keeps a dying foe dying. |
1 | Lullaby | –5 on Perception and –2 on Will against sleep. Mind. |
''')
    c.spells(1, '''
5 | Shield | +4 shield AC and immunity to magic missile for minutes a level. The d6 caster's best defence. **def** |
4 | Color Spray | A 15-ft. cone: unconscious, blind and stunned against low-HD foes, no attack roll. Ends 1st-level fights. **ctrl** |
4 | Sleep | Puts several low-HD foes to sleep. Strong for three levels. Mind. **ctrl** |
4 | Mind Thrust I | 1d6 a level (max 5d6), Will half, close range. The family goes to mind thrust VI (20d8): learn the highest you can and undercast the rest. Divination, mind. **blast** |
4 | Mage Armor | +4 armor AC for hours. You can't wear armor. **def** |
4 | Remove Fear | Suppresses fear on up to one creature a level for 10 minutes, and +4 against fear. Fear stops your emotion components: carry it, or have an ally carry it. **def** |
4 | Murderous Command | The target attacks its nearest ally on its next turn (Will negates). Mind. **ctrl** |
4 | Enlarge Person | Large size and reach for the party fighter. **buff** |
3 | Ear-Piercing Scream | 1d6 sonic per 2 levels and dazed for 1 round (Fortitude half, no daze). One of the few 1st-level damage spells that also controls. **blast** |
3 | Charm Person | A friend for hours. Mind. **face** |
3 | Command | One word, one round. Mind. **ctrl** |
3 | Forbid Action | Bans attacking, moving or casting for 1 round (Will negates). Mind. **ctrl** |
3 | Hypnotism | Fascinates low-HD creatures and makes them easier to sway. Mind. **face** |
3 | Confusion, Lesser | One creature confused for 1 round. Mind. **ctrl** |
3 | Ill Omen | No save: the target rolls its next d20 twice and takes the worse (more rolls at 5th, 10th). Cast before your hold person. **ctrl** |
3 | Unprepared Combatant | –4 initiative and Reflex. Before a fight or before an ally's Reflex spell. Mind. |
3 | Abjuring Step | Two 5-foot steps a round and cast without provoking. A caster's escape. **def** |
3 | Silent Image | Walls, fake allies and fake floors. |
3 | Vanish | A short invisibility at 1st level. **def** |
3 | Anticipate Peril | An ally gets a bonus on its next initiative roll. **buff** |
3 | Heightened Awareness | +2 Perception and trained Knowledges; dismiss it for a bonus on initiative. **info** |
3 | Burst of Insight | Immediate action: +8 to Int, Wis or Cha for one roll, then dazed for 1 round. Saves a failed Will save. **def** |
3 | Stunning Barrier | +1 AC and saves, and the first creature to hit you in melee is stunned for 1 round (Will negates). **def** |
3 | Feather Fall | Immediate action: saves the party from a fall. |
3 | Expeditious Retreat | +30 ft. speed for minutes a level. **move** |
3 | Liberating Command | Immediate action: a free Escape Artist check for a grappled ally. |
3 | Bungle | –20 on the target's next attack or check (10 HD or fewer). Mind. **ctrl** |
3 | Magic Missile | Never misses: 1d4+1 force per missile. Breaks concentration and hits incorporeal foes. **tk** **blast** |
2 | Disguise Self | Change your look for minutes a level. **face** |
2 | Comprehend Languages | Read and understand any language. Scroll it. **info** |
2 | Unseen Servant | Chores and trap-poking. |
2 | Identify | +10 on Spellcraft to identify items. **info** |
2 | Floating Disk | Carries loot and the downed fighter. |
2 | Entropic Shield | 20% miss chance against ranged attacks. **def** |
2 | Lock Gaze | The target can look only at you, so your allies gain concealment against it. Mind. |
2 | Psychic Reading | A Sense Motive check reveals facts about a person, even through disguise. **info** **face** |
2 | Mindlink | Teach an ally 10 minutes of information instantly. **info** |
2 | Cause Fear | Frightens one weak foe. Mind. |
''')
    c.spells(2, f'''
5 | Mirror Image | 1d4 + 1 per 3 levels images: the best 2nd-level defence. **def** |
4 | Hold Person | Paralyzes a humanoid (Will negates, a new save each round). With overpowering mind, a fight-ender. Mind. **ctrl** |
4 | Id Insinuation I | Confused while you concentrate, plus 1 round (Will negates). Higher versions take more targets. Mind. **ctrl** |
4 | Invisibility | Scouting, escape and the first spell of an ambush. **def** |
4 | Hideous Laughter | Prone and helpless with laughter (Will negates). Mind. **ctrl** |
4 | Blindness/Deafness | Permanent blindness on a failed Fortitude save. Not mind-affecting, so it works on undead with eyes. **ctrl** |
3 | Hypnotic Pattern | Fascinates a group while you concentrate. Mind. **ctrl** |
3 | Suggestion | A reasonable course of action for hours. Mind. **face** |
3 | Mind Thrust II | 1d8 a level, max 5d8. Worth it only until mind thrust III. **blast** |
3 | Daze Monster | Dazes any creature of 6 HD or fewer for 1 round. Mind. **ctrl** |
3 | Mental Barrier I | Immediate action: +4 shield AC for 1 round. Higher versions add more. **def** |
3 | Thought Shield I | Immediate action: +4 on Will saves against mind-affecting effects for 1 round. **def** |
3 | Thought Worm I | –2 on Will saves against all mind-affecting effects. Cast before your big enchantment. Mind. **ctrl** |
3 | Inflict Pain | –4 on attacks, skills and ability checks (Will: 1 round only). Mind. **ctrl** |
3 | Anticipate Thoughts | +2 insight AC against one foe, and on attacks and damage against it if it fails its Will save. **def** |
3 | Hypercognition | Knowledge and Int checks at once with a caster-level insight bonus. **info** |
3 | See Invisibility | Answers invisible foes. **info** |
3 | Resist Energy | Energy resistance 10 for 10 minutes a level. **def** |
3 | Levitate | Up and down; out of reach of melee brutes. **move** |
3 | False Life | Temporary hit points for hours. **def** |
3 | Alter Self | Disguise with abilities: darkvision, a swim speed. **face** |
3 | Cat's Grace | +4 Dex: AC and initiative for yourself. **buff** |
3 | Bull's Strength | +4 Str for the party fighter. **buff** |
3 | Protection from Arrows | DR 10/magic against ranged weapons. **def** |
3 | Rope Trick | A safe rest in an extradimensional space. **def** |
3 | Calm Emotions | Ends rage and fear in an area while you concentrate. Mind. |
3 | Paranoia | The target treats everyone as an enemy and makes attacks of opportunity on all. Mind. **ctrl** |
3 | Twisted Space | The target's melee attacks go to a random creature it threatens until your next turn. **ctrl** |
3 | Pain Strike | 1d6 nonlethal a round and sickened (Fortitude negates). **blast** |
2 | Telekinetic Strikes | +1d4 force on an ally's unarmed or natural attacks for minutes a level. **tk** **buff** |
2 | Mad Hallucination | –2 on Will saves and Int and Wis skills. Stacks with thought worm before a big spell. Mind. |
2 | Augury | Weal or woe for a plan. **info** |
2 | Fox's Cunning | +4 Int: higher DCs for the spells you cast while it lasts. **buff** |
2 | Darkvision | For a party with humans. |
2 | Knock | Opens doors. |
2 | Instant Armor | Summoned armor for a melee ally. |
2 | Locate Object | Finds an object. **info** |
2 | Silence | Shuts down verbal casters. Your own spells have no verbal components. **ctrl** |
2 | Shatter | Breaks objects and hurts crystal creatures. |
2 | Object Reading | Psychometry on an item. **info** |
2 | Share Memory | Share or swap a memory with a willing target. **info** |
2 | Zone of Truth | Interrogation. **face** |
2 | Seek Thoughts | Scan surface thoughts for one question across an area. **info** |
1 | Instigate Psychic Duel | Starts a psychic duel. The duel rules aren't in the reference files. | ask={ask["duel"]}
''')
    c.spells(3, '''
5 | Haste | An extra attack and +1 attack and AC for the party, every round. The best buff of the level. **buff** |
5 | Slow | Staggered, –1 attack and AC, half speed on several foes. Not mind-affecting. **ctrl** |
5 | Dispel Magic | Counters spells and strips buffs. Every caster needs it. |
4 | Synaptic Pulse | A 30-ft. spread centered on you stuns everything for 1 round (Will negates), allies included. Pair with Selective Spell or use it when you are surrounded. Mind. **ctrl** |
4 | Fly | Fly speed 60 ft. Flight solves half the fights at this level. **move** |
4 | Displacement | 50% miss chance on you or an ally. **def** |
4 | Heroism | +2 on attacks, saves and skills for 10 minutes a level. Morale bonus. **buff** |
4 | Deep Slumber | Sleep for creatures of up to 10 HD. Mind. **ctrl** |
4 | Debilitating Pain | Stunned on a failed save, dazed for 1 round on a success: it does something either way. Mind. **ctrl** |
3 | Mind Thrust III | 1d8 a level, max 10d8. **blast** |
3 | Ego Whip I | –2 to a mental score and staggered for a round (Will: 1 round of penalty only). Weak until ego whip III. Mind. **ctrl** |
3 | Force Punch | Melee touch: 1d4 force a level (max 10d4) and a push. Pairs with Warp's rift reach or Reach Spell. **tk** **blast** |
3 | Telekinetic Maneuver | A bull rush, disarm, grapple, trip or other maneuver at range with caster level + Int. **tk** **ctrl** |
3 | Ectoplasmic Snare | A ranged touch tendril that grapples or entangles; it reaches ethereal and incorporeal foes. **ctrl** |
3 | Daze, Mass | Dazes every creature of 4 HD or fewer in an area. Mind. **ctrl** |
3 | Clairaudience/Clairvoyance | Scout a room from afar. **info** |
3 | Tongues | Speak any language for 10 minutes a level. **face** |
3 | Arcane Sight | See auras and spellcasting at a glance. **info** |
3 | Major Image | An illusion with sound and smell. |
3 | Ablative Barrier | +2 armor and the first 5 damage of each attack becomes nonlethal, for hours. **def** |
3 | Protection from Energy | Absorbs 12 points a level of one energy. **def** |
3 | Nondetection | Hides you from divinations. **def** |
3 | Rage | +2 Str and Con and +1 Will for willing allies (no casting for them). Mind. **buff** |
3 | Invisibility Sphere | The whole party invisible. **def** |
3 | Blink | 50% miss chance, but your own attacks and spells can fail too. **def** |
3 | Emotive Block | The target needs an emotion component for its spells and spell-like abilities, so a fear effect then stops them. Mind. |
3 | Id Insinuation II | Two creatures confused while you concentrate. Mind. **ctrl** |
3 | Synesthesia | Half speed, 20% miss chance and –4 AC and skills on one foe. Mind. **ctrl** |
3 | Hostile Levitation | Half speed, easy to bull rush, and growing penalties on its attacks. **ctrl** |
3 | Vampiric Touch | Touch damage that gives you temporary hit points. **blast** |
3 | Unadulterated Loathing | The target must stay 60 ft. from one creature or be nauseated. Protects the wizard from the brute. Mind. **ctrl** |
2 | Gaseous Form | Escape through cracks. **move** |
2 | Thought Shield II | Immediate action: +6 on Will saves against mind-affecting effects. **def** |
2 | Mental Barrier II | Immediate action: +6 shield AC for a round. **def** |
2 | Burst of Speed | +20 ft. speed and move through foes' spaces without provoking. **move** |
2 | Water Breathing | Party-wide, hours. |
2 | Speak with Dead | Questions for a corpse. **info** |
2 | Aura Sight | Sees alignment auras around you. **info** |
2 | Catatonia | A willing creature appears dead. |
2 | Reckless Infatuation | The target must stay near one creature or be staggered. Mind. |
2 | Isolate | The target becomes invisible and silent to its own allies. |
2 | Cognitive Block | The target needs a thought component, so its concentration DCs rise by 10. |
''')
    c.spells(4, '''
5 | Black Tentacles | Grapples everything in a 20-ft. radius. No save, no SR, not mind-affecting. **ctrl** |
5 | Dimension Door | Teleport 400 ft. + 40 ft. a level, with allies. Escape and rescue. **move** |
5 | Invisibility, Greater | Invisible while you attack and cast. **def** |
4 | Confusion | Confuses an area for rounds a level. Mind. **ctrl** |
4 | Freedom of Movement | Immune to grapples, paralysis and slowing. **def** |
4 | Telekinesis | Hurl objects, perform combat maneuvers or hold a foe, round after round. Not mind-affecting. **tk** **ctrl** |
4 | Fear | A cone of panic (Will: shaken). Mind. **ctrl** |
4 | Stoneskin | DR 10/adamantine. Pricey material component. **def** |
4 | Rainbow Pattern | Fascinates up to 24 HD of creatures while you concentrate. Mind. **ctrl** |
4 | Overwhelming Grief | No actions, –2 AC and no Dex (a new save each round). Mind. **ctrl** |
3 | Mind Thrust IV | 1d8 a level, max 15d8, fatigued on a failed save. **blast** |
3 | Ego Whip II | –4 to a mental score and staggered 1d4 rounds. Mind. **ctrl** |
3 | Id Insinuation III | Three creatures confused; you pick their first round's result. Mind. **ctrl** |
3 | Charm Monster | A friend of any type for days. Mind. **face** |
3 | Crushing Despair | –2 on attacks, damage, saves and checks in a cone. Mind. **ctrl** |
3 | Phantasmal Killer | Will, then Fortitude, or die. Two saves to beat. Mind. **blast** |
3 | Terrible Remorse | The target hurts itself each round until it saves. Mind. **ctrl** |
3 | Dimensional Anchor | Stops a foe teleporting away. |
3 | Shadow Step | Teleport between shadows. **move** |
3 | Resilient Sphere | Traps one foe (or protects one ally) in a force globe. **tk** **ctrl** |
3 | Scrying | Spy on a creature. **info** |
3 | Arcane Eye | An invisible scout. **info** |
3 | Mind Probe | Interrogation: answers from a creature's mind. **info** **face** |
3 | Globe of Invulnerability, Lesser | Blocks 3rd-level and lower spells. **def** |
3 | Spell Immunity | Immunity to a few named spells. **def** |
3 | Break Enchantment | Frees allies from curses, charms and petrification. |
3 | Shout | A cone of sonic damage and deafness. **blast** |
3 | Aura of Doom | A 20-ft. aura that shakes foes for 10 minutes a level. Mind. **ctrl** |
3 | Pain Strike, Mass | Pain strike on one target a level. **blast** |
3 | Telepathic Bond | Silent party talk; you get it free from 9th. **info** |
3 | False Life, Greater | More temporary hit points. **def** |
3 | Intellect Fortress I | Immediate action: suppresses emotion and fear effects within 20 ft. for 1 round. Lets you cast through fear. **def** |
2 | Locate Creature | Finds a creature. **info** |
2 | Thoughtsense | Detect conscious creatures within 60 ft. **info** |
2 | Enlarge Person, Mass | Enlarge for the whole front line. **buff** |
2 | Sending | Messages across worlds. |
2 | Dream | Messages in dreams. |
2 | Discern Lies | Spot lies. **face** |
2 | Coordinated Effort | Allies share one of your teamwork feats. **buff** |
2 | Divination | Advice for a plan. **info** |
2 | Geas, Lesser | Compels a weak creature for days. Mind. **face** |
2 | Mirror Transport | Step through one mirror and out of another. **move** |
2 | Hallucinatory Terrain | Disguise terrain. |
2 | Minor Creation | Creates simple objects. |
2 | Detect Scrying | Know when you are watched. **def** |
''')
    c.spells(5, '''
5 | Teleport | Travel hundreds of miles at once. **move** |
5 | Wall of Force | An unbreakable wall: splits fights, blocks breath weapons. Not mind-affecting. **tk** **ctrl** |
5 | Feeblemind | Int and Cha drop to 1: a caster is finished (casters take –4 on the save). Mind. **ctrl** |
4 | Dominate Person | A humanoid servant for days. Mind. **ctrl** |
4 | Hold Monster | Hold person for any creature. Mind. **ctrl** |
4 | Mind Fog | –10 on Will saves in a fog (Will negates). Then cast your enchantments. Mind. **ctrl** |
4 | Synapse Overload | Touch: 1d6 electricity a level (max 15d6) and staggered for 1 minute (Fortitude negates the stagger only). Use rift reach or Reach Spell. **blast** |
4 | Psychic Crush I | Will, then Fortitude, or drop to –1 hit points; damage on a made Fortitude save. Higher versions hit harder. Mind. **blast** |
4 | Burst of Force | 1d6 force a level (max 15d6) in a 20-ft. burst centered on you, Fortitude half, and a Reflex save or prone. **tk** **blast** |
4 | Overland Flight | Fly all day. **move** |
4 | True Seeing | Sees through illusions, invisibility and polymorph. **info** |
3 | Mind Thrust V | 1d8 a level, max 15d8, exhausted on a failed save. **blast** |
3 | Ego Whip III | –6 to a mental score and staggered 1d6 rounds. Mind. **ctrl** |
3 | Explode Head | Kills a creature of 20 hp or fewer; more damage and a save above that. **blast** |
3 | Etheric Shards | Invisible razors in an area that slow and cut everything passing through, even incorporeal foes. **ctrl** |
3 | Rend Body I | 1d6 a level (max 10d6), Fortitude partial, full-round casting. **tk** **blast** |
3 | Telepathy | Telepathy 100 ft.; free at 17th. **info** |
3 | Dismissal | Sends an outsider home. |
3 | Plane Shift | Planar travel, or banish a foe by touch. **move** |
3 | Contact Other Plane | Questions to a higher power. **info** |
3 | Major Creation | Creates objects. |
3 | Prying Eyes | A swarm of scouts. **info** |
3 | Possession | Take over a body. Mind. |
3 | Modify Memory | Rewrite a few minutes of memory. Mind. **face** |
3 | Suggestion, Mass | Suggestion on one target a level. Mind. **face** |
3 | Charm Person, Mass | Charm on several humanoids. Mind. **face** |
3 | Persistent Image | An illusion that needs no concentration. |
3 | Seeming | Disguise the whole party. **face** |
3 | Spell Resistance | Spell resistance 12 + caster level. **def** |
3 | Tower of Iron Will I | Immediate action: spell resistance 12 against psychic and mind-affecting effects for allies within 10 ft. **def** |
3 | Planar Binding, Lesser | Bargain with a called outsider. |
3 | Permanency | Make some spells permanent. |
3 | Suffocation | Fortitude each round or suffocate. **blast** |
3 | Interposing Hand | A force hand blocks one foe. **tk** **def** |
3 | Command, Greater | Command on several creatures for rounds. Mind. **ctrl** |
2 | Passwall | A passage through walls. **move** |
2 | Retrocognition | Visions of an area's past. **info** |
2 | Nightmare | Fatigue and damage through dreams. |
2 | False Vision | Fools scrying. **def** |
2 | Mage's Private Sanctum | A private room nothing can scry. **def** |
2 | Echolocation | Blindsight 40 ft. **info** |
2 | Waves of Fatigue | Fatigues everything in a cone, no save. **ctrl** |
2 | Fabricate | Turns raw materials into finished goods. |
2 | Mirage Arcana | Large terrain illusions. |
2 | Mind Swap | Swap minds with the target. Mind. |
2 | Intellect Fortress II | Immediate action: suppresses emotion and fear effects in 20 ft. for longer. **def** |
''')
    c.spells(6, '''
5 | Dispel Magic, Greater | Dispel several effects or an area. |
4 | Disintegrate | 2d6 a level (Fortitude: 5d6). Destroys walls of force. Not mind-affecting. **blast** |
4 | Mislead | Invisible and a decoy image. **def** |
4 | Contingency | A spell that fires when a condition is met. **def** |
4 | Globe of Invulnerability | Blocks 4th-level and lower spells. **def** |
4 | Cloak of Dreams | Living creatures that start their turn or end a move within 5 ft. of you save or sleep for 1 minute. Mind. **def** **ctrl** |
4 | Ethereal Jaunt | Go ethereal for a round a level. **move** **def** |
4 | Heroism, Greater | +4 on attacks, saves and skills and immunity to fear for minutes. Cast on yourself: your fear weakness is gone. **buff** **def** |
4 | Veil | Disguise the whole party as anything. **face** |
4 | Getaway | A swift-action teleport home for you and allies. Prepare the escape before the dungeon. **move** |
3 | Mind Thrust VI | 1d8 a level, max 20d8, exhausted and stunned on a failed save. **blast** |
3 | Ego Whip IV | –8 to a mental score and staggered 1d8 rounds. Mind. **ctrl** |
3 | Psychic Crush II | Psychic crush with more damage on a made save. Mind. **blast** |
3 | Battlemind Link | You and an ally share initiative and the better attack rolls. **buff** |
3 | Forceful Hand | A force hand that bull rushes. **tk** **ctrl** |
3 | Geas/Quest | A long command. Mind. **face** |
3 | Cat's Grace, Mass | +4 Dex for the party. **buff** |
3 | Bull's Strength, Mass | +4 Str for the party. **buff** |
3 | Bear's Endurance, Mass | +4 Con for the party. **buff** |
3 | Planar Binding | Bargain with a stronger outsider. |
3 | Planar Ally | Ask an outsider for help. |
3 | Animate Objects | Objects fight for you. |
3 | Psychic Surgery | Cures mental damage, insanity, confusion and fear, and removes enchantments. |
3 | Inflict Pain, Mass | Inflict pain on several foes. Mind. **ctrl** |
3 | Blade Barrier | A wall of blades. **ctrl** |
3 | Sonic Form | Become sound: hard to hit, and you deal sonic damage. **def** |
3 | Phobia | A permanent, crippling fear of one thing. Mind. |
2 | Find the Path | The way out. **info** |
2 | Legend Lore | Lore about a famous item or creature. **info** |
2 | Programmed Image | A triggered illusion. |
2 | Permanent Image | A permanent illusion. |
2 | Transformation | Fighter's BAB and buffs for yourself, but no spells. For Mutation Mind or Self-Perfection fun only. |
2 | Repress Memory | Make a creature forget. Mind. |
2 | Dream Travel | Travel through the Dimension of Dreams. **move** |
2 | Intellect Fortress III | Immediate action: longer emotion and fear suppression. **def** |
2 | Analyze Dweomer | Every property of an item. **info** |
2 | Subjective Reality | You treat one creature or object as an illusion and pass through it. |
2 | Tower of Iron Will II | Higher psychic spell resistance for allies near you. **def** |
''')
    c.spells(7, '''
5 | Mind Blank | Immune to mind-affecting effects and divination for a day. On yourself or the fighter. **def** |
5 | Teleport, Greater | Teleport anywhere without error. **move** |
5 | Forcecage | A prison of force, no save. **tk** **ctrl** |
4 | Insanity | Permanent confusion. Mind. **ctrl** |
4 | Hold Person, Mass | Hold person on several humanoids. Mind. **ctrl** |
4 | Spell Turning | Reflects spells back at the caster. **def** |
4 | Reverse Gravity | Foes fall up. Not mind-affecting. **ctrl** |
4 | Telekinetic Sphere | A resilient sphere you can move with telekinesis. **tk** **ctrl** |
4 | Project Image | Cast through an image of yourself from far away. **def** |
4 | Simulacrum | A loyal copy of a creature. |
4 | Limited Wish | Duplicate lower spells or bend reality a little. |
3 | Psychic Crush III | Psychic crush with more damage. Mind. **blast** |
3 | Ego Whip V | –10 to a mental score and staggered 1d10 rounds. Mind. **ctrl** |
3 | Ectoplasmic Eruption | 6d6 and entangled in a 30-ft. burst; drags ethereal and incorporeal creatures onto the Material Plane. **ctrl** |
3 | Waves of Ecstasy | Stunned for 1 round and staggered for the duration in a cone. Mind. **ctrl** |
3 | Phase Door | A passage through a wall only you use. **move** |
3 | Invisibility, Mass | A whole army invisible. **def** |
3 | Arcane Sight, Greater | Arcane sight that names every spell. **info** |
3 | Scrying, Greater | Scrying for hours. **info** |
3 | Banishment | Sends outsiders home. |
3 | Antimagic Field | Shuts off magic around you, your own included. |
3 | Power Word Blind | Blinds a creature with 200 hp or fewer, no save. **ctrl** |
3 | Waves of Exhaustion | Exhausts a cone, no save. **ctrl** |
3 | Finger of Death | 10 damage a level (Fortitude: 3d6 + level). **blast** |
3 | Grasping Hand | A force hand that grapples. **tk** **ctrl** |
3 | Fly, Mass | The whole party flies. **move** |
3 | Mage's Magnificent Mansion | A safe rest for the party. **def** |
3 | Deflection | Reflects missed attacks at the attacker. **def** |
3 | Repulsion | Creatures can't approach you. **def** |
3 | Walk through Space | Teleport in short hops as you move. **move** |
2 | Mage's Sword | A force sword that fights. **tk** |
2 | Sequester | Hide a creature or object. **def** |
2 | Vision | Legend lore, faster. **info** |
2 | Tower of Iron Will III | Higher psychic spell resistance near you. **def** |
''')
    c.spells(8, '''
5 | Moment of Prescience | A big insight bonus on one roll. A Lore psychic's free spell. **def** |
4 | Maze | Removes a foe for rounds; no save. **ctrl** |
4 | Power Word Stun | Stuns a creature with 150 hp or fewer, no save. **ctrl** |
4 | Irresistible Dance | Dance: no save to start. Mind. **ctrl** |
4 | Protection from Spells | +8 on saves against spells for several allies. **def** |
4 | Euphoric Tranquility | No attacks or casting and half speed. Mind. **ctrl** |
4 | Dimensional Lock | Stops teleportation in an area. **ctrl** |
4 | Mind Blank, Communal | Mind blank for the party. **def** |
4 | Temporal Stasis | Puts a creature in stasis. **ctrl** |
4 | Bilocation | Be in two places at once. |
3 | Charm Monster, Mass | Charm monster on many creatures. Mind. **face** |
3 | Demand | Sending with a suggestion. Mind. **face** |
3 | Possession, Greater | A stronger possession. Mind. |
3 | Discern Location | Finds anyone. **info** |
3 | Iron Body | Become iron: DR and immunities. **def** |
3 | Prismatic Wall | A layered wall of effects. **def** |
3 | Clenched Fist | A force fist that attacks. **tk** |
3 | Trap the Soul | Imprison a creature in a gem. |
3 | Binding | Imprison a creature. |
3 | Planar Binding, Greater | Bind a big outsider. |
3 | Scintillating Pattern | Confuses and stuns by HD. Mind. **ctrl** |
3 | Psychic Crush IV | Psychic crush with more damage. Mind. **blast** |
3 | Shout, Greater | A big sonic cone. **blast** |
3 | Etherealness | The party goes ethereal. **move** |
3 | Create Demiplane | A home plane. |
3 | Orb of the Void | A moving orb that gives negative levels. **blast** |
3 | Spell Immunity, Greater | Immunity to higher spells. **def** |
3 | Frightful Aspect | Large, DR, spell resistance and a fear aura. **def** |
3 | Song of Discord, Greater | Foes attack each other. Mind. **ctrl** |
2 | Screen | Hide an area from scrying. **def** |
2 | Sympathy | Creatures are drawn to an area. Mind. |
2 | Antipathy | Creatures avoid an area. Mind. |
2 | Refuge | A teleport-home item. **move** |
2 | Tower of Iron Will IV | Higher psychic spell resistance near you. **def** |
''')
    c.spells(9, '''
5 | Time Stop | 1d4+1 free rounds to set up. **def** |
5 | Wish | Anything a lower spell does, and more. |
5 | Foresight | Never surprised, +2 insight AC and Reflex. **def** |
5 | Dominate Monster | Dominate anything. Mind. **ctrl** |
4 | Mage's Disjunction | Strips magic from an area. |
4 | Hold Monster, Mass | Hold monster on several creatures. Mind. **ctrl** |
4 | Weird | Phantasmal killer on every foe. Mind. **blast** |
4 | Telekinetic Storm | 1d6 force a level (max 20d6), dazed and stunned in a 40-ft. burst around you (Fortitude half, no stun). Allies too. **tk** **blast** |
4 | Overwhelming Presence | Foes bow and are staggered. Mind. **ctrl** |
4 | Gate | Call an outsider or open a portal. |
4 | Divide Mind | Roll Will and Int twice, and cast a 5th-level or lower psychic spell as a swift action each round for a minute. |
4 | Akashic Form | If you die in the next 24 hours, come back with your recorded body. **def** |
3 | Psychic Crush V | Psychic crush with the most damage. Mind. **blast** |
3 | Power Word Kill | Kills a creature with 100 hp or fewer. |
3 | Wail of the Banshee | Kills creatures in an area (Fortitude negates). **blast** |
3 | Astral Projection | Safe planar adventuring. |
3 | Imprisonment | Entomb a creature. |
3 | Freedom | Undo imprisonment. |
3 | Microcosm | Traps up to 30 HD of minds in a mindscape; low-HD creatures get no save. **ctrl** |
3 | Implosion | Kill a creature each round. **blast** |
3 | Massacre | A 60-ft. line of death (Fortitude negates). **blast** |
3 | Crushing Hand | A force hand that crushes. **tk** |
3 | Psychic Image | Act through an intangible image of yourself. |
3 | Threefold Form | Bilocation with three bodies. |
3 | Heroic Invocation | +4 attack and damage, temporary hit points and immunity to fear and charm for allies. **buff** |
3 | Suffocation, Mass | Suffocation on several creatures. **blast** |
2 | Teleportation Circle | A lasting teleport gate. **move** |
2 | Dream Voyage | Travel through dreams. **move** |
2 | Interplanetary Teleport | Teleport to other worlds. **move** |
2 | Mind Swap, Major | A stronger mind swap. Mind. |
2 | Soul Bind | Hold a soul in a gem. |
2 | Tower of Iron Will V | Higher psychic spell resistance near you. **def** |
''')
