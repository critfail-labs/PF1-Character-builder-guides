"""Barbarian tome: every rage power, rated, grouped as builder-ref groups them (the category in each record's AoN link).

Ratings are for the Unchained barbarian wherever both lists print a power (the Unchained text is summarised, the Core change noted);
powers printed only on the Core list are rated for a Core barbarian. Which list prints each power and the earliest level are read from
builder-ref at build time (powers.mark_lists). Every summary was written from the power's text in builder-ref.
"""

GROUPS = [
    ('stance', 'Stances (Unchained)', 'Taking a stance is a move action, only one can be active, and it lasts until the rage ends or you change it. '
     'Powerful stance is the default for damage. The accuracy, guarded and reckless lines build on their stance.', '''
5 | Powerful Stance | +1 on melee and thrown weapon damage, +1 more every 4 levels (+6 at 20th). The default stance for any damage dealer. |
4 | Accurate Stance | +1 competence on melee and thrown attack rolls, +1 every 4 levels. Opens deadly, sharpened and lethal accuracy. |
4 | Guarded Stance | +1 dodge AC for the whole rage, +1 every 4 levels. Core: a move action for Con rounds, +1 per 6 levels, melee only. Opens reflexive dodge and protect vitals. |
4 | Knockdown Stance | Once a round, a trip in place of a melee attack, with no attack of opportunity. The Core knockdown is once per rage but adds Str damage. |
4 | Strength Stance | +1 competence on combat maneuver checks and CMD, +1 every 4 levels, and +8 on Str checks to lift, push or break. For a maneuver barbarian. |
3 | Reckless Stance | +1 attack for –1 AC, both growing every 4 levels. Close to the Core reckless abandon, as a stance. Opens inspire ferocity. |
3 | Regenerative Stance | 4th. At the start of each turn, regain 1 temporary hit point per 4 levels, up to your rage maximum. Long fights only. |
3 | Elemental Stance | 4th. +1 energy damage on melee attacks, 1d6 at 8th, and 1d10 to 3d10 more on critical hits at 12th. Weaker than powerful stance. |
3 | Calm Stance | Keep only the temporary hit points but drop all rage penalties: use skills, read scrolls, concentrate. Opens perfect clarity. |
2 | Taunting Stance | 12th. Foes get +4 attack and damage against you, but every attack provokes from you first. Pays off only with Combat Reflexes and reach (not prerequisites). |
'''),
    ('offensive', 'Offensive rage powers', 'Damage, accuracy, fear and combat maneuvers. Intimidating glare, knockback and the accuracy line are '
     'the Unchained stars; powerful blow, surprise accuracy, strength surge and reckless abandon are their Core equivalents.', '''
5 | Intimidating Glare | Unchained: Str instead of Cha on Intimidate to demoralize, a move action against an adjacent foe, and it stays shaken for the rest of your rage. Core: a move action, shaken 1d4 rounds. |
4 | Knockback | Once a round, a bull rush in place of a melee attack at full CMB, dealing Str damage and pushing the foe. No attack of opportunity. |
4 | Terrifying Howl | 8th, needs intimidating glare. A standard action: every foe within 30 ft. you have shaken saves or is panicked 1d4+1 rounds. |
4 | Reckless Abandon | Core only. Trade AC for attack: +1 attack for –1 AC, both growing every 4 levels. |
3 | Sharpened Accuracy | 8th. In accurate stance, ignore concealment miss chances (total concealment counts as concealment) and cover short of total. Core: with surprise accuracy only. |
3 | Deadly Accuracy | 4th. In accurate stance, double the stance bonus on critical confirmation rolls. Core: with surprise accuracy only. |
3 | Lethal Accuracy | 16th, needs deadly accuracy. In accurate stance, +1 critical multiplier. |
3 | Bleeding Blow | 8th. In powerful stance, once a round, bleed equal to half the stance\'s damage bonus, through DR. Core: with powerful blow. |
3 | Mighty Swing | 12th. Automatically confirm a critical threat, once a day (Core: once per rage). |
3 | Quick Reflexes | One more attack of opportunity each round. Take Combat Reflexes first if you build around reach. |
3 | Unexpected Strike | 8th. An attack of opportunity against a foe that moves into your reach, when no other foe threatens you. Core: once per rage. |
3 | Witch Hunter | Needs superstition. +1 damage against creatures with spells or spell-like abilities, +1 every 4 levels. Unchained: a critical hit also suppresses one buff on the foe for a round. |
3 | Strength Surge | Core only. Once per rage, add your barbarian level to one Str check, combat maneuver check or CMD. A huge one-shot maneuver bonus. |
3 | Come and Get Me | Core only, 12th. Foes get +4 attack and damage on you, but each attack provokes from you first. Taunting stance is the Unchained stance that does the same job. |
3 | Animal Fury | A bite (1d4) at full Str as a primary attack with no weapons, or at –5 with half Str in a full attack with weapons. Opens the bite powers. |
3 | Furious Barrage | 4th, needs furious draw. Rapid Shot with thrown weapons, without its prerequisites. |
3 | Hurling Charge | 6th. Throw a weapon during a charge and still attack at the end. For a thrower. |
3 | Elemental Rage, Lesser | Core only, 4th. Once per rage, a swift action: +1d6 energy damage on melee attacks for 1 round. |
3 | Elemental Rage | Core only, 8th. +1d6 energy damage on every melee attack while raging. The Core barbarian\'s best damage power. |
3 | Elemental Rage, Greater | Core only, 12th. +1d10 to 3d10 energy damage on melee critical hits. |
3 | Savage Dirty Trick | Core only, 6th. Once a round, a dirty trick in place of a melee attack, with Str damage and a Fortitude save for a longer penalty. |
3 | Spell Sunder | Core only, 6th. Once per rage, sunder an ongoing spell effect with a combat maneuver check. A dispel for a class with no magic. |
3 | Ferocious Trample | 8th. While mounted and raging, your mount tramples (Reflex half). For the mounted fury. |
3 | Ferocious Trample, Greater | 12th. The trample affects creatures up to the mount\'s size, and a free overrun follows a failed save. |
3 | Summer Rage | A creature in your reach is fatigued unless it saves (then immune for a day). One season-themed power only. |
3 | Brawler | Count as having Improved Unarmed Strike while raging, or d6 unarmed damage if you already do. |
3 | Brawler, Greater | Needs brawler. Count as having Two-Weapon Fighting with unarmed strikes while raging. |
2 | Powerful Blow | Core only. Once per rage, +1 damage on one roll, +1 every 4 levels. Weak. Powerful stance is the Unchained stance that does the same job. |
2 | Surprise Accuracy | Core only. Once per rage, +1 morale on one attack roll, +1 every 4 levels. Accurate stance is the Unchained stance that does the same job. |
2 | Knockdown | Core only. Once per rage, a trip in place of a melee attack that deals Str damage. Knockdown stance is the Unchained stance that does the same job. |
2 | Crippling Blow | 8th. Once a day, 1 point of Str or Dex damage on a hit, +1 every 4 levels. Core: in place of powerful blow\'s damage. |
2 | Smasher | Ignore 1 point of hardness per level when you sunder or hit an unattended object. Core: ignore all hardness once per rage. |
2 | Ground Breaker | 6th. A full-round action to make the floor around you difficult terrain and knock adjacent creatures prone (DC 15 Reflex). Core: once per rage, standard action. |
2 | Ground Breaker, Greater | 8th, up to three times. +5 ft. radius for ground breaker each time. |
2 | Overbearing Advance | Str damage when you overrun a foe. |
2 | Overbearing Onslaught | 6th. Overrun several foes a round at –2 each after the first. |
2 | Body Bludgeon | 10th. Use a pinned smaller foe as a two-handed improvised weapon. |
2 | Erratic Charge | Move 5 ft. in any direction before a charge against a foe 20 ft. away. |
2 | Erratic Charge, Greater | 8th. Move 10 ft. before the charge. |
2 | Two-Fanged Pounce | Attack once with each of two daggers, kukris or punching daggers on a charge, at –2 AC and no charge bonus. |
2 | Furious Draw | Count as having Quick Draw. For a thrower. |
2 | Savage Hurl | +1 on thrown attacks that use Dex, more with very high Str. |
2 | Hurling, Lesser | A full-round action to hurl a big object as an improvised ranged weapon (falling object damage + Str). |
2 | Hurling | 8th. Hurling range 20 ft. or one size larger. |
2 | Hurling, Greater | 12th. Hurling range 30 ft. or two sizes larger. |
2 | Hissing Rage | Once an hour, spit poison at an adjacent foe (touch attack) or add it to a bite. |
2 | Sunder Enchantment | 8th, needs spell sunder (Core only). A sundered magic item stops working for a round or more. |
2 | Autumn Rage | +2 to reposition, trip and critical confirmation rolls. One season-themed power only. |
2 | Winter Rage | A standard action: a 20-ft. cone of snowy air that halves movement through it. One season-themed power only. |
2 | Shove Aside | Unchained. Charge past one ally that isn\'t next to the target. |
2 | Shove Aside, Greater | Unchained, 8th. Charge past any number of allies. |
2 | Battle Roar | Core only, 6th. A demoralize from intimidating glare also deals 1d6 sonic damage. |
2 | Greater Animal Fury | Core only. Your animal fury bite deals damage as one size larger. |
2 | Penetrating Bite | Core only, 4th. Your animal fury bite counts as magic, then cold iron, silver and chaotic for DR. |
2 | Savage Jaw | Core only. Once per rage, grab with your animal fury bite. |
2 | Bloody Bite | Core only, half-orcs. Your bite adds 1d6 bleed. |
2 | Feasting Bite | Core only, half-orcs. Heal half the damage when you confirm a critical with your bite. |
2 | Raging Grappler | Core only. Deal grapple damage when you start a grapple. |
2 | Impelling Disarm | Core only, 4th. Once per rage, a disarm that flings the weapon at the foe or another enemy. |
2 | Fierce Fortitude | Core only (a skald power). +4 on saves against disease and poison. |
2 | Bloody Fist | Core only, 12th. A critical with a natural attack or unarmed strike can rip out an organ (Fortitude save or more damage). |
2 | Boar\'s Charge | Core only, 12th. A gore on a charge is always a critical threat. |
2 | Disemboweling Tusks | Core only, 10th. A gore critical adds 1d4 Con damage. |
2 | Linnorm Death Curse, Crag | Core only, 4th. +1 fire damage on melee attacks, and whoever drops you is cursed (Will negates). |
2 | Linnorm Death Curse, Fjord | Core only, 4th. +1 cold damage, and a drowning curse on whoever drops you. |
2 | Linnorm Death Curse, Ice | Core only, 4th. +1 cold damage, and a cold vulnerability curse on whoever drops you. |
2 | Linnorm Death Curse, Taiga | Core only, 4th. +1 electricity damage, and a curse on whoever drops you. |
2 | Linnorm Death Curse, Tarn | Core only, 4th. +1 acid damage, and a curse of death on whoever drops you. |
2 | Linnorm Death Curse, Cairn | Core only, 8th. +1 negative energy damage, and a curse of decay on whoever drops you. |
2 | Linnorm Death Curse, Tor | Core only, 8th. +1 fire damage, and a boiling blood curse on whoever drops you. |
1 | Gearbreaker | Core only, needs smasher. Ignore hardness equal to your level against constructs. |
1 | Viper\'s Kiss | Core only. Hold an ingested poison in your mouth. Opens viper\'s breath. |
1 | Viper\'s Breath | Core only. Spray a held poison in a 15-ft. cone. |
1 | Enhance Venom | Core only. Add Con to the DC of poison from viper\'s kiss or breath. |
1 | Armor Ripper | Core only. +2 to sunder with natural attacks. |
2 | Auspicious Mark | Core only. Once per rage, a swift action that costs 2 rounds of rage: +1d6 on a d20 roll you have just made. |
1 | Breathtaker | Core only. Foes holding their breath lose rounds of breath when you hit them. |
'''),
    ('defensive', 'Defensive rage powers', 'Saves, damage reduction and staying alive. Superstition is the barbarian\'s best defense; increased '
     'damage reduction and internal fortitude come next.', '''
5 | Superstition | Unchained: +2 competence on saves against spells and spell-like abilities, +1 every 4 levels, stacking with rage. Allies\' spells need a save too. Core: a morale bonus (it doesn\'t stack with other morale) that also covers supernatural abilities. |
4 | Increased Damage Reduction | 8th, up to three times. +2 DR/— while raging (Core: +1). Not with the invulnerable rager (official FAQ). |
4 | Internal Fortitude | 8th. Immune to sickened and nauseated. |
3 | Clear Mind | 8th. When you fail a Will save, save again at the end of your next turn. Core: once per rage, an immediate reroll. |
3 | Fearless Rage | 12th. Immune to shaken and frightened (not panicked). |
3 | Flesh Wound | 10th. Once a day, a Fortitude save (DC the damage) to take no damage from an attack, or half as nonlethal on a failure. Core: once per rage, half on a success. |
3 | Guarded Life | Below 0 hit points, convert 1 damage per level to nonlethal, and stabilize. |
3 | Renewed Vigor | 4th. Once a day, a standard action to heal 1d8 + Con, +1d8 every 4 levels after 4th. |
3 | Renewed Vitality | 4th. Ignore 1 point of ability penalty or damage per 2 levels while raging, and from 6th 1 negative level per 4 levels. |
3 | Energy Resistance | Resistance to one energy type equal to half your level, and protection from energy against it from 8th. More than once, each for a new type. |
3 | Energy Absorption | 12th. Once a day, absorb one attack of your resisted energy type and add half its damage to your temporary hit points. |
3 | Reflexive Dodge | 6th. In guarded stance, add its dodge bonus to Reflex saves. Core: with rolling dodge. |
3 | Ghost Rager | 6th. Full damage to incorporeal creatures, and +3 morale bonus to touch AC (rising). |
3 | Unrestrained Rage | 12th. Immune to paralysis, and you can start raging as an immediate action when targeted by it. |
3 | Rolling Dodge | Core only. A move action: +1 dodge AC against ranged attacks for Con rounds, +1 every 6 levels. |
3 | Deathless Frenzy | Core only, 12th. Ignore being at 0 or fewer hit points, even death, for 1 round. |
2 | Guarded Life, Greater | 6th. Convert 1 more point per level to nonlethal with guarded life. |
2 | Eater of Magic | 10th. Temporary hit points when you save against a spell or ability. Core: once per rage, reroll a failed save. |
2 | Protect Vitals | Unchained, 8th. In guarded stance, +4 AC against critical confirmation rolls. |
2 | Good for What Ails You | Drink alcohol to save again against blinded, confused, nauseated, shaken and more. |
2 | Inured to the Dead | 4th. Once per rage, reroll a failed save against an undead\'s effect. |
2 | Spring Rage | Ignore ageing penalties and the penalties of negative levels while raging. One season-themed power only. |
2 | Liquid Courage | +1 on saves against mind-affecting effects per drink this rage (up to +1 per 4 levels). |
2 | Staggering Drunk | +1 dodge AC against attacks of opportunity per drink this rage (up to +1 per 4 levels). |
2 | Energy Resistance, Greater | Core only, 8th. Once per rage, halve one energy attack before your resistance. |
2 | Regenerative Vigor | Core only, 6th. Fast healing 1 per 6 levels after you use renewed vigor. |
2 | Renewed Life | Core only, 6th. Ignore negative levels while raging, and try to remove them when the rage ends. |
1 | Spiritual Awareness | Your trap sense dodge bonus also applies against incorporeal creatures. Needs trap sense (danger sense counts). |
1 | Feast of Blood | Core only, 14th. Eat a ripped-out organ to heal and gain a benefit. Needs bloody fist. |
'''),
    ('misc', 'Movement, senses and other rage powers', 'Speed, vision, mounts and companions, drinking and the clarity line. Swift foot, the '
     'raging climber, leaper and swimmer and the senses are cheap and useful; the mount powers make a mounted fury.', '''
4 | Swift Foot | Unchained: +10 ft. base speed while raging, up to three times. Core: +5 ft. Opens sprint. |
4 | No Escape | Unchained: an immediate action to follow a withdrawing adjacent foe at up to double speed, every time. Core: once per rage. |
3 | Sprint | 4th, needs swift foot. Add half your speed when you run or charge. Core: once per rage, run 6 times or charge 3 times your speed. |
3 | Raging Leaper | Unchained: +8 on Acrobatics to jump, always a running start, and half falling damage. Core: + level on jumps. |
3 | Raging Climber | Unchained: a climb speed of half your base speed and +8 on Climb. Core: + level on Climb. |
3 | Raging Swimmer | Unchained: a swim speed of half your base speed and +8 on Swim. Core: + level on Swim. |
3 | Scent | The scent ability while raging. |
3 | Night Vision | Darkvision 60 ft. (or +60 ft.). Needs low-light vision or darkvision from your race, or the low-light vision power. |
3 | Primal Scent | 8th, needs scent. +1/2 level on tracking by scent and on Perception to pinpoint unseen creatures. |
3 | Ferocious Mount | Your mount rages with you (greater and mighty rage too) for 1 more round of rage a round. |
3 | Ferocious Mount, Greater | 8th. Your mount shares your constant rage powers. |
3 | Spirit Steed | 6th, needs ferocious mount. Your mount gets DR/magic equal to half your level and magic natural attacks. |
3 | Inspire Ferocity | Needs reckless stance. Allies within 30 ft. share its attack bonus and AC penalty. Core: with reckless abandon, Cha rounds. |
3 | Disruptive | 8th, needs superstition. The Disruptive feat while raging: casting defensively near you is harder. |
3 | Moment of Clarity | Core only. Once per rage, a swift action: no rage benefits or penalties for 1 round. The rage prophet needs it. |
3 | Bestial Leaper | Core only, 6th, needs raging leaper. Move and attack with a standard action at any point of the move. |
3 | Raging Flier | Core only (a skald power), 6th, needs raging leaper. Once per rage, fly your base speed as a move action or during a charge. |
3 | Spellbreaker | Core only, 12th, needs disruptive. The Spellbreaker feat while raging: casters who fail to cast defensively near you provoke. |
3 | Savage Intuition | Core only. Rage automatically at the start of combat, even when surprised. |
3 | Fueled by Vengeance | Core only, 6th. Gain a round of rage when you hit a foe that damaged you since your last turn. |
3 | Ferocious Beast | Core only. Your animal companion rages with you, for 1 or 2 more rounds of rage a round. For the mad dog. |
3 | Ferocious Beast, Greater | Core only, 8th. Your companion shares your constant rage powers. |
2 | Low-Light Vision | Low-light vision while raging. Mainly the gate to night vision. |
2 | Perfect Clarity | In calm stance, roll twice for miss chances and Will saves to disbelieve illusions. Core: with moment of clarity. |
2 | Roused Anger | Rage while fatigued, then be exhausted for 10 minutes. Unchained: no temporary hit points for that rage. |
2 | Boasting Taunt | 6th. A demoralize that also keeps the foe shaken until it attacks you. Easier with drinks. |
2 | Roaring Drunk | +1 Intimidate and fear DC per drink this rage (up to +1 per 4 levels). |
2 | Contagious Rage | 6th. Willing animals and magical beasts within 30 ft. gain the rage spell while you rage. |
2 | Pack Rage | 6th. Other barbarians with this power within 30 ft. can rage when you do. |
2 | Raging Whirlwind | 12th. After a melee critical, lift the target in a whirlwind (Fortitude negates). |
2 | Suffocating Grip | Choke a grappled foe instead of damaging it. |
2 | Suffocating Grip, Greater | 12th. A choked foe can\'t hold its breath. |
2 | Dissipating Rage | Fog, smoke and weather give no concealment next to you. |
2 | Eclipsing Rage | 6th. Lower the light by one step within 10 ft. |
2 | Eclipsing Rage, Greater | 10th. Lower the light by two steps within 20 ft. |
2 | Flight Response | Rage as an immediate action when you save against fear, for 3 rounds of rage. |
2 | Bestial Flyer | 6th. +10 ft. fly speed and better maneuverability. Needs a fly speed and raging flyer. |
2 | Bestial Climber | Core only, 6th, needs raging climber. A climb speed equal to your land speed. |
2 | Bestial Swimmer | Core only, 6th, needs raging swimmer. A swim speed equal to your land speed. |
2 | Energy Eruption | Core only, 16th. Once per rage, absorb an energy attack and breathe it back as a line or cone. |
2 | Ultimate Clarity | Core only (a skald power), 6th. Once per rage, see through darkness, invisibility and illusions for 1 round. |
1 | Raging Flyer | + level on Fly checks while raging. |
1 | Lizard Stride | Run or charge across water. |
1 | Master of the Deep | 8th. Command an aquatic creature. |
1 | Water Sense | Core only. Less cover for foes in water when you attack from land. |
'''),
    ('totem', 'Totem rage powers', 'Each totem is a lesser, a middle and a greater power, taken in order. A barbarian can take powers from '
     'only one totem group (official FAQ). Beast totem is the strongest; spirit, moon and chaos totems are the other good ones.', '''
5 | Beast Totem, Greater | 10th. Pounce: a full attack at the end of every charge. Claws become 1d8 (x3). The best rage power in the game for a melee barbarian. |
4 | Beast Totem, Lesser | Two primary claws (1d6) while raging. With a two-handed weapon they don\'t add attacks, but they are there when you pounce or grapple. |
4 | Beast Totem | 6th. +1 natural armor, +1 every 4 levels. A big AC boost for a class that loses AC in rage. |
4 | Spirit Totem, Lesser | Spirits make one slam a round against an adjacent foe at full BAB + Cha, for 1d4 + Cha negative energy damage. You choose the target (official FAQ). |
4 | Spirit Totem | 6th. 20% miss chance against ranged attacks and reach attacks from non-adjacent foes. |
3 | Spirit Totem, Greater | 10th. Adjacent living foes take 1d8 negative energy each turn, and the slam reaches 15 ft. |
4 | Moon Totem, Greater | 10th. Ignore concealment miss chances and treat total concealment as concealment. |
3 | Moon Totem, Lesser | Darkvision 30 ft. (or +30 ft.) while raging. |
3 | Moon Totem | 6th. +1/2 level on Perception to pinpoint unseen creatures, and unseen attackers get no bonus against you. |
3 | Chaos Totem | 6th. 25% chance to ignore critical hit and sneak attack damage, and +4 Escape Artist. |
3 | Chaos Totem, Greater | 10th. DR/lawful equal to half your level, and your weapons count as chaotic. |
2 | Chaos Totem, Lesser | +1 deflection AC against lawful creatures and +1 on saves against confusion, insanity, polymorph and lawful effects, rising with each chaos totem power. |
4 | Dragon Totem Wings | Core only, 10th. Spiritual wings: fly at your base speed while raging in medium or lighter armor. |
3 | Dragon Totem | 6th. +1 Perception and +1 morale on saves against fear, paralysis and sleep, rising with each dragon totem power. |
3 | Dragon Totem Resilience | 8th. Resistance to your dragon\'s energy equal to twice your DR/—, +2 per dragon totem power (official FAQ). |
3 | Fiend Totem, Lesser | A gore (1d8) while raging: primary alone, secondary with weapons. |
3 | Fiend Totem | 6th. Anyone who hits you in melee takes 1d6 piercing damage. |
3 | Fiend Totem, Greater | 10th. Adjacent good creatures are shaken and take 2d6 each turn, neutral ones are shaken. |
3 | Atavism Totem, Lesser | A bite, or a bigger one if you already have a bite. |
3 | Atavism Totem | 6th. Ferocity: stay conscious below 0 hit points. |
3 | Atavism Totem, Greater | 10th. Trample. |
4 | Cult Totem | 6th. An attack of opportunity against a foe in your reach that hits an ally in melee (once per creature as the text sets out). A bodyguard\'s power. |
3 | Cult Totem, Greater | 10th. When you drop to dying or dead from damage, stay up and raging until the end of your next turn. |
2 | Cult Totem, Lesser | Morale and flanking bonuses on attack go to damage instead. |
3 | Psychopomp Totem | 6th. A creature with regeneration or fast healing you hit saves or loses it for a round. |
3 | Psychopomp Totem, Greater | 10th. Blindsight 30 ft. against undead, and your weapons are ghost touch. |
2 | Psychopomp Totem, Lesser | +1 deflection AC against undead and +1 on saves against death, disease and poison, rising with each psychopomp power. |
3 | Daemon Totem | 6th. A melee critical hit gives the foe a temporary negative level. |
2 | Daemon Totem, Lesser | +2 on saves against acid, death, disease and poison, rising with each daemon totem power. |
2 | Daemon Totem, Greater | 10th. Heal 5 (or gain 5 temporary hit points) when you kill a worthy intelligent foe. |
3 | Spire Totem, Greater | 10th. Allies within 30 ft. get +2 morale on Will and roll twice against fear. |
2 | Spire Totem, Lesser | +1 morale on attacks against a creature that attacked one of your allies last round. |
2 | Spire Totem | 6th. No penalty for nonlethal damage with weapons, and +1/2 level on nonlethal damage. |
3 | Tyrant Totem | 8th. Start a grapple as a free action when you hit with your bite. |
3 | Tyrant Totem, Greater | 12th. Swallow whole. |
2 | Tyrant Totem, Lesser | Your bite deals damage as one size larger. Needs animal fury or a racial bite. |
3 | World Serpent Spirit | 6th. Your weapons count as every alignment for DR, and better saves against alignment effects, outsiders and aberrations. |
3 | World Serpent Totem Unity | 10th. Double your fast movement bonus, can\'t be knocked prone, and more AC against outsider and aberration criticals. |
2 | World Serpent Totem | +1 insight AC against outsiders and aberrations, rising with each world serpent power. |
3 | Sun Totem, Greater | 10th. Fire resistance 20, a flame halo that burns grapplers and touch attackers, and +1d6 fire on natural and unarmed attacks. |
2 | Sun Totem, Lesser | Immune to heat, and fire resistance 5 while raging. |
2 | Sun Totem | 6th. Fire resistance 10, and +10 ft. speed after touching open flame. |
3 | Celestial Totem, Lesser | Core only. Extra healing from spells and other magical healing. |
2 | Celestial Totem | Core only, 8th. A daylight halo with invisibility purge against nongood creatures. |
3 | Celestial Totem, Greater | Core only, 12th. Spell resistance against evil spells and +2 on saves against evil creatures. |
2 | Hive Totem | 4th, needs animal fury. Half damage from vermin swarms, and bonuses against bull rush, drag and trip. |
2 | Hive Totem Resilience | 6th. No damage from vermin swarms, and better grappling. |
2 | Hive Totem Toxicity | 8th. A bigger, more accurate bite and a Con poison once per rage. |
2 | Ancestor Totem, Lesser | +2 insight on one skill you can use while raging. |
2 | Ancestor Totem | 6th. +4 on the skill, and any skill can be chosen and used while raging. |
2 | Ancestor Totem, Greater | 10th. +6 on the skill, and once per rage a reroll. |
2 | Elemental Totem, Lesser | Core only. +1 on saves against one element\'s spells, and the gate to its totem powers below. |
2 | Air Totem | Core only. Once per rage, air walk for 1 round. |
3 | Air Totem, Greater | Core only. A wind aura: concentration checks for casters next to you, –4 on ranged attacks against you, and small natural attackers flung back. |
2 | Earth Totem | Core only. Burrow 20 ft. through sand, soil or gravel. |
2 | Earth Totem, Greater | Core only. Weapons that hit you take half the damage they deal. |
2 | Fire Totem | Core only. A foe that confirms a critical on you with a slashing or piercing weapon takes fire damage. |
2 | Fire Totem, Greater | Core only. A cloud of heavy smoke around you that you can see through. |
2 | Water Totem | Core only. Breathe water while raging. |
2 | Water Totem, Greater | Core only. Tremorsense underwater, and move as with freedom of movement there. |
'''),
    ('blood', 'Blood rage powers', 'Twenty-one powers from the Advanced Class Guide, on both lists. Each blood has a lesser, a middle and a '
     'greater power; the texts give no level or order (Ask Your GM). The claws are a second set of beast totem claws for barbarians who want a '
     'different totem.', '''
4 | Abyssal Blood, Lesser | Two primary claws (1d6) while raging. |
4 | Draconic Blood, Lesser | Two primary claws (1d6) while raging. |
3 | Abyssal Blood | Once a day when you rage, grow one size larger (as enlarge person). |
2 | Abyssal Blood, Greater | Resistance 5 to acid, cold and fire while raging. |
3 | Draconic Blood | Resistance 5 to one energy type and +1 natural armor while raging. |
3 | Draconic Blood, Greater | A breath weapon once a day: 1d6 per 2 levels, Reflex half. |
3 | Elemental Blood, Lesser | Up to three times a day, a swift action: +1d6 energy damage on melee attacks for a round. |
2 | Elemental Blood | Resistance 10 to your lesser elemental blood\'s energy. |
3 | Elemental Blood, Greater | A movement mode by element: fly 60 ft. (electricity) is the prize, or +30 ft. speed (fire). |
3 | Infernal Blood, Lesser | Three times a day, a swift action: flaming on your melee attacks for a round. |
2 | Infernal Blood | Fire resistance 5 and +2 on saves against poison. |
3 | Infernal Blood, Greater | +4 on saves against enchantment and fear. |
3 | Fey Blood, Lesser | A critical hit confuses the foe for a round (Will negates). |
2 | Fey Blood | Ignore difficult terrain when you charge. |
3 | Fey Blood, Greater | Blur for a round whenever you move 10 ft. or more. |
2 | Celestial Blood, Lesser | Melee attacks count as good, and +1d6 against evil outsiders. |
2 | Celestial Blood | Resistance 5 to acid and cold. |
3 | Celestial Blood, Greater | Once per rage, reroll an ability check, skill check or save. |
2 | Undead Blood, Lesser | A charge hit shakes the foe for half your level in rounds. |
2 | Undead Blood | Your melee attacks are ghost touch. |
2 | Undead Blood, Greater | Cold resistance 10 and DR 10/— against nonlethal damage. |
'''),
    ('elemental', 'Elemental lord rage powers', 'Four powers from Planes of Power, named for the elemental lords. Strong flavour, uneven power.', '''
3 | Hidden Name 171\'s Veil | Use Stealth while raging with +1/2 level, and concealment against ranged attacks and attacks of opportunity. |
3 | Hidden Name 597\'s Curse | A 5-ft. aura: creatures that start a turn in it take a growing Str penalty (Fortitude negates). |
3 | Hidden Fire Queen\'s Pyre | Harmful effects on you run out twice as fast while you rage, and a new save against them once a day. |
2 | Hidden Name 91\'s Tide | A full-round action to pull every creature within 10 ft. closer, and once a day a free attack on each adjacent one. |
'''),
]
