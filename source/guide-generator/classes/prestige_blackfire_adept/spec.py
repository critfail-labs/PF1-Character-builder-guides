"""Blackfire Adept: content. Rules from classes/prestige.md (builder-ref text, Paths of Prestige)."""

NAME, PACKAGE, VERSION, MOTIF = 'Blackfire Adept', 'prestige_blackfire_adept', '1.1', 'book'
TAGLINE = 'a short guide to the Blackfire Adept prestige class, the summoner who breaks planar wards, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Blackfire Adept summons and binds evil outsiders and tears through the wards meant to stop them. It keeps seven of ten levels of '
        'casting and adds a taint that weakens one foe\'s saves, pacts that strengthen called fiends, an unholy-blight-style eruption from high-level '
        'slots, and late abilities that punch through magic circles, dimensional locks and even antimagic. It is a strong conjurer\'s class with a dark theme.')

GLANCE = [
    ('Role', 'Summoner and planar binder: conjured outsiders, debuffs and ward-breaking.'),
    ('Best way in', 'Wizard 5 (enter at 6th): summon monster III at 5th; a human takes both feats at 1st. A cleric 5 enters at 6th too.'),
    ('Strengths', 'Sacred Summons free (standard-action summons of evil-only creatures); blackfire taint for -1 to -3 on saves (worse against conjuration); stronger planar allies and bindings; breaching negates wards against your summons.'),
    ('Weaknesses', 'Three caster levels lost (none at 1st, 5th, 9th); non-good only, and built around evil outsiders; breaching legion\'s extra summons are not under your control.'),
]
BOTTOM = ('A good pick for a non-good conjurer who summons and binds fiends. Enter at 6th as a wizard 5, open fights with [[Blackfire Taint]], and use '
          '[[Sacred Summons]] for standard-action summons of evil-only creatures such as daemons. Agree with your GM how much fiend-calling the campaign will allow.')

HOW = {
    'Alignment': 'Any non-good.',
    'Feats': 'Spell Focus (conjuration) and Augment Summoning (which needs it): two feats, both useful to any summoner.',
    'Skills': 'Knowledge (planes) and Spellcraft, 5 ranks each.',
    'Spells': 'Cast summon monster III: wizard or cleric 5th, sorcerer 6th; some summoners have it as a spell-like ability.',
    'Special': 'Speak Abyssal and Infernal: bonus languages from Intelligence, or Linguistics ranks.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 5, 'Spellcraft': 5}, feats=['Augment Summoning', 'Spell Focus'], spell={'any': 3},
             other=['any non-good alignment', 'speaks Abyssal and Infernal'])

