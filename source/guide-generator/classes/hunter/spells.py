"""Hunter tome: spells 0 to 6th. The hunter list (spell class 'hunter') is the druid list to 6th plus the ranger list, at the lower of
the two levels. Notes start from the druid and ranger tomes' notes (written from each spell's text) and are re-weighed for a spontaneous
Wisdom caster with few spells known who fights beside a companion. Every rated name and level was checked against the hunter list in
builder-ref.
"""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'The druid and ranger lists, as a hunter learns them: buffs for two first', key='spells')
    c.bottom('You know few spells, so spend them on buffs that cover you and the companion: [[Lead Blades]] or [[Gravity Bow]] and [[Magic Fang]] '
             'at 1st, [[Barkskin]] at 4th, [[Strong Jaw]] and [[Magic Fang, Greater|greater magic fang]] at 7th, [[Freedom of Movement]] and '
             '[[Dispel Magic]] at 10th, [[Stoneskin]] at 13th. One control spell ([[Entangle]], then [[Sleet Storm]]) and a cure round out the list. '
             'Every summon nature\'s ally is known free.')
    c.callout('tip', 'How to choose spells known',
              'Take a self or companion buff first at each new spell level, then a problem-solver ([[Restoration, Lesser|lesser restoration]], '
              '[[Neutralize Poison]], [[Dispel Magic]]), then control. Leave healing to a wand: [[Cure Light Wounds]] is on your list, so you use '
              'its wands without a check. At 5th and every three levels after, you may swap one spell known for another of the same level: '
              'retire the 1st-level buffs that stopped mattering.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the hunter list at that level appears by '
        'name with a link to its rules. Spell levels are hunter levels: a spell on both lists uses the lower. Spells that name a favored enemy '
        'or favored terrain do nothing for a hunter, who has neither (only the forester gets favored terrain). Tags: **comp** companion, **melee** '
        'melee, **arch** archery, **buff** buff, **ctrl** control, **heal** healing, **sum** summoning, **util** utility, **dmg** damage. *Self* '
        'means only you.', 'small')
    c.spells(0, '''
4 | Guidance | +1 competence on one attack, save or check. **buff** |
4 | Detect Magic | Find auras and identify items. **util** |
3 | Stabilize | Save a dying ally (or companion) at range. **heal** |
3 | Create Water | Water for the party and the companion. **util** |
3 | Light | Light without a torch in hand. **util** |
2 | Resistance | +1 on saves for 1 minute. **buff** |
2 | Virtue | 1 temporary hit point. **buff** |
2 | Know Direction | Never lost. **util** |
''')
    c.spells(1, '''
5 | Lead Blades | *Self*: your melee weapons deal damage as one size larger for a minute a level. The melee hunter\'s spell. **melee** |
5 | Gravity Bow | *Self*: arrows deal damage as one size larger for a minute a level. The archer\'s spell. **arch** |
4 | Magic Fang | +1 on one natural attack: the low-level companion buff. **comp** |
4 | Entangle | 40-ft. radius at long range, no spell resistance, lasts minutes. The best 1st-level control spell. **ctrl** |
4 | Longstrider | *Self*: +10 ft. speed for an hour a level. **buff** |
4 | Abundant Ammunition | Nonmagical ammunition refills every round for a minute a level. Cheap special arrows forever. **arch** |
4 | Summon Nature\'s Ally I | Known free: never spend a spell known on it. **sum** | db=Summon Nature's Ally 1 (Summon Nature's Ally I)
3 | Cure Light Wounds | A heal in a pinch; buy the wand for between fights. **heal** |
3 | Faerie Fire | Outlines foes and defeats invisibility, blur and displacement; no save. **ctrl** |
3 | Obscuring Mist | Instant concealment around you against archers and gazes. **ctrl** |
3 | Resist Energy | Resistance 10 to one energy, rising with level. **buff** |
3 | Feather Step | Ignore difficult terrain, including your own entangle, for 10 minutes a level. **buff** |
3 | Aspect of the Falcon | *Self*: +3 Perception, +1 ranged attack and 19–20/x3 on bows and crossbows for a minute a level. **arch** |
3 | Anticipate Peril | An insight bonus on the next initiative check equal to caster level (max +5). **buff** |
3 | Linebreaker | +20 ft. speed when charging and +2 to bull rush and overrun. **melee** |
3 | Delay Poison | Immune to poison for an hour a level. **heal** |
3 | Speak with Animals | Animals become witnesses and scouts. **util** |
2 | Goodberry | A day of food and 1 hp per berry. **heal** |
2 | Endure Elements | Ignore heat and cold for a day. **util** |
2 | Longshot | +10 ft. range increment for a minute a level. **arch** |
2 | Pass without Trace | No tracks for an hour a level. **util** |
1 | Hunter\'s Howl | Foes count as your favored enemy, and a hunter has none: no effect. |
''')
    c.spells(2, '''
5 | Barkskin | Natural armor enhancement that scales to +5, for 10 minutes a level. Cast it on yourself or the companion. **comp** |
4 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
4 | Bull\'s Strength | +4 Str for you or the companion, for a minute a level. Doesn\'t stack with the bull aspect. **comp** |
4 | Cat\'s Grace | +4 Dex. Doesn\'t stack with the tiger aspect. **buff** |
4 | Bear\'s Endurance | +4 Con. Doesn\'t stack with the bear aspect. **buff** |
4 | Spike Growth | Damages and slows anyone moving through it; hard to spot; lasts hours. **ctrl** |
4 | Protection from Energy | Absorbs a lot of one energy type. **buff** |
4 | Summon Nature\'s Ally II | Known free. **sum** | db=Summon Nature's Ally 2 (Summon Nature's Ally II)
3 | Lockjaw | The target gains grab with one natural attack for rounds: most companions become grapplers. **comp** |
3 | Hunter\'s Eye | See one target when it is invisible or ethereal; +20 Perception against it. **buff** |
3 | Stone Call | 2d6 to everyone in the area, then difficult terrain for rounds; no save. **ctrl** |
3 | Sickening Entanglement | Entangle that also sickens creatures in it (Fortitude negates). **ctrl** |
3 | Aspect of the Bear | *Self*: +2 natural armor, +2 CMB, and bull rush, grapple and overrun without provoking. **melee** |
3 | Locate Weakness | Roll weapon damage dice twice on critical hits and take the higher. **buff** |
3 | Effortless Armor | Armor no longer reduces your speed, and less armor check penalty. **buff** |
3 | Wind Wall | Stops arrows and gases. **buff** |
3 | Owl\'s Wisdom | +4 Wis before your headband. **buff** |
3 | Animal Aspect | *Self*: one animal trait (claws, climb, trip bonus and others) for minutes. **buff** |
3 | Celestial Companion | The companion gets spell resistance against evil creatures\' spells and save bonuses. **comp** |
3 | Carry Companion | Turns the companion into a figurine you carry into towns. **util** |
2 | Bloodhound | Scent and tracking by smell for an hour a level. **util** |
2 | Companion Life Link | Sense your companion\'s wounds and call it back. **comp** |
1 | Enemy Insight | Works from a favored enemy bonus, which a hunter lacks. |
''')
    c.spells(3, '''
5 | Strong Jaw | Natural attacks deal damage as if two sizes larger. The best companion damage buff, here at 3rd level, not the druid\'s 4th. **comp** |
5 | Magic Fang, Greater | +1 per four caster levels on one natural attack, or +1 on all, for an hour a level. The companion\'s main buff. **comp** |
4 | Sleet Storm | Blocks sight and makes the ground treacherous in a huge area; no spell resistance. **ctrl** |
4 | Cure Moderate Wounds | More healing in a pinch. **heal** |
4 | Neutralize Poison | Ends poison. **heal** |
4 | Remove Disease | Ends diseases. **heal** |
4 | Summon Nature\'s Ally III | Known free. **sum** | db=Summon Nature's Ally 3 (Summon Nature's Ally III)
3 | Aspect of the Stag | *Self*: +20 ft. speed, +2 dodge AC against attacks of opportunity, and more. **buff** |
3 | Bloody Claws | The companion\'s natural attacks add bleed. **comp** |
3 | Battle Trance | Ferocity, temporary hit points and +4 against mind-affecting effects; you can\'t retreat. **buff** |
3 | Second Wind | Swift or immediate action at under 1/4 hp: heal 2d8 + caster level. **heal** |
3 | Call Lightning | A 3d6 bolt each round for minutes from one slot. **dmg** |
3 | Dominate Animal | Command an enemy animal for rounds (Will negates). **ctrl** |
3 | Fickle Winds | A wind wall around chosen allies that stops ranged attacks against them only. **buff** |
3 | Resist Energy, Communal | Resist energy for the party. **buff** |
3 | Darkvision | 60 ft. darkvision for an hour a level. **util** |
3 | Water Breathing | Water breathing for the party, split duration. **util** |
3 | Longstrider, Greater | +20 ft. speed and +10 ft. to other speeds for an hour a level. **buff** |
2 | Companion Mind Link | Speak to your companion and push it as a swift action. Speak with master does more from 11th. **comp** |
2 | Bloody Arrows | Your ranged hits add cumulative bleed. **arch** |
1 | Instant Enemy | Makes a foe your favored enemy, and a hunter has no favored enemy bonus: no effect. |
''')
    c.spells(4, '''
5 | Freedom of Movement | Immune to grapples, paralysis and movement penalties for 10 minutes a level. **buff** |
5 | Dispel Magic | Strips enemy buffs, ends effects on allies, counters spells. **util** |
4 | Animal Growth | The companion (or summoned animals) grows one size. **comp** |
4 | Aspect of the Wolf | *Self*: +4 Str and Dex, scent, and better trips. **melee** |
4 | Bow Spirit | A swift action each round: a spirit fires an arrow for you. **arch** |
4 | Cure Serious Wounds | More healing. **heal** |
4 | Summon Nature\'s Ally IV | Known free. **sum** | db=Summon Nature's Ally 4 (Summon Nature's Ally IV)
3 | Spike Stones | Spike growth in stone that lasts hours. **ctrl** |
3 | Slowing Mud | Slowed and blinded (Fortitude negates) for rounds. **ctrl** |
3 | Air Walk | Walk on air for 10 minutes a level: flight for the companion. **comp** |
3 | Atavism | A summoned or companion animal gains the advanced template. **comp** |
3 | Companion Transportation | Swap places with your companion as dimension door. **comp** |
3 | Reincarnate | Brings a dead ally back in a new body. **heal** |
3 | Summon Flight of Eagles | Giant eagles that fight or carry the party. **util** |
3 | Raise Animal Companion | Raise dead for a companion; you get it as a spell-like ability at 10th, so skip it. **heal** |
3 | Tree Stride | Teleport through trees. **util** |
2 | Commune with Nature | Learn facts about the land around you. **util** |
1 | Terrain Bond | Works from favored terrain, which a hunter lacks (the forester excepted). |
''')
    c.spells(5, '''
5 | Stoneskin | DR 10/adamantine until it absorbs 10 points per level (max 150). Huge on the companion. **comp** |
4 | Baleful Polymorph | Fortitude or become a small animal, permanently. **ctrl** |
4 | Cure Critical Wounds | More healing. **heal** |
4 | Death Ward | Protection against death effects and negative energy. **buff** |
4 | Summon Nature\'s Ally V | Known free. **sum** | db=Summon Nature's Ally 5 (Summon Nature's Ally V)
3 | Wall of Thorns | A wall of thorns that blocks and damages. **ctrl** |
3 | Call Lightning Storm | Call lightning with bigger bolts. **dmg** |
3 | Hungry Earth | The ground grapples every creature in the area each round. **ctrl** |
3 | Air Walk, Communal | Air walk for the party. **buff** |
3 | Release the Hounds | A pack of wolves that fights as a swarm. **sum** |
3 | Insect Plague | Swarms over a big area. **ctrl** |
3 | Awaken | The companion becomes intelligent and can take any feat. **comp** |
3 | Transmute Rock to Mud | Turns stone to mud. **ctrl** |
''')
    c.spells(6, '''
5 | Wall of Stone | A permanent wall you shape: split fights, build bridges, trap foes. **ctrl** |
4 | Dispel Magic, Greater | Dispel several effects or an area. **util** |
4 | Stoneskin, Communal | Stoneskin split between you and the companion. **comp** |
4 | Antilife Shell | Keeps living creatures out of a 10-ft. radius. **buff** |
4 | Transport via Plants | Teleport between plants. **util** |
4 | Summon Nature\'s Ally VI | Known free. **sum** | db=Summon Nature's Ally 6 (Summon Nature's Ally VI)
3 | Eagle Aerie | Giant eagles carry the party for hours. **util** |
3 | Sirocco | Fire damage and knocked prone (Fortitude half and stays up); grounds fliers. **ctrl** |
3 | Tar Pool | Fire damage and entangled in an area. **ctrl** |
3 | Ironwood | Wood as strong as steel. **util** |
3 | Liveoak | A tree guardian for your camp or home. **util** |
''')
    c.h('Scrolls and wands from the druid list')
    c.p('Druid spells of 7th level and up are not on your list: using their scrolls or wands needs Use Magic Device. Every lower druid and '
        'ranger spell is on your list, so its scrolls and wands work for you without a check.', 'small')
    c.table(['Carry', 'Why'], [
        ['Wand of [[Cure Light Wounds]]', 'Healing between fights for you and the companion.'],
        ['Wand of [[Restoration, Lesser|lesser restoration]]', 'Ability damage and fatigue.'],
        ['Scrolls of [[Neutralize Poison]] and [[Remove Disease]]', 'Afflictions that come up rarely.'],
        ['Scrolls of [[Water Breathing]], [[Air Walk]] and [[Reincarnate]]', 'Travel, and a way back from death.'],
    ], [0.42, 0.58], small=False)
