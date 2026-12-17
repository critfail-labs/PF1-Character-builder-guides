"""Shaman tome: all 17 spirits in the shaman-spirits group, rated as a whole and part by part, then every spirit hex.

Every summary was written from the spirit's own text in builder-ref (text/class-options.json, group shaman-spirits). Spirit hexes live inside
each spirit's record, so each hex row links to its spirit (db=<Name> Spirit). Two hexes appear in two spirits under one name (Curse of
Suffering in Battle and Life, Brain Drain in Lore and Dark Tapestry, with different text for the second); the second copy carries the spirit's
name in brackets so each has its own entry.
"""

# (spirit, overall rating, one-line verdict,
#  [(part, rating, note)] for spirit magic, spirit animal, spirit ability, greater, true, manifestation,
#  hex rows)
SPIRITS = [
    ('Lore Spirit', 5,
     'The strongest caster spirit: arcane spells on a divine list, confusion and a wish a day at 20th.',
     [('Spirit magic', 4, 'identify, tongues, locate object, legend lore, contact other plane, mass owl\'s wisdom, vision, moment of prescience, '
                          '[[Time Stop]]. Few combat spells until 8th and 9th; time stop is the prize.'),
      ('Spirit animal', 3, '+2 initiative and +4 Stealth: a quieter scout.'),
      ('Spirit ability', 4, 'Monstrous insight: standard action, a Knowledge check with + your level to identify a creature, and +2 insight on attacks '
                            'and AC against it for a minute. 3 + Cha a day. Good as a wandering spirit too.'),
      ('Greater (8th)', 3, 'Automatic writing: a 90% [[Divination]] once a day (more at 12th, 16th and 20th).'),
      ('True (16th)', 3, 'Permanent tongues and +10 on Knowledge, Linguistics and Spellcraft.'),
      ('Manifestation (20th)', 5, 'Take 20 on every Knowledge check, and cast wish once a day with no component (no ability score wishes or '
                                  'expensive-component spells).')],
     '''
5 | Arcane Enlightenment | Add Cha modifier (minimum 1) sorcerer/wizard spells to your shaman list, cast as divine spells with Wis-based DCs; you need Int 10 + the spell's level. Swap one each level. [[Haste]], [[Slow]], [[Black Tentacles]], [[Wall of Force]] on a divine chassis. | lvl=2; db=Lore Spirit
4 | Confusion Curse | Will or confused for Cha modifier rounds (minimum 1). Once a day per target. A strong single-target curse; Cha 14 makes it last. | lvl=2; db=Lore Spirit
4 | Benefit of Wisdom | Wis in place of Int on all Int-based skills: every Knowledge skill and Spellcraft at your best score. | lvl=2; db=Lore Spirit
3 | Brain Drain | Will negates, else 1d4 per 2 levels, then a Knowledge check with the victim's bonus. Damage is low; useful against a lone foe. | lvl=2; db=Lore Spirit
2 | Share Knowledge | An ally uses your Knowledge bonuses and languages for Cha minutes. Niche. | lvl=2; db=Lore Spirit
'''),
    ('Life Spirit', 5,
     'The healer\'s spirit: channel energy, Breath of Life and Heal as spirit magic, and cures that scale with your level.',
     [('Spirit magic', 5, 'detect undead, lesser restoration, neutralize poison, restoration, [[Breath of Life]], [[Heal]], greater restoration, '
                          'mass heal, true resurrection. Heal arrives as spirit magic at 11th, two levels before the shaman list has it.'),
      ('Spirit animal', 3, 'Fast healing 1: your spirit animal heals itself.'),
      ('Spirit ability', 5, 'Channel: positive energy as a cleric of your shaman level, 1 + Cha times a day. Counts for channel feats such as '
                            'Selective Channeling.'),
      ('Greater (8th)', 2, 'Healer\'s touch: +4 Heal, and move half speed to stabilize up to six dying allies.'),
      ('True (16th)', 4, 'Quick healing: channel or cast a cure spell as a swift action, Cha modifier times a day.'),
      ('Manifestation (20th)', 4, 'Immunity to bleed, death attacks, negative energy and fatigue, nausea and sickness; no ability below 1; you die '
                                  'only past twice your Con in negative hit points.')],
     '''
5 | Enhanced Cures | Cure spells heal up to your shaman level, not the spell's cap: cure light wounds heals 1d8 + 11 at 11th. Makes every cure spell and wand worth casting. | lvl=2; db=Life Spirit
4 | Life Link | Bond up to one creature per level: each round a bonded ally down 5 or more hit points heals 5 and you take 5. Free healing every round for the front line; watch your own hit points. | lvl=2; db=Life Spirit
3 | Curse of Suffering (Life) | +1 bleed damage and half healing for rounds equal to your level. Strong against a regenerating or self-healing foe. Same text as the Battle hex. | lvl=2; db=Life Spirit
3 | Deny Succor | Will or no healing from cure spells and no condition removal for half your level in rounds. Against enemy healers. | lvl=2; db=Life Spirit
2 | Life Sight | See who is alive, wounded, dying or afflicted; blindsight for living creatures within 30 ft. from 12th. | lvl=2; db=Life Spirit
'''),
    ('Heavens Spirit', 5,
     'Pattern spells, a stardust debuff that scales to –6, flight and the best all-round manifestation.',
     [('Spirit magic', 4, 'color spray, [[Hypnotic Pattern]], daylight, [[Rainbow Pattern]], [[Overland Flight]], chain lightning, prismatic spray, '
                          'sunburst, meteor swarm: illusion and wizard control spells the shaman list lacks.'),
      ('Spirit animal', 3, 'Fly speed 5 ft. (or +10 ft.); its hide is a star map.'),
      ('Spirit ability', 5, 'Stardust (Sp): a creature within 30 ft. glows, loses concealment and invisibility, and takes –1 on attacks and sight '
                            'Perception, rising by 1 at 4th and every 4 levels to –6. No save. 3 + Cha a day.'),
      ('Greater (8th)', 4, 'Void adaptation: darkvision 60 ft., see in supernatural darkness, endure elements, no need to breathe.'),
      ('True (16th)', 3, 'Prismatic wall and prismatic spray once a day each.'),
      ('Manifestation (20th)', 5, 'Wis bonus on all saves, immunity to fear, automatic stabilizing, automatic critical confirmation, and rebirth '
                                  'three days after death.')],
     '''
5 | Enveloping Void | Will or the target treats light as two steps darker (supernatural darkness even for darkvision) for rounds equal to your level. A near-blinding curse on one foe. | lvl=2; db=Heavens Spirit
4 | Lure of the Heavens | No tracks at 1st, hover at 5th, fly for minutes equal to your level from 10th. | lvl=2; db=Heavens Spirit
4 | Heaven's Leap | Move yourself or an ally you see within 30 ft. as jester's jaunt. Once a day per target. A rescue or a flank. | lvl=2; db=Heavens Spirit
3 | Starburn | 1d6 fire per 2 levels and bright light (Fort half). Cha modifier times a day, 1d4 rounds apart. | lvl=2; db=Heavens Spirit
3 | Guiding Star | Under the night sky: Wis added to Cha skills and one free Empower, Extend, Silent or Still spell a night. Outdoor campaigns only. | lvl=2; db=Heavens Spirit
'''),
    ('Battle Spirit', 4,
     'The melee shaman\'s spirit: an attack aura for the party, free Weapon Specialization and bane on demand.',
     [('Spirit magic', 3, '[[Enlarge Person]], fog cloud, magic vestment, wall of fire, [[Righteous Might]], mass bull\'s strength, control '
                          'weather, earthquake, storm of vengeance. Enlarge and righteous might early carry a reach build.'),
      ('Spirit animal', 2, '+2 natural armor.'),
      ('Spirit ability', 4, 'Battle spirit: +1 morale on attacks and weapon damage for you and allies within 30 ft. (+2 at 8th, +3 at 16th), for 3 '
                            '+ Cha rounds a day. Strong as a wandering spirit for any martial party.'),
      ('Greater (8th)', 3, 'Enemies\' bane: swift action, bane on your weapon for a minute, 3 + Cha a day.'),
      ('True (16th)', 3, 'Paragon of battle: enlarge person and deadly juggernaut together for a minute, 3 + Cha a day.'),
      ('Manifestation (20th)', 4, 'Full attack and move in one full-round action, crits ignore DR, +4 AC against confirmation, no death until past '
                                  'twice your Con.')],
     '''
4 | Battle Master | An extra attack of opportunity each round; Weapon Specialization at 8th and Greater Weapon Focus at 16th with no prerequisites. | lvl=2; db=Battle Spirit
4 | Hampering Hex | –2 AC and CMD (–4 at 8th) for rounds equal to your level; a save cuts it to 1 round. Sets up your fighters and your own maneuvers. | lvl=2; db=Battle Spirit
3 | Battle Ward | The first attack against the target meets +3 deflection AC (falling by 1 each attack; +4 at 8th, +5 at 16th). Once a day per creature. | lvl=2; db=Battle Spirit
3 | Curse of Suffering | +1 bleed damage and half healing for rounds equal to your level, no save in the text. Against regenerating and healing foes. | lvl=2; db=Battle Spirit
2 | Eyes of Battle | Swift action: +10 to find invisible creatures, or ignore cover on your next attack. Level times a day. | lvl=2; db=Battle Spirit
'''),
    ('Slums Spirit', 4,
     'A city spirit with hold person and confusion as spirit magic, teleporting doors and a cursed coin.',
     [('Spirit magic', 4, '[[Charm Person]], summon swarm, [[Hold Person]], [[Confusion]], wall of stone, mislead, mass hold person, maze, '
                          'imprisonment: enchantment and control from 1st to 9th.'),
      ('Spirit animal', 3, '+4 initiative.'),
      ('Spirit ability', 4, 'Doors to everywhere: step through a door and out another, as jester\'s jaunt, then dimension door at 9th and tree '
                            'stride at 14th. Three times a day (more at 12th and 20th). Needs a door at both ends.'),
      ('Greater (8th)', 3, 'City\'s shroud: evasion and improved uncanny dodge in an urban environment.'),
      ('True (16th)', 2, 'Paragon of the city: sneak attack as a rogue of your level for a minute, 3 + Cha a day.'),
      ('Manifestation (20th)', 3, 'Immune to disease and poison; +4 insight to AC and Reflex in a city.')],
     '''
4 | Bad Penny | Curse a coin: its next bearer takes –2 (–4 at 8th) on all saves and skill checks while carrying it. No save. Plant it on a foe before the fight. | lvl=2; db=Slums Spirit
4 | Accident | A caster level check against the target's trip CMD: prone and 1d6 damage, and a fall into an adjacent pit (Reflex). No once-a-day limit in the text. | lvl=2; db=Slums Spirit
3 | Ward of the City | +5 on saves against disease and poison and +25% fortification-style chance to negate crits and sneak attacks, falling with each use. | lvl=2; db=Slums Spirit
2 | City Spirit | Swift action: +4 on Dex- and Wis-based skills for 3 + Cha rounds a day. | lvl=2; db=Slums Spirit
'''),
    ('Nature Spirit', 4,
     'The summoner\'s spirit: summon nature\'s ally spontaneously, an entangling curse, and an animal companion at 16th.',
     [('Spirit magic', 3, 'charm animal, barkskin, speak with plants, grove of respite, awaken, stone tell, creeping doom, animal shapes, world wave. '
                          'Utility more than power.'),
      ('Spirit animal', 2, 'Moves through undergrowth and natural difficult terrain at full speed; ignores wind penalties when flying.'),
      ('Spirit ability', 3, 'Storm burst: the target treats all foes as concealed (20% miss chance) for 1 round + 1 per 4 levels. 3 + Cha a day. '
                            'Thundering weapons at 11th.'),
      ('Greater (8th)', 3, 'Spirit of nature: below 0 hit points you stabilize and gain fast healing 1 (3 at 15th) for 1d4 rounds.'),
      ('True (16th)', 4, 'Companion animal: your spirit animal becomes an animal companion of your choice at your shaman level, keeping its '
                         'spirit animal abilities.'),
      ('Manifestation (20th)', 2, 'Once a day, an 8-hour cocoon changes your type to plant, animal or humanoid, healing you fully.')],
     f'''
5 | Friend to Animals | Cast summon nature's ally spontaneously as a druid, and animals within 30 ft. gain your Cha modifier on saves. Every slot becomes a summon. | lvl=2; db=Nature Spirit
4 | Entangling Curse | Reflex or entangled for Cha modifier rounds (minimum 1). Once a day per target. | lvl=2; db=Nature Spirit
3 | Stormwalker | Move through fog, rain and snow without penalty, including your own magical weather. Pairs with fog spells. | lvl=2; db=Nature Spirit
2 | Erosion Curse | 1d6 per 2 levels to a construct or object, ignoring hardness and DR. A construct answer. | lvl=2; db=Nature Spirit
2 | Speak with Animals | Talk with one kind of animal, one more kind every 3 levels. | lvl=2; db=Nature Spirit
'''),
    ('Wind Spirit', 4,
     'The defensive caster\'s spirit: air barrier armor, a ranged-attack ward and a line of sparks.',
     [('Spirit magic', 3, 'alter winds, gust of wind, cloak of winds, river of wind, control winds, sirocco, control weather, whirlwind, winds of '
                          'vengeance. Defensive and weather spells.'),
      ('Spirit animal', 2, 'Electricity resistance 10; sheds light.'),
      ('Spirit ability', 3, 'Shocking touch: melee touch, 1d6 electricity + 1 per 2 levels, 3 + Cha a day. Shocking weapons at 11th.'),
      ('Greater (8th)', 4, 'Spark soul: electricity resistance 10 and a 20-ft. line of 1d4 per level (Reflex half), three times a day.'),
      ('True (16th)', 3, 'Elemental form: a Huge lightning elemental (elemental body IV) for an hour per level, once a day.'),
      ('Manifestation (20th)', 2, 'Electricity resistance 30 and a free Enlarge, Extend, Silent or Still Spell on air and electricity spells.')],
     '''
5 | Air Barrier | +4 armor bonus (+2 at 7th and every 4 levels), and from 13th a 50% miss chance against ranged attacks on you. An hour per level a day. Replaces armor for a caster. | lvl=2; db=Wind Spirit
4 | Wind Ward | Ranged attacks against the target take a 20% miss chance (50% at 16th) for rounds equal to your level (minutes from 8th). | lvl=2; db=Wind Spirit
3 | Wind Sight | Ignore wind and the first 100 ft. of Perception penalties; from 7th, clairaudience or clairvoyance along any path air can travel. | lvl=2; db=Wind Spirit
2 | Sparking Aura | The target glows and takes Cha electricity when hit with metal weapons, for 1 round per 2 levels. | lvl=2; db=Wind Spirit
2 | Vortex Spells | A confirmed spell critical staggers for 1 round (1d4 at 11th). Few shaman spells roll to hit. | lvl=2; db=Wind Spirit
'''),
    ('Bones Spirit', 4,
     'The necromancer\'s spirit: animate dead at 5th, a staggering curse and a fear hex.',
     [('Spirit magic', 4, 'cause fear, false life, [[Animate Dead]], fear, slay living, circle of death, control undead, horrid wilting, wail of the '
                          'banshee. Animate dead two levels early.'),
      ('Spirit animal', 3, 'Constant blur: 20% miss chance protects the animal you need.'),
      ('Spirit ability', 3, 'Touch of the grave: melee touch, 1d4 + 1 per 2 levels negative energy (or heals undead), 3 + Cha a day. Unholy weapons '
                            'at 11th.'),
      ('Greater (8th)', 3, 'Shard soul: DR 3/magic (rising) and a 10-ft. bone burst of 1d6 per 2 levels, three times a day.'),
      ('True (16th)', 3, 'Shedding form: incorporeal for rounds equal to your level, with ghost touch attacks.'),
      ('Manifestation (20th)', 4, 'Free-action bleed or stabilize, automatic stabilizing, animate dead at will without components, and power word '
                                  'kill (150 hp) once a day.')],
     f'''
5 | Bone Lock | Fort or staggered for 1 round; for rounds equal to your level from 8th (save each round), with no save to end it from 16th. | lvl=2; db=Bones Spirit
4 | Fearful Gaze | Will or shaken, then frightened at 8th and panicked at 16th. Once a day per target. | lvl=2; db=Bones Spirit
4 | Bone Ward | +2 deflection AC (+3 for a minute at 8th, +4 for an hour at 16th). | lvl=2; db=Bones Spirit
2 | Deathly Being | A living shaman is healed by negative and harmed by positive energy; +4 against death effects at 8th. Turns off party channels on you. | lvl=2; db=Bones Spirit
2 | Grave Sight | See who is living, dying, dead, undead, poisoned or diseased for rounds equal to your level. | lvl=2; db=Bones Spirit
'''),
    ('Waves Spirit', 4,
     'Fluid Magic lets you prepare spirit magic spells in normal slots; the rest is solid water control.',
     [('Spirit magic', 3, 'hydraulic push, slipstream, water breathing, wall of ice, geyser, fluid form, vortex, seamantle, tsunami.'),
      ('Spirit animal', 2, 'Mobility as a bonus feat; breathes underwater.'),
      ('Spirit ability', 2, 'Wave strike: melee touch, nonlethal 1d6 + 1 per 2 levels and a 5-ft. push. Quenching weapons at 11th.'),
      ('Greater (8th)', 3, 'Fluid mastery: swim speed, water breathing and a 15-ft. cone of 1d4 cold per 2 levels with a push, three times a day.'),
      ('True (16th)', 3, 'Elemental form: a Huge water elemental for an hour per level, once a day.'),
      ('Manifestation (20th)', 2, 'Cold resistance 30 and a free Enlarge, Extend, Silent or Still Spell on cold and water spells.')],
     '''
5 | Fluid Magic | Prepare your spirit magic spells in normal slots too. With a strong wandering spirit (Life, Heavens, Lore) this adds a second list every day. | lvl=2; db=Waves Spirit
3 | Mist's Shroud | Blur-style concealment until an attack misses or a minute passes (more attacks at 8th and 16th). | lvl=2; db=Waves Spirit
3 | Crashing Waves | Water spells at +1 caster level (+2 at 8th); damaging water spells knock prone (Fort), any damaging spell at 16th. | lvl=2; db=Waves Spirit
2 | Beckoning Chill | Cold damage entangles the target for a round, for a minute. Needs cold damage from your party. | lvl=2; db=Waves Spirit
2 | Water Sight | See through fog; scrying through calm water from 7th, greater scrying at 15th. | lvl=2; db=Waves Spirit
'''),
    ('Flame Spirit', 3,
     'A blaster\'s spirit: fireball as spirit magic, a fire-vulnerability curse and a cone of fire.',
     [('Spirit magic', 4, 'burning hands, resist energy, [[Fireball]], wall of fire, summon monster V (fire elementals), fire seeds, fire storm, '
                          'incendiary cloud, fiery body. The shaman list has few blasts; this fills the gap.'),
      ('Spirit animal', 1, 'Immune to fire but vulnerable to cold.'),
      ('Spirit ability', 3, 'Touch of flame: melee touch, 1d6 fire + 1 per 2 levels, 3 + Cha a day. Flaming weapons at 11th.'),
      ('Greater (8th)', 3, 'Fiery soul: fire resistance 10 and a 15-ft. cone of 1d4 fire per level, three times a day.'),
      ('True (16th)', 3, 'Elemental form: a Huge fire elemental for an hour per level, once a day.'),
      ('Manifestation (20th)', 2, 'Fire resistance 30 and a free Enlarge, Extend, Silent or Still Spell on fire spells.')],
     '''
4 | Flame Curse | The target becomes vulnerable to fire (+50% damage) until your next turn, no save; longer at 8th and 16th. Hex, then fireball. | lvl=2; db=Flame Spirit
3 | Fire Nimbus | Will or the target glows (no concealment or invisibility) and takes –2 on saves against fire for rounds equal to your level. | lvl=2; db=Flame Spirit
3 | Cinder Dance | +10 ft. speed; Nimble Moves at 5th and Acrobatic Steps at 10th. | lvl=2; db=Flame Spirit
2 | Ward of Flames | The next melee attacker takes 1d6 + 1 per 2 levels fire. | lvl=2; db=Flame Spirit
2 | Gaze of Flames | See through fire and smoke; clairvoyance through flames from 7th. | lvl=2; db=Flame Spirit
'''),
    ('Stone Spirit', 3,
     'Earth and acid: stoneskin as spirit magic, a slowing curse and DR.',
     [('Spirit magic', 3, 'magic stone, stone call, meld into stone, wall of stone, [[Stoneskin]], stone tell, statue, repel metal and stone, '
                          'clashing rocks. Stoneskin at 9th and wall of stone at 7th through spirit magic.'),
      ('Spirit animal', 4, 'DR 5/adamantine: the toughest spirit animal.'),
      ('Spirit ability', 3, 'Touch of acid: melee touch, 1d6 acid + 1 per 2 levels, 3 + Cha a day. Corrosive weapons at 11th.'),
      ('Greater (8th)', 3, 'Body of earth: DR 2/adamantine (rising) and a 10-ft. stone burst of 1d6 per 2 levels, three times a day.'),
      ('True (16th)', 3, 'Elemental form: a Huge earth elemental for an hour per level, once a day.'),
      ('Manifestation (20th)', 2, 'Acid resistance 30 and a free Enlarge, Extend, Silent or Still Spell on acid and earth spells.')],
     '''
4 | Lodestone | Will or the target is treated as carrying a heavier load (slowed, lower Dex to AC) for rounds equal to your level. | lvl=2; db=Stone Spirit
3 | Ward of Stone | The next melee hit meets DR 5/adamantine (more hits at 8th and 16th). | lvl=2; db=Stone Spirit
3 | Stone Stability | +4 CMD against bull rush and trip; Improved Trip at 5th and Greater Trip at 10th with no prerequisites. | lvl=2; db=Stone Spirit
2 | Metal Curse | –2 AC (rising) against metal weapons until your next turn. | lvl=2; db=Stone Spirit
2 | Crystal Sight | See through stone and earth for rounds equal to your level. | lvl=2; db=Stone Spirit
'''),
    ('Frost Spirit', 3,
     'Cold blasting and slowing curses, with a beast form at 16th.',
     [('Spirit magic', 3, 'frostbite, elemental touch (cold), elemental aura (cold), [[Ice Storm]], summon monster V (ice elementals), freezing '
                          'sphere, ice body, polar ray, mass icy prison.'),
      ('Spirit animal', 2, 'Resistance 5 to cold and electricity.'),
      ('Spirit ability', 3, 'Ice splinter: a 30-ft. ranged touch for 1d6 + 1 per 2 levels, 3 + Cha a day. Frost weapons at 11th.'),
      ('Greater (8th)', 4, 'Frigid blast: cold resistance 10 and a 20-ft. burst at 30 ft. for 1d6 cold per level (Reflex half), three times a day. '
                           'The best greater blast.'),
      ('True (16th)', 3, 'Guardian of the north: beast shape IV as a dire bear, dire tiger, mastodon or woolly rhinoceros for an hour per level.'),
      ('Manifestation (20th)', 2, 'Immunity to cold and a free Enlarge, Extend, Silent or Still Spell on cold spells.')],
     '''
4 | Sluggish | Fort or the target's speed is halved for rounds equal to your level. Once a day per target. | lvl=2; db=Frost Spirit
3 | Hypothermia | Fort or fatigued for 2 rounds (longer at 8th and 16th). | lvl=2; db=Frost Spirit
2 | Biting Frost | 1d6 nonlethal a round until a Fort save, up to Cha rounds. | lvl=2; db=Frost Spirit
2 | Tundra Dweller | Cold resistance 10 for Cha rounds. | lvl=2; db=Frost Spirit
1 | Wilds-Attuned | Animal Affinity and +4 Knowledge (nature) in the cold. | lvl=2; db=Frost Spirit
'''),
    ('Wood Spirit', 3,
     'Barkskin, a staggering curse, air walk near trees and black tentacles from the ground.',
     [('Spirit magic', 3, 'shillelagh, barkskin, minor creation (wood), thorn body, tree stride, ironwood, transmute metal to wood, changestaff, '
                          'wooden phalanx.'),
      ('Spirit animal', 2, 'Freeze: looks like a carving when still.'),
      ('Spirit ability', 3, 'Tree limb: swift action, a 1d8 slam until your next turn (reach +5 ft. at 8th, two slams at 16th), 3 + Cha a day.'),
      ('Greater (8th)', 4, 'Bloody roots: black tentacles centred on you that spare you and your allies, for 3 + Cha rounds a day.'),
      ('True (16th)', 3, 'Tree form: plant shape III for an hour per level, once a day.'),
      ('Manifestation (20th)', 3, 'Plant for spells, +4 natural armor and immunity to paralysis, poison, polymorph, sleep and stun.')],
     '''
4 | Hex of Lignification | Fort or staggered (with hardness 5) for 2 rounds. Once a day per target. | lvl=2; db=Wood Spirit
3 | Verdant Path | Woodland stride; air walk at will within 10 ft. of a tree from 8th. | lvl=2; db=Wood Spirit
2 | Spines and Brambles | Cha squares of light undergrowth you pass freely. | lvl=2; db=Wood Spirit
2 | Whispering Leaves | Whispering wind through trees; listen through them at 8th. | lvl=2; db=Wood Spirit
1 | Nature's Gifts | A goodberry-style hex that restores only Cha hit points a day. | lvl=2; db=Wood Spirit
'''),
    ('Ancestors Spirit', 3,
     'A support spirit: +2 on an ally\'s next roll, spiritual weapon and ally as spirit magic, a summoned magic weapon.',
     [('Spirit magic', 3, 'unseen servant, [[Spiritual Weapon]], [[Heroism]], [[Spiritual Ally]], telekinesis, greater heroism, ethereal jaunt, '
                          'vision, astral projection.'),
      ('Spirit animal', 1, 'Bonus languages equal to your Cha bonus.'),
      ('Spirit ability', 3, 'Ancestor\'s council: standard action, an ally within 30 ft. gets +2 on one roll before your next turn. 3 + Cha a day.'),
      ('Greater (8th)', 3, 'Ancestral weapon: summon a +1 simple or martial weapon you are proficient with (+2 at 15th, +3 at 19th, ghost touch at '
                           '11th) for minutes equal to your level.'),
      ('True (16th)', 3, 'Ancestral guardian: planar ally once a day without the casting, though it still asks for payment.'),
      ('Manifestation (20th)', 3, 'Cha to Will, blindsense 60 ft., +4 caster level on divinations, astral projection once a day.')],
     '''
4 | Wisdom of the Ages | Wis in place of Int on all Int-based skills. The same as the Lore spirit's benefit of wisdom. | lvl=2; db=Ancestors Spirit
3 | Ancestral Blessing | +1 competence on an ally's attack and damage until it hits (+2 at 8th, +3 at 16th). One at a time. | lvl=2; db=Ancestors Spirit
3 | Might of the Fallen | Cure 1 point of ability damage (1d4 from 7th) by touch. Once a day per creature. | lvl=2; db=Ancestors Spirit
2 | Ghost Blade | Ghost touch on all your weapons for Cha bonus rounds. | lvl=2; db=Ancestors Spirit
2 | Intercessor | One speak with dead question per corpse. | lvl=2; db=Ancestors Spirit
'''),
    ('Tribe Spirit', 3,
     'A teamwork spirit: hand out a teamwork feat to the party, and remove conditions by touch.',
     [('Spirit magic', 3, '[[Bless]], shield other, create food and water, spiritual ally, life bubble, battlemind link, vision, discern location, '
                          'mass heal.'),
      ('Spirit animal', 1, '+1 on its aid another bonus.'),
      ('Spirit ability', 4, 'Tribal cooperation: a teamwork feat as a bonus feat, and grant one of your teamwork feats to allies within 30 ft. for 3 '
                            'rounds + 1 per 2 levels, 3 + Cha a day. Outflank or Precise Strike for the whole party.'),
      ('Greater (8th)', 3, 'Tribal bond: a telepathic bond among half your level in allies each day.'),
      ('True (16th)', 3, 'Guardian of the tribe: cast harmless touch spells on bonded allies within 30 ft., Cha times a day; constant status.'),
      ('Manifestation (20th)', 3, 'Cha on all saves, immunity to compulsion, and a breath of life at any range once a day.')],
     '''
4 | Touch of Succor | Remove fatigued, shaken or sickened by touch (confused and frightened at 8th; dazed, nauseated and panicked at 12th), level times a day. | lvl=2; db=Tribe Spirit
3 | Curse of Isolation | Will or no flanking, aid another or morale bonuses for rounds equal to your level. Against a war band. | lvl=2; db=Tribe Spirit
3 | Steadfast Example | An ally uses your Will save on its next Will save. | lvl=2; db=Tribe Spirit
3 | Curse of Faltering | Immediate action: a foe threatening a critical rerolls the attack with a –Cha penalty (Will negates). | lvl=2; db=Tribe Spirit
2 | Threatening Coordination Hex | Squares next to your allies become difficult terrain for the target. | lvl=2; db=Tribe Spirit
'''),
    ('Mammoth Spirit', 3,
     'A big-body melee spirit: Strength, a dazing smash and a megafauna companion at 16th.',
     [('Spirit magic', 3, '[[Enlarge Person]], bull\'s strength, rage, stoneskin, beast shape III, tar pool, summon nature\'s ally VII, frightful '
                          'aspect, polar midnight.'),
      ('Spirit animal', 2, '+2 Strength.'),
      ('Spirit ability', 3, 'Powerful smash: an unarmed strike as if with Improved Unarmed Strike; on a hit, Fort (DC 10 + 1/2 level + Cha) or '
                            'dazed for a round. 3 + Cha a day.'),
      ('Greater (8th)', 4, 'Strength of the beast: +2 enhancement to Str, +4 at 14th, +6 at 20th (wandering: +4 at 18th).'),
      ('True (16th)', 4, 'Megafauna companion: your spirit animal becomes a megafauna animal companion at your shaman level.'),
      ('Manifestation (20th)', 2, 'Beast shape IV into a megafauna or elephant, at will and permanent.')],
     '''
4 | Phantom Stampede | No save: –4 CMD against bull rush, overrun and trip, and –4 on concentration, for rounds equal to your level. | lvl=2; db=Mammoth Spirit
3 | Mammoth's Hide | +2 enhancement to natural armor and cold resistance 5 for 10 minutes (+3 at 9th, +4 at 15th), 3 + Cha a day. | lvl=2; db=Mammoth Spirit
3 | Burden of the Beast | Works as the stone spirit's lodestone hex. | lvl=2; db=Mammoth Spirit
2 | Thunder Foot | Your level as BAB for overrun; Improved Overrun at 7th, Greater Overrun at 11th. | lvl=2; db=Mammoth Spirit
1 | Primal Speaker | Speak with megafauna; charm one at 10th. | lvl=2; db=Mammoth Spirit
'''),
    ('Dark Tapestry Spirit', 3,
     'A horror villain\'s spirit: black tentacles, feeblemind and insanity as spirit magic and a confusing whisper.',
     [('Spirit magic', 3, '[[Entropic Shield]], contact entity I, contact entity II, [[Black Tentacles]], contact entity III, feeblemind, contact '
                          'entity IV, insanity, interplanetary teleport. Strong at 4th, 6th and 8th, filler between.'),
      ('Spirit animal', 3, 'A swim or climb speed, and +5 ft. reach on a natural weapon (or a tentacle).'),
      ('Spirit ability', 3, 'Touch of the void: melee touch, 1d6 cold + 1 per 2 levels; from 10th, touch and weapon hits fatigue (Fort). 3 + Cha a day.'),
      ('Greater (8th)', 2, 'Horrific glimpse: contact other plane once a day, risking Int and Cha 8 for five weeks, then a phantasmal killer with '
                           'Wisdom damage.'),
      ('True (16th)', 4, 'Unbound form: greater polymorph for a minute per level a day.'),
      ('Manifestation (20th)', 3, 'DR 5/—, immunity to acid, crits and sneak attack, and shapechange once a day.')],
     '''
4 | Maddening Whispers | At will: Will or confused for 1 round (2 at 8th, 3 at 16th). Once a day per target. | lvl=2; db=Dark Tapestry Spirit
4 | Cloak of Darkness | +4 armor bonus as a force effect (+2 at 7th and every 4 levels), an hour per level a day. The Wind spirit's air barrier without the miss chance. | lvl=2; db=Dark Tapestry Spirit
3 | Brain Drain (Dark Tapestry) | 60 ft., Will negates, else 1d6 per 2 levels and a Knowledge check with the victim's bonus. Once a day at 1st, up to five at 20th. | lvl=2; db=Dark Tapestry Spirit
3 | Alien Summons | One summoned or called creature gains the advanced template and immunity to crits and precision damage. | lvl=2; db=Dark Tapestry Spirit
2 | Pierce the Veil | Darkvision 30 ft.; see through any darkness at 8th. | lvl=2; db=Dark Tapestry Spirit
'''),
]


