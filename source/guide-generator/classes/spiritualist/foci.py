"""Spiritualist tome: the emotional foci (data group phantom-focus: 15 foci and one overview record), rated as a whole and part by
part, with every focus ability by spiritualist level.

Every summary was written from the focus's own text in builder-ref (text/class-options.json, group phantom-focus). Focus abilities live
inside each focus record, so each ability row links to its focus (db=<Focus>). The data spells the whimsy focus "Whimsey"; this tome uses
the data name. Counts are printed from the data. Emotional Conduit lists are from the feat text and from the kindness, remorse and whimsy
records."""

DC = '10 + 1/2 its HD + its Cha modifier'


# (focus, overall rating, verdict, skills, good saves, [(part, rating, note)], ability rows)
def _foci(ask):
  return [
    ('Anger', 5, 'The damage phantom: Strength instead of Dexterity, slams a size larger, free Power Attack, enlarge and rage at 12th.',
     'Intimidate, Survival', 'Fort, Will',
     [('Strength focus', 5, '+2 Str, –2 Dex, and the Dex/Cha column goes to Strength. Str 22 by 20th before items and increases.'),
      ('Bonus feat', 4, f'[[Power Attack]] free (Ask Your GM #{ask["eitr"]} under EitR).')],
     '''
5 | Powerful Strike | Slams deal damage as one size larger, and Power Attack as a bonus feat. | lvl=1; db=Anger
3 | Aura of Fury | Swift action, 20-ft. radius, either form: every creature inside (allies and foes) gets +2 on melee attacks and –2 AC. Good for a melee party, risky against brutes. | lvl=7; db=Anger
4 | Ferocious Mien | Once a day, swift action, ectoplasmic: one size larger (as enlarge person) and as the rage spell for 1 round per level. Frightful presence (30 ft., 5d6 rounds) at 18th. | lvl=12; db=Anger
3 | Furious Wail | Once a day, standard action: wail of the banshee with its HD as caster level, DC ''' + DC + '''. | lvl=17; db=Anger
'''),
    ('Zeal', 5, 'The party\'s phantom: the best ally aura (+2 attack and saves), 19-20/×3 slams, and it stays out while you sleep from 12th.',
     'Acrobatics, Survival', 'Fort, Ref',
     [('Tracking', 1, '+1/2 HD on Survival to follow tracks.')],
     '''
4 | Ruthless Combatant (zeal) | Slams threaten on 19-20, and ×3 from 11th. Doesn\'t stack with Improved Critical. | lvl=1; db=Zeal
5 | Determination Aura | Swift action, 20-ft. radius, either form: allies get +2 competence on attack rolls and saving throws. Turn it on every fight. | lvl=7; db=Zeal
3 | Steadfast Servant | The phantom stays manifested while you are asleep or unconscious: a night guard, and it keeps fighting when you drop. | lvl=12; db=Zeal
3 | Zeal\'s Resolve | Three times a day, free action: reroll a missed attack or failed save. | lvl=17; db=Zeal
'''),
    ('Dedication', 4, 'The bodyguard: Iron Will for you, extra damage on whoever attacks you, and a +2 AC and saves aura at 7th.',
     'Diplomacy, Sense Motive', 'Ref, Will',
     [('Bonus feat', 4, '[[Iron Will]] for the phantom, and for you while it is in your mind.')],
     '''
3 | Dutiful Strike | Against a creature that attacked you (or targeted you with a harmful spell): +2 attack and damage as one size larger for 1 minute. | lvl=1; db=Dedication
5 | Defending Aura | Swift action, at will, 10-ft. radius: allies get +2 deflection AC, +2 CMD and +2 on all saves. Stack it with greater spiritual interference. | lvl=7; db=Dedication
2 | Devoted Servant | When you are caught unaware (surprise round, asleep, a hidden attacker) the phantom manifests at once to protect you. | lvl=12; db=Dedication
3 | Steadfast Devotion | Immune to harmful mind-affecting effects, possession, banishment and dismissal. | lvl=17; db=Dedication
'''),
    ('Despair', 4, 'The caster\'s friend: an aura of –2 on every enemy save at 7th, and crushing despair three times a day at 12th.',
     'Intimidate, Stealth', 'Fort, Will',
     [],
     f'''
3 | Power from Despair | +2 attack and damage against shaken, frightened, panicked or cowering foes, or ones under crushing despair. | lvl=1; db=Despair
3 | Miserable Strike | A slam hit forces a Will save (DC {DC}) or –2 attack and damage for 1 round. | lvl=1; db=Despair
5 | Aura of Despair | Swift action, 10-ft. aura: enemies take –2 on all saves (a fear effect). Park the phantom in their midst, then cast. | lvl=7; db=Despair
4 | Despairing Shout | Three times a day, standard action, either form: crushing despair with its HD as caster level. | lvl=12; db=Despair
3 | Inescapable Despair | Slam hits get no save against miserable strike. | lvl=17; db=Despair
'''),
    ('Hatred', 4, 'The assassin: a hated target for +2 attack and +1/2 HD damage, finesse, and sneak attack against that target at 12th.',
     'Acrobatics, Perception', 'Fort, Ref',
     [('Bonus feat', 4, f'[[Weapon Finesse]] (Ask Your GM #{ask["eitr"]} under EitR).')],
     '''
5 | Hated Target | Move action (swift at 7th), ectoplasmic: +2 attack and +1/2 HD damage against one foe, –2 against others until 7th. | lvl=1; db=Hatred
2 | Hateful Aura | Swift action, 10-ft. radius: enemies that damage you or the phantom take damage equal to its Charisma bonus. | lvl=7; db=Hatred
4 | Sneak Attack (hated target) | +3d6 sneak attack, only against its hated target; +5d6 at 18th. | lvl=12; db=Hatred
4 | Shared Hatred | Allies get +2 attack and +4 damage against its hated target, and it can mark and slam a corporeal target while incorporeal. | lvl=17; db=Hatred
'''),
    ('Jealousy', 4, 'The tank that punishes ignoring it: foes it hits take –2 against others, and a staggering aura at 7th.',
     'Appraise, Bluff', 'Ref, Will',
     [('Bonus feat', 2, '[[Deceitful]].')],
     f'''
3 | Jealous Combatant | Each creature it hits takes –2 on attacks against anyone but the phantom for 1 round. | lvl=1; db=Jealousy
5 | Resentful Aura | Swift action, 20-ft. radius, either form: enemies who attack or cast without including the phantom save (Will, DC {DC}) or are staggered until the end of their next turn. | lvl=7; db=Jealousy
3 | Retribution | Each time a creature attacks you, the phantom deals +2d8 precision damage on hits against it until the end of its next turn. | lvl=12; db=Jealousy
3 | Mine to Take | Once a day, immediate action: swap places with you just before you are attacked or must save; the phantom takes it. | lvl=17; db=Jealousy
'''),
    ('Kindness', 4, 'The healer\'s phantom: an ally attack on each of its hits, lay on hands from 7th, mercies and fast aid another.',
     'Diplomacy, Heal', 'Fort, Will',
     [('Benevolent', 2, 'Aid another gives +1 more (+2 more when it aids you).')],
     '''
4 | Opening Strike | Standard action: a melee attack; on a hit, an ally threatening the foe makes an immediate attack at full BAB. | lvl=1; db=Kindness
4 | Etheric Healing | Lay on hands as a paladin of its Hit Dice; a swift action on you. | lvl=7; db=Kindness
3 | Expanded Aid | Aid another as a move action, and four 12th-level paladin mercies on its lay on hands. | lvl=12; db=Kindness
3 | Exceptional Aid | Aid another as a swift action; the opening strike ally adds its Charisma modifier to damage. | lvl=17; db=Kindness
'''),
    ('Fear', 3, 'The terror: shaken on every hit, a fear-escalating aura at 7th, frightened on hits at 12th.',
     'Intimidate, Stealth', 'Ref, Will',
     [('Bonus feat', 2, '[[Stealthy]].')],
     f'''
4 | Horrifying Strike | A slam hit forces a Will save (DC {DC}) or shaken for 1d4 rounds. Doesn\'t escalate on its own. | lvl=1; db=Fear
4 | Increase Fear | Swift action, 20-ft. aura, either form: shaken foes become frightened, frightened panicked, panicked cower (Will negates, once a day per foe). | lvl=7; db=Fear
4 | Frightful Attack | Its slams can frighten instead of shaken. | lvl=12; db=Fear
3 | Shelter Allies | Allies in its aura, and you while it isn\'t banished, are immune to fear. | lvl=17; db=Fear
'''),
    ('Suffering', 3, 'The martyr: Endurance, a protective aura at 7th, and it takes conditions and wounds for you and your allies.',
     'Climb, Heal', 'Fort, Will',
     [('Bonus feat', 2, '[[Endurance]] for the phantom, and for you while it is in your mind.')],
     '''
2 | Repelling Strike | When it deals melee damage: a free 5-ft. bull rush as a swift action, using its attack roll. | lvl=1; db=Suffering
4 | Numbing Aura | Swift action, 20-ft. aura, either form: allies get +4 on saves against curse, disease, evil, fear, pain and poison effects. | lvl=7; db=Suffering
4 | Suffer in Stead | Immediate action, phantom within 30 ft.: it takes blinded, nauseated, paralyzed, stunned and other listed conditions in your place (for allies too at 18th). | lvl=12; db=Suffering
4 | Willing Martyr | Allies within 30 ft. at a quarter of their hit points or less: the phantom takes their hit point and ability damage. | lvl=17; db=Suffering
'''),
    ('Lust', 3, 'A Constitution tank that redirects attacks and staggers adjacent foes, with dominate monster at 17th.',
     'Bluff, Diplomacy', 'Fort, Will',
     [('Constitution focus', 3, '+2 Con, –2 Dex, and the Dex/Cha column goes to Constitution: more hit points, no better attacks.')],
     f'''
3 | Alluring Presence | Immediate action, Diplomacy check against a foe that targets you: the foe attacks only the phantom for 1 round. | lvl=1; db=Lust
3 | Mine Alone | Against charm and compulsion, you or the phantom roll twice (your Will and its Will) and take the better. | lvl=7; db=Lust
4 | Aura of Ecstasy | Adjacent creatures save (Will, DC {DC}) or are shaken and staggered each round. | lvl=12; db=Lust
4 | Sinful Command | Once a day: dominate monster. | lvl=17; db=Lust
'''),
    ('Pride', 3, 'A swaggering striker: fear immunity, +2 attack on demand, and a no-save shaken aura at 7th.',
     'Intimidate, Perception', 'Ref, Will',
     [('Resolve', 2, 'Immune to fear, until it fails any attack, ability check or skill check (then lost for an hour).')],
     '''
3 | Flagrant Disregard | Swift action: +2 attack and –1 AC for a round, +1 and –1 more per 4 BAB. | lvl=1; db=Pride
4 | Vainglorious Oration | Swift action: enemies within 30 ft. who can hear it are shaken, no save, while they stay in range. Feeds a despair ally. | lvl=7; db=Pride
2 | Overwhelming Confidence | Morale bonuses on it are doubled while resolve holds, and become penalties when it fails. | lvl=12; db=Pride
3 | Illusion of Perfection | Swift action, minutes per day: + its Charisma modifier on melee damage (halved on a successful Will save). | lvl=17; db=Pride
'''),
    ('Remorse', 3, 'Debuffs foes for the party, a regret aura at 7th, and stunning slams at 17th. The Fated Guide\'s required focus.',
     'Perception, Sense Motive', 'Fort, Will',
     [('Bonus feat', 2, '[[Antagonize]].')],
     f'''
3 | Long-Suffering Strike | A slam hit forces a Will save (DC {DC}) or every attack against the target gets +1 attack and damage until its next turn. | lvl=1; db=Remorse
3 | Aura of Regret | Swift action, 10-ft. aura, either form: enemies take –2 on skill checks, caster level checks, CMB and CMD. | lvl=7; db=Remorse
3 | Keening | Once a day: terrible remorse in a 30-ft. cone. | lvl=12; db=Remorse
4 | Utter Misery | A failed save against long-suffering strike also stuns until its next turn. | lvl=17; db=Remorse
'''),
    ('Whimsey', 3, 'The prankster: free dirty tricks, a color spray, and an aura of –2 attack and damage for foes at 7th.',
     'Acrobatics, Perception', 'Ref, Will',
     [('Bonus feat', 3, '[[Improved Dirty Trick]] even without its prerequisites.')],
     f'''
3 | Colorful Burst | Once a day: color spray scaled to its Hit Dice (Will, DC {DC}). | lvl=1; db=Whimsey
4 | Aura of Laughter | Swift action, 10-ft. aura: enemies who hear it take –2 attack and damage and –5 Perception. | lvl=7; db=Whimsey
3 | Telekinetic Prankster | Combat maneuvers out to 15 ft., with Charisma in place of Strength. | lvl=12; db=Whimsey
3 | Invoke Laughter | Once a day, 30-ft. burst: hideous laughter on everyone who fails a Will save. | lvl=17; db=Whimsey
'''),
    ('Desperation', 3, 'A grappler: Combat Reflexes for both of you, Dex to grapple, a spell-disrupting aura and haste at 17th.',
     'Acrobatics, Escape Artist', 'Ref, Will',
     [('Bonus feat', 3, '[[Combat Reflexes]] for the phantom, and for you while it is in your mind.')],
     '''
3 | Frantic Grip | Dexterity in place of Strength on grapple checks; +4 on grapples and grapple CMD below half hit points. | lvl=1; db=Desperation
3 | Aura of Desperation | Swift action, 10-ft. aura: enemies casting spells with verbal components make a concentration check (DC 10 + 1/2 its HD + spell level) or lose the spell. | lvl=7; db=Desperation
4 | Clutch of Terror | Three times a day, standard action: spectral hands grapple a foe within 60 ft. with its CMB and deal slam damage each round. | lvl=12; db=Desperation
3 | Burst of Desperation | Once a day: haste on itself and you. | lvl=17; db=Desperation
'''),
    ('Greed', 2, 'Appraise tricks, 19-20/×3 slams and spell-sharing tricks, but no aura before 12th.',
     'Appraise, Sleight of Hand', 'Fort, Ref',
     [('Eye of Avarice', 1, '+1/2 HD on Appraise, and on Spellcraft to identify items with detect magic while confined.')],
     '''
3 | Ruthless Combatant (greed) | Slams threaten on 19-20, and ×3 from 11th. | lvl=1; db=Greed
3 | Assume Effect | When you cast a spell on yourself (range not personal), it also affects the phantom: once a day, twice at 12th, three times at 19th. | lvl=7; db=Greed
3 | Covetous Aura | Swift action, HD rounds a day, 20-ft. aura: when anyone casts a harmless spell of 2nd level or lower inside, the phantom gets it too. | lvl=12; db=Greed
2 | Take It with You | When it drops to 0 hit points, up to its Cha modifier harmless spells on it move to you. | lvl=17; db=Greed
'''),
  ]


