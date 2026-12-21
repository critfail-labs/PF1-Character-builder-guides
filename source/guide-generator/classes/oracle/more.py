"""Oracle tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table and text in builder-ref (prest.py). Item text was
checked with peek.py: a pearl of power works only for casters who prepare spells, and a runestone of power only for spontaneous casters.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the oracle class, and what it costs', key='multiclass')
    c.bottom('Stay an oracle. Spell levels already come a level later than a cleric\'s, revelations follow oracle level, and the curse is weakest '
             'early. The exceptions keep casting: the Evangelist counts every level after its first as an oracle level for every class feature, '
             'the Divine Scion and the Exalted add a caster level at every level, and the Rage Prophet stacks with oracle level for revelations '
             'and your curse.')
    c.rated('multiclass', '''
3 | Sorcerer, bard or wizard 3 | Only for the Mystic Theurge, which needs 2nd-level arcane spells too. A sorcerer shares your Charisma. | ref=no
2 | Barbarian 2 to 4 | For the Rage Prophet: rage, fast movement and the moment of clarity rage power it requires. | ref=no
2 | Fighter 1 | Heavy armor, martial weapons, a combat feat and +1 BAB, for a battle oracle without skill at arms. Costs a spell level. | ref=no
2 | Paladin 2 | Divine grace adds Charisma to saves again. Lawful good only, and a spell level later for good. | ref=no
1 | Any other dip | Revelations, curse and spells all follow oracle level. | ref=no
''', title='Short dips')
    D = f'ask={ask["deity"]}'
    c.rated('prestige', f'''
4 | Evangelist | From its 2nd level, each level counts as an oracle level for every oracle class feature (spells, revelations, curse); you keep its own d8, 3/4 BAB and saves. Protective grace and divine boons at 3rd, 6th and 9th. Needs a single deity, alignment within one step, Deific Obedience, and the skills and feats the class lists. | {D}
4 | Divine Scion | +1 level of divine casting at all 10 levels; extra damage against one opposed alignment, DR against it at 7th. Iron Will, Weapon Focus with your deity\'s favored weapon, Knowledge (planes), Knowledge (religion) and Spellcraft 5 ranks, the same alignment as your deity. Revelations stop growing. | {D}
3 | Exalted | +1 level of divine casting at all 10 levels and boons. Deific Obedience, Skill Focus (Knowledge [religion]), Diplomacy and Knowledge (religion) 5 ranks, 3rd-level divine spells, your deity\'s alignment. Revelations stop growing. | {D}
3 | Rage Prophet | +1 level of casting at 7 of its 10 levels; its levels stack with oracle levels for revelations and the curse, and with barbarian levels for rage powers. BAB +5, an oracle\'s curse, the moment of clarity rage power, Knowledge (religion) 5 ranks. A battle oracle and barbarian. |
3 | Hidden Order Knight Signifer | +1 level of casting at all 10 levels, an aura of law and armor tricks. Lawful, medium armor, Arcane Armor Training or Warrior Priest, Intimidate 2 ranks, Knowledge (planes) and Spellcraft 5 ranks, 3rd-level spells, and you must slay a devil with more Hit Dice than your level. |
3 | Mystic Theurge | +1 arcane and +1 divine caster level at every level. 2nd-level divine and arcane spells, Knowledge (arcana) and (religion) 3 ranks. With a sorcerer, combined spells lets slots of either class cast the other\'s spells one level higher, within the limits its text sets (official FAQ). |
3 | Stargazer | +1 level of casting at all 10 levels; coat of many stars and star chart from the heavens mystery, and its levels stack with oracle levels for them. Must worship Pulura, NG, CG or CN, Knowledge (geography) and (planes) 5 ranks, Survival 3 ranks, 3rd-level spells. | {D}
2 | Nature Warden | A nature oracle\'s bonded mount counts as an animal companion for it, but it also needs favored terrain and wild empathy, which an oracle lacks. Not without a ranger or druid dip. |
2 | Holy Vindicator | Needs the channel energy class feature, BAB +5 and Alignment or Elemental Channel; a life oracle\'s channel revelation may or may not count. Ask your GM before planning it. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. "+1 level of casting" adds spells per day, spells '
        'known and caster level only; revelations and your curse don\'t advance unless the class says so.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a [[Headband of Alluring Charisma]] first: more spells, higher DCs, and AC for a sidestep oracle. Then a [[Cloak of Resistance]] '
             'for two bad saves and a [[Runestone of Power]] for an extra spell a day. An armor revelation (coat of many stars, spirit shield) is '
             'an armor bonus, so it doesn\'t stack with armor or [[Bracers of Armor]]: buy a [[Ring of Protection]] and an [[Amulet of Natural '
             'Armor]] instead. A wand of cure light wounds does the healing between fights.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Armor if you have no armor revelation (a breastplate, or full plate with skill at arms), a wand of cure light wounds, a '
                   'longspear or heavy crossbow.'],
        ['4 to 6', '[[Headband of Alluring Charisma]] +2, [[Cloak of Resistance]] +1, a 1st-level [[Runestone of Power]].'],
        ['7 to 9', '[[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, a lesser [[Rod of Metamagic, Extend|extend rod]], a wand of '
                   'lesser restoration.'],
        ['10 to 12', '+4 headband, [[Belt of Physical Might]] (Con and Dex, or Str and Con for a battle oracle), a higher runestone.'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], a [[Rod of Metamagic, Quicken|lesser quicken rod]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Alluring Charisma | More spells, higher DCs, more revelation uses; AC and Reflex with sidestep secret or prophetic armor. |
4 | Cloak of Resistance | Saves: two of yours are bad. |
4 | Runestone of Power | Once a day, cast a spell without spending a slot. Only for spontaneous casters, so built for you. |
4 | Ring of Protection | Deflection AC that stacks with an armor revelation. |
4 | Amulet of Natural Armor | Natural armor that stacks with an armor revelation. |
4 | Rod of Metamagic, Extend | Extend without the higher slot. Metamagic from a rod still makes a spontaneous spell a full-round action. |
3 | Belt of Physical Might | Two physical scores. |
3 | Rod of Metamagic, Quicken | Quicken a buff without the feat. Expensive. |
3 | Ring of Freedom of Movement | Permanent freedom of movement, so you don\'t spend a spell known on it. |
3 | Phylactery of Positive Channeling | +2d6 to a life oracle\'s channel, but it takes the headband slot your Charisma item needs. |
3 | Handy Haversack | Utility; the haunted curse makes stored items slow to retrieve, so keep combat items in hand or on a belt. |
2 | Bracers of Armor | Armor bonus: doesn\'t stack with an armor revelation or real armor. Only for an oracle with neither. |
1 | Pearl of Power | Not for oracles: it recalls prepared spells only. |
''', title='Magic items')
    c.rated('item', '''
5 | Mithral | Armor counts one category lighter for movement and other limits, with a higher max Dex. It does not change proficiency. |
4 | Breastplate | Medium armor with a decent max Dex, for an oracle without an armor revelation. |
4 | Full Plate | The best AC for a battle oracle with skill at arms. |
3 | Longspear | Reach for an oracle with only simple weapons. Simple. |
3 | Heavy Crossbow | A ranged option for a caster. Simple. |
''', title='Armor and weapons')
    c.h('Scrolls and wands: the rest of the cleric list')
    c.p('Every cleric spell is on your class list, so you can use any cleric scroll or wand without a skill check. That is how an oracle covers '
        'the problems that come up once a month without spending a spell known on them.', 'small')
    c.table(['Carry', 'Why'], [
        ['Wand of [[Cure Light Wounds]]', 'Healing between fights, so your slots last.'],
        ['Wand of [[Restoration, Lesser|lesser restoration]]', 'Ability damage, fatigue and sickness after a fight; free for a life oracle at 4th.'],
        ['Scrolls of [[Remove Curse]], [[Remove Disease]] and [[Neutralize Poison]]', 'Afflictions that come up rarely but end characters.'],
        ['Scrolls of [[Restoration]] and [[Raise Dead]]', 'Negative levels and death. Raise dead needs its diamond as well as the scroll.'],
        ['Scrolls of [[Water Walk]], [[Air Walk]] and [[Tongues]]', 'Travel and talk once in a while.'],
    ], [0.42, 0.58], small=False)
