"""Demoniac: content. Rules from classes/prestige.md (builder-ref text, Book of the Damned; first printed for 3.5)."""

NAME, PACKAGE, VERSION, MOTIF = 'Demoniac', 'prestige_demoniac', '1.0', 'book'
TAGLINE = 'a short guide to the Demoniac prestige class, the caster who bargains with a demon lord, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('[3.5e-era, reprinted] The Demoniac is a chaotic evil caster sworn to a demon lord. It keeps nine of ten levels of casting, recasts one '
        'spell a day for free, lets a demonic spirit grant up to +6 to an ability score for a few rounds, summons demons, gains its patron\'s three boons '
        'years early, and at 10th takes a demonic form with DR 10/good and cold iron. It was first printed for 3.5 and reprinted in Book of the Damned. '
        'It only fits an evil campaign, and its boons come from your patron\'s entry, outside this guide.')

GLANCE = [
    ('Role', 'Evil caster with demonic boons, summons and a battle form.'),
    ('Best way in', 'Sorcerer 7 (enter at 8th): 7 ranks in three skills set the timing; two enchantment spells of different levels by 4th. Wizards, clerics and bards also enter at 8th.'),
    ('Strengths', 'Only one caster level lost; demonic mark recasts a spell daily; all three patron boons by 9th instead of at 12, 16 and 20 Hit Dice; summon monster VI and VIII as spell-like abilities; demonic form at 10th.'),
    ('Weaknesses', 'Chaotic evil and a demon lord only; needs a traumatic encounter with a demon; energumen leaves you confused afterward; hard to resurrect; bloodline or school features stall.'),
]
BOTTOM = ('A strong caster class for an evil campaign that allows demon worship, and unplayable in most others. Enter at 8th as a sorcerer 7, '
          'recast your best spell with [[Demonic Mark]], and read your patron\'s boons with your GM before choosing evangelist, exalted or sentinel.')

HOW = {
    'Alignment': 'Chaotic evil.',
    'Feats': 'Fiendish Obedience (Knowledge (religion) 3 ranks, worship of a fiend) and Iron Will: two feats.',
    'Skills': 'Intimidate, Knowledge (planes) and Spellcraft, 7 ranks each: 7th level at the earliest.',
    'Language': 'Abyssal: an Int bonus language or Linguistics.',
    'Spells': 'Cast enchantment spells of two different levels: 2nd-level spells for most casters.',
    'Special': 'Worship a demon lord or nascent demon lord, and survive a demon\'s attack, ability damage or a day under its control: a story event.',
}
ENTRY = dict(ranks={'Intimidate': 7, 'Knowledge (planes)': 7, 'Spellcraft': 7, 'Knowledge (religion)': 3}, feats=['Fiendish Obedience', 'Iron Will'],
             spell={'any': 2}, other=['chaotic evil', 'speaks Abyssal', 'worships a demon lord', 'traumatized by a demon'])

ROUTES = [
    dict(name='Sorcerer 7', how='Intimidate and Spellcraft are class skills; Charisma helps Intimidate. The abyssal bloodline fits. The standard route.', sequence=[['Sorcerer', 7]]),
    dict(name='Wizard 7', how='Spellcraft and Knowledge (planes) are class skills and Int pays for the ranks; Intimidate is cross-class.', sequence=[['Wizard', 7]]),
    dict(name='Cleric 7', how='Knowledge (planes) and (religion) and Spellcraft are class skills; channel and domains stall.', sequence=[['Cleric', 7]]),
    dict(name='Bard 7', how='Intimidate and Spellcraft are class skills, with many enchantments; performance stalls.', sequence=[['Bard', 7]]),
]

FEATURES_INTRO = ('Proficient with simple weapons and your patron\'s favored weapon. Spells per day: +1 level of a spellcasting class at 2nd to 10th, '
                  'none at 1st. d8, 3/4 BAB, good Fortitude, 2 + Int skills.')
FEATURES = '''
4 | Demonic Mark | Once a day, cast a spell without expending it; the spell gains the chaotic and evil descriptors. | db=Demonic Mark (Ex)
4 | Demonic Boon | Your patron\'s three boons at 3rd, 6th and 9th, in the category you chose (evangelist, exalted or sentinel). Their text is in each patron\'s entry (unverified here). | db=Demonic Boon (Ex, Sp, or Su)
4 | Demonic Form | At 10th, a standard action to become a native demon outsider: DR 10/good and cold iron, acid, cold and fire resistance 10, telepathy 100 ft, and wings, gills or another chosen trait. | db=Demonic Form (Su)
3 | Energumen | At 2nd, once a day as a free action, a demonic spirit gives +2 to one ability for your class level in rounds; +4 with electricity resistance at 5th; +6 with electricity and poison immunity at 7th. Afterward you are confused for as many rounds (DC 25 Will each round to end it). | db=Energumen (Su)
3 | Summon Demon | At 4th, summon monster VI once a day for demons; at 8th, summon monster VIII once a day as well. | db=Summon Demon (Sp)
2 | Obedience | A daily obedience to your demon lord; choose evangelist, exalted or sentinel at 1st. Missing it costs the class\'s abilities, including the casting it advanced. | db=Obedience (Ex)
1 | Damned | When you die, your soul goes to the Abyss; resurrection needs a caster level check (DC 10 + your level). | db=Damned (Ex)
'''

