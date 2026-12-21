"""Bard tome: bardic performance in depth, versatile performance and skills, bardic masterpieces."""


def performance(g, ask):
    c = g.chapter('Bardic Performance in Depth', 'Every performance rated, and how to stretch your rounds', key='performance')
    c.bottom('[[Inspire Courage]] is the reason to play a bard, and [[Lingering Performance]] makes your rounds last about three times as long. '
             'Dirge of doom and the masterpieces in [[ch:masterpieces]] are the next steps. Most out-of-combat performances are tools, not plans.')
    c.table(['Rule', 'What it means at the table'], [
        ['Rounds per day', '4 + Cha modifier at 1st, +2 per bard level after 1st. A 12th-level bard with Cha 24 has 33 rounds.'],
        ['Starting', 'A standard action at 1st, a move action from 7th and a swift action from 13th. Maintaining it is a free action each round.'],
        ['One at a time', 'Only one performance runs at once. Changing performance means stopping the old one and starting the new one as a standard action.'],
        ['Stopping', 'It cannot be disrupted, but ends at once if you are killed, paralyzed, stunned, knocked unconscious or otherwise unable to take the free action to maintain it.'],
        ['Components', 'Each performance has audible components, visual components or both. Deaf creatures ignore audible ones; a deaf bard has a 20% chance to fail an audible one. Many audible performances are language-dependent.'],
        ['Stacking', 'Inspire courage\'s attack and damage bonus is competence, so it stacks with [[Heroism]] and [[Good Hope]] (morale). Its save bonus is morale and does not stack with theirs. Heroism and Good Hope do not stack with each other.'],
    ], [0.18, 0.82], small=False)
    c.callout('tip', 'Stretching your rounds',
              '[[Lingering Performance]] keeps bonuses for 2 rounds after you stop. Perform for one round, stop, and the bonus runs for the next two: '
              'one round of performance covers three rounds of combat. Spells such as [[Saving Finale]] and [[Heroic Finale]] end a performance on purpose; '
              'time them for the round you would stop anyway. [[Extra Performance]] adds 6 rounds a day and is the backup plan.')
    c.rated('performance', '''
5 | Inspire Courage | +1 competence on attack and weapon damage and +1 morale on saves against charm and fear for every ally who perceives you. +2 at 5th, +3 at 11th, +4 at 17th. A party of four martial characters gains more from this than from almost any spell. | lvl=1; db=Bard
4 | Dirge of Doom | Enemies within 30 ft. who see and hear you are shaken (–2 on attacks, saves and checks). No save, but it cannot make a creature frightened by itself; [[Improved Dirge of Doom]] changes that. Fear-immune foes ignore it. | lvl=8; db=Bard
4 | Soothing Performance | 4 rounds of performance for a [[Cure Serious Wounds, Mass]] at your bard level that also removes fatigued, sickened and shaken. Out-of-combat healing for the whole party. | lvl=12; db=Bard
4 | Inspire Competence | +2 competence (rising) on one ally's checks with one skill. Better than aid another for the rogue's Disable Device or the face's Diplomacy. [[Inspiring Mentor]] makes it party-wide. | lvl=3; db=Bard
4 | Frightening Tune | Enemies within 30 ft. are frightened and flee while they can hear you (Will negates; a success makes them immune for 24 hours). Ends fights against weak-willed foes. | lvl=14; db=Bard
4 | Deadly Performance | One enemy within 30 ft. that sees and hears you for a full round dies (Will negates; staggered 1d4 rounds on a save, and immune for 24 hours). The capstone. | lvl=20; db=Bard
3 | Inspire Greatness | Up to four allies gain 2 bonus Hit Dice (d10), +2 competence on attacks and +1 on Fortitude. Strong on one martial ally, but it competes with inspire courage for your only performance. | lvl=9; db=Bard
3 | Inspire Heroics | +4 morale on saves and +4 dodge AC for one ally (more at 18th). A strong defence for the tank; inspire courage usually helps more. | lvl=15; db=Bard
3 | Fascinate | Holds the attention of creatures within 90 ft. (Will negates). Breaks the moment combat or a threat appears. A social and infiltration tool, and the setup for suggestion. | lvl=1; db=Bard
2 | Suggestion | A [[Suggestion]] on a creature you have already fascinated. Mostly a social tool. | lvl=6; db=Bard
2 | Mass Suggestion | As suggestion, against every creature you have fascinated. | lvl=18; db=Bard
2 | Countersong | Your Perform check replaces the save of everyone within 30 ft. against sonic or language-dependent magic. Rarely needed; it saves the party when a harpy shows up. | lvl=1; db=Bard
2 | Distraction | As countersong, against illusion (pattern or figment) effects. Uses a visual Perform skill. | lvl=1; db=Bard
''', sort=True)
    c.h('Performance feats')
    c.p('The feats that change performances. They are rated again with all bard feats in [[ch:feats]].', 'small')
    c.table(['Feat', 'What it does for your performance'], [
        ['[[Lingering Performance]]', 'Bonuses last 2 rounds after you stop. Take it at 1st.'],
        ['[[Discordant Voice]]', 'From 10 ranks in oratory or sing: while you perform a spell-like or supernatural effect, allies within 30 ft. deal +1d6 sonic damage on hits.'],
        ['[[Improved Dirge of Doom]] and [[Greater Dirge of Doom]]', 'Dirge reaches 60 ft. and turns already-shaken foes frightened; then it lingers 2 rounds and frightened foes panic.'],
        ['[[Harmonic Spell]]', 'Casting a spell while you perform keeps the performance going that round without spending a round.'],
        ['[[Spellsong]]', 'Hide spellcasting inside a performance, or keep a concentration spell going with your performance.'],
        ['[[Inspiring Mentor]]', 'Inspire competence covers every ally within 30 ft. who uses the chosen skill.'],
    ], [0.34, 0.66], small=False)


