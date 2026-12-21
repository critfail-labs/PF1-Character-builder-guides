"""Tattooed Mystic: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Tattooed Mystic', 'prestige_tattooed_mystic', '1.0', 'book'
TAGLINE = 'a short guide to the Tattooed Mystic prestige class, the Hidden Frontier caster who inks power into their skin, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Tattooed Mystic is a d6, half-BAB Hidden Frontier caster prestige class that keeps 7 of 10 caster levels. Its heart is the mystic '
        'tattoo, picked five times: the best options let you summon as a standard action (pouncing beasts), wrap yourself in an energy '
        'aura after an evocation, or hide while you hold an illusion. It also gives a familiar tattoo, Inscribe Magical Tattoo free, and '
        'better self-made spell tattoos. Entry needs Spell Focus and Hidden Frontier Tattoo, Craft (tattoo) and Spellcraft at 5 ranks, '
        '2nd-level spells and the Hidden Sin Empire language.')

GLANCE = [
    ('Role', 'Full-ish caster who specializes: standard-action summons, an evocation aura, or illusion concealment.'),
    ('Best way in', 'Tattooed sorcerer 5 (enter at 6th): Hidden Frontier Tattoo is a free archetype feat and Craft is a class skill.'),
    ('Strengths', 'Five mystic tattoos, and each can be stacked; pouncing beasts makes summon monster a standard action; a familiar that hides as a tattoo; no slots used by the tattoos.'),
    ('Weaknesses', 'Loses three caster levels (1st, 5th and 9th); Craft (tattoo) ranks do little else; the tattoo-crafting features need rules from Hidden Middle Sea Magic outside the main books.'),
]
BOTTOM = ('A fair pick for a summoner or blaster who likes the Hidden Frontier flavour: enter at 6th as a tattooed sorcerer and spend most '
          '[[Mystic Tattoo]] picks on pouncing beasts so your summons arrive as a standard action. Expect to trail a straight sorcerer by three caster levels.')

HOW = {
    'Feats': 'Spell Focus, then Hidden Frontier Tattoo: two feats. A tattooed sorcerer gets Hidden Frontier Tattoo free at 1st.',
    'Skills': 'Craft (tattoo) and Spellcraft 5 ranks each: 5th level at the earliest.',
    'Spells': 'Any 2nd-level spells: wizard 3, sorcerer or bard 4.',
    'Special': 'Speak Hidden Sin Empire: one rank of Linguistics, or a bonus language if your GM allows it ({{label:ask}} #{lang}).',
}
ENTRY = dict(ranks={'Craft (tattoo)': 5, 'Spellcraft': 5}, feats=['Spell Focus', 'Hidden Frontier Tattoo'], spell={'any': 2},
             other=['speaks Hidden Sin Empire'])

ROUTES = [
    dict(name='Tattooed sorcerer 5', how='Hidden Frontier Tattoo free at 1st; Craft and Spellcraft are class skills; bloodline powers stall.',
         sequence=[['Sorcerer', 5]], free_feats=1),
    dict(name='Wizard 5', how='Spell Focus at 1st, Hidden Frontier Tattoo at 3rd; school powers and bonus feats stall.', sequence=[['Wizard', 5]]),
    dict(name='Bard 5', how='Craft and Spellcraft are class skills; 2nd-level spells at 4th; performances stall.', sequence=[['Bard', 5]]),
    dict(name='Druid 5', how='Pouncing beasts works with summon nature\'s ally; Craft is a class skill, Spellcraft is too; wild shape stalls.', sequence=[['Druid', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Spells: +1 level of a spellcasting class at 7 of 10 levels (not 1st, 5th or 9th). '
                  'd6, 1/2 BAB, good Will, 2 + Int skills. Magical tattoo artist, tattoo mastery and potent tattoos use the magic tattoo '
                  'rules of Hidden Middle Sea Magic, which are not in the reference files.')
FEATURES = '''
5 | Mystic Tattoo | At 2nd and every 2 levels, a tattoo that uses no slot: pouncing beasts (standard-action summons), blistering bands (energy aura), flickering eye (concealment), and four more; most stack. | db=Mystic Tattoo (Su)
3 | Familiar Tattoo | A familiar as the tattooed sorcerer's, which can turn into a tattoo on your skin and keep its special ability. | db=Familiar Tattoo (Su)
2 | Magical Tattoo Artist | At 3rd, Inscribe Magical Tattoo as a bonus feat. | db=Magical Tattoo Artist
2 | Tattoo Mastery | At 7th, use your own ability modifier, feats and caster level for spell tattoos you craft. | db=Tattoo Mastery (Ex)
1 | Skillful Tattooist | At 5th, craft magical tattoos on your own body in half the time. | db=Skillful Tattooist (Ex)
1 | Potent Tattoos | At 9th, +1 caster level when you set a spell tattoo\'s DC from your caster level. | db=Potent Tattoos (Ex)
'''

FEEDERS = '''
4 | Sorcerer | The tattooed sorcerer archetype gives Hidden Frontier Tattoo free; Craft is a class skill; bloodline powers stall.
3 | Wizard | Spell Focus and 2nd-level spells come early; Craft is a class skill; school powers stall.
3 | Druid | Pouncing beasts speeds summon nature\'s ally; Craft and Spellcraft are class skills; wild shape stalls.
2 | Witch | Craft and Spellcraft are class skills; hexes stall.
2 | Bard | Fits the skills; flickering eye and twisting script suit an illusion or enchantment bard; performances stall.
'''

PATH_ROUTE = 'Tattooed sorcerer 5'
PATH = dict(
    name='Inked summoner', rating=3, tags=['casting', 'summoning'],
    pitch='A human tattooed sorcerer 5 who enters at 6th, takes pouncing beasts four times so summon monster up to 9th level is a standard action, and finishes as a sorcerer.',
    online='Online at 7th (pouncing beasts: summon monster I to III as a standard action); each later pick raises the cap by two spell levels, ahead of the summons you can cast.',
    round='Cast summon monster as a standard action with the summons next to you, then move or act again; keep the familiar safe as a tattoo.',
    build=[('Race', 'Human (Hidden Frontier): a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 14, Wis 12, Cha 18 (16 + 2).'),
           ('Classes', 'Sorcerer (tattooed sorcerer) 5, Tattooed Mystic 10, sorcerer 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Sorcerer', 5], ['Tattooed Mystic', 10], ['Sorcerer', 5]],
    multiclass='Tattooed sorcerer to 5, all ten mystic levels, then sorcerer.',
    levels=[
        (1, 'Sorcerer 1: Spell Focus (conjuration), Improved Initiative (human); Hidden Frontier Tattoo (bonus) from tattooed sorcerer. Hidden Sin Empire as a bonus language.'),
        (3, 'Sorcerer 3: Augment Summoning.'),
        (5, 'Sorcerer 5: Superior Summoning. 5 ranks each in Craft (tattoo) and Spellcraft.'),
        (6, 'Tattooed Mystic 1: familiar tattoo.'),
        (7, 'Tattooed Mystic 2: Greater Spell Focus (conjuration). Mystic tattoo (pouncing beasts).'),
        (8, 'Tattooed Mystic 3: Inscribe Magical Tattoo (bonus) from magical tattoo artist.'),
        (9, 'Tattooed Mystic 4: Spell Penetration. Mystic tattoo (pouncing beasts, 5th level).'),
        (10, 'Tattooed Mystic 5: skillful tattooist.'),
        (11, 'Tattooed Mystic 6: Extend Spell. Mystic tattoo (pouncing beasts, 7th level).'),
        (12, 'Tattooed Mystic 7: tattoo mastery.'),
        (13, 'Tattooed Mystic 8: Greater Spell Penetration. Mystic tattoo (pouncing beasts, 9th level).'),
        (14, 'Tattooed Mystic 9: potent tattoos.'),
        (15, 'Tattooed Mystic 10: Iron Will. Mystic tattoo (blistering bands).'),
        (17, 'Sorcerer 7: Toughness.'),
        (19, 'Sorcerer 9: Quicken Spell.'),
    ],
    items=[('Headband of alluring charisma', 'More spells and higher DCs.'),
           ('Rod of extend metamagic', 'Longer-lasting summons without Extend slots.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Three caster levels are lost (summon monster IX comes late).',
          'Bloodline powers stall for ten levels.',
          'Pouncing beasts needs the summons to appear next to you.'],
    eitr='',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Spell Focus or Hidden Frontier Tattoo, so entry does not change. Nothing in the sample build depends on EitR.')
EITR_EXTRA = []
EITR_NOT = ['Every entry requirement', 'Class features', 'The sample build']

ASK = [
    ('lang', 'Hidden Sin Empire as a bonus language',
     'The class needs you to speak Hidden Sin Empire, a dead language. Agree with your GM whether a Hidden Frontier can take it as a bonus language for high Intelligence or must buy it with a Linguistics rank.'),
    ('familiar', 'Do mystic levels improve the familiar?',
     'Familiar tattoo is "exactly like" the tattooed sorcerer\'s, which counts sorcerer levels for the familiar. Agree with your GM which levels set your familiar\'s powers, and whether a tattooed sorcerer gets a second familiar or keeps one.'),
    ('tattoo', 'Magic tattoo rules',
     'Magical tattoo artist, skillful tattooist, tattoo mastery and potent tattoos use the magic and spell tattoo rules from Hidden Middle Sea Magic, which are not in the reference files. Agree with your GM how they work at your table.'),
]
TRAPS = [
    ['Pouncing beasts works however you summon', 'Only when every summoned creature appears adjacent to you, and only up to the spell level the tattoo allows (3rd, +2 per extra pick).'],
    ['Mystic tattoos take magic item or tattoo slots', 'They do not.'],
    ['Blistering bands works with any spell', 'Only an evocation spell that deals energy damage, and it costs a swift action.'],
    ['The class advances casting every level', 'Only 7 of 10 levels: 1st, 5th and 9th add none.'],
]
