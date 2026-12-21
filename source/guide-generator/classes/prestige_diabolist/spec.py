"""Diabolist: content. Rules from classes/prestige.md (builder-ref text, Book of the Damned)."""

NAME, PACKAGE, VERSION, MOTIF = 'Diabolist', 'prestige_diabolist', '1.1', 'book'
PREVIOUS = '1.0 (rules review: hellfire ray\'s spell text, now in the reference files, is described; infernal transport can neither enter nor leave warded areas)'
TAGLINE = 'a short guide to the Diabolist prestige class, the caster who bargains with Hell, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Diabolist is a lawful evil caster sworn to a power of Hell. It keeps nine of ten levels of casting, gains an imp familiar, turns energy '
        'spells into hellfire, halves the price called devils ask, gets its patron\'s three boons years early, and adds dimension door, teleport and '
        'hellfire ray as spell-like abilities. It is a strong summoner-caster for an evil campaign, but entry needs a devil already called and bound, '
        'which sets a late start.')

GLANCE = [
    ('Role', 'Evil caster and devil-caller with an imp familiar.'),
    ('Best way in', 'Cleric 7 (enter at 8th): lesser planar ally is a 4th-level cleric spell, so a cleric can call the devil at 7th. A wizard must wait for lesser planar binding at 9th.'),
    ('Strengths', 'Only one caster level lost; an imp familiar with extra spell-like abilities; free Augment Summoning; all three patron boons by 9th; devils at half price; dimension door or teleport twice a day; hellfire ray twice a day.'),
    ('Weaknesses', 'Lawful evil and an infernal patron only; entry needs a successful devil-calling first; d6 and 2 + Int skills; the hellfire damage rules and the boons are outside the reference files; school, domain or bloodline features stall.'),
]
BOTTOM = ('A good pick for an evil cleric or wizard in a campaign about Hell. Enter at 8th as a cleric 7, keep the imp familiar close, '
          'and use [[Infernal Bargain]] to make planar ally affordable. Read your patron\'s boons with your GM first.')

HOW = {
    'Alignment': 'Lawful evil.',
    'Feat': 'Fiendish Obedience (Knowledge (religion) 3 ranks).',
    'Skills': 'Knowledge (planes), Knowledge (religion) and Spellcraft, 7 ranks each.',
    'Language': 'Infernal: an Int bonus language or Linguistics.',
    'Spells': 'Cast conjuration spells of two different levels: 2nd-level spells for most casters.',
    'Special': 'Worship an infernal patron; have called and commanded a devil with lesser planar ally or binding: cleric 7th, wizard 9th.',
}
ENTRY = dict(ranks={'Knowledge (planes)': 7, 'Knowledge (religion)': 7, 'Spellcraft': 7}, feats=['Fiendish Obedience'], spell={'any': 2},
             other=['lawful evil', 'speaks Infernal', 'worships an infernal patron', 'has called and commanded a devil'])

ROUTES = [
    dict(name='Cleric 7', how='Lesser planar ally (4th-level cleric spell) at 7th; all three skills are class skills. The standard route.', sequence=[['Cleric', 7]], spell={'divine': 4}),
    dict(name='Oracle 8', how='Lesser planar ally at 8th; all three skills are class skills; revelations stall.', sequence=[['Oracle', 8]], spell={'divine': 4}),
    dict(name='Wizard 9', how='Lesser planar binding (5th-level) at 9th; skills come easily; school powers stall later.', sequence=[['Wizard', 9]], spell={'arcane': 5}),
]

FEATURES_INTRO = ('No new proficiencies. Spells per day: +1 level of a spellcasting class at 2nd to 10th, none at 1st. d6, 1/2 BAB, good Will, 2 + Int skills. '
                  'Infernal charisma (+2 to +6 on Charisma checks with devils) and heresy (+2 to +4 to research devils\' names) help in play.')
FEATURES = '''
4 | Imp Familiar | An imp familiar, as arcane bond with Improved Familiar; levels stack with other familiar classes. More at-will and daily spell-like abilities for the imp at 5th and 8th, and telepathy to 1 mile. | db=Imp Familiar (Ex)
4 | Diabolic Boon | Your patron\'s three boons at 3rd, 6th and 9th, in the category you chose. Their text is in each patron\'s entry (unverified here). | db=Diabolic Boon (Ex, Sp, or Su)
4 | Infernal Transport | At 6th, dimension door twice a day, or both uses for one teleport; it cannot enter or leave areas warded against evil creatures. | db=Infernal Transport (Sp)
3 | Channel Hellfire | At 2nd, Cha-modifier times a day, a free action turns an energy spell\'s damage to hellfire (lawful, evil). The hellfire rules are outside the reference files (unverified). | db=Channel Hellfire (Su)
3 | Infernal Bargain | At 2nd, an opposed Charisma check halves the price a called devil asks. | db=Infernal Bargain (Ex)
3 | Augment Summoning | Augment Summoning free at 3rd. | db=Augment Summoning (Ex)
3 | Hellfire Ray | At 8th, hellfire ray twice a day as a spell-like ability: a ranged touch ray for 1d6 per caster level (max 15d6), half of it fire and half unholy damage that fire resistance does not reduce; more rays from caster level 15. | db=Hellfire Ray (Sp)
3 | Master Conjurer | At 10th, call a devil whose name you know as a standard action and bargain as a move action, with half your Bluff, Diplomacy or Intimidate. | db=Master Conjurer (Ex)
2 | Hellish Soul | At 5th, you can be resurrected normally unless Hell itself wanted you dead. | db=Hellish Soul (Ex)
2 | Infernal Charisma | +2 on Charisma checks with devils, +4 at 4th, +6 at 7th. | db=Infernal Charisma (Ex)
2 | Obedience | A daily obedience; choose evangelist, exalted or sentinel at 1st. Missing it costs the class\'s abilities, including the casting it advanced. | db=Obedience (Ex)
1 | Heresy | +2 on research into devils\' sigils and true names, +4 at 9th. | db=Heresy (Ex)
1 | Damned | When you die, your soul goes to Hell; resurrection needs a caster level check (DC 10 + your level) until hellish soul at 5th. | db=Damned (Ex)
'''

