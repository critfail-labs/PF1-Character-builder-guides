"""Shifter tome: shifter claws, the 30 aspects (minor and major forms), and wild shape.

Aspect rows were checked against the shifter-aspects entries in builder-ref (dump in /tmp/shf/aspects.txt): every minor-form bonus grows
at 8th and 15th unless the row says otherwise. Missing major-form statistics are from the official FAQ in the shifter class text. Size
changes are from beast shape II (Large: +4 Str, –2 Dex, +4 natural armor; Tiny: +4 Dex, –2 Str, +1 natural armor).
"""


def claws(g, ask):
    c = g.chapter('Shifter Claws', 'Your weapon at every level, and the alternate natural attacks', key='shifter-claws')
    c.bottom('Two primary claws with your full BAB and full Strength from 1st, growing to 1d10 and a x3 critical. They pass the common DRs '
             'from 3rd, so you rarely need a magic weapon: buy an [[Amulet of Mighty Fists]] for the enhancement bonus instead. Never fight with '
             'a weapon in one hand and a claw in the other: the claw becomes secondary.')
    c.p(f'Claws work only in your natural form (a weretouched\'s hybrid form counts as natural). In a major form, the form\'s natural attacks '
        f'gain your claws\' DR-piercing; a form\'s claws use the better of your claw damage and its own, and a form with no claws can give two of '
        f'its weaker attacks your claw damage. How your table reads these lines is Ask Your GM #{ask["natural"]}.', 'small')
    c.table(['Level', 'Claw damage (Medium / Small)', 'What else changes'], [
        ['1st', '1d4 / 1d3', 'Two primary claws, extended as a swift action at will. With a weapon in the other hand, the claw is secondary.'],
        ['3rd', '1d4 / 1d3', 'Ignore DR/cold iron, DR/magic and DR/silver.'],
        ['6th', '1d4 / 1d3', 'Shifter\'s fury: full attack with one claw as a manufactured weapon (+1 attack at –5; –10 at 11th, –15 at 16th).'],
        ['7th', '1d6 / 1d4', ''],
        ['11th', '1d8 / 1d6', ''],
        ['13th', '1d10 / 1d8', ''],
        ['17th', '1d10 / 1d8', 'Critical multiplier x3.'],
        ['19th', '1d10 / 1d8', 'Ignore DR/adamantine and DR/—.'],
    ], [0.1, 0.25, 0.65], small=False)
    c.callout('tip', 'Two claws or shifter\'s fury?',
              'Two claws give two attacks at full BAB. From 6th, shifter\'s fury gives one claw your iterative attacks instead: two attacks at '
              '+6/+1, three at 11th, four at 16th, while the other claw drops to a secondary attack (–5, half Strength, no claw benefits). '
              'Count both: at 6th two primary claws usually win; from 11th, fury with one claw plus the secondary claw gives four attacks.')
    c.h('Alternate natural attacks')
    c.p('Wilderness Origins lets each claw become another natural attack of one of your aspects (up to two different ones). Only the damage type '
        'changes; damage and everything else stay as shifter claws. Use it to change damage type against DR or for flavor: a bite (B, P and S) '
        'is the most useful.', 'small')
    c.table(['Aspect', 'Alternate attacks'], [
        ['Bear, frog, mantis, monkey, mouse, spider, tiger, wolf, wolverine, lion, snapping turtle', 'Bite (B, P, S).'],
        ['Bat, dragonfly', 'Bite (B, P, S), wing (B).'],
        ['Bull', 'Gore (P), hoof (B), slam (B).'],
        ['Boar, stag', 'Gore (P), hoof (B).'],
        ['Crocodile, electric eel, lizard, snake, peafowl', 'Bite (B, P, S), tail slap (B).'],
        ['Deinonychus, falcon, owl', 'Bite (B, P, S), talon (S).'],
        ['Dolphin', 'Bite (B, P, S), slam (B).'],
        ['Elephant', 'Gore (P), slam (B).'],
        ['Horse', 'Hoof (B).'],
        ['Giant wasp', 'Sting (P).'],
        ['Octopus', 'Bite (B, P, S), tentacle (B).'],
        ['Scorpion', 'Pincers (B), sting (P).'],
        ['Dragonblood, feyform and swarm shifters', 'Dragon: bite, tail slap, wing. Fey: bite, sting. Swarm: bite, pincers, sting.'],
    ], [0.45, 0.55], small=False)


