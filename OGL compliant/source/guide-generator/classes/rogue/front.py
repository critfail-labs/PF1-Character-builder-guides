"""Rogue tome: how to use, at a glance (with Core or Unchained), abilities/races/traits, class features, capstones, getting sneak attack."""
from guidegen import chapters

UR = 'db=Rogue (Unchained)'


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A rogue wins fights by hitting where it hurts: sneak attack dice on every hit against a flanked or unaware foe, and (Unchained) a '
        'debilitating injury that makes the foe miss you or easier to hit. Out of combat it has more skill ranks than anyone. This tome is meant to '
        'be the one book you need to build any rogue: the Unchained and Core classes side by side, every talent, ninja trick, skill unlock and '
        'archetype rated, feats by fighting style, and twelve Build Paths from the two-weapon skirmisher to a sniper, a feinting duelist, a '
        'ninja-trick vanisher and an arcane trickster.',
        'is the earliest rogue level at which a single-classed rogue can take the option. Talents are open from 2nd; Lvl 10 marks a talent whose '
        'own text calls it an advanced talent.')


def glance(g):
    c = g.chapter('The Rogue at a Glance', 'Who should play one, how a rogue wins fights, and Core or Unchained', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d8', '3/4', 'Reflex', '8 + Int', 'None (talents give spell-like abilities)', 'Dex, then Int or Con']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Skirmisher and skill expert. In a fight you flank or catch foes unaware for sneak attack; out of it you find and disarm traps, '
                     'scout, open locks, talk and use magic devices.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Reflex only, 8 + Int skills. Simple weapons plus hand crossbow, rapier, sap, short sword and '
                        'shortbow; light armor; no shields. A talent every even level.'],
        ['**Key abilities**', 'Dexterity for attacks, AC, Reflex and most skills (and damage, Unchained). Intelligence for skill ranks and talent '
                              'DCs. Constitution keeps a d8 flanker alive. Strength is a dump stat for a Dex rogue.'],
        ['**Strengths**', 'Sneak attack scales to 10d6. Debilitating injury (Unchained) is offense and defense in one. The most skill ranks in the '
                          'game, rogue\'s edge skill unlocks, evasion, and [[Use Magic Device]] as a class skill.'],
        ['**Weaknesses**', 'You need a flank, an unaware foe or a trick for sneak attack, and many creatures are immune to precision damage. '
                           'Weak Fortitude and Will, light armor, 3/4 BAB.'],
    ], [0.16, 0.84], small=False)
    c.h('Core or Unchained?')
    c.p('MathFinder Unchained reprints the rogue with more power. Play the Unchained rogue if your table allows it (Ask Your GM). It keeps everything '
        'the Core rogue has and adds four features:', 'small')
    c.table(['Unchained adds', 'What it does'], [
        ['**Finesse training**', 'Weapon Finesse free at 1st; Dex instead of Str to damage with one weapon type from 3rd, a second at 11th, a third at 19th.'],
        ['**Debilitating injury**', 'From 4th, each sneak attack also bewilders (–2 AC, more against you), disorients (–2 attack, more against you) or hampers (half speed, no 5-foot step) the foe for 1 round.'],
        ['**Rogue\'s edge**', 'Skill unlocks for one skill at 5th and another at 10th, 15th and 20th. See [[ch:edge]].'],
        ['**Danger sense**', 'Replaces trap sense: the same trap bonuses, plus a bonus on Perception to avoid surprise.'],
        ['**Better talents**', 'About thirty talents were rewritten (for example minor magic is at will instead of three times a day). The talents chapter says which list prints each talent.'],
    ], [0.22, 0.78], small=False)
    c.h('Roles, ranked')
    c.p('What a rogue does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-weapon skirmisher | Two light blades, finesse training for Dex to damage, a flanking partner, and debilitating injury on every hit. The default Unchained rogue and the first sample build. | ref=no
5 | Arcane trickster | Rogue 1, wizard 3, then the prestige class: invisibility makes every attack and every ray a sneak attack. The second sample build. | ref=no
4 | Skill monkey and face | 8 + Int ranks and rogue's edge unlocks cover traps, locks, scouting and talking better than anyone. | ref=no
4 | Feinting duelist | [[Improved Feint]] and [[Greater Feint]] (or Two-Weapon Feint) give sneak attacks without a flank. | ref=no
4 | Ninja-trick vanisher | [[Ki Pool]] and [[Vanishing Trick]]: a swift-action invisibility that makes your next attack a sneak attack. | ref=no
3 | Sniper | Ranged sneak attacks within 30 ft., from hiding or in the first round. Weaker than melee until the Stealth unlocks. | ref=no
3 | Wand user | [[Use Magic Device]] is a class skill, so any wand or scroll becomes yours. A support role for every build. | ref=no
1 | Strength brute | The Core rogue without Dex to damage. Every other class with sneak attack does this better. | ref=no
''')
    c.h('A typical combat round')
    c.table(['When', 'What to do'], [
        ['Round 1', 'Foes who haven\'t acted are flat-footed: every hit is a sneak attack. Win initiative ([[Improved Initiative]], [[Reactionary]]) and attack first.'],
        ['Round 2+', 'Move to flank with a melee ally (or feint, or go invisible), then full attack. Each sneak attack also applies debilitating injury (Unchained, 4th).'],
        ['Choosing the injury', 'Bewildered when your party needs to hit; disoriented when the foe is hitting you; hampered when it is trying to run or reach the casters.'],
        ['When you can\'t get a flank', 'Use the round for a skill: demoralize, a dirty trick, drinking a potion, or a wand. Don\'t trade blows from the front.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Dexterity first; Intelligence and Constitution next', key='abilities')
    c.bottom('Dexterity runs the class: attacks, damage (Unchained), AC, Reflex and most rogue skills. Start at 17 or 18 after race. Intelligence 12 '
             'to 14 for skill ranks; Constitution 14 because a flanker gets hit. Strength is a dump stat for an Unchained rogue. Charisma only for a '
             'face or feint build.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Dexterity**', 'Attack, AC, Reflex, initiative, most rogue skills, and (Unchained finesse training) damage.'],
        ['4', '**Intelligence**', 'Skill ranks (8 + Int a level), and DCs for minor and major magic. 12–14 for most rogues; more for a skill monkey.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. A melee rogue in a flank gets hit; 14 is the floor.'],
        ['3', '**Wisdom**', 'Will (your weak save), Perception and Sense Motive. 12 is a good spend; the ki pool talent uses it.'],
        ['2', '**Charisma**', 'Bluff, Diplomacy, Intimidate, Use Magic Device. A face or feint rogue raises it; others can dump it.'],
        ['1', '**Strength**', 'Carrying capacity only for a Dex rogue. A Core rogue without Dex to damage, or a Skulking Slayer, needs it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Skirmisher (25-point buy)', '10', '18', '14', '13', '12', '8', 'Dex 20 after race; Int 13 for Combat Expertise later.'],
        ['Skirmisher (20-point buy)', '10', '17', '14', '12', '12', '8', 'The Sable Merrow sample build.'],
        ['Skirmisher (15-point buy)', '10', '16', '14', '12', '10', '8', 'Raise Dex at every 4th level.'],
        ['Face or feint (25-point buy)', '8', '16', '14', '14', '12', '14', 'Cha for Bluff and Diplomacy; Int 13+ for Improved Feint.'],
        ['Skill monkey (25-point buy)', '10', '16', '14', '16', '12', '8', '11 ranks a level with a human\'s skilled bonus.'],
        ['Sniper (25-point buy)', '12', '18', '14', '13', '12', '7', 'Str 12 for a composite shortbow.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p(f'Favored class bonuses below are the Core rogue entries in the reference files; most tables let an Unchained rogue use them (Ask Your GM '
        f'#{ask["fcb"]}). Races with no rogue entry take +1 hit point or +1 skill rank per level.', 'small')
    c.rated('race', '''
5 | Human | A bonus feat at 1st and a skill rank every level. Favored class: 1/6 of a rogue talent per level, so two extra talents by 12th. | abilities=+2 any
4 | Goblin | +4 Dex, Small (+1 attack and AC, +4 Stealth), darkvision. Favored class: +1 sneak attack damage in the surprise round or before the target has acted. | abilities=+4 Dex, –2 Str, –2 Cha
4 | Elf | Dex and Int, low-light vision, keen senses. Favored class: +1 daily use of a minor or major magic talent. | abilities=+2 Dex, +2 Int, –2 Con
4 | Ratfolk | Dex and Int, Small, darkvision; swarming lets two ratfolk flank from one square. Speed 20 ft. Favored class: +1/2 on Escape Artist. | abilities=+2 Dex, +2 Int, –2 Str
4 | Tiefling | Dex and Int, darkvision, energy resistances, darkness. Favored class: +1/2 sneak attack damage against outsiders. | abilities=+2 Dex, +2 Int, –2 Cha
4 | Half-Elf | A flexible +2, Skill Focus at 1st, keen senses. Favored class: +1/2 on Bluff to feint and on Diplomacy to gather information. | abilities=+2 any
4 | Hobgoblin | Dex and Con with no penalty, darkvision, +4 Stealth (sneaky). Favored class: lower nonproficiency penalties, then proficiency. | abilities=+2 Dex, +2 Con
3 | Sylph | Dex and Int, darkvision, electricity resistance, feather fall. Favored class: +1/2 on Acrobatics to jump and on Sense Motive. | abilities=+2 Dex, +2 Int, –2 Con
3 | Wayang | Dex and Int, Small, darkvision, shadow magic. Wis penalty hurts Will. Favored class: 1/6 of a rogue talent. | abilities=+2 Dex, +2 Int, –2 Wis
3 | Halfling | Dex and Cha, Small, +1 on all saves, keen senses. A face or feint rogue. Favored class: +1/2 to confirm crits with one weapon. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Kitsune | Dex and Cha, change shape, the Kitsune Trickster archetype. Favored class: 1/6 of a rogue talent. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Vanara | Dex and Wis (Will), low-light vision, nimble (Acrobatics and Climb), prehensile tail. Favored class: 1/6 of a rogue talent. | abilities=+2 Dex, +2 Wis, –2 Cha
3 | Half-Orc | A flexible +2, darkvision, Intimidate; the Skulking Slayer archetype. Favored class: +1/3 to confirm crits while sneak attacking. | abilities=+2 any
3 | Catfolk | Dex and Cha, sprinter, cat's luck. Favored class: +1/2 on Bluff to feint and Sleight of Hand to pickpocket. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Drow | Dex and Cha, darkvision, spell resistance, poison use; light blindness. Favored class: +1/2 on Bluff to feint and pass secret messages. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Fetchling | Dex and Cha, darkvision, shadow blending. Favored class: +1/2 Stealth and Sleight of Hand in dim light or darkness. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Vishkanya | Dex and Cha, poison use, low-light vision. Favored class: +1 CMD against grapple and reposition. | abilities=+2 Dex, +2 Cha, –2 Wis
2 | Changeling | No Dex, but claws, natural armor and darkvision. Favored class: 1/6 of a rogue talent. | abilities=+2 Wis, +2 Cha, –2 Con
2 | Gnome | Small but no Dex. Favored class: +1/2 on Disable Device and Use Magic Device with glyphs, scrolls and magical writings. | abilities=+2 Con, +2 Cha, –2 Str
2 | Dwarf | No Dex and slow, but sturdy. Favored class: bonuses against stone traps only. | abilities=+2 Con, +2 Wis, –2 Cha
1 | Kobold | +2 Dex for –4 Str and –2 Con. Favored class: +1/2 to the trap sense bonus to AC. | abilities=+2 Dex, –4 Str, –2 Con
''', extra='abilities')
    c.callout('tip', 'Custom races (25 RP)',
              f'The arcane trickster sample build uses a 25 RP custom race under the level-12 standard of this project. Confirm custom races at any '
              f'other table (Ask Your GM #{ask["race"]}).')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Winning initiative is a free round of sneak attacks against flat-footed foes. |
3 | Indomitable Faith | +1 Will, your weak save. |
3 | Dirty Fighter | +1 damage when you hit a foe you are flanking. |
3 | Pragmatic Activator | Use Int instead of Cha for Use Magic Device. Big for a wand rogue who dumped Cha. |
3 | Clever Wordplay | One Cha skill uses Int instead (Bluff for a feint rogue). |
3 | Ambush Training | +1 initiative, and +1 weapon damage in a surprise round you act in. |
2 | Anatomist | +1 to confirm critical hits. |
2 | Killer | Extra damage equal to the crit multiplier on a critical hit. |
2 | Deft Dodger | +1 Reflex. |
2 | Resilient | +1 Fortitude. |
2 | Suspicious | +1 Sense Motive, and it becomes a class skill. |
2 | Child of the Streets | +1 Sleight of Hand, and it becomes a class skill. |
2 | Dangerously Curious | +1 Use Magic Device; rogues already have it as a class skill. |
2 | Tireless Logic | Once a day, roll an Int-based skill or ability check twice. |
2 | Highlander | +1 Stealth (more in hilly terrain); needs a hills or mountain region. |
2 | Elven Reflexes | Half-elf only: +2 initiative. Doesn't stack with Reactionary (both trait bonuses). |
''')
    c.p('Two traits at 1st level, from different categories.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Reflex · 8 + Int skills', key='class-features')
    c.bottom('Sneak attack is the class; finesse training and debilitating injury (Unchained) make it hit and protect you. Talents every even level '
             'add the tricks; rogue\'s edge adds skill unlocks. The Core rogue has sneak attack, talents and evasion but none of the Unchained additions.')
    c.rated('feature', f'''
5 | Sneak attack | +1d6 at 1st and every odd level (10d6 at 19th) against a flanked foe or one denied its Dex bonus. Ranged only within 30 ft. Not against total concealment; Unchained sneak attack works through normal concealment. | lvl=1; {UR}
5 | Finesse training | Unchained. [[Weapon Finesse]] free at 1st. From 3rd, Dex instead of Str to damage with one weapon type; another type at 11th and 19th. Off-hand adds half Dex, two-handed 1-1/2 (official FAQ). | lvl=1; {UR}
5 | Debilitating injury | Unchained, 4th. Each sneak attack also bewilders, disorients or hampers the foe for 1 round; more sneak attacks extend it. The Unchained rogue's best defense. | lvl=4; {UR}
4 | Rogue talents | A talent every even level; advanced talents from 10th. See [[ch:talents]]. | lvl=2; {UR}
4 | Rogue's edge | Unchained, 5th. Skill unlocks for one skill; another skill at 10th, 15th and 20th. See [[ch:edge]]. | lvl=5; {UR}
4 | Evasion | No damage on a successful Reflex save against area effects, in light or no armor. | lvl=2; {UR}
4 | Advanced talents | From 10th: improved evasion, dispelling attack, opportunist and more, in place of a talent. | lvl=10; {UR}
4 | Master strike | 20th. Each sneak attack can put the foe to sleep, paralyse it or kill it (Fort negates; DC 10 + 1/2 level + Dex; Int for the Core rogue). | lvl=20; {UR}
3 | Trapfinding | +1/2 level on Perception to find traps and on Disable Device; you can disarm magic traps. | lvl=1; {UR}
3 | Uncanny dodge | 4th. You can't be caught flat-footed and keep your Dex bonus against invisible attackers. | lvl=4; {UR}
3 | Improved uncanny dodge | 8th. You can't be flanked, except by a rogue four or more levels higher. | lvl=8; {UR}
2 | Danger sense | Unchained, 3rd. +1 on Reflex and AC against traps and on Perception to avoid surprise, rising every 3 levels. Replaces trap sense; counts as trap sense for archetypes. | lvl=3; {UR}
2 | Trap sense | Core only, 3rd. +1 on Reflex and AC against traps, rising every 3 levels. | lvl=3; db=Rogue
''')
    c.h('Level table (Unchained rogue 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Rogue (Unchained)', casting=False))
    c.p('The Core rogue has the same BAB, saves, sneak attack and talents, with trap sense in place of danger sense and no finesse training, '
        'debilitating injury or rogue\'s edge. Source: the class tables in the reference files.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of master strike. A character who traded the capstone '
        'away through an archetype can\'t take one.', 'small')
    c.rated('capstone', f'''
4 | Master strike (default) | Every sneak attack can sleep, paralyse or kill (Fort negates). Strong against foes with a low Fortitude. | lvl=20; {UR}
4 | The Right Spot | Once a round, sneak attack damage on an attack even if the foe isn't flanked or denied Dex. Not against immune creatures. | lvl=20; {UR}; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. Dex and Con. | lvl=20; {UR}; src=Chronicle of Legends
3 | Masterful Talent | +4 on all skills. | lvl=20; {UR}; src=Chronicle of Legends
2 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; {UR}; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers, as head of an organization. | lvl=20; {UR}; src=Chronicle of Legends; ask={ask["leadership"]}
2 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; {UR}; src=Chronicle of Legends
''')


