"""Mythic Hierophant tome: content. Rules from classes/mythic-paths.md and the hierophant path-ability reference; tiers from data/mythic-tiers.json.
Hidden Ascension Stone deity abilities come from classes/common/mythic_starstone.py."""
from classes.common import mythic_path_tome, mythic_starstone

PATH, PACKAGE, VERSION, MOTIF = 'Hierophant', 'mythic_hierophant', '1.2', 'leaf'
PREVIOUS = 'MathFinder 1e Mythic Hierophant Guide v1.1.pdf (v1.2: Bleed Holy Power counts 4 levels higher, not double dice; Enduring Blessing notes its tier-6 second pick; the Miracle Worker no longer takes the Extra Mythic Power feat twice; five shared mythic feat notes corrected)'
TAGLINE = 'a tome for the hierophant path, the mythic divine caster, in MathFinder 1st Edition'
CASTER = True
N_PATHS = 7
PATHS_SUB = 'Seven mythic hierophants, planned tier by tier'
COVERS_EXTRA = ['Hidden Ascension Stone deity abilities']

LEAD = ('The hierophant channels divine power directly: spells cast without a slot, healing that spills onto the whole party, domains four levels '
        'stronger, and a body that refuses to stay down. This tome explains the mythic rules every hero uses, then rates the divine surge, all 55 '
        'hierophant path abilities, the Hidden Ascension Stone deity abilities, every universal ability and the mythic feats a divine caster wants, and plans seven '
        'Build Paths tier by tier.')

GLANCE = [
    ('Role', 'The path text makes you a conduit to the divine: heal and help your allies through miracles, or, as a servant of nature, protect the '
             'wild and bring its fury to those who defile it.'),
    ('Classes', 'The path text names clerics, druids and oracles first, and adds inquisitors and paladins. Warpriests, shamans and hunters use it well, '
                'and psychic casters can count their spells as divine.'),
    ('Path features', '+4 bonus hit points per tier; **divine surge** at tier 1; a path ability every tier; **divine vessel** at tier 10.'),
    ('Strengths', 'A free spell every round, the best mythic healing in the game, channel energy shaped and stored, domains and buffs that last all day.'),
    ('Weaknesses', 'Fewer raw-power abilities than the archmage, and many abilities need a specific class feature (channel energy, domains, wild shape). '
                   'Spells and surge share one small pool.'),
]

ROLES = '''
5 | Healer | [[Abundant Healing]], [[Life Current]], [[Overflowing Grace]] and [[Undying Healer]]: nobody dies on your watch. | ref=no
5 | Divine caster | [[Recalled Blessing]] or [[Inspired Spell]], [[Divine Metamastery]] and [[Mythic Domain]] make every spell count. | ref=no
4 | Buffer | [[Enduring Blessing]] makes long buffs last 24 hours; [[Divine Metamastery]] quickens the rest. | ref=no
4 | Nature priest | [[Mythic Wild Shape]], [[Pack Wild Shape]], [[Blessed Companion]] and [[Beast\'s Fury]] for a druid or hunter. | ref=no
3 | Channeler | [[Shape Channel]], [[Contingent Channel Energy]] and [[Hand of Mercy]] turn channel energy into a precise tool. | ref=no
3 | Divine warrior | [[Hurling Vengeance]], [[Instrument of Faith]] and [[Faith\'s Reach]] for a warpriest, inquisitor or paladin. | ref=no
'''

GLANCE_BOTTOM = ('Take [[Recalled Blessing]] (a free prepared spell for 1 use), then [[Mythic Domain]] or [[Overflowing Grace]], and the [[Mythic Spellcasting]] '
                 'universal ability. Pick [[Divine Metamastery]] or [[Abundant Healing]] at tier 3 and [[Conduit of Divine Will]] at tier 6. Agree the '
                 'campaign\'s mythic pace first (Ask Your GM #{campaign}). A Hidden Ascension Stone hierophant adds Divine Patron (Ask Your GM #{realms}).')

BUDGET = ('Every mythic choice competes for one daily pool: Recalled Blessing or Inspired Spell (1 use per spell), every mythic spell (1 use, more '
          'augmented), surge on saves, and abilities like Conduit of Divine Will and Divine Metamastery. At tier 1 you have 5 uses. Many hierophant '
          'abilities spend channel energy instead ([[Hand of Mercy]], [[Bleed Holy Power]]) or work for free ([[Life Current]], [[Abundant Healing]]), '
          'which stretches the pool. [[Extra Mythic Power]] is still a staple.')

