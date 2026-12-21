"""Antipaladin tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Antipaladin: full BAB. Feats at odd levels (a human adds one at 1st); ability increases at 4th, 8th, 12th, 16th and 20th. Smite good 1/day
at 1st, +1 at 4th and every three levels; touch of corruption from 2nd; cruelties at 3rd and every three levels; channel negative energy at
4th; fiendish boon at 5th; aura of despair at 8th. Spells: 1st level from 4th, 2nd from 7th, 3rd from 10th, 4th from 13th (caster level =
level - 3). Every array costs 25 points before racial modifiers. Archetype facts come from each archetype's text in builder-ref.
"""

R = [['Antipaladin', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Thirteen ways to play an antipaladin, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, boon, cruelties, feats, spells and items, then a level table. Use it with the '
        'rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Every path '
        f'needs your GM to allow an evil character (Ask Your GM #{ask["evil"]}). The teal EitR line says what changes if your table uses The '
        'Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Handed Reaver', rating=5, tags=['melee', 'striker', 'default'],
           pitch='The classic antipaladin: full plate, a greatsword and smite good. Against a good foe you add Charisma to hit and your level to '
                 'damage on every swing; against anyone else, Power Attack, a vicious or unholy boon weapon and staggering cruelties do the work.',
           online='1st (Power Attack and smite); strong at 5th (fiendish weapon), 6th (staggered cruelty) and 8th (aura of despair).',
           round='Before the fight: [[Bull\'s Strength]] from 7th, and call the fiendish weapon. Round 1: smite good if the foe is good, or a swift '
                 '[[Litany of Sloth]]; then charge or full attack. Round 2+: full attack. Save touch of corruption for a foe that must stop acting.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15. Increases to Str.'),
                  ('Boon', 'Weapon: [[Vicious]] at 5th, [[Unholy]] against good foes, [[Speed]] from 11th.'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned, then shaken and frightened.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Extra Lay On Hands]], [[Iron Will]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Dazing Assault]], [[Blinding Critical]].'),
                  ('Spells', '[[Litany of Sloth]], [[Bull\'s Strength]], [[Litany of Admonition]], [[Litany of Vengeance]], [[Unholy Sword]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (2, 'Touch of corruption; unholy resilience'), (3, 'Weapon Focus (greatsword); cruelty: sickened'),
                   (4, 'Channel negative energy; Litany of Sloth'), (5, 'Extra Lay On Hands; fiendish weapon'), (6, 'Cruelty: staggered'),
                   (7, 'Iron Will; Bull\'s Strength'), (8, 'Aura of despair'), (9, 'Improved Critical (greatsword); cruelty: nauseated'),
                   (11, 'Critical Focus; aura of vengeance'), (12, 'Cruelty: stunned'), (13, 'Staggering Critical'), (14, 'Litany of Vengeance (needs Cha 18, e.g. a +4 headband)'),
                   (15, 'Dazing Assault'), (17, 'Blinding Critical; Unholy Sword'), (19, 'Improved Iron Will'), (20, 'Tip of the Spear')],
           items=[('+1 greatsword, then more enhancement', 'the boon adds vicious or unholy'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'smite, saves and cruelty DCs'), ('[[Dastard]] full plate', 'AC against your smite target'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['No healing of your own; carry potions and stay near the party\'s healer.', 'Smite does nothing against neutral or evil foes.',
                 'A lower AC than a shield fighter.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus and Dazing Assault still name it, so agree that they work with '
                'Risky Strike. Weapon Focus and Improved Critical cover a whole weapon group.',
           ask=[ask['eitr']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Terror Knight', rating=5, tags=['melee', 'fear', 'debuffer'],
           pitch='Fear is your weapon. Aura of cowardice gives foes near you –4 against fear and strips immunity to it; Dazzling Display shakes '
                 'every foe in 30 ft., Hurtful turns a demoralize into a free attack, and Shatter Defenses makes frightened foes flat-footed.',
           online='3rd (aura of cowardice and Dazzling Display); strong at 7th (Shatter Defenses) and 9th (Cornugon Smash and frightened).',
           round='Round 1: Dazzling Display (a full-round action) when several foes are near, or demoralize and use Hurtful\'s swift attack. '
                 'Round 2+: full attack shaken foes, which are flat-footed to you with Shatter Defenses. From 9th, every Power Attack hit is '
                 'a free demoralize.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 17 (15 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 17. Increases to Cha and Str. Max ranks in Intimidate.'),
                  ('Archetype', 'None. The [[Fearmonger]] heals you when foes fail fear saves but loses touch of corruption; Ask Your GM '
                                'how its cruelties land.'),
                  ('Boon', 'Weapon.'),
                  ('Cruelties', 'Shaken, staggered, frightened, stunned.'),
                  ('Feats', 'The fear column of the feat plans: [[Power Attack]], [[Weapon Focus]], [[Dazzling Display]], [[Hurtful]], '
                            '[[Shatter Defenses]], [[Cornugon Smash]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Doom]], [[Mortal Terror]], [[Litany of Admonition]], [[Fear]], [[Cruel Jaunt]].')],
           levels=[(1, 'Power Attack, Weapon Focus (greatsword) (human)'), (3, 'Dazzling Display; aura of cowardice; cruelty: shaken'),
                   (4, 'Doom'), (5, 'Hurtful'), (6, 'Cruelty: staggered'), (7, 'Shatter Defenses; Mortal Terror'),
                   (9, 'Cornugon Smash; cruelty: frightened'), (11, 'Improved Critical (greatsword)'), (12, 'Cruelty: stunned'),
                   (13, 'Critical Focus; Fear'), (15, 'Staggering Critical'), (17, 'Iron Will'), (19, 'Improved Iron Will')],
           items=[('[[Headband of Alluring Charisma]]', 'Intimidate, saves and DCs'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('+1 greatsword', 'the boon adds the rest'), ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Mindless foes ignore Intimidate; aura of cowardice still works on their fear saves.', 'Dazzling Display costs a full round.'],
           eitr='Power Attack is removed (Risky Strike is free); Hurtful and Cornugon Smash name it, so agree that they work with Risky Strike.',
           ask=[ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Channel Smiter', rating=4, tags=['melee', 'striker', 'channel'],
           pitch='Channel negative energy harms the living, and Channel Smite pours it into a weapon hit as a swift action. Lingering Smite '
                 'makes it hurt again the next round. A good use of the touch pool when cruelties won\'t land.',
           online='4th (channel); strong at 5th (Channel Smite and Lingering Smite at 7th).',
           round='Round 1: smite good or a litany, then attack; declare Channel Smite (a swift action, two touch uses) before a hit you need. '
                 'Round 2+: full attack. Selective Channeling lets you channel in a crowd without hurting allies.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16. Increases to Str and Cha.'),
                  ('Boon', 'Weapon.'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned.'),
                  ('Feats', 'The channel column of the feat plans: [[Power Attack]], [[Furious Focus]], [[Extra Lay On Hands]], '
                            '[[Channel Smite]], [[Lingering Smite]], [[Selective Channeling]], [[Dazing Assault]].'),
                  ('Spells', '[[Litany of Weakness]], [[Eagle\'s Splendor]], [[Black Sword of War]], [[Litany of Vengeance]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (3, 'Extra Lay On Hands'), (4, 'Channel negative energy (2d6)'),
                   (5, 'Channel Smite'), (7, 'Lingering Smite; Eagle\'s Splendor'), (9, 'Selective Channeling'), (11, 'Extra Lay On Hands'),
                   (13, 'Iron Will; Litany of Vengeance'), (15, 'Dazing Assault'), (17, 'Weapon Focus (greatsword)'), (19, 'Improved Iron Will')],
           items=[('[[Headband of Alluring Charisma]]', 'more touches, so more channels'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Choker of the Rough Beast]]', 'bigger touch dice (Hidden World-Eater only)'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Each Channel Smite costs two touches, so the pool runs dry in long days.', 'Channel damage allows a save for half (official).'],
           eitr='Power Attack is removed (Risky Strike is free). Channel feats are unchanged.',
           ask=[ask['eitr']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Dread Vanguard', rating=5, tags=['melee', 'support', 'no spells'],
           pitch='The [[Dread Vanguard]] gives up spells for beacon of evil: a 30-ft. aura that gives you and your allies a morale bonus on '
                 'attack, damage and AC, fast healing from 8th, and evil-aligned weapons from 16th. The rare antipaladin who makes a whole '
                 'party better, and heals it.',
           online='4th (beacon of evil); strong at 8th (fast healing 3 and ranged touches) and 12th (+2, and one other aura widened to 30 ft.).',
           round='Round 1: beacon of evil (a standard action, one touch use, lasts a minute). Round 2+: full attack; from 8th, touch of corruption '
                 'reaches any foe in the aura with a ranged touch.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16. Increases to Str and Cha.'),
                  ('Archetype', '[[Dread Vanguard]]: no spells or spell trigger items.'),
                  ('Boon', 'Weapon.'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Extra Lay On Hands]], [[Weapon Focus]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Iron Will]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (3, 'Extra Lay On Hands'), (4, 'Beacon of evil'), (5, 'Weapon Focus (greatsword)'),
                   (7, 'Extra Lay On Hands'), (8, 'Fast healing 3 in the aura'), (9, 'Improved Critical (greatsword)'), (11, 'Critical Focus'),
                   (12, 'Beacon +2; widen aura of despair to 30 ft.'), (13, 'Staggering Critical'), (14, 'Dark emissary'), (15, 'Iron Will'), (16, 'Fast healing 5'),
                   (17, 'Improved Iron Will'), (19, 'Blinding Critical')],
           items=[('[[Headband of Alluring Charisma]]', 'more touch uses for the aura'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Dastard]] armor', 'AC against your smite target')],
           weak=['No spells, so no litanies or Unholy Sword.', 'The aura costs a touch use each fight.'],
           eitr='Power Attack is removed (Risky Strike is free).',
           ask=[ask['eitr']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Knight of the Sepulcher', rating=4, tags=['defender', 'tank'],
           pitch='Sword and shield, and a body that is slowly becoming undead: fortification against critical hits from 5th, immunity to poison '
                 'at 8th and energy drain at 10th, and a long list of immunities at 15th. You become undead at 20th. A tank that shrugs off '
                 'what kills other warriors.',
           online='5th (touch of the crypt); strong at 10th (50% fortification) and 15th (crypt lord).',
           round='Round 1: smite good or a litany, then attack from behind the shield. Touch of corruption with a cruelty on the foe that '
                 'threatens your allies most.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
                  ('Archetype', '[[Knight of the Sepulcher]]: no fiendish boon, fewer auras; healed by negative energy.'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned (the 15th-level cruelty is replaced).'),
                  ('Feats', '[[Power Attack]], [[Shield Focus]], [[Toughness]], [[Combat Reflexes]], [[Weapon Focus]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Iron Will]].'),
                  ('Spells', '[[Litany of Defense]], [[Vestment of the Champion]], [[Defile Armor]], [[Litany of Vengeance]].')],
           levels=[(1, 'Power Attack, Shield Focus (human)'), (3, 'Toughness'), (5, 'Combat Reflexes; touch of the crypt'),
                   (7, 'Weapon Focus (longsword); Litany of Defense'), (8, 'Immune to poison'), (9, 'Improved Critical (longsword)'),
                   (10, 'Immune to energy drain; 50% fortification'), (11, 'Critical Focus'), (13, 'Staggering Critical'), (15, 'Iron Will; crypt lord'),
                   (17, 'Improved Iron Will; DR 5/bludgeoning and good'), (19, 'Extra Lay On Hands'), (20, 'Undying champion')],
           items=[('+1 longsword, then more', 'no boon, so buy the weapon'), ('+1 heavy shield', 'AC'), ('[[Headband of Alluring Charisma]]', 'saves'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Physical Might]]', 'Str and Con')],
           weak=['Positive energy hurts you from 5th: cure spells and channels harm you. Agree how you heal (Ask Your GM).',
                 'No fiendish boon: you pay for every weapon bonus.'],
           eitr='Power Attack is removed (Risky Strike is free). Shield Focus also guards against ranged weapons.',
           ask=[ask['eitr'], ask['self_heal']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Iron Tyrant', rating=3, tags=['defender', 'tank', 'unarmed'],
           pitch='Blackened full plate, a spiked gauntlet and a heavy shield. The [[Iron Tyrant]] hits with gauntlet damage that grows like a '
                 'warpriest\'s sacred weapon, gets an armor or shield combat feat every three levels, and bonds their armor instead of a weapon.',
           online='2nd (iron fist); strong at 5th (the armor bond) and 9th (three bonus shield feats).',
           round='Round 1: smite good or a litany, then attack with the gauntlet and bash with the shield. Your armor bond adds fortification or '
                 'spell resistance as the fight needs.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 15, Int 8, Wis 10, Cha 15. Dex 13 for Missile Shield.'),
                  ('Archetype', '[[Iron Tyrant]]: no touch of corruption, cruelties or channel.'),
                  ('Boon', 'Armor: [[Dastard]], [[Fortification]], invulnerability, spell resistance or [[Unrighteous]] (+4).'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Weapon Focus]], [[Toughness]], [[Improved Critical]], [[Critical Focus]]; '
                            'bonus: [[Shield Focus]], [[Improved Shield Bash]], [[Fortified Armor Training]], [[Saving Shield]], '
                            '[[Missile Shield]], [[Shield Wall]].'),
                  ('Spells', '[[Litany of Defense]], [[Vestment of the Champion]], [[Defile Armor]], [[Resounding Blow]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human)'), (2, 'Improved Unarmed Strike (archetype)'),
                   (3, 'Weapon Focus (spiked gauntlet); bonus feat: Shield Focus'), (4, 'Unstoppable'), (5, 'Toughness; armor bond'),
                   (6, 'Bonus feat: Improved Shield Bash'), (7, 'Iron Will; Litany of Defense'), (9, 'Improved Critical (spiked gauntlet); bonus feat: Fortified Armor Training'),
                   (11, 'Critical Focus'), (12, 'Bonus feat: Saving Shield'), (13, 'Staggering Critical'), (15, 'Improved Iron Will; bonus feat: Missile Shield'),
                   (17, 'Dazing Assault'), (18, 'Bonus feat: Shield Wall'), (19, 'Blinding Critical')],
           items=[('+1 spiked gauntlet', 'damage on top of iron fist'), ('+1 heavy shield', 'AC'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Alluring Charisma]]', 'saves and smite')],
           weak=['No touch of corruption or cruelties: you lose the class\'s debuffs.', 'Gauntlet damage tops out below a greatsword\'s with Power Attack.'],
           eitr='Power Attack is removed (Risky Strike is free). Shield Focus also guards against ranged weapons, and Iron Guard (Shield Focus, BAB '
                '+6) gives evasion in heavy armor with a heavy shield. Improved Unarmed Strike merges into Unarmed Combatant: agree what the '
                'archetype grants.',
           ask=[ask['eitr']], classes=R, granted=['Improved Unarmed Strike'])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Seal-Breaker Rider', rating=3, tags=['melee', 'mount', 'undead'],
           pitch='A [[Seal-Breaker]] raises a corpse as an undead mount at full level, then charges with a lance. Mindless undead leave you alone, '
                 'undead allies near you save better, and from 11th a foe slain near you rises as a mohrg to fight for you.',
           online='5th (corpse mount and Spirited Charge); strong at 11th (aura of rebirth).',
           round='Round 1: smite good if you can, then charge on your mount with the lance. Ride-By Attack lets you ride out of reach. Round 2+: '
                 'charge again; when a foe drops near you, spend two smites to raise it as a mohrg.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
                  ('Archetype', '[[Seal-Breaker]]: serves the Hidden Tyrant King.'),
                  ('Boon', 'Corpse mount: a Large corpse raised as an undead quadruped (heavy horse statistics), at your level as a druid\'s companion.'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Command Undead]].'),
                  ('Spells', '[[Desecrate]], [[Animate Dead]], [[Litany of Admonition]], [[Litany of Vengeance]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); Ride 1 rank'), (3, 'Ride-By Attack'), (5, 'Spirited Charge; corpse mount'),
                   (7, 'Weapon Focus (lance); Desecrate'), (9, 'Improved Critical (lance)'), (10, 'Animate Dead'),
                   (11, 'Critical Focus; aura of rebirth'), (13, 'Command Undead'), (15, 'Staggering Critical'), (17, 'Iron Will'),
                   (19, 'Improved Iron Will')],
           items=[('+1 lance', 'charges'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Headband of Alluring Charisma]]', 'saves and smite')],
           weak=['You need a Large corpse to raise the mount.', 'A MathFinder World faith with a narrow code.'],
           eitr='Power Attack is removed (Risky Strike is free). Mounted feats are unchanged.',
           ask=[ask['eitr'], ask['regional']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Insinuator', rating=4, tags=['melee', 'striker', 'any evil'],
           pitch='An evil champion who isn\'t chaotic. The [[Insinuator]] invokes an outsider each day, smites anyone not of its alignment, '
                 'heals themself with selfish healing, and trades spells for a bonus combat feat every three levels from 4th.',
           online='1st (smite impudence); strong at 4th (bonus feats) and 10th (Great Cleave).',
           round='Round 1: smite impudence (gaining temporary hit points), then attack. Round 2+: full attack, or Cleave through crowds. '
                 'Selfish healing as needed.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15. Increases to Str.'),
                  ('Archetype', '[[Insinuator]]: any evil; no spells, cruelties or touch of corruption.'),
                  ('Boon', 'Ambitious bond: a weapon whose first property matches the outsider you invoke.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Extra Lay On Hands]], [[Improved Critical]], '
                            '[[Critical Focus]]; bonus: [[Improved Initiative]], [[Cleave]], [[Great Cleave]], [[Vital Strike]], '
                            '[[Improved Vital Strike]], [[Greater Vital Strike]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (2, 'Selfish healing'), (3, 'Weapon Focus (greatsword); greed'),
                   (4, 'Bonus feat: Improved Initiative'), (5, 'Extra Lay On Hands; ambitious bond'), (7, 'Iron Will; bonus feat: Cleave'),
                   (9, 'Improved Critical (greatsword)'), (10, 'Bonus feat: Great Cleave'), (11, 'Critical Focus'),
                   (13, 'Staggering Critical; bonus feat: Vital Strike'), (15, 'Dazing Assault'), (16, 'Bonus feat: Improved Vital Strike'),
                   (17, 'Blinding Critical'), (19, 'Improved Iron Will; bonus feat: Greater Vital Strike')],
           items=[('+1 greatsword', 'the bond adds the rest'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Alluring Charisma]]', 'saves'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Smite impudence adds only half your level to damage.', 'Each outsider brings its own code to follow that day.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus, Great Cleave and Dazing Assault name it. Cleave needs only Str 13 '
                'and BAB +1.',
           ask=[ask['eitr'], ask['code']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Fiend-Caller', rating=3, tags=['melee', 'summoner'],
           pitch='Take the fiendish servant: a permanent summoned chaotic evil creature or fiendish animal that grows from summon monster III to '
                 'IX. Add summon monster spells and you bring a small warband of fiends to every fight.',
           online='5th (the servant); strong at 11th (advanced servant) and 17th (summon monster IX).',
           round='Before the fight: the servant is already with you. Round 1: smite good, servant attacks or flanks. Round 2+: full attack beside '
                 'it; cast a summon monster spell when you need more bodies.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
                  ('Boon', 'Servant: a chaotic evil creature or fiendish animal (Ask Your GM).'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned.'),
                  ('Feats', '[[Power Attack]], [[Improved Initiative]], [[Spell Focus]], [[Augment Summoning]], [[Weapon Focus]], '
                            '[[Improved Critical]], [[Critical Focus]].'),
                  ('Spells', '[[Summon Monster 1 (Summon Monster I)|Summon Monster I]], [[Summon Monster 2 (Summon Monster II)|Summon Monster II]], '
                             '[[Summon Monster 3 (Summon Monster III)|Summon Monster III]], [[Summon Monster 4 (Summon Monster IV)|Summon Monster IV]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (3, 'Spell Focus (conjuration)'), (5, 'Augment Summoning; fiendish servant'),
                   (7, 'Weapon Focus (greatsword)'), (9, 'Improved Critical (greatsword)'), (11, 'Critical Focus; advanced servant'),
                   (13, 'Staggering Critical'), (15, 'Iron Will; servant spell resistance'), (17, 'Improved Iron Will; summon monster IX servant'),
                   (19, 'Toughness')],
           items=[('[[Headband of Alluring Charisma]]', 'saves'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'),
                  ('+1 greatsword, then more', 'no weapon boon')],
           weak=['No weapon boon: you pay for your weapon.', 'Which creatures you may pick is a GM call.'],
           eitr='Power Attack is removed (Risky Strike is free). Augment Summoning is unchanged.',
           ask=[ask['eitr'], ask['servant']], classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Blighted Myrmidon', rating=3, tags=['melee', 'wilderness'],
           pitch='For a wilderness campaign. The [[Blighted Myrmidon]] smites any animal, plant or vermin whatever its alignment, with the big '
                 'first-hit bonus against elementals, fey and druids, rangers, hunters and shifters. Aura of decay at 11th hurts every living '
                 'foe near you.',
           online='1st (smite nature); strong at 11th (aura of decay).',
           round='Round 1: smite nature on the beast, plant or nature caster in front of you, then attack. From 11th, spend two smites for aura of '
                 'decay against a crowd.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15.'),
                  ('Archetype', '[[Blighted Myrmidon]]: smite nature instead of smite good; no 15th-level cruelty.'),
                  ('Boon', 'Weapon, or a summon nature\'s ally servant.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Extra Lay On Hands]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Dazing Assault]], [[Blinding Critical]].'),
                  ('Spells', '[[Litany of Sloth]], [[Bull\'s Strength]], [[Litany of Admonition]], [[Litany of Vengeance]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (3, 'Weapon Focus (greatsword); cruelty: sickened'), (5, 'Extra Lay On Hands; fiendish weapon'),
                   (6, 'Cruelty: staggered'), (7, 'Iron Will; Bull\'s Strength'), (9, 'Improved Critical (greatsword); cruelty: nauseated'),
                   (10, 'Feed on decay'), (11, 'Critical Focus; aura of decay'), (13, 'Staggering Critical'), (15, 'Dazing Assault; enervating touch'),
                   (17, 'Blinding Critical'), (19, 'Improved Iron Will')],
           items=[('+1 greatsword', 'the boon adds the rest'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Headband of Alluring Charisma]]', 'saves and smite')],
           weak=['Smite nature is useless in a city or a dungeon of humanoids.', 'Loses aura of vengeance.'],
           eitr='Power Attack is removed (Risky Strike is free).',
           ask=[ask['eitr']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Reaping Hand', rating=4, tags=['melee', 'reach', 'control'],
           pitch='A glaive and Combat Reflexes: you threaten every square 10 ft. away, so foes that close on you or on the party\'s casters '
                 'provoke as they come. Step Up and Following Step keep a foe from slipping out of reach, Lunge strikes 15 ft. away, and '
                 'Stand Still stops a charger in its tracks. Smite good and the fiendish weapon make each of those free attacks hurt.',
           online='1st (Power Attack and Combat Reflexes); strong at 5th (fiendish weapon), 11th (Lunge) and 13th (Stand Still).',
           round='Before the fight: [[Bull\'s Strength]] from 7th and call the fiendish weapon. Round 1: smite good if the foe is good, step to '
                 'stand between the foes and your casters, then attack at reach. Round 2+: full attack from 10 ft.; every foe that walks up to you '
                 'or past you provokes.',
           build=[('Race', '[[Human]] (a bonus feat) or [[Half-Orc]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 14, Int 8, Wis 12, Cha 15. Increases to Str. Dex 13 for Following Step.'),
                  ('Weapon', 'A glaive (reach, two-handed).'),
                  ('Boon', 'Weapon: [[Vicious]] at 5th, [[Unholy]] against good foes.'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned, then shaken and frightened.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Weapon Focus]], [[Step Up]], [[Following Step]], '
                            '[[Lunge]], [[Stand Still]], [[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Litany of Sloth]], [[Bull\'s Strength]], [[Litany of Entanglement]], [[Litany of Admonition]], '
                             '[[Litany of Vengeance]], [[Unholy Sword]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human)'), (2, 'Touch of corruption; unholy resilience'),
                   (3, 'Furious Focus; aura of cowardice; cruelty: sickened'), (4, 'Channel negative energy; Litany of Sloth'),
                   (5, 'Weapon Focus (glaive); fiendish weapon'), (6, 'Cruelty: staggered'), (7, 'Step Up; Bull\'s Strength'),
                   (8, 'Aura of despair; Litany of Entanglement'), (9, 'Following Step; cruelty: nauseated'), (10, 'Litany of Admonition'),
                   (11, 'Lunge; aura of vengeance'), (12, 'Cruelty: stunned'), (13, 'Stand Still; Litany of Vengeance'), (14, 'Aura of sin'),
                   (15, 'Improved Critical (glaive); cruelty: shaken'), (16, 'Smite good 6/day; Unholy Sword'), (17, 'Critical Focus; aura of depravity'),
                   (18, 'Cruelty: frightened'), (19, 'Staggering Critical'), (20, 'Tip of the Spear')],
           items=[('+1 glaive, then more enhancement', 'the boon adds vicious or unholy'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'smite, saves and cruelty DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC, which suffers when you Lunge')],
           weak=['Dex 13 gives only one extra attack of opportunity a round until a belt or increase raises it.',
                 'A foe adjacent to you is out of the glaive\'s reach: carry a backup weapon, or step back first.',
                 'Lunge costs –2 AC until your next turn.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus names it, so agree that it works with Risky Strike. Weapon Focus and '
                'Improved Critical cover a whole weapon group.',
           ask=[ask['eitr']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Smiling Tyrant (Tyrant)', rating=3, tags=['melee', 'face', 'lawful evil'],
           pitch='The [[Tyrant]] is lawful evil and may work beside good allies, so long as it secretly serves its own ends. It trades Ride for '
                 'Diplomacy as a class skill: with a high Charisma and Persuasive you are the party\'s face, and in a fight a longsword, a heavy '
                 'shield, smite good and cruelties make you a solid front-liner. A fiendish servant must be a fiendish animal or a lawful evil '
                 'creature.',
           online='1st (Diplomacy and Intimidate at full ranks); strong at 5th (fiendish weapon) and 8th (aura of despair).',
           round='Out of combat: Diplomacy to gather information and to make deals, Intimidate when they fail. Round 1: smite good or '
                 '[[Litany of Eloquence]], then attack from behind the shield. Round 2+: full attack; touch of corruption with a cruelty on the '
                 'foe that matters most.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 17 (15 + 2), Dex 13, Con 14, Int 10, Wis 10, Cha 16. Increases to Cha and Str. Max ranks in Diplomacy and '
                             'Intimidate.'),
                  ('Archetype', '[[Tyrant]]: lawful evil, a tyrant\'s code, Diplomacy in place of Ride.'),
                  ('Weapon', 'A longsword and a heavy shield.'),
                  ('Boon', 'Weapon (the official FAQ: axiomatic in place of anarchic).'),
                  ('Cruelties', 'Shaken, staggered, frightened, stunned.'),
                  ('Feats', '[[Power Attack]], [[Persuasive]], [[Shield Focus]], [[Weapon Focus]], [[Iron Will]], [[Skill Focus]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]], [[Improved Iron Will]], [[Extra Lay On Hands]] (two more touches of corruption).'),
                  ('Spells', '[[Command]], [[Litany of Eloquence]], [[Litany of Escape]], [[Litany of Madness]].')],
           levels=[(1, 'Power Attack, Persuasive (human)'), (2, 'Touch of corruption; unholy resilience'),
                   (3, 'Shield Focus; aura of cowardice; cruelty: shaken'), (4, 'Channel negative energy; Command'),
                   (5, 'Weapon Focus (longsword); fiendish weapon'), (6, 'Cruelty: staggered'), (7, 'Iron Will; Litany of Eloquence'),
                   (8, 'Aura of despair'), (9, 'Skill Focus (Diplomacy); cruelty: frightened'), (10, 'Litany of Escape'),
                   (11, 'Improved Critical (longsword); aura of vengeance'), (12, 'Cruelty: stunned'), (13, 'Critical Focus; Litany of Madness'),
                   (14, 'Aura of sin'), (15, 'Staggering Critical; cruelty: sickened'), (16, 'Smite good 6/day'),
                   (17, 'Improved Iron Will; aura of depravity'), (18, 'Cruelty: nauseated'), (19, 'Extra Lay On Hands'), (20, 'Unholy champion')],
           items=[('[[Headband of Alluring Charisma]]', 'Diplomacy, smite, saves and DCs'), ('+1 longsword', 'the boon adds the rest'),
                  ('+1 heavy shield', 'AC'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['The code is strict in its own way: an altruistic good act costs your powers. Agree with your GM what counts.',
                 'A shield and Charisma feats mean less damage than the two-handed reaver.'],
           eitr='Power Attack is removed (Risky Strike is free). Shield Focus also gives +4 AC against ranged weapons. Weapon Focus and Improved '
                'Critical cover a whole weapon group.',
           ask=[ask['code'], ask['eitr']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Black Arrow', rating=3, tags=['archer', 'striker'],
           pitch='A composite longbow and smite good. Smite works on every arrow you loose at its target, and the fiendish weapon boon goes on '
                 'the bow, so a good foe takes your Charisma to hit and your level to damage on each of three or four arrows a round. Litanies '
                 'are swift actions, so they fit around a full attack. Close in only to land touch of corruption and its cruelty.',
           online='3rd (Rapid Shot); strong at 5th (fiendish weapon), 7th (Manyshot) and 9th (Clustered Shots).',
           round='Round 1: smite good on the good foe, or a swift [[Litany of Weakness]], then a full attack with Rapid Shot. Round 2+: full '
                 'attacks; from 9th, Clustered Shots totals the damage against damage reduction.',
           build=[('Race', '[[Human]] (a bonus feat).'),
                  ('Scores', 'Str 14, Dex 18 (16 + 2), Con 14, Int 8, Wis 10, Cha 15. Increases to Dex (19 at 4th for Improved Precise Shot).'),
                  ('Weapon', 'A composite longbow at your Strength; a longsword for foes in your face.'),
                  ('Boon', 'Weapon, on the bow: [[Unholy]], [[Flaming]] or [[Flaming Burst]], and [[Speed]] from 11th ([[Vicious]] is melee only).'),
                  ('Cruelties', 'Sickened, staggered, nauseated, stunned.'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Manyshot]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Improved Precise Shot]], [[Critical Focus]], [[Iron Will]].'),
                  ('Spells', '[[Litany of Weakness]], [[Litany of Defense]], [[Litany of Sight]], [[Litany of Vengeance]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human)'), (2, 'Touch of corruption; unholy resilience'),
                   (3, 'Rapid Shot; aura of cowardice; cruelty: sickened'), (4, 'Channel negative energy; Litany of Weakness'),
                   (5, 'Deadly Aim; fiendish weapon'), (6, 'Cruelty: staggered'), (7, 'Manyshot; Litany of Defense'),
                   (8, 'Aura of despair'), (9, 'Clustered Shots; cruelty: nauseated'), (10, 'Litany of Sight'),
                   (11, 'Weapon Focus (longbow); aura of vengeance'), (12, 'Cruelty: stunned'), (13, 'Improved Precise Shot; Litany of Vengeance'),
                   (14, 'Aura of sin'), (15, 'Improved Critical (longbow); cruelty: shaken'), (16, 'Smite good 6/day'),
                   (17, 'Critical Focus; aura of depravity'), (18, 'Cruelty: frightened'), (19, 'Iron Will'), (20, 'Unholy champion')],
           items=[('+1 composite longbow, then more', 'the boon adds unholy, flaming or speed'), ('[[Belt of Incredible Dexterity]]', 'attack'),
                  ('[[Headband of Alluring Charisma]]', 'smite, saves and DCs'), ('Mithral chain shirt or breastplate', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Touch of corruption and its cruelties need you to touch the foe: you give up your best debuff from range.',
                 'Auras reach only 10 ft., so at range they help less.', 'Few feats to spare: you feel the lack of a fighter\'s bonus feats.'],
           eitr='Deadly Aim is removed (Risky Strike covers ranged attacks), and Point-Blank Shot needs Precise Shot: take Precise Shot at 1st, '
                'then Point-Blank Shot, and use the freed feat on Weapon Focus at 5th.',
           ask=[ask['eitr']], classes=R)
