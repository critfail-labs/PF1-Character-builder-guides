"""Ninja tome: how to use, at a glance, abilities/races/traits, class features and capstones, ki pool and sneak attack.

Class facts are from the ninja class text (bq.py class Ninja --text). No race record lists a ninja favored class bonus (bq.py race;
only the class text's kitsune Magical Tail option exists), so races are rated on ability scores and the racial traits quoted from
data/racial-traits.json. Every array below costs 25 points (checked by the build and tools/tools_pointbuy.py).
"""
from guidegen import chapters

N = 'db=Ninja'
COL = 'db=Ninja; src=Chronicle of Legends'


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A ninja is the rogue rebuilt around ki. She keeps the rogue\'s d8, 3/4 BAB, 8 + Int skills and sneak attack, trades trapfinding, evasion '
        'and talents for a Charisma-based ki pool and ninja tricks, and gets light steps and a capstone that makes her undetectable. The ki pool '
        'buys an extra attack in a full attack, speed or Stealth, and fuels tricks like vanishing trick: a swift action, 1 ki point, and you are '
        'invisible, so your next attack is a sneak attack. This tome is meant to be the one book you need to build any ninja: every class feature '
        'and capstone, how to get sneak attack, every ninja trick and the rogue talents a ninja can take, every archetype, feats by role with plans '
        'to 20th, and fourteen Build Paths, from the vanishing blade and the two-weapon skirmisher to the shuriken storm, the poisoner and the '
        'shadowdancer.',
        'is the earliest ninja level at which a single-classed ninja can take or use the option. Tricks come at 2nd and every even level; master '
        'tricks from 10th. BAB is +1 at 2nd, +6 at 8th, +11 at 15th and +15 at 20th, so Power Attack and Weapon Focus wait for 2nd-level BAB '
        '(feats come at odd levels: 3rd).')