BUILDING = dict(
    feats='**Plan Selective Channeling, Spell Focus, Augment Summoning or Natural Spell: each is a mythic feat later.**',
    path_pick='**Hierophant for any divine caster.** Psychic casters can count their spells as divine (a permanent choice; Heroes of MathFinder World pg. 28, Mythic Occult Classes). Front-line paladins may prefer guardian.',
    tier1='**Recalled Blessing for nearly everyone; Inspired Spell for a utility caster; Beast\'s Fury for a companion.**',
    scores='**Your casting score first** (Wis or Cha): +1 to every save DC and more bonus spells each even step.',
    budget='**Surge spells cost 1 use each, and mythic spells more.** Lean on the abilities that cost channel energy or nothing.',
    weak='**Many abilities need a class feature:** check you have channel energy, domains or wild shape before rating an ability for yourself.',
)

CAPSTONE = ('Non-mythic creatures targeted by your spells roll their saves twice and take the lower result. Healing on you is always maximized. '
            'You gain DR 10/epic, and once a round, when you take more than 20 damage after DR, you regain 1 use.')

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs 1 use of mythic power. Inspired Spell matches the archmage\'s Wild Arcana; '
              'Beast\'s Fury is the same as the guardian\'s.')
CALL = '''
5 | Recalled Blessing | Cast a divine spell you prepared today or know, without a slot (the text names no action type: Ask Your GM). No metamagic. Non-mythic foes roll saves twice; healing and caster level checks to cure roll twice. A second spell for 1 use, and better healing. | ref=no
4 | Inspired Spell | Standard action: cast any spell on your divine class, domain or mystery lists of a level you can cast, casting time a standard action or less, at +2 caster level, with metamagic you know. The utility pick. | ref=no
3 | Beast\'s Fury | Swift action: your animal companion, cohort, eidolon, familiar or bonded mount moves its speed and makes a natural attack, rolled twice, ignoring DR. Rated for druids and hunters with a strong companion. | ref=no
'''
CALL_BOTTOM = ('[[Recalled Blessing]] for almost every hierophant: an extra heal or buff when you need it, and non-mythic foes roll twice against your '
               'save spells. [[Inspired Spell]] if you want the whole cleric or druid list on demand. [[Beast\'s Fury]] for a companion build.')

ABIL_INTRO = ('Grouped by what they do. An ability that needs a class feature (channel energy, domains, wild shape, a companion) is rated for the characters who have it.')