ROUTES = [
    dict(name='Wizard 5', how='Summon monster III at 5th; conjuration specialists come first in summoning. The standard route.', sequence=[['Wizard', 5]]),
    dict(name='Cleric 5', how='Summon monster III is a 3rd-level cleric spell; Knowledge (planes) is a class skill.', sequence=[['Cleric', 5]]),
    dict(name='Sorcerer 6', how='3rd-level spells at 6th; summon monster III must be a spell known.', sequence=[['Sorcerer', 6]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of a spellcasting class at 2nd, 3rd, 4th, 6th, 7th, 8th and 10th; none at 1st, '
                  '5th or 9th. Breaching legion (7th): your pact summons may use their own summoning abilities, but what they call is not under your control.')
FEATURES = '''
4 | Sacred Summons | Bonus feat at 1st, as if you had an evil aura: summon monster cast as a standard action instead of a full round, only when every alignment subtype of the summons matches your aura: with an evil aura alone, that means evil-only creatures such as daemons, not demons or devils. | db=Sacred Summons
4 | Blackfire Taint | At 2nd, a standard action on a foe within 30 feet: +1 on your attacks and caster level checks against it, and -1 on its saves against you (-2 against conjuration), rising to +3/-3 (-4) at 10th; lasts your level in rounds (1 round on a Will save). | db=Blackfire Taint (Su)
4 | Blackfire Pact | At 3rd, 6th and 9th, choose an evil outsider subtype: +1 profane on saves, caster level checks and Cha checks against them, and 2 more HD when calling them with planar ally or binding, with temporary hit points and better resistance to banishment. | db=Blackfire Pact (Su)
4 | Breaching | At 5th, a swift action and a spell slot of the ward\'s level negate magic circles, forbiddance or dimensional lock that block your pact summons; at 10th, even antimagic fields and prismatic spheres. | db=Breaching (Su)
3 | Blackfire Eruption | At 4th, sacrifice a 4th-level or higher slot for unholy blight with +1d8 maximum damage per level above 4th (2d6 against good outsiders); it ignores hardness and disintegrates what it kills. | db=Blackfire Eruption (Sp)
3 | Riftward Breaching | At 10th, an immediate-action eruption on creatures that appear by conjuration within 30 feet; those who fail are sent to an evil Outer Plane. | db=Riftward Breaching (Su)
3 | Accursed Sympathy | At 8th, add your level to damage against a tainted target (swift action), and gain temporary hit points when it dies. | db=Accursed Sympathy (Su)
'''

FEEDERS = '''
4 | Wizard | Conjurers get the most from taint and pacts; enters at 6th.
3 | Cleric | Summon monster III at 5th and Knowledge (planes) as a class skill; domains and channel stall.
3 | Sorcerer | Enters at 7th; summon monster spells cost spells known.
2 | Summoner (Unchained) | Its summon monster spell-like ability qualifies: summon monster III at 5th, so it enters at 6th. The eidolon stalls.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Fiend-caller', rating=3, tags=['casting', 'summoning'],
    pitch='A human conjurer wizard 5 who enters at 6th, summons daemons quickly, binds fiends with pacts, and finishes as a wizard.',
    online='Online at 6th (Sacred Summons); taint at 7th; first pact at 8th; breaching at 10th; riftward breaching at 15th.',
    round='Summon as a standard action; taint the main foe; then a conjuration save-or-suck spell against its lowered saves.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12.'),
           ('Classes', 'Wizard 5, Blackfire Adept 10, wizard 5.'),
           ('School', 'Conjuration specialist; Abyssal and Infernal as bonus languages.')],
    sequence=[['Wizard', 5], ['Blackfire Adept', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten adept levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (conjuration), Augment Summoning (human), Scribe Scroll (bonus).'),
        (3, 'Wizard 3: Superior Summoning.'),
        (5, 'Wizard 5: Improved Initiative, Extend Spell (bonus). Summon monster III.'),
        (6, 'Blackfire Adept 1: Sacred Summons (bonus).'),
        (7, 'Blackfire Adept 2: Greater Spell Focus (conjuration). Blackfire taint.'),
        (9, 'Blackfire Adept 4: Toughness. Blackfire eruption.'),
        (11, 'Blackfire Adept 6: Spell Penetration.'),
        (13, 'Blackfire Adept 8: Quicken Spell.'),
        (15, 'Blackfire Adept 10: Greater Spell Penetration. Riftward breaching.'),
        (17, 'Wizard 7: Iron Will.'),
        (19, 'Wizard 9: Maximize Spell.'),
        (20, 'Wizard 10: Empower Spell (bonus). Caster level 17; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs, and more bonus languages.'),
           ('Magic circle components and a binding diagram', 'For planar binding with your pacts.'),
           ('Pearls of power', 'Breaching and eruption spend spell slots.')],
    weak=['Three caster levels lost: 9th-level spells only at 20th.',
          'Calling fiends has story costs in most campaigns.',
          'Breaching legion\'s extra summons are not yours to command.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Blackfire Adept: Augment Summoning and Spell Focus are unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('fiends', 'Calling fiends',
     'The class is built around summoning and binding evil outsiders. Agree with your GM and the party how much of that the campaign allows, and what it costs in story.'),
    ('sacred', 'Sacred Summons without an aura',
     'You get Sacred Summons "as if she had an evil aura". The feat needs the summons\' alignment subtypes to match your aura exactly, so an evil aura alone covers evil-only creatures (daemons), not chaotic or lawful evil ones (demons, devils). Agree whether your GM reads it that strictly, since the class is built around demons and devils.'),
]
TRAPS = [
    ['Blackfire taint lasts the whole fight', 'Your class level in rounds, or 1 round if the target saves, and it ends if the target moves more than 30 feet away.'],
    ['Breaching works on any ward', 'Only wards that block your pact subtypes\' summons or attacks, and it costs a spell slot of the ward\'s level.'],
    ['Breaching legion summons fight for you', 'Creatures they call are not under your control.'],
    ['Blackfire eruption uses a 3rd-level slot', 'It needs a 4th-level or higher slot.'],
]