CONDUIT = [
    ['Anger', 'burst of adrenaline, rage, howling agony, telekinetic charge, vengeful outrage, transformation'],
    ['Dedication (listed as devotion)', 'invisibility alarm, spiritual weapon, cure serious wounds, spell immunity, vampiric shadow shield, greater heroism'],
    ['Despair', 'touch of gracelessness, death knell, ray of exhaustion, crushing despair, suffocation, eyebite'],
    ['Fear', 'heightened awareness, scare, fear, feast on fear, nightmare, frightful aspect'],
    ['Hatred', 'murderous command, disfiguring touch, bestow curse, debilitating portent, foster hatred, phantasmal revenge'],
    ['Jealousy', 'compel hostility, life pact, ectoplasmic snare, entrap spirit, dominate person, unwilling shield'],
    ['Kindness', 'charm person, blessing of courage and life, good hope, mass charm person, waves of ecstasy, sympathy'],
    ['Remorse', 'inflict light wounds, disfiguring touch, howling agony, debilitating portent, nightmare, harm'],
    ['Whimsey', 'color spray, hideous laughter, major image, hallucinatory terrain, baleful polymorph, mislead'],
    ['Zeal', 'delusional pride, false life, heroism, freedom of movement, joyful rapture, greater heroism'],
]