ABILITIES = [
    ('Spell power', 'Making divine spells stronger, cheaper and longer.', '''
5 | Divine Metamastery | Swift action, 1 use: for 10 rounds apply one metamagic feat you know (up to +1 level) to every divine spell, with no higher slot or casting time; scrolls, staves and wands too. Retakes raise the limit. Quicken every buff. | req=more than once
5 | Conduit of Divine Will | Standard action, 1 use: channel energy, lay on hands or cast any domain spell you could prepare, and gain spell resistance 10 + tier and +4 AC for tier rounds. |
4 | Mythic Domain | Domain powers work as if 4 levels higher; once a day, 1 use refreshes them all. Oracles apply it to revelations. | req=domains or a mystery
4 | Enduring Blessing | A spell of 10 minutes per level or longer on one willing target lasts 24 hours (one such spell per creature). Taken again at tier 6, it also works on 1 minute per level spells. | can_take=twice
4 | Divine Potency | Four bonus 1st-level divine slots for one class; each retake gives four of the next level. | req=more than once
4 | Eldritch Breach | Roll caster level checks twice (take the better) to dispel, beat spell resistance or affect a target. |
3 | Faith\'s Reach | Divine touch spells reach 30 ft. as ranged touches. Healing from the back line. |
3 | Enhance Magic Items | + half tier caster level on potions, scrolls, staves and wands; 1 use instead of a charge. |
3 | Mighty Summons | Your summons gain DR 5/epic, and multi-creature summons call one more; 1 use gives a single summon the agile or savage template. |
3 | Divine Guardian | Full round, 1 use: summon one creature as summon monster of half your tier (only one at a time). |
3 | Arcane Knowledge | Three 1st-level sorcerer/wizard or bard spells join your list; retakes add higher levels. | req=more than once
2 | Domain Immunity | Immune to harmful spells on your domain list; 1 use turns one back. | req=domains or a mystery
2 | Symbol of the Holy | A wooden holy symbol that replaces material components up to 50 gp per tier. |
2 | Flexible Counterspell | Immediate action, 1 use: counter a spell with any spell or slot of equal or higher level. |
2 | Inverted Spontaneous Casting | Spontaneously cast the opposite of cure or inflict, one slot higher. | req=spontaneous cure or inflict
2 | Hear the Word | 1 use: augury-type spells take a standard action and answer in your god\'s voice, + tier on Diplomacy and Intimidate for those who hear. |
2 | Psychic Healing | Single-target healing spells reach any creature you share a telepathic bond with, up to 1 mile per tier. | req=6th tier
'''),
    ('Healing and channeling', 'The hierophant\'s best-known role.', '''
5 | Abundant Healing | Healing over a target\'s maximum flows to adjacent injured allies, one after another. |
5 | Life Current | Natural 1s on healing and channel dice count as 2s; each retake raises the floor (up to four times). | req=up to four times
4 | Overflowing Grace | Creatures at full hit points after your positive-energy healing gain +1 sacred on attacks, skills, ability checks and saves for 1 minute. |
4 | Undying Healer | While you are unconscious, a ghostly image of you flies 30 ft. and heals with your spells and abilities. |
4 | Relentless Healing | Free action, 1 use: heal a creature dead for under a round, which returns if raised above the death threshold. |
4 | Hand of Mercy | Spend a channel to remove dazed, fatigued, shaken, sickened or staggered; more conditions at tiers 6 and 9. | req=channel energy
3 | Shape Channel | Standard action, 1 use and 1 channel: channel in a cone, cylinder or line; damage channels can be reduced to spare foes. | req=channel energy
3 | Contingent Channel Energy | 1 use and 1 channel: store a channel that triggers on a condition you set. | req=channel energy
3 | Water of Life | Potions you drink are maximized; turn a spell into a temporary potion. |
3 | Empathic Healing | 1 use: move 10 damage per tier from a touched ally to yourself; 2 uses move a disease or poison. |
3 | Mythic Treatment | 1 use with a touch treatment: a new save against a Fortitude or Will effect, at + half tier. Rated for mesmerists. | req=touch treatment
2 | Alter Channel | Immediate action, 1 use: flip an enemy\'s opposite channel to change who it affects or whether it heals or harms. | req=channel energy
2 | Bleed Holy Power | Immediate action, a channel: when undead hit you in melee, channel at them (focused on the one that hit you, you count as 4 levels higher for it). | req=positive channel
2 | Channel Shockwave | Spend a channel on a critical hit against an opposed-alignment creature to add channel damage. | req=channel energy
2 | Shielding Phantom | Spiritual interference bonuses rise by half tier. Rated for spiritualists. | req=spiritual interference
'''),
    ('Nature and companions', 'For druids, hunters, shamans and rangers.', '''
5 | Mythic Wild Shape | One wild shape form no longer counts against your daily uses; take again for more forms. | req=wild shape
4 | Blessed Companion | Your companion gains DR 5/epic, 10 at tier 6 and 15 at tier 9 if retaken. | req=up to three times
4 | Pack Wild Shape | 1 use: up to tier allies share your wild shape form and its duration. | req=wild shape
3 | Mythic Companion | Your animal companion, cohort, eidolon, familiar or mount can surge tier times a day. |
3 | Animal Friend | Wild empathy as a free action once a round, + tier to influence animals. |
2 | Plantbringer | Plants within a mile grow at double speed; allied plant creatures nearby gain fast healing equal to your tier. |
2 | Tongue of the Land | Animals, elementals, fey and plants understand your Druidic. |
2 | Flowers in Your Footsteps | Standard action, 1 use: a 60-ft. aura of overgrowth that follows you for 1 minute per tier. |
'''),
    ('Faith in battle', 'For warpriests, inquisitors and paladins.', '''
3 | Hurling Vengeance | Throw your deity\'s favored weapon or bonded weapon as returning; 1 use returns it after each throw in a full attack. |
3 | Instrument of Faith | DR 15/- against your deity\'s favored weapon; 1 use disarms or sunders every foe within 60 ft. wielding it. |
3 | Heathen Slayer | +2 to attack, damage and several skills against followers of a rival deity (+4 at tier 6). | req=more than once
3 | Servant of Balance | Confirmed critical hits on you deal normal damage (their other effects still apply). |
2 | Overcome Curse | Immune to curses, and you can use cursed items\' useful functions. |
2 | Puppet Master | Standard action, uses equal to half its HD: raise a creature slain within tier rounds as your puppet for tier rounds. |
2 | Mind to Mindlessness | Standard action, 1 use: wipe the mind of an intelligent undead (Will negates). | req=needs the Cenotaph; ask={realms}
'''),
    ('Knowledge, travel and the faithful', '', '''
3 | Sustained by Faith | No food, water or sleep; regain rest-based abilities with an hour of meditation; from tier 3, 1 use removes the need to breathe. |
3 | Insightful Interaction | + half tier on trained Wis skills; 1 use: Wis + half tier for Bluff, Diplomacy and Intimidate for an hour. |
2 | Impeccable Intuition | Always notice concealed information, concealed emotion or secret messages from non-mythic creatures (choose one). |
2 | Alignment Insight | Detect the alignment of outsiders you see, and the alignment and deity of divine casters. |
2 | Divine Countenance | Creatures within one step of your alignment start one step friendlier. |
2 | Pilgrim of the Waves | Breathe water, walk on it, or walk along the bottom. |
2 | Pilgrim of the Sky | Walk on clouds; ignore altitude. |
1 | Endless Bounty | Keep casting create food and water to feed a city (heroes\' feast at tier 6). |
'''),
]
ABIL_BOTTOM = ('Every hierophant: [[Mythic Domain]] or [[Overflowing Grace]] at tier 1, [[Divine Metamastery]] or [[Abundant Healing]] at tier 3, and '
               '[[Conduit of Divine Will]] at tier 6. Healers add [[Life Current]] and [[Undying Healer]]; druids [[Mythic Wild Shape]] and [[Blessed Companion]].')