FEEDERS = '''
4 | Cleric | Enters at 8th; all three skills are class skills and the call comes first. Domains and channel stall.
3 | Wizard | Enters at 10th; strong conjurer, but school powers stall and the entry is late.
3 | Oracle | Enters at 9th; revelations stall.
2 | Sorcerer | Enters at 11th; the infernal bloodline fits, but entry is very late.
'''

PATH_ROUTE = 'Cleric 7'
PATH = dict(
    name='Hellbound priest', rating=3, tags=['casting', 'summoning'],
    pitch='A human cleric 7 who calls a devil at 7th, enters at 8th, works with an imp and the patron\'s boons, and finishes as a cleric.',
    online='Online at 8th (imp familiar); hellfire and cheap devils at 9th; Augment Summoning and first boon at 10th; infernal transport at 13th.',
    round='Summon reinforced devils, cast your strongest spell, and let the imp scout and carry messages by telepathy.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 13, Con 14, Int 12, Wis 18 (16 + 2), Cha 14.'),
           ('Classes', 'Cleric 7, Diabolist 10, cleric 3.'),
           ('Alignment', 'Lawful evil; Infernal from Linguistics or Intelligence.')],
    sequence=[['Cleric', 7], ['Diabolist', 10], ['Cleric', 3]],
    multiclass='Cleric to 7, all ten diabolist levels, then cleric.',
    levels=[
        (1, 'Cleric 1: Spell Focus (conjuration), Improved Initiative (human).'),
        (3, 'Cleric 3: Fiendish Obedience. 3 ranks of Knowledge (religion).'),
        (5, 'Cleric 5: Extend Spell.'),
        (7, 'Cleric 7: Toughness. Lesser planar ally; a devil called and commanded.'),
        (8, 'Diabolist 1: imp familiar, obedience (exalted), damned.'),
        (9, 'Diabolist 2: Quicken Spell. Channel hellfire, infernal bargain.'),
        (10, 'Diabolist 3: Augment Summoning (bonus). First boon.'),
        (11, 'Diabolist 4: Superior Summoning.'),
        (13, 'Diabolist 6: Persistent Spell. Second boon; infernal transport.'),
        (15, 'Diabolist 8: Spell Penetration. Hellfire ray.'),
        (16, 'Diabolist 9: third boon.'),
        (17, 'Diabolist 10: Greater Spell Penetration. Master conjurer.'),
        (19, 'Cleric 9: Iron Will.'),
        (20, 'Cleric 10: caster level 19; 9th-level divine spells.'),
    ],
    items=[('Headband of inspired wisdom', 'Spells and DCs.'),
           ('Pearls of power', 'Recover the slots spent on calling devils.'),
           ('Amulet of natural armor for the imp', 'The familiar is a target.')],
    weak=['Only fits an evil campaign with devil worship.',
          'Entry not before 8th, and later for arcane casters.',
          'Domains and channel stay at 7th-level strength until 18th.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not touch the Diabolist: Fiendish Obedience is unchanged, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('evil', 'An evil character in your campaign',
     'The class is lawful evil and sworn to a power of Hell. Agree with your GM and the group that this fits the campaign.'),
    ('boons', 'Your patron\'s obedience, boons and hellfire',
     'Boons and the hellfire damage rules are in Book of the Damned, outside the reference files (hellfire ray\'s spell text is in them). Read them with your GM before choosing evangelist, exalted or sentinel.'),
    ('call', 'Calling the devil for entry',
     'Entry needs a devil called with lesser planar ally, lesser planar binding "or a similar spell". Agree whether a scroll or an ally\'s casting counts, which could allow earlier entry.'),
]
TRAPS = [
    ['Infernal bargain works on summons', 'Only on called devils, such as with planar ally, not summoned ones.'],
    ['Infernal transport goes anywhere', 'It cannot enter or leave areas warded against evil creatures.'],
    ['Boons stack with Fiendish Obedience boons', 'The class gives the same three boons earlier; it does not add more.'],
    ['Skipping the obedience only costs the boons', 'It costs all diabolist abilities, including the casting the class advanced.'],
]
