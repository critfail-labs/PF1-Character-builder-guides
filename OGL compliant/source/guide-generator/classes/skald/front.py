"""Skald tome: how to use, at a glance, abilities/races/traits, class features and capstones, playing the skald.

Race scores are from the race records in builder-ref; favored class bonuses are the skald entries in the skald class text (bq.py class
Skald --text, "Favored Class Options"), which the race records repeat (the kitsune record does not). Arrays were checked with
tools/tools_pointbuy.py. Class feature facts are from the skald class text.
"""
from guidegen import chapters
from guidegen.dsl import Table


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A skald is a war-poet. His raging song puts the whole party into a rage that never tires them: more Strength, more Constitution, '
        'better Will saves, and from 3rd level the rage powers he has learned. Around that sits a bard\'s spell list (0 to 6th, spontaneous, '
        'Charisma-based), medium armor with no spell failure, martial weapons and 3/4 BAB. This tome is meant to be the one book you need to '
        'build any skald: every class feature and capstone, how inspired rage works for each kind of ally, every rage power a skald can share '
        '(and the ones he can\'t take), every archetype, the skald sagas and bard masterpieces, the bard spell list as a skald uses it, feats '
        'by role with plans to 20th, and thirteen Build Paths, from the pouncing war chanter to the spell warrior and the dragon disciple.',
        'is the earliest skald level at which a single-classed skald can take or use the option. A skald casts 1st-level spells from 1st, 2nd '
        'from 4th, 3rd from 7th, 4th from 10th, 5th from 13th and 6th from 16th. Rage powers come at 3rd and every 3 levels after; a power\'s '
        'minimum barbarian level is checked against skald level.')