def foci(g, ref, ask):
    n = len(ref.options('phantom-focus')) - 1
    c = g.chapter('Emotional Foci', f'All {n} foci: skills, saves and every ability by level', key='foci')
    c.bottom('Pick the focus for the job you want the phantom to do. [[Anger]] hits hardest; [[Zeal]] gives the party +2 attack and saves; '
             '[[Dedication]] guards you and gives allies +2 AC and saves; [[Despair]] makes every enemy save worse for your spells; [[Hatred]] is a '
             'finesse sneak attacker; [[Jealousy]] staggers foes that ignore it; [[Kindness]] heals and grants extra attacks. Every focus gets its '
             'aura (or equivalent) at 7th, and you can change nothing later, so choose at 1st with 7th in mind.')
    c.table(['Every focus gives', 'When', 'What it means'], [
        ['Two skills', '1st', 'The phantom has ranks equal to its Hit Dice in both; you get Skill Focus in both while it is in your mind.'],
        ['Good saves', '1st', 'Two good saves and one bad save for the manifested phantom.'],
        ['A 1st-level ability', '1st', 'A bonus feat or score change, and a slam rider or combat trick.'],
        ['An aura', '7th', 'Usually a swift-action aura of 10 or 20 ft., often in either form. The heart of most foci.'],
        ['A 12th-level power', '12th', 'A daily spell-like ability, a stronger strike or a defensive trick.'],
        ['A 17th-level power', '17th', 'A capstone-like ability: wail of the banshee, dominate monster, power over saves.'],
    ], [0.2, 0.12, 0.68], small=False)
    FOCI = _foci(ask)
    rows = '\n'.join(f'{r} | {name} | {verdict} Skills: {sk}. Good saves: {sv}. | lvl=1' for name, r, verdict, sk, sv, parts, powers in FOCI)
    c.rated('focus', rows, title=f'The {n} emotional foci at a glance', sort=True)
    c.p(f'Save DCs of focus abilities are 10 + 1/2 the phantom\'s Hit Dice + its Charisma modifier unless noted; most foci raise Charisma by the '
        'Dex/Cha column, so DCs keep pace. The Geist Channeler, Grim Apostle, Involutionist, Shadow Caller and Zeitgeist Binder replace or add to '
        'the focus; the Plague Eater changes focus each day; see [[ch:archetypes]].', 'small')
    for name, r, verdict, sk, sv, parts, powers in FOCI:
        c.h(f'{name} ({r})')
        tbl = [['Skills', '–', f'{sk} (ranks equal to HD; Skill Focus for you while confined)'], ['Good saves', '–', sv]]
        tbl += [[p, str(pr), note] for p, pr, note in parts]
        c.table(['Part', 'Rating', 'What you get'], tbl, [0.2, 0.08, 0.72])
        c.rated('focus-power', powers, title=f'{name} abilities')
    c.h('Which focus for which party')
    c.table(['Your party', 'Focus', 'Why'], [
        ['Few martials; you need a front line', 'Anger', 'The most damage, and it grows with Strength.'],
        ['Several martials', 'Zeal', '+2 attack and saves for every ally in 20 ft. from 7th.'],
        ['A fragile caster party', 'Dedication or suffering', '+2 AC, CMD and saves in 10 ft., or +4 against the worst effects; and a bodyguard.'],
        ['You are the main caster', 'Despair', '–2 on every enemy save near the phantom.'],
        ['A rogue or slayer already', 'Hatred', 'Mark one foe; at 17th the whole party gets +2 attack and +4 damage against it.'],
        ['No healer', 'Kindness', 'Lay on hands from 7th, plus your cure spells.'],
        ['Against casters', 'Jealousy or desperation', 'Staggered foes cast one spell a round at most; or they lose verbal spells.'],
    ], [0.32, 0.2, 0.48], small=False)
    c.h('Emotional Conduit spells by focus')
    c.p('The [[Emotional Conduit]] feat adds six spells to your list and to your spells known, one of each level 1st to 6th, on top of your normal '
        'spells known. The reference files give lists for the foci below; greed, lust, pride, suffering and desperation have none, so the feat does '
        'nothing for them.', 'small')
    c.table(['Focus', 'Spells, 1st to 6th'], CONDUIT, [0.26, 0.74], title='Emotional Conduit lists')
