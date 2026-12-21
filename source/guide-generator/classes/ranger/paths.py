"""Ranger tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Ranger: full BAB (BAB +6 at 6th, +11 at 11th, +16 at 16th). Feats at odd levels (a human adds one at 1st); combat style feats at 2nd, 6th,
10th, 14th and 18th; ability increases at 4th, 8th, 12th, 16th and 20th. Spells: 1st level from 4th, 2nd from 7th, 3rd from 10th, 4th from
13th. Every array was checked with tools/tools_pointbuy.py (25 points before racial modifiers). Earliest feat levels were checked with
tools/tools_minlvl.py. Archetype facts are from each archetype's text in builder-ref (bq.py / text/archetypes.json).
"""

R = [['Ranger', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a ranger, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, combat style, hunter\'s bond, archetype, feats, spells and items, then a level table. Use it with '
        'the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Favored '
        'enemies depend on your campaign, so the paths suggest types rather than fix them (see [[ch:hunters-bond]]). The teal EitR line says what '
        'changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Archer', rating=5, tags=['ranged', 'striker', 'default'],
           pitch='The classic ranger: a longbow, a full attack every round from 30 ft. away, and favored enemy on top. The archery style hands you '
                 'Rapid Shot at 2nd and Manyshot at 6th whatever your Dexterity, and [[Gravity Bow]] makes every arrow hit like a bigger one.',
           online='1st (Point-Blank Shot and Precise Shot for a human); strong at 6th (Manyshot) and 10th ([[Instant Enemy]], Improved Precise Shot).',
           round='Before the fight: [[Longstrider]] for the day. Round 1: [[Gravity Bow]] (a standard action that lasts a minute per level), or a '
                 'full attack if the foe is already close. Round 2+: stand still and full '
                 'attack with Rapid Shot and Manyshot. Let the companion or the party keep foes off you. From 10th, [[Instant Enemy]] turns the '
                 'boss into a favored enemy.',
           build=[('Race', '[[Human]] (a bonus feat), or an [[Elf]] for longbow proficiency and the critical-confirmation favored class bonus.'),
                  ('Scores', 'Str 14, Dex 19 (17 + 2), Con 14, Int 11, Wis 14, Cha 7. Every increase to Dex. Str 14 sets your composite bow\'s '
                             'strength rating.'),
                  ('Style', '[[Archery]].'),
                  ('Hunter\'s bond', 'A [[Wolf]] or [[Dog]] to guard you, or the bond to companions if the party has melee fighters.'),
                  ('Archetype', 'None, or [[Stormwalker]] (path 12). [[Hooded Champion]] adds panache and dead aim for a swashbuckling archer.'),
                  ('Feats', 'The archer column of the feat plans: [[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]], [[Weapon Focus]], '
                            '[[Clustered Shots]], [[Improved Initiative]], [[Improved Critical]], [[Snap Shot]].'),
                  ('Spells', '[[Gravity Bow]], [[Longstrider]], [[Abundant Ammunition]], [[Barkskin]], [[Cure Light Wounds]], [[Instant Enemy]], '
                             '[[Freedom of Movement]], [[Bow Spirit]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'style: Rapid Shot'), (3, 'Deadly Aim'), (4, 'Companion or bond; Dex +1'),
                   (5, 'Weapon Focus (composite longbow); second favored enemy'), (6, 'style: Manyshot'), (7, 'Clustered Shots; 2nd-level spells'),
                   (9, 'Improved Initiative; evasion'), (10, 'style: Improved Precise Shot; Instant Enemy'), (11, 'Improved Critical; quarry'),
                   (13, 'Snap Shot; 4th-level spells'), (14, 'style: Pinpoint Targeting'), (15, 'Improved Snap Shot'),
                   (18, 'style: Point-Blank Master'), (20, 'Capstone: Perfect Body, Flawless Mind')],
           items=[('[[Adaptive]] composite longbow', 'add Str to damage as it grows'), ('[[Efficient Quiver]]', 'arrows, javelins and spare bows in one'),
                  ('[[Belt of Incredible Dexterity]]', 'attack, AC and Reflex'), ('[[Seeking]] or [[Bane]]', 'ignore concealment, or more damage'),
                  ('[[Bracers of Falcon\'s Aim]]', 'better criticals'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Spellcasting comes late and small: you are a weapon user who casts a few buffs.', 'Wind, fog and concealment; carry a melee weapon '
                 'for when you are grappled or swarmed.', 'A full attack needs you to stand still. Snap Shot or the Stormwalker fixes the gaps.'],
           eitr='The style list changes (Rapid Reload, Parting Shot and Point-Blank Master join it; Crossbow Mastery leaves). Deadly Aim is removed '
                '(Risky Strike is free), and Precise Shot comes first. Spend the freed feats on Clustered Shots and Improved Critical sooner.',
           ask=[ask['eitr']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Companion Hunter', rating=5, tags=['melee', 'companion'],
           pitch='You and your wolf fight as one: it trips, you flank, and both of you hit hard. [[Boon Companion]] at 5th puts the wolf at your '
                 'full ranger level, as strong as a druid\'s, and your favored enemy and terrain bonuses help it too.',
           online='4th (the wolf arrives); strong at 5th (Boon Companion) and 7th (a Large wolf, and Outflank).',
           round='Before the fight: [[Barkskin]] and [[Magic Fang, Greater|greater magic fang]] on the wolf. Round 1: the wolf charges and trips; you '
                 'move to flank. Round 2+: full attacks from both sides of the prone foe. Teamwork feats need the companion to take them too, and a companion can only pick feats off its list until it has Int 3, so put its first ability increase into Int.',
           build=[('Race', '[[Human]], or a [[Half-Orc]] (+1 hit point for the companion per level as the favored class bonus).'),
                  ('Scores', 'Str 17 (15 + 2), Dex 14, Con 14, Int 10, Wis 16, Cha 8.'),
                  ('Style', '[[Two-Handed Weapon]] (path 4) or [[Two-Weapon Combat]] (path 3). Both work beside a flanking companion.'),
                  ('Hunter\'s bond', 'A [[Wolf]] (trip, Large at 7th effective druid level). A [[Cat, Small (Cheetah, Leopard)|small cat]] for '
                                     'speed, or a [[Horse]] if you also ride.'),
                  ('Archetype', 'None, or [[Beast Master]] (path 10) for the whole druid list.'),
                  ('Feats', '[[Boon Companion]], [[Outflank]], [[Precise Strike]], [[Power Attack]], [[Improved Initiative]], [[Combat Reflexes]]. '
                            '[[Share Feature]] gives the wolf your camouflage or woodland stride.'),
                  ('Spells', '[[Magic Fang, Greater|greater magic fang]], [[Barkskin]], [[Companion Life Link]], [[Strong Jaw]], [[Animal Growth]], '
                             '[[Raise Animal Companion]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style feat'), (3, 'Weapon Focus'), (4, 'Wolf at effective druid level 1'),
                   (5, 'Boon Companion: the wolf jumps to 5th'), (7, 'Outflank (the wolf, now Int 3, takes it too); Large wolf'),
                   (9, 'Precise Strike'), (11, 'Combat Reflexes; quarry'), (13, 'Improved Critical'),
                   (15, 'Iron Will'), (20, 'Capstone: Great Beast (+4 to the wolf\'s Str, Dex, Con and Wis)')],
           items=[('[[Collar of the True Companion]]', 'the companion\'s saves and more'), ('[[Barding]]', 'armor for the wolf'),
                  ('[[Amulet of Mighty Fists]]', 'the wolf\'s bite'), ('[[Belt of Giant Strength]]', 'your damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A dead companion costs a day and a spell to replace ([[Raise Animal Companion]] at 13th).', 'Teamwork feats only work if the '
                 'companion has the feat too, and a companion has few feat slots.', 'Run the companion\'s turn quickly: decide its action before your turn comes.'],
           eitr='Power Attack is removed (Risky Strike is free). The EitR animal companion feat list drops Power Attack; with Int 3 the wolf can still '
                'take Outflank and Precise Strike.',
           classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Weapon Hunter', rating=4, tags=['melee', 'striker'],
           pitch='Two kukris or two short swords, and the whole Two-Weapon Fighting chain from your style with no Dexterity prerequisite, so you '
                 'can keep Strength high. Favored enemy adds to every hit, so more attacks means more of the bonus.',
           online='2nd (Two-Weapon Fighting); strong at 6th (Improved Two-Weapon Fighting) and 11th (quarry, Greater Two-Weapon Fighting from 10th).',
           round='Round 1: cast [[Lead Blades]] (it covers every melee weapon you carry) or close in, ideally to flank with the companion. '
                 'Round 2+: full attack with both weapons.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 15, Con 14, Int 10, Wis 14, Cha 8. Increases to Str.'),
                  ('Style', '[[Two-Weapon Combat]].'),
                  ('Hunter\'s bond', 'A [[Wolf]] to flank with, or the bond to companions.'),
                  ('Archetype', 'None, or [[Infiltrator]] (path 9) if your campaign has few wilderness fights.'),
                  ('Feats', 'The two-weapon column of the feat plans: [[Power Attack]], [[Weapon Focus]], [[Improved Initiative]], [[Combat Reflexes]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Bleeding Critical]].'),
                  ('Spells', '[[Lead Blades]], [[Barkskin]], [[Cat\'s Grace]], [[Instant Enemy]], [[Freedom of Movement]].')],
           levels=[(1, 'Power Attack, Weapon Focus (kukri) (human)'), (2, 'style: Two-Weapon Fighting'), (3, 'Improved Initiative'),
                   (5, 'Combat Reflexes'), (6, 'style: Improved Two-Weapon Fighting'), (9, 'Improved Critical (kukri)'),
                   (10, 'style: Greater Two-Weapon Fighting'), (11, 'Critical Focus'), (14, 'style: Double Slice'),
                   (18, 'style: Two-Weapon Rend')],
           items=[('Two +1 kukris, then [[Bane]]', 'enhance both weapons'), ('[[Belt of Giant Strength]]', 'every hit'),
                  ('[[Mithral]] breastplate', 'medium armor with a low penalty'), ('[[Boots of Speed]]', 'one more attack'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Enchanting two weapons costs twice as much.', 'Without a full attack you lose most of your damage; move less, flank more.',
                 'The off hand adds only half Strength until Double Slice at 14th.'],
           eitr='The style list changes: Improved Two-Weapon Fighting is removed, and Greater Two-Weapon Fighting (which now gives both extra '
                'off-hand attacks) moves to 6th. Weapon Focus covers a whole weapon group. Power Attack is removed (Risky Strike is free).',
           ask=[ask['eitr']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Handed Slayer', rating=4, tags=['melee', 'striker'],
           pitch='A greatsword or a falchion, Power Attack from your style, and favored enemy on every swing. The simplest strong ranger: hit hard, '
                 'cleave through crowds, and stand in the front line with medium armor and d10 hit points.',
           online='1st (Power Attack); strong at 6th (Furious Focus) and 10th (Dreadful Carnage).',
           round='Round 1: charge, or step and attack with [[Lead Blades]] cast first if the fight is big. Round 2+: full attack, or Cleave and Great '
                 'Cleave when foes stand together. Dreadful Carnage demoralizes everyone nearby when you drop a foe.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 11, Wis 14, Cha 8. Increases to Str.'),
                  ('Style', '[[Two-Handed Weapon]].'),
                  ('Hunter\'s bond', 'A [[Wolf]] or the bond to companions.'),
                  ('Archetype', 'None, or [[Skirmisher]] (path 5) for tricks instead of spells.'),
                  ('Feats', 'The two-handed column of the feat plans: [[Power Attack]] at 1st (the style gives Cleave at 2nd), [[Improved Initiative]], '
                            '[[Weapon Focus]], [[Boon Companion]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Lead Blades]], [[Barkskin]], [[Bear\'s Endurance]], [[Instant Enemy]], [[Freedom of Movement]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style: Cleave'), (3, 'Weapon Focus (greatsword)'), (5, 'Boon Companion'),
                   (6, 'style: Furious Focus'), (9, 'Improved Critical'), (10, 'style: Dreadful Carnage'), (11, 'Critical Focus'),
                   (13, 'Staggering Critical'), (14, 'style: Great Cleave')],
           items=[('+1 greatsword, then [[Bane]]', 'damage'), ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Mithral]] breastplate', 'AC'),
                  ('[[Boots of Speed]]', 'one more attack'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No ranged answer to flyers; carry a composite longbow.', 'Medium armor and Dex 13 leave your AC behind a fighter\'s.'],
           eitr=f'Power Attack is removed (Risky Strike is free), and EitR gives no new Two-Handed Weapon style list: agree replacement style feats '
                f'with your GM (Ask Your GM #{ask["eitr"]}).',
           ask=[ask['eitr']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Skirmisher', rating=5, tags=['melee', 'tricks', 'no spells'],
           pitch='Trade spells for hunter\'s tricks: from 5th, swift-action tricks that trip, rattle, hobble or reposition a foe as you hit it, '
                 '1/2 level + Wis times a day. Best for a melee ranger who would rather act in combat than prepare buffs.',
           online='5th (the first trick); strong at 9th (three tricks and enough uses for every fight).',
           round='Round 1: charge or close in; spend a swift action on a trick like [[Rattling Strike]] or [[Upending Strike]]. Round 2+: full attack '
                 'with a trick each round, or [[Aiding Attack]] to set up an ally. [[Bolster Companion]] keeps the companion alive.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 15, Cha 8. Wis 16 at 4th for one more trick use.'),
                  ('Style', '[[Two-Handed Weapon]] or [[Two-Weapon Combat]].'),
                  ('Archetype', '[[Skirmisher]]: no spells, and its text bars spell trigger and spell completion items, so wands and scrolls need Use Magic Device.'),
                  ('Tricks', '[[Upending Strike]], [[Rattling Strike]], [[Hobbling Attack]], [[Aiding Attack]], [[Bolster Companion]], [[Surprise Shift]], '
                             '[[Second Chance Strike]]. See [[ch:traps-and-tricks]].'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Weapon Focus]], [[Boon Companion]] or [[Combat Reflexes]], [[Improved Critical]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style feat'), (4, 'Companion or bond'), (5, 'First trick: Upending Strike'),
                   (7, 'Rattling Strike'), (9, 'Aiding Attack'), (11, 'Hobbling Attack'), (13, 'Bolster Companion'), (15, 'Surprise Shift'),
                   (17, 'Second Chance Strike')],
           items=[('[[Headband of Inspired Wisdom]]', 'more trick uses'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('Potions of [[Cure Light Wounds]]', 'healing without spells'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No spells: no [[Instant Enemy]], [[Barkskin]] or [[Freedom of Movement]]. Buy them as potions or ask the party.',
                 'Tricks can\'t be retrained, so pick carefully.'],
           eitr='Power Attack is removed (Risky Strike is free). The tricks are unchanged.', classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Trapper', rating=4, tags=['control', 'ranged', 'no spells'],
           pitch='Ranger traps instead of spells: a snare and one more trap at 5th, another every odd level, 1/2 level + Wis a day. Seal corridors, '
                 'entangle, burn and freeze the ground the enemy must cross. From 10th, launch trap fires a magic trap on an arrow.',
           online='5th (snare and a second trap); strong at 10th (launch trap).',
           round='Before the fight: set traps on the approach (a full-round action each). Round 1: shoot from behind them. From 10th, launch a '
                 '[[Sleet Trap|sleet]] or [[Tar Trap|tar]] trap straight at a group (60 ft. range, the DC 5 lower when fired at a square).',
           build=[('Race', '[[Human]] or a [[Half-Elf]].'),
                  ('Scores', 'Str 12, Dex 18 (16 + 2), Con 14, Int 12, Wis 16, Cha 7. Increases to Wis and Dex.'),
                  ('Style', '[[Archery]], for launch trap.'),
                  ('Archetype', '[[Trapper]]: trapfinding and Disable Device as a class skill; no spells, and its text bars spell trigger and spell completion items, so wands and scrolls need Use Magic Device.'),
                  ('Traps', '[[Snare Trap]], [[Tar Trap]], [[Sleet Trap]], [[Freezing Trap]], [[Fire Trap]], [[Exploding Trap]], [[Selective Trigger]], '
                            '[[Spell-Storing Trap]]. See [[ch:traps-and-tricks]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Improved Initiative]], [[Deadly Aim]], [[Advanced Ranger Trap]], [[Clustered Shots]]. '
                            'Skip [[Learn Ranger Trap]]: you already have the class feature.')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); trapfinding'), (2, 'style: Rapid Shot'), (3, 'Improved Initiative'),
                   (5, 'Snare Trap and Tar Trap'), (6, 'style: Manyshot'), (7, 'Sleet Trap; Deadly Aim'), (9, 'Fire Trap'),
                   (10, 'Launch trap; style: Improved Precise Shot'), (11, 'Freezing Trap; Advanced Ranger Trap'), (13, 'Exploding Trap (added to a fire trap)'),
                   (15, 'Selective Trigger'), (17, 'Spell-Storing Trap (an ally supplies the spell)')],
           items=[('[[Headband of Inspired Wisdom]]', 'more traps and higher DCs'), ('[[Efficient Quiver]]', 'arrows to launch traps on'),
                  ('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Traps take a full-round action to set; they reward planning, not ambushes.', 'No spells or caster level.',
                 f'Trap rules leave gaps (overlapping traps, setting in combat): agree them first (Ask Your GM #{ask["traps"]}).'],
           eitr='Deadly Aim is removed (Risky Strike is free) and Precise Shot comes first. The archery list changes as in the Archer path.',
           ask=[ask['traps'], ask['eitr']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Horse Lord', rating=4, tags=['mounted', 'companion'],
           pitch='A mounted lancer whose horse is also a full animal companion: at ranger level –3 from 4th, at full ranger level from 12th, and '
                 'sharing your wounds from 17th. Charge with a lance for double damage, ride by, and shoot from the saddle on the way.',
           online='4th (the horse); strong at 5th (Boon Companion), 6th (Spirited Charge) and 12th (strong bond).',
           round='Round 1: charge on horseback with a lance (Spirited Charge doubles the damage, triple with a lance) and use Ride-By Attack to keep '
                 'moving. The horse attacks too if it can. Round 2+: charge again, or shoot from the saddle with Mounted Archery.',
           build=[('Race', '[[Human]]. A Small ranger rides a pony or a wolf (a boar or dog from 7th).'),
                  ('Scores', 'Str 17 (15 + 2), Dex 14, Con 14, Int 10, Wis 16, Cha 8.'),
                  ('Style', '[[Mounted Combat]] (required).'),
                  ('Archetype', '[[Horse Lord]]: a camel or horse companion, +2 Handle Animal and Ride with it.'),
                  ('Feats', '[[Mounted Combat]] at 2nd from the style, [[Ride-By Attack]] at 3rd, [[Spirited Charge]] at 6th, [[Power Attack]], '
                            '[[Boon Companion]] (the horse at full level from 5th), [[Improved Initiative]], [[Mounted Skirmisher]] at 10th.'),
                  ('Prestige', 'For a Huge mount, leave at 9th for the [[Mammoth Rider]]: its levels stack with ranger levels for the companion.')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style: Mounted Combat'), (3, 'Ride-By Attack'), (4, 'Horse'),
                   (5, 'Boon Companion'), (6, 'style: Spirited Charge'), (7, 'Weapon Focus (lance)'), (10, 'style: Mounted Skirmisher'),
                   (12, 'Strong bond: the horse at your full level (Boon Companion adds nothing from here)'), (14, 'style: Mounted Archery'), (17, 'Spiritual bond: share damage with the horse')],
           items=[('[[Barding]]', 'the horse\'s AC'), ('[[Training]] armor', 'the horse uses armor better'), ('[[Collar of the True Companion]]', 'saves'),
                  ('[[Belt of Giant Strength]]', 'charge damage'), ('[[Winged Boots]]', 'when the horse can\'t follow')],
           weak=['Dungeons, stairs and doors. Plan a dismounted weapon and style backup, or ride a Small mount indoors.',
                 'The horse is a target: barding and the collar matter.'],
           eitr='Power Attack is removed (Risky Strike is free). The mounted style list is unchanged.', classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Shapeshifter', rating=4, tags=['melee', 'natural attacks'],
           pitch='Claws and an animal aspect: shifter\'s blessing at 3rd gives a swift-action form like the bear (+4 Str) or the dragon '
                 '(+2 natural armor) for level + Wis rounds, and the natural weapon style gives you claws and the feats to make them hit hard.',
           online='3rd (form of the bear); strong at 6th (Eldritch Claws from the style) and 12th (two forms at once).',
           round='Round 1: shifter\'s blessing (a swift action) and charge. Round 2+: full attack with both claws; Rending Claws adds 1d6 when '
                 'both claws hit.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 15, Cha 8.'),
                  ('Style', '[[Natural Weapon]] (required).'),
                  ('Archetype', '[[Shapeshifter]]: replaces favored terrain. More forms and uses at 8th, 13th and 18th.'),
                  ('Feats', '[[Aspect of the Beast]] (claws) at 2nd from the style, [[Improved Natural Attack]], [[Power Attack]], [[Improved Initiative]], '
                            '[[Rending Claws]], [[Eldritch Claws]].'),
                  ('Spells', '[[Magic Fang, Greater|greater magic fang]] on yourself, [[Barkskin]], [[Strong Jaw]], [[Bloody Claws]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style: Aspect of the Beast (claws)'), (3, 'Shifter\'s blessing: bear'),
                   (5, 'Weapon Focus (claw)'), (6, 'style: Rending Claws'), (8, 'Second form: dragon'), (10, 'style: Eldritch Claws'),
                   (12, 'Two forms at once'), (13, 'Third form'), (14, 'style: Improved Natural Attack (claw)')],
           items=[('[[Amulet of Mighty Fists]]', 'enhances every natural attack'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Mithral]] breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Natural attacks need an amulet instead of a cheap weapon enhancement.', 'Short form durations at low level.'],
           eitr='Power Attack is removed (Risky Strike is free). Natural attacks are always finesse, so a Dex shapeshifter (the cat form) works.',
           classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Infiltrator', rating=4, tags=['skills', 'scout', 'melee'],
           pitch='Learn your prey\'s tricks: adaptation copies a feature of a favored enemy type for 10 minutes a day per level, like darkvision, '
                 '+2 natural armor, Lunge or Iron Will. It costs only favored terrain, so it is one of the cheapest ranger archetypes.',
           online='3rd (the first adaptation); strong at 8th and 13th (more adaptations).',
           round='As your weapon path (paths 1, 3 or 4). Before the fight: switch on the adaptation that fits (one at a time), such as natural '
                 'armor against giants or Iron Will against dragons and fey. Camouflage and hide in plain sight work while an adaptation is on.',
           build=[('Race', 'Any. A [[Human]] or [[Half-Elf]] for skills.'),
                  ('Scores', 'Use the array for your weapon (see [[ch:abilities]]).'),
                  ('Favored enemies', 'Humanoid (giant) for Lunge and natural armor +2; dragon for Lunge and Iron Will; aberration for Iron Will '
                                      'and natural armor +2. Pick types your campaign will meet.'),
                  ('Archetype', '[[Infiltrator]]. It stacks with most archetypes that don\'t replace favored terrain.'),
                  ('Feats', 'As your weapon path, with [[Iron Will]] skipped if an adaptation gives it.')],
           levels=[(1, 'First favored enemy'), (3, 'Adaptation from a favored enemy type'), (5, 'Second favored enemy'),
                   (8, 'Two more adaptations'), (13, 'Two more adaptations'), (15, 'Two more adaptations (as printed)')],
           items=[('[[Cloak of Elvenkind]]', 'Stealth'), ('As your weapon path', 'see [[ch:gear]]'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Only one adaptation at a time, in 10-minute blocks.', 'Its power depends on your favored enemies, so it needs a campaign that '
                 'returns to the same foes.'],
           eitr='', classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Beast Master', rating=4, tags=['companion', 'menagerie'],
           pitch='Any companion a druid can take, not just the ranger list, or several at once that share your effective druid level. Take one '
                 'big cat or bear at full strength, or a pack.',
           online='4th (the companion); strong at 5th (Boon Companion) and 7th (a Large companion).',
           round='As the Companion Hunter (path 2), but with a stronger animal. The improved empathic link lets you see through a companion\'s eyes '
                 'as a swift action, for scouting.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 17 (15 + 2), Dex 14, Con 14, Int 10, Wis 16, Cha 8.'),
                  ('Style', '[[Two-Handed Weapon]] or [[Archery]].'),
                  ('Archetype', '[[Beast Master]]: new class skills; loses the 6th-level style feat and camouflage.'),
                  ('Companion', 'One companion with all your effective druid level is usually stronger than several. A big cat or a bear from the '
                                'druid list.'),
                  ('Feats', '[[Boon Companion]], [[Outflank]], [[Power Attack]], [[Improved Initiative]], [[Monstrous Mount]] for an exotic mount.')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (2, 'style feat'), (4, 'Companion from the druid list'), (5, 'Boon Companion'),
                   (6, 'No style feat (archetype)'), (7, 'Outflank'), (10, 'style feat'), (20, 'Capstone: Great Beast')],
           items=[('[[Collar of the True Companion]]', 'the companion\'s saves'), ('[[Barding]]', 'AC'), ('[[Amulet of Mighty Fists]]', 'its attacks')],
           weak=['Splitting levels makes each companion weak.', f'Several companions slow play (Ask Your GM #{ask["menagerie"]}).'],
           eitr='Power Attack is removed (Risky Strike is free). Companions use the EitR companion feat list.',
           ask=[ask['menagerie']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Divine Tracker', rating=3, tags=['melee', 'divine'],
           pitch='A holy hunter: proficiency with your deity\'s favored weapon, and two warpriest blessings at 4th (major blessings at 13th) used '
                 'at your full ranger level. Good when the party wants buffs more than a companion.',
           online='4th (two minor blessings); strong at 13th (major blessings).',
           round='Round 1: a blessing that buffs you or an ally, such as the War blessing\'s war mind or the Protection blessing\'s +1 AC and saves. '
                 'Round 2+: attack as your style path.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Use the array for your weapon; Wis 14 or more.'),
                  ('Style', 'Any. [[Two-Handed Weapon]] or [[Archery]] are the simplest.'),
                  ('Archetype', '[[Divine Tracker]]: loses wild empathy and hunter\'s bond. Your alignment must be within one step of your deity\'s.'),
                  ('Blessings', 'Two of your deity\'s warpriest blessings. The blessing texts list which deities grant each one; check your deity '
                                'with your GM.'),
                  ('Feats', 'As your weapon path.')],
           levels=[(1, 'Your deity\'s favored weapon'), (4, 'Two minor blessings'), (13, 'Two major blessings')],
           items=[('[[Headband of Inspired Wisdom]]', 'Wis'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No companion and no bond to companions.', f'Your deity decides your weapon and blessings (Ask Your GM #{ask["deity"]}).'],
           eitr='', ask=[ask['deity']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Stormwalker', rating=4, tags=['ranged', 'mobile'],
           pitch='An archer who rides the lightning: shock on your bow 3 + Wis times a day from 4th (shocking burst from 12th), immunity to '
                 'strong wind at 8th, and flash step at 11th, a 60-ft. teleport with a shot.',
           online='4th (thundershot); strong at 11th (flash step) and 19th (a shot before and after the step).',
           round='Round 1: thundershot on the bow (a standard action, it lasts a minute), or a full attack. Round 2+: full attack, or flash step '
                 '(a full-round action with one shot) when you need to get away or find a line of fire.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 14, Dex 19 (17 + 2), Con 14, Int 11, Wis 14, Cha 7.'),
                  ('Style', '[[Archery]] (required).'),
                  ('Archetype', '[[Stormwalker]]: loses hunter\'s bond, swift tracker, quarry, improved evasion and improved quarry.'),
                  ('Feats', 'As the Archer (path 1).'),
                  ('Spells', '[[Gravity Bow]], [[Wind Wall]], [[Instant Enemy]], [[Bow Spirit]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'style: Rapid Shot'), (4, 'Thundershot'), (6, 'style: Manyshot'),
                   (8, 'Wind treader'), (11, 'Flash step'), (12, 'Thundershot gives shocking burst'), (16, 'Control weather once a day'),
                   (19, 'Flash shot')],
           items=[('[[Adaptive]] composite longbow', 'damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Efficient Quiver]]', 'ammunition')],
           weak=['No companion or bond, and no improved evasion.', 'Thundershot costs a standard action.'],
           eitr='As the Archer: the style list changes, Deadly Aim is removed and Precise Shot comes first.', classes=R)
