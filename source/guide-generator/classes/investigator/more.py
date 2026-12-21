"""Investigator tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements were read from each class's rules text in builder-ref (prest.py); the master spy and master chymist facts match
the prestige guides in classes/prestige_master_spy and prestige_master_chymist. Item notes were written from each item's text.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the investigator class, and what it costs', key='multiclass')
    c.bottom('Stay an investigator. Inspiration, studied strike, talents and extracts all follow investigator level, and a dip delays every one '
             'of them. The one prestige class that fits is the [[Master Spy]] for an intrigue campaign, entered at 8th: it keeps your skills '
             'and adds sneak attack, but stalls your extracts and talents for ten levels.')
    c.rated('multiclass', '''
3 | Fighter 1 | Medium and heavy armor, shields, martial weapons and a combat feat. Costs a talent level\'s worth of everything else. | ref=no
3 | Swashbuckler 1 | Martial weapons, panache, opportune parry and riposte and Weapon Finesse for light or one-handed piercing weapons. For a rapier duelist. | ref=no
2 | Rogue (Unchained) 2 | Finesse training (Weapon Finesse free), sneak attack +1d6 and a rogue talent. Sneak attack and studied strike don\'t combine into one bigger bonus. | ref=no
1 | Any other dip | Inspiration, studied strike and extracts all follow investigator level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
3 | Master Spy | Class level on Bluff, Disguise and Sense Motive, sneak attack +4d6 over ten levels, glib lie, nondetection and a constant mind blank later. Needs Deceitful, Iron Will, Bluff 7 and Disguise 7 ranks, Perception 5 and Sense Motive 5: enter at 8th. No extracts or talents while in it. |
2 | MathFinder Chronicler | Bardic performance and a writer\'s tricks for an investigator who wants to inspire. Needs Linguistics 3, Perform (oratory) 5 and Profession (scribe) 5 ranks and something you wrote that someone paid for. |
2 | Master Chymist | A mutagenic alter ego, advanced mutagens and brutality. Needs 3rd-level extracts, the mutagen, and the feral or infuse mutagen discovery, which an investigator can\'t take. | ask={ask["chymist"]}
2 | Loremaster | Ten levels of casting and secrets, for a questioner or psychic detective: seven divination spells (one of 3rd level or higher), three metamagic or item creation feats and Skill Focus (Knowledge), and 7 ranks in two Knowledge skills. |
1 | Arcane Trickster | Needs sneak attack +2d6, which an investigator doesn\'t have, plus arcane spells of 2nd level. |
''', title='Prestige classes')
    c.p('Requirements above are from each prestige class\'s rules text in the reference files. Master Spy is followed in a Build Path in '
        '[[ch:build-paths]].', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A [[Rapier]] and a mithral [[Chain Shirt]], then a [[Cloak of Resistance]] and [[Ring of Protection]]. The [[Headband of Vast '
             'Intelligence]] is your most important item: more skill ranks, extract DCs and bonus extracts. An [[Agile]] rapier gives Dexterity '
             'to damage without Fencing Grace.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A rapier (or two short swords), a chain shirt or studded leather, an alchemist\'s lab for your Craft (alchemy) bonus, '
                   'antitoxin and alchemist\'s fire.'],
        ['4 to 6', 'A +1 rapier, [[Headband of Vast Intelligence]] +2, [[Cloak of Resistance]] +1, a mithral chain shirt.'],
        ['7 to 9', '[[Belt of Incredible Dexterity]] +2, [[Ring of Protection]] +1, a +1 [[Agile]] rapier if you skipped Fencing Grace.'],
        ['10 to 12', 'Headband +4, a +2 weapon, [[Eyes of the Eagle]] or [[Hat of Disguise]] for your role.'],
        ['13 and up', '[[Belt of Physical Perfection]] or [[Headband of Mental Prowess]], [[Ring of Freedom of Movement]], a +3 weapon or better.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Headband of Vast Intelligence | Int: extract DCs, bonus extracts, skill ranks in skills chosen when first worn. |
4 | Cloak of Resistance | Saves; your Fortitude is bad. |
4 | Ring of Protection | Deflection AC. |
4 | Belt of Incredible Dexterity | Attack, AC and Reflex for a finesse fighter. |
4 | Agile | A weapon property: Dexterity to damage with Weapon Finesse. Saves Weapon Focus and Fencing Grace, or works with short swords. |
3 | Hat of Disguise | Disguise self at will: the infiltrator\'s and spy\'s hat. |
3 | Eyes of the Eagle | +5 Perception. |
3 | Handy Haversack | Utility. |
3 | Circlet of Persuasion | +3 on Charisma checks and skills for a face. |
3 | Ring of Freedom of Movement | Permanent freedom of movement, saving a 4th-level slot. |
3 | Belt of Physical Perfection | Str, Dex and Con at once. |
3 | Headband of Mental Prowess | Int and one other mental score. |
2 | Boots of Speed | Haste in rounds a day; you can mix haste yourself from 7th. |
2 | Wayfinder | A light, a compass, and a home for an ioun stone. |
''', title='Magic items')
    c.rated('item', '''
5 | Rapier | 18 to 20 critical, finesse, and Fencing Grace adds Dexterity to damage. |
5 | Mithral | Armor counts one category lighter, with a higher max Dex and a smaller check penalty. A mithral chain shirt. |
4 | Chain Shirt | The best light armor for a Dexterity investigator. |
4 | Short Sword | A light weapon for two-weapon fighting. |
3 | Sword Cane | A concealed weapon for a detective in polite company. |
3 | Studded Leather | Cheaper light armor with a higher max Dex. |
3 | Sap | Nonlethal studied strikes: take prisoners for questioning. |
3 | Alchemist\'s Lab | +2 on Craft (alchemy) to make alchemical items, on top of your class level bonus. |
2 | Hand Crossbow | A ranged backup; studied combat doesn\'t work with it. |
2 | Pistol | For the steel hound or a firearm training talent. |
''', title='Armor, weapons and tools')
