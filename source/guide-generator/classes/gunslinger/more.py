"""Gunslinger tome: multiclassing and the Shieldmarshal, gear and magic items.

Prestige class requirements and level features were read from the class's table and text in builder-ref (bq.py class Shieldmarshal --text).
The grit-and-panache rule is from the Swashbuckler class text. Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the gunslinger class, who dips into it, and the Shieldmarshal',
                  key='multiclass')
    c.bottom('A gunslinger loses a lot by leaving: gun training (5th) is your damage, and deeds come at 3rd, 7th and 11th. Stay single-classed to '
             'at least 5th. The best exits are the [[Shieldmarshal]] (its deeds stack with your gunslinger levels) and a short swashbuckler '
             'or fighter dip. Under the Gambit house rule every class can fire a gun, so the gunslinger is now worth dipping INTO for grit, '
             'deeds and gun training, not for the proficiency.')
    c.rated('multiclass', f'''
3 | Swashbuckler 1 to 2 | Panache and grit become one pool, a panache user meets grit feat prerequisites, and swashbuckler levels count for Signature Deed. Panache deeds (opportune parry, dodging panache), charmed life at 2nd, and Charisma refills. Best for a [[Mysterious Stranger]]. |
3 | Fighter 1 to 4 | Bonus combat feats, heavy armor, and at fighter 4th [[Weapon Specialization]] in your gun. Costs deeds and gun training levels. |
2 | Paladin 2 | Divine grace adds Charisma to every save: great for a [[Mysterious Stranger]]. Lawful good only. The paladin\'s own Holy Gun archetype is a different gun user altogether. |
2 | Rogue (Unchained) 1 to 2 | Sneak attack works with guns within 30 ft., and stacks with a [[Bushwhacker]]\'s shifty shot. 8 + Int skills and trapfinding. |
2 | Ranger 1 to 2 | Favored enemy and the archery combat style. The [[Commando]] gets favored terrain without leaving. |
1 | Any other dip | Gun training, deeds and the bonus feats follow gunslinger level. |
''', title='Short dips for a gunslinger')
    c.rated('multiclass', '''
4 | Gunslinger 1 for any Dex character | Grit, deadeye, quick clear (or a 1st-level archetype deed), a battered gun, Gunsmithing, nimble at 2nd. At the Gambit, where any class fires a gun, this is the cheapest way into grit and deeds. Compare the [[Amateur Gunslinger]] feat (1 grit, one deed). |
4 | Gunslinger 5 | Adds gun training (Dex to damage with one gun type), gunslinger initiative, pistol-whip or utility shot, and a combat or grit bonus feat. The real dip for a fighter, ranger or slayer who shoots. |
3 | Gunslinger as a variant multiclass | MathFinder Unchained variant multiclassing: firearm proficiency at 3rd, gunsmith at 7th, Amateur Gunslinger at 11th, a 3rd-level deed at 15th and a 7th-level deed at 19th, in place of feats. |
''', title='Dipping into gunslinger from another class')
    c.rated('prestige', f'''
4 | Shieldmarshal | d10, full BAB, good Ref and Will. Legal judgment (an inquisitor-style judgment from 1/day to 4/day: bulletproof DR, +1 to +3 on attacks with guns, +1 to +5 damage, evasion and uncanny dodge, fast healing, cover and concealment help), danger sense (+1/2 level initiative, always act in the surprise round), gunmarshal (deeds as a gunslinger of half its level, stacking with gunslinger levels), favored terrain (urban), two judgments at once at 8th, ranger quarry at 9th. Needs [[Gunsmithing]] (free), [[Quick Draw]], Diplomacy, Intimidate, Knowledge (local), Perception and Sense Motive 5 ranks each, 1 grit and proficiency with two firearms. Entry at 6th. No gun training, nimble or bonus feats while you are in it. | ask={ask["prestige"]}
''', title='Prestige classes')
    c.p(f'Shieldmarshal requirements and features are from its rules text and table in the reference files. How gunmarshal\'s half level stacks '
        f'with gunslinger levels is Ask Your GM #{ask["prestige"]}: this tome reads it as gunslinger level plus half the shieldmarshal level. '
        'Prestige classes built for bows or melee advance none of grit, deeds or gun training. The Shieldmarshal also gets its own short guide '
        'in this project.', 'small')


def gear(g, ref, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Reliable]] gun (misfire value -1) is the first enhancement every gunslinger wants after +1; then [[Distance]] (double range '
             'increment, so twice the touch-AC reach) or [[Seeking]]. Wear a [[Belt of Incredible Dexterity]], a [[Cloak of Resistance]] and a '
             '[[Headband of Inspired Wisdom]] for more grit. Carry a [[Gunsmith\'s kit (Weapons, Firearm)|gunsmith\'s kit]] and a powder horn.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Upgrade the battered gun to masterwork (300 gp and a day with Gunsmithing), paper cartridges, a [[Studded leather]] or '
                   '[[Chain shirt]], a [[Gunsmith\'s kit (Weapons, Firearm)|gunsmith\'s kit]], a [[Powder horn (Weapons, Firearm)|powder horn]], '
                   'a backup gun and a few silver bullets.'],
        ['4 to 6', 'A +1 gun, [[Cloak of Resistance]] +1, a [[Belt of Incredible Dexterity]] +2, an [[Endless Bandolier]] or '
                   '[[Beneficial Bandolier]], adamantine and silver bullets.'],
        ['7 to 9', '+1 [[Reliable]] gun, [[Headband of Inspired Wisdom]] +2 (or Charisma for a Mysterious Stranger), [[Deadshot Vest]] for a '
                   'sniper, [[Ring of Grit Mastery]], [[Tracer Bullet|tracer bullets]].'],
        ['10 to 12', '[[Distance]] or [[Seeking]] on the gun, [[Boots of Speed]], [[Ring of Protection]], [[Far-Reaching Sight]] on a musket.'],
        ['13 and up', '[[Reliable (greater)|greater reliable]] (misfire 1 becomes 0), [[Gunman\'s Duster]], [[Ring of Freedom of Movement]], '
                      '[[Belt of Physical Might]], +5 total on the gun.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Belt of Incredible Dexterity | +2 to +6 Dex: attack, damage (gun training), AC and Reflex. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Will. |
5 | Reliable | Weapon ability (+1 bonus), firearms only: misfire value -1, applied after broken and cartridge increases. A pistol with paper cartridges goes back to misfire 1. |
4 | Distance | Weapon ability (+1 bonus): double range increment, so a pistol hits touch AC to 40 ft. and a musket to 80 ft. |
4 | Headband of Inspired Wisdom | +2 to +6 Wis: more grit, deed DCs and Will. A Mysterious Stranger buys the Charisma headband instead. |
4 | Reliable (greater) | Weapon ability (+3 bonus): misfire value -4. Misfires stop being a concern. Can\'t combine with reliable. |
4 | Boots of Speed | Haste for up to 10 rounds a day: one more shot in a full attack. |
4 | Far-Reaching Sight | 4,000 gp, two-handed guns: a full-round single shot against touch AC at any range. A musket or rifle sniper\'s best item. |
4 | Gunsmith\'s kit (Weapons, Firearm) | Without it you can\'t craft or restore firearms with Gunsmithing. Buy it at 1st. |
3 | Seeking | Weapon ability (+1 bonus): ranged attacks ignore concealment miss chances. |
3 | Lucky | Weapon ability (+1 bonus): a reservoir of 1 grit a day, spent to reroll a misfire. |
2 | Lucky, Greater | Weapon ability (+3 bonus): 3 grit a day for misfire rerolls. Greater reliable usually does more. |
3 | Deadshot Vest | 6,000 gp: deadeye costs 1 less (minimum 1), and once a day a death knell on a creature you kill with a gun. |
3 | Ring of Grit Mastery | 6,840 gp: store up to 2 regained grit, for +2 initiative or a [[Bullet Shield]]. |
3 | Gunman\'s Duster | 36,000 gp: +4 armor, +2 luck to touch AC against firearms, +1 grit each day, +1 on gunslinger\'s dodge. |
3 | Endless Bandolier | 1,500 gp: 60 cartridges, four pistols and two long guns in extradimensional pockets, drawn like a holster. |
3 | Ring of Protection | Deflection AC, which counts against touch attacks from enemy gunslingers too. |
3 | Tracer Bullet | 100 gp: no damage, but faerie fire and -2 AC against ranged attacks for 1d4 rounds. |
3 | Powder horn (Weapons, Firearm) | 3 gp: holds 10 doses and protects them from fire, misfires and water. |
3 | Gunslinger\'s kit | The starting kit for a gunslinger. |
2 | Beneficial Bandolier | 1,000 gp: holds 200 rounds weightless, and a swift action teleports one round into your gun. |
2 | Amulet of Bullet Protection | Luck bonus to AC against firearm attacks that target touch AC. For a campaign full of gunslingers. |
2 | Seeker\'s Sight | 12,000 gp, two-handed guns: a full round to locate an invisible creature or ignore its invisibility for a shot. |
2 | Gunner\'s Buckler | 10,155 gp: shooting while threatened doesn\'t provoke, but -4 on those shots. |
2 | Holdout Ring | 11,000 gp: a hidden +1 pistol shot that can\'t misfire, once a day, with grit-fueled ammunition abilities. |
2 | Sonic Boom | Weapon ability (+3 bonus): +1d6 sonic to the target and to creatures beside the bullet\'s path, Fortitude or deafened. |
2 | Burrowing Bullet | 1,722 gp: a +1 bullet that staggers the living target 1d3 rounds. |
2 | Dispelling Bullet | 250 gp: no damage, dispel magic (CL 5) on the target. |
2 | Mage Shot (Fire) | 178 gp: a +1 paper cartridge that deals fire damage and can set the target on fire. Acid, cold and electricity versions exist. |
2 | Shieldmarshal\'s Pistol | 20,050 gp: a +1 double-barreled pistol that grants one grit feat while you meet its prerequisites. |
2 | Gun with No Name | 98,300 gp: a +2 mythic bane greater lucky pepperbox that reloads every empty barrel for 1 grit or mythic power. |
''', sort=True)
    c.p('Weapon abilities (reliable, distance, seeking, lucky, sonic boom) add to the gun\'s enhancement-bonus price. Prices and effects are from '
        'the item texts in the reference files.', 'small')
