"""Alchemist tome: how bombs, mutagens and extracts work (the engine chapter), then every discovery and anointing, rated.

Every summary was written from the discovery's own text in builder-ref (groups alchemist-discoveries and alchemist-annointings).
Lvl is the minimum level the discovery text gives, or 2nd (the first discovery). Discoveries that need another discovery say so.
"""


def engine(g, ask):
    c = g.chapter('Bombs, Mutagens and Extracts', 'How the three alchemist tools work at the table, and how to choose between them', key='engine')
    c.bottom('Bombs are your damage: throw one every round, pick the damage type the foe is weak to, and save the splash for crowds. The mutagen is a '
             'buff you drink before melee, or a free +2 natural armor and +4 Dex for a bomber. Extracts are the wizard\'s best self-buffs; take '
             '[[Infusion]] at 2nd or 4th if you want to hand them out.')
    c.h('Bombs')
    c.table(['Rule', 'What it means'], [
        ['Uses', 'Class level + Int modifier a day; [[Extra Bombs]] adds two. Make the catalyst vials at the start of the day. A bomb goes inert if not '
                 'thrown the round it is made.'],
        ['Action', 'Drawing, making and throwing a bomb is one standard action (an official FAQ confirms it) and provokes. [[Fast Bombs]] at 8th lets you '
                   'throw as many as your BAB allows in a full attack, and with it Rapid Shot and haste add more (FAQ).'],
        ['Attack', 'A ranged touch attack with Dex, 20-ft. range increment, using the Throw Splash Weapon rules. [[Point-Blank Shot]], [[Precise Shot]] '
                   'and [[Weapon Focus]] (bomb) all apply.'],
        ['Damage', '1d6 fire + Int on a direct hit, +1d6 at every odd level. On a critical hit only the first die and Int are multiplied. Splash: '
                   'the minimum damage to everything adjacent, Reflex half (DC 10 + 1/2 level + Int).'],
        ['Bomb discoveries', 'Discoveries marked * in the text (acid, frost, smoke, tanglefoot and the rest) don\'t stack: one per bomb. You choose '
                             'which to use each time you throw.'],
        ['Misses', 'A miss lands in a random nearby square and still splashes. [[Precise Bombs]] keeps allies out of the splash.'],
    ], [0.18, 0.82], small=False)
    c.h('Mutagens')
    c.table(['Choice', 'Gives', 'Costs', 'For'], [
        ['Str mutagen', '+4 Str, +2 natural armor', '–2 Int (bomb damage, DCs)', 'The melee brute with [[Feral Mutagen]].'],
        ['Dex mutagen', '+4 Dex, +2 natural armor', '–2 Wis (Will, Perception)', 'A bomber or finesse fighter: +2 to hit, AC and Reflex.'],
        ['Con mutagen', '+4 Con, +2 natural armor', '–2 Cha', 'Hit points and Fortitude for anyone.'],
        ['Cognatogen', '+4 Int (or Wis or Cha), +2 natural armor', '–2 Str (or Dex or Con), 2 ability damage when it ends', 'A bomber or skill expert '
                       'after the [[Cognatogen]] discovery or the [[Mindchemist]]: +2 bomb damage and DCs, bonus extracts.'],
    ], [0.17, 0.25, 0.25, 0.33], small=False)
    c.p('One dose at a time; brewing a second makes the first inert. 10 minutes a level, an hour a level from 14th ([[Persistent Mutagen]]). A '
        'non-alchemist who drinks one is nauseated instead. A mutagen\'s alchemical bonus stacks with a [[Bull\'s Strength]] or [[Cat\'s Grace]] '
        'extract, which gives an enhancement bonus (different types), so +4 alchemical and +4 enhancement add up to +8.', 'small')
    c.h('Extracts')
    c.table(['Rule', 'What it means'], [
        ['Personal', 'Every extract affects only the alchemist who drinks it, even a spell that normally targets others. [[Infusion]] lets an ally drink '
                     'it instead (an official FAQ allows infusing personal-range formulae such as [[True Strike]]).'],
        ['Preparing', '1 minute per extract; they last a day. Leave some slots open and mix in the field. Choices in a formula (which energy for '
                      '[[Protection from Energy]]) are made when you drink it (FAQ).'],
        ['Drinking', 'A standard action, like a potion. An official FAQ says the Accelerated Drinker feat does not make it a move action.'],
        ['Formula book', 'Two 1st-level formulae + Int at 1st, one new formula each level, and you can copy from wizard spellbooks (formulae on both '
                         'lists) and scrolls at the normal cost. A human, elf, halfling or svirfneblin gets an extra formula as the favored class bonus.'],
        ['Items', 'Spell-trigger items (wands) of formulae on your list work for you. Spell-completion items (scrolls) need Use Magic Device. A [[Boro '
                  'Bead]] recalls an extract as a pearl of power recalls a spell.'],
        ['Not a spellcaster', 'An official FAQ says alchemists are not spellcasters for crafting items other than potions, so they can\'t take Craft '
                              'Wondrous Item. Discoveries such as [[Promethean Disciple]] are the exceptions.'],
    ], [0.18, 0.82], small=False)
    c.callout('tip', 'Which tool, which round',
              'Low levels: bombs every round, with an extract of [[Shield]] or a mutagen first if you expect to be hit. Mid levels: open with '
              '[[Haste]] or [[Displacement]], then bombs, or a full attack of bombs from 8th. High levels: long buffs in the morning '
              '([[Greater False Life]], [[Nondetection]]), [[Greater Invisibility]] or [[Heroism]] when the fight starts, and a full attack of bombs '
              'with the right damage type.')


