"""Holy Vindicator: content. Rules from classes/prestige.md (builder-ref text, APG pg. 263) and its official FAQ text."""

NAME, PACKAGE, VERSION, MOTIF = 'Holy Vindicator', 'prestige_holy_vindicator', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: Ask Your GM banner layout)'
TAGLINE = 'a short guide to the holy vindicator prestige class, the church militant, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The holy vindicator turns a cleric into a front-line warrior: full BAB, d10, heavy armor, seven of ten levels of divine casting, '
        'channel energy that keeps growing, and a stack of self-buffs from a shield charged with channel energy and bleeding stigmata. '
        'It is one of the best prestige classes in the game for a fighting cleric.')

GLANCE = [
    ('Role', 'Armored divine warrior: melee damage, a high AC, strong self-healing and full channel energy.'),
    ('Best way in', 'Fighter 2 / cleric 4 (enter at 7th) or cleric 7 (enter at 8th). Paladin 5 enters at 6th if your GM lets paladin channeling count.'),
    ('Strengths', 'Full BAB and d10; 7/10 casting; channel energy stacks; vindicator\'s shield adds your channel dice to AC; stigmata adds half your level to attack, damage, AC, saves or caster level checks.'),
    ('Weaknesses', 'Needs BAB +5, so a cleric enters late or dips fighter; three levels of lost casting; stigmata bleeds you; spell-burning triggers use slots.'),
]
BOTTOM = ('Take it for any cleric who wants to fight in melee. Enter at 7th after fighter 2 / cleric 4, charge [[Vindicator\'s Shield]] before each fight, '
          'and keep [[Stigmata]] running on attack or AC. Plan for Alignment Channel early.')

HOW = {
    'Base Attack Bonus': '+5: paladin, fighter 2 / cleric 4 or fighter 3 / cleric 3 at 6th; cleric or warpriest at 7th.',
    'Skills': 'Knowledge (religion) 5 ranks, a cleric, paladin and warpriest class skill.',
    'Feats': 'Alignment Channel or Elemental Channel; both need the channel energy class feature, so take the feat once you have it.',
    'Spells': 'Able to cast 1st-level divine spells: cleric or warpriest at 1st, paladin at 4th.',
    'Special': 'Channel energy: cleric 1st, warpriest 4th; a paladin\'s channel positive energy at 4th is an {{label:ask}} item (#{pal}).',
}
ENTRY = dict(bab=5, ranks={'Knowledge (religion)': 5}, feats=['Alignment Channel'], spell={'divine': 1},
             features=[('Channel energy', {'Cleric': 1, 'Warpriest': 4, 'Paladin': 4})])

ROUTES = [
    dict(name='Fighter 2 / Cleric 4', how='BAB +5 at 6th, and two fighter bonus feats; channel energy from cleric 1st. The standard route.',
         sequence=[['Fighter', 2], ['Cleric', 4]]),
    dict(name='Paladin 5', how='BAB +5 at 5th and spells from 4th, but only if your GM agrees paladin channeling meets the requirement and Alignment Channel ({{label:ask}} #{pal}).',
         sequence=[['Paladin', 5]]),
    dict(name='Cleric 7', how='BAB +5 only at 7th; no lost cleric levels before entry, but one level later.', sequence=[['Cleric', 7]]),
    dict(name='Warpriest 7', how='Channel energy at 4th (it spends fervor), BAB +5 at 7th; blessings and sacred weapon stall.', sequence=[['Warpriest', 7]]),
]

FEATURES_INTRO = ('Proficient with all simple and martial weapons, all armor and shields (not tower shields). Spells per day: +1 level of divine '
                  'spellcasting at 2nd, 3rd, 4th, 6th, 7th, 8th and 10th; none at 1st, 5th or 9th. Versatile channel (6th) lets channel energy be a '
                  '30-foot cone or 120-foot line.')
FEATURES = '''
5 | Channel Energy | Your vindicator levels stack with every class that grants channel energy, so it never stalls. | db=Channel Energy (Su)
5 | Vindicator's Shield | Standard action: channel into your shield for a sacred (or profane) bonus to AC equal to your channel dice, for 24 hours or until you are struck. | db=Vindicator's Shield (Su)
5 | Stigmata | At 2nd, bleed half your level each round for a sacred (or profane) bonus of half your level to attack, weapon damage, AC, caster level checks or saves; you choose on activation. Standard action, move at 6th, swift at 10th. | db=Stigmata (Su)
4 | Faith Healing | Cure spells on yourself are empowered at 3rd and maximized at 8th, at no cost. | db=Faith Healing (Su)
4 | Channel Smite | Bonus feat at 5th: channel energy through a weapon hit. | db=Channel Smite
3 | Bloodfire | At 5th, with stigmata running, Channel Smite deals +1d6, and a failed save leaves the foe sickened and bleeding 1d6. | db=Bloodfire (Su)
3 | Divine Wrath | At 4th, spend a 1st-level spell on a confirmed critical (or when critically hit) for doom on the foe, +2 or +4 DC with x3 or x4 weapons. | db=Divine Wrath (Sp)
3 | Divine Retribution | At 10th, as divine wrath with a 3rd-level spell and bestow curse. | db=Divine Retribution (Sp)
2 | Divine Judgment | At 7th, spend a 2nd-level spell to cast death knell on a foe your melee attack drops below 0 hit points. | db=Divine Judgment (Sp)
2 | Bloodrain | At 9th, with stigmata running, harmful channel energy deals +1d6 and sickens and bleeds those who fail. | db=Bloodrain (Su)
'''

