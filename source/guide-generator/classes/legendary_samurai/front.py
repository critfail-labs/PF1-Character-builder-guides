"""Legendary Samurai tome: how to use, at a glance, abilities/races/traits, class features and the spirit economy.

Facts are from the class text (data/third-party/legendary-samurai.json); race and trait facts are from builder-ref.
"""
from guidegen import chapters
from . import numbers


def how_to_use(g):
    chapters.how_to_use(
        g,
        'The Legendary Samurai is a THIRD-PARTY class from Legendary Games: a full-BAB d10 warrior who wins with one perfect cut. Its iaijutsu '
        'strike draws a sheathed blade and hits as if with two hands, and each strike carries a technique that frightens, trips, stuns or '
        'drains the foe, or sends the cut across the room. It runs on spirit, a pool that starts empty and fills as you fight. It is not the '
        'Official samurai, which has its own tome. This one covers every class feature, all the techniques, kiai arts, archetypes and alternate '
        'features, feats with plans to 20th, and thirteen Build Paths.',
        'is the earliest level at which a single-classed legendary samurai can take or use the option. Feats come at odd levels; the class '
        'itself adds [[Quick Draw]] at 1st and the [[Vital Strike]] line at 6th, 11th and 16th.')


def glance(g):
    c = g.chapter('The Legendary Samurai at a Glance', 'Who should play one, how it wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key abilities'],
            [['d10', 'Full', 'Fort and Will', '4 + Int', 'None', 'Str, then Cha, then Con']],
            [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A single-target striker who weakens what it hits. Good at talking and at frightening a whole room too.'],
        ['**Chassis**', 'Simple and martial weapons, the tetsubo and every one-handed slashing weapon, exotic ones included. All armor. No '
                        'shield proficiency is listed.'],
        ['**Strengths**', 'You can move and still land a full-strength blow every round. Techniques have no daily limit. Good Fortitude and '
                          'Will, with a reroll for 1 spirit. Challenge adds your level to damage as often as you can pay for it.'],
        ['**Weaknesses**', 'Weak Reflex. Spirit starts each fight nearly empty. One big swing a round means one bad roll hurts, and most '
                           'techniques allow a saving throw. No healing of your own.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What the class does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Mobile striker | One heavy blow every round, even after moving: Vital Strike, challenge and a two-handed swing on an attack action. | ref=no
5 | Debuffer | Fear, trips, stuns and negative levels as riders on hits you were making anyway. | ref=no
4 | Party face | Good Charisma, social class skills, and vigilante social talents. | ref=no
4 | Leader | [[Follow My Lead]] adds half your level to every ally\'s damage. The banner helps against fear and charm. | ref=no
3 | Bodyguard | The [[Yojimbo]] archetype does it well. The plain class only a little. | ref=no
3 | Archer | Needs the [[Yumi Sniper]] archetype, or the short reach of [[Ranged Cut]]. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Blade in its sheath. A sheathed weapon still threatens, so you lose nothing by waiting.'],
        ['Round 1', 'You start with 1 spirit (2 from 3rd, 3 from 12th) and 1 more that only pays for a challenge. Challenge the biggest threat (swift), '
                    'move in and strike with a technique. Sheathe the blade as a free action.'],
        ['Round 2+', 'Strike again. Spend 1 spirit to roll the attack twice when it matters. Keep 1 back for a reroll on a bad save.'],
        ['When you stand still', 'From about 8th level, a normal full attack in two hands can out-damage one strike. Use it on a foe that is already '
                                 'stunned, prone or shaken.'],
        ['After the fight', 'Spirit is lost after 1 minute out of combat, so spend it.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength to hit, Charisma for everything else', key='abilities')
    c.bottom('Strength first, then Charisma, then Constitution. Charisma sets your save DCs, your maximum spirit, and how long most '
             'techniques and kiai arts last: start with 16.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage, times one and a half on an iaijutsu strike.'],
        ['5', '**Charisma**', 'Technique DCs, spirit cap, kiai arts, Intimidate and Diplomacy.'],
        ['4', '**Constitution**', 'Hit points. Taking damage gives you spirit, so you want to survive it.'],
        ['3', '**Dexterity**', 'Weak Reflex save, and initiative. The main score with Samurai\'s Finesse or a bow.'],
        ['2', '**Intelligence**', 'Skills. Replaces Charisma with [[Scholarly Samurai]].'],
        ['2', '**Wisdom**', 'Will is already good. Replaces Charisma with [[Wizened Samurai]].'],
    ], [0.08, 0.30, 0.62], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Blade master', '16', '12', '14', '10', '8', '16', 'The standard: +2 race bonus to Str.'],
        ['Commander', '16', '10', '14', '10', '10', '16', '+2 to Cha, for DCs and Intimidate.'],
        ['Finesse or bow', '12', '16', '14', '10', '8', '16', '+2 to Dex.'],
        ['Unarmored finesse', '8', '16', '14', '10', '12', '16', 'Damage comes from Slashing Grace, so Str can drop.'],
        ['Wise samurai', '16', '12', '14', '10', '16', '8', 'With Wizened Samurai. A dwarf or an oread.'],
        ['Oni warrior', '17', '11', '14', '8', '8', '16', 'Str 19 after a +2 race.'],
    ], [0.24, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.40], title='Sample arrays')
    c.h('Favored class bonuses')
    c.p('These are open to every race, so race doesn\'t limit your pick.', 'small')
    c.table(['Rating', 'Bonus each level', 'Why'], [
        ['5', '+1/6 of an iaijutsu technique', 'A whole extra technique at 6th, 12th and 18th: as good as three feats.'],
        ['4', '+1/2 damage against your challenge target', '+10 at 20th, on every melee attack.'],
        ['3', '+1/2 on Intimidate checks to demoralize', '+10 at 20th. For the Daimyo path.'],
        ['3', '+1/3 to confirm critical hits with iaijutsu strikes (maximum +5)', 'Full at 15th. Doesn\'t stack with [[Critical Focus]].'],
        ['2', '+1/4 to your banner\'s bonus', '+5 at 20th to fear saves and charge attacks.'],
        ['2', '+1/5 of a social talent', 'Four more over 20 levels. For intrigue campaigns.'],
    ], [0.08, 0.40, 0.52], small=False)
    c.h('Races')
    c.p(f'Rated on ability scores for this class. Races printed only in bestiaries, regional books or campaign guides are Ask Your GM '
        f'#{ask["races"]}.', 'small')
    c.rated('race', '''
5 | Human | A flexible +2 and a bonus feat: a second technique at 1st level. | abilities=+2 any
5 | Nagaji | Strength and Charisma: exactly your two scores. | abilities=+2 Str, +2 Cha, –2 Int
5 | Suli | Strength and Charisma. | abilities=+2 Str, +2 Cha, –2 Int
4 | Half-Orc | A flexible +2. | abilities=+2 any
4 | Half-Elf | A flexible +2. | abilities=+2 any
4 | Aasimar | Charisma, and a better Will save. | abilities=+2 Wis, +2 Cha
4 | Ganzi | Constitution and Charisma. | abilities=+2 Con, +2 Cha, –2 Int
4 | Oread | With Wizened Samurai: Strength and Wisdom, and the Charisma penalty barely matters. | abilities=+2 Str, +2 Wis, –2 Cha
4 | Kitsune | For Samurai\'s Finesse or a bow. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Halfling | For Samurai\'s Finesse. Small, so smaller weapon dice for Vital Strike. | abilities=+2 Dex, +2 Cha, –2 Str
3 | Dwarf | With Wizened Samurai: tough, with a high Will save. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Drow | Dexterity and Charisma for finesse or a bow. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Ifrit | Dexterity and Charisma for finesse or a bow. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Fetchling | Dexterity and Charisma for finesse or a bow. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Tengu | With Wizened Samurai and Samurai\'s Finesse. | abilities=+2 Dex, +2 Wis, –2 Con
2 | Samsaran | With Wizened or Scholarly Samurai, but the Con penalty hurts in melee. | abilities=+2 Int, +2 Wis, –2 Con
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative. Strike before the foe acts. |
4 | Omen | +1 Intimidate, and once a day demoralize a foe as a swift action. |
4 | Deft Dodger | +1 Reflex, your weak save. |
3 | Anatomist | +1 to confirm critical hits: good with an 18 to 20 blade. |
3 | Bully | +1 Intimidate. |
3 | Ancestral Weapon | Raises [[Legacy Weapon]]\'s damage bonus from +1 to +3. A regional trait. |
3 | Heirloom Weapon | With [[Legacy Weapon]], +1 trait bonus on attacks with it. |
3 | Armor Expert | –1 armor check penalty. |
2 | Indomitable Faith | +1 Will. The save is already good. |
2 | Killer | Extra damage equal to your weapon\'s critical multiplier on a confirmed critical hit. |
''')