def aspects(g, ask):
    c = g.chapter('Aspects', 'All 30 aspects: the minor form for minutes, the major form for wild shape', key='aspects')
    c.bottom('Take a fighting aspect at 1st: [[Tiger]] (Dex in minor form, a pouncing dire tiger in wild shape) or [[Bull]] (Str). At 5th add '
             'the other one, or [[Deinonychus]] for pounce and initiative. At 10th and 15th add utility: [[Mouse]] for evasion, [[Snapping '
             'Turtle]] for Wisdom (more AC), [[Giant Wasp]] for Will, [[Owl]] or [[Bat]] for flight. From 9th you wear two minor forms at once.')
    c.p(f'Numbers are at 1st / 8th / 15th level. The minor form lasts 3 + your level minutes a day; the major form is wild shape ([[ch:wild-shape]]) '
        f'and adds the size changes of beast shape II (vermin shape II for dragonfly, giant wasp, mantis, scorpion and spider). Aspects from '
        f'Heroes of MathFinder World and Wilderness Origins are Ask Your GM #{ask["forms"]}. Your aspects never change once chosen.', 'small')
    c.rated('aspect', '''
5 | Tiger | Minor: +2 / +4 / +6 Dex. Major: dire tiger, 40 ft., bite 2d6 and two claws 2d4, grab on all three, pounce; +4 Stealth at 8th; rake at 15th. The best major form: every charge is a full attack with grab. | lvl=1
5 | Bull | Minor: +2 / +4 / +6 Str. Major: Large bull, 40 ft., gore 1d8 with powerful charge (+1d8); trample at 8th; gore 2d8 and Awesome Blow at 15th. The minor form is the best Strength boost in the class. | lvl=1
5 | Deinonychus | Minor: +2 / +4 / +6 initiative. Major: 60 ft., bite 1d8, two talons 1d8 (they take your claw damage), pounce; two foreclaws (1d4) and +4 Acrobatics at 8th; +1 dodge AC and Spring Attack at 15th. | lvl=1
4 | Bear | Minor: +2 / +4 / +6 Con. Major: dire bear, 40 ft., bite 1d8, two claws 1d6 with grab; Improved Natural Attack (claws) at 8th; x3 claws and Awesome Blow at 15th. The grappler\'s form. | lvl=1
4 | Snake | Minor: +2 / +4 / +6 on attacks of opportunity and dodge AC against them. Major: emperor cobra, bite 2d6, Combat Reflexes, climb and swim 30 ft.; +4 Acrobatics and Stealth at 8th; poison on bite attacks of opportunity at 15th. | lvl=1
4 | Mantis | Minor: Lunge as a bonus feat; +5 ft. reach at 12th. Major (vermin): giant mantis, two claws 1d6 with grab, +2 initiative; always act in the surprise round at 8th; roll initiative three times at 15th. | lvl=1
4 | Mouse | Minor: evasion; improved evasion at 12th. Major: Tiny mouse, climb and swim 20 ft. (40 at 8th), Dex for Climb and Swim; no attacks of opportunity for moving at 15th. A scout and an escape. | lvl=1
4 | Snapping Turtle | Minor: +2 / +4 / +6 Wis, so more defensive instinct AC and more wild shape hours. Major: Large turtle, swim 20 ft., bite 1d8 + 1-1/2 Str; Wis to CMD against maneuvers at 8th; DR 5/silver at 15th. | lvl=1
4 | Giant Wasp | Minor: +4 / +6 / +8 on Will saves against mind-affecting effects: a fix for your bad Will. Major (vermin): fly 40 ft. (clumsy); poison sting at 8th; command swarms at 15th. | lvl=1
4 | Wolverine | Minor: +1 hit point per Hit Die and Con counts 4 higher against death; Diehard at 8th; 8 higher at 15th. Major: dire wolverine, bite 1d6 and two claws 1d8, rage after you take damage; two rage powers at 8th; no fatigue at 15th. | lvl=1
4 | Owl | Minor: +4 / +6 / +8 Stealth. Major: Medium owl, fly 60 ft. (average), two talons 1d6, darkvision 60 ft.; Flyby Attack and darkvision 120 ft. at 8th; Large with Snatch at 15th. The best flyer for a fight. | lvl=1
3 | Wolf | Minor: scent 10 / 20 / 30 ft. Major: dire wolf, 50 ft., bite 1d8 with a free trip attempt; scent 40 ft. and +4 Survival at 8th; Improved Natural Attack (bite) at 15th. | lvl=1
3 | Electric Eel | Minor: every attack adds 1 / 1d3 / 1d6 electricity. With four or more attacks a round it adds up. Major: swim 30 ft., bite 1d6, electric tail touch 1d6; stunning crits at 15th. | lvl=1
3 | Falcon | Minor: +4 / +6 / +8 Perception. Major: Small falcon, fly 60 ft. (good), bite and two claws; darkvision 120 ft. at 8th; blindsense 60 ft. and fly 90 ft. (perfect) at 15th. A scout. | lvl=1
3 | Bat | Minor: darkvision 60 ft. (90 at 8th), blindsense 15 ft. at 15th. Major: dire bat, fly 40 ft. (clumsy), blindsense, bite 1d8; fly 60 (good) and Flyby Attack at 8th; fly 80 and Hover at 15th. | lvl=1
3 | Dragonfly | Minor: +10 / +20 / +30 ft. speed on a charge. Major (vermin): fly 60 ft. (average), bite 2d6 with grab; Flyby Attack and good flight at 8th; perfect flight at 15th. | lvl=1
3 | Lizard | Minor: +4 / +6 / +8 Acrobatics. Major: 40 ft., bite 1d8 with grab, tail 1d6 with trip; 60 ft. and climb 30 ft. at 8th; Improved Natural Attack and a 10-ft. tail at 15th. | lvl=1
3 | Monkey | Minor: +4 / +6 / +8 Climb. Major: Large ape, climb 30 ft., bite and two claws 1d6, and you keep your hands for weapons and items; a third hand (tail) at 8th; rend at 15th. | lvl=1
3 | Crocodile | Minor: +2 / +4 / +6 on Swim and grapple checks. Major: swim 30 ft., bite 1d8 with grab, tail 1d12; a sprint at 8th; Improved Natural Attack (bite) and knock grappled foes prone at 15th. | lvl=1
3 | Boar | Minor: Diehard as a bonus feat; at 8th, add your Hit Dice to Con for when you die. Major: dire boar, gore 1d8, 40 ft.; Improved Natural Attack and powerful charge at 8th; +1 hp per HD and Awesome Blow at 15th. | lvl=1
3 | Scorpion | Minor: +2 / +4 / +6 Stealth and grapple. Major (vermin): two claws 1d6 with grab, sting 1d6, tremorsense; poison on sting attacks of opportunity and grapples at 15th. | lvl=1
3 | Elephant | Minor: +4 / +6 / +8 on bull rush and overrun. Major: Large, gore 1d6 and slam 1d8, +2 Str and natural armor, carries a Medium ally; trample at 8th; Improved Bull Rush and +4 at 15th. | lvl=1
3 | Lion | Minor: +4 / +6 / +8 Intimidate. Major: dire lion, a roar to demoralize (morale bonus to allies); a teamwork feat you can grant to allies at 8th; flank for any ally and Swap Places at 15th. | lvl=1
3 | Spider | Minor: +2 / +4 / +6 Climb, Stealth and against webs. Major (vermin): giant spider, climb 30 ft., web, bite 1d6, tremorsense. | lvl=1
3 | Stag | Minor: +5 / +10 / +20 ft. speed. Major: Large stag, 50 ft., gore 1d6, two hooves 1d4; Awesome Blow and Improved Natural Attack (gore) at 15th. | lvl=1
2 | Horse | Minor: Endurance and +5 ft. speed; Run at 8th; +15 ft. at 15th. Major: horse, 50 ft., move before and after an attack; trample at 8th; Improved Overrun at 15th. | lvl=1
2 | Frog | Minor: +4 / +6 / +8 on jumping and Swim. Major: Large frog, bite 1d6 with grab; a 15-ft. tongue that grabs at 8th. | lvl=1
2 | Octopus | Minor: +4 / +6 / +8 Escape Artist. Major: aquatic, swim 30 ft., tentacles with grab, Multiattack; jet at 8th; ink cloud at 15th. Sea campaigns. | lvl=1
2 | Dolphin | Minor: +4 / +6 / +8 on Knowledge checks to identify creatures. Major: Large dolphin, swim 60 ft., blindsense. Sea campaigns. | lvl=1
2 | Peafowl | Minor: +2 / +4 / +6 Cha. Major: Small peafowl, a dance that stuns a 15-ft. cone once a day per creature. For a Charisma shifter. | lvl=1
''', sort=True)