def discoveries(g, ref, ask):
    c = g.chapter('Discoveries and Anointings', 'Every alchemist discovery, rated, by what it does', key='discoveries')
    c.bottom('A bomber\'s spine: [[Precise Bombs]] or [[Infusion]] at 2nd, [[Frost Bomb]], [[Explosive Bomb]] or [[Tanglefoot Bomb]] early, '
             '[[Fast Bombs]] at 8th, then [[Blinding Bomb]], [[Force Bomb]] and [[Dispelling Bomb]]. A brute\'s: [[Feral Mutagen]] at 2nd, '
             '[[Spontaneous Healing]], [[Wings]] at 6th, [[Greater Mutagen]] at 12th, [[Grand Mutagen]] at 16th. Everyone: [[Infusion]] if the '
             'party wants your buffs.')
    c.p(f'You gain a discovery at 2nd and every even level to 18th, two more and a grand discovery at 20th; [[Extra Discovery]] adds more. Lvl is the '
        f'minimum level in the discovery\'s text (2 if it has none). Bomb discoveries marked * in the reference text don\'t stack: one per bomb. The '
        f'save DC of any discovery is 10 + 1/2 alchemist level + Int. Discoveries locked to a race or archetype say so, and are Ask Your GM '
        f'#{ask["races"]} where they need an uncommon race.', 'small')
    R = f'ask={ask["races"]}'
    E = f'ask={ask["evil"]}'
    c.h('Quick picks by level')
    c.table(['Level', 'Bomber', 'Brute', 'Support or healer'], [
        ['2', '[[Precise Bombs]]', '[[Feral Mutagen]]', '[[Infusion]]'],
        ['4', '[[Frost Bomb]] or [[Explosive Bomb]]', '[[Spontaneous Healing]]', '[[Precise Bombs]] or [[Spontaneous Healing]]'],
        ['6', '[[Tanglefoot Bomb]] or [[Smoke Bomb]]', '[[Wings]]', '[[Healing Touch]] or [[Glimmering Infusion]]'],
        ['8', '[[Fast Bombs]]', '[[Preserve Organs]] or [[Healing Touch]]', '[[Fast Bombs]] or [[Combine Extracts]]'],
        ['10', '[[Blinding Bomb]] or [[Force Bomb]]', '[[Mummification]]', '[[Aromatic Extract]]'],
        ['12', '[[Dispelling Bomb]] or [[Cursed Bomb]]', '[[Greater Mutagen]]', '[[Dispelling Bomb]]'],
        ['14', '[[Confusion Bomb]]', '[[Preserve Organs]]', '[[Blinding Bomb]]'],
        ['16', '[[Sticky Bomb]]', '[[Grand Mutagen]]', '[[Elixir of Life]]'],
        ['18', '[[Madness Bomb]]', '[[Lingering Spirit]]', '[[Force Bomb]]'],
        ['20', '[[Awakened Intellect]]', '[[True Mutagen]]', '[[Awakened Intellect]]'],
    ], [0.1, 0.3, 0.3, 0.3], small=False)
    c.p('Each pick meets its minimum level. A few need an earlier pick from the same column ([[Healing Touch]] needs spontaneous healing, '
        '[[Mummification]] needs preserve organs). These are defaults, not the only good choices.', 'small')
    c.rated('discovery', f'''
5 | Blinding Bomb | Direct hit: blinded for a minute (Fortitude negates); splash: dazzled for a minute on a failed save. Blindness ends fights. | lvl=8
4 | Frost Bomb | Cold damage, and a direct hit staggers on the foe\'s next turn (Fortitude negates). The best early bomb type. | lvl=2
4 | Tanglefoot Bomb | Direct hit: entangled and glued to the floor (save negates); splash: entangled on a failed save. Damage still applies. | lvl=2
4 | Explosive Bomb | Splash radius 10 ft., and a direct hit sets the target on fire (1d6 a round until put out). More foes in every blast. | lvl=2
4 | Force Bomb | Force damage (1d4 per die instead of 1d6) that nothing resists, and a direct hit knocks prone (Reflex negates). | lvl=8
4 | Confusion Bomb | Direct hit: confused for a round per level (Will negates, an official FAQ adds the save); the bomb deals 2d6 less. | lvl=8
4 | Stink Bomb | Your smoke can be stinking cloud for 1 round: everyone in the cloud is nauseated on a failed save. Needs [[Smoke Bomb]]. | lvl=4
4 | Poison Bomb | Smoke as cloudkill for 1 round a level, twice the splash radius. Needs [[Smoke Bomb]]. | lvl=12
3 | Smoke Bomb | Fog cloud in twice the splash radius for 1 round a level, plus bomb damage (FAQ). Mostly the key to [[Stink Bomb]] and [[Poison Bomb]]. | lvl=2
3 | Acid Bomb | Acid damage, and 1d6 more acid a round later on a direct hit. Few foes resist acid. | lvl=2
3 | Shock Bomb | Electricity damage, and a direct hit dazzles for 1d4 rounds. | lvl=2
3 | Concussive Bomb | Sonic damage (1d4 per die), and a direct hit deafens for a minute (Fortitude negates). Sonic is rarely resisted. | lvl=6
3 | Cursed Bomb | Direct hit: bestow curse (Will negates). | lvl=12
3 | Holy Bombs | Good damage that hurts only evil and neutral foes (half to neutral); evil foes hit directly are staggered (Fortitude negates). | lvl=8
2 | Profane Bomb | Evil damage, the mirror of [[Holy Bombs]]: hurts good and neutral foes, staggers good ones. | lvl=8
2 | Axiomatic Bombs | Lawful damage: hurts chaotic and neutral foes, staggers chaotic ones. | lvl=8
2 | Anarchic Bombs | Chaotic damage: hurts lawful and neutral foes, staggers lawful ones. | lvl=8
3 | Sunlight Bomb | Acts as a blinding bomb, +2 damage per die against undead, oozes and creatures harmed by sunlight. Needs [[Blinding Bomb]]. | lvl=10
3 | Grease Bomb | The splash area becomes grease for a round a level. | lvl=6
3 | Breath Weapon Bomb | Breathe the bomb as a 15-ft. cone (Reflex half) that doesn\'t provoke. | lvl=6
3 | Sand Bomb | A direct hit blinds for 1 round with no save; the splash blinds on a failed Reflex save. | lvl=2
3 | Jury-Rigged Bomb | A swift-action bomb from scrap: 1d4 + half Int, +1d4 at 3rd and every 2 levels. Risky on a bad roll, but it is an extra bomb each round. | lvl=4
3 | Ectoplasmic Bomb | Full damage to incorporeal creatures, and it reveals undead trails. For a haunted campaign. | lvl=2
3 | Hellfire Bomb | Tiefling only. An explosive bomb that deals half fire and half unholy damage. Needs [[Explosive Bomb]]. | lvl=9; {R}
3 | Void Bomb | Drow only. Bludgeoning damage; a direct hit knocks prone and pins for a round (Reflex: slowed instead). | lvl=2; {R}
2 | Blackstar Bomb | Drow only. A void bomb that also bull rushes everyone nearby. Needs [[Void Bomb]]. | lvl=4; {R}
2 | Immolation Bomb | Damage spread over several rounds (1d6 + Int each round). Slower than a normal bomb. | lvl=3
2 | Boneshard Bomb | Piercing damage and bleed; foes it kills rise as skeletons. | lvl=2; {E}
2 | Darkness Bomb | Snuffs the target\'s light sources as deeper darkness. | lvl=2
2 | Glassfoot Bomb | Caltrops in the area for 2d6 rounds. | lvl=2
2 | Flesh-Eating Bomb | One die step bigger (d8s), but armored foes save for half. | lvl=2
2 | Healing Bomb | Spend an infused cure extract or potion to heal the target, and a little to everyone in the splash. | lvl=2
2 | Neutralizing Bomb | No damage: everyone in the splash gets a new save against poisons and ongoing conditions. | lvl=2
2 | Poisoned Explosive | Put a contact or injury poison on a bomb. | lvl=4
2 | Scrap Bomb | Goblin only. Piercing damage, and bleed on a failed Reflex save. | lvl=2; {R}
2 | Rocket Bomb | Goblin only. 50-ft. range increment and a 20-ft. radius of splash damage, but no direct target. | lvl=6; {R}
1 | Thorny Bomb | Piercing damage that counts as magic for DR. | lvl=2
1 | Defoliant Bomb | Big damage to plants, less to everything else. | lvl=2
1 | Grounding Goo | Impairs nonmagical flight. | lvl=2
1 | Ooze Blight | Stops oozes splitting; untyped damage against oozes. | lvl=2
1 | Solid Ground | No damage; stops burrowing in a 5-ft. cube. | lvl=2
1 | Substantiating Bomb | A fog cloud that makes incorporeal creatures partly solid. | lvl=2
1 | Demolition Charge | Damage an object as a sunder. | lvl=8
1 | Siege Bomb | Put a bomb into siege engine ammunition. Needs [[Explosive Bomb]]. | lvl=12
1 | Psychoactive Bomb | Small penalties against fear and charm, and 1d6 less damage. | lvl=6
1 | Cytillesh Bomb | Sickens, and steals memories from foes knocked out. | lvl=2
1 | Anguish Bomb | Duplicate the mnemostiller\'s anguish bombs (nonlethal psychic damage). | lvl=2
2 | Dread Bomb | Anguish bombs also frighten (Will: shaken for a round). Needs anguish bombs. | lvl=6
2 | Melancholy Bomb | Anguish bombs also act as crushing despair. Needs anguish bombs. | lvl=10
2 | Plague Bomb | Smoke as contagion. Needs [[Smoke Bomb]]. | lvl=8
2 | Greater Plague Bomb | Smoke as greater contagion. Needs plague bomb and smoke bomb. | lvl=16
3 | Inferno Bomb | Smoke as incendiary cloud for a round a level. Needs [[Smoke Bomb]]. | lvl=16
2 | Plague Vector | Plague bomb victims spread the disease. Needs [[Plague Bomb]]. | lvl=14
''', title='Bomb types (one per bomb)', sort=True)
    c.rated('discovery', '''
5 | Precise Bombs | Int-modifier squares of your choice ignore your splash. Throw into melee without hurting the party. | lvl=2
5 | Fast Bombs | Throw bombs as a full attack, one per attack your BAB gives; Rapid Shot and haste add more (FAQ). The bomber\'s big jump. | lvl=8
4 | Dispelling Bomb | A direct hit makes a targeted dispel magic at your level instead of damage. | lvl=6
3 | Madness Bomb | +1d4 Wisdom damage on a direct hit, 2d6 less bomb damage. | lvl=12
3 | Sticky Bomb | A direct hit takes the splash damage again a round later. | lvl=10
3 | Directed Bomb | Splash in a 15-ft. cone instead of a burst. Not with [[Explosive Bomb]]. | lvl=2
2 | Strafe Bomb | Splash in a 40-ft. line (80 ft. with [[Explosive Bomb]]). | lvl=2
2 | Explosive Missile | Put a bomb into an arrow, bolt or bullet you fire (a standard action). For a grenadier with a longbow. | lvl=4
2 | Delayed Bomb | Set a bomb to explode up to a round a level later. Traps and ambushes. | lvl=8
2 | Inspired Bomb | Spend two inspiration for +1d6 bomb damage; stacks with a bomb type. Needs an inspiration pool. | lvl=2
2 | Syringe Stirge | Spend two bombs for a tiny construct that flies to a foe and injects the bomb later. | lvl=6
1 | Remote Bomb | Spend two bombs for a bomb you detonate as a standard action within 60 ft. | lvl=2
1 | Underwater Demolition | Throw bombs underwater. | lvl=2
1 | Incendiary Charge | A planted bomb that burns through hardness. | lvl=4
1 | Penetrating Charge | A bomb that eats a lock: +5 on Disable Device. | lvl=2
1 | Explosive Calligraphy | Explosive runes that deal bomb damage. | lvl=6
1 | Tainted Infusion | Lace an infused extract with a bomb that goes off in the drinker. Needs delayed bomb and infusion. | lvl=8
''', title='Bomb techniques (stack with a bomb type)', sort=True)
    c.rated('discovery', '''
4 | Grasping Gloom | Gloom chymist. The gloom becomes black tentacles in twice its splash radius. | lvl=8
4 | Glutinous Gloom | Gloom chymist. The splash area becomes web for half your level in rounds. | lvl=6
3 | Debilitating Gloom | Gloom chymist. Strength penalty (1d4 + 1 per 2 levels) for a round a level, Fortitude negates. | lvl=6
3 | Draining Gloom | Gloom chymist. A direct hit gives a negative level (Fortitude negates). Needs debilitating gloom. | lvl=8
3 | Greater Draining Gloom | Gloom chymist. 1d4 negative levels instead. Needs debilitating and draining gloom. | lvl=12
3 | Rime-Bound Gloom | Gloom chymist. The splash area deals 2d6 cold a turn for a round per 2 levels. | lvl=6
3 | Bounding Gloom | Dimension door between shadows, 100 ft. a day in 10-ft. steps (doubling every 2 levels past 10th). | lvl=10
2 | Mucilaginous Gloom | Gloom chymist. The splash area becomes difficult terrain. | lvl=2
''', title='Gloom discoveries (they work on the gloom chymist\'s glooms)', sort=True)
    c.rated('discovery', f'''
5 | Feral Mutagen | Two claws (1d6) and a bite (1d8), all primary at full BAB, while the mutagen lasts. The brute\'s first discovery. | lvl=2
4 | Greater Mutagen | +6 and +4 to two physical scores and +4 natural armor; –2 to both paired mental scores. | lvl=12
4 | Grand Mutagen | +8, +6 and +4 to all three physical scores and +6 natural armor; –2 to all mental scores. Needs greater mutagen. | lvl=16
4 | Cognatogen | A mental mutagen: +4 Int, Wis or Cha and +2 natural armor, at –2 to the paired physical score. +4 Int means +2 bomb damage and DCs. | lvl=2
4 | Greater Cognatogen | +6 and +4 to two mental scores, +4 natural armor; ability damage when it ends. Needs cognatogen. | lvl=12
4 | Grand Cognatogen | +8, +6 and +4 to the three mental scores, +6 natural armor. Needs greater cognatogen. | lvl=16
3 | Inspiring Cognatogen | Inspiration (as an investigator) equal to 1/2 level + Int and +2 dodge AC, at –2 Str and Con. | lvl=2
3 | Greater Inspiring Cognatogen | +2 dodge AC and Reflex and three investigator talents, at –4 Str and Con. | lvl=12
3 | Grand Inspiring Cognatogen | +4 dodge AC and Reflex and three more talents, at –6 Str and Con. | lvl=16
3 | Collective Memory | In a cognatogen, +1/2 level on Knowledge checks and all of them untrained. Needs [[Cognatogen]]. | lvl=2
3 | Mutagen | Gives the mutagen class feature to an archetype that traded it for a cognatogen (the mindchemist). | lvl=2
3 | Greater Hidden Name 102 | Mnemostiller. +4 on all saves, 3 temporary hp a level and immunity to mind-affecting effects, at –4 Int. | lvl=12
3 | Grand Hidden Name 102 | Mnemostiller. +6 on saves, 4 temporary hp a level, immunity to disease, mind-affecting effects and poison. Needs greater rasugen. | lvl=16
3 | Greater Fey Mutagen | +4 Dex and Cha, DR 5/cold iron and woodland stride. Needs fey mutagen. | lvl=12
3 | Grand Fey Mutagen | +6 Dex and Cha, DR 10/cold iron, and immunity to effects that couldn\'t affect a fey. Needs greater fey mutagen. | lvl=16
2 | Fey Mutagen | +2 Dex and Cha and DR 2/cold iron, at –2 Str. Weaker than a normal mutagen until greater. | lvl=2
2 | Infuse Mutagen | Pay 1,000 gp and 2 Int damage for a mutagen that doesn\'t go inert: keep a spare or a second type. | lvl=2
2 | Elemental Mutagen | Resistance 5 to one energy and +2 on one skill in a mutagen, rising with greater, grand and true mutagen. | lvl=2
2 | Bone-Spike Mutagen | +2 more natural armor and armor spikes in the mutagen. | lvl=6
2 | Splitting Mutagen | Once a day, split into two copies when hit by a piercing or slashing weapon. Powerful but deadly if both die. | lvl=12
2 | Intuitive Understanding | In a cognatogen, +2 caster level on divination extracts and augury once (divination from 10th). | lvl=4
1 | Purging Mutagen | Your mutagen purges poison and disease from a non-alchemist ally. | lvl=2
1 | Rag Doll Mutagen | Goblin only. Squeeze, escape and fall better in the mutagen. | lvl=2; {R}
''', title='Mutagens and cognatogens', sort=True)
    c.rated('discovery', f'''
4 | Wings | Fly as the spell for minutes a day equal to your level (take it again for more). Flight for a melee or bomb alchemist. | lvl=6
4 | Spontaneous Healing | Heal 5 hp a round as a free action, up to 5 per 2 levels a day; it switches on when you fall unconscious. | lvl=2
3 | Vestigial Arm | A third arm with its own hand and ring slots. No extra attacks (FAQ), but it holds a potion, shield or second weapon. | lvl=2
3 | Tentacle | A tentacle that can hold items and make a grab attack, but no extra attacks (FAQ). | lvl=2
3 | Preserve Organs | 25% chance to negate a critical hit or sneak attack; take up to three times. | lvl=2
3 | Healing Touch | Use spontaneous healing on others by touch; the daily limit rises to 5 x level. Needs [[Spontaneous Healing]]. | lvl=6
3 | Lingering Spirit | You die at –(Con + 10) instead of –Con. | lvl=4
3 | Mummification | Immune to cold, nonlethal damage, paralysis and sleep. Needs [[Preserve Organs]]. | lvl=10
3 | Tumor Familiar | A familiar that hides on your body (fast healing 5 while attached). Extracts count as spells for share spells. | lvl=2
3 | Phantom Limb | A ghostly arm: a touch attack for 1d4 per level (Fortitude half) that ignores most DR, 3 + Int rounds a day. | lvl=8
2 | Parasitic Twin | Once a day, reroll a save against a mind effect that would take control of you. Needs [[Vestigial Arm]] (two arms). | lvl=4
2 | Subsumed Spirit | Your parasitic twin babbles: confusion for everyone within 60 ft. Needs [[Parasitic Twin]]. | lvl=6
3 | Fire Brand | Goblin only. Spend a bomb to make your weapon flaming (flaming burst from 10th) for a minute, as a swift action. Natural weapons work too, but burn you for 1d6 a round each. | lvl=10; db=Fire Brand (Su); {R}
2 | Chameleon | +4 Stealth, +8 from 10th. | lvl=2
2 | Pheromones | +3 on Bluff, Diplomacy and Intimidate, permanently. | lvl=2
2 | Monstrous Graft | Replace up to four amputated limbs: claws, climb or swim speeds, at –2 Wis each. | lvl=2
2 | Psychokinetic Tincture | Once a day, spirits give +1 deflection AC per 4 levels; launch them to frighten a foe. | lvl=4
1 | Bitter Pill | Creatures that bite or swallow you are sickened or nauseated. | lvl=2
1 | Nauseating Flesh | Creatures that bite, engulf or swallow you are nauseated. | lvl=12
1 | Sunlight Acclimation | A save against sunlight vulnerability. For races that have it. | lvl=2
''', title='Body changes and weapon coatings', sort=True)
    c.rated('discovery', f'''
5 | Infusion | Your extracts work for others and don\'t go inert when they leave your hands. Hand out [[Haste]], [[Heroism]], cures and more. | lvl=2
3 | Spell Knowledge | Prepare one sorcerer/wizard spell at least 2 levels below your highest extract, using a slot one level higher. Take again for more. | lvl=2
3 | Glimmering Infusion | Spend any extract for a glitterdust effect, one 5-ft. square per extract level. Needs [[Infusion]]. | lvl=2
3 | Combine Extracts | Two formulae in one extract, two levels higher than the higher one. One drink, two buffs. | lvl=8
3 | Aromatic Extract | A touch-range extract affects everyone in a 10-ft. spread, at two levels higher. Needs [[Infusion]]. | lvl=10
3 | Greater Alchemical Simulacrum | A full simulacrum for 100 gp per Hit Die. Needs [[Alchemical Simulacrum]]. | lvl=14
3 | Alchemical Simulacrum | Grow a lesser simulacrum for 100 gp per Hit Die. | lvl=8
3 | Doppelganger Simulacrum | Shift your mind into spare bodies; die in one and you wake in yours. Needs [[Alchemical Simulacrum]]. | lvl=10
3 | Eternal Potion | A potion you extend becomes permanent until you make another permanent. Needs [[Extend Potion]]. | lvl=16
2 | Extend Potion | Double the duration of a potion you drink, Int times a day. | lvl=2
2 | Enhance Potion | A potion you drink works at your level, Int times a day. | lvl=2
2 | Dilution | Once a day, split a potion into two for a quarter of its price. | lvl=12
2 | Promethean Disciple | Craft Construct as a bonus feat, using Craft (alchemy) ranks as caster level. | lvl=6
2 | Living Pigment | Spend a bomb and an extract to summon as summon monster of the extract\'s level. | lvl=2
2 | Alchemical Zombie | Animate a corpse as a zombie for 100 gp per Hit Die. | lvl=8; {E}
2 | Bottled Ooze | An extract that releases an uncontrolled ooze of CR equal to the extract level. | lvl=6
2 | Sleeper Agent | Program an unconscious creature to be dominated later, within a mile. | lvl=12; {E}
2 | Divine Inks | Spend two bombs for silent image. | lvl=2
2 | Greater Divine Inks | Major image with your inks. Needs divine inks and improved divine inks. | lvl=6
2 | Constructive Dyes | Spend two bombs for minor creation. Needs [[Divine Inks]]. | lvl=8
2 | Greater Constructive Dyes | Major creation. Needs constructive dyes and divine inks. | lvl=10
1 | Improved Divine Inks | Minor image with your inks. Needs [[Divine Inks]]. | lvl=4
1 | Remedy Extract | Add an alchemical remedy (antitoxin) to an extract at one level higher. | lvl=4; db=Remady Extract
1 | Nostrum | Hide a delayed ingested poison in an infusion. Needs [[Infusion]]. | lvl=2; {E}
1 | Pickled Quasit | A bottled quasit you release as an uncontrolled summon. | lvl=10
1 | Material Mastery | Spend an extract to ignore a crafting spell requirement at –2 instead of –5. | lvl=2
1 | Sandstone Solution | Turn a potion or extract into sand-hardening or stone-softening liquid. | lvl=2
1 | Volumizer | Use an extract slot to purify and double water. | lvl=2
1 | Lasting Tinctures | Tinctures you brew last twice as long. | lvl=2
''', title='Extracts, infusions and creations', sort=True)
    c.rated('discovery', f'''
2 | Sticky Poison | A poisoned weapon stays poisoned for Int strikes. | lvl=6
2 | Malignant Poison | +4 DC, longer duration and no onset for a poison, as a full-round action. | lvl=10
2 | Celestial Poisons | Your poisons affect undead and evil outsiders. | lvl=8
2 | Designer Poison | +4 DC against one creature type, –2 against all others. | lvl=2
2 | Poison Conversion | Change a poison\'s type (injury to inhaled, for example) in a minute. | lvl=6
1 | Concentrate Poison | Combine two doses for +2 DC and 50% longer frequency. | lvl=2
1 | Enduring Toxin | Double a poison\'s maximum duration. | lvl=8
1 | Precise Poison | A poisoned critical hit adds the weapon\'s multiplier to the DC. | lvl=2
1 | Elemental Destabilizers | Poisons that affect elementals. | lvl=8
1 | Lingering Plague | Diseases from your class abilities last longer. | lvl=8
1 | Deadly Excretions | Grippli only. Toxic skin deals Con damage. | lvl=8; {R}
''', title='Poisons and diseases', sort=True)
    c.rated('discovery', f'''
2 | Ranged Baptism | Holy water you throw also consecrates the area. | lvl=4
2 | Gills | Breathe water (keep the gills wet on land). | lvl=4
2 | Method to the Madness | Use Cha instead of Int for bombs or bonus extracts. Needs the madness ability. | lvl=2
1 | Change Alignment | Once a day, an infusion that shifts the drinker\'s alignment to good for 10 minutes a level (Will negates). Needs [[Infusion]]. | lvl=12; {E}
1 | Greater Change Alignment | The change becomes permanent. Needs change alignment and infusion. | lvl=12; {E}
1 | Air Lung | Aquatic only. Gain the amphibious quality. | lvl=2; {R}
1 | Webbed Extremities | +4 Swim, take 10 while swimming. | lvl=2
1 | Wet Coat | Aquatic only. Ignore water dependency. | lvl=4; {R}
''', title='Faith, water and campaign discoveries', sort=True)
    c.p(f'The grand discoveries below are taken at 20th (Ask Your GM #{ask["grand"]} lists which the reference files name). Some archetypes add '
        f'their own versions (the bramble brewer\'s dendrite true mutagen, the saboteur\'s true chameleon mutagen).', 'small')
    c.rated('discovery', f'''
5 | True Mutagen | +8 to Str, Dex and Con and +8 natural armor, at –2 to the mental scores. Needs [[Grand Mutagen]]. The brute\'s capstone. | lvl=20
4 | Awakened Intellect | +2 Int, permanently. A bomber\'s safe pick. | lvl=20; ask={ask["grand"]}
3 | Philosopher\'s Stone | Make a philosopher\'s stone once a month at no cost, in a day. | lvl=20; ask={ask["grand"]}
3 | Fast Healing | Fast healing 5. | lvl=20; ask={ask["grand"]}
3 | Elixir of Life | Once a day, for 25,000 gp, a true resurrection for an ally, or a resurrection waiting for your own death. The text sets a 16th-level minimum. | lvl=16
1 | Eternal Youth | No physical penalties from age. | lvl=20
1 | Poison Touch | A poisonous touch as the poison spell. | lvl=20
''', title='Grand discoveries', sort=True)
    c.p(f'The four anointings come from Arcane Anthology. The reference files give only each anointing\'s effect: how you gain one, and how long it '
        f'lasts, are Ask Your GM #{ask["anoint"]}.', 'small')
    c.rated('anointing', '''
3 | Essence Booster | One tiered ability on a weapon or armor goes up a step (light to moderate fortification), or +1 enhancement if it has none. 8th level. | lvl=8
3 | Mercurial Oil | A metal weapon deals damage one size larger, or metal armor gives DR 2/–. | lvl=1
2 | Eldritch Enhancement | +Int to the caster level of an item\'s magical properties. | lvl=1
2 | Orichalcum Dust | Change one weapon\'s or bomb\'s energy type. | lvl=1
''', title='Anointings', sort=True)
