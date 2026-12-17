"""Summoner tome: summon monster in play, multiclassing and prestige classes, gear and magic items.

The summon monster lists are from the Summon Monster I spell text in builder-ref (Table 10-1); creature statistics are not in the reference files,
so the picks below name creatures and their subtype only. Prestige class requirements are from each class's record (bq.py class NAME). Item
notes are from the item texts in builder-ref.
"""


def summoning(g, ask):
    c = g.chapter('Summon Monster in Play', 'The spell-like ability: when to use it and what to call', key='summoning')
    c.bottom('Summon monster is a standard action that lasts a minute a level, 3 + Cha times a day, but only while the eidolon is not summoned, and '
             'only one at a time. Use it when the eidolon is dead or badly hurt, when you need many bodies, or when a fight needs a specific '
             'ability. The master summoner can summon with the eidolon out and keep many summons at once.')
    c.table(['Summoner level', 'Spell-like ability', 'What to call (Table 10-1)'], [
        ['1st–2nd', 'Summon monster I', 'An eagle or a dog to flank; a pony to carry. Weak; the eidolon is better.'],
        ['3rd–4th', 'Summon monster II', 'A Small elemental, a giant spider, a wolf or a horse; a lemure for an evil summoner.'],
        ['5th–6th', 'Summon monster III', 'A lantern archon (good) or dretch (evil), a leopard or cheetah, a dire bat, a constrictor snake.'],
        ['7th–8th', 'Summon monster IV', 'A Medium elemental, a lion, a dire wolf, a hound archon (good) or hell hound (evil), a mephit.'],
        ['9th–10th', 'Summon monster V', 'A bralani azata (good), bearded devil or babau (evil), a Large elemental, a dire lion, a salamander or xill.'],
        ['11th–12th', 'Summon monster VI', 'A lillend azata (good), erinyes or succubus (evil), a Huge elemental, an invisible stalker, a dire tiger.'],
        ['13th–14th', 'Summon monster VII', 'A bone devil, vrock or bebilith (evil), a greater elemental, a roc, a tyrannosaurus.'],
        ['15th–16th', 'Summon monster VIII', 'A barbed devil or hezrou (evil), an elder elemental.'],
        ['17th–18th', 'Summon monster IX', 'An astral deva, ghaele azata or trumpet archon (good); a glabrezu, ice devil or nalfeshnee (evil).'],
        ['19th–20th', 'Gate or summon monster IX', 'Gate calls a specific creature (you pay any material component).'],
    ], [0.15, 0.22, 0.63], title='The spell-like ability by level')
    c.p('Creatures marked on Table 10-1 come with the celestial template if you are good and the fiendish template if you are evil (your choice '
        'if neutral). Read each creature\'s Bestiary entry before you call it: the reference files don\'t hold monster statistics. Casting a higher '
        'summon monster to call 1d3 or 1d4 + 1 weaker creatures is often better than one creature of the top level.', 'small')
    c.callout('tip', 'Running summons fast',
              f'Keep a stat card for the three or four creatures you call most at each level, with Augment Summoning\'s +4 Str and Con already added. '
              f'Decide before the game which creature you call for a flying foe, a swarm and a single brute. With the master summoner or broodmaster, '
              f'agree a time limit with the group (Ask Your GM #{ask["hordes"]}).')


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the summoner class, and what it costs', key='multiclass')
    c.bottom('Stay summoner to 20th. The eidolon\'s Hit Dice, evolution pool and abilities follow your summoner level only, and so do summon '
             'monster and your spells. A prestige class that adds spellcasting still leaves the eidolon behind. The one exception is the '
             '[[Genie Binder]], whose levels stack with summoner levels for a genie eidolon.')
    c.rated('multiclass', '''
2 | Cleric, oracle or other divine caster 3 | For the mystic theurge only. The eidolon falls three levels behind for good. | ref=no
1 | Any other dip | Every level elsewhere costs the eidolon a level of Hit Dice, pool and abilities, and costs you a spell level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Genie Binder | d6, 1/2 BAB, good Will, five levels. Binding pool and elemental seals; genie summons. At 1st choose a genie minion (an eidolon with the genie subtype whose effective summoner level adds your genie binder levels) or more spellcasting. Spellcasting at 2nd, 4th and 5th (and 3rd for the spellcasting choice). Needs a nongood alignment, Persuasive, Spell Focus (conjuration), Diplomacy 4, Knowledge (nobility) 4 and Knowledge (planes) 11 ranks, and summon monster VI as a spell-like ability (summoner 11th). For an Unchained summoner with a genie eidolon: the eidolon keeps rising. | ask={ask["regional"]}
3 | Blackfire Adept | d6, 1/2 BAB, ten levels, +1 spellcasting at most levels. Profane bonuses against a chosen fiend subtype, blackfire eruption, breaching summons through magic circles. Needs a non-good alignment, Augment Summoning, Spell Focus (conjuration), Knowledge (planes) and Spellcraft 5 ranks, summon monster III, and Abyssal and Infernal. The eidolon stops growing. | ask={ask["regional"]}
2 | Mystic Theurge | Needs 2nd-level arcane and divine spells (summoner 4, cleric 3). Your eidolon and summon monster stop at summoner 4. Only for a caster who treats the eidolon as a side benefit. |
2 | Dragon Disciple | Needs 1st-level arcane spells without preparation: a summoner qualifies. d12, natural armor, claws, bite, Str and Con. You become the fighter while the eidolon stalls. A synthesist already does this better. |
2 | Hidden Order Knight Signifer | Needs medium armor proficiency (a summoner lacks it), Arcane Armor Training, 3rd-level spells and a lawful alignment. +1 spellcasting each level. | ask={ask["regional"]}
1 | Eldritch Knight | Needs martial weapon proficiency (a summoner lacks it) and 3rd-level arcane spells. Full BAB for you, but the eidolon does the fighting. |
1 | Loremaster | Needs seven divination spells; the summoner list has few. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s record in the reference files. A prestige class that adds "+1 level of spellcasting" '
        'advances your summoner spells per day and spells known, nothing else: not the eidolon, summon monster or shield ally line. Each prestige '
        'class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level, and how the eidolon shares your slots', key='gear')
    c.bottom('The eidolon shares your magic item slots: if you both wear a belt, yours works and its belt goes dormant. Decide each slot by who '
             'gains most. Give the eidolon the belt ([[Belt of Giant Strength]]), the amulet ([[Amulet of Mighty Fists]] or [[Amulet of Natural '
             'Armor]]) and perhaps the ring; keep the headband ([[Headband of Alluring Charisma]]), the cloak and the body slot for yourself.')
    c.p(f'An eidolon can\'t wear armor and needs the right limbs to use an item: a quadruped has no hands for rings or gloves. Whether force '
        f'effects such as bracers of armor count as armor for it, and which slots each base form can use, is Ask Your GM #{ask["eidolon_gear"]}.',
        'small')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Chain Shirt]] or a mage armor habit, a light crossbow, a wand of [[Lesser Rejuvenate Eidolon]] as soon as you can, potions '
                   'of cure light wounds for yourself.'],
        ['4 to 6', 'A [[Cloak of Resistance]] (you), an [[Amulet of Mighty Fists]] +1 or [[Amulet of Natural Armor]] (eidolon), a [[Headband of '
                   'Alluring Charisma]] +2.'],
        ['7 to 10', 'A [[Belt of Giant Strength]] +2 (eidolon), a [[Ring of Protection]] +1 (whoever gets hit more), a [[Runestone of Power]] '
                    '(1st) for extra haste-level slots later, [[Handy Haversack]].'],
        ['11 to 15', 'An [[Eidolon Anchoring Harness]] (body slot on the eidolon), a +4 headband, a [[Rod of Metamagic, Extend]] for long buffs.'],
        ['16 to 20', 'A [[Belt of Physical Might]] or +6 belt (eidolon), [[Ring of Freedom of Movement]], a [[Runestone of Power]] for 3rd or 4th level.'],
    ], [0.12, 0.88])
    c.rated('item', f'''
5 | Amulet of Mighty Fists | Enhancement bonus (and properties) on all of the eidolon's natural attacks. The striker's weapon. |
5 | Belt of Giant Strength | +2 to +6 Str for the eidolon (it uses the belt slot you share). |
4 | Headband of Alluring Charisma | Your DCs, bonus spells, summon monster uses and Use Magic Device. |
4 | Cloak of Resistance | Your saves; the eidolon vanishes if you fail one. |
4 | Eidolon Anchoring Harness | When the eidolon would be sent home (you unconscious, or it at negative hit points equal to Con), it spends a summon monster use to stay 1 more round, as long as you are within 100 ft. Body slot. |
4 | Staff of Eidolons | Lesser rejuvenate eidolon and unfetter (1 charge) and lesser evolution surge (2 charges); you can recharge it. |
3 | Amulet of Natural Armor | Natural armor for the eidolon, if it has no mighty fists. |
3 | Ring of Protection | Deflection AC for you or the eidolon. |
3 | Runestone of Power | The spontaneous caster's pearl of power: cast a spell of its level without using a slot. |
3 | Rod of Metamagic, Extend | Extend a spell without the longer casting time of spontaneous metamagic. |
3 | Handy Haversack | Carry the wands and potions you need without the eidolon. |
3 | Belt of Physical Might | +4 to two physical scores for the eidolon. |
2 | Bracers of Armor | Armor AC for you; for the eidolon, Ask Your GM #{ask["eidolon_gear"]}. |
2 | Ring of Freedom of Movement | Immunity to grapples and paralysis for whoever wears it. |
2 | Chain Shirt | Light armor with no spell failure for summoner spells. |
''', title='Key items', sort=True)
