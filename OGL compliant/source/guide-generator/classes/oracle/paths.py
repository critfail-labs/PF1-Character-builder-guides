"""Oracle tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Oracle: 3/4 BAB (+1 at 2nd, +4 at 6th, +6 at 8th, +8 at 11th, +9 at 12th, +11 at 15th, +13 at 18th). Feats at odd levels (a human adds
one at 1st); revelations at 1st, 3rd, 7th, 11th, 15th and 19th; a mystery spell at every even level; spell level N from oracle level 2N
(1st at 1st); curse steps at 5th, 10th and 15th; ability increases at 4th, 8th, 12th, 16th and 20th. Every array costs 25 points before
racial modifiers. Mystery, revelation, curse and archetype facts come from each text in builder-ref (dumps in /tmp/ora/).

Level lines name revelations in lower case after "revelation:", and mystery bonus spells after "mystery:"; new spells known follow.
"""

R = [['Oracle', 20]]

INTRO = ('Each path gives the mystery, curse, race, ability scores, archetype, feats, spells known and items, then a level table. Use it with '
         'the rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. '
         'Level lines list feats first, then the revelation, then the spells known worth taking at that level; fill the rest from '
         '[[ch:spells]]. A human\'s favored class bonus adds a spell known one level below your highest, which means orisons until 4th. The '
         'teal EitR line says what changes if your table uses The Elephant in the Room.')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play an oracle, and how to build each one', key='build-paths')
    c.p(INTRO, 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Life Oracle', rating=5, tags=['healer', 'default'],
           pitch='The best healer in the game. Every cure spell is known free and every slot can become one; enhanced cures lifts their cap to '
                 'your level, life link heals the front line every round without an action, and channel heals the whole party. Your spells '
                 'known go to buffs and condition removal, so you are a support caster who never runs dry of healing.',
           online='1st (channel or life link); strong at 7th (combat healer) and 10th ([[Breath of Life]]).',
           round='Round 1: a party buff ([[Bless]], later [[Prayer]] and [[Blessing of Fervor]]) or a debuff; life links on the front line before '
                 'the fight. Round 2+: let life link heal the steady damage; spend actions on [[Breath of Life]], a quickened cure (combat healer) '
                 'or a channel when several allies are hurt.',
           build=[('Mystery', '[[Life]]. Bonus spells include lesser restoration, neutralize poison, [[Restoration]], [[Breath of Life]] and '
                              '[[Heal]], so you never spend a spell known on them.'),
                  ('Curse', '[[Clouded Vision]] (you stay close to allies anyway) or [[Tongues]].'),
                  ('Race', '[[Human]]: a bonus feat and an extra spell known every level.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Selective Channeling]], [[Extra Revelation]], [[Reach Spell]], [[Quicken Spell]], [[Divine Interference]], '
                            '[[Expanded Arcana]], [[Extend Spell]], [[Toughness]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Aid]], [[Silence]], [[Prayer]], [[Dispel Magic]], [[Freedom of Movement]], '
                                   '[[Blessing of Fervor]], [[Spell Resistance]], [[Blade Barrier]], [[Holy Word]], [[Holy Aura]], [[Miracle]].')],
           levels=[(1, 'Selective Channeling, Extend Spell (human); revelation: channel; Bless, Shield of Faith'),
                   (2, 'mystery: detect undead'), (3, 'Extra Revelation (life link); revelation: enhanced cures'),
                   (4, 'Aid; mystery: lesser restoration'), (5, 'Reach Spell; Silence'), (6, 'Prayer; mystery: neutralize poison'),
                   (7, 'Expanded Arcana; revelation: combat healer; Dispel Magic'), (8, 'Freedom of Movement; mystery: restoration'),
                   (9, 'Quicken Spell; Blessing of Fervor'), (10, 'Spell Resistance; mystery: breath of life'), (11, 'Divine Interference; revelation: spirit boost'),
                   (12, 'Blade Barrier; mystery: heal'), (13, 'Extra Revelation (safe curing)'), (14, 'Holy Word; mystery: greater restoration'),
                   (15, 'Toughness; revelation: energy body'), (16, 'Holy Aura'), (17, 'Expanded Arcana'), (18, 'Miracle'),
                   (19, 'Iron Will; revelation: lifesense'), (20, 'Final revelation (immunity to bleed, fatigue, nausea and negative levels)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells and channels'), ('[[Runestone of Power]]', 'one more spell a day'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'), ('wand of cure light wounds', 'out-of-combat healing')],
           weak=['You heal well but deal little damage: let the party end fights while you keep them up.',
                 'Life link moves damage to you: watch your own hit points and drop links you can\'t afford.'],
           eitr='No change: the life oracle takes no feat EitR removes.', classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Battle Oracle', rating=5, tags=['melee', 'tank'],
           pitch='A divine warrior in full plate with a two-handed weapon. Skill at arms gives martial weapons and heavy armor, weapon mastery '
                 'gives Weapon Focus, Improved Critical and Greater Weapon Focus free, and [[Divine Favor]], [[Divine Power]] and [[Righteous '
                 'Might]] put your attack bonus beside a fighter\'s. The lame curse costs nothing in heavy armor and grows into immunity to '
                 'fatigue.',
           online='1st (skill at arms, full plate when you can afford it); strong at 8th ([[Divine Power]], Improved Critical) and 10th '
                  '([[Righteous Might]], a mystery spell).',
           round='Round 1: [[Divine Favor]] or (from 8th) [[Divine Power]], then close in; with war sight you act first. Round 2+: Power Attack '
                 'full attacks. From 9th, quicken Divine Favor and attack in the same round. Battlecry before a big fight.',
           build=[('Mystery', '[[Battle]]. Bonus spells: enlarge person, fog cloud, [[Magic Vestment]], wall of fire, [[Righteous Might]].'),
                  ('Curse', '[[Lame]]: –10 ft. speed, but encumbrance never slows you, armor never slows you from 10th, and you are immune '
                            'to fatigue at 5th.'),
                  ('Race', '[[Human]] (+2 Str and a bonus feat) or [[Nagaji]] (Str and Cha).'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16. Increases to Str, then Cha.'),
                  ('Archetype', 'None. [[Warsighted]] if you would rather borrow combat feats as needed than take revelations.'),
                  ('Weapon', 'A greatsword or a glaive (reach). Full plate from skill at arms.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Quicken Spell]], [[Extra Revelation]], '
                            '[[Critical Focus]], [[Divine Interference]], [[Staggering Critical]], [[Toughness]], [[Iron Will]], [[Extend Spell]].'),
                  ('Spells known', '[[Divine Favor]], [[Shield of Faith]], [[Bull\'s Strength]], [[Resist Energy]], [[Prayer]], [[Dispel Magic]], '
                                   '[[Divine Power]], [[Freedom of Movement]], [[Flame Strike]], [[Blade Barrier]], [[Holy Word]].')],
           levels=[(1, 'Extend Spell, Toughness (human); revelation: skill at arms; Divine Favor, Shield of Faith'),
                   (2, 'mystery: enlarge person'), (3, 'Power Attack; revelation: weapon mastery (Weapon Focus (bonus))'),
                   (4, 'Bull\'s Strength; mystery: fog cloud'), (5, 'Furious Focus; Resist Energy'),
                   (6, 'Prayer; mystery: magic vestment'), (7, 'Improved Initiative; revelation: war sight; Dispel Magic'),
                   (8, 'Divine Power; Improved Critical (bonus) from weapon mastery'), (9, 'Quicken Spell; Freedom of Movement'),
                   (10, 'Flame Strike; mystery: righteous might'), (11, 'Extra Revelation (battlecry); revelation: iron skin'),
                   (12, 'Blade Barrier; Greater Weapon Focus (bonus) from weapon mastery'), (13, 'Critical Focus'),
                   (14, 'Holy Word'), (15, 'Divine Interference; revelation: surprising charge'), (16, 'mystery: earthquake'),
                   (17, 'Iron Will'), (18, 'Miracle'), (19, 'Staggering Critical; revelation: resiliency'),
                   (20, 'Final revelation (move and full attack)')],
           items=[('+1 greatsword, then +2', 'attack and damage'), ('mithral full plate', 'AC with Dex 12'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Alluring Charisma]]', 'spells'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['3/4 BAB: you need your buffs to keep up with a fighter, and buffing costs your first round.',
                 'Strength and Charisma both matter, so you have little left for Dexterity or Wisdom.',
                 'The lame curse makes you slow: Surprising Charge and a reach weapon help you reach foes.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus still names it (Ask Your GM). Weapon Focus '
                'from weapon mastery covers the whole heavy blades group.',
           ask=[ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Sidestep Sage', rating=5, tags=['buffer', 'knowledge', 'Cha-AC'],
           pitch='A lore oracle with Charisma on AC, Reflex and every Knowledge check. In no armor, with sidestep secret and a ring and amulet, '
                 'your AC beats the fighter\'s, and every Charisma increase raises your spells, AC, Reflex and knowledge at once. You buff, '
                 'debuff and know the answer to every monster.',
           online='1st (sidestep secret); strong at 6th ([[Prayer]]) and 11th (arcane archivist).',
           round='Round 1: [[Bless]] or a debuff ([[Command]], later [[Hold Person]] and [[Bestow Curse]]) after naming the monster\'s weakness '
                 'with lore keeper. Round 2+: more control, or fix what went wrong. From 11th, arcane archivist pulls a wizard spell from a '
                 'scroll-bought spellbook once a day.',
           build=[('Mystery', '[[Lore]]. Bonus spells include identify, [[Tongues]], locate object, legend lore, contact other plane.'),
                  ('Curse', '[[Tongues]]: you only need one language in combat, and you understand all at 10th.'),
                  ('Race', '[[Human]] or [[Half-Elf]]: the extra spell known every level.'),
                  ('Scores', 'Str 8, Dex 10, Con 16, Int 10, Wis 10, Cha 20 (18 + 2). Every increase to Cha.'),
                  ('Archetype', 'None, or [[Seeker]] (MathFinder Society) for +4 on concentration and trap skills.'),
                  ('Feats', '[[Extra Revelation]], [[Improved Initiative]], [[Spell Focus]] (enchantment), [[Persistent Spell]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]], [[Greater Spell Focus]], [[Toughness]].'),
                  ('Spells known', '[[Bless]], [[Command]], [[Hold Person]], [[Silence]], [[Prayer]], [[Bestow Curse]], [[Freedom of Movement]], '
                                   '[[Blessing of Fervor]], [[Command, Greater|Greater Command]], [[Dispel Magic, Greater|Greater Dispel Magic]], '
                                   '[[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Improved Initiative, Expanded Arcana (human); revelation: sidestep secret; Bless, Command'),
                   (2, 'mystery: identify'), (3, 'Extra Revelation (lore keeper); revelation: brain drain'),
                   (4, 'Hold Person; mystery: tongues'), (5, 'Spell Focus (enchantment); Silence'),
                   (6, 'Prayer; mystery: locate object'), (7, 'Persistent Spell; revelation: mental acuity; Bestow Curse'),
                   (8, 'Freedom of Movement; mystery: legend lore'), (9, 'Quicken Spell; Blessing of Fervor'),
                   (10, 'Greater Command; mystery: contact other plane'), (11, 'Divine Interference; revelation: arcane archivist'),
                   (12, 'Greater Dispel Magic; mystery: mass owl\'s wisdom'), (13, 'Greater Spell Focus (enchantment)'),
                   (14, 'Holy Word; mystery: vision'), (15, 'Expanded Arcana; revelation: think on it'), (16, 'mystery: moment of prescience'),
                   (17, 'Toughness'), (18, 'Miracle; mystery: time stop'), (19, 'Extra Revelation (focused trance); revelation: whirlwind lesson'),
                   (20, 'Final revelation (take 20 on Knowledge, wish once a day)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells, AC, Reflex and Knowledge'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Bracers of Armor]]', 'armor bonus: you have no armor revelation'),
                  ('[[Cloak of Resistance]]', 'Fort above all')],
           weak=['CMD still uses Dexterity, and you lose the Charisma bonus when flat-footed (official FAQ): grapplers and ambushes hurt.',
                 'No armor revelation in lore: [[Bracers of Armor]] fill the armor slot.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Starlit Controller', rating=5, tags=['controller', 'Cha-AC'],
           pitch='A heavens oracle with awesome display: your pattern spells treat targets as having fewer Hit Dice, so color spray (a bonus '
                 'spell at 2nd) stops fights for the whole game, then hypnotic and rainbow pattern take over. Coat of many stars gives the AC '
                 'of a breastplate that grows to +12, and the heavens bonus spells fill the cleric list\'s lack of control.',
           online='2nd (color spray with awesome display); strong at 4th (hypnotic pattern) and 8th (rainbow pattern).',
           round='Round 1: color spray (early) or rainbow pattern (from 8th) on the largest group; awesome display makes high-Hit-Dice foes '
                 'count as low. Round 2+: deal with what is left, buff the party, or heal. Patterns stop working on foes that can\'t see.',
           build=[('Mystery', '[[Heavens]]. Bonus spells: color spray, hypnotic pattern, [[Daylight]], rainbow pattern, overland flight, chain '
                               'lightning, prismatic spray, sunburst, meteor swarm.'),
                  ('Curse', '[[Haunted]] (more spells known, and drawing a weapon isn\'t slowed) or [[Clouded Vision]] (but patterns need you to '
                            'see the area).'),
                  ('Race', '[[Aasimar]] (Wis and Cha; +1/6 level on awesome display or the coat) or [[Human]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 12 (10 + 2), Cha 20 (18 + 2).'),
                  ('Archetype', 'None, or [[Stargazer]] if you want guiding star at 1st.'),
                  ('Feats', '[[Spell Focus]] (illusion), [[Improved Initiative]], [[Extra Revelation]], [[Greater Spell Focus]], '
                            '[[Persistent Spell]], [[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Silence]], [[Aid]], [[Prayer]], [[Dispel Magic]], [[Freedom of Movement]], '
                                   '[[Blessing of Fervor]], [[Breath of Life]], [[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Spell Focus (illusion); revelation: awesome display; Bless, Shield of Faith'), (2, 'mystery: color spray'),
                   (3, 'Improved Initiative; revelation: coat of many stars'), (4, 'Silence; mystery: hypnotic pattern'),
                   (5, 'Greater Spell Focus (illusion); Aid'), (6, 'Prayer; mystery: daylight'),
                   (7, 'Persistent Spell; revelation: guiding star; Dispel Magic'), (8, 'Freedom of Movement; mystery: rainbow pattern'),
                   (9, 'Quicken Spell; Blessing of Fervor'), (10, 'Breath of Life; mystery: overland flight'), (11, 'Divine Interference; revelation: star chart'),
                   (12, 'Heal; mystery: chain lightning'), (13, 'Extra Revelation (spray of shooting stars)'),
                   (14, 'Holy Word; mystery: prismatic spray'), (15, 'Expanded Arcana; revelation: interstellar void'),
                   (16, 'mystery: sunburst'), (17, 'Toughness'), (18, 'Miracle; mystery: meteor swarm'),
                   (19, 'Iron Will; revelation: dweller in darkness'), (20, 'Final revelation (Cha to saves, immune to fear)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Ring of Protection]]', 'AC beside the coat'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Runestone of Power]]', 'one more pattern a day'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Patterns are mind-affecting and need sight: undead, constructs and blind foes ignore them.',
                 'Awesome display only changes Hit Dice limits; foes still get their saves.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Moonbound Beastmaster', rating=4, tags=['companion', 'Cha-AC'],
           pitch='A lunar oracle with prophetic armor (Charisma on AC and Reflex) and a primal companion at full druid level: a tiger or a wolf '
                 'that fights while you buff it and the party. Your companion is as strong as a druid\'s, and you still cast every cure.',
           online='1st (prophetic armor or primal companion); strong at 3rd (both) and 7th (form of the beast).',
           round='Round 1: send the companion in; cast [[Bless]] or [[Shield of Faith]] on it, later [[Prayer]]. Round 2+: control, heal, or '
                 'fight beside it with gift of claw and horn.',
           build=[('Mystery', '[[Lunar]]. Bonus spells: fumbletongue, dust of twilight, [[Rage]], moonstruck, aspect of the wolf.'),
                  ('Curse', '[[Clouded Vision]] or [[Lame]].'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 10, Con 16, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Companion', 'A wolf (trips) or a tiger (from 4th, big and hits hard). Take the companion feats it gets as a druid\'s.'),
                  ('Feats', '[[Extra Revelation]], [[Improved Initiative]], [[Reach Spell]], [[Quicken Spell]], [[Divine Interference]], '
                            '[[Expanded Arcana]], [[Toughness]], [[Iron Will]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Bull\'s Strength]], [[Aid]], [[Prayer]], [[Magic Vestment]], '
                                   '[[Freedom of Movement]], [[Divine Power]], [[Righteous Might]], [[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Improved Initiative, Extra Revelation (primal companion) (human); revelation: prophetic armor; Bless, Shield of Faith'),
                   (2, 'mystery: fumbletongue'), (3, 'Reach Spell; revelation: eye of the moon'),
                   (4, 'Bull\'s Strength; mystery: dust of twilight'), (5, 'Expanded Arcana; Aid'),
                   (6, 'Prayer; mystery: rage'), (7, 'Toughness; revelation: form of the beast; Magic Vestment'),
                   (8, 'Freedom of Movement; mystery: moonstruck'), (9, 'Quicken Spell; Divine Power'),
                   (10, 'Righteous Might; mystery: aspect of the wolf'), (11, 'Divine Interference; revelation: gift of claw and horn'),
                   (12, 'Heal'), (13, 'Expanded Arcana'), (14, 'Holy Word'), (15, 'Iron Will; revelation: touch of the moon'),
                   (16, 'mystery: blood mist'), (17, 'Extra Revelation (moonbeam)'), (18, 'Miracle'), (19, 'Combat Casting; revelation: moonlit script'),
                   (20, 'Final revelation (lycanthrope form)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells, AC and Reflex'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('barding and an [[Amulet of Mighty Fists]] for the companion', 'its attacks and AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Two revelations at 1st need a human\'s bonus feat (Extra Revelation); another race takes the companion at 3rd.',
                 'A companion needs gear and healing: it is a second character to equip.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Time Warden', rating=4, tags=['controller', 'buffer'],
           pitch='A time oracle who acts first, blinks out of reach, and hands out haste and slow without spending spells. The dual-cursed '
                 'archetype adds misfortune (a foe rerolls its save or attack) and fortune, and two extra revelations, for three bonus spells.',
           online='1st (misfortune, temporal celerity); strong at 7th (speed or slow time, time hop).',
           round='Round 1: act first (temporal celerity), haste the party or slow the foes from 7th, or a buff. Round 2+: misfortune on a '
                 'foe\'s key save, control spells, time hop allies out of trouble.',
           build=[('Mystery', '[[Time]]. Bonus spells from 8th: threefold aspect, permanency, contingency, disintegrate, temporal stasis, time stop.'),
                  ('Curse', 'Dual-cursed: [[Tongues]] as the curse that never grows, and [[Clouded Vision]] as the one that does.'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 12, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', '[[Dual-Cursed Oracle]]: ill omen, oracle\'s burden and bestow curse replace the bonus spells at 2nd, 4th and 6th; '
                                'extra revelations at 5th and 13th.'),
                  ('Feats', '[[Improved Initiative]], [[Extra Revelation]], [[Spell Focus]] (enchantment), [[Persistent Spell]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]].'),
                  ('Spells known', '[[Bless]], [[Command]], [[Hold Person]], [[Silence]], [[Prayer]], [[Dispel Magic]], [[Freedom of Movement]], '
                                   '[[Blessing of Fervor]], [[Breath of Life]], [[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Improved Initiative, Extra Revelation (temporal celerity) (human); revelation: misfortune; Bless, Command'),
                   (2, 'mystery: ill omen'), (3, 'Spell Focus (enchantment); revelation: time flicker'),
                   (4, 'Hold Person; mystery: oracle\'s burden'), (5, 'Persistent Spell; revelation: fortune; Silence'),
                   (6, 'Prayer; mystery: bestow curse'), (7, 'Expanded Arcana; revelation: speed or slow time; Dispel Magic'),
                   (8, 'Freedom of Movement; mystery: threefold aspect'), (9, 'Quicken Spell; Blessing of Fervor'),
                   (10, 'Breath of Life; mystery: permanency'), (11, 'Divine Interference; revelation: time hop'),
                   (12, 'Heal; mystery: contingency'), (13, 'Toughness; revelation: rewind time'), (14, 'Holy Word; mystery: disintegrate'),
                   (15, 'Expanded Arcana; revelation: erase from time'), (16, 'mystery: temporal stasis'), (17, 'Iron Will'),
                   (18, 'Miracle; mystery: time stop'), (19, 'Extra Revelation (time sight); revelation: knowledge of the ages'),
                   (20, 'Final revelation (time stop once a day)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells and DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('breastplate', 'AC: time has no armor revelation'), ('[[Runestone of Power]]', 'a spell')],
           weak=['No armor revelation: wear a breastplate.', 'Misfortune works only once a day on each creature.',
                 'Time\'s early bonus spells are lost to dual-cursed; the late ones (time stop) remain.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Wind Walker', rating=4, tags=['skirmisher', 'flight'],
           pitch='A wind oracle who turns invisible at 3rd, flies at 7th (90 ft., perfect maneuverability from 10th), wears a shell of air that '
                 'deflects arrows, and drops thunderbursts on crowds. A scout, a striker from the air and a caster no one can reach.',
           online='3rd (invisibility); strong at 7th (wings of air, thunderburst) and 13th (air barrier\'s 50% miss chance on ranged attacks).',
           round='Round 1: fly up (a swift action) and cast, or open with thunderburst on a group. Round 2+: control and buffs from the air; '
                 'greater invisibility from 9th when focused.',
           build=[('Mystery', '[[Wind]]. Bonus spells: alter winds, gust of wind, cloak of winds, river of wind, control winds, sirocco, '
                              '[[Control Weather]], whirlwind, winds of vengeance.'),
                  ('Curse', '[[Deaf]]: every spell is silent, so you cast while invisible and in silence without a sound.'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Improved Initiative]], [[Extra Revelation]], [[Spell Focus]] (evocation), [[Quicken Spell]], [[Divine Interference]], '
                            '[[Expanded Arcana]], [[Toughness]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Silence]], [[Sound Burst]], [[Prayer]], [[Searing Light]], [[Air Walk]], '
                                   '[[Freedom of Movement]], [[Flame Strike]], [[Blade Barrier]], [[Holy Word]], [[Fire Storm]], [[Miracle]].')],
           levels=[(1, 'Improved Initiative, Extra Revelation (wind sight) (human); revelation: air barrier; Bless, Shield of Faith'),
                   (2, 'mystery: alter winds'), (3, 'Spell Focus (evocation); revelation: invisibility'),
                   (4, 'Silence; mystery: gust of wind'), (5, 'Expanded Arcana; Sound Burst'), (6, 'Prayer; mystery: cloak of winds'),
                   (7, 'Extra Revelation (thunderburst); revelation: wings of air; Searing Light'), (8, 'Air Walk; mystery: river of wind'),
                   (9, 'Quicken Spell; Freedom of Movement'), (10, 'Flame Strike; mystery: control winds'), (11, 'Divine Interference; revelation: vortex spells'),
                   (12, 'Blade Barrier; mystery: sirocco'), (13, 'Toughness'), (14, 'Holy Word; mystery: control weather'),
                   (15, 'Expanded Arcana; revelation: spark skin'), (16, 'Fire Storm; mystery: whirlwind'), (17, 'Iron Will'),
                   (18, 'Miracle; mystery: winds of vengeance'), (19, 'Combat Casting; revelation: gaseous form'),
                   (20, 'Final revelation (free metamagic on air and electricity spells)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and duration'), ('[[Ring of Protection]]', 'AC beside the barrier'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC'), ('[[Runestone of Power]]', 'a spell')],
           weak=['Deafness: –4 initiative until 5th, and you can\'t hear spoken warnings. Improved Initiative offsets it.',
                 'Wings last minutes a day: save them for fights until 10th.'],
           eitr='No change for the feats this path takes.', ask=[ask['curse']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Flame Prophet', rating=4, tags=['blaster'],
           pitch='The oracle as a blaster. The flame mystery adds burning hands, fireball and fire storm; the blackened curse adds burning '
                 'hands, scorching ray, flaming sphere, wall of fire and delayed blast fireball. Burning magic sets foes alight, and you never '
                 'swing a weapon anyway, so the curse\'s –4 on weapon attacks costs nothing.',
           online='1st (burning hands, fire breath); strong at 5th (scorching ray from the curse) and 6th (fireball).',
           round='Round 1: an area blast ([[Flame Strike]] or fireball) on the biggest group. Round 2+: scorching ray on a single foe, fire breath '
                 'when close. Carry one non-fire option for fire-immune foes.',
           build=[('Mystery', '[[Flame]]. Bonus spells: burning hands, resist energy, fireball, wall of fire, summon monster V (fire elementals), '
                              'fire seeds, [[Fire Storm]], incendiary cloud, fiery body.'),
                  ('Curse', '[[Blackened]].'),
                  ('Race', '[[Ifrit]] (Dex and Cha; +1/6 level on burning magic or fire breath).'),
                  ('Scores', 'Str 8, Dex 16 (14 + 2), Con 14, Int 10, Wis 8 (10 – 2), Cha 20 (18 + 2).'),
                  ('Archetype', 'None, or [[Seeker]] (MathFinder Society): metamagic on mystery spells costs one less at 15th.'),
                  ('Feats', '[[Spell Focus]] (evocation), [[Extra Revelation]], [[Point-Blank Shot]], [[Precise Shot]], [[Dazing Spell]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]], [[Spell Penetration]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Silence]], [[Sound Burst]], [[Searing Light]], [[Prayer]], '
                                   '[[Freedom of Movement]], [[Flame Strike]], [[Blade Barrier]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Spell Focus (evocation); revelation: burning magic; Bless, Shield of Faith'), (2, 'mystery: burning hands'),
                   (3, 'Point-Blank Shot; revelation: fire breath'), (4, 'Silence; mystery: resist energy'),
                   (5, 'Precise Shot; curse: scorching ray, flaming sphere; Sound Burst'), (6, 'Searing Light; mystery: fireball'),
                   (7, 'Extra Revelation (heat aura); revelation: wings of fire; Prayer'), (8, 'Freedom of Movement; mystery: wall of fire'),
                   (9, 'Quicken Spell'), (10, 'Flame Strike; mystery: summon monster V; curse: wall of fire'),
                   (11, 'Dazing Spell; revelation: firestorm'), (12, 'Blade Barrier; mystery: fire seeds'), (13, 'Divine Interference'),
                   (14, 'Holy Word; mystery: fire storm'), (15, 'Expanded Arcana; revelation: molten skin; curse: delayed blast fireball'),
                   (16, 'mystery: incendiary cloud'), (17, 'Spell Penetration'), (18, 'Miracle; mystery: fiery body'),
                   (19, 'Extra Revelation (form of flame); revelation: gaze of flames'), (20, 'Final revelation (free metamagic on fire spells)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs'), ('[[Runestone of Power]]', 'one more fireball'),
                  ('[[Cloak of Resistance]]', 'saves'), ('breastplate', 'AC: flame has no armor revelation'),
                  ('[[Rod of Metamagic, Quicken|Lesser quicken rod]]', 'two blasts a round')],
           weak=['Fire is the most resisted energy: [[Searing Light]], [[Sound Burst]] and [[Flame Strike]] (half divine) cover it.',
                 'Blackened means you never fight with weapons: keep distance.'],
           eitr='Precise Shot comes before Point-Blank Shot under EitR.', classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Wild Herald', rating=4, tags=['summoner', 'companion', 'Cha-AC'],
           pitch='A nature oracle with nature\'s whispers (Charisma on AC and CMD), a bonded mount at full druid level, and every summon '
                 'nature\'s ally spell on your list. You ride into battle, call animals, and heal the party, with an AC that rises with your '
                 'casting stat.',
           online='1st (nature\'s whispers, and friend to the animals puts every summon nature\'s ally on your list); strong at 3rd (bonded mount) and 5th (Superior Summoning).',
           round='Round 1: summon nature\'s ally or a buff from the saddle. Round 2+: your mount fights, your summons fight, you buff and heal.',
           build=[('Mystery', '[[Nature]]. Bonus spells: charm animal, [[Barkskin]], speak with plants, grove of respite, awaken, stone tell, '
                              'creeping doom, animal shapes, world wave.'),
                  ('Curse', '[[Clouded Vision]].'),
                  ('Race', '[[Human]] on a horse; a Small race takes a pony or wolf, or a boar or dog from 4th.'),
                  ('Scores', 'Str 8, Dex 10, Con 16, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Superior Summoning]], [[Extra Revelation]], '
                            '[[Mounted Combat]], [[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]], [[Toughness]], [[Iron Will]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Aid]], [[Bull\'s Strength]], [[Prayer]], [[Magic Vestment]], '
                                   '[[Freedom of Movement]], [[Divine Power]], [[Breath of Life]], [[Heal]], [[Holy Word]], [[Miracle]], and a '
                                   'summon nature\'s ally of each level.')],
           levels=[(1, 'Spell Focus (conjuration), Extra Revelation (friend to the animals) (human); revelation: nature\'s whispers; Bless, Summon Nature\'s Ally I'),
                   (2, 'mystery: charm animal'), (3, 'Augment Summoning; revelation: bonded mount; Shield of Faith'),
                   (4, 'Aid; mystery: barkskin'), (5, 'Superior Summoning; Bull\'s Strength'), (6, 'Prayer; mystery: speak with plants'),
                   (7, 'Mounted Combat; revelation: spirit of nature; Magic Vestment'),
                   (8, 'Freedom of Movement; mystery: grove of respite'), (9, 'Quicken Spell; Divine Power'),
                   (10, 'Breath of Life; mystery: awaken'), (11, 'Divine Interference; revelation: life leach'), (12, 'Heal; mystery: stone tell'),
                   (13, 'Expanded Arcana'), (14, 'Holy Word; mystery: creeping doom'), (15, 'Toughness; revelation: erosion touch'),
                   (16, 'mystery: animal shapes'), (17, 'Iron Will'), (18, 'Miracle; mystery: world wave'),
                   (19, 'Expanded Arcana; revelation: transcendental bond'), (20, 'Final revelation (an organic cocoon once a day)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells, AC and CMD'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('barding for the mount', 'its AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A summoner\'s turn is slow: know your summons\' stat blocks before the session.',
                 'Mounts struggle in dungeons: a Small oracle on a wolf or dog fits more places.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Void Whisperer', rating=4, tags=['controller', 'enchanter'],
           pitch='A dark tapestry oracle who confuses a foe every round with gift of madness (3 + Cha times a day, rounds equal to your level '
                 'from 7th), wears a cloak of darkness for AC and Stealth, and flies on wings of darkness. The bonus spells add black '
                 'tentacles, feeblemind and insanity to a cleric list short on control.',
           online='1st (gift of madness); strong at 7th (longer confusion, wings) and 8th (black tentacles).',
           round='Round 1: gift of madness on the biggest threat, or [[Command]] and [[Hold Person]] early. Round 2+: black tentacles and more '
                 'gifts; buffs and heals for the party.',
           build=[('Mystery', '[[Dark Tapestry]]. Bonus spells: [[Entropic Shield]], dust of twilight, [[Tongues]], black tentacles, feeblemind, '
                              'planar binding, insanity, reverse gravity, interplanetary teleport.'),
                  ('Curse', '[[Haunted]] or [[Tongues]].'),
                  ('Race', '[[Kitsune]] (Dex and Cha; a Magical Tail feat every six levels with the favored class bonus).'),
                  ('Scores', 'Str 6 (8 – 2), Dex 16 (14 + 2), Con 14, Int 10, Wis 10, Cha 20 (18 + 2).'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Extra Revelation]], [[Persistent Spell]], [[Greater Spell Focus]], '
                            '[[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]].'),
                  ('Spells known', '[[Command]], [[Bless]], [[Hold Person]], [[Silence]], [[Prayer]], [[Bestow Curse]], [[Freedom of Movement]], '
                                   '[[Blessing of Fervor]], [[Command, Greater|Greater Command]], [[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Spell Focus (enchantment); revelation: gift of madness; Command, Bless'), (2, 'mystery: entropic shield'),
                   (3, 'Extra Revelation (cloak of darkness); revelation: many forms'), (4, 'Hold Person; mystery: dust of twilight'),
                   (5, 'Persistent Spell; Silence'), (6, 'Prayer; mystery: tongues'), (7, 'Greater Spell Focus (enchantment); revelation: wings of darkness; Bestow Curse'),
                   (8, 'Freedom of Movement; mystery: black tentacles'), (9, 'Quicken Spell; Blessing of Fervor'),
                   (10, 'Greater Command; mystery: feeblemind'), (11, 'Divine Interference; revelation: dweller in darkness'),
                   (12, 'Heal; mystery: planar binding'), (13, 'Expanded Arcana'), (14, 'Holy Word; mystery: insanity'),
                   (15, 'Toughness; revelation: brain drain'), (16, 'mystery: reverse gravity'), (17, 'Iron Will'),
                   (18, 'Miracle; mystery: interplanetary teleport'), (19, 'Expanded Arcana; revelation: read the tapestry'),
                   (20, 'Final revelation (DR 5/— and shapechange once a day)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and gift uses'), ('[[Ring of Protection]]', 'AC beside the cloak'),
                  ('[[Amulet of Natural Armor]]', 'AC'), ('[[Cloak of Resistance]]', 'saves'), ('[[Runestone of Power]]', 'a spell')],
           weak=['Confusion is mind-affecting: undead, constructs and oozes ignore gift of madness.',
                 'Confused foes may attack whoever is nearest, including allies who stand beside them.'],
           eitr='No change for the feats this path takes.', classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Bone Caller', rating=4, tags=['necromancer', 'summoner'],
           pitch='A bones oracle who commands the dead. Undead servitude gives Command Undead free with 3 + Cha uses a day, raise the dead calls '
                 'a skeleton or zombie with Hit Dice equal to your level, and the mystery adds [[Animate Dead]] at 6th and [[Create Undead]] '
                 'is on your own list at 12th. Armor of bones keeps you safe behind the line of corpses, and the bonus spells (fear, slay '
                 'living, circle of death, wail of the banshees) kill what your servants don\'t.',
           online='1st (undead servitude); strong at 6th (animate dead) and 7th (raise the dead summons a bloody skeleton or fast zombie).',
           round='Round 1: raise the dead or [[Command]], then let your undead close. Round 2+: control spells and fear on the living; '
                 'Command Undead takes a foe\'s undead for your own.',
           build=[('Mystery', '[[Bones]]. Bonus spells: cause fear, false life, [[Animate Dead]], fear, [[Slay Living]], circle of death, '
                              'control undead, horrid wilting, wail of the banshees.'),
                  ('Curse', '[[Lame]]: –10 ft. speed, but encumbrance never slows you and you are immune to fatigue at 5th.'),
                  ('Race', '[[Human]] (a bonus feat, +2 Cha).'),
                  ('Scores', 'Str 8, Dex 14, Con 16, Int 10, Wis 12, Cha 18 (16 + 2). Increases to Cha.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Extra Revelation]], [[Command Undead]] (bonus), [[Toughness]], [[Combat Casting]], '
                            '[[Greater Spell Focus]], [[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]], [[Iron Will]], '
                            '[[Persistent Spell]].'),
                  ('Spells known', '[[Bless]], [[Shield of Faith]], [[Desecrate]], [[Hold Person]], [[Prayer]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Blessing of Fervor]], [[Create Undead]], [[Heal]], [[Destruction]], '
                                   '[[Create Greater Undead]], [[Miracle]].')],
           levels=[(1, 'Spell Focus (necromancy), Extra Revelation (death\'s touch) (human); revelation: undead servitude (Command Undead (bonus)); Bless, Shield of Faith'),
                   (2, 'mystery: cause fear'), (3, 'Toughness; revelation: armor of bones'),
                   (4, 'Desecrate, Hold Person; mystery: false life'), (5, 'Combat Casting; curse: immune to fatigue'),
                   (6, 'Prayer; mystery: animate dead'), (7, 'Greater Spell Focus (necromancy); revelation: raise the dead; Dispel Magic'),
                   (8, 'Freedom of Movement; mystery: fear'), (9, 'Quicken Spell; Blessing of Fervor'),
                   (10, 'mystery: slay living'), (11, 'Divine Interference; revelation: soul siphon'),
                   (12, 'Create Undead, Heal; mystery: circle of death'), (13, 'Expanded Arcana'),
                   (14, 'Destruction; mystery: control undead'), (15, 'Iron Will; revelation: near death'),
                   (16, 'Create Greater Undead; mystery: horrid wilting'), (17, 'Persistent Spell'),
                   (18, 'Miracle; mystery: wail of the banshees'), (19, 'Expanded Arcana; revelation: resist life'),
                   (20, 'Final revelation (animate dead at will with no component, power word kill once a day)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and Command Undead uses'), ('[[Ring of Protection]]', 'AC beside the armor'),
                  ('[[Cloak of Resistance]]', 'saves'), ('onyx gems', 'animate dead and create undead need them'),
                  ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Animate dead, desecrate and create undead carry the evil descriptor: many tables and alignments won\'t allow them.',
                 'A crowd of undead slows the game: keep their stat blocks ready, and expect a Hit Dice limit on how many you control.',
                 'Mindless undead and constructs shrug off your fear and hold spells.'],
           eitr='No change for the feats this path takes.', ask=[ask['undead'], ask['curse']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Ancestral Champion (Warsighted)', rating=4, tags=['melee', 'flexible'],
           pitch='A warsighted ancestor oracle who fights with borrowed skill. Martial flexibility gives a combat feat you don\'t have for a '
                 'minute (two at 7th, three at 11th), so you pick Lunge, Combat Reflexes or a maneuver feat for each fight. Spirit shield '
                 'gives an armor bonus with no armor check penalty, blood of heroes adds morale to attacks, and from 11th spirit of the '
                 'warrior makes your base attack bonus equal your level with +4 Str, Dex and Con.',
           online='1st (martial flexibility, spirit shield); strong at 7th (two flexible feats) and 11th (spirit of the warrior).',
           round='Round 1: martial flexibility (a move action) and [[Divine Favor]], or blood of heroes. Round 2+: Power Attack with the '
                 'longspear; from 11th, spirit of the warrior for the rounds that count.',
           build=[('Mystery', '[[Ancestor]]. Bonus spells: unseen servant, [[Spiritual Weapon]], heroism, spiritual ally, telekinesis, greater '
                              'heroism, ethereal jaunt, vision, astral projection.'),
                  ('Curse', '[[Tongues]]: in combat you speak only one chosen language; more languages at 5th and 10th.'),
                  ('Race', '[[Human]] (a bonus feat, +2 Cha).'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 8, Cha 18 (16 + 2). Increases to Str, then Cha.'),
                  ('Archetype', '[[Warsighted]]: martial flexibility in place of the revelations at 1st, 7th, 11th and 15th.'),
                  ('Weapon', 'A longspear (simple, reach); the ancestral weapon revelation can summon a martial weapon if you want one.'),
                  ('Feats', '[[Toughness]], [[Extra Revelation]], [[Power Attack]], [[Weapon Focus]] (longspear), [[Combat Reflexes]], '
                            '[[Furious Focus]], [[Quicken Spell]], [[Iron Will]], [[Improved Iron Will]], [[Divine Interference]].'),
                  ('Spells known', '[[Divine Favor]], [[Shield of Faith]], [[Bull\'s Strength]], [[Resist Energy]], [[Prayer]], '
                                   '[[Magic Vestment]], [[Divine Power]], [[Freedom of Movement]], [[Righteous Might]], [[Heal]], '
                                   '[[Blade Barrier]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Toughness, Extra Revelation (spirit shield) (human); martial flexibility (feature); Divine Favor, Shield of Faith'),
                   (2, 'mystery: unseen servant'), (3, 'Power Attack; revelation: blood of heroes'),
                   (4, 'Bull\'s Strength; mystery: spiritual weapon'), (5, 'Weapon Focus (longspear); Resist Energy'),
                   (6, 'Prayer; mystery: heroism'), (7, 'Combat Reflexes; martial flexibility, two feats at once (feature); Magic Vestment'),
                   (8, 'Divine Power; mystery: spiritual ally'), (9, 'Furious Focus; Freedom of Movement'),
                   (10, 'Righteous Might; mystery: telekinesis'), (11, 'Extra Revelation (spirit of the warrior); martial flexibility, three feats (feature)'),
                   (12, 'Heal, Blade Barrier; mystery: greater heroism'), (13, 'Quicken Spell'),
                   (14, 'Holy Word; mystery: ethereal jaunt'), (15, 'Iron Will; martial flexibility as an immediate action (feature)'),
                   (16, 'mystery: vision'), (17, 'Improved Iron Will'), (18, 'Miracle; mystery: astral projection'),
                   (19, 'Divine Interference; revelation: sacred council'), (20, 'Final revelation (Cha on Will saves, blindsense 60 ft.)')],
           items=[('+1 longspear, then +2', 'attack and damage'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Headband of Alluring Charisma]]', 'spells and revelation uses'), ('[[Ring of Protection]]', 'AC beside spirit shield'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Martial flexibility still needs each feat\'s prerequisites, and it costs a move action before 7th.',
                 'Few revelations of your own: only three from the class, so spend Extra Revelation with care.',
                 'Spiritual weapon and spiritual ally name Wisdom as written; your Wisdom is 8.'],
           eitr='Power Attack is removed (Risky Strike is free), so you gain a feat; Furious Focus still names it (Ask Your GM). Weapon Focus '
                'covers the whole spears group.',
           ask=[ask['wisdom'], ask['eitr']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Fortune Breaker (Dual-Cursed Oracle)', rating=4, tags=['controller', 'debuffer'],
           pitch='A dual-cursed waves oracle who bends luck. Misfortune makes a foe reroll a saving throw it just made, as an immediate action, '
                 'and fortune lets you reroll your own; you gain two extra revelations, at 5th and 13th. The archetype\'s bonus spells (ill '
                 'omen, oracle\'s burden, bestow curse) stack penalties on one foe, and from 7th punitive transformation turns it into a '
                 'harmless animal Cha times a day. Ice armor keeps you standing.',
           online='1st (misfortune); strong at 5th (fortune) and 7th (punitive transformation).',
           round='Round 1: your best save-or-lose spell on the biggest threat; when it saves, misfortune forces a reroll. Round 2+: punitive '
                 'transformation or [[Hold Person]]; ill omen first on a foe with good saves.',
           build=[('Mystery', '[[Waves]]. Bonus spells: ill omen, oracle\'s burden and bestow curse (from the archetype), then wall of ice, '
                              'geyser, fluid form, vortex, seamantle, tsunami.'),
                  ('Curses', '[[Wasting]], which never grows (–4 on Charisma skills but Intimidate), and [[Deaf]], which does: every '
                             'spell is cast silent, scent at 10th, tremorsense at 15th. Cast inside your own [[Silence]].'),
                  ('Race', '[[Human]] (a bonus feat, +2 Cha).'),
                  ('Scores', 'Str 8, Dex 16, Con 14, Int 10, Wis 12, Cha 18 (16 + 2). Increases to Cha.'),
                  ('Archetype', '[[Dual-Cursed Oracle]]: misfortune and fortune, two more revelations; no mystery class skills.'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Toughness]], [[Persistent Spell]], '
                            '[[Greater Spell Focus]], [[Quicken Spell]], [[Divine Interference]], [[Expanded Arcana]], [[Iron Will]], '
                            '[[Improved Iron Will]], [[Spell Penetration]].'),
                  ('Spells known', '[[Command]], [[Bless]], [[Hold Person]], [[Silence]], [[Prayer]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Blessing of Fervor]], [[Command, Greater|Greater Command]], [[Blade Barrier]], '
                                   '[[Heal]], [[Holy Word]], [[Miracle]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); revelation: misfortune; Command, Bless'),
                   (2, 'mystery: ill omen'), (3, 'Toughness; revelation: ice armor'),
                   (4, 'Hold Person, Silence; mystery: oracle\'s burden'), (5, 'Persistent Spell; revelation: fortune; curse: initiative penalty –2'),
                   (6, 'Prayer; mystery: bestow curse'), (7, 'Greater Spell Focus (enchantment); revelation: punitive transformation; Dispel Magic'),
                   (8, 'Freedom of Movement; mystery: wall of ice'), (9, 'Quicken Spell; Blessing of Fervor'),
                   (10, 'Greater Command; mystery: geyser'), (11, 'Divine Interference; revelation: blizzard'),
                   (12, 'Blade Barrier, Heal; mystery: fluid form'), (13, 'Expanded Arcana; revelation: fluid nature'),
                   (14, 'Holy Word; mystery: vortex'), (15, 'Iron Will; revelation: icy skin'),
                   (16, 'mystery: seamantle'), (17, 'Improved Iron Will'), (18, 'Miracle; mystery: tsunami'),
                   (19, 'Spell Penetration; revelation: water form'), (20, 'Final revelation (free metamagic on cold and water spells)')],
           items=[('[[Headband of Alluring Charisma]]', 'DCs and transformations'), ('[[Ring of Protection]]', 'AC beside ice armor'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC'), ('[[Runestone of Power]]', 'a spell')],
           weak=['Misfortune hits each creature only once a day, and fortune is once a day until 11th.',
                 'Two curses: deafness costs initiative until 10th (Improved Initiative helps), and wasting hurts Diplomacy and Bluff.',
                 'Very hot places weaken ice armor by 2.'],
           eitr='No change for the feats this path takes.', ask=[ask['curse']], classes=R)
