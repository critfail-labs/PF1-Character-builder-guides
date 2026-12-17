"""Fighter tome: weapon groups, weapon training, advanced weapon training and advanced armor training.

Group contents are from Reference files/classes/fighter-weapons.md; option notes from fighter-adv-weapon-training.md and
fighter-adv-armor-training.md; the two feats that grant the options from their feat text in builder-ref.
"""


def training(g, ask):
    c = g.chapter('Weapon and Armor Training', 'Weapon groups, the 23 advanced weapon training and 12 advanced armor training options',
                  key='training')
    c.bottom('Put your first weapon training on the group of your main weapon: heavy blades or polearms for two-handed melee, bows for an '
             'archer. The best advanced options are [[Weapon Specialist]] (your weapon feats cover the whole group), [[Warrior Spirit]] (your '
             'own enhancement bonus), [[Trained Initiative]] and [[Armor Specialization]]. You get them through the [[Advanced Weapon Training]] '
             'and [[Advanced Armor Training]] feats.')
    c.h('How you get the options')
    c.table(['Feat', 'Prerequisites', 'Limit'], [
        ['[[Advanced Weapon Training]]', 'Fighter 5, weapon training (weapon master: fighter 4)',
         'One option per feat, applied to a group you already chose for weapon training. At most once per 5 fighter levels (a weapon master\'s '
         'bonus-feat copies don\'t count).'],
        ['[[Advanced Armor Training]]', 'Fighter 3, armor training', 'One option per feat. At most once per 3 fighter levels.'],
    ], [0.25, 0.3, 0.45], small=False)
    c.callout('warn', f'ASK YOUR GM #{ask["trade"]}: trading training for options',
              'Some tables also let a fighter take an advanced option in place of a weapon training or armor training increase. That rule is '
              'not in the reference files used for this tome, so this guide assumes the feats above are the only way. Ask your GM before you '
              'plan around it.')
    c.h('Weapon groups')
    c.p('Weapon training, and many feats and options, work on a fighter weapon group. A weapon in two groups counts for both. The main '
        'weapons below are from the group lists in the reference files.', 'small')
    c.table(['Group', 'Main weapons', 'Who uses it'], [
        ['**Blades, heavy**', 'Greatsword, falchion, bastard sword, longsword, scimitar, katana, elven curve blade, Hidden Dueling School dueling sword',
         'Two-handed fighters, one-handed duelists, Dervish Dance (scimitar)'],
        ['**Polearms**', 'Glaive, guisarme, halberd, ranseur, bardiche, naginata, lucerne hammer', 'Reach and trip fighters, Polearm Master'],
        ['**Spears**', 'Longspear, spear, lance, trident, javelin, boar spear', 'Reach, mounted lancers (lance), Phalanx Soldier'],
        ['**Hammers**', 'Earth breaker, warhammer, greatclub, heavy and light mace, club', 'Two-handed fighters, Foehammer'],
        ['**Axes**', 'Greataxe, battleaxe, dwarven waraxe, handaxe, throwing axe, mattock', 'Two-handed fighters, dwarves and half-orcs'],
        ['**Bows**', 'Composite longbow and shortbow, longbow, shortbow', 'Archers'],
        ['**Crossbows**', 'Light, heavy and hand crossbows, repeating crossbows', 'Crossbowman'],
        ['**Blades, light**', 'Rapier, short sword, kukri, dagger, sickle, starknife, wakizashi', 'Dex duelists, two-weapon fighters'],
        ['**Close**', 'Light and heavy shield (bash), spiked gauntlet, cestus, unarmed strike, punching dagger', 'Shield bashers, Brawler and '
         'Unarmed Fighter archetypes'],
        ['**Flails**', 'Spiked chain, whip, heavy flail, morningstar, nunchaku, dire flail', 'Trip and disarm fighters'],
        ['**Double**', 'Two-bladed sword, orc double axe, dwarven urgrosh, quarterstaff, dire flail', 'Two-weapon fighters with one weapon'],
        ['**Thrown**', 'Javelin, dagger, throwing axe, starknife, chakram, light hammer, net', 'Thrown-weapon fighters'],
        ['**Monk**', 'Unarmed strike, sai, kama, nunchaku, temple sword, quarterstaff', 'Unarmed and monk-weapon builds'],
        ['**Tribal**', 'Club, dagger, greatclub, handaxe, spear, shortspear, shields, unarmed strike', 'Tribal Fighter'],
        ['**Natural**, **Firearms**, **Siege engines**', 'Natural attacks; guns; siege weapons', 'Savage Warrior; gunslinging fighters; '
         'siege campaigns'],
    ], [0.18, 0.5, 0.32], small=False)
    c.h('Advanced weapon training')
    c.p('Each option applies to one weapon group you have weapon training in, unless it says otherwise. A weapon master applies it only to his '
        'chosen weapon and can\'t take Weapon Specialist.', 'small')
    c.rated('awt', f'''
5 | Weapon Specialist | Pick as many weapon feats (Weapon Focus, Weapon Specialization, Improved Critical and the like) as your weapon training bonus: they count for every legal weapon in the group. Your glaive feats also cover the guisarme and the bardiche. | lvl=5
5 | Warrior Spirit | Spiritual energy (1 + weapon training bonus a day): spend 1 to give your weapon an enhancement bonus equal to your weapon training bonus (max +5 total), or trade some of it for a weapon special ability. Saves a fortune on weapon upgrades. | lvl=5
4 | Trained Initiative | Add your weapon training bonus to initiative while you hold or can draw a weapon from the group; with [[Quick Draw]], draw it free as part of the initiative check. | lvl=5
4 | Trained Grace | With Weapon Finesse (Dex to attack, Str to damage), double your weapon training bonus on damage. For a finesse fighter who still adds Str. | lvl=5
4 | Fighter's Reflexes | Add your weapon training bonus to Reflex saves (not while flat-footed or denied Dex). Shores up a weak save. | lvl=5
4 | Armed Bravery | Add your bravery bonus to all Will saves, and the DC to demoralize you rises by twice your bravery. Needs bravery, so not for most archetypes. | lvl=5
4 | Focused Weapon | One weapon you have Weapon Focus with deals the warpriest's sacred weapon damage, using fighter level. Turns a light or Small weapon into a big die. | lvl=5
3 | Fighter's Finesse | Weapon Finesse works with every melee weapon in the group, even ones that normally can't be finessed. Needs Weapon Finesse. | lvl=5
3 | Combat Maneuver Defense | Your weapon training bonus applies to CMD against every combat maneuver while wielding the group. | lvl=5
3 | Dazzling Intimidation | Weapon training bonus on Intimidate, demoralize as a move action, and [[Dazzling Display]] as a standard action. | lvl=5
3 | Defensive Weapon Training | +1 shield bonus to AC (+2 when your training reaches +4), plus half your weapon's enhancement bonus. For a two-handed fighter with no shield. | lvl=5
3 | Effortless Dual-Wielding | One-handed weapons in the group count as light for two-weapon penalties. Two longswords at the light-weapon penalty. | lvl=5
3 | Weapon Mastery | A weapon mastery feat as a bonus feat (you must meet its prerequisites). | lvl=5
3 | Fighter's Stamina | [[Combat Stamina]] as a bonus feat (or Extra Stamina if you have it). Stamina is an optional Unchained system. | lvl=5; ask={ask["stamina"]}
3 | Fighter's Tactics | All allies count as having your teamwork feats for your own bonuses (they get nothing unless they have them). Makes teamwork feats solo feats. | lvl=5
2 | Trained Throw | Thrown weapons with Dex to attack and Str to damage: double your weapon training bonus on damage. | lvl=5
2 | Versatile Training | Use your BAB in place of ranks in two skills tied to the group; take it up to twice. | lvl=5
2 | Abundant Tactics | Add your weapon training bonus to the daily uses of combat feats such as [[Stunning Fist]]. | lvl=5
2 | Inspiring Confidence | A swift action, weapon training bonus times a day: an ally gets a new save against fear. | lvl=5
2 | Item Mastery | An item mastery feat as a bonus feat that works with any magic weapon you wield. | lvl=5
2 | Weapon Sacrifice | Redirect damage that would drop you or an adjacent ally onto your weapon. | lvl=5
2 | Knockout Training | No penalty for nonlethal damage with lethal weapons in the group, and extra nonlethal damage. | lvl=5
1 | Combat Competence | Lowers the penalty for weapons you aren't proficient with. A fighter is proficient with every martial weapon already. | lvl=5
''', sort=True)
    c.h('Advanced armor training')
    c.p('A fighter in light armor gets less from the armor options (most scale with the armor\'s weight); an archer in a mithral breastplate still '
        'wants Armor Specialization.', 'small')
    c.rated('aat', '''
5 | Armor Specialization | Add 1/4 fighter level to the armor bonus of one type of armor (max +3 light, +4 medium, +5 heavy). The best AC option. | lvl=3
4 | Armored Juggernaut | DR 1/— in heavy armor, rising with level and armor weight (DR 3/— in heavy at 11th); +5 at 19th with armor mastery. Stacks with adamantine armor. | lvl=3
4 | Critical Deflection | +2 AC against critical confirmation rolls (rising to +6 at 19th) in armor or with a shield. | lvl=3
3 | Armored Master | An armor mastery or shield mastery feat as a bonus feat (you must meet its prerequisites). | lvl=3
3 | Unmoving | Bonus to CMD against one maneuver (not sunder), +1 to +3 by armor weight, rising to +7 in heavy armor at 19th. Mithral gives 1 less. | lvl=3
3 | Adaptable Training | Use your BAB in place of ranks in one skill: Acrobatics, Climb, Intimidate, Ride, Swim and others. A Ride or Intimidate fighter's pick. | lvl=3
2 | Armored Confidence | +1 to +3 Intimidate by armor weight, rising by 1 every 4 levels from 7th. | lvl=3
2 | Steel Headbutt | An extra helm headbutt at BAB –5 in a full attack in medium or heavy armor. | lvl=3
2 | Quick Donning | Put on and take off armor much faster. Good for a campaign with ambushes at night. | lvl=3
2 | Armored Sprint | [[Run]] as a bonus feat; run in heavy armor as if it were medium. | lvl=3
2 | Armored Sacrifice | Redirect damage that would drop you or an adjacent ally onto your armor or shield. | lvl=3
1 | Master Armorer | Use your BAB in place of ranks in Craft (armor). | lvl=3
''', sort=True)
