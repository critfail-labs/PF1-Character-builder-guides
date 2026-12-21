"""Brewkeeper: content. Rules from classes/prestige.md (builder-ref text, Paths of the Righteous)."""

NAME, PACKAGE, VERSION, MOTIF = 'Brewkeeper', 'prestige_brewkeeper', '1.1', 'book'
TAGLINE = 'a short guide to the Brewkeeper prestige class, the holy brewer of potions and draughts, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Brewkeeper turns prepared spells and extracts into draughts anyone can drink, spends brew points to add metamagic to them, and '
        'adds conditions to splash weapons and touch spells. It keeps nine of ten levels of casting, uses its own caster level for any potion, '
        'and at 10th makes draughts as part of casting. It is a good support and potion class for a good-aligned alchemist or divine caster.')

GLANCE = [
    ('Role', 'Potion support: draughts for the party, metamagic on the fly, and debuffs on bombs and touch spells.'),
    ('Best way in', 'Alchemist 5 (enter at 6th): Brew Potion is free at 1st and 2nd-level extracts come at 4th; the 5 ranks of Craft (alchemy) set the timing. A cleric 5 also enters at 6th.'),
    ('Strengths', 'Draughts of any potion-eligible spell, no level limit; brew points add Extend, Empower or Maximize without a higher slot; potions at your caster level; bombs that trip, entangle, daze or nauseate.'),
    ('Weaknesses', 'No spell level at 1st; an alchemist\'s bombs and discoveries stall for ten levels; NG or CG only, and must worship one god; draughts still use up their slots.'),
]
BOTTOM = ('A solid pick for a good-aligned alchemist or cleric who likes to buff the party. Enter at 6th as an alchemist 5, hand out '
          '[[Distilled Spells]] draughts before fights, extend them with [[Helpful Homebrew]], and add [[Harmful Homebrew]] to every bomb.')

HOW = {
    'Alignment': 'Neutral good or chaotic good.',
    'Deity': 'Must worship Hidden Ale God.',
    'Skills': 'Craft (alchemy) or Profession (brewer), 5 ranks: the earliest is 5th level.',
    'Feats': 'Brew Potion: an alchemist gets it free at 1st; others need caster level 3rd.',
    'Spells': 'Cast 2nd-level spells or prepare 2nd-level extracts: cleric 3rd, alchemist, bard or inquisitor 4th.',
}
ENTRY = dict(ranks={'Craft (alchemy)': 5}, feats=['Brew Potion'], spell={'any': 2},
             other=['neutral good or chaotic good', 'worships the class\'s god'])

