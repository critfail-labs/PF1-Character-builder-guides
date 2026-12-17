"""Monk tome: Unchained ki powers, style strikes, monk vows and the qinggong ki powers.

Every row was written from the option text in builder-ref (data/class-options.json groups monk-unchained-ki-powers,
monk-unchained-style-strikes and monk-vows; text/class-options.json). Lvl is the minimum monk level the power's own text gives.
The qinggong list is read from the Qinggong Monk archetype text (Ultimate Magic pg. 51, with Martial Arts Handbook additions).
"""


def ki_powers(g, ask):
    n = g.meta['counts']['ki']
    c = g.chapter('Ki Powers (Unchained)', f'All {n} Unchained ki powers, rated, with the level each one needs', key='ki-powers')
    c.bottom('At 4th take [[Sudden Speed]] (or [[Qinggong Power]] for a spell-like ability), at 6th [[Ki Guardian]] or [[Elemental Fury]], '
             'at 8th [[Abundant Step]], then [[Furious Defense]], [[Ki Hurricane]] at 10th, [[Diamond Soul]] or [[One Touch]] at 12th, and '
             '[[Quivering Palm]] at 16th. Skip the travel powers unless your campaign needs them.')
    c.p('Unchained monks gain a ki power at 4th and every even level after (nine in all). A ki power can\'t be changed once chosen, and most can be '
        'taken only once ([[Qinggong Power]] is the exception). Lvl is the minimum monk level in the power\'s own text. A Core monk gets none of '
        'these, except through the Ki Sage capstone (see [[ch:class-features]]). The save DC for a ki power is 10 + 1/2 monk level + Wis.', 'small')
    c.rated('kipower', '''
5 | Sudden Speed | +30 ft. base land speed for a minute for 1 ki, a swift action. Reach the foe and still flurry. The best 4th-level pick. |
5 | Abundant Step | Dimension door on yourself as a move action for 2 ki. Escape grapples and pits, or close the gap. The gate to Dimensional Agility. | lvl=8
5 | Quivering Palm | A standard-action strike for 4 ki: if it hits and deals damage, you can later will the foe to die (Fortitude negates). Creatures immune to critical hits are immune. | lvl=16
5 | Qinggong Power | One qinggong monk ki power by your monk level: [[Barkskin]], [[True Strike]], [[Scorching Ray]], [[Gaseous Form]] and dozens more. Can be taken again for another. See [[ch:vows-and-qinggong]]. | ask={ask_q}
4 | Ki Hurricane | A full-round action: move up to twice your speed and spend 1 ki per flurry attack along the way. A mobile full attack. Needs Sudden Speed. | lvl=10
4 | Diamond Soul | Spell resistance of monk level + 10 for a round per level, for 2 ki as a swift action. You choose when, so friendly spells still land. | lvl=12
4 | Furious Defense | An immediate action for 1 ki: +4 dodge AC until the end of your next turn. Use it after you see the boss roll. | lvl=7
4 | Ki Guardian | Roll saves for adjacent allies against a shared spell, 1 ki each. Strong with the Unchained monk\'s good Fortitude and Reflex. | lvl=6
4 | One Touch | A standard-action unarmed strike against touch AC, with +1/2 level damage (double for 1 ki). Keeps working when you can\'t full attack. | lvl=12
4 | Elemental Fury | +1d6 energy on every unarmed hit for 1/2 level rounds, for 1 ki (Ask Your GM #{ask_fury} on natural attacks). Adds up over a flurry. | lvl=6
4 | Wind Jump | Fly at your land speed for a minute for 1 ki, but end each round on solid ground. Needs High Jump. | lvl=8
4 | Freedom of Movement | Freedom of movement for 1 round for 1 ki, a swift action. Breaks grapples and paralysis on your turn. | lvl=8
4 | Insightful Wisdom | An immediate action for 2 ki: an ally within 30 ft. rerolls an attack or save. Saves the party from a failed save. | lvl=8
4 | Action Before Thought | 2 ki as part of rolling initiative: roll twice and take the higher. | lvl=6
4 | Diamond Resilience | DR 2/– for a minute for 1 ki (4/– at 16th, 6/– at 19th). The text says 12th level is needed. | lvl=12
3 | Wholeness of Body | Heal 1d8 + monk level for 2 ki, a standard action. Out-of-combat healing for yourself. |
3 | High Jump | Monk level on jump checks and always a running start; +20 for 1 ki. Needed for Wind Jump. |
3 | Empty Body | Etherealness on yourself for a minute for 3 ki, a move action. A late escape and scouting tool. The text gives no minimum level. |
3 | Diamond Mind | Suppress a fear effect for 1 ki as a swift action (2 ki even while frightened or panicked). | lvl=6
3 | Diamond Body | Neutralize one poison in yourself for 1 ki. | lvl=8
3 | Ki Blocker | 1 ki before an unarmed strike: the foe\'s ki costs 1 more for an hour (or arcane pool, grit, panache for 2 ki). Situational. | lvl=10
3 | Building-Up Koan | 2 ki: a Will save (DC 15 + 1/2 level) for Wis to AC, attacks, saves and skills this round, or you are confused. Risky. | lvl=8
3 | Breaking-Down Koan | 1 ki as a swift action: a foe within 30 ft. is confused for a round (Will negates). Language-dependent. | lvl=8
3 | Formless Mastery | Only if you have no style feat: 1 ki for +4 AC, +4 attack and +monk level damage against a foe in a style stance. Rare targets. | lvl=7
3 | Ki Volley | When a targeted spell fails against your diamond soul, send it back as spell turning for 2 ki. Needs Diamond Soul. | lvl=16
3 | Elemental Burst | A 20d6 energy cone for 4 ki (Reflex half). Needs Elemental Fury. | lvl=18
3 | Bare-Hand Block | An immediate-action unarmed sunder against a manufactured weapon that attacks you; a broken weapon deals no damage. Needs Ki Sunder. | lvl=8
3 | Master-Thought Koan | Breaking-down koan on Wis-mod targets, or building-up koan on an ally, for 2 more ki. Needs a koan. | lvl=12
3 | Light Steps | With Feather Balance active, ignore difficult terrain and cross surfaces that can\'t hold you. Needs Feather Balance. | lvl=8
2 | Ki Visions | A divination in your dreams for 2 ki from the next day. | lvl=10
2 | Ki Mount | Your mount shares your AC bonus, evasion and more, and gains temporary hit points. For a mounted monk only. | lvl=6
2 | Water Sprint | Water walk for a minute per level for 1 ki. | lvl=6
2 | Floating Breath | Hover in place until the end of your next turn for 1 ki (as air walk, but no movement). | lvl=8
2 | Racing Current | Slipstream for a minute for 2 ki, a move action. Moves allies on water. | lvl=6
2 | Zephyr Blow | Gust of wind for 1 ki, a standard action. Clears fog and knocks small fliers down. |
2 | Ki Sunder | +monk level damage on a sunder for 1 ki. For a sunder build. |
2 | Ki Metabolism | Eat a quarter as much, sleep 2 hours, hold your breath for hours, and fake death. Utility. |
2 | Feather Balance | Treat Acrobatics checks to balance as a natural 20 for a minute, for 1 ki. A step to Light Steps. |
2 | Cobra Breath | Spit a poison you neutralized with diamond body at a foe. Needs Diamond Body. | lvl=12
2 | Ki Meditation | Combat Meditation for 2 ki (full round) or 4 ki (move action). Needs the Combat Meditation feat. |
2 | Branch Runner | Half your fast movement bonus added to a racial climb speed. Needs Sudden Speed and a climb speed. |
1 | Slow Fall | No damage from a fall along a wall for 1 ki. A feather fall item does the same. |
1 | Ki Range | +20 ft. range increment on a thrown monk weapon for 1 ki. |
1 | Improvised Weapon Proficiency | No penalty with improvised weapons; fight with a broken weapon for 1 ki. Catch Off-Guard does most of this. |
'''.replace('{ask_q}', str(ask['qinggong'])).replace('{ask_fury}', str(ask['fury'])), sort=True)
    c.h('A ki power plan')
    c.table(['Level', 'Striker (default)', 'Defender', 'Skirmisher'], [
        ['4th', 'Sudden Speed', 'Qinggong Power (barkskin)', 'Sudden Speed'],
        ['6th', 'Elemental Fury', 'Ki Guardian', 'High Jump'],
        ['8th', 'Abundant Step', 'Insightful Wisdom', 'Wind Jump'],
        ['10th', 'Ki Hurricane', 'Furious Defense', 'Abundant Step'],
        ['12th', 'One Touch', 'Diamond Soul', 'Ki Hurricane'],
        ['14th', 'Furious Defense', 'Diamond Resilience', 'Freedom of Movement'],
        ['16th', 'Quivering Palm', 'Quivering Palm', 'Quivering Palm'],
        ['18th', 'Elemental Burst', 'Ki Volley', 'Diamond Soul'],
        ['20th', 'Diamond Soul', 'Action Before Thought', 'Furious Defense'],
    ], [0.12, 0.3, 0.29, 0.29], small=True, title='Suggested ki powers')


