"""Fighter tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features are from Reference files/classes/prestige.md and the class tables in builder-ref.
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the fighter class, and what it costs', key='multiclass')
    c.bottom('A fighter loses less by multiclassing than any other class: full BAB and good Fort come with most martial classes. What you lose '
             'is fighter level, and with it weapon training, armor training and the fighter-only feats ([[Weapon Specialization]] at 4th, '
             '[[Greater Weapon Focus]] at 8th, [[Advanced Weapon Training]]). Get to fighter 4 or 5 before you leave. The best exits are the '
             '[[Stalwart Defender]] for a tank and the [[Eldritch Knight]] for a fighter/wizard, whose levels count as fighter levels for feats.')
    c.rated('multiclass', '''
3 | Barbarian (Unchained) 1 to 2 | Rage (bonus to attack, damage and Will, and temporary hit points) and fast movement; a rage power at 2nd. Lawful characters can't take it. | ref=no
3 | Paladin 2 | Divine grace adds Cha to every save at 2nd: fixes the fighter's weak Will and Reflex. Lawful good only, and you need Cha. | ref=no
3 | Ranger 1 to 3 | Favored enemy, track and a combat style feat (2nd); 6 + Int skills. A ranger's style feats ignore prerequisites. | ref=no
2 | Swashbuckler 1 | Weapon Finesse with light or one-handed piercing weapons, and panache deeds. For a rapier or Dex fighter. | ref=no
2 | Brawler 1 to 2 | Martial flexibility (borrow a combat feat for a minute), Improved Unarmed Strike, and a bonus combat feat at 2nd. | ref=no
2 | Wizard 1 to 5 | Arcane spells, and the way into the Eldritch Knight (3rd-level arcane spells: wizard 5). | ref=no
1 | Rogue (Unchained) 1 to 2 | Sneak attack, 8 + Int skills and finesse training. A big loss of fighter level for a few dice. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance (4 + Con rounds a day, +2 a level) with AC bonuses and defensive powers, uncanny dodge, DR 1/— at 5th rising to 5/— at 10th, and last word (an attack when a hit would drop you). Needs BAB +7, [[Dodge]], [[Endurance]], [[Toughness]] and proficiency with light and medium armor: entry at fighter 7. |
4 | Eldritch Knight | d10, full BAB, good Fort, +1 level of arcane casting at 9 of its 10 levels, bonus combat feats at 1st, 5th and 9th. Diverse training: its levels count as fighter levels for feat prerequisites, so Weapon Specialization and Greater Weapon Focus stay on track. Spell critical at 10th. Needs martial weapon proficiency and 3rd-level arcane spells (fighter 1 / wizard 5). |
3 | Duelist | d10, full BAB, good Reflex, 4 + Int skills. Canny defense (Int to AC per duelist level in light or no armor, no shield), precise strike (duelist level to damage with a light or one-handed piercing weapon), parry and riposte. Needs BAB +6, Acrobatics and Perform 2 ranks, [[Dodge]], [[Mobility]] and [[Weapon Finesse]]. For a rapier lore warden. |
3 | Student of War | d10, full BAB, good Will, 6 + Int skills. Know your enemy (a Knowledge check for an insight bonus as a move action), bonus combat feats at 2nd, 5th and 8th, and an extra class skill at odd levels. Needs BAB +5, [[Combat Expertise]], [[Dodge]], [[Skill Focus]] (a Knowledge skill), two Knowledge skills at 4 ranks, and five foes identified before you defeat them. An Int fighter's prestige class. |
3 | Hidden Dueling School Swordlord | d10, full BAB, good Reflex. Dex to damage with the Hidden Dueling School dueling sword (deft strike), a dodge bonus on full attacks, and adaptive tactics. Needs [[Dazzling Display]], Exotic Weapon Proficiency (Hidden Dueling School dueling sword), [[Weapon Finesse]], [[Weapon Focus]] (Hidden Dueling School dueling sword), Acrobatics 3, Intimidate 5, Knowledge (nobility) 3 and Sense Motive 3 ranks. Its parry stacks with the [[Hidden Dueling School Defender]] archetype. | ask={ask["ap"]}
3 | Hidden Order Knight | d10, full BAB, good Fort. Smite chaos, Hidden Order Knight armor training, and order disciplines. Needs a lawful alignment, heavy armor proficiency, BAB +5, Intimidate 5 and Knowledge (planes) 2 ranks, and a devil slain with more Hit Dice than your level, witnessed by a Hidden Order Knight. | ask={ask["ap"]}
3 | Hidden Golden Legionnaire | d10, full BAB, good Fort. Authoritative command, defy danger and legion (teamwork) feats for a party protector. Needs a good alignment, heavy armor proficiency, BAB +5, Diplomacy and Intimidate 5 ranks, and an invitation from a senior Hidden Eagle Order knight. | ask={ask["ap"]}
2 | Horizon Walker | d10, full BAB, good Fort, 6 + Int skills. Favored terrains and terrain mastery. Needs [[Endurance]] and Knowledge (geography) 6 ranks. A wilderness fighter. |
2 | Pit Fighter | d10, full BAB, good Fort. Arena weapon expertise and showmanship. Needs a nonlawful alignment, [[Dazzling Display]], Intimidate 5 ranks, Perform (act, comedy or dance) 3 ranks, and orc ferocity or rage: a half-orc can enter it. |
2 | Hidden Lantern Bearer | d10, full BAB, good Fort and Reflex. Favored enemy and lantern arcana. Needs a good alignment, BAB +5, Knowledge (dungeoneering) 5, Knowledge (nature) 2 and Survival 5 ranks, and longbow proficiency. |
2 | Knight of Hidden Watch | d10, full BAB, good Fort. Teamwork feats and aegis feats against undead. Needs to worship Hidden Valor Goddess, heavy armor and shield proficiency, Knowledge (religion) 5 ranks and longsword proficiency. | ask={ask["ap"]}
1 | Arcane Archer | d10, full BAB, +1 level of casting at 7 of its 10 levels, enhanced and imbued arrows. Needs BAB +6, [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (a bow) and 1st-level arcane spells. Better for a ranger or magus than a fighter. |
1 | Mammoth Rider | d12, full BAB. A Huge mount with big Str and Con bonuses. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks and a companion or mount of 6 Hit Dice: a fighter needs a class with a mount (the [[Roughrider]] doesn't qualify on its own). |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t count as fighter levels for weapon training, armor training or fighter-only feats, unless the class says so (the '
        'Eldritch Knight counts for feats). Each prestige class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('Your weapon comes first: a +1 weapon by 4th to 5th, then a [[Belt of Giant Strength]] (or [[Belt of Incredible Dexterity]] for an '
             'archer), a [[Cloak of Resistance]] and a [[Ring of Protection]]. A fighter has no spells, so buy what you can\'t do: flight '
             '([[Winged Boots]]), [[Boots of Speed]], [[Ring of Freedom of Movement]], and a ranged backup weapon with the [[Adaptive]] ability.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Your main weapon (greatsword, glaive, earth breaker or composite longbow), a backup ranged or reach weapon, the best armor '
                   'you can carry (breastplate, banded mail or half-plate), potions of cure light wounds.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, a [[Mithral]] breastplate or [[Mithral]] chain shirt for a Dex fighter, '
                   '[[Efficient Quiver]] for an archer.'],
        ['7 to 9', '[[Belt of Giant Strength]] +2, [[Ring of Protection]] +1, [[Amulet of Natural Armor]] +1, +2 weapon or +1 with a special '
                   'ability ([[Bane]], [[Keen]]), a cold iron and a silver backup weapon for DR.'],
        ['10 to 12', '[[Winged Boots]] or another way to fly, [[Boots of Speed]], +3 weapon, light [[Fortification]] on armor, a '
                     '[[Headband of Inspired Wisdom]] +2 for Will.'],
        ['13 and up', '[[Ring of Freedom of Movement]], [[Belt of Physical Might]] or [[Belt of Physical Perfection]], +5 total weapon ([[Holy]], '
                      '[[Speed]]), +3 to +5 cloak and ring.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', '''
5 | Belt of Giant Strength | +2 to +6 Str: attack, damage and carrying capacity. |
5 | Cloak of Resistance | +1 to +5 on all saves. Your Will save needs it more than anyone's. |
4 | Adaptive | A composite bow that always matches your Str for full damage. Every archer's bow, and a melee fighter's backup. |
4 | Boots of Speed | Haste for up to 10 rounds a day: an extra attack in every full attack. |
4 | Winged Boots | Fly on command. A fighter who can't reach a flying foe is useless that fight. |
4 | Ring of Freedom of Movement | Immune to grapple, paralysis and slowing magic. |
4 | Mithral | Lighter armor (heavy counts as medium, medium as light for movement) with less armor check penalty and a higher max Dex. |
4 | Fortification | A chance to negate critical hits and sneak attacks on you. |
3 | Ring of Protection | +1 to +5 deflection AC, also against touch attacks. |
3 | Amulet of Natural Armor | +1 to +5 natural armor. |
3 | Efficient Quiver | Holds 60 arrows, 18 javelins and 6 bows, drawn as from a normal quiver. Carry special arrows for every kind of DR. |
3 | Bane | +2 attack and +2d6 damage against one creature type. Cheap for a +1 bonus. |
3 | Keen | Double the threat range of slashing or piercing weapons. Doesn't stack with Improved Critical. |
3 | Training | The weapon grants one combat feat while you hold it. Fills a feat gap at low level. |
3 | Quick Runner's Shirt | Once a day, a swift action for an extra move action. Close the distance and still full attack next round. |
3 | Headband of Inspired Wisdom | +2 to +6 Wis: Will saves. |
2 | Bracers of Falcon's Aim | Once a day, aspect of the falcon for 1 minute. For an archer. |
2 | Defiant | Against one creature type, +2 enhancement bonus to AC and DR 2/—. |
2 | Cold Iron | Weapons that overcome DR/cold iron (fey and demons). Carry one. |
2 | Adamantine | Weapons that bypass hardness under 20 and DR/adamantine; adamantine armor gives DR. |
''')