ROUTES = [
    dict(name='Alchemist 5', how='Brew Potion free at 1st, 2nd-level extracts at 4th, Craft (alchemy) is a class skill. The standard route.', sequence=[['Alchemist', 5]], bonus_feats={1: 1}),
    dict(name='Cleric 5', how='2nd-level spells at 3rd and Brew Potion at 3rd or 5th; the skill ranks set the timing.', sequence=[['Cleric', 5]]),
    dict(name='Bard 5', how='2nd-level spells at 4th; Craft is a class skill. Bardic performance stalls.', sequence=[['Bard', 5]]),
    dict(name='Inquisitor 5', how='2nd-level spells at 4th; Craft (alchemy) is a class skill. Judgments stall.', sequence=[['Inquisitor', 5]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of a spellcasting class at 2nd to 10th, none at 1st; an alchemist '
                  'may advance extracts. Brew reservoir (2nd): 3 + your class level brew points a day, spent on homebrews; one homebrew at a time '
                  'until 5th.')
FEATURES = '''
5 | Distilled Spells | At 1st, spend 1 minute to turn a prepared spell, extract or unused slot into a draught anyone can drink, for any spell that could be a potion or oil, of any level. It lasts 24 hours and holds its slot until used or expired. An alchemist\'s extracts work as if infused. | db=Distilled Spells (Su)
4 | Helpful Homebrew | At 2nd and every 2 levels, choose a metamagic effect: Extend or Tenacious at 2nd, Empower, Fleeting or Silent at 4th, Maximize at 6th. A swift action and brew points equal to the level increase apply it to a spell, extract or draught, with no higher slot. | db=Helpful Homebrew (Su)
4 | Harmful Homebrew | At 3rd, 1 brew point as a swift action when a splash weapon or touch spell hits: Fortitude save or entangled, fatigued or prone; sickened 1 round on a save. Dazed, confused or staggered at 6th, nauseated or exhausted at 9th. Bombs count. | db=Harmful Homebrew (Su)
4 | Potion Master | At 3rd, a move action to drink or give a potion with your own caster level instead of the potion\'s, and with a helpful homebrew. Cheap low-level potions scale with you. | db=Potion Master (Ex)
4 | True Brewkeeper | At 10th, make a draught as part of casting or drawing an extract, and apply three homebrews at once; faithful drinker covers all saves. | db=True Brewkeeper (Su)
3 | Brew Specialization | At 5th, apply two homebrews with one swift action, paying for both. | db=Brew Specialization (Su)
2 | Brew Reservoir | At 2nd, the 3 + class level brew points that fuel homebrews, refilled when you prepare. | db=Brew Reservoir (Su)
2 | Quick Brewing | At 7th, make a draught as a full-round action instead of 1 minute. | db=Quick Brewing (Su)
2 | Faithful Drinker | +2 sacred on Will saves for 1 round after you drink a potion, elixir, mutagen or draught. | db=Faithful Drinker (Ex)
'''

FEEDERS = '''
4 | Alchemist | Enters at 6th; bombs take harmful homebrews and extracts become draughts for the party. Bombs and discoveries stall.
4 | Cleric | Enters at 6th; buff spells as draughts and potions at full caster level. Channel energy stalls.
3 | Inquisitor | Enters at 6th; judgments and bane stall, but buffs and potions keep coming.
3 | Bard | Enters at 6th; good buffs to distill, but bardic performance stalls.
2 | Oracle | Enters at 6th or later; few spells known to distill.
'''

PATH_ROUTE = 'Alchemist 5'
PATH = dict(
    name='Holy bombardier', rating=3, tags=['support', 'ranged'],
    pitch='A human alchemist 5 who enters at 6th, throws bombs that knock foes prone or daze them, and hands out draughts before every fight.',
    online='Online at 6th (distilled spells); harmful homebrew at 8th; two homebrews per bomb at 10th; dazing bombs at 11th; true brewkeeper at 15th.',
    round='Before the fight, hand out draughts and extend them. In it, throw a bomb and spend 1 brew point to knock the target prone or daze it.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 8.'),
           ('Classes', 'Alchemist 5, Brewkeeper 10, alchemist 5.'),
           ('Alignment', 'Neutral good or chaotic good, and the class\'s god.')],
    sequence=[['Alchemist', 5], ['Brewkeeper', 10], ['Alchemist', 5]],
    multiclass='Alchemist to 5, all ten brewkeeper levels, then alchemist.',
    levels=[
        (1, 'Alchemist 1: Point-Blank Shot, Precise Shot (human), Brew Potion (bonus). Bombs.'),
        (3, 'Alchemist 3: Rapid Shot.'),
        (5, 'Alchemist 5: Extra Bombs. Five ranks of Craft (alchemy).'),
        (6, 'Brewkeeper 1: distilled spells, faithful drinker.'),
        (7, 'Brewkeeper 2: Improved Initiative. Brew reservoir; Extend homebrew.'),
        (8, 'Brewkeeper 3: harmful homebrew (prone); potion master.'),
        (9, 'Brewkeeper 4: Toughness. Empower homebrew.'),
        (10, 'Brewkeeper 5: brew specialization.'),
        (11, 'Brewkeeper 6: Iron Will. Maximize homebrew; dazed homebrew.'),
        (13, 'Brewkeeper 8: Lightning Reflexes.'),
        (15, 'Brewkeeper 10: Great Fortitude. True brewkeeper.'),
        (17, 'Alchemist 7: Extra Discovery.'),
        (19, 'Alchemist 9: Skill Focus (Craft (alchemy)).'),
        (20, 'Alchemist 10: 6th-level extracts.'),
    ],
    items=[('Belt of incredible dexterity', 'Bomb attacks and AC.'),
           ('A bandolier of cheap potions', 'Potion master raises them to your caster level.'),
           ('Headband of vast intelligence', 'Bombs, extracts and the homebrew save DC.')],
    weak=['Bombs and discoveries stall at alchemist 5 for ten levels.',
          'Draughts hold their slots until drunk or expired.',
          'Brew points run out on long days.'],
    eitr='Under EitR, Precise Shot has no prerequisite and Point-Blank Shot and Rapid Shot need it; the 1st-level picks are legal either way.',
    ask=[1],
)

EITR_INTRO = ('Brew Potion is unchanged by EitR, and no class feature names a changed feat. Only the sample build\'s archery feats change.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features']

ASK = [
    ('personal', 'Distilling personal-range extracts',
     'Spells must qualify to be made as a potion, but extracts are distilled "as if enhanced by the infusion discovery". Agree whether personal-range formulae can be distilled for allies.'),
    ('deity', 'Worship and conduct',
     'The class needs a specific god. Agree with your GM what that worship asks of you in play.'),
]
TRAPS = [
    ['Draughts are free spells', 'A draught holds its spell slot until it is drunk or expires after 24 hours.'],
    ['Helpful homebrew raises the slot', 'It costs brew points equal to the level increase, not a higher slot.'],
    ['A save blocks harmful homebrew', 'A target that saves is still sickened for 1 round.'],
    ['Potion master is free', 'It is a move action to drink or administer the potion.'],
]
