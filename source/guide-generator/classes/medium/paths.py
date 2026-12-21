"""Medium tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array costs 25 points before racial modifiers (checked by guidegen/checks.py). Archetype features were read from each archetype's
text in builder-ref; prestige class levels and requirements from each class's table and text. Spirit powers, archmage and hierophant
picks and other class options are written in lower case on level lines, so the spell-level check (which reads the medium table, not the
mesmerist table archmage arcana uses) never mistakes them for medium spells of the same name."""

LEVELS_NOTE = ('Medium spell level N arrives at medium level 4, 7, 10 and 13 for N = 1 to 4. Archmage and hierophant days use the mesmerist '
               'table: picks of level 1 to 6 at 1st, 4th, 7th, 10th, 13th and 16th. Spirit powers arrive at 1st, 6th, 11th and 17th; feats at '
               'every odd level.')

WARRIOR = 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 10, Cha 14.'
CASTER = 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'
BALANCED = 'Str 15 (13 + 2), Dex 14, Con 14, Int 12, Wis 10, Cha 16.'

CHAMPION_EITR = ('Power Attack is gone (Risky Strike is free at BAB +1) and Furious Focus has nothing to build on: take Combat Reflexes at 3rd and '
                 'Step Up at 5th. Weapon Focus covers all heavy blades. Champion\'s prowess needs a weapon-group ruling (ASK YOUR GM).')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a medium, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, traits, feats, main legends and spells known, then a level table from 1st to 20th. '
        'Use it with the rated chapters: every linked name goes to its rating. Paths assume 25-point buy and official rules; scores include racial '
        'modifiers. ' + LEVELS_NOTE + ' Level tables list the spells known worth taking; fill the rest from [[ch:spells]]. The teal EitR line '
        'says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Spirit Warrior', rating=5, tags=['champion', 'melee', 'default'],
           pitch='The default medium: channel the [[Champion]] most days and fight with a greatsword. The spirit bonus adds to attack, damage and '
                 'Fortitude, the seance boon gives the whole party +2 damage, [[Sudden Attack]] adds an attack to every full attack at 6th and '
                 '[[Fleet Charge]] lets you move and full attack at 11th. On days the party needs something else you channel it, a step behind '
                 'a medium built for it.',
           online='1st (spirit bonus, martial weapons, Power Attack at 3rd); strong at 6th (sudden attack) and 11th (fleet charge).',
           round='Swift: fleet charge (11th) to close and full attack. Otherwise move in and attack, then full attack with sudden attack every round '
                 'after. Free: surge a missed attack or failed Fortitude save. Cast [[Haste]] or [[Heroism]] before the fight, never after your '
                 'influence reaches 3 (the champion\'s penalty cuts your caster level).',
           build=[('Race', '[[Human]]: a bonus feat, and +1/4 free surge with a taboo as favored class.'),
                  ('Scores', WARRIOR),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Heirloom Weapon]] (greatsword: matches the one-weapon taboo), [[Reactionary]].'),
                  ('Feats', 'The champion column of the feat plans: [[Spirit Focus]] (champion), [[Power Attack]], [[Furious Focus]], [[Weapon Focus]] '
                            '(greatsword), [[Improved Critical]], [[Legendary Influence]] (champion: [[Cleave]] or a second weapon feat).'),
                  ('Legends', 'Champion four days in five; marshal when the party is strong, hierophant when nobody heals. Taboo: the named weapon.'),
                  ('Spells known', '[[Enlarge Person]], [[Remove Fear]], [[Heroism]], [[Haste]], [[Bull\'s Strength]], [[Fly]], [[Displacement]], '
                                   '[[Freedom of Movement]], [[Spirit-Bound Blade]].')],
           levels=[(1, 'Spirit Focus (champion), Improved Initiative (human); champion: martial weapons, spirit bonus +1'),
                   (2, 'taboo (named greatsword), shared seance'), (3, 'Power Attack'), (4, 'spirit bonus +2; Enlarge Person, Remove Fear'),
                   (5, 'Furious Focus'), (6, 'sudden attack'), (7, 'Weapon Focus (greatsword); Heroism, Haste'), (8, 'spirit bonus +3; BAB +6'),
                   (9, 'Iron Will; propitiation'), (10, 'surge 1d8; Fly, Displacement'), (11, 'Improved Critical (greatsword); fleet charge'),
                   (12, 'spirit bonus +4'), (13, 'Legendary Influence; Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Toughness; trance of three (inspiring call or energy font)'), (16, 'spirit bonus +5'),
                   (17, 'Great Fortitude; legendary champion: Weapon Specialization (bonus: greatsword), Greater Weapon Focus (bonus: greatsword)'),
                   (18, 'spacious soul'), (19, 'Lightning Reflexes; spirit mastery'), (20, 'Astral beacon, or Perfect Body, Flawless Mind (Str +8)')],
           items=[('[[Spirit-bonded]] breastplate', '+1 spirit bonus'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'two poor saves'), ('+1 greatsword', 'your named weapon')],
           weak=['Days you don\'t channel the champion, you are a 3/4 BAB caster with a greatsword you can\'t use.',
                 'Two poor saves and no shield: a Will save failure at 4 influence can hand your body to the GM.'],
           eitr=CHAMPION_EITR, classes=[['Medium', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Archmage', rating=5, tags=['archmage', 'caster'],
           pitch='A medium who channels the [[Archmage]] nearly every day: the mesmerist spell table, one sorcerer/wizard spell of every level added '
                 'each morning, [[Arcane Surge]] for extra casts at 6th, [[Wild Arcana]] (the whole wizard list) at 11th and a once-a-day spell of '
                 'any level at 17th. The seance boon adds +2 damage per target to every damaging spell the party casts.',
           online='1st (a 1st-level sorcerer/wizard pick from 1st); strong at 7th (a 3rd-level pick), 11th (wild arcana) and 17th.',
           round='Standard: the day\'s best spell. Free: surge a concentration check. When the slots run low, arcane surge (1 influence) for another '
                 'medium spell at +1 DC. At 11th, wild arcana for the exact wizard spell the fight needs. Sit at 3 influence on caster days: the '
                 'archmage\'s penalty hits Strength and weapon attacks, which you don\'t use.',
           build=[('Race', '[[Human]]: a bonus feat, and +1/4 free surge with a taboo.'),
                  ('Scores', CASTER),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Magical Lineage]] ([[Fireball]] on archmage days), [[Focused Mind]].'),
                  ('Feats', '[[Spirit Focus]] (archmage), [[Improved Initiative]], [[Toughness]], [[Extend Spell]], [[Spell Focus]] (evocation), '
                            '[[Craft Wondrous Item]], [[Iron Will]], [[Persistent Spell]], [[Spell Penetration]].'),
                  ('Daily picks', 'Archmage picks by sorcerer/wizard level: [[Grease]] or [[Color Spray]], [[Glitterdust]], [[Fireball]] or '
                                  '[[Stinking Cloud]], [[Black Tentacles]], [[Wall of Force]], [[Disintegrate]]. Change them every morning.'),
                  ('Spells known', '[[Remove Fear]], [[Anticipate Peril]], [[Haste]], [[Mirror Image]], [[Hold Person]], [[Dispel Magic]], '
                                   '[[Dimension Door]], [[Fly]], [[Teleport]], [[Hold Monster]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (archmage), Improved Initiative (human); archmage pick: grease'), (2, 'taboo (own magic first)'),
                   (3, 'Toughness'), (4, 'archmage pick: glitterdust; Remove Fear, Anticipate Peril'), (5, 'Extend Spell'),
                   (6, 'arcane surge'), (7, 'Spell Focus (evocation); archmage pick: fireball; Haste, Mirror Image'), (8, 'spirit bonus +3'),
                   (9, 'Craft Wondrous Item; propitiation'), (10, 'archmage pick: black tentacles; Dispel Magic, Dimension Door'),
                   (11, 'Iron Will; wild arcana'), (12, 'Fly'), (13, 'Persistent Spell; archmage pick: wall of force; Teleport, Hold Monster'),
                   (14, 'astral journey'), (15, 'Spell Penetration; trance of three (sudden attack or energy font)'),
                   (16, 'archmage pick: disintegrate; spirit bonus +5'), (17, 'Great Fortitude; legendary archmage (any sorcerer/wizard spell once a day)'),
                   (18, 'spacious soul; Freedom of Movement'), (19, 'Greater Spell Focus (evocation); spirit mastery'), (20, 'Deep Magics, or astral beacon')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and slots'), ('[[Spirit-bonded]] chain shirt', 'concentration and Int checks (arcane '
                  'picks with somatic components risk spell failure in armor)'), ('[[Runestone of Power]]', 'a free spell'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Archmage picks have verbal and somatic components: silence and armor spell failure stop them.',
                 'You choose one pick per level each morning: guess wrong and wild arcana (11th) is your only fix.'],
           ask=[ask['arcana']], classes=[['Medium', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Marshal', rating=4, tags=['marshal', 'support', 'face'],
           pitch='The party\'s leader: channel the [[Marshal]], let every participant choose his own seance boon (+2 damage for the fighters, +2 '
                 'spell damage for the wizard, +2 healing for the cleric) and spend your spirit surge on whichever ally\'s roll matters most. '
                 '[[Inspiring Call]] at 6th, [[Decisive Strike]] at 11th, and the best social bonus in the class.',
           online='1st (marshal\'s order: surge any ally\'s roll); strong at 6th (inspiring call) and 11th (decisive strike, inspiring call as a move action).',
           round='Move: inspiring call (11th; a standard action before that) on attacks for the party\'s big round or on saves against a known effect. '
                 'Standard: [[Haste]] in round 1, then decisive strike so the fighter or wizard acts twice. Free: surge an ally\'s failed save.',
           build=[('Race', '[[Human]]: a bonus feat and extra free surges.'),
                  ('Scores', 'Str 12, Dex 14, Con 14, Int 12, Wis 11, Cha 18 (16 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fast Talker]].'),
                  ('Feats', '[[Spirit Focus]] (marshal), [[Improved Initiative]], [[Persuasive]], [[Toughness]], [[Extend Spell]], [[Iron Will]], '
                            '[[Skill Focus]] (Diplomacy), [[Legendary Influence]].'),
                  ('Legends', 'Marshal most days; champion when you must fight. Taboo: never leave an ally behind.'),
                  ('Spells known', '[[Remove Fear]], [[Liberating Command]], [[Heroism]], [[Haste]], [[Tactical Acumen]], [[Magic Circle against Evil]], '
                                   '[[Dimension Door]], [[Grand Destiny]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (marshal), Improved Initiative (human); marshal\'s order'), (2, 'taboo, shared seance (each ally picks a boon)'),
                   (3, 'Persuasive'), (4, 'spirit bonus +2; Remove Fear, Liberating Command'), (5, 'Toughness'), (6, 'inspiring call'),
                   (7, 'Extend Spell; Haste, Heroism'), (8, 'spirit bonus +3'), (9, 'Iron Will; propitiation'),
                   (10, 'Magic Circle against Evil, Dimension Door'), (11, 'Skill Focus (Diplomacy); decisive strike, inspiring call as a move action'),
                   (12, 'Tactical Acumen'), (13, 'Legendary Influence (marshal: Combat Casting); Grand Destiny'),
                   (14, 'astral journey'), (15, 'Great Fortitude; trance of three (sudden attack)'), (16, 'spirit bonus +5; Freedom of Movement'),
                   (17, 'Lightning Reflexes; legendary marshal (free lesser surges), inspiring call as a swift action'), (18, 'spacious soul'),
                   (19, 'Improved Iron Will; spirit mastery'), (20, 'Astral beacon')],
           items=[('[[Headband of Alluring Charisma]]', 'social skills and DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Spirit-bonded]] breastplate', '+1 on every surge and Charisma check'), ('[[Ring of Protection]]', 'AC')],
           weak=['If you are not at least nominally in charge, the influence penalty takes away the marshal\'s bonus and boon.',
                 'Your own damage is small; the party has to be worth boosting.'],
           classes=[['Medium', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Hierophant Healer', rating=4, tags=['hierophant', 'healer'],
           pitch='The party\'s healer: channel the [[Hierophant]] for the mesmerist table with a cleric spell of every level, [[Energy Font]] at 6th '
                 '(channel energy and every cure spell free), and +2 healing per target from the boon for you and every ally who heals.',
           online='1st ([[Bless]] as the 1st-level pick); strong at 6th (energy font) and 7th ([[Prayer]] as a pick).',
           round='Standard: a channel when three or more allies are hurt, a cure on one ally, or a cleric pick ([[Prayer]], [[Restoration]]) before '
                 'the fight. Free: surge a Will save. Hit for nonlethal damage at 3 influence (the hierophant\'s penalty).',
           build=[('Race', '[[Aasimar]]: Wis and Cha, darkvision. No medium favored class bonus, so take hit points.'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 10, Wis 14 (12 + 2), Cha 19 (17 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Indomitable Faith]], [[Focused Mind]].'),
                  ('Feats', '[[Spirit Focus]] (hierophant), [[Toughness]], [[Extend Spell]], [[Iron Will]], [[Combat Casting]], [[Craft Wondrous Item]], '
                            '[[Improved Initiative]], [[Quicken Spell]].'),
                  ('Daily picks', 'Cleric picks by level: [[Bless]], [[Restoration, Lesser|lesser restoration]], [[Prayer]], [[Restoration]], '
                                  '[[Breath of Life]], [[Heal]]. Cures come free from 6th.'),
                  ('Spells known', '[[Remove Fear]], [[Protection from Evil]], [[Heroism]], [[Haste]], [[Remove Curse]], [[Dispel Magic]], '
                                   '[[Death Ward]], [[Break Enchantment]].')],
           levels=[(1, 'Spirit Focus (hierophant); hierophant pick: bless'), (2, 'taboo (tell no lies), shared seance (+2 healing for the cleric too)'),
                   (3, 'Toughness'), (4, 'hierophant pick: lesser restoration; Remove Fear, Protection from Evil'), (5, 'Extend Spell'),
                   (6, 'energy font (positive), cure spells known'), (7, 'Iron Will; hierophant pick: prayer; Heroism, Haste'), (8, 'spirit bonus +3'),
                   (9, 'Combat Casting; propitiation'), (10, 'hierophant pick: restoration; Remove Curse, Dispel Magic'),
                   (11, 'Craft Wondrous Item; overflowing grace'), (12, 'spirit bonus +4'),
                   (13, 'Improved Initiative; hierophant pick: breath of life; Death Ward, Break Enchantment'), (14, 'astral journey'),
                   (15, 'Quicken Spell; trance of three (inspiring call)'), (16, 'hierophant pick: heal'), (17, 'Great Fortitude; legendary hierophant'),
                   (18, 'spacious soul'), (19, 'Lightning Reflexes; spirit mastery'), (20, 'Astral beacon')],
           items=[('[[Headband of Alluring Charisma]]', 'channels and DCs'), ('Holy symbol', 'divine focus for your picks'),
                  ('Mithral breastplate', 'armor for a healer who stands near the front'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['How much energy font heals is not in the reference text.', 'Divine picks need a divine focus: keep a spare holy symbol.'],
           ask=[ask['font']], classes=[['Medium', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Trickster', rating=4, tags=['trickster', 'skills', 'ranged'],
           pitch='The skill monkey: channel the [[Trickster]] for two skills at full ranks with no investment (Disable Device and Stealth), the '
                 'spirit bonus on every skill and on Reflex, and [[Surprise Strike]] precision damage with a crossbow from 6th.',
           online='1st (trickster\'s edge); strong at 6th (surprise strike) and 17th (choose a d20 on a skill, greater polymorph at will).',
           round='Before the fight: scout with Stealth and [[Invisibility]]. Round 1: the first shot at each foe catches it flat-footed (surprise '
                 'strike), so pick a new target each round. Free: surge any skill check or Reflex save.',
           build=[('Race', '[[Halfling]]: Dex and Cha, Small, +1 on all saves; +1/3 to your own seance boon as favored class.'),
                  ('Scores', 'Str 8 (10 – 2), Dex 18 (16 + 2), Con 14, Int 14, Wis 10, Cha 16 (14 + 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Spirit Focus]] (trickster), [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Clustered Shots]], '
                            '[[Iron Will]], [[Toughness]].'),
                  ('Legends', 'Trickster most days; trickster\'s edge on Disable Device and Stealth (or Acrobatics and Escape Artist). Taboo: never '
                              'reveal your identity, kept with [[Disguise Self]].'),
                  ('Spells known', '[[Anticipate Peril]], [[Disguise Self]], [[Invisibility]], [[Cat\'s Grace]], [[Haste]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Dimension Door]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (trickster); trickster\'s edge (Disable Device, Stealth)'), (2, 'taboo (hidden identity)'), (3, 'Point-Blank Shot'),
                   (4, 'Anticipate Peril, Disguise Self'), (5, 'Precise Shot'), (6, 'surprise strike +2d6'),
                   (7, 'Rapid Shot; Invisibility, Haste'), (8, 'spirit bonus +3'), (9, 'Deadly Aim; propitiation, surprise strike +3d6'),
                   (10, 'greater invisibility, Dimension Door'), (11, 'Clustered Shots; transfer magic'), (12, 'surprise strike +4d6'),
                   (13, 'Iron Will; Freedom of Movement'), (14, 'astral journey'), (15, 'Toughness; trance of three (sudden attack)'),
                   (16, 'Cat\'s Grace'), (17, 'Improved Critical (light crossbow); legendary trickster'), (18, 'spacious soul, surprise strike +6d6'),
                   (19, 'Lightning Reflexes; spirit mastery'), (20, 'Astral beacon')],
           items=[('Light crossbow', 'a simple weapon you always use'), ('[[Spirit-bonded]] chain shirt', 'every skill +1'),
                  ('[[Cloak of Resistance]]', 'saves'), ('Masterwork thieves\' tools', 'for trickster\'s edge')],
           weak=['A crossbow on 3/4 BAB with no Rapid Reload is slow: consider the Gambit firearm rule.',
                 'At 3 influence allies can\'t buff you easily and aid another does nothing for you.'],
           eitr='Precise Shot needs no prerequisite and Point-Blank Shot needs it: take Precise Shot at 3rd. Deadly Aim is removed (Risky Strike).',
           classes=[['Medium', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Guardian', rating=3, tags=['guardian', 'tank'],
           pitch='The wall: channel the [[Guardian]] for heavy armor and a shield, the spirit bonus on AC, Fortitude and Reflex, DR and five '
                 'resistances at 6th and [[Sudden Block]] for an adjacent ally at 11th. Stand between the party and the threat.',
           online='1st (heavy armor, tower shield); strong at 6th (absorb blow) and 11th (sudden block).',
           round='Stay adjacent to the ally the enemy wants. Standard: attack, or cast [[Paladin\'s Sacrifice]] (6th) to take a blow for an ally. '
                 'Immediate: sudden block (11th) with a surge on a hit against you or a neighbour. Keep influence under 3: the guardian\'s penalty '
                 'forces you to fight defensively and cuts your damage.',
           build=[('Race', '[[Half-Orc]]: +2 Str, darkvision, orc ferocity, extra free surges.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 10, Con 16, Int 10, Wis 10, Cha 14.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Armor Expert]], [[Reactionary]].'),
                  ('Feats', '[[Spirit Focus]] (guardian), [[Armor Proficiency, Heavy]], [[Shield Focus]], [[Combat Reflexes]], [[Bodyguard]], '
                            '[[In Harm\'s Way]], [[Toughness]], [[Iron Will]].'),
                  ('Legends', 'Guardian when you will be the target; champion on other fighting days. Taboo: always protect others.'),
                  ('Spells known', '[[Protection from Evil]], [[Remove Fear]], [[Bear\'s Endurance]], [[Aid]], [[Magic Circle against Evil]], '
                                   '[[Dispel Magic]], [[Death Ward]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (guardian); heavy armor and shields'), (2, 'taboo (protect others)'), (3, 'Armor Proficiency, Heavy'),
                   (4, 'Protection from Evil, Remove Fear'), (5, 'Combat Reflexes'), (6, 'absorb blow (DR 3/–, resist 3), paladin\'s sacrifice'),
                   (7, 'Shield Focus; Bear\'s Endurance, Aid'), (8, 'spirit bonus +3'), (9, 'Bodyguard; propitiation'),
                   (10, 'Magic Circle against Evil, Dispel Magic'), (11, 'In Harm\'s Way; sudden block'), (12, 'spirit bonus +4'),
                   (13, 'Toughness; Death Ward'), (14, 'astral journey'), (15, 'Iron Will; trance of three (energy font)'), (16, 'Freedom of Movement'),
                   (17, 'Great Fortitude; legendary guardian'), (18, 'spacious soul'), (19, 'Lightning Reflexes; spirit mastery'),
                   (20, 'Astral beacon, or Won\'t Stay Dead')],
           items=[('Full plate', 'worn every day after Armor Proficiency, Heavy'), ('Heavy shield', 'guardian days only (no shield proficiency otherwise)'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['At 3 influence you always fight defensively and lose damage equal to your spirit bonus.',
                 'The guardian\'s boon (+1 CMD) is the weakest to share.', 'Spirit-bonded works only on medium armor, so you trade it for heavy armor.'],
           eitr='Shield Focus also gives +4 AC against ranged attacks under EitR.', classes=[['Medium', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Legend of the Day', rating=4, tags=['flexible', 'generalist'],
           pitch='The medium as the rules intend: pick tomorrow\'s legend from tonight\'s plans. Balanced scores let you channel the champion, '
                 'archmage or marshal without a dead day; your feats help every legend (Spirit Focus for the one you use most, defences, Extend '
                 'Spell for buffs).',
           online='1st; strong at 6th (every intermediate power is good) and 15th (trance of three adds a second legend\'s power).',
           round='Champion day: full attack with sudden attack. Archmage day: a blast or control pick. Marshal day: inspiring call and decisive '
                 'strike. Hierophant day: channel and cures. Before each fight: [[Haste]] or [[Heroism]].',
           build=[('Race', '[[Human]]: a bonus feat and extra free surges.'),
                  ('Scores', BALANCED),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Servitor of Spirits]] (a +1 once a day with your taboo).'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Improved Initiative]], [[Power Attack]], [[Toughness]], [[Extend Spell]], [[Iron Will]], '
                            '[[Legendary Influence]], [[Improved Legendary Influence]].'),
                  ('Legends', 'Champion for dungeons, archmage for utility days, marshal for big fights, hierophant when hurt, trickster for heists.'),
                  ('Spells known', '[[Remove Fear]], [[Enlarge Person]], [[Haste]], [[Heroism]], [[Invisibility]], [[Fly]], [[Dimension Door]], '
                                   '[[Dispel Magic]], [[Teleport]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (champion), Improved Initiative (human)'), (2, 'taboo, shared seance'), (3, 'Power Attack'),
                   (4, 'Remove Fear, Enlarge Person'), (5, 'Toughness'), (6, 'intermediate powers'), (7, 'Extend Spell; Haste, Heroism'),
                   (8, 'Invisibility'), (9, 'Legendary Influence (champion: Furious Focus, archmage: Spell Focus); propitiation'),
                   (10, 'Fly, Dimension Door'), (11, 'Iron Will; greater powers'), (12, 'Dispel Magic'),
                   (13, 'Improved Legendary Influence; Teleport, Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Great Fortitude; trance of three'), (16, 'spirit bonus +5'), (17, 'Lightning Reflexes; supreme powers'),
                   (18, 'spacious soul'), (19, 'Improved Iron Will; spirit mastery'), (20, 'Astral beacon (five legends for a round)')],
           items=[('[[Spirit-bonded]] breastplate', '+1 with every legend'), ('[[Headband of Alluring Charisma]]', 'spells and marshal'),
                  ('[[Handy Haversack]]', 'the day\'s wands and weapons'), ('Greatsword and holy symbol', 'champion and hierophant days')],
           weak=['Jack of all trades: each legend is a step behind a medium built for it.', 'You need gear for every legend (weapons, focus, kit).'],
           eitr='Power Attack is gone (Risky Strike is free): take Combat Reflexes at 3rd. Legendary Influence picks a different champion feat.',
           classes=[['Medium', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Master\'s Vessel', rating=4, tags=['unarmed', 'champion', 'archetype'],
           pitch='The [[Medium of the Master]]: you channel only the champion, but you fight with monk unarmed damage, a dodge bonus to AC equal '
                 'to your spirit bonus in light armor, two extra free surges with a bigger die, a style strike on sudden attacks at 6th, ki powers at '
                 '15th and a whole style feat line free at 17th.',
           online='1st (monk damage, Improved Unarmed Strike); strong at 6th (sudden attack with a style strike) and 7th (Crane Wing).',
           round='Full attack with sudden attack; the extra blow is a style strike chosen at the seance. Fighting defensively, Crane Wing adds '
                 '+4 dodge AC against melee. Spirit call (a standard action) brings the champion back for minutes if you were caught without a '
                 'seance.',
           build=[('Race', '[[Human]]: a bonus feat and extra free surges.'),
                  ('Scores', WARRIOR),
                  ('Archetype', '[[Medium of the Master]]: champion only, light armor, Acrobatics as a class skill (Use Magic Device is lost).'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', 'The unarmed column of the feat plans: [[Dodge]], [[Crane Style]], [[Crane Wing]], [[Crane Riposte]], [[Power Attack]], '
                            '[[Weapon Focus]] (unarmed strike), [[Improved Critical]] (unarmed strike), [[Spirit Focus]] (champion).'),
                  ('Spells known', '[[Enlarge Person]], [[Remove Fear]], [[Haste]], [[Heroism]], [[Bull\'s Strength]], [[Displacement]], [[Fly]], '
                                   '[[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (champion), Dodge (human); Improved Unarmed Strike (bonus), monk unarmed damage, two free surges (1d8)'),
                   (2, 'dodge AC equal to spirit bonus'), (3, 'Crane Style'), (4, 'Enlarge Person, Remove Fear'), (5, 'Power Attack'),
                   (6, 'sudden attack with a style strike'), (7, 'Crane Wing; Haste, Heroism'), (8, 'spirit bonus +3'),
                   (9, 'Weapon Focus (unarmed strike); propitiation'), (10, 'surge 1d10; Displacement, Fly'), (11, 'Crane Riposte; fleet charge'),
                   (12, 'Bull\'s Strength'), (13, 'Improved Critical (unarmed strike); Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Iron Will; ki contact'), (16, 'spirit bonus +5'), (17, 'Toughness; style feat line (bonus), legendary champion'),
                   (18, 'spacious soul'), (19, 'Great Fortitude; spirit mastery'), (20, 'Astral beacon, or Perfect Body, Flawless Mind')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on unarmed strikes'), ('Mithral chain shirt', 'light armor for shared prowess'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No archmage or hierophant days ever, and no shared seance for the party.', 'Spirit-bonded needs medium armor, which you can\'t wear.'],
           eitr='Improved Unarmed Strike becomes Unarmed Combatant; Dodge also gives Mobility; Power Attack is gone (take Combat Reflexes at 5th).',
           granted=['Improved Unarmed Strike'], classes=[['Medium', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Relic Bearer', rating=4, tags=['champion', 'archmage', 'archetype'],
           pitch='The [[Relic Channeler]] carries six relics and channels any legend anywhere, with no location hunt. Its powerful bond doubles the '
                 'archmage\'s picks, gives two exotic weapons and three legendary champion feats. The catch: the choices you make the first time are '
                 'fixed, so choose the archmage picks and champion feats as you would a wizard\'s spellbook.',
           online='1st (relics, two archmage picks per level); strong at 7th (two 3rd-level picks) and 17th (three legendary champion feats).',
           round='As the Spirit Warrior on champion days, or as the Archmage on archmage days, with twice the picks. Object reading (3rd) and apport '
                 'relic (5th) handle investigation.',
           build=[('Race', '[[Human]]: a bonus feat and extra free surges.'),
                  ('Scores', BALANCED),
                  ('Archetype', '[[Relic Channeler]]: object reading in place of haunt channeler, apport relic in place of location channel.'),
                  ('Traits', '[[Heirloom Weapon]] (bastard sword: the champion\'s fixed exotic weapon), [[Reactionary]].'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Power Attack]], [[Improved Initiative]], [[Furious Focus]], [[Extend Spell]], [[Toughness]], '
                            '[[Improved Critical]], [[Iron Will]].'),
                  ('Fixed picks', 'Archmage, two of each level: [[Grease]] and [[Mage Armor]], [[Glitterdust]] and [[Web]], [[Fireball]] and '
                                  '[[Stinking Cloud]], [[Black Tentacles]] and [[Stoneskin]], [[Wall of Force]] and [[Overland Flight]], '
                                  '[[Disintegrate]] and [[Chain Lightning]]. Champion: bastard sword and one more exotic weapon.'),
                  ('Spells known', '[[Remove Fear]], [[Enlarge Person]], [[Haste]], [[Heroism]], [[Fly]], [[Dimension Door]], [[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (champion), Improved Initiative (human); relics, archmage picks: grease, mage armor'), (2, 'taboo (fixed per legend)'),
                   (3, 'Power Attack; object reading'), (4, 'archmage picks: glitterdust, web; Remove Fear, Enlarge Person'), (5, 'Furious Focus; apport relic'),
                   (6, 'sudden attack or arcane surge'), (7, 'Extend Spell; archmage picks: fireball, stinking cloud; connection specialty; Haste, Heroism'),
                   (8, 'spirit bonus +3'), (9, 'Toughness; propitiation'), (10, 'archmage picks: black tentacles, stoneskin; Fly, Dimension Door'),
                   (11, 'Improved Critical (bastard sword); fleet charge or wild arcana'), (12, 'spirit bonus +4'),
                   (13, 'Iron Will; archmage picks: wall of force, overland flight; Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Great Fortitude; trance of three'), (16, 'archmage picks: disintegrate, chain lightning'),
                   (17, 'Lightning Reflexes; legendary champion: Weapon Focus (bonus: bastard sword), Weapon Specialization (bonus: bastard sword), '
                        'Greater Weapon Focus (bonus: bastard sword)'),
                   (18, 'spacious soul'), (19, 'Improved Iron Will; spirit mastery'), (20, 'Astral beacon')],
           items=[('Relic cases', 'lose a relic and you lose that legend'), ('[[Spirit-bonded]] breastplate', '+1 spirit bonus'),
                  ('[[Headband of Alluring Charisma]]', 'archmage slots'), ('+1 bastard sword', 'the fixed exotic weapon')],
           weak=['A destroyed relic costs a week and 500 gp per level to replace.', 'No weaker spirit: you can\'t trade powers for free surges.'],
           eitr=CHAMPION_EITR.replace('all heavy blades', 'the bastard sword\'s group'), classes=[['Medium', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Spirit Dancer', rating=4, tags=['flexible', 'archetype'],
           pitch='The [[Spirit Dancer]] prepares all six legends at the seance and switches between them in a spirit dance: champion for the full '
                 'attack round, marshal for the inspiring call, guardian when the dragon breathes. Rounds of dance equal Charisma modifier + twice '
                 'your level a day; spirit aura hands the current boon to everyone within 30 ft.',
           online='1st; strong at 6th (every intermediate power on call) and 15th (spirit troika: two legends at once).',
           round='Free: start a dance with the legend this round needs (champion to full attack, marshal to call, archmage before you cast). Switch '
                 'legends as the fight changes. Spend 1 influence for 4 more rounds when you run dry. No dance while shaken: keep [[Remove Fear]].',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 14, Dex 14, Con 14, Int 12, Wis 8, Cha 18 (16 + 2).'),
                  ('Archetype', '[[Spirit Dancer]]: no taboo, no shared seance (spirit aura instead), attacca at 18th, dance of infinite forms at 20th.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Improved Initiative]], [[Power Attack]], [[Toughness]], [[Extend Spell]], [[Iron Will]], '
                            '[[Combat Reflexes]], [[Great Fortitude]].'),
                  ('Spells known', '[[Remove Fear]], [[Anticipate Peril]], [[Haste]], [[Heroism]], [[Displacement]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Death Ward]].')],
           levels=[(1, 'Spirit Focus (champion), Improved Initiative (human); spirit dance 6 rounds'), (2, 'spirit aura'), (3, 'Power Attack'),
                   (4, 'Remove Fear, Anticipate Peril'), (5, 'Toughness'), (6, 'intermediate powers of all six legends'),
                   (7, 'Extend Spell; Haste, Heroism'), (8, 'spirit bonus +3'), (9, 'Iron Will; propitiation'), (10, 'Displacement, Dispel Magic'),
                   (11, 'Combat Reflexes; greater powers'), (12, 'spirit bonus +4'), (13, 'Great Fortitude; Freedom of Movement, Death Ward'),
                   (14, 'astral journey'), (15, 'Lightning Reflexes; spirit troika'), (16, 'spirit bonus +5'),
                   (17, 'Improved Iron Will; supreme powers (one once-a-day power a day)'), (18, 'attacca'), (19, 'Step Up; spirit mastery'),
                   (20, 'dance of infinite forms')],
           items=[('[[Headband of Alluring Charisma]]', 'more rounds of dance'), ('[[Spirit-bonded]] breastplate', '+1 with every legend'),
                  ('Greatsword', 'champion rounds'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Spirit dance replaces the always-on spirit bonus: outside a dance you have none.', 'Archmage and hierophant picks need you to be in '
                 'that legend\'s dance to cast them.'],
           eitr='Power Attack is gone (Risky Strike is free): take Combat Reflexes at 3rd and Step Up at 11th.', classes=[['Medium', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Fiend Keeper', rating=4, tags=['natural attacks', 'champion', 'archetype'],
           pitch='A [[Fiend Keeper]] holds an evil spirit in check. Dark communion (3rd) lends its power for a minute: two claws and a bite, wings '
                 'at 7th, +1 profane attack, damage and AC, or +1 spirit bonus. With the champion\'s bonus on every natural attack, a full attack at '
                 '6th is two claws, a bite and the extra attack from sudden attack.',
           online='3rd (dark communion: claws and bite); strong at 7th (two powers and wings) and 13th (bigger bonuses and natural attack dice).',
           round='Full round before the fight: dark communion for natural attacks plus dark power or spirit power. Then full attack: two claws and a '
                 'bite, plus sudden attack. Fly with fiendish form from 7th. Never accept protection from evil: it suppresses your spirit.',
           build=[('Race', '[[Half-Orc]]: +2 Str, darkvision, extra free surges.'),
                  ('Scores', WARRIOR),
                  ('Archetype', '[[Fiend Keeper]]: nonevil; dark communion replaces the investigation features.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Combat Reflexes]], '
                            '[[Toughness]], [[Iron Will]], [[Great Fortitude]].'),
                  ('Spells known', '[[Enlarge Person]], [[Remove Fear]], [[Haste]], [[Heroism]], [[Bull\'s Strength]], [[Displacement]], '
                                   '[[Freedom of Movement]], [[Death Ward]].')],
           levels=[(1, 'Spirit Focus (champion); champion'), (2, 'taboo (accept every challenge: the weapon taboo can\'t cover claws)'),
                   (3, 'Power Attack; dark communion (claws and bite)'), (4, 'Enlarge Person, Remove Fear'), (5, 'Furious Focus; temporary hit points'),
                   (6, 'sudden attack'), (7, 'Improved Initiative; two dark powers, wings; Haste, Heroism'), (8, 'spirit bonus +3'),
                   (9, 'Combat Reflexes; propitiation'), (10, 'Displacement, Bull\'s Strength'), (11, 'Toughness; fleet charge'),
                   (12, 'spirit bonus +4'), (13, 'Iron Will; claws 1d8, dark power +2; Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Great Fortitude; trance of three'), (16, 'Death Ward'), (17, 'Lightning Reflexes; legendary champion: Improved Natural Attack (bonus: claw)'),
                   (18, 'spacious soul'), (19, 'Improved Iron Will; spirit mastery'), (20, 'Astral beacon')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on natural attacks'), ('[[Spirit-bonded]] breastplate', '+1 spirit bonus'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Every evil act gives the spirit influence; at 3 you count as evil for smite and holy spells.',
                 'Dark communion lasts a minute: use it at the door, not in round 1.'],
           eitr='Power Attack is gone (Risky Strike is free): take Combat Reflexes at 3rd and Step Up at 5th.',
           ask=[ask['evil']], classes=[['Medium', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Storyteller', rating=3, tags=['performance', 'support', 'archetype'],
           pitch='The [[Storyteller]] trades the spirit bonus and seance boon for a bard\'s inspire courage, competence, greatness and heroics at full '
                 'bard level, a Knowledge bonus on every trained Knowledge skill, and surges on any ability check, skill check or save. A bard '
                 'without bard spells who still channels the champion or marshal for their powers.',
           online='2nd (inspire courage); strong at 9th (inspire greatness) and 15th (inspire heroics).',
           round='Move: start or keep inspire courage. Standard: [[Haste]] in round 1, then a medium spell or a crossbow shot. Free: surge any failed '
                 'save. Channel the marshal for inspiring call on top of inspire courage.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 13, Wis 12, Cha 18 (16 + 2).'),
                  ('Archetype', '[[Storyteller]]: starts each day at 2 influence; no taboo, no shared seance, no propitiation.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Lingering Performance]], [[Extra Performance]], [[Skill Focus]] (Perform oratory), [[Improved Initiative]], '
                            '[[Toughness]], [[Extend Spell]], [[Iron Will]], [[Great Fortitude]].'),
                  ('Legends', 'Marshal (marshal\'s order and inspiring call stack with your performance) or champion.'),
                  ('Spells known', '[[Remove Fear]], [[Liberating Command]], [[Heroism]], [[Haste]], [[Tactical Acumen]], [[Dispel Magic]], '
                                   '[[Grand Destiny]], [[Freedom of Movement]].')],
           levels=[(1, 'Skill Focus (Perform oratory), Improved Initiative (human); knowledge of tales +1'), (2, 'inspire courage'),
                   (3, 'Lingering Performance; inspire competence'), (4, 'Remove Fear, Liberating Command'), (5, 'Extra Performance'),
                   (6, 'inspiring call (marshal)'), (7, 'Toughness; learn the story (retrocognition); Haste, Heroism'), (8, 'knowledge of tales +3'),
                   (9, 'Extend Spell; inspire greatness'), (10, 'legend lore; Dispel Magic'), (11, 'Iron Will; decisive strike'),
                   (12, 'Tactical Acumen'), (13, 'Great Fortitude; Grand Destiny'), (14, 'astral journey'), (15, 'Lightning Reflexes; inspire heroics'),
                   (16, 'Freedom of Movement'), (17, 'Improved Iron Will; legendary marshal'), (18, 'spacious soul'), (19, 'Spell Focus (enchantment); vision'),
                   (20, 'living story (microcosm)')],
           items=[('[[Headband of Alluring Charisma]]', 'performance rounds and DCs'), ('Masterwork props', 'Perform'),
                  ('[[Cloak of Resistance]]', 'saves'), ('Light crossbow', 'your attack')],
           weak=['No spirit bonus: your attacks and saves are a plain 3/4 BAB caster\'s.', 'Starting at 2 influence leaves one surge before the penalty.'],
           classes=[['Medium', 20]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Esoteric Knight', rating=3, tags=['prestige', 'champion', 'melee'],
           pitch='A champion medium who becomes a full warrior: [[Esoteric Knight]] from medium 7 gives full BAB, martial weapons and shields every '
                 'day, five bonus combat feats that count esoteric knight levels as fighter levels, and psychic esoterica such as eldritch armor '
                 '(Charisma to armor enhancement). You keep sudden attack, but the spirit bonus stays at +2 until you return for medium 8 to 10.',
           online='6th (sudden attack); strong at 8th (full BAB and bonus feats from here) and 12th (Weapon Specialization, fighter level 5 from esoteric knight).',
           round='As the Spirit Warrior: full attack with sudden attack, Power Attack and a greatsword. Esoterica fill the swift action (eldritch '
                 'weapon, confounding projection for a flank).',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', WARRIOR),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Heirloom Weapon]] (greatsword), [[Reactionary]].'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], then [[Improved Critical]], [[Weapon Specialization]] '
                            '(at esoteric knight 5, which counts as fighter 5) and [[Greater Weapon Focus]] (greatsword) as esoteric knight bonus feats, [[Iron Will]].'),
                  ('Spells known', '[[Enlarge Person]], [[Remove Fear]], [[Haste]], [[Heroism]], [[Bull\'s Strength]], [[Fly]], [[Displacement]].')],
           levels=[(1, 'Spirit Focus (champion), Improved Initiative (human)'), (2, 'taboo (named greatsword), shared seance'), (3, 'Power Attack'),
                   (4, 'Enlarge Person, Remove Fear'), (5, 'Furious Focus'), (6, 'sudden attack'), (7, 'Weapon Focus (greatsword); Haste, Heroism'),
                   (8, 'Esoteric Knight 1: martial esoterica Step Up (bonus)'), (9, 'Esoteric Knight 2: Iron Will; psychic esoterica (eldritch armor)'),
                   (10, 'Esoteric Knight 3: martial esoterica Improved Critical (bonus: greatsword)'), (11, 'Esoteric Knight 4: Toughness; esoterica (eldritch weapon)'),
                   (12, 'Esoteric Knight 5: martial esoterica Weapon Specialization (bonus: greatsword)'), (13, 'Esoteric Knight 6: Combat Reflexes; esoterica (confounding projection)'),
                   (14, 'Esoteric Knight 7: martial esoterica Lunge (bonus)'), (15, 'Esoteric Knight 8: Great Fortitude; esoterica'),
                   (16, 'Esoteric Knight 9: martial esoterica Greater Weapon Focus (bonus: greatsword)'), (17, 'Esoteric Knight 10: Lightning Reflexes; esoterica'),
                   (18, 'Medium 8: spirit bonus +3'), (19, 'Medium 9: Improved Iron Will; propitiation'), (20, 'Medium 10: surge 1d8')],
           items=[('Greatsword', 'proficient every day now'), ('[[Spirit-bonded]] breastplate', '+1 spirit bonus; eldritch armor adds more'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No greater or supreme powers ever, and the spirit bonus stops at +3.', 'Esoteric knight spells per day advance only at its even '
                 'levels: you cast as a 15th-level medium at 20th.'],
           eitr=CHAMPION_EITR, multiclass='Medium 7, Esoteric Knight 10, then medium 8 to 10. Needs BAB +5 and 1st-level psychic spells (medium 7). '
                                          'Spells per day as a 15th-level medium by 20th; spirit features as a 10th-level medium.',
           classes=[['Medium', 10], ['Esoteric Knight', 10]], sequence=[['Medium', 7], ['Esoteric Knight', 10], ['Medium', 3]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Ghost Archer', rating=3, tags=['ranged', 'champion', 'archetype'],
           pitch='A [[Spirit Eater]] who channels the champion with a composite longbow: ghost touch on every arrow from 3rd, consumed incorporeal '
                 'foes for bonuses from 7th, and the champion\'s spirit bonus on every attack and damage roll. Built for a haunted campaign.',
           online='3rd (ghost touch arrows); strong at 6th (sudden attack) and 11th (Clustered Shots, fleet charge).',
           round='Full attack with Rapid Shot and sudden attack. Against ghosts, every arrow hits as a ghost touch weapon; drop one to 0 and consume '
                 'it for +1 on attacks and temporary hit points.',
           build=[('Race', '[[Half-Elf]]: a flexible +2 and Skill Focus.'),
                  ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 10, Wis 10, Cha 14. The 4th-level increase goes to Dex (19, for the legendary champion archery feats at 17th).'),
                  ('Archetype', '[[Spirit Eater]]: ectoplasmic strikes (3rd), consume spirit (7th); replaces only the investigation features.'),
                  ('Traits', '[[Reactionary]], [[Heirloom Weapon]] (composite longbow).'),
                  ('Feats', '[[Spirit Focus]] (champion), [[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Manyshot]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Iron Will]].'),
                  ('Spells known', '[[Anticipate Peril]], [[Remove Fear]], [[Haste]], [[Purge Spirit]], [[Cat\'s Grace]], [[Fly]], [[Displacement]], '
                                   '[[Freedom of Movement]].')],
           levels=[(1, 'Spirit Focus (champion); champion (composite longbow)'), (2, 'taboo (named bow)'), (3, 'Point-Blank Shot; ectoplasmic strikes'),
                   (4, 'Anticipate Peril, Remove Fear'), (5, 'Precise Shot'), (6, 'sudden attack'), (7, 'Rapid Shot; consume spirit; Haste, Purge Spirit'),
                   (8, 'spirit bonus +3'), (9, 'Deadly Aim; propitiation'), (10, 'Fly, Displacement'), (11, 'Clustered Shots; fleet charge'),
                   (12, 'Cat\'s Grace'), (13, 'Improved Critical (composite longbow); Freedom of Movement'), (14, 'astral journey'),
                   (15, 'Manyshot; trance of three'), (16, 'spirit bonus +5'), (17, 'Iron Will; legendary champion: Improved Precise Shot (bonus), Pinpoint Targeting (bonus)'),
                   (18, 'spacious soul'), (19, 'Great Fortitude; spirit mastery'), (20, 'Astral beacon')],
           items=[('Composite longbow (+2 Str)', 'champion days only; a light crossbow otherwise'), ('Efficient quiver', 'arrows'),
                  ('[[Spirit-bonded]] chain shirt', '+1 spirit bonus'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['The longbow is martial: on non-champion days you are back to a crossbow.', 'Consume spirit needs incorporeal foes; elsewhere you are a '
                 'plain champion archer.'],
           eitr='Precise Shot needs no prerequisite and Point-Blank Shot needs Precise Shot: take Precise Shot at 3rd. Deadly Aim is removed (Risky Strike).',
           ask=[ask['regional']], classes=[['Medium', 20]])
