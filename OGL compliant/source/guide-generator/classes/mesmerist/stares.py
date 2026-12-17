"""Mesmerist tome: hypnotic stare in depth, every bold stare (data group mesmerist-stares) and the stare feats.

Bold stare texts are from text/class-options.json; feat texts from text/feats.json. Counts are printed from the data."""


def stares(g, ref, ask):
    n = len(ref.options('mesmerist-stares'))
    c = g.chapter('Hypnotic Stare and Bold Stares', f'How the stare works, all {n} bold stares rated, and the stare feats', key='stares')
    c.bottom('Take [[Disorientation]] at 3rd: your stare target takes the stare penalty on attack rolls, which protects the whole party every round. '
             'Then [[Sapped Magic]] (enemy casters\' DCs and spell resistance) and [[Psychic Inception]] (the stare and your mind-affecting spells reach '
             'undead, constructs and vermin). [[Timidity]] and [[Sluggishness]] round out a combat mesmerist.')
    c.table(['Rule', 'What it means at the table'], [
        ['Action and range', 'A swift action, one creature within 30 ft. ([[Extended Stare]] and a [[Mask of the Mesmerist]] add range). No attack roll and no save.'],
        ['Penalty', '–2 on Will saves, –3 from 8th. Bold stares that say "the stare penalty also applies" use the same number. [[Piercing Gaze]] adds 2 at 20th.'],
        ['How long', 'Until you stare at someone else, the target dies or moves more than 30 ft. away, or you fall unconscious or die. You can maintain it on only one foe.'],
        ['Not a gaze', 'It can\'t be avoided like a gaze attack; it works while you are blinded with a DC 20 concentration check ([[Mental Stare]] removes the check).'],
        ['Stacking', 'Stares from several mesmerists don\'t stack with each other or with a witch\'s evil eye. It is a mind-affecting effect, so mindless and immune creatures ignore it without [[Psychic Inception]].'],
        ['Painful stare', 'Once a round when an attack that deals damage hits the target: +1/2 your level, plus 1d6 per 3 levels on your own hit. Precision damage. Stare feats ride on it; normally one stare feat per painful stare ([[Compounded Pain]] allows two).'],
    ], [0.18, 0.82], small=False)
    c.p(f'Bold stares come at 3rd, 7th, 11th, 15th and 19th; each choice is permanent and all of them apply to the same stare target. The Vexing '
        f'Daredevil, Toxitician and Aromaphile trade them away; the Vizier gets Susceptibility at 3rd; the Cult Master loses the 7th-level one. '
        f'[[Manifold Stare]] can be taken in place of a bold stare.', 'small')
    c.rated('stare', f'''
5 | Disorientation | The stare penalty also applies on attack rolls. Every round, the most dangerous foe hits less often. The best first bold stare. | lvl=3
5 | Sapped Magic | The penalty also applies to the DCs of the target's spells and spell-like abilities and to its spell resistance. Against casters and outsiders, every save the party makes improves and every spell you cast gets past SR more often. | lvl=3
5 | Psychic Inception | The stare and its penalty work on mindless creatures and those immune to mind-affecting effects. Your mind-affecting spells partly work on them while they are stared (+2 on the save, and a 50% chance each round to ignore the effect). Fixes the class's biggest hole. Needed for [[Greater Mesmerizing Feint]]. | lvl=3
4 | Timidity | The penalty also applies to damage rolls. Pairs with Disorientation on a big melee foe. | lvl=3
4 | Sluggishness | Speeds –5 ft. and the penalty on Reflex saves. Helps a party blaster and slows a charging brute. | lvl=3
3 | Unaided | The target can't grant or receive flanking bonuses. Protects allies from a pack of flankers and denies a foe's rogue. | lvl=3
3 | Nightmare | The target rolls twice on Will saves against fear and takes the lower. Strong in a fear-based party (Intimidate, [[Fear]], [[Castigate]]). | lvl=3
3 | Oscillation | Enemies more than 30 ft. away from the target (except you) have concealment (20% miss chance) against it. Shields your archers and casters. | lvl=3
3 | Allure | The penalty also applies on initiative and Perception checks. Initiative only matters if you can stare before the fight; Perception helps a stealthy party. | lvl=3
3 | Infiltration | The penalty also applies to Perception checks and to CMD. A grappling or tripping ally gains a few points. | lvl=3
3 | Devilbane Impediment | The target must make a concentration check (DC 15 + spell level) to use spell-like abilities; failure wastes the use. Strong against outsiders and other SLA users. | lvl=3; ask={ask["devilbane"]}
3 | Devilbane Withering | Against outsiders only: the penalty applies to attack and damage rolls. Disorientation and Timidity in one, if you fight outsiders. | lvl=3; ask={ask["devilbane"]}
3 | Susceptibility | The penalty also applies to the target's Sense Motive against your Bluff and to the DCs of Diplomacy and Intimidate against it. For a face; the Vizier gets it free. | lvl=3
2 | Distracted | The penalty also applies to concentration checks. Sapped Magic does more against casters. | lvl=3
2 | Devilbane Mundanity | The penalty also applies to spell resistance. Doesn't stack with Sapped Magic, which also lowers DCs. | lvl=3; ask={ask["devilbane"]}
2 | Devilbane Dampening | The penalty reduces one energy resistance you name when you start the stare. For a party blaster. | lvl=3; ask={ask["devilbane"]}
2 | Devilbane Dismissal | Halves the duration of summoning spells the target casts or that affect it. | lvl=3; ask={ask["devilbane"]}
2 | Sensed | The penalty also applies on Stealth checks. Only against a stalker. | lvl=3
2 | Sabotage | The penalty also applies to the target's Diplomacy and Intimidate checks. Social and narrow. | lvl=3
2 | Lethality | The penalty also applies to Fortitude saves against poison and disease. For a poisoner (Toxitician aside, which has no stare). | lvl=3
2 | Restriction | Dim light or darker is difficult terrain for the target. Needs a dark battlefield. | lvl=3
2 | Disquiet | The target is shaken while in total darkness. Needs darkness and darkvision on your side. | lvl=3
1 | Devilbane Binding | The penalty applies to Charisma checks to escape planar binding and to SR against it. Only for a binder. | lvl=3; ask={ask["devilbane"]}
1 | Nightblindness | Darkvision range –10 ft. Almost never matters. | lvl=3
''', sort=True)
    c.h('Bold stare picks by build')
    c.table(['Build', '3rd', '7th', '11th', '15th and 19th'], [
        ['Enchanter', 'Disorientation', 'Sapped Magic', 'Psychic Inception', 'Timidity, Sluggishness'],
        ['Trick support', 'Disorientation', 'Timidity', 'Sapped Magic', 'Psychic Inception, Oscillation'],
        ['Fear and Intimidate', 'Nightmare', 'Disorientation', 'Sapped Magic', 'Psychic Inception, Timidity'],
        ['Stare fighter', 'Disorientation', 'Timidity', 'Sapped Magic', 'Psychic Inception, Unaided'],
        ['Against outsiders', 'Sapped Magic', 'Devilbane Impediment', 'Disorientation', 'Devilbane Withering, Psychic Inception'],
        ['Face and spy', 'Susceptibility', 'Disorientation', 'Allure (for Oblivating Stare)', 'Sapped Magic, Psychic Inception'],
    ], [0.2, 0.16, 0.18, 0.18, 0.28], small=True)
    c.h('Stare feats and stare tools')
    c.p('Feats that work through hypnotic stare or painful stare. Painful stare normally carries one stare feat at a time (you choose when you '
        'trigger it); [[Compounded Pain]] lets it carry two. Lvl is the mesmerist level the feat needs. They are rated here, not again in [[ch:feats]].', 'small')
    c.rated('feat', '''
4 | Manifold Stare | Trigger painful stare one more time each round. Take it at 3rd, again at 9th and 15th, and each time in place of a bold stare if you like. More triggers mean more painful stare damage and more stare-feat riders. | lvl=3
4 | Intimidating Glance | Demoralize your stare target as a swift action. Shaken stacks with your stare for –4 or –5 on Will saves. Competes with the swift-action stare itself, so use it once the stare is up. | lvl=1
4 | Blinding Stare | Painful stare: Will save or blinded 1 round. Blind foes lose Dex to AC and miss half the time. | lvl=7
4 | Confusing Stare | Painful stare: Will save or confused 1 round; it rolls twice for its behaviour and you choose. | lvl=7
4 | Perturbing Stare | Painful stare: Will save or the target loses its Dex bonus to AC for 1 round. Turns on the party rogue's sneak attack. | lvl=5
3 | Intense Pain | +1d6 on your own painful stare damage (2d6 at 12th, 3d6 at 18th), or +1 per 4 levels when an ally triggers it. | lvl=7
3 | Bleeding Stare | Painful stare adds bleed equal to 1/3 your level. Doesn't stack with itself. | lvl=5
3 | Excoriating Stare | Painful stare: Will save or sickened 1 round. | lvl=11
3 | Demoralizing Stare | Painful stare: Will save or shaken 1 round. Can't make it frightened. | lvl=9
3 | Compounded Pain | Apply two stare feats to each painful stare. | lvl=13
2 | Fatiguing Stare | Painful stare: Fortitude save or fatigued 1 round. | lvl=7
2 | Overpowering Stare | Painful stare: Will save or confused 1 round, then immune for 24 hours either way. Confusing Stare is better. | lvl=11
2 | Venomous Stare | Painful stare poisons the target (1d3 Dex a round for 6 rounds, 2 saves cure), once per foe per day. | lvl=11
2 | Penetrating Stare | Painful stare ignores 5 points of typed damage reduction. | lvl=7
2 | Disconcerting Stare | Painful stare: Will save or –6 on Disable Device and Perception and –2 Reflex for a minute. | lvl=5
2 | Extended Stare | Stare range +10 ft. Stackable. | lvl=1
2 | Mental Stare | Stare without sight and with no concentration check while blinded. Pairs with [[Darkness]]-style tactics and blindness. | lvl=1
2 | Oblivating Stare | Allies can use Stealth against your stare target without cover; a failed Perception by 5 makes it forget them. Needs [[Allure]]. | lvl=5
2 | Gaze Reflection | Roll twice when you avert your eyes from a gaze, and spend tricks to become immune to a gaze or reflect it. Spellcraft 10 ranks. | lvl=10
1 | Entwining Stare | –4 CMD against grab when you add painful stare damage to an attack with grab. Only with natural attacks that grab. | lvl=7
''', title='Stare feats', sort=True)
