"""Medium tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the medium entries in the class text
(text/classes.json). Every array below was checked against the 25-point costs used by guidegen/checks.py.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A medium is a four-level spontaneous psychic caster who casts from Charisma, but his spells are the smaller half of the class. Each morning '
        'a one-hour seance invites a legendary spirit into his body: the archmage (arcane spells), champion (a warrior), guardian (a tank), '
        'hierophant (a healer), marshal (a leader) or trickster (a skill expert). The spirit gives a bonus on its own rolls, a seance boon he can '
        'share with the party, and four spirit powers that unlock at 1st, 6th, 11th and 17th. In return it gains influence over him: spirit surge, '
        'and the strongest powers, buy success with influence, and at 3 points he suffers the spirit\'s penalty; at 5 he loses control. Taboos '
        'buy free surges. This tome is meant to be the one book you need to build any medium: every class feature and capstone, every legend '
        'and spirit power, influence turn by turn, every archetype, rated spells from 0 to 4th plus the archmage and hierophant picks, feats by '
        'role, multiclassing and prestige classes, gear and fourteen Build Paths.',
        'is the earliest medium level at which a single-classed medium can take or use the option; for spells, the level at which a medium can '
        'cast that spell level (1st at 4th, 2nd at 7th, 3rd at 10th, 4th at 13th; archmage and hierophant days start a level-by-level table of their own).')


def glance(g):
    c = g.chapter('The Medium at a Glance', 'Who should play one, how a medium wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Will', '4 + Int', 'Spontaneous psychic, 0 to 4th', 'Charisma (and Str for a champion)']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'Whatever the party lacks today. A champion medium fights nearly like a fighter, an archmage casts sorcerer/wizard spells, a '
                     'hierophant heals and channels, a marshal makes everyone better, a guardian holds the line, a trickster has every skill.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Will only, 4 + Int skills. Simple weapons, light and medium armor (no shields until the guardian).'],
        ['**Key abilities**', 'Charisma runs spells, energy font and the marshal; Strength runs a champion. Constitution next: two poor saves.'],
        ['**Strengths**', 'Flexibility from day to day. The spirit bonus rises to +6 on a whole category of rolls, and spirit surge turns near misses '
                          'into successes. Shared seance hands the seance boon to every ally who joins. Sudden attack and fleet charge give a champion '
                          'more attacks than most martial classes.'],
        ['**Weaknesses**', 'You choose once a day, and a seance needs an hour and the right place. Influence is a budget: overspend and the spirit '
                           'penalizes you, then takes over. Only four spell levels, and few spells known. Two poor saves.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a medium does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Spirit warrior (champion) | Spirit bonus on attack, damage and Fortitude, all martial weapons, an extra attack on every full attack at 6th and move-and-full-attack at 11th. With Power Attack and a two-handed weapon it keeps pace with a fighter. | ref=no
5 | Arcane caster (archmage) | The mesmerist table of spells per day, a sorcerer/wizard spell of each level, free casts at 6th and any sorcerer/wizard spell from 11th. The best caster day a medium has. | ref=no
4 | Leader and buffer (marshal) | Spirit surge on any ally's roll from 1st, a party-wide bonus on attacks and damage or saves at 6th, and extra actions for allies at 11th. Every boon at once with shared seance. | ref=no
4 | Healer (hierophant) | Divine spells from the cleric list, channel energy at 6th, cure spells known free. Fills the healer's seat for a day. | ref=no
4 | Skill expert (trickster) | Two skills at full ranks with no investment, the spirit bonus on every skill, precision damage at 6th. | ref=no
3 | Tank (guardian) | Heavy armor and shields, spirit bonus to AC and Reflex and Fortitude, DR and resistances at 6th. The influence penalty (always fighting defensively) hurts. | ref=no
2 | Pure spellcaster on the medium list | Without the archmage or hierophant, four levels of psychic spells with two to six known per level. Good support, not a primary caster. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Pick tomorrow\'s problem. Hold an hour-long seance at a fitting place ([[ch:spirits]]) with every ally who will join, accept a taboo '
                    'for two free surges, choose the spirit\'s options (archmage spells, champion\'s exotic weapon, trickster skills).'],
        ['Round 1', 'Champion: move in and attack, or charge. Archmage: your best spell. Marshal: inspiring call on the party\'s attack round (6th+). '
                    'Keep spirit surge ready: it is free, needs no action and turns a failed roll that your spirit bonus modified into a success.'],
        ['Round 2+', 'Full attacks with sudden attack; spells; surges on saves that matter. Count influence: 1 from the seance, +1 per surge without a '
                     'free use. Stop at 2 unless the fight is worth the penalty at 3.'],
        ['After the fight', 'Propitiation (9th) removes 1 influence in 10 minutes once a day. Wands and potions fill the gaps your spirit left today.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Charisma or Strength first; then Constitution', key='abilities')
    c.bottom('Pick the spirit you will channel most and build for it. A champion-first medium puts 16 in Strength and 14 in Charisma; an archmage or '
             'marshal puts 17 or 18 in Charisma. Constitution 14 always: Fortitude and Reflex are poor saves. You need Charisma 14 to cast 4th-level '
             'medium spells and 16 for the archmage\'s 6th-level slot.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Charisma**', 'Spell DCs and bonus spells, energy font channels (1 + Cha), Bluff, Diplomacy, Intimidate, Use Magic Device. The marshal adds '
                              'the spirit bonus to Charisma checks. Spells need Cha 10 + spell level.'],
        ['4', '**Strength**', 'The champion\'s attack and damage. A medium who channels the champion three days in four wants Strength first.'],
        ['4', '**Constitution**', 'Hit points and Fortitude; only Will is a good save.'],
        ['3', '**Dexterity**', 'AC in medium armor (Dex +3 cap in a breastplate), initiative and Reflex. The trickster uses it for many skills.'],
        ['2', '**Wisdom**', 'Perception and Sense Motive. The hierophant\'s spirit bonus applies on Wisdom checks.'],
        ['2', '**Intelligence**', 'Only 4 + Int skills. The archmage\'s spirit bonus covers Intelligence checks and Int skills.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Champion first', '16', '14', '14', '10', '10', '14', 'Str 18 after a +2 race. Raise Str at every increase.'],
        ['Archmage first', '8', '14', '14', '10', '10', '18', 'Cha 20 after a +2 race. You can still channel the champion, badly.'],
        ['Balanced (marshal)', '13', '14', '14', '12', '10', '16', 'A spirit for every day, Cha for the marshal and spells.'],
        ['Guardian', '16', '10', '16', '10', '10', '14', 'Heavy armor makes Dex nearly useless.'],
        ['Trickster', '10', '16', '14', '14', '12', '13', 'More skill ranks; the trickster supplies the rest.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the medium entries in the class text. The strongest are the gillman\'s +1/6 spirit bonus (+3 by 18th, on '
        'every roll your spirit covers), the human and half-orc\'s extra free surges with a taboo, and the catfolk\'s and halfling\'s bigger surge '
        'and boon. A race with no medium entry takes +1 hit point or +1 skill rank a level.', 'small')
    c.rated('race', f'''
5 | Human | A flexible +2 and a bonus feat. Favored class: +1/4 free spirit surge a day when you accept a taboo (about five more by 20th). | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Same favored class bonus as the human. A fine champion medium. | abilities=+2 any
4 | Gillman | Con and Cha. Favored class: +1/6 spirit bonus, the strongest medium bonus in the game. Water dependent. | abilities=+2 Con, +2 Cha, –2 Wis; ask={ask["races"]}
4 | Catfolk | Dex and Cha. Favored class: +1/3 to every spirit surge die. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
4 | Halfling | Dex and Cha, Small, +1 on all saves. Favored class: +1/3 to your own seance boon (archmage spell damage, champion weapon damage). | abilities=+2 Dex, +2 Cha, –2 Str
3 | Shabti | Con and Cha, darkvision, native outsider. Favored class: +1/5 to the boon allies get from shared seance. | abilities=+2 Con, +2 Cha; ask={ask["races"]}
3 | Grippli | Dex and Wis, Small, darkvision. Favored class: +1/4 on checks you spirit surge. The Fiend Keeper's home people. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
3 | Tengu | Dex and Wis. Favored class: +1/4 on checks you spirit surge. Con –2 hurts. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1/3 on occult skill unlock checks. | abilities=+2 any
3 | Aasimar | Wis and Cha, darkvision. No medium favored class entry. | abilities=+2 Wis, +2 Cha
3 | Kitsune | Dex and Cha. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
3 | Gnome | Con and Cha, Small. Favored class: +1/2 on social skills against spirits, undead, phantoms and astral natives. | abilities=+2 Con, +2 Cha, –2 Str
2 | Wayang | Dex and Int, Small. Same taboo bonus as the human, but no Cha or Str. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
2 | Dwarf | Con and Wis, Cha –2. Favored class: +1/2 on saves against possession and to end haunt channeler, location channel and spacious soul. Suits the Hidden Name 90 Spirit Channeler on Wisdom. | abilities=+2 Con, +2 Wis, –2 Cha
2 | Elf | Dex and Int, Con –2. Favored class: +1/3 on occult skill unlock checks. | abilities=+2 Dex, +2 Int, –2 Con
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', f'''
4 | Servitor of Spirits | Accept a taboo of your channeled spirit each day for a +1 trait bonus once a day on a roll your spirit bonus covers. A medium's own trait. Hidden Far East region. | ask={ask["regional"]}
4 | Reactionary | +2 initiative. Influence at 3 already costs you 2. |
3 | Guiding Spirit | Once a day, swift action: roll your next d20 that round twice and take the better. |
3 | Magical Lineage | One spell counts as 1 level lower for metamagic. |
3 | Heirloom Weapon | +1 attack with one weapon of your family. Matches the champion's single-weapon taboo. |
3 | Armor Expert | –1 armor check penalty. Medium armor is your normal wear. |
3 | Focused Mind | +2 on concentration checks; thought components make concentration harder. |
3 | Indomitable Faith | +1 Will. |
2 | Deft Dodger | +1 Reflex, a poor save. |
2 | Hidden Name 90 Adherent | +2 Will while you suffer a physical ailment, and a bonus while under a mental one. |
2 | Fast Talker | +1 Bluff and Bluff as a class skill. A face medium on marshal days. |
''')
    c.h('Skills')
    c.p('Four ranks a level plus Int, on a 16-skill list. The trickster lends two skills at full ranks each day and the spirit bonus on all skills, so on '
        'trickster days you can skip ranks in Disable Device or Stealth. Ranks for prestige classes are in [[ch:multiclass]].', 'small')
    c.table(['Skill', 'Priority', 'Why'], [
        ['Perception', 'Max', 'The most rolled skill. The hierophant\'s spirit bonus applies.'],
        ['Use Magic Device', 'Max', 'Charisma-based: wands of [[Cure Light Wounds]] and every spell your spirit didn\'t give you today.'],
        ['Knowledge (planes, religion, arcana)', 'High', 'Identify outsiders, undead and magic. The archmage\'s spirit bonus applies; the storyteller lives on them.'],
        ['Diplomacy', 'High', 'The party face on marshal days (spirit bonus on Charisma skills, and twice on a surge).'],
        ['Spellcraft', 'Medium', 'Identify spells and items; Int-based, so the archmage helps.'],
        ['Intimidate', 'Medium', 'Demoralize on champion days with a Charisma build.'],
        ['Sense Motive', 'Medium', 'Wisdom-based, so it pairs with the hierophant.'],
        ['Heal', 'Low', 'Stabilize and treat; the hierophant adds his bonus.'],
        ['Fly', 'Low', 'Only if your party flies often.'],
        ['Perform', 'Low', 'The Storyteller\'s performance skill (act, comedy or oratory).'],
    ], [0.3, 0.1, 0.6], small=False)
    c.p('Two traits at 1st level, from different categories (Reactionary and Heirloom Weapon are Combat; Magical Lineage, Focused Mind and Guiding Spirit '
        'are Magic; Servitor of Spirits is Regional).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Will · 4 + Int skills · 4 levels of psychic spells', key='class-features')
    c.bottom('Your spirit is the class. The spirit bonus (+1 to +6), the seance boon and four spirit powers decide what you do each day; spirit surge '
             'turns failures into successes for influence; taboos make two surges a day free. Shared seance (2nd) gives the party your boon. '
             'Propitiation (9th) and trance of three (15th) are the best later features; the rest are investigation tools.')
    c.rated('feature', f'''
5 | Spirit | One hour seance a day at a fitting location: the spirit's seance boon and lesser power for 24 hours, the intermediate power at 6th, greater at 11th and supreme at 17th. The spirit gains 1 influence. See [[ch:spirits]]. | lvl=1; db=Medium; ask={ask["location"]}
5 | Spirit Bonus | +1 on the checks and statistics your spirit names (champion: attack, non-spell damage, Str checks, Fortitude), +2 at 4th and every 4 levels to +6 at 20th. An untyped bonus. | lvl=1; db=Medium
5 | Spirit Surge | After you fail a d20 roll that your spirit bonus modified, add 1d6 (1d8 at 10th, 1d10 at 20th) with no action. Once a round. Costs 1 influence unless you have a free use. | lvl=1; db=Medium
5 | Spirit Power (lesser) | The spirit's 1st-level power: archmage arcana, champion's prowess, guardian's shield, divine surge, marshal's order or trickster's edge. | lvl=1; db=Medium
5 | Spirit Power (intermediate) | Sudden attack (an extra attack on full attacks), inspiring call, energy font, arcane surge, absorb blow or surprise strike. | lvl=6; db=Medium
4 | Spirit Power (greater) | Fleet charge, decisive strike, wild arcana, sudden block, overflowing grace or transfer magic. | lvl=11; db=Medium
4 | Spirit Power (supreme) | Legendary champion (two combat feats), legendary archmage (any sorcerer/wizard spell once a day), a minor miracle, and more. | lvl=17; db=Medium
4 | Taboo | From 2nd, accept one taboo of your spirit each seance for two free spirit surges. Breaking it costs –2 on most rolls for an hour and 1 influence. | lvl=2; db=Medium; ask={ask["taboo"]}
4 | Shared Seance | From 2nd, every ally who joins your seance (touching a participant, Int 3+) gets the seance boon for 24 hours. +2 damage on spells or weapons for the whole party. | lvl=2; db=Medium
4 | Propitiation | From 9th, once a day, a 10-minute rite lowers influence by 1 (not below 1). Another surge, or out of the penalty after a hard fight. | lvl=9; db=Medium
4 | Trance of Three | From 15th, swift action and 1 influence: a second legend's intermediate power for 1 round a level. Sudden attack on an archmage day, energy font on a champion day. | lvl=15; db=Medium
4 | Spells | Spontaneous psychic casting to 4th from the medium list, Charisma-based. Spell level N arrives at 4th, 7th, 10th and 13th. Spell swap at 5th and every 3 levels. The archmage and hierophant change this. See [[ch:spells]]. | lvl=4; db=Medium; ask={ask["psychic"]}
3 | Spirit Mastery | At 19th, two more free spirit surges a day with or without a taboo, and four (not two) per forgone spirit power. | lvl=19; db=Medium
3 | Ask the Spirits | From 13th, contact other plane (Astral Plane) any number of times a day, with no risk to Int or Cha. Unlimited divination. | lvl=13; db=Medium
3 | Knacks | Known 0-level spells cast at will: [[Guidance]], [[Detect Magic]], [[Stabilize]], [[Light]]. | lvl=1; db=Medium
3 | Weapon and armor proficiency | Simple weapons, light and medium armor, no shields. The champion adds martial weapons, the guardian heavy armor and shields. | lvl=1; db=Medium
2 | Location Channel | From 5th, call spirit into your body at a place of death or importance, for 1 round a level, so allies can question it. | lvl=5; db=Medium
2 | Connection Channel | From 7th, location channel anywhere, given a connection to the dead. | lvl=7; db=Medium
2 | Haunt Channeler | From 3rd, always act in a haunt's surprise round, touch it for 1d6 per 2 levels as positive energy and ask it a question, or skip your save to take its whole effect yourself and spare the party (the haunt then controls your body for 24 hours; a Will save each minute ends it). | lvl=3; db=Medium
2 | Spacious Soul | From 18th, an ally from your seance who dies in sight can live on inside you, using your body with its own spells and abilities. Grim but a real save for a fallen caster. | lvl=18; db=Medium
1 | Astral Journey | From 14th, astral projection for yourself only, on the Astral Plane only, with nonmagical gear. A ribbon. | lvl=14; db=Medium
''', sort=True)
    c.callout('note', 'Influence: the rules in one box',
              'A seance gives your spirit 1 influence. Spirit surge without a free use, some powers (arcane surge, wild arcana, decisive strike, transfer '
              'magic, trance of three) and a broken taboo each add 1. At **3 or more** you meld with the spirit: –2 on initiative and the spirit\'s own '
              'influence penalty (champion: Int checks and caster level; archmage: Str, Con, attacks and weapon damage), but +4 against possession and '
              '+2 on saves against other mind-affecting effects. At **5 or more** the spirit takes over and you are an NPC until you wake. Influence '
              'resets when the spirit leaves after 24 hours. If you would lose your last point you lose the spirit but can\'t hold a new seance yet.',
              'Free surges: two for a taboo (2nd), two for each spirit power you give up at the seance (channeling a weaker spirit), two more from spirit '
              'mastery (19th). A human or half-orc adds 1/4 a level with a taboo.')
    c.callout('tip', 'A weaker spirit is a real option',
              'At the seance you can give up powers from the top down for two free surges each. At 6th to 10th, giving up the intermediate power '
              'is rarely worth it; at 11th to 16th an archmage who will not use wild arcana that day, or a guardian who will not use sudden block, '
              'can trade it for two free surges. Spirit mastery doubles the trade at 19th.')
    c.h('Level table (medium 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Medium', casting=True))
    c.p('Source: the medium class table in the reference files. Spells per day only; your Charisma adds bonus spells. Spells known: 2 knacks at 1st, 4 knacks '
        'and 2 1st-level spells at 4th, rising to 6/6/6/6/5 at 18th. The archmage and hierophant use the mesmerist table instead (1st-level slots from '
        f'1st, up to 6th-level slots at 16th: Ask Your GM #{ask["arcana"]}).', 'small')
    c.h('Capstones')
    c.p('A medium\'s 20th-level capstone is astral beacon. Chronicle of Legends lets you take one of the capstones below in its place. A character '
        'who traded astral beacon away through an archetype (Hidden Wizard Nation Channeler, Reanimated Medium, Spirit Dancer, Storyteller) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Astral Beacon | As a free action, channel all five other legends for 1 round: their intermediate, greater and supreme powers at once (sudden attack, inspiring call, fleet charge, legendary guardian). Influence goes to each legend separately. A huge round once in a while. | lvl=20; db=Medium
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like. Strength and Charisma for a champion who also casts. | lvl=20; db=Medium; src=Chronicle of Legends
4 | Hardened Soul | The spirit takes over only at 8 influence, not 5, and spirit surge becomes 2d8. Three more surges a day before disaster. | lvl=20; db=Medium; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Medium; src=Chronicle of Legends
3 | Deep Magics | One more spell known of each spell level you can cast. | lvl=20; db=Medium; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Medium; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Medium; src=Chronicle of Legends; ask={ask["leadership"]}
''')
