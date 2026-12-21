"""Paladin tome: lay on hands, mercies and channel positive energy.

Mercy notes were written from each mercy's text in builder-ref (group paladin-mercies). The reference files list mercies without the
paladin level each one needs, so no row gives a lvl= and the chapter says so.
"""


def lay_on_hands(g, ask):
    c = g.chapter('Lay on Hands and Mercies', 'Healing yourself as a swift action, and the conditions your touch removes', key='lay-on-hands')
    c.bottom(f'Lay on hands on yourself is a swift action: it keeps you fighting while you attack. Pick mercies for the conditions that end '
             f'fights: sickened and staggered early, then nauseated, stunned and paralyzed, and ensorcelled (a dispel magic) when you can. Take '
             f'[[Extra Lay On Hands]] once or twice. Mercy levels are Ask Your GM #{ask["mercy_lvl"]}.')
    c.table(['Paladin level', '2', '4', '6', '8', '10', '12', '14', '16', '18', '20'], [
        ['Healing per use', '1d6', '2d6', '3d6', '4d6', '5d6', '6d6', '7d6', '8d6', '9d6', '10d6 (max at 20th with holy champion)'],
        ['Uses a day', '1 + Cha', '2 + Cha', '3 + Cha', '4 + Cha', '5 + Cha', '6 + Cha', '7 + Cha', '8 + Cha', '9 + Cha', '10 + Cha'],
    ], [0.14] + [0.075] * 9 + [0.185], small=True, title='Lay on hands by level')
    c.table(['', 'How it works'], [
        ['**Action**', 'Standard action on another creature, swift action on yourself. Only one free hand is needed, so a sword-and-board '
                       'paladin must free a hand (drop or sheathe the weapon) to heal an ally; healing yourself works the same way.'],
        ['**Undead**', 'A melee touch attack that doesn\'t provoke and allows no save: 1d6 per two levels of positive energy damage. Lay on hands '
                       'uses positive energy (official FAQ).'],
        ['**Mercies**', 'Every mercy you have applies whenever you use lay on hands to heal one target. A mercy can remove a condition caused '
                        'by a curse, disease or poison without curing it; the condition returns after an hour unless the mercy also removes '
                        'the affliction (diseased, poisoned and cursed do).'],
        ['**Channel energy**', 'From 4th, two lay on hands uses channel positive energy as a cleric of your level (1d6 per two levels in a 30-ft. '
                               'burst, Cha-based DC). Weak as healing; better as [[Channel Smite]] against undead.'],
        ['**More uses**', '[[Extra Lay On Hands]] (+2 a day, stacks), [[Extra Channel]] (+4 a day, only to channel), the [[Sacred Servant]]\'s '
                          'holy symbol and Charisma items.'],
    ], [0.16, 0.84], small=False)
    c.h('Mercies')
    c.p(f'Every mercy in the reference files, rated: the Core Rulebook mercies and those from Healer\'s Handbook. A '
        f'mercy that names another needs it first. The reference files don\'t record the level each mercy needs, so this table has no Lvl '
        f'column values; check the book or agree with your GM (Ask Your GM #{ask["mercy_lvl"]}).', 'small')
    c.rated('mercy', '''
5 | Ensorcelled | Lay on hands also acts as dispel magic at your paladin level. Ends hostile spells on an ally with every heal. |
5 | Nauseated | Ends nausea, which takes a creature out of a fight. Needs sickened first. |
5 | Paralyzed | Ends paralysis. Paralysis is often a death sentence; this saves a party member. |
5 | Stunned | Ends stunning. |
4 | Sickened | Ends sickened. Common from poisons, spells and auras, and needed for nauseated. |
4 | Staggered | Ends staggered (unless the target is at exactly 0 hit points). Slow and similar effects stop mattering. |
4 | Dazed | Ends dazed. |
4 | Cursed | Lay on hands also acts as remove curse at your paladin level. |
4 | Poisoned | Lay on hands also acts as neutralize poison at your paladin level. |
4 | Injured | Fast healing 3 for rounds equal to half your level: up to 30 more hit points per use at 20th. Needed for amputated. |
4 | Confused | Ends confusion. |
4 | Haunted | A new save against charm and compulsion, immunity to possession and mental control, as the second effect of protection from evil. |
4 | Blinded | Ends blindness. |
3 | Fatigued | Ends fatigue. Needed for exhausted. |
3 | Exhausted | Ends exhaustion. Needs fatigued first. |
3 | Shaken | Ends shaken. Needed for frightened. Your aura of courage already helps allies within 10 ft. |
3 | Frightened | Ends frightened. Needs shaken first. |
3 | Diseased | Lay on hands also acts as remove disease at your paladin level. You are immune to disease; this is for allies. |
3 | Enfeebled | Dispels magical effects that reduce one ability score. Needed for restorative. |
3 | Restorative | Heals 1d4 ability damage to one score. Needs enfeebled first. |
3 | Petrified | Acts as stone to flesh, only to end petrification. |
3 | Targeted | Lay on hands also acts as sanctuary on the target (Will DC 10 + 1/2 level + Cha). |
2 | Deafened | Ends deafness. |
2 | Riled | Acts as calm emotions, only to suppress morale bonuses and non-fear emotion effects. |
2 | Deceived | A new save to disbelieve illusions the target failed against in the last minute. |
2 | Amputated | Regrows lost limbs and organs as regenerate. Rarely needed, but nothing else does it this cheaply. Needs injured first. |
''', title='Mercies, rated')
    c.callout('tip', 'Plan mercies for your party',
              'You get mercies at 3rd, 6th, 9th, 12th, 15th and 18th, plus [[Extra Mercy]]. A healer takes the condition cures; a front-liner who '
              'mostly heals their own wounds takes injured and the conditions that stop them acting (staggered, nauseated, stunned, paralyzed). Once a '
              'mercy is chosen it can\'t be changed, except with the oath of charity (see [[ch:oaths]]).')
