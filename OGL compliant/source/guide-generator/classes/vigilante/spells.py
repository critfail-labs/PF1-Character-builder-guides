"""Vigilante tome: spells for the casting archetypes (warlock, cabalist, zealot, magical child, avenging beast).

Spell levels were checked against the spell records in builder-ref for each list (wizard, witch, inquisitor, summoner (unchained), hunter).
All five archetypes cast on the 6-level schedule of their model class (magus, inquisitor, unchained summoner, hunter): 1st-level spells at
1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th and 6th at 16th (class tables in builder-ref). Lvl on each row is the vigilante level
at which the spell can first be cast. Notes are written from the spell texts.
"""


def spells(g, ask):
    c = g.chapter('Spells for the Casting Archetypes', 'Warlock, cabalist, zealot, magical child and avenging beast', key='spells')
    c.bottom('Warlock: [[Shield]], [[Mirror Image]], [[Haste]], [[Greater Invisibility]] and [[Overland Flight]], buffs first, mystic bolts '
             'for damage. Cabalist: [[Ill Omen]], [[Blindness/Deafness]], [[Bestow Curse]] and [[Baleful Polymorph]] on bleeding foes. '
             'Zealot: [[Divine Favor]], [[Heroism]], [[Divine Power]] and [[Righteous Might]]. Magical child: [[Grease]], [[Glitterdust]], '
             '[[Slow]] and [[Black Tentacles]].')
    c.table(['Archetype', 'Casts as', 'List', 'Ability', 'Type'], [
        ['[[Warlock]]', 'Magus', 'Sorcerer/wizard, 0 to 6th', 'Int', 'Prepared, spellbook'],
        ['[[Cabalist]]', 'Magus', 'Witch, 0 to 6th', 'Int', 'Prepared, spellbook'],
        ['[[Zealot]]', 'Inquisitor', 'Inquisitor, 0 to 6th', 'Wis', 'Spontaneous'],
        ['[[Magical Child]]', 'Summoner (Unchained)', 'Summoner (no eidolon spells)', 'Cha', 'Spontaneous'],
        ['[[Avenging Beast]]', 'Hunter', 'Hunter + a witch patron\'s spells to 6th', 'Wis', 'Spontaneous'],
    ], [0.2, 0.2, 0.3, 0.1, 0.2], small=True)
    c.p(f'Spell levels by vigilante level for every one of them: 1st at 1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th, 6th at 16th. '
        f'The usual reading is caster level = vigilante level (Ask Your GM #{ask["spells"]}). A warlock or cabalist casts in light armor '
        'without arcane spell failure; a magical child too. Each spell is rated once; the note names the other lists that have it.', 'small')

    c.h('Warlock (sorcerer/wizard list)')
    c.rated('spell', '''
5 | Shield | +4 shield AC and immunity to magic missile, a minute a level. Wiz 1. | lvl=1
5 | Haste | An extra attack (an extra mystic bolt) for the whole party. Wiz 3, summoner 3. | lvl=7
5 | Greater Invisibility | Invisible while attacking: every foe is unaware of you for startling appearance. Wiz 4, summoner 4. | lvl=10
4 | Mirror Image | 1d4 + 1 per 3 levels images. The gish\'s best defense. Wiz 2. | lvl=4
4 | Grease | A cheap control spell and escape tool. Wiz 1, summoner 1. | lvl=1
4 | Invisibility | Get unseen before the fight; scout. Wiz 2, inquisitor 2, summoner 2. | lvl=4
4 | Displacement | 50% miss chance for a round a level. Wiz 3. | lvl=7
4 | Fly | Flight for a minute a level. Wiz 3, witch 3. | lvl=7
4 | Dimension Door | Escape or reposition 400+ ft. Wiz 4, witch 4, summoner 4. | lvl=10
4 | Overland Flight | Fly for hours. Wiz 5, summoner 5. | lvl=13
4 | Teleport | Travel. Wiz 5, summoner 5. | lvl=13
3 | Enlarge Person | Reach and Str for melee mystic bolts and weapons. Wiz 1, summoner 1. | lvl=1
3 | True Strike | +20 on one attack: a mystic bolt you can\'t miss. Wiz 1. | lvl=1
3 | Vanish | 1 round a level of invisibility for a surprise attack. Wiz 1. | lvl=1
3 | Disguise Self | A third face on demand. Wiz 1. | lvl=1
3 | Glitterdust | Blinds and reveals invisible foes. Wiz 2, witch 2, summoner 2. | lvl=4
3 | Blur | 20% miss chance for a minute a level. Wiz 2, summoner 2. | lvl=4
3 | Heroism | +2 attack, saves and skills for 10 minutes a level. Wiz 3, inquisitor 3, summoner 3. | lvl=7
3 | Black Tentacles | Area grapple control. Wiz 4, witch 4, summoner 4. | lvl=10
3 | Stoneskin | DR 10/adamantine (250 gp of diamond dust). Wiz 4, summoner 4, hunter 5. | lvl=10
3 | Disintegrate | Big single-target damage at 16th. Wiz 6. | lvl=16
3 | Transformation | +4 Str, Dex and Con, +4 natural armor, BAB equal to your level and martial weapon proficiency, but no spellcasting. Wiz 6. | lvl=16
''')
    c.h('Cabalist (witch list)')
    c.rated('spell', '''
4 | Ill Omen | The target rolls twice and takes the worse on its next d20 roll (one more roll per 5 caster levels). No save. Witch 1. | lvl=1
4 | Blindness/Deafness | A permanent blinding on a failed Fort save. Bleeding foes take –2 from bloodbound spell (necromancy). Witch 2. | lvl=4
4 | Bestow Curse | Permanent –6 or worse on a failed save; necromancy for bloodbound spell. Witch 3. | lvl=7
4 | Baleful Polymorph | Turns a foe into a small animal on a failed save. Witch 5, wizard 5, summoner 5. | lvl=13
4 | Slay Living | Death on a touch (Fort for damage). Necromancy. Witch 6. | lvl=16
3 | Sleep | Early control. Witch 1. | lvl=1
3 | Mage Armor | +4 armor AC for hours. Witch 1, wizard 1, summoner 1. | lvl=1
3 | Hold Person | Paralysis on a failed Will save: coup de grace. Witch 2, inquisitor 2. | lvl=4
3 | Web | Area control. Witch 2, wizard 2. | lvl=4
3 | Blood Armor | Your armor gains +1 enhancement (to +5) each time you take 5 or more piercing or slashing damage; bond of blood gives it once a day. Witch 2. | lvl=4
3 | Vampiric Touch | Damage and temporary hit points for a melee gish. Necromancy. Witch 3. | lvl=7
3 | Enervation | Negative levels without a save. Necromancy. Witch 4. | lvl=10
3 | Feast on Fear | The necromantic focus addition at 5th. Witch 5. | lvl=13
3 | Hold Monster | Paralysis for any creature. Witch 5. | lvl=13
2 | Cure Light Wounds | Out-of-combat healing from a spell slot. Witch 1, inquisitor 1, hunter 1. | lvl=1
2 | Cause Fear | Necromancy that pairs with frightened foes. Witch 1. | lvl=1
2 | Poison | A Con-damage touch; necromancy. Witch 4. | lvl=10
''')
    c.h('Zealot (inquisitor list)')
    c.rated('spell', '''
5 | Divine Favor | +1 luck on attack and weapon damage per 3 levels (max +3) for a minute. Inquisitor 1. | lvl=1
5 | Divine Power | +1 luck per 3 levels on attack, weapon damage and Str checks, a temporary hit point a level and an extra attack in a full attack. Inquisitor 4. | lvl=10
5 | Righteous Might | Large size, +4 Str and Con, +2 natural armor and DR 5 (10 at 15th). Inquisitor 5. | lvl=13
4 | Shield of Faith | Deflection AC. Inquisitor 1. | lvl=1
4 | Protection from Evil | +2 AC and saves against evil, and immunity to mental control. Inquisitor 1. | lvl=1
4 | Freedom of Movement | Immune to grapples and paralysis. Inquisitor 4, hunter 4. | lvl=10
4 | Greater Magic Weapon | +1 per 4 levels on your weapon for hours. Inquisitor 3. | lvl=7
3 | Bless | +1 attack for the party. Inquisitor 1. | lvl=1
3 | Magic Weapon | +1 on your weapon early. Inquisitor 1. | lvl=1
3 | Weapon of Awe | +2 sacred damage and a shaken crit. Inquisitor 2. | lvl=4
3 | Silence | Shut down an enemy caster. Inquisitor 2. | lvl=4
3 | Cure Moderate Wounds | Healing. Inquisitor 2, hunter 3. | lvl=4
3 | Prayer | +1 for allies, –1 for foes. Inquisitor 3. | lvl=7
3 | Litany of Righteousness | An evil foe takes double damage from attacks by creatures with a good aura. Inquisitor 3. | lvl=7
3 | Burst of Speed | Speed and move without provoking. Inquisitor 3. | lvl=7
3 | True Seeing | See through illusions and invisibility. Inquisitor 5. | lvl=13
3 | Banishment | Send outsiders home. Inquisitor 5. | lvl=13
3 | Blade Barrier | Area damage wall. Inquisitor 6. | lvl=16
2 | Flame Strike | A damage spell for a weapon user. Inquisitor 5. | lvl=13
''')
    c.h('Magical child (unchained summoner list)')
    c.rated('spell', '''
4 | Slow | The best 3rd-level control spell. Summoner 3. | lvl=7
4 | Summon Monster I | Summons on a short casting time are the summoner list\'s strength; higher versions come with each spell level. Summoner 1, witch 1. | lvl=1; db=Summon Monster 1 (Summon Monster I)
3 | Dimensional Anchor | Stop a teleporting foe. Summoner 4. | lvl=10
3 | Plane Shift | Travel or banish. Summoner 6. | lvl=16
3 | Greater Heroism | +4 attack, saves and skills, immune to fear. Summoner 6. | lvl=16
''')
    c.h('Avenging beast (hunter list)')
    c.rated('spell', '''
4 | Lead Blades | Melee weapons hit one size bigger. Hunter 1. | lvl=1
4 | Bull's Strength | +4 Str. Hunter 2. | lvl=4
4 | Barkskin | Natural armor that works in wild shape. Hunter 2. | lvl=4
3 | Longstrider | +10 ft. speed. Hunter 1. | lvl=1
3 | Gravity Bow | Bows hit one size bigger. Hunter 1. | lvl=1
3 | Entangle | Area control. Hunter 1. | lvl=1
3 | Greater Magic Fang | Natural attacks +1 per 4 levels, for wild shape. Hunter 3. | lvl=7
3 | Aspect of the Wolf | Trip and speed. Hunter 4. | lvl=10
''')
    c.p('The patron spells an avenging beast adds come from the witch patron list in the reference files; pick a patron whose spells fill the '
        'hunter list\'s gaps (control and curses).', 'small')