def versatile(g, ask):
    c = g.chapter('Versatile Performance and Skills', 'One Perform skill, three skills: the bard\'s skill engine', key='versatile', new_page=False)
    c.bottom('Take Perform (oratory) at 2nd for Diplomacy and Sense Motive, then act or sing for Bluff. A dervish takes dance. '
             'Put max ranks in each chosen Perform skill and you never need ranks in the skills it replaces.')
    c.p('At 2nd level and every 4 levels after, choose a Perform skill: you can use your total Perform bonus in place of its two associated skills, '
        'with or without ranks in them. Pick the ones that cover the skills your party needs most.', 'small')
    c.rated('perform', '''
5 | Perform (oratory) | Diplomacy and Sense Motive: the two most used social skills. The best first pick for any face. Discordant Voice accepts oratory. | lvl=2; db=Bard
4 | Perform (act) | Bluff and Disguise: the deceiver and spy pick. | lvl=2; db=Bard
4 | Perform (sing) | Bluff and Sense Motive. Overlaps oratory on Sense Motive, but covers Bluff and also qualifies for Discordant Voice. | lvl=2; db=Bard
4 | Perform (dance) | Acrobatics and Fly. The dervish archetypes need it, and Fly matters from the day you cast [[Fly]]. | lvl=2; db=Bard
3 | Perform (comedy) | Bluff and Intimidate. A good second pick for an intimidating face. | lvl=2; db=Bard
3 | Perform (keyboard) | Diplomacy and Intimidate. | lvl=2; db=Bard
3 | Perform (string) | Bluff and Diplomacy: the two face skills in one pick when oratory is not an option. | lvl=2; db=Bard
2 | Perform (percussion) | Handle Animal and Intimidate. | lvl=2; db=Bard
2 | Perform (wind) | Diplomacy and Handle Animal. Mostly for [[Wind Song]] and wind masterpieces. | lvl=2; db=Bard
''')
    c.h('Advanced versatile performances')
    c.p(f'Blood of the Beast options. The reference text describes each option but not when a bard may take one; the usual reading is in place of a '
        f'versatile performance pick from 6th level (Ask your GM #{ask["advvp"]}).', 'small')
    c.rated('versatile', f'''
4 | Masterpiece | A bardic masterpiece without spending a feat or spell known. Its Perform skill must be one you chose with versatile performance. | lvl=6; db=Masterpiece; ask={ask["advvp"]}
3 | Expanded Versatility | Add one of Bluff, Diplomacy, Disguise, Escape Artist, Handle Animal, Intimidate, Sense Motive or Use Magic Device to a chosen Perform skill. Use Magic Device on oratory is the classic pick. | lvl=6; db=Expanded Versatility (Ex); ask={ask["advvp"]}
2 | Martial Performance | Proficiency (or Weapon Focus) with one weapon from a fighter weapon group tied to your Perform skill, and half your bard level as fighter level for those weapons' feats. | lvl=6; db=Martial Performance (Ex); ask={ask["advvp"]}
''')
    c.h('Skills worth ranks')
    c.table(['Skill', 'Why a bard wants it'], [
        ['Perform (your main type)', 'Max ranks. It replaces two skills, unlocks masterpieces and sets countersong and distraction.'],
        ['Use Magic Device', 'Class skill and Cha-based: wands of [[Cure Light Wounds]] and any scroll.'],
        ['Knowledge (all)', 'Bardic knowledge adds half your level; a few ranks in the main ones identify monsters reliably.'],
        ['Perception', 'Everyone\'s most rolled skill. No versatile performance covers it.'],
        ['Spellcraft', 'Identify spells and items. Knowledge (arcana) does not replace it.'],
        ['Stealth, Escape Artist, Sleight of Hand', 'For a scout or infiltrator bard.'],
    ], [0.3, 0.7], small=False)


