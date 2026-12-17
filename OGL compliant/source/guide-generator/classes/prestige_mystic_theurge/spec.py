"""Mystic Theurge: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 387)."""

NAME, PACKAGE, VERSION, MOTIF = 'Mystic Theurge', 'prestige_mystic_theurge', '1.2', 'book'
PREVIOUS = '1.1 (fourth rules pass: sample build names the wizard 5 bonus feat)'
TAGLINE = 'a short guide to the mystic theurge prestige class, the arcane and divine caster, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The mystic theurge advances an arcane and a divine spellcasting class at the same time, at every level. You get two full spell lists and '
        'twice the spell slots of a single caster at the same level, but both lists run about three levels behind a single-classed caster, so you '
        'reach the strongest spells late.')

GLANCE = [
    ('Role', 'Utility and support caster: every buff, heal and battlefield spell from two lists, with slots to spare.'),
    ('Best way in', 'Wizard 3 / cleric 3 (enter at 7th). Witch, druid or shaman for one half also works at 7th; a sorcerer or oracle half enters later.'),
    ('Strengths', 'Two full spell lists; both advance at all ten levels; combined spells lets either list use the other\'s slots.'),
    ('Weaknesses', 'Both casting stats matter (Int or Cha, and Wis), so save DCs are low; highest spell levels come late (wizard 3 / cleric 3 / '
                   'mystic theurge 10 casts 7th-level spells at 16th); d6 hit dice and half BAB.'),
]
BOTTOM = ('Take it for breadth, not power: a mystic theurge always has the right spell, but rarely the strongest one. Enter at 7th as wizard 3 / cleric 3 and take '
          'all ten levels. Buffs and utility, not save-or-lose spells, suit its low DCs.')

HOW = {
    'Skills': 'Three ranks each in Knowledge (arcana) and Knowledge (religion): both are class skills for a wizard or cleric.',
    'Spells': '2nd-level arcane spells (wizard or witch 3, sorcerer or arcanist 4) and 2nd-level divine spells (cleric, druid or shaman 3, oracle 4).',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 3, 'Knowledge (religion)': 3}, spell={'arcane': 2, 'divine': 2})

ROUTES = [
    dict(name='Wizard 3 / Cleric 3', how='The standard route: both prepared casters reach 2nd-level spells at 3rd.', sequence=[['Wizard', 3], ['Cleric', 3]]),
    dict(name='Witch 3 / Druid 3', how='Same timing; any prepared arcane and prepared divine caster works (shaman too).', sequence=[['Witch', 3], ['Druid', 3]]),
    dict(name='Wizard 3 / Oracle 4', how='A spontaneous divine half enters a level later.', sequence=[['Wizard', 3], ['Oracle', 4]]),
    dict(name='Sorcerer 4 / Oracle 4', how='Both Charisma casters, so one casting score; enters at 9th.', sequence=[['Sorcerer', 4], ['Oracle', 4]]),
]

FEATURES_INTRO = 'No new weapon or armor proficiencies, half BAB and a good Will save only.'
FEATURES = '''
5 | Spells per Day | Every level adds +1 level of spellcasting to one arcane class and to one divine class you had before. This is the whole point of the class. |
3 | Combined Spells | Prepare or cast spells of one class in slots of the other, one level higher: 1st-level spells at 1st (in 2nd-level slots), rising to 5th-level spells at 9th. Not for a spell that is on both lists. With one prepared and one spontaneous class, the spontaneous slots can cast only prepared-class spells you prepared that day (official FAQ). | db=Combined Spells (Su)
3 | Spell Synthesis | At 10th, once a day, cast one spell from each class in one action (same casting time). Targets of both take -2 on saves against each; +2 on caster level checks against spell resistance. | db=Spell Synthesis (Su)
'''

FEEDERS = '''
4 | Wizard | Best arcane half: 2nd-level spells at 3rd, the biggest list, Int for skills.
4 | Cleric | Best divine half: 2nd-level spells at 3rd, domains, medium armor, channel energy (which stops improving).
4 | Witch | Same timing as the wizard, with hexes (they stall); a witch/shaman pair lets you choose by spirit and patron.
3 | Druid | Same timing; wild shape and the companion stall at 3rd, but the list is strong.
3 | Shaman | Same timing; spirit magic and hexes stall.
3 | Oracle | Spontaneous divine casting enters a level later; pairs with a sorcerer for a single casting score.
3 | Sorcerer | A level later; a Cha caster pairs best with an oracle.
2 | Arcanist | A level later than the wizard, and its exploits stall at 4th.
'''

