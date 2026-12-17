"""Arcane Trickster: content. Rules from classes/prestige.md (builder-ref text, CRB pg. 376)."""

NAME, PACKAGE, VERSION, MOTIF = 'Arcane Trickster', 'prestige_arcane_trickster', '1.2', 'book'
PREVIOUS = '1.1 (rules review: the sample build now takes its wizard 5 bonus feat at 16th)'
TAGLINE = 'a short guide to the arcane trickster prestige class, the sneak-attacking wizard, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The arcane trickster is a wizard (or another arcane caster) with a rogue\'s sneak attack, skills and tricks. Every level advances '
        'spellcasting, so the class costs only the few rogue levels you take to enter. At 10th, surprise spells add sneak attack damage to '
        'damaging spells against flat-footed foes, and invisible thief keeps foes flat-footed.')

GLANCE = [
    ('Role', 'Skill monkey and caster in one: trapfinding-free trap work at range, stealth, and ray or blast spells that sneak attack.'),
    ('Best way in', 'Rogue 1 / wizard 3 with Accomplished Sneak Attacker (enter at 5th). Without the feat, rogue 3 / wizard 3 enters at 7th.'),
    ('Strengths', 'Ten of ten caster levels; 4 + Int skill ranks; tricky spells (free Still and Silent Spell); invisible thief and surprise spells at 9th and 10th.'),
    ('Weaknesses', 'Half BAB and d6 hit dice; sneak attack needs flat-footed or flanked foes; the big payoff waits until 9th and 10th.'),
]
BOTTOM = ('A strong prestige class with almost no casting cost. Enter at 5th as a rogue 1 / wizard 3 with [[Accomplished Sneak Attacker]], take all ten levels, '
          'and build around ray spells and invisibility. Must be nonlawful.')

HOW = {
    'Alignment': 'Any nonlawful (chaotic or neutral on the law-chaos axis).',
    'Skills': 'Four ranks each in Disable Device, Escape Artist and Knowledge (arcana): 12 ranks by 4th level, easy with rogue ranks and Int.',
    'Spells': 'Mage hand is on the wizard, sorcerer, arcanist, bard, skald, magus and summoner lists, but not the witch list. 2nd-level arcane spells: wizard 3 or sorcerer, arcanist or bard 4.',
    'Special': 'Sneak attack +2d6: rogue (either version) or ninja 3, slayer 6, or rogue 1 plus the Accomplished Sneak Attacker feat (at character level 3 or higher).',
}
ENTRY = dict(ranks={'Disable Device': 4, 'Escape Artist': 4, 'Knowledge (arcana)': 4}, spell={'arcane': 2},
             features=[('Sneak attack +2d6', {'Rogue': 3, 'Rogue (Unchained)': 3, 'Ninja': 3, 'Slayer': 6})],
             other=['nonlawful', 'can cast mage hand'])

ROUTES = [
    dict(name='Rogue 1 / Wizard 3 + feat', how='One rogue level for sneak attack +1d6, and [[Accomplished Sneak Attacker]] for the second die (it allows up to half your character level). '
         'Wizard 3 casts 2nd-level spells. The fastest legal entry.', sequence=[['Rogue (Unchained)', 1], ['Wizard', 3]],
         grants=['Sneak attack +2d6'], extra_feats=1),
    dict(name='Rogue 3 / Wizard 3', how='The classic route: three rogue levels give +2d6 sneak attack, more skills and rogue talents.',
         sequence=[['Rogue (Unchained)', 3], ['Wizard', 3]]),
    dict(name='Rogue 3 / Sorcerer 4', how='A spontaneous caster reaches 2nd-level spells at 4th; an arcanist or bard is the same.',
         sequence=[['Rogue (Unchained)', 3], ['Sorcerer', 4]]),
    dict(name='Ninja 3 / Wizard 3', how='As the rogue route; ninja tricks and ki in place of talents.', sequence=[['Ninja', 3], ['Wizard', 3]]),
]

