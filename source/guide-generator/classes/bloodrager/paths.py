"""Bloodrager tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Bloodrager: full BAB (+6 at 6th, +11 at 11th, +16 at 16th). Feats at odd levels (a human adds one at 1st); bloodline feats at 6th, 9th, 12th,
15th and 18th, written "(bonus: bloodline feat)" because the build's checks skip them; their prerequisites were checked by hand. Ability
increases at 4th, 8th, 12th, 16th and 20th. Spells: 1st level from 4th, 2nd from 7th, 3rd from 10th, 4th from 13th. Every array costs 25 points
(checked by the build). Bloodline and archetype facts are from their texts in builder-ref.
"""

R = [['Bloodrager', 20]]
STD = 'Str 19 (17 + 2), Dex 14, Con 14, Int 8, Wis 12, Cha 12'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fifteen ways to play a bloodrager, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, bloodline, archetype, feats, spells and items, then a level table. Use it with the rated '
        'chapters: every name links to its rating. Paths assume 25-point buy and official rules; scores include racial modifiers. Feats marked '
        '"(bonus: bloodline feat)" come from your bloodline list and still need their prerequisites. The teal EitR line says what changes if your '
        'table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Abyssal Brute', rating=5, tags=['melee', 'two-handed', 'default'],
           pitch='The simplest strong bloodrager. A greatsword, Power Attack, and the abyssal bloodline: claws at 1st, and from 4th you grow Large '
                 'every time you rage, with no spell and no slot. At 12th your rage gives +2 more Str. Big, fast, and hard to stop.',
           online='1st (Power Attack and bloodrage); strong at 4th (Large every rage), 7th (Blood Armor) and 11th (greater bloodrage).',
           round='Round 1: enter bloodrage (a free action) and grow Large with demonic bulk, then charge or step in and attack. Cast '
                 '[[Shield]] or [[Blood Armor]] only if you can\'t reach a foe yet. Round 2+: full attack. From 11th, greater bloodrage puts '
                 '[[Blood Armor]] or [[Mirror Image]] on you as you rage, so you charge on round 1.',
           build=[('Race', '[[Human]] (a bonus feat, +1 round of bloodrage per level as the favored class bonus) or [[Half-Orc]].'),
                  ('Scores', STD + '. Increases to Str.'),
                  ('Bloodline', '[[Abyssal Bloodline|Abyssal]]. Bonus feats from its list: Intimidating Prowess, Toughness, Cleave, Great '
                                'Fortitude, Improved Sunder.'),
                  ('Archetype', 'None, or [[Primalist]] (path 3) if you want pounce.'),
                  ('Feats', 'The two-handed column of the feat plans: [[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Arcane '
                            'Strike]], [[Blooded Arcane Strike]], [[Improved Critical]], [[Raging Brutality]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Mirror Image]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); claws'), (3, 'Improved Initiative; blood sanctuary'),
                   (4, 'Demonic bulk: Large every rage; Shield and Long Arm; Str +1'), (5, 'Arcane Strike'),
                   (6, 'Intimidating Prowess (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor and False Life; DR 1/—'),
                   (8, 'Resistance 5 to acid, cold and fire'), (9, 'Improved Critical (greatsword); Toughness (bonus: bloodline feat)'),
                   (10, 'Haste'), (11, 'Iron Will; greater bloodrage (Blood Armor each rage)'),
                   (12, 'Cleave (bonus: bloodline feat); abyssal bloodrage (+2 Str)'), (13, 'Raging Brutality; Stoneskin'),
                   (15, 'Critical Focus; Great Fortitude (bonus: bloodline feat)'), (16, 'Demonic aura'), (17, 'Staggering Critical'),
                   (18, 'Improved Sunder (bonus: bloodline feat)'), (19, 'Improved Iron Will'), (20, 'Mighty bloodrage')],
           items=[('+1 [[Furious]] greatsword', 'acts as +3 in every rage'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Mithral]] breastplate', 'AC with a light-armor feel'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Runestone of Power]]', 'one more Blood Armor a day')],
           weak=['Weak Will and Reflex outside a rage, and a –4 AC penalty from 12th.', 'Large size doesn\'t fit every corridor.',
                 '[[Enlarge Person]] doesn\'t stack with demonic bulk, so don\'t learn it.'],
           eitr='Power Attack is removed (Risky Strike is free), so the 1st-level feats become Furious Focus (a GM call) and Improved Initiative. '
                'Cleave needs only Str 13 and BAB +1. The bloodline list\'s Improved Bull Rush and Improved Sunder become Powerful Maneuvers if '
                'your GM uses the sorcerer swap table.',
           ask=[ask['eitr']], classes=R)

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Spell-Breaker', rating=5, tags=['melee', 'reach', 'anti-caster'],
           pitch='The arcane bloodline turns your rage into a buff package: blur or protection from arrows from 4th, and haste or displacement '
                 'from 8th, every time you rage, with no slot. A glaive and Combat Reflexes punish anyone near you, and from 12th enemy casters '
                 'who fail to cast defensively provoke from you.',
           online='4th (arcane bloodrage); strong at 8th (haste every rage) and 12th (Spellbreaker and caster\'s scourge).',
           round='Round 1: rage and choose blur (or protection from arrows against archers), and from 8th haste too. Step to put foes in your '
                 '10-ft. reach. Round 2+: full attack, and take every attack of opportunity. Stand next to the enemy caster.',
           build=[('Race', '[[Human]] or [[Half-Orc]].'),
                  ('Scores', STD + '. Increases to Str.'),
                  ('Bloodline', '[[Arcane Bloodline|Arcane]]. It counts bloodrager levels as fighter levels for Disruptive and Spellbreaker.'),
                  ('Archetype', 'None.'),
                  ('Feats', 'The spell-breaker column of the feat plans: [[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Arcane '
                            'Strike]], [[Disruptive]], [[Blooded Arcane Strike]], [[Step Up]], [[Stand Still]], [[Spellbreaker]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Mirror Image]], [[Stoneskin]]. You get haste from '
                             'the bloodline, so skip the spell.')],
           levels=[(1, 'Power Attack, Combat Reflexes (human)'), (3, 'Furious Focus'), (4, 'Arcane bloodrage (blur); Shield and Long Arm'),
                   (5, 'Arcane Strike'), (6, 'Disruptive (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor and False Life'),
                   (8, 'Greater arcane bloodrage (haste)'), (9, 'Step Up; Improved Initiative (bonus: bloodline feat)'),
                   (10, 'Mirror Image'), (11, 'Stand Still; greater bloodrage (Blood Armor each rage)'),
                   (12, 'Spellbreaker (bonus: bloodline feat); caster\'s scourge'), (13, 'Improved Critical (glaive); Stoneskin'),
                   (15, 'Critical Focus; Iron Will (bonus: bloodline feat)'), (16, 'True arcane bloodrage (form of the dragon I)'),
                   (17, 'Staggering Critical'), (18, 'Quick Draw (bonus: bloodline feat)'), (19, 'Improved Iron Will'),
                   (20, 'Caster\'s bane; mighty bloodrage')],
           items=[('+1 [[Furious]] glaive', 'reach and rage damage'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves against the casters you hunt'), ('[[Ring of Protection]]', 'AC')],
           weak=['A reach weapon can\'t hit adjacent foes; carry a backup weapon or take Long Arm.', 'Disruptive and Spellbreaker do nothing '
                 'against monsters without spells.'],
           eitr='Power Attack is removed (Risky Strike is free). Stand Still is removed (the hamstring maneuver replaces it): take Lunge or Iron '
                'Will at 11th.', ask=[ask['eitr']], classes=R)

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Pouncing Primalist', rating=5, tags=['melee', 'two-handed', 'pounce'],
           pitch='A primalist trades weak bloodline powers for rage powers. With the celestial bloodline you keep angelic attacks and the strong '
                 '16th and 20th-level powers, and spend the 4th, 8th and 12th on the beast totem line: claws, natural armor, and pounce at '
                 '12th, a full attack with your greatsword at the end of every charge.',
           online='1st; strong at 12th (pounce) and 16th (angelic protection).',
           round='Round 1: rage and charge. From 12th the charge ends in a full attack. Round 2+: full attack, or charge the next foe and full '
                 'attack again.',
           build=[('Race', '[[Half-Orc]] or [[Human]].'),
                  ('Scores', STD + '.'),
                  ('Bloodline', '[[Celestial Bloodline|Celestial]]: good-aligned attacks and +1d6 against evil outsiders at 1st. Bonus feats '
                                'from its list: Improved Initiative, Iron Will, Dodge, Mobility, Weapon Focus.'),
                  ('Archetype', '[[Primalist]]: two rage powers in place of the 4th, 8th and 12th-level bloodline powers.'),
                  ('Rage powers', 'Lesser beast totem and reckless abandon at 4th, beast totem and increased damage reduction at 8th, greater '
                                  'beast totem and come and get me at 12th (see [[ch:rage-powers]]).'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Arcane Strike]], [[Blooded Arcane Strike]], [[Improved Critical]], '
                            '[[Critical Focus]], [[Raging Brutality]].'),
                  ('Spells', '[[Shield]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack (half-orc: no second feat); angelic attacks'), (3, 'Furious Focus'),
                   (4, 'Lesser beast totem and reckless abandon (rage powers); Shield'), (5, 'Arcane Strike'),
                   (6, 'Improved Initiative (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor and False Life'),
                   (8, 'Beast totem and increased damage reduction (rage powers)'),
                   (9, 'Improved Critical (greatsword); Iron Will (bonus: bloodline feat)'), (10, 'Haste'),
                   (11, 'Critical Focus; greater bloodrage'), (12, 'Greater beast totem (pounce) and come and get me; Dodge (bonus: bloodline feat)'),
                   (13, 'Raging Brutality; Stoneskin'), (15, 'Staggering Critical; Mobility (bonus: bloodline feat)'),
                   (16, 'Angelic protection'), (17, 'Improved Iron Will'), (18, 'Weapon Focus (greatsword) (bonus: bloodline feat)'),
                   (19, 'Great Fortitude'), (20, 'Ascension; mighty bloodrage')],
           items=[('+1 [[Furious]] greatsword', 'every hit of the pounce'), ('[[Belt of Giant Strength]]', 'damage'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Amulet of Natural Armor]]', 'AC')],
           weak=['Pounce needs a clear charge lane.', 'Come and get me gives foes +4 to hit and damage you: use it when you can take it.',
                 f'Which rage power list you use is Ask Your GM #{ask["primalist"]}.'],
           eitr='Power Attack is removed (Risky Strike is free), and Furious Focus and Raging Brutality become GM calls.',
           ask=[ask['primalist'], ask['eitr']], classes=R)

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Dragon Disciple', rating=4, tags=['natural attacks', 'multiclass', 'flight'],
           pitch='A draconic bloodrager who enters the dragon disciple at 6th. By official FAQ the prestige levels raise your draconic bloodline '
                 'powers, so you reach your 20th-level power at character 20 anyway, and you pick up Str, Con, natural armor, a bite and seven '
                 'levels of bloodrager spells on the way. The price: you stop at bloodrager 10, so you never get greater bloodrage, and your bloodrage, DR and bloodline feats stay at 10th-level values.',
           online='1st (claws); strong at 8th (breath weapon), 12th (wings and energy claws) and 16th (dragon form).',
           round='Round 1: rage (your claws come out, and from dragon disciple 2nd so does the bite) and close in, or breathe on a group. '
                 'Round 2+: full attack with two claws and a bite.',
           build=[('Race', '[[Human]]. Learn Draconic with a Linguistics rank or a bonus language.'),
                  ('Scores', 'Str 19 (17 + 2), Dex 12, Con 14, Int 10, Wis 10, Cha 14. The prestige class adds Str and Con.'),
                  ('Bloodline', '[[Draconic Bloodline|Draconic]]: pick a dragon for its energy and breath shape.'),
                  ('Classes', 'Bloodrager 5, [[Dragon Disciple]] 10, bloodrager 5. Knowledge (arcana) 5 ranks by 5th.'),
                  ('Feats', '[[Power Attack]], [[Improved Natural Attack]] (claw), [[Eldritch Claws]], [[Rending Claws]], [[Multiattack]], '
                            '[[Critical Focus]], [[Improved Critical]] (claw).'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Pouncing Fury]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Iron Will (human); claws'), (3, 'Toughness'), (4, 'Draconic resistance; Shield and Long Arm'),
                   (5, 'Improved Natural Attack (claw)'), (6, 'Dragon disciple 1: natural armor +1'),
                   (7, 'Dragon disciple 2: bite, Str +2; Eldritch Claws; Improved Initiative (bonus: dragon disciple feat)'),
                   (8, 'Breath weapon (bloodline power level 8); 2nd-level spells: Pouncing Fury'), (9, 'Rending Claws'),
                   (10, 'Blind-Fight (bonus: dragon disciple feat)'), (11, 'Multiattack'),
                   (12, 'Dragon wings and energy claws (bloodline power level 12); 3rd-level spells: Haste'),
                   (13, 'Critical Focus; Great Fortitude (bonus: dragon disciple feat)'), (15, 'Improved Critical (claw); dragon form'),
                   (16, 'Back to bloodrager 6; 4th-level spells: Stoneskin; dragon form as a bloodline power'),
                   (17, 'Staggering Critical'), (19, 'Improved Iron Will'), (20, 'Bloodrager 10; power of wyrms')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on every natural attack'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Alluring Charisma]]', 'spells')],
           weak=['No greater bloodrage or mighty bloodrage, and BAB 3/4 for ten levels.', 'Dragon disciple has no armor proficiency; you keep your '
                 'bloodrager proficiencies.'],
           eitr='Power Attack is removed (Risky Strike is free); take Eldritch Claws or Toughness in its place.',
           multiclass='Bloodrager 5 / Dragon Disciple 10 / Bloodrager 5. Seven dragon disciple levels advance bloodrager spells.',
           sequence=[['Bloodrager', 5], ['Dragon Disciple', 10], ['Bloodrager', 5]],
           classes=[['Bloodrager', 10], ['Dragon Disciple', 10]], ask=[ask['caster']])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Reach Controller', rating=4, tags=['melee', 'reach', 'control'],
           pitch='The aberrant bloodline gives +5 ft. reach from 4th, so a glaive threatens 15 ft. Combat Reflexes and Stand Still turn that '
                 'into a wall nothing walks through, and critical hits stagger.',
           online='4th (abnormal reach); strong at 9th (Stand Still) and 11th (greater bloodrage).',
           round='Round 1: rage and step so that foes must cross your reach to get to the party. Round 2+: full attack on anything in reach; '
                 'stop anything that moves past with Stand Still.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '.'),
                  ('Bloodline', '[[Aberrant Bloodline|Aberrant]]. Bonus feats from its list: Improved Initiative, Iron Will, Great Fortitude, '
                                'Improved Unarmed Strike, Improved Grapple.'),
                  ('Feats', '[[Power Attack]], [[Combat Reflexes]], [[Furious Focus]], [[Arcane Strike]], [[Blooded Arcane Strike]], [[Stand '
                            'Still]], [[Lunge]], [[Improved Critical]], [[Staggering Critical]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Combat Reflexes (human); staggering strike'), (3, 'Furious Focus'),
                   (4, 'Abnormal reach; Shield and Long Arm'), (5, 'Arcane Strike'), (6, 'Improved Initiative (bonus: bloodline feat)'),
                   (7, 'Blooded Arcane Strike; Blood Armor and False Life'), (8, 'Immune to sickened and nauseated'),
                   (9, 'Stand Still; Iron Will (bonus: bloodline feat)'), (10, 'Haste'), (11, 'Lunge; greater bloodrage'),
                   (12, 'Great Fortitude (bonus: bloodline feat); unusual anatomy'), (13, 'Improved Critical (glaive); Stoneskin'),
                   (15, 'Critical Focus; Improved Unarmed Strike (bonus: bloodline feat)'), (17, 'Staggering Critical'),
                   (18, 'Improved Grapple (bonus: bloodline feat)'), (19, 'Improved Iron Will'), (20, 'Aberrant form')],
           items=[('+1 [[Furious]] glaive', 'reach'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['A reach weapon can\'t hit adjacent foes; your own reach from the bloodline helps with a backup weapon.',
                 'Stand Still needs your attacks of opportunity; flying foes ignore your wall.'],
           eitr='Power Attack and Stand Still are removed: use Risky Strike and the hamstring maneuver, and take Iron Will at 9th instead.',
           ask=[ask['eitr']], classes=R)

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Spelleater', rating=4, tags=['melee', 'tank', 'healing'],
           pitch='Fast healing in place of DR. A spelleater heals 1 a round in a rage from 2nd, rising to 6, and burns spare slots for 1d8 per '
                 'level as a swift action. The verdant bloodline adds its own fast healing (plus part of the spelleater\'s, up to your Cha bonus) '
                 'and natural armor. You walk out of every fight.',
           online='2nd (fast healing); strong at 5th (spell eating) and 8th (botanical plasticity reach).',
           round='Round 1: rage and attack. Round 2+: full attack. When hurt, burn a slot with spell eating as a swift action. After the fight, '
                 'stay raging a few rounds to heal if you have rounds to spare.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 13, Con 15, Int 8, Wis 12, Cha 14. Con 15 for Raging Vitality; Cha 14 sets how much fast '
                             'healing stacks.'),
                  ('Bloodline', '[[Verdant Bloodline|Verdant]]. Bonus feats from its list: Toughness, Endurance, Diehard, Great Fortitude.'),
                  ('Archetype', '[[Spelleater]]: loses uncanny dodge, improved uncanny dodge and DR.'),
                  ('Feats', '[[Power Attack]], [[Raging Vitality]], [[Furious Focus]], [[Arcane Strike]], [[Blooded Arcane Strike]], '
                            '[[Raging Brutality]], [[Improved Critical]].'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[False Life]], [[Blood Armor]], [[Haste]], [[False Life, Greater|greater false life]].')],
           levels=[(1, 'Power Attack, Raging Vitality (human); verdant growth'), (2, 'Blood of life (fast healing)'), (3, 'Furious Focus'),
                   (4, 'Oaken skin; Shield and Enlarge Person'), (5, 'Arcane Strike; spell eating'), (6, 'Toughness (bonus: bloodline feat)'),
                   (7, 'Blooded Arcane Strike; False Life and Blood Armor'), (8, 'Botanical plasticity'),
                   (9, 'Improved Initiative; Endurance (bonus: bloodline feat)'), (10, 'Haste'), (11, 'Iron Will; greater bloodrage'),
                   (12, 'Diehard (bonus: bloodline feat); verdant call'), (13, 'Raging Brutality; greater false life'),
                   (15, 'Improved Critical (greataxe); Great Fortitude (bonus: bloodline feat)'), (16, 'Nature\'s thorns'),
                   (17, 'Critical Focus'), (19, 'Improved Iron Will')],
           items=[('+1 [[Furious]] greataxe', 'damage'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Runestone of Power]]', 'one more slot to eat'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No uncanny dodge: you can be caught flat-footed and flanked.', 'Fast healing works only while you rage, and rounds run out.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus and Raging Brutality become GM calls.', ask=[ask['eitr']], classes=R)

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Steelblood', rating=3, tags=['melee', 'tank', 'heavy armor'],
           pitch='Full plate with no spell failure for bloodrager spells, armor training from 5th, and blood deflection from 7th: burn a slot after '
                 'an attack roll to turn a hit into a miss. The elemental (fire) bloodline adds fire strikes, fire resistance 10 and +30 ft. land '
                 'speed at 8th to make up for the armor.',
           online='1st (heavy armor); strong at 7th (blood deflection) and 8th (fire speed).',
           round='Round 1: rage, use elemental strikes as a swift action, and attack. Round 2+: full attack. Save slots for blood deflection '
                 'against the biggest hits.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 19 (17 + 2), Dex 13, Con 14, Int 8, Wis 13, Cha 13. Dex 13 is enough in full plate.'),
                  ('Bloodline', '[[Elemental Bloodline|Elemental]] (fire). Bonus feats from its list: Improved Initiative, Weapon Focus, Cleave, '
                                'Great Fortitude, Dodge.'),
                  ('Archetype', '[[Steelblood]]: loses fast movement, both uncanny dodges and DR.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Iron Will]], [[Arcane Strike]], [[Blooded Arcane Strike]], [[Improved '
                            'Critical]], [[Critical Focus]], [[Raging Brutality]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); heavy armor; elemental strikes'), (3, 'Iron Will'),
                   (4, 'Fire resistance 10; Shield and Long Arm'), (5, 'Arcane Strike; armor training'),
                   (6, 'Improved Initiative (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; blood deflection; Blood Armor and False Life'),
                   (8, '+30 ft. land speed'), (9, 'Improved Critical (greatsword); Weapon Focus (greatsword) (bonus: bloodline feat)'),
                   (10, 'Haste'), (11, 'Critical Focus; greater bloodrage'), (12, 'Cleave (bonus: bloodline feat); power of the elements'),
                   (13, 'Raging Brutality; Stoneskin'), (15, 'Staggering Critical; Great Fortitude (bonus: bloodline feat)'),
                   (16, 'Elemental form'), (17, 'Improved Iron Will'), (18, 'Dodge (bonus: bloodline feat)'), (19, 'Toughness')],
           items=[('[[Mithral]] full plate', 'less check penalty and more Dex'), ('+1 [[Furious]] greatsword', 'damage'),
                  ('[[Runestone of Power]]', 'more slots for blood deflection'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No uncanny dodge or DR.', 'Heavy armor is expensive at low levels and slows you without the fire bloodline.'],
           eitr='Power Attack is removed (Risky Strike is free); Weapon Focus covers a whole weapon group.', ask=[ask['eitr']], classes=R)

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Urban Bloodrager', rating=4, tags=['melee', 'skills', 'face'],
           pitch='A controlled bloodrage: +4 to Str (or Dex or Con, split in steps of 2) with no AC penalty and full use of your skills, so you can '
                 'talk, sneak and fight. Adopted magic adds a bard or magus spell to your list at 7th and every 3 levels: blur, displacement, '
                 'dimension door and freedom of movement. The destined bloodline adds luck to AC and saves.',
           online='1st; strong at 7th (blur, adopted) and 11th (greater bloodrage with blur).',
           round='Round 1: rage with the bonus where you need it (Str to hit hard, Con when you are hurt). Round 2+: full attack. Out of combat, '
                 'you are the party\'s face: Diplomacy and Knowledge (local) are class skills.',
           build=[('Race', '[[Human]] or [[Half-Elf]].'),
                  ('Scores', STD + '.'),
                  ('Bloodline', '[[Destined Bloodline|Destined]]. Bonus feats from its list: Weapon Focus, Intimidating Prowess, Endurance, '
                                'Diehard, Lightning Reflexes.'),
                  ('Archetype', '[[Urban Bloodrager]]: loses shield proficiency, blood sanctuary and DR.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Improved Initiative]], [[Arcane Strike]], [[Blooded Arcane Strike]], '
                            '[[Improved Critical]], [[Critical Focus]].'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]], plus the adopted spells '
                             '[[Blur]] (7th), [[Displacement]] (10th), [[Dimension Door]] (13th), [[Freedom of Movement]] (16th).')],
           levels=[(1, 'Power Attack, Furious Focus (human); destined strike'), (3, 'Improved Initiative; restrained magic'),
                   (4, 'Fated bloodrager (+1 luck); Shield and Enlarge Person'), (5, 'Arcane Strike'),
                   (6, 'Weapon Focus (greatsword) (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor; adopted: blur'),
                   (8, 'Certain strike'), (9, 'Improved Critical (greatsword); Intimidating Prowess (bonus: bloodline feat)'),
                   (10, 'Haste; adopted: displacement'), (11, 'Iron Will; greater bloodrage (blur each rage)'),
                   (12, 'Endurance (bonus: bloodline feat); defy death'), (13, 'Critical Focus; Stoneskin; adopted: dimension door'),
                   (15, 'Staggering Critical; Diehard (bonus: bloodline feat)'), (16, 'Unstoppable; adopted: freedom of movement'),
                   (17, 'Improved Iron Will'), (18, 'Lightning Reflexes (bonus: bloodline feat)'), (19, 'Toughness')],
           items=[('+1 [[Furious]] greatsword', 'damage'), ('[[Belt of Physical Might]]', 'Str and Con'),
                  ('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Alluring Charisma]]', 'social skills and spells')],
           weak=['No DR and no +2 Will in a rage.', 'No shields.'],
           eitr='Power Attack is removed (Risky Strike is free); Weapon Focus covers a whole weapon group.',
           ask=[ask['urban'], ask['eitr']], classes=R)

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Bloodrider', rating=3, tags=['mounted', 'companion', 'charger'],
           pitch='A lance, a horse and a rage. The bloodrider\'s feral mount arrives at 5th (at bloodrager level –4) and gets +2 Str while you '
                 'rage, and from 9th your personal spells and bloodline resistances cover it too. The celestial bloodline puts Mounted Combat and '
                 'Ride-By Attack on your bonus feat list.',
           online='5th (the mount and Spirited Charge); strong at 9th (blood bond).',
           round='Round 1: rage and make a mounted charge with Ride-By Attack and Spirited Charge (triple damage with a lance). Round 2+: charge '
                 'again, or full attack if the foe is adjacent.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '. Ranks in Ride from 1st.'),
                  ('Bloodline', '[[Celestial Bloodline|Celestial]]. Bonus feats from its list: Improved Initiative, Weapon Focus, Dodge, '
                                'Mobility, Iron Will.'),
                  ('Archetype', '[[Bloodrider]]: loses fast movement, both uncanny dodges and the 9th-level bloodline feat.'),
                  ('Feats', '[[Mounted Combat]], [[Power Attack]], [[Ride-By Attack]], [[Spirited Charge]], [[Arcane Strike]], [[Blooded Arcane '
                            'Strike]], [[Improved Critical]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Mounted Combat, Power Attack (human)'), (3, 'Ride-By Attack'), (4, 'Shield and Long Arm'),
                   (5, 'Spirited Charge; feral mount (horse)'), (6, 'Improved Initiative (bonus: bloodline feat)'),
                   (7, 'Arcane Strike; Blood Armor and False Life'), (8, 'Conviction'), (9, 'Blooded Arcane Strike; blood bond'),
                   (10, 'Haste'), (11, 'Improved Critical (lance); greater bloodrage'), (12, 'Dodge (bonus: bloodline feat); wings of heaven'),
                   (13, 'Critical Focus; Stoneskin'), (15, 'Staggering Critical; Weapon Focus (lance) (bonus: bloodline feat)'),
                   (16, 'Angelic protection'), (17, 'Toughness'), (18, 'Iron Will (bonus: bloodline feat)'), (19, 'Improved Iron Will')],
           items=[('+1 [[Furious]] lance', 'charge damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves'),
                  ('Barding for the mount', 'its AC')],
           weak=['Indoors and in dungeons the mount is a liability.', 'The mount runs four levels behind; a horse is fragile early.'],
           eitr='Power Attack is removed (Risky Strike is free). Mounted Combat, Ride-By Attack and Spirited Charge are unchanged.',
           classes=R)

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Crossblooded Juggernaut', rating=4, tags=['melee', 'two-handed', 'buffs'],
           pitch='Abyssal and arcane at once: claws, Large every rage from 4th, and haste every rage from 8th, all with no slot. The cost is –2 '
                 'on Will saves and no Will bonus in a rage, so Iron Will comes early.',
           online='4th (demonic bulk); strong at 8th (haste every rage) and 12th (abyssal bloodrage).',
           round='Round 1: rage, grow Large and take haste, then charge. Round 2+: full attack with the extra hasted attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '.'),
                  ('Bloodlines', '[[Abyssal Bloodline|Abyssal]] and [[Arcane Bloodline|Arcane]]: abyssal claws at 1st, demonic bulk at 4th, '
                                 'greater arcane bloodrage (haste) at 8th, abyssal bloodrage at 12th.'),
                  ('Archetype', f'[[Crossblooded Rager]]. Ask Your GM #{ask["crossblood"]} covers taking greater arcane bloodrage without the '
                                'lower arcane power.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Iron Will]], [[Arcane Strike]], [[Blooded Arcane Strike]], [[Improved '
                            'Critical]], [[Raging Brutality]].'),
                  ('Spells', '[[Shield]], [[Long Arm]], [[Blood Armor]], [[Mirror Image]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Furious Focus (human); abyssal claws'), (3, 'Iron Will'), (4, 'Demonic bulk; Shield and Long Arm'),
                   (5, 'Arcane Strike'), (6, 'Improved Initiative (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor'),
                   (8, 'Greater arcane bloodrage (haste)'), (9, 'Improved Critical (greatsword); Toughness (bonus: bloodline feat)'),
                   (10, 'Mirror Image'), (11, 'Improved Iron Will; greater bloodrage'),
                   (12, 'Abyssal bloodrage; Cleave (bonus: bloodline feat)'), (13, 'Raging Brutality; Stoneskin'),
                   (15, 'Critical Focus; Combat Reflexes (bonus: bloodline feat)'), (17, 'Staggering Critical'),
                   (18, 'Great Fortitude (bonus: bloodline feat)'), (19, 'Lightning Reflexes')],
           items=[('+1 [[Furious]] greatsword', 'damage'), ('[[Cloak of Resistance]]', 'Will above all'), ('[[Belt of Giant Strength]]', 'damage')],
           weak=['–2 Will always and no rage bonus: charm and domination are your nightmare.', 'Some powers build on lower ones you skip.'],
           eitr='Power Attack is removed (Risky Strike is free); Furious Focus and Raging Brutality become GM calls.',
           ask=[ask['crossblood'], ask['eitr']], classes=R)

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Greenrager', rating=3, tags=['summoner', 'melee'],
           pitch='Summon nature\'s ally I to IV as bonus spells known, and from 9th every creature you summon gets +4 Str and Con (+6 at 11th). '
                 'With Augment Summoning on top, your summons hit hard. The fey bloodline gives quickling haste every rage at 12th.',
           online='6th (summon nature\'s ally I); strong at 9th (furious summoning) and 12th (haste every rage).',
           round='Before the fight or round 1: summon (a 1-round casting time). Then rage and fight beside your summons.',
           build=[('Race', '[[Human]].'),
                  ('Scores', 'Str 18 (16 + 2), Dex 14, Con 14, Int 8, Wis 10, Cha 15. More Cha for more slots.'),
                  ('Bloodline', '[[Fey Bloodline|Fey]]. Bloodline feats from 12th: Step Up, Combat Reflexes, Dodge.'),
                  ('Archetype', '[[Greenrager]]: loses blood sanctuary and the bloodline feats at 6th and 9th.'),
                  ('Feats', '[[Power Attack]], [[Spell Focus]] (conjuration), [[Augment Summoning]], [[Arcane Strike]], [[Furious Focus]], '
                            '[[Superior Summoning]].'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[Blood Armor]], [[Haste]], [[Stoneskin]], plus the summon spells.')],
           levels=[(1, 'Power Attack, Spell Focus (conjuration) (human)'), (3, 'Augment Summoning; unfettered fury'),
                   (4, 'Leaping charger; Shield and Enlarge Person'), (5, 'Arcane Strike'), (6, 'Summon nature\'s ally I'),
                   (7, 'Furious Focus; Blood Armor; summon nature\'s ally II'), (8, 'Blurring movement'), (9, 'Furious summoning'),
                   (10, 'Haste; summon nature\'s ally III'), (11, 'Improved Critical (greatsword)'),
                   (12, 'Quickling bloodrage; Step Up (bonus: bloodline feat)'), (13, 'Superior Summoning; Stoneskin; summon nature\'s ally IV'),
                   (15, 'Critical Focus; Combat Reflexes (bonus: bloodline feat)'), (17, 'Iron Will'), (18, 'Dodge (bonus: bloodline feat)'),
                   (19, 'Improved Iron Will')],
           items=[('[[Headband of Alluring Charisma]]', 'more slots'), ('+1 [[Furious]] greatsword', 'damage'),
                  ('[[Runestone of Power]]', 'one more summon')],
           weak=['Summons take a round to cast and slow play.', 'Few feats left for your own fighting.'],
           eitr='Power Attack is removed (Risky Strike is free). Spell Focus and Augment Summoning are unchanged.',
           ask=[ask['summons'], ask['eitr']], classes=R)

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Blood Conduit', rating=3, tags=['grappler', 'touch spells'],
           pitch='Grab a foe and pour a touch spell into it. From 5th, a successful grapple, trip, bull rush, reposition or unarmed strike lets '
                 'you cast a bloodrager touch spell on that foe as a swift action, with no touch attack. The aberrant bloodline adds reach and '
                 'staggering criticals.',
           online='5th (spell conduit); strong at 7th (Frigid Touch through grapples) and 11th.',
           round='Round 1: rage and grapple (Improved Grapple, so no attack of opportunity). On a success, cast [[Shocking Grasp]] or [[Frigid '
                 'Touch]] as a swift action. Round 2+: keep the grapple, damage, and deliver another touch spell.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '. Light or no armor for spell conduit.'),
                  ('Bloodline', '[[Aberrant Bloodline|Aberrant]]. Bonus feats from its list plus the blood conduit\'s: Combat Reflexes, Improved '
                                'Initiative, Great Fortitude, Improved Bull Rush, Iron Will.'),
                  ('Archetype', '[[Blood Conduit]]: loses fast movement, both uncanny dodges and indomitable will.'),
                  ('Feats', '[[Improved Unarmed Strike]], [[Improved Grapple]] (free), [[Power Attack]], [[Arcane Strike]], [[Greater Grapple]], '
                            '[[Blooded Arcane Strike]].'),
                  ('Spells', '[[Shocking Grasp]], [[Mage Armor]], [[Frigid Touch]], [[False Life]], [[Vampiric Touch]], [[Calcific Touch]].')],
           levels=[(1, 'Improved Unarmed Strike (human), Improved Grapple (bonus: contact specialist)'), (3, 'Power Attack'),
                   (4, 'Abnormal reach; Shocking Grasp and Mage Armor'), (5, 'Arcane Strike; spell conduit'),
                   (6, 'Combat Reflexes (bonus: bloodline feat)'), (7, 'Greater Grapple; Frigid Touch and False Life'),
                   (9, 'Blooded Arcane Strike; Improved Initiative (bonus: bloodline feat)'), (10, 'Vampiric Touch'),
                   (11, 'Toughness; greater bloodrage (False Life each rage)'), (12, 'Great Fortitude (bonus: bloodline feat)'),
                   (13, 'Raging Brutality; Calcific Touch'), (14, 'Reflexive conduit'),
                   (15, 'Lightning Reflexes; Improved Bull Rush (bonus: bloodline feat)'), (17, 'Critical Focus'),
                   (18, 'Iron Will (bonus: bloodline feat)'), (19, 'Improved Iron Will')],
           items=[('[[Amulet of Mighty Fists]]', 'unarmed strikes'), ('Bracers of armor', 'AC with no armor'),
                  ('[[Belt of Giant Strength]]', 'grapple checks'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Only touch spells, and few slots.', 'Light or no armor only for spell conduit; no uncanny dodge.'],
           eitr='Improved Unarmed Strike and Improved Grapple merge into Unarmed Combatant; Power Attack is removed. Agree how contact '
                'specialist\'s list changes.', ask=[ask['eitr']], classes=R)

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Vestige Weapon Master', rating=3, tags=['melee', 'two-handed', 'fighter feats'],
           pitch='The vestige bloodline counts bloodrager levels as fighter levels for Weapon Specialization, Greater Weapon Focus and Greater '
                 'Weapon Specialization, so a bloodrager gets the fighter\'s weapon line. Ancient tactics adds +1 to flanking and cover bonuses for '
                 'you and nearby allies from 4th.',
           online='6th (Weapon Specialization); strong at 9th and 12th.',
           round='Round 1: rage and move to flank with an ally. Round 2+: full attack.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '.'),
                  ('Bloodline', '[[Vestige Bloodline|Vestige]]. Bonus feats from its list: Weapon Specialization, Greater Weapon Focus, Greater '
                                'Weapon Specialization, Iron Will, Combat Casting.'),
                  ('Feats', '[[Power Attack]], [[Weapon Focus]], [[Furious Focus]], [[Arcane Strike]], [[Blooded Arcane Strike]], [[Improved '
                            'Critical]], [[Raging Brutality]].'),
                  ('Spells', '[[Shield]], [[Enlarge Person]], [[Blood Armor]], [[False Life]], [[Haste]], [[Stoneskin]].')],
           levels=[(1, 'Power Attack, Weapon Focus (greatsword) (human); warrior\'s discipline'), (3, 'Furious Focus'),
                   (4, 'Ancient tactics; Shield and Enlarge Person'), (5, 'Arcane Strike'),
                   (6, 'Weapon Specialization (greatsword) (bonus: bloodline feat)'), (7, 'Blooded Arcane Strike; Blood Armor and False Life'),
                   (8, 'Legacy style: one style feat while raging'),
                   (9, 'Improved Critical (greatsword); Greater Weapon Focus (greatsword) (bonus: bloodline feat)'), (10, 'Haste'),
                   (11, 'Critical Focus; greater bloodrage'),
                   (12, 'Greater Weapon Specialization (greatsword) (bonus: bloodline feat); war\'s memory'), (13, 'Raging Brutality; Stoneskin'),
                   (15, 'Staggering Critical; Iron Will (bonus: bloodline feat)'), (16, 'Legacy conduit'), (17, 'Improved Iron Will'),
                   (18, 'Combat Casting (bonus: bloodline feat)'), (19, 'Toughness'), (20, 'Call to arms')],
           items=[('+1 [[Furious]] greatsword', 'damage'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['The vestige powers are support-flavored; your damage comes from feats.', 'Legacy style costs a slot if you don\'t meet the '
                 'style feat\'s prerequisites, and then lasts only a round per slot level.'],
           eitr='Power Attack is removed (Risky Strike is free). Weapon Focus and the weapon line cover a whole weapon group.',
           ask=[ask['eitr']], classes=R)

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Draconic Claws', rating=4, tags=['natural attacks', 'pounce', 'flight'],
           pitch='The single-class dragon. Claws at 1st, natural armor and energy resistance at 4th, a breath weapon at 8th, energy claws and '
                 'wings at 12th, and dragon form at 16th, with greater and mighty bloodrage on top. Pouncing Fury lets the claws reach a full '
                 'attack on a charge.',
           online='1st (two claws); strong at 8th (breath weapon), 12th (wings, +1d6 energy claws) and 16th (dragon form).',
           round='Round 1: rage (claws out, wings from 12th), then charge, or breathe on a group first if three foes line up. Round 2+: full '
                 'attack with both claws. With [[Pouncing Fury]] up, a charge becomes a full attack.',
           build=[('Race', '[[Human]], or [[Half-Orc]].'),
                  ('Scores', STD + '. Increases to Str.'),
                  ('Bloodline', '[[Draconic Bloodline|Draconic]]: red or gold for fire and a cone breath, blue or bronze for a line. Bonus '
                                'feats from its list: Improved Initiative, Great Fortitude, Blind-Fight, Cleave, Skill Focus (Fly).'),
                  ('Archetype', 'None. Primalist trades bloodline powers for rage powers, which cuts the dragon out of this build.'),
                  ('Feats', 'The claws column of the feat plans: [[Power Attack]], [[Improved Natural Attack]] (claw), [[Eldritch Claws]], '
                            '[[Rending Claws]], [[Critical Focus]], [[Improved Critical]] (claw).'),
                  ('Spells', '[[Enlarge Person]], [[Long Arm]], [[Pouncing Fury]], [[False Life]], [[Haste]], [[Stoneskin]]. Shield, resist '
                             'energy, fly and fear come free from the bloodline.')],
           levels=[(1, 'Power Attack, Iron Will (human); claws 1d6'), (3, 'Toughness'),
                   (4, 'Draconic resistance; claws count as magic; Enlarge Person and Long Arm; Str +1'),
                   (5, 'Improved Natural Attack (claw)'), (6, 'Improved Initiative (bonus: bloodline feat)'),
                   (7, 'Eldritch Claws; Pouncing Fury and False Life; DR 1/—'),
                   (8, 'Breath weapon; claws 1d8; resistance 10'), (9, 'Rending Claws; Great Fortitude (bonus: bloodline feat)'),
                   (10, 'Haste'), (11, 'Critical Focus; greater bloodrage'),
                   (12, 'Blind-Fight (bonus: bloodline feat); dragon wings and +1d6 energy on claws'),
                   (13, 'Improved Critical (claw); Stoneskin'), (15, 'Staggering Critical; Cleave (bonus: bloodline feat)'),
                   (16, 'Dragon form; breath twice a day; natural armor +4'), (17, 'Bleeding Critical'),
                   (18, 'Skill Focus (Fly) (bonus: bloodline feat)'), (19, 'Improved Iron Will'),
                   (20, 'Power of wyrms; mighty bloodrage')],
           items=[('[[Amulet of Mighty Fists]]', 'enhancement on both claws'), ('[[Belt of Giant Strength]]', 'attack and damage'),
                  ('[[Mithral]] breastplate', 'AC'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Two claws are fewer attacks than a weapon\'s iteratives until you add a bite or haste.', 'An amulet of mighty fists costs '
                 'more than a weapon of the same bonus.', 'The breath weapon is once a day until 16th.'],
           eitr='Power Attack is removed (Risky Strike is free); take Toughness or Eldritch Claws earlier. The bloodline list\'s Improved '
                'Initiative stays.',
           ask=[ask['eitr']], classes=R)

    # 15 --------------------------------------------------------------------------------------------
    c.path(name='The Fey Quickling', rating=3, tags=['melee', 'two-handed', 'critical'],
           pitch='A falchion and critical hits. Every critical you confirm makes the foe save or be confused, and the critical feats stack more '
                 'conditions on top. From 8th you blur whenever you move 10 feet, and from 12th every bloodrage gives you haste with no spell.',
           online='9th (Improved Critical); strong at 12th (haste each rage) and 13th (Staggering Critical).',
           round='Round 1: rage and charge (difficult terrain doesn\'t stop you from 4th). Round 2+: full attack. Use Dazzling Display when '
                 'foes are out of reach, so Shatter Defenses leaves them flat-footed against you.',
           build=[('Race', '[[Human]].'),
                  ('Scores', STD + '. Increases to Str.'),
                  ('Bloodline', '[[Fey Bloodline|Fey]]. Bonus feats from its list: Dodge, Step Up, Mobility, Combat Reflexes, Lightning '
                                'Reflexes.'),
                  ('Archetype', 'None.'),
                  ('Feats', '[[Power Attack]], [[Furious Focus]], [[Weapon Focus]], [[Dazzling Display]], [[Shatter Defenses]], '
                            '[[Improved Critical]], [[Critical Focus]], [[Staggering Critical]].'),
                  ('Spells', '[[Enlarge Person]], [[Long Arm]], [[Blood Armor]], [[False Life]], [[Displacement]], [[Stoneskin]]. Entangle, '
                             'hideous laughter, haste and confusion come free from the bloodline.')],
           levels=[(1, 'Power Attack, Furious Focus (human); confusing critical'), (3, 'Weapon Focus (falchion)'),
                   (4, 'Leaping charger; Enlarge Person and Long Arm; Str +1'), (5, 'Dazzling Display'),
                   (6, 'Dodge (bonus: bloodline feat)'), (7, 'Shatter Defenses; Blood Armor and False Life'),
                   (8, 'Blurring movement'), (9, 'Improved Critical (falchion); Step Up (bonus: bloodline feat)'),
                   (10, 'Displacement'), (11, 'Critical Focus; greater bloodrage'),
                   (12, 'Mobility (bonus: bloodline feat); quickling bloodrage'), (13, 'Staggering Critical; Stoneskin'),
                   (15, 'Sickening Critical; Combat Reflexes (bonus: bloodline feat)'), (16, 'One with nature'),
                   (17, 'Raging Brutality'), (18, 'Lightning Reflexes (bonus: bloodline feat)'), (19, 'Bleeding Critical'),
                   (20, 'Fury of the fey; mighty bloodrage')],
           items=[('+1 keen falchion', 'threat range 15-20'), ('[[Belt of Giant Strength]]', 'damage'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Confusing critical needs a confirmed critical, so it is rare before 9th.', 'Confusion is mind-affecting, and many foes are '
                 'immune.', 'Blur and haste come late.'],
           eitr='Power Attack is removed (Risky Strike is free). Weapon Focus covers the heavy blades group. Dodge and Mobility are one feat, '
                'so the bloodline gives you a spare pick.',
           ask=[ask['eitr']], classes=R)