PATH_ROUTE = 'Wizard 3 / Cleric 3'
PATH = dict(
    name='Wizard-cleric theurge', rating=3, tags=['buff', 'utility'],
    pitch='A human wizard 3 / cleric 3 who enters at 7th, takes all ten levels, and finishes with 9th-level wizard spells and 7th-level cleric spells.',
    online='Enters at 7th; comes online at 9th (3rd-level spells on both lists); spell synthesis at 16th.',
    round='Round 1: a buff from whichever list suits (haste, prayer, then heroism or greater ones). Then control or summons, healing when needed. '
          'Use combined spells to spend leftover slots of either list on the spell you need.',
    build=[('Race', 'Human: a bonus feat and +2 to Int.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 17 (15 + 2), Wis 16, Cha 10.'),
           ('Classes', 'Wizard 3, cleric 3, mystic theurge 10, wizard 4. Arcane caster level 17, divine 13, at 20th.'),
           ('Wizard', 'Conjuration (summons and walls) or a universalist.'),
           ('Cleric', 'Domains for utility or extra spells; your deity\'s domains, from the cleric guide.')],
    sequence=[['Wizard', 3], ['Cleric', 3], ['Mystic Theurge', 10], ['Wizard', 4]],
    multiclass='Wizard 3, cleric 3, all ten mystic theurge levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Scribe Scroll (bonus), Spell Focus (conjuration), Improved Initiative (human).'),
        (3, 'Wizard 3: Augment Summoning.'),
        (5, 'Cleric 2: Extend Spell.'),
        (6, 'Cleric 3: 2nd-level arcane spells and 2nd-level divine spells.'),
        (7, 'Mystic theurge 1: Combat Casting. Combined spells (1st).'),
        (9, 'Mystic theurge 3: Spell Penetration.'),
        (11, 'Mystic theurge 5: Quicken Spell.'),
        (13, 'Mystic theurge 7: Greater Spell Penetration.'),
        (15, 'Mystic theurge 9: Toughness. Combined spells (5th).'),
        (16, 'Mystic theurge 10: spell synthesis.'),
        (17, 'Wizard 4: Iron Will.'),
        (18, 'Wizard 5: Craft Wondrous Item (bonus) from wizard bonus feat.'),
        (19, 'Wizard 6: Maximize Spell.'),
        (20, 'Wizard 7: arcane caster level 17, divine caster level 13.'),
    ],
    items=[('Headband of mental prowess (Int and Wis)', 'Raises both casting scores with one item.'),
           ('Pearls of power', 'More prepared spells from either list.'),
           ('Metamagic rods (extend)', 'Long-lasting buffs from both lists.')],
    weak=['Low save DCs: two casting scores split your point buy.',
          'Highest spell levels arrive late: at 12th you cast 5th-level spells on both lists, as a 9th-level caster.',
          'Channel energy, domains and the wizard\'s school powers stop at 3rd level.'],
)

EITR_INTRO = 'The mystic theurge has no feat requirement and no feat-based feature, so EitR changes nothing about it.'
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Spellcasting, combined spells and spell synthesis', 'The sample build (its feats are not changed by EitR)']

FAQS = [
    ('Combined spells with a spontaneous class',
     'The "prepared that day" limit applies to what the prepared class supplies. A cleric/sorcerer theurge can cast with sorcerer slots only the cleric spells '
     'he prepared today (cast or not), but can prepare sorcerer spells he knows in cleric slots. A theurge with two spontaneous classes (oracle/sorcerer) '
     'is not limited by it, only by the level rules of combined spells.', ['Combined Spells']),
]

ASK = []
TRAPS = [
    ['Combined spells lets you cast a spell from both lists in a lower slot', 'It cannot cast a spell at a lower level when the spell is on both lists.'],
    ['A mystic theurge casts as well as a wizard', 'Both lists stay three levels behind: wizard 3 / cleric 3 / mystic theurge 7 casts 5th-level spells on both lists at 13th, when a wizard casts 7th.'],
    ['Spell synthesis works every round', 'Once a day, at 10th.'],
    ['Class features of both base classes keep growing', 'Only spellcasting does: domains, channel energy, school powers and hexes stop.'],
]