FEEDERS = '''
4 | Sorcerer | Enters at 8th; Charisma for Intimidate, and the abyssal bloodline fits the theme. Bloodline powers stall.
4 | Cleric | Enters at 8th with Knowledge (religion) for the obedience; channel and domains stall.
3 | Wizard | Enters at 8th; school powers stall; Intimidate is cross-class.
3 | Bard | Enters at 8th with strong enchantments; bardic performance stalls.
'''

PATH_ROUTE = 'Sorcerer 7'
PATH = dict(
    name='Abyssal channeler', rating=3, tags=['casting', 'enchantment'],
    pitch='A human abyssal-bloodline sorcerer 7 who enters at 8th, recasts a spell daily, takes the patron\'s boons early, and finishes as a sorcerer.',
    online='Online at 8th (demonic mark); energumen at 9th; first boon at 10th; summon demon at 11th; demonic form at 17th.',
    round='Cast your strongest enchantment, recast it with demonic mark, and save energumen for the round you need +4 or +6 Charisma.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 19 (17 + 2).'),
           ('Classes', 'Sorcerer 7, Demoniac 10, sorcerer 3.'),
           ('Bloodline', 'Abyssal; Abyssal language from Linguistics or Intelligence.')],
    sequence=[['Sorcerer', 7], ['Demoniac', 10], ['Sorcerer', 3]],
    multiclass='Sorcerer to 7, all ten demoniac levels, then sorcerer.',
    levels=[
        (1, 'Sorcerer 1: Spell Focus (enchantment), Iron Will (human).'),
        (3, 'Sorcerer 3: Fiendish Obedience. 3 ranks of Knowledge (religion).'),
        (5, 'Sorcerer 5: Greater Spell Focus (enchantment).'),
        (7, 'Sorcerer 7: Spell Penetration; Empower Spell (bloodline). 7 ranks each in Intimidate, Knowledge (planes) and Spellcraft.'),
        (8, 'Demoniac 1: demonic mark, obedience (exalted), damned.'),
        (9, 'Demoniac 2: Toughness. Energumen +2.'),
        (10, 'Demoniac 3: first demonic boon.'),
        (11, 'Demoniac 4: Quicken Spell. Summon demon (summon monster VI).'),
        (13, 'Demoniac 6: Persistent Spell. Second boon.'),
        (15, 'Demoniac 8: Greater Spell Penetration. Summon monster VIII.'),
        (16, 'Demoniac 9: third boon.'),
        (17, 'Demoniac 10: Heighten Spell. Demonic form.'),
        (19, 'Sorcerer 9: Improved Initiative.'),
        (20, 'Sorcerer 10: caster level 19; 9th-level arcane spells.'),
    ],
    items=[('Headband of alluring charisma', 'Spell DCs and Intimidate.'),
           ('Cloak of resistance', 'Saves, including the Will save to end energumen\'s confusion.'),
           ('Scroll of protection from chaos', 'Ends energumen early, and its confusion with it.')],
    weak=['Only fits an evil campaign with demon worship.',
          'Energumen leaves you confused unless you end it with protection from chaos or evil.',
          'Bloodline powers stay at 7th-level strength until 18th.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Demoniac: Fiendish Obedience and Iron Will are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('evil', 'An evil character in your campaign',
     'The class is chaotic evil and sworn to a demon lord. Agree with your GM and the group that an evil, demon-worshipping character fits the campaign.'),
    ('boons', 'Your patron\'s obedience and boons',
     'Boons come from your demon lord\'s entry in Book of the Damned or similar books, outside the reference files. Read them with your GM before choosing evangelist, exalted or sentinel.'),
    ('trauma', 'The demonic trauma',
     'Entry needs a demon to drop you below 0 hp, deal 10 ability damage or drain, or control you for a day. Agree how the story provides it.'),
]
TRAPS = [
    ['Demonic mark is a free spell slot', 'Once a day only, and the spell becomes chaotic and evil.'],
    ['Energumen has no cost', 'You are confused afterward for as many rounds as it lasted, with a DC 25 Will save each round to end it.'],
    ['Boons stack with Fiendish Obedience boons', 'The class gives the same three boons earlier; it does not add more.'],
    ['Skipping the obedience only costs the boons', 'It costs all demoniac abilities, including the casting the class advanced.'],
]