UNIVERSAL = {
    'Extra Mythic Power': 5, 'Extra Mythic Feat': 3, 'Legendary Item': 4, 'Mythic Spellcasting': 5, 'Enhanced Ability': 3,
    'Pure Destiny': 3, 'Unchanging': 3, 'Fearless': 3, 'Pure Body': 2, 'Pure Senses': 2, 'Sleepless': 2, 'Mythic Presence': 2,
    'Mythic Sight': 3, 'Farwalker': 2, 'Tongues': 2, 'Pierce the Darkness': 2, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 2,
    'Commune with Power': 3, 'Ultimate Versatility': 3, 'Beyond Morality': 2, 'Divine Source': 3,
    'Display of Strength': 1, 'Display of Dexterity': 1, 'Display of Constitution': 2, 'Display of Intelligence': 1, 'Display of Wisdom': 2,
    'Display of Charisma': 2, 'Interplanar Prestige': 2, 'Binding Ritual': 2, 'Returning Flasks': 1, 'Splash Back': 1, 'Mythic Burn': 1,
    'Borrow Mythic Power': 2, 'Mythic Contact': 1, 'Occult Mastery': 2, 'Phantom Possession': 1, 'Seal of the Star Tower': 2,
    'Voice of the Spire': 2, 'Spellscarred': 3, 'Defy Death': 3, 'Hidden Name 434 Physiology': 1, 'Touched by the Depths': 1, 'Dampen Magic': 2,
    'Telepathic Mindlink': 2, 'Waters of Contemplation': 2, 'Mortal Herald': 2, 'As Foretold': 3, 'Seat of Power': 2,
}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ Recalled Blessing and mythic spells drain the pool: take it early.',
    'Mythic Spellcasting': '+ The core of a mythic caster; take it (or Mythic Spell Lore) at tier 1 or 2.',
    'Legendary Item': '+ A holy symbol, staff or phylactery.',
    'Enhanced Ability': '+ Your casting score: +1 DC.',
    'Divine Source': '+ The hierophant\'s natural road to godhood: grant spells to your own followers.',
    'Commune with Power': '+ A daily commune with your god.',
}
UNIVERSAL_BOTTOM = ('[[Mythic Spellcasting]] and [[Extra Mythic Power]] first. Then [[Legendary Item]], [[Divine Source]] if your campaign heads toward '
                    'godhood, and [[Pure Destiny]] or [[Defy Death]] for defence.')

