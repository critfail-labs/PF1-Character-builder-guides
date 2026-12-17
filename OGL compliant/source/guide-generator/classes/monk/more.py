"""Monk tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the monk class, and what it costs', key='multiclass')
    c.bottom('Monks multiclass badly: flurry, AC bonus, ki, ki powers, style strikes and unarmed damage all follow monk level, and an ex-monk '
             '(any non-lawful alignment) can\'t take more monk levels. Stay single-classed. If you must, a 1st-level monk dip is the classic '
             'for other classes (two free feats, good saves, Wis to AC), and [[Student of Perfection]] is the one prestige class that keeps '
             'every monk feature growing.')
    c.rated('multiclass', '''
3 | Monk 1 into another class | For a fighter, brawler, paladin or Wis caster: Improved Unarmed Strike, Stunning Fist, a bonus feat, Wis to AC, flurry and good saves (Unchained: Fort and Ref +2; Core: all three). Needs a lawful alignment. | ref=no
3 | Fighter 1 to 2 | Two bonus combat feats and full BAB for a Core monk. You lose the AC bonus in armor, so take only the feats. | ref=no
2 | Paladin 2 | Divine grace adds Cha to every save. Lawful good, and Cha is a fourth good score you can\'t afford. | ref=no
2 | Rogue (Unchained) 1 to 2 | Sneak attack, finesse training and skills. Every level delays flurry, ki and AC. | ref=no
2 | Brawler 1 to 2 | Martial flexibility and close weapons. Brawler\'s flurry does not stack with flurry of blows. | ref=no
1 | Barbarian | Rage needs a non-lawful alignment, and a non-lawful monk can\'t take monk levels again. | ref=no
1 | Any caster dip | Every level costs flurry attacks, ki and AC. Only a sorcerer for the Dragon Disciple, and even that is weak. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Student of Perfection | d10, full BAB. Its levels stack with monk for flurry of blows, fast movement, Stunning Fist, unarmed strike and ki; Unchained ki powers every even level; +1 to +3 dodge AC; bonus feats at 3rd and 7th. Needs any lawful alignment, Improved Unarmed Strike, Perfect Style, 5 ranks in a physical and a mental skill, and House of Perfection membership. A Core monk gets Unchained ki powers here. | ask={ask["regional"]}
3 | Champion of Hidden Perfection God | d8, full BAB. Smite chaos, a ki pool, perfect opening. Needs lawful good, worship of Hidden Perfection God, Knowledge (religion) 5 ranks and both smite evil (a paladin) and still mind (a monk): a monk-paladin\'s finish. | ask={ask["regional"]}
3 | Shadowdancer | Hide in plain sight anywhere, shadow jump and a shadow companion. Needs Stealth 5 ranks, Perform (dance) 2 ranks, Combat Reflexes, Dodge and Mobility, which are monk bonus feats. Costs flurry, ki and unarmed damage growth. |
2 | Stalwart Defender | d12, full BAB, a defensive stance and DR. Needs BAB +7, Dodge, Endurance, Toughness and light and medium armor proficiency (a monk has none). Armor ends the monk\'s AC bonus. |
2 | Student of War | d10, full BAB, 6 + Int skills, know your enemy. Needs BAB +5, Combat Expertise, Dodge, Skill Focus (Knowledge), two martial weapon proficiencies and Knowledge ranks. For an Int monk (sohei or Unchained with a temple sword). |
1 | Dragon Disciple | Needs 1st-level arcane spells without preparation (a sorcerer dip). Strength and natural armor, but every level stops monk growth. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance monk features unless the class says so; only the Student of Perfection does. Each prestige class also gets its own '
        'short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('An [[Amulet of Mighty Fists]] is your weapon (or a [[Ki Focus]] weapon for a weapon monk), then a [[Belt of Physical Might]] '
             'or [[Belt of Giant Strength]], a [[Headband of Inspired Wisdom]], a [[Cloak of Resistance]], [[Bracers of Armor]] and a '
             '[[Ring of Protection]]. The [[Monk\'s Robe]] makes you count as 5 levels higher for AC and unarmed damage. No armor: it turns off '
             'your AC bonus, fast movement and flurry.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A quarterstaff or temple sword as a backup, potions of cure light wounds, cold iron and silver weapons for DR until ki strike '
                   'covers them (7th).'],
        ['4 to 6', '[[Cloak of Resistance]] +1, [[Bracers of Armor]] +1, [[Amulet of Mighty Fists]] +1 (your unarmed strikes count as magic from '
                   'ki strike, but the amulet adds to hit and damage).'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 or [[Belt of Physical Might]], [[Headband of Inspired Wisdom]] +2, [[Ring of Protection]] +1.'],
        ['10 to 12', '[[Monk\'s Robe]], [[Boots of Speed]] (one more flurry attack), amulet +2 or a special ability.'],
        ['13 and up', '[[Ring of Freedom of Movement]], [[Belt of Physical Perfection]], amulet +3 or higher, [[Jingasa of the Fortunate Soldier]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Amulet of Mighty Fists | Enhancement bonus and melee special abilities on all your unarmed strikes. Your weapon. |
5 | Monk's Robe | AC bonus and unarmed damage as a monk 5 levels higher, and one more Stunning Fist a day. Takes the body slot. |
5 | Headband of Inspired Wisdom | +2 to +6 Wis: AC, ki, CMD, Stunning Fist and ki power DCs. |
5 | Cloak of Resistance | +1 to +5 on all saves. |
4 | Belt of Physical Might | +2 or +4 to two physical scores: Str and Dex, or Str and Con. |
4 | Belt of Giant Strength | +2 to +6 Str for a Strength monk. |
4 | Bracers of Armor | An armor bonus from a field of force, not armor you wear. |
4 | Ring of Protection | A deflection bonus to AC. |
4 | Boots of Speed | Haste: one more attack in a flurry (it stacks with the Unchained flurry). |
4 | Ki Focus | A melee weapon special ability: ki strike, Stunning Fist and quivering palm work through the weapon. For a weapon monk. |
3 | Agile | Dex to damage with Weapon Finesse. Whether it can go on an amulet of mighty fists is Ask Your GM #{ask["agile"]}. |
3 | Bodywrap of Mighty Strikes | An enhancement bonus on one unarmed attack a round. Cheaper than an amulet, but only one attack and the body slot. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Belt of Physical Perfection | +2 to +6 to Str, Dex and Con. A late belt. |
3 | Jingasa of the Fortunate Soldier | 5,000 gp: +1 deflection AC (does not stack with a ring of protection), and once ever, an immediate action to negate one critical hit or sneak attack; the AC bonus stays after that. |
3 | Ki Mat | Meditate to regain ki points (a Wisdom check each hour). |
2 | Cord of Stubborn Resolve | +2 Con and more stamina in the belt slot. |
2 | Belt of Incredible Dexterity | +2 to +6 Dex for a Dex monk or a zen archer\'s AC. |
''')


def tactics(g, ask):
    c = g.chapter('Playing the Monk', 'Flurry math, ki budgets, monk weapons, skills and problem foes', key='tactics')
    c.bottom('Move when you must, full attack when you can. The Unchained monk spends ki on one more flurry attack and a style strike every '
             'round. Pick one maneuver or Stunning Fist plan and use it every fight. Keep a ranged option and a way to stay out of grapples.')
    c.h('Flurry of blows by level')
    c.p('Attack bonuses before Strength, magic and feats. The Unchained flurry adds attacks at your full BAB with no penalty. The Core flurry '
        'works like Two-Weapon Fighting, uses your monk level as BAB, and takes –2 on every attack. "+ki" is the 1-point extra attack '
        '(Unchained from 3rd, Core from 4th).', 'small')
    c.table(['Level', 'Unchained monk (full BAB)', 'Core monk (flurry BAB = level, –2)', 'Unarmed damage (Medium)'], [
        ['1st', '+1/+1', '–1/–1', '1d6'],
        ['5th', '+5/+5, +ki', '+3/+3, +ki', '1d8'],
        ['8th', '+8/+8/+3, +ki', '+6/+6/+1/+1, +ki', '1d10'],
        ['11th', '+11/+11/+11/+6/+1, +ki', '+9/+9/+4/+4/–1, +ki', '1d10'],
        ['15th', '+15/+15/+15/+10/+5, +ki', '+13/+13/+8/+8/+3/+3, +ki', '2d6'],
        ['20th', '+20/+20/+20/+15/+10/+5, +ki', '+18/+18/+13/+13/+8/+8/+3, +ki', '2d10'],
    ], [0.1, 0.32, 0.36, 0.22], small=False)
    c.p('Both monks add full Strength to damage with every unarmed strike, and the Core monk with every flurry attack, weapons included. [[Boots of Speed]] or a haste spell adds one more attack at your best '
        'bonus. The Unchained ki attack and style strikes work only with unarmed strikes, so a weapon-using Unchained monk gives them up for '
        'that attack.', 'small')
    c.h('Budgeting ki')
    c.table(['Level', 'Unchained ki (Wis 16 rising)', 'What it buys in a day'], [
        ['3rd', '4', 'One extra flurry attack in each of four fights, and ki strike counts as magic.'],
        ['6th', '6', 'Extra attacks plus a ki power such as Sudden Speed when you must close in.'],
        ['10th', '8 to 9', 'Abundant step or a defensive ki power once a day, and the extra attack in every fight.'],
        ['16th+', '11+', 'Ki now passes adamantine damage reduction and hardness. Spend freely on attacks and escapes.'],
    ], [0.12, 0.3, 0.58], small=False)
    c.p('Ki is 1/2 monk level + Wis modifier for both monks. Ki strike needs only 1 point left in the pool, so keep one point back. A '
        '[[Headband of Inspired Wisdom]] raises the pool and your AC at once.', 'small')
    c.h('Monk weapons')
    c.p('Both monks are proficient with every weapon that has the monk quality, and can flurry with them. Unarmed damage passes most monk '
        'weapons by 4th, so take a weapon for its reach, trip or disarm, or for a [[Ki Focus]] enchantment, not its damage. Weapon stats are from '
        'the equipment tables.', 'small')
    c.table(['Weapon', 'Damage, critical', 'Qualities', 'Why carry it'], [
        ['Temple sword', '1d8, 19–20/x2', 'monk, trip', 'Best damage of the one-handed monk weapons, and trips. The Temple Sword path.'],
        ['Seven-branched sword', '1d10, x3', 'monk, disarm', 'Two-handed, exotic, the biggest damage die with the monk quality.'],
        ['Sansetsukon', '1d10, 19–20/x2', 'monk, blocking, disarm', 'Martial, two-handed, big damage.'],
        ['Nine-section whip', '1d8, 19–20/x2', 'monk, blocking, distracting, trip', 'A one-handed tripping weapon.'],
        ['Kusarigama', '1d3/1d6, x2', 'monk, double, grapple, reach, trip', 'Reach for attacks of opportunity and trips.'],
        ['Double-chained kama', '1d6/1d6, x2', 'monk, double, reach, trip', 'Reach and trip in one weapon.'],
        ['Kama', '1d6, x2', 'monk, trip', 'Cheap and light. A trip weapon for low levels.'],
        ['Quarterstaff', '1d6/1d6, x2', 'monk, double', 'Free and simple. Fine for Dex-based weapon builds that take Weapon Finesse.'],
        ['Shuriken (5)', '1d2, x2', 'monk', 'Thrown and flurry-able. Your answer to flyers before 8th.'],
        ['Brass knuckles, cestus', '1d3 or 1d4', 'monk, see text', 'Read each weapon\'s text before you rely on it with unarmed strike damage.'],
    ], [0.2, 0.17, 0.27, 0.36])
    c.h('Skills')
    c.p('4 + Int ranks a level, and Int is often your dump stat, so spend ranks with care. Class skills for both monks: Acrobatics, Climb, '
        'Craft, Escape Artist, Intimidate, Knowledge (history), Knowledge (religion), Perception, Perform, Profession, Ride, Sense Motive, '
        'Stealth and Swim.', 'small')
    c.table(['Skill', 'Why'], [
        ['**Perception**', 'Max it. Wisdom-based, and every party needs it.'],
        ['**Acrobatics**', 'Move through threatened squares without attacks of opportunity, and jump. High jump adds your monk level (Core).'],
        ['**Sense Motive**', 'Wisdom-based and a class skill. Spots feints and lies.'],
        ['**Stealth**', 'A scout\'s skill. Monks of the Mantis and ninja-like builds need it.'],
        ['**Escape Artist**', 'Out of grapples and bonds, though a combat maneuver check is often better.'],
        ['**Intimidate**', 'For Dazing Assault and demoralize builds such as the Scaled Fist.'],
    ], [0.22, 0.78], small=False)
    c.h('Problem foes')
    c.table(['Problem', 'The monk\'s answer'], [
        ['**Flyers**', 'Shuriken, a sling or a bow; the high jump ki power (Unchained) or feature (Core); abundant step; [[Boots of Speed]] to reach them when they land.'],
        ['**Damage reduction**', 'Ki strike: magic at 3rd (Unchained) or 4th (Core), cold iron and silver at 7th, lawful at 10th, adamantine at 16th. '
                                 'An [[Amulet of Mighty Fists]] handles the rest.'],
        ['**Grapplers**', 'Your high CMD (Wisdom adds to it), Escape Artist, and a [[Ring of Freedom of Movement]].'],
        ['**Casters**', 'Fast movement and Acrobatics get you there. Good saves keep you standing. Stunning Fist ends a caster\'s turn.'],
        ['**Immune to stun**', 'The feat says constructs, oozes, plants, undead, incorporeal creatures and creatures immune to critical hits can\'t be stunned. Trip, bull rush or just flurry them.'],
        ['**Big damage**', 'You have medium hit dice and no armor. Total defense, a defensive ki power, Crane Style or simply stepping back keeps '
                           'you alive.'],
    ], [0.24, 0.76], small=False)
