"""Mesmerist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array costs 25 points before racial modifiers (checked by guidegen/checks.py). Archetype features were read from each archetype's
text in builder-ref; prestige class levels and requirements from each class's table and text. Class options (tricks, bold stares) are
written in lower case on level lines so the spell-level check never mistakes them for spells of the same name (misdirection, nightmare)."""

LEVELS_NOTE = ('Spell level N arrives at mesmerist level 1, 4, 7, 10, 13 and 16 for N = 1 to 6. Tricks come at 1st, 2nd and every even level; bold '
               'stares at 3rd, 7th, 11th, 15th and 19th; masterful tricks from 12th.')

CASTER = 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a mesmerist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, traits, feats, spells known, tricks and bold stares, then a level table from 1st to 20th. '
        'Use it with the rated chapters: every linked name goes to its rating. Paths assume 25-point buy and official rules; scores include racial '
        'modifiers. ' + LEVELS_NOTE + ' Level tables list the spells known worth taking; fill the rest from [[ch:spells]]. The teal EitR line '
        'says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Hypnotist', rating=5, tags=['enchanter', 'default'],
           pitch='The default mesmerist: stare the most dangerous foe every round and land a Will-save spell on it. [[Hideous Laughter]] at 1st, '
                 '[[Hold Person]] at 4th, [[Confusion]] at 7th, [[Dominate Person]] at 10th. Tricks keep the front-liner alive while you work.',
           online='1st ([[Hideous Laughter]] and [[Sleep]]); strong at 4th ([[Hold Person]]), 7th ([[Confusion]], Persistent Spell) and 10th.',
           round='Swift: stare at the biggest threat. Standard: a Will-save spell on it. Free: painful stare when an ally hits it; tricks fire on '
                 'enemy turns. Against mindless foes, [[Glitterdust]] and [[Grease]], or [[Psychic Inception]] from 11th.',
           build=[('Race', '[[Human]]: a bonus feat, and +1/3 towering ego as favored class (or a skill rank).'),
                  ('Scores', CASTER),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', 'The enchanter column of the feat plans: [[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Improved Initiative]], '
                            '[[Persistent Spell]], [[Quicken Spell]], [[Spell Penetration]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Gift of Will]], [[Astounding Avoidance]], then '
                                        '[[Mental Fallback]] and [[Spatial Switch]]. Bold stares: [[Disorientation]], [[Sapped Magic]], [[Psychic Inception]].'),
                  ('Spells known', '[[Hideous Laughter]], [[Sleep]], [[Hold Person]], [[Hypnotic Pattern]], [[Mirror Image]], [[Confusion]], '
                                   '[[Displacement]], [[Dominate Person]], [[Hold Monster]], [[Feeblemind]], [[Mind Fog]], [[Irresistible Dance]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); trick: psychosomatic surge; Hideous Laughter, Sleep'),
                   (2, 'trick: mesmeric mirror; towering ego'), (3, 'Greater Spell Focus (enchantment); bold stare: disorientation; Color Spray'),
                   (4, 'trick: gift of will; Hold Person, Hypnotic Pattern'), (5, 'Toughness; manifold tricks (2), mental potency'),
                   (6, 'trick: astounding avoidance; Mirror Image'), (7, 'Persistent Spell; bold stare: sapped magic; Confusion, Displacement'),
                   (8, 'trick: spectral smoke; stare –3'), (9, 'Craft Wondrous Item; Deep Slumber'), (10, 'trick: compel alacrity; Dominate Person, Hold Monster'),
                   (11, 'Spell Penetration; bold stare: psychic inception; glib lie'), (12, 'masterful trick: mental fallback'),
                   (13, 'Quicken Spell; Feeblemind, Mind Fog'), (14, 'masterful trick: spatial switch; touch treatment as break enchantment'),
                   (15, 'Expanded Arcana; bold stare: timidity'), (16, 'masterful trick: vision of blood; Irresistible Dance'),
                   (17, 'Greater Spell Penetration; Hold Person, Mass'), (18, 'trick: misdirection'), (19, 'Extend Spell; bold stare: sluggishness'),
                   (20, 'Rule minds, or the Piercing Gaze capstone')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and tricks'), ('[[Mask of the Mesmerist]]', 'range and a free trick'),
                  ('[[Rod of Metamagic, Persistent|Lesser persistent rod]]', 'save twice'), ('[[Cloak of Resistance]]', 'Fortitude')],
           weak=['Mindless and mind-immune foes until [[Psychic Inception]]: keep [[Glitterdust]] and [[Grease]].', 'Fear shuts off your casting: '
                 'keep [[Remove Fear]] and touch treatment ready.'],
           classes=[['Mesmerist', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Trick Master', rating=4, tags=['support', 'tricks'],
           pitch='A gnome who lives for tricks: more uses from race and feats, a trick in every ally from 13th, and trick feats that fire on '
                 'yourself for free. The party\'s guardian angel; your own spells are control and defence.',
           online='1st (two tricks a day plus Extra Mesmerist Tricks); strong at 5th (two implanted at once) and 12th (masterful tricks).',
           round='Before the fight: one trick in each ally you can. In the fight: stare the main threat, cast [[Glitterdust]] or [[Confusion]], and '
                 'trigger tricks as free actions when allies are hit, attacked or charmed. Re-implant between fights.',
           build=[('Race', '[[Gnome]]: +2 Con and Cha, Small, and +1/3 trick a day as favored class.'),
                  ('Scores', 'Str 6 (8 – 2), Dex 14, Con 16 (14 + 2), Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', 'The trick support column: [[Extra Mesmerist Tricks]] three times, [[Reflexive Trick]], [[Split Trick]], [[Spell Trick]], '
                            '[[Bouncing Trick]], [[Spell Focus]] (enchantment).'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Gift of Will]], [[Astounding Avoidance]], '
                                        '[[Compel Alacrity]], [[Spectral Smoke]], then [[Spatial Switch]], [[Mental Fallback]], [[Free in Body]], '
                                        '[[Vision of Blood]]. Bold stares: [[Disorientation]], [[Timidity]], [[Sapped Magic]].'),
                  ('Spells known', '[[Grease]], [[Hideous Laughter]], [[Glitterdust]], [[Mirror Image]], [[Displacement]], [[Confusion]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Mind Fog]], [[Invisibility, Mass|mass invisibility]].')],
           levels=[(1, 'Extra Mesmerist Tricks; trick: psychosomatic surge; Grease, Hideous Laughter'), (2, 'trick: mesmeric mirror'),
                   (3, 'Reflexive Trick; bold stare: disorientation'), (4, 'trick: gift of will; Glitterdust, Mirror Image'),
                   (5, 'Split Trick; two tricks implanted at once'), (6, 'trick: astounding avoidance'),
                   (7, 'Extra Mesmerist Tricks; bold stare: timidity; Displacement, Confusion'), (8, 'trick: compel alacrity'),
                   (9, 'Spell Focus (enchantment); three tricks implanted'), (10, 'trick: spectral smoke; Invisibility, Greater'),
                   (11, 'Toughness; bold stare: sapped magic'), (12, 'masterful trick: spatial switch'), (13, 'Spell Trick; four tricks implanted; Mind Fog'),
                   (14, 'masterful trick: mental fallback'), (15, 'Extra Mesmerist Tricks; bold stare: psychic inception'),
                   (16, 'masterful trick: free in body; Invisibility, Mass'), (17, 'Bouncing Trick; five tricks implanted'), (18, 'trick: linked reaction'),
                   (19, 'Greater Spell Focus (enchantment); bold stare: oscillation'), (20, 'masterful trick: vision of blood; Perfect Body, Flawless Mind capstone')],
           items=[('[[Mask of the Mesmerist]]', 'a free trick a day'), ('[[Headband of Alluring Charisma]]', 'more tricks'),
                  ('[[Handy Haversack]]', 'wands for the party'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Your own damage is near zero.', 'Tricks need a willing touch and a standard action: implant before the fight.'],
           classes=[['Mesmerist', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Vexing Daredevil', rating=4, tags=['feint', 'melee'],
           pitch='A rapier duelist who feints the stared foe every round: the feint denies its Dex bonus, a dazzling feint blinds it or grants an '
                 'extra attack, and painful stare adds 1/2 level plus d6s (d8s with piercing strike) to your hit. The archetype hands you the feint '
                 'chain free.',
           online='3rd (Improved Feint and the first dazzling feint); strong at 6th (Greater Feint) and 7th (surprise strike).',
           round='Swift: stare. Move: feint with Bluff (huge from consummate liar and Cha). Standard: attack with a dazzling feint benefit, painful '
                 'stare on the hit. Spells before the fight: [[Mirror Image]], [[Displacement]].',
           build=[('Race', '[[Half-Orc]]: +2 Dex, darkvision, and +1/2 painful stare damage as favored class.'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 14, Int 12, Wis 8, Cha 16.'),
                  ('Archetype', '[[Vexing Daredevil]]: rapier proficiency, Improved Feint (3rd), Greater Feint (6th), Greater Mesmerizing Feint (10th), a stare feat at 14th.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', 'The feint fighter column: [[Weapon Finesse]], [[Weapon Focus]] (rapier), [[Perturbing Stare]], [[Intense Pain]], '
                            '[[Manifold Stare]], [[Compounded Pain]], [[Confusing Stare]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]] on yourself, [[Compel Alacrity]], then [[Vision of Blood]]. '
                                        'No bold stares: dazzling feints replace them.'),
                  ('Spells known', '[[Ill Omen]], [[Hideous Laughter]], [[Mirror Image]], [[Alter Self]], [[Displacement]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Shadow Evocation]], [[Eyebite]].')],
           levels=[(1, 'Weapon Finesse; rapier proficiency; Ill Omen, Hideous Laughter'), (2, 'trick: psychosomatic surge'),
                   (3, 'Weapon Focus (rapier), Improved Feint (bonus); dazzling feint: piercing strike'), (4, 'trick: mesmeric mirror; Mirror Image, Alter Self'),
                   (5, 'Perturbing Stare'), (6, 'Greater Feint (bonus); trick: compel alacrity'), (7, 'Intense Pain; dazzling feint: surprise strike; Displacement'),
                   (8, 'trick: spectral smoke; stare –3'), (9, 'Manifold Stare'), (10, 'Greater Mesmerizing Feint (bonus); trick: misdirection; Invisibility, Greater'),
                   (11, 'Toughness; dazzling feint: blinding strike; shimmering body'), (12, 'masterful trick: vision of blood'),
                   (13, 'Compounded Pain; Shadow Evocation'), (14, 'Blinding Stare (bonus stare feat); masterful trick: spatial switch'),
                   (15, 'Confusing Stare; dazzling feint: critical strike'), (16, 'trick: astounding avoidance; Eyebite'), (17, 'Dodge'),
                   (18, 'masterful trick: free in body'), (19, 'Great Fortitude; dazzling feint: sloppy defense'), (20, 'Piercing Gaze capstone')],
           items=[('Rapier', 'your one martial weapon'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('[[Headband of Alluring Charisma]]', 'Bluff and DCs'), ('Chain shirt', 'in mithral')],
           weak=['Light armor and a d8 in melee: keep [[Mirror Image]] and [[Displacement]] up.', 'Feinting costs your move action every round.',
                 'No bold stares, so your spells land less often than a hypnotist\'s.'],
           eitr='Weapon Finesse is removed (finesse weapons use Dex): take Dodge at 1st. Improved Feint becomes Deft Maneuvers and Weapon Focus covers all light blades.',
           ask=[ask['feint']], waived=['Improved Feint', 'Greater Feint', 'Greater Mesmerizing Feint'], classes=[['Mesmerist', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Material Manipulator', rating=5, tags=['caster', 'buffer'],
           pitch='The mesmerist list plus every transmutation, glamer and shadow spell on the sorcerer/wizard list up to 6th: [[Enlarge Person]] and '
                 '[[Haste]] for the party, [[Slow]] and [[Baleful Polymorph]] for foes, [[Disintegrate]] for walls and golems. The stare still '
                 'makes your enchantments land.',
           online='1st ([[Enlarge Person]]); a big step at 7th ([[Haste]], [[Fly]], [[Slow]]); strong at 13th ([[Polymorph]]).',
           round='Round 1: [[Haste]] or [[Slow]], or a stared Will-save spell. Round 2+: control the main threat. Revision changes your look or an '
                 'ally\'s for infiltration.',
           build=[('Race', '[[Human]]: a bonus feat and +1/3 towering ego as favored class (the archetype keeps towering ego).'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Material Manipulator]]: loses consummate liar, the 2nd-level trick, manifold tricks, touch treatment and rule minds.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Improved Initiative]], [[Extend Spell]], [[Persistent Spell]], '
                            '[[Quicken Spell]], [[Spell Penetration]].'),
                  ('Tricks and stares', 'One trick implanted at a time all game: [[Gift of Will]] or [[Psychosomatic Surge]] in the front-liner. '
                                        'Bold stares: [[Disorientation]], [[Sapped Magic]], [[Psychic Inception]].'),
                  ('Spells known', '[[Enlarge Person]], [[Hideous Laughter]], [[Hold Person]], [[Mirror Image]], [[Haste]], [[Slow]], [[Fly]], '
                                   '[[Dominate Person]], [[Invisibility, Greater|greater invisibility]], [[Polymorph]], [[Baleful Polymorph]], '
                                   '[[Disintegrate]], [[Flesh to Stone]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); trick: gift of will; Enlarge Person, Hideous Laughter'),
                   (3, 'Extend Spell; bold stare: disorientation; revision'), (4, 'trick: psychosomatic surge; Hold Person, Mirror Image'),
                   (5, 'Toughness; mental potency'), (6, 'trick: mesmeric mirror'), (7, 'Persistent Spell; bold stare: sapped magic; Haste, Slow, Fly'),
                   (9, 'Craft Wondrous Item'), (10, 'Dominate Person, Invisibility, Greater'), (11, 'Greater Spell Focus (enchantment); bold stare: psychic inception'),
                   (12, 'masterful trick: mental fallback'), (13, 'Quicken Spell; Polymorph, Baleful Polymorph'), (15, 'Spell Penetration; bold stare: timidity'),
                   (16, 'Disintegrate, Flesh to Stone'), (17, 'Expanded Arcana'), (19, 'Greater Spell Penetration; bold stare: sluggishness'),
                   (20, 'revision as greater polymorph')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'long buffs'),
                  ('[[Runestone of Power]]', 'an extra Haste'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Only one trick implanted at a time, ever.', 'Few spells known for a huge list: choose buffs that help the whole party.'],
           ask=[ask['manipulator']], classes=[['Mesmerist', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Shadow Summoner', rating=4, tags=['summoner', 'illusionist'],
           pitch='An umbral mesmerist who calls shadow creatures 3 + Cha times a day, each lasting a minute a level: a summoner that never runs out '
                 'in a normal day. Illusion spells and Spell Focus (illusion) make the shadows and your phantasms hard to disbelieve.',
           online='1st (summon monster I shadows); better at 4th, 8th and 12th as the summons rise one spell level each time.',
           round='Round 1: shadow summoning (a standard action) or a control spell. Round 2+: the summons fight for minutes while you stare and cast.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Umbral Mesmerist]]: shadow summoning, umbral solipsism (foes take –Cha on saves to disbelieve your shadows), ephemeral '
                                'stare at 5th. One fewer spell a day of each level.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Shadow Conjuration]]).'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (illusion), [[Improved Initiative]], [[Persistent Spell]], [[Quicken Spell]], [[Expanded Arcana]].'),
                  ('Tricks and stares', 'Tricks at 2nd, 6th, 10th, 14th and 18th only: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Gift of Will]], '
                                        'then [[Spatial Switch]] and [[Mental Fallback]]. Bold stares: [[Disorientation]], [[Sapped Magic]], [[Psychic Inception]].'),
                  ('Spells known', '[[Color Spray]], [[Silent Image]], [[Hypnotic Pattern]], [[Mirror Image]], [[Displacement]], [[Major Image]], '
                                   '[[Shadow Conjuration]], [[Phantasmal Killer]], [[Shadow Evocation]], [[Mislead]], '
                                   '[[Shadow Enchantment, Greater|greater shadow enchantment]], [[Project Image]].')],
           levels=[(1, 'Spell Focus (illusion), Improved Initiative (human); shadow summoning (I); Color Spray, Silent Image'),
                   (2, 'trick: psychosomatic surge; umbral solipsism'), (3, 'Toughness; bold stare: disorientation'),
                   (4, 'shadow summoning (II); Hypnotic Pattern, Mirror Image'), (5, 'Greater Spell Focus (illusion); ephemeral stare'),
                   (6, 'trick: mesmeric mirror'), (7, 'Persistent Spell; bold stare: sapped magic; Displacement, Major Image'), (8, 'shadow summoning (III)'),
                   (9, 'Craft Wondrous Item'), (10, 'trick: gift of will; Shadow Conjuration, Phantasmal Killer'),
                   (11, 'Spell Penetration; bold stare: psychic inception'), (12, 'shadow summoning (IV)'), (13, 'Quicken Spell; Shadow Evocation, Mislead'),
                   (14, 'masterful trick: spatial switch'), (15, 'Expanded Arcana; bold stare: timidity'),
                   (16, 'shadow summoning (V); Shadow Enchantment, Greater; Project Image'), (17, 'Great Fortitude'), (18, 'masterful trick: mental fallback'),
                   (19, 'Extend Spell; bold stare: oscillation'), (20, 'shadow summoning (VI)')],
           items=[('[[Headband of Alluring Charisma]]', 'more summons and DCs'), ('[[Runestone of Power]]', 'makes up the lost slots'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['A foe that disbelieves takes half damage from your shadows.', 'Fewer spells a day and six fewer tricks than a mesmerist.'],
           classes=[['Mesmerist', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Chart Caster', rating=3, tags=['support', 'tricks'],
           pitch='Five minutes with the star charts each morning puts several tricks in one ally, even several copies of one trick: four '
                 '[[Psychosomatic Surge|psychosomatic surges]] or three [[Mesmeric Mirror|mesmeric mirrors]] in the fighter. Feign destiny turns a '
                 'failed roll into a success.',
           online='1st (two copies of a trick in one ally); better at 5th (two subjects) and 9th (three).',
           round='Morning: stack tricks in the front-liner. In the fight: stare and control; trigger one copy of each trick a round as the fighter '
                 'is hit; feign destiny as an immediate action on a missed save.',
           build=[('Race', '[[Halfling]]: +2 Dex and Cha, Small, and +1/3 trick a day as favored class.'),
                  ('Scores', 'Str 6 (8 – 2), Dex 16 (14 + 2), Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Chart Caster]]: subject of the stars and feign destiny, in place of touch treatment.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Extra Mesmerist Tricks]] three times, [[Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Toughness]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Astounding Avoidance]], [[Gift of Will]], then '
                                        '[[Spatial Switch]] and [[Free in Body]]. Bold stares: [[Disorientation]], [[Timidity]], [[Sapped Magic]].'),
                  ('Spells known', '[[Grease]], [[Hideous Laughter]], [[Glitterdust]], [[Hold Person]], [[Displacement]], [[Confusion]], '
                                   '[[Dominate Person]], [[Mind Fog]], [[Irresistible Dance]].')],
           levels=[(1, 'Extra Mesmerist Tricks; trick: psychosomatic surge; Grease, Hideous Laughter'), (2, 'trick: mesmeric mirror'),
                   (3, 'Improved Initiative; bold stare: disorientation; feign destiny +1'), (4, 'trick: astounding avoidance; Glitterdust, Hold Person'),
                   (5, 'Spell Focus (enchantment); two subjects of the stars'), (6, 'trick: gift of will; feign destiny +2'),
                   (7, 'Persistent Spell; bold stare: timidity; Displacement, Confusion'), (8, 'trick: spectral smoke'), (9, 'Extra Mesmerist Tricks; three subjects'),
                   (10, 'trick: compel alacrity; feign destiny +5; Dominate Person'), (11, 'Toughness; bold stare: sapped magic'),
                   (12, 'masterful trick: spatial switch'), (13, 'Extra Mesmerist Tricks; Mind Fog'), (14, 'masterful trick: free in body'),
                   (15, 'Greater Spell Focus (enchantment); bold stare: psychic inception'), (16, 'trick: misdirection; Irresistible Dance'),
                   (17, 'Quicken Spell'), (18, 'masterful trick: mental fallback'), (19, 'Spell Penetration; bold stare: oscillation'), (20, 'Piercing Gaze capstone')],
           items=[('[[Mask of the Mesmerist]]', 'a free trick a day'), ('[[Headband of Alluring Charisma]]', 'more tricks and feign destiny uses'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Implanting takes 5 minutes, so tricks spent in a fight are hard to replace before the next.', 'No touch treatment to remove conditions.',
                 'A Hidden Name 246 regional archetype.'],
           ask=[ask['regional']], classes=[['Mesmerist', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Spirit Walker', rating=4, tags=['enchanter', 'undead'],
           pitch='Charms, holds and dominations that work on undead: in a campaign full of ghouls and vampires, your spells stop being useless and '
                 'Command Undead keeps a few as servants. A dying humanoid under your stare fights on for you.',
           online='1st (the stare works on undead); strong at 5th (mind-affecting spells affect undead normally) and 6th (Command Undead).',
           round='Swift: stare. Standard: [[Hold Person]] or [[Hold Monster]] on undead as well as the living, or Command Undead on a mindless one.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Spirit Walker]]: undead inception, continued animation, Command Undead at 6th, master of the dead at 20th.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Gift of Will]], [[Mental Fallback]]. Bold stares: '
                                        '[[Disorientation]], [[Sapped Magic]], then [[Psychic Inception]] for constructs and vermin.'),
                  ('Spells known', '[[Hide from Undead]], [[Hideous Laughter]], [[Hold Person]], [[Command Undead]] (spell), [[Confusion]], [[Halt Undead]], '
                                   '[[Dominate Person]], [[Hold Monster]], [[Feeblemind]], [[Insanity]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); undead inception; trick: psychosomatic surge; Hideous Laughter, hide from undead'),
                   (2, 'trick: mesmeric mirror'), (3, 'Greater Spell Focus (enchantment); bold stare: disorientation; continued animation'),
                   (4, 'trick: gift of will; Hold Person, command undead (spell)'), (5, 'Toughness; undead fully affected'),
                   (6, 'Command Undead (archetype); trick: astounding avoidance'), (7, 'Persistent Spell; bold stare: sapped magic; Confusion, halt undead'),
                   (8, 'trick: spectral smoke'), (9, 'Craft Wondrous Item'), (10, 'trick: compel alacrity; Dominate Person, Hold Monster'),
                   (11, 'Spell Penetration; bold stare: psychic inception'), (12, 'masterful trick: mental fallback'), (13, 'Quicken Spell; Feeblemind'),
                   (14, 'masterful trick: spatial switch; continued animation as dominate monster'), (15, 'Expanded Arcana; bold stare: timidity'),
                   (16, 'trick: misdirection; Insanity'), (17, 'Great Fortitude'), (18, 'masterful trick: free in body'), (19, 'Extend Spell; bold stare: sluggishness'),
                   (20, 'master of the dead')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and Command Undead uses'), ('[[Cloak of Resistance]]', 'saves against energy drain'),
                  ('[[Rod of Metamagic, Persistent|Lesser persistent rod]]', 'save twice')],
           weak=['No touch treatment and no consummate liar: a poor face.', 'A band of undead slows play.'],
           ask=[ask['undead']], classes=[['Mesmerist', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Enchanting Courtesan', rating=4, tags=['face', 'enchanter', 'prestige'],
           pitch='A courtier and spy: covert spells nobody notices, enchantments delivered with a touch, and +1 to +3 DC against foes who think you '
                 'are a friend. Ten prestige levels keep nine caster levels.',
           online='5th (the prestige class); strong at 8th (hidden spell +1) and 13th (overwhelming touch: the target rolls saves twice).',
           round='Out of combat: Bluff, Diplomacy and covert [[Charm Person]], [[Suggestion]] and [[Dominate Person]]. In combat: stare, then '
                 '[[Hold Person]] or [[Confusion]] on a foe that was unaware of you.',
           build=[('Race', '[[Half-Elf]]: Skill Focus free at 1st (take Bluff) and +1/2 caster level for enchantment durations as favored class.'),
                  ('Scores', CASTER),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Hidden Revenge Goddess Courtesan]] (or [[Magical Lineage]]).'),
                  ('Feats', '[[Spell Focus]] (enchantment) by 5th, [[Improved Initiative]], [[Greater Spell Focus]], [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Skills', 'Bluff and Sense Motive 5 ranks, Knowledge (arcana) and Perform (dance) 2 ranks by 5th.'),
                  ('Spells known', 'By 5th, two divinations and two enchantments, one of each 2nd level: [[Comprehend Languages]], [[Anticipate Peril]], '
                                   '[[Detect Thoughts]], [[Hideous Laughter]], [[Hold Person]]. Later [[Charm Monster]], [[Confusion]], [[Dominate Person]], '
                                   '[[Modify Memory]], [[Feeblemind]], [[Suggestion, Mass|mass suggestion]].')],
           levels=[(1, 'Spell Focus (enchantment), Skill Focus (Bluff) (free half-elf); trick: psychosomatic surge; Hideous Laughter, Comprehend Languages'),
                   (2, 'trick: mesmeric mirror'), (3, 'Improved Initiative; bold stare: susceptibility; Anticipate Peril'),
                   (4, 'trick: gift of will; Hold Person, Detect Thoughts'), (5, 'Greater Spell Focus (enchantment); mental potency'),
                   (6, 'Enchanting Courtesan 1: covert spells, enchanting touch'), (7, 'Persistent Spell; courtesan 2: seductive intuition'),
                   (8, 'courtesan 3: hidden spell +1'), (9, 'Toughness; courtesan 4'), (10, 'courtesan 5: deluding touch'),
                   (11, 'Craft Wondrous Item; courtesan 6: hidden spell +2'), (12, 'courtesan 7: informative liaisons'),
                   (13, 'Quicken Spell; courtesan 8: overwhelming touch'), (14, 'courtesan 9: hidden spell +3'), (15, 'Spell Penetration; courtesan 10: touch of ecstasy'),
                   (16, 'mesmerist 6: trick'), (17, 'Expanded Arcana; mesmerist 7: bold stare: disorientation'), (18, 'mesmerist 8: stare –3, trick'),
                   (19, 'Greater Spell Penetration; mesmerist 9: three tricks implanted'), (20, 'mesmerist 10: trick, touch treatment (greater); your caster level is 19')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and skills'), ('[[Circlet of Persuasion]]', 'Charisma checks'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mesmerist features stop at 5th until 16th: one trick implanted, stare –2, one bold stare until 17th.', 'Hidden spell needs an unaware or trusting target.'],
           multiclass='Mesmerist 5, Enchanting Courtesan 10, then mesmerist 6 to 10. Spell Focus (enchantment), Bluff and Sense Motive 5 ranks, '
                      'Knowledge (arcana) and Perform 2 ranks, and the four spells by 5th. At 20th your caster level is 19.',
           classes=[['Mesmerist', 10], ['Enchanting Courtesan', 10]], sequence=[['Mesmerist', 5], ['Enchanting Courtesan', 10], ['Mesmerist', 5]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Veiled Illusionist', rating=3, tags=['illusionist', 'prestige'],
           pitch='Full casting, a sorcerer/wizard illusion spell added to your list at every prestige level, and disguises that fool true seeing '
                 'and become real at 10th. An infiltrator who also blinds, fascinates and kills with phantasms.',
           online='6th (the prestige class); strong at 10th ([[Shadow Conjuration]], [[Phantasmal Killer]]).',
           round='Round 1: [[Hypnotic Pattern]] or [[Phantasmal Killer]] on the stared foe. Round 2+: shadow spells, or [[Mislead]] to vanish. Out '
                 'of combat: a new face whenever you like.',
           build=[('Race', '[[Gnome]]: +2 Con and Cha and +1/3 trick a day.'),
                  ('Scores', 'Str 6 (8 – 2), Dex 14, Con 16 (14 + 2), Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Phantasmal Killer]]).'),
                  ('Feats', '[[Spell Focus]] and [[Greater Spell Focus]] (illusion), [[Improved Initiative]], [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Skills', 'Bluff and Disguise 5 ranks and Knowledge (arcana) 2 ranks by 5th.'),
                  ('Spells known', 'By 5th, three illusions, one of 2nd level: [[Color Spray]], [[Silent Image]], [[Hypnotic Pattern]], [[Mirror Image]]. '
                                   'Added sorcerer/wizard illusions: [[Illusory Maze]], [[Display Aversion]], [[Rainbow Pattern]], [[Shadow Step]], '
                                   '[[Scintillating Wall]], [[Shadow Transmutation]].')],
           levels=[(1, 'Spell Focus (illusion); trick: psychosomatic surge; Color Spray, Silent Image'), (2, 'trick: mesmeric mirror'),
                   (3, 'Improved Initiative; bold stare: disorientation'), (4, 'trick: gift of will; Hypnotic Pattern, Mirror Image'),
                   (5, 'Greater Spell Focus (illusion); two tricks implanted'), (6, 'Veiled Illusionist 1: veil pool, human veil (add a sorcerer/wizard illusion)'),
                   (7, 'Persistent Spell; illusionist 2: halfling veil'), (8, 'illusionist 3'), (9, 'Toughness; illusionist 4: elf veil'),
                   (10, 'illusionist 5: quick veil'), (11, 'Craft Wondrous Item; illusionist 6: gnome veil'), (12, 'illusionist 7'),
                   (13, 'Quicken Spell; illusionist 8: cyclops veil'), (14, 'illusionist 9'), (15, 'Spell Penetration; illusionist 10: naga veil, true veil'),
                   (16, 'mesmerist 6: trick'), (17, 'Expanded Arcana; mesmerist 7: bold stare: sapped magic'), (18, 'mesmerist 8: stare –3, trick'),
                   (19, 'Greater Spell Penetration; mesmerist 9'), (20, 'mesmerist 10: trick; your caster level is 20')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Runestone of Power]]', 'more phantasms'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mesmerist features stop at 5th until 16th.', 'Only 2 + Int skill ranks a level during the prestige class.'],
           multiclass='Mesmerist 5, Veiled Illusionist 10, then mesmerist 6 to 10. Spell Focus (illusion), Bluff and Disguise 5 ranks, Knowledge '
                      '(arcana) 2 ranks and three illusion spells by 5th. At 20th your caster level is 20.',
           classes=[['Mesmerist', 10], ['Veiled Illusionist', 10]], sequence=[['Mesmerist', 5], ['Veiled Illusionist', 10], ['Mesmerist', 5]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Cult Leader', rating=3, tags=['leader', 'support'],
           pitch='A cult master whose stare inspires an ally (+1 to +4 attack and weapon damage, a bonus on Will saves) instead of hurting a foe, '
                 'with Leadership free at 7th and enchantments on your followers that can\'t fail. Best at a table that allows Leadership.',
           online='1st (fanatical stare on the fighter); strong at 7th (Leadership) and 12th (die for me).',
           round='Swift: fanatical stare on the best attacker. Standard: control spells on foes. Followers aid your Diplomacy and soak hits.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Cult Master]]: insidious personality, fanatical stare, false healing, Leadership at 7th, reborn at 20th.'),
                  ('Traits', '[[Reactionary]], [[Charming]].'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Extra Mesmerist Tricks]], [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Gift of Will]], [[Mesmeric Mirror]], cult tricks (double) and at 12th the '
                                        'masterful die for me. Bold stares: [[Disorientation]], [[Sapped Magic]] (no 7th-level bold stare).'),
                  ('Spells known', '[[Hideous Laughter]], [[Command]], [[Hold Person]], [[Glitterdust]], [[Confusion]], [[Displacement]], '
                                   '[[Dominate Person]], [[Charm Person, Mass|mass charm person]], [[Mind Fog]], [[Hold Person, Mass|mass hold person]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); fanatical stare; trick: psychosomatic surge; Hideous Laughter, Command'),
                   (2, 'trick: gift of will'), (3, 'Extra Mesmerist Tricks; bold stare: disorientation; false healing'), (4, 'trick: mesmeric mirror; Hold Person, Glitterdust'),
                   (5, 'Toughness; manifold tricks (2)'), (6, 'trick: double (cult trick); false healing 2d8'), (7, 'Persistent Spell; Leadership (archetype); Confusion, Displacement'),
                   (8, 'trick: spectral smoke'), (9, 'Greater Spell Focus (enchantment)'), (10, 'trick: compel alacrity; fanatical devotion; Dominate Person'),
                   (11, 'Spell Penetration; bold stare: sapped magic'), (12, 'masterful trick: die for me'), (13, 'Quicken Spell; Charm Person, Mass, Mind Fog'),
                   (14, 'masterful trick: spatial switch'), (15, 'Expanded Arcana; bold stare: psychic inception'), (16, 'trick: astounding avoidance; Hold Person, Mass'),
                   (17, 'Great Fortitude'), (18, 'masterful trick: mental fallback'), (19, 'Extend Spell; bold stare: timidity'), (20, 'reborn')],
           items=[('[[Headband of Alluring Charisma]]', 'Leadership score and DCs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No painful stare and no consummate liar.', 'Everything after 7th assumes Leadership is allowed.'],
           ask=[ask['leadership']], classes=[['Mesmerist', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Mindwyrm Bully', rating=3, tags=['blaster', 'intimidate'],
           pitch='A dragon-themed mesmerist with a real area attack: phantasmagorical breath (a 30-ft. cone or 60-ft. line, 1d6 at 1st up to 10d6 '
                 'at 19th, Will negates) Cha bonus times a day, plus +1/2 level Intimidate and draconic tricks. Demoralize, then breathe on a group '
                 'whose Will saves are already low.',
           online='1st (breath); strong at 7th (4d6 breath and [[Confusion]]).',
           round='Swift: stare or [[Intimidating Glance]]. Standard: breath on a group, or a Will-save spell. Shaken stacks with your stare penalty.',
           build=[('Race', '[[Human]]: a bonus feat (take Persuasive or Toughness).'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Mindwyrm Mesmer]]: innate coercion and phantasmagorical breath, in place of consummate liar and painful stare.'),
                  ('Traits', '[[Reactionary]], [[Bully]].'),
                  ('Feats', '[[Intimidating Glance]], [[Spell Focus]] (enchantment), [[Improved Initiative]], [[Persistent Spell]], [[Toughness]], [[Quicken Spell]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], threatening mien, [[Mesmeric Mirror]], then frightful countenance. Bold '
                                        'stares: [[Nightmare]], [[Disorientation]], [[Sapped Magic]].'),
                  ('Spells known', '[[Command]], [[Hideous Laughter]], [[Castigate]], [[Hold Person]], [[Confusion]], [[Crushing Despair]], '
                                   '[[Dominate Person]], [[Mind Fog]], [[Eyebite]].')],
           levels=[(1, 'Intimidating Glance; breath 1d6; trick: psychosomatic surge; Command, Hideous Laughter'), (2, 'trick: threatening mien'),
                   (3, 'Spell Focus (enchantment); bold stare: nightmare; breath 2d6'), (4, 'trick: mesmeric mirror; Castigate, Hold Person'),
                   (5, 'Improved Initiative; breath 3d6'), (6, 'trick: gift of will'), (7, 'Persistent Spell; bold stare: disorientation; Confusion, Crushing Despair'),
                   (8, 'trick: spectral smoke'), (9, 'Toughness; breath 5d6'), (10, 'trick: compel alacrity; Dominate Person'),
                   (11, 'Greater Spell Focus (enchantment); bold stare: sapped magic'), (12, 'masterful trick: frightful countenance'),
                   (13, 'Quicken Spell; Mind Fog'), (14, 'masterful trick: spatial switch'), (15, 'Spell Penetration; bold stare: psychic inception'),
                   (16, 'trick: astounding avoidance; Eyebite'), (17, 'Great Fortitude'), (18, 'masterful trick: mental fallback'),
                   (19, 'Extend Spell; bold stare: timidity; breath 10d6'), (20, 'Piercing Gaze capstone')],
           items=[('[[Headband of Alluring Charisma]]', 'breath uses and DC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No painful stare, so no stare feats.', 'The breath is mind-affecting: mindless foes ignore it until [[Psychic Inception]] makes the stare work, and it still allows a Will save.'],
           classes=[['Mesmerist', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Painful Gaze', rating=3, tags=['stare', 'ranged'],
           pitch='No archetype: painful stare and stare feats on a hand crossbow or pistol. Every hit on the stared foe adds 1/2 level plus 1d6 per '
                 '3 levels (more with Intense Pain), and Manifold Stare and the stare feats add blindness, confusion or a lost Dex bonus to your own '
                 'and your allies\' hits.',
           online='5th (Perturbing Stare); strong at 7th (Intense Pain, Blinding Stare) and 13th (Compounded Pain).',
           round='Swift: stare. Standard: a shot, or a control spell. Free: painful stare with a stare feat rider on the first hit each round, '
                 'yours or an ally\'s (more with Manifold Stare).',
           build=[('Race', '[[Half-Orc]]: +2 Cha and +1/2 painful stare damage as favored class.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Reload]] (hand crossbow), [[Perturbing Stare]], [[Intense Pain]], '
                            '[[Blinding Stare]], [[Manifold Stare]], [[Compounded Pain]], [[Confusing Stare]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Misdirection]], [[False Flanker]], then [[Vision of Blood]]. '
                                        'Bold stares: [[Disorientation]], [[Timidity]], [[Sapped Magic]].'),
                  ('Spells known', '[[Hideous Laughter]], [[Grease]], [[Mirror Image]], [[Hold Person]], [[Displacement]], [[Confusion]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Shadow Evocation]], [[Eyebite]].')],
           levels=[(1, 'Point-Blank Shot; trick: psychosomatic surge; Hideous Laughter, Grease'), (2, 'trick: mesmeric mirror'),
                   (3, 'Precise Shot; bold stare: disorientation'), (4, 'trick: misdirection; Mirror Image, Hold Person'), (5, 'Perturbing Stare; mental potency'),
                   (6, 'trick: false flanker'), (7, 'Intense Pain; bold stare: timidity; Displacement, Confusion'), (8, 'trick: spectral smoke; stare –3'),
                   (9, 'Blinding Stare'), (10, 'trick: compel alacrity; Invisibility, Greater'), (11, 'Manifold Stare; bold stare: sapped magic'),
                   (12, 'masterful trick: vision of blood'), (13, 'Compounded Pain; Shadow Evocation'), (14, 'masterful trick: spatial switch'),
                   (15, 'Confusing Stare; bold stare: psychic inception'), (16, 'trick: gift of will; Eyebite'), (17, 'Rapid Reload (hand crossbow)'),
                   (18, 'masterful trick: mental fallback'), (19, 'Toughness; bold stare: sluggishness'), (20, 'Piercing Gaze capstone')],
           items=[('Hand crossbow', 'or a pistol at the Gambit (R0002)'), ('[[Headband of Alluring Charisma]]', 'stare feat DCs'),
                  ('[[Belt of Physical Might]]', 'Dex and Con')],
           weak=['3/4 BAB: your own hits are unreliable, so the stare feats work best on your allies\' hits.', 'A hand crossbow reloads slowly without Rapid Reload.'],
           eitr='Precise Shot needs no prerequisite: take it at 1st and Point-Blank Shot at 3rd.',
           classes=[['Mesmerist', 20]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Enigma Spy', rating=3, tags=['spy', 'skirmisher'],
           pitch='An enigma: your stare makes you invisible to its target (greater invisibility from 8th), sneak attack grows from 5th, and you slip '
                 'past detection magic at 11th. A spy and a skirmisher who stabs the foe that can\'t see him.',
           online='5th (sneak attack 1d6 on a foe that can\'t see you); strong at 8th (greater invisibility against the target).',
           round='Swift: stare (1 round of concealment, then invisible to it). Standard: attack with sneak attack, or a control spell the target '
                 'can\'t see coming.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 12, Wis 8, Cha 18 (16 + 2).'),
                  ('Archetype', '[[Enigma]]: solipsism, veiled steps, enigmatic stare, transfer affliction, sneak attack, detection void, absentia.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Weapon Finesse]], [[Improved Initiative]], [[Weapon Focus]] (light mace), '
                            '[[Spell Focus]] (enchantment), [[Toughness]], [[Dodge]].'),
                  ('Tricks and stares', 'Tricks: [[False Flanker]], [[Psychosomatic Surge]], [[Misdirection]], then [[Faked Death]]. Bold stares: '
                                        '[[Disorientation]], [[Infiltration]], [[Unaided]] (the stare counts as –1 for bold stares).'),
                  ('Spells known', '[[Hideous Laughter]], [[Disguise Self]], [[Invisibility]], [[Hold Person]], [[Displacement]], [[Nondetection]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Mislead]], [[Veil]].')],
           levels=[(1, 'Weapon Finesse, Improved Initiative (human); solipsism; trick: false flanker; Hideous Laughter, Disguise Self'),
                   (2, 'trick: psychosomatic surge'), (3, 'Weapon Focus (light mace); bold stare: disorientation'), (4, 'trick: misdirection; Invisibility, Hold Person'),
                   (5, 'Spell Focus (enchantment); sneak attack +1d6'), (6, 'trick: mesmeric mirror'), (7, 'Toughness; bold stare: infiltration; Displacement, Nondetection'),
                   (8, 'trick: spectral smoke; greater invisibility against the target'), (9, 'Dodge; sneak attack +2d6'),
                   (10, 'trick: compel alacrity; Invisibility, Greater'), (11, 'Persistent Spell; bold stare: unaided; detection void'),
                   (12, 'masterful trick: faked death'), (13, 'Great Fortitude; sneak attack +3d6; Mislead'), (14, 'masterful trick: spatial switch'),
                   (15, 'Greater Spell Focus (enchantment); bold stare: sapped magic'), (16, 'trick: gift of will; Veil'), (17, 'Quicken Spell; sneak attack +4d6'),
                   (18, 'masterful trick: concealing veil'), (19, 'Extend Spell; bold stare: timidity'), (20, 'absentia')],
           items=[('Light mace', 'a simple light weapon for Weapon Finesse'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('[[Headband of Alluring Charisma]]', 'DCs and tricks')],
           weak=['Your stare no longer lowers Will saves, so your spells land less often.', 'Creatures that see invisibility ignore solipsism.'],
           eitr='Weapon Finesse is removed (finesse weapons use Dex): take Dodge at 1st.',
           classes=[['Mesmerist', 20]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Fey Trickster', rating=3, tags=['caster', 'nature'],
           pitch='A mesmerist who came back from the First World: divine spells from the druid and ranger lists (as a hunter casts them) instead of '
                 'the mesmerist list, fey veils for disguise and charm, and true fey form at 20th. The stare, painful stare and tricks stay.',
           online='1st ([[Entangle]] on a stared foe\'s group); strong at 7th ([[Call Lightning]]) and 13th ([[Wall of Thorns]]).',
           round='Swift: stare. Standard: area control from the druid list ([[Entangle]], [[Spike Stones]]) or a summon. Tricks protect allies as usual.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', CASTER),
                  ('Archetype', '[[Fey Trickster]]: nature\'s lure (druid and ranger spells), feytouched, fey veils, one with the fey.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Improved Initiative]], [[Extend Spell]], [[Persistent Spell]], [[Toughness]], [[Quicken Spell]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Gift of Will]], [[Spatial Switch]]. Bold stares: '
                                        '[[Disorientation]], [[Sluggishness]], [[Sapped Magic]].'),
                  ('Spells known', 'Druid and ranger spells at the lower of their two levels: [[Entangle]], [[Charm Animal]], [[Barkskin]], '
                                   '[[Call Lightning]], [[Spike Stones]], [[Wall of Thorns]], [[Baleful Polymorph]], [[Fire Seeds]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); trick: psychosomatic surge; entangle, charm animal'),
                   (2, 'trick: mesmeric mirror; feytouched'), (3, 'Toughness; bold stare: disorientation; fey veil'), (4, 'trick: gift of will; barkskin'),
                   (5, 'Extend Spell; manifold tricks (2)'), (6, 'trick: astounding avoidance'), (7, 'Persistent Spell; bold stare: sluggishness; call lightning'),
                   (8, 'trick: spectral smoke; stare –3'), (9, 'Craft Wondrous Item'), (10, 'trick: compel alacrity; spike stones'),
                   (11, 'Spell Penetration; bold stare: sapped magic'), (12, 'masterful trick: spatial switch'), (13, 'Quicken Spell; wall of thorns, baleful polymorph'),
                   (14, 'masterful trick: mental fallback; fey veil as alter self'), (15, 'Greater Spell Focus (conjuration); bold stare: psychic inception'),
                   (16, 'trick: misdirection; fire seeds'), (17, 'Expanded Arcana'), (18, 'masterful trick: free in body'), (19, 'Great Fortitude; bold stare: timidity'),
                   (20, 'one with the fey (erlking: constant haste)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs, if your GM keeps Charisma'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['You lose the enchantment list your stare was built for.', 'The archetype says you cast "in just the same way as a hunter does"; '
                 'the hunter casts from Wisdom, so your casting ability is unclear.'],
           ask=[ask['fey']], classes=[['Mesmerist', 20]])

    # 15 --------------------------------------------------------------------------------------------
    c.path(name='The Vox', rating=3, tags=['blaster', 'melee'],
           pitch='A mesmerist who works through his voice: a compelling voice in place of the stare (works on anyone who hears, fails in silence), '
                 'sonic spells from the bard and wizard lists, and wounding words that add 1d6 + level sonic damage to a touch or a weapon hit.',
           online='3rd (wounding words); strong at 10th (subsonic strike, [[Shout]]).',
           round='Swift: compelling voice. Standard: wounding words through your weapon (the target also saves or takes –2 on everything), or a sonic '
                 'or enchantment spell.',
           build=[('Race', '[[Half-Orc]]: +2 Cha, and +1/2 painful stare damage as favored class (the voice still triggers painful stare).'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Vox]]: compelling voice, wounding words, subsonic strike; sonic spells added; your spells have verbal components.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Weapon Focus]] (spear), [[Toughness]], [[Persistent Spell]], [[Quicken Spell]].'),
                  ('Tricks and stares', 'Tricks: [[Psychosomatic Surge]], [[Mesmeric Mirror]], [[Compel Alacrity]], then [[Vision of Blood]]. Bold '
                                        'stares (through the voice): [[Disorientation]], [[Timidity]], [[Sapped Magic]].'),
                  ('Spells known', '[[Ear-Piercing Scream]], [[Hideous Laughter]], [[Piercing Shriek]], [[Hold Person]], [[Confusion]], [[Shout]], '
                                   '[[Dominate Person]], [[Mind Fog]], [[Shout, Greater|greater shout]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); compelling voice; trick: psychosomatic surge; ear-piercing scream, Hideous Laughter'),
                   (2, 'trick: mesmeric mirror'), (3, 'Weapon Focus (spear); bold stare: disorientation; wounding words'), (4, 'trick: compel alacrity; piercing shriek, Hold Person'),
                   (5, 'Toughness; manifold tricks (2)'), (6, 'trick: astounding avoidance'), (7, 'Persistent Spell; bold stare: timidity; Confusion'),
                   (8, 'trick: spectral smoke'), (9, 'Craft Wondrous Item'), (10, 'subsonic strike; shout, Dominate Person'),
                   (11, 'Greater Spell Focus (enchantment); bold stare: sapped magic'), (12, 'masterful trick: vision of blood'), (13, 'Quicken Spell; Mind Fog'),
                   (14, 'masterful trick: spatial switch'), (15, 'Spell Penetration; bold stare: psychic inception'), (16, 'trick: gift of will; greater shout'),
                   (17, 'Great Fortitude'), (18, 'masterful trick: mental fallback'), (19, 'Extend Spell; bold stare: sluggishness'), (20, 'Piercing Gaze capstone')],
           items=[('Spear', 'or another simple weapon for wounding words'), ('[[Headband of Alluring Charisma]]', 'DCs and wounding words uses'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Silence and deafness stop your voice and your spells.', 'Loses touch treatment, towering ego and the 10th-level trick.'],
           classes=[['Mesmerist', 20]])
