"""Paladin tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Paladin: full BAB. Feats at odd levels (a human adds one at 1st); ability increases at 4th, 8th, 12th, 16th and 20th. Smite evil 1/day at 1st,
+1 at 4th and every three levels; lay on hands from 2nd; mercies at 3rd and every three levels; channel positive energy at 4th; divine bond at
5th. Spells: 1st level from 4th, 2nd from 7th, 3rd from 10th, 4th from 13th (caster level = paladin level - 3). Every array costs 25 points
before racial modifiers. Archetype facts come from each archetype's text in builder-ref (text/archetypes.json); /tmp/pal holds the dumps.
"""

R = [['Paladin', 20]]


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Twelve ways to play a paladin, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, oath or archetype, divine bond, feats, spells and items, then a level table. Use it with the '
        'rated chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Every path '
        'keeps the paladin code; your deity and its favored weapon are for you and your GM (see Ask Your GM). The teal EitR line says what changes '
        'if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Sword-and-Board Crusader', rating=5, tags=['melee', 'defender', 'default'],
           pitch='The classic paladin: longsword, heavy shield, full plate and a holy aura. Divine grace puts Charisma on every save, smite evil '
                 'ends evil bosses, and lay on hands keeps you standing. Bodyguard and In Harm\'s Way let you protect the party, not just yourself.',
           online='1st (smite evil); strong at 5th (divine bond) and 11th (aura of justice shares smite with the party).',
           round='Before the fight: [[Bless Weapon]] or [[Divine Favor]] from 4th. Round 1: smite evil on the most dangerous evil foe (a swift '
                 'action), then attack or close in. Round 2+: full attack; a swift lay on hands on yourself when you drop below half. Spend '
                 'attacks of opportunity on Bodyguard when an ally next to you is hit.',
           build=[('Race', '[[Human]] (a bonus feat and a flexible +2), or an [[Aasimar]] if your GM allows it.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16. Increases to Str, then Cha.'),
                  ('Oath', 'None needed. An [[Oath against Undeath|oath against undeath]] fits a crusade against the dead.'),
                  ('Divine bond', 'Weapon: add [[Holy]] or [[Defending]] as the fight needs.'),
                  ('Feats', '[[Power Attack]], [[Shield Focus]], [[Extra Lay On Hands]], [[Combat Reflexes]], [[Bodyguard]], [[In Harm\'s Way]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Bless Weapon]], [[Divine Favor]], [[Litany of Righteousness]], [[Paladin\'s Sacrifice]], [[Fire of Judgment]], '
                             '[[Holy Sword]].')],
           levels=[(1, 'Power Attack, Shield Focus (human)'), (2, 'Lay on hands; divine grace'), (3, 'Extra Lay On Hands; first mercy'),
                   (4, 'Channel positive energy; Bless Weapon'), (5, 'Combat Reflexes; divine bond'), (7, 'Bodyguard; Litany of Righteousness'),
                   (9, 'Improved Critical (longsword)'), (11, 'In Harm\'s Way; aura of justice'), (13, 'Critical Focus; Holy Sword'),
                   (15, 'Staggering Critical'), (17, 'Iron Will'), (19, 'Improved Iron Will'), (20, 'Holy champion, or a capstone')],
           items=[('+1 longsword, then [[Holy]]', 'damage against evil'), ('[[Headband of Alluring Charisma]]', 'saves, smite and healing'),
                  ('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'saves on top of divine grace'),
                  ('[[Silver Smite Bracelet]]', 'more smites'), ('[[Ring of Protection]]', 'AC')],
           weak=['Little damage against foes that are not evil.', 'Slow in full plate; a mount or [[Boots of Speed]] helps.',
                 'The code limits some tactics. Talk it over with your GM before play.'],
           eitr='Power Attack is removed (Risky Strike is free), so take Shield Focus and Bodyguard sooner. Shield Focus also guards against ranged '
                'weapons, and Iron Guard (Shield Focus, BAB +6) gives evasion with a heavy shield.',
           ask=[ask['eitr'], ask['code']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Two-Handed Smiter', rating=5, tags=['melee', 'striker'],
           pitch='A greatsword, Power Attack and smite evil. A smite adds your Charisma to hit and your level to damage on every attack, so a '
                 'two-handed paladin deals some of the most damage in the game against evil foes. You give up a shield for that damage.',
           online='1st (Power Attack and smite); strong at 4th (a second smite, and channel wrath with the oath) and 11th (powerful justice).',
           round='Round 1: smite evil, then charge or step and attack. Round 2+: full attack with Power Attack. Swift actions go to smite, lay on '
                 'hands or a litany, one a round, so plan which you need.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15. Increases to Str.'),
                  ('Oath', '[[Oath of Vengeance|oath of vengeance]] for more smites; it gives up channel positive energy and aura of justice.'),
                  ('Divine bond', 'Weapon: [[Holy]] first, then [[Speed]] (both on the bond list).'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Extra Lay On Hands]], [[Iron Will]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]], [[Dazing Assault]], [[Blinding Critical]].'),
                  ('Spells', '[[Divine Favor]], [[Bless Weapon]], [[Weapon of Awe]], [[Litany of Righteousness]], [[Fire of Judgment]], '
                             '[[Holy Sword]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (3, 'Weapon Focus (greatsword)'), (4, 'Second smite; Divine Favor; channel wrath (oath)'),
                   (5, 'Extra Lay On Hands; divine bond'), (7, 'Iron Will; Weapon of Awe'), (9, 'Improved Critical (greatsword)'),
                   (11, 'Critical Focus; powerful justice (oath)'), (13, 'Staggering Critical'), (15, 'Dazing Assault'), (17, 'Blinding Critical'),
                   (19, 'Improved Iron Will')],
           items=[('+1 greatsword, then [[Holy]]', 'damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Headband of Alluring Charisma]]', 'smite and saves'), ('[[Mithral]] full plate', 'less armor check penalty'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['A lower AC than a shield paladin; lean on lay on hands.', 'Smites run out in long days. Save them for evil foes that matter.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus and Dazing Assault still name it, so agree that they work with Risky '
                'Strike. Weapon Focus and Improved Critical cover a whole weapon group.',
           ask=[ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Mounted Knight', rating=4, tags=['melee', 'mount', 'charger'],
           pitch='A [[Shining Knight]] on a horse with a lance. Spirited Charge triples lance damage on a mounted charge, smite adds your level on '
                 'top, and the shining knight shares your divine grace with your mount. Best in open country and big dungeons.',
           online='3rd (Ride-By Attack and skilled rider); strong at 5th (the bonded mount and Spirited Charge) and 11th (knight\'s charge).',
           round='Round 1: smite evil, then charge on your mount with the lance. Ride-By Attack lets you ride past and out of reach. Round 2+: '
                 'charge again, or fight from the saddle with a longsword when there is no room to charge.',
           build=[('Race', '[[Human]]. A Small paladin can ride a [[Pony]] or [[Wolfdog]] indoors.'),
                  ('Scores', 'Str 18 (16 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
                  ('Archetype', '[[Shining Knight]]: no Ride penalty from armor, and the mount adds your Charisma to its saves.'),
                  ('Divine bond', 'A mount (the shining knight must take one): a [[Horse]].'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Weapon Focus]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Extra Lay On Hands]].'),
                  ('Spells', '[[Linebreaker]], [[Wartrain Mount]], [[Saddle Surge]], [[Heal Mount]], [[Raise Animal Companion]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human); Ride 1 rank'), (3, 'Ride-By Attack; skilled rider'),
                   (4, 'Linebreaker'), (5, 'Spirited Charge; divine bond (horse)'), (7, 'Weapon Focus (lance); Saddle Surge'),
                   (9, 'Improved Critical (lance)'), (11, 'Critical Focus; knight\'s charge'), (13, 'Extra Lay On Hands'),
                   (15, 'Staggering Critical'), (17, 'Iron Will'), (19, 'Improved Iron Will')],
           items=[('+1 lance, then [[Holy]]', 'charges'), ('[[Barding]]', 'the mount\'s AC'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Alluring Charisma]]', 'your saves and the mount\'s')],
           weak=['Dungeons and towns leave the horse outside. Ask your GM how often you can ride.', 'A lost mount costs time to replace.',
                 'Charging every round needs room; carry a longsword for tight spots.'],
           eitr='Power Attack is removed (Risky Strike is free). Mounted feats are unchanged.',
           ask=[ask['eitr'], ask['mount_slots']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Healer', rating=4, tags=['healer', 'support'],
           pitch='A [[Hospitaler]] channels positive energy as a cleric of paladin level - 3, 3 + Cha times a day, without spending lay on hands. '
                 'Add mercies and Greater Mercy, and you are the party\'s healer who still wears full plate and swings a sword.',
           online='4th (channel positive energy); strong at 11th (aura of healing) and Ultimate Mercy for raising the dead.',
           round='Round 1: fight as normal. When several allies are hurt, channel; when one is, a swift lay on hands (on yourself) or a standard '
                 'one on an ally ([[Word of Healing]] reaches 30 ft.). Out of combat, channel and lay on hands top everyone up.',
           build=[('Race', '[[Human]] (a bonus feat), or a [[Gnome]] or [[Halfling]] for +1/2 hit point on lay on hands from the favored class bonus.'),
                  ('Scores', 'Str 14, Dex 13, Con 14, Int 8, Wis 11, Cha 19 (17 + 2). Increases to Cha.'),
                  ('Archetype', '[[Hospitaler]]: fewer smites (one more at 7th and every six levels) for a separate channel pool.'),
                  ('Divine bond', 'Weapon, or a mount if you want to reach the wounded quickly.'),
                  ('Feats', '[[Power Attack]], [[Selective Channeling]], [[Extra Lay On Hands]], [[Word of Healing]], [[Greater Mercy]], '
                            '[[Extra Channel]], [[Extra Mercy]], [[Ultimate Mercy]].'),
                  ('Spells', '[[Lesser Restoration]], [[Cure Light Wounds]], [[Remove Paralysis]], [[Shield Other]], [[Remove Curse]], '
                             '[[Restoration]], [[Death Ward]].')],
           levels=[(1, 'Power Attack, Improved Initiative (human)'), (3, 'Extra Lay On Hands; first mercy'), (4, 'Channel (as a 1st-level cleric)'),
                   (5, 'Selective Channeling'), (7, 'Word of Healing'), (9, 'Greater Mercy'), (11, 'Extra Channel; aura of healing'),
                   (13, 'Extra Mercy'), (15, 'Ultimate Mercy'), (17, 'Extra Lay On Hands'), (19, 'Iron Will')],
           items=[('[[Headband of Alluring Charisma]]', 'more channels and lay on hands'), ('[[Phylactery of Positive Channeling]]', 'stronger channels'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'), ('A wand of [[Cure Light Wounds]]', 'cheap healing between fights')],
           weak=['Fewer smites and lower Str: less damage than other paladins.', 'Channel heals less than a cleric\'s at the same level.'],
           eitr='Power Attack is removed (Risky Strike is free), which frees a 1st-level feat; healing and channel feats are unchanged.',
           ask=[ask['eitr'], ask['hosp_channel']], classes=R)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Divine Hunter', rating=5, tags=['ranged', 'striker'],
           pitch='A paladin with a bow. The [[Divine Hunter]] gets Precise Shot free at 1st, shares it with allies near it from 3rd, and lays on '
                 'hands at range from 6th. Smite works with arrows, so a full attack with Rapid Shot and Manyshot deals huge damage to evil foes.',
           online='1st (Precise Shot free); strong at 6th (distant mercy) and 7th (Manyshot).',
           round='Round 1: smite evil, then shoot (or full attack if you start in range). Round 2+: full attack with Rapid Shot and Manyshot. From '
                 '6th, spend two lay on hands uses to heal an ally up to 5 ft. per level away.',
           build=[('Race', '[[Human]] or [[Elf]].'),
                  ('Scores', 'Str 14, Dex 19 (17 + 2), Con 12, Int 8, Wis 10, Cha 15. Increases to Dex. Str 14 sets your composite bow.'),
                  ('Archetype', '[[Divine Hunter]]: loses heavy armor and several auras; its bond must be a ranged weapon.'),
                  ('Divine bond', 'A composite longbow: [[Holy]], then [[Seeking]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Manyshot]], [[Clustered Shots]], '
                            '[[Improved Precise Shot]], [[Improved Critical]], [[Pinpoint Targeting]].'),
                  ('Spells', '[[Longshot]], [[Divine Favor]], [[Bless Weapon]], [[Litany of Righteousness]], [[Holy Sword]] (on the bow).')],
           levels=[(1, 'Precise Shot (archetype), Point-Blank Shot, Rapid Shot (human)'), (3, 'Deadly Aim; shared precision'),
                   (5, 'Weapon Focus (composite longbow); divine bond (bow)'), (6, 'Distant mercy'), (7, 'Manyshot'),
                   (9, 'Clustered Shots'), (11, 'Improved Precise Shot'), (13, 'Improved Critical (composite longbow)'),
                   (15, 'Critical Focus'), (17, 'Pinpoint Targeting'), (19, 'Extra Lay On Hands')],
           items=[('[[Adaptive]] composite longbow', 'Str to damage'), ('[[Efficient Quiver]]', 'arrows and a spare bow'),
                  ('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Headband of Alluring Charisma]]', 'smite and saves'),
                  ('[[Mithral]] breastplate', 'AC without heavy armor')],
           weak=['Medium armor only, and no aura of courage or justice.', 'Melee foes on top of you; carry a sword and take a 5-foot step.'],
           eitr='Deadly Aim is removed (Risky Strike is free), and Precise Shot (free here) is now the base of the archery tree, so Point-Blank Shot '
                'and Rapid Shot come with no wait.',
           ask=[ask['eitr']], classes=R, granted=['Precise Shot'])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Sacred Shield', rating=4, tags=['defender', 'support'],
           pitch='The [[Sacred Shield]] trades smite evil for bastion of good: mark an evil foe, and its attacks against your allies are weaker. At '
                 '4th your adjacent allies share your shield bonus. You are the wall the party stands behind.',
           online='1st (bastion of good); strong at 4th (holy shield) and 11th (a 20-ft. bastion).',
           round='Round 1: bastion of good on the biggest evil threat. Stand next to the casters so holy shield covers them. Round 2+: attack, and '
                 'spend attacks of opportunity on Bodyguard. In Harm\'s Way lets you take a hit meant for an ally.',
           build=[('Race', '[[Human]] or [[Dwarf]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 10, Cha 18 (16 + 2). Increases to Cha.'),
                  ('Archetype', '[[Sacred Shield]]: no smite, no channel; the bond is your shield.'),
                  ('Divine bond', 'Your shield (the archetype\'s bond).'),
                  ('Feats', '[[Combat Reflexes]], [[Shield Focus]], [[Bodyguard]], [[In Harm\'s Way]], [[Saving Shield]], [[Extra Lay On Hands]], '
                            '[[Iron Will]], [[Extra Mercy]].'),
                  ('Spells', '[[Protection from Evil]], [[Shield Other]], [[Paladin\'s Sacrifice]], [[Litany of Warding]], [[Sacrificial Oath]].')],
           levels=[(1, 'Combat Reflexes, Shield Focus (human)'), (3, 'Bodyguard'), (4, 'Holy shield'), (5, 'In Harm\'s Way; shield bond'),
                   (7, 'Saving Shield'), (9, 'Extra Lay On Hands'), (11, 'Extra Lay On Hands; improved bastion'), (13, 'Iron Will'),
                   (15, 'Improved Iron Will'), (17, 'Extra Mercy'), (19, 'Weapon Focus')],
           items=[('+1 heavy shield, then more', 'your AC and your allies\''), ('[[Headband of Alluring Charisma]]', 'saves and lay on hands'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC'), ('[[Belt of Giant Strength]]', 'some damage')],
           weak=['Low damage: no smite.', 'Allies must stand next to you to benefit.'],
           eitr='Shield Focus also gives +4 AC against ranged weapons. Bodyguard and In Harm\'s Way are unchanged.',
           ask=[ask['eitr']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Undead Scourge', rating=4, tags=['melee', 'undead hunter'],
           pitch='For a campaign full of the dead. The [[Undead Scourge]] smites undead with its full damage, weakens their saves against positive '
                 'energy in its aura, and from 11th can destroy one with a smite. Channel Smite turns lay on hands into extra damage.',
           online='5th (Channel Smite); strong at 8th (aura of life) and 11th (undead annihilation).',
           round='Round 1: smite the strongest undead. Round 2+: full attack; use Channel Smite on a hit you need to land. Channel positive energy '
                 'hurts every undead nearby when they crowd you.',
           build=[('Race', '[[Human]] or [[Dwarf]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15.'),
                  ('Archetype', '[[Undead Scourge]].'),
                  ('Oath', '[[Oath against Undeath|oath against undeath]] fits well, if your GM allows both.'),
                  ('Divine bond', 'Weapon: [[Disruption]] if it is a bludgeoning weapon, otherwise [[Holy]].'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Extra Lay On Hands]], [[Channel Smite]], [[Lingering Smite]], '
                            '[[Extra Channel]], [[Selective Channeling]], [[Dazing Assault]]. Undead are not immune to critical hits in MathFinder, so critical feats work on them.'),
                  ('Spells', '[[Veil of Positive Energy]], [[Bless Weapon]], [[Blade of Bright Victory]], [[Death Ward]], [[Holy Sword]].')],
           levels=[(1, 'Power Attack, Furious Focus (human)'), (3, 'Extra Lay On Hands'), (4, 'Channel positive energy'), (5, 'Channel Smite'),
                   (7, 'Lingering Smite'), (8, 'Aura of life'), (9, 'Extra Channel'), (11, 'Selective Channeling; undead annihilation'),
                   (13, 'Iron Will; Death Ward'), (15, 'Improved Iron Will'), (17, 'Extra Lay On Hands'), (19, 'Dazing Assault')],
           items=[('[[Disruption]] weapon', 'undead must save or be destroyed'), ('[[Phylactery of Positive Channeling]]', 'channel damage'),
                  ('[[Headband of Alluring Charisma]]', 'more lay on hands'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Weaker against living foes; no extra smite damage to evil dragons and outsiders on the first hit.',
                 'Channel Smite and lay on hands share one pool. Keep some for healing.'],
           eitr='Power Attack is removed (Risky Strike is free). Channel feats are unchanged.',
           ask=[ask['eitr']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Virtuous Bravo', rating=4, tags=['melee', 'finesse', 'no spells'],
           pitch='A swashbuckling paladin with a rapier. The [[Virtuous Bravo]] uses Dexterity to hit, counts as having Weapon Finesse, and gains '
                 'panache and swashbuckler deeds from 4th: parry and riposte, precise strike, and more. It gives up spells and mercies.',
           online='3rd (Fencing Grace and nimble); strong at 4th (panache and deeds) and 11th (advanced deeds).',
           round='Round 1: smite evil, then attack with precise strike adding to damage. Round 2+: full attack; keep a panache point for opportune '
                 'parry and riposte. Light armor and the nimble dodge bonus keep your AC up.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', 'Str 11, Dex 19 (17 + 2), Con 14, Int 8, Wis 8, Cha 16. Increases to Dex.'),
                  ('Archetype', '[[Virtuous Bravo]]: no spells, no mercies, light armor.'),
                  ('Divine bond', 'Weapon: the rapier.'),
                  ('Feats', '[[Weapon Focus]], [[Fencing Grace]], [[Dodge]], [[Combat Reflexes]], [[Extra Panache]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Bleeding Critical]].')],
           levels=[(1, 'Weapon Focus (rapier), Combat Reflexes (human)'), (3, 'Fencing Grace; nimble'), (4, 'Panache and deeds'),
                   (5, 'Dodge; divine bond'), (7, 'Extra Panache'), (9, 'Improved Critical (rapier)'), (11, 'Critical Focus; advanced deeds'),
                   (13, 'Bleeding Critical'), (15, 'Staggering Critical'), (17, 'Iron Will'), (19, 'Improved Iron Will'),
                   (20, 'Bravo\'s holy strike')],
           items=[('+1 rapier, then [[Holy]]', 'damage'), ('[[Belt of Incredible Dexterity]]', 'attack, damage and AC'),
                  ('[[Mithral]] chain shirt', 'light armor'), ('[[Headband of Alluring Charisma]]', 'saves and smite'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No spells and no mercies: less help for the party.', 'Fencing Grace works only with a rapier held in one hand.'],
           eitr='Weapon Finesse is removed (finesse weapons always use Dex), so Fencing Grace needs a ruling. Dodge and Mobility are one feat.',
           ask=[ask['eitr']], classes=R, granted=['Weapon Finesse'])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Hidden Perfection God Paladin', rating=3, tags=['melee', 'unarmed'],
           pitch='A monk-like paladin who fights with fists. The [[Hidden Perfection God Paladin]] gets Improved Unarmed Strike and monk unarmed damage, adds '
                 'Charisma to AC in light or no armor, and gets a ki pool from 4th. Personal trial replaces smite evil and works on anyone.',
           online='1st (unarmed strike and confident defense); strong at 5th (divine body) and 7th (Crusader\'s Fist).',
           round='Round 1: declare personal trial on the main foe (a swift action). Round 2+: full attack with unarmed strikes. Crusader\'s Fist '
                 'spends lay on hands to add healing-energy damage to a hit.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 17 (15 + 2), Dex 13, Con 14, Int 8, Wis 12, Cha 16. Increases to Str and Cha.'),
                  ('Archetype', '[[Hidden Perfection God Paladin]]: no armor beyond light, no shield, no smite evil or channel.'),
                  ('Divine bond', 'Divine body: your unarmed strike.'),
                  ('Feats', '[[Weapon Focus]], [[Power Attack]], [[Dodge]], [[Combat Reflexes]], [[Crusader\'s Fist]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Staggering Critical]].')],
           levels=[(1, 'Improved Unarmed Strike (archetype), Weapon Focus (unarmed strike), Power Attack (human)'), (3, 'Dodge'),
                   (4, 'Ki pool'), (5, 'Combat Reflexes; divine body'), (7, 'Crusader\'s Fist'), (9, 'Improved Critical (unarmed strike)'),
                   (11, 'Critical Focus'), (13, 'Staggering Critical'), (15, 'Extra Lay On Hands'), (17, 'Iron Will'), (19, 'Improved Iron Will')],
           items=[('[[Amulet of Mighty Fists]]', 'enchant your fists'), ('[[Bracers of Armor]]', 'AC without armor'),
                  ('[[Headband of Alluring Charisma]]', 'AC, saves and lay on hands'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['Low AC early, until Charisma grows.', 'Personal trial is weaker than smite against evil bosses.'],
           eitr='Improved Unarmed Strike merges with Improved Grapple into Unarmed Combatant; agree what the archetype grants. Crusader\'s Fist '
                'names Improved Unarmed Strike. Power Attack is removed (Risky Strike is free).',
           ask=[ask['eitr']], classes=R, granted=['Improved Unarmed Strike'])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Holy Gun', rating=3, tags=['ranged', 'firearms'],
           pitch='A paladin with a pistol. The [[Holy Gun]] is proficient with firearms, gets Amateur Gunslinger, Gunsmithing and a battered gun, '
                 'and replaces smite evil with smiting shot: spend grit to add Charisma and level to a firearm hit against an evil foe.',
           online='1st (the gun); strong at 5th (bonded firearm) and 11th (holy grit and a gunslinger deed).',
           round='Round 1: smiting shot on an evil foe (a standard action). Round 2+: full attack with Rapid Shot. Firearms target touch AC at short '
                 'range, so you hit often.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 8, Wis 12, Cha 15. Increases to Dex.'),
                  ('Archetype', '[[Holy Gun]]: light armor only, no detect evil and no smite evil.'),
                  ('Divine bond', 'A firearm: it can also take [[Distance]], [[Reliable]] or [[Seeking]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Reload]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Critical Focus]].')],
           levels=[(1, 'Amateur Gunslinger (archetype), Gunsmithing (archetype), Point-Blank Shot, Precise Shot (human)'), (2, 'Smiting shot'),
                   (3, 'Rapid Reload (pistol)'), (5, 'Rapid Shot; bonded firearm'), (7, 'Deadly Aim'), (9, 'Weapon Focus (pistol)'),
                   (11, 'Clustered Shots; holy grit'), (13, 'Improved Critical (pistol)'), (15, 'Critical Focus'), (17, 'Iron Will'),
                   (19, 'Improved Iron Will')],
           items=[('A better pistol, then [[Holy]]', 'damage'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Headband of Alluring Charisma]]', 'smiting shot and saves'), ('[[Mithral]] chain shirt', 'light armor'),
                  ('Alchemical cartridges', 'faster reloads')],
           weak=['Grit is scarce until 11th: one smiting shot a day early on.', 'Firearms are rare or banned in some campaigns.',
                 'Light armor only.'],
           eitr='Deadly Aim is removed (Risky Strike is free). Precise Shot comes first; Point-Blank Shot needs it.',
           ask=[ask['eitr'], ask['guns']], classes=R, granted=['Amateur Gunslinger', 'Gunsmithing'])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Holy Tactician', rating=3, tags=['melee', 'teamwork', 'support'],
           pitch='The [[Holy Tactician]] gains a teamwork feat at 3rd and every four levels, and from 3rd it can grant one to every ally within 30 '
                 'ft. Weal\'s champion replaces smite evil and boosts you against evil. A good leader for a party that fights together.',
           online='3rd (tactical acumen and battlefield presence); strong at 8th (guide the battle) and 11th (weal\'s wrath).',
           round='Before the fight: grant a teamwork feat with battlefield presence (a standard action). Round 1: weal\'s champion. Round 2+: '
                 'flank with allies; from 8th, a move action lets each ally step 5 ft.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 8, Wis 10, Cha 15.'),
                  ('Archetype', '[[Holy Tactician]]: no smite, no divine health, no divine bond, and fewer auras.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Weapon Focus]], [[Extra Lay On Hands]], [[Improved Critical]]; teamwork '
                            'feats from the archetype: [[Paired Opportunists]], [[Outflank]], [[Coordinated Defense]], [[Shake It Off]], '
                            '[[Swap Places]].'),
                  ('Spells', '[[Tactical Acumen]], [[Bless]], [[Prayer]], [[Burst of Glory]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human)'), (3, 'Weapon Focus; bonus feat: Paired Opportunists'), (5, 'Extra Lay On Hands'),
                   (7, 'Iron Will; bonus feat: Outflank'), (8, 'Guide the battle'), (9, 'Improved Critical'),
                   (11, 'Critical Focus; bonus feat: Coordinated Defense; weal\'s wrath'), (13, 'Staggering Critical'),
                   (15, 'Improved Iron Will; bonus feat: Shake It Off'), (17, 'Extra Lay On Hands'), (19, 'Extra Mercy; bonus feat: Swap Places')],
           items=[('+1 greatsword', 'damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Headband of Alluring Charisma]]', 'saves'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['No divine bond and only one weal\'s champion a day at first.', 'Teamwork feats need allies who stand where you plan.'],
           eitr='Power Attack is removed (Risky Strike is free). Teamwork feats are unchanged.',
           ask=[ask['eitr']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Sacred Servant', rating=4, tags=['melee', 'caster', 'support'],
           pitch='The [[Sacred Servant]] picks a domain at 4th with an extra domain spell slot at each spell level, bonds with its holy symbol to '
                 'boost channel and spells, and calls a celestial ally from 8th. The most spellcasting a paladin can have.',
           online='4th (domain and spells); strong at 8th (call celestial ally) and 13th (Divine Interference).',
           round='Before the fight: a buff from your paladin or domain list. Round 1: smite evil. Round 2+: full attack; use Divine Interference '
                 'to turn a spare spell into a miss chance for an ally who is hit.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 10, Cha 18 (16 + 2). Increases to Cha.'),
                  ('Archetype', '[[Sacred Servant]]: fewer smites (as the hospitaler); the bond is your holy symbol.'),
                  ('Domain', 'Pick one of your deity\'s domains (Ask Your GM).'),
                  ('Feats', '[[Power Attack]], [[Shield Focus]], [[Extra Lay On Hands]], [[Selective Channeling]], [[Extra Channel]], '
                            '[[Extra Mercy]], [[Divine Interference]], [[Greater Mercy]].'),
                  ('Spells', 'Your domain spells plus [[Divine Favor]], [[Eagle\'s Splendor]], [[Prayer]], [[Holy Sword]].')],
           levels=[(1, 'Power Attack, Shield Focus (human)'), (3, 'Extra Lay On Hands'), (4, 'Domain; channel'), (5, 'Selective Channeling; holy symbol bond'),
                   (7, 'Extra Channel'), (8, 'Call celestial ally'), (9, 'Extra Mercy'), (11, 'Iron Will'), (13, 'Divine Interference'),
                   (15, 'Improved Iron Will'), (17, 'Extra Lay On Hands'), (19, 'Greater Mercy')],
           items=[('[[Headband of Alluring Charisma]]', 'saves and spells'), ('[[Phylactery of Positive Channeling]]', 'channel'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Ring of Protection]]', 'AC')],
           weak=['Fewer smites than a normal paladin.', 'Still a four-level caster; the domain adds slots, not new spell levels.'],
           eitr='Power Attack is removed (Risky Strike is free). Divine Interference and channel feats are unchanged.',
           ask=[ask['eitr'], ask['deity']], classes=R)
