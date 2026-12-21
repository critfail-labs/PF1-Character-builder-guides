"""Psychic tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array costs 25 points before racial modifiers (checked by guidegen/checks.py). Discipline and archetype features were read from
each text in builder-ref; prestige class levels and requirements from each class's record and text. Discipline powers, amplifications
and discipline bonus spells are written in lower case on level lines, so the spell-level and feat checks never mistake them for a spell
or feat of the same name. The build checks credit prestige spellcasting only to arcane and divine classes, so the Loremaster path states
its real casting in words ("casts as a 20th-level psychic")."""

LEVELS_NOTE = ('Spell level N arrives at psychic level 1 for 1st and at level 2N – 2 after that (2nd at 4th, 3rd at 6th, up to 9th at '
               '18th). Discipline spells at 1st and every even level from 4th; discipline powers at 1st, 5th and 13th; amplifications at 1st, '
               '3rd, 7th, 11th, 15th and 19th (majors allowed from 11th). Feats at odd levels.')

HUMAN_CHA = 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 8, Cha 12.'
HUMAN_WIS = 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 12, Cha 8.'
ELF_CHA = 'Str 8, Dex 16 (14 + 2), Con 12 (14 – 2), Int 20 (18 + 2), Wis 8, Cha 12.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a psychic, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, discipline, archetype, traits, feats, amplifications and spells, then a level table from '
        '1st to 20th. Use it with the rated chapters: every linked name goes to its rating. Paths assume 25-point buy and official rules; scores '
        'include racial modifiers. ' + LEVELS_NOTE + ' Level tables name the spells known worth taking; fill the rest from [[ch:spells]]. Every '
        'path puts its ability increases into Intelligence unless it says otherwise. The teal EitR line says what changes if your table uses '
        'The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Mind Breaker', rating=5, tags=['controller', 'default'],
           pitch='The default psychic: a human controller who opens every fight with the spell that removes the most enemy actions, made '
                 'harder to resist by dark half (+1 DC) and overpowering mind (+1 to +3 Will DC). Dark half also makes you immune to fear, the '
                 'one thing that stops a psychic casting. Abomination\'s bonus list adds black tentacles, insanity and telekinetic storm.',
           online='1st ([[Color Spray]] and dark half); strong at 4th ([[Hold Person]]), 6th ([[Synaptic Pulse]], [[Slow]]) and 10th '
                  '([[Hold Monster]], [[Feeblemind]]).',
           round='Swift: dark half. Standard: the control spell with overpowering mind. Then mind thrust or a second control spell on whatever '
                 'is left. Immediate: mental barrier or thought shield when targeted.',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', HUMAN_CHA),
                  ('Discipline', '[[Abomination]] (Cha): dark half, morphic form, psychic safeguard.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Extra Amplification]], [[Improved Initiative]], '
                            '[[Persistent Spell]], [[Quicken Spell]], [[Spell Penetration]], [[Greater Spell Penetration]], '
                            '[[Expanded Phrenic Pool]], [[Toughness]].'),
                  ('Amplifications', '[[Overpowering Mind]], [[Relentless Casting]], [[Will of the Dead]], [[Synaptic Shock]], '
                                     '[[Dual Amplification]], [[Mimic Metamagic]].'),
                  ('Spells', '[[Color Spray]], [[Shield]], [[Hold Person]], [[Mirror Image]], [[Synaptic Pulse]], [[Slow]], [[Confusion]], '
                             '[[Dimension Door]], [[Hold Monster]], [[Feeblemind]], [[Dispel Magic, Greater|greater dispel magic]], '
                             '[[Hold Person, Mass|mass hold person]], [[Maze]], [[Dominate Monster]].')],
           levels=[(1, 'Spell Focus (enchantment), Extra Amplification (human); abomination: dark half; ray of enfeeblement; overpowering mind, relentless casting; Color Spray, Shield'),
                   (2, 'detect thoughts'), (3, 'Improved Initiative; will of the dead; Sleep'), (4, 'alter self; Hold Person'),
                   (5, 'Persistent Spell; morphic form; Mirror Image'), (6, 'excruciating deformation; Synaptic Pulse'),
                   (7, 'Greater Spell Focus (enchantment); amplification: defensive prognostication; Slow, Id Insinuation I'),
                   (8, 'black tentacles; Confusion'), (9, 'Extra Amplification: focused force; telepathic bond; Dimension Door'),
                   (10, 'explode head; Hold Monster'), (11, 'Quicken Spell; synaptic shock; Feeblemind, Mind Fog'), (12, 'repulsion; Dispel Magic, Greater'),
                   (13, 'Spell Penetration; psychic safeguard'), (14, 'insanity; Hold Person, Mass'),
                   (15, 'Greater Spell Penetration; dual amplification; Mind Blank'), (16, 'orb of the void; Maze'),
                   (17, 'Expanded Phrenic Pool; telepathy'), (18, 'telekinetic storm; Dominate Monster'),
                   (19, 'Toughness; mimic metamagic (Persistent Spell, Quicken Spell)'), (20, 'remade self: haste')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Rod of Metamagic, Persistent|Persistent rod]]', 'more persistent spells'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Runestone of Power]]', 'one more spell')],
           weak=['Dark half bars Int-based skills, and leaving it early needs a concentration check.', 'Mind-affecting spells fail against '
                 'constructs and most undead: keep black tentacles and force spells.', 'No pool refills: ration overpowering mind.'],
           eitr='Light Armor Proficiency comes free; a mithral chain shirt adds AC if your GM allows armored psychic casting.',
           ask=[ask['armor']], classes=[['Psychic', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Puppeteer', rating=5, tags=['controller', 'enchanter'],
           pitch='An enchanter whose discipline refills the pool every fight. Despair pushes a foe\'s save down by up to 4 just before your '
                 'spell, and a failed save gives the point back. Persistent hold person and confusion, then mind fog, maze and imprisonment.',
           online='1st (despair); strong at 4th ([[Hold Person]] with despair), 10th (mind fog) and 16th (maze).',
           round='Standard: hold person, confusion or hold monster with overpowering mind. Immediate: despair on the target\'s save (–1 to –4), '
                 'or on a foe\'s attack roll against an ally. Each failed roll refills your pool.',
           build=[('Race', '[[Half-Elf]]: a flexible +2, free Skill Focus, and 1/6 of an amplification as favored class.'),
                  ('Scores', HUMAN_CHA),
                  ('Discipline', '[[Sorrow]] (Cha): numb to the pain, despair, wave of gloom, fortress of sorrow.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Persistent Spell]], [[Improved Initiative]], '
                            '[[Extra Amplification]], [[Quicken Spell]], [[Spell Penetration]], [[Logical Spell]], [[Toughness]], '
                            '[[Greater Spell Penetration]].'),
                  ('Amplifications', '[[Overpowering Mind]], [[Relentless Casting]], [[Mindshield]], [[Will of the Dead]], [[Synaptic Shock]], '
                                     '[[Mimic Metamagic]], plus favored-class picks.'),
                  ('Spells', '[[Sleep]], [[Charm Person]], [[Hold Person]], [[Hideous Laughter]], [[Debilitating Pain]], [[Slow]], '
                             '[[Confusion]], [[Overwhelming Grief]], [[Dominate Person]], [[Hold Monster]], [[Geas/Quest]], [[Insanity]], '
                             '[[Irresistible Dance]], [[Dominate Monster]].')],
           levels=[(1, 'Spell Focus (enchantment), Skill Focus (Diplomacy) (free half-elf); sorrow: despair; sanctuary; overpowering mind; Sleep, Charm Person'),
                   (2, 'detect thoughts'), (3, 'Persistent Spell; relentless casting; Command'), (4, 'silence; Hold Person'),
                   (5, 'Improved Initiative; wave of gloom; Hideous Laughter'), (6, 'nondetection; Debilitating Pain'),
                   (7, 'Greater Spell Focus (enchantment); mindshield; Slow, Mirror Image'), (8, 'crushing despair; Confusion'),
                   (9, 'Extra Amplification: will of the dead; telepathic bond; Overwhelming Grief'), (10, 'mind fog; Dominate Person'),
                   (11, 'Quicken Spell; synaptic shock; Hold Monster'), (12, 'eyebite; Geas/Quest'), (13, 'Spell Penetration; fortress of sorrow'),
                   (14, 'sequester; Insanity'), (15, 'Logical Spell; mimic metamagic (Persistent Spell, Quicken Spell)'), (16, 'maze; Irresistible Dance'),
                   (17, 'Toughness; telepathy'), (18, 'imprisonment; Dominate Monster'), (19, 'Greater Spell Penetration; dual amplification'),
                   (20, 'remade self: haste')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Rod of Metamagic, Persistent|Persistent rod]]', 'persistent holds'),
                  ('[[Rod of Metamagic, Logical|Logical rod]]', 'cast through fear')],
           weak=['Despair is mind-affecting: immune foes ignore it and give nothing back.', 'Enchantment-heavy: carry force or plain damage for '
                 'undead and constructs.', 'Despair works only on a save against fear, not on every save: use it on attacks and checks, and '
                 'pair it with a fear spell.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']], classes=[['Psychic', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Agonist', rating=4, tags=['blaster'],
           pitch='A mind-blaster: mind thrust from 1st to 20d8, synapse overload and psychic crush, each followed by a swift-action painful '
                 'reminder that refills your pool. Defensive prognostication turns every mind thrust (a divination) into +2 or +4 AC, and '
                 'live on heals you from 5th.',
           online='1st ([[Mind Thrust I|mind thrust]] and painful reminder); strong at 5th (live on), 10th ([[Synapse Overload]], '
                  '[[Psychic Crush I|psychic crush]]) and 12th ([[Mind Thrust VI|mind thrust VI]]).',
           round='Standard: the biggest mind thrust that fits, with defensive prognostication. Swift: painful reminder on the same foe (5+ '
                 'damage refills a point). Against the undead or immune: force punch or burst of force.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/3 pool point as favored class.'),
                  ('Scores', ELF_CHA),
                  ('Discipline', '[[Pain]] (Cha): painful reminder, power from pain, live on, agonizing wound.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Mind Thrust I|mind thrust]]).'),
                  ('Feats', '[[Spell Focus]] (divination), [[Empower Spell]], [[Improved Initiative]], [[Extra Amplification]], '
                            '[[Dazing Spell]], [[Quicken Spell]], [[Spell Penetration]], [[Maximize Spell]], [[Greater Spell Penetration]], '
                            '[[Toughness]].'),
                  ('Amplifications', '[[Defensive Prognostication]], [[Relentless Casting]], [[Undercast Surge]], [[Will of the Dead]], '
                                     '[[Dispelling Pulse]], [[Mimic Metamagic]].'),
                  ('Spells', '[[Mind Thrust I]] to [[Mind Thrust VI|VI]], [[Ear-Piercing Scream]], [[Shield]], [[Mirror Image]], [[Force Punch]], '
                             '[[Haste]], [[Phantasmal Killer]], [[Dimension Door]], [[Burst of Force]], [[Psychic Crush I]] to V, [[Disintegrate]], '
                             '[[Weird]].')],
           levels=[(1, 'Spell Focus (divination); pain: painful reminder, power from pain; persuasive goad; defensive prognostication; Mind Thrust I, Shield'),
                   (2, 'detect thoughts'), (3, 'Empower Spell; relentless casting; Ear-Piercing Scream'), (4, 'pain strike; Mind Thrust II (swap later)'),
                   (5, 'Improved Initiative; live on; Mirror Image'), (6, 'vampiric touch; Mind Thrust III (swap Mind Thrust II)'),
                   (7, 'Extra Amplification: undercast surge; will of the dead; Force Punch, Haste'), (8, 'mass pain strike; Mind Thrust IV'),
                   (9, 'Dazing Spell; telepathic bond; Dimension Door, Phantasmal Killer'), (10, 'synapse overload; Psychic Crush I'),
                   (11, 'Quicken Spell; dispelling pulse; Mind Thrust V, Burst of Force'), (12, 'mass inflict pain; Mind Thrust VI'),
                   (13, 'Spell Penetration; agonizing wound; Disintegrate'), (14, 'waves of exhaustion; Psychic Crush III'),
                   (15, 'Maximize Spell; mimic metamagic (Empower Spell, Quicken Spell)'), (16, 'horrid wilting; Psychic Crush IV'),
                   (17, 'Greater Spell Penetration; telepathy'), (18, 'mass suffocation; Weird'), (19, 'Toughness; dual amplification'),
                   (20, 'remade self: haste')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Runestone of Power]]', 'more thrusts'),
                  ('[[Ring of Phrenic Prowess]]', 'stored points')],
           weak=['Mind thrust ignores creatures with no Int score; psychic crush and synapse overload are mind-affecting or touch.',
                 'Power from pain refills only up to your Wis modifier a day (Wis 8: none) unless your GM reads it as Cha.',
                 'Single-target damage: bring burst of force for groups.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor'], ask['undercast']],
           classes=[['Psychic', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Poltergeist', rating=4, tags=['telekinetic', 'blaster'],
           pitch='A haunted telekinetic: swift-action telekinetic projectiles from lingering spirits beside every spell, force damage made '
                 'bigger by focused force, and telekinesis, telekinetic sphere and telekinetic storm. Force works on nearly everything, and at '
                 '13th your mind spells hurt undead too.',
           online='1st (lingering spirits); strong at 8th ([[Telekinesis]]), 10th ([[Burst of Force]], [[Wall of Force]]) and 14th '
                  '([[Telekinetic Sphere]], [[Forcecage]]).',
           round='Standard: telekinesis, force punch or burst of force with focused force. Swift: a lingering-spirits telekinetic projectile '
                 '(1d6) at another foe. Telekinetic maneuver to trip or disarm the brute.',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', HUMAN_CHA),
                  ('Discipline', '[[Haunted]] (Cha): lingering spirits, spiritual bulwark, phantasmal assault.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Wayang Spellhunter]] ([[Force Punch]]) or [[Magical Lineage]].'),
                  ('Feats', '[[Toppling Spell]], [[Improved Initiative]], [[Reach Spell]], [[Extra Amplification]], [[Spell Focus]] '
                            '(evocation), [[Dazing Spell]], [[Quicken Spell]], [[Spell Penetration]], [[Empower Spell]], '
                            '[[Greater Spell Penetration]], [[Toughness]].'),
                  ('Amplifications', '[[Focused Force]], [[Relentless Casting]], [[Defensive Prognostication]], [[Dispelling Pulse]], '
                                     '[[Space-rending Spell]], [[Mimic Metamagic]].'),
                  ('Spells', '[[Magic Missile]], [[Shield]], [[Telekinetic Strikes]], [[Mirror Image]], [[Force Punch]], '
                             '[[Telekinetic Maneuver]], [[Telekinesis]], [[Resilient Sphere]], [[Burst of Force]], [[Wall of Force]], '
                             '[[Forceful Hand]], [[Telekinetic Sphere]], [[Forcecage]], [[Clenched Fist]], [[Telekinetic Storm]].')],
           levels=[(1, 'Toppling Spell, Improved Initiative (human); haunted: lingering spirits; detect undead; focused force; Magic Missile, Shield'),
                   (2, 'detect thoughts'), (3, 'Reach Spell; relentless casting; Mind Thrust I'), (4, 'calm spirit; Mirror Image'),
                   (5, 'Extra Amplification: defensive prognostication; spiritual bulwark; Telekinetic Strikes'), (6, 'halt undead; Force Punch'),
                   (7, 'Spell Focus (evocation); amplification: undercast surge; Telekinetic Maneuver, Haste'), (8, 'speak with haunt; Telekinesis'),
                   (9, 'Dazing Spell; telepathic bond; Resilient Sphere, Dimension Door'), (10, 'disrupting weapon; Burst of Force'),
                   (11, 'Quicken Spell; dispelling pulse; Wall of Force'), (12, 'undeath to death; Forceful Hand'), (13, 'Spell Penetration; phantasmal assault'),
                   (14, 'ethereal jaunt; Telekinetic Sphere'), (15, 'Empower Spell; space-rending spell; Forcecage'), (16, 'greater possession; Clenched Fist'),
                   (17, 'Greater Spell Penetration; telepathy'), (18, 'etherealness; Telekinetic Storm'),
                   (19, 'Toughness; mimic metamagic (Toppling Spell, Quicken Spell)'), (20, 'remade self: haste')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Bracers of Armor]]', 'AC'), ('[[Ring of Protection]]', 'AC')],
           weak=['Lingering spirits\' projectile is a plain ranged attack (not touch) at your poor BAB.', 'Force punch is a melee touch: use '
                 'Reach Spell or stay behind the line.', 'Telekinetic storm hits allies in its burst.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']], classes=[['Psychic', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Faith Healer', rating=4, tags=['healer', 'support'],
           pitch='The psychic who heals: divine energy turns one spell of each level into a cure spell every day and refills the pool, '
                 'resilience of the faithful adds +2 to +5 on every save from 5th, prayer aura from 13th, and miracle at 18th. Your own list '
                 'still controls and buffs.',
           online='1st (divine energy); strong at 5th (+2 on all saves), 6th ([[Haste]], [[Heroism]]) and 13th (prayer aura).',
           round='Standard: a control spell or haste on round 1, then convert a slot to a cure spell for whoever is falling. Prayer aura as a '
                 'free action from 13th.',
           build=[('Race', '[[Samsaran]]: Int and Wis, both your scores.'),
                  ('Scores', 'Str 8, Dex 14, Con 12 (14 – 2), Int 20 (18 + 2), Wis 14 (12 + 2), Cha 8.'),
                  ('Discipline', '[[Faith]] (Wis): deity, divine energy, resilience of the faithful, prayer aura.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Dangerously Curious]] (wands).'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Extra Amplification]], [[Toughness]], [[Quicken Spell]], '
                            '[[Expanded Phrenic Pool]], [[Reach Spell]], [[Spell Penetration]], [[Logical Spell]], [[Persistent Spell]].'),
                  ('Amplifications', '[[Mindshield]], [[Biokinetic Healing]], [[Overpowering Mind]], [[Telepathic Targeting]], '
                                     '[[Dual Amplification]], [[Mimic Metamagic]].'),
                  ('Spells', '[[Shield]], [[Remove Fear]], [[Mirror Image]], [[Protection from Arrows]], [[Haste]], [[Heroism]], '
                             '[[Freedom of Movement]], [[Break Enchantment]], [[Teleport]], [[Heroism, Greater|greater heroism]], '
                             '[[Mind Blank]], [[Protection from Spells]], [[Foresight]].')],
           levels=[(1, 'Extend Spell; faith: deity, divine energy; bless; mindshield; Shield, Remove Fear'), (2, 'detect thoughts'),
                   (3, 'Improved Initiative; biokinetic healing; Color Spray'), (4, 'spiritual weapon; Mirror Image'),
                   (5, 'Extra Amplification: overpowering mind; resilience of the faithful +2; Protection from Arrows'), (6, 'magic vestment; Haste'),
                   (7, 'Toughness; amplification: relentless casting; Heroism, Hold Person'), (8, 'guardian of faith; Freedom of Movement'),
                   (9, 'Quicken Spell; telepathic bond; Break Enchantment'), (10, 'commune; resilience +3; Teleport'),
                   (11, 'Expanded Phrenic Pool; telepathic targeting; Hold Monster'), (12, 'psychic surgery; Heroism, Greater'),
                   (13, 'Reach Spell; prayer aura'), (14, 'greater scrying; Mind Blank'), (15, 'Spell Penetration; dual amplification; resilience +4'),
                   (16, 'greater planar ally; Protection from Spells'), (17, 'Logical Spell; telepathy'), (18, 'miracle; Foresight'),
                   (19, 'Persistent Spell; mimic metamagic (Extend Spell, Quicken Spell)'), (20, 'remade self: heroism; resilience +5')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Wis'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Runestone of Power]]', 'more cures'), ('Wand of cure light wounds', 'with Use Magic Device')],
           weak=['One converted cure spell per spell level a day: not a full cleric.', 'The deity must stay within one step of your alignment.',
                 'A cloak of resistance adds nothing once resilience of the faithful starts.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['deity'], ask['armor']],
           classes=[['Psychic', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Perfected Body', rating=4, tags=['defender', 'monk-like'],
           pitch='A monk-psychic: Wisdom to AC and CMD with no armor (even against touch), physical push on Acrobatics and Climb that refills '
                 'the pool, a d8 healing pool from 5th, and haste, freedom of movement and iron body free. A caster that is hard to pin down.',
           online='1st (AC bonus); strong at 5th (bodily purge), 6th ([[Haste]] free) and 8th ([[Freedom of Movement]] free).',
           round='Standard: a control spell or haste. Move: tumble out of reach (physical push on Acrobatics). Heal yourself with bodily purge '
                 'between fights instead of spending slots.',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', 'Str 8, Dex 14, Con 12, Int 18 (16 + 2), Wis 16, Cha 10.'),
                  ('Discipline', '[[Self-Perfection]] (Wis): AC bonus, physical push, bodily purge, pure body.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Dodge]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Extra Amplification]], [[Toughness]], '
                            '[[Quicken Spell]], [[Persistent Spell]], [[Expanded Phrenic Pool]], [[Spell Penetration]], '
                            '[[Greater Spell Focus]] (enchantment), [[Lightning Reflexes]].'),
                  ('Amplifications', '[[Perfect Body]], [[Biokinetic Healing]], [[Overpowering Mind]], [[Space-rending Spell]], '
                                     '[[Dual Amplification]], [[Mimic Metamagic]].'),
                  ('Spells', '[[Mage Armor]] (stacks: it is not worn armor), [[Shield]], [[Mirror Image]], [[Hold Person]], [[Slow]], '
                             '[[Displacement]], [[Dimension Door]], [[Black Tentacles]], [[Teleport]], [[Wall of Force]], [[Mislead]], '
                             '[[Mind Blank]], [[Time Stop]].')],
           levels=[(1, 'Dodge, Improved Initiative (human); self-perfection: AC bonus, physical push; expeditious retreat; biokinetic healing; Mage Armor, Shield'),
                   (2, 'detect thoughts'), (3, 'Spell Focus (enchantment); perfect body; Color Spray'), (4, "bear's endurance; Mirror Image"),
                   (5, 'Extra Amplification: overpowering mind; bodily purge; Hold Person'), (6, 'haste (discipline); Slow'),
                   (7, 'Toughness; amplification: relentless casting; Displacement, Fly'), (8, 'freedom of movement (discipline); Black Tentacles'),
                   (9, 'Quicken Spell; telepathic bond; Dimension Door'), (10, 'echolocation; Teleport'),
                   (11, 'Persistent Spell; space-rending spell; Wall of Force'), (12, 'transformation; Mislead'), (13, 'Expanded Phrenic Pool; pure body'),
                   (14, 'ethereal jaunt; Mind Blank'), (15, 'Spell Penetration; dual amplification; Forcecage'), (16, 'iron body; Maze'),
                   (17, 'Greater Spell Focus (enchantment); telepathy'), (18, 'akashic form; Time Stop'),
                   (19, 'Lightning Reflexes; mimic metamagic (Persistent Spell, Quicken Spell)'), (20, 'remade self: haste')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Wis'), ('[[Ring of Protection]]', 'AC'), ('[[Amulet of Natural Armor]]', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Lose the AC bonus in armor, with a shield or under a medium load.', 'Two high abilities means Int starts at 18, not 20.',
                 'Bodily purge and pure body help only you.'],
           eitr='Dodge and Mobility merge into one feat. The free Light Armor Proficiency does nothing here: armor ends your AC bonus.',
           classes=[['Psychic', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Dream Thief', rating=3, tags=['face', 'infiltrator'],
           pitch='An intrigue psychic who works while others sleep: put a guard to sleep, plant a suggestion in his dreams with oneiromancy, '
                 'read his mind with mind heist, and at 13th wear his body as waking dream. Sleep, deep slumber and nightmare come free.',
           online='1st (oneiromancy and [[Sleep]]); strong at 5th (mind heist), 10th (nightmare, [[Modify Memory]]) and 13th (waking dream).',
           round='Out of combat: sleep, then oneiromancy and mind heist; dream leech refills your pool. In combat: [[Color Spray]], [[Deep '
                 'Slumber]] or [[Hypnotic Pattern]], then coup de grace is the fighter\'s job.',
           build=[('Race', '[[Gnome]]: Con and Cha, +1/3 pool point as favored class.'),
                  ('Scores', 'Str 6 (8 – 2), Dex 14, Con 16 (14 + 2), Int 18, Wis 8, Cha 14 (12 + 2).'),
                  ('Discipline', '[[Dream]] (Cha): dream leech, oneiromancy, mind heist, waking dream.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Clever Wordplay]] (Diplomacy), [[Reactionary]].'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Extra Amplification]], '
                            '[[Greater Spell Focus]] (enchantment), [[Quicken Spell]], [[Skill Focus]] (Diplomacy), [[Spell Penetration]], '
                            '[[Expanded Phrenic Pool]], [[Toughness]].'),
                  ('Amplifications', '[[Overpowering Mind]], [[Mindtouch]], [[Psychic Defense]], [[Synaptic Shock]], '
                                     '[[Telepathic Targeting]], [[Dual Amplification]].'),
                  ('Spells', '[[Color Spray]], [[Charm Person]], [[Disguise Self]], [[Hypnotic Pattern]], [[Invisibility]], [[Suggestion]], '
                             '[[Major Image]], [[Charm Monster]], [[Modify Memory]], [[Dominate Person]], [[Veil]], [[Mind Blank]], '
                             '[[Dominate Monster]].')],
           levels=[(1, 'Spell Focus (enchantment); dream: dream leech, oneiromancy; sleep (discipline); overpowering mind; Color Spray, Charm Person'),
                   (2, 'detect thoughts'), (3, 'Improved Initiative; mindtouch; Disguise Self'), (4, 'oneiric horror; Invisibility'),
                   (5, 'Persistent Spell; mind heist; Suggestion'), (6, 'deep slumber; Major Image'),
                   (7, 'Extra Amplification: psychic defense; amplification: relentless casting; Hypnotic Pattern, Tongues'), (8, 'sleepwalk; Charm Monster'),
                   (9, 'Greater Spell Focus (enchantment); telepathic bond; Confusion'), (10, 'nightmare; Modify Memory'),
                   (11, 'Quicken Spell; synaptic shock; Dominate Person'), (12, 'cloak of dreams; Veil'), (13, 'Skill Focus (Diplomacy); waking dream'),
                   (14, 'ethereal jaunt; Mind Blank'), (15, 'Spell Penetration; telepathic targeting; Insanity'), (16, 'dream voyage; Charm Monster, Mass'),
                   (17, 'Expanded Phrenic Pool; telepathy'), (18, 'microcosm; Dominate Monster'), (19, 'Toughness; dual amplification'),
                   (20, 'remade self: tongues')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Circlet of Persuasion]]', 'social checks'),
                  ('[[Rod of Metamagic, Persistent|Persistent rod]]', 'harder charms')],
           weak=['Every power needs a sleeping target: weak in a dungeon crawl.', 'Int starts at 18 with no racial bonus.',
                 'Creatures that don\'t dream are immune.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']], classes=[['Psychic', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Loremaster', rating=4, tags=['prestige', 'scholar'],
           pitch='A scholar who knows the answer: Lore\'s divinations refill the pool, the Loremaster prestige class adds secrets, a bonus '
                 'feat and +1/2 level on every Knowledge, and you keep all ten caster levels. The psychic list is full of divinations '
                 '(mind thrust is one), so you qualify at 7th.',
           online='1st (illuminating answers); strong at 8th (Loremaster) and 17th (back to psychic for 9th-level spells).',
           round='Standard: control or mind thrust; you are a full caster all game. Out of combat: augury, divination and commune through '
                 'automatic writing, then lore and true lore.',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', HUMAN_WIS),
                  ('Discipline', '[[Lore]] (Wis): illuminating answers, mnemonic cache, superior automatic writing.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Skill Focus]] (Knowledge (arcana)), [[Extend Spell]], [[Persistent Spell]], [[Craft Wondrous Item]], '
                            '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Quicken Spell]], [[Spell Penetration]], '
                            '[[Expanded Phrenic Pool]], [[Toughness]], plus a Loremaster bonus feat.'),
                  ('Skills', 'Knowledge (arcana) and Knowledge (planes) 7 ranks by 7th.'),
                  ('Spells', 'Seven divinations by 7th, one of 3rd level: [[Mind Thrust I]], [[Heightened Awareness]], [[Anticipate Peril]], '
                             '[[See Invisibility]], [[Augury]], [[Clairaudience/Clairvoyance]] and the discipline\'s comprehend languages. '
                             'Later [[Hold Person]], [[Slow]], [[Confusion]], [[Teleport]], [[Feeblemind]], [[Mind Blank]], [[Time Stop]].')],
           levels=[(1, 'Skill Focus (Knowledge (arcana)), Extend Spell (human); lore: illuminating answers, mnemonic cache; comprehend languages; overpowering mind; Mind Thrust I, Heightened Awareness'),
                   (2, 'detect thoughts'), (3, 'Persistent Spell; relentless casting; Anticipate Peril'), (4, 'hypercognition; See Invisibility'),
                   (5, 'Craft Wondrous Item; superior automatic writing; Augury, Hold Person'), (6, 'dispel magic (discipline); Clairaudience/Clairvoyance'),
                   (7, 'Spell Focus (enchantment); will of the dead; Slow, Haste'), (8, 'Loremaster 1: secret (Secrets of Inner Strength); casts as a 7th-level psychic plus 1'),
                   (9, 'Improved Initiative; loremaster 2: lore'), (10, 'loremaster 3: secret'), (11, 'Quicken Spell; loremaster 4: bonus language'),
                   (12, 'loremaster 5: secret (applicable knowledge: Toughness)'), (13, 'Spell Penetration; loremaster 6: greater lore'),
                   (14, 'loremaster 7: secret'), (15, 'Expanded Phrenic Pool; loremaster 8: bonus language'), (16, 'loremaster 9: secret'),
                   (17, 'Toughness; loremaster 10: true lore'), (18, 'psychic 8: mind probe (discipline); amplification count unchanged'),
                   (19, 'Greater Spell Penetration; psychic 9: telepathic bond'), (20, 'psychic 10: retrocognition; you cast as a 20th-level psychic')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and skills'), ('[[Runestone of Power]]', 'more spells'),
                  ('[[Handy Haversack]]', 'scrolls')],
           weak=['Discipline powers stop at 5th and amplifications at three until psychic 11th, which this plan never reaches: no majors, no '
                 '13th-level power, no remade self.', 'Loremaster secrets need level + Int modifier for the better picks (easy with Int 20+).',
                 'The prestige class skips the discipline spells for ten levels.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']],
           multiclass='Psychic 7, Loremaster 10, then psychic 8 to 10. Knowledge (arcana) and (planes) 7 ranks, three metamagic or item '
                      'creation feats and Skill Focus (Knowledge) by 7th, and seven divinations known. Every Loremaster level adds a level of '
                      'psychic spellcasting, so at 20th you cast as a 20th-level psychic with a 10th-level psychic\'s discipline and amplifications.',
           classes=[['Psychic', 10], ['Loremaster', 10]], sequence=[['Psychic', 7], ['Loremaster', 10], ['Psychic', 3]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Starseeker', rating=4, tags=['caster', 'archetype'],
           pitch='More spells a day than any other psychic: each night, attune to a constellation for one extra slot of every level, filled with '
                 'its spells (haste, teleport, time stop from the Wagon; mind blank and contingency from the Mother; wish from the Thrush). '
                 'Superiority\'s self-assurance keeps your saves and pool up.',
           online='1st (a constellation slot and self-assurance); strong at 6th (the Wagon\'s haste), 10th (teleport) and 18th (time stop or wish).',
           round='Standard: control or blasting from your own spells; the constellation slots handle the day\'s mobility or defence. Immediate: '
                 'self-assurance on a save you must make.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/3 pool point as favored class.'),
                  ('Scores', ELF_CHA),
                  ('Discipline', '[[Superiority]] (Cha): self-assurance, at arm\'s length, magical hoarder. Its bonus spells are replaced.'),
                  ('Archetype', '[[Esoteric Starseeker]]: constellation slots, two constellations from 11th, majors from 15th.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Extra Amplification]], '
                            '[[Greater Spell Focus]] (enchantment), [[Quicken Spell]], [[Spell Penetration]], [[Expanded Phrenic Pool]], '
                            '[[Greater Spell Penetration]], [[Toughness]].'),
                  ('Amplifications', '[[Relentless Casting]] (3rd), [[Overpowering Mind]] (7th), [[Mimic Metamagic]] (15th), '
                                     '[[Dual Amplification]] (19th).'),
                  ('Spells', '[[Color Spray]], [[Shield]], [[Hold Person]], [[Mirror Image]], [[Slow]], [[Synaptic Pulse]], [[Confusion]], '
                             '[[Black Tentacles]], [[Hold Monster]], [[Feeblemind]], [[Disintegrate]], [[Insanity]], [[Maze]], '
                             '[[Dominate Monster]].')],
           levels=[(1, 'Spell Focus (enchantment); superiority: self-assurance; constellation slot (the Daughter: bless); Color Spray, Shield'),
                   (2, 'detect thoughts'), (3, 'Improved Initiative; relentless casting; Sleep'), (4, 'constellation slot 2nd; Hold Person'),
                   (5, "Persistent Spell; at arm's length (Reach Spell); Mirror Image"), (6, 'constellation slot 3rd (the Wagon: haste); Slow'),
                   (7, 'Extra Amplification: will of the dead; overpowering mind; Synaptic Pulse, Hold Person'),
                   (8, 'constellation slot 4th; Confusion'), (9, 'Greater Spell Focus (enchantment); telepathic bond; Black Tentacles'),
                   (10, 'constellation slot 5th (the Wagon: teleport); Hold Monster'), (11, 'Quicken Spell; two constellations; Feeblemind'),
                   (12, 'constellation slot 6th; Disintegrate'), (13, 'Spell Penetration; magical hoarder'), (14, 'constellation slot 7th; Insanity'),
                   (15, 'Expanded Phrenic Pool; mimic metamagic (Persistent Spell, Quicken Spell)'), (16, 'constellation slot 8th; Maze'),
                   (17, 'Greater Spell Penetration; telepathy'), (18, 'constellation slot 9th (the Wagon or the Thrush); Dominate Monster'),
                   (19, 'Toughness; dual amplification'), (20, 'remade self: haste')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'), ('[[Runestone of Power]]', 'one more spell')],
           weak=['Two fewer amplifications, and no majors until 15th.', 'One school casts as a full-round action each day: pick one you won\'t use.',
                 'A constellation slot holds only that constellation\'s spells.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']], classes=[['Psychic', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Mad Prophet', rating=4, tags=['controller', 'archetype'],
           pitch='A psychic marauder whose madness leaks out as a confusion aura around her, with Rebirth\'s past lives behind it: a spell from '
                 'any class list each day, Knowledge bonuses, and an emergency heal. Charisma runs the aura, the pool and your Will save.',
           online='3rd (aura of insanity); strong at 9th (immune to confusion), 11th (you choose their confusion rolls) and 13th (polymorph).',
           round='Round 1: aura of insanity (1 point, standard action) and walk into the foes; exclude your allies. Then cast normally while '
                 'every foe in the aura saves each turn. Mnemonic esoterica fills a gap (a cleric\'s heal, a wizard\'s fireball).',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 10, Cha 15.'),
                  ('Discipline', '[[Rebirth]] (Cha): past-life memories, mnemonic esoterica, resurgence, physical regression.'),
                  ('Archetype', '[[Psychic Marauder]]: skewed mentality (Cha on Will), aura of insanity, cracked perspectives, unreal '
                                'understanding. Must be nonlawful.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Improved Initiative]], [[Toughness]], [[Spell Focus]] (enchantment), [[Extra Amplification]], '
                            '[[Persistent Spell]], [[Expanded Phrenic Pool]], [[Quicken Spell]], [[Spell Penetration]], '
                            '[[Greater Spell Focus]] (enchantment), [[Combat Casting]], [[Great Fortitude]].'),
                  ('Amplifications', '[[Overpowering Mind]] (1st), [[Defensive Prognostication]] (7th), [[Dual Amplification]] (15th).'),
                  ('Spells', '[[Shield]], [[Mage Armor]], [[Mirror Image]], [[Blur]], [[Displacement]], [[Slow]], [[Confusion]], '
                             '[[Freedom of Movement]], [[Hold Monster]], [[Teleport]], [[Cloak of Dreams]], [[Insanity]], [[Maze]], '
                             '[[Dominate Monster]].')],
           levels=[(1, 'Improved Initiative, Toughness (human); rebirth: past-life memories, mnemonic esoterica; burst of insight; overpowering mind; Shield, Mage Armor'),
                   (2, 'skewed mentality'), (3, 'Spell Focus (enchantment); aura of insanity; Color Spray'), (4, 'false life; Mirror Image'),
                   (5, 'Extra Amplification: relentless casting; resurgence; Blur'), (6, 'contact other plane; Displacement'),
                   (7, 'Persistent Spell; defensive prognostication; Slow, Hold Person'), (8, 'ancestral memory; Confusion'),
                   (9, 'Expanded Phrenic Pool; cracked perspectives; Freedom of Movement'), (10, 'reincarnate; Hold Monster'),
                   (11, 'Quicken Spell; aura of insanity: roll twice; Teleport'), (12, 'transformation (discipline); Cloak of Dreams'),
                   (13, 'Spell Penetration; physical regression'), (14, 'ethereal jaunt; Insanity'), (15, 'Greater Spell Focus (enchantment); dual amplification'),
                   (16, 'bilocation; Maze'), (17, 'Combat Casting; telepathy'), (18, 'akashic form; Dominate Monster'),
                   (19, 'Great Fortitude; aura of insanity: choose the result'), (20, 'unreal understanding')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Bracers of Armor]]', 'AC in melee'), ('[[Ring of Protection]]', 'AC')],
           weak=['A 10-ft. aura at 3rd puts a d6 caster next to the foes.', 'Confusion is mind-affecting: useless against undead and constructs.',
                 'Loses three amplifications, telepathic bond and remade self.'],
           eitr='Light Armor Proficiency comes free: armor helps a psychic who stands in melee, if your GM allows armored casting.',
           ask=[ask['armor']], classes=[['Psychic', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Terror Weaver', rating=4, tags=['controller', 'fear', 'archetype'],
           pitch='A half-orc who ends fights before they start: charm person from any slot, then from 9th an aura of doom that shakes every foe '
                 'within 20 ft. for 10 minutes a level, frightens them from 11th (they flee) and panics them from 19th. Hag-Called adds curses '
                 'and a disguise at will.',
           online='2nd (manipulation); strong at 9th (aura of doom), 11th (frightened foes flee) and 15th (persistent nightmare).',
           round='Before the fight: aura of doom from a 4th-level slot. Round 1: [[Fear]], [[Crushing Despair]] or [[Hold Person]] on what '
                 'stays. Frightened foes run, which splits the fight for your party.',
           build=[('Race', '[[Half-Orc]]: a flexible +2, darkvision.'),
                  ('Scores', HUMAN_CHA),
                  ('Discipline', '[[Hag-Called]] (Cha): threefold casting, mother\'s embrace, deceptive shapes, curse mastery.'),
                  ('Archetype', '[[Terror Weaver]]: manipulation, aura of intimidation, persistent nightmare.'),
                  ('Traits', '[[Reactionary]], [[Bruising Intellect]].'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Improved Initiative]], [[Extra Amplification]], [[Persistent Spell]], '
                            '[[Greater Spell Focus]] (necromancy), [[Extend Spell]], [[Spell Penetration]], [[Quicken Spell]], '
                            '[[Expanded Phrenic Pool]], [[Toughness]].'),
                  ('Amplifications', '[[Overpowering Mind]] (1st), [[Relentless Casting]] (3rd), [[Will of the Dead]] (7th).'),
                  ('Spells', '[[Cause Fear]], [[Shield]], [[Scare]], [[Mirror Image]], [[Synaptic Pulse]], [[Fear]], [[Crushing Despair]], '
                             '[[Dominate Person]], [[Hold Monster]], [[Phobia]], [[Insanity]], [[Power Word Stun]], [[Weird]].')],
           levels=[(1, 'Spell Focus (necromancy); hag-called: threefold casting, mother\'s embrace; ill omen; overpowering mind; Cause Fear, Shield'),
                   (2, 'manipulation: charm person'), (3, 'Improved Initiative; relentless casting; Color Spray'), (4, 'enthrall; Scare, Mirror Image'),
                   (5, 'Extra Amplification: mindshield; deceptive shapes; Hold Person'), (6, 'bestow curse; Synaptic Pulse'),
                   (7, 'Persistent Spell; will of the dead; Slow, Rage'), (8, 'charm monster; Fear'),
                   (9, 'Greater Spell Focus (necromancy); aura of doom; Crushing Despair'), (10, 'threefold aspect; Dominate Person'),
                   (11, 'Extend Spell; aura of doom frightens; Hold Monster'), (12, 'veil; Phobia'), (13, 'Spell Penetration; curse mastery'),
                   (14, 'control weather; Insanity'), (15, 'Quicken Spell; persistent nightmare'), (16, 'trap the soul; Power Word Stun'),
                   (17, 'Expanded Phrenic Pool; telepathy'), (18, 'dominate monster (discipline); Weird'), (19, 'Toughness; aura of doom panics'),
                   (20, 'remade self: haste')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Rod of Metamagic, Persistent|Persistent rod]]', 'harder fear'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Fear is mind-affecting: undead and constructs ignore it.', 'Fleeing foes come back; finish them or let them go.',
                 'Loses three amplifications and telepathic bond.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['regional'], ask['armor']],
           classes=[['Psychic', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Mutant', rating=3, tags=['melee', 'archetype'],
           pitch='A melee psychic: physical mutation gives +4 Str (+6 at 12th) as a swift action, bodily mutations add claws, a bite, natural '
                 'armor and reach for touch spells, and Ferocity keeps you fighting below 0 hit points. Spells buff you and lock down foes.',
           online='1st (physical mutation); strong at 3rd (claws), 6th ([[Haste]]), 11th (enlarged body) and 12th (+6 Str).',
           round='Swift: physical mutation. Standard: [[Haste]], [[Telekinetic Strikes]] or [[Mindshock]] on yourself before the fight, then '
                 'full attacks with claws and bite. Touch spells with elongated fingers\' reach.',
           build=[('Race', '[[Human]]: a bonus feat, and one more spell known every level as favored class.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 15, Wis 13, Cha 8.'),
                  ('Discipline', '[[Ferocity]] (Wis): enhanced senses, survival instinct, ferocity, primal fury.'),
                  ('Archetype', '[[Mutation Mind]]: physical mutation, bodily mutations, phrenic empowerment, improved bodily mutations.'),
                  ('Traits', '[[Reactionary]], [[Resilient]].'),
                  ('Feats', '[[Toughness]], [[Improved Initiative]], [[Power Attack]], [[Extra Amplification]], [[Combat Casting]], '
                            '[[Lightning Reflexes]], [[Iron Will]], [[Quicken Spell]], [[Great Fortitude]], [[Expanded Phrenic Pool]], '
                            '[[Spell Focus]] (transmutation).'),
                  ('Mutations', 'Claws (3rd), enlarged torso (7th), enlarged body (11th), wings (15th), recuperation (19th).'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[Telekinetic Strikes]], [[Mindshock]], [[Bull\'s Strength]], [[Haste]], '
                             '[[Displacement]], [[Freedom of Movement]], [[Stoneskin]], [[Teleport]], [[Transformation]], [[Mind Blank]], '
                             '[[Foresight]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); ferocity: enhanced senses, survival instinct; anticipate peril; physical mutation; Shield, Enlarge Person'),
                   (2, 'detect thoughts'), (3, 'Power Attack; bodily mutation: claws; True Strike'), (4, "bull's strength (discipline); Telekinetic Strikes"),
                   (5, 'Extra Amplification: psychofeedback; ferocity; Mindshock'), (6, 'heroism; Haste'),
                   (7, 'Combat Casting; bodily mutation: enlarged torso; phrenic empowerment; Displacement, Blur'),
                   (8, 'freedom of movement (discipline); Dimension Door'), (9, 'Lightning Reflexes; telepathic bond; Black Tentacles'),
                   (10, 'stoneskin (discipline); Teleport'), (11, 'Iron Will; improved mutation: enlarged body; Overland Flight'),
                   (12, 'transformation (discipline); +6 Str; Disintegrate'), (13, 'Quicken Spell; primal fury'), (14, 'greater arcane sight; Mind Blank'),
                   (15, 'Great Fortitude; bodily mutation: wings'), (16, 'mind blank (discipline); Moment of Prescience'),
                   (17, 'Expanded Phrenic Pool; telepathy'), (18, 'foresight (discipline); Time Stop'), (19, 'Spell Focus (transmutation); improved mutation: recuperation'),
                   (20, 'remade self: haste')],
           items=[('[[Amulet of Mighty Fists]]', 'claws and bite'), ('[[Bracers of Armor]]', 'AC'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Vast Intelligence]]', 'spells')],
           weak=['1/2 BAB and a d6: you hit less often than any martial.', 'Phrenic empowerment risks Int loss each turn you take damage.',
                 'Int 15 at 1st: put increases into Int at 4th, 8th, 12th and 16th to reach 9th-level spells.'],
           eitr='Power Attack is removed (Risky Strike is free to all with BAB +1): take Weapon Focus (natural attacks) instead. Light Armor '
                'Proficiency comes free, and a chain shirt helps in melee if your GM allows armored casting.',
           ask=[ask['armor']], classes=[['Psychic', 20]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Living Ghost', rating=3, tags=['infiltrator', 'archetype'],
           pitch='A formless adept who sheds the body: blurred from 1st, gaseous from 5th and incorporeal from 13th, casting a spell in the same '
                 'action as each change. Bonus spells (dominate person, disintegrate, telekinetic storm) work while formless. At 15th you '
                 'possess foes from your incorporeal body.',
           online='1st (blurred body); strong at 5th (gaseous body), 13th (incorporeal body) and 15th (psychic possession).',
           round='Standard: assume a formless body and cast a standard-action spell with it (1 point). Incorporeal from 13th: walk through '
                 'walls and cast; most attacks miss half the time.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/3 pool point as favored class.'),
                  ('Scores', ELF_CHA),
                  ('Discipline', 'None: the archetype replaces it.'),
                  ('Archetype', '[[Formless Adept]]: phrenic Charisma, formless body, formless spell, bonus spells, psychic possession, formless master.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Extra Amplification]], [[Persistent Spell]], '
                            '[[Greater Spell Focus]] (enchantment), [[Quicken Spell]], [[Spell Penetration]], [[Expanded Phrenic Pool]], '
                            '[[Toughness]], [[Greater Spell Penetration]].'),
                  ('Amplifications', '[[Relentless Casting]] (3rd), [[Overpowering Mind]] (7th), [[Mimic Metamagic]] (11th), '
                                     '[[Dual Amplification]] (19th).'),
                  ('Spells', '[[Shield]], [[Vanish]], [[Hold Person]], [[Invisibility]], [[Slow]], [[Haste]], [[Confusion]], [[Dimension Door]], '
                             '[[Hold Monster]], [[Feeblemind]], [[Mislead]], [[Insanity]], [[Maze]], [[Time Stop]].')],
           levels=[(1, 'Spell Focus (enchantment); blurred body; formless spell; bonus chill touch, expeditious retreat; Shield, Vanish'),
                   (2, 'detect thoughts'), (3, 'Improved Initiative; relentless casting; Color Spray'), (4, 'bonus levitate, stricken heart; Hold Person'),
                   (5, 'Extra Amplification: will of the dead; gaseous body; blurred body in minutes; Invisibility'), (6, 'bonus gaseous form, vampiric touch; Slow'),
                   (7, 'Persistent Spell; overpowering mind; Haste, Displacement'), (8, 'bonus shadow step, telekinesis; Confusion'),
                   (9, 'Greater Spell Focus (enchantment); telepathic bond; Dimension Door'), (10, 'bonus dominate person, synapse overload; Hold Monster'),
                   (11, 'Quicken Spell; mimic metamagic (Persistent Spell, Quicken Spell); Feeblemind'), (12, 'bonus disintegrate, enemy hammer; Mislead'),
                   (13, 'Spell Penetration; incorporeal body; gaseous body in minutes'), (14, 'bonus finger of death, telekinetic sphere; Insanity'),
                   (15, 'Expanded Phrenic Pool; psychic possession'), (16, 'bonus etherealness, power word stun; Maze'),
                   (17, 'Toughness; telepathy'), (18, 'bonus dominate monster, telekinetic storm; Time Stop'), (19, 'Greater Spell Penetration; dual amplification'),
                   (20, 'formless master')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Cha'), ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Formless body rounds are few (3 + Cha a day each) until they become minutes.', 'Bonus spells work only while formless.',
                 'Loses the discipline, two amplifications and remade self.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['armor']], classes=[['Psychic', 20]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Rift Walker', rating=4, tags=['blaster', 'mobility'],
           pitch='A ratfolk teleporter: rift reach delivers synapse overload and force punch from 10 to 30 ft. away, turn aside blocks arrows, '
                 'and from 13th you teleport around the battlefield as a move action. Displacement, dimension door and greater teleport come '
                 'free.',
           online='1st (rift reach); strong at 6th (displacement), 8th (dimension door), 10th ([[Synapse Overload]]) and 13th (sidestep).',
           round='Move: rift reach (or sidestep from 13th). Standard: a touch spell through the rift ([[Force Punch]], [[Synapse Overload]]) or a '
                 'control spell. Immediate: turn aside against an arrow.',
           build=[('Race', '[[Ratfolk]]: Dex and Int, Small, 1/6 of an amplification as favored class.'),
                  ('Scores', 'Str 6 (8 – 2), Dex 16 (14 + 2), Con 14, Int 20 (18 + 2), Wis 8, Cha 12.'),
                  ('Discipline', '[[Warp]] (Cha): planar scent, rift reach, turn aside, sidestep.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] (divination), [[Improved Initiative]], [[Empower Spell]], [[Extra Amplification]], '
                            '[[Dazing Spell]], [[Quicken Spell]], [[Spell Penetration]], [[Maximize Spell]], [[Greater Spell Penetration]], '
                            '[[Toughness]].'),
                  ('Amplifications', '[[Focused Force]], [[Relentless Casting]], [[Defensive Prognostication]], [[Space-rending Spell]], '
                                     '[[Dispelling Pulse]], [[Mimic Metamagic]], plus favored-class picks.'),
                  ('Spells', '[[Shield]], [[Magic Missile]], [[Mirror Image]], [[Force Punch]], [[Haste]], [[Black Tentacles]], '
                             '[[Synapse Overload]], [[Wall of Force]], [[Disintegrate]], [[Forcecage]], [[Maze]], [[Telekinetic Storm]].')],
           levels=[(1, 'Spell Focus (divination); warp: planar scent, rift reach; entropic shield; focused force; Shield, Magic Missile'),
                   (2, 'detect thoughts'), (3, 'Improved Initiative; relentless casting; Mind Thrust I'), (4, 'apport object; Mirror Image'),
                   (5, 'Empower Spell; turn aside; Ear-Piercing Scream'), (6, 'displacement (discipline); Force Punch'),
                   (7, 'Extra Amplification: defensive prognostication; amplification: will of the dead; Haste, Mind Thrust III'),
                   (8, 'dimension door (discipline); Black Tentacles'), (9, 'Dazing Spell; telepathic bond; Mind Thrust IV'),
                   (10, 'dismissal (discipline); Synapse Overload'), (11, 'Quicken Spell; space-rending spell; Wall of Force, rift reach 20 ft.'),
                   (12, 'ethereal jaunt; Disintegrate'), (13, 'Spell Penetration; sidestep'), (14, 'greater teleport (discipline); Forcecage'),
                   (15, 'Maximize Spell; dispelling pulse; rift reach 30 ft.'), (16, 'dimensional lock; Maze'), (17, 'Greater Spell Penetration; telepathy'),
                   (18, 'interplanetary teleport; Telekinetic Storm'), (19, 'Toughness; mimic metamagic (Empower Spell, Quicken Spell)'),
                   (20, 'remade self: haste')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Ring of Protection]]', 'AC'), ('[[Runestone of Power]]', 'more overloads')],
           weak=['The rift hand can be attacked (your AC +4).', 'Touch attacks with your poor BAB (touch AC is low, so usually fine).',
                 'A ratfolk archetype of Hidden Eastern Empire and Hidden Eastern Continent: Ask Your GM.'],
           eitr='Light Armor Proficiency comes free; ask your GM about armored casting.', ask=[ask['regional'], ask['armor']],
           classes=[['Psychic', 20]])