def class_features(g, ref, ask):
    c = g.chapter('Class Features', 'd10 · full BAB · good Fort and Will · 4 + Int skills · THIRD-PARTY', key='class-features')
    c.bottom('Four things make the class: the iaijutsu strike (an attack action from the sheath), a technique on every strike, spirit to '
             'power it all, and free Vital Strike feats that work with that strike.')
    c.rated('feature', f'''
5 | Iaijutsu strike | An attack action with a sheathed one-handed slashing weapon. Damage counts as if in two hands. Spend 1 spirit to roll the attack twice. Not possible on a charge or during a full attack. Save DC for techniques: 10 + 1/2 level + Cha. | lvl=1; db=Legendary Samurai; ask={ask["pa"]}
5 | Iaijutsu techniques | One at 1st, 5th, 9th, 13th and 17th. Add one to each strike, as often as you like. See [[ch:techniques]]. | lvl=1; db=Legendary Samurai
5 | Spirit | Your fuel. The most you can hold is your Cha modifier. See [[ch:spirit]]. | lvl=1; db=Legendary Samurai; ask={ask["cap"]}
5 | Challenge | A swift action and 1 spirit: add your level to melee damage against one foe until the fight ends. You take –2 AC against everyone else. While it is in your reach, the foe takes –2 AC against your allies. No daily limit. | lvl=1; db=Legendary Samurai
5 | Advanced blade | [[Vital Strike]] at 6th, [[Improved Vital Strike]] at 11th and [[Greater Vital Strike]] at 16th, free. All work with an iaijutsu strike. | lvl=6; db=Legendary Samurai; ask={ask["vital"]}
5 | Iaijutsu mastery | Put a slash and a cut on the same strike, such as fear on everyone around you. –2 DC if more than one creature must save. | lvl=10; db=Legendary Samurai
4 | Sheath control | [[Quick Draw]] free. Sheathe as a free action after an attack, even outside your turn. A sheathed weapon still threatens. | lvl=1; db=Legendary Samurai
4 | Resolve | 1 spirit each: roll a Fort or Will save twice (immediate, decide before you roll), stay up below 0 hit points (immediate), or remove fatigued, shaken or sickened (standard). Worse conditions from 8th. | lvl=2; db=Legendary Samurai
4 | Blazing initiative | 2 spirit when you roll initiative, 3 from 12th. | lvl=3; db=Legendary Samurai
4 | Kiai arts | Shouts at 3rd, 7th, 11th, 15th and 19th. You learn every one of that level. See [[ch:kiai]]. | lvl=3; db=Legendary Samurai
4 | Opportune slash | Once a round, an attack of opportunity can be an iaijutsu strike, technique included. | lvl=8; db=Legendary Samurai; ask={ask["vital"]}
4 | Greater resolve | 1 spirit as an immediate action turns a confirmed critical hit on you into a normal hit. | lvl=9; db=Legendary Samurai
4 | Spirit charge | Spend a move action before your attack action, and a damaging iaijutsu strike gives 2 spirit instead of 1. A swift action from 14th. | lvl=7; db=Legendary Samurai
4 | True resolve | With 2 or more spirit, spend it all to survive a killing blow, stable at –1 hit points. | lvl=17; db=Legendary Samurai
4 | Last stand | 1 spirit as a move action, then 1 each turn: minimum damage from everything, no death effects, and you stay on your feet below 0. Costs 1 negative level until you rest. | lvl=20; db=Legendary Samurai
3 | Sheathe block | After an iaijutsu strike, use a free hand to hold the sheath for a +2 shield bonus to AC against melee until your next turn, +1 at 8th and every four levels. | lvl=4; db=Legendary Samurai
3 | Warrior\'s grace | A social talent at 2nd and every four levels. See [[ch:social]]. | lvl=2; db=Legendary Samurai; ask={ask["grace"]}
3 | Banner | Allies within 60 ft. get +2 on saves against fear and +1 on charge attacks. +1 at 9th and every five levels. | lvl=4; db=Legendary Samurai
3 | Greater banner | +2 on saves against charm and compulsion. Wave the banner (swift) to give allies within 60 ft. a new save against one effect, once a day for each ally. | lvl=10; db=Legendary Samurai
3 | Samurai\'s renown | A community that knows you: the renown social talent, great renown at 8th, incredible renown at 14th, a metropolis at 20th. | lvl=3; db=Legendary Samurai
2 | Dragon defense | Free action: until you are hurt or your next turn, the next attack targets your touch AC and you take –10 on Reflex saves. In return the damage gives 2 spirit and a free demoralize. Fun, and dangerous. | lvl=5; db=Legendary Samurai
''')
    c.callout('tip', 'This is not the official samurai',
              'There is no order, no mount, no weapon expertise and no daily limit on challenge or resolve here. Items and archetypes made for the '
              'Official samurai don\'t fit this class unless your GM says so.')
    c.h('Level table (legendary samurai 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Legendary Samurai', casting=False))
    c.p(f'Warrior\'s grace is shown at the levels its text gives (Ask Your GM #{ask["grace"]}).', 'small')


