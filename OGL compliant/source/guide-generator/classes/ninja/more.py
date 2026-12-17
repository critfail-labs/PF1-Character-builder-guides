"""Ninja tome: multiclassing and prestige classes, gear, magic items and poisons.

Prestige requirements and level features are from each prestige class's record (core.json req and prog) and rules text.
Poison numbers are from the poison groups added to equipment.json in the December 2026 update.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the ninja class, and what it costs', key='multiclass')
    c.bottom('A single-classed ninja is strong: sneak attack, ki and tricks all follow ninja level, and hidden master waits at 20th. The one '
             'prestige class that pays well is the [[Shadowdancer]]: evasion, defensive roll and improved evasion (which a ninja has to buy with '
             'master tricks), shadow jump and a shadow companion. The [[Assassin]] keeps sneak attack pace and adds death attack.')
    c.rated('multiclass', '''
3 | Monk (Unchained) 2 | Full BAB for those levels, good Fort, two bonus feats, unarmed strike and evasion at 2nd (which a ninja otherwise waits until 10th for). Ki pools stack, but the Unchained monk\'s pool starts at 3rd. Costs a sneak die. | ref=no
3 | Fighter 1 or 2 | A combat feat per level, martial weapons and armor. Costs a sneak die and skill ranks. | ref=no
2 | Rogue (Unchained) | Not covered by the reference files for an alternate class. Sneak attack from two classes and evasion appeal, but ask your GM first. | ref=no
1 | Any class past 2nd level | Every level away from ninja costs sneak dice, ki points and tricks, and the capstone. | ref=no
''', title='Short dips')
    c.rated('prestige', '''
4 | Shadowdancer | d8. Hide in plain sight at 1st; evasion, darkvision and uncanny dodge at 2nd; a shadow companion and a rogue talent at 3rd; shadow jump (teleport between shadows) from 4th; defensive roll, improved uncanny dodge, slippery mind and improved evasion later. No sneak attack. Needs [[Combat Reflexes]], [[Dodge]], [[Mobility]], Stealth 5 and Perform (dance) 2 ranks (Perform is a ninja class skill). |
3 | Assassin | d8. Sneak attack +1d6 at odd levels (keeps pace), death attack, poison use, hidden weapons, hide in plain sight at 8th. Evil only, Disguise 2 and Stealth 5 ranks, and a killing to join. |
3 | Master Spy | d8. Sneak attack +1d6 at 1st, 4th, 7th and 10th, master of disguise, glib lies, mind-reading defenses and death attack at 8th. Needs [[Deceitful]], [[Iron Will]], Bluff and Disguise 7 ranks, Perception and Sense Motive 5. |
3 | Hidden Poisoners Guild Poisoner | Master poisoner tricks, poison resistance and immunity, sneak attack only at 5th and 10th. Needs the poison use class feature (a ninja has it), Craft (alchemy), Craft (traps), Heal and Sleight of Hand 5 ranks, and 1,000 gp of donated poisons. |
2 | Hidden Mantis Order Assassin | Lawful evil. Sneak attack +1d6 at 1st and every 3 levels, sabre fighting and mantis powers. Needs Exotic Weapon Proficiency and Weapon Focus (sawtooth sabre), [[Two-Weapon Fighting]], [[Alertness]], Intimidate, Perception and Stealth 5 ranks. |
2 | Sleepless Detective | d8. Sneak attack +1d6 at 1st, 4th, 7th and 10th, plus investigation powers. Needs [[Alertness]], Craft (alchemy), Perception and Sense Motive 5 ranks, Knowledge (local) 2. |
2 | Hidden Halfling Railroad Tiller | Chaotic good. Sneak attack +1d6 at 3rd, 6th and 9th, scarecrow and crop guardian powers, bonus teamwork feats. Needs any two teamwork feats, sneak attack +2d6, Disguise, Stealth and Survival 5 ranks, Knowledge (local) 3. |
2 | Duelist | Full BAB, canny defense and precise strike, but no sneak attack. Needs BAB +6, [[Dodge]], [[Mobility]], [[Weapon Finesse]], Acrobatics and Perform 2 ranks. |
''', title='Prestige classes')
    c.p('A ninja can\'t enter the arcane trickster, which needs arcane spells. Each prestige class also has its own short guide in this project.',
        'small')


def gear(g, ask):
    c = g.chapter('Gear, Magic Items and Poisons', 'What to buy, by level', key='gear')
    c.bottom('A [[Mithral chain shirt]], two light blades (or shuriken by the fistful) and a [[Belt of Incredible Dexterity]] carry you most of '
             'the game. Put gold into a [[Cloak of Resistance]] for your weak saves and a [[Headband of Alluring Charisma]] for ki. An agile '
             'weapon gives a two-weapon ninja Dex to damage. Poison use makes poisons safe for you: a dose of an injury poison turns a sneak attack '
             'into a save-or-suffer.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Studded leather or a chain shirt, two short swords or wakizashis (or 20 shuriken), [[Black adder venom]] or [[Medium spider venom]].'],
        ['4 to 6', '[[Mithral chain shirt]], [[Cloak of Resistance]] +1, [[Belt of Incredible Dexterity]] +2, [[Headband of Alluring Charisma]] +2.'],
        ['7 to 9', '+1 agile weapons, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, [[Large scorpion venom]] for sneak attacks.'],
        ['10 to 12', '+4 Dex belt, [[Boots of Speed]], +2 cloak, ring and amulet, [[Wyvern poison]].'],
        ['13 and up', '+6 belt, weapon abilities like keen or holy, a [[Ring of Freedom of Movement]], [[Deathblade]] for the target that matters.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Wakizashi | Light, 1d6, 18 to 20, piercing or slashing. Finessable, and slashing for Slashing Grace. The ninja\'s best blade. |
4 | Short sword | Light, 1d6, 19 to 20. Cheap; the two-weapon default. |
4 | Shuriken | Drawn like ammunition, so a full attack of throws needs no Quick Draw. 1d2 damage, 10-ft. range: the sneak attack does the work. | db=Shuriken (5)
4 | Katana | One-handed with the class\'s proficiency, 1d8, 18 to 20. The Strength ninja\'s blade. |
3 | Shortbow | 1d6, x3, 60 ft. A composite bow adds Strength. Sneak attack only within 30 ft. |
3 | Kama | Light, slashing, trip. A slashing backup for Slashing Grace. |
3 | Siangham | Light, 1d6, piercing. |
2 | Kusarigama | Reach and trip, but two-handed and weak damage. |
2 | Nunchaku | Light, disarm. |
2 | Sai | Light, 1d4, disarm. |
2 | Dagger | Simple, light and thrown. A backup. |
''', title='Weapons')
    c.p('Ranged sneak attacks work only within 30 ft. ([[Deadly Range]] adds 10 ft.). The ninja is proficient with the weapons above; a sap, rapier '
        'or hand crossbow needs a feat.', 'small')
    c.rated('item', '''
5 | Mithral chain shirt | Light armor, +4 AC, max Dex +6, no armor check penalty, 1,100 gp. Evasion (a master trick) needs light or no armor. | db=Mithral Shirt
3 | Chain shirt | +4 AC, max Dex +4, –2 armor check penalty. The best armor at 1st if you can afford 100 gp. |
3 | Studded leather | +3 AC, max Dex +5, –1 armor check penalty. The cheap start. |
''', title='Armor')
    c.rated('item', '''
5 | Belt of Incredible Dexterity | Attack, AC, Reflex and Stealth. |
4 | Headband of Alluring Charisma | More ki points and higher trick DCs. |
4 | Cloak of Resistance | Your Fortitude and Will are weak. |
4 | Agile | A +1 weapon ability: Dex to damage with Weapon Finesse, halved in the off hand. Dex to damage for a two-weapon ninja. |
3 | Ring of Protection | Deflection AC. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Boots of Speed | One more attack in a full attack, stacking with the ki attack. |
3 | Effortless Lace | A weapon counts as light for Weapon Finesse and light-weapon abilities. With agile, a finessed katana with Dex to damage. |
3 | Ring of Freedom of Movement | Grapples and paralysis can\'t stop you. |
3 | Cloak of Elvenkind | +5 competence on Stealth. 2,500 gp. |
3 | Boots of Elvenkind | +5 competence on Acrobatics. 2,500 gp. |
3 | Hat of Disguise | Disguise self at will, the hat included. 1,800 gp. For an infiltrator without sudden disguise. |
3 | Blinkback Belt | Thrown weapons drawn from it teleport back after the attack. For a dagger thrower; shuriken draw like ammunition anyway. |
2 | Ring of Invisibility | Invisibility as the spell. Vanishing trick does this for 1 ki. |
2 | Quick Runner\'s Shirt | Once a day, a swift action for an extra move action, then your turn ends. An escape. |
2 | Belt of Giant Strength | For the katana path only. |
''', title='Magic items')
    c.rated('item', '''
4 | Smokestick | A 10-ft. cube of smoke as fog cloud for a minute, 20 gp. The poor ninja\'s smoke bomb. |
3 | Tanglefoot bag | Ranged touch: the target is entangled (–2 attack, –4 Dex) and may be glued in place (DC 15 Reflex). 50 gp. |
3 | Thunderstone | A loud noise that can deafen. 30 gp. |
2 | Alchemist\'s fire | 1d6 fire, splash. 20 gp. | db=Alchemist's fire (Alchemical Weapons)
''', title='Alchemical tools')
    c.h('Wands and scrolls through Use Magic Device')
    c.p('A ninja casts no spells, but Use Magic Device is a class skill and Charisma is your second score: a wand works on a DC 20 check. These are '
        'the spells worth carrying as a wand (cheap, many uses) or a scroll (one use, higher level).', 'small')
    c.rated('spell', '''
5 | Cure Light Wounds | The party\'s cheap healing between fights. As a wand. |
4 | See Invisibility | Invisible foes deny you sneak attack. Before you have the see the unseen trick. |
4 | Glitterdust | Outlines invisible creatures and blinds on a failed Will save: a blinded foe loses its Dex bonus. |
4 | Shield | +4 shield AC with no shield. Light armor needs it. |
3 | Grease | Control, or slip out of a grapple. |
3 | Haste | A scroll for the big fight: one more attack, stacking with the ki attack. |
3 | Fly | A scroll to reach a flying foe. |
3 | Displacement | A scroll: 50% miss chance against you for rounds. |
3 | Dimension Door | A scroll for an escape or a flank across the room. |
3 | Restoration, Lesser | Cures the ability damage poisons and monsters leave. As a wand. |
2 | Expeditious Retreat | +30 ft. speed for minutes. Ki gives +20 ft. for a round. |
2 | Darkvision | Before the darkvision trick, for a race without it. |
2 | Knock | Opens the lock you can\'t pick. |
2 | Spider Climb | Before wall climber. |
''', title='Spells to carry')
    c.rated('item', '''
4 | Large scorpion venom | Injury, Fort DC 17, 1d2 Str a round for 6 rounds, 1 save. 200 gp. A good mid-level dose. |
4 | Wyvern poison | Injury, Fort DC 17, 1d4 Con a round for 6 rounds, 2 saves. 3,000 gp. |
4 | Deathblade | Injury, Fort DC 20, 1d3 Con a round for 6 rounds, 2 saves. 1,800 gp. |
3 | Giant wasp poison | Injury, Fort DC 18, 1d2 Dex a round for 6 rounds, 1 save. 210 gp. Lowers the foe\'s Reflex and AC. |
3 | Black adder venom | Injury, Fort DC 11, 1d2 Con a round for 6 rounds, 1 save. 120 gp. The 1st-level dose. |
3 | Medium spider venom | Injury, Fort DC 14, 1d2 Str a round for 4 rounds, 1 save. 150 gp. |
3 | Insanity mist | Inhaled, Fort DC 15, 1d3 Wis a round for 6 rounds, 1 save. 1,500 gp. For a poison bomb. |
3 | Ungol dust | Inhaled, Fort DC 15, 1 Cha drain a round for 4 rounds, 1 save. 1,000 gp. For a poison bomb. |
2 | Purple worm poison | Injury, Fort DC 24, 1d3 Str a round for 6 rounds, 2 saves. 700 gp. The high DC is the point. |
''', title='Poisons')
    c.p('Poison numbers are from the poison entries in the reference files. Applying a dose to a weapon is a standard action ([[Swift Poisoner]] '
        'makes it swift); poison use means you never poison yourself doing it. [[Ki Venom]] makes a free dose every day.', 'small')