def spirits(g, ask):
    c = g.chapter('Spirits', 'All 17 spirits: spirit magic, spirit animal, abilities, manifestation and every spirit hex', key='spirits')
    c.bottom('Your spirit is for life and picks most of your hexes, so take it for its hexes and spirit magic first. [[Lore Spirit|Lore]] '
             '(arcane enlightenment and confusion curse), [[Life Spirit|Life]] (channel, enhanced cures, heal as spirit magic) and [[Heavens Spirit|'
             'Heavens]] (enveloping void, stardust and the best manifestation) are the strongest. [[Battle Spirit|Battle]] leads a melee shaman, '
             '[[Nature Spirit|Nature]] a summoner, [[Bones Spirit|Bones]] a necromancer, and [[Slums Spirit|Slums]] an enchanter. The wandering '
             'spirit (4th) fills the gaps each morning.')
    c.table(['Every spirit gives', 'When', 'What it means'], [
        ['Spirit magic', '1st', 'Nine spells, one per level. You can cast any of them in your spirit magic slot of that level (one a day per level you '
                                'can cast), without preparing them. The wandering spirit adds its list too.'],
        ['Hexes', '2nd', 'Five or so hexes only your spirit offers, beside the general hexes in [[ch:hexes]]. A wandering spirit\'s hexes are open to '
                         'your wandering hex only.'],
        ['Spirit animal bonus', '1st', 'A trait for your spirit animal (natural armor, blur, DR). Main spirit only.'],
        ['Spirit ability', '1st', 'Usually a touch or debuff used 3 + Cha times a day. Also from your wandering spirit at 4th.'],
        ['Greater ability', '8th', 'Often a resistance and a blast three times a day. Wandering spirit: 12th.'],
        ['True ability', '16th', 'A form (elemental body IV, plant shape III) or a big upgrade. Wandering spirit: 20th.'],
        ['Manifestation', '20th', 'Main spirit only: your capstone.'],
    ], [0.2, 0.1, 0.7], small=False)
    rows = '\n'.join(f'{r} | {name} | {verdict} | lvl=1' for name, r, verdict, parts, hexes in SPIRITS)
    c.rated('spirit', rows, title='The 17 spirits at a glance', sort=True)
    c.p(f'The Dark Tapestry spirit is printed for NPC villains; see Ask Your GM #{ask["dark"]}. Spirit hex ratings assume you took the spirit as your '
        'main spirit; as a wandering hex, prefer the ones that work without a build (fluid magic, enhanced cures, air barrier, arcane enlightenment).',
        'small')
    for name, r, verdict, parts, hexes in SPIRITS:
        short = name.replace(' Spirit', '')
        c.h(f'{short} spirit ({r})')
        c.table(['Part', 'Rating', 'What you get'], [[p, str(pr), note] for p, pr, note in parts], [0.2, 0.08, 0.72])
        c.rated('spirit-hex', hexes, title=f'{short} spirit hexes')
    c.h('Spirit variants in the reference files')
    c.p('The Life spirit\'s record also prints the Restoration variant (Healer\'s Handbook): remove sickness replaces the 1st-level spirit magic spell, '
        'shell of succor (temporary hit points, 1 + Cha a day) and spirit boost (extra healing becomes temporary hit points) replace curse of suffering '
        'and deny succor, and spirit of life (your spirit animal stores a cure spell and casts stabilize at will) replaces quick healing. It suits a '
        'pure healer. No other spirit variant is in the reference files, so others are left out.', 'small')
