"""Magic Item Guide: specific weapons and armor, the worn slots one by one, and slotless items."""
from .rows import rated

SPECIFIC_ARMS = '''
5 | Mithral Shirt | A mithral chain shirt: +4 armor, max Dex +6, no armor check penalty, 10% spell failure, light armor. The default armor for every light-armor character before magic.
5 | Celestial Armor | +3 chainmail that counts as light armor (max Dex +8, check penalty –2, 15% spell failure) and casts fly once a day. Light armor that hides under clothes.
4 | Mithral Full Plate of Speed | +1 mithral full plate with 10 rounds of haste a day. The haste alone is worth the price for a melee character without a haste caster.
4 | Elven Chain | Mithral chainmail treated as light armor in all ways, including proficiency: +6 armor in light armor.
4 | Breastplate of Command | +2 breastplate with +2 competence on Charisma checks, +2 Leadership, and +2 on allies' saves against fear. A face-and-front-line item.
4 | Lion's Shield | +2 heavy steel shield that bites on its own three times a day. A free attack for sword-and-board fighters.
3 | Celestial Shield | +2 blinding heavy steel shield with no armor check penalty or spell failure, and feather fall once a day.
3 | Winged Shield | +3 heavy wooden shield that can fly you once a day. A flight backup.
3 | Spined Shield | +1 heavy spiked shield that fires spines three times a day.
4 | Flame Tongue | +1 flaming burst longsword with a 4d6 fire ray once a day. Cheaper than crafting the same sword.
5 | Holy Avenger | +2 cold iron longsword; in a paladin's hands a +5 holy cold iron sword with spell resistance for her and adjacent allies and greater dispel magic. The paladin's dream weapon.
4 | Oathbow | +2 composite longbow (+2 Str). Once a day, swear to slay a foe: +5 enhancement, +2d6 damage and ×4 crits against it, but only masterwork against anything else (and –1 to hit with other weapons) until it dies or 7 days pass.
4 | Luck Blade | +2 short sword with +1 luck on saves, a daily reroll, and up to three wishes (priced by the wishes left).
3 | Sun Blade | A bastard sword wielded as a short sword: +2, +4 against evil, double damage against undead, and a sunlight burst.
3 | Frost Brand | +3 frost greatsword that absorbs fire damage and puts out fires.
3 | Dagger of Venom | +1 dagger that casts poison on a hit once a day.
3 | Javelin of Lightning | One-shot 5d6 lightning bolt for 1,500 gp.
3 | Slaying Arrow | +1 arrow keyed to a creature type: Fortitude DC 20 or 50 damage (greater: DC 23 or 100). A boss killer.
3 | Sleep Arrow | +1 arrow that deals nonlethal damage and puts the target to sleep (Will DC 11). Cheap capture tool.
2 | Nine Lives Stealer | +2 longsword that slays on a crit nine times (Fortitude DC 20). Evil aura; the save DC falls behind.
2 | Shatterspike | A +1 longsword; with Improved Sunder it becomes +4 for sundering. | eitr=2:EitR folds Improved Sunder into Powerful Maneuvers, so whether that feat unlocks it needs a ruling.; ask=ASK_FEATNAMES
'''

