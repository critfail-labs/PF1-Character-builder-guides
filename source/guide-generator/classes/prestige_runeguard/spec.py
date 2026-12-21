"""Runeguard: content. Rules from builder-ref text (Paths of the Righteous pg. 22)."""

NAME, PACKAGE, VERSION, MOTIF = 'Runeguard', 'prestige_runeguard', '1.0', 'book'
TAGLINE = 'a short guide to the Runeguard prestige class, the caster of Hidden Sin Empire\'s virtuous runes, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Runeguard is a d6, 1/2 BAB caster with good Will and 2 + Int skills that keeps spellcasting at nine of ten levels. It adds every '
        'glyph and symbol spell to its list, +1 and later +2 to their DCs (and to language-dependent spells), and the seven virtuous runes: '
        'swift-action metamagic (zeal), spell slots spent as insight bonuses (generosity and humility), handing an abjuration spell to an ally '
        '(charity), a status link (love), negative energy immunity (temperance) and doubled treat deadly wounds (kindness). At 10th it casts '
        'permanency once a day. Entry needs a good worshipper of Soralyon with Scribe Scroll, 5 ranks in Linguistics and Spellcraft, '
        'Hidden Sin Empire and 3rd-level spells.')

GLANCE = [
    ('Role', 'Good wizard or cleric who wants glyph and symbol spells, free metamagic on demand and party buffs from spell slots.'),
    ('Best way in', 'Wizard 5 (enter at 6th): Scribe Scroll is free, and both skills are class skills.'),
    ('Strengths', 'Casting at 9 of 10 levels; every glyph and symbol spell on your list at +1 or +2 DC; zeal adds a +1-level metamagic feat as a swift action; generosity turns spare slots into ally bonuses; permanency once a day.'),
    ('Weaknesses', 'Runeguard 1st level adds no casting; d6 and 1/2 BAB; virtuous runes are standard actions that provoke, except where noted; good worshippers of Soralyon only.'),
]
BOTTOM = ('A strong pick for a good wizard: lose one caster level, gain every glyph and symbol spell and the [[Virtuous Rune|virtuous runes]], '
          'and at 10th make a buff permanent with [[Hidden Star Rune Rune Mastery]].')

HOW = {
    'Alignment': 'Lawful good, neutral good or chaotic good.',
    'Deity': 'Worship Soralyon ({{label:ask}} #{faith}).',
    'Skills': 'Linguistics 5 ranks and Spellcraft 5 ranks: 5th level at the earliest.',
    'Feats': 'Scribe Scroll: a wizard has it free at 1st.',
    'Language': 'Hidden Sin Empire: one rank of Linguistics or an Intelligence bonus language.',
    'Spells': '3rd-level spells of any kind: wizard or cleric 5, sorcerer or arcanist 6.',
}
ENTRY = dict(ranks={'Linguistics': 5, 'Spellcraft': 5}, spell={'any': 3}, feats=['Scribe Scroll'],
             other=['good alignment', 'worship Soralyon', 'speak Hidden Sin Empire'])

