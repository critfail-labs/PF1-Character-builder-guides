"""Vigilante tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Vigilante BAB is 3/4 (the class table); an avenger's BAB equals vigilante level. The build check reads the class table, so on avenger paths
a combat feat whose BAB prerequisite only the avenger's full BAB meets at that level is marked (B): the check then counts vigilante level as
BAB (Guide.bonus_feat_bab='level'). (B) is never put on a feat that needs fighter levels. Feats granted by talents are marked (bonus ...)
and were checked by hand (signature weapon and the other talents waive prerequisites; combat skill counts half vigilante level as fighter
level). Social talents come at odd levels, vigilante talents at even levels; talent names are written in lower case so the feat and spell
checks don't read them. Archetype facts are from each archetype's text in builder-ref. Point buys are 25 points and checked by the build.
"""

VG = [['Vigilante', 20]]
APP5 = 'startling appearance'
APP11 = 'frightening appearance'
APP17 = 'stunning appearance'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a vigilante, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, specialization or archetype, weapon, feats and talents, then a level table. Use it with the '
        'rated chapters: every name links to its rating. Paths assume 25-point buy (the project standard) and official rules. Social talents sit on '
        'odd levels, vigilante talents on even levels. **(B)** after a feat on an avenger path means the avenger\'s full BAB (vigilante level) '
        'meets its BAB prerequisite at that level; a stalker would wait. A feat followed by "bonus" in parentheses is granted by a talent. The teal EitR line says what '
        'changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Masked Avenger', rating=5, tags=['melee', 'two-handed', 'default'],
           pitch='The class at its simplest and strongest: an avenger with full BAB, a greatsword, Power Attack, and free Weapon Focus and '
                 'Specialization from signature weapon. A fighter with twice the skills, a mask and a social life.',
           online='1st (Power Attack with full BAB); strong at 8th (free Weapon Specialization), 12th (mad rush) and 17th (stunning appearance).',
           round='Round 1: charge the most dangerous foe or close and attack; if it never saw you coming, startling appearance makes it '
                 'flat-footed and from 11th frightening appearance demoralizes its friends. Round 2+: full attack with Power Attack; Dazzling '
                 'Display and Shatter Defenses turn shaken foes flat-footed. From 12th, mad rush gives a full attack on every charge.',
           build=[('(B)', 'On this page, (B) means the avenger\'s full BAB (vigilante level) meets that feat\'s BAB prerequisite; it is not a bonus feat.'),
                  ('Race', '[[Human]]: a bonus feat and +2 Str.'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str; a headband for Cha.'),
                  ('Specialization', 'Avenger (BAB equals vigilante level). No archetype.'),
                  ('Weapon', '[[Greatsword]] (2d6, 19–20) in a [[Breastplate]], later mithral.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Dazzling Display]], [[Combat Reflexes]], [[Shatter Defenses]], '
                            '[[Cornugon Smash]], [[Critical Focus]], [[Dreadful Carnage]], [[Staggering Critical]], [[Great Fortitude]], '
                            '[[Blinding Critical]].'),
                  ('Talents', 'Vigilante: [[Signature Weapon]], [[Shield of Blades]], [[Combat Skill]] (three times), [[Unkillable]], '
                              '[[Mad Rush]], [[Shadow\'s Speed]], [[Sweeping Strike]]. Social: [[Always Prepared]], [[Case the Joint]], '
                              '[[Many Guises]], [[Quick Change]], [[Hidden Magic]], [[Immediate Change]].'),
                  ('Skills', 'Intimidate, Perception, Sense Motive, Stealth, Disguise, Climb.')],
           levels=[(1, 'Power Attack (B), Furious Focus (B); always prepared'),
                   (2, 'signature weapon: Weapon Focus (greatsword) (bonus)'),
                   (3, 'Dazzling Display; case the joint'),
                   (4, 'shield of blades: Power Attack already taken, swapped for Toughness (bonus)'),
                   (5, 'Combat Reflexes; ' + APP5 + '; many guises'),
                   (6, 'combat skill: Step Up (bonus)'),
                   (7, 'Shatter Defenses (B); quick change'),
                   (8, 'Weapon Specialization (greatsword) (bonus: signature weapon); combat skill: Improved Critical (greatsword) (bonus)'),
                   (9, 'Cornugon Smash; hidden magic'),
                   (10, 'unkillable: Diehard (bonus)'),
                   (11, 'Critical Focus (B); ' + APP11 + '; ancestral enlightenment'),
                   (12, 'mad rush'),
                   (13, 'Dreadful Carnage (B); immediate change'),
                   (14, 'combat skill: Lunge (bonus)'),
                   (15, 'Staggering Critical (B); skill familiarity'),
                   (16, 'combat skill: Greater Weapon Focus (greatsword) (bonus: fighter level 8 from combat skill)'),
                   (17, 'Great Fortitude; ' + APP17 + '; safe house'),
                   (18, 'shadow\'s speed'),
                   (19, 'Blinding Critical (B); social grace (Diplomacy)'),
                   (20, 'sweeping strike: Cleave and Great Cleave (bonus); Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'Fortitude'),
                  ('[[Headband of Alluring Charisma]]', 'appearance DCs'), ('[[Glamered]] breastplate', 'armor in your social identity')],
           weak=['A d8 Hit Die in the front line: Toughness, a Con belt and unkillable help.',
                 'No bonus feats: the talents that grant feats are doing a fighter\'s work, so the social side gets the leftovers.'],
           eitr='Power Attack and Furious Focus are gone (Risky Strike is free), so take Toughness and Combat Reflexes at 1st; shield of blades '
                'grants a removed feat (ASK YOUR GM). Weapon Focus and Specialization from signature weapon cover the heavy blades group.',
           ask=[ask['eitr']], classes=VG)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Shadow Stalker', rating=4, tags=['melee', 'hidden strike', 'stealth'],
           pitch='A stalker who strikes from the dark: hidden strike in d8s on unaware foes, up close and personal and cunning feint for a hidden '
                 'strike every round, hide in plain sight to vanish mid-fight, and mighty ambush to drop foes unconscious.',
           online='4th (up close and personal); strong at 8th (hide in plain sight), 10th (mighty ambush) and 17th (stunning appearance).',
           round='Before the fight: scout and hide. Round 1: strike an unaware foe for full hidden strike dice; startling appearance leaves it '
                 'flat-footed. Round 2+: tumble through a foe\'s space (up close and personal) for a swift-action hidden strike, or feint '
                 'in place of your first attack (cunning feint) for d4s on the rest. When it goes badly, hide in plain sight and open again.',
           build=[('Race', '[[Halfling]] (+2 Dex, +2 Cha, Small). Favored class: 1/6 social talent.'),
                  ('Scores', 'Str 10 (12 – 2), Dex 19 (17 + 2), Con 14, Int 11, Wis 12, Cha 14 (12 + 2). Increases to Dex.'),
                  ('Specialization', 'Stalker (hidden strike). No archetype.'),
                  ('Weapon', '[[Rapier]] (Small) and a [[Chain Shirt]]; lethal grace adds half your level to damage.'),
                  ('Feats', '[[Dodge]], [[Weapon Focus]], [[Toughness]], [[Outflank]], [[Shadows of Fear]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Great Fortitude]], [[Iron Will]], [[Staggering Critical]].'),
                  ('Talents', 'Vigilante: [[Lethal Grace]], [[Up Close and Personal]], [[Cunning Feint]], [[Hide in Plain Sight]], '
                              '[[Mighty Ambush]], [[Stalker Sense]], [[Evasive]], [[Throat Jab]], [[Strike the Unseen]], [[Leave an Opening]]. '
                              'Social: [[Case the Joint]], [[Social Grace]], [[Many Guises]], [[Quick Change]], [[Hidden Magic]].'),
                  ('Skills', 'Stealth, Acrobatics, Perception, Disable Device, Bluff, Disguise.')],
           levels=[(1, 'Dodge; hidden strike 1d8; case the joint'), (2, 'lethal grace: Weapon Finesse (bonus)'),
                   (3, 'Weapon Focus (rapier); hidden strike 2d8; social grace (Bluff)'), (4, 'up close and personal'),
                   (5, 'Toughness; ' + APP5 + '; many guises'), (6, 'cunning feint'), (7, 'Outflank; quick change'),
                   (8, 'hide in plain sight'), (9, 'Shadows of Fear; hidden magic'), (10, 'mighty ambush'),
                   (11, 'Improved Critical (rapier); ' + APP11 + '; ancestral enlightenment'), (12, 'stalker sense (uncanny dodge and improved uncanny dodge)'),
                   (13, 'Critical Focus; immediate change'), (14, 'evasive'), (15, 'Great Fortitude; skill familiarity'),
                   (16, 'throat jab'), (17, 'Iron Will; ' + APP17 + '; safe house'), (18, 'strike the unseen: Blind-Fight, Improved Blind-Fight and Greater Blind-Fight (bonus)'),
                   (19, 'Staggering Critical; beginner\'s luck'), (20, 'leave an opening; Past Your Limits (capstone): signature weapon and one social talent')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack, AC, Stealth'), ('[[Cloak of Elvenkind]]', 'Stealth'),
                  ('[[Ring of Invisibility]]', 'become unaware-making again'), ('[[Cloak of Resistance]]', 'Fortitude')],
           weak=['Creatures immune to precision damage ignore hidden strike; carry a backup plan (a flanking ally, a bigger weapon).',
                 'Low hit points and 3/4 BAB. Stay out of the open; your AC and Stealth are your defense.'],
           eitr='Weapon Finesse is removed (anyone uses Dex with a rapier), so lethal grace\'s free feat is moot; its damage bonus is unchanged '
                '(ASK YOUR GM). Dodge includes Mobility.',
           ask=[ask['unaware'], ask['eitr']], classes=VG)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Warlock', rating=5, tags=['caster', 'ranged', 'gish'],
           pitch='A secret arcanist: magus casting from the sorcerer/wizard list and at-will mystic bolts that hit touch AC from 5th. Buff, '
                 'then full attack with bolts from 30 feet. The most powerful vigilante archetype.',
           online='1st (mystic bolts and shield); strong at 5th (all bolts are touch attacks), 7th (haste) and 10th (greater invisibility).',
           round='Before the fight: shield and, from 10th, greater invisibility (foes are unaware of you: startling appearance on every '
                 'attack). Round 1: haste from 7th. Round 2+: full attack with ranged mystic bolts against touch AC, with Point-Blank Shot and '
                 'Rapid Shot. Arcane striker adds damage to every bolt.',
           build=[('Race', '[[Elf]] (+2 Dex, +2 Int).'),
                  ('Scores', 'Str 8, Dex 16 (14 + 2), Con 12 (14 – 2), Int 19 (17 + 2), Wis 12, Cha 12. Increases to Int.'),
                  ('Archetype', '[[Warlock]]: replaces specialization, unshakable and the vigilante talents at 4th, 8th, 10th, 14th and 16th. '
                                '4 + Int skills; no medium armor; no arcane spell failure in light armor.'),
                  ('Weapon', 'Mystic bolts (choose fire first; a second energy at 7th, a third at 13th, a fourth at 19th). A [[Chain Shirt]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], Weapon Focus (mystic bolt), [[Improved Initiative]], '
                            '[[Toughness]], [[Great Fortitude]], [[Iron Will]], [[Spell Penetration]], [[Lightning Reflexes]].'),
                  ('Talents', 'Arcane striker, elemental armor, [[Shadow\'s Speed]], [[Steely Resolve]], tattoo chamber. Social: [[Always '
                              'Prepared]], [[Case the Joint]], [[Hidden Magic]], [[Quick Change]], [[Ancestral Enlightenment]].'),
                  ('Skills', 'Spellcraft, Knowledge (arcana), Stealth, Bluff, Disguise, Use Magic Device.')],
           levels=[(1, 'Point-Blank Shot; mystic bolts 1d6; spells: shield, grease; always prepared'),
                   (2, 'arcane striker: Arcane Strike (bonus)'),
                   (3, 'Precise Shot; piercing bolts (one touch attack a round); case the joint'),
                   (4, 'spells: mirror image, invisibility'),
                   (5, 'Rapid Shot; all bolts are touch attacks; ' + APP5 + '; mystic bolts 1d6+1; hidden magic'),
                   (6, 'elemental armor (fire)'),
                   (7, 'Weapon Focus (mystic bolt); spells: haste, displacement; second energy type; quick change'),
                   (9, 'Improved Initiative; mystic bolts 1d6+2; ancestral enlightenment'),
                   (10, 'spells: greater invisibility, dimension door'),
                   (11, 'Toughness; ' + APP11 + '; skill familiarity'),
                   (12, 'shadow\'s speed; arcane striker adds flaming, frost, shock or thundering'),
                   (13, 'Great Fortitude; spells: overland flight, teleport; immediate change'),
                   (15, 'Iron Will; social grace (Bluff)'),
                   (16, 'spells: disintegrate, transformation; arcane striker adds burst abilities'),
                   (17, 'Spell Penetration; ' + APP17 + '; safe house'),
                   (18, 'steely resolve'),
                   (19, 'Lightning Reflexes; fourth energy type; many guises'),
                   (20, 'tattoo chamber; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Headband of Vast Intelligence]]', 'spells and DCs'), ('[[Belt of Incredible Dexterity]]', 'bolt attacks and AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Mystic bolts are short ranged (30 ft.) and add no Str: damage leans on haste, Rapid Shot and arcane striker.',
                 'No specialization: 3/4 BAB, no hidden strike, and only five vigilante talents.'],
           eitr='Precise Shot comes before Point-Blank Shot; take both at 1st as a human, or Precise Shot first. Nothing else changes.',
           ask=[ask['spells']], classes=VG)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Secret Zealot', rating=4, tags=['caster', 'melee', 'divine'],
           pitch='A persecuted faith\'s hidden champion: inquisitor casting, an inquisition, zealot smite and harsh judgement, and a big '
                 'weapon. Divine buffs carry the 3/4 BAB.',
           online='2nd (zealot smite); strong at 10th (divine power) and 13th (righteous might).',
           round='Round 1: divine favor (later divine power), then a judgment (destruction) and a smite on the evil leader. Round 2+: full attack '
                 'with Power Attack. Out of combat: stern gaze or discern lies for questioning.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 17 (15 + 2), Cha 13. Increases to Wis and Str.'),
                  ('Archetype', '[[Zealot]]: replaces specialization and the vigilante talents at 4th, 8th, 10th, 14th and 16th. Pick the deity '
                                'and inquisition with your GM; you are proficient with its favored weapon.'),
                  ('Weapon', '[[Greatsword]] (or your deity\'s weapon) and a [[Breastplate]].'),
                  ('Feats', '[[Toughness]], [[Combat Casting]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Dazzling Display]], '
                            '[[Shatter Defenses]], [[Cornugon Smash]], [[Improved Critical]], [[Critical Focus]], [[Great Fortitude]].'),
                  ('Talents', 'Zealot smite, [[Harsh Judgement]], stalwart, stern gaze, [[Shield of Blades]]. Social: [[Social Grace]], '
                              '[[Renown]], [[Loyal Aid]], [[Quick Change]], [[Safe House]].'),
                  ('Skills', 'Intimidate, Sense Motive, Knowledge (religion), Perception, Diplomacy, Disguise.')],
           levels=[(1, 'Toughness, Combat Casting; inquisition; spells: divine favor, shield of faith; social grace (Sense Motive)'),
                   (2, 'zealot smite (1/day)'), (3, 'Power Attack; renown'), (4, 'spells: weapon of awe, silence'),
                   (5, 'Furious Focus; ' + APP5 + '; smite 2/day; loyal aid'), (6, 'harsh judgement'),
                   (7, 'Weapon Focus (greatsword); spells: greater magic weapon, heroism; quick change'), (9, 'Dazzling Display; safe house'),
                   (10, 'spells: divine power, freedom of movement'), (11, 'Shatter Defenses; ' + APP11 + '; many guises'),
                   (12, 'stalwart'), (13, 'Cornugon Smash; spells: righteous might, true seeing; great renown'),
                   (15, 'Improved Critical (greatsword); immediate change'), (16, 'spells: blade barrier'),
                   (17, 'Critical Focus; ' + APP17 + '; incredible renown'), (18, 'stern gaze'), (19, 'Great Fortitude; feign innocence'),
                   (20, 'shield of blades: Power Attack swapped for Iron Will (bonus); Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['3/4 BAB and Wis, Str and Con to feed: your attack bonus trails the avenger by up to 5 without spells.',
                 'Deity facts (weapon, inquisitions) are not in this tome\'s references: choose them with your GM.'],
           eitr='Power Attack and Furious Focus are gone (Risky Strike is free): take Weapon Focus and Dazzling Display earlier. Shield of blades '
                'grants a removed feat (ASK YOUR GM).',
           ask=[ask['deity'], ask['spells'], ask['eitr']], classes=VG)

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Blood Cabalist', rating=4, tags=['caster', 'melee', 'bleed'],
           pitch='A blood-witch with a blade: witch spells on the magus schedule, spill blood (bleed equal to your level) on foes caught '
                 'unaware or flat-footed, and curses that bite harder on bleeding targets.',
           online='1st (spill blood and ill omen); strong at 7th (bestow curse), 13th (baleful polymorph) and 17th (shadowy appearance).',
           round='Round 1: ill omen or a curse on the leader. Round 2+: feint (cunning feint) so the foe is denied its Dex, then stab: spill blood '
                 'makes it bleed your level every round, and bleeding foes take –1 or –2 on saves against your spells (bloodbound spell).',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 17 (15 + 2), Wis 10, Cha 13. Increases to Int, then Dex.'),
                  ('Archetype', '[[Cabalist]]: replaces specialization, the appearance features (bloodbound spell, bloody horror, shadowy '
                                'appearance instead) and the vigilante talents at 4th, 8th, 10th, 14th and 16th. No medium armor.'),
                  ('Weapon', '[[Rapier]] and a [[Chain Shirt]].'),
                  ('Feats', '[[Combat Casting]], [[Dodge]], [[Weapon Focus]], [[Toughness]], [[Outflank]], [[Spell Focus]], [[Improved '
                            'Critical]], [[Greater Spell Focus]], [[Critical Focus]], [[Great Fortitude]], [[Improved Initiative]].'),
                  ('Talents', '[[Lethal Grace]], [[Cunning Feint]], living shadow, bond of blood, shadow jump. Social: [[Social Grace]], '
                              '[[Case the Joint]], [[Hidden Magic]], [[Quick Change]], [[Safe House]].'),
                  ('Skills', 'Spellcraft, Knowledge (arcana), Bluff (feints), Stealth, Disguise, Intimidate.')],
           levels=[(1, 'Combat Casting, Dodge; spill blood; spells: ill omen, mage armor; social grace (Bluff)'),
                   (2, 'lethal grace: Weapon Finesse (bonus)'), (3, 'Weapon Focus (rapier); case the joint'),
                   (4, 'spells: blindness/deafness, hold person'), (5, 'Toughness; bloodbound spell; hidden magic'), (6, 'cunning feint'),
                   (7, 'Outflank; spells: bestow curse, vampiric touch; quick change'), (9, 'Spell Focus (necromancy); safe house'),
                   (10, 'spells: enervation, black tentacles'), (11, 'Improved Critical (rapier); bloody horror; many guises'),
                   (12, 'living shadow'), (13, 'Greater Spell Focus (necromancy); spells: baleful polymorph, hold monster; immediate change'),
                   (15, 'Critical Focus; ancestral enlightenment'), (16, 'spells: slay living, flesh to stone'),
                   (17, 'Great Fortitude; shadowy appearance (blur, greater invisibility once a day); skill familiarity'),
                   (18, 'bond of blood'), (19, 'Improved Initiative; beginner\'s luck'),
                   (20, 'shadow jump; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Headband of Vast Intelligence]]', 'spells'), ('[[Belt of Incredible Dexterity]]', 'attack and AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Spill blood needs an unaware, allied-seeming or Dex-denied foe and a living target: constructs and undead shrug it off.',
                 'Int caster with a melee weapon: Str 10 and 3/4 BAB mean modest weapon damage.'],
           eitr='Weapon Finesse is removed (anyone uses Dex with a rapier); Improved Feint becomes Deft Maneuvers, which cunning feint '
                'duplicates. Dodge includes Mobility.',
           ask=[ask['spells'], ask['eitr']], classes=VG)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Mounted Fury', rating=4, tags=['mounted', 'charge', 'lance'],
           pitch='A masked rider with a full-level mount: lance charges at +4 with no AC penalty from 6th, doubled threat range and a free '
                 'maneuver on a mounted charge from 12th, and mad rush (an avenger talent you can take) for a full attack at the end of it.',
           online='3rd (Spirited Charge); strong at 6th (furious charge), 12th (mighty charge) and 14th (mad rush).',
           round='Round 1: charge on horseback with Ride-By Attack and Spirited Charge (triple damage with a lance). Round 2+: charge again; from '
                 '14th, mad rush turns the charge into a full attack. Your mount attacks too and shares your teamwork feats.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Archetype', '[[Mounted Fury]]: replaces specialization and the vigilante talents at 6th and 12th. A horse as a druid\'s '
                                'animal companion at your level; you may take avenger talents (without avenger BAB). No quick change.'),
                  ('Weapon', '[[Lance]] (double damage on a mounted charge), a longsword and a heavy shield for when you are on foot.'),
                  ('Feats', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Improved Initiative]], [[Dazzling Display]], '
                            '[[Shatter Defenses]], [[Toughness]], [[Critical Focus]], [[Great Fortitude]], [[Iron Will]], '
                            '[[Staggering Critical]].'),
                  ('Talents', '[[Signature Weapon]], [[Shield of Blades]], [[Combat Skill]], [[Unkillable]], [[Mad Rush]], [[Heavy Training]], '
                              '[[Vigilante\'s Reflexes]], [[Sweeping Strike]]. Social: [[Social Grace]], [[Renown]], [[Safe House]].'),
                  ('Skills', 'Ride, Handle Animal, Intimidate, Perception, Sense Motive.')],
           levels=[(1, 'Mounted Combat, Ride-By Attack; mount (horse); social grace (Handle Animal)'),
                   (2, 'signature weapon: Weapon Focus (lance) (bonus)'), (3, 'Spirited Charge; mount shares teamwork feats; renown'),
                   (4, 'shield of blades: Power Attack (bonus)'), (5, 'Improved Initiative; ' + APP5 + ' (the mount too); safe house'),
                   (6, 'furious charge (+4, no AC penalty)'), (7, 'Dazzling Display; loyal aid'),
                   (8, 'Weapon Specialization (lance) (bonus: signature weapon); combat skill: Trample (bonus)'),
                   (9, 'Shatter Defenses; case the joint'), (10, 'unkillable: Diehard (bonus)'),
                   (11, 'Toughness; ' + APP11 + '; great renown'), (12, 'mighty charge (doubled threat range, free maneuver)'),
                   (13, 'Critical Focus; many guises'), (14, 'mad rush'), (15, 'Great Fortitude; incredible renown'),
                   (16, 'heavy training: Heavy Armor Proficiency (bonus)'), (17, 'Iron Will; ' + APP17 + '; ancestral enlightenment'),
                   (18, 'vigilante\'s reflexes: Combat Reflexes (bonus)'), (19, 'Staggering Critical; skill familiarity'),
                   (20, 'sweeping strike: Cleave and Great Cleave (bonus); vengeance strike from the saddle')],
           items=[('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Barding]]', 'your mount\'s AC'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'for the mount')],
           weak=['Dungeons, stairs and alleys stop a horse. Have a plan on foot (longsword and shield).',
                 'Changing identities always takes 1 minute, mount included.', '3/4 BAB: mighty charge\'s threat range and Spirited Charge '
                                                                               'carry the damage.'],
           eitr='Power Attack is gone (Risky Strike is free; a lance in one hand still gets +50% by the FAQ): take Toughness '
                'at 5th. Shield of blades grants a removed feat (ASK YOUR GM).',
           ask=[ask['mount'], ask['eitr']], classes=VG)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Rooftop Sniper', rating=4, tags=['ranged', 'bow', 'hidden strike'],
           pitch='A stalker with a longbow: the sniper talent extends hidden strike to any range, hide in plain sight puts you back in the '
                 'shadows, volatile arrows add bomb damage, and mighty ambush drops a target with one arrow.',
           online='6th (sniper); strong at 8th (hide in plain sight), 9th (Manyshot) and 14th (mighty ambush).',
           round='Before the fight: find a rooftop and hide. Round 1: shoot an unaware foe for full hidden strike dice and a volatile arrow; '
                 'startling appearance leaves it flat-footed. Round 2+: full attack (d4 hidden strike dice only against flanked or Dex-denied '
                 'foes); move and hide again with hide in plain sight to reset.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 14, Int 10, Wis 12, Cha 13. Increases to Dex.'),
                  ('Specialization', 'Stalker (hidden strike). No archetype.'),
                  ('Weapon', '[[Composite Longbow]] (Str 12) and a [[Chain Shirt]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], [[Manyshot]], '
                            '[[Clustered Shots]], [[Improved Critical]], [[Improved Precise Shot]], [[Critical Focus]], [[Improved Initiative]].'),
                  ('Talents', '[[Stalker Sense]], [[Volatile Arrows]], [[Sniper]], [[Hide in Plain Sight]], [[Evasive]], [[Strike the Unseen]], '
                              '[[Mighty Ambush]], [[Shadow\'s Sight]], [[Shadow\'s Speed]], [[Rogue Talent]]. Social: [[Case the Joint]], '
                              '[[Always Prepared]], [[Many Guises]], [[Quick Change]].'),
                  ('Skills', 'Stealth, Perception, Climb, Acrobatics, Disguise, Survival.')],
           levels=[(1, 'Point-Blank Shot, Precise Shot; hidden strike 1d8 (within 30 ft.); case the joint'), (2, 'stalker sense'),
                   (3, 'Rapid Shot; always prepared'), (4, 'volatile arrows (3/day)'), (5, 'Deadly Aim; ' + APP5 + '; many guises'),
                   (6, 'sniper (hidden strike at any range)'), (7, 'Weapon Focus (composite longbow); quick change'),
                   (8, 'hide in plain sight'), (9, 'Manyshot; hidden magic'), (10, 'evasive'),
                   (11, 'Clustered Shots; ' + APP11 + '; ancestral enlightenment'), (12, 'strike the unseen: Blind-Fight and Improved Blind-Fight (bonus); the talent adds greater blind-fight at 16th'),
                   (13, 'Improved Critical (composite longbow); immediate change'), (14, 'mighty ambush'),
                   (15, 'Improved Precise Shot; skill familiarity'), (16, 'shadow\'s sight'), (17, 'Critical Focus; ' + APP17 + '; safe house'),
                   (18, 'shadow\'s speed'), (19, 'Improved Initiative; social grace (Bluff)'), (20, 'rogue talent; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Cloak of Elvenkind]]', 'Stealth'),
                  ('[[Boots of Elvenkind]]', 'Acrobatics'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['After the first volley, hidden strike needs unaware or Dex-denied foes. Keep moving and re-hiding.',
                 'Volatile arrows uses Int (3 + Int a day); at Int 10 it is three shots a day.'],
           eitr='Precise Shot has no prerequisite and Point-Blank Shot needs it; Deadly Aim is gone (Risky Strike is free): take Toughness at 5th.',
           ask=[ask['unaware']], classes=VG)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Masked Socialite', rating=4, tags=['face', 'social', 'stalker'],
           pitch='The full dual-identity fantasy: a famous noble by day, an urban legend by night. The renown chain, many guises and everyman, '
                 'Sinister Reputation for swift-action demoralizing in your city, and a stalker\'s rapier for when talk fails.',
           online='1st (renown); strong at 9th (great renown), 11th (everyman) and 17th (any guise).',
           round='Out of combat: gather information through loyal aid, case the place, change face with many guises. In combat: demoralize as a '
                 'swift action (Sinister Reputation in your area of renown), feint with cunning feint, and stab flat-footed or shaken foes '
                 '(Shatter Defenses, Shadows of Fear) for hidden strike.',
           build=[('Race', '[[Kitsune]] (+2 Dex, +2 Cha; change shape for yet another face).'),
                  ('Scores', 'Str 10 (12 – 2), Dex 16 (14 + 2), Con 12, Int 12, Wis 11, Cha 19 (17 + 2). Increases to Cha and Dex.'),
                  ('Specialization', 'Stalker. No archetype.'),
                  ('Weapon', '[[Rapier]], a [[Glamered]] chain shirt.'),
                  ('Feats', '[[Persuasive]], [[Weapon Focus]], [[Sinister Reputation]], [[Dazzling Display]], [[Shadows of Fear]], '
                            '[[Shatter Defenses]], [[Masked Symbol]], [[Improved Critical]], [[Great Fortitude]], [[Iron Will]].'),
                  ('Talents', 'Social: [[Renown]], [[Loyal Aid]], [[Many Guises]], [[Quick Change]], [[Great Renown]], [[Everyman]], '
                              '[[Incredible Renown]], [[Celebrity Discount]], [[Any Guise]], [[Immediate Change]]. Vigilante: [[Lethal Grace]], '
                              '[[Cunning Feint]], [[Stalker Sense]], [[Hide in Plain Sight]], [[Mockery]], [[Evasive]], [[Throat Jab]], '
                              '[[Steely Resolve]], [[Inspired Vigilante]], [[Instant Plan]].'),
                  ('Skills', 'Diplomacy, Bluff, Disguise, Intimidate, Sense Motive, Knowledge (nobility), Stealth.')],
           levels=[(1, 'Persuasive; renown'), (2, 'lethal grace: Weapon Finesse (bonus)'), (3, 'Weapon Focus (rapier); loyal aid'),
                   (4, 'cunning feint'), (5, 'Sinister Reputation; ' + APP5 + '; many guises'), (6, 'stalker sense'),
                   (7, 'Dazzling Display; quick change'), (8, 'hide in plain sight'), (9, 'Shadows of Fear; great renown'),
                   (10, 'mockery: Antagonize (bonus)'), (11, 'Shatter Defenses; ' + APP11 + '; everyman'), (12, 'evasive'),
                   (13, 'Masked Symbol; incredible renown'), (14, 'throat jab'), (15, 'Improved Critical (rapier); celebrity discount'),
                   (16, 'steely resolve'), (17, 'Great Fortitude; ' + APP17 + '; any guise'), (18, 'inspired vigilante'),
                   (19, 'Iron Will; immediate change'), (20, 'instant plan; The Boss (capstone): your network made real')],
           items=[('[[Headband of Alluring Charisma]]', 'every social skill and DC'), ('[[Hat of Disguise]]', 'quick covers'),
                  ('[[Ring of Mind Shielding]]', 'nobody reads you'), ('[[Belt of Incredible Dexterity]]', 'attack and AC')],
           weak=['The renown chain needs a home city: in a travelling campaign half these talents sit idle.',
                 'Lowest combat output of the paths; you are the party\'s face and scout first.'],
           eitr='Weapon Finesse is removed (anyone uses Dex with a rapier); lethal grace keeps its damage bonus (ASK YOUR GM). Social feats are '
                'untouched.',
           ask=[ask['races'], ask['leadership'], ask['eitr']], classes=VG)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Brute', rating=3, tags=['unarmed', 'Large', 'archetype'],
           pitch='A gentle citizen who becomes a hulking monster: Large in vigilante identity, vigilante level as BAB there, monk unarmed damage '
                 'from heavy punches, and reach for Vicious Stomp and attacks of opportunity.',
           online='2nd (heavy punches); strong at 5th (+1 melee), 8th (awesome blow) and 13th (+2).',
           round='Round 1: you change (or the danger forces you): Large, reach, monk-size fists. Round 2+: full attack unarmed with Power Attack; '
                 'foes knocked prone by awesome blow provoke Vicious Stomp. When the fight ends, make your Will save so you don\'t turn on allies.',
           build=[('Race', '[[Half-Orc]] (+2 Str; orc ferocity).'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 16, Int 10, Wis 12, Cha 8. Increases to Str.'),
                  ('Archetype', '[[Brute]]: replaces specialization and vengeance strike. Improved Unarmed Strike free; no martial weapons or '
                                'medium armor; good Fort, poor Ref and Will; limited hours in brute form and fatigue afterwards.'),
                  ('Weapon', 'Unarmed strikes; an [[Amulet of Mighty Fists]] for enhancement.'),
                  ('Feats', '[[Toughness]], [[Power Attack]], [[Weapon Focus]] (unarmed strike), [[Dragon Style]], [[Vicious Stomp]], [[Cleave]], '
                            '[[Critical Focus]], [[Improved Critical]], [[Iron Will]], [[Staggering Critical]].'),
                  ('Talents', 'Heavy punches, scale surroundings, [[Vigilante\'s Reflexes]], awesome blow, [[Shadow\'s Speed]], total '
                              'destruction, [[Steely Resolve]], [[Favored Maneuver]], [[Another Day]], [[Surprise Strike]]. Social: '
                              '[[Social Grace]], [[Safe House]], [[Quick Change]].'),
                  ('Skills', 'Intimidate, Acrobatics, Climb, Perception, Craft or Profession (your social identity).')],
           levels=[(1, 'Toughness; Improved Unarmed Strike (bonus); social grace (Craft)'), (2, 'heavy punches (monk damage)'),
                   (3, 'Power Attack; safe house'), (4, 'scale surroundings'), (5, 'Weapon Focus (unarmed strike); brute form +1; ' + APP5 + '; case the joint'),
                   (6, 'vigilante\'s reflexes: Combat Reflexes (bonus)'), (7, 'Dragon Style; quick change'), (8, 'awesome blow'),
                   (9, 'Vicious Stomp; hidden magic'), (10, 'shadow\'s speed'), (11, 'Cleave; ' + APP11 + '; ancestral enlightenment'),
                   (12, 'total destruction: Throw Anything (bonus)'), (13, 'Critical Focus; brute form +2; immediate change'),
                   (14, 'steely resolve'), (15, 'Improved Critical (unarmed strike); skill familiarity'),
                   (16, 'favored maneuver: Improved Bull Rush (bonus)'), (17, 'Iron Will; ' + APP17 + '; many guises'),
                   (18, 'another day'), (19, 'Staggering Critical; brute form +3; always prepared'),
                   (20, 'surprise strike; tear them apart (replaces vengeance strike)')],
           items=[('[[Amulet of Mighty Fists]]', 'unarmed enhancement'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'your Will is now poor'), ('[[Bracers of Armor]]', 'AC without armor that tears')],
           weak=['Poor Will save and a forced, painful change in danger; you may attack allies when the fight ends.',
                 'Mundane armor and clothes tear when you grow; buy magic items, which resize.'],
           eitr='Improved Unarmed Strike becomes Unarmed Combatant; Power Attack is gone (Risky Strike is free): take Dragon Style at 3rd. '
                'Weapon Focus covers the whole close group, unarmed strike included.',
           ask=[ask['brute'], ask['eitr']], classes=VG)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Gunmaster', rating=3, tags=['ranged', 'firearm', 'archetype'],
           pitch='A masked gunfighter: all firearms, a battered pistol and gunsmithing at 1st, +1 to +4 with firearms, gunmaster initiative, '
                 'deadeye shots against touch AC and lightning reload. Very cheap under the Gambit firearm rule.',
           online='4th (gunmaster initiative and nimble); strong at 5th (+1 firearms), 12th (lightning reload).',
           round='Round 1: gunmaster initiative and Quick Draw: draw and shoot first. Round 2+: full attack with the pistol (Rapid Reload, '
                 'alchemical cartridges), Rapid Shot and Deadly Aim. Use deadeye for touch AC at long range.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 19 (17 + 2), Con 14, Int 12, Wis 12, Cha 13. Increases to Dex.'),
                  ('Archetype', '[[Gunmaster]]: replaces specialization and unshakable (nimble +1 dodge AC from 4th instead). No martial '
                                'weapons or medium armor.'),
                  ('Weapon', '[[Pistol]] and alchemical cartridges; a [[Chain Shirt]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Reload]], [[Rapid Shot]], [[Deadly Aim]], [[Weapon Focus]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Improved Precise Shot]], [[Toughness]], [[Improved Initiative]].'),
                  ('Talents', '[[Unexpected Strike]], gunmaster initiative, deadeye, [[Shadow\'s Speed]], [[Steely Resolve]], lightning '
                              'reload, [[Strike the Unseen]], [[Surprise Strike]], [[Inspired Vigilante]], death\'s shot.'),
                  ('Skills', 'Perception, Stealth, Intimidate, Disguise, Sense Motive, Craft (alchemy) for cartridges.')],
           levels=[(1, 'Point-Blank Shot, Precise Shot; gunsmith, battered pistol; case the joint'),
                   (2, 'unexpected strike: Quick Draw (bonus)'), (3, 'Rapid Reload (pistol); always prepared'),
                   (4, 'gunmaster initiative; nimble +1'), (5, 'Rapid Shot; firearms +1; ' + APP5 + '; many guises'), (6, 'deadeye'),
                   (7, 'Deadly Aim; quick change'), (8, 'shadow\'s speed'), (9, 'Weapon Focus (pistol); firearms +2; hidden magic'),
                   (10, 'steely resolve; nimble +2'), (11, 'Improved Critical (pistol); ' + APP11 + '; ancestral enlightenment'),
                   (12, 'lightning reload'), (13, 'Critical Focus; firearms +3; immediate change'), (14, 'strike the unseen: Blind-Fight and Improved Blind-Fight (bonus); the talent adds greater blind-fight at 16th'),
                   (15, 'Improved Precise Shot; skill familiarity'), (16, 'surprise strike; nimble +3'),
                   (17, 'Toughness; firearms +4; ' + APP17 + '; safe house'), (18, 'inspired vigilante'),
                   (19, 'Improved Initiative; social grace (Intimidate)'), (20, 'death\'s shot; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack and AC'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Boots of Speed]]', 'one more shot')],
           weak=['Misfires and reloading: without grit or the gunslinger\'s deeds, a broken gun is a lost round (quick clear is once a day).',
                 'No specialization: no hidden strike and 3/4 BAB.'],
           eitr='Precise Shot comes first; Deadly Aim is gone (Risky Strike is free, but it excludes touch attacks, ASK YOUR GM). Rapid Reload '
                'for firearms needs a ruling.',
           ask=[ask['eitr']], classes=VG)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Iron Shield', rating=4, tags=['melee', 'shield', 'defense'],
           pitch='Sword and board on an avenger: shield of fury gives Improved Shield Bash and counts as Two-Weapon Fighting for the shield '
                 'feats, combat skill buys Shield Slam and Shield Master, and heavy training puts you in full plate.',
           online='6th (Shield Slam); strong at 8th (full plate, Weapon Specialization) and 12th (Shield Master).',
           round='Round 1: close with the leader. Round 2+: full attack with longsword and shield bash; each bash that hits can bull rush the foe '
                 'away (Shield Slam), into an ally\'s reach. From 12th, no two-weapon penalties on the shield. Dazzling Display and Shatter '
                 'Defenses keep foes flat-footed.',
           build=[('(B)', 'On this page, (B) means the avenger\'s full BAB (vigilante level) meets that feat\'s BAB prerequisite; it is not a bonus feat.'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. Increases to Str.'),
                  ('Specialization', 'Avenger. No archetype.'),
                  ('Weapon', '[[Longsword]] and a [[Heavy Shield]] (with the [[Bashing]] ability later); a [[Breastplate]], then [[Full Plate]].'),
                  ('Feats', '[[Power Attack]], [[Shield Focus]], [[Toughness]], [[Dazzling Display]], [[Shatter Defenses]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Cornugon Smash]], [[Staggering Critical]], [[Great Fortitude]], [[Iron Will]].'),
                  ('Talents', '[[Shield of Fury]], [[Signature Weapon]], [[Combat Skill]] (three times), [[Heavy Training]], [[Armor Skin]], '
                              '[[Mad Rush]], [[Unkillable]], [[Vigilante\'s Reflexes]]. Social: [[Social Grace]], [[Renown]], [[Quick Change]].'),
                  ('Skills', 'Intimidate, Perception, Sense Motive, Diplomacy, Disguise.')],
           levels=[(1, 'Power Attack (B), Shield Focus (B); social grace (Diplomacy)'),
                   (2, 'shield of fury: Improved Shield Bash (bonus)'), (3, 'Toughness; renown'),
                   (4, 'signature weapon: Weapon Focus (longsword) (bonus)'), (5, 'Dazzling Display; ' + APP5 + '; loyal aid'),
                   (6, 'shield of fury (talent) counts as Two-Weapon Fighting with a shield; combat skill: Shield Slam (bonus)'),
                   (7, 'Shatter Defenses (B); quick change'),
                   (8, 'heavy training: Heavy Armor Proficiency (bonus); Weapon Specialization (longsword) (bonus: signature weapon)'),
                   (9, 'Improved Critical (longsword) (B); safe house'), (10, 'armor skin'),
                   (11, 'Critical Focus (B); ' + APP11 + '; great renown'), (12, 'combat skill: Shield Master (bonus)'),
                   (13, 'Cornugon Smash; immediate change'), (14, 'mad rush'), (15, 'Staggering Critical (B); many guises'),
                   (16, 'unkillable: Diehard (bonus)'), (17, 'Great Fortitude; ' + APP17 + '; incredible renown'),
                   (18, 'vigilante\'s reflexes: Combat Reflexes (bonus)'), (19, 'Iron Will; ancestral enlightenment'),
                   (20, 'combat skill: Bashing Finish (bonus); Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Bashing]] heavy shield', 'shield damage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Cloak of Resistance]]', 'Fortitude'), ('[[Mithral]] full plate', 'move and sneak in it')],
           weak=['Two attack streams to enchant (sword and shield) on one budget.',
                 'Heavy armor and Stealth don\'t mix: armor skin removes the penalty for light and medium only (heavy training extends it).'],
           eitr='Power Attack is gone (Risky Strike is free); Shield Focus also gives +4 AC against ranged attacks, and Shield Slam and Shield '
                'Master are unchanged. Two-Weapon Fighting needs Dex 15, but shield of fury still counts it.',
           ask=[ask['eitr']], classes=VG)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Spider', rating=4, tags=['two-weapon', 'control', 'wildsoul'],
           pitch='An arachnid wildsoul stalker with two short swords: stalker sense free at 2nd, sticky webs that glue foes in place from 6th, '
                 'and two-weapon hidden strikes against flat-footed or flanked foes. Later you swing from web to web across the city.',
           online='2nd (heightened senses); strong at 6th (shoot webs), 8th (hide in plain sight) and 9th (Improved Two-Weapon Fighting).',
           round='Round 1: you always act in the surprise round; open on an unaware foe with both blades. Round 2+: web a dangerous foe (a '
                 'tanglefoot effect, DC on Con), then full attack flanked or feinted foes for d4 hidden strike dice on every hit. From 10th, '
                 'mighty ambush drops a foe for a coup de grace.',
           build=[('Race', '[[Hobgoblin]] (+2 Dex, +2 Con; +4 Stealth).'),
                  ('Scores', 'Str 12, Dex 19 (17 + 2), Con 16 (14 + 2), Int 10, Wis 10, Cha 14. Increases to Dex.'),
                  ('Specialization', 'Stalker, with the [[Wildsoul]] archetype (arachnid course): heightened senses, shoot webs, web specialist '
                                     'and web master replace the vigilante talents at 2nd, 6th, 12th and 18th.'),
                  ('Weapon', 'Two [[Short Sword]]s and a [[Chain Shirt]].'),
                  ('Feats', '[[Two-Weapon Fighting]], [[Weapon Focus]], [[Double Slice]], [[Outflank]], [[Improved Two-Weapon Fighting]], '
                            '[[Shadows of Fear]], [[Two-Weapon Defense]], [[Greater Two-Weapon Fighting]], [[Improved Critical]], '
                            '[[Critical Focus]].'),
                  ('Talents', '[[Lethal Grace]], [[Hide in Plain Sight]], [[Mighty Ambush]], [[Cunning Feint]], [[Evasive]], [[Throat Jab]]. '
                              'Social: [[Case the Joint]], [[Many Guises]], [[Quick Change]], [[Safe House]].'),
                  ('Skills', 'Stealth, Climb, Acrobatics, Perception, Disable Device, Disguise.')],
           levels=[(1, 'Two-Weapon Fighting; hidden strike 1d8; case the joint'), (2, 'heightened senses: stalker sense (archetype)'),
                   (3, 'Weapon Focus (short sword); safe house'), (4, 'lethal grace: Weapon Finesse (bonus)'),
                   (5, 'Double Slice; ' + APP5 + '; many guises'), (6, 'shoot webs (3 + Con a day); uncanny dodge'),
                   (7, 'Outflank; quick change'), (8, 'hide in plain sight'), (9, 'Improved Two-Weapon Fighting; hidden magic'),
                   (10, 'mighty ambush'), (11, 'Shadows of Fear; ' + APP11 + '; ancestral enlightenment'),
                   (12, 'web specialist (climb 30 ft., web ropes); improved uncanny dodge'), (13, 'Two-Weapon Defense; immediate change'),
                   (14, 'cunning feint'), (15, 'Greater Two-Weapon Fighting; skill familiarity'), (16, 'evasive'),
                   (17, 'Improved Critical (short sword); ' + APP17 + '; social grace (Bluff)'), (18, 'web master (swing at your speed)'),
                   (19, 'Critical Focus; beginner\'s luck'), (20, 'throat jab; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Belt of Incredible Dexterity]]', 'attack, AC, Stealth'), ('[[Belt of Physical Might]]', 'Dex and Con (web DCs)'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Ring of Protection]]', 'AC')],
           weak=['Two weapons to enchant, and d4 hidden strike dice outside ambushes.',
                 'Shooting webs openly in your social identity is a –10 Disguise check.'],
           eitr='Improved Two-Weapon Fighting is removed: Greater Two-Weapon Fighting (Dex 15, BAB +6) gives every off-hand attack at 9th, '
                'saving a feat. Weapon Finesse is removed (short swords are light weapons anyone uses with Dex).',
           ask=[ask['races'], ask['eitr']], classes=VG)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Magical Child', rating=3, tags=['caster', 'summoner', 'familiar'],
           pitch='A whimsical transformation hero with an animal guide: unchained summoner spells (summon monster, haste, slow, black tentacles) '
                 'on a vigilante, a familiar that grows into an improved familiar and shares your appearance abilities, and a flashy '
                 'transformation sequence.',
           online='1st (summon monster I and grease); strong at 7th (haste, slow) and 10th (black tentacles, greater invisibility).',
           round='Round 1: summon monster or a control spell (grease, glitterdust, slow, black tentacles). Round 2+: buff the party (haste), keep '
                 'the summons fighting, and aid allies with team player. Your familiar uses your startling and stunning appearance.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 10, Dex 14, Con 14, Int 10, Wis 12, Cha 19 (17 + 2). Increases to Cha.'),
                  ('Archetype', '[[Magical Child]]: replaces specialization and the vigilante talents at 4th, 8th, 10th, 14th and 16th. '
                                'Casts as an unchained summoner (Cha); transformation sequence is free. No medium armor.'),
                  ('Weapon', 'A light crossbow and spells; a [[Chain Shirt]].'),
                  ('Feats', '[[Combat Casting]], [[Improved Initiative]], [[Toughness]], [[Spell Focus]], [[Augment Summoning]], '
                            '[[Greater Spell Focus]], [[Great Fortitude]], [[Iron Will]], [[Lightning Reflexes]], [[Spell Penetration]], '
                            '[[Skill Focus]].'),
                  ('Talents', '[[Team Player]], [[Steely Resolve]], [[Shadow\'s Speed]], [[Inspired Vigilante]], [[Instant Plan]]. Social: '
                              '[[Social Grace]], [[Quick Change]], [[Immediate Change]], [[Renown]].'),
                  ('Skills', 'Spellcraft, Knowledge (arcana), Knowledge (planes), Diplomacy, Bluff, Disguise.')],
           levels=[(1, 'Combat Casting, Improved Initiative; animal guide (familiar); spells: grease, summon monster I; social grace (Diplomacy)'),
                   (2, 'team player: Swift Aid (bonus)'), (3, 'Toughness; the familiar becomes an improved familiar; renown'),
                   (4, 'spells: glitterdust, invisibility'), (5, 'Spell Focus (conjuration); familiar\'s ' + APP5 + '; loyal aid'),
                   (6, 'steely resolve'), (7, 'Augment Summoning; spells: haste, slow; quick change'), (9, 'Greater Spell Focus (conjuration); familiar can change shape; case the joint'),
                   (10, 'spells: black tentacles, greater invisibility'), (11, 'Great Fortitude; ' + APP11 + ' through the familiar; many guises'),
                   (12, 'shadow\'s speed'), (13, 'Iron Will; spells: teleport, baleful polymorph; immediate change'),
                   (15, 'Lightning Reflexes; hidden magic'), (16, 'spells: plane shift, greater heroism'),
                   (17, 'Spell Penetration; ' + APP17 + ' through the familiar; ancestral enlightenment'), (18, 'inspired vigilante'),
                   (19, 'Skill Focus (Diplomacy); skill familiarity'), (20, 'instant plan; Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Headband of Alluring Charisma]]', 'spells and DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['A summoner\'s list without the eidolon: fewer spells known than a full caster, and you replenish slots only after an hour with '
                 'your familiar.', 'Transformation sequence is loud and bright: changing in secret takes planning.'],
           eitr='No change: the feats this path uses are untouched by EitR.',
           ask=[ask['spells']], classes=VG)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Night Falcon', rating=4, tags=['melee', 'flight', 'wildsoul'],
           pitch='A falconine wildsoul avenger with a glaive: perfect fall at 2nd, a 40-foot fly speed at 12th, and a deadly dive at 18th that '
                 'adds up to 20d6 damage to one strike. Reach and Combat Reflexes control the ground until you take to the air.',
           online='1st (Power Attack, reach); strong at 12th (fly 40 ft.) and 18th (deadly dive).',
           round='Rounds 1 to 11: a reach avenger: Power Attack, attacks of opportunity with Combat Reflexes, Lunge for more reach. From 12th, fly '
                 'over the battle and dive on spellcasters; from 18th, a deadly dive from 100 ft. adds 20d6 to one hit (Reflex for half if you '
                 'miss).',
           build=[('(B)', 'On this page, (B) means the avenger\'s full BAB (vigilante level) meets that feat\'s BAB prerequisite; it is not a bonus feat.'),
                  ('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 10, Wis 12, Cha 12. Increases to Str.'),
                  ('Specialization', 'Avenger, with the [[Wildsoul]] archetype (falconine course): soft landing, eagle eye, take to the air and '
                                     'deadly dive replace the vigilante talents at 2nd, 6th, 12th and 18th.'),
                  ('Weapon', '[[Glaive]] (reach) and a [[Breastplate]].'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Toughness]], [[Lunge]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Dreadful Carnage]], [[Staggering Critical]], [[Great Fortitude]], [[Blinding Critical]].'),
                  ('Talents', '[[Signature Weapon]], [[Shield of Blades]], [[Combat Skill]], [[Mad Rush]], [[Vigilante\'s Reflexes]], '
                              '[[Sweeping Strike]]. Social: [[Case the Joint]], [[Many Guises]], [[Quick Change]].'),
                  ('Skills', 'Perception (eagle eye), Fly, Intimidate, Acrobatics, Stealth.')],
           levels=[(1, 'Power Attack (B), Combat Reflexes; case the joint'), (2, 'soft landing: perfect fall (archetype)'),
                   (3, 'Furious Focus (B); always prepared'), (4, 'signature weapon: Weapon Focus (glaive) (bonus)'),
                   (5, 'Toughness; ' + APP5 + '; many guises'), (6, 'eagle eye (+1/2 level on visual Perception)'),
                   (7, 'Lunge (B); quick change'),
                   (8, 'shield of blades: Power Attack swapped for Iron Will (bonus); Weapon Specialization (glaive) (bonus: signature weapon)'),
                   (9, 'Improved Critical (glaive) (B); hidden magic'), (10, 'combat skill: Step Up (bonus)'),
                   (11, 'Critical Focus (B); ' + APP11 + '; ancestral enlightenment'), (12, 'take to the air (fly 40 ft., good)'),
                   (13, 'Dreadful Carnage (B); immediate change'), (14, 'mad rush'), (15, 'Staggering Critical (B); skill familiarity'),
                   (16, 'vigilante\'s reflexes: Combat Reflexes already taken, swapped for Lightning Reflexes (bonus); two more attacks of opportunity a round'), (17, 'Great Fortitude; ' + APP17 + '; safe house'),
                   (18, 'deadly dive'), (19, 'Blinding Critical (B); social grace (Diplomacy)'),
                   (20, 'sweeping strike: Cleave and Great Cleave (bonus); Perfect Body, Flawless Mind (capstone)')],
           items=[('[[Belt of Giant Strength]]', 'attack and damage'), ('[[Cloak of Resistance]]', 'Fortitude'),
                  ('[[Winged Boots]]', 'flight before 12th'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Wings show only in your vigilante identity, and openly flying in your social identity gives –10 on Disguise.',
                 'Deadly dive is a full-round action that provokes: dive on the isolated caster, not into a crowd.'],
           eitr='Power Attack and Furious Focus are gone (Risky Strike is free): take Toughness and Lunge earlier. Shield of blades grants a '
                'removed feat (ASK YOUR GM).',
           ask=[ask['eitr']], classes=VG)