def style_strikes(g, ask):
    n = g.meta['counts']['strike']
    c = g.chapter('Style Strikes (Unchained)', f'All {n} style strikes, rated: one free rider on a flurry attack each round', key='style-strikes')
    c.bottom('Take [[Flying Kick]] first (move and still flurry), then [[Leg Sweep]] or [[Shattering Punch]] (ignore DR and hardness), and '
             '[[Spin Kick]] or [[Defensive Spin]] later. From 15th you use two a round.')
    c.p('An Unchained monk learns a style strike at 5th, 9th, 13th and 17th. In each flurry you name one unarmed strike as a style strike before the '
        'attack roll (two from 15th, which can differ). Each strike says whether it must be a kick, a fist or a head-butt. The free maneuvers use '
        'the BAB of the attack that hit. Style strikes have nothing to do with style feats.', 'small')
    c.rated('strike', '''
5 | Flying Kick | Move up to your fast movement bonus before the kick, as part of the flurry (it provokes). A full attack after moving 10 to 60 ft. |
5 | Shattering Punch | The hit ignores all DR and hardness. The answer to DR/– and adamantine. Fist only. |
4 | Leg Sweep | A free trip with no attack of opportunity after a kick hits. Prone foes are easy targets for the rest of the flurry. |
4 | Spin Kick | The kick targets flat-footed AC (no Dex or dodge bonus). Foes with uncanny dodge are immune. |
4 | Defensive Spin | +4 dodge AC against that foe until your next turn. Fist only. Pairs well with Crane Style. |
3 | Elbow Smash | An extra attack at –5 that deals nonlethal damage. More hits for Jabbing Style. Fist only. |
3 | Hammerblow | Roll unarmed damage twice (not doubled on a critical). Needs both hands free. |
3 | Knockback Kick | A free maneuver that pushes the foe 10 ft. or more (up to your fast movement bonus). Push it off a ledge or out of reach of the wizard. |
3 | Foot Stomp | The foe must stay adjacent to you until your next turn. Pins a caster or archer in place. Kick only. |
3 | Rabbit Punch | Threat range and critical multiplier +1, and +2 to confirm. Good with Improved Critical. Fist only. |
3 | Head-Butt | A free maneuver to stagger a foe of your size or one smaller for a round (–8 against another creature type). |
3 | Dirty Strikes | A free dirty trick at –5 with no attack of opportunity: blind or entangle the foe. |
3 | Break | Escape a grapple with a free check, adding the strike\'s damage. |
2 | Overbearing Assault | A free reposition at –5. Moves the foe into a flank. |
2 | Throat Crush | The foe can\'t speak for a round, as the caster croak spellblight: no verbal spells. |
''', sort=True)