ROUTES = [
    dict(name='Wizard 5', how='Scribe Scroll is free; Linguistics and Spellcraft are class skills.', sequence=[['Wizard', 5]], free_feats=1),
    dict(name='Cleric 5', how='Linguistics and Spellcraft are class skills; Scribe Scroll costs a feat.', sequence=[['Cleric', 5]]),
    dict(name='Arcanist 6', how='Linguistics and Spellcraft are class skills; exploits stall.', sequence=[['Arcanist', 6]]),
    dict(name='Sorcerer 6', how='Spellcraft is a class skill, Linguistics cross-class; bloodline powers stall.', sequence=[['Sorcerer', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. +1 level of spellcasting at levels 2 to 10. d6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Virtuous Rune | One rune at 1st, more at 2nd, 4th, 5th, 6th, 8th and 9th (all seven by 9th), used class level times a day in all: zeal (swift-action metamagic and concentration bonus), generosity and humility (a spell slot becomes an insight bonus), charity (give an ally an abjuration spell), love (status link), temperance (negative energy immunity), kindness (double treat deadly wounds). | db=Virtuous Rune (Su)
3 | Rune Magic | Every spell with glyph or symbol in its name joins your class list. | db=Rune Magic
3 | Hidden Star Rune Rune Mastery | At 10th, permanency once a day as a spell-like ability; you still need the spell to make permanent, and only one such effect lasts. | db=Hidden Star Rune Rune Mastery (Su)
2 | Rune Focus | At 3rd, +1 DC for glyph, symbol and language-dependent spells; +2 at 7th; stacks with Spell Focus. | db=Rune Focus
'''

FEEDERS = '''
4 | Wizard | Scribe Scroll is free, both skills fit, and the symbol spells join a full arcane list.
4 | Cleric | Both skills fit; glyph of warding and the symbols are already cleric spells, so rune focus is pure gain.
3 | Arcanist | Both skills fit; zeal and generosity work well with flexible slots.
2 | Sorcerer | Glyph and symbol spells must still be spells known; Linguistics is cross-class.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Keeper of the seven virtues', rating=4, tags=['casting', 'support'],
    pitch='A human wizard 5 who enters at 6th, takes all ten runeguard levels for the runes and symbol spells, and finishes as a wizard.',
    online='Online at 6th (glyph and symbol spells on your list, rune of zeal); rune focus at 8th; all seven runes at 14th; permanency at 15th.',
    round='Swift-action zeal to add a +1-level metamagic feat (Extend Spell) to a key spell; generosity to turn a spare low slot into an ally\'s attack or AC bonus.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 14, Cha 12.'),
           ('Classes', 'Wizard 5, Runeguard 10, wizard 5.'),
           ('Alignment', 'Neutral good, worshipping Soralyon.')],
    sequence=[['Wizard', 5], ['Runeguard', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten runeguard levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (abjuration), Improved Initiative (human); Scribe Scroll (bonus) from wizard. Hidden Sin Empire as a bonus language.'),
        (3, 'Wizard 3: Extend Spell.'),
        (5, 'Wizard 5: Toughness; Empower Spell (bonus) from wizard. 5 ranks each in Linguistics and Spellcraft.'),
        (6, 'Runeguard 1: rune magic; virtuous rune (zeal).'),
        (7, 'Runeguard 2: Spell Penetration. Virtuous rune (generosity).'),
        (8, 'Runeguard 3: rune focus +1.'),
        (9, 'Runeguard 4: Greater Spell Penetration. Virtuous rune (temperance).'),
        (10, 'Runeguard 5: virtuous rune (humility).'),
        (11, 'Runeguard 6: Quicken Spell. Virtuous rune (charity).'),
        (12, 'Runeguard 7: rune focus +2.'),
        (13, 'Runeguard 8: Iron Will. Virtuous rune (love).'),
        (14, 'Runeguard 9: virtuous rune (kindness).'),
        (15, 'Runeguard 10: Heighten Spell. Hidden Star Rune rune mastery.'),
        (17, 'Wizard 7: Lightning Reflexes.'),
        (19, 'Wizard 9: Maximize Spell.'),
        (20, 'Wizard 10: Persistent Spell (bonus) from wizard.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and bonus spells.'),
           ('Pearl of power', 'More slots for generosity and humility.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Runeguard 1st level adds no casting.',
          'Most runes are standard actions that provoke.',
          'Rune uses are shared: class level a day in all.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('The one entry feat, Scribe Scroll, is unchanged by EitR, so entry is the same. The sample build\'s caster feats read the same in EitR.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build']

ASK = [
    ('faith', 'Worshipping Soralyon',
     'Entry needs a good worshipper of Soralyon. This guide does not describe Soralyon; agree with your GM what the faith expects of you.'),
    ('zeal', 'The rune of zeal',
     'Zeal lets you add any metamagic feat you know "provided the metamagic feat only uses up a spell slot 1 level higher". Agree with your GM whether that means the spell is cast in its normal slot (free metamagic) or still uses the higher slot; this guide assumes the normal slot, which is the reason to take it.'),
]
TRAPS = [
    ['Each virtuous rune can be used class level times a day', 'All runes together share class level uses a day.'],
    ['Hidden Star Rune rune mastery makes several spells permanent', 'Only one effect at a time; a new one ends the old.'],
    ['Charity can pass any spell', 'Only an abjuration spell, of a level no higher than your runeguard level minus 1.'],
    ['Rune magic teaches you the symbol spells', 'They join your class list; you still learn or prepare them as normal.'],
]
