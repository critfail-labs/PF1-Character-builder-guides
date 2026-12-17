"""Gunslinger tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses and class features from the Gunslinger class text
(text/classes.json); traits from text/traits.json.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A gunslinger shoots guns, and her shots hit touch AC: inside the first range increment a pistol or musket ignores armor, shields and '
        'natural armor, so she hits more often than any other weapon user. Gun training adds her Dexterity to damage from 5th level, and grit, '
        'a small pool refilled by critical hits and killing blows, powers deeds such as deadeye, dead shot and targeting. This tome is meant to be '
        'the one book you need to build any gunslinger: every class feature, all 21 deeds and the 4 dares, the firearm rules that make or break '
        'the class (reloading, misfires, cartridges), every gun with its Gambit price, all 23 archetypes, grit and firearm feats with plans to 20th, '
        'multiclassing and the Shieldmarshal, and fourteen Build Paths, from the pistolero and the musket master to a siege gunner, a bolt ace and '
        'two multiclass builds.',
        'is the earliest gunslinger level at which a single-classed gunslinger can take the option. For deeds it is the deed\'s level; for feats it '
        'comes from the prerequisites (a gunslinger has full BAB).',
        extra_assumptions=('**Firearms:** early firearms (pistol, musket, blunderbuss) are on sale at the normal price unless a line says otherwise. '
                           'Advanced firearms (revolver, rifle) need your GM\'s say-so. The Gambit prices (a tenth) are shown beside the RAW price.',))


def glance(g):
    c = g.chapter('The Gunslinger at a Glance', 'Who should play one, how a gunslinger wins fights, and which style to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d10', 'Full', 'Fort, Ref', '4 + Int', 'None', 'Dex, then Wis']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Ranged damage. Touch-AC shots hit almost every time, gun training adds Dex to damage, and deeds solve problems: deadeye '
                     'reaches touch AC at long range, targeting knocks prone or disarms, dead shot pours a full attack into one bullet.'],
        ['**Chassis**', 'd10 Hit Die, full BAB, good Fortitude and Reflex, 4 + Int skills. Proficient with simple and martial weapons, all '
                        'firearms and light armor. A battered gun and Gunsmithing at 1st, a combat or grit feat at 4th and every 4 levels.'],
        ['**Key abilities**', 'Dexterity for attack, damage (gun training), AC and Reflex. Wisdom sets your grit (the Mysterious Stranger uses '
                              'Charisma, the Siege Gunner Intelligence). Constitution next. Strength barely matters: guns add none.'],
        ['**Strengths**', 'The most reliable attacks in the game at short range, two good saves, nimble AC in light armor, and deeds that work '
                          'without spells. A pistol with Rapid Reload and alchemical cartridges reloads as a free action, so you full attack '
                          'like an archer.'],
        ['**Weaknesses**', 'Guns misfire and break, ammunition costs gold (unless your table uses the Gambit prices), you must stay within a '
                           'short range increment to hit touch AC, and reloading provokes. Grit is small: Wisdom 14 to 16 gives 2 or 3 points.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a gunslinger does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Pistol striker | A pistol, [[Rapid Reload]] and paper cartridges: a free-action reload, so a full attack every round at touch AC, with Dex to damage. The default gunslinger and the [[Pistolero]]'s home. | ref=no
5 | Musket sniper | A musket hits harder and reaches 40 ft. a range increment. The [[Musket Master]] reloads it as fast as a pistol. | ref=no
4 | Control shooter | Targeting (legs to knock prone, arms to disarm, head to confuse), startling shot and menacing shot. Best with a big grit pool. | ref=no
4 | Charismatic gunfighter | The [[Mysterious Stranger]] runs on Charisma: grit, damage from focused aim, and a face's skills from the same score. | ref=no
3 | Scatter and area damage | A blunderbuss or dragon pistol's cone, dragon's breath cartridges, the [[Scatter Gunner]], [[Firebrand]] and [[Siege Gunner]]. | ref=no
3 | Two-gun or sword and pistol | Two revolvers, or a blade and a gun. Two-weapon feats and reloading make it harder than it looks (Ask Your GM). | ref=no
3 | Armored gun | The [[Gun Tank]] wears heavy armor and trades the dodge deed and nimble for fortification-style defense. | ref=no
2 | Skill monkey or face | 4 + Int skills with Bluff, Intimidate, Perception and Sleight of Hand. Enough for a backup face, not a lead one. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Load every barrel. Check your gun is not broken (Gunsmithing restores one firearm a day in an hour). Keep paper '
                             'cartridges and silver and adamantine bullets ready.'],
        ['Round 1', 'Gunslinger initiative (+2, and a free draw with Quick Draw) usually lets you act first. Close to within one range increment of '
                    'your target, or spend grit on deadeye for a farther shot.'],
        ['Round 2+', 'Full attack at touch AC with Rapid Shot. Spend grit on targeting, dead shot or startling shot when the fight needs a trick; '
                     'keep 1 point to hold the deeds that need only 1 grit (gunslinger initiative, lightning reload, evasive).'],
        ['After the fight', 'Restore a broken gun, recover what grit you can only through crits and kills tomorrow, and buy or craft ammunition.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Dexterity first, Wisdom for grit, Constitution next', key='abilities')
    c.bottom('Start Dexterity at 18 or more after race: it is your attack, your damage (gun training), your AC and your Reflex save. Wisdom 14 '
             'gives 2 grit, 16 gives 3. Constitution 12 to 14. Strength and Charisma can be low, unless you are a Mysterious Stranger or '
             'Firebrand (Charisma) or a Siege Gunner (Intelligence).')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Dexterity**', 'Attack rolls, damage from gun training (5th), AC (light armor and nimble) and Reflex. Dex 13 opens Rapid Shot '
                               'and Deadly Aim, 15 Two-Weapon Fighting, 19 Improved Precise Shot.'],
        ['4', '**Wisdom**', 'Your grit pool (Wisdom modifier, minimum 1), the DC of menacing shot and stunning shot, Perception and Will.'],
        ['3', '**Constitution**', 'Hit points and Fortitude. You fight at short range, so 12 to 14.'],
        ['2', '**Intelligence**', '4 + Int skills. A Siege Gunner\'s grit score.'],
        ['1', '**Charisma**', 'Bluff and Intimidate. The grit score of the Mysterious Stranger, Buccaneer and Firebrand.'],
        ['1', '**Strength**', 'Carrying capacity and pistol-whip damage. Firearms add no Strength to damage.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Standard (25-point buy)', '10', '18', '14', '12', '14', '7', 'Dex 20 after a +2: 2 grit, 4 + Int skills plus one.'],
        ['Big grit (25-point buy)', '8', '17', '14', '10', '16', '9', '3 grit at 1st; Dex 19 after a +2.'],
        ['Charisma grit (25-point buy)', '8', '17', '14', '11', '8', '16', 'Mysterious Stranger or Firebrand: Cha 18 after a +2.'],
        ['Intelligence grit (25-point buy)', '12', '16', '14', '16', '12', '7', 'Siege Gunner: Int 18 after a +2.'],
        ['Standard (20-point buy)', '10', '17', '14', '11', '14', '7', 'Dex 19 after a +2; raise Dex at every increase.'],
        ['Standard (15-point buy)', '10', '17', '13', '11', '12', '7', 'One grit at 1st, two once Wis reaches 14.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the gunslinger entries in the class text. A race with no gunslinger entry takes +1 hit point or +1 skill '
        'rank a level. At the Gambit any race may take any race\'s bonus (R0002, [[ch:gambit]]).', 'small')
    c.rated('race', f'''
5 | Human | A bonus feat at 1st: Rapid Reload and Point-Blank Shot from the start. Favored class: +1/4 grit point, the extra grit every gunslinger wants. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus at 1st, low-light vision. Favored class: +1/4 grit point. | abilities=+2 any
4 | Hobgoblin | Dex and Con with no penalty, darkvision. Favored class: +1/4 grit point. | abilities=+2 Dex, +2 Con
4 | Goblin | +4 Dex, the most of any race, and Small (+1 to hit and AC). Small guns deal a die less (a Small pistol 1d6), but the [[Goblin Gunslinger]] feat lets you fire Medium guns. Favored class: +1/3 on critical confirmations with firearms (max +5). | abilities=+4 Dex, –2 Str, –2 Cha; ask={ask["races"]}
4 | Kasatha | Dex and Wis with no penalty: both your key scores. No gunslinger favored class entry. | abilities=+2 Dex, +2 Wis; ask={ask["races"]}
3 | Elf | Dex and Int; Con penalty. Favored class: +1/3 on critical confirmations with firearms (max +5, doesn't stack with Critical Focus). | abilities=+2 Dex, +2 Int, –2 Con
3 | Halfling | Dex and Cha, Small. Favored class: +1/4 nimble dodge bonus (max +2) or +1/4 to the gunslinger's dodge deed's AC bonus. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Kobold | Dex, Small. Favored class: +1/4 nimble dodge bonus (max +4), the best AC bonus on the list. | abilities=+2 Dex, –4 Str, –2 Con; ask={ask["races"]}
3 | Ratfolk | Dex and Int, Small; the [[Gulch Gunner]] is a ratfolk archetype. Favored class: +1/2 on initiative with at least 1 grit. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
3 | Dwarf | Con and Wis, darkvision; slow (20 ft.). Favored class: reduce the misfire chance of one firearm type by 1/4 (not below 1). | abilities=+2 Con, +2 Wis, –2 Cha
3 | Tengu | Dex and Wis; Con penalty. No gunslinger favored class entry. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Fetchling | Dex and Cha: a Mysterious Stranger. Favored class: +1/4 grit point. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
3 | Ifrit | Dex and Cha: a Mysterious Stranger or Firebrand. Favored class: +1/2 on the gunslinger initiative deed's initiative bonus. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
3 | Aasimar | Wis and Cha, darkvision: grit for either a normal or a Cha-based gunslinger. No gunslinger favored class entry. | abilities=+2 Wis, +2 Cha
2 | Half-Orc | A flexible +2, darkvision. Favored class: +1/3 on attack rolls with the pistol-whip deed. | abilities=+2 any
2 | Grippli | Dex and Wis, Small. Favored class: +1/4 on attack rolls with a utility shot or a dead shot. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
2 | Gnome | Con and Cha, Small. Favored class: 5 minutes less to restore a broken gun with Gunsmithing (max 50 minutes). | abilities=+2 Con, +2 Cha, –2 Str
2 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
2 | Catfolk | Dex and Cha. No gunslinger favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative: on top of gunslinger initiative, you shoot first. |
4 | Just Like New | Your first upgrade of the battered gun to masterwork costs 150 gp, not 300 gp, and a broken firearm (or one treated as broken) gives -1 on attacks instead of -2. |
3 | Hidden Gun City Engineer | With a broken early firearm, the misfire value rises by 1 less. A regional trait. |
3 | Black Powder Fortune | +2 on saves against curse, fear and emotion effects while you wield a firearm. |
3 | Armed Grit | +2 on saves against fear with a firearm drawn, and the DC to demoralize you rises by 2. |
3 | Reckless Contempt | +1 on the attack roll when firing provokes an attack of opportunity. A small bonus for a habit you should break. |
3 | Indomitable Faith | +1 Will, your weak save. |
2 | Unblemished Barrel | +1 on Craft (alchemy) and Craft (weapons), and you remove the broken condition from a firearm in 30 minutes. |
2 | Black Powder Interjection | Once a day, regain 1 grit when a firearm attack interrupts a spell. |
2 | Never Stop Shooting | At 0 or fewer hit points you may act as if disabled, but only to draw, reload or fire a firearm. |
2 | Startling Report | +2 on Intimidate for 1 round against those who heard your shot. |
1 | Volatile Fuse | Your misfires and explosions are sometimes delayed, and your explosions deal more damage. More dangerous than useful. |
''')
    c.p('Two traits at 1st level, from different categories.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Ref · 4 + Int skills · grit, deeds and gun training',
                  key='class-features')
    c.bottom('Grit and deeds are the class, and gun training (Dex to damage from 5th) is its damage. Nimble gives a dodge bonus in light armor, '
             'and the bonus feats at 4th, 8th, 12th, 16th and 20th must be combat or grit feats. Most archetypes trade gun training for a '
             'narrower version that keeps the Dex to damage; check before you take one that removes it outright.')
    c.rated('feature', f'''
5 | Grit | At the start of each day you gain grit equal to your Wisdom modifier (minimum 1), which is also your usual maximum. Regain 1 by confirming a critical hit or making a killing blow with a firearm in the heat of combat, but not against a helpless or unaware foe or one with fewer Hit Dice than half your character level. | lvl=1; db=Gunslinger; ask={ask["daring"]}
5 | Deeds | Spend grit (or just hold 1 point) for deeds: deadeye, gunslinger's dodge and quick clear at 1st, and more at 3rd, 7th, 11th, 15th and 19th. A deed can be repeated as long as you pay its cost. See [[ch:grit-and-deeds]]. | lvl=1; db=Gunslinger
5 | Gun training | 5th: pick one specific firearm type (pistol, musket, blunderbuss...). Add your Dex modifier to damage with it, and its misfire value rises by 2 instead of 4 when you misfire. A new type at 9th, 13th and 17th. | lvl=5; db=Gunslinger
4 | Gunsmith | A battered blunderbuss, musket or pistol that only you can use (others treat it as broken), and [[Gunsmithing]] as a bonus feat: restore a broken gun in an hour a day, craft guns and ammunition cheaply, and upgrade the battered gun to masterwork for 300 gp and a day's work. | lvl=1; db=Gunslinger
4 | Nimble | 2nd: +1 dodge bonus to AC in light or no armor, +1 more every 4 levels (+5 at 18th). Lost whenever you lose your Dex bonus. | lvl=2; db=Gunslinger
4 | Bonus feats | A combat or grit feat at 4th and every 4 levels, on top of your normal feats. | lvl=4; db=Gunslinger
3 | Weapon and armor proficiency | Simple and martial weapons, all firearms, light armor. No shields or medium armor. | lvl=1; db=Gunslinger
3 | True grit | 20th: two deeds you pay grit for cost 1 less (minimum 0); a deed that then costs 0, or already needed only 1 grit, works with no grit at all. | lvl=20; db=Gunslinger
''')
    c.callout('tip', 'Keep one grit in the pool',
              'Gunslinger initiative, quick clear (as a standard action), utility shot, startling shot, lightning reload and evasive work as long as '
              'you have at least 1 grit; they cost nothing. Spend down to 1, not to 0, unless the shot wins the fight. The optional daring act '
              f'rule (Ask Your GM #{ask["daring"]}) is the only other way to refill grit in a fight.')
    c.h('Level table (gunslinger 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Gunslinger', casting=False))
    c.p('Source: the gunslinger class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of true grit. A character who traded the capstone '
        'away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +6 Dex and +2 Wis is more attack, damage, AC and grit. | lvl=20; db=Gunslinger; src=Chronicle of Legends
4 | Personal Armory | Gun training applies to every firearm, and its damage bonus becomes 1-1/2 times your Dex bonus. With Dex +8 that is +12 damage a shot. The gunslinger's own alternate capstone. | lvl=20; db=Gunslinger; src=Chronicle of Legends
4 | Old Dog, New Tricks | Four combat feats. The gunslinger's five bonus feats can all be combat feats, so it qualifies. | lvl=20; db=Gunslinger; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Gunslinger; src=Chronicle of Legends
3 | True grit (default) | Two deeds cost 1 less grit. Good if you live on targeting or dead shot. | lvl=20; db=Gunslinger
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. Your gun is the obvious pick. | lvl=20; db=Gunslinger; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers, as head of an organization. | lvl=20; db=Gunslinger; src=Chronicle of Legends; ask={ask["leadership"]}
''')
