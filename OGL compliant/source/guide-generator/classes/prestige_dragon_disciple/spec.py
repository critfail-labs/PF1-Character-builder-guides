"""Dragon Disciple: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 380) and the draconic sorcerer bloodline (CRB pg. 75)."""

NAME, PACKAGE, VERSION, MOTIF = 'Dragon Disciple', 'prestige_dragon_disciple', '1.1', 'sword'
PREVIOUS = '1.0 (rules review: a/an in the EitR chapter, skald on the mage hand list, footer label)'
TAGLINE = 'a short guide to the dragon disciple prestige class, the half-dragon caster, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The dragon disciple turns a spontaneous arcane caster, usually a draconic sorcerer, into something tougher: d12 hit dice, +4 Str, +2 Con and +2 Int, '
        'natural armor, a bite, a breath weapon, wings and dragon form. It keeps seven of ten caster levels and pushes the draconic bloodline\'s powers '
        'ten levels further, so a sorcerer gets bloodline powers years early.')

GLANCE = [
    ('Role', 'Either a tougher draconic sorcerer who still casts as a primary caster, or a dragon-clawed melee character who casts a little.'),
    ('Best way in', 'Sorcerer 5 with the draconic bloodline (enter at 6th). Fighter 4 / sorcerer 1, bard 5 or bloodrager 5 also enter at 6th.'),
    ('Strengths', 'd12 HD; free ability boosts and natural armor; bloodline powers at your sorcerer plus dragon disciple level; wings at 9th; three bonus feats.'),
    ('Weaknesses', 'Three dead casting levels (1st, 5th, 9th); the Int boost does little for a Charisma caster; melee versions cast little.'),
]
BOTTOM = ('For a draconic sorcerer this is one of the best prestige classes: three caster levels buy d12 hit dice, +3 natural armor, +4 Str, +2 Con, '
          'flight at 14th and the bloodline\'s wings and breath years early. Enter at 6th as a sorcerer 5. A melee fighter 4 / sorcerer 1 also works '
          'but casts little.')

HOW = {
    'Race': 'Any race that is not a dragon (every player race qualifies).',
    'Skills': 'Five ranks in Knowledge (arcana): needs character level 5.',
    'Languages': 'Draconic: a bonus language for many races, or spend a Linguistics rank.',
    'Spellcasting': '1st-level arcane spells without preparation: sorcerer (draconic bloodline only), bard, skald or summoner 1, or bloodrager 4. '
                    'Wizards, witches, magi and arcanists prepare spells, so they do not qualify.',
}
ENTRY = dict(ranks={'Knowledge (arcana)': 5}, spell={'arcane': 1}, other=['spontaneous arcane casting', 'speaks Draconic', 'sorcerers: draconic bloodline'])