def vows_and_qinggong(g, ask):
    n = g.meta['counts']['vow']
    c = g.chapter('Vows and Qinggong Powers', f'The {n} monk vows, and the qinggong ki powers worth taking', key='vows-and-qinggong')
    c.bottom('A vow trades a roleplaying limit for extra ki. [[Poverty]] (1 ki per level) is the big one, if your table runs magic items lightly. '
             '[[Truth]] and [[Silence]] are cheap for the right character. For qinggong picks: [[Barkskin]] at 4th, [[Scorching Ray]] for range, '
             '[[Gaseous Form]] and [[Restoration]] as utility.')
    c.p(f'The vow rules in the reference files are only the vow texts; who may take a vow and what happens when one is broken are Ask Your GM '
        f'#{ask["vows"]}. Each vow adds ki every few monk levels.', 'small')
    c.rated('vow', '''
4 | Poverty | +1 ki per monk level, but no more than six simple possessions and one valuable one, and little money. Curative potions are allowed. Works only if your GM agrees how you keep up without gear. |
3 | Truth | +1 ki per 5 levels (at least +1). You can never lie, bluff or exaggerate. Easy for a monk who never uses Bluff. |
3 | Silence | +1 ki per 6 levels (at least +1). You can\'t speak, but you can sign and write. Hard on a party face. |
3 | Celibacy | +1 ki per 5 levels (at least +1). No peaceful touch, including allies\' touch spells such as cure wounds. |
2 | Cleanliness | +1 ki per 5 levels (at least +1). Wash daily, and never willingly touch the filthy, diseased, dead or undead. Hard for an unarmed monk. |
2 | Fasting | +1 ki per 6 levels (at least +1). Only rice and water: no potions, which hurts. |
1 | Chains | +1 ki per 3 levels (at least +1), but –1 attack and AC and –10 ft. speed. |
1 | Peace | +1 ki per 5 levels (at least +1), but you never strike first and must fight defensively for two rounds. |
''', sort=True)
    c.h('Qinggong powers')
    c.p(f'A qinggong monk (Core) swaps fixed abilities for these; an Unchained monk takes one with each [[Qinggong Power]] ki power (Ask Your GM '
        f'#{ask["qinggong"]}). Feat powers last a round; spell powers are spell-like abilities at your monk level, with Wis for concentration. '
        f'The list below picks the best; the archetype text has the full list.', 'small')
    c.table(['Monk level', 'Best picks (ki cost)', 'Why'], [
        ['4th', '[[Barkskin]] (1), [[True Strike]] (1), [[Scorching Ray]] (2), Ki Stand (0)', 'Natural armor for hours, a sure hit for Stunning Fist or quivering palm, a ranged attack.'],
        ['6th', '[[Gaseous Form]] (1), [[Cloak of Winds]] (2), Snatch Arrows (1), [[Remove Disease]] (2)', 'Escape, defence against archers.'],
        ['8th', '[[Restoration]] (2, self), [[Neutralize Poison]] (3), Spider Step (1), [[Dragon\'s Breath]] (2)', 'Fix ability drain and poison on yourself; a breath weapon.'],
        ['10th', '[[Shadow Step]] (1), Wind Stance (2), Lunge (1), [[Discordant Blast]] (2)', 'Teleport between shadows; ranged concealment.'],
        ['12th', '[[Shadow Walk]] (3), Elemental Fist (2), Punishing Kick (2)', 'Fast overland travel for the party.'],
        ['14th', 'Cloud Step (3), [[Ki Shout]] (3), Disarming Strike (2)', 'Walk on air; a stunning sonic blast.'],
        ['16th', 'Lightning Stance (3), Penetrating Strike (2), Improved Vital Strike (2)', '50% concealment when you move twice.'],
        ['18th-20th', 'Greater Spring Attack (3), Crippling Critical (3), [[Earthquake]] (4)', 'Late picks; take the monk abilities back if you traded them.'],
    ], [0.12, 0.45, 0.43], small=True)
