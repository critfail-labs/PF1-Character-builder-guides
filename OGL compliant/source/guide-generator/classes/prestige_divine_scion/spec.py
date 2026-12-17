"""Divine Scion: content. Rules from classes/prestige.md (builder-ref text, Hidden Middle Sea Magic)."""

NAME, PACKAGE, VERSION, MOTIF = 'Divine Scion', 'prestige_divine_scion', '1.0', 'book'
TAGLINE = 'a short guide to the Divine Scion prestige class, the chosen champion of a god, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Divine Scion keeps full divine casting at all ten levels and turns against one opposed alignment: better spell penetration, extra '
        'damage per die, DR that only that alignment bypasses, and from 8th a stagger on any foe of that alignment who fails a save. A chosen domain '
        'heals you when you cast its spells and adds a spell-like ability and a bonus. Entry is easy; the cost is that domain powers and channel '
        'energy stop growing.')

GLANCE = [
    ('Role', 'Full divine caster who punishes one opposed alignment.'),
    ('Best way in', 'Cleric 5 (enter at 6th): divine spells from 1st; 5 ranks in three skills set the timing. Oracles, druids and inquisitors also enter at 6th.'),
    ('Strengths', 'No caster levels lost; easy entry; +1 or +2 damage per die and stagger on a failed save against your opposed alignment; DR 2 then 5; domain spells heal you; +1 Wis or Cha at 10th.'),
    ('Weaknesses', 'Domain powers and channel energy stall for ten levels; most features only work against one alignment; Weapon Focus in your god\'s favored weapon is a feat a caster rarely wants.'),
]
BOTTOM = ('A solid pick for a cleric or oracle who cares more about spells than channel energy, in a campaign against one alignment, '
          'usually evil. Enter at 6th as a cleric 5, choose evil as [[Opposition Alignment]], and let [[Divine Awe]] stagger every evil foe who fails a save.')

HOW = {
    'Alignment': 'Identical to your patron god\'s.',
    'Deity': 'Must have a patron deity.',
    'Feats': 'Iron Will and Weapon Focus in your god\'s favored weapon (BAB +1): two feats.',
    'Skills': 'Knowledge (planes), Knowledge (religion) and Spellcraft, 5 ranks each: 5th level at the earliest.',
    'Spells': 'Cast divine spells: any divine caster from 1st level.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 5, 'Knowledge (religion)': 5, 'Spellcraft': 5}, feats=['Iron Will', 'Weapon Focus'], spell={'divine': 1},
             other=['a patron deity', 'alignment identical to the deity\'s'])

ROUTES = [
    dict(name='Cleric 5', how='All three skills are class skills; domains already in hand. The standard route.', sequence=[['Cleric', 5]]),
    dict(name='Oracle 5', how='All three skills are class skills; revelations stall.', sequence=[['Oracle', 5]]),
    dict(name='Inquisitor 5', how='Knowledge (planes) and (religion) and Spellcraft are class skills; judgments stall.', sequence=[['Inquisitor', 5]]),
    dict(name='Druid 5', how='Needs a patron god; wild shape and the companion stall.', sequence=[['Druid', 5]]),
]

FEATURES_INTRO = ('No new proficiencies, but you may take Weapon Specialization and its follow-ups without fighter levels. Spells per day: +1 level '
                  'of a divine spellcasting class at every level, so no caster levels are lost. d8, 3/4 BAB, good Will, 2 + Int skills. '
                  'Domain specialization covers every domain: Air, Animal, Artifice, Chaos, Charm, Community, Darkness, Death, Destruction, Earth, Evil, '
                  'Fire, Glory, Good, Healing, Knowledge, Law, Liberation, Luck, Madness, Magic, Nobility, Plant, Protection, Repose, Rune, Scalykind, '
                  'Strength, Sun, Travel, Trickery, Void, War, Water and Weather.')
FEATURES = '''
4 | Divine Awe | At 8th, a creature of your opposed alignment that fails a save against your spell is also staggered for 1 round. | db=Divine Awe (Su)
4 | Domain Specialization | At 3rd, choose one of your god\'s domains: its domain spells heal you 2 hp per spell level, and you gain a spell-like ability (such as divine favor 3/day for Luck or fly 1/day for Air) and a +2 or +4 bonus on one kind of roll. | db=Domain Specialization (Su)
3 | Divine Wrath | At 4th, +1 damage per die against your opposed alignment. | db=Divine Wrath (Su)
3 | True Scion | At 10th, double domain healing, +2 damage per die, DR 5, and +1 Wisdom or Charisma. | db=True Scion
3 | Deific Defense | At 7th, DR 2 bypassed only by your opposed alignment (DR 2/evil, for example). | db=Deific Defense (Su)
2 | Opposition Alignment | Choose chaotic, evil, good or lawful (not your own): +1 on caster level checks against spell resistance of those creatures. | db=Opposition Alignment (Ex)
'''

