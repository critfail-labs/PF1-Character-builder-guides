"""Bard tome: how to use, at a glance, abilities/races/traits, class features."""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A bard wins fights by making everyone else better. This tome is meant to be the one book you need to build any bard: every class '
        'feature, bardic performance, versatile performance pick, archetype and masterpiece in the reference set is rated, every spell on the bard '
        'list is listed by level (the ones worth a spell known are rated), and the Build Paths chapter shows how to put the pieces together for '
        'thirteen different kinds of bard, from the classic maestro to a scimitar-dancing dervish and a bow-singing archer.',
        'is the earliest bard level at which a single-classed bard can take the option. For masterpieces it is the level at which a bard can first have '
        'the Perform ranks the masterpiece needs (ranks = level).')


def glance(g):
    c = g.chapter('The Bard at a Glance', 'Who should play one, and how a bard wins fights', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Casting', 'Key ability'],
            [['d8', '3/4', 'Ref, Will', '6 + Int', 'Spontaneous arcane, 0 to 6th', 'Charisma']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Party force multiplier, face and skill expert. A bard turns a group of martial characters into a much stronger one with '
                     '[[Inspire Courage]] and [[Haste]], talks the party past problems, and knows something about everything.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Reflex and Will, 6 + Int skills. Simple weapons plus longsword, rapier, sap, short sword, shortbow '
                        'and whip; light armor and shields. Bard spells have no arcane spell failure in light armor or with a shield (except a tower shield).'],
        ['**Key ability**', 'Charisma sets spell DCs, bonus spells, performance rounds per day and the face skills. Perform ranks matter too: they '
                            'unlock masterpieces and feed versatile performance.'],
        ['**Strengths**', 'The best party buff in the game from 1st level, spells that combine buffs, control and healing, more skill points and '
                          'more Knowledge than anyone, and a spontaneous list that never needs a guess in the morning.'],
        ['**Weaknesses**', 'Spells stop at 6th level and a bard learns few of them. Alone, a bard has modest damage. Performances use your action '
                           'economy (standard, then move, then swift action to start).'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a bard does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Maestro (core buffer) | [[Inspire Courage]] with [[Lingering Performance]], plus [[Haste]], [[Good Hope]] and [[Heroism]]. Helps every party and stays useful to 20th. The sample build. | ref=no
5 | Face and skill expert | Versatile performance turns one Perform skill into two others; bardic knowledge and jack-of-all-trades cover the rest. | ref=no
4 | Enchanter and controller | [[Hideous Laughter]], [[Hold Person]], [[Confusion]], [[Hold Monster]] and [[Irresistible Dance]] with Spell Focus (enchantment). Many foes are immune to mind-affecting magic. | ref=no
4 | Melee bard (dervish) | A Hidden Sun Goddess Dervish's battle dance doubles your performance bonuses on yourself only, and Dervish Dance adds Dex to damage. A real front-liner. | ref=no
4 | Skill monkey and trapfinder | The Archaeologist trades performances for luck, rogue talents and trapfinding. | ref=no
3 | Debuffer | A Court Bard's satire or a dirge of doom lowers enemy attacks, damage and saves instead of raising yours. Better when the party has few martial characters. | ref=no
3 | Archer | A shortbow and the shooting feats, buffed by your own inspire courage. The Arrowsong Minstrel adds wizard attack spells. A full-BAB archer still hits harder. | ref=no
3 | Healer | Wands of cure spells and a Songhealer's enhanced healing. Works, but a bard heals best by preventing damage. | ref=no
2 | Blaster | The Sound Striker's wordstrike and a few sonic spells. Damage stays low next to a sorcerer. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Before the fight', '[[Heroism]] (10 minutes per level) on the strongest martial ally. From 5th, [[Good Hope]] is worth casting in the round before you open a door.'],
        ['Round 1', 'Start [[Inspire Courage]] (a move action from 7th, swift from 13th), then cast [[Haste]] on the party with your standard action.'],
        ['Round 2+', 'Control or debuff: [[Glitterdust]], [[Hold Person]], [[Confusion]] or [[Slow]]. If the fight is won, swap to a weapon or a wand. Keep performing.'],
        ['When an ally fails', 'Immediate-action spells: [[Saving Finale]] rerolls a failed save, [[Timely Inspiration]] and [[Gallant Inspiration]] turn a miss into a hit.'],
        ['Defence', '[[Mirror Image]] and [[Displacement]]; stay out of reach unless you are a melee bard. [[Vanish]] or [[Dimension Door]] to escape.'],
        ['After the fight', 'Wand of [[Cure Light Wounds]], or [[Soothing Performance]] from 12th.'],
    ], [0.18, 0.82], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma first; then Dex and Con to survive', key='abilities')
    c.bottom('Charisma sets everything a bard casts and performs. After that, Dexterity and Constitution keep you alive; a melee bard wants Dex '
             'high for Dervish Dance or Fencing Grace. Intelligence adds skills to an already skill-rich class. Strength is a dump stat for almost every bard.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs, bonus spells, bardic performance rounds (4 + Cha modifier at 1st) and every face skill. Start at 17 or 18 after race.'],
        ['4', '**Dexterity**', 'AC in light armor, initiative, Reflex and ranged attacks. A finesse or dervish bard puts it second and raises it.'],
        ['4', '**Constitution**', 'Hit points and Fortitude, your weak save. 14 is the usual minimum.'],
        ['3', '**Intelligence**', 'More skill ranks on top of 6 per level. 12 is plenty; 10 is fine with a human\'s bonus rank.'],
        ['2', '**Wisdom**', 'Will is already good. Perception and Sense Motive are often covered by versatile performance.'],
        ['1', '**Strength**', 'Only a Strength-based melee bard wants it. Everyone else dumps it and watches carrying capacity.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Maestro (25-point buy)', '8', '14', '14', '12', '12', '17', 'The sample build\'s array (before its custom race).'],
        ['Maestro (20-point buy)', '8', '14', '14', '9', '10', '17', 'Cha 17 + 2 racial = 19; first level-up makes it 20.'],
        ['Maestro (15-point buy)', '8', '12', '12', '10', '10', '17', 'Take [[Toughness]] early.'],
        ['Dervish (25-point buy)', '8', '16', '14', '12', '10', '16', 'Dex for attack and damage with a scimitar.'],
        ['Archer (25-point buy)', '8', '16', '14', '12', '10', '16', 'Dex for the bow; Cha still runs the performance.'],
        ['Archaeologist (25-point buy)', '8', '17', '14', '12', '12', '14', 'Luck is not Cha-based; Cha only feeds spells and rounds.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the bard entries in the reference files. Races with no bard entry there take +1 hit point or +1 skill rank per level.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat at 1st and a bonus skill rank every level. Put the +2 in Charisma. The extra feat buys [[Lingering Performance]] and [[Spell Focus]] at 1st. | abilities=+2 any
4 | Half-Elf | +2 to any score, Skill Focus at 1st, elven immunities and low-light vision. Can take human and elf options. | abilities=+2 any
4 | Aasimar | Cha and Wis, darkvision 60 ft., acid/cold/electricity resistance 5. Favored class: treat the bard as +1/6 level higher for one chosen performance. | abilities=+2 Wis, +2 Cha
4 | Kitsune | Cha and Dex together: the finesse or dervish bard's race. Favored class: +1/2 on Bluff to lie and on Diplomacy to gather information. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Half-Orc | +2 to any score, darkvision, orc ferocity. Favored class: +1 bardic performance round per day. | abilities=+2 any
4 | Vishkanya | Dex and Cha, low-light vision, poison resistance and toxic spittle. Favored class: +1 bardic performance round per day. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Ifrit | Dex and Cha, fire resistance 5, burning hands once a day. Favored class: +1/6 to the number of creatures you can fascinate. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Catfolk | Dex and Cha, low-light vision, cat's luck. Favored class: +1/2 to bardic knowledge. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Merfolk | +2 Dex, Con and Cha, but a land speed of 5 ft. Favored class: 1/6 of a new masterpiece. Unplayable on land without magic. | abilities=+2 Dex, +2 Con, +2 Cha
3 | Gnome | Con and Cha, Small (+1 AC and attack), illusion spell-like abilities. No bard favored class entry in the reference files. | abilities=+2 Con, +2 Cha, –2 Str
3 | Halfling | Dex and Cha, Small, +1 on all saves, +2 Perception. A good finesse bard. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Fetchling | Dex and Cha, darkvision and low-light vision, cold and electricity resistance. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Changeling | Wis and Cha, but –2 Con. Natural claws. | abilities=+2 Wis, +2 Cha, –2 Con
2 | Tiefling | No Cha by default (+2 Dex, +2 Int, –2 Cha); some variant heritages change the modifiers. Check the race file. | abilities=+2 Dex, +2 Int, –2 Cha
1 | Dwarf | –2 Cha. Its bard favored class reduces spell failure in medium armor, which only matters for a bard who casts in medium armor. | abilities=+2 Con, +2 Wis, –2 Cha
''', extra='abilities')
    c.callout('tip', 'Custom races (25 RP)',
              'The sample builds use a 25 RP custom race at the monstrous power level, as the level-12 standard allows: Advanced (physical) ability '
              'modifiers with +4 Cha, Advanced Charisma twice, Flexible Bonus Feat, Greater Lucky and darkvision. Confirm custom races at any other table '
              '(Ask your GM #1 lists the points to agree).')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Going first lets inspire courage and [[Haste]] land before the enemy acts. |
3 | Magical Lineage | One chosen spell counts as 1 level lower for metamagic. Good with [[Persistent Spell]] on [[Hold Person]]. |
3 | Focused Mind | +2 on concentration checks. For a bard who casts in melee. |
3 | Arcane Temper | +1 concentration and +1 initiative (does not stack with Reactionary's trait bonus). |
2 | Fate's Favored | +1 to any luck bonus. Strong only with a steady luck source, such as the Archaeologist's luck. |
2 | Dangerously Curious | +1 Use Magic Device, already a bard class skill. |
''')
    c.p('Two traits at 1st level, from different categories. Reactionary is a combat trait; Magical Lineage is a magic trait.', 'small')


