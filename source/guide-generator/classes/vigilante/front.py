"""Vigilante tome: how to use, at a glance, abilities/races/traits, class features, specialization, capstones.

Class features, favored class bonuses and capstones are from the vigilante class text in builder-ref (bq.py get vigilante --type class
--text). Favored class bonuses are read from the race records (core.json races[].fcb). Every array below was checked against the
25-point cost table.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A vigilante lives two lives: a respected citizen by day and a masked terror by night. Mechanically the class is a d8, 3/4-BAB (or '
        'full-BAB) martial with 6 + Int skills, good Reflex and Will, medium armor and shields, and two separate streams of choices: a social '
        'talent at every odd level and a vigilante talent at every even level. At 1st you choose a specialization that sets the whole build: the '
        '**avenger** gets full BAB and the strongest straight-up fighting talents, the **stalker** gets hidden strike (sneak attack in d8s) and '
        'the ambush talents. Archetypes turn the class into a gish (warlock, cabalist), a divine caster (zealot), a rider (mounted fury), a '
        'transforming monster (brute, wildsoul) and more. This tome rates every class feature and capstone, all the talents and archetypes in the '
        'reference files, the spells of the casting archetypes, feats by role with plans to 20th, multiclassing and prestige classes, gear and '
        'fourteen Build Paths.',
        'is the earliest vigilante level at which a single-classed vigilante can take the option. Social talents come at odd levels and '
        'vigilante talents at even levels, so a vigilante talent that says "at least 5th level" shows Lvl 6. For a combat feat, Lvl is the '
        'earliest level for an avenger (full BAB); a stalker reaches the same BAB later (see the class table in [[ch:class-features]]).')


def glance(g):
    c = g.chapter('The Vigilante at a Glance', 'Who should play one, the two specializations, and which style to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4 (avenger: full)', 'Ref, Will', '6 + Int', 'None (archetypes)', 'Str or Dex, then Cha']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A flexible martial with a strong social game. The avenger is a front-line damage dealer; the stalker an ambusher and '
                     'scout; the casting archetypes are gishes. Out of combat the vigilante is a skill monkey and, with the right social '
                     'talents, the party\'s face, informant network and safe-house keeper.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB (full for an avenger), good Reflex and Will, 6 + Int skill ranks with 24 class skills (Bluff, '
                        'Diplomacy, Disguise, Intimidate, Perception, Sense Motive, Stealth, Disable Device, Use Magic Device). Simple and '
                        'martial weapons, light and medium armor and shields.'],
        ['**Key abilities**', 'Str (avenger) or Dex (stalker, archer) for attacks. Charisma for talent save DCs, frightening appearance '
                              '(Intimidate) and the social skills. Constitution for a d8 front-liner. Int for the warlock and cabalist, Wis '
                              'for the zealot.'],
        ['**Strengths**', 'The talent lists are deep: an avenger can buy Weapon Focus and Specialization free (signature weapon), any combat '
                          'feat (combat skill), full attacks on a charge (mad rush); a stalker gets rogue talents, evasion, uncanny dodge, hide '
                          'in plain sight and ranged hidden strike at any distance. Startling appearance makes the first hit on an unaware foe '
                          'flat-footed, and stunning appearance can stun it. Two good saves.'],
        ['**Weaknesses**', 'No class bonus feats. Most of the stalker\'s and the appearance features need a foe that is unaware of you, which '
                           'is hard to arrange after round 1. The social talents are often campaign-dependent (renown needs a home town). '
                           'Vigilante talents used in your social identity can expose you. The capstone, vengeance strike, takes up to five '
                           'rounds of study.'],
    ], [0.16, 0.84], small=False)
    c.h('Avenger or stalker')
    c.table(['', 'Avenger', 'Stalker'], [
        ['BAB', 'Full (vigilante level)', '3/4, as the class table'],
        ['Damage', 'Weapon, Power Attack, signature weapon (free Weapon Focus and Specialization)', 'Hidden strike: +1d8 at 1st, +1d8 at 3rd and '
                                                                                                        'every 2 levels (10d8 at 19th); d4s when flanking or vs. a foe denied Dex'],
        ['Own talents', 'Combat skill, signature weapon, mad rush, heavy training, unkillable, fist of the avenger, sweeping strike',
         'Rogue talent, evasive, stalker sense, hide in plain sight, sniper, mighty ambush, throat jab'],
        ['Plays like', 'A fighter with skills and a mask', 'A rogue in d8s with a stronger opener'],
        ['Best for', 'Two-handers, sword and board, mounted, unarmed', 'Ambushers, two-weapon fighters, archers, social infiltrators'],
    ], [0.14, 0.43, 0.43], small=True)
    c.h('Roles, ranked')
    c.p('What a vigilante does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Two-handed avenger | Full BAB, Power Attack, signature weapon and combat skill: fighter-like damage with twice the skills and a social game. | ref=no
4 | Ambush stalker | Hidden strike on an unaware or flat-footed foe, startling appearance, and later stunning appearance and mighty ambush. Strong openers, weaker long fights. | ref=no
4 | Gish (warlock, cabalist, zealot) | Six levels of magus, witch or inquisitor spells on a vigilante chassis, at the cost of five vigilante talents. | ref=no
4 | Face and infiltrator | Bluff, Diplomacy, Disguise, Intimidate and Sense Motive are class skills, and the social talents add renown, informants and many guises. | ref=no
3 | Archer or sniper | A stalker with the sniper talent deals hidden strike at any range; an avenger archer is a fighter-lite. | ref=no
3 | Mounted charger | The mounted fury gets a druid-level mount, furious charge and mighty charge. | ref=no
3 | Unarmed or natural-weapon brawler | The brute, the wildsoul and fist of the avenger. Fun, but behind a two-hander. | ref=no
2 | Healer or support | The zealot can take channel energy, and team player helps allies, but other classes heal better. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Choose which identity you start in. Social talents (renown, social grace, safe house) work in your social identity; '
                    'vigilante talents in your vigilante identity. Changing takes 1 minute out of sight (a full round with quick change, a '
                    'move action with immediate change).'],
        ['Before the fight', 'Change into your vigilante identity. A stalker scouts and hides: every foe that is unaware of you takes '
                             'startling appearance (flat-footed, –4 on attacks against you) and hidden strike from your first hit.'],
        ['Round 1', 'Open on the most dangerous foe. From 11th, frightening appearance demoralizes it and those within 10 ft. as you attack; '
                    'from 17th, stunning appearance can stun it.'],
        ['Round 2+', 'An avenger full attacks with Power Attack. A stalker needs flanking or a foe denied its Dex bonus for d4 hidden strike '
                     'dice, so she fights next to the rogue or the barbarian, or vanishes again with hide in plain sight.'],
        ['After the fight', 'Change back before anyone who knows your face sees you. A safe house keeps your gear and your other self safe '
                            'from scrying.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ref, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Strength or Dexterity first, then Charisma and Constitution', key='abilities')
    c.bottom('Avenger: Str 17 or 18 before race, Con 14, Cha 12 to 14. Stalker: Dex 17 or 18 (or Str for a two-hander stalker), Con 12 to 14, '
             'Cha 12 to 14. Warlock and cabalist want Int 16 or more, the zealot Wis 16. Talent save DCs, frightening appearance and stunning '
             'appearance key off Charisma, so it is never a dump stat for a vigilante.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Strength**', 'Attack and damage for an avenger or any two-handed build; Power Attack damage. A stalker with a two-handed weapon '
                              'or a composite bow still wants 14+.'],
        ['5', '**Dexterity**', 'Attack for a finesse stalker or archer, AC in light armor, Reflex, initiative, Stealth (the stalker\'s main '
                               'skill). An avenger in medium armor wants 12 to 14.'],
        ['4', '**Charisma**', 'Talent DCs (10 + 1/2 level + Cha), frightening and stunning appearance, Intimidate, Bluff, Diplomacy and '
                              'Disguise (seamless guise is a Disguise check). Mighty ambush uses Str or Dex instead.'],
        ['4', '**Constitution**', 'Hit points on a d8 melee class, Fortitude (your weak save).'],
        ['3', '**Wisdom**', 'Perception and Sense Motive, and Will (already good). The zealot\'s casting score.'],
        ['2', '**Intelligence**', '6 + Int skills is already plenty. The warlock and cabalist\'s casting score, and inspired vigilante, minor '
                                  'magic and volatile arrows use it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Avenger two-hander', '17', '12', '14', '10', '10', '14', 'Str 19 after a +2 race. Raise Str at every increase.'],
        ['Stalker (finesse)', '10', '17', '14', '10', '12', '14', 'Dex 19 after a +2 race; Cha 16 with a Dex/Cha race.'],
        ['Warlock or cabalist', '10', '14', '14', '17', '12', '10', 'Int 19 after a +2 race: spells and mystic bolts.'],
        ['Zealot', '16', '12', '14', '10', '16', '8', 'Str for the weapon, Wis for spells; Cha only for smite.'],
        ['Social face', '10', '16', '12', '13', '10', '16', 'Cha 18 after a +2 race; a stalker or a whip avenger.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the vigilante entries in the race records. Most are small (a bigger seamless guise bonus); the '
        'halfling\'s 1/6 social talent is the one worth building around. A race with no vigilante entry takes +1 hit point or +1 skill rank a '
        'level. Under the Gambit (R0002) any race may take any race\'s favored class bonus.', 'small')
    c.rated('race', f'''
5 | Human | A bonus feat at 1st and a flexible +2. Favored class: +1/2 on the Disguise bonus from seamless guise (a story bonus). Take the hit point instead unless your identity is under constant scrutiny. | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/2 to the DC increase from unshakable. The [[Ferocious Hunter]]\'s race. | abilities=+2 any
4 | Half-Elf | A flexible +2, Skill Focus and low-light vision. Favored class: +1/2 on the Disguise bonus from seamless guise. The [[Half-Elf Double Scion]]\'s race. | abilities=+2 any
4 | Halfling | Dex and Cha for a stalker or a face, Small (+1 attack and AC), luck on saves. Favored class: 1/6 of a new social talent, so three more social talents by 18th. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Kitsune | Dex and Cha, change shape (a second face is built in). Favored class: +1/2 on the Disguise bonus from seamless guise, or 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
4 | Hobgoblin | Dex and Con with no penalty, darkvision and +4 Stealth (sneaky): a sturdy stalker. No vigilante favored class entry. | abilities=+2 Dex, +2 Con
4 | Fetchling | Dex and Cha, darkvision and low-light vision, shadow-themed: a natural stalker. No vigilante favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
4 | Dhampir | Dex and Cha, darkvision; negative energy affinity opens the guise of life talent. Healing spells hurt you. | abilities=+2 Dex, +2 Cha, –2 Con; ask={ask["races"]}
3 | Elf | Dex and Int: a warlock or cabalist. Favored class: +1/3 on Acrobatics, Climb and Stealth in forests. The [[Darklantern]] must be an elf. | abilities=+2 Dex, +2 Int, –2 Con
3 | Duskwalker | Dex and Wis, darkvision. Favored class: +1/4 to startling appearance\'s penalty and +1/2 on the frightening appearance check. The only combat favored class bonus. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Dwarf | Con and Wis: a zealot or an armored avenger. Favored class: +1/2 to the social grace bonus on Craft. Slow speed. | abilities=+2 Con, +2 Wis, –2 Cha
3 | Aasimar | Wis and Cha: a zealot with a Cha smite. | abilities=+2 Wis, +2 Cha; ask={ask["races"]}
3 | Tiefling | Dex and Int: a warlock. Cha penalty hurts talent DCs. | abilities=+2 Dex, +2 Int, –2 Cha; ask={ask["races"]}
3 | Catfolk | Dex and Cha, low-light vision. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
3 | Changeling | Wis and Cha; the hag heritage suits a cabalist\'s story. | abilities=+2 Wis, +2 Cha, –2 Con; ask={ask["races"]}
2 | Gnome | Con and Cha, Small. Favored class: +1/2 on Bluff to tell a lie that is true for your current identity. Slow speed. | abilities=+2 Con, +2 Cha, –2 Str
2 | Orc | +4 Str for a brute or a two-hander, but –2 to Int, Wis and Cha. | abilities=+4 Str, –2 Int, –2 Wis, –2 Cha; ask={ask["races"]}
''', extra='abilities')
    race_table(c, ref, ask)
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative: act before foes notice you. |
4 | Resilient | +1 Fortitude, your one weak save. |
3 | Indomitable Faith | +1 Will. |
3 | Suspicious | +1 Sense Motive, and it is a class skill already; spot the people who would unmask you. |
3 | Dangerously Curious | +1 Use Magic Device (already a class skill): wands for a non-caster. |
3 | Deft Dodger | +1 Reflex. |
3 | Highlander | +1 Stealth (+2 in hilly or rocky areas); hills or mountains only. For a stalker. |
3 | Seeker | +1 Perception. |
3 | Heirloom Weapon | A family weapon: proficiency, +1 on attacks of opportunity with it, or +2 on one maneuver with it. Good for a zealot\'s exotic weapon. |
2 | Anatomist | +1 to confirm critical hits. |
2 | Killer | Extra damage equal to the weapon\'s multiplier on a crit. For a scythe or a lance. |
2 | Bastard | +1 Sense Motive; flavourful for a social identity hiding a secret. |
2 | Magical Lineage | One spell is cast as one level lower with metamagic. For a warlock or cabalist. |
2 | Armor Expert | –1 armor check penalty. An avenger in medium armor. |
2 | Fate's Favored | +1 to luck bonuses. Only with a halfling or luck items. |
''')
    c.p('Two traits at 1st level, from different categories. Reactionary, Anatomist, Killer and Armor Expert are Combat traits; Resilient and '
        'Indomitable Faith are Faith; Suspicious, Seeker and Bastard are Social; Dangerously Curious and Magical Lineage are Magic.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 or full BAB · good Ref and Will · 6 + Int skills · two identities, two talent lists',
                  key='class-features')
    c.bottom('Your specialization (avenger or stalker) and your talents are the class. Startling appearance at 5th and stunning appearance at '
             '17th are strong for anyone who can strike unseen; frightening appearance at 11th is a nice extra. Dual identity and seamless guise '
             'are mostly story, but the scrying protection is real. The capstone (vengeance strike) is slow; Past Your Limits or Perfect Body, '
             'Flawless Mind are better.')
    c.rated('feature', f'''
5 | Vigilante specialization | At 1st, avenger (BAB equal to vigilante level) or stalker (hidden strike: +1d8 precision damage on melee or within-30-ft. ranged attacks against foes unaware of you, who think you an ally, or made flat-footed by startling appearance; +1d8 at 3rd and every 2 levels; d4s when flanking or against a foe denied its Dex bonus; works through concealment). Can\'t be changed. See below. | lvl=1; db=Vigilante
5 | Vigilante talent | One at 2nd and every 2 levels (10 by 20th). Some are avenger-only or stalker-only. Using one in your social identity risks a Disguise check against every onlooker. Talent save DCs are 10 + 1/2 level + Cha. See [[ch:vigilante-talents]]. | lvl=2; db=Vigilante
4 | Social talent | One at 1st and every 2 levels (10 by 19th). Most work only in your social identity. See [[ch:social-talents]]. | lvl=1; db=Vigilante
4 | Startling appearance | 5th: when you attack a foe completely unaware of you, it is flat-footed for the rest of your turn and takes –4 on attacks against you until your next turn. Uncanny dodge stops it unless you are 4 levels higher. A stalker\'s hidden strike counts a flat-footed foe as a full-dice target. | lvl=5; db=Vigilante
4 | Stunning appearance | 17th: on a hit against an unaware foe, Will save (10 + 1/2 level + Cha; +4 if it has more HD than your level) or stunned until the end of your next turn. Once per foe per 24 hours. A stunned foe is denied its Dex: every ally gets an easy round. | lvl=17; db=Vigilante
3 | Frightening appearance | 11th: when you attack an unaware foe, one free Intimidate check demoralizes it and every enemy within 10 ft. that sees it; the target is also frightened for 1 round (Will negates). No daily or per-creature limit, but the foe must be unaware of you. | lvl=11; db=Vigilante
3 | Dual identity | Two identities, two names and two alignments (up to one step apart on each axis). Knowledge checks on one tell nothing about the other, and scrying or locating magic aimed at the identity you are not in finds nothing. Changing takes 1 minute out of sight. | lvl=1; db=Vigilante
3 | Weapon and armor proficiency | Simple and martial weapons, light and medium armor, shields (not tower). An avenger in a breastplate and a stalker in a chain shirt. | lvl=1; db=Vigilante
2 | Seamless guise | +20 on Disguise checks to pass as your current identity if someone suspects you. Strong, but only for that one question. | lvl=1; db=Vigilante
2 | Vengeance strike (capstone) | 20th: spend up to 5 standard actions in consecutive rounds studying an unaware target, then strike with +4 attack, +3d6 precision damage or +2 on the die per round of study. An avenger auto-confirms the crit; a stalker adds two asterisk talents. Five rounds unseen is a lot to ask. | lvl=20; db=Vigilante
1 | Unshakable | 3rd: add your class level to the DC to Intimidate you. Rarely matters. | lvl=3; db=Vigilante
''')
    c.callout('tip', 'Dual identity in practice',
              'Decide with your GM how much the secret identity matters. In a city intrigue campaign it is the heart of the class: renown, a safe '
              'house and many guises open doors no other class can. In a dungeon crawl you will spend most days in your vigilante identity and '
              'should spend social talents on the few that work anywhere (social grace, quick change, safe house). Changing into your vigilante '
              'identity in front of foes gives the game away; quick change (7th) and immediate change (13th) shorten the change.')
    c.h('Specialization: the numbers')
    c.table(['Level', '1', '3', '5', '7', '9', '11', '13', '15', '17', '19', '20'], [
        ['Avenger BAB', '+1', '+3', '+5', '+7', '+9', '+11', '+13', '+15', '+17', '+19', '+20'],
        ['Stalker BAB', '+0', '+2', '+3', '+5', '+6', '+8', '+9', '+11', '+12', '+14', '+15'],
        ['Hidden strike (unaware)', '1d8', '2d8', '3d8', '4d8', '5d8', '6d8', '7d8', '8d8', '9d8', '10d8', '10d8'],
        ['Hidden strike (flanking)', '1d4', '2d4', '3d4', '4d4', '5d4', '6d4', '7d4', '8d4', '9d4', '10d4', '10d4'],
    ], [0.24] + [0.076] * 10, small=True)
    c.p('Hidden strike averages 4.5 a die against an unaware foe and 2.5 a die when you are only flanking: 10d8 is 45, 10d4 is 25, against the '
        'rogue\'s 10d6 (35). An avenger\'s extra BAB is worth about +1 to +5 on every attack and an earlier iterative attack (6th instead of '
        '8th). Most stalker talents with an asterisk need a truly unaware foe; only one applies to each hidden strike.', 'small')
    c.callout('note', 'Which specialization?',
              'Pick avenger unless you have a plan for unaware or flanked foes every round: a rogue or a barbarian to flank with, a stealthy '
              'party, the sniper talent, or an ally who makes foes flat-footed. A stalker shines in the first round and in ambushes, and gets '
              'evasion, uncanny dodge and hide in plain sight from the talent list. Archetypes that replace specialization (warlock, zealot, '
              'cabalist, brute, mounted fury, gunmaster and others) get neither.')
    c.h('Level table (vigilante 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Vigilante', casting=False))
    c.p('Source: the vigilante class table in the reference files. The BAB column is the stalker\'s (and every specialization-less '
        'archetype\'s); an avenger\'s BAB equals his vigilante level.', 'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of vengeance strike. A character who traded '
        'vengeance strike away through an archetype (the brute) can\'t take one. The reference text lists these for the vigilante.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +4 Str and +4 Cha (or Dex) is more attack, damage and talent DCs. | lvl=20; db=Vigilante; src=Chronicle of Legends
5 | Past Your Limits | One more social talent and one more vigilante talent; the vigilante talent ignores specialization (a stalker can take mad rush or combat skill, an avenger evasive or stalker sense), or with the GM\'s approval is an archetype-only talent. | lvl=20; db=Vigilante; src=Chronicle of Legends; ask={ask["capstone"]}
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Vigilante; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. A vigilante\'s mask is the obvious pick. | lvl=20; db=Vigilante; src=Chronicle of Legends
2 | Vengeance strike (default) | Up to five rounds of study for one big hit (see above). Strong on paper, hard to set up. | lvl=20; db=Vigilante
2 | The Boss | Leadership with ten times the followers: your informant network made real. | lvl=20; db=Vigilante; src=Chronicle of Legends; ask={ask["leadership"]}
''')


def race_table(c, ref, ask):
    """Every race in the reference files with a Str, Dex or Cha bonus, or a vigilante favored class bonus."""
    rows = []
    for r in ref.core['races']:
        a = r.get('abil')
        if 'n' not in r:
            continue
        fcb = [f for f in r.get('fcb') or [] if f[0] == 'Vigilante']
        if isinstance(a, dict):
            if a.get('Str', 0) <= 0 and a.get('Dex', 0) <= 0 and a.get('Cha', 0) <= 0 and not fcb:
                continue
            mods = ', '.join(f'{v:+d} {k}'.replace('-', '–') for k, v in a.items())
        elif fcb:
            mods = '+2 any'
        else:
            continue
        rows.append([r['n'], mods, r.get('size') or '—', f"{r['speed']} ft." if r.get('speed') else '—', 'yes' if fcb else '—'])
    rows.sort(key=lambda x: x[0])
    c.h('Every race with a Str, Dex or Cha bonus')
    c.p(f'{len(rows)} races in the reference files raise Str, Dex or Cha or have a vigilante favored class bonus. Abilities, size and speed are '
        f'from each race record (a dash where the record has none). Races outside the core books are Ask Your GM #{ask["races"]}.', 'small')
    c.table(['Race', 'Ability modifiers', 'Size', 'Speed', 'Vig. FCB'], rows, [0.22, 0.42, 0.12, 0.12, 0.12], small=True)