FEEDERS = '''
4 | Cleric | Enters at 6th with all three skills; spells keep coming, domains and channel stall.
4 | Oracle | Enters at 6th; spells known keep coming; revelations and mystery stall.
3 | Inquisitor | Enters at 6th; judgments and bane stall, so less for a front-liner.
2 | Druid | Enters at 6th if it worships a god; wild shape and the companion stall.
'''

PATH_ROUTE = 'Cleric 5'
PATH = dict(
    name='Chosen of the faith', rating=3, tags=['casting', 'anti-evil'],
    pitch='A human good cleric 5 who enters at 6th, keeps every caster level, and staggers evil foes with every failed save.',
    online='Online at 6th (opposition alignment); domain specialization at 8th; divine wrath at 9th; DR at 12th; divine awe at 13th; true scion at 15th.',
    round='Cast your best save-or-suffer spell at evil foes: failed saves also stagger them, and damage spells deal +1 per die.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 13, Dex 14, Con 14, Int 12, Wis 18 (16 + 2), Cha 10.'),
           ('Classes', 'Cleric 5, Divine Scion 10, cleric 5.'),
           ('Alignment', 'Matching your god; evil as the opposed alignment; Luck as the specialized domain.')],
    sequence=[['Cleric', 5], ['Divine Scion', 10], ['Cleric', 5]],
    multiclass='Cleric to 5, all ten scion levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Iron Will, Improved Initiative (human).'),
        (3, 'Cleric 3: Weapon Focus (your god\'s favored weapon).'),
        (5, 'Cleric 5: Extend Spell. 5 ranks each in Knowledge (planes), Knowledge (religion) and Spellcraft.'),
        (6, 'Divine Scion 1: opposition alignment (evil).'),
        (7, 'Divine Scion 2: Quicken Spell.'),
        (8, 'Divine Scion 3: domain specialization (Luck: divine favor 3/day, +2 Reflex).'),
        (9, 'Divine Scion 4: Spell Penetration. Divine wrath.'),
        (11, 'Divine Scion 6: Persistent Spell.'),
        (12, 'Divine Scion 7: deific defense (DR 2/evil).'),
        (13, 'Divine Scion 8: Greater Spell Penetration. Divine awe.'),
        (15, 'Divine Scion 10: Toughness. True scion: +1 Wisdom.'),
        (17, 'Cleric 7: Heighten Spell.'),
        (19, 'Cleric 9: Maximize Spell.'),
        (20, 'Cleric 10: caster level 20; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Metamagic rod of extend', 'Longer buffs without higher slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Channel energy and domain powers stay at 5th-level strength until 16th.',
          'Most features only work against evil foes.',
          'Weapon Focus is a wasted feat for a caster.'],
    eitr='Under EitR, Weapon Focus covers your god\'s weapon\'s whole group; nothing else changes.',
    ask=[1],
)

EITR_INTRO = ('EitR changes one required feat: Weapon Focus covers a whole weapon group, which includes your god\'s weapon, so it still meets the requirement. '
              'Iron Will is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Class features', 'The skill and spell requirements']

ASK = [
    ('align', 'An alignment identical to your god\'s',
     'Entry needs your alignment to match your god\'s exactly. Agree on your god\'s alignment and domains from your campaign\'s sources, since this guide does not list them.'),
    ('domain', 'Specializing in a domain you lack',
     'Domain specialization can take any domain your god grants, even one you do not have. Agree which domain spells count as "domain spells" for its healing if you lack that domain.'),
]
TRAPS = [
    ['Divine awe works on any foe', 'Only on creatures of your opposed alignment, and only when they fail a save.'],
    ['Domain powers keep growing', 'Only spellcasting advances; domain powers and channel energy stall.'],
    ['The opposed alignment can be your own', 'It must be one you do not have.'],
    ['Deific defense stops everything', 'Weapons of your opposed alignment bypass it.'],
]