SLOTS = [
    ('Headband', 'Mental ability scores, the most important slot for casters.', '''
5 | Headband of Vast Intelligence | +2/+4/+6 Intelligence. Wizards, arcanists, magi, alchemists and investigators. Also gives ranks in one skill per +2 (no other retroactive ranks: Official FAQ).
5 | Headband of Inspired Wisdom | +2/+4/+6 Wisdom. Clerics, druids, inquisitors, monks; anyone's Will save.
5 | Headband of Alluring Charisma | +2/+4/+6 Charisma. Sorcerers, oracles, bards, paladins, summoners.
4 | Headband of Mental Prowess | Two mental scores at once. Worth it once one +2 or +4 headband is too little.
3 | Headband of Mental Superiority | All three mental scores. For characters who use all three.
3 | Headband of Ninjitsu | Feint and reposition bonuses and a swift-action feint once a day. Ninjas and rogues who feint.
2 | Headband of Aerial Agility | +1 caster level on flight spells (+2); higher versions grant flight.
'''),
    ('Belt', 'Physical ability scores, the martial characters\' must-have.', '''
5 | Belt of Giant Strength | +2/+4/+6 Strength. Every Strength-based fighter.
5 | Belt of Incredible Dexterity | +2/+4/+6 Dexterity: AC, Reflex, initiative, ranged attacks.
5 | Belt of Mighty Constitution | +2/+4/+6 Constitution: hit points and Fortitude. Casters' second purchase.
4 | Belt of Physical Might | Two physical scores. It costs more than two single belts (10,000 gp against 8,000 gp at +2), but you have only one belt slot.
3 | Belt of Physical Perfection | All three physical scores.
3 | Belt of Mighty Hurling (Lesser) | +2 Strength and Strength to hit with thrown weapons, plus range. Thrown-weapon builds.
3 | Blinkback Belt | Thrown weapons teleport back to their sheaths. Lets a thrower use any weapon without returning.
2 | Belt of Tumbling | +4 Acrobatics to move through threatened squares. Cheap mobility early.
'''),
    ('Shoulders', 'The cloak slot. A cloak of resistance is hard to replace.', '''
5 | Cloak of Resistance | +1 to +5 resistance on all saves. The cheapest save bonus in the game.
4 | Cloak of Displacement (Minor) | A constant 20% miss chance, as blur. Strong defense if your saves are covered elsewhere.
3 | Cloak of the Manta Ray | Manta ray form in salt water: swim speed, water breathing, natural armor. Aquatic campaigns.
3 | Cloak of Elvenkind | +5 competence on Stealth for 2,500 gp.
2 | Cape of the Mountebank | Dimension door once a day. An escape item.
2 | Muleback Cords | Strength 8 higher for carrying capacity. Solves encumbrance for 1,000 gp.
'''),
    ('Neck', 'Natural armor, or unarmed and natural attacks.', '''
5 | Amulet of Natural Armor | +1 to +5 enhancement to natural armor: AC that stacks with armor, shield and deflection.
5 | Amulet of Mighty Fists | Enhancement and weapon abilities for unarmed strikes and natural attacks. Monks, brawlers, animal companions and wild-shapers. Repriced by official (4,000 gp for +1). Speed doesn't add an attack per natural weapon (official FAQ).
3 | Periapt of Wound Closure | Automatically stabilizes you, doubles natural healing and negates bleed hit point damage.
3 | Amulet of Proof against Detection and Location | Constant nondetection. Against enemy scrying.
2 | Brooch of Shielding | Absorbs magic missile damage. A low-level wizard's opponent item.
'''),
    ('Body and chest', 'Robes (body) and shirts, vests and mantles (chest).', '''
5 | Monk's Robe | A monk's AC bonus and unarmed damage count as five levels higher, plus a Stunning Fist use; a non-monk gets a 5th-level monk's AC bonus and unarmed damage.
4 | Robe of Arcane Heritage | +4 sorcerer levels for bloodline powers. For sorcerers whose bloodline powers matter.
4 | Quick Runner's Shirt | Once a day, an extra move action as a swift action, then end your turn. A cheap escape or charge setup in the chest slot.
4 | Sash of the War Champion | Fighters count as four levels higher for armor training and bravery.
3 | Vest of Escape | +4 Disable Device and +6 Escape Artist.
3 | Mnemonic Vestment | A spontaneous caster casts a spell from a scroll or spellbook once a day as if known.
'''),
    ('Eyes', 'Perception and vision.', '''
4 | Eyes of the Eagle | +5 competence on Perception for 2,500 gp.
4 | Lenses of Detection | +5 competence on Perception and on Survival to track.
3 | Goggles of Night | 60-ft. darkvision. For humans and halflings without it.
3 | Sniper Goggles | Ranged sneak attacks from any distance, and better sneak damage within 30 feet. Ranged rogues.
3 | Inquisitor's Monocle | Zone of truth twice a day and Sense Motive help. Investigators.
2 | Deathwatch Eyes | Constant deathwatch. Healers.
'''),
    ('Feet', 'Speed and mobility.', '''
5 | Boots of Speed | 10 rounds of haste a day, split as you like. A haste for the whole fight even without a caster.
4 | Boots of Striding and Springing | +10 ft. speed and +5 on jumping. Cheap speed for slow races.
4 | Winged Boots | Fly three times a day for 5 minutes. Early, reliable flight.
3 | Boots of Teleportation | Teleport three times a day. Party travel.
3 | Slippers of Spider Climbing | Walk on walls and ceilings.
2 | Boots of the Cat | Minimum falling damage and land on your feet.
'''),
    ('Hands and wrists', 'Gloves, gauntlets, bracers.', '''
5 | Bracers of Armor | +1 to +8 armor bonus. For monks and casters with no armor; can take armor special abilities.
4 | Glove of Storing | Store one held item and recall it, both free actions. A caster keeps a wand or staff in it; a fighter swaps weapons.
4 | Gloves of Dueling | +4 CMD against disarm and sunder, no dropped weapons, and +2 to weapon training. Fighters with weapon training.
3 | Bracers of Falcon's Aim | Aspect of the falcon once a day (+1 competence on ranged attacks, +3 Perception, bows and crossbows crit on 19–20/×3). Cheap for archers.
3 | Bracers of Archery (Lesser) | Bow proficiency, or +1 competence on attacks with a bow you already know (greater: +2 attack and +1 damage).
2 | Burglar's Bracers | Masterwork thieves' tools and a daily take-10 on Disable Device.
'''),
    ('Head', 'Hats, helms and circlets.', '''
4 | Jingasa of the Fortunate Soldier | +1 deflection AC, and once (only once, not once a day) negate a critical hit or sneak attack as an immediate action. Doesn't stack with a ring of protection's deflection: take it if your ring slots are busy.
4 | Hat of Disguise | Disguise self at will. The social and infiltration staple.
3 | Circlet of Persuasion | +3 competence on Charisma-based checks.
3 | Helm of Telepathy | Detect thoughts at will, two-way telepathy with the creature read, and a suggestion (DC 14) a day.
'''),
    ('Rings', 'Two rings at once. One ring of protection plus one utility ring is the usual split.', '''
5 | Ring of Protection | +1 to +5 deflection to AC, including touch AC.
5 | Ring of Freedom of Movement | Constant freedom of movement: no grapples, paralysis or slowing. Late game must-have.
4 | Ring of Evasion | Evasion for any character: no damage on a successful Reflex save.
4 | Ring of Sustenance | No food or water, and 2 hours of sleep count as 8 (prepare spells after 2 hours, still once a day). Works after a week of wear.
4 | Ring of Force Shield | A weightless heavy shield (+2 AC) with no penalty or spell failure. A shield bonus for casters and two-handers.
3 | Ring of Feather Falling | Automatic feather fall.
3 | Ring of Spell Knowledge | A spontaneous arcane caster knows one more spell (level limit by type).
3 | Ring of Counterspells | Stores one spell and counters it when it is cast on you (targeted spells only, official FAQ).
3 | Ring of Invisibility | Invisibility at will.
3 | Ring of Energy Resistance | Resist 10, 20 or 30 against one energy type.
3 | Ring of Wizardry | Doubles an arcane caster's base spells per day of one level (1st to 4th by type). Very strong, very expensive.
3 | Ring of Regeneration | Heal 1 hit point a round, immune to bleed, regrow limbs.
'''),
]

