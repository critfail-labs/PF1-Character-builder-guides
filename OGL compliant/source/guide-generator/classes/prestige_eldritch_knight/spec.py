"""Eldritch Knight: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 384)."""

NAME, PACKAGE, VERSION, MOTIF = 'Eldritch Knight', 'prestige_eldritch_knight', '1.2', 'sword'
PREVIOUS = '1.1 (second rules pass: Furious Focus needs the longsword in both hands)'
TAGLINE = 'a short guide to the eldritch knight prestige class, the full-BAB arcane gish, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The eldritch knight turns a wizard (or another arcane caster) into a front-line fighter: full base attack bonus and d10 hit dice, '
        'nine levels of arcane spellcasting out of ten, and three bonus combat feats. The price is one level of a martial class to get '
        'martial weapon proficiency, and casting that runs one level behind a straight wizard for the whole career.')

GLANCE = [
    ('Role', 'Melee or archery combatant who also casts real arcane spells: buff yourself, then fight, or blast and control when steel is the wrong answer.'),
    ('Best way in', 'Fighter 1 / wizard 5 (enter at 7th). A sorcerer, arcanist or witch works one level later; a magus can enter alone.'),
    ('Strengths', 'Full BAB on a 9th-level caster; Diverse Training opens fighter-only feats (Weapon Specialization and its line); '
                  'three bonus combat feats; d10 hit dice.'),
    ('Weaknesses', 'One caster level behind a wizard forever; arcane spell failure limits armor; nothing in the class helps you cast in melee '
                   '(no armored casting, no spell combat). Feat-starved early: your build comes online around 9th.'),
]
BOTTOM = ('Take it if you want a wizard who fights in melee or with a bow and you will accept one lost caster level. Enter at 7th as a fighter 1 / '
          'wizard 5, spend the bonus feats on your weapon line, and use [[Diverse Training|Diverse Training]] for Weapon Specialization. '
          'A magus who wants full BAB can enter too, but gives up magus arcana and spell combat progress.')

HOW = {
    'Weapon Proficiency': 'One level of fighter, barbarian, cavalier, paladin, ranger or another class proficient with all martial weapons. '
                          'A magus or bloodrager already has it. Martial Weapon Proficiency covers only one weapon, so feats are no route.',
    'Spells': 'Wizard or witch 5, sorcerer or arcanist 6, magus or bard 7, bloodrager 10. The spells must be arcane.',
}
ENTRY = dict(spell={'arcane': 3}, other=['proficient with all martial weapons'])

ROUTES = [
    dict(name='Fighter 1 / Wizard 5', how='Fighter first (feats, hit points, martial proficiency), then wizard to 3rd-level spells. The standard route.',
         sequence=[['Fighter', 1], ['Wizard', 5]]),
    dict(name='Fighter 1 / Witch 5', how='As the wizard route; the witch keeps hexes, but they stop improving while you are an eldritch knight.',
         sequence=[['Fighter', 1], ['Witch', 5]]),
    dict(name='Fighter 1 / Sorcerer 6', how='A spontaneous caster reaches 3rd-level spells one level later. Arcanist 6 is the same.',
         sequence=[['Fighter', 1], ['Sorcerer', 6]]),
    dict(name='Magus 7', how='No dip needed: the magus is proficient with martial weapons and casts 3rd-level spells at 7th.',
         sequence=[['Magus', 7]]),
    dict(name='Bloodrager 10', how='Proficient, but 3rd-level spells come only at 10th: the latest entry, worth it only for a late switch.',
         sequence=[['Bloodrager', 10]]),
]

FEATURES_INTRO = 'An eldritch knight gains no new weapon or armor proficiencies.'
FEATURES = '''
5 | Spells per Day | +1 level of an arcane class you had before (spells per day, spells known, caster level) at every level except 1st. Nine of ten levels: you finish only one caster level behind a straight wizard. |
4 | Diverse Training | Eldritch knight levels count as fighter levels for feat prerequisites, and as arcane caster levels too. Weapon Specialization at fighter 1 / eldritch knight 3, and the rest of the fighter-only line later. |
3 | Bonus Feat | A bonus combat feat at 1st, 5th and 9th; you must meet its prerequisites. Spend them on your weapon line. |
3 | Spell Critical | At 10th, when you confirm a critical hit, cast a spell as a swift action that targets or includes that foe; it does not provoke. Arcane spell failure still applies. Best with a keen weapon or Improved Critical. | db=Spell Critical (Su)
'''

FEEDERS = '''
5 | Wizard | The best caster for it: 3rd-level spells at 5th, Int for skills, and a bonus feat at wizard 5. Enter at 7th after a fighter dip.
4 | Sorcerer | Spontaneous casting suits a fighter who wants a few reliable buffs; enters one level later. Bloodlines with useful early powers help most.
4 | Arcanist | Like the sorcerer for timing, with prepared flexibility and exploits; exploits stop improving while you are an eldritch knight.
4 | Fighter | The usual one-level dip: martial proficiency, armor, a bonus feat and better hit points. Barbarian, ranger and paladin dips work too.
3 | Witch | Wizard timing, but a d6 caster with hexes that stall. Pick it for the hexes you get by 5th (slumber, misfortune).
3 | Magus | Enters alone at 8th and gains full BAB, but loses magus arcana, spell recall and later magus features. A magus usually does better staying magus.
2 | Bard | Needs a martial dip and enters late (bard 7); bardic performance stops improving. A skald is no better.
1 | Bloodrager | Enters at 11th. The bloodrager's own features beat what the eldritch knight gives.
'''