def glance(g):
    c = g.chapter('The Ninja at a Glance', 'Who should play one, how a ninja wins fights, and how she differs from the rogue', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Reflex', '8 + Int', 'None (tricks give supernatural abilities)', 'Dex, then Cha and Con']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Striker and infiltrator. In a fight you turn invisible, flank or catch foes flat-footed for sneak attack; out of it you scout, '
                     'disguise yourself, climb, talk and use magic devices.'],
        ['**Chassis**', 'd8, 3/4 BAB, good Reflex only, 8 + Int skills. Simple weapons plus the kama, katana, kusarigama, nunchaku, sai, shortbow, '
                        'short sword, shuriken, siangham and wakizashi; light armor; no shields. A trick every even level.'],
        ['**Key abilities**', 'Dexterity for attacks, AC, Reflex and Stealth. Charisma for ki points and trick DCs. Constitution keeps a d8 '
                              'flanker alive. Strength adds damage, because a ninja has no Dex to damage of her own.'],
        ['**Strengths**', 'Sneak attack to 10d6. A ki pool that grows with level and Charisma: an extra attack every full attack, and invisibility '
                          'on demand from 2nd. Light steps, Use Magic Device and Disguise as class skills, and the best stealth capstone.'],
        ['**Weaknesses**', 'No evasion, trapfinding or Dex to damage without a trick, feat or item. Any concealment stops your sneak attack. Weak '
                           'Fortitude and Will on a d8.'],
    ], [0.16, 0.84], small=False)
    c.h('Ninja or rogue?')
    c.p('The ninja is an alternate class for the rogue. What changes, from the two class texts:', 'small')
    c.table(['The ninja has', 'In place of the rogue\'s'], [
        ['**Ki pool** (2nd): 1/2 level + Cha points; extra attack, +20 ft. speed or +4 Stealth for 1 point', 'Nothing; a rogue needs a talent for a small Wis-based pool.'],
        ['**Ninja tricks** (2nd, every even level), **master tricks** from 10th', 'Rogue talents and advanced talents. A ninja can still take a rogue talent with a trick.'],
        ['**Poison use** (1st), **no trace** (3rd), **light steps** (6th)', 'Trapfinding, evasion (2nd) and trap sense. Evasion is a master trick for the ninja.'],
        ['**Hidden master** (20th)', 'Master strike.'],
        ['Katana, wakizashi, shuriken and other eastern weapons', 'Hand crossbow, rapier, sap and shortbow (both have the short sword).'],
    ], [0.55, 0.45], small=False)
    c.h('Roles, ranked')
    c.p('What a ninja does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Vanishing blade | [[Vanishing Trick]] at 2nd: a swift action and 1 ki makes you invisible, so your next attack is a sneak attack with no flank. [[Invisible Blade]] at 10th makes it greater invisibility. The default ninja. | ref=no
4 | Two-weapon skirmisher | Two light blades, a flank, and the ki extra attack in every full attack: the most sneak attack dice a round. | ref=no
4 | Shuriken storm | Shuriken drawn like ammunition, [[Flurry of Stars]] for two more throws, and sneak attack within 30 ft. Ranged and safe. | ref=no
3 | Single blade (Dex to damage) | [[Slashing Grace]] with a wakizashi from 3rd: Dex to attack and damage, a free hand, and the ki attack. | ref=no
3 | Infiltrator and face | [[Sudden Disguise]], [[Master Disguise]], no trace and 8 + Int skills with Bluff, Diplomacy and Disguise as class skills. | ref=no
3 | Poisoner | Poison use at 1st, [[Ki Venom]] for free poison, [[Swift Poisoner]], and [[Poison Bomb]] for a cloud. | ref=no
3 | Strength katana | Power Attack from 3rd and a katana one-handed (the class grants proficiency). Hits hard, but no Dex to damage needed. | ref=no
2 | Unarmed ninja | [[Unarmed Combat Training]] and [[Unarmed Combat Mastery]] (monk damage at level –4). A monk dip stacks ki pools. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Round 1', 'Foes who haven\'t acted are flat-footed: every hit is a sneak attack. Win initiative ([[Improved Initiative]], [[Reactionary]]) and strike first.'],
        ['Round 2+', 'Swift action: [[Vanishing Trick]] (1 ki), then attack: the first hit is a sneak attack. Or move to flank and full attack, '
                     'spending 1 ki for one more attack at your highest bonus.'],
        ['Choosing the swift action', 'You get one swift action a round. Vanishing trick, the ki extra attack, +20 ft. speed and +4 Stealth all use it: '
                                      'pick one. From 10th, invisible blade keeps you invisible for the whole fight.'],
        ['When you can\'t get a sneak attack', 'Use the round for a skill or a trick: [[Smoke Bomb]], [[Shadow Clone]] for defense, a wand, or move to a flank.'],
    ], [0.2, 0.8], small=False)
    c.h('Level by level: what you get and what to do')
    c.table(['Level', 'New for you', 'Do this'], [
        ['1st', 'Sneak attack +1d6, poison use', 'Two short swords or wakizashis (or shuriken); [[Two-Weapon Fighting]] or [[Weapon Finesse]].'],
        ['2nd', 'Ki pool, first trick, BAB +1', '[[Vanishing Trick]]. Keep 1 ki for it every fight.'],
        ['3rd', 'No trace +1, sneak attack +2d6', 'Your style\'s second feat: [[Slashing Grace]], [[Rapid Shot]] or [[Power Attack]].'],
        ['4th', 'Uncanny dodge, trick', '[[Shadow Clone]] for defense, or [[Combat Trick]] for a feat.'],
        ['6th', 'Light steps, trick', 'Cross water or caltrops at twice your speed. Tricks: [[Smoke Bomb]], [[Rogue Talent]] or [[Deadly Range]].'],
        ['8th', 'Improved uncanny dodge, BAB +6/+1', 'Two attacks plus the ki attack in a full attack.'],
        ['10th', 'Master tricks', '[[Invisible Blade]]: greater invisibility from vanishing trick. Then [[Evasion]] and [[Advanced Talent]].'],
        ['12th to 18th', 'A master trick every even level', '[[See the Unseen]], [[Ghost Step]], [[Assassinate]] or [[Advanced Talent]] (improved evasion).'],
        ['20th', 'Capstone', 'Hidden master, or a Chronicle of Legends capstone.'],
    ], [0.1, 0.32, 0.58], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Dexterity first; Charisma for ki; Constitution to survive', key='abilities')
    c.bottom('Dexterity 17 to 19 after race for attacks, AC and Stealth. Charisma 14 to 16 for ki points (1/2 level + Cha) and trick DCs. '
             'Constitution 14. Strength 10 to 12 adds damage, since a ninja has no Dex to damage of her own; a katana ninja makes Strength her '
             'first score instead. Intelligence and Wisdom can be 10.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Dexterity**', 'Attack, AC, Reflex, initiative and most ninja skills. Two-Weapon Fighting needs Dex 15, Manyshot Dex 17.'],
        ['4', '**Charisma**', 'Ki points (1/2 ninja level + Cha) and the DCs of assassinate, smoke bombs, ki venom and more. Also Bluff, Disguise, '
                              'Diplomacy and Use Magic Device.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A d8 flanker gets hit.'],
        ['3', '**Strength**', 'Damage, unless you take Slashing Grace or an agile weapon. First score for a katana ninja.'],
        ['2', '**Intelligence**', '8 + Int skills is already plenty. 10 to 12; 13 only for Combat Expertise.'],
        ['2', '**Wisdom**', 'Will (your weak save) and Perception. 10 is fine; a cloak of resistance does more.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Two-weapon or vanishing blade', '10', '17', '14', '12', '10', '14', 'Dex 19 after a +2 race. Raise Dex.'],
        ['Ki-heavy vanisher', '10', '16', '14', '10', '10', '16', 'Cha 18 with a Dex and Cha race: 11 ki at 10th.'],
        ['Single blade (Slashing Grace)', '8', '18', '14', '10', '10', '14', 'Dex to damage, so Strength is a dump stat.'],
        ['Shuriken storm', '12', '17', '14', '12', '8', '14', 'Str 12 for thrown damage; Dex 17 for Manyshot later.'],
        ['Strength katana', '17', '14', '14', '10', '10', '12', 'Str 19 after a human\'s +2. Power Attack from 3rd.'],
        ['Infiltrator and face', '8', '16', '12', '14', '10', '16', 'Bluff, Disguise and Diplomacy; more skill ranks.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'No race record in the reference files lists a ninja favored class bonus, so every race takes +1 hit point or +1 skill rank a level, '
        f'unless your GM lets you use your race\'s rogue entry (Ask Your GM #{ask["fcb"]}). The class text lists one option, for kitsune: 1/6 of a '
        f'new Magical Tail feat. The ratings below follow the ability scores a ninja wants (Dex and Cha) and the racial traits that help her. '
        f'Races beyond the Core Rulebook are Ask Your GM #{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Kitsune | Dex and Cha, the two scores a ninja wants. +2 Acrobatics, change shape into one human form (+10 Disguise to look human). Favored class (class text): 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str
5 | Human | A bonus feat at 1st (two-weapon or archery chains come online early) and a skill rank a level. The flexible +2 goes in Dex. | abilities=+2 any
4 | Fetchling | Dex and Cha. Darkvision, low-light vision, +2 Stealth, and shadow blending: a 50% miss chance in dim light instead of 20%. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Vishkanya | Dex and Cha, poison use, +2 Stealth and Escape Artist, and toxic: envenom a weapon as a swift action, Con modifier times a day. A poisoner. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Half-Elf | A flexible +2, low-light vision and keen senses. Plain but sound. | abilities=+2 any
4 | Catfolk | Dex and Cha. Cat\'s luck (roll a Reflex save twice once a day) and sprinter (+10 ft. on a charge, run or withdraw). | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Halfling | Dex and Cha, Small (+1 attack and AC, +4 Stealth), +1 on all saves. Speed 20 ft.; the ki speed boost covers it. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Drow | Dex and Cha, darkvision, spell resistance and poison use, but light blindness in bright light. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Ifrit | Dex and Cha, darkvision and fire resistance. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Tengu | Dex, +2 Perception and Stealth (sneaky), proficiency with swordlike weapons. No Cha bonus. | abilities=+2 Dex, +2 Wis, –2 Con
3 | Hobgoblin | Dex and Con with no penalty, darkvision, +4 Stealth (sneaky). Fewer ki points without a Cha bonus. | abilities=+2 Dex, +2 Con
3 | Goblin | +4 Dex, Small, darkvision, +4 Stealth. The Cha penalty costs a ki point. | abilities=+4 Dex, –2 Str, –2 Cha
3 | Ratfolk | Dex and Int, Small, darkvision; swarming lets two ratfolk flank from one square, and opens [[Swarming Attack]] and the [[Gunpowder Bombardier]]. | abilities=+2 Dex, +2 Int, –2 Str
3 | Aasimar | Wis and Cha, darkvision, +2 Diplomacy and Perception. No Dex. | abilities=+2 Wis, +2 Cha
2 | Elf | Dex and Int, but the Con and Cha matter more to a ninja. | abilities=+2 Dex, +2 Int, –2 Con
2 | Ghoran | Con and Cha; the only race for the [[Petal Ninja]]. No Dex. | abilities=+2 Con, +2 Cha, –2 Int
1 | Tiefling | Dex and Int, but –2 Cha costs ki points and DCs. | abilities=+2 Dex, +2 Int, –2 Cha
''', extra='abilities')
    c.h('Skills')
    c.p('8 + Int skill ranks a level, so even Int 10 gives 8 a level (9 for a human). Class skills from the class text: Acrobatics, Appraise, '
        'Bluff, Climb, Craft, Diplomacy, Disable Device, Disguise, Escape Artist, Intimidate, Knowledge (local), Knowledge (nobility), '
        'Linguistics, Perception, Perform, Profession, Sense Motive, Sleight of Hand, Stealth, Swim and Use Magic Device.', 'small')
    c.table(['Rating', 'Skill', 'Why'], [
        ['5', '**Stealth**', 'Your trade. +4 for 1 ki, more from no trace when you stay still, and sniping from hiding.'],
        ['5', '**Perception**', 'Everyone needs it, and a ninja is the party\'s scout.'],
        ['4', '**Acrobatics**', 'Tumble past threatened squares to the flank. Ki makes every jump a running start.'],
        ['4', '**Use Magic Device**', 'Wands and scrolls for a class with no spells. Charisma is your second score.'],
        ['4', '**Bluff**', 'Feints, lies and the [[Unwitting Ally]] talent.'],
        ['3', '**Disguise**', 'No trace adds to it; [[Sudden Disguise]] and [[Master Disguise]] build on it.'],
        ['3', '**Sense Motive**, **Diplomacy**', 'The face\'s skills, both Cha or Wis based.'],
        ['3', '**Disable Device**', 'Locks and mechanical traps. A ninja has no trapfinding; the skill\'s 10-rank unlock disarms magic traps at –10.'],
        ['3', '**Climb**, **Escape Artist**', 'Infiltration. [[Wall Climber]] replaces Climb on walls.'],
        ['2', '**Intimidate**', 'Demoralize; the dread assassin path\'s main skill.'],
        ['2', '**Craft** (alchemy)', 'Make your own poisons, smoke sticks and tanglefoot bags.'],
        ['2', '**Perform** (dance)', '2 ranks for the shadowdancer.'],
        ['2', '**Sleight of Hand**, **Knowledge** (local)', 'Hidden weapons and city lore.'],
    ], [0.08, 0.3, 0.62], small=False)
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Winning initiative is a round of sneak attacks against flat-footed foes. |
3 | Indomitable Faith | +1 Will, your weak save. |
3 | Dirty Fighter | +1 damage when you hit a foe you are flanking. |
3 | Ambush Training | +1 initiative, and +1 weapon damage in a surprise round you act in. |
3 | Resilient | +1 Fortitude. |
2 | Killer | Extra damage equal to the crit multiplier on a critical hit. |
2 | Deft Dodger | +1 Reflex. |
2 | Suspicious | +1 Sense Motive (already a class skill). |
2 | Dangerously Curious | +1 Use Magic Device. |
''')
    c.p('Two traits at 1st level, from different categories.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Reflex · 8 + Int skills', key='class-features')
    c.bottom('Sneak attack and the ki pool are the class: a ki point buys an extra attack in a full attack or powers a trick like vanishing '
             'trick. Tricks every even level (see [[ch:tricks]]) and master tricks from 10th fill the gaps a rogue fills with talents, including '
             'evasion. Light steps and hidden master are the ninja\'s own magic.')
    c.rated('feature', f'''
5 | Sneak attack | +1d6 at 1st and every odd level (10d6 at 19th) against a flanked foe or one denied its Dex bonus. Ranged only within 30 ft. Not against a creature with concealment of any kind. Precision damage: not multiplied on a crit. | lvl=1; {N}
5 | Ki pool | 2nd. 1/2 ninja level + Cha points a day. Swift action, 1 point: one more attack at your highest bonus in a full attack, +20 ft. speed for a round, or +4 Stealth for a round. Jumps count as running starts while you have 1 point (and half DCs at 10th). Stacks with another class\'s ki pool. | lvl=2; {N}
5 | Ninja tricks | One at 2nd and every even level. Ki powers, bonus feats, rogue talents and more. See [[ch:tricks]]. | lvl=2; {N}
4 | Master tricks | From 10th, every trick can be a master trick: invisible blade, evasion, advanced rogue talents and more. | lvl=10; {N}
4 | Hidden master | 20th. Standard action, 3 ki: greater invisibility on yourself that nothing reveals, not even true seeing. Sneak attacks can trade dice for an ability penalty. | lvl=20; {N}
3 | Uncanny dodge | 4th. You can\'t be caught flat-footed, and keep your Dex bonus against invisible attackers. | lvl=4; {N}
3 | Improved uncanny dodge | 8th. You can\'t be flanked, except by a rogue or ninja four or more levels higher. | lvl=8; {N}
3 | Light steps | 6th. A full-round action: move twice your speed, ignoring difficult terrain, across water, lava or thin branches, untouched by caltrops and location-triggered traps. | lvl=6; {N}
3 | Weapon and armor proficiency | Simple weapons plus kama, katana, kusarigama, nunchaku, sai, shortbow, short sword, shuriken, siangham and wakizashi; light armor, no shields. | lvl=1; {N}
2 | Poison use | 1st. You never poison yourself when you apply poison to a weapon. Poisons are in [[ch:gear]]. | lvl=1; {N}
2 | No trace | 3rd. +1 on Disguise, on opposed Stealth checks while you stay still for a round, and to the DC to track you; +1 more every 3 levels. | lvl=3; {N}
''')
    c.h('Level table (ninja 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Ninja', casting=False))
    c.p('Source: the ninja class table in the reference files.', 'small')
    c.h('Capstones')
    c.p('Hidden master is the ninja\'s own capstone. Chronicle of Legends lets a 20th-level character take one of the capstones below in its place. '
        'A character who traded the capstone away through an archetype can\'t take one (no ninja archetype in the reference files does).', 'small')
    c.rated('capstone', f'''
4 | Hidden master (default) | 3 ki: greater invisibility nothing can see through, plus ability penalties from spare sneak dice. The best stealth power in the game. | lvl=20; {N}
4 | Ki Sage | Two unchained monk ki powers (character level as monk level) and +4 ki. More fuel for every trick. | lvl=20; {COL}
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. +4 Dex and +4 Cha. | lvl=20; {COL}
3 | The Right Spot | Once a round, sneak attack on an attack even with no flank or denied Dex (not against immune creatures). Less needed with invisible blade. | lvl=20; {COL}
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; {COL}
3 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; {COL}
2 | Slicing Wind | Light steps at four times your speed, with one attack at your highest bonus during the move. Fun, but one attack. | lvl=20; {COL}
2 | The Boss | Leadership with ten times the followers. A ninja clan. | lvl=20; {COL}; ask={ask["leadership"]}
''')