def glance(g):
    c = g.chapter('The Skald at a Glance', 'Who should play one, how a skald wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Fort, Will', '4 + Int', 'Spontaneous arcane, 0 to 6th (bard list)', 'Cha, then Str and Con']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Party buffer who fights in the front line. Inspired rage turns every martial ally into a small barbarian, and the rage '
                     'powers you pick reach all of them at once. Spells, versatile performance and bardic knowledge cover the rest.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Fortitude and Will, 4 + Int skills. All simple and martial weapons, light and medium armor and '
                        'shields (not tower shields). Skald spells have no arcane spell failure in light or medium armor or with a shield.'],
        ['**Key abilities**', 'Charisma sets spell DCs, bonus spells and raging song rounds (3 + Cha at 1st, +2 a level). Strength and '
                              'Constitution make you a fighter; inspired rage raises both on you too.'],
        ['**Strengths**', 'A party-wide rage from 1st level that costs no one fatigue; rage powers such as pounce or a spirit slam shared with '
                          'every ally; medium armor casting; [[Haste]], [[Good Hope]] and [[Heroism]] from the bard list; spell kenning '
                          'for any cleric or wizard spell in a pinch.'],
        ['**Weaknesses**', 'Inspired rage penalises allies who cast or use Dex-, Int- and Cha-based skills; they must refuse it. Few spells '
                           'known, 3rd-level spells only at 7th, and a rage power only every 3 levels. Only 4 + Int skills.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a skald does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Party rage leader | Inspired rage plus the beast totem line: natural armor for the whole party, then pounce for every ally from 12th. Best with a martial party. The default. | ref=no
4 | Front-line buffer | A two-handed weapon, Power Attack, medium armor and [[Haste]]. You hit as hard as the fighter while your song lifts everyone. | ref=no
4 | Spell support | Cha first, [[Good Hope]], [[Heroism]], [[Saving Finale]] and control spells. Spell kenning reaches any cleric or wizard spell. | ref=no
4 | Weapon enchanter | The [[Spell Warrior]] trades rage for a song that adds enhancement bonuses and weapon abilities to the party\'s weapons, with no skill or casting penalty. | ref=no
3 | Mage hunter | Superstition, witch hunter, disruptive and spellbreaker for every raging ally. | ref=no
3 | Archer or Dex party | The [[Urban Skald]]\'s controlled rage can raise Dex instead of Str and keeps skills and spells open. | ref=no
3 | Face and lore | Bardic knowledge, lore master and versatile performance, but only 4 + Int skills. | ref=no
2 | Blaster | Sonic spells and the [[Herald of the Horn]]\'s horn blasts. The list has few damage spells. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the fight', '[[Heroism]] on yourself or the strongest ally (10 minutes a level). Allies who will cast decide now that they '
                             'will refuse the song.'],
        ['Round 1', 'Start the raging song: a standard action at 1st, a move action from 7th, a swift action from 13th. From 7th, start it and '
                    'cast [[Haste]] in the same turn.'],
        ['Round 2+', 'Keep the song going (a free action each round) and fight, or cast: you are not limited by your own inspired rage. '
                     '[[Good Hope]], [[Glitterdust]] or a quick heal.'],
        ['When an ally fails', '[[Saving Finale]] ends the song for a reroll of a failed save; restart the song next turn.'],
        ['After the fight', 'Stop the song to save rounds. A wand of [[Cure Light Wounds]] or the fast healing from [[Skald\'s Vigor]].'],
    ], [0.18, 0.82], small=False)
    c.h('Level by level: what you get and what to do')
    c.table(['Level', 'New for you', 'Do this'], [
        ['1st', 'Raging song (inspired rage), spells, Scribe Scroll', 'Sing every fight. [[Grease]] or [[Hideous Laughter]] and [[Saving Finale]].'],
        ['3rd', 'First rage power, song of marching', 'Lesser beast totem, superstition or lesser spirit totem. Power Attack at 3rd.'],
        ['4th', '2nd-level spells, uncanny dodge', '[[Heroism]], [[Glitterdust]], [[Mirror Image]].'],
        ['5th', 'Spell kenning 1/day', 'Keep a 1st or 2nd-level slot for a cleric or wizard spell you lack ([[Lesser Restoration]], [[Web]]).'],
        ['7th', '3rd-level spells, move-action song', 'Song and [[Haste]] on round 1. [[Good Hope]] next.'],
        ['10th', '4th-level spells, dirge of doom', '[[Freedom of Movement]], [[Dimension Door]]. Foes within 30 ft. are shaken.'],
        ['12th', 'Rage power, inspired rage +4 Will', 'Greater beast totem: pounce for every raging ally.'],
        ['13th', '5th-level spells, swift-action song', 'Song, move and full attack in one turn. [[Heroism, Greater]].'],
        ['14th', 'Song of the fallen', 'Bring a dead ally back to fight for a round of song each round.'],
        ['16th', '6th-level spells, +6 Str and Con', '[[Brilliant Inspiration]], [[Heroes\' Feast]].'],
        ['20th', 'Master skald or another capstone', 'No AC penalty or skill limits, rages stack, an extra attack for every ally.'],
    ], [0.1, 0.33, 0.57], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first, then Strength and Constitution', key='abilities')
    c.bottom('Charisma 16 to 18 after race for spells and rounds, Strength 14 to 17 for the weapon, Constitution 14. Dex 12 is enough in '
             'medium armor. A spell-support skald puts Cha first and takes Str 14; a front-line skald puts Str and Cha level and dumps nothing '
             'but Int or Wis.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs, bonus spells, raging song rounds (3 + Cha modifier at 1st), lesser spirit totem\'s slam for every '
                              'ally, and Perform for versatile performance.'],
        ['4', '**Strength**', 'Attack and damage in melee. Inspired rage adds +2 morale (+4 at 8th, +6 at 16th) on you too.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. Inspired rage adds the same morale bonus.'],
        ['3', '**Dexterity**', 'AC up to the armor\'s maximum, initiative and Reflex, your weak save. 12 to 14 in medium armor.'],
        ['2', '**Intelligence**', '4 + Int skills. 10 is the usual dump; 12 if you want Perception and a Knowledge.'],
        ['2', '**Wisdom**', 'Will is good already and inspired rage adds to it. Perception and Sense Motive.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy unless named)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['War chanter (25-point buy)', '16', '13', '14', '10', '10', '15', 'Str and Cha level; +2 race to either. The default.'],
        ['Front-liner (25-point buy)', '17', '12', '14', '10', '10', '14', 'Str first; Cha 16 after a +2 race.'],
        ['Spell support (25-point buy)', '14', '12', '14', '10', '10', '17', 'Cha 19 after race. Spirit totem and spells.'],
        ['Archer (25-point buy)', '12', '16', '13', '10', '10', '16', 'The urban skald: controlled rage on Dex.'],
        ['War chanter (20-point buy)', '14', '12', '13', '10', '10', '16', 'Cha 18 after race.'],
        ['War chanter (15-point buy)', '14', '12', '13', '10', '10', '14', 'Thin; take [[Toughness]] or Skald\'s Vigor early.'],
    ], [0.3, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.34], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the skald entries in the skald class text. A race with no skald entry takes +1 hit point or +1 skill '
        f'rank a level. Races beyond the Core Rulebook are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: one extra skald spell known each level, at least a level below your highest. Spells known are the skald\'s bottleneck. | abilities=+2 any
5 | Half-Orc | A flexible +2, darkvision and orc ferocity. Favored class: +1 raging song round a level. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus and low-light vision. Favored class: +1 raging song round a level. | abilities=+2 any
4 | Suli | Str and Cha, the skald\'s two best scores. No skald favored class entry. | abilities=+2 Str, +2 Cha, –2 Int
4 | Aasimar | Wis and Cha, darkvision and resistances. No skald favored class entry. | abilities=+2 Wis, +2 Cha
4 | Shabti | Con and Cha. Favored class: +1/2 to bardic knowledge. | abilities=+2 Con, +2 Cha
3 | Grippli | Dex and Wis, Small. Favored class: +1 raging song round a level. Only for a Dex build. | abilities=+2 Dex, +2 Wis, –2 Str
3 | Gnome | Con and Cha, Small. Favored class: +1 on concentration for skald spells. Small means less weapon damage. | abilities=+2 Con, +2 Cha, –2 Str
3 | Dwarf | Con and Wis. Favored class: 1% less spell failure in heavy armor, and Heavy Armor Proficiency once it reaches 10%. Weak Cha. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Merfolk | Dex, Con and Cha. Favored class: the human\'s extra spell known. A land speed of 5 ft. | abilities=+2 Dex, +2 Con, +2 Cha
3 | Kitsune | Dex and Cha, –2 Str. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Gathlain | Dex and Cha, Small. Favored class: +1/2 on Acrobatics to avoid attacks of opportunity and on Perform while singing. | abilities=+2 Dex, +2 Cha, –2 Con
2 | Elf | Dex and Int, –2 Con. Favored class: +1/4 to well-versed (up to +8). | abilities=+2 Dex, +2 Int, –2 Con
2 | Halfling | Dex and Cha, –2 Str, Small. Favored class: +1/2 on critical confirmation with a dagger, sling or halfling weapon. | abilities=+2 Dex, +2 Cha, –2 Str
1 | Duskwalker | Dex and Wis, –2 Con. Favored class: +1/2 to bardic knowledge. | abilities=+2 Dex, +2 Wis, –2 Con
''', extra='abilities')
    c.h('Skills')
    c.p('4 + Int skill ranks a level. Perform (oratory, percussion, sing, string or wind) is a class skill; the official FAQ adds wind and its '
        'versatile performance (Diplomacy and Handle Animal). Versatile performance makes one Perform skill stand in for two others.', 'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Perform (oratory)**', 'Versatile performance for Diplomacy and Sense Motive, and the prerequisite for most sagas and masterpieces.'],
        ['4', '**Perception**', 'A class skill. Everyone needs it.'],
        ['4', '**Intimidate**', 'Versatile performance through percussion; a class skill; demoralize in combat. Fierce fortitude needs ranks.'],
        ['3', '**Knowledge** (any)', 'Bardic knowledge adds 1/2 level, untrained. One or two ranks in arcana or planes are worth it for lore master.'],
        ['3', '**Use Magic Device**', 'Wands of cure spells and scrolls of spells you lack.'],
        ['3', '**Spellcraft**', 'Identify spells and items.'],
        ['2', '**Climb**, **Swim**', 'Strength skills that inspired rage boosts; song of strength adds 1/2 level.'],
    ], [0.08, 0.3, 0.62], small=False)
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Starting the song before the enemy acts is the whole game. |
4 | Hidden Plateau Clans Spirit Singer | Once a day, act in the surprise round to start a raging song. A race trait for a Hidden Plateau Clans or Hidden Slaver Tribes human. |
3 | Magical Lineage | One spell counts as 1 level lower for metamagic. |
3 | Bloodthirsty | +1 damage when you drop a foe or confirm a critical hit. |
3 | Focused Mind | +2 on concentration checks. For a skald who casts in melee. |
3 | Arcane Temper | +1 on concentration and initiative. |
2 | Courageous | +2 on saves against fear. |
2 | Deft Dodger | +1 Reflex, your weak save. |
1 | Ear for Music | +1 on one Perform skill. Needs a faith requirement in its text. |
2 | Dangerously Curious | +1 Use Magic Device, a class skill. |
''')
    c.p('Two traits at 1st level, from different categories. Reactionary, Bloodthirsty, Courageous and Deft Dodger are Combat; Magical Lineage, '
        'Focused Mind, Arcane Temper and Dangerously Curious are Magic; Ear for Music is Religion; Hidden Plateau Clans Spirit Singer is a race trait.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 4 + Int skills · spells 0 to 6th', key='class-features')
    c.bottom('Raging song and its inspired rage are the class: plan every build around who will accept the song. Rage powers come at 3rd and '
             'every 3 levels and reach every raging ally (see [[ch:rage-powers]]). Spells come from the bard list with medium armor and no '
             'spell failure. Most archetypes trade spell kenning, lore master or one of the minor songs.')
    c.rated('feature', '''
5 | Raging song | Rounds a day: 3 + Cha modifier, +2 a level. Starting a song is a standard action (move from 7th, swift from 13th); keeping it going is free. It can\'t be disrupted, and it counts as bardic performance for feats and items (so [[Lingering Performance]] works). You can learn bard masterpieces. | lvl=1; db=Skald
5 | Inspired rage | Allies who accept the song gain +2 morale on Str and Con and +1 morale on Will, and take –1 AC. Will rises by 1 at 4th, 8th, 12th, 16th and 20th; Str and Con rise to +4 at 8th and +6 at 16th. No fatigue afterwards. Allies other than you can\'t use Cha-, Dex- or Int-based skills (except Acrobatics, Fly, Intimidate and Ride) or anything that needs patience or concentration. | lvl=1; db=Skald
5 | Spells | Spontaneous arcane spells from the bard list, 0 to 6th, Cha-based. No spell failure in light or medium armor or with a shield; every skald spell has a verbal component. | lvl=1; db=Skald
5 | Rage powers | At 3rd and every 3 levels: a rage power that you and every ally in your inspired rage gain, at your skald level. No power that needs a standard action or rounds of rage. See [[ch:rage-powers]]. | lvl=3; db=Skald
4 | Damage reduction | DR 1/— at 9th, 2/— at 14th, 3/— at 19th, for you and every ally in your inspired rage. | lvl=9; db=Skald
4 | Spell kenning | Once a day at 5th (twice at 11th, three times at 17th), cast any bard, cleric or sorcerer/wizard spell with a skald slot of the same level. It takes at least a full round. | lvl=5; db=Skald
4 | Master skald | At 20th: no AC penalty or skill limits for allies, allies with their own rage use its powers freely, and every ally gets an extra attack on a full attack, as haste. | lvl=20; db=Skald
3 | Dirge of doom | From 10th, the song makes enemies within 30 ft. who hear it shaken. Sonic, mind-affecting fear. It never makes them frightened. | lvl=10; db=Skald
3 | Song of the fallen | From 14th, 1 round of song brings a dead ally within 60 ft. back to life, staggered, as raise dead. Each round costs 1 more round per ally; the ally dies when the song ends. | lvl=14; db=Skald
3 | Versatile performance | At 2nd, one Perform skill (oratory, percussion, sing, string or wind) replaces two skills. Another at 7th, 12th and 17th. | lvl=2; db=Skald
3 | Uncanny dodge | At 4th: not flat-footed, keep Dex against invisible attackers. Improved uncanny dodge (can\'t be flanked) at 8th. | lvl=4; db=Skald
3 | Bardic knowledge | Half your level (minimum +1) on all Knowledge checks, and all Knowledge checks untrained. | lvl=1; db=Skald
3 | Lore master | From 7th, take 10 on any Knowledge check you have ranks in, and take 20 as a standard action once a day (twice at 13th, three times at 19th). | lvl=7; db=Skald
2 | Song of strength | From 6th, once a round, allies within 60 ft. add half your level to a Str check or Str-based skill check. | lvl=6; db=Skald
2 | Song of marching | From 3rd, 1 round of song lets allies hustle for an hour as if walking. Overland travel only. | lvl=3; db=Skald
2 | Well-versed | +4 on saves against bardic performance and sonic or language-dependent effects. | lvl=2; db=Skald
2 | Scribe Scroll | A bonus feat at 1st. | lvl=1; db=Skald
3 | Weapon and armor proficiency | All simple and martial weapons, light and medium armor, shields except tower shields. Heavy armor causes spell failure for somatic spells. | lvl=1; db=Skald
''', sort=True)
    c.h('Spells known by level (not raised by Charisma)')
    k = ref.klass('Skald')['rec']
    ords = ['0', '1st', '2nd', '3rd', '4th', '5th', '6th']
    rows = []
    for lvl in range(1, 21):
        row = k['known'][str(lvl)]
        rows.append([str(lvl)] + [('—' if v is None else str(v)) for v in row])
    c.blocks.append(Table(['Lvl'] + ords, rows, [0.16] + [0.12] * 7, title='Spells known (the class\'s Table 1–11)'))
    c.p('At 5th and every 3 levels after, swap one spell known for another of the same level, at least a level below your highest. Source: '
        'the skald class table in the reference files.', 'small')
    c.h('Level table (skald 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Skald', casting=True))
    c.p('Spells per day before bonus spells from Charisma. Source: the skald class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('The skald\'s own capstone is master skald. Chronicle of Legends lets you take one of the capstones below in its place. An archetype '
        'that trades master skald away (battle scion, fated champion, spell warrior, twilight speaker) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Master skald | The class capstone: no AC penalty or skill limits for allies, rages that stack (official FAQ), and an extra attack for every ally on a full attack. Hard to beat in a martial party. | lvl=20; ref=no
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: Str and Cha. | lvl=20; src=Chronicle of Legends; db=Skald
3 | Great Kenning | The skald\'s own Chronicle capstone: three more uses of spell kenning a day and one more spell list to draw from. | lvl=20; src=Chronicle of Legends; db=Skald
3 | Deep Magics | One more spell known of each level you cast. | lvl=20; src=Chronicle of Legends; db=Skald
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; src=Chronicle of Legends; db=Skald
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers chosen with the GM. | lvl=20; src=Chronicle of Legends; db=Skald
2 | The Boss | Leadership with ten times the followers. | lvl=20; src=Chronicle of Legends; db=Skald; ask={ask["leadership"]}
''', sort=True)


def playing(g, ask):
    c = g.chapter('Playing the Skald', 'Who accepts the song, budgeting rounds, and what stacks', key='playing')
    c.bottom('Sing every fight from round 1, keep it going while foes stand, and stop when the last one drops. Martial allies accept; '
             'casters and skill users refuse, turn by turn. You yourself can still cast while you sing. Your rage powers and DR reach only '
             f'allies who accept. How spellcasting allies handle it is Ask Your GM #{ask["casters"]}.')
    c.h('Who should accept inspired rage')
    c.table(['Ally', 'Accept?', 'Why'], [
        ['**Fighter, barbarian, cavalier, monk**', 'Yes', '+2 Str and Con (+6 at 16th), Will, your rage powers and DR. The –1 AC is small.'],
        ['**Barbarian or bloodrager in their own rage**', 'Usually', 'They use their own rage\'s numbers (no fatigue) but not their rage '
                                                                     'powers unless they rage themselves. The official FAQ: rages don\'t stack (choose one) until master skald.'],
        ['**Archer, rogue, swashbuckler**', 'Sometimes', 'Str adds to damage only with thrown weapons or a composite bow\'s rating. They lose '
                                                          'Stealth, Disable Device and other Dex skills while it lasts.'],
        ['**Wizard, sorcerer, cleric, druid**', 'No', 'No spellcasting or concentration under inspired rage. They refuse each turn and lose '
                                                       'nothing. An ally who switches to melee can accept that turn.'],
        ['**Animal companions and summons**', 'Yes', 'They hear the song and are allies. Claws and pounce from the beast totem line suit them.'],
        ['**You**', 'Always', 'You gain the song and your rage powers, but the skill and concentration limits apply only to "allies other than '
                              'the skald": you cast while you sing.'],
    ], [0.3, 0.12, 0.58], small=False)
    c.h('Rounds of raging song')
    c.table(['Level', 'Rounds a day (Cha 18)', 'What it means'], [
        ['1st', '7', 'One fight. Lingering Performance stretches it.'],
        ['5th', '15', 'Three fights of five rounds.'],
        ['10th', '25', 'Every fight, with rounds left for song of marching and the minor songs.'],
        ['15th', '35', 'Song of the fallen costs a round per ally per round on top.'],
        ['20th', '45', 'Rarely short.'],
    ], [0.1, 0.25, 0.65], small=False)
    c.p('3 + Cha modifier at 1st, +2 a level. With Cha 18 (+4) that is 7 at 1st. The half-elf, half-orc and grippli favored class bonus adds '
        '1 a level; [[Extra Performance]] adds 6. [[Lingering Performance]] keeps the effect 2 rounds after you stop, so you can stop every third round.', 'small')
    c.h('What stacks with inspired rage')
    c.table(['Effect', 'With inspired rage'], [
        ['**Other rages** (barbarian rage, bloodrage, the rage spell)', 'Don\'t stack: each creature keeps one rage (official FAQ). Master skald is '
                                                                       'the exception.'],
        ['**[[Heroism]], [[Good Hope]]**', 'Morale bonuses on attack, damage and skills stack with rage\'s Str and Con (different numbers). '
                                          'Morale bonuses on Will don\'t stack with rage\'s Will bonus.'],
        ['**[[Haste]]**', 'Stacks. Cast it on round 1 from 7th, when the song is a move action.'],
        ['**Bard\'s inspire courage**', 'Competence on attack and damage stacks; its morale bonus on saves overlaps on Will.'],
        ['**Superstition**', 'A raging ally with it must save against all spells, even yours: cast [[Haste]] before the song, or skip superstition.'],
    ], [0.36, 0.64], small=False)