PATH_ROUTE = 'Fighter 1 / Wizard 5'
PATH = dict(
    name='Longsword eldritch knight', rating=4, tags=['melee', 'buff'],
    pitch='A human fighter 1 / wizard 5 who buffs, then fights with a longsword, and keeps nearly full wizard casting.',
    online='Enters at 7th; Weapon Specialization at 9th; comes online at 9th and peaks at 16th with spell critical.',
    round='Round 1: a buff (haste, then later greater invisibility). Later rounds: full attack with Power Attack, longsword in both hands (Furious Focus works only two-handed; free a hand to cast); '
          'on a confirmed critical, '
          'a swift-action spell from spell critical. Switch to control spells when melee is the wrong answer.',
    build=[('Race', 'Human: a bonus feat and +2 to one score.'),
           ('Scores', 'Str 15, Dex 14, Con 14, Int 18 (16 + 2), Wis 10, Cha 8.'),
           ('Classes', 'Fighter 1, wizard 5, eldritch knight 10, wizard 4. Arcane caster level 18 at 20th.'),
           ('Wizard', 'Arcane bond (bonded weapon is fine); a focused school such as transmutation for the buffs.'),
           ('Armor', 'Mithral chain shirt or mithral breastplate; plan on Still Spell or arcane spell failure rolls, or go light.')],
    sequence=[['Fighter', 1], ['Wizard', 5], ['Eldritch Knight', 10], ['Wizard', 4]],
    multiclass='Fighter 1 first, then wizard to 5, all ten eldritch knight levels, then wizard again.',
    levels=[
        (1, 'Fighter 1: Power Attack, Weapon Focus (longsword) (human), Combat Casting.'),
        (2, 'Wizard 1: Scribe Scroll (bonus). Shield, mage armor, enlarge person.'),
        (3, 'Wizard 2: Arcane Strike.'),
        (5, 'Wizard 4: Extend Spell.'),
        (6, 'Wizard 5: Craft Magic Arms and Armor (bonus). 3rd-level arcane spells: haste.'),
        (7, 'Eldritch knight 1: Furious Focus (B), Improved Initiative.'),
        (9, 'Eldritch knight 3: Weapon Specialization (longsword) (fighter level 4 from Diverse Training).'),
        (11, 'Eldritch knight 5: Improved Critical (longsword) (B), Quicken Spell.'),
        (13, 'Eldritch knight 7: Greater Weapon Focus (longsword) (fighter level 8 from Diverse Training).'),
        (15, 'Eldritch knight 9: Critical Focus (B), Dimensional Agility.'),
        (16, 'Eldritch knight 10: spell critical. 7th-level arcane spells.'),
        (17, 'Wizard 6: Staggering Critical.'),
        (19, 'Wizard 8: Toughness.'),
        (20, 'Wizard 9: caster level 18; 9th-level arcane spells.'),
    ],
    items=[('Keen longsword (or a keen enhancement later)', 'Doubles your threat range for spell critical and the critical feats.'),
           ('Mithral armor', 'Lower arcane spell failure and no speed loss.'),
           ('Belt of physical might (Str and Con)', 'Melee and hit points; your Int goes in a headband.')],
    weak=['Casting in armor: arcane spell failure applies to spells with somatic components; nothing in the class removes it.',
          'Feat-starved until 9th, and one caster level behind a wizard for the whole career.',
          'Low Wis: protect your Will save (Iron Will, a cloak of resistance).'],
    eitr='Power Attack is removed: use Risky Strike (free) and spend that feat elsewhere. Furious Focus names Power Attack ({{label:ask}} #{eitr}). '
         'Weapon Focus, Weapon Specialization, Greater Weapon Focus and Improved Critical cover the whole heavy blades group.',
    ask=[1],
)

EITR_INTRO = ('The eldritch knight needs no feat to enter, so EitR does not change who qualifies. It changes the build: the weapon feats '
              'it unlocks cover a whole weapon group, and Power Attack becomes the free Risky Strike.')
EITR_EXTRA = [
    ['Martial Weapon Proficiency', 'Removed; the new Weapon Proficiency feat gives one fighter weapon group.',
     'No effect on entry: you still take a level of a class proficient with all martial weapons (the requirement names "all martial weapons").',
     'App. I; Table 2-1'],
    ['Weapon Focus, Weapon Specialization, Greater Weapon Focus, Improved Critical', 'Each applies to a whole fighter weapon group.',
     'Diverse Training opens these, and each now covers your main weapon and its backups.', 'Table 1-1'],
    ['Power Attack', 'Removed; Risky Strike is free at BAB +1.', 'Saves the sample build a feat; Furious Focus needs a ruling ({{label:ask}} #{eitr}).',
     'App. I, II'],
]
EITR_NOT = ['Entry requirements', 'Spellcasting, Diverse Training and spell critical']

ASK = [
    ('eitr', 'Furious Focus with EitR',
     'EitR removes Power Attack, which Furious Focus requires. Agree whether Risky Strike counts as Power Attack for Furious Focus and similar feats, '
     'or take a different feat.'),
]
TRAPS = [
    ['Eldritch knight levels count as fighter levels for everything', 'Only for meeting feat prerequisites (Diverse Training). They do not give weapon or armor training.'],
    ['The eldritch knight lets you cast in armor', 'No: arcane spell failure applies as normal, even to spells cast with spell critical.'],
    ['Spell critical gives a free spell', 'It casts one of your spells as a swift action (using the slot); the spell must include the critically hit foe.'],
    ['The 1st level adds a caster level', 'It does not: 1st level gives a bonus combat feat and Diverse Training only.'],
]
