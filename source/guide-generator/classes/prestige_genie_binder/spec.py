"""Genie Binder: content. Rules from classes/prestige.md (builder-ref text, Elemental Master's Handbook)."""

NAME, PACKAGE, VERSION, MOTIF = 'Genie Binder', 'prestige_genie_binder', '1.1', 'book'
PREVIOUS = '1.0 (third rules pass: lesser planar binding would let a sorcerer enter a level earlier; feat name Superior Summoning)'
TAGLINE = 'a short guide to the Genie Binder prestige class, the caster who bargains with genies, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Genie Binder is a five-level class for a high-level conjurer. Its elemental seals are touch runes that last 24 hours: on an '
        'ally they grant energy resistance 10 (20 at 5th) plus feather fall, barkskin, a flaming weapon, or freedom of movement and water '
        'breathing; on a genie of the matching element they charm it. It also adds genies to your summon monster lists. Choose '
        'spellcasting at 1st and you lose only one caster level. Entry is late: Knowledge (planes) 11 ranks means 12th level.')

GLANCE = [
    ('Role', 'High-level conjurer who buffs the party with day-long seals and commands genies.'),
    ('Best way in', 'Wizard 11 (enter at 12th): planar binding and 11 ranks in Knowledge (planes) arrive together.'),
    ('Strengths', 'Four 24-hour seals that give energy resistance and a spell effect (barkskin, freedom of movement and more); charm genies; summon djinn, efreet, shaitans and marids; only one caster level lost if you pick spellcasting.'),
    ('Weaknesses', 'Enters at 12th at the earliest; two feats, Persuasive among them, mostly for entry; seals cost points from a small pool (2 per class level); nongood only.'),
]
BOTTOM = ('A good five-level stop for a nongood wizard who summons. Enter at 12th, choose spellcasting with [[Genie Mastery]], and spend '
          'the [[Binding Pool]] on [[Elemental Seal]] buffs that last all day. A summoner can take the genie eidolon instead.')

HOW = {
    'Alignment': 'Any nongood. Feats (listed with alignment in the reference file): Persuasive and Spell Focus (conjuration), two feats.',
    'Skills': 'Diplomacy 4, Knowledge (nobility) 4 and Knowledge (planes) 11 ranks: 11th level at the earliest.',
    'Special': 'Cast planar ally or planar binding (wizard or cleric 11, sorcerer 12), or summon monster VI as a spell-like ability (summoner 11).',
}
ENTRY = dict(ranks={'Diplomacy': 4, 'Knowledge (nobility)': 4, 'Knowledge (planes)': 11}, feats=['Persuasive', 'Spell Focus'],
             spell={'any': 6}, other=['nongood alignment', 'planar ally, planar binding, or summon monster VI as a spell-like ability'])

