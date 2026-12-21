"""Samurai tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in the reference files (prestige.md, via
scripts/prest.py). No prestige class in the reference files names the samurai. Item notes and prices are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the samurai class, and what it costs', key='multiclass')
    c.bottom('Most samurai should stay samurai: challenge damage, resolve uses, the order abilities and weapon expertise all follow samurai '
             'level, and honorable stand at 11th and true resolve at 17th are worth waiting for. A fighter dip buys feats. A '
             '[[Stalwart Defender]] suits a tank, and a bard dip opens the [[Battle Herald]].')
    c.p(f'The samurai class text has no rule against multiclassing. Weapon expertise already counts samurai levels as fighter levels for your '
        f'chosen weapon\'s feats, so fighter levels stack with them. Organization prestige classes need an invitation or a deed (Ask Your GM '
        f'#{ask["regional"]}).', 'small')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Two bonus combat feats, and fighter levels stack with samurai levels for your expertise weapon\'s feats. Costs a challenge use and resolve. | ref=no
2 | Paladin 1 to 2 | Smite evil at 1st and Cha to saves at 2nd. Needs a lawful good alignment and its code. | ref=no
2 | Bard 1 | Inspire courage, the gate to the Battle Herald. | ref=no
2 | Barbarian 1 | Rage, fast movement and uncanny dodge at 2nd. Rage stops you using Intimidate and some order skills. | ref=no
1 | Any other dip | Every key samurai feature follows samurai level; a dip delays resolve, honorable stand and your order abilities. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance, uncanny dodge and DR 3/— to 5/—. Needs BAB +7, [[Dodge]], Endurance and [[Toughness]], light and medium armor proficiency. For a [[Yojimbo]] or a tank who stands still. |
3 | Battle Herald | d10, full BAB, good Fort and Will. Inspiring commands; demanding challenge at 4th; a banner at 3rd. Needs BAB +4, challenge and inspire courage (a bard or skald level), Diplomacy, Intimidate and Perform (oratory) 5 ranks, Profession (soldier) 2 ranks. Its text stacks cavalier levels for the banner; whether samurai levels count is a GM call. | ask={ask["cavalier_text"]}
3 | Hidden Golden Legionnaire | d10, full BAB. Authoritative commands and defenses for allies. Needs a good alignment, heavy armor proficiency, BAB +5, Diplomacy and Intimidate 5 ranks and a Hidden Eagle Order knight\'s invitation. | ask={ask["regional"]}
3 | Hidden Order Knight | d10, full BAB. Smite chaos, Hidden Order Knight armor and an order. Needs a lawful alignment, heavy armor, BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and slaying a devil with more Hit Dice than your level, witnessed. | ask={ask["regional"]}
2 | Mammoth Rider | d12, full BAB. A huge steed that grows. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a mount from a class feature that progresses as an animal companion, with 6 Hit Dice: the samurai mount does. | ask={ask["indoors"]}
1 | Duelist | Needs Weapon Finesse, Dodge and Mobility, Acrobatics and Perform 2 ranks. Only a [[Warrior Poet]] gets Weapon Finesse free, and it loses more than it gains. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance challenge, resolve, the mount or order abilities unless the class says so. Each prestige class also gets its '
        'own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('[[O-yoroi]] or full plate (or [[Tatami-do]] for a little more Dex), your expertise weapon, then the big three ([[Cloak of '
             'Resistance]], [[Belt of Giant Strength]], [[Ring of Protection]]). The [[Headband of Deathless Devotion]] was made for a samurai: '
             'resolve as if two levels higher. A [[Champion\'s Banner]] raises your challenge.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Banded mail or [[Lamellar (steel)]], then [[O-yoroi]] (1,700 gp, +8 armor, Dex +2) or full plate; a [[Katana]] (or '
                   '[[Naginata]], or a composite longbow for an archer); a backup weapon. Potions of cure light wounds.'],
        ['4 to 6', '+1 expertise weapon, [[Cloak of Resistance]] +1, [[Headband of Deathless Devotion]] (6,400 gp).'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 (or [[Belt of Incredible Dexterity]] for an archer or a warrior poet), [[Champion\'s '
                   'Banner]], [[Ring of Protection]] +1, mithral armor.'],
        ['10 to 12', '+2 or +3 weapon, [[Amulet of Natural Armor]] +2, [[Fortification]] on armor, [[Valiant]] on the weapon.'],
        ['13 and up', '[[Belt of Physical Might]], [[Ring of Freedom of Movement]], [[Daikyu of Commanding Presence]] for an archer, '
                      '[[O-Yoroi of Imperial Rule]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Katana | 1d8, 18 to 20 ×2, deadly. One-handed, or two-handed for 1.5 × Str and the two-handed Power Attack bonus. You are proficient. |
5 | Headband of Deathless Devotion | +2 morale on stabilization and on saves against ongoing effects, and a samurai uses resolve as if two levels higher. 6,400 gp. |
5 | Belt of Giant Strength | +2 to +6 Str: attack and damage. |
5 | Cloak of Resistance | +1 to +5 on all saves; your Reflex and Will are weak. |
4 | O-yoroi | Heavy armor, +8 armor, max Dex +2, check penalty –6. 1,700 gp. |
4 | Naginata | 1d8 ×4, reach, two-handed. A martial weapon; with Combat Reflexes it guards a wide area. |
4 | Champion\'s Banner | A character with challenge treats its class level as 4 higher for the challenge\'s effects. 8,000 gp. |
4 | Ring of Protection | +1 to +5 deflection AC. |
4 | Amulet of Natural Armor | +1 to +5 natural armor. |
3 | Tatami-do | Heavy armor, +7 armor, max Dex +3, check penalty –6. 1,000 gp. |
3 | Valiant | A +1 weapon property: +1d6 damage against your challenge target and help against its disarm and sunder. Its text names a cavalier; a samurai\'s challenge works the same way, but ask. | ask={ask["cavalier_text"]}
3 | Daikyu of Commanding Presence | A +2 seeking composite longbow that matches your Strength bonus, with a once-a-day rallying arrow. 26,000 gp. |
3 | O-Yoroi of Imperial Rule | +4 adamantine o-yoroi with more powers. 68,400 gp. |
3 | Fortification | Armor that may negate critical hits; greater resolve does this once per use. |
2 | Lamellar (steel) | Medium armor, +6 armor, max Dex +3, check penalty –5. 150 gp: a cheap start. |
2 | Belt of Incredible Dexterity | +2 to +6 Dex, for an archer or a warrior poet. |
''')
    c.p(f'An archer uses a composite longbow; whether weapon expertise (longbow) covers it is Ask Your GM #{ask["bow"]}.', 'small')
