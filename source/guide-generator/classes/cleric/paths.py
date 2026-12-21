"""Cleric tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array was checked with tools/tools_pointbuy.py (25 points before racial modifiers). Every deity named here grants the domains or
subdomains listed, checked through deities.py against the domain texts in builder-ref.
"""

CASTER_LEVELS = 'Spell level N arrives at cleric level 2N–1; channel energy gains 1d6 at every odd level.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a cleric, and how to build each one', key='build-paths')
    c.p('Each path gives the deity and domains, race, ability scores, archetype, feats, spells and items, then a level table from 1st to 20th. '
        'Use it with the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial '
        'modifiers. Every deity named is a core deity that grants the listed domains in the reference files, which also give '
        'each core deity\'s favored weapon. ' + CASTER_LEVELS + ' The teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Fortune Bringer', rating=5, tags=['buffer', 'default'],
           pitch='Luck and Travel: you make every ally roll twice, move the party where it needs to be, and still prepare the right answer from '
                 'the whole list. The strongest all-round cleric, and the easiest to play well.',
           online='1st (bit of luck and agile feet); big steps at 7th ([[Freedom of Movement]]), 8th (dimensional hop) and 9th ([[Breath of Life]]).',
           round='Round 1: [[Bless]] or [[Prayer]], or bit of luck on the ally about to make the big roll. Round 2+: control ([[Hold Person]], '
                 '[[Command]]) or another buff; agile feet as a free action to cross difficult terrain. Dimensional hop from 8th puts you where '
                 'your spells need to be.',
           build=[('Deity and domains', 'Hidden Star Goddess: [[Luck]] (or [[Fate Subdomain]]) and [[Travel]]. Kofusachi, Hidden Strongman God and Sinashakti also grant both.'),
                  ('Race', '[[Human]] (+2 Wis), or an aasimar for Wis and Cha.'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 13 (Cha 13 keeps Selective Channeling open).'),
                  ('Archetype', 'None, or [[Hidden Frontier Pilgrim]]: light armor only, but caravan bond lets you use bit of luck and agile feet on '
                                'companions at 30 ft. without touching them.'),
                  ('Traits', '[[Fate\'s Favored]] (+1 to luck bonuses such as [[Prayer]] and [[Divine Favor]]), [[Reactionary]].'),
                  ('Feats', 'The caster column of the feat plans: [[Extend Spell]], [[Improved Initiative]], [[Spell Focus]], [[Reach Spell]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Selective Spell]], [[Persistent Spell]].'),
                  ('Spells', '[[Bless]], [[Command]], [[Aid]], [[Hold Person]], [[Prayer]], [[Dispel Magic]], [[Freedom of Movement]], '
                             '[[Breath of Life]], [[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); Luck and Travel'), (3, 'Spell Focus (enchantment); Aid, Hold Person'),
                   (5, 'Toughness; Prayer, Dispel Magic'), (6, 'Good fortune (Luck): reroll once a day'),
                   (7, 'Reach Spell; Freedom of Movement'), (8, 'Dimensional hop (Travel)'), (9, 'Quicken Spell; Breath of Life'),
                   (11, 'Divine Interference; Heal'), (12, 'Good fortune twice a day'), (13, 'Selective Spell; Holy Word (good)'),
                   (15, 'Persistent Spell'), (17, 'Spell Perfection; Miracle'), (19, 'Greater Spell Focus (enchantment)')],
           items=[('[[Headband of Inspired Wisdom]]', 'spells and power uses'), ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'long Prayer'),
                  ('[[Pearl of Power]]', 'more Prayers'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Bit of luck is a touch: you must reach the ally first (Hidden Frontier Pilgrim and Reach Spell fix this).',
                 'Little damage of your own; you win by making allies better.'],
           classes=[['Cleric', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Battle Priest', rating=4, tags=['melee'],
           pitch='A two-handed weapon, medium armor and self-buffs: War and Strength add damage, and Righteous Might makes you Large. You fight '
                 'in the front rank and still cast the party\'s answers.',
           online='3rd ([[Power Attack]]); strong at 7th ([[Divine Power]]) and 9th ([[Righteous Might]]).',
           round='Round 1: [[Divine Favor]] (or quickened [[Divine Power]] from 9th) and move. Round 2+: full attack with Power Attack; battle rage '
                 '(+1/2 level damage) on yourself before the fight is touch and lasts a round, so use it on the big hit. War\'s 8th-level power '
                 'gives a combat feat you lack for a few rounds.',
           build=[('Deity and domains', 'Hidden Battle God: [[War]] (or [[Tactics Subdomain]]) and [[Strength]] (or [[Ferocity Subdomain]]). Hidden Undeath Goddess also grants both.'),
                  ('Race', '[[Half-Orc]] (+2 Str) or [[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 15, Cha 13.'),
                  ('Archetype', 'None. [[Crusader]] adds martial bonus feats but costs a domain and a spell per level.'),
                  ('Traits', '[[Fate\'s Favored]], [[Reactionary]].'),
                  ('Feats', 'The battle priest column: [[Extend Spell]], [[Power Attack]], [[Furious Focus]], [[Martial Focus]], [[Quicken Spell]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Divine Favor]], [[Shield of Faith]], [[Bull\'s Strength]], [[Magic Vestment]], [[Prayer]], [[Divine Power]], '
                             '[[Righteous Might]], [[Heal]], [[Blade Barrier]].')],
           levels=[(1, 'Extend Spell; War and Strength'), (3, 'Power Attack (BAB +1 from 2nd); Bull\'s Strength, Spiritual Weapon'), (5, 'Furious Focus; Magic Vestment'),
                   (7, 'Martial Focus; Divine Power'), (8, 'Weapon master (War) and might of the gods (Strength)'), (9, 'Quicken Spell; Righteous Might'),
                   (11, 'Improved Critical; Heal'), (13, 'Critical Focus; Blade Barrier'), (15, 'Divine Interference'), (17, 'Toughness'),
                   (19, 'Staggering Critical')],
           items=[('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Mithral]] breastplate', 'AC'),
                  ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'buffs')],
           weak=['3/4 BAB: you hit less often than a fighter, so buffs matter.', 'Self-buffing costs your first round. Quicken Spell fixes it at 9th.'],
           eitr='Power Attack becomes Risky Strike, free at BAB +1: one feat freed. Furious Focus still names Power Attack, so agree it works with Risky Strike.',
           classes=[['Cleric', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Font of Life', rating=4, tags=['healer', 'channel'],
           pitch='A dedicated channeler: high Charisma, Selective Channeling and Quick Channel heal the party twice a round and keep dying allies '
                 'standing. The one cleric for whom channel energy is the main weapon.',
           online='1st (Selective Channeling); 5th ([[Quick Channel]]); 11th ([[Channeled Revival]]).',
           round='Round 1: buff or control. When two or more allies are hurt: channel (standard) and Quick Channel (move, two uses) for two '
                 'healing bursts in one round. [[Reviving Channel]] brings a dying ally up first. From 11th, [[Channeled Revival]] raises the '
                 'freshly dead.',
           build=[('Deity and domains', 'Hidden Sun Goddess: [[Restoration Subdomain]] (Healing) and [[Day Subdomain]] (Sun), or [[Agathion Subdomain]] (Good).'),
                  ('Race', '[[Aasimar]] (+2 Wis, +2 Cha).'),
                  ('Scores', 'Str 10, Dex 13, Con 14, Int 10, Wis 17 (15 + 2), Cha 18 (16 + 2).'),
                  ('Archetype', 'None, [[Angelfire Apostle]] (more channel and restoration spell-likes, one fewer slot per level) or '
                                '[[Merciful Healer]] (removes conditions with each channel, Healing only).'),
                  ('Traits', '[[Sacred Conduit]] (+1 channel DC), [[Reactionary]].'),
                  ('Feats', 'The channel healer column: [[Selective Channeling]], [[Improved Channel]], [[Quick Channel]], [[Reviving Channel]], '
                            '[[Extend Spell]], [[Channeled Revival]], [[Quicken Spell]], [[Divine Interference]], [[Extra Channel]].'),
                  ('Spells', '[[Bless]], [[Aid]], [[Restoration, Lesser|Lesser restoration]], [[Prayer]], [[Remove Disease]], [[Restoration]], '
                             '[[Breath of Life]], [[Heal]], [[Restoration, Greater|Greater restoration]].')],
           levels=[(1, 'Selective Channeling; 1d6 channel 7 times a day (Cha 18)'), (3, 'Improved Channel'), (5, 'Quick Channel (Knowledge [religion] 5 ranks)'),
                   (7, 'Reviving Channel; 4d6'), (9, 'Extend Spell; Breath of Life'), (11, 'Channeled Revival; Heal; 6d6'),
                   (13, 'Quicken Spell'), (15, 'Divine Interference'), (17, 'Extra Channel'), (19, 'Iron Will; 10d6')],
           items=[('[[Phylactery of Positive Channeling]]', '+2d6 channel'), ('[[Headband of Alluring Charisma]]', 'channel uses and DC'),
                  ('[[Headband of Inspired Wisdom]]', 'spells; a combined headband is best'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Two key scores (Wis and Cha) leave little for Con and Dex.', 'Channel heals everyone a little; one big hit on one ally still needs [[Heal]].'],
           classes=[['Cleric', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Undead Hunter', rating=4, tags=['channel', 'anti-undead'],
           pitch='Sun domain adds your level to positive channel damage against undead and strips their channel resistance; [[Turn Undead]] sends the rest '
                 'running and Glory makes them harder to save against. A specialist for a haunted or undead-heavy campaign.',
           online='1st (sun\'s blessing: 1d6 + 1 against undead); 8th (nimbus of light); 9th ([[Disrupting Weapon]]).',
           round='Against undead: channel to harm (1d6 per 2 levels + your level with Sun) and [[Selective Channeling]] to spare the living. '
                 '[[Turn Undead]] when you need them to flee. Against the living: buff and control as a normal cleric.',
           build=[('Deity and domains', 'Hidden Valor Goddess: [[Sun]] (or [[Day Subdomain]]) and [[Glory]] (+2 to the save DC of a positive channel that harms undead). Hidden Sun Goddess also grants Sun and Glory.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 13.'),
                  ('Archetype', 'None, or [[Roaming Exorcist]] in a horror campaign.'),
                  ('Traits', '[[Sacred Conduit]], [[Reactionary]].'),
                  ('Feats', '[[Selective Channeling]], [[Improved Channel]], [[Turn Undead]], [[Extend Spell]], [[Quick Channel]], [[Quicken Spell]], '
                            '[[Channel Smite]], [[Divine Interference]], [[Extra Channel]].'),
                  ('Spells', '[[Bless]], [[Ghostbane Dirge]], [[Searing Light]], [[Death Ward]], [[Disrupting Weapon]], [[Heal]], [[Holy Word]], '
                             '[[Sunburst]].')],
           levels=[(1, 'Selective Channeling, Improved Channel (human); Sun and Glory'), (3, 'Turn Undead; Ghostbane Dirge'),
                   (5, 'Quick Channel; Searing Light'), (7, 'Extend Spell; Death Ward'), (8, 'Nimbus of light (Sun)'), (9, 'Quicken Spell; Disrupting Weapon'),
                   (11, 'Channel Smite; Heal'), (13, 'Divine Interference'), (15, 'Extra Channel; Sunburst (domain)'), (17, 'Toughness'), (19, 'Iron Will')],
           items=[('[[Phylactery of Positive Channeling]]', '+2d6 against undead'), ('[[Headband of Inspired Wisdom]]', 'spells'),
                  ('[[Cloak of Resistance]]', 'saves against level drain and paralysis')],
           weak=['A specialist: against living foes it is a normal cleric with fewer good feats.', 'Cha 13 limits channel uses; Extra Channel helps.'],
           classes=[['Cleric', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Undead Lord', rating=4, tags=['necromancer', 'minions'],
           pitch='A corpse companion from 1st, Command Undead free, and [[Animate Dead]] from 5th: you lead a growing band of skeletons and '
                 'zombies, and channel to heal them. Strong, slow at the table, and evil.',
           online='1st (corpse companion); 5th ([[Animate Dead]]); 8th (unlife healer).',
           round='Before the fight: your undead are already standing. Round 1: send them in and cast control ([[Hold Person]], [[Command]]). '
                 'Channel negative energy to heal your undead (and hurt the living with Selective Channeling). [[Command Undead]] takes foes\' '
                 'undead from them.',
           build=[('Deity and domains', 'Hidden Undeath Goddess or Hidden Pain God: [[Death]], with the [[Undead Subdomain]]; the archetype gives no second domain.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 13.'),
                  ('Archetype', '[[Undead Lord]].'),
                  ('Traits', '[[Reactionary]], [[Sacred Conduit]].'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Undead Master]], [[Selective Channeling]], [[Extend Spell]], [[Improved Channel]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Skeleton Summoner]].'),
                  ('Spells', '[[Animate Dead]], [[Command]], [[Hold Person]], [[Prayer]], [[Death Ward]], [[Create Undead]], [[Harm]], '
                             '[[Create Greater Undead]].')],
           levels=[(1, 'Spell Focus (necromancy), Selective Channeling (human); corpse companion; Command Undead (bonus)'),
                   (3, 'Undead Master'), (5, 'Extend Spell; Animate Dead'), (7, 'Improved Channel'), (8, 'Unlife healer: +50% healing on undead'),
                   (9, 'Quicken Spell'), (10, 'Bonus channel feat (Quick Channel or Extra Channel)'), (11, 'Divine Interference; Create Undead'),
                   (13, 'Skeleton Summoner'), (15, 'Create Greater Undead'), (16, 'Unlife healer maximizes'), (17, 'Toughness'), (19, 'Iron Will')],
           items=[('Onyx gems', 'Animate Dead costs 25 gp per Hit Die'), ('[[Headband of Inspired Wisdom]]', 'spells'),
                  ('[[Handy Haversack]]', 'gear for a slow-moving band')],
           weak=['Evil spells and evil deities: not every table allows it.', 'A big band slows play; agree a limit with your GM.',
                 'Positive energy and turn undead wreck your army.'],
           ask=[ask['undead']], classes=[['Cleric', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Herald Caller', rating=5, tags=['summoner'],
           pitch='Convert any prepared spell into a summon monster, with Augment Summoning free at 4th and Superior Summoning at 8th. Sacred '
                 'Summons makes summons a standard action. You flood the field with your deity\'s outsiders.',
           online='1st (spontaneous summons); 4th (Augment Summoning); 8th (Superior Summoning).',
           round='Round 1: summon (standard action with [[Sacred Summons]] if the creatures match your aura). Round 2: [[Bless]] or '
                 '[[Prayer]] the whole group, or summon again. Channel to heal reaches all your summons, even far away.',
           build=[('Deity and domains', 'Hidden Valor Goddess or Hidden Forge God: [[Archon Subdomain]] (Good or Law) for the archon aura, which stacks with lantern archons. One domain only.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 13.'),
                  ('Archetype', '[[Herald Caller]].'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]] (luck on Prayer).'),
                  ('Feats', '[[Sacred Summons]], [[Improved Initiative]], [[Extend Spell]], [[Evolved Summoned Monster]], [[Toughness]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Expanded Summon Monster]]. The archetype counts you as having Spell Focus '
                            '(conjuration) for feats that need Augment Summoning, so you can skip it.'),
                  ('Spells', 'Prepare anything: every slot can become a summon. Keep [[Bless]], [[Prayer]], [[Dispel Magic]], [[Freedom of Movement]], '
                             '[[Heal]] and the summon monster line for when you want two at once.')],
           levels=[(1, 'Sacred Summons, Improved Initiative (human); call heralds'), (3, 'Extend Spell'),
                   (4, 'Augment Summoning (bonus)'), (5, 'Evolved Summoned Monster'), (7, 'Toughness'),
                   (8, 'Superior Summoning (bonus)'), (9, 'Quicken Spell'), (11, 'Divine Interference'), (13, 'Expanded Summon Monster'),
                   (15, 'Reach Spell'), (17, 'Selective Spell'), (19, 'Iron Will')],
           items=[('[[Headband of Inspired Wisdom]]', 'more slots to convert'), ('[[Pearl of Power]]', 'more summons'),
                  ('[[Rod of Metamagic, Extend|Lesser extend rod]]', 'summons that last two fights')],
           weak=['Summons take table time; know their stat blocks before the game.', 'One domain, and no medium armor or shields.'],
           ask=[ask['summons']], classes=[['Cleric', 20]], granted=['Spell Focus'])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Ecclesitheurge', rating=5, tags=['caster', 'control'],
           pitch='No armor, all faith: you prepare your primary domain\'s spells in every slot, swap your second domain\'s list each day, and '
                 'bless an ally every round. With Trickery as the primary domain you cast invisibility, mislead and time stop like an arcanist.',
           online='1st (domain mastery and blessing of the faithful); 3rd (bonded holy symbol).',
           round='Round 1: control or a domain spell from your primary list. Blessing of the faithful (standard action, +2 on one kind of roll) '
                 'when an ally needs it; spend a channel to make it last rounds.',
           build=[('Deity and domains', 'Hidden Revenge Goddess: [[Trickery]] as primary domain, [[Luck]] as secondary, swapping in [[Charm]] or [[Knowledge]] spells by day.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 14.'),
                  ('Archetype', '[[Ecclesitheurge]]. No armor or shields, ever.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Feats', 'The caster column: [[Extend Spell]], [[Improved Initiative]], [[Spell Focus]], [[Toughness]], [[Reach Spell]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Selective Spell]].'),
                  ('Spells', 'Trickery domain spells in normal slots ([[Invisibility]], [[Nondetection]], [[Mislead]], [[Mass Invisibility]], '
                             '[[Time Stop]]) beside [[Bless]], [[Hold Person]], [[Prayer]], [[Freedom of Movement]], [[Heal]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human)'), (3, 'Spell Focus (enchantment); bonded holy symbol'), (5, 'Toughness'),
                   (7, 'Reach Spell'), (8, 'Trickery\'s higher power'), (9, 'Quicken Spell'), (11, 'Divine Interference'), (13, 'Selective Spell'),
                   (15, 'Persistent Spell'), (17, 'Spell Perfection; Time Stop (domain)'), (19, 'Greater Spell Focus')],
           items=[('[[Bracers of Armor]]', 'armor bonus that isn\'t armor; check the vow with your GM'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Amulet of Natural Armor]]', 'can go into the bonded holy symbol'), ('[[Headband of Inspired Wisdom]]', 'spells')],
           weak=['Low AC: no armor or shield. Mage armor-style spells are thin on the cleric list.', 'Concentration checks matter more without armor.'],
           ask=[ask['vow']], classes=[['Cleric', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Shield of the Faith', rating=4, tags=['defender', 'melee'],
           pitch='Sword and board with Protection: Channeled Shield Wall gives you and adjacent shield-bearing allies +2 deflection AC, the '
                 'Protection aura adds more, and a dwarf\'s Con and Wis keep you standing in the doorway.',
           online='5th ([[Channeled Shield Wall]]); 8th (Protection aura).',
           round='Before the fight: [[Magic Vestment]] on your shield. Round 1: Channeled Shield Wall (swift) and [[Shield of Faith]] or [[Bless]]. '
                 'Round 2+: hold the line, cast control, and channel when the party is hurt.',
           build=[('Deity and domains', 'Hidden Forge God: [[Protection]] (or [[Defense Subdomain]]) and [[Earth]] or [[Good]]. Hidden Coin God and Hidden Beauty Goddess also grant Defense.'),
                  ('Race', '[[Dwarf]] (+2 Con, +2 Wis, –2 Cha).'),
                  ('Scores', 'Str 14, Dex 12, Con 16 (14 + 2), Int 10, Wis 18 (16 + 2), Cha 11 (13 – 2).'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Armor Expert]], [[Reactionary]].'),
                  ('Feats', '[[Toughness]], [[Shield Focus]], [[Channeled Shield Wall]], [[Extend Spell]], [[Quicken Spell]], [[Divine Interference]], '
                            '[[Extra Channel]], [[Combat Reflexes]].'),
                  ('Spells', '[[Shield of Faith]], [[Bless]], [[Aid]], [[Magic Vestment]], [[Prayer]], [[Freedom of Movement]], [[Spell Resistance]], '
                             '[[Heal]], [[Holy Aura]].')],
           levels=[(1, 'Toughness; Protection and Good'), (3, 'Shield Focus (BAB +1)'), (5, 'Channeled Shield Wall; Magic Vestment'), (7, 'Extend Spell'),
                   (8, 'Protection aura: +1 deflection AC and resist 5'), (9, 'Quicken Spell'), (11, 'Divine Interference'), (13, 'Extra Channel'),
                   (15, 'Combat Reflexes'), (17, 'Improved Initiative'), (19, 'Iron Will')],
           items=[('[[Heavy steel|Heavy steel shield]]', 'Channeled Shield Wall'), ('[[Full Plate]]', 'needs heavy armor proficiency; a breastplate otherwise'),
                  ('[[Ring of Protection]]', 'doesn\'t stack with the shield wall\'s deflection'), ('[[Headband of Inspired Wisdom]]', 'spells')],
           weak=['Deflection bonuses don\'t stack: Shield of Faith, a ring of protection and the shield wall overlap.', 'Low damage.'],
           classes=[['Cleric', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Preacher', rating=4, tags=['support', 'face'],
           pitch='The Evangelist archetype: inspire courage through sermons, fascinate a crowd, and spontaneously cast command, enthrall and '
                 'suggestion. A bard\'s support with a cleric\'s spell list.',
           online='1st (inspire courage and spontaneous command); 9th (inspire greatness); 15th (inspire heroics).',
           round='Round 1: start sermonic performance (inspire courage) and cast a buff or control. Every round after: keep the performance '
                 'going and cast. Spare slots become command, suggestion and greater command.',
           build=[('Deity and domains', 'Hidden Coin God: [[Nobility]] or its [[Leadership Subdomain]]. One domain. Inspiring word and inspire courage are both morale bonuses, so only the larger applies; use inspiring word when you aren\'t performing.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 10, Dex 13, Con 14, Int 10, Wis 18 (16 + 2), Cha 15.'),
                  ('Archetype', '[[Evangelist]].'),
                  ('Traits', '[[Reactionary]], [[Exalted of the Society]] or another trait that helps Perform (oratory).'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Quicken Spell]], [[Persistent Spell]], '
                            '[[Divine Interference]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Bless]], [[Command]], [[Hold Person]], [[Prayer]], [[Freedom of Movement]], [[Command, Greater|Greater command]], '
                             '[[Heal]], [[Holy Word]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); sermonic performance'), (3, 'Spell Focus (enchantment)'), (5, 'Toughness'),
                   (7, 'Reach Spell'), (9, 'Quicken Spell; inspire greatness'), (11, 'Divine Interference'), (13, 'Persistent Spell'),
                   (15, 'Greater Spell Focus; inspire heroics'), (17, 'Selective Spell'), (19, 'Iron Will')],
           items=[('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Cloak of Resistance]]', 'saves'), ('[[Handy Haversack]]', 'utility')],
           weak=['Channel energy tops out at 7d6 and there are no spontaneous cures.', 'One domain, no medium armor or shields.'],
           ask=[ask['leadership']], classes=[['Cleric', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Reach Warden', rating=3, tags=['melee', 'control'],
           pitch='A longspear and Combat Reflexes: you hit foes as they close, while allies stand behind you. Simple weapons only, so no deity or '
                 'feat is needed for the weapon.',
           online='1st (reach and [[Combat Reflexes]]); 3rd ([[Power Attack]]).',
           round='Round 1: buff and hold your ground. Foes who approach provoke at 10 ft. Round 2+: full attack or cast control; 5-ft. step back to '
                 'keep reach.',
           build=[('Deity and domains', 'Hidden Coin God: [[Travel]] and [[Protection]], or [[Nobility]].'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 17 (15 + 2), Cha 8.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Feats', '[[Combat Reflexes]], [[Improved Initiative]], [[Power Attack]], [[Extend Spell]], [[Weapon Focus]], [[Quicken Spell]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Divine Interference]].'),
                  ('Spells', '[[Divine Favor]], [[Bless]], [[Bull\'s Strength]], [[Prayer]], [[Divine Power]], [[Righteous Might]] (Large: 15-ft. reach), [[Heal]].')],
           levels=[(1, 'Combat Reflexes, Improved Initiative (human)'), (3, 'Power Attack'), (5, 'Extend Spell'), (7, 'Weapon Focus'),
                   (9, 'Quicken Spell; Righteous Might'), (11, 'Improved Critical'), (13, 'Critical Focus'), (15, 'Divine Interference'),
                   (17, 'Toughness'), (19, 'Iron Will')],
           items=[('[[Longspear]]', 'reach'), ('[[Belt of Physical Might]]', 'Str and Dex'), ('[[Headband of Inspired Wisdom]]', 'spells')],
           weak=['Foes adjacent to you are out of reach; carry a backup weapon or step back.', 'Few feats for a full reach build.'],
           eitr='Power Attack becomes Risky Strike (free). Weapon Focus covers the spears group.',
           classes=[['Cleric', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Divine Scourge', rating=4, tags=['debuffer', 'hexes'],
           pitch='Witch hexes in place of channel energy: misfortune, evil eye and slumber from 3rd, with Wisdom for the DC, on top of a full '
                 'cleric spell list. Malign eye from the Curse subdomain makes the hexes and spells land.',
           online='3rd (first hex); 11th (major hexes).',
           round='Round 1: malign eye (–2 on saves against your spells) on the big foe, then a hex ([[Bestow Curse]]-style debuffs every round). '
                 'Round 2+: hex again or cast [[Hold Person]] while the foe\'s saves are down.',
           build=[('Deity and domains', 'Hidden Revenge Goddess or Hidden Star Goddess (both grant the [[Curse Subdomain]]); the archetype takes it regardless of deity, and no second domain.'),
                  ('Race', '[[Human]] (+2 Wis).'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 13.'),
                  ('Archetype', '[[Divine Scourge]].'),
                  ('Traits', '[[Reactionary]], [[Fate\'s Favored]].'),
                  ('Feats', '[[Extend Spell]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Persistent Spell]], [[Quicken Spell]], '
                            '[[Divine Interference]], [[Greater Spell Focus]].'),
                  ('Spells', '[[Bane]], [[Command]], [[Hold Person]], [[Bestow Curse]], [[Prayer]], [[Freedom of Movement]], [[Heal]].')],
           levels=[(1, 'Extend Spell, Improved Initiative (human); Curse subdomain'), (3, 'Spell Focus (enchantment); hex (misfortune)'),
                   (5, 'Persistent Spell'), (7, 'Toughness; hex (evil eye)'), (9, 'Quicken Spell'), (11, 'Divine Interference; hex or major hex'),
                   (13, 'Reach Spell'), (15, 'Greater Spell Focus; hex'), (17, 'Selective Spell'), (19, 'Spell Perfection; fifth hex')],
           items=[('[[Headband of Inspired Wisdom]]', 'hex and spell DCs'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No channel energy, so no burst healing and no channel feats.', 'One domain.'],
           ask=[ask['hexes']], classes=[['Cleric', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Holy Vindicator', rating=3, tags=['melee', 'prestige'],
           pitch='Cleric 7, then Holy Vindicator 10: d10, full BAB and a channel that stacks, a shield that adds your channel dice to AC, and '
                 'Channel Smite with bloodfire. You give up three caster levels for a real fighter\'s chassis.',
           online='8th (vindicator\'s shield); 12th (Channel Smite and bloodfire).',
           round='Before the fight: vindicator\'s shield (standard action, a channel use). Round 1: buff. Round 2+: full attack; Channel Smite on '
                 'the hit that matters; stigmata for the bonus you need.',
           build=[('Deity and domains', 'Hidden Ale God: [[Strength]] and [[Travel]].'),
                  ('Race', '[[Half-Orc]] (+2 Str).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 15, Int 8, Wis 14, Cha 13.'),
                  ('Archetype', 'None.'),
                  ('Traits', '[[Fate\'s Favored]], [[Reactionary]].'),
                  ('Feats', '[[Alignment Channel]] (needed to enter), [[Power Attack]], [[Extend Spell]], [[Shield Focus]], [[Quicken Spell]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Divine Interference]].'),
                  ('Spells', '[[Divine Favor]], [[Bull\'s Strength]], [[Magic Vestment]], [[Divine Power]], [[Righteous Might]], [[Heal]].')],
           levels=[(1, 'Cleric 1: Alignment Channel'), (3, 'Cleric 3: Power Attack'), (5, 'Cleric 5: Extend Spell; Knowledge (religion) 5 ranks'),
                   (7, 'Cleric 7: Shield Focus (Furious Focus needs a weapon in two hands, and the vindicator\'s shield must be worn); BAB +5'), (8, 'Holy Vindicator 1: vindicator\'s shield; channel keeps growing'),
                   (9, 'Holy Vindicator 2: Quicken Spell; stigmata'), (10, 'Holy Vindicator 3: faith healing'), (11, 'Holy Vindicator 4: Improved Critical; divine wrath'),
                   (12, 'Holy Vindicator 5: Channel Smite, bloodfire'), (13, 'Holy Vindicator 6: Critical Focus; channel cone or line'),
                   (15, 'Holy Vindicator 8: Divine Interference'), (17, 'Holy Vindicator 10: divine retribution'), (18, 'Cleric 8'),
                   (19, 'Cleric 9: Toughness'), (20, 'Cleric 10')],
           items=[('[[Heavy steel|Heavy steel shield]]', 'vindicator\'s shield'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Full Plate]]', 'proficient from Holy Vindicator 1')],
           weak=['Three caster levels behind a single-classed cleric.', 'Needs Alignment Channel, which is weak in most campaigns.'],
           eitr='Power Attack becomes Risky Strike (free).',
           multiclass='Cleric 7, Holy Vindicator 10, then cleric 8 to 10. BAB +5 comes at cleric 7. Caster level at 20th: 17.',
           classes=[['Cleric', 10], ['Holy Vindicator', 10]],
           sequence=[['Cleric', 7], ['Holy Vindicator', 10], ['Cleric', 3]])
