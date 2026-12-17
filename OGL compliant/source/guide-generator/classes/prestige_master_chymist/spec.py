"""Master Chymist: content. Rules from classes/prestige.md (builder-ref text, APG pg. 267) and its official FAQ text."""

NAME, PACKAGE, VERSION, MOTIF = 'Master Chymist', 'prestige_master_chymist', '1.1', 'book'
PREVIOUS = '1.0 (rules review: sample 7th-level feat, Ask item for claw feats)'
TAGLINE = 'a short guide to the master chymist prestige class, the alchemist\'s monstrous alter ego, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The master chymist is the mutagen alchemist\'s prestige class: full BAB, d10, seven of ten levels of extracts, bombs that keep growing, '
        'and a mutagenic form you can take several times a day without drinking anything, which gains advanced mutagens and extra damage. '
        'The price is a second personality with its own alignment, discoveries that stop, and the risk of changing against your will.')

GLANCE = [
    ('Role', 'Melee bruiser in mutagenic form, with bombs and extracts as backup: a Mr. Hyde to the alchemist\'s Dr. Jekyll.'),
    ('Best way in', 'Alchemist 7 (enter at 8th): 3rd-level extracts at 7th, and feral or infuse mutagen as a discovery by then.'),
    ('Strengths', 'Full BAB and d10; bombs and extracts keep advancing; mutate several times a day; strong advanced mutagens (greater and grand mutagen, restoring change); brutality damage.'),
    ('Weaknesses', 'No discoveries from 8th to 17th; Ref and Fort only; the forced change on a critical or a failed Fort save; an alter ego with a different alignment.'),
]
BOTTOM = ('A strong finish for a mutagen alchemist who wants to fight in melee. Enter at 8th as an alchemist 7, use [[Mutate]] so your mutagen is always '
          'ready, and take greater and grand mutagen through [[Advanced Mutagen]]. Agree with your GM how the alter ego is played.')

HOW = {
    'Spells': 'Able to create 3rd-level extracts: alchemist 7th.',
    'Special': 'The mutagen class feature (alchemist 1st) and either the feral mutagen or infuse mutagen discovery (both open at 2nd). '
               'Archetypes that replace the mutagen do not qualify; ask about investigator or other mutagen sources ({{label:ask}} #{mut}).',
}
ENTRY = dict(spell={'any': 3}, features=[('Mutagen', {'Alchemist': 1}), ('Feral or infuse mutagen discovery', {'Alchemist': 2})])