SLOTLESS = '''
5 | Handy Haversack | Pull any item out as a move action that doesn't provoke, and it holds 120 lbs. while weighing 5. Every character's first utility item.
5 | Pearl of Power | Recall one spell of the pearl's level a day. Prepared casters' best item per gold (runestone of power is the spontaneous version, at double the price).
4 | Runestone of Power | A spontaneous caster regains one spell slot of its level a day.
4 | Wayfinder | Light, a compass, and a slot for one ioun stone, which works there as if orbiting (and may gain a resonance power at the GM's call). 500 gp.
4 | Stone of Good Luck (Luckstone) | +1 luck on saves, skill and ability checks. Stacks with nearly everything.
4 | Dusty Rose Prism (Normal) Ioun Stone | +1 insight to AC: a bonus type nothing else gives cheaply.
4 | Pale Green Prism (Normal) Ioun Stone | +1 competence on attacks, saves, skill and ability checks.
4 | Orange Prism (Normal) Ioun Stone | +1 caster level.
3 | Pink Rhomboid (Normal) Ioun Stone | +2 enhancement to Constitution without a belt.
3 | Clear Spindle (Normal) Ioun Stone | No food or water needed.
4 | Efficient Quiver | Holds 60 arrows, 18 javelins and 6 bows, drawn normally. Archers' storage.
4 | Manual of Gainful Exercise | +1 to +5 inherent bonus to Strength, Dexterity or Constitution, forever. The way to an odd bonus (official FAQ, Enhancement Bonus) and to scores past +6. Late game.
4 | Tome of Clear Thought | +1 to +5 inherent bonus to a mental score, as the manual.
3 | Scabbard of Keen Edges | Keen edge three times a day on the blade inside. Cheaper than a keen weapon for big weapons, and it can be moved between swords.
3 | Restorative Ointment | Five uses of neutralize poison, remove disease or cure light wounds.
3 | Feather Tokens | One-use tools: tree, boat, whip, anchor. Cheap problem solvers.
3 | Bag of Holding | Big storage; the handy haversack is faster to draw from.
'''