def wild_shape(g, ask):
    c = g.chapter('Wild Shape', 'Major forms, what you keep, and which form for which job', key='wild-shape')
    c.bottom('Pick one major form with pounce or grab ([[Tiger]], [[Deinonychus]], [[Bear]]) and use it for most fights; it lasts hours, so '
             'shift before the door opens or mid-charge with [[Shifter\'s Rush]]. Buy armor with the [[Wild]] property so its bonus survives '
             'the change.')
    c.p(f'Wild shape works as beast shape II, except you get the form\'s listed abilities instead of beast shape\'s, plus its size changes. You '
        f'can\'t speak, and your gear melds into the form. Which melded items keep working follows the Core Rulebook polymorph rules, which '
        f'the reference files don\'t reprint; armor keeps its bonus only with the [[Wild]] property. Missing form statistics and melded items '
        f'are Ask Your GM #{ask["forms"]}.', 'small')
    c.table(['Form size', 'Size changes (beast shape II)', 'Forms'], [
        ['Large', '+4 Str, –2 Dex, +4 natural armor', 'Bull, monkey, frog, stag, elephant, dolphin, snapping turtle; owl at 15th'],
        ['Medium', 'As beast shape I: +2 Str, +2 natural armor', 'Owl (before 15th)'],
        ['Small', 'As beast shape I: +2 Dex, +1 natural armor', 'Falcon, peafowl'],
        ['Tiny', '+4 Dex, –2 Str, +1 natural armor', 'Mouse'],
        ['Vermin', 'Vermin shape II sizes', 'Dragonfly, giant wasp, mantis, scorpion, spider'],
    ], [0.12, 0.43, 0.45], small=False)
    c.p('Forms that name a creature without a size (dire tiger, dire bear, dire wolf, deinonychus, dire bat, crocodile, lizard and others) take '
        'that creature\'s size from its bestiary entry, which the reference files don\'t reprint: check it, because Large means +4 Str.', 'small')
    c.table(['Job', 'Best forms', 'Why'], [
        ['Charging striker', 'Tiger, deinonychus', 'Pounce: a full attack at the end of every charge. Tiger adds grab; deinonychus moves 60 ft.'],
        ['Grappler', 'Bear, tiger, crocodile', 'Grab on a hit, then grapple as a free action; Powerful Shape counts you one size larger.'],
        ['Tripper', 'Wolf, lizard', 'A free trip on every bite (wolf) or tail hit (lizard).'],
        ['Charger and overrun', 'Bull, elephant, boar', 'Powerful charge and trample.'],
        ['Flyer', 'Owl, bat, dragonfly, falcon', 'Owl fights best; falcon scouts best; Flyby Attack from 8th.'],
        ['Guard', 'Snake', 'Combat Reflexes in the form and a 2d6 bite for attacks of opportunity.'],
        ['Scout and escape', 'Mouse, falcon, spider', 'Tiny or flying; mouse squeezes anywhere.'],
    ], [0.2, 0.25, 0.55], small=False)
    c.callout('tip', 'Chimeric aspect and Chimeric Adept',
              'Chimeric aspect (9th) stacks two minor forms in your natural form, but a major form normally ends them. The [[Chimeric Adept]] '
              'feat keeps one minor form while in a major form: a dire tiger with the bull\'s +4 Strength. [[Chimeric Master]] (14th) adds a '
              'second major form\'s abilities (not its attacks or movement).')