def spirit(g, ref, ask):
    c = g.chapter('Spirit and Your Turn', 'What fills the pool, what to spend it on, and when to strike or full attack', key='spirit')
    c.bottom('Expect about 1 spirit a round when you hit, and another when you are hit. Spend it as it comes: anything above your Charisma '
             'modifier is lost, and so is all of it a minute after the fight.')
    c.table(['Spirit comes from', 'How much', 'Notes'], [
        ['Rolling initiative', '1, then 2 from 3rd and 3 from 12th', 'Plus 1 more that can only pay for a challenge.'],
        ['Damaging a foe with an iaijutsu strike', '1 each round, or 2 with spirit charge from 7th', 'Before 14th, spirit charge costs your move action.'],
        ['Taking damage from a creature', '1 each round, or 2 with dragon defense from 5th', 'Not while you are flat-footed or unaware.'],
    ], [0.34, 0.32, 0.34], small=False)
    c.table(['Spend it on', 'Cost', 'When'], [
        ['Challenge', '1', 'Almost always first: your level in damage on every hit for the whole fight.'],
        ['Resolute (roll a save twice)', '1', 'Hold 1 back whenever a foe can take you out of the fight. You must decide before you roll.'],
        ['Roll an iaijutsu strike twice', '1', 'When the technique matters as much as the damage. Worth most when you hit about half the time.'],
        ['[[Follow My Lead]]', '1', 'With two or more allies who make many attacks.'],
        ['[[Soul-Rending Shout]]', '1 to 3', 'Against a group, or against foes that are normally immune to fear.'],
        ['Greater resolve (critical becomes a hit)', '1', 'From 9th, against anything with a big critical hit.'],
        ['[[To Your Last Breath]]', '1 or 2', 'When you expect a hard round, from 7th.'],
    ], [0.34, 0.1, 0.56], small=False)
    c.h('One strike or a full attack?')
    c.table(['Level', 'Typical AC', 'Attack', 'Damage on a hit', 'Strike', 'Strike, rolled twice', 'Full attack'],
            numbers.damage_rows(ref), [0.09, 0.13, 0.12, 0.18, 0.14, 0.18, 0.16], title='Average damage a round against your challenge target')
    c.p('Computed for a katana, Str 18 at 1st with every increase, a weapon from +1 (5th) to +5 (20th), a belt from +2 to +6, Power Attack and, from 9th, Improved '
        'Critical. The last three columns are averages with misses and critical hits counted. The full attack is the same blade held in two '
        'hands with no technique. Typical AC is the middle AC of the monsters of that Challenge Rating in the reference files.', 'small')
    c.bullets([
        '**Up to about 7th level**, the iaijutsu strike is as good as anything you can do, and 1 spirit makes it clearly better.',
        '**From about 8th**, a full attack does more raw damage if you can stand still. The strike still wins when you must move, when the '
        'foe is hard to hit, or when the technique does more than the damage would.',
        '**A good rhythm:** open with a strike that stuns, trips or shakes the foe, then full attack while it can\'t answer. You can '
        'sheathe after the last blow as a free action and be ready again.',
    ])
