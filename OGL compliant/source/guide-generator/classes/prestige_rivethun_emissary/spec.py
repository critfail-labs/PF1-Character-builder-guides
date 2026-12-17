"""Hidden Name 90 Emissary: content. Rules from builder-ref text (Adventurer's Guide pg. 164)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Name 90 Emissary', 'prestige_rivethun_emissary', '1.0', 'leaf'
TAGLINE = 'a short guide to the Hidden Name 90 Emissary prestige class, the dwarven spirit-speaker and her animus, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Hidden Name 90 Emissary is a d8, 3/4 BAB spirit-speaker with good Will and 4 + Int skills. It keeps spellcasting at seven of ten '
        'levels and, for a shaman, keeps the spirit, spirit magic and hexes rising too, because its levels stack with shaman levels for them. '
        'It strengthens your spirit animal (eidolon evolutions) or gives a familiar a spirit, summons an animus through it (summon monster IV '
        'rising to VIII, up to three a day), lets you use Wisdom in place of Strength, Dexterity or Constitution on a roll, and adds calm spirit. '
        'Entry needs Iron Will, Spirit Beacon, 5 ranks in Diplomacy and Knowledge (religion), and a familiar or spirit animal.')

GLANCE = [
    ('Role', 'Shaman (or witch or wizard) who wants big summons through a spirit animal and Wisdom on physical rolls.'),
    ('Best way in', 'Shaman 5 (enter at 6th): both skills are class skills, and spirit, spirit magic and hexes keep rising.'),
    ('Strengths', 'For a shaman, only three caster levels are lost and spirit and hexes keep rising; animus summons up to summon monster VIII three times a day; manifest will puts Wisdom on Fortitude or Reflex saves.'),
    ('Weaknesses', 'Three caster levels lost; one animus at a time; Spirit Beacon is a weak feat; non-shamans lose all their class features for ten levels.'),
]
BOTTOM = ('A strong pick for a shaman: enter at 6th, keep your [[Spirit Bond|spirit and hexes]] rising, and call an [[Animus]] two or three '
          'times a day. Other familiar classes lose more and gain less.')

HOW = {
    'Feats': 'Iron Will and Spirit Beacon (Wis 15, Iron Will): two feats.',
    'Skills': 'Diplomacy 5 ranks and Knowledge (religion) 5 ranks: 5th level at the earliest.',
    'Special': 'A familiar or a spirit animal: a shaman, witch or wizard has one from 1st level.',
}
ENTRY = dict(ranks={'Diplomacy': 5, 'Knowledge (religion)': 5}, feats=['Iron Will', 'Spirit Beacon'],
             features=[('Familiar or spirit animal', {'Shaman': 1, 'Witch': 1, 'Wizard': 1})])

ROUTES = [
    dict(name='Shaman 5', how='Both skills are class skills; spirit, spirit magic and hexes stack with emissary levels.', sequence=[['Shaman', 5]]),
    dict(name='Witch 5', how='Patron familiar from 1st; both skills are cross-class; hexes stall.', sequence=[['Witch', 5]]),
    dict(name='Wizard 5', how='Choose a familiar as your arcane bond; Knowledge (religion) is a class skill, Diplomacy cross-class.', sequence=[['Wizard', 5]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. +1 level of spellcasting at levels 2, 3, 4, 6, 7, 8 and 10 (not 1st, 5th or 9th). '
                  'd8, 3/4 BAB, good Will, 4 + Int skills.')
FEATURES = '''
5 | Spirit Bond | Emissary levels stack with shaman levels for your spirit, spirit magic, hexes and level-based hex effects; a non-shaman gains one spirit\'s spirit ability (greater at 8th). | db=Spirit Bond (Su)
4 | Animus | At 2nd, summon one creature through your spirit animal as summon monster IV, once a day; V and twice a day at 4th, VI at 6th, VII and three a day at 8th, VIII at 10th. | db=Animus (Sp)
4 | Manifest Will | At 3rd, an immediate action uses your Wisdom modifier for Str, Dex or Con on one check, attack or save, Cha + half level times a day; a second ability at 6th, all three at 9th. | db=Manifest Will (Su)
3 | Spirit Animal | A shaman\'s spirit animal gets 2 eidolon evolution points (3 at 5th, with a longer list); a familiar gains one spirit\'s spirit animal ability. | db=Spirit Animal (Ex)
2 | Spirit Conduit | At 5th, each animus gets Augment Summoning; at 7th, your spirit animal can return beside you; at 10th, a yes-or-no question as commune. | db=Spirit Conduit (Su)
2 | Parley | At 5th, calm spirit three times a day at character level; also corporeal undead and outsiders at 6th, fey at 7th. | db=Parley (Sp)
1 | Sixth Sense | Detect undead (and fey from 2nd, outsiders from 3rd) a number of times a day equal to class level. | db=Sixth Sense (Sp)
'''

FEEDERS = '''
5 | Shaman | Both skills fit; spirit, spirit magic and hexes keep rising; the spirit animal gains evolutions.
3 | Witch | The familiar gains a spirit ability, but hexes and patron stall and both skills are cross-class.
2 | Wizard | A familiar bond qualifies; school powers and bonus feats stall; Wisdom is rarely your best score.
'''

PATH_ROUTE = 'Shaman 5'
PATH = dict(
    name='Speaker for the spirits', rating=4, tags=['casting', 'summoning', 'support'],
    pitch='A human shaman 5 who enters at 6th, takes all ten emissary levels while her spirit and hexes keep rising, and finishes as a shaman.',
    online='Online at 6th (spirit animal evolutions); animus at 7th; manifest will at 8th; two animus a day at 9th; spirit conduit at 10th; three a day at 13th; summon monster VIII at 15th.',
    round='Call an animus in place of your spirit animal and cast or hex while it fights; manifest will on the Fortitude or Reflex save that matters.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Shaman 5, Hidden Name 90 Emissary 10, shaman 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Shaman', 5], ['Hidden Name 90 Emissary', 10], ['Shaman', 5]],
    multiclass='Shaman to 5, all ten emissary levels, then shaman.',
    levels=[
        (1, 'Shaman 1: Iron Will, Spirit Beacon (human).'),
        (3, 'Shaman 3: Improved Initiative.'),
        (5, 'Shaman 5: Toughness. 5 ranks each in Diplomacy and Knowledge (religion).'),
        (6, 'Emissary 1: spirit animal evolutions, spirit bond, sixth sense.'),
        (7, 'Emissary 2: Combat Casting. Animus (summon monster IV).'),
        (8, 'Emissary 3: manifest will (Con).'),
        (9, 'Emissary 4: Extend Spell. Animus (summon monster V, 2/day).'),
        (10, 'Emissary 5: parley, spirit conduit (augment).'),
        (11, 'Emissary 6: Quicken Spell. Animus (summon monster VI), manifest will (Dex).'),
        (13, 'Emissary 8: Spell Penetration. Animus (summon monster VII, 3/day).'),
        (15, 'Emissary 10: Greater Spell Penetration. Animus (summon monster VIII), spirit conduit (commune).'),
        (17, 'Shaman 7: Lightning Reflexes.'),
        (19, 'Shaman 9: Great Fortitude.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells, hexes and manifest will.'),
           ('Cloak of resistance', 'Saves.'),
           ('Amulet of natural armor', 'AC for a light-armored caster.')],
    weak=['Three caster levels lost.',
          'Only one animus at a time.',
          'Spirit Beacon is a weak entry feat.'],
    eitr='',
    ask=[1],
)

EITR_INTRO = ('Neither entry feat, Iron Will nor Spirit Beacon, is removed or changed by EitR, so entry is the same. The sample build\'s '
              'feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('animus', 'The animus and evolutions',
     'Animus and spirit animal use summon monster and eidolon evolution rules in unusual ways. Agree with your GM which creatures an animus may be, how long it lasts (1 round per caster level), and which evolutions the spirit animal may buy.'),
]
TRAPS = [
    ['Animus summons several creatures', 'Only one creature at a time, though it may come from a lower list.'],
    ['Spirit bond advances a shaman\'s wandering spirit', 'It does not affect the wandering spirit.'],
    ['Manifest will replaces the score', 'Only the modifier, on one roll, as an immediate action.'],
    ['Emissary levels add casting at every level', 'Only at 2nd to 4th, 6th to 8th and 10th: seven of ten.'],
]
