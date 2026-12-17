"""Brawler tome: multiclassing and prestige classes, gear and magic items."""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the brawler class, and what it costs', key='multiclass')
    c.bottom('A pure brawler is usually best. Unarmed damage, brawler\'s flurry, martial flexibility and knockout all scale with brawler level, and a prestige '
             'class stops every one of them. A one-level barbarian dip for rage is the only common exception.')
    c.rated('multiclass', '''
3 | Barbarian 1 | Rage: +4 Str and Con, +2 Will, for a few rounds a day, and fast movement. Every flurry hit gains the Str. Costs a step of unarmed damage and a later flexibility step for a long time. | ref=no
2 | Fighter 1 or 2 | A bonus combat feat and heavy armor proficiency. Martial training already counts brawler levels as fighter levels, so this is rarely worth it. | ref=no
2 | Monk 1 (or Unchained Monk 1) | Wis to AC in no armor and a bonus feat. Monk and brawler flurries don\'t combine. | ref=no
2 | Alchemist 1 | Mutagen (+4 alchemical bonus, +2 natural armor) and extracts, keeping martial flexibility. Alchemist levels stack with a Mutagenic Mauler\'s for its mutagen. | ref=no
1 | Any class past 2nd level | Every level away from brawler delays your next unarmed die, flurry step and flexibility step. | ref=no
''', title='Short dips')
    c.rated('prestige', '''
3 | Stalwart Defender | d12, full BAB, an AC bonus, a defensive stance and DR up to 5/–. A tank that stops moving. Its levels don\'t raise your unarmed damage or flurry. |
3 | Pit Fighter | Full BAB, showmanship, arena weapon expertise and weapon tricks for a gladiator. Needs Dazzling Display, Intimidate 5 ranks, Perform 3 ranks and rage or orc ferocity (a half-orc qualifies). Doesn\'t advance brawler features. |
1 | Champion of Hidden Perfection God | Needs the smite evil and still mind class features, so a brawler can\'t qualify without paladin and monk levels. |
2 | Sentinel | Full BAB, symbolic weapon, divine boons and bonus feats. Needs Deific Obedience and Weapon Focus with your deity\'s favored weapon (unarmed strike for Hidden Perfection God). |
2 | Student of War | Full BAB, know your enemy, extra skills and combat feats. Read its requirements before you plan on it. |
2 | Hidden Viking Guard | Rage and bodyguard features for a Hidden Viking-themed defender. |
1 | Shadowdancer | Hide in plain sight and shadow jumps; 3/4 BAB and no brawler progression. |
''', title='Prestige classes')
    c.p('No prestige class in the reference files advances brawler levels. Check every prestige class\'s requirements in its rules text before you plan on it.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('An amulet of mighty fists first, then a belt of physical might (Str and Con), a cloak of resistance and boots of speed. Wear mithral light '
             'armor with the brawling quality. A brawler has no weapon to buy, so the amulet is your weapon.')
    c.table(['Levels', 'Buy first'], [
        ['1 to 4', 'A [[Chain Shirt]] (mithral when you can afford it), a [[Cloak of Resistance]] +1, potions of cure light wounds.'],
        ['5 to 8', '[[Amulet of Mighty Fists]] +1, [[Brawling]] on your armor, [[Belt of Physical Might]] +2 (Str, Con).'],
        ['9 to 12', 'Amulet +2, [[Boots of Speed]], [[Cloak of Resistance]] +3, [[Ring of Protection]] +2, [[Headband of Inspired Wisdom]] +2.'],
        ['13 to 16', 'Amulet +3, belt +4, [[Ring of Freedom of Movement]], cloak +4.'],
        ['17 to 20', 'Amulet +4 or +5, belt +6, a [[Manual of Gainful Exercise]] and a [[Manual of Bodily Health]].'],
    ], [0.12, 0.88], small=False)
    c.rated('item', f'''
5 | Amulet of Mighty Fists | Enhancement bonus on unarmed attack and damage rolls; can carry weapon special abilities instead. Official FAQ price: 4,000 / 16,000 / 36,000 / 64,000 / 100,000 gp. |
5 | Brawling | Armor quality (+3 bonus price): +2 on unarmed attack and damage rolls and on grapple checks, and unarmed strikes count as magic. Not an enhancement bonus, so it stacks with the amulet. |
5 | Belt of Physical Might | +2/+4/+6 to two physical scores: Str and Con. 10,000 / 40,000 / 90,000 gp. |
4 | Boots of Speed | Haste for 10 rounds a day, started as a free action: one more flurry attack at full bonus. 12,000 gp. |
4 | Cloak of Resistance | Saves. Every martial needs one. |
4 | Mithral | Armor one category lighter for class limits (official FAQ): a mithral breastplate keeps your AC bonus. A mithral chain shirt has max Dex +6. |
3 | Chain Shirt | The best cheap light armor; carries the brawling quality. |
3 | Ring of Protection | Deflection AC and CMD. |
3 | Headband of Inspired Wisdom | Wis for Will, Perception and the Stunning Fist DC. |
3 | Ring of Freedom of Movement | Nothing grapples or paralyzes you. 40,000 gp, so later. |
3 | Manual of Gainful Exercise | Inherent Str for the late game. |
3 | Manual of Bodily Health | Inherent Con for the late game. |
2 | Monk's Robe | One more Stunning Fist a day, and a non-monk gets the AC and unarmed damage of a 5th-level monk (Ask Your GM #{ask["robe"]}). 13,000 gp. |
1 | Bracers of Armor | An armor bonus that doesn\'t stack with your mithral shirt and can\'t carry brawling. |
''', title='For every brawler')
    c.rated('item', '''
2 | Cestus | A close weapon: close weapon mastery raises its damage, but Pummeling Style and Jabbing Style need unarmed strikes. |
2 | Spiked Gauntlet | A close weapon that can\'t be disarmed. Same problem as the cestus. |
2 | Gloves of Dueling | +4 CMD against disarm and sunder, and you keep your grip when stunned. Mostly for weapon users. |
''', title='Weapons')