FEEDERS = '''
5 | Cleric | Channel energy and full casting; dip fighter 2 for BAB and bonus feats, or enter at 8th.
4 | Fighter | Two levels for BAB +5 at 6th and bonus feats, then cleric 4.
3 | Warpriest | Has the casting, channel and BAB, but channel uses fervor, and blessings stall.
3 | Paladin | Enters at 6th if your GM allows its channeling; smite and mercies stall.
2 | Oracle | Only with a channel revelation (Life mystery), which is a GM call; 3/4 BAB means entry at 8th or later.
'''

PATH_ROUTE = 'Fighter 2 / Cleric 4'
PATH = dict(
    name='Shield of the faith', rating=4, tags=['melee', 'healing', 'defense'],
    pitch='A human fighter 2 / cleric 4 with a longsword and heavy shield who enters at 7th and finishes as a cleric.',
    online='Online at 7th (vindicator\'s shield); stigmata at 8th; Channel Smite at 11th; maximized self-healing at 14th.',
    round='Charge the shield before combat; start stigmata (attack, or AC when hard pressed); full attack; Channel Smite or channel energy when needed.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 16 (14 + 2), Cha 13.'),
           ('Classes', 'Fighter 2, cleric 4, holy vindicator 10, cleric 4.'),
           ('Gear', 'Longsword, heavy steel shield, full plate.')],
    sequence=[['Fighter', 2], ['Cleric', 4], ['Holy Vindicator', 10], ['Cleric', 4]],
    multiclass='Fighter 2, cleric to 4, all ten vindicator levels, then cleric.',
    levels=[
        (1, 'Fighter 1: Weapon Focus (longsword), Toughness (human), Shield Focus (bonus).'),
        (2, 'Fighter 2: Improved Initiative (bonus).'),
        (3, 'Cleric 1: Alignment Channel. Channel energy 1d6.'),
        (5, 'Cleric 3: Extra Channel.'),
        (6, 'Cleric 4: five ranks in Knowledge (religion) by now.'),
        (7, 'Holy vindicator 1: Quick Channel. Vindicator\'s shield; channel energy 3d6.'),
        (9, 'Holy vindicator 3: Improved Channel. Faith healing.'),
        (11, 'Holy vindicator 5: Iron Will, Channel Smite (bonus). Bloodfire.'),
        (13, 'Holy vindicator 7: Improved Critical (longsword). Divine judgment.'),
        (15, 'Holy vindicator 9: Critical Focus. Bloodrain.'),
        (17, 'Cleric 5: Great Fortitude.'),
        (19, 'Cleric 7: Bleeding Critical.'),
        (20, 'Cleric 8: caster level 15; 8th-level divine spells.'),
    ],
    items=[('Heavy steel shield', 'Vindicator\'s shield needs a shield to channel into.'),
           ('Phylactery of positive channeling', 'More channel dice: more shield AC and healing.'),
           ('Wand of cure light wounds', 'Empowered, then maximized on yourself by faith healing.')],
    weak=['Three of ten levels add no spells, and the fighter dip costs two more: caster level 15 at 20th.',
          'Stigmata bleeds you every round it runs.',
          'The shield bonus ends at the first hit, so recharge it often.'],
    eitr='Nothing in the vindicator\'s entry changes. Weapon Focus and Improved Critical now cover the whole blades group; Shield Focus also gives +4 AC against ranged weapons.',
    ask=[],
)

EITR_INTRO = ('EitR does not touch the holy vindicator: Alignment Channel and Channel Smite are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'Channel feats']

FAQS = [
    ('What "struck in combat" means for vindicator\'s shield',
     'The bonus lasts until an opponent makes a successful attack roll against your AC. Effects with no attack roll, such as magic missile or fireball, do not end it.',
     ["Vindicator's Shield"]),
]

ASK = [
    ('pal', 'Paladin channeling as channel energy',
     'A paladin\'s channel positive energy is not named "channel energy". Agree whether it meets the vindicator\'s requirement and Alignment Channel\'s '
     'prerequisite; if it does, a paladin 5 enters at 6th, a level before anyone else.'),
    ('orc', 'Oracle channel revelations',
     'An oracle with a channel revelation (Life mystery) has channel energy in effect. Agree that it counts before planning an oracle vindicator.'),
]
TRAPS = [
    ['Vindicator levels advance cleric domains', 'Only spells per day, spells known and caster level; domain powers stall.'],
    ['Faith healing empowers cure spells on allies', 'Only on yourself; a mass cure empowers only your own healing.'],
    ['Stigmata\'s bleed can be healed', 'Curative magic does not stop it; you end it by will.'],
    ['Divine wrath is free', 'It uses a prepared 1st-level spell or slot, and your immediate action.'],
]
