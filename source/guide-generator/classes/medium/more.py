"""Medium tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's table ("+1 level" column) and text in builder-ref.
A medium casts psychic spells (archmage and hierophant picks count as arcane or divine, but never for prerequisites), so prestige
classes that need arcane or divine spells are read as closed (Ask Your GM)."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the medium class, and what it costs', key='multiclass')
    c.bottom('Stay a medium. The spirit bonus, surge die and spirit powers all follow medium level, and the intermediate (6th), greater (11th) and '
             'supreme (17th) powers are the class. The one prestige class worth a look is the [[Esoteric Knight]]: martial weapons every day, a bonus '
             'combat feat every other level and psychic esoterica, for a champion medium who will give up spirit growth for ten levels.')
    c.callout('faq', 'Psychic, not arcane or divine',
              f'Medium spells are psychic. Archmage arcana spells count as arcane "though not for the purpose of fulfilling prerequisites", and '
              f'hierophant spells are divine in the same way. So prestige classes that ask for arcane or divine spells (Eldritch Knight, Arcane '
              f'Trickster, Mystic Theurge, Holy Vindicator) are read as closed to a medium (Ask Your GM #{ask["arcane"]}). Classes that ask for '
              '"spells of Nth level" or psychic spells are open. The build checks credit "+1 level of spellcasting" only to arcane and divine classes, '
              'so caster levels for medium prestige paths in this tome are worked out by hand and stated in words.')
    c.rated('multiclass', '''
3 | Fighter 1 or 2 | Martial weapons, heavy armor and shields every day, a bonus combat feat a level and a good Fortitude save. Delays every spirit power by the levels taken. Only for a champion who never channels anything else. | ref=no
2 | Paladin 2 | Charisma to every save (divine grace) and smite evil, with heavy armor. Lawful good only, and every medium power comes two levels late. | ref=no
2 | Oracle 1 or Sorcerer 1 | More 0-level spells and a mystery or bloodline power, still on Charisma. Weak for a whole level of spirit growth. | ref=no
1 | Any other dip | The spirit bonus, surge die, spell levels and the 6th, 11th and 17th-level powers all slow down. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Esoteric Knight | d10, full BAB, all martial weapons, light and medium armor and shields. A bonus combat feat at odd levels (esoteric knight levels count as fighter levels for prerequisites), psychic esoterica at even levels (eldritch armor adds Cha to armor enhancement, eldritch weapon, confounding projection for flanking), and medium spells per day at the five even levels. Needs BAB +5 and 1st-level psychic spells: medium 7. You keep the spirit you channel, but its bonus and powers stop growing. |
3 | Evangelist | From its 2nd level every level counts as a medium level for class features (aligned class), on its own d8, 3/4 BAB and good Reflex. Protective grace (+1, then +2 dodge AC). Needs Deific Obedience and a deity with obedience entries. Costs one medium level overall. | ask={ask["obedience"]}
3 | Stalwart Defender | d12, full BAB, defensive stance, AC bonus, uncanny dodge and DR to 5/–. Needs BAB +7 (medium 9), Dodge, Endurance and Toughness, and light and medium armor proficiency (a medium has it). No spells or spirit growth: for a guardian medium who wants to be a wall. |
2 | Mortal Usher | d8, reaping strike (+1d6 to +5d6 on a Vital Strike), mortal talents, psychopomp gear. Any neutral, Knowledge (planes) and (religion) 6 ranks: medium 6. No spellcasting. A grim match for a medium of the dead, but Vital Strike fights sudden attack. |
2 | Ritualist | d6, casting at all 10 levels and occult ritual tools. Knowledge (arcana or history) 8 ranks, 3rd-level spells (medium 10) and an occult group. Only the ritual tools, and you lose all spirit growth. | ask={ask["regional"]}
2 | MathFinder Savant | Casting at 9 of 10 levels and scroll, wand and identification tricks. Magical Aptitude, an item creation feat, Knowledge (arcana), Spellcraft and Use Magic Device 5 ranks, and 2nd-level spells (medium 7). |
1 | Hidden Name 90 Emissary | Summons and spirit conduits, casting at 7 of 10 levels. Needs Spirit Beacon, Iron Will and a familiar or spirit animal: only a Kami Medium (shikigami) or Outer Channeler qualifies. |
1 | Battle Herald | Needs challenge and inspire courage. The Storyteller has inspire courage but no challenge: closed without a dip. |
''', title='Prestige classes', sort=True)
    c.callout('tip', 'Should you take a prestige class?',
              'Only for a champion medium who wants to be a full warrior: the Esoteric Knight turns your 3/4 BAB into full BAB for ten levels and '
              'gives five combat feats, but the spirit bonus stays at its entry value and a medium 10 never reaches the greater and supreme powers. '
              'Enter at medium 7, take ten Esoteric Knight levels and finish with three medium levels (medium 10: the intermediate power, +3 spirit '
              'bonus, a 1d8 surge). The Esoteric Knight Build Path shows the plan. The Evangelist is the only class that keeps every medium feature, where your deity allows it.')
    c.table(['Prestige class', 'Earliest entry', 'What the medium gives up'], [
        ['Esoteric Knight', 'Medium 7 (BAB +5)', 'Spirit bonus, surge die and spirit powers stop growing; half the spell levels'],
        ['Evangelist', 'Medium 5 (5 ranks)', 'One medium level (its 1st level)'],
        ['Mortal Usher', 'Medium 6 (6 ranks)', 'All medium growth and all spells per day while in it'],
        ['Stalwart Defender', 'Medium 9 (BAB +7)', 'All medium growth and all spells per day while in it'],
        ['Ritualist', 'Medium 10 (3rd-level spells)', 'All medium growth except spells per day'],
    ], [0.24, 0.26, 0.5], title='Prestige entry timing')
    c.table(['Plan', 'Spirit bonus and powers at 20th', 'Medium spells at 20th'], [
        ['Medium 20', '+6, all four powers and the capstone', 'As a 20th-level medium'],
        ['Medium 18 / Fighter 2', '+5, all four powers, no capstone', 'As an 18th-level medium'],
        ['Medium 10 / Esoteric Knight 10', '+3, lesser and intermediate powers', 'As a 15th-level medium (five advancing levels)'],
        ['Medium 5 / Evangelist 10 / Medium 5', '+5, all four powers, no capstone', 'As a 19th-level medium, if aligned class gives spells (ASK YOUR GM)'],
    ], [0.34, 0.36, 0.3], title='What a plan costs by 20th level')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Deity rules (Evangelist) depend on your deity\'s own '
        'entry, which this tome does not cover.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Wear medium armor with the [[Spirit-bonded]] special ability (+1 spirit bonus with every legend) as soon as you can afford +6,000 gp. '
             'Then a [[Headband of Alluring Charisma]], a [[Cloak of Resistance]] for your two poor saves, a [[Belt of Giant Strength]] for a champion '
             'and a [[Runestone of Power]], the spontaneous caster\'s free spell. Wands and scrolls through Use Magic Device cover the days your spirit '
             'didn\'t.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A breastplate or a chain shirt, a greatsword or falchion for champion days (you are proficient only while channeling '
                   'the champion), a light crossbow, a wand of [[Cure Light Wounds]] (Use Magic Device), [[Remove Fear]] scrolls.'],
        ['4 to 6', '[[Cloak of Resistance]] +1, a +1 weapon, a mithral breastplate, a [[Headband of Alluring Charisma]] +2 or [[Belt of Giant Strength]] +2.'],
        ['7 to 9', '[[Spirit-bonded]] on your armor, [[Ring of Protection]] +1, a 1st-level [[Runestone of Power]].'],
        ['10 to 12', 'Headband or belt +4, [[Amulet of Natural Armor]], a lesser [[Rod of Metamagic, Extend|extend rod]] for buff days.'],
        ['13 and up', 'Ability items +6, [[Ring of Freedom of Movement]], higher runestones, a [[Tome of Leadership and Influence]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Spirit-bonded | +6,000 gp armor quality, medium armor only: +1 spirit bonus with every legend, and +1 on saves against psychic spells and effects from incorporeal creatures. Stacks with Spirit Focus. Crafting it needs Craft Magic Arms and Armor and call spirit. |
5 | Headband of Alluring Charisma | Spell DCs, bonus spells, energy font channels and the marshal's skills. |
4 | Belt of Giant Strength | A champion's attack and damage. |
4 | Cloak of Resistance | Fortitude and Reflex are poor saves, and a failed Will save at 4 influence hurts. |
4 | Runestone of Power | Once a day, cast a spell of its level without a slot. Made for spontaneous casters. |
4 | Ring of Protection | Deflection AC, also against touch. |
3 | Amulet of Natural Armor | AC. |
3 | Rod of Metamagic, Extend | Long buffs on medium spells (arcane surge and wild arcana allow no metamagic). |
3 | Handy Haversack | Wands and scrolls as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don't stop you. |
3 | Tome of Leadership and Influence | Inherent Charisma. |
2 | Candle of Spirit Protection | A 10-ft. ring that keeps haunts, incorporeal creatures, phantoms and mediums channeling a spirit out. Useful against enemy spirits; it keeps you out too while you channel. |
2 | Spirit Slate | Four answers about a dead creature from a bone fragment. Location and connection channel already do much of this. |
2 | Spirit Mirror | Talk to the recently dead. Same job as location channel. |
1 | Pearl of Power | Recalls a prepared spell, so it does nothing for a medium. Buy a runestone of power. |
''', title='Magic items', sort=True)
