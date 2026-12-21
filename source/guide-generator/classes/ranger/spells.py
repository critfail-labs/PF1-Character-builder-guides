"""Ranger tome: spells 1st to 4th. Rated spells first at each level, then every other spell on the ranger list by name (added by the generator).

Each note was written from the spell's text in builder-ref (bq.py get NAME --type spell --text). Spell levels are the ranger levels.
"""


def spells(g, ask):
    c = g.chapter('Spells, 1st to 4th Level', 'The ranger list: buffs for you and your companion first', key='spells')
    c.bottom('Your spells are buffs. An archer casts [[Gravity Bow]] at 4th and [[Instant Enemy]] at 10th; a melee ranger [[Lead Blades]]. '
             'With a companion, [[Barkskin]], [[Greater Magic Fang|greater magic fang]] and [[Strong Jaw]]. Always carry [[Cure Light Wounds]] '
             'from 7th and [[Freedom of Movement]] from 13th.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the ranger list at that level appears by '
        'name with a link to its rules. You cast 1st-level spells from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th, at caster level = ranger '
        'level –3. Tags: **arch** archery, **melee** melee, **buff** buff, **comp** companion, **ctrl** control, **heal** healing, **util** '
        'utility, **dmg** damage. *Self* means only you.', 'small')
    c.spells(1, '''
5 | Gravity Bow | Arrows from your bow deal damage as one size larger (1d8 becomes 2d6) for a minute a level (self). The archer\'s spell. **arch** |
4 | Lead Blades | The melee version: your melee weapons deal damage as one size larger for a minute a level (self). **melee** |
4 | Longstrider | +10 ft. speed for an hour a level (self). **buff** |
4 | Hunter\'s Howl | Foes who fail a Will save count as your favored enemy (+2 attack, damage and skills) for a round a level. **buff** |
4 | Abundant Ammunition | Nonmagical ammunition in a quiver or pouch refills every round for a minute a level. Free masterwork arrows (not special materials or alchemical ones). **arch** |
4 | Entangle | 40-ft. radius at long range: entangled foes, lasting minutes. Control from a martial. **ctrl** |
3 | Aspect of the Falcon | +3 Perception, +1 ranged attack and 19–20/x3 on bows and crossbows for a minute a level (self). **arch** |
3 | Anticipate Peril | An insight bonus on the next initiative check equal to caster level (max +5). **buff** |
3 | Resist Energy | Resistance 10 to one energy, rising with level. **buff** |
3 | Magic Fang | +1 on one natural attack. The early companion buff. **comp** |
3 | Feather Step | Ignore difficult terrain, including your own entangle, for 10 minutes a level. **buff** |
3 | Alarm | An alarm around the camp for hours. **util** |
3 | Cheetah\'s Sprint | Charge or run up to 10 times your speed this turn. **buff** |
3 | Know the Enemy | +10 insight on one Knowledge check about a type of creature you met in the last day. **util** |
3 | Linebreaker | +20 ft. speed when charging and +2 to bull rush and overrun. **melee** |
3 | Keen Senses | +2 Perception and low-light vision. **util** |
3 | Delay Poison | Immune to poison for an hour a level. **heal** |
3 | Speak with Animals | Animals become witnesses and scouts. **util** |
2 | Longshot | +10 ft. range increment for a minute a level. **arch** |
2 | Endure Elements | Ignore heat and cold for a day. **util** |
2 | Pass without Trace | No tracks for an hour a level. **util** |
2 | Tracking Mark | Track one target at DC –5 and spot it through Stealth or Disguise. **util** |
2 | Hobble | Half speed for a round a level (no effect on perfect fliers or incorporeal foes). **ctrl** |
''')
    c.spells(2, '''
5 | Barkskin | +2 enhancement to natural armor, rising to +5; 10 minutes a level. Cast it on yourself and the companion. **comp** |
4 | Cure Light Wounds | Healing from 7th, and wands of it work for you. **heal** |
4 | Cat\'s Grace | +4 Dex for a minute a level: attack and AC for an archer. **buff** |
4 | Bear\'s Endurance | +4 Con for a minute a level. **buff** |
4 | Protection from Energy | Immunity to one energy until it absorbs 12 points per caster level. **buff** |
4 | Hunter\'s Eye | See one target when it is invisible or ethereal, +20 Perception against it. **buff** |
3 | Owl\'s Wisdom | +4 Wis: higher DCs and Perception. **buff** |
3 | Lockjaw | One natural attack gains grab for a round a level. Most companions become grapplers. **comp** |
3 | Sickening Entanglement | Entangle that also sickens creatures in it (Fortitude negates). **ctrl** |
3 | Spike Growth | Damaging, slowing undergrowth for an hour a level. **ctrl** |
3 | Aspect of the Bear | +2 natural armor, +2 CMB, and bull rush, grapple and overrun without provoking (self). **melee** |
3 | Enemy Insight | Allies with Int 3+ get half your favored enemy bonus against one type for a minute a level. **buff** |
3 | Locate Weakness | Roll weapon damage dice twice on critical hits and take the higher. **buff** |
3 | Effortless Armor | Armor no longer reduces your speed, and less armor check penalty. **buff** |
3 | Ironskin | +4 natural armor (rising), self. **buff** |
3 | Wind Wall | Blocks arrows and small fliers. **util** |
3 | Arrow Eruption | Copies of the arrow that killed a foe last round, fired at one target per caster level near the body. **arch** |
3 | Ricochet Shot | A projectile that hits can ricochet to a second target. **arch** |
2 | Animal Aspect | One animal trait (speed, climb, natural attack and others) for a minute a level. **buff** |
2 | Bloodhound | Scent and tracking by smell for an hour a level. **util** |
2 | Snare | A magic snare that holds the creature that triggers it. **ctrl** |
2 | Perceive Cues | +5 Perception and Sense Motive for 10 minutes a level. **util** |
2 | Versatile Weapon | Your weapon bypasses one kind of DR (cold iron, silver and others). **buff** |
2 | Companion Life Link | Sense your companion\'s wounds and call it back. **comp** |
''')
    c.spells(3, '''
5 | Instant Enemy | One target counts as one of your favored enemy types for a minute a level. Stack your favored enemy picks and use them on anything. **buff** |
4 | Magic Fang, Greater | +1 per four caster levels to one natural attack, or +1 to all, for an hour a level. **comp** |
4 | Strong Jaw | A creature\'s natural attacks deal damage as two sizes larger for a minute a level. **comp** |
4 | Cure Moderate Wounds | More healing. **heal** |
3 | Neutralize Poison | Ends poisons. **heal** |
3 | Remove Disease | Ends diseases. **heal** |
3 | Darkvision | 60 ft. darkvision for an hour a level. **util** |
3 | Burst of Speed | +20 ft. speed this turn, no attacks of opportunity for moving, move through larger creatures. **buff** |
3 | Aspect of the Stag | +20 ft. speed, +2 dodge AC against attacks of opportunity, and more (self). **buff** |
3 | Battle Trance | Ferocity, temporary hit points and +4 against mind-affecting effects; you can\'t retreat. **buff** |
3 | Bloody Claws | Your companion\'s natural attacks add bleed (1/2 caster level). **comp** |
3 | Second Wind | Swift or immediate action at under 1/4 hp: heal 2d8 + caster level. **heal** |
3 | Thorny Entanglement | Entangle with thorns that attack anyone who moves near it. **ctrl** |
3 | Water Walk | Walk on water and lava for 10 minutes a level. **util** |
3 | Life Bubble | Breathe anywhere and ignore gases for hours. **util** |
3 | Greater Animal Aspect | Two animal aspects, or a stronger one. **buff** | db=Animal Aspect, Greater
3 | Longstrider, Greater | +20 ft. speed and +10 ft. to other speeds for an hour a level. **buff** |
2 | Bloody Arrows | Your ranged hits add cumulative bleed. **arch** |
2 | Companion Mind Link | Speak to your companion and push it as a swift action. **comp** |
2 | Venomous Bolt | An arrow or bolt that also poisons. **arch** |
2 | Plant Growth | Overgrowth over a huge area. **ctrl** |
''')
    c.spells(4, '''
5 | Freedom of Movement | Immune to grapples, paralysis and slowing magic for 10 minutes a level. **buff** |
4 | Bow Spirit | A swift action each round: a spirit fires an arrow for you. **arch** |
4 | Aspect of the Wolf | +4 Str and Dex, scent, and better trips (self). **buff** |
4 | Cure Serious Wounds | More healing. **heal** |
4 | Terrain Bond | Treat the terrain you are in as your best favored terrain for an hour per 2 levels. **buff** |
3 | Animal Growth | Your companion grows a size: +8 Str, +4 Con. **comp** |
3 | Raise Animal Companion | Raise dead for a companion. **heal** |
3 | Tree Stride | Step from tree to tree over long distances. **util** |
3 | Commune with Nature | Learn facts about the land around you. **util** |
3 | Summon Flight of Eagles | 1d4+1 giant eagles that fight or carry the party. **util** |
3 | Thirsting Entanglement | Entangle that drains Con. **ctrl** |
3 | Companion Transportation | Swap places with your companion as dimension door. **comp** |
2 | Find Quarry | Find a creature you know within miles. **util** |
2 | Planned Assault | Bonuses for the party\'s first planned actions. **buff** |
2 | Nondetection | Hide from divination. **util** |
''')