def ki_and_sneak(g, ask):
    c = g.chapter('Ki Pool and Sneak Attack', 'How much ki you have, what to spend it on, and every way to get sneak attack', key='ki-and-sneak')
    c.bottom('Keep 1 ki for [[Vanishing Trick]] in every fight: it is your sneak attack when no one flanks. Spend the rest on the extra attack in '
             'full attacks, and save a point for an escape ([[Smoke Bomb]], +20 ft. speed). A ninja can\'t sneak attack a foe with any concealment, '
             'so carry a way to see invisible foes and take [[Shadow Strike]] if fog and blur are common.')
    c.table(['Ninja level', 'Ki with Cha 14', 'Ki with Cha 16', 'Ki with Cha 18'], [
        ['2nd', '3', '4', '5'],
        ['6th', '5', '6', '7'],
        ['10th', '7', '8', '9'],
        ['14th', '9', '10', '11'],
        ['20th', '12', '13', '14'],
    ], [0.25, 0.25, 0.25, 0.25], title='Ki points: 1/2 ninja level + Cha modifier (before Extra Ki and items)')
    c.table(['Spend', 'Cost and action', 'When'], [
        ['Extra attack', '1 ki, swift, only in a full attack', 'Every full attack where you have sneak attack: one more sneak attack.'],
        ['[[Vanishing Trick]]', '1 ki, swift', 'Invisible for 1 round a level; the next attack is a sneak attack. Ends when you attack, until invisible blade (10th).'],
        ['+20 ft. speed', '1 ki, swift, 1 round', 'Reach the flank, or get out.'],
        ['+4 Stealth', '1 ki, swift, 1 round', 'Hiding to snipe or scout.'],
        ['Tricks', '1 ki each, most of them', '[[Shadow Clone]], [[Smoke Bomb]], [[Flurry of Stars]], [[Ghost Step]], [[See the Unseen]].'],
        ['Hidden master', '3 ki, standard', 'From 20th: invisible to everything.'],
    ], [0.2, 0.3, 0.5], title='What to spend ki on')
    c.p('The extra attack, vanishing trick, +20 ft. speed and +4 Stealth are swift actions, and you get one swift action a round; Shadow Clone, Smoke Bomb and hidden master take a standard action. The [[Extra Ki]] feat adds 2 points; a ninja with levels in '
        'another ki class (monk, for example) adds the levels together and uses one ability modifier.', 'small')
    c.table(['Level', 'A typical day\'s ki (Cha 16)', 'How to spend it'], [
        ['2nd to 5th', '4 to 5', 'One vanishing trick per fight, one ki attack in the fight that matters, one escape.'],
        ['6th to 9th', '6 to 7', 'Vanishing trick and shadow clone in hard fights; the ki attack every round of the boss fight.'],
        ['10th to 15th', '8 to 10', 'Vanish once per fight (invisible blade); the rest on ki attacks, see the unseen and ghost step.'],
        ['16th to 20th', '11 to 13', 'Everything above, plus extra attacks every round; 3 for hidden master at 20th.'],
    ], [0.18, 0.28, 0.54], title='A ki budget', small=False)
    c.h('Invisibility: the rules that matter')
    c.table(['Rule', 'What it means for you'], [
        ['Invisible attackers', 'You get +2 on attacks and ignore the foe\'s Dex bonus to AC: a sneak attack, unless it has uncanny dodge or '
                                'can see you.'],
        ['When it ends', 'Vanishing trick works as invisibility, which ends when you attack (a spell aimed at a foe counts). Opening doors, '
                         'talking and moving don\'t end it. Invisible blade (greater invisibility) doesn\'t end.'],
        ['Being found', 'A foe notices an invisible creature within 30 ft. with a DC 20 Perception check (easier while you fight or run, '
                        'much harder while you stand still or use Stealth). Even then you have total concealment: a 50% miss chance.'],
        ['After you hit', 'A creature you strike knows your square until you move. Move or 5-foot step after attacking.'],
        ['Stealth bonus', 'While invisible and stationary, +40 on Stealth; +20 while moving.'],
        ['What gives you away', 'Invisible creatures can still be heard, smelled or felt. See invisibility, true seeing and invisibility purge '
                                'reveal you; hidden master (20th) names all three and beats them.'],
    ], [0.22, 0.78], title='From the invisible condition and the invisibility rules in the reference files', small=False)
    c.h('Getting sneak attack')
    c.rated('tactic', '''
5 | Vanishing trick | 1 ki, swift: invisible. A foe that can't see you is denied its Dex, so the next attack is a sneak attack. From 10th, [[Invisible Blade]] makes every attack one. | ref=no
5 | Flanking | You and an ally threaten the foe from opposite sides. Free every round. Improved uncanny dodge stops it unless you have four more levels. | ref=no
4 | First round (flat-footed) | Foes who haven't acted are flat-footed. [[Improved Initiative]] and [[Reactionary]] make it happen most fights. | ref=no
4 | Blinded, stunned or pinned foes | They are denied Dex. A [[Blinding Bomb]] cloud blinds everyone inside who fails a save (but smoke gives concealment). | ref=no
3 | Feint | [[Improved Feint]] and [[Greater Feint]]: Bluff is a class skill and Cha is your second score. | ref=no
3 | Shaken + Shatter Defenses | Demoralize, then every hit makes the foe flat-footed to you. Needs Weapon Focus ([[Weapon Training]] gives it). | ref=no
3 | Stealth and sniping | Attack from hiding: the foe is flat-footed. +4 Stealth for 1 ki. | ref=no
3 | Gang Up | Count as flanking when two allies threaten the foe (melee only, official FAQ). | ref=no
''')
    c.callout('note', 'What stops a ninja\'s sneak attack',
              'Any concealment, even 20% (the ninja text, unlike the Unchained rogue\'s): fog, blur, dim light, smoke. [[Shadow Strike]] allows it '
              'through concealment but not total concealment. Ranged attacks beyond 30 ft. ([[Deadly Range]] adds 10 ft.). Creatures immune to '
              'precision damage. Uncanny dodge stops flat-footed sneak attacks and also keeps the foe\'s Dex bonus against invisible attackers, '
              'so vanishing trick does nothing for sneak attack against it: flank instead.')


