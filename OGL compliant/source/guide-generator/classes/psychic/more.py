"""Psychic tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and spell progression were read from each class's record (req, adv) and text in builder-ref. Psychic
spells are neither arcane nor divine, so prestige classes that need arcane or divine spells are closed (Ask Your GM). Item texts are
from builder-ref (magic-items, equipment)."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the psychic class, and what it costs', key='multiclass')
    c.bottom('Stay a psychic. Spell levels, discipline spells and powers, amplifications and the pool all follow psychic level, so every '
             'level elsewhere costs several features at once. The one prestige class that fits a psychic well is the [[Loremaster]]: the '
             'psychic list is full of divinations (mind thrust is one), so you qualify early and keep all ten caster levels. The '
             '[[Enchanting Courtesan]] and [[Veiled Illusionist]] suit a face or illusionist; the [[Evangelist]] keeps every psychic feature.')
    c.callout('faq', 'Psychic, not arcane or divine',
              'Psychic spells are their own kind of magic, and psychic casters can\'t use feats or items limited to arcane or divine casters '
              f'(Occult Adventures 144). Prestige classes that ask for arcane spells (Eldritch Knight, Arcane Trickster, Dragon Disciple, Arcane '
              f'Archer, Bloatmage) or divine spells are read as closed: ASK YOUR GM #{ask["arcane"]}. Classes that ask for "spells", "spells of '
              'Nth level" or "psychic spells" are open. A class that adds "+1 level of spellcasting" gives spells per day, spells known and caster '
              'level only: never discipline spells or powers, amplifications or pool growth. The build checks in this tome count prestige casting '
              'only for arcane and divine classes, so the Build Paths state a psychic\'s real casting in words.')
    c.rated('multiclass', '''
2 | Fighter 1 | Armor and shield proficiency and a combat feat, for a Mutation Mind brute. A whole caster level and a discipline spell lost. | ref=no
2 | Mesmerist 1 or 2 | Hypnotic stare (–2 Will on one foe) and a trick, from the same psychic magic. Stare stacks with your Will-save spells, but two caster levels lost hurt more. | ref=no
1 | Any other dip | Spell levels, discipline spells and powers, amplifications and the pool all slow down. A 9-level caster loses the most from a dip. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Loremaster | d6, 4 + Int skills, casting at all 10 levels. Five secrets (with Int 20+ you can pick any: a bonus feat, +2 on a save, Toughness, bonus 1st- and 2nd-level spells), lore (+1/2 level on Knowledge, untrained), bonus languages, greater lore (+10 to identify items) and true lore (legend lore or analyze dweomer once a day). Needs Knowledge (any two) 7 ranks, three metamagic or item creation feats, Skill Focus (a Knowledge) and seven divination spells, one of 3rd level or higher: psychic 7 with mind thrust I, II and III, detect thoughts, anticipate thoughts, augury and hypercognition. |
3 | Enchanting Courtesan | d6, 6 + Int skills, casting at 9 of 10 levels. Covert spells, enchanting touch, +1 to +3 DC against unaware foes, overwhelming touch at 8th. Spell Focus (enchantment or divination), Bluff 5, Sense Motive 5, Knowledge (arcana) 2, Perform (act or dance) 2 (cross-class), two divination and two enchantment spells (one of each 2nd level or higher). Entry at psychic 5. |
3 | Veiled Illusionist | d6, casting at all 10 levels and a sorcerer/wizard illusion spell added each level. Spell Focus (illusion), Bluff 5, Disguise 5 (cross-class), Knowledge (arcana) 2, three illusion spells (one 2nd level or higher). Entry at psychic 5. |
3 | Evangelist | From its 2nd level every level counts as a psychic level for every class feature (aligned class), on its own d8 and 3/4 BAB. Needs Deific Obedience and a deity, plus 5 ranks in a skill other than Knowledge (religion) or 3rd-level spells. Costs one psychic level overall. | ask={ask["deity"]}
3 | Ritualist | d6, casting at all 10 levels, esoteric discoveries for occult rituals. Knowledge (arcana or history) 8 ranks, 3rd-level spells, membership in an occult group and one occult ritual already cast. Entry at psychic 8. | ask={ask["regional"]}
2 | MathFinder Savant | d6, casting at 9 of 10 levels, scroll and wand tricks. Magical Aptitude, an item creation feat, 5 ranks in Knowledge (arcana), Spellcraft and Use Magic Device (cross-class). Entry at psychic 5. |
2 | Daivrat | d6, casting at 9 of 10 levels, genie-themed conjuration. Spell Focus (conjuration), Knowledge (arcana) 7, Knowledge (planes) 7, Spellcraft 5, 3rd-level spells, an elemental language and peaceful contact with a true genie. |
2 | Diabolist, Demoniac, Souldrinker | Casting at 8 or 9 of 10 levels with a fiendish patron. Each needs Fiendish Obedience, a fiend to worship and two spells of one school at two levels. Evil campaigns only. | ask={ask["evil"]}; ref=no
1 | Esoteric Knight | d10, full BAB, bonus combat feats; casting only at even levels. Needs BAB +5, which a psychic reaches at 10th. Five lost caster levels on a 9-level caster. |
1 | Argent Dramaturge | Casting at all 10 levels, but Perform (sing) 6 and Skill Focus (Perform) are cross-class for a psychic. |
''', title='Prestige classes', sort=True)
    c.table(['Prestige class', 'Earliest entry', 'What the psychic gives up'], [
        ['Enchanting Courtesan', 'Psychic 5 (5 ranks)', 'One caster level; discipline, amplification and pool growth while in it'],
        ['Veiled Illusionist', 'Psychic 5 (5 ranks)', 'Discipline, amplification and pool growth while in it'],
        ['Evangelist', 'Psychic 5 (5 ranks)', 'One psychic level (its 1st level)'],
        ['MathFinder Savant', 'Psychic 5 (5 ranks)', 'One caster level; discipline, amplification and pool growth'],
        ['Loremaster', 'Psychic 7 (7 ranks, 3rd-level divination)', 'Discipline, amplification and pool growth while in it'],
        ['Ritualist', 'Psychic 8 (8 ranks)', 'Discipline, amplification and pool growth while in it'],
        ['Esoteric Knight', 'Psychic 10 (BAB +5)', 'Five caster levels'],
    ], [0.24, 0.3, 0.46], title='Prestige entry timing')
    c.table(['Plan', 'Casts as a psychic of level', 'Discipline, amplifications and pool at 20th'], [
        ['Psychic 20', '20', 'Full, with remade self'],
        ['Psychic 7 / Loremaster 10 / Psychic 3', '20', 'As a 10th-level psychic (13th-level discipline power never comes)'],
        ['Psychic 5 / Enchanting Courtesan 10 / Psychic 5', '19', 'As a 10th-level psychic'],
        ['Psychic 10 / Evangelist 10', '19', 'As a 19th-level psychic, no capstone'],
        ['Psychic 8 / Ritualist 10 / Psychic 2', '20', 'As a 10th-level psychic'],
    ], [0.42, 0.2, 0.38], title='What a plan costs by 20th level')
    c.callout('tip', 'Should you take a prestige class?',
              'Rarely. A psychic\'s discipline gives its last spells at 14th to 18th and its best power at 13th, and amplification picks come at '
              '11th, 15th and 19th, so ten prestige levels in the middle cost a lot. The Loremaster pays it back with secrets, a bonus feat and '
              'Knowledge for everything; see its Build Path. Take a prestige class when its main feature is why you play.')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Buy a [[Headband of Mental Prowess]] (Int and your discipline\'s ability) or a [[Headband of Vast Intelligence]] first: DCs, '
             'bonus spells, skills and pool. Then [[Bracers of Armor]] or a [[Ring of Protection]], a [[Cloak of Resistance]], a [[Runestone '
             'of Power]], and a lesser [[Rod of Metamagic, Logical|logical rod]] so fear never shuts you down. The [[Ring of Phrenic Prowess]] '
             'stores 4 extra pool points.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Psychic\'s kit]], a light crossbow, scrolls of [[Remove Fear]] for a friend to read, potions of cure light wounds.'],
        ['4 to 6', '[[Headband of Vast Intelligence]] +2, [[Cloak of Resistance]] +1, [[Bracers of Armor]] +1 or +2, a 1st-level [[Runestone of Power]].'],
        ['7 to 9', '[[Ring of Protection]] +1, [[Belt of Physical Might]] (Dex and Con) +2, a lesser [[Rod of Metamagic, Logical|logical rod]], a lesser [[Rod of Metamagic, Persistent|persistent rod]].'],
        ['10 to 12', '[[Headband of Mental Prowess]] +4, [[Ring of Phrenic Prowess]], higher runestones, a [[Handy Haversack]].'],
        ['13 and up', '+6 headband, [[Ring of Freedom of Movement]], [[Tome of Clear Thought]], quicken rods, a [[Ring of Psychic Mastery]].'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Mental Prowess | +2 to +6 to Int and your discipline's ability: DCs, bonus spells and pool together. The psychic's best item. |
5 | Headband of Vast Intelligence | Int alone, cheaper. Buy it first, then trade up. |
4 | Rod of Metamagic, Logical | Three spells a day with no emotion component: fear and shaken don't stop them. Lesser is 3,000 gp. |
4 | Runestone of Power | Once a day, cast a spell of its level without a slot. Made for spontaneous casters. |
4 | Ring of Phrenic Prowess | Store up to 4 pool points (swift action) and spend them like pool points, or for a stunning touch, concentration or 1 round of spell turning. 20,000 gp. |
4 | Rod of Metamagic, Persistent | Three persistent spells a day without a higher slot (still the longer casting time). |
4 | Cloak of Resistance | Saves; Fortitude and Reflex are poor. Faith psychics skip it (resistance bonuses don't stack). |
4 | Bracers of Armor | Armor AC without armor proficiency. Self-Perfection loses its AC bonus only for worn armor, so check with your GM. |
4 | Ring of Protection | Deflection AC, also against touch. |
4 | Belt of Physical Might | Dex and Con together. |
3 | Ring of Psychic Mastery | One more psychic spell a day of each level from 1st to 4th. 50,000 gp. |
3 | Shard of Psychic Power | Cast one more psychic spell from your list with your slots, as if known. Expensive at higher levels. |
3 | Handy Haversack | Scrolls and rods as a move action. |
3 | Ring of Freedom of Movement | Grapples and paralysis don't stop you. |
3 | Tome of Clear Thought | Inherent Intelligence. |
3 | Amulet of Natural Armor | AC. |
1 | Pearl of Power | Recalls a prepared spell, so it does nothing for a psychic. Buy a runestone of power. |
''', title='Magic items', sort=True)