FEATURES_INTRO = 'No new weapon or armor proficiencies. Every level adds +1 level of spellcasting to a spellcasting class you had before.'
FEATURES = '''
5 | Spells per Day | +1 level of spellcasting at all ten levels: no casting lost at all. | db=Spells per Day
4 | Sneak Attack | As the rogue ability: +1d6 at 2nd, 4th, 6th, 8th and 10th, stacking with sneak attack from other classes. Ray spells and other attack spells can sneak attack. |
4 | Tricky Spells | From 5th, cast spells with no verbal or somatic components, as if with Still Spell and Silent Spell, at no level or time cost: 3/day, up to 5/day at 9th. Casting in armor and while bound or silenced. | db=Tricky Spells (Su)
5 | Invisible Thief | At 9th, become invisible as greater invisibility, as a free action, for rounds a day equal to your arcane trickster level. Foes who cannot see you are flat-footed against you: sneak attack every spell. | db=Invisible Thief (Su)
5 | Surprise Spells | At 10th, add your sneak attack damage to any damaging spell against flat-footed targets (halved or negated with the spell). Combined with invisible thief, a fireball with sneak attack on every flat-footed foe. |
3 | Impromptu Sneak Attack | At 3rd, once a day (twice at 7th) declare one attack a sneak attack: the target loses its Dex bonus against it. A ray at 30 ft. or less counts. | db=Impromptu Sneak Attack (Ex)
2 | Ranged Legerdemain | Disable Device and Sleight of Hand at 30 ft. (DC +5, no taking 10, 5 lb. or less). Disarm traps from a safe distance. Needs a rank in the skill. | db=Ranged Legerdemain (Su)
'''

FEEDERS = '''
5 | Wizard | 2nd-level spells at 3rd, Int for skills and the most ray spells. The standard caster half.
5 | Rogue (Unchained) | One level for sneak attack, finesse training and skills; three for +2d6 and a rogue talent.
4 | Rogue | As the Unchained rogue, with fewer features at 1st to 3rd.
4 | Arcanist | 2nd-level spells at 4th, and exploits (stalled while you are an arcane trickster) that help a blaster.
3 | Sorcerer | Spontaneous casting suits a short list of rays and invisibility; enters a level later.
3 | Ninja | Same timing as the rogue; ki for an extra attack or invisibility.
2 | Bard | Mage hand and 2nd-level spells at 4th, but the bard loses performance progress and has the smallest spell list for this.
1 | Witch | Mage hand is not on the witch list, so a witch needs another source; pick a wizard instead.
'''