ROUTES = [
    dict(name='Alchemist 7', how='3rd-level extracts at 7th, with feral mutagen or infuse mutagen as one of three discoveries. The only common route.',
         sequence=[['Alchemist', 7]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Extracts per day: +1 alchemist level at 2nd, 3rd, 5th, 6th, 7th, 9th and 10th; none at 1st, '
                  '4th or 8th. Mutagenic form (1st): your alter ego has its own personality and an alignment different from yours, and only affects you while you are in it.')
FEATURES = '''
5 | Mutate | Take your mutagenic form 2/day without drinking (3 at 5th, 4 at 8th, 5 at 10th); alchemist and chymist levels add for its duration. A critical hit or failed Fort save can force the change (DC 25 Will). | db=Mutate (Su)
5 | Advanced Mutagen | Five, at 2nd, 4th, 6th, 8th and 10th. Best: greater mutagen (effective alchemist level 12), grand mutagen (16), restoring change, furious mutagen (11, with feral), dual mind (10), nimble or burly, extended mutagen. | db=Advanced Mutagen (Su)
4 | Bomb-Thrower | Alchemist and chymist levels add for bomb damage, so bombs never stall. | db=Bomb-Thrower (Ex)
3 | Brutality | In mutagenic form, +2 damage with simple weapons and natural attacks at 3rd, +4 at 7th, +6 at 9th. | db=Brutality (Ex)
'''

FEEDERS = '''
5 | Alchemist | The only class with the mutagen and the discoveries; mutagen-focused archetypes fit best.
'''

PATH_ROUTE = 'Alchemist 7'
PATH = dict(
    name='Feral brute', rating=4, tags=['melee', 'bombs'],
    pitch='A human alchemist 7 who takes feral mutagen at 2nd, enters at 8th, and fights with claws and bite in mutagenic form.',
    online='Online at 2nd (feral mutagen); enters at 8th; furious mutagen at 11th; greater mutagen at 13th; grand mutagen at 17th.',
    round='Mutate before or at the start of a fight; full attack with claws and bite; throw a bomb at foes you cannot reach.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 16, Dex 14, Con 14, Int 16 (14 + 2), Wis 10, Cha 10.'),
           ('Classes', 'Alchemist 7, master chymist 10, alchemist 3.'),
           ('Gear', 'Mithral chain shirt or another light armor; amulet of mighty fists for the natural attacks.')],
    sequence=[['Alchemist', 7], ['Master Chymist', 10], ['Alchemist', 3]],
    multiclass='Alchemist to 7, all ten chymist levels, then alchemist.',
    levels=[
        (1, 'Alchemist 1: Improved Initiative, Toughness (human). Bombs, mutagen.'),
        (2, 'Alchemist 2: discovery: feral mutagen.'),
        (3, 'Alchemist 3: Iron Will.'),
        (4, 'Alchemist 4: discovery: infuse mutagen.'),
        (5, 'Alchemist 5: Dodge.'),
        (7, 'Alchemist 7: Improved Iron Will. 3rd-level extracts.'),
        (8, 'Master chymist 1: mutagenic form, mutate 2/day.'),
        (9, 'Master chymist 2: Weapon Focus (claw). Advanced mutagen: restoring change.'),
        (11, 'Master chymist 4: Lightning Reflexes. Advanced mutagen: furious mutagen.'),
        (13, 'Master chymist 6: Lunge. Advanced mutagen: greater mutagen.'),
        (15, 'Master chymist 8: Combat Reflexes. Advanced mutagen: dual mind.'),
        (17, 'Master chymist 10: Critical Focus. Advanced mutagen: grand mutagen.'),
        (19, 'Alchemist 9: Improved Critical (claw).'),
        (20, 'Alchemist 10: discovery. 6th-level extracts.'),
    ],
    items=[('Amulet of mighty fists', 'Enhancement for claws and bite.'),
           ('Headband of vast intelligence', 'Bombs, extracts and advanced mutagen DCs.'),
           ('Cloak of resistance', 'Your Will save is poor, and failed Fort saves can force a change.')],
    weak=['No discoveries for ten levels.',
          'Poor Will save, in a class whose alter ego can be forced out.',
          'Mutagenic form penalizes a mental score for its duration.'],
    eitr='Nothing in the chymist\'s entry changes. The alchemist\'s 1st-level Throw Anything bonus feat no longer exists under EitR ({{label:ask}} #{throw}); '
         'Weapon Focus and Improved Critical apply to natural attacks as a group.',
    ask=[3, 4],
)

EITR_INTRO = ('EitR does not touch the master chymist, but it removes a feat the alchemist gets at 1st level.')
EITR_EXTRA = [
    ['Throw Anything (alchemist 1st-level bonus feat)', 'Removed and absorbed into Catch Off-Guard; EitR has no alchemist errata.',
     'The alchemist\'s Int to splash damage is part of its own feature, so bombs are unaffected ({{label:ask}} #{throw}).', 'Table 2-2'],
]
EITR_NOT = ['Entry requirements', 'Class features', 'Bomb damage']

FAQS = [
    ('Dual mind uses a mutate', 'Yes: making the second save and changing form spends a daily use of mutate; with none left, dual mind does not work.', ['Advanced Mutagen']),
    ('A forced change when you cannot take a standard action',
     'You still change: use whatever actions you have on your next turn (a move action if nauseated, a swift action if that is all you have). If helpless, '
     'the change happens on the first turn you can act.', ['Mutate']),
]

ASK = [
    ('mut', 'Other mutagen sources',
     'Only the mutagen class feature plus feral or infuse mutagen qualifies as written. Agree whether an investigator, an archetype, or a feat that grants a '
     'mutagen counts before you plan on it.'),
    ('ego', 'Playing the alter ego',
     'Your mutagenic form has its own alignment and personality, chosen by you but different from yours. Agree how the GM will handle its choices and '
     'alignment-based effects.'),
    ('throw', 'Throw Anything under EitR',
     'EitR removes Throw Anything (absorbed into Catch Off-Guard) and has no alchemist errata. Agree whether an alchemist gets Catch Off-Guard in its place.'),
    ('claws', 'Feats for claws you have only when mutated',
     'Feral mutagen claws and bite exist only in mutagenic form. Agree that Weapon Focus and Improved Critical (claw) can be taken for them, as the sample does at 9th and 19th.'),
]
TRAPS = [
    ['Bomb-thrower adds bombs per day', 'It adds chymist levels to bomb damage only; bombs per day still use your alchemist level.'],
    ['Mutate is a free transformation', 'It is a use per day, and it can be forced on you after a critical hit or a failed Fort save.'],
    ['Chymist levels count for discoveries', 'No new discoveries; only advanced mutagen and effective alchemist level for the mutagen and extracts.'],
    ['Brutality works with any weapon', 'Only simple weapons and natural attacks, and only in mutagenic form.'],
]
