"""Oracle tome: all 34 mysteries rated, the best revelations across them, and all 41 curses.

Every summary was written from the mystery's or curse's own text in builder-ref (groups oracle-mysteries and oracle-curses; dumps in
/tmp/ora/mysteries.txt, ovr.txt and curses.txt). The group's junk "Oracle Mysteries" record is not rated. A number in brackets after a
revelation is the minimum oracle level its text sets. Mystery deity lists are not used.
"""


def mysteries(g, ask):
    c = g.chapter('Mysteries and Revelations', 'All 34 mysteries, and the revelations worth a pick', key='mysteries')
    c.bottom('Pick your mystery for its revelations: they are most of what makes one oracle different from another. [[Life]] is the healer, '
             '[[Battle]] the warrior, [[Lore]] and [[Lunar]] put Charisma on your AC, [[Heavens]] and [[Time]] are the controllers, and '
             '[[Nature]] and [[Lunar]] give an animal companion at full level. Check the bonus spells too: a mystery that adds arcane spells '
             '([[Flame]], [[Heavens]], [[Dark Tapestry]]) widens a short cleric list.')
    c.table(['Every mystery gives', 'When', 'What to look for'], [
        ['Class skills', '1st', 'Four or so more class skills. Minor, but Perception, Stealth or Knowledge help a skill-light class.'],
        ['Bonus spells', '2nd, 4th ... 18th', 'One spell known at every even level, from a fixed list, never swapped. Lists with arcane spells '
                                              '(color spray, fireball, black tentacles) add what the cleric list lacks.'],
        ['Revelations', '1st, 3rd, 7th, 11th, 15th, 19th', 'Six picks from the mystery\'s list. Look for one strong 1st-level pick (an armor '
                                                           'revelation, Charisma to AC, a companion, martial weapons) and flight or a big power at 7th.'],
        ['Final revelation', '20th', 'A capstone. It can be traded for a Chronicle of Legends capstone ([[ch:class-features]]).'],
    ], [0.2, 0.24, 0.56], small=False)
    c.p('Ratings are for the mystery\'s best use; a mystery built for one role is rated higher in its Build Path. Every name links to the full '
        'mystery text, revelations included.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('mystery', f'''
5 | Life | The healer. Channel positive energy (1 + Cha a day, as a cleric of your level), enhanced cures (a cure spell heals up to your level), life link, spirit boost (overhealing becomes temporary hit points), energy body, safe curing; combat healer at 7th. Bonus spells include [[Restoration, Lesser|lesser restoration]], [[Restoration]], [[Breath of Life]] and [[Heal]]. Final: immunity to bleed, fatigue, exhaustion, nausea, negative levels and more. | lvl=1
5 | Lore | Sidestep secret puts Charisma on AC and Reflex; lore keeper puts it on every Knowledge check. Brain drain, mental acuity at 7th (+1 Int, more later), arcane archivist at 11th (cast a wizard spell from a spellbook once a day). Bonus spells include [[Tongues]], [[Legend Lore]], [[Moment of Prescience]] and [[Time Stop]]. Final: take 20 on Knowledge, and [[Wish]] once a day. | lvl=1
5 | Battle | The warrior. Skill at arms (martial weapons and heavy armor), weapon mastery (Weapon Focus, then Improved Critical at 8th and Greater Weapon Focus at 12th, no prerequisites), war sight (roll initiative twice), battlecry (+1 morale for allies), maneuver mastery, surprising charge, resiliency; combat healer at 7th, iron skin at 11th. Bonus spells include [[Enlarge Person]], [[Magic Vestment]] and [[Righteous Might]]. Final: move and full attack. | lvl=1
5 | Heavens | The controller. Awesome display: your pattern spells treat targets as having Hit Dice minus your Cha modifier, so [[Color Spray]] (a bonus spell at 2nd) works all game. Coat of many stars (+4 armor, +2 at 7th and every 4 levels, DR 5/slashing at 13th), guiding star, spray of shooting stars. Bonus spells include [[Hypnotic Pattern]], [[Rainbow Pattern]] and [[Overland Flight]]. Final: Cha to all saves, immune to fear, auto-confirm crits. | lvl=1
5 | Lunar | Prophetic armor puts Charisma on AC and Reflex, and primal companion gives a druid\'s animal companion at your full level (bear, boar, crocodile, shark, tiger or wolf). Form of the beast at 7th, gift of claw and horn, moonbeam, eye of the moon. Bonus spells include [[Rage]] and [[Aspect of the Wolf]]. Final: become a lycanthrope once a day. | lvl=1
5 | Time | Temporal celerity (roll initiative twice), time flicker at 3rd (blur, blink at 7th), speed or slow time at 7th ([[Haste]] or [[Slow]] as a spell-like ability), time hop and rewind time at 7th, erase from time. Bonus spells include [[Sands of Time]], [[Contingency]] and [[Time Stop]]. Final: [[Time Stop]] once a day. | lvl=1
4 | Nature | Nature\'s whispers puts Charisma on AC and CMD; bonded mount gives a druid\'s companion at full level (a horse or camel, or a pony or wolf if Small). Friend to the animals adds every summon nature\'s ally spell to your list. Spirit of nature, life leach at 7th, erosion touch. Bonus spells include [[Barkskin]] and [[Awaken]]. | lvl=1
4 | Dragon | Breath weapon (1d6 per two levels), presence of dragons (shaken), dragon magic (arcane spells as spell-like abilities), wings and scaled toughness (DR 10/magic) at 7th, form of the dragon. Bonus spells include [[Fly]], [[Spell Resistance]] and [[True Seeing]]. Final: immunity to your energy, paralysis and sleep. | lvl=1
4 | Flame | The blaster. Burning magic (fire spells set foes alight), fire breath (15-ft. cone, 1d4 a level), cinder dance (+10 speed; not with the lame curse), molten skin, heat aura; wings of fire and form of flame at 7th, firestorm at 11th. Bonus spells add [[Burning Hands]], [[Fireball]] and [[Fire Storm]]. Final: free metamagic on fire spells. | lvl=1
4 | Wind | Air barrier (+4 armor rising, 50% miss chance against ranged attacks at 13th), invisibility at 3rd (greater from 9th), wings of air at 7th (good, then 90 ft. perfect at 10th), thunderburst at 7th, vortex spells, lightning breath. Bonus spells include [[Gust of Wind]], [[Control Winds]] and [[Whirlwind]]. Final: free metamagic on air and electricity spells. | lvl=1
4 | Dark Tapestry | Gift of madness (confuse a foe, 3 + Cha a day; rounds equal to your level from 7th), cloak of darkness (+4 armor and Stealth), many forms at 3rd, wings of darkness at 7th (good maneuverability), brain drain. Bonus spells include [[Entropic Shield]], [[Black Tentacles]] and [[Feeblemind]]. Final: DR 5/— and [[Shapechange]] once a day. | lvl=1
4 | Ancestor | Spirit shield (+4 armor rising, 50% miss chance against ranged attacks at 13th), ancestral weapon, blood of heroes, sacred council (+2 on a d20 roll); storm of souls at 7th, spirit of the warrior at 11th (BAB equal to your level and +4 Str, Dex and Con for rounds). Bonus spells include [[Spiritual Weapon]], [[Heroism]] and [[Spiritual Ally]]. | lvl=1
4 | Bones | Armor of bones, undead servitude (Command Undead with 3 + Cha uses), bleeding wounds, death\'s touch, near death, raise the dead (summon a skeleton or zombie); soul siphon at 7th. Bonus spells include [[False Life]], [[Animate Dead]] and [[Slay Living]]. The necromancer. | lvl=1
4 | Waves | Freezing spells (a cold spell slows on a failed save), fluid nature (+4 CMD against maneuvers, Dodge at 5th), ice armor, punitive transformation at 7th (baleful polymorph, Cha times a day), water form, blizzard. Bonus spells include [[Geyser]] and [[Tsunami]]. Final: free metamagic on cold and water spells. | lvl=1
4 | Succor | The support oracle. Perfect aid (Bodyguard free and a bigger aid another bonus), pitiful foe (a foe threatens no one), shell of succor (temporary hit points), enhanced cures and spirit boost as life; curse of dampening at 7th. Bonus spells include [[Shield of Fortification]] and [[Coordinated Effort]]. | lvl=1
3 | Metal | Skill at arms, iron weapon (cold iron, then adamantine at 11th), dance of the blades, armor mastery, steel scarf, iron constitution; iron skin at 11th. Bonus spells include [[Keen Edge]] and [[Versatile Weapon]]. A battle oracle with fewer tricks. | lvl=1
3 | Shadow | Dark secrets adds shadow and darkness spells from the wizard list to your spells known; shadow armament, stealth mastery, cloak of darkness; wings of darkness and living shadow at 7th. Bonus spells include [[Invisibility]], [[Shadow Step]] and [[Shadow Walk]]. | lvl=1
3 | Stone | Acid skin, touch of acid, mighty pebble, rock throwing, stone stability; steelbreaker skin and earth glide at 7th. Bonus spells include [[Stoneskin]] and [[Wall of Stone]]. | lvl=1
3 | Intrigue | Assumed form (disguise self at will), hidden magic (Conceal Spell free), desire sight, whispered glimpses; mirrored retreat and forgotten presence at 7th, tracer touch at 11th. Bonus spells include [[Charm Person]], [[Suggestion]] and [[True Seeing]]. The spy. Final: free Silent and Still Spell. | lvl=1
3 | Occult | Ectoplasmic armor (+4 armor, ghost touch), brain drain, spectral spells, sure soul; shroud of retribution at 7th, spirit walk and project psyche at 11th. Bonus spells include [[Scrying]] and [[Contact Other Plane]]. | lvl=1
3 | Ascetic | Martial disciple (Improved Unarmed Strike and a monk\'s unarmed damage), ascetic armor (+4 armor rising, in no armor), fleet, absence of form; oracular spellstrike at 7th, spell deflection at 11th. No final revelation is printed. | lvl=1; ask={ask["pfs"]}
3 | Elemental | Elemental aegis (+4 armor rising), elemental resistance, elemental channeling, sweeping impact, roiling soil; elemental allies at 7th. Bonus spells are [[Elemental Body I|elemental body]] I to IV and more. | lvl=1
3 | Apocalypse | Defy elements, dust to dust, spell blast, unstoppable overrun, near death; doomsayer and destructive roots at 7th. Bonus spells include [[Summon Swarm]], [[Insect Plague]] and [[Meteor Swarm]]. | lvl=1
3 | Reaper | Death\'s embrace (Improved Grapple free), moral crisis, spirit touch, true death, spectral spells; pale horse and haunt channeler at 5th, terminal aura at 11th. Bonus spells include [[Slay Living]] and [[Undeath to Death]]. | lvl=1
3 | Winter | Freezing spells, ice armor, blizzard, cold aura, icy skin, wintry touch; servant of winter at 7th. Bonus spells include [[Sleet Storm]], [[Ice Storm]] and [[Cone of Cold]]. Final: permanent [[Ice Body]]. | lvl=1
3 | Wood | Wood armor, wooden weapon, wood bond, thorn burst, woodland stride; tree form at 3rd, lignification at 11th. Bonus spells include [[Shillelagh]], [[Barkskin]] and [[Tree Stride]]. | lvl=1
3 | Volcano | Burning magic, erupt, touch of flame, pyroclastic shove, ash cloud; lava walk at 3rd, magma form at 7th. Bonus spells include [[Burning Hands]], [[Fire Storm]] and [[Meteor Swarm]]. | lvl=1
3 | Whimsy | Flicker, whimsical prank, assumed form, versatile comedy; misdirection mastery and feywise at 3rd, whimsical step (teleport) and pure whimsy at 7th. Bonus spells include [[Hideous Laughter]] and [[Irresistible Dance]]. Final: you become fey, with DR 10/cold iron. | lvl=1
3 | Solar | Luminous form (blur, and blinds adjacent foes from 7th), solar wind, blistered caress, many roads, astral caravan; sungazer at 5th. Bonus spells include [[Daylight]], [[Sunbeam]] and [[Sunburst]]. | lvl=1
3 | Juju | Ensnare the soul (adds [[Charm Person]] and [[Dominate Person]] to your list), spiritual defense, connaissance; summon nature\'s spirits at 5th, unwilling host at 7th, path of the snake at 11th. Bonus spells include [[Hideous Laughter]] and [[Mass Suggestion]]. | lvl=1; {R}
3 | Outer Rifts | Demonhide (+4 armor rising, DR 5/cold iron at 13th), balefire, rift magic, rift weapon, planar haze; wings of terror at 7th, telepathy at 11th. Bonus spells include [[Confusion]] and [[Planar Binding]]. | lvl=1; {R}
3 | Hidden Five-Claw Order | Hidden Forge God\'s boon (+4 deflection AC for minutes), instant armor (one heavy armor proficiency), Hidden Valor Goddess\'s boon, Hidden Hell Prince\'s boon, resiliency; might of the Hidden Five-Claw Order at 3rd (Deific Obedience), iron order at 7th. Bonus spells include [[Hold Person]] and [[Dictum]]. Hidden Order Knights. | lvl=1; {R}
2 | Hidden Scarred Desert | Eldritch bolt, eldritch resistance, mystic null, magic penetration; primal manipulation at 7th, spell resistance at 11th. Built around primal magic events in the Hidden Mage Wastes. | lvl=1; {R}
2 | Streets | Knife in the dark (a sneak attack as a rogue of your level, a few times a day), face in the crowd (+4 Stealth); most other revelations work only in a city. | lvl=1
''')
    c.h('The best revelations')
    c.p('The revelations worth building around, across all mysteries. A revelation is taken from your own mystery\'s list only (the Diverse '
        'Mysteries capstone is the exception). Lvl is the earliest level its text allows. Each name links to its mystery\'s full text. Unless '
        'the text says otherwise, a revelation is a standard action and can\'t be taken twice (official FAQ).', 'small')
    c.rated('revelation', '''
5 | Sidestep Secret | Lore. Charisma in place of Dexterity on AC and Reflex; your armor\'s max Dex applies to Charisma. CMD still uses Dexterity, and you lose the bonus when flat-footed (official FAQ). | lvl=1; db=Lore
5 | Prophetic Armor | Lunar. The same as sidestep secret. | lvl=1; db=Lunar
5 | Nature\'s Whispers | Nature. Charisma in place of Dexterity on AC and CMD. | lvl=1; db=Nature
5 | Coat of Many Stars | Heavens. +4 armor bonus, +2 at 7th and every 4 levels (+12 at 19th), DR 5/slashing at 13th, for an hour a level a day. The armor revelations of other mysteries work the same way: spirit shield (ancestor), air barrier (wind), armor of bones (bones), ice armor (waves, winter), cloak of darkness (dark tapestry), elemental aegis, ectoplasmic armor, demonhide, wood armor. | lvl=1; db=Heavens
5 | Primal Companion | Lunar. A druid\'s animal companion at your full oracle level. | lvl=1; db=Lunar
5 | Bonded Mount | Nature. The same, but the animal must be a mount you can ride. | lvl=1; db=Nature
5 | Awesome Display | Heavens. Your pattern spells treat targets as having fewer Hit Dice (minus your Cha modifier): [[Color Spray]], then [[Hypnotic Pattern]] and [[Rainbow Pattern]]. | lvl=1; db=Heavens
5 | Skill at Arms | Battle (also metal). All martial weapons and heavy armor. | lvl=1; db=Battle
5 | Enhanced Cures | Life (also succor). A cure spell\'s bonus is capped by your level, not the spell\'s. | lvl=1; db=Life
5 | Speed or Slow Time | Time. [[Haste]] or [[Slow]] as a spell-like ability, once a day (more at 12th and 17th). | lvl=7; db=Time
5 | Wings of Air | Wind. Fly 60 ft. (good) as a swift action, for minutes a day; 90 ft. perfect at 10th. Other mysteries\' wings come at 7th too: dark tapestry and shadow (good), flame (average), dragon (clumsy). | lvl=7; db=Wind
4 | Channel | Life. Channel positive energy as a cleric of your level, 1 + Cha times a day. | lvl=1; db=Life
4 | Life Link | Life. Bond to allies (one per level): each round, a bonded ally 5 or more below full heals 5 and you take 5. | lvl=1; db=Life
4 | Weapon Mastery | Battle. Weapon Focus, then Improved Critical at 8th and Greater Weapon Focus at 12th, without prerequisites. | lvl=1; db=Battle
4 | War Sight | Battle. Roll initiative twice and take either (three times at 11th); always act in the surprise round from 7th. Time\'s temporal celerity is the same. | lvl=1; db=Battle
4 | Gift of Madness | Dark Tapestry. Confuse a foe in 30 ft. (Will negates), 3 + Cha times a day; rounds equal to your level from 7th. | lvl=1; db=Dark Tapestry
4 | Lore Keeper | Lore. Charisma in place of Intelligence on every Knowledge check. | lvl=1; db=Lore
4 | Freezing Spells | Waves (also winter). A cold spell slows a foe that fails its save for a round (1d4 rounds from 11th). | lvl=1; db=Waves
4 | Burning Magic | Flame (also volcano). A fire spell sets a foe that fails its save alight. | lvl=1; db=Flame
4 | Invisibility | Wind. Invisibility for minutes a day; greater invisibility from 9th. | lvl=3; db=Wind
4 | Time Flicker | Time. Blur for minutes a day; blink from 7th. | lvl=3; db=Time
4 | Combat Healer | Battle (also life, succor). Quicken a cure spell by spending two slots, once a day, more later. | lvl=7; db=Battle
4 | Time Hop | Time. A move action teleport of 10 ft. a level a day, in 5-ft. steps, bringing allies. | lvl=7; db=Time
4 | Punitive Transformation | Waves. [[Baleful Polymorph]] for a round a level, Cha times a day. | lvl=7; db=Waves
4 | Spirit of the Warrior | Ancestor. For rounds a day: BAB equal to your level, +4 Str, Dex and Con, +4 natural armor and Improved Critical. | lvl=11; db=Ancestor
4 | Arcane Archivist | Lore. Once a day, cast a wizard spell from a spellbook, one slot higher. | lvl=11; db=Lore
3 | Battlecry | Battle. +1 morale on attacks, saves and skills for allies in 100 ft. (+2 at 10th), a few times a day. | lvl=1; db=Battle
3 | Spirit Boost | Life (also succor). Healing beyond full becomes temporary hit points, up to your level. | lvl=1; db=Life
3 | Martial Disciple | Ascetic. Improved Unarmed Strike and a monk\'s unarmed damage. | lvl=1; db=Ascetic
3 | Dragon Magic | Dragon. One or two wizard spells as spell-like abilities each day. | lvl=1; db=Dragon
3 | Fluid Nature | Waves. +4 CMD against bull rush, grapple and trip; –4 on foes\' crit confirmations; Dodge at 5th. | lvl=1; db=Waves
3 | Mental Acuity | Lore. +1 Int now and every three levels: skills and Knowledge. | lvl=7; db=Lore
3 | Rewind Time | Time. Reroll a d20 once a day, more from 11th. | lvl=7; db=Time
3 | Many Forms | Dark Tapestry. Alter self for minutes a day, then beast shape at 7th and 11th and greater polymorph at 15th. | lvl=3; db=Dark Tapestry
3 | Undead Servitude | Bones. Command Undead, with 3 + Cha uses a day. | lvl=1; db=Bones
3 | Perfect Aid | Succor. Bodyguard free, and aid another gives +1 more (up to +5). | lvl=1; db=Succor
''')
    c.p('Combat healer, enhanced cures and spirit boost appear in several mysteries. A revelation that names another mystery\'s ("as the bones '
        'revelation") works as that one does.', 'small')


def curses(g, ask):
    c = g.chapter('Curses', 'All 41 curses: which drawback costs you least', key='curses')
    c.bottom(f'Pick the curse whose drawback your build ignores. [[Clouded Vision]] costs a caster little and grows into blindsight; [[Tongues]] '
             f'only matters if you must talk in combat; [[Deaf]] makes every spell silent for free; [[Lame]] costs 10 ft. of speed and grows '
             f'into immunity to fatigue and armor that never slows you. [[Haunted]] adds good spells known. Ask Your GM #{ask["curse"]} for how '
             f'your table will play it.')
    c.p('A curse grows at 5th, 10th and 15th, counting oracle level plus one for every two levels in other classes. The halfling, gnome, '
        'changeling and tengu favored class bonuses raise it further. The dual-cursed archetype takes two; black-blooded, river soul and '
        'tree soul replace it.', 'small')
    C = f'ask={ask["curse"]}'
    c.rated('curse', f'''
5 | Clouded Vision | You see only 30 ft. (with darkvision), 60 ft. at 5th; blindsense 30 ft. at 10th, blindsight 15 ft. at 15th. Costs a melee or close-range oracle almost nothing. | lvl=1
5 | Tongues | In combat you speak and understand only one language (Abyssal, Celestial, Infernal or another); a second at 5th; you understand every language at 10th. Spells still work. Teach the party your combat language. | lvl=1
4 | Lame | Speed –10 (–5 if your speed is under 30), never slowed by encumbrance; immune to fatigue at 5th, armor never slows you at 10th, immune to exhaustion at 15th. Great for heavy armor. Bars cinder dance. | lvl=1
4 | Haunted | Retrieving a stored item takes a standard action and dropped items land 10 ft. away; adds [[Mage Hand]] and [[Ghost Sound]], then levitate and minor image at 5th, telekinesis at 10th and reverse gravity at 15th to your spells known. Drawing a weapon and your component pouch are not affected (official FAQ). | lvl=1
4 | Deaf | Deafened (–4 initiative, 20% spell failure on verbal spells), but every spell is cast as if with Silent Spell, so no failure; +3 Perception at 5th, scent at 10th, tremorsense at 15th. | lvl=1
4 | Reclusive | Allies must hit you with touch spells and you save against their spells in combat; self-only spells are extended at 5th; immune to charm at 10th; spell resistance 10 + level at 15th. The hermit\'s curse. | lvl=1
3 | Powerless Prophecy | Uncanny dodge, but you can\'t act in a surprise round and are staggered on the first round; +4 initiative at 5th, improved uncanny dodge at 10th. | lvl=1
3 | Wasting | –4 on Charisma skills except Intimidate; +4 saves against disease; immune to sickened at 5th, disease at 10th, nausea at 15th. Hurts a face. | lvl=1
3 | Blackened | –4 on weapon attacks (–2 at 10th), but adds [[Burning Hands]], scorching ray, flaming sphere, wall of fire and delayed blast fireball to your spells known. A blaster\'s curse; no use for a battle oracle. | lvl=1
3 | Elemental Imbalance | Vulnerable to one energy and barred from the opposed element\'s spells, but adds four arcane spells known (burning hands, scorching ray, wall of fire, contagious flame for fire). | lvl=1
3 | Shattered Psyche | –2 on Int and Wis skills and concentration; +4 against mind-affecting effects; immune to charm at 5th, compulsion at 10th, all mind-affecting at 15th. | lvl=1
3 | Legalistic | Sickened when you break your word; a +4 vow once a day, +3 social skills one-on-one at 5th. | lvl=1
3 | Covetous | You must wear jewelry and fine clothes or be sickened; Use Magic Device as a class skill, +4 on it at 5th. | lvl=1
3 | Consumed | Lethal damage also deals half as nonlethal, but you auto-stabilize; better saves against disease and poison at 5th. | lvl=1
3 | Aboleth | –2 on saves against mind-affecting effects; adds [[Charm Person]] and hypnotism, then minor image, modify memory and veil. | lvl=1
3 | Pranked | –4 initiative and items go missing; adds faerie fire, ghost sound, glitterdust, minor image and confusion. | lvl=1
3 | Shadowbound | Blinded a round and dazzled in bright light; darkvision; shadow conjuration and evocation at 10th. Underground campaigns. | lvl=1
3 | Deep One | –5 land speed, a swim speed; natural armor at 5th. Aquatic campaigns. | lvl=1
3 | Plagued | –1 against disease, but immune to sickened. | lvl=1
3 | Acursed | No morale bonuses (no [[Bless]], heroism or battlecry for you); +4 against curses. | lvl=1
2 | Hellbound | No good or chaotic spells or summons; +2 Bluff and Intimidate. For an evil or lawful oracle. | lvl=1; {C}
2 | Demonic | No good or lawful spells or summons; +2 Bluff and Intimidate. For an evil or chaotic oracle. | lvl=1; {C}
2 | Lich | Positive energy harms you and negative heals you, so cure spells won\'t; take inflict. Immune to death effects at 15th. | lvl=1; {C}
2 | Vampirism | As lich: positive energy hurts you. Channel resistance at 5th, DR 5/magic at 15th. | lvl=1; {C}
2 | Hunger | Sickened each fight until your bite deals damage; a bite attack that grows. | lvl=1
2 | Lycanthropy | You can\'t speak in combat (spells still work); animal spells added later. | lvl=1
2 | Possessed | –2 on concentration, and concentrating provokes. | lvl=1
2 | Toxic Blood | Roll twice and take the lower on poison saves; poison use and a poison touch at 5th. | lvl=1
2 | Ghoul | You crave flesh; immune to paralysis and disease at 10th. | lvl=1; {C}
2 | Infested | –4 Diplomacy and Handle Animal, and people start less friendly. | lvl=1
2 | Hive | –4 on Bluff, Diplomacy, Handle Animal and Ride. | lvl=1
2 | Cold-Blooded | –4 on saves against cold, staggered when you fail one. | lvl=1
2 | Promethean | 1 Con damage a day, offset by ignoring the first point of physical damage. | lvl=1
2 | Wolfscarred Face | 20% failure on verbal spells, for a bite attack. | lvl=1
2 | God-Meddled | A random effect when a divine spell targets you, often bad. | lvl=1; {C}
2 | Scourge | Natural hazards appear around you outdoors. | lvl=1; {C}
1 | Putrid | Liquids you carry nauseate whoever drinks them, potions included. | lvl=1
1 | Wrecker | Every object you hold is broken. Ruinous for gear. | lvl=1
1 | Site-Bound | You must stay near one place or sicken and take Con damage. Only for a stay-at-home campaign. | lvl=1; {C}
1 | Song-Bound | Merfolk only: you sing whenever you speak. | lvl=1; {C}
1 | Wrecking Mysticism | Kitsune only: longer poisons and nausea, for Magical Tail in place of mystery spells. | lvl=1; {C}
''')