ROUTES = [
    dict(name='Wizard 11', how='All three skills but Diplomacy are class skills; planar binding at 11th.', sequence=[['Wizard', 11]]),
    dict(name='Cleric 11', how='Planar ally at 11th; Knowledge (planes), Knowledge (nobility) and Diplomacy are class skills.', sequence=[['Cleric', 11]]),
    dict(name='Summoner 11', how='Summon monster VI as a spell-like ability at 11th; the genie eidolon option suits it.', sequence=[['Summoner', 11]], spell={'any': 4}),
    dict(name='Sorcerer 12', how='Planar binding at 12th; Knowledge (planes) is not a class skill.', sequence=[['Sorcerer', 12]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at 2nd, 4th and 5th (and 3rd too, with the '
                  'spellcasting choice of genie mastery). d6, 1/2 BAB, good Will, 2 + Int skills, five levels.')
FEATURES = '''
4 | Elemental Seal | A touch rune (standard action) that lasts 24 hours: seal of air (1st), earth (2nd), fire (3rd), water (4th). On an ally: resistance 10 to one energy (20 at 5th) and feather fall, barkskin, a flaming weapon, or freedom of movement and water breathing. On a matching genie: charm monster on a failed Will save. On a surface: a blast glyph. DC 10 + class level + Cha. | db=Elemental Seal (Sp)
4 | Genie Mastery | At 1st, choose for good: spellcasting (an extra caster level at 3rd, so four of five) or a genie eidolon, with genie binder levels as summoner levels (stacking with summoner). | db=Genie Mastery (Su)
3 | Genie Summoner | At 2nd, add djinni (summon monster V), efreeti or shaitan (VI), and marid (VII) to your summon lists; each costs a binding point and cannot cast wish. | db=Genie Summoner (Su)
3 | Extra Seal | Keep two seals at once at 3rd, three at 5th. | db=Extra Seal (Su)
2 | Binding Pool | 2 points per class level a day; each seal, extension or genie summon costs one, or add 1d6 to a Charisma check with a genie. | db=Binding Pool (Su)
1 | Unstoppable Seal | At 5th, spend a point to raise a seal\'s DC against a genie by 2. | db=Unstoppable Seal (Su)
'''

FEEDERS = '''
4 | Wizard | Enters at 12th with planar binding; loses one caster level with the spellcasting choice.
3 | Summoner | Enters at 12th; the genie eidolon option makes the eidolon keep growing.
3 | Cleric | Enters at 12th with planar ally; domains and channel stall for five levels.
2 | Sorcerer | Enters at 13th; Charisma suits the seals, but Knowledge (planes) is cross-class.
'''

PATH_ROUTE = 'Wizard 11'
PATH = dict(
    name='Genie-binding conjurer', rating=3, tags=['casting', 'buffs'],
    pitch='A human nongood conjurer, wizard 11, who enters at 12th, picks spellcasting, and buffs the party with day-long seals.',
    online='Online at 12th (seal of air); earth seal and genie summons at 13th; fire seal and two seals at 14th; water seal at 15th; three seals at 16th.',
    round='Before the day starts, seal the fighter with earth (barkskin) and yourself with water (freedom of movement); in combat, summon and cast.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 18 (16 + 2), Wis 12, Cha 14.'),
           ('Classes', 'Wizard 11, Genie Binder 5, wizard 4.'),
           ('School', 'Conjuration; nongood alignment.')],
    sequence=[['Wizard', 11], ['Genie Binder', 5], ['Wizard', 4]],
    multiclass='Wizard to 11, all five genie binder levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (conjuration), Persuasive (human).'),
        (3, 'Wizard 3: Augment Summoning.'),
        (5, 'Wizard 5: Improved Initiative; Extend Spell (wizard bonus).'),
        (7, 'Wizard 7: Spell Penetration.'),
        (9, 'Wizard 9: Superior Summoning.'),
        (10, 'Wizard 10: Quicken Spell (wizard bonus).'),
        (11, 'Wizard 11: Greater Spell Penetration. Planar binding; 11 ranks in Knowledge (planes), 4 each in Diplomacy and Knowledge (nobility).'),
        (12, 'Genie Binder 1: genie mastery (spellcasting), binding pool, seal of air.'),
        (13, 'Genie Binder 2: Persistent Spell. Seal of earth, genie summoner.'),
        (14, 'Genie Binder 3: seal of fire, extra seal (two seals).'),
        (15, 'Genie Binder 4: Toughness. Seal of water.'),
        (16, 'Genie Binder 5: extra seal (three seals), unstoppable seal; seals give resistance 20.'),
        (17, 'Wizard 12: Maximize Spell.'),
        (19, 'Wizard 14: Heighten Spell.'),
        (20, 'Wizard 15: Empower Spell (wizard bonus).'),
    ],
    items=[('Headband of mental prowess (Int/Cha)', 'Spells and seal DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Enters at 12th, so the seals arrive late in a campaign.',
          'Persuasive is a feat spent only for entry.',
          'The binding pool is small: 10 points at 5th, shared by seals, extensions and genie summons.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Persuasive or Spell Focus, so entry stays at 12th. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('lesser', 'Do lesser planar binding or lesser planar ally count?',
     'The requirement names planar ally and planar binding. This guide reads that as the spells of those names, not the lesser versions. With the 11 ranks in Knowledge (planes) it changes nothing for a wizard, cleric or summoner, but a sorcerer casts lesser planar binding at 10th and would enter at 12th instead of 13th.'),
    ('eidolon', 'The genie eidolon',
     'The genie minion option gives an eidolon with the genie subtype. Agree with your GM which rules build it, since the reference text does not.'),
]
TRAPS = [
    ['Extending a seal is free', 'Each extra 24 hours costs 1 point from the binding pool.'],
    ['You can keep all four seals at once', 'One at 1st, two at 3rd, three at 5th; a new one beyond that ends an old one.'],
    ['Genie mastery can be changed later', 'The choice is made at 1st and is permanent.'],
    ['Summoned genies can grant wishes', 'Genies summoned with genie summoner cannot cast wish.'],
]