def class_features(g, ref):
    c = g.chapter('Class Features and Capstone', 'd8 · 3/4 BAB · good Ref and Will · 6 + Int skills', key='class-features')
    c.bottom('Spells, bardic performance and versatile performance are the class. Everything else is a bonus. Most archetypes trade away '
             'the small features (bardic knowledge, well-versed, lore master, jack-of-all-trades); check what a trade costs in [[ch:archetypes]].')
    c.rated('feature', '''
5 | Spells | Spontaneous arcane casting from Charisma, 0 to 6th level. No arcane spell failure for bard spells in light armor or with a shield. | lvl=1; db=Bard
5 | Bardic performance | Rounds per day equal to 4 + Cha modifier, +2 per bard level after 1st. Starting one is a standard action, a move action from 7th and a swift action from 13th. See [[ch:performance]]. | lvl=1; db=Bard
4 | Versatile performance | Use a Perform skill's bonus in place of two other skills. Again at 6th, 10th, 14th and 18th. See [[ch:performance]]. | lvl=2; db=Bard
3 | Bardic knowledge | Add half your bard level (minimum +1) on all Knowledge checks, and make all Knowledge checks untrained. | lvl=1; db=Bard
3 | Lore master | Take 10 on any Knowledge check you have ranks in, even when threatened or distracted; take 20 as a standard action once a day (three times a day at 17th). | lvl=5; db=Bard
3 | Jack-of-all-trades | Use any skill untrained; at 16th every skill is a class skill; at 19th take 10 on any skill check. | lvl=10; db=Bard
2 | Well-versed | +4 on saves against bardic performance, sonic and language-dependent effects. | lvl=2; db=Bard
3 | Cantrips | 0-level spells cast at will (4 known at 1st, 6 from 3rd): [[Detect Magic]], [[Prestidigitation]], [[Message]]. | lvl=1; db=Bard
''')
    c.h('Capstone and late levels')
    c.p('A single-classed bard gets 6th-level spells at 16th and [[Deadly Performance]] at 20th. The strongest late picks are [[Brilliant Inspiration]], '
        '[[Irresistible Dance]] and [[Heroes\' Feast]] at 6th level, and a quickening rod for [[Haste]] or [[Good Hope]] alongside your performance.')
    c.h('Level table (bard 1 to 20, spells per day before bonus spells)')
    c.blocks.append(chapters.progression_table(ref, 'Bard'))
    c.p('Add bonus spells from Charisma. Source: the Bard class table in the reference files.', 'small')
