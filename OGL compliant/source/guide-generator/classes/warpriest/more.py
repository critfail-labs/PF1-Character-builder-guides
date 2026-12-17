"""Warpriest tome: multiclassing and prestige classes, gear and magic items."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the warpriest class, and what it costs', key='multiclass')
    c.bottom('Stay a warpriest. Sacred weapon dice, fervor, bonus feats and spell levels all follow warpriest level. The Evangelist is the exception: '
             'from its 2nd level it adds its levels to the warpriest for every class feature, so it costs only one level. A one-level dip mostly delays '
             'Divine Power and the next spell level.')
    c.rated('multiclass', '''
2 | Fighter 1 or 2 | A combat feat per level and full BAB for those levels. The warpriest already gets bonus feats with warpriest level as fighter level, so this is rarely worth it. | ref=no
2 | Barbarian 1 | Rage (+4 Str and Con) and fast movement. Raging blocks most spellcasting, and fervor casts spells, so the two fight each other. | ref=no
2 | Paladin 1 or 2 | Smite evil, and divine grace (Cha to saves) at 2nd. Lawful good only. | ref=no
1 | Any class past 2nd level | Every level away from warpriest delays your sacred weapon dice, fervor, bonus feats and next spell level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Evangelist | From its 2nd level, its levels count as warpriest levels for every warpriest class feature (spells, fervor, sacred weapon, bonus feats); you keep its own d8 Hit Die, 3/4 BAB and saves, which match the warpriest\'s. Adds divine boons, protective grace and skills. Needs [[Deific Obedience]] and BAB +5 or 3rd-level spells. Costs one warpriest level overall. | ask={ask["obedience"]}
3 | Holy Vindicator | d10, full BAB, and +1 level of divine casting at 7 of its 10 levels; its channel energy stacks with yours, plus vindicator\'s shield and stigmata. Needs BAB +5, Knowledge (religion) 5 ranks, channel energy and Alignment Channel or Elemental Channel. Loses sacred weapon dice and fervor growth. |
3 | Sentinel | d10, full BAB, a sacred bonus with your deity\'s favored weapon (+1 to +4), bonus feats at 2nd and 7th and divine boons. Needs [[Deific Obedience]], BAB +5 and Weapon Focus with your deity\'s favored weapon. No spell progression. | ask={ask["obedience"]}
2 | Hidden Order Knight | d10, full BAB, smite chaos, Hidden Order Knight armor and disciplines. Lawful, heavy armor, Intimidate 5 ranks, Knowledge (planes) 2 ranks, and you must slay a devil with more Hit Dice than your level. No spell progression. |
2 | Stalwart Defender | d12, full BAB, AC bonus, a defensive stance and DR. Needs BAB +7, [[Dodge]], [[Endurance]] and [[Toughness]]. No spell progression. |
2 | Exalted | Same alignment as your deity, Deific Obedience, Skill Focus (Knowledge [religion]), Diplomacy and Knowledge (religion) 5 ranks, 3rd-level spells. A face and religious leader with boons; read its spells-per-day column. |
1 | Mystic Theurge | Needs 2nd-level arcane spells too. Wrong class for a warrior. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Holy Vindicator\'s spellcasting advances your warpriest '
        'spells per day only; it does not raise sacred weapon, fervor or blessings.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a masterwork weapon and the best armor you can wear; sacred weapon and sacred armor add the enhancement later, so put gold into a '
             '[[Belt of Physical Might]], a [[Headband of Inspired Wisdom]] and a [[Cloak of Resistance]]. A lesser [[Rod of Metamagic, Extend|extend rod]] '
             'makes the 1-minute buffs last two fights.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Masterwork weapon, breastplate or banded mail, a wand of [[Cure Light Wounds]] for the party.'],
        ['4 to 6', '[[Cloak of Resistance]] +1, a +1 weapon (sacred weapon adds +1 from 4th, but rounds run out), [[Headband of Inspired Wisdom]] +2.'],
        ['7 to 9', '[[Belt of Giant Strength]] +2 (or [[Belt of Physical Might]]), mithral or +1 full plate, lesser extend rod.'],
        ['10 to 12', '+2 belt and headband, [[Ring of Protection]] +2, [[Amulet of Natural Armor]] +2, [[Boots of Speed]].'],
        ['13 and up', '+4 to +6 belt and headband. Sacred weapon and sacred armor stop at +5 in total, so a +3 weapon or armor leaves them room for abilities.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Falchion | 18–20 two-hander. Sacred weapon replaces its 2d4 with your level\'s dice. |
5 | Scimitar | 18–20 one-hander for Slashing Grace or Dervish Dance. |
5 | Composite longbow | The archer\'s weapon; buy it with a Strength rating. |
4 | Nodachi | 18–20 two-hander that deals slashing or piercing; brace. Exotic: needs a deity who favors it or a feat. |
4 | Glaive | Reach, so you threaten at 10 ft. |
4 | Kukri | 18–20 light weapon for two-weapon or Dex builds. |
4 | Rapier | 18–20 one-hander for Fencing Grace. |
3 | Lucerne Hammer | Reach and brace; a bonus to sunder armor. |
''', title='Weapons')
    c.p('Sacred weapon damage replaces the weapon\'s own dice when it is higher, so pick a weapon for its critical range, reach or damage type, '
        'not its dice. Your deity\'s favored weapon is always a sacred weapon.', 'small')
    c.rated('item', '''
5 | Full Plate | The best AC for a Strength build; you are proficient with all armor. |
4 | Breastplate | Medium armor with a decent max Dex. |
4 | Agile Breastplate | A breastplate with less armor check penalty on Climb and jumping. |
4 | Mithral | Armor counts one category lighter: a mithral breastplate is light armor for movement, with a higher max Dex. |
''', title='Armor')
    c.rated('item', f'''
5 | Belt of Physical Might | Two physical scores at once: Strength and Constitution. |
4 | Belt of Giant Strength | Strength for a melee build. |
4 | Headband of Inspired Wisdom | More spells, more fervor uses and higher blessing DCs. |
4 | Cloak of Resistance | Saves. |
4 | Ring of Protection | Deflection AC. Doesn\'t stack with [[Shield of Faith]]. |
4 | Amulet of Mighty Fists | Enhancement for unarmed strikes and natural attacks: the Sacred Fist\'s and Feral Champion\'s weapon. |
3 | Amulet of Natural Armor | Doesn\'t stack with [[Ironskin]]. |
3 | Boots of Speed | Haste for a few rounds a day. Doesn\'t stack with [[Divine Power]]\'s extra attack. |
3 | Rod of Metamagic, Extend | Three extended spells a day without a higher slot (lesser rod for spells up to 3rd). |
3 | Pearl of Power | Recover a spell slot. |
3 | Handy Haversack | Utility. |
2 | Bracers of Falcon's Aim | For archers. |
2 | Quick Runner's Shirt | Once a day, an extra move as a swift action, but your turn then ends. |
''', title='Magic items')
    c.rated('item', f'''
4 | Holy | +2d6 against evil. A good warpriest\'s sacred weapon can add it from 12th (it costs +2 and needs a +1 first). |
3 | Bane | +2 and +2d6 against one creature type. |
3 | Adaptive | A composite bow adjusts to your Strength. |
3 | Conductive | Spend two uses of a touch ability to deliver it through a weapon hit. | ask={ask["conductive"]}
3 | Guided | Wis instead of Str for attack and damage, never more than your Wis modifier. Only in a 3.5-era Adventure Path. [3.5e-era] | ask={ask["old"]}
2 | Keen | Doubles threat range; doesn\'t stack with Improved Critical. Sacred weapon can add it from 8th. |
''', title='Weapon special abilities')
