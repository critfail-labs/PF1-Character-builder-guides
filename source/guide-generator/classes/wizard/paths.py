"""Wizard tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR."""


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a wizard, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, school or archetype, feats, spells and items, then a level table from 1st to 20th. '
        'Use it with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; the teal EitR line says what '
        'changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 -------------------------------------------------------------------------------------------
    c.path(name='The Battlefield Controller', rating=5, tags=['ctrl', 'default'],
           pitch='Lock down whole groups with spells that ignore spell resistance, then let the party clean up. The strongest way to play a wizard, and the sample build.',
           online='1st ([[Grease]]); peaks from 7th ([[Black Tentacles]]) and again at 9th ([[Wall of Force]]).',
           round='Act first, drop [[Glitterdust]], [[Web]] or [[Black Tentacles]] on the most foes, quicken a second control spell from 9th, and shift away with a swift action if anything reaches you.',
           build=[('Race', '[[Elf]], [[Human]] or a 25 RP custom race with Quick Reactions.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Teleportation School]] (conjuration); oppose enchantment and necromancy. [[Divination School]] is the alternative.'),
                  ('Bond', 'Bonded object: an [[Amulet of Natural Armor]].'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Glitterdust]]).'),
                  ('Feats', '[[Improved Initiative]], [[Spell Focus]] and [[Greater Spell Focus]] (conjuration), [[Augment Summoning]], [[Craft Wondrous Item]], [[Persistent Spell]], [[Quicken Spell]], [[Extend Spell]].'),
                  ('Key spells', '[[Grease]], [[Glitterdust]], [[Web]], [[Create Pit]], [[Stinking Cloud]], [[Black Tentacles]], [[Solid Fog]], [[Wall of Force]], [[Acid Fog]], [[Forcecage]], [[Maze]].')],
           levels=[(1, 'Spell Focus (conj.), Improved Initiative; [[Grease]]'), (3, 'Craft Wondrous Item; [[Glitterdust]], [[Web]]'),
                   (5, 'Augment Summoning, Persistent Spell; [[Stinking Cloud]]'), (7, 'Greater Spell Focus; [[Black Tentacles]]'),
                   (9, 'Quicken Spell; [[Wall of Force]], [[Teleport]]'), (11, 'Spell Penetration; [[Acid Fog]], [[Contingency]]'),
                   (13, '[[Forcecage]], [[Simulacrum]]'), (15, 'Spell Perfection; [[Maze]], [[Mind Blank]]'),
                   (17, '[[Time Stop]], [[Wish]]'), (20, 'Maximize Spell; a second [[Time Stop]]')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Pearl of Power]]', 'cast your best control spell twice'),
                  ('[[Metamagic Rod, Persistent]]', 'persistent control without the slot cost'), ('[[Cloak of Resistance]]', '')],
           weak=['Mindless foes and creatures with freedom of movement shrug off grapples and nausea; keep [[Wall of Force]] and [[Slow]] ready.',
                 'Your allies must stay out of your areas: talk tactics before the fight.'],
           eitr='', ask=[ask['crafting']])

    # 2 -------------------------------------------------------------------------------------------
    c.path(name='The Diviner and Problem Solver', rating=5, tags=['buff', 'utility'],
           pitch='Always act first, buff the party, scout ahead and carry the right spell for every obstacle. Less flashy than control; never useless.',
           online='1st (forewarned and diviner\'s fortune); [[Haste]] at 5th and [[Teleport]] at 9th make it a party engine.',
           round='Act in every surprise round. Round 1: [[Haste]] the party, or a control spell if the fight is a crowd. After that, solve the problem in front of you: [[Dispel Magic]], [[Dimension Door]], [[Fly]].',
           build=[('Race', '[[Human]], [[Elf]] or [[Samsaran]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Divination School]] (or [[Foresight School]] for prescience); oppose enchantment and necromancy.'),
                  ('Bond', 'Familiar for scouting (a [[Compsognathus dinosaur]] adds initiative) or a bonded ring.'),
                  ('Feats', '[[Improved Initiative]], [[Extend Spell]], [[Craft Wondrous Item]], [[Persistent Spell]], [[Quicken Spell]], [[Craft Wand]].'),
                  ('Key spells', '[[Enlarge Person]], [[Haste]], [[Fly]], [[Dispel Magic]], [[Arcane Eye]], [[Scrying]], [[Dimension Door]], [[Teleport]], [[Overland Flight]], [[True Seeing]], [[Greater Teleport]], [[Mind Blank]], [[Foresight]].')],
           levels=[(1, 'Improved Initiative; [[Enlarge Person]], [[Mage Armor]]'), (3, 'Craft Wondrous Item; [[Invisibility]], [[Glitterdust]]'),
                   (5, 'Extend Spell (bonus); [[Haste]], [[Fly]]'), (7, 'Persistent Spell; [[Dimension Door]], [[Arcane Eye]]'),
                   (9, 'Quicken Spell; [[Teleport]], [[Overland Flight]]'), (11, '[[True Seeing]], [[Contingency]]'),
                   (13, '[[Greater Teleport]], [[Simulacrum]]'), (15, 'Opposition Research (bonus); [[Mind Blank]]'),
                   (17, '[[Foresight]], [[Wish]]'), (20, 'Heighten Spell')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Pearl of Power]]', 'a second [[Haste]]'), ('[[Handy Haversack]]', 'scrolls for every problem')],
           weak=['A buffer needs a party to buff. Alone, swap to the controller\'s spells.'],
           eitr='')

    # 3 -------------------------------------------------------------------------------------------
    c.path(name='The Invisible Spell Sniper (Spellslinger)', rating=3, tags=['snipe', 'stealth', 'flight'],
           pitch='Fly high, stay invisible, and fire rays, lines and cones through an arcane gun whose enhancement bonus makes them hit harder and harder to resist. '
                 'Fireball is out (a burst cannot go through the gun); [[Lightning Bolt]], [[Cone of Cold]] and the ray spells are in.',
           online='3rd with [[Scorching Ray]]; real from 7th ([[Greater Invisibility]]), best from 9th ([[Overland Flight]], a +2 gun).',
           round='Before the fight: [[Overland Flight]], [[Greater Invisibility]], take a perch out of reach. Round 1: a ray or line through the gun (its enhancement adds to the attack roll or the DC). '
                 'Move, or stay and keep firing: greater invisibility does not end when you attack. Below 7th, use [[Vanish]] and [[Invisibility]] to reposition and accept that each attack reveals you.',
           build=[('Race', '[[Ratfolk]] (Small: +1 to hit, +4 Stealth, Int and Dex) or [[Sylph]] (air affinity, feather fall).'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 17, Wis 11, Cha 8.'),
                  ('Archetype', '[[Spellslinger]]: arcane gun (replaces arcane bond), Gunsmithing and a battered gun, mage bullets. Four opposition schools: take enchantment, abjuration, conjuration and divination, '
                   'and keep evocation, illusion, transmutation and necromancy (rays, invisibility, flight).'),
                  ('Gun', 'A two-handed firearm. Enchant it ([[Greater Magic Weapon]] early, then [[Craft Magic Arms and Armor]]): its enhancement bonus is what makes this path work.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Scorching Ray]]).'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (ray), [[Spell Focus]] (evocation), [[Spell Specialization]] ([[Scorching Ray]]), [[Reach Spell]], [[Silent Spell]], [[Quicken Spell]], [[Craft Magic Arms and Armor]], [[Improved Initiative]].'),
                  ('Key spells', '[[Ray of Enfeeblement]], [[Scorching Ray]], [[Lightning Bolt]], [[Ray of Exhaustion]], [[Enervation]], [[Cone of Cold]], [[Disintegrate]], [[Polar Ray]]; '
                   'defence and position: [[Invisibility]], [[Fly]], [[Greater Invisibility]], [[Overland Flight]], [[Mislead]].'),
                  ('Skills', 'Stealth, Fly, Perception, Spellcraft. Sniping in Stealth after an attack is at –20 unless you are invisible.')],
           levels=[(1, 'Point-Blank Shot; [[Ray of Enfeeblement]]'), (3, 'Precise Shot; [[Scorching Ray]], [[Invisibility]]'),
                   (5, 'Weapon Focus (ray), Reach Spell (bonus); [[Fly]], [[Lightning Bolt]]'), (7, 'Spell Focus (evocation); [[Greater Invisibility]], [[Enervation]]'),
                   (9, 'Spell Specialization (scorching ray); [[Overland Flight]], [[Cone of Cold]]'), (10, 'Quicken Spell (bonus)'),
                   (11, 'Improved Initiative; [[Disintegrate]], [[Mislead]]'),
                   (13, 'Silent Spell; quickened [[Scorching Ray]]'), (15, 'Craft Magic Arms and Armor (bonus); [[Polar Ray]]'),
                   (17, '[[Energy Drain]]'), (19, 'Toughness')],
           items=[('a +1 to +5 firearm', 'your arcane gun'), ('[[Cloak of Elvenkind]]', 'Stealth'), ('[[Ring of Invisibility]]', 'escape before 7th'),
                  ('[[Winged Boots]]', 'flight before 9th'), ('[[Headband of Vast Intelligence]]', '')],
           weak=['A natural 1 on the spell\'s attack, or a natural 20 on a target\'s save, breaks the gun; a broken gun that breaks again explodes. Carry [[Mending]] and a spare gun.',
                 'Four opposition schools cost you [[Glitterdust]], [[Dimension Door]] and [[Teleport]] at double slots. You are a damage dealer, not a controller.',
                 '[[See Invisibility]], [[Glitterdust]] and true seeing undo your defence; fly high enough that melee cannot reach you.'],
           multiclass='None needed. A non-Spellslinger can play the same idea with [[Illusion School]] (invisibility field) and [[Reach Spell]], minus the gun bonus.',
           eitr='Precise Shot comes before Point-Blank Shot. Foes with Greater Shield Focus add their shield AC against your rays: prefer [[Lightning Bolt]] and [[Cone of Cold]] against them. '
                'Gambit (HOUSE RULE): firearms are simple weapons at a tenth of the price.',
           ask=[ask['gun']])

    # 4 -------------------------------------------------------------------------------------------
    c.path(name='The Shapechanger (natural-weapon melee wizard)', rating=3, tags=['shape', 'melee'],
           pitch='Grow claws with a swift action, then become a tiger, a dragon or a giant and tear into the front line, with mirror images and haste you cast before you change. '
                 'The magus-style wizard: weaker as a caster, scary in melee from 7th level.',
           online='1st with battleshaping claws (weak); real at 7th ([[Beast Shape II]]: Large, pounce, grab); best from 11th ([[Form of the Dragon I]]) and 17th ([[Shapechange]]).',
           round='Before the fight: [[Mage Armor]], [[False Life]], [[Mirror Image]] or [[Displacement]]. Round 1: [[Haste]] (or a quickened buff), then cast your form; pounce next round. '
                 'In form you cannot cast most spells, so buff first and change last. From 8th, the school\'s change shape gives you a form without spending a slot.',
           build=[('Race', '[[Human]] (bonus feat) or [[Half-Orc]] (+2 Str or Int).'),
                  ('Scores', 'Str 15, Dex 12, Con 14, Int 17, Wis 12, Cha 7. Forms add size bonuses to your own Str and Dex, so base Str still counts.'),
                  ('School', '[[Shapechange School]] (transmutation): battleshaping from 1st and change shape at 8th (beast shape II or elemental body I; III/II at 12th). Oppose enchantment and illusion.'),
                  ('Bond', 'Bonded object: an [[Amulet of Mighty Fists]] once you can afford it.'),
                  ('Traits', '[[Focused Mind]], [[Reactionary]].'),
                  ('Feats', '[[Improved Initiative]], [[Combat Casting]], [[Power Attack]], [[Extend Spell]], [[Toughness]], [[Improved Natural Attack]], [[Arcane Strike]], [[Quicken Spell]], [[Eldritch Claws]].'),
                  ('Discoveries', '[[Multimorph]] (change form mid-spell), [[Idealize]].'),
                  ('Key spells', 'Buffs: [[Mage Armor]], [[Shield]], [[False Life]], [[Mirror Image]], [[Haste]], [[Displacement]], [[Greater Invisibility]], [[Fire Shield]]. '
                   'Forms: [[Alter Self]], [[Beast Shape I]], [[Beast Shape II]], [[Monstrous Physique II]], [[Beast Shape III]], [[Form of the Dragon I]], [[Form of the Dragon II]], [[Form of the Dragon III]], [[Shapechange]].')],
           levels=[(1, 'Improved Initiative, Combat Casting; battleshaping claws'), (3, 'Power Attack; [[Alter Self]], [[Mirror Image]]'),
                   (5, 'Extend Spell (bonus); [[Beast Shape I]], [[Haste]]'), (7, 'Toughness; [[Beast Shape II]]'),
                   (9, 'Improved Natural Attack; [[Beast Shape III]]; change shape (8th)'), (11, 'Arcane Strike; [[Form of the Dragon I]]'),
                   (13, 'Eldritch Claws; [[Form of the Dragon II]]'), (15, 'Quicken Spell (bonus); [[Form of the Dragon III]]'),
                   (17, '[[Shapechange]]'), (20, 'Multimorph or Idealize (bonus)')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on natural attacks'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Ring of Freedom of Movement]]', 'grapples'), ('[[Metamagic Rod, Extend]]', 'longer forms')],
           weak=['A d6 class with 1/2 BAB: you hit less often than a martial, and polymorph spells last minutes, not all day. Pick your fights.',
                 'You cannot cast in most forms. Without EitR there is no Natural Spell for a wizard.',
                 'Natural-attack feats need natural weapons you have only in form: see Ask your GM.'],
           multiclass='A one-level sorcerer dip (draconic or abyssal claws) or the [[Eldritch Knight]] for BAB are possible, but each costs a spell level. Stay single-classed.',
           eitr='Natural Spell works with the school\'s change shape (Wis 13): you can cast in your change shape forms, though not in forms from polymorph spells. Power Attack becomes the free Risky Strike option, freeing a feat.',
           ask=[ask['natural']])

    # 5 -------------------------------------------------------------------------------------------
    c.path(name='The Summoner', rating=4, tags=['sum', 'ctrl'],
           pitch='Fill the battlefield with augmented celestial and fiendish allies, elementals and bound outsiders. Your summons flank, block, grapple and soak hits while you control.',
           online='1st, but weak until 5th ([[Summon Monster III]] with [[Augment Summoning]]); strong at every level after.',
           round='Round 1: summon (a full round) from behind cover, or control if the foes are already close. Round 2+: direct summons into flanks and blocks, and add control spells.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Conjuration School]] (summoner\'s charm: summons last longer); oppose enchantment and necromancy.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Improved Initiative]], [[Extend Spell]], [[Quicken Spell]], [[Craft Wondrous Item]].'),
                  ('Key spells', '[[Summon Monster I]] to [[Summon Monster IX]], [[Planar Binding, Lesser]], [[Planar Binding]], [[Greater Planar Binding]], [[Gate]]; control from the controller path.')],
           levels=[(1, 'Spell Focus (conj.), Improved Initiative; [[Summon Monster I]]'), (3, 'Augment Summoning; [[Summon Monster II]]'),
                   (5, 'Superior Summoning; [[Summon Monster III]]'), (7, 'Craft Wondrous Item; [[Summon Monster IV]]'),
                   (9, 'Quicken Spell; [[Summon Monster V]], [[Planar Binding, Lesser]]'), (11, '[[Summon Monster VI]], [[Planar Binding]]'),
                   (13, '[[Summon Monster VII]]'), (15, '[[Summon Monster VIII]], [[Greater Planar Binding]]'), (17, '[[Summon Monster IX]], [[Gate]]'), (20, 'Spell Perfection')],
           items=[('[[Metamagic Rod, Extend]]', 'longer summons'), ('[[Pearl of Power]]', '')],
           weak=['Summoning takes a full round. Summon before the fight when you can, or open with control.',
                 'Many summons slow the table down: keep their stat blocks ready.'],
           eitr='', ask=[])

    # 6 -------------------------------------------------------------------------------------------
    c.path(name='The Eldritch Knight (weapon gish)', rating=3, tags=['gish', 'melee'],
           pitch='Sword in hand, spells in the other: a fighter\'s attacks with a wizard\'s buffs and blasts. You trade two spell levels for full BAB and combat feats.',
           online='7th, when Eldritch Knight levels start; strong from 11th (spell critical at Eldritch Knight 10 comes at 16th).',
           round='Before the fight: [[Mage Armor]] or real armor with [[Still Spell]], [[Mirror Image]]. Round 1: [[Haste]], or a quickened [[Shield]] from 9th, then full attack. '
                 'Use [[Transformation]] only when you are done casting: it ends your spellcasting for its duration.',
           build=[('Race', '[[Human]] (feat) or [[Half-Orc]] (falchion or greataxe familiarity).'),
                  ('Scores', 'Str 15, Dex 14, Con 14, Int 16, Wis 10, Cha 8.'),
                  ('Classes', 'Fighter 1 / Wizard 5 / [[Eldritch Knight]] 10 / Wizard 4. Caster level 18 at 20th.'),
                  ('School', '[[Transmutation School]] (physical enhancement) or [[Divination School]] (initiative); oppose enchantment and necromancy.'),
                  ('Bond', 'Bonded weapon.'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]], [[Arcane Strike]], [[Combat Casting]], [[Improved Initiative]], [[Quicken Spell]], [[Toughness]], [[Furious Focus]]; fighter and Eldritch Knight bonus feats for the weapon tree.'),
                  ('Key spells', '[[Shield]], [[Enlarge Person]], [[Mirror Image]], [[Haste]], [[Displacement]], [[Greater Invisibility]], [[Fire Shield]], [[Transformation]].')],
           levels=[(1, 'Fighter 1: Power Attack, Weapon Focus, Improved Initiative'), (3, 'Wizard 2: Combat Casting; [[Shield]]'),
                   (5, 'Wizard 4: Arcane Strike; [[Mirror Image]]'), (6, 'Wizard 5: [[Haste]]; meets Eldritch Knight entry'),
                   (7, 'Eldritch Knight 1: bonus combat feat (Furious Focus)'), (9, 'Eldritch Knight 3: Toughness'),
                   (11, 'EK 5: Quicken Spell; [[Greater Invisibility]]'), (13, 'EK 7: [[Transformation]] for emergencies'),
                   (16, 'EK 10: spell critical'), (20, 'Wizard 4: 9th-level spells at 20th')],
           items=[('a +1 to +5 weapon', ''), ('[[Belt of Giant Strength]]', ''), ('a [[Mithral|mithral]] chain shirt', 'light armor once you have the feats'), ('[[Cloak of Resistance]]', '')],
           weak=['You cast two spell levels behind a pure wizard. Your DCs are low: favour buffs and no-save spells.',
                 'Armor needs Light Armor Proficiency and Arcane Armor Training, or Still Spell for every spell. Most EKs use [[Mage Armor]] and [[Shield]].'],
           multiclass='Fighter 1 gives every martial weapon and the first combat feat. The single-class alternative is the [[Sword Binder]] archetype.',
           eitr='Power Attack is the free Risky Strike option, and Weapon Proficiency covers a whole weapon group: two fighter feats freed. Dodge and Mobility merge.',
           classes=[['Fighter', 1], ['Wizard', 9], ['Eldritch Knight', 10]],
           sequence=[['Fighter', 1], ['Wizard', 5], ['Eldritch Knight', 10], ['Wizard', 4]])

    # 7 -------------------------------------------------------------------------------------------
    c.path(name='The Arcane Trickster', rating=3, tags=['snipe', 'skills', 'stealth'],
           pitch='A rogue-wizard who sneak attacks with rays from invisibility, steals at range and still casts 9th-level spells. See the Rogue guide for the full build (Nix Vantal).',
           online='5th with early entry; strong from 9th, when greater invisibility and sneak-attack rays line up.',
           round='Greater invisibility, then sneak attack every ray: [[Scorching Ray]] adds your sneak attack dice to one ray.',
           build=[('Race', '[[Elf]], [[Human]] or a 25 RP custom race.'),
                  ('Scores', 'Str 8, Dex 16, Con 12, Int 18, Wis 10, Cha 8.'),
                  ('Classes', 'Unchained Rogue 1 / Wizard 3 / [[Arcane Trickster]] 10 / Wizard 6. Caster level 19.'),
                  ('Feats', '[[Accomplished Sneak Attacker]] (rogue 1 enters at 5th), [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (ray), [[Quicken Spell]], [[Improved Initiative]].'),
                  ('Key spells', '[[Scorching Ray]], [[Invisibility]], [[Greater Invisibility]], [[Enervation]], [[Disintegrate]], [[Polar Ray]].')],
           levels=[(1, 'Rogue 1: Accomplished Sneak Attacker'), (2, 'Wizard 1'), (4, 'Wizard 3: [[Scorching Ray]], [[Invisibility]]'),
                   (5, 'Arcane Trickster 1'), (7, 'AT 3: [[Greater Invisibility]]'), (9, 'AT 5: tricky spells; Quicken Spell'),
                   (13, 'AT 9: invisible thief'), (14, 'AT 10'), (20, 'Wizard 9: 9th-level spells')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Elvenkind]]', '')],
           weak=['Behind a wizard by one spell level until 14th.'],
           eitr='Precise Shot first; Point-Blank Shot after.', ask=[ask['asa']],
           classes=[['Rogue (Unchained)', 1], ['Wizard', 9], ['Arcane Trickster', 10]],
           sequence=[['Rogue (Unchained)', 1], ['Wizard', 3], ['Arcane Trickster', 10], ['Wizard', 6]])

    # 8 -------------------------------------------------------------------------------------------
    c.path(name='The Necromancer and the Undead Army', rating=2, tags=['necro', 'sum'],
           pitch='Raise skeletons and zombies that stay, then command ghouls, wraiths and vampires. A permanent army instead of summons, at the cost of a lot of table management and GM buy-in.',
           online='7th ([[Animate Dead]]); real at 11th ([[Create Undead]]) and 15th ([[Create Greater Undead]]).',
           round='Your undead advance; you stay behind them with control and debuffs ([[Ray of Enfeeblement]], [[Enervation]], [[Waves of Fatigue]]).',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Necromancy School]] (power over undead gives Command Undead) or [[Undead School]]; or the [[Undead Master]] archetype (evil only).'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Undead Master]], [[Improved Initiative]], [[Extend Spell]], [[Craft Wondrous Item]], [[Thanatopic Spell]].'),
                  ('Key spells', '[[Command Undead]], [[False Life]], [[Animate Dead]], [[Enervation]], [[Create Undead]], [[Circle of Death]], [[Control Undead]], [[Create Greater Undead]].')],
           levels=[(1, 'Spell Focus (necro.), Improved Initiative; [[Chill Touch]]'), (3, 'Craft Wondrous Item; [[Command Undead]], [[False Life]]'),
                   (5, '[[Vampiric Touch]], [[Halt Undead]]'), (7, 'Undead Master; [[Animate Dead]], [[Enervation]]'),
                   (9, 'Extend Spell'), (11, '[[Create Undead]], [[Circle of Death]]'), (13, '[[Control Undead]], [[Finger of Death]]'),
                   (15, '[[Create Greater Undead]]'), (17, '[[Energy Drain]], [[Wail of the Banshee]]')],
           items=[('onyx gems', 'material component for [[Animate Dead]]'), ('[[Headband of Vast Intelligence]]', '')],
           weak=['Animate dead and create undead are evil spells; most good parties and many towns will not accept an army.',
                 'Large armies slow the game. Agree with your GM how many undead you bring.'],
           eitr='', ask=[ask['undead']])

    # 9 -------------------------------------------------------------------------------------------
    c.path(name='The Evoker Blaster', rating=3, tags=['blast'],
           pitch='Big numbers: intensified fireballs, empowered chain lightning, dazing blasts. Reliable and fun; control does more from 7th, but a blaster ends fights against swarms.',
           online='1st; strong at 5th ([[Fireball]]) and again at 11th ([[Chain Lightning]]).',
           round='Open with the biggest area blast, dazing from 9th; finish single targets with rays.',
           build=[('Race', '[[Elf]], [[Human]] or [[Tiefling]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Evocation School]] (intense spells) or [[Admixture School]]; oppose enchantment and necromancy.'),
                  ('Feats', '[[Spell Focus]] (evocation), [[Intensified Spell]], [[Empower Spell]], [[Dazing Spell]], [[Selective Spell]], [[Elemental Spell]], [[Point-Blank Shot]], [[Precise Shot]].'),
                  ('Key spells', '[[Magic Missile]], [[Scorching Ray]], [[Fireball]], [[Lightning Bolt]], [[Wall of Fire]], [[Cone of Cold]], [[Chain Lightning]], [[Delayed Blast Fireball]], [[Polar Ray]], [[Meteor Swarm]].')],
           levels=[(1, 'Spell Focus (evoc.); [[Magic Missile]]'), (3, 'Craft Wondrous Item; [[Scorching Ray]]'), (5, 'Point-Blank Shot, Empower Spell; [[Fireball]]'),
                   (7, 'Precise Shot; [[Wall of Fire]]'), (9, 'Intensified Spell; [[Cone of Cold]]'), (10, 'Quicken Spell (bonus)'),
                   (11, 'Selective Spell; [[Chain Lightning]]'), (13, 'Dazing Spell; [[Delayed Blast Fireball]]'), (15, '[[Polar Ray]]'), (17, '[[Meteor Swarm]]')],
           items=[('[[Metamagic Rod, Quicken]]', ''), ('[[Headband of Vast Intelligence]]', '')],
           weak=['Energy resistance and immunity. Carry two damage types, or Elemental Spell.'],
           eitr='Elemental Spell costs no spell level: switch energy types for free. Precise Shot before Point-Blank Shot.')

    # 10 ------------------------------------------------------------------------------------------
    c.path(name='The Mystic Theurge', rating=3, tags=['buff', 'heal', 'dual'],
           pitch='Wizard and cleric (or oracle) spells at once: healing, divine buffs and arcane control in one character. Both lists arrive late.',
           online='7th (Mystic Theurge 1); good from 13th.',
           round='Divine buffs and healing on the party, arcane control on the foes. The combined spells ability lets you prepare one list\'s spells in the other\'s slots later.',
           build=[('Race', '[[Human]] or [[Samsaran]] (Int and Wis).'),
                  ('Scores', 'Str 8, Dex 13, Con 14, Int 17, Wis 16, Cha 7.'),
                  ('Classes', 'Wizard 3 / Cleric 3 / [[Mystic Theurge]] 10 / Wizard 4. Arcane caster level 17, divine 13.'),
                  ('Feats', '[[Improved Initiative]], [[Craft Wondrous Item]], [[Extend Spell]], [[Quicken Spell]].'),
                  ('Key spells', '[[Haste]], [[Glitterdust]], [[Black Tentacles]], [[Wall of Force]] (arcane) plus the cleric\'s healing and buffs.')],
           levels=[(1, 'Wizard 1'), (3, 'Wizard 3: 2nd-level arcane'), (6, 'Cleric 3: 2nd-level divine'), (7, 'Mystic Theurge 1'),
                   (11, 'MT 5: 4th-level arcane'), (16, 'MT 10: spell synthesis'), (20, 'Wizard 7: 9th-level arcane')],
           items=[('[[Headband of Mental Prowess]]', 'Int and Wis together')],
           weak=['9th-level arcane spells only at 20th (caster level 17); divine spells stop at 7th level (caster level 13).', 'Two key abilities to raise.'],
           eitr='', multiclass='Cleric 3 is the standard divine entry; oracle works the same with Cha.',
           classes=[['Wizard', 7], ['Cleric', 3], ['Mystic Theurge', 10]],
           sequence=[['Wizard', 3], ['Cleric', 3], ['Mystic Theurge', 10], ['Wizard', 4]])

    # 11 ------------------------------------------------------------------------------------------
    c.path(name='The Hidden Sin Empire Save-or-Suck', rating=4, tags=['ctrl', 'ench'],
           pitch='Two extra slots every spell level for your best school spell, stacked DCs and Persistent Spell: one spell, two saves, fight over. You give up two whole schools for good.',
           online='1st; strongest from 7th (persistent spells) and 11th.',
           round='The same high-DC spell twice: persistent [[Hold Person]], [[Slow]] or [[Confusion]], then the next. Keep a no-save fallback for immune foes.',
           build=[('Race', '[[Elf]] or [[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('Archetype', '[[Hidden Sin Empire Specialist]] in enchantment or transmutation. Read which two schools your sin school prohibits before you pick: they are gone for good.'),
                  ('Feats', '[[Spell Focus]], [[Greater Spell Focus]], [[Persistent Spell]], [[Heighten Spell]], [[Quicken Spell]], [[Improved Initiative]], [[Dazing Spell]].'),
                  ('Key spells', 'Enchantment: [[Hideous Laughter]], [[Hold Person]], [[Confusion]], [[Dominate Person]], [[Feeblemind]], [[Irresistible Dance]], [[Dominate Monster]]. '
                   'Transmutation: [[Slow]], [[Baleful Polymorph]], [[Flesh to Stone]].')],
           levels=[(1, 'Spell Focus, Improved Initiative'), (5, 'Persistent Spell (bonus); [[Slow]] or [[Hold Person]]'), (7, 'Greater Spell Focus; [[Confusion]]'),
                   (9, 'Quicken Spell; [[Dominate Person]], [[Baleful Polymorph]]'), (11, 'Heighten Spell; [[Flesh to Stone]]'),
                   (15, '[[Irresistible Dance]]'), (17, '[[Dominate Monster]]')],
           items=[('[[Metamagic Rod, Persistent]]', ''), ('[[Headband of Vast Intelligence]]', '')],
           weak=['Mind-affecting immunity (undead, constructs, many outsiders) shuts enchantment down; transmutation has fewer immunities.',
                 'Prohibited schools are not on your list at all, not even at double cost.'],
           eitr='')

    # 12 ------------------------------------------------------------------------------------------
    c.path(name='The Illusionist and Infiltrator', rating=4, tags=['ill', 'stealth', 'ctrl'],
           pitch='Fake walls, fake allies, invisibility for the party and shadow copies of real spells. The wizard who wins fights before they start and talks the party past guards.',
           online='1st ([[Silent Image]]); invisibility field at 8th and [[Shadow Evocation]] at 9th.',
           round='Block lines of sight and split the enemy with illusions; go invisible with the school power; use shadow spells for damage you did not prepare.',
           build=[('Race', '[[Gnome]] (+1 illusion DC), [[Wayang]] or [[Elf]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('School', '[[Illusion School]], or [[Shadow School]] / [[Deception School]]; oppose necromancy and enchantment.'),
                  ('Feats', '[[Spell Focus]] (illusion), [[Improved Initiative]], [[Silent Spell]], [[Extend Spell]], [[Quicken Spell]]; discovery [[Resilient Illusions]].'),
                  ('Key spells', '[[Silent Image]], [[Disguise Self]], [[Invisibility]], [[Mirror Image]], [[Major Image]], [[Displacement]], [[Greater Invisibility]], [[Illusory Wall]], [[Shadow Evocation]], [[Mislead]], [[Project Image]], [[Invisibility, Mass]].')],
           levels=[(1, 'Spell Focus (illusion); [[Silent Image]]'), (3, '[[Invisibility]], [[Mirror Image]]'), (5, '[[Major Image]], [[Displacement]]'),
                   (7, '[[Greater Invisibility]], [[Illusory Wall]]'), (8, 'invisibility field; Resilient Illusions'), (9, '[[Shadow Evocation]]'),
                   (11, '[[Mislead]]'), (13, '[[Project Image]], [[Invisibility, Mass]]')],
           items=[('[[Hat of Disguise]]', ''), ('[[Sleeves of Many Garments]]', '')],
           weak=['Illusions depend on your GM\'s rulings about disbelief; agree how they work at your table.', 'True seeing ends the show.'],
           eitr='', ask=[ask['illusion']])

    # 13 ------------------------------------------------------------------------------------------
    c.path(name='The Crafter and Party Armorer', rating=3, tags=['craft', 'buff'],
           pitch='Every item at half price, for you and the whole party. The crafter turns the party\'s gold into twice the gear.',
           online='3rd ([[Craft Wondrous Item]]); strong at 5th, 7th and 9th as each crafting feat arrives.',
           round='Fights like the controller or diviner. The difference is between adventures.',
           build=[('Race', '[[Human]].'),
                  ('School', '[[Universalist School]] with the [[Hidden Capital City: Hidden Arcane Academy Crafter School]] focus (a bonus crafting feat at 3rd), or any school.'),
                  ('Bond', 'Familiar with the [[Valet]] archetype (shares your Craft skills and item creation feats).'),
                  ('Traits', '[[Hedge Magician]], [[Classically Schooled]].'),
                  ('Feats', '[[Craft Wondrous Item]], [[Craft Magic Arms and Armor]], [[Craft Wand]], [[Forge Ring]], [[Craft Rod]], [[Craft Staff]].')],
           levels=[(1, 'Scribe Scroll'), (3, 'Craft Wondrous Item'), (5, 'Craft Magic Arms and Armor, Craft Wand'), (7, 'Forge Ring'),
                   (9, 'Craft Rod'), (11, 'Craft Staff'), (15, '[[Fabricate]] for mundane goods')],
           items=[('everything', 'at half price')],
           weak=['Crafting takes days (1 day per 1,000 gp). Fast-paced campaigns leave no time.'],
           eitr='', ask=[ask['crafting']])

    # 14 ------------------------------------------------------------------------------------------
    c.path(name='The Siege Mage (artillery)', rating=2, tags=['snipe', 'campaign'],
           pitch='Bond with a ballista or catapult, fire it from 30 ft. away and pour spells into its shots. Great in a war campaign, useless in a dungeon.',
           online='1st, if your campaign has siege engines.',
           round='Fire the bonded engine and sacrifice a spell as a swift action for +level to hit and +3 × level damage.',
           build=[('Archetype', '[[Siege Mage]]: Siege Engineer bonus feat, siege engine bond, empower siege engine.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 18, Wis 12, Cha 8.'),
                  ('Feats', '[[Improved Initiative]], [[Craft Wondrous Item]], [[Quicken Spell]].')],
           levels=[(1, 'siege engine bond'), (10, 'fire the engine without a crew')],
           items=[('a siege engine', '')],
           weak=['Needs siege engines and open battlefields.'],
           eitr='')

    # 15 ------------------------------------------------------------------------------------------
    c.path(name='The Familiar Master', rating=2, tags=['familiar', 'utility'],
           pitch='A school familiar that holds your spells and uses your school powers, or an improved familiar that scouts and fights.',
           online='1st; better at 7th with [[Improved Familiar]].',
           round='Your familiar uses your school power or delivers touch spells while you cast.',
           build=[('Archetype', '[[Familiar Adept]] (the familiar is your spellbook and uses school powers), or a normal wizard with a familiar archetype.'),
                  ('Familiar', '[[School Familiar]], [[Sage]] or [[Protector]]; at 7th, [[Dragon, faerie]] or [[Imp (Devil)]].'),
                  ('Feats', '[[Improved Familiar]], [[Improved Initiative]], [[Toughness]].')],
           levels=[(1, 'school familiar'), (4, 'lesser school power (Familiar Adept)'), (7, 'Improved Familiar'), (8, 'greater school power')],
           items=[('[[Amulet of Natural Armor]]', 'for the familiar')],
           weak=['Losing the familiar costs you your spellbook (Familiar Adept) or its bonuses. Keep it safe.'],
           eitr='')
