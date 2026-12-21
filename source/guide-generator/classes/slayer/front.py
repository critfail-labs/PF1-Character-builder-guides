"""Slayer tome: how to use, at a glance, abilities/races/traits, class features and capstones, studied target and sneak attack.

Favored class bonuses are the slayer entries in the class text (text/classes.json, core class index 169, dump in /tmp/sla/class.txt).
Race ability modifiers are from the race records in builder-ref. Every array below costs 25 points (the build checks it again).
Slayer: full BAB, d10, good Fort and Ref, 6 + Int skills, no spells.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A slayer is a full-BAB hunter with the rogue\'s knife: a d10 Hit Die, medium armor and martial weapons, a growing bonus to hit and '
        'damage against the foe you study, and sneak attack from 3rd. Every even level brings a slayer talent, drawn from the slayer\'s own '
        'list, the rogue\'s and the ranger\'s combat styles. This tome is meant to be the one book you need to build any slayer: every class '
        'feature and capstone, how to get sneak attack, every slayer talent and the rogue talents and combat styles a slayer can take, all 26 '
        'archetypes, feats by role with plans to 20th, and fourteen Build Paths, from the two-handed executioner and the bow slayer to the '
        'feinting fencer, the invisible stygian slayer, the bounty hunter who brings foes in alive and the assassin.',
        'is the earliest slayer level at which a single-classed slayer can take or use the option. Talents come at every even level; '
        'advanced talents from 10th. BAB equals your slayer level.')


def glance(g):
    c = g.chapter('The Slayer at a Glance', 'Who should play one, how a slayer wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d10', 'Full', 'Fort, Ref', '6 + Int', 'None', 'Str or Dex, then Int'], ], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A striker. Study one foe and hit it hard every round; add sneak attack whenever you flank it or catch it flat-footed. '
                     'Also a scout and tracker (Perception, Stealth, Survival, track) and a face for lies and threats (Bluff, Intimidate, '
                     'Sense Motive).'],
        ['**Chassis**', 'd10, full BAB, good Fortitude and Reflex. Simple and martial weapons, light and medium armor, shields (not tower '
                        'shields). 6 + Int skills.'],
        ['**Key abilities**', 'Strength (melee) or Dexterity (archery, finesse) for your attacks. Intelligence for skill ranks and the DCs '
                              'of assassinate, slowing strike and master slayer. Constitution for hit points.'],
        ['**Strengths**', 'A free +1 to +5 on attacks and damage against your studied target, plus sneak attack to 6d6, on a fighter\'s BAB. '
                          'Study is a move action, then a swift action from 7th, and free after any sneak attack. Talents open the rogue\'s '
                          'tricks and the ranger\'s style feats without their prerequisites.'],
        ['**Weaknesses**', 'No spells and no magic of your own. Sneak attack needs a flank, a flat-footed foe or a trick, and half as many dice '
                           'as a rogue. A bad Will save. Studied target works on one foe at a time until 5th.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a slayer does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed striker | Power Attack, a greatsword and the studied target bonus on every hit; Dazzling Display and Shatter Defenses make shaken foes flat-footed for sneak attacks. The default slayer. | ref=no
5 | Archer | The archery combat style gives Rapid Shot and Manyshot without prerequisites; Deadly Range stretches sneak attack past 30 ft. The Sniper archetype costs almost nothing. | ref=no
4 | Feinting fencer | The deceptive combat style gives Improved Feint and Greater Feint without Combat Expertise or Int 13: sneak attacks without a flank. | ref=no
4 | Two-weapon fighter | The two-weapon combat style gives the whole chain without its Dex prerequisites; every off-hand hit adds sneak attack. | ref=no
4 | Assassin | Stealth, invisibility and the assassinate talent: one sneak attack that can kill outright. | ref=no
3 | Battlefield controller | Trip and dirty trick through talents (unbalancing trick, the bounty hunter), slowing strike on every sneak attack. | ref=no
3 | Scout and face | 6 + Int skills with Perception, Stealth, Survival, Bluff and Intimidate; studied target adds to them against one creature. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Scout ahead with Stealth and Perception. Pick the foe that matters and plan how to reach a flank or strike first.'],
        ['Round 1', 'Move action: study the most dangerous foe, then attack. Foes who haven\'t acted are flat-footed, so a first-round hit is a '
                    'sneak attack, and a sneak attack lets you study that foe as an immediate action.'],
        ['Round 2+', 'Full attack the studied target. Flank with an ally for sneak attack every hit. From 7th, studying is a swift action, so '
                     'switching targets costs nothing.'],
        ['After the fight', 'A wand of [[Cure Light Wounds]] needs Use Magic Device, which a slayer lacks: ask the party healer, or carry '
                            'potions.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength or Dexterity first; Intelligence second; then Constitution', key='abilities')
    c.bottom('Strength 18 for a melee slayer, Dexterity 18 for an archer or fencer. Intelligence 14 gives skill ranks and talent DCs. '
             'Constitution 14. Wisdom 12 helps Perception and Will. Charisma only for a face or an Intimidate build.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Melee attacks and damage, and composite bow damage for an archer.'],
        ['5', '**Dexterity**', 'An archer\'s or fencer\'s attacks; AC and Reflex (a good save) for everyone.'],
        ['4', '**Constitution**', 'Hit points on a front-liner, and Fortitude.'],
        ['3', '**Intelligence**', 'Skill ranks (6 + Int), and the DCs of assassinate, slowing strike, master slayer and other talents.'],
        ['2', '**Wisdom**', 'Perception, Survival, Sense Motive and Will (a bad save).'],
        ['2', '**Charisma**', 'Bluff, Disguise and Intimidate. Worth 12 to 14 for an Enforcer or feint build.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Melee', '16', '14', '14', '14', '12', '8', 'Str 18 after a +2 race.'],
        ['Archer', '14', '16', '14', '14', '12', '8', 'Dex 18 after a +2 race; Str 14 for a composite bow.'],
        ['Fencer', '10', '16', '14', '14', '14', '10', 'Dex 18 after a +2 race; Dex to damage from Fencing Grace.'],
        ['Two-weapon', '16', '15', '14', '14', '10', '8', 'Dex 15 for Double Slice; the style gives the rest.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the slayer entries in the slayer class text. A race with no entry takes +1 hit point or +1 skill '
        f'rank a level. At the Gambit you may take any race\'s favored class bonus (R0002). This tome rates races by ability scores and '
        f'favored class bonus only. Races printed only in bestiaries, regional books or campaign guides are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat and a flexible +2. Favored class: 1/6 of a slayer talent, so three more talents by 18th. | abilities=+2 any
4 | Half-Orc | A flexible +2. Favored class: +1/3 on critical confirmation with sneak attacks (max +5). | abilities=+2 any
4 | Half-Elf | A flexible +2. Favored class: +1/2 on Bluff to feint and Diplomacy to gather information: a fencer\'s pick. | abilities=+2 any
4 | Catfolk | Dex. Favored class: +1/3 damage on each sneak attack, after the dice. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Halfling | Small, Dex. Favored class: +1/4 dodge AC against your studied target. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Elf | Dex and Int. Favored class: +1/4 studied target bonus on Perception and Survival (and Stealth from 7th). | abilities=+2 Dex, +2 Int, –2 Con
3 | Gnome | Small, Con. Favored class: 1/6 of a slayer talent. | abilities=+2 Con, +2 Cha, –2 Str
3 | Nagaji | Str and Cha. Favored class: 1/6 of a slayer talent. An Intimidate slayer. | abilities=+2 Str, +2 Cha, –2 Int
3 | Fetchling | Dex. Favored class: +1/4 dodge AC against your studied target. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Wayang | Dex and Int. Favored class: +1/4 studied target bonus on Bluff and Perception (and Stealth from 7th). | abilities=+2 Dex, +2 Int, –2 Wis
3 | Wyrwood | Dex and Int. Favored class: 1/6 of a slayer talent. | abilities=+2 Dex, +2 Int, –2 Cha
3 | Tengu | Dex and Wis. Favored class: +1/4 on Disguise, Knowledge (local) and Perception. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Dwarf | Con and Wis. Favored class: Knowledge (dungeoneering) and underground Survival only: take hit points. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Strix | Dex. Favored class: +1/4 studied target bonus on Perception and Survival (and Stealth from 7th). | abilities=+2 Dex, –2 Cha
2 | Kitsune | Dex. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Grippli | Small, Dex and Wis. Favored class: +1/3 damage with bone weapons (max +4). | abilities=+2 Dex, +2 Wis, –2 Str
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative: more first-round sneak attacks. |
4 | Indomitable Faith | +1 Will, your bad save. |
3 | Dirty Fighter | +1 damage when you hit a foe you flank. You flank a lot. |
3 | Killer | Extra damage equal to the weapon\'s critical multiplier on a critical hit. |
3 | Deft Dodger | +1 Reflex. |
3 | Heirloom Weapon | A small bonus with one weapon. |
3 | Armor Expert | –1 armor check penalty: useful in medium or (armored marauder) heavy armor. |
3 | Bully | +1 Intimidate, and Intimidate is a class skill (it already is for you). Only for the bonus. |
2 | Fate\'s Favored | +1 to every luck bonus. A slayer has few. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Dirty Fighter, Killer, Deft Dodger and Armor Expert are Combat; '
        'Bully is Social; Fate\'s Favored and Indomitable Faith are Faith; Heirloom Weapon is Equipment.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Fort and Ref · 6 + Int skills · no spells', key='class-features')
    c.bottom('Study the foe that matters every fight: the bonus is free accuracy and damage. Spend your talents on the ones that work every '
             'round (a combat style, a sneak attack rider, weapon training) and take assassinate only if you will really fight from hiding.')
    c.rated('feature', '''
5 | Studied target | A move action (move or swift from 7th) gives +1 on attacks and damage and on Bluff, Knowledge, Perception, Sense Motive and Survival against one foe you can see, and +1 to your slayer DCs against it. +1 more at 5th, 10th, 15th and 20th, each with one more target at a time. After a sneak attack you may study that foe as an immediate action. | lvl=1; db=Slayer
5 | Slayer talents | A talent at 2nd and every even level: the slayer list, the listed rogue talents, or a ranger combat style feat. See [[ch:talents]]. | lvl=2; db=Slayer
4 | Sneak attack | +1d6 at 3rd and every three levels (6d6 at 18th) when you flank the foe or it is denied its Dex bonus. Ranged only within 30 ft. Not against concealment. See [[ch:sneak-attack]]. | lvl=3; db=Slayer
4 | Advanced talents | From 10th, an advanced talent may replace a talent: assassinate, slayer camouflage, woodland stride, or a rogue advanced talent. | lvl=10; db=Slayer
4 | Quarry | A standard action marks one studied target: +2 insight on attacks and every critical threat against it is confirmed. One quarry at a time. | lvl=14; db=Slayer
4 | Improved quarry | Quarry is a free action, +4 insight, and a new quarry 10 minutes after the last dies. | lvl=19; db=Slayer
3 | Stalker | Your studied target bonus also applies to Disguise, Intimidate and Stealth against the foe. | lvl=7; db=Slayer
3 | Slayer\'s advance | Once a day (twice from 17th), a move action moves you twice your speed, with Stealth at –10. | lvl=13; db=Slayer
3 | Track and swift tracker | +1/2 level on Survival to follow tracks; at 11th, track at full speed with no penalty (double speed at –10). | lvl=1; db=Slayer
3 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields (not tower shields). | lvl=1; db=Slayer
''')
    c.p('Official FAQ: the studied target bonus on skill checks rises at 5th, 10th, 15th and 20th along with the attack, damage and DC bonuses.', 'small')
    c.h('Level table (slayer 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Slayer', casting=False))
    c.p('Source: the slayer class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('A slayer\'s own capstone is master slayer. Chronicle of Legends lets you take one of the capstones below in its place. An archetype '
        'that replaces master slayer (avalancher, dune rider, spawn slayer) gives its own 20th-level ability instead, and can\'t take one.', 'small')
    c.rated('capstone', f'''
4 | Master slayer | The slayer\'s own capstone. A standard action: one attack on a studied target at full bonus that can kill, knock out for 1d4 hours or paralyze for 2d6 rounds (Fort DC 10 + 1/2 level + Int). Once a day per target. | lvl=20; ref=no
4 | Against the Odds | When you study a foe, you study up to two more with the same action. | lvl=20; db=Slayer; src=Chronicle of Legends
4 | The Right Spot | Once a round, sneak attack on an attack even if the foe isn\'t flanked or denied Dex. Not against immune creatures. | lvl=20; db=Slayer; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. | lvl=20; db=Slayer; src=Chronicle of Legends
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Slayer; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Slayer; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Slayer; src=Chronicle of Legends; ask={ask["leadership"]}
''')


def sneak_attack(g, ask):
    c = g.chapter('Studied Target and Sneak Attack', 'Every way to make a foe lose its Dex bonus, ranked', key='sneak-attack')
    c.bottom('Flank with a melee ally first: it is free and works every round. Add one way that doesn\'t need an ally: Shatter Defenses on a '
             'shaken foe, a feint, invisibility, or winning initiative. The studied target bonus works whether or not you get sneak attack.')
    c.rated('tactic', '''
5 | Flanking | You and an ally threaten the foe from opposite sides. The default; every melee path is built around it. | ref=no
5 | First round (flat-footed) | Foes who haven\'t acted are flat-footed: every hit is a sneak attack, and the first one lets you study that foe at once. [[Improved Initiative]] and [[Reactionary]] make it happen most fights. | ref=no
4 | Shaken + Shatter Defenses | Demoralize (or hit with [[Enforcer]] or [[Dazzling Display]]); [[Shatter Defenses]] then makes the shaken foe flat-footed to your attacks. A Strength slayer\'s best solo trick. | ref=no
4 | Greater Feint | A greater-feinted foe is denied Dex against all melee attacks until your next turn (official FAQ). The deceptive combat style gives it at 6th. | ref=no
4 | Invisibility | A foe that can\'t see you is denied Dex. The stygian slayer casts it; a [[Ring of Invisibility]] works for anyone. It ends when you attack. | ref=no
3 | Feint (move action) | [[Improved Feint]]: one denied-Dex attack per feint. Works anywhere, against anything that can be fooled. | ref=no
3 | Stealth and sniping | Attack from hiding: the foe is flat-footed. Sniping costs –20 on Stealth (–10 with stealthy sniper). | ref=no
3 | Blinded, stunned, pinned or helpless foes | All are denied Dex. A bounty hunter\'s dirty trick or an ally\'s spell feeds you. | ref=no
3 | Unwitting Ally | A rogue talent: a swift action makes an enemy count as your ally for flanking. | ref=no
2 | Hunter\'s Surprise | An advanced talent: once a day, one adjacent foe takes sneak attack on every attack until your next turn. | ref=no
''')
    c.callout('note', 'What stops sneak attack',
              'Any concealment (a slayer\'s sneak attack is the Core rogue\'s; [[Shadow Strike]] fixes it). Ranged attacks beyond 30 ft. (Deadly Range '
              'and the sniper extend it). Creatures immune to precision damage or critical hits, as their entry says. Uncanny dodge stops '
              'flat-footed sneak attacks, and improved uncanny dodge stops flanking.')
    c.callout('tip', 'Studied target, step by step',
              'Study the foe that matters as a move action (swift from 7th). You keep the bonus until it dies or you study another; from 5th you '
              'keep two targets, three at 10th, four at 15th and five at 20th, and you may drop one as a free action. Any sneak attack lets you '
              'study its target as an immediate action, so a first-round sneak attack also adds the bonus to that hit\'s weapon damage.')
