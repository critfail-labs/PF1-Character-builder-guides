"""Medium tome: Playing a Medium. The seance routine, the influence budget, action economy by spirit, level-by-level advice and tactics.

Everything here is drawn from the class and spirit texts in builder-ref (text/classes.json, text/class-options.json); no new rules."""


def playing(g, ask):
    c = g.chapter('Playing a Medium', 'The seance, the influence budget, each spirit\'s turn, and advice for every level', key='playing')
    c.bottom('Spend influence like money: the seance costs 1, two surges a day are free with a taboo, and you can afford one more surge before the '
             'influence penalty (at 3). Save that last point for the save that matters. Pick tomorrow\'s spirit tonight, and hold the seance where '
             'the whole party can join, so everyone gets the boon.')
    c.h('The morning seance, step by step')
    c.table(['Step', 'What to decide'], [
        ['1. Legend', 'Which problem will today bring? Use the table at the end of [[ch:spirits]]. When in doubt, the champion for a fighting day '
                      'and the archmage or marshal for anything else.'],
        ['2. Place', f'A location tied to the legend. The official FAQ allows any good conceptual tie: a sparring circle you mark out for the champion, a '
                     f'shelf of books for the archmage, a shrine for the hierophant (Ask Your GM #{ask["location"]}).'],
        ['3. Participants', 'Every ally who touches a participant and opens himself to the spirit gets the seance boon from 2nd (shared seance). They '
                            'can act normally during the hour. Some powers (marshal\'s order) work only for participants.'],
        ['4. Options', 'Archmage and hierophant: one spell of each level you can cast. Champion: the exotic weapon. Trickster: two skills (and the boon '
                       'skill). Marshal: each participant\'s boon. Legendary champion: two combat feats.'],
        ['5. Taboo', f'Accept one for two free surges (2nd+). Pick the one your plans won\'t break: the named weapon for a champion, "use your own '
                     f'magic first" for an archmage (Ask Your GM #{ask["taboo"]}).'],
        ['6. Weaker spirit?', 'Give up the top power for two more free surges each, if you won\'t use it today.'],
    ], [0.2, 0.8], small=False)
    c.h('The influence budget')
    c.p('Influence starts at 1. These are the free and paid ways to spend it, and how many surges you can afford before the penalty at 3 and the loss of '
        'control at 5.', 'small')
    c.table(['Level', 'Free surges a day', 'Paid before the penalty (3)', 'Paid before losing control (5)', 'Notes'], [
        ['1st', '0', '1', '3', 'No taboo yet. A single surge is safe.'],
        ['2nd to 8th', '2 (taboo)', '1', '3', 'Human or half-orc: +1/4 free a level.'],
        ['9th to 18th', '2 (taboo)', '1, then propitiation', '3', 'Propitiation removes 1 influence once a day (10 minutes).'],
        ['11th+ (weaker spirit)', '4 (taboo + greater power given up)', '1', '3', 'Only on days you won\'t use the greater power.'],
        ['19th', '4 (taboo + spirit mastery)', '1', '3', 'Spirit mastery: +2 free, and +4 per power given up.'],
        ['20th, Hardened Soul', '4', '1', '6 (control lost at 8)', 'Surge die 2d8.'],
    ], [0.17, 0.2, 0.2, 0.2, 0.23], small=False)
    c.callout('tip', 'Powers that cost influence',
              'Arcane surge and wild arcana (archmage), decisive strike (marshal), transfer magic (trickster) and trance of three each cost 1. On an archmage '
              'day at 11th, two wild arcana casts take you from 1 to 3 influence: you are now a frail scholar (–spirit bonus on attacks and Strength) '
              'but still a full caster. Plan to sit at 3 on caster days and at 2 on champion days, where the penalty hits your caster level, not your '
              'sword arm.')
    c.h('A round with each spirit')
    c.table(['Spirit', 'Swift', 'Move', 'Standard or full round', 'Free'], [
        ['Champion', 'Fleet charge (11th)', 'Close in', 'Full attack with sudden attack (6th), or move + full attack with fleet charge', 'Surge a miss'],
        ['Archmage', 'Quickened spell (feat)', 'Reposition', 'Your best spell; arcane surge (6th) or wild arcana (11th) when slots run out', 'Surge a concentration check'],
        ['Marshal', 'Decisive strike (11th), inspiring call at 17th', 'Inspiring call (11th)', 'Inspiring call (6th) or decisive strike as a standard: an ally\'s spell or attack', 'Surge an ally\'s save'],
        ['Hierophant', '-', 'Reposition', 'Channel energy (6th), a cleric spell, a cure', 'Surge a Will save'],
        ['Guardian', '-', 'Stay adjacent to the ally you protect', 'Attack (defensively at 3 influence), [[Paladin\'s Sacrifice]]', 'Sudden block (11th)'],
        ['Trickster', '-', 'Flank or hide', 'Attack a flat-footed foe (surprise strike, 6th), skill uses', 'Surge any skill check'],
    ], [0.13, 0.17, 0.14, 0.4, 0.16], small=True)
    c.h('Level by level')
    c.table(['Level', 'What changes', 'Advice'], [
        ['1st', 'Spirit, +1 bonus, lesser power, surge 1d6', 'Champion or archmage most days. The archmage gives you 1st-level spells from 1st.'],
        ['2nd', 'Shared seance, taboo', 'Invite the party to every seance. Two free surges a day.'],
        ['3rd', 'Haunt channeler', 'Act in a haunt\'s surprise round; touch it for positive damage.'],
        ['4th', 'Spirit bonus +2, 1st-level medium spells', '[[Heroism]] isn\'t yet yours (2nd level); take [[Remove Fear]] and [[Liberating Command]] or [[Command]].'],
        ['5th', 'Location channel', 'Question the dead in their own place. First spell swap.'],
        ['6th', 'Intermediate powers', 'The big jump: sudden attack, inspiring call, energy font, arcane surge, absorb blow.'],
        ['7th', 'Connection channel, 2nd-level spells', '[[Haste]] at 7th on the medium list. Take it.'],
        ['8th', 'Spirit bonus +3, BAB +6', 'Iterative attacks: sudden attack now adds a third.'],
        ['9th', 'Propitiation', 'One more surge a day, or out of the penalty after a hard fight.'],
        ['10th', 'Surge 1d8, 3rd-level spells', '[[Fly]], [[Dimension Door]], [[Dispel Magic]], [[Summon Monster IV|summon monster IV]].'],
        ['11th', 'Greater powers', 'Fleet charge, wild arcana, decisive strike, sudden block.'],
        ['12th', 'Spirit bonus +4', ''],
        ['13th', 'Ask the spirits, 4th-level spells', '[[Freedom of Movement]], [[Teleport]], [[Death Ward]], [[Hold Monster]].'],
        ['14th', 'Astral journey', 'A ribbon.'],
        ['15th', 'Trance of three', 'Borrow another legend\'s intermediate power for a fight: sudden attack on an archmage day.'],
        ['16th', 'Spirit bonus +5', 'Archmage: 6th-level slots on the mesmerist table.'],
        ['17th', 'Supreme powers', 'Legendary champion feats, legendary archmage, legendary marshal\'s free surges.'],
        ['18th', 'Spacious soul', 'A dying ally can live on in you.'],
        ['19th', 'Spirit mastery', 'Two more free surges a day.'],
        ['20th', 'Astral beacon, +6, surge 1d10', 'Or Hardened Soul for three more surges before disaster.'],
    ], [0.08, 0.36, 0.56], small=True)
    c.h('Tactics')
    c.table(['Situation', 'What to do'], [
        ['Fear and emotion effects', 'Psychic spells need emotion components: a shaken medium can\'t cast most spells (official FAQ). Keep [[Remove Fear]] '
                                     'or a potion, and lean on the champion, whose attacks don\'t care.'],
        ['You are at 2 influence and fail a big save', 'Surge it. 3 influence costs initiative and the spirit\'s penalty, but +4 against possession and '
                                                     '+2 on other mind-affecting saves come with it.'],
        ['You are at 4 influence', 'Stop. One more and the GM runs your character until tomorrow. Retreat and use propitiation if you have it.'],
        ['The champion\'s penalty hits caster level', 'At 3 influence a champion medium casts at a lower caster level, maybe none. Cast buffs before you surge.'],
        ['Archmage at 3 influence', 'The penalty hits Strength, Con checks, attacks and weapon damage. Stay back and cast.'],
        ['Guardian at 3 influence', 'You must fight and cast defensively and lose damage. Use sudden block and absorb blow; let others deal damage.'],
        ['Trickster at 3 influence', 'Allies can\'t buff you easily: cast beneficial touch spells on yourself or drink potions.'],
        ['Wrong spirit for the day', 'Trance of three (15th) borrows one intermediate power; at lower levels, wands and scrolls through Use Magic Device fill the gap.'],
    ], [0.3, 0.7], small=False)
    c.h('Seance locations on the road')
    c.p(f'The official FAQ lets a medium channel a legend from any location with a good conceptual tie, even one he sets up himself (hunt a deer, then '
        f'channel a legendary hunter there). These are ideas to agree with your GM before the campaign starts (Ask Your GM #{ask["location"]}).', 'small')
    c.table(['Legend', 'Favored locations (class text)', 'Ideas in a dungeon or on the road'], [
        ['Champion', 'Arenas, battlefields, places of violence, practice yards', 'Last night\'s fight site, a sparring circle at camp, a monster\'s lair you cleared'],
        ['Archmage', 'Arcane redoubts, areas of unusual magic, libraries, schools', 'A wizard\'s study you loot, a shelf of spellbooks, the site of a magical trap'],
        ['Guardian', 'City walls, forts, gates, keeps', 'A barricaded door, a camp palisade, a dungeon guard post'],
        ['Hierophant', 'Altars, churches, sacred groves, shrines', 'A roadside shrine, an altar in a ruined temple, a grove at camp'],
        ['Marshal', 'Council rooms, stages, theaters, throne rooms', 'A war council around the campfire, a bandit chief\'s hall, a village square'],
        ['Trickster', 'Alleys, mazes, taverns, trap-filled locations', 'An inn\'s common room, a trapped corridor, a twisting cave'],
    ], [0.13, 0.4, 0.47], small=False)
    c.h('The investigation features')
    c.table(['Feature', 'Level', 'How to use it'], [
        ['Haunt channeler', '3rd', 'You always act in a haunt\'s surprise round. Touch it for 1d6 per 2 levels (as positive energy) and ask one question, '
                                   'or skip your save to take its whole effect so it hits no one else (it then controls you for 24 hours).'],
        ['Location channel', '5th', 'At a place of death or importance, call the dead into your body for 1 round a level, as call spirit; the other '
                                    'participants ask the questions. A murder mystery tool.'],
        ['Connection channel', '7th', 'Location channel anywhere, given a connection to the dead. An ally who knew the dead better can lend his familiarity.'],
        ['Ask the spirits', '13th', 'Contact other plane (Astral Plane) as often as you like, with no risk to Int and Cha. Plan the next adventure.'],
        ['Astral journey', '14th', 'Astral projection for yourself on the Astral Plane only, with nonmagical gear. Scouting on the Astral Plane.'],
        ['Spacious soul', '18th', 'A seance ally who dies in sight lives on in you, with his own spells and BAB but your physical scores, until raised.'],
    ], [0.18, 0.08, 0.74], small=False)
    c.h('What to channel for your party')
    c.table(['Your party has', 'Channel most days', 'Why'], [
        ['Two or more martial characters', 'Marshal', 'Each picks the champion boon (+2 damage); inspiring call and decisive strike multiply their attacks.'],
        ['No full arcane caster', 'Archmage', 'Wild arcana and daily picks cover [[Glitterdust]], [[Fireball]], [[Black Tentacles]] and the utility spells.'],
        ['No divine caster', 'Hierophant', 'Channel energy and cure spells free; [[Restoration]] and [[Breath of Life]] as picks.'],
        ['No rogue', 'Trickster', 'Disable Device and Perception at full ranks with no skill points spent.'],
        ['Casters who need a front line', 'Champion or guardian', 'Sudden attack keeps foes busy; the guardian\'s sudden block protects the wizard.'],
        ['Everything covered', 'Marshal or champion', 'Make the strong party stronger, or add a second front-liner.'],
    ], [0.3, 0.2, 0.5], small=False)