def specific(g, ref, ask):
    c = g.chapter('Specific Weapons and Armor', 'Named items worth buying instead of building your own', key='specific')
    c.p('A specific item is priced by its creator, not by the formula, so some are bargains: their extra powers cost less than the same powers '
        'built on a normal weapon or suit. Compare any of them with the recipe in [[ch:weapons]] or [[ch:armor]] before buying.', 'body')
    rated(c, ref, 'arms', SPECIFIC_ARMS.replace('ASK_FEATNAMES', str(ask['featnames'])), title='Table: specific weapons, armor and shields (best first)')
    c.bottom('The mithral shirt and celestial armor are the two specific items almost every light-armor character should look at; a holy avenger is the paladin\'s '
             'end goal.')
    return c


def slots(g, ref, ask):
    c = g.chapter('Slot by Slot: Worn Items and Rings', 'The best item for each body slot, best first', key='slots')
    c.p('Each table covers one slot. The big six ([[ch:wealth]]) come first in their slot; everything else competes for what is left. Two items '
        'that give the same bonus type don\'t stack, wherever they are worn.', 'body')
    for title, intro, rows in SLOTS:
        c.h(title)
        c.p(intro, 'small')
        rated(c, ref, 'item', rows)
    c.bottom('Fill each slot with the cheapest bonus you don\'t have yet. A handful of 1,000 to 5,000 gp utility items (eyes of the eagle, quick runner\'s shirt, '
             'boots of striding and springing) do more than another +1 on an expensive item.')
    return c


def slotless(g, ref, ask):
    c = g.chapter('Slotless Items and Ioun Stones', 'Items that use no slot: pay double, wear as many as you like', key='slotless')
    c.p('An item that uses no slot costs twice what the same power costs in a slot (Table 15-29), but you can carry as many as you like. Ioun stones orbit '
        'your head and work while they orbit; a [[Wayfinder]] holds one and gives it an extra resonance power. Cracked and flawed ioun stones are '
        'cheaper, weaker versions.', 'body')
    rated(c, ref, 'item', SLOTLESS, title='Table: slotless items (best first)')
    c.bottom('A handy haversack early, a pearl or runestone of power for every caster, and ioun stones for the bonus types (insight AC, competence) '
             'nothing else gives.')
    return c