FEATS_SUB = 'The mythic feats a divine caster wants, by role'
FEATS = ['Mythic Spell Lore', 'Mythic Spell Focus', 'Mythic Spell Penetration', 'Mythic Augment Summoning', 'Mythic Eschew Materials',
         'Mythic Spell Mastery', 'Mythic Spontaneous Metafocus', 'Mythic Improved Counterspell', 'Ascendant Spell (Metamagic)',
         'Mythic Selective Channeling', 'Mythic Improved Channel', 'Mythic Alignment Channel', 'Mythic Elemental Channel', 'Mythic Channel Smite',
         'Mythic Turn Undead', 'Mythic Command Undead', 'Mythic Undead Master', 'Mythic Natural Spell', 'Mythic Elemental Focus',
         'Mythic Weapon Focus', 'Mythic Power Attack', 'Mythic Shield Focus',
         'Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge',
         'Mythic Improved Initiative', 'Mythic Toughness', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes', 'Mythic Iron Will', 'Mythic Dodge']
FEATS_BOTTOM = ('Slot 1: [[Mythic Spell Lore]]. Then [[Mythic Selective Channeling]] for a channeler, [[Mythic Spell Focus]] and [[Mythic Spell Penetration]] '
                'for a save caster, [[Mythic Natural Spell]] for a druid, and [[Extra Mythic Power]].')

CLASSES_INTRO = ('The hierophant stacks on any class but works best with divine spells (and psychic spells counted as divine). It pays most on a full '
                 'divine caster with channel energy, domains or wild shape.')
CLASSES = '''
5 | Cleric | Named first by the path. Channel energy and domains unlock most hierophant abilities; Recalled Blessing heals or buffs on demand. |
5 | Oracle | Named by the path. Mythic Domain works with revelations; Recalled Blessing on spells known. |
5 | Druid | Named by the path. [[Mythic Wild Shape]], [[Pack Wild Shape]], [[Blessed Companion]] and domains. |
4 | Shaman | A full divine caster with spirits and hexes; most spell abilities work, though not the channel ones. |
4 | Warpriest | Self-buffs with [[Enduring Blessing]] and [[Divine Metamastery]]; [[Hurling Vengeance]] with the deity\'s weapon. |
4 | Inquisitor | Named by the path. A 6-level caster with domains or inquisitions; [[Heathen Slayer]] and [[Instrument of Faith]] fit. |
3 | Paladin | Named by the path. Lay on hands works with [[Overflowing Grace]] and [[Conduit of Divine Will]]; guardian is a strong rival. |
3 | Hunter | A companion class: [[Beast\'s Fury]], [[Blessed Companion]] and [[Mythic Companion]]. |
3 | Psychic | Psychic spells can count as divine; [[Psychic Healing]] was written for psychic casters. |
3 | Spiritualist | [[Shielding Phantom]] and psychic spells counted as divine. |
2 | Ranger | A small divine list; trickster or champion usually suits better. |
2 | Antipaladin | Negative-energy healing works with [[Life Current]] and [[Conduit of Divine Will]]. |
'''

TRAPS = [
    ['Recalled Blessing works with metamagic', 'No metamagic can be added. Use Divine Metamastery or prepared metamagic.'],
    ['Inspired Spell needs the spell prepared', 'It doesn\'t: any spell on your divine lists of a level you can cast, with a casting time of a standard action or less.'],
    ['Enduring Blessing works on every buff', 'Only spells of 10 minutes per level or longer (1 minute per level after a second pick at tier 6) on one willing target, and only one such spell per creature.'],
    ['Abundant Healing works at range', 'Excess healing flows only to allies adjacent to you.'],
    ['Domain abilities work for any class', 'Mythic Domain and Domain Immunity need domains (or an oracle\'s mystery); the channel abilities need channel energy.'],
    ['Divine vessel affects every foe', 'Rolling saves twice applies only to non-mythic creatures.'],
]
FAQS = [
    ('How do Hidden Ascension Stone deity abilities work?', 'Take Divine Patron (tier 1) if your deity accepts you. From tier 3 you may take your deity\'s modified '
     '3rd-tier ability; if you already have the base ability it becomes the modified one. The deity also grants a bonus path ability from another path.', ['Divine Patron']),
]
GAMBIT = [['Hierophants and EitR', 'EitR changes very few caster feats; the hierophant plans in this tome mostly don\'t change (see The Elephant in the Room).']]


def starstone(g, ask):
    c = g.chapter('Hidden Ascension Stone Deity Abilities', 'For hierophants who ascend with the Hidden Ascension Stone', key='starstone')
    c.p('A hero who ascends by passing the Test of the Hidden Ascension Stone (Mythic Realms) can petition a deity. If accepted, take **Divine Patron** at tier 1. '
        'From tier 3 you may take your deity\'s modified version of a 3rd-tier hierophant ability; if you already have the base ability, it becomes the '
        'modified one. Each deity also grants a bonus path ability from another path. These need a Hidden Ascension Stone campaign '
        f'(Ask Your GM #{ask["realms"]}).', 'body')
    c.rated('starstone', mythic_starstone.rows(), extra='req', sort=True)
    c.bottom('Divine Patron is worth a tier-1 pick on its own for +2 caster level on yourself and your god\'s followers. The best deity versions: '
             '[[starstone:Hidden Sun Goddess (Life Current)|Hidden Sun Goddess]] for a healer, [[starstone:Hidden Star Goddess (Divine Potency)|Hidden Star Goddess]] and '
             '[[starstone:Hidden Perfection God (Divine Metamastery)|Hidden Perfection God]] for a caster.')


EXTRA_CHAPTERS = [starstone]


def _path(c, *args, **kw):
    mythic_path_tome.plan(c, PATH, *args, **kw)


def build_paths(c, ask):
    A, R = ask['eitr'], ask['realms']
    _path(c, 'The Miracle Worker', 5, ['healer', 'default'], 'Cleric',
          'A life cleric whose channels never roll low, whose excess healing flows onto the whole front line, and whose ghost keeps healing after the cleric falls.',
          'Tier 1 ([[Recalled Blessing]] and [[Overflowing Grace]]); peaks at tier 6 with [[Undying Healer]].',
          'Buff or attack normally. When the party is hurt, channel: [[Life Current]] lifts the low dice, [[Abundant Healing]] passes the excess on, and '
          'full-health allies gain [[Overflowing Grace]]. [[Recalled Blessing]] recasts your best heal for 1 use.',
          [('Base class', '[[class:Cleric]] of a healing god (Healing or Sun domain).'), ('Race', 'Human or aasimar.'),
           ('Scores', 'Str 8, Dex 13, Con 14, Int 10, Wis 18, Cha 12.'), ('Divine surge', '[[Recalled Blessing]].'),
           ('Mythic scores', 'Wis at tiers 2, 4, 6 and 10; Cha at 8.'), ('Normal feats', '[[Selective Channeling]], [[Extra Channel]], [[Improved Channel]], [[Quicken Spell]].')],
          [(1, '[[Overflowing Grace]]; [[Mythic Selective Channeling]]'), (2, '[[Mythic Domain]]; +2 Wis'),
           (3, '[[Abundant Healing]]; [[Mythic Spell Lore]]'), (4, '[[Life Current]]; +2 Wis'),
           (5, '[[Hand of Mercy]]; [[Extra Mythic Power]]'), (6, '[[Undying Healer]]; +2 Wis'),
           (7, '[[Life Current]] again; [[Mythic Improved Channel]]'), (8, '[[Conduit of Divine Will]]; +2 Cha'),
           (9, '[[Relentless Healing]]; [[Mythic Paragon]]'), (10, 'Divine vessel; [[Mythic Spellcasting]]; +2 Wis')],
          [('[[Headband of Inspired Wisdom]]', ''), ('[[Phylactery of Positive Channeling]]', '')],
          ['Healing is reactive: keep a control spell ready too.', 'Undying Healer needs you unconscious, not dead.'])

    _path(c, 'The Eternal Crusader', 5, ['buffer', 'melee'], 'Warpriest',
          'A warpriest whose long buffs last all day, whose quick buffs are quickened for free, and who throws the deity\'s weapon like a returning bolt.',
          'Tier 1 ([[Recalled Blessing]]); peaks at tier 3 with [[Enduring Blessing]] and [[Divine Metamastery]].',
          'At dawn, cast your hour-per-level buffs: [[Enduring Blessing]] makes one of them last 24 hours. In a fight, [[Divine Metamastery]] quickens '
          'every buff for 10 rounds while you full attack.',
          [('Base class', '[[class:Warpriest]] with the deity\'s favored weapon.'), ('Race', 'Human.'),
           ('Scores', 'Str 18, Dex 10, Con 14, Int 8, Wis 14, Cha 10.'), ('Divine surge', '[[Recalled Blessing]].'),
           ('Mythic scores', 'Str at tiers 2, 6 and 10; Wis at 4 and 8.'), ('Normal feats', '[[Power Attack]], [[Weapon Focus]], [[Quicken Spell]], [[Extend Spell]], [[Toughness]].')],
          [(1, '[[Faith\'s Reach]]; [[Mythic Weapon Focus]]'), (2, '[[Eldritch Breach]]; +2 Str'),
           (3, '[[Enduring Blessing]]; [[Mythic Power Attack]]'), (4, '[[Divine Metamastery]]; +2 Wis'),
           (5, '[[Hurling Vengeance]]; [[Extra Mythic Power]]'), (6, '[[Conduit of Divine Will]]; +2 Str'),
           (7, '[[Servant of Balance]]; [[Mythic Toughness]]'), (8, '[[Instrument of Faith]]; +2 Wis'),
           (9, '[[Overcome Curse]]; [[Mythic Spell Lore]]'), (10, 'Divine vessel; [[Fearless]]; +2 Str')],
          [('[[Belt of Giant Strength]]', ''), ('[[Headband of Inspired Wisdom]]', '')],
          ['Power Attack changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Oracle of Fate', 5, ['caster', 'control'], 'Oracle',
          'An oracle whose spells known come back for free, whose metamagic is applied without a higher slot, and whose foes roll their saves twice.',
          'Tier 1 ([[Recalled Blessing]]); peaks at tier 6.',
          'Cast a save spell; for 1 use, recast it with [[Recalled Blessing]] and non-mythic foes roll twice. [[Divine Metamastery]] adds Persistent Spell for 10 rounds.',
          [('Base class', '[[class:Oracle]] (Battle, Heavens or Life mystery).'), ('Race', 'Human or half-elf.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 18.'), ('Divine surge', '[[Recalled Blessing]].'),
           ('Mythic scores', 'Cha at tiers 2, 4, 6, 8 and 10.'), ('Normal feats', '[[Spell Focus]], [[Persistent Spell]], [[Spell Penetration]], [[Quicken Spell]].')],
          [(1, '[[Mythic Domain]] (revelations); [[Mythic Spell Lore]]'), (2, '[[Eldritch Breach]]; +2 Cha'),
           (3, '[[Divine Metamastery]]; [[Mythic Spell Focus]]'), (4, '[[Divine Potency]]; +2 Cha'),
           (5, '[[Divine Metamastery]] again; [[Mythic Spell Penetration]]'), (6, '[[Conduit of Divine Will]]; +2 Cha'),
           (7, '[[Faith\'s Reach]]; [[Extra Mythic Power]]'), (8, '[[Domain Immunity]]; +2 Cha'),
           (9, '[[Pure Destiny]]; [[Mythic Paragon]]'), (10, 'Divine vessel; [[Mythic Spellcasting]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', '')],
          ['Mythic Domain\'s oracle wording varies by mystery: check with your GM.', 'Spells known are few: pick versatile ones.'])

    _path(c, 'The Wild Hierophant', 4, ['nature', 'companion'], 'Druid',
          'A druid who wild shapes for free, turns the party into a wolf pack, and fights beside a companion with epic damage reduction.',
          'Tier 1 ([[Beast\'s Fury]] and [[Mythic Wild Shape]]); peaks at tier 3 with [[Blessed Companion]].',
          'Wild shape into your free form, cast with [[Natural Spell]], and when the companion is placed, [[Beast\'s Fury]] for a free bite that ignores DR.',
          [('Base class', '[[class:Druid]] with an animal companion.'), ('Race', 'Human or half-elf.'),
           ('Scores', 'Str 13, Dex 12, Con 14, Int 10, Wis 18, Cha 8.'), ('Divine surge', '[[Beast\'s Fury]].'),
           ('Mythic scores', 'Wis at tiers 2, 4, 6 and 10; Con at 8.'), ('Normal feats', '[[Natural Spell]], [[Augment Summoning]], [[Spell Focus]].')],
          [(1, '[[Mythic Wild Shape]]; [[Mythic Natural Spell]]'), (2, '[[Mythic Companion]]; +2 Wis'),
           (3, '[[Blessed Companion]]; [[Mythic Spell Lore]]'), (4, '[[Pack Wild Shape]]; +2 Wis'),
           (5, '[[Mythic Wild Shape]] again; [[Mythic Augment Summoning]]'), (6, '[[Blessed Companion]] again (DR 10/epic); +2 Wis'),
           (7, '[[Mighty Summons]]; [[Extra Mythic Power]]'), (8, '[[Plantbringer]]; +2 Con'),
           (9, '[[Blessed Companion]] again (DR 15/epic); [[Mythic Spell Focus]]'), (10, 'Divine vessel; [[Mythic Spellcasting]]; +2 Wis')],
          [('[[Headband of Inspired Wisdom]]', ''), ('[[Amulet of Mighty Fists]]', 'for wild shape and the companion')],
          ['Beast\'s Fury costs a swift action and 1 use: the pool runs low.', 'The guardian gives a companion more defence.'])

    _path(c, 'The Lord of the Dead', 4, ['necromancer'], 'Cleric',
          'A negative-energy cleric who shapes channels into cones and lines, commands armies of undead and briefly raises fallen foes as puppets.',
          'Tier 1 ([[Recalled Blessing]]); peaks at tier 6 with [[Puppet Master]].',
          'Channel negative energy in a 60-ft. cone with [[Shape Channel]] to harm the living and heal your undead. Use [[Recalled Blessing]] for a second animate dead or harm.',
          [('Base class', '[[class:Cleric]] of a death god (Death or Undead domain).'), ('Race', 'Human or dhampir.'),
           ('Scores', 'Str 8, Dex 12, Con 14, Int 10, Wis 18, Cha 13.'), ('Divine surge', '[[Recalled Blessing]].'),
           ('Mythic scores', 'Wis at tiers 2, 4, 6 and 10; Cha at 8.'), ('Normal feats', '[[Command Undead]], [[Selective Channeling]], [[Improved Channel]], [[Undead Master]].')],
          [(1, '[[Contingent Channel Energy]]; [[Mythic Command Undead]]'), (2, '[[Mythic Domain]]; +2 Wis'),
           (3, '[[Shape Channel]]; [[Mythic Selective Channeling]]'), (4, '[[Life Current]]; +2 Wis'),
           (5, '[[Divine Metamastery]]; [[Mythic Undead Master]]'), (6, '[[Puppet Master]]; +2 Wis'),
           (7, '[[Conduit of Divine Will]]; [[Extra Mythic Power]]'), (8, '[[Inverted Spontaneous Casting]]; +2 Cha'),
           (9, '[[Overcome Curse]]; [[Mythic Spell Lore]]'), (10, 'Divine vessel; [[Mythic Spellcasting]]; +2 Wis')],
          [('[[Headband of Inspired Wisdom]]', ''), ('[[Phylactery of Negative Channeling]]', '')],
          ['Undead armies need GM approval for size and control limits.', 'Puppet Master costs half the corpse\'s HD in uses.'])

    _path(c, 'The Hidden Ascension Stone Hidden Sun Goddess', 4, ['healer', 'starstone'], 'Paladin',
          'A paladin of Hidden Sun Goddess, accepted after the Test of the Hidden Ascension Stone, whose lay on hands rolls high and leaves allies blessed.',
          'Tier 1 ([[starstone:Divine Patron|Divine Patron]]); peaks at tier 3 with Hidden Sun Goddess\'s Life Current.',
          'Smite and fight; lay on hands as a swift action. [[Overflowing Grace]] blesses allies you top up, and Hidden Sun Goddess\'s Life Current lifts every die.',
          [('Base class', '[[class:Paladin]] of Hidden Sun Goddess.'), ('Race', 'Human or aasimar.'),
           ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 10, Cha 16.'), ('Divine surge', '[[Recalled Blessing]].'),
           ('Mythic scores', 'Cha at tiers 2, 6 and 10; Str at 4 and 8.'), ('Normal feats', '[[Power Attack]], [[Extra Lay On Hands]], [[Weapon Focus]] (scimitar), [[Channel Smite]], [[Toughness]].')],
          [(1, '[[starstone:Divine Patron|Divine Patron]]; [[Mythic Weapon Focus]]'), (2, '[[Overflowing Grace]]; +2 Cha'),
           (3, '[[starstone:Hidden Sun Goddess (Life Current)|Hidden Sun Goddess (Life Current)]]; [[Mythic Channel Smite]]'), (4, '[[Faith\'s Reach]]; +2 Str'),
           (5, '[[Abundant Healing]]; [[Extra Mythic Power]]'), (6, '[[Conduit of Divine Will]]; +2 Cha'),
           (7, '[[Relentless Healing]]; [[Mythic Power Attack]]'), (8, '[[Servant of Balance]]; +2 Str'),
           (9, '[[Life Current]] again; [[Mythic Toughness]]'), (10, 'Divine vessel; [[Fearless]]; +2 Cha')],
          [('[[Belt of Giant Strength]]', ''), ('[[Headband of Alluring Charisma]]', '')],
          ['Needs a Hidden Ascension Stone campaign and Hidden Sun Goddess\'s acceptance (Ask Your GM #{0}).'.format(R)], ask=[R])

    _path(c, 'The Witch Hunter', 3, ['melee', 'hunter'], 'Inquisitor',
          'An inquisitor who hunts the followers of a rival god, sees through divine casters, and strips the enemy faith\'s weapons from its servants.',
          'Tier 1 ([[Heathen Slayer]]); peaks at tier 6.',
          'Judgment and bane, then full attack. Against the rival faith, [[Heathen Slayer]] adds +2 (+4 at tier 6); [[Recalled Blessing]] recasts a key spell.',
          [('Base class', '[[class:Inquisitor]].'), ('Race', 'Human.'), ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 15, Cha 8.'),
           ('Divine surge', '[[Recalled Blessing]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Wis at 4 and 8.'),
           ('Normal feats', '[[Power Attack]], [[Weapon Focus]], [[Toughness]], [[Iron Will]].')],
          [(1, '[[Heathen Slayer]]; [[Mythic Weapon Focus]]'), (2, '[[Eldritch Breach]]; +2 Str'),
           (3, '[[Alignment Insight]]; [[Mythic Power Attack]]'), (4, '[[Instrument of Faith]]; +2 Wis'),
           (5, '[[Hurling Vengeance]]; [[Extra Mythic Power]]'), (6, '[[Servant of Balance]]; +2 Str'),
           (7, '[[Overcome Curse]]; [[Mythic Toughness]]'), (8, '[[Conduit of Divine Will]]; +2 Wis'),
           (9, '[[Heathen Slayer]] again (a second rival); [[Mythic Iron Will]]'), (10, 'Divine vessel; [[Pure Destiny]]; +2 Str')],
          [('[[Belt of Giant Strength]]', '')],
          ['Heathen Slayer only helps against one faith: agree the campaign\'s enemies with your GM.', 'The champion out-damages this build.'])
