"""Legendary Samurai tome: multiclassing and prestige classes, gear and magic items.

Prestige requirements were read from each class's text in the reference files; item prices and effects from the item texts.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the class, and what it costs', key='multiclass')
    c.bottom('Stay in the class. Technique DCs, new techniques, challenge damage, kiai arts and the free Vital Strike feats all follow your '
             'legendary samurai level, and 10th (iaijutsu mastery), 14th (swift spirit charge) and 17th (Death Slash) are big steps.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | One or two bonus combat feats. Costs a step on every class ability. | ref=no
3 | Paladin 2 | Charisma to all saves at 2nd, on a class that already wants Charisma. Fixes your Reflex save. Lawful good only. | ref=no
2 | Barbarian 1 | Rage and fast movement. The [[Oni Warrior]] gets rage at full level without leaving the class. | ref=no
2 | Swashbuckler 1 | Finesse and panache with Charisma, but its deeds want a piercing weapon. Slashing Grace makes the chosen blade count. | ref=no
1 | Samurai or cavalier | Their challenge and this class\'s challenge are separate features with separate levels. Don\'t mix them. | ref=no
''', title='Short dips')
    c.rated('prestige', '''
3 | Stalwart Defender | d12, full BAB. A defensive stance for a [[Yojimbo]]. Needs BAB +7, [[Dodge]], [[Endurance]] and [[Toughness]]. You stand still, which wastes a mobile striker. |
2 | Duelist | Needs Weapon Finesse, Dodge and Mobility. For an unarmored finesse build with [[Slashing Grace]], but techniques stop growing. |
2 | Battle Herald | Needs BAB +4, a challenge, inspire courage and social skills, so a bard or skald level too. A second leader\'s kit that slows the first. |
''', title='Prestige classes')
    c.p('No prestige class in the reference files advances iaijutsu, spirit or kiai arts.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A good one-handed slashing blade, the heaviest armor you can move in, then [[Belt of Giant Strength]], [[Headband of Alluring '
             'Charisma]] and [[Cloak of Resistance]]. The enchanted scabbards suit nobody better than you.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', '[[Katana]] (50 gp) or [[Falcata]] (18 gp), [[Lamellar (steel)]] (150 gp), then [[O-yoroi]] (1,700 gp) or full plate '
                   '(1,500 gp).'],
        ['4 to 6', '+1 blade, [[Scabbard of Vigor]] (1,800 gp), [[Cloak of Resistance]] +1, [[Belt of Giant Strength]] +2.'],
        ['7 to 9', '[[Headband of Alluring Charisma]] +2, [[Champion\'s Banner]] (8,000 gp), [[Ring of Protection]] +1, +2 blade.'],
        ['10 to 12', '+3 blade, belt +4, [[Amulet of Natural Armor]], [[Circlet of Persuasion]] for a leader.'],
        ['13 and up', '[[Belt of Physical Might]], headband +4 to +6, [[Scabbard of the Efreet]] (41,000 gp), [[Fortification]] on armor.'],
    ], [0.15, 0.85], small=False)
    c.h('Which blade?')
    c.p('The strike treats a one-handed slashing weapon as if in two hands, and you are proficient with every one of them. Vital Strike rolls the '
        'weapon\'s dice again, so big dice gain value from 6th. Light blades such as the wakizashi don\'t qualify.', 'small')
    c.rated('item', f'''
5 | Katana | 1d8, 18 to 20 ×2. The most critical hits: 15 to 20 with [[Improved Critical]]. 50 gp. |
5 | Falcata | 1d8, 19 to 20 ×3. The biggest critical hits. 18 gp. |
4 | Bastard sword | 1d10, 19 to 20 ×2. A little more from Vital Strike. |
4 | Split-blade sword | 2d6 ×2: the most Vital Strike damage of any one-handed slashing blade, but –2 on attacks if your Dex is under 15. 200 gp. |
3 | Rhoka sword | 1d8, 18 to 20 ×2. A katana by another name. |
3 | Dwarven waraxe | 1d10 ×3. |
4 | Nodachi | 1d10, 18 to 20 ×2, two-handed. Skirmisher\'s Strike only. | for=Skirmisher
3 | Naginata | 1d8 ×4 with reach, two-handed. Skirmisher\'s Strike, or Samurai\'s Finesse. | for=Skirmisher
4 | Earth breaker | 2d6 ×3, two-handed bludgeoning. | for=Oni Warrior
4 | Tetsubo | 1d10 ×4, two-handed bludgeoning. Critical Smash can make it 19 to 20 ×2. | for=Oni Warrior
4 | Composite longbow | For the bow strike, with a Strength rating to match yours. | for=Yumi Sniper
3 | Sword cane pistol | The [[Gunblade Duelist]] starts with one, a 775 gp value. | for=Gunblade Duelist; ask={ask["cane"]}
''', title='Weapons', extra='for')
    c.rated('item', f'''
5 | Belt of Giant Strength | +2 to +6 Str, times one and a half on your strike. 4,000 to 36,000 gp. |
5 | Headband of Alluring Charisma | +2 to +6 Cha: DCs, spirit cap and durations. 4,000 to 36,000 gp. |
5 | Cloak of Resistance | +1 to +5 on all saves. Reflex needs it. |
4 | Scabbard of Vigor | Once a day, draw the blade with +4 for a round, down to +1 for ten rounds. You draw it every round anyway. 1,800 gp. |
4 | Champion\'s Banner | Any character with challenge counts as four levels higher for it: +4 damage. You must carry it on a pole or staff, so plan a hand for it. 8,000 gp. |
4 | Belt of Physical Might | Str and Con, or Str and Dex, together. 10,000 to 90,000 gp. |
4 | Scabbard of Keen Edges | Keen edge three times a day. Skip it if you take [[Improved Critical]], since they don\'t stack. 16,000 gp. |
4 | Scabbard of the Efreet | Any blade drawn from it is flaming for 5 rounds, and three times a day flaming burst. 41,000 gp. |
2 | Tunic of Deadly Might | Twice a day a critical hit on your challenge target is also thundering. Its text names the samurai. 6,000 gp. | ask={ask["cavalier"]}
3 | Circlet of Persuasion | +3 on Charisma-based checks, Intimidate included. Head slot, so it goes with a headband. 4,500 gp. |
3 | Scabbard of Stanching | Stops your bleeding. 5,000 gp. |
3 | Gloves of Dueling | +2 to weapon training\'s bonus. Only with [[Alternate feature: Weapon Training]]. 15,000 gp. | for=Weapon Training
3 | Ring of Protection | +1 to +5 deflection AC. |
3 | Amulet of Natural Armor | +1 to +5 natural armor. |
4 | Amulet of Mighty Fists | Enhancement for fists. | for=Master Striker
4 | Bracers of Armor | Armor bonus with no armor, so Cha to AC keeps working. | for=AC Bonus
2 | Headband of Deathless Devotion | Its resolve bonus names the samurai and counts daily uses you don\'t have. The Charisma headband is better. 6,400 gp. | ask={ask["cavalier"]}
''', title='Magic items', extra='for')
    c.rated('item', f'''
4 | O-yoroi | Heavy, +8 armor, max Dex +2. 1,700 gp. |
4 | Full plate | Heavy, +9 armor, max Dex +1. 1,500 gp. |
3 | Tatami-do | Heavy, +7 armor, max Dex +3. 1,000 gp. |
3 | Celestial Armor | Light enough for a finesse build with heavy-armor protection. 22,400 gp. |
4 | Fortification | Armor that may turn critical hits into normal ones. |
4 | Impact | A +2 weapon property: damage dice one size larger, which Vital Strike rolls again and again. |
4 | Cruel | A +1 property: hits on a shaken foe also sicken it. Made for [[Nightmare Slash]]. |
3 | Keen | A +1 property that doubles the threat range. Doesn\'t stack with Improved Critical. |
3 | Furious | A +1 property that is +2 better while you rage. | for=Oni Warrior
2 | Valiant | A +1 property against your challenge target. Its text names the cavalier. | ask={ask["cavalier"]}
''', title='Armor and special abilities', extra='for')