def tactics(g, ask):
    c = g.chapter('Ninja Tactics', 'What to do against each kind of foe, and the default ninja by the numbers', key='tactics')
    c.bottom('Open with a sneak attack (first round, vanish or flank), keep moving so struck foes lose your square, and keep 1 ki for an exit. '
             'Know the foes that beat you: anything with uncanny dodge, anything immune to precision damage, and anything hidden in fog or '
             'blur. Against those, help the party instead: flank for an ally, use a wand, or throw a tanglefoot bag.')
    c.table(['The foe or problem', 'What works'], [
        ['One big foe', 'Vanish, then strike; full attack with the ki attack whenever you flank. From 10th, invisible blade keeps every attack a '
                        'sneak attack. Poison the blade first.'],
        ['Many weaker foes', 'Shadow clone before you close in. Fight from a flank next to an ally so you aren\'t surrounded, and use smoke or '
                             '+20 ft. speed to leave.'],
        ['Spellcasters', 'Reach them first: +20 ft. speed for 1 ki, Acrobatics past the front line, light steps over bad ground. An invisible '
                         'attacker is hard to target with spells.'],
        ['Foes with uncanny dodge', 'They keep their Dex against invisible attackers and can\'t be caught flat-footed. Flank them; improved '
                                    'uncanny dodge stops even that unless you have four more levels than their uncanny dodge levels.'],
        ['Immune to sneak attack', 'Oozes and any creature whose entry says it is immune to precision damage. Use flanking to help an ally hit, '
                                   'a wand, alchemical fire, or a tanglefoot bag.'],
        ['Concealed foes (fog, blur, darkness, invisibility)', 'A ninja can\'t sneak attack them at all. [[See the Unseen]] for invisible foes, '
                                                               '[[Shadow Strike]] and [[Sniper\'s Eye]] for concealment, darkvision for darkness.'],
        ['Flying foes', 'Shuriken or a bow within 30 ft. [[Unbound Steps]] (master trick) walks on air with light steps.'],
        ['Traps', 'No trapfinding: take [[Trap Spotter]] if traps are common. Light steps ignores mechanical traps with a location trigger.'],
        ['Scouting', 'Vanishing trick lasts 1 round a level until you attack. Add +4 Stealth for 1 ki, [[Wall Climber]] or [[Ghost Step]].'],
        ['Water, lava, caltrops', 'Light steps (6th): twice your speed across any surface as a full-round action, untouched by hazards you touch.'],
    ], [0.3, 0.7], small=False)
    c.h('The Vanishing Blade by the numbers')
    c.table(['Level', 'BAB', 'Attacks in a full attack', 'Sneak attack', 'Ki (Cha 14, Extra Ki at 13th)'], [
        ['1st', '+0', 'Two (main hand and off hand)', '1d6', '—'],
        ['5th', '+3', 'Three (both hands and 1 ki)', '3d6', '4'],
        ['10th', '+7/+2', 'Five (two main, two off-hand, 1 ki)', '5d6', '7'],
        ['15th', '+11/+6/+1', 'Seven (three main, three off-hand, 1 ki)', '8d6', '11'],
        ['20th', '+15/+10/+5', 'Seven', '10d6', '14'],
    ], [0.1, 0.14, 0.4, 0.14, 0.22], title='Two short swords, from the class table and the Vanishing Blade path', small=False)
    c.p('Every attack that hits a foe denied its Dex bonus adds the sneak attack dice. Before 10th that is the first attack after vanishing, or all '
        'of them when you flank; from 10th, all of them while invisible blade lasts.', 'small')