ROUTES = [
    dict(name='Sorcerer 5', how='Draconic bloodline. Ranks are the only wait: five in Knowledge (arcana) need 5th level.', sequence=[['Sorcerer', 5]]),
    dict(name='Fighter 4 / Sorcerer 1', how='The melee route: fighter feats and armor, one draconic sorcerer level for spells and claws.',
         sequence=[['Fighter', 4], ['Sorcerer', 1]]),
    dict(name='Bloodrager 5', how='Spontaneous arcane spells from 4th, full BAB, rage. Take the draconic bloodrager bloodline: blood of dragons raises its powers (official FAQ).',
         sequence=[['Bloodrager', 5]]),
    dict(name='Bard 5', how='Spontaneous arcane caster with skills; inspire courage stops improving.', sequence=[['Bard', 5]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spellcasting advances at 2nd to 4th, 6th to 8th and 10th (seven of ten levels). '
                  'Ability boosts: Str +2 at 2nd and 4th, Con +2 at 6th, Int +2 at 8th.')
FEATURES = '''
5 | Blood of Dragons | Add your dragon disciple level to your sorcerer level for bloodline powers (an official FAQ adds draconic bloodrager powers too). Without sorcerer levels, gain the draconic bloodline\'s powers at your dragon disciple level. Choose a dragon type at 1st (the same as your sorcerer\'s). |
4 | Ability Boost | Str +2 at 2nd and 4th, Con +2 at 6th, Int +2 at 8th, gained as if through level advancement. The Con boost and d12 hit dice make a sorcerer much harder to kill. | db=Ability Boost (Ex)
4 | Natural Armor Increase | +1 natural armor at 1st, 4th and 7th, stacking with the bloodline\'s dragon resistances. | db=Natural Armor Increase (Ex)
4 | Wings | At 9th, the bloodline\'s wings early (fly 60 ft.); once your bloodline level grants wings, your fly speed becomes 90 ft. | db=Wings (Su)
3 | Breath Weapon | At 3rd, the bloodline\'s breath weapon early (1d6 per sorcerer level, Reflex half); when the bloodline would grant it, one more use a day. | db=Breath Weapon (Su)
3 | Dragon Form | At 7th, form of the dragon I once a day; at 10th, form of the dragon II twice a day, at your bloodline level. | db=Dragon Form (Sp)
3 | Bloodline Feat | A bonus feat from the draconic bloodline list at 2nd, 5th and 8th: Blind-Fight, Great Fortitude, Improved Initiative, Power Attack, Quicken Spell, Skill Focus (Fly or Knowledge [arcana]), Toughness. |
2 | Dragon Bite | At 2nd, when you grow claws you also gain a primary bite (1d6 plus 1-1/2 times Str); at 6th it adds 1d6 energy. Melee builds only. | db=Dragon Bite (Ex)
2 | Blindsense | 30 ft. at 5th, 60 ft. at 10th. | db=Blindsense (Ex)
'''

FEEDERS = '''
5 | Sorcerer | Draconic bloodline only. Blood of dragons stacks your levels for bloodline powers, and you lose only three caster levels.
4 | Bloodrager | Full BAB and rage. With the draconic bloodline, blood of dragons raises your bloodrager bloodline powers (official FAQ); the boosts, bite and natural armor suit melee.
3 | Fighter | Four levels of feats and armor, then dragon disciple: a strong melee character with little casting.
3 | Bard | Qualifies at 5th, but gives up inspire courage progress; the Str boosts matter less to a bard.
3 | Skald | As the bard; raging song stalls.
1 | Summoner | Qualifies, but the eidolon stops improving.
'''

PATH_ROUTE = 'Sorcerer 5'
PATH = dict(
    name='Draconic sorcerer disciple', rating=4, tags=['blast', 'tank'],
    pitch='A human draconic sorcerer 5 who enters at 6th, becomes a d12 flying caster with a breath weapon, and finishes with 8th-level spells.',
    online='Enters at 6th; breath weapon at 8th; wings at 14th; bloodline powers at your total sorcerer plus dragon disciple level throughout.',
    round='Blast with spells of your dragon\'s energy type (bloodline arcana adds +1 per die), breathe when foes cluster, and fly above melee from 14th. '
          'You can now survive a round in melee if you must.',
    build=[('Race', 'Human: a bonus feat and +2 Cha. Learn Draconic as a bonus language or with a Linguistics rank.'),
           ('Scores', 'Str 12, Dex 14, Con 14, Int 12, Wis 11, Cha 18 (16 + 2).'),
           ('Classes', 'Sorcerer 5, dragon disciple 10, sorcerer 5. Arcane caster level 17 at 20th.'),
           ('Bloodline', 'Draconic; a red or gold dragon (fire) for the most fire spells, or another type to suit your foes.')],
    sequence=[['Sorcerer', 5], ['Dragon Disciple', 10], ['Sorcerer', 5]],
    multiclass='Sorcerer to 5, all ten dragon disciple levels, then sorcerer.',
    levels=[
        (1, 'Sorcerer 1: Eschew Materials (bonus), Improved Initiative, Spell Focus (evocation) (human).'),
        (3, 'Sorcerer 3: Elemental Focus (fire).'),
        (5, 'Sorcerer 5: Toughness.'),
        (6, 'Dragon disciple 1: natural armor +1.'),
        (7, 'Dragon disciple 2: Quicken Spell (B), Spell Penetration. Str +2, bite.'),
        (8, 'Dragon disciple 3: breath weapon.'),
        (9, 'Dragon disciple 4: Greater Spell Focus (evocation).'),
        (10, 'Dragon disciple 5: Great Fortitude (B). Blindsense 30 ft.'),
        (11, 'Dragon disciple 6: Greater Elemental Focus (fire). Con +2.'),
        (13, 'Dragon disciple 8: Skill Focus (Fly) (B), Empower Spell. Int +2.'),
        (14, 'Dragon disciple 9: wings.'),
        (15, 'Dragon disciple 10: Maximize Spell. Dragon form twice a day.'),
        (17, 'Sorcerer 7: Greater Spell Penetration, Skill Focus (Knowledge (arcana)) (B).'),
        (19, 'Sorcerer 9: Persistent Spell.'),
        (20, 'Sorcerer 10: arcane caster level 17; 8th-level arcane spells. Bloodline powers at 20th: power of wyrms.'),
    ],
    items=[('Cloak of resistance', 'Your Will save is good, but Reflex lags.'),
           ('Metamagic rod (quicken, lesser)', 'More casts a round with your slots.'),
           ('Amulet of natural armor', 'Its enhancement bonus adds to the natural armor the class and bloodline give.')],
    weak=['Three caster levels lost: 8th-level spells at 20th, not 9th.',
          'The Int boost at 8th does little for a sorcerer.',
          'Sorcerer bloodline feats come late (sorcerer 7 is your 17th level).'],
    eitr='Under EitR, Power Attack is no longer on the draconic bloodline list (EitR\'s sorcerer errata swaps it for Powerful Maneuvers). This build does not take it.',
)

EITR_INTRO = ('EitR changes no entry requirement. It changes the bloodline feat list that the dragon disciple draws from, through its sorcerer errata.')
EITR_EXTRA = [
    ['Draconic bloodline feats (sorcerer errata)', 'Removed feats on a sorcerer bloodline list are replaced from a table; Power Attack becomes Powerful Maneuvers.',
     'The dragon disciple\'s bloodline feats come from the same list, so a melee dragon disciple picks Powerful Maneuvers (and gets Risky Strike free) '
     '({{label:ask}} #{eitr}).', 'App. III'],
]
EITR_NOT = ['Entry requirements', 'Blood of dragons, ability boosts, natural armor, breath, wings and dragon form', 'Spellcasting']

FAQS = [
    ('Dragon disciple and draconic bloodragers',
     'Blood of dragons also raises a draconic bloodrager\'s bloodline powers, as it does a draconic sorcerer\'s.', ['Blood of Dragons']),
]

ASK = [
    ('eitr', 'EitR swaps on the dragon disciple bloodline feat list',
     'EitR\'s errata swaps removed feats on sorcerer bloodline lists. The dragon disciple uses the draconic bloodline\'s list; agree that the same swap '
     '(Power Attack becomes Powerful Maneuvers) applies to it.'),
]
TRAPS = [
    ['Any arcane caster can enter', 'Only one who casts 1st-level arcane spells without preparation: wizards, witches, magi and arcanists do not qualify.'],
    ['A sorcerer of any bloodline can enter', 'A sorcerer must have the draconic bloodline, and any sorcerer levels you take later must be draconic too.'],
    ['Blood of dragons gives bonus spells for free', 'Bonus bloodline spells arrive only when you have slots of that level.'],
    ['Wings at 9th give 90 ft. flight', '60 ft. (the bloodline\'s wings) until your bloodline level would grant wings; then 90 ft.'],
    ['The bite works on its own', 'Only when you grow claws with your bloodline (rounds per day equal to 3 + Cha modifier for a sorcerer).'],
]