def masterpieces(g, ask):
    c = g.chapter('Bardic Masterpieces', 'Pay a feat or a spell known for a new performance', key='masterpieces')
    c.bottom('[[Blazing Rondo (Oratory, Percussion)|Blazing Rondo]] (party haste), [[The Waning Bolero (Dance)|The Waning Bolero]] (area slow) and '
             '[[Battle Song of the People\'s Revolt]] (a teamwork feat for everyone) change how a bard plays. Pay for them with a spell known you rarely cast, '
             'not a feat.')
    c.table(['Rule', 'What it means'], [
        ['Cost', 'A feat, or a bard spell known of the listed level (you lose that spell). The spell-known route is usually cheaper.'],
        ['Prerequisite', 'Ranks in one of the listed Perform skills. Lvl below is the bard level at which you can have those ranks.'],
        ['Use', 'Each masterpiece spends bardic performance rounds and takes the action its entry lists; some must be completed over several rounds before they work.'],
    ], [0.18, 0.82], small=False)
    c.rated('masterpiece', '''
5 | Blazing Rondo (Oratory, Percussion) | One ally per bard level within 60 ft. gains [[Haste]] while you perform (the AC, attack and Reflex bonus is 1/5 your bard level). Allies affected 3+ rounds must save or be fatigued afterwards. Haste without the spell slot. Feat or 3rd-level spell. | lvl=7
5 | The Waning Bolero (Dance) | Every foe within 60 ft. that sees you is slowed while you keep performing (Will negates). A mass [[Slow]] you maintain. Feat or 4th-level spell. | lvl=10
5 | Battle Song of the People's Revolt | Choose a teamwork feat you qualify for: all allies within 30 ft. gain it, without its prerequisites, while you perform. Lingering Performance works with it. [[Precise Strike]] or [[Outflank]] for a melee party. Feat or 2nd-level spell. | lvl=4
4 | Symphony of the Elysian Heart (Keyboard, Wind) | You and one ally per bard level within 30 ft. move and attack as with [[Freedom of Movement]] while you perform. Feat or 3rd-level spell. | lvl=7
4 | Symphony of Hidden Name 468’s Ascent (Percussion, Wind) | Allies within 30 ft. are immune to one chosen condition (charm, dazed, fear, magical sleep, paralysis, staggered or stunned) while they hear you. Feat or 3rd-level spell. | lvl=7
4 | The Tragedy of False Hope (Oratory, Sing) | One target within 30 ft. is flat-footed while you perform (Will negates). A gift to a rogue or a sneak-attacking party. Feat or 2nd-level spell. | lvl=4
4 | Pageant of the Peacock (Act, Dance) | +4 on Bluff, and use Bluff in place of any Int check or Int-based skill check; +4 Disguise to pass as high-born. The face who never took Knowledge. Feat or 2nd-level spell. | lvl=4
4 | Hymn of Restorative Harmonics (Sing, Wind) | Allies within 30 ft. get a new save to end one of exhausted, fatigued, nauseated, sickened, staggered or stunned. Feat or 3rd-level spell. | lvl=6
4 | Life Budding in Salted Earth (Sing, String, Wind) | Fast healing 1 for all allies within 30 ft. while you perform; spend more rounds for more. Free healing between fights. Feat or 3rd-level spell. | lvl=4
4 | Song of Hidden Lost Kingdom (Oratory, Sing) | Allies within 30 ft. get a free attack of opportunity when dropped below 0 or hit hard. Feat or 4th-level spell. | lvl=10
4 | Triple Time (Percussion, String, Wind) | +10 ft. land speed for one ally per bard level for 1 hour. Cheap: a 1st-level spell known. | lvl=3
4 | The Rheumy Refrain (Sing) | One target that fails a Will save can only move or make a single melee attack each round without a concentration check. Feat or 2nd-level spell. | lvl=5
3 | The Lullaby of Ember the Ancient (Sing) | One chosen creature within close range sleeps as [[Deep Slumber]] while you perform, with no Hit Dice priority. Feat or 3rd-level spell. | lvl=7
3 | Dirge of the Torn Sail (Sing, String) | Creatures within 30 ft. flee from you as [[Command, Greater]] while you perform (Will negates). Feat or 2nd-level spell. | lvl=7
3 | Death of Heroes (Oratory, Sing) | One target is shaken and cannot see or hear its allies while you perform (Will negates). Breaks enemy teamwork and healing. Feat or 3rd-level spell. | lvl=7
3 | Rondeau of Heavenly Order (Sing) | One enemy per bard level can move only in straight lines (Will negates). Feat or 2nd-level spell. | lvl=4
3 | Melody of Surrender (Sing, Wind) | One target per bard level within close range takes –2 on saves against enchantment (Will negates). Sets up an enchanter's big spell. Feat or 2nd-level spell. | lvl=4
3 | At the Heart of It All (String, Wind) | After 5 rounds, learn a target's motives and gain +4 on Charisma checks against it (Will negates). Feat or 3rd-level spell. | lvl=7
3 | Banshee’s Requiem (Sing) | Living creatures you choose within 30 ft. gain 2 negative levels each round (Fortitude negates). Costs 3 rounds per round. Feat or 6th-level spell. | lvl=17
3 | Symphony of the Dark Prince (Sing) | One target levitates as [[Reverse Gravity]] while you perform. Takes a flyer or a melee brute out of the fight. Feat or 5th-level spell. | lvl=15
3 | The Sea Is Now My Sky (Sing, String) | You and up to one ally per bard level gain a swim speed of 40 ft. Feat or 3rd-level spell. | lvl=9
3 | Hidden Water Serpent's Spiraling Ascent (Act, Dance) | A cyclone beside you grows 15 ft. each round; as a move action it lifts a willing ally to any height it has reached. Feat or 3rd-level spell. | lvl=7
3 | Music Beyond the Spheres (Dance, Sing, String) | A [[Limited Wish]] interpreted by a Dark Tapestry entity, for 2 Con or Wis drain; a [[Wish]] at 17 ranks for a 25,000 gp item and 4 drain. Powerful and dangerous. Feat or 5th-level spell. | lvl=13
3 | Ballad of the Warding Princess (Oratory, Sing) | Soft cover against all attacks for 10 minutes, at half speed. Feat or 4th-level spell. | lvl=10
3 | Endless Waltz of the Eldest (Dance, String) | One ally regains 3 hit points each round you perform, and its healing spells heal 3 more. Feat or 2nd-level spell. | lvl=4
3 | The House of Imaginary Walls (Act) | A mimed wall (hardness 8, 90 hp) that is real for creatures that see you perform and fail a Will save. Allies can choose to believe it and use it as a bridge. Feat or 4th-level spell. | lvl=10
2 | Melody of Frightful Death (String) | Creatures within 30 ft. take 1d6 acid, cold or fire damage (Will negates). Too little damage. Feat or 3rd-level spell. | lvl=7
2 | The Quickening Pulse (Percussion, Wind) | Enemies within 30 ft. take 1d6 damage (save negates); creatures immune to critical hits are unaffected. Feat or 3rd-level spell. | lvl=7
2 | Rat Quadrille (Percussion, Sing) | One target takes –2 on attack rolls and –4 on concentration for 10 minutes. Feat or 2nd-level spell. | lvl=4
2 | The Dance of 23 Steps (Dance) | A dodge bonus to AC for you, with penalties on your attacks and concentration. Feat or 2nd-level spell. | lvl=4
2 | Tales of Twisting Steel (Act, Oratory) | You and one adjacent creature share damage as [[Shield Other]]. Feat or 2nd-level spell. | lvl=3
2 | Exhilarating Prayer of Grace (Dance) | Observers gain a bonus on Acrobatics and CMD equal to 1/5 your bard level for 10 minutes. Feat or 2nd-level spell. | lvl=4
2 | Stirring Discourse of the Mind (Oratory) | +4 insight on library research and identifying items for listeners. Feat or 2nd-level spell. | lvl=4
2 | Dance of Captivating Desire (Dance) | One creature's Bluff and Diplomacy DCs drop each round it fails a Will save, and it takes a penalty against your enchantments. Feat or 2nd-level spell. | lvl=5
2 | The Dance of Kindled Desires (Dance) | Learn what one creature wants most and trade it for a service (Will negates). A negotiation tool. Feat or 2nd-level spell. | lvl=5
2 | Illusion’s Decree (Comedy, Oratory) | +4 on saves to disbelieve illusions while you perform. Feat or 2nd-level spell. | lvl=5
3 | Kaminari Drums (Percussion) | After 5 rounds, a [[Flame Strike]] at your bard level, half electricity and half damage no resistance stops. Feat or 4th-level spell. | lvl=10
3 | The Requiem of the Fallen Priest-King (Oratory, Sing) | Within the next 10 minutes, once: a swift action for a nonmagical move or standard action (move after a full attack). Feat or 3rd-level spell. | lvl=10
2 | Night Queen's Fury (Act, Oratory) | You fall prone; any creature that damaged you in the last round is cursed as [[Bestow Curse]] (Will negates). Feat or 3rd-level spell. | lvl=7
2 | Vindictive Soliloquy (Act, Oratory, Sing) | After 5 rounds, call down bolts as a standard action; a DC 25 Perform check makes a bolt 5d10 sonic. Feat or 4th-level spell. | lvl=10
2 | The Winds of the Five Heavens (Act, Oratory) | After 3 rounds, a great wind as [[Control Winds]]. Feat or 4th-level spell. | lvl=10
2 | Wildsoul Aria (Sing, Wind) | One creature takes a [[Beast Shape I]] form, or [[Baleful Polymorph]] from caster level 10. Feat or 4th-level spell. | lvl=7
3 | Relentless Reprise (Keyboard, Sing, String, Wind) | When you end a performance, creatures within 30 ft. that fail a Will save take –4 on concentration, initiative and Perception for 1 day per bard level. A strong pre-fight debuff. Feat or 2nd-level spell. | lvl=4
2 | Spirit of the Horse (Strings) | Allies' animal companions, familiars and mounts that hear it gain [[Magic Fang, Greater]] at your bard level. Feat or 3rd-level spell. | lvl=7
2 | The Bear's Jig (String, Wing) | Grants an animal temporary intelligence while you play. Feat or 4th-level spell. | lvl=11
2 | Pallavi of Nirvana’s Blossoming (Dance) | A fixed aura of divine sunlight in a 100-ft. radius around you. For undead and light-sensitive foes. Feat or 4th-level spell. | lvl=11
2 | Hidden Name 932's Refuge (Dance, Oratory) | A 20-ft. hemisphere of [[Wall of Ice]] shelter until sunrise; only at dusk or in a storm. Feat or 4th-level spell. | lvl=10
2 | Legato Piece on the Infernal Bargain (String) | Call an extraplanar creature and bargain for its service. Feat or 4th-level spell. | lvl=11
2 | Song of the Stonebearers (Percussion, Sing) | Up to one creature per bard level ignores encumbrance and armor on skill checks and movement while you perform. Feat or 3rd-level spell. | lvl=7
2 | Minuet of the Midnight Ivy (Dance) | Climb walls and cross rough terrain while you dance. Feat or 2nd-level spell. | lvl=4
2 | Hidden Water Serpent's Raqs Hidden Name 998 (Dance) | One target per bard level squeezes through narrow spaces without penalty. Feat or 2nd-level spell. | lvl=5
2 | The Cat-Step (Dance) | Treat falls as shorter for 10 minutes. Feat or 2nd-level spell. | lvl=5
3 | Stone Face (Comedy, Oratory) | After 1 minute, the target is affected by [[Stone to Flesh]]. Rescue a petrified ally without a cleric. Feat or 3rd-level spell. | lvl=7
2 | The Dumbshow of Gorroc (Act, Comedy) | A 30-ft. cone or 60-ft. line of hot salt that harms only plants and oozes (1d6 per level, max 10d6). Feat or 2nd-level spell. | lvl=6
3 | Arrowsong's Lament (Oratory) | After an hour with a spellbook or scroll, add one spell from it to your spells known until you next rest: a bard spell of the associated level, or a sorcerer/wizard spell 2 levels lower. Feat or a spell known (its level sets the masterpiece's level). | lvl=3
2 | Anthem of Pageantry (String, Wind) | Dresses a room and your allies in illusory finery. Pure social flavour. Feat or 3rd-level spell. | lvl=7
2 | Lingering Leitmotif (Oratory, Sing) | Advertising jingles: buyers of the good or service gain temporary hit points. Merchant campaigns only. Feat or 2nd-level spell. | lvl=4
2 | Ballad of the Homesick Wanderer | Summoned non-native outsiders that hear it must save or pine for home. Feat or 2nd-level spell. | lvl=5
2 | Clamor of the Heavens (Percussion, Sing) | Evil creatures are blinded and deafened (shaken on a save). 5th-level spell only, no feat option. | lvl=10
2 | Toccata and Fugue of the Danse Macabre (Keyboard, Wind) | You and up to one ally per level are hidden from undead as [[Hide from Undead]]. Feat or 2nd-level spell. | lvl=4
3 | Fugue de Rue d'Hidden Name 1010 | A hemisphere that hedges out outsiders, aberrations and undead; its radius in feet is up to your Perform (string) check. Feat or 6th-level spell. | lvl=15
2 | Hymn of Sacred Lands (Oratory, Sing) | Protects the area around a home you have lived in for a month. 30 rounds. Feat or 5th-level spell. | lvl=16
2 | Wise King’s Saga (Oratory, Sing) | One creature within close range gains a [[Commune]] while you keep performing. Feat or 5th-level spell. | lvl=15
1 | Ancients' Flight (Oratory) | Compels dragons to perform the epic with you. Dragon campaigns only. Feat or 5th-level spell. | lvl=13
1 | Hidden Linnorm Father and the First King (String, Wind) | Riles dragons and frustrates lesser races. Dragon campaigns only. Feat or 2nd-level spell. | lvl=6
1 | The Canticle of Joy (Sing) | Curses one target with a Hidden Pain God eulogy. Evil and narrow. Feat or 3rd-level spell. | lvl=7
1 | Song of Extinction (Sing, String, Wind) | An [[Earthquake]] around you that uses all your performance for the day. Learned only from the Song of Extinction artifact. Feat or 6th-level spell. | lvl=15
1 | The Depths of the Mountain (Percussion, Wind) | An earthquake-like tremor after 10 rounds. Feat or 5th-level spell. | lvl=15
''', sort=True)
    c.p('Every masterpiece links to its full text. Many have long, situational effects: read the whole entry before you pay for one.', 'small')