PATH_ROUTE = 'Rogue 1 / Wizard 3 + feat'
PATH = dict(
    name='Invisible ray sniper', rating=4, tags=['blast', 'skills'],
    pitch='A human rogue 1 / wizard 3 who enters at 5th with Accomplished Sneak Attacker and ends with full 9th-level wizard casting and 7d6 sneak attack on every spell.',
    online='Enters at 5th; impromptu sneak attack at 7th; tricky spells at 9th; invisible thief and surprise spells at 13th and 14th.',
    round='Before 13th: a ray spell (scorching ray) against a flanked or flat-footed foe, or control spells when sneak attack is off. From 13th: '
          'invisible thief as a free action, then a damaging spell that sneak attacks every flat-footed foe in it.',
    build=[('Race', 'Human: a bonus feat and +2 Int.'),
           ('Scores', 'Str 8, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 10.'),
           ('Classes', 'Rogue (Unchained) 1, wizard 3, arcane trickster 10, wizard 6. Arcane caster level 19 at 20th.'),
           ('Wizard', 'Evocation or a focused school; arcane bond with an amulet or ring.'),
           ('Alignment', 'Any nonlawful.')],
    sequence=[['Rogue (Unchained)', 1], ['Wizard', 3], ['Arcane Trickster', 10], ['Wizard', 6]],
    multiclass='Rogue 1 first, then wizard 3, all ten arcane trickster levels, then wizard to the end.',
    levels=[
        (1, 'Rogue 1: Accomplished Sneak Attacker, Point-Blank Shot (human). Finesse training, sneak attack +1d6.'),
        (2, 'Wizard 1: Scribe Scroll (bonus).'),
        (3, 'Wizard 2: Precise Shot. Sneak attack +2d6 with the feat.'),
        (4, 'Wizard 3: 2nd-level arcane spells: scorching ray, invisibility.'),
        (5, 'Arcane trickster 1: Weapon Focus (ray).'),
        (7, 'Arcane trickster 3: Spell Focus (evocation).'),
        (9, 'Arcane trickster 5: Improved Initiative. Tricky spells.'),
        (11, 'Arcane trickster 7: Quicken Spell.'),
        (13, 'Arcane trickster 9: Greater Spell Focus (evocation). Invisible thief.'),
        (14, 'Arcane trickster 10: surprise spells, sneak attack +7d6.'),
        (15, 'Wizard 4: Spell Penetration.'),
        (16, 'Wizard 5: Empower Spell (bonus).'),
        (17, 'Wizard 6: Greater Spell Penetration.'),
        (19, 'Wizard 8: Maximize Spell.'),
        (20, 'Wizard 9: caster level 19; 9th-level arcane spells.'),
    ],
    items=[('Metamagic rod (quicken, lesser)', 'Two sneak-attacking rays in a round.'),
           ('Headband of vast intelligence', 'Save DCs, spells and skill ranks.'),
           ('Ring of invisibility', 'Invisibility before invisible thief arrives at 13th.')],
    weak=['d6 hit dice and half BAB: stay at range and invisible.',
          'Sneak attack needs a flat-footed or flanked target within 30 ft. for ranged attacks, and some creatures are immune to it.',
          'Accomplished Sneak Attacker caps your dice at half your character level; it never matters after 4th but does at 3rd.'],
    eitr='Weapon Finesse (from finesse training) is removed under EitR and Dex to hit is free with light weapons; it does not affect this build. '
         'Precise Shot has no prerequisite and Point-Blank Shot needs it ({{label:ask}} #{eitr}).',
    ask=[1],
)

EITR_INTRO = ('The arcane trickster has no feat requirement, so EitR changes neither entry route. It changes two things the sample build uses.')
EITR_EXTRA = [
    ['Point-Blank Shot and Precise Shot', 'Precise Shot has no prerequisite; Point-Blank Shot needs Precise Shot.',
     'The sample build takes them in the other order (Precise Shot at 1st) ({{label:ask}} #{eitr}).', 'Table 1-1'],
    ['Unchained rogue finesse training', 'EitR rewrites finesse training: Deft Maneuvers at 1st, and Dex to damage with a chosen weapon group from 3rd.',
     'A rogue 1 dip gets Deft Maneuvers instead of Weapon Finesse; it does not change entry.', 'App. III'],
]
EITR_NOT = ['Entry requirements (no feat requirement)', 'Sneak attack, tricky spells, invisible thief and surprise spells', 'Accomplished Sneak Attacker']

FAQS = [
    ('Surprise spells with fireball and magic missile',
     'The sneak attack dice are added once per spell. A fireball adds them against every flat-footed target in the area, and each target\'s save halves '
     'that damage too. Magic missile adds them to only one missile, chosen when you cast.', ['Surprise Spells']),
]

ASK = [
    ('eitr', 'Archery feats with EitR',
     'Under EitR, Precise Shot has no prerequisite and Point-Blank Shot needs it. Agree the order before you take them, and whether rays count for both.'),
]
TRAPS = [
    ['Any arcane caster can enter', 'The requirement names mage hand: a witch has no mage hand on its list and needs another source.'],
    ['Accomplished Sneak Attacker meets the requirement at any level', 'It caps sneak attack dice at half your character level, rounded up: 2d6 needs character level 3 or higher.'],
    ['Surprise spells work on every target', 'Only flat-footed ones, and the sneak attack damage is halved or negated along with the spell\'s damage.'],
    ['Tricky spells raise the spell level', 'They do not: no change in level or casting time, decided as you cast.'],
    ['Invisible thief lasts all day', 'Rounds a day equal to your arcane trickster level (10 at 10th), used a round at a time.'],
]
