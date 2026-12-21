"""Antipaladin tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in the reference files (prestige.md, via
scripts/prest.py). Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the antipaladin class, and what it costs', key='multiclass')
    c.bottom('Most antipaladins should stay antipaladins: smite, touch of corruption, cruelties, the boon and the auras all follow antipaladin '
             'level, and aura of despair at 8th is worth waiting for. A short dip into fighter (feats) or sorcerer or oracle (Cha casting) is '
             'the usual exception. Of the prestige classes, [[Holy Vindicator]] keeps channel and casting rising, and [[Stalwart Defender]] '
             'makes a tank.')
    c.p(f'The antipaladin class text has no rule against multiclassing; only an ex-antipaladin stops advancing. Alignment-locked prestige '
        f'classes need the right alignment and patron (Ask Your GM #{ask["patron"]}).', 'small')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | Two bonus combat feats, which an antipaladin badly lacks. Costs a level of smite, touch and auras. | ref=no
3 | Sorcerer 1 to 2 | Cha-based arcane spells and a bloodline power; the abyssal bloodline suits the class. | ref=no
3 | Oracle 1 to 2 | Cha-based divine spells, including cure spells you otherwise lack, and a revelation. | ref=no
2 | Rogue 1 to 2 | Sneak attack and skills, with Bluff, Intimidate and Stealth already in your class. | ref=no
1 | Any other dip | Every key antipaladin feature follows antipaladin level; a dip mostly delays your auras and cruelties. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
3 | Holy Vindicator | d10, full BAB, +1 divine casting at 7 of 10 levels, and channel energy levels stack with yours; vindicator\'s shield, stigmata and faith healing. Needs BAB +5, Knowledge (religion) 5 ranks, Alignment Channel or Elemental Channel, channel energy and 1st-level divine spells (antipaladin 5th at the earliest). |
3 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance, uncanny dodge and DR. Needs BAB +7, [[Dodge]], Endurance and [[Toughness]]. Entry at antipaladin 7th at the earliest. |
3 | Hidden Order Knight | d10, full BAB. Smite chaos and Hidden Order Knight armor; an order and its disciplines. Needs a lawful alignment (only the [[Tyrant]] or [[Insinuator]] qualifies), heavy armor, BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and slaying a devil with more Hit Dice than your level, witnessed. | ask={ask["regional"]}
3 | Demoniac | +1 casting at 9 of 10 levels, built around a demon lord. Needs chaotic evil, Fiendish Obedience, Iron Will, Intimidate, Knowledge (planes) and Spellcraft 7 ranks, Abyssal, enchantment spells of two levels (Command and Hold Person qualify at antipaladin 7th) and trauma from a demon. For a caster-leaning antipaladin. | ask={ask["patron"]}
2 | Agent of the Grave | Five levels, +1 casting at 4 of them, built around undead. Needs any evil, Knowledge (arcana) and Knowledge (religion) 5 ranks, the ability to cast animate dead (antipaladin 10th) and a year in the Hidden Whispering Cult. A seal-breaker\'s option. | ask={ask["regional"]}
2 | Sentinel | d10, full BAB. Divine boons from Deific Obedience, a symbolic weapon bonus, bonus feats. Needs Deific Obedience, Weapon Focus (your deity\'s favored weapon) and BAB +5. | ask={ask["patron"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance smite, touch of corruption, cruelties, the boon or the auras unless the class says so. Each prestige class also '
        'gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Full plate (or [[Mithral]] full plate) and a two-handed weapon or a heavy shield, then the big three: a [[Cloak of Resistance]], '
             'a [[Belt of Giant Strength]] and a [[Headband of Alluring Charisma]]. Your boon adds unholy, vicious or speed for free, so buy '
             'plain enhancement on the weapon. You can\'t heal yourself: carry potions of cure light wounds and let an ally hold the wand.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Banded mail or half-plate, then full plate; a greatsword or falchion, or a longsword and heavy shield. Potions of cure light '
                   'wounds; cold iron and silver backup weapons.'],
        ['4 to 6', '+1 weapon (the boon adds more from 5th), [[Cloak of Resistance]] +1, [[Dastard]] on your armor, [[Handy Haversack]].'],
        ['7 to 9', '[[Belt of Giant Strength]] +2, [[Headband of Alluring Charisma]] +2, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, '
                   '[[Mithral]] full plate.'],
        ['10 to 12', '+2 or +3 weapon, [[Fortification]] on armor, [[Boots of Speed]] if your boon isn\'t adding speed.'],
        ['13 and up', '[[Belt of Physical Might]] (Str and Con), [[Ring of Freedom of Movement]], +5 weapon, [[Bastard\'s Sting]] for a bastard '
                      'sword user.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Cloak of Resistance | +1 to +5 on all saves, stacking with unholy resilience. |
5 | Belt of Giant Strength | +2 to +6 Str: attack and damage. |
5 | Headband of Alluring Charisma | +2 to +6 Cha: saves, smite, touch uses, cruelty DCs and spells. |
4 | Belt of Physical Might | +2 to +6 to two physical scores (Str and Con). |
4 | Mithral | Lighter armor: full plate counts as medium for movement and has less armor check penalty. |
4 | Dastard | A +1 armor property: +2 profane AC against your smite good target. Made for you. |
4 | Ring of Protection | +1 to +5 deflection AC. Smite\'s deflection bonus doesn\'t stack with it. |
4 | Fortification | Armor or shield that can negate critical hits and sneak attacks. The [[Iron Tyrant]]\'s armor bond can add it. |
4 | Amulet of Natural Armor | +1 to +5 natural armor. |
4 | Bastard\'s Sting | A +2 adamantine bastard sword that becomes +5 unholy in an antipaladin\'s hands, with a negative energy aura that hurts the living. 123,035 gp. |
3 | Choker of the Rough Beast | Larger touch of corruption dice for a creature with the class feature; +2 profane on saves for an evil wearer. Hidden World-Eater\'s symbol. 100,000 gp. |
3 | Boots of Speed | Haste for up to 10 rounds a day. Not needed if your boon adds speed. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Handy Haversack | Your gear without weighing you down. |
2 | Unrighteous | An armor property: righteous might (evil) once a day for 10 rounds. +27,000 gp. The [[Iron Tyrant]] can add it with the armor bond. |
2 | Pearl of Power | Recall one spent spell a day. |
''')