def sneak_attack(g, ask):
    c = g.chapter('Getting Sneak Attack', 'Every way to make a foe lose its Dex bonus, ranked', key='sneak-attack')
    c.bottom('Flank with a melee ally first; it is free and works every round. Add one way that doesn\'t need an ally: invisibility, a feint, or '
             'winning initiative. Creatures immune to precision damage (oozes, many elementals and undead in older printings) ignore all of it.')
    c.rated('tactic', '''
5 | Flanking | You and an ally threaten the foe from opposite sides. The default; debilitating injury and teamwork feats make it better. | ref=no
5 | Invisibility | A foe that can't see you is denied Dex. A wand of [[Invisibility]] (Use Magic Device), [[Vanish]] (major magic), [[Vanishing Trick]] or a ring. Normal invisibility ends after your first attack. | ref=no
4 | First round (flat-footed) | Foes who haven't acted are flat-footed. [[Improved Initiative]], [[Reactionary]] and high Dex make this happen most fights; Quick Shot exploits it. | ref=no
4 | Greater Feint | A greater-feinted foe is denied Dex against all melee attacks until your next turn (official FAQ). [[Two-Weapon Feint]] turns your first attack into the feint. | ref=no
4 | Blinded, stunned or pinned foes | Blinded, stunned, pinned, paralysed or helpless foes are denied Dex. Glitterdust, dirty tricks and an ally's [[Color Spray]] feed you. | ref=no
3 | Feint (move action) | [[Improved Feint]]: one denied-Dex attack per feint. Works anywhere, against anything that can be fooled. | ref=no
3 | Shaken + Shatter Defenses | Demoralize, then every hit makes the foe flat-footed to you. A sap, Dazzling Display or the Enforcer feat. | ref=no
3 | Gang Up / Unwitting Ally | [[Gang Up]]: count as flanking with two allies nearby. Unwitting Ally turns an enemy into a flanking partner. | ref=no
3 | Stealth and sniping | Attack from hiding: the foe is flat-footed. The Stealth skill unlocks cut the sniping penalty and keep the foe denied Dex all turn (15th). | ref=no
3 | Scout archetype | Sneak attack on a charge (4th) or after moving more than 10 ft. (8th), no flank needed. Not against uncanny dodge. | ref=no
2 | Hunter's Surprise | Once a day, one adjacent foe takes sneak attack on every attack until your next turn. | ref=no
''')
    c.callout('note', 'What stops sneak attack',
              'Total concealment (and, for the Core rogue, any concealment). Ranged attacks beyond 30 ft. Creatures immune to precision damage or critical '
              'hits as their entry says. Uncanny dodge stops flat-footed sneak attacks; improved uncanny dodge stops flanking unless you have four more '
              'rogue levels than the foe has uncanny-dodge levels.')
