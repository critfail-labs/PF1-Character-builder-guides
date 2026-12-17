"""Cleric tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table and text in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the cleric class, and what it costs', key='multiclass')
    c.bottom('Stay a cleric. Every level elsewhere delays your next spell level, which is the class\'s main power. The exceptions keep full '
             'casting: the Exalted and the Divine Scion add a caster level at every level, the Evangelist adds every level after its first to '
             'your cleric class features, and the Holy Vindicator trades three caster levels for full BAB, d10 and a channel that stacks.')
    c.rated('multiclass', '''
3 | Wizard, arcanist or sorcerer 3 | Only for the Mystic Theurge, which needs 2nd-level arcane spells too. | ref=no
2 | Fighter 1 | Heavy armor, martial weapons, a combat feat and +1 BAB for a battle cleric. Costs a spell level until the end of the game. | ref=no
2 | Paladin 2 | Smite evil and Cha to saves (divine grace). Lawful good only, and channel energy doesn\'t stack. | ref=no
1 | Any other dip | Domain powers, channel energy and spells all follow cleric level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Exalted | +1 level of divine casting at all 10 levels, a divine brand (a holy symbol), +2 on Fort at 2nd, boons at 3rd, 6th and 9th, an extra domain from your deity at 5th and a miracle-like ability at 10th. Same alignment as your deity, Deific Obedience, Skill Focus (Knowledge [religion]), Diplomacy and Knowledge (religion) 5 ranks, 3rd-level spells. Channel energy stops growing. | ask={ask["obedience"]}
4 | Evangelist | From its 2nd level, each level counts as a cleric level for every cleric class feature (spells, channel, domains); you keep its own d8, 3/4 BAB and saves. Protective grace (+1 dodge AC, +2 at 7th) and boons at 3rd, 6th and 9th. Needs Deific Obedience and BAB +5, 5 ranks in a skill other than Knowledge (religion), or 3rd-level spells. Costs one cleric level overall. | ask={ask["obedience"]}
4 | Divine Scion | +1 level of divine casting at all 10 levels. Choose an opposed alignment: your damaging spells deal +1 per die against it, you gain DR 2 against it at 7th, and your spells stagger it at 8th. Iron Will, Weapon Focus with your deity\'s favored weapon, Knowledge (planes), Knowledge (religion) and Spellcraft 5 ranks; alignment identical to your deity\'s. | ask={ask["deity"]}
3 | Holy Vindicator | d10, full BAB, and +1 level of divine casting at 7 of its 10 levels; its channel energy stacks with yours. A shield that adds your channel dice to AC, Channel Smite free, a channel cone or line at 6th, and doom and death knell on crits and kills. Needs BAB +5, Knowledge (religion) 5 ranks, channel energy and Alignment Channel or Elemental Channel. |
3 | Hidden Order Knight Signifer | +1 level of casting at all 10 levels, an aura of law and armor tricks. Lawful, medium armor, Arcane Armor Training or Warrior Priest, Intimidate 2 ranks, Knowledge (planes) and Spellcraft 5 ranks, 3rd-level spells, and you must slay a devil with more Hit Dice than your level. Built for arcane casters; a cleric gains less from it. |
3 | Mystic Theurge | +1 arcane and +1 divine caster level at every level. Needs 2nd-level divine and 2nd-level arcane spells and Knowledge (arcana) and (religion) 3 ranks. Many spells, but each list stays two to three levels behind. |
2 | Sentinel | d10, full BAB, a sacred bonus with your deity\'s favored weapon, bonus feats and boons. No spell progression, so a cleric loses too much. Needs Deific Obedience, BAB +5 and Weapon Focus with your deity\'s weapon. | ask={ask["obedience"]}
2 | Inheritor\'s Crusader | +1 level of cleric casting at each of its 3 levels, aura of courage and anti-tyranny powers. Hidden Valor Goddess only, lawful good, Iron Will, Knowledge (religion) and Sense Motive 5 ranks, channel positive energy and longsword proficiency. From an Adventure Path. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. "+1 level of casting" adds spells per day and '
        'caster level only; domain powers, channel energy and other cleric features don\'t advance unless the class says so.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Wear the best armor you are proficient with and buy a [[Headband of Inspired Wisdom]] first: more spells and higher DCs. Then a '
             '[[Cloak of Resistance]], a lesser [[Rod of Metamagic, Extend|extend rod]] for the long buffs, and [[Pearl of Power|pearls of power]] '
             'for the spells you use up. A wand of [[Cure Light Wounds]] does the out-of-combat healing so your slots stay free.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Breastplate or scale mail, a heavy shield (or a two-handed weapon), a silver holy symbol, a wand of [[Cure Light Wounds]].'],
        ['4 to 6', '[[Headband of Inspired Wisdom]] +2, [[Cloak of Resistance]] +1, mithral breastplate, a [[Pearl of Power]] (1st).'],
        ['7 to 9', 'Lesser extend rod, +1 armor, [[Ring of Protection]] +1, a wand of [[Restoration, Lesser|lesser restoration]].'],
        ['10 to 12', '+4 headband, [[Belt of Physical Might]] (Con and Str or Dex), [[Phylactery of Positive Channeling]] (+2d6 channel) for a channeler.'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], higher pearls of power, a [[Rod of Metamagic, Quicken|lesser quicken rod]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Headband of Inspired Wisdom | More spells, higher DCs, more domain power uses. |
4 | Cloak of Resistance | Saves. |
4 | Rod of Metamagic, Extend | Three extended spells a day without a higher slot (lesser rod for spells up to 3rd). |
4 | Pearl of Power | Recover a spell slot of its level once a day. |
4 | Ring of Protection | Deflection AC. Doesn\'t stack with [[Shield of Faith]]. |
4 | Phylactery of Positive Channeling | +2d6 to positive channel energy, both healing and damage to undead. The channeler\'s first big item. |
3 | Phylactery of Faithfulness | Tells you whether an action would harm your standing with your deity, before you act. Cheap insurance against becoming an ex-cleric. |
3 | Belt of Physical Might | Two physical scores: Con and Str for a battle cleric. |
3 | Amulet of Natural Armor | AC. |
3 | Rod of Metamagic, Quicken | Quicken a buff without the feat. Expensive. |
3 | Ring of Freedom of Movement | Permanent freedom of movement, so you never prepare it for yourself. |
3 | Handy Haversack | Utility. |
2 | Headband of Alluring Charisma | Only for a channeler who needs Charisma. |
''', title='Magic items')
    c.rated('item', '''
5 | Mithral | Armor counts one category lighter for movement and other limits, with a higher max Dex. It does not change proficiency: mithral full plate still needs heavy armor proficiency. |
4 | Breastplate | Medium armor with a decent max Dex. |
4 | Full Plate | The best AC, but it needs Armor Proficiency, Heavy (a feat, or one level of fighter). |
4 | Heavy Steel Shield | AC for a one-handed weapon user. Needed for Channeled Shield Wall. | db=Heavy steel
3 | Longspear | Reach for a cleric whose deity doesn\'t give a better weapon. Simple. |
3 | Heavy Crossbow | A ranged option for a caster. Simple. |
''', title='Armor and weapons')
    c.p('Your deity\'s favored weapon is always a proficiency for you; check which it is in your setting, because the reference files don\'t '
        'list deity weapons.', 'small')
