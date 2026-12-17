"""Paladin tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the paladin class, and what it costs', key='multiclass')
    c.bottom('Most paladins should stay paladins: smite, lay on hands, the bond and the auras all follow paladin level, and the auras at 8th, '
             '11th, 14th and 17th are worth waiting for. If you leave, take [[Inheritor\'s Crusader]] (three levels that keep smite and casting '
             'going, Hidden Valor Goddess only) or [[Holy Vindicator]] (channel energy and casting both keep rising). A paladin\'s Charisma also suits short '
             'dips into oracle, sorcerer or bard.')
    c.p(f'The paladin class text has no rule against multiclassing; only an ex-paladin stops advancing. Whether a dip fits your code is Ask Your '
        f'GM #{ask["code"]}.', 'small')
    c.rated('multiclass', '''
3 | Oracle 1 to 2 | Cha-based divine spells from 1st level, a mystery revelation and a curse. Adds to your Charisma synergy. | ref=no
3 | Sorcerer 1 to 2 | Cha-based arcane spells and a bloodline power; the entry to Cha-based arcane prestige classes. | ref=no
3 | Fighter 1 to 2 | Two bonus combat feats, which a paladin badly lacks. Costs a level of smite, bond and auras. | ref=no
2 | Bard 1 | Inspire courage from Cha, and more skills. | ref=no
2 | Cavalier 1 | A mount and an order at 1st, but the paladin bond already gives a mount at full level. | ref=no
1 | Any other dip | Every key paladin feature follows paladin level; a dip mostly delays your auras. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Inheritor\'s Crusader | Three levels, d10, full BAB, +1 paladin (or cleric) casting at each level, and its levels stack with paladin for smite evil. Aura of great courage, destroyer of tyranny (lay on hands or channel give new saves against charm and compulsion), sword against injustice. Needs lawful good, Hidden Valor Goddess, [[Iron Will]], Knowledge (religion) and Sense Motive 5 ranks, longsword proficiency and channel positive energy (paladin 5th). | ask={ask["regional"]}
3 | Holy Vindicator | d10, full BAB, +1 divine casting at 7 of 10 levels, channel energy levels stack with paladin, vindicator\'s shield (AC from channel), stigmata, faith healing (empowered, then maximized cure spells on yourself). Needs BAB +5, Knowledge (religion) 5 ranks, Alignment Channel or Elemental Channel, channel energy and 1st-level divine spells (paladin 5th). |
3 | Knight of Hidden Watch | d10, full BAB, 4 + Int skills. Teamwork feats, aegis feats, favored enemy (undead) +2 at 3rd, bonuses against undead and their spellcasters. Needs heavy armor and shield proficiency, Hidden Valor Goddess, Knowledge (religion) 5 ranks and longsword proficiency (paladin 5th). | ask={ask["regional"]}
3 | Hidden Order Knight | d10, full BAB. Smite chaos (as smite evil, but against chaotic foes) and Hidden Order Knight armor; an order and its disciplines. Needs a lawful alignment, heavy armor, BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and slaying a devil with more Hit Dice than your level, witnessed. | ask={ask["regional"]}
3 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance, uncanny dodge and DR. Needs BAB +7, [[Dodge]], Endurance and [[Toughness]]. Entry at paladin 7 at the earliest. |
3 | Mammoth Rider | d12, full BAB. Your steed grows to Huge with up to +10 Str and +6 Con. Its levels stack with classes that grant an animal companion; whether that includes the paladin mount is Ask Your GM. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a mount with 6 Hit Dice. | ask={ask["mount_slots"]}
''', title='Prestige classes')
    c.p('Also open to a paladin, but rarely worth it: Hidden Golden Legionnaire, Sentinel and Divine Scion.', 'small')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance smite, lay on hands, mercies, the bond or the auras unless the class says so. Each prestige class also gets its own '
        'short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Full plate (or [[Mithral]] full plate) and a heavy shield or a two-handed weapon, then the big three: a [[Cloak of Resistance]], a '
             '[[Belt of Giant Strength]] and a [[Headband of Alluring Charisma]]. Your divine bond adds weapon properties for free, so buy '
             'enhancement on the weapon and let the bond add holy or speed. A [[Silver Smite Bracelet]] makes every smite hit harder.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Banded mail or half-plate, then full plate; a greatsword, a longsword and heavy shield, or a lance. A wand of cure light wounds; '
                   'cold iron and silver backup weapons.'],
        ['4 to 6', '+1 weapon (the bond adds more from 5th), [[Cloak of Resistance]] +1, [[Barding]] for a mount, [[Handy Haversack]].'],
        ['7 to 9', '[[Belt of Giant Strength]] +2, [[Headband of Alluring Charisma]] +2, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, '
                   '[[Mithral]] full plate.'],
        ['10 to 12', '[[Silver Smite Bracelet]], +2 or +3 weapon, [[Fortification]] on armor, [[Boots of Speed]] if your bond isn\'t adding speed.'],
        ['13 and up', '[[Belt of Physical Might]] (Str and Con), [[Ring of Freedom of Movement]], +5 weapon, [[Holy Avenger]] for a longsword user.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Cloak of Resistance | +1 to +5 on all saves, stacking with divine grace. |
5 | Belt of Giant Strength | +2 to +6 Str: attack and damage. |
5 | Headband of Alluring Charisma | +2 to +6 Cha: saves, smite, lay on hands uses and spells. |
4 | Silver Smite Bracelet | Your paladin level counts as 4 higher for smite evil: more damage and more smites a day. 16,000 gp. |
4 | Belt of Physical Might | +2 to +6 to two physical scores (Str and Con). |
4 | Mithral | Lighter armor: full plate counts as medium for movement and has less armor check penalty. |
4 | Holy Avenger | A +2 cold iron longsword that becomes a +5 holy cold iron longsword for a paladin, with spell resistance and dispel magic. |
4 | Ring of Protection | +1 to +5 deflection AC. Smite\'s deflection bonus doesn\'t stack with it. |
4 | Fortification | Armor or shield that can negate critical hits and sneak attacks. Your armor bond (Divine Defender) or shield bond (Sacred Shield) can add it. |
4 | Amulet of Natural Armor | +1 to +5 natural armor. |
3 | Phylactery of Positive Channeling | +2d6 when you channel positive energy to harm undead. For a channel smiter. |
3 | Jingasa of the Fortunate Soldier | +1 deflection AC, and once negate a critical hit or sneak attack. |
3 | Boots of Speed | Haste for up to 10 rounds a day. Not needed if your bond adds speed. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Celestial Armor | +3 chainmail that is light and lets you fly once a day. For a light-armor paladin (Divine Hunter, Virtuous Bravo). |
3 | Barding | Armor for your mount. |
3 | Handy Haversack | Your gear without weighing you down. |
3 | Bashing | A shield that hits like a bigger weapon. For a shield basher. |
''')
