"""Mythic Marshal tome: content. Rules from classes/mythic-paths.md and the marshal path-ability reference; tiers from data/mythic-tiers.json."""
from classes.common import mythic_path_tome

PATH, PACKAGE, VERSION, MOTIF = 'Marshal', 'mythic_marshal', '1.2', 'sword'
PREVIOUS = 'MathFinder 1e Mythic Marshal Guide v1.1.pdf (v1.2: the War Bard and Lord of Hosts no longer take the Extra Mythic Power feat twice; the Flexible Confidence FAQ says the order is a GM call; five shared mythic feat notes corrected)'
TAGLINE = 'a tome for the marshal path, the mythic leader, in MathFinder 1st Edition'
CASTER = False
N_PATHS = 7
PATHS_SUB = 'Seven mythic marshals, planned tier by tier'

LEAD = ('The marshal makes everyone around it better: extra attacks for the fighter, rerolls for the whole party, sneak attack for anyone who '
        'flanks, and allies who keep fighting below 0 hit points. This tome explains the mythic rules every hero uses, then rates the marshal\'s order, '
        'all 65 marshal path abilities, every universal ability and the mythic feats a leader wants, and plans seven Build Paths tier by tier.')

GLANCE = [
    ('Role', 'The path text says your abilities inspire mythic and non-mythic allies alike to greatness: you protect and push your allies, take the '
             'lead, help your companions and take the fight to your enemies.'),
    ('Classes', 'The path text names bards, cavaliers, clerics, inquisitors and paladins, and almost any character who assists others.'),
    ('Path features', '+4 bonus hit points per tier; **marshal\'s order** at tier 1; a path ability every tier; **visionary commander** at tier 10.'),
    ('Strengths', 'Action economy for the whole party (extra attacks, moves and rerolls), the best support in mythic play, and strong social abilities.'),
    ('Weaknesses', 'Your power depends on your allies; alone you are an ordinary hero. Most orders and auras cost a swift action and 1 use, and many '
                   'abilities compete for that swift action.'),
]

ROLES = '''
5 | Action engine | [[Decisive Strike]], [[Inspiring Assault]] and [[Concentrated Barrage]] give allies extra attacks every round. | ref=no
5 | Party buffer | [[Rally]], [[Words of Hope]], [[Words of Valor]] and [[Inspired Defense]] for rerolls, heroism and better saves. | ref=no
4 | Lifesaver | [[Aura of Perseverance]], [[Fight On]], [[Beacon of Hope]] and [[Shout of Defiance]]: allies keep fighting at 0 hit points. | ref=no
4 | Tactician | [[Deadly Guidance]], [[Distracting Assailant]], [[Tactical Genius]] and [[Directed Assault]] make every flank deadly. | ref=no
4 | Surge battery | [[Lend Power]], [[Focus]], [[Confidence]] and [[Surge of Inspiration]] spend your surge on your allies\' rolls. | ref=no
3 | Face | [[Persuasive Countenance]], [[Commanding Entrance]], [[Demagogue]] and [[Fast Friends]] win the talking scenes. | ref=no
'''

GLANCE_BOTTOM = ('Take [[Decisive Strike]] (or [[Rally]] for a defensive party), then your class booster ([[Lightning Performance]], [[Clarion Call]] or '
                 '[[Tactical Genius]]). Pick [[Words of Hope]] or [[Aura of Perseverance]] at tier 3 and [[Inspiring Assault]] at tier 6. Agree the '
                 'campaign\'s mythic pace first (Ask Your GM #{campaign}).')

BUDGET = ('The marshal\'s order, Inspiring Assault, Words of Hope and most other abilities cost 1 use, and Words of Valor costs 2. At tier 1 you have 5 '
          'uses: one order a round for most of a fight. [[Confidence]] gives three free surges a day per pick, and [[Flexible Confidence]] lets those '
          'pay for marshal abilities: together they are the marshal\'s answer to [[Extra Mythic Power]]. Also watch the swift action: an order, a '
          'Clarion Call and a Lightning Performance all want it.')

BUILDING = dict(
    feats='**Plan Leadership, teamwork feats (Outflank, Precise Strike) and Dazzling Display: the marshal builds on all of them.**',
    path_pick='**Marshal for any support character, bards and cavaliers above all.** A support caster may prefer archmage or hierophant for spell power.',
    tier1='**Decisive Strike in a party of hard hitters; Rally for a balanced party; Advance for a mobile skirmishing party.**',
    scores='**Cha first** for most marshals (performance, smite, challenge, social abilities), then your attack score.',
    budget='**Orders cost 1 use and your swift action.** Take [[Confidence]] and [[Flexible Confidence]] by tier 4.',
    weak='**Alone you are ordinary:** keep your own damage and defence up, and stay within 30 feet of your allies.',
)

CAPSTONE = ('You and allies within 30 ft. roll initiative twice and take either result. In a surprise round, you and those allies take full rounds. '
            'Once a round, when you or such an ally crits a mythic creature, you regain 1 use.')

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs a swift action and 1 use of mythic power. [[Additional Order]] lets you learn a second, and a third.')
CALL = '''
5 | Decisive Strike | One ally within 30 ft. makes an immediate attack on your turn, + tier to hit, bypassing all DR, on top of its own actions. A free full-BAB hit from your best fighter every round. | ref=no
4 | Rally | You and each ally within 30 ft. may reroll one d20 before your next turn (taking the reroll). A save or a crucial attack for everyone. | ref=no
3 | Advance | You and each ally within 30 ft. take a free move action or 5-foot step. Repositions the party, lets casters escape melee and fighters close in. | ref=no
'''
CALL_BOTTOM = ('[[Decisive Strike]] is the most damage: give the barbarian or the archer an extra attack that ignores DR. [[Rally]] saves the party '
               'from the save-or-die spell. [[Advance]] is the most flexible. With [[Additional Order]] you can have two.')

ABIL_INTRO = ('Grouped by what they do. An ability that needs a class feature (bardic performance, smite, challenge, mercy, hunter\'s bond) is rated for the characters who have it.')

ABILITIES = [
    ('Action economy', 'Extra attacks and moves for the whole party.', '''
5 | Inspiring Assault | Swift action, 1 use: for tier rounds, each ally within 30 ft. may move its speed or make one attack at full BAB each turn, free. Ends if you don\'t damage a foe on your turn; doesn\'t stack with haste. |
4 | Concentrated Barrage | Standard action, 1 use: two allies within 30 ft. each attack your target at their highest BAB (three at tier 6, four at tier 9). |
4 | Additional Order | Learn a second marshal\'s order; take again for the third. | can_take=twice
3 | Glorious Charge | Immediate action, 1 use when you charge: an ally charges too; more uses add more allies. |
3 | Heroic Block | Immediate action, 1 use: move up to double speed to an attacker and aid another to the ally\'s AC before the attack. |
3 | Painful Gambit | Immediate action, 1 use when an attack of opportunity hits you: every ally in reach of the attacker gets one too. |
'''),
    ('Inspiration and saves', 'Bonuses, rerolls and protection for allies.', '''
5 | Words of Hope | Standard action, 1 use: allies within 30 ft. may roll twice on one attack, save, skill or ability check a round for half tier rounds. |
5 | Words of Valor | Standard action, 2 uses: heroism and fear immunity on all allies within 30 ft. for tier rounds; mythic allies get one free surge. |
4 | Inspired Defense | Inspire courage\'s bonus against charm and fear applies to all saves; 1 use adds your tier. Rated for bards. | req=inspire courage
4 | Stand Tall | Immediate action, 1 use: allies hit by the same effect as you may use your saving throw. |
4 | Lightning Performance | Start a bardic performance as a swift action, or a free action for 1 use. Rated for bards and skalds. | req=bardic performance
4 | Inspire Minions | Your morale and competence bonuses are 2 higher for creatures with 4 or more fewer Hit Dice than you. |
3 | Inspiring Surge | When you surge, non-mythic allies within 30 ft. gain +1 on their next attack and damage; retakes raise it to half tier, then tier. | req=up to three times
3 | Unswerving Loyalty | Immune to non-mythic mind-affecting effects; 1 use for immunity to a mythic one. | req=6th tier
3 | Dispel Fear | Swift action, 1 use: end fear on every ally within 30 ft. |
3 | Free Your Mind | Full round, 1 use: take a mind-affecting effect off an ally and save against it yourself. |
3 | Caster\'s Friend | Adjacent casters add your tier to concentration; 1 use turns a failed check into a success. |
2 | Mythic Fascination | Fascinate and suggestion performances take - half tier on saves (mythic foes too for 1 use). Rated for bards. | req=bardic performance
2 | Resurging Words | 10-minute speech, 1 use: allies gain tier + Cha temporary hit points (double if badly hurt) and a fear save bonus for 24 hours. |
2 | Shared Alertness | Allies within 30 ft. gain your trap sense; 1 use lends one ally your evasion. |
'''),
    ('Keeping allies alive', 'The marshal\'s lifesaving auras.', '''
5 | Aura of Perseverance | Allies within 30 ft. stay conscious at 0 hit points or fewer; 1 use stabilizes them all and ignores staggered for tier rounds. |
4 | Fight On | Immediate action, 1 use: an ally below 0 hit points can\'t die from hit point damage until your next turn (1 more use to extend). |
4 | Beacon of Hope | Allies within 30 ft. gain +2 against fear and emotion, +4 to stabilize, and + tier on every healing; once a day 1 use heals 1d6 per tier to all. |
3 | Shout of Defiance | Standard action, 1 use and a channel or lay on hands: allies within 100 ft. heal 1d6 + double tier and may stand. | req=channel energy or lay on hands
3 | Master of Mercy | 1 use: a lay on hands applies every mercy of your level; without mercies, 1 use removes a condition as a paladin of your tier. |
'''),
    ('Tactics and teamwork', 'Make every flank and critical hit count.', '''
5 | Deadly Guidance | Swift action, 1 use: allies near a foe gain +1d6 sneak attack against it for half tier rounds; up to +4d6 with retakes. | req=up to four times
4 | Tactical Genius | A bonus teamwork feat; allies within 30 ft. count as having it for your benefit. Swap it daily for 1 use. Up to three times. | req=up to three times
4 | Distracting Assailant | Swift action, 1 use after a melee hit: the foe loses its Dex bonus against your allies, and flankers get +4. |
4 | Clarion Call | Swift action, 1 use: every ally within 30 ft. gains the constant benefits of your smite or challenge for tier rounds. Rated for paladins and cavaliers. | req=smite or challenge
3 | Shatter Resilience | 1 use with a hit: lower the target\'s DR by your tier for 1 minute. |
3 | Directed Assault | After you confirm a crit, allies add your tier to confirm against that foe; 1 use turns an ally\'s hit into a threat. |
3 | Press the Advantage | When an ally confirms a crit on a foe you threaten, it provokes from you; a hit gives allies +2 to hit it. |
3 | Smiting Aura | 1 use with smite evil: evil creatures in a 20-ft. aura take tier damage each round. Rated for paladins. | req=smite evil
3 | Mounted Marshal | You and your mount flank together; your surge heals the mount; 1 use on a mounted charge doubles damage (triples with a lance). |
3 | Mythic Bond | Your hunter\'s bond gives an animal half your favored enemy bonus, or gives allies your full bonus as a swift action. Rated for rangers. | req=hunter\'s bond
2 | Granted Stride | Allies within 30 ft. gain woodland stride; 1 use ignores difficult terrain in your favored terrains. | req=woodland stride and favored terrain
2 | Spirit Influence | Your seance\'s spirit bonus also goes to half tier allies. Rated for mediums. | req=seance
2 | Unfettered Spirit | Immediate action, 1 use: add your spirit surge die to an ally\'s failed d20 roll. Rated for mediums. | req=spirit bonus
'''),
    ('Surge and confidence', 'Your surge, spent on your allies.', '''
5 | Confidence | Three free surges a day; each retake adds three more. | req=up to three times
4 | Flexible Confidence | Confidence uses can pay for marshal path abilities. | req=Confidence
4 | Surge of Inspiration | Immediate action, 1 use or confidence: give an ally who misses or fails a save your surge on that roll. |
3 | Lend Power | Immediate action, 1 use or confidence: a mythic ally within 30 ft. gains your surge. |
3 | Greater Surge | Your surge die is three tiers larger (2d8 at tier 10). |
3 | Focus | Mythic allies within 30 ft. roll their surge die twice and take the higher. |
3 | Rise Up | Standard action, 1 use: every non-mythic ally within 30 ft. gains one surge with your die. |
2 | Perfect Aid | Aid another adds your tier too, and your surge if you use it on the aid roll. |
'''),
    ('Leadership and social', 'The marshal as a leader of people.', '''
4 | Loyalty | Leadership as a bonus feat (or + tier to your score); your order also affects your cohort. |
3 | Persuasive Countenance | Creatures at least indifferent start one step friendlier; +5 on requests of helpful ones. |
3 | Assured Skill | Free action, 1 use: roll a skill check twice, take the higher and add your tier. |
3 | Menacing Presence | Change attitudes with Intimidate as a full round; demoralize as a move action, or everyone within 30 ft. for 1 use. |
3 | Castigate | Swift action, 1 use: demoralize every foe within 30 ft. for 1 minute. |
3 | Helpful Rebuke | Immediate action, 1 use: an ally who fails a skill you are trained in rerolls at + tier. |
3 | Unwavering Skill | Always take 10 or 20 on class skills, even when threatened. |
2 | Commanding Entrance | Free action, 1 use: one Diplomacy or Intimidate check changes the attitudes of everyone near you. |
2 | Fast Friends | Standard action, 1 use: non-mythic creatures within 30 ft. improve one step. |
2 | Demagogue | 1 use in a settlement: gather and sway a crowd. |
2 | Mob Ruler | 1 use: rage or calm emotions on a crowd of non-mythic creatures. |
2 | Commanding Presence | Others understand you without a shared language. |
2 | Inspire Martyrdom | Requests of helpful creatures don\'t get harder when they are dangerous. |
2 | Don\'t Cross Me | 1 use: a creature you intimidated stays helpful for tier days. |
2 | Redirect Attention | 1 use: tier creatures look where you point. |
2 | Master of Shadows | You and allies within 30 ft. roll Stealth twice. |
1 | Potent Message | 1 use: a song or joke that spreads your message through a community. |
1 | Stones Will Weep | Perform for Handle Animal; 1 use speaks with animals, plants and elements. |
2 | Corner of the Eyes | Standard action, 1 use: arcane sight for a minute per tier while staggered. | req=needs the Mordant Spire; ask={realms}
'''),
]
ABIL_BOTTOM = ('Every marshal: [[Words of Hope]] or [[Aura of Perseverance]] at tier 3 and [[Inspiring Assault]] at tier 6. Fill tiers 1 and 2 with your class '
               'booster ([[Lightning Performance]], [[Clarion Call]], [[Tactical Genius]]) and [[Deadly Guidance]]; take [[Confidence]] and '
               '[[Flexible Confidence]] to keep the pool full.')

UNIVERSAL = {
    'Extra Mythic Power': 5, 'Extra Mythic Feat': 3, 'Legendary Item': 3, 'Mythic Spellcasting': 3, 'Enhanced Ability': 3,
    'Pure Destiny': 3, 'Unchanging': 3, 'Fearless': 3, 'Pure Body': 2, 'Pure Senses': 2, 'Sleepless': 3, 'Mythic Presence': 3,
    'Mythic Sight': 3, 'Farwalker': 2, 'Tongues': 3, 'Pierce the Darkness': 2, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 1,
    'Commune with Power': 2, 'Ultimate Versatility': 2, 'Beyond Morality': 1, 'Divine Source': 1,
    'Display of Strength': 2, 'Display of Dexterity': 1, 'Display of Constitution': 2, 'Display of Intelligence': 1, 'Display of Wisdom': 1,
    'Display of Charisma': 3, 'Interplanar Prestige': 2, 'Binding Ritual': 1, 'Returning Flasks': 1, 'Splash Back': 1, 'Mythic Burn': 1,
    'Borrow Mythic Power': 3, 'Mythic Contact': 1, 'Occult Mastery': 2, 'Phantom Possession': 1, 'Seal of the Star Tower': 2,
    'Voice of the Spire': 3, 'Spellscarred': 2, 'Defy Death': 3, 'Hidden Name 434 Physiology': 1, 'Touched by the Depths': 1, 'Dampen Magic': 2,
    'Telepathic Mindlink': 4, 'Waters of Contemplation': 1, 'Mortal Herald': 2, 'As Foretold': 3, 'Seat of Power': 1,
}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ Orders and auras each cost 1 use: take it early.',
    'Mythic Spellcasting': '+ For bards, clerics and skalds.',
    'Enhanced Ability': '+ Cha for performance, smite and challenge.',
    'Telepathic Mindlink': '+ Your words reach allies who can\'t hear you.',
    'Mythic Presence': '+ Fits a commander\'s aura of awe.',
    'Display of Charisma': '+ For the face and the performer.',
}
UNIVERSAL_BOTTOM = ('[[Extra Mythic Power]] first. Then [[Telepathic Mindlink]] to give orders silently, and defences ([[Pure Destiny]], [[Unchanging]], '
                    '[[Fearless]]) so that you stay on your feet to lead.')

FEATS_SUB = 'The mythic feats a leader wants, by role'
FEATS = ['Legendary Teamwork', 'Mythic Dazzling Display', 'Mythic Intimidating Prowess', 'Mythic Shatter Defenses', 'Mythic Persuasive', 'Mythic Skill Focus',
         'Mythic Spirited Charge', 'Mythic Ride-By Attack', 'Mythic Mounted Combat', 'Mythic Channel Smite', 'Mythic Selective Channeling',
         'Mythic Spell Lore', 'Mythic Spell Focus', 'Mythic Weapon Focus', 'Mythic Power Attack', 'Mythic Combat Reflexes', 'Mythic Shield Focus',
         'Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge', 'Maximize Surge',
         'Mythic Improved Initiative', 'Mythic Toughness', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes', 'Mythic Iron Will', 'Mythic Dodge']
FEATS_BOTTOM = ('Slot 1: [[Extra Mythic Power]] or [[Legendary Teamwork]] for a teamwork party. Then [[Mythic Dazzling Display]] for an intimidator, '
                '[[Mythic Spell Lore]] for a caster, the mounted feats for a cavalier, and [[Lucky Surge]] or [[Potent Surge]] for a surge marshal.')

CLASSES_INTRO = ('The marshal stacks on any class. It pays most on a character who already supports allies and fights near them, with a class feature '
                 'that has its own marshal ability (bardic performance, smite, challenge, mercy, hunter\'s bond, teamwork feats).')
CLASSES = '''
5 | Bard | Named by the path. [[Lightning Performance]], [[Inspired Defense]], [[Inspire Minions]] and [[Mythic Fascination]] were written for bards. |
5 | Cavalier | Named by the path. [[Clarion Call]] spreads challenge to the party; [[Mounted Marshal]] and [[Glorious Charge]]; teamwork feats. |
5 | Skald | Raging song plus [[Lightning Performance]], [[Inspired Defense]] and [[Inspire Minions]]. |
4 | Paladin | Named by the path. [[Clarion Call]] with smite, [[Smiting Aura]], [[Master of Mercy]] and [[Shout of Defiance]]. |
4 | Inquisitor | Named by the path. Bonus teamwork feats pair with [[Tactical Genius]]. |
4 | Cleric | Named by the path. [[Shout of Defiance]] with channel energy, and good Cha for social abilities. |
4 | Medium | [[Spirit Influence]] and [[Unfettered Spirit]] were written for mediums. |
3 | Ranger | [[Mythic Bond]] and [[Granted Stride]] fit a ranger who shares bonuses with the party. |
3 | Hunter | Teamwork feats with the companion; [[Tactical Genius]] fits. |
3 | Mesmerist | A Cha-based face whose tricks help allies; [[Persuasive Countenance]] and the social abilities. |
3 | Fighter | Pairs with [[Decisive Strike]]-style allies; a fighter usually prefers champion. |
2 | Wizard | A caster gains more from archmage, but a marshal wizard can still hand out orders. |
'''

TRAPS = [
    ['Decisive Strike gives a full attack', 'One attack, on your turn, + tier to hit, bypassing all DR.'],
    ['Inspiring Assault stacks with haste', 'It doesn\'t, and it ends on any turn you fail to damage a foe.'],
    ['Aura of Perseverance makes allies unkillable', 'They stay conscious at 0 hit points or below but still die at negative Con; move away and they drop.'],
    ['Confidence pays for everything', 'Confidence only replaces surge uses, unless you also have Flexible Confidence (marshal abilities only).'],
    ['Deadly Guidance gives sneak attack all the time', 'Only against the designated foe, for half tier rounds, and only when it is flanked or denied Dex.'],
    ['Visionary commander works on all crits', 'You regain power only for a crit against a mythic creature, once a round.'],
]
FAQS = [
    ('How do Confidence and Flexible Confidence work together?', 'Confidence gives three free surges a day per pick. Flexible Confidence lets you spend '
     'those uses on marshal path abilities as if they were mythic power, so two picks of Confidence add six uses for Inspiring Assault, '
     'Words of Hope and the rest. The marshal\'s order is a tier-1 path feature, not a path ability: whether confidence pays for it is a GM call.', ['Flexible Confidence']),
]
GAMBIT = [['Marshals and EitR', 'EitR removes Power Attack and Combat Expertise and changes several teamwork prerequisites; see The Elephant in the Room.']]


def _path(c, *args, **kw):
    mythic_path_tome.plan(c, PATH, *args, **kw)


def build_paths(c, ask):
    A = ask['eitr']
    _path(c, 'The War Bard', 5, ['buffer', 'default'], 'Bard',
          'A bard who starts inspire courage as a free action, turns it into a bonus on every save, and gives the whole party a free attack each turn.',
          'Tier 1 ([[Rally]] and [[Lightning Performance]]); peaks at tier 6 with [[Inspiring Assault]].',
          'Start inspire courage as a swift action ([[Lightning Performance]]), then cast. In the hard fight, [[Inspiring Assault]] gives every ally a '
          'free attack or move each turn while you keep damaging something.',
          [('Base class', '[[class:Bard]].'), ('Race', 'Human or half-elf.'), ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 18.'),
           ('Order', '[[Rally]].'), ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Con at 8.'),
           ('Normal feats', '[[Lingering Performance]], [[Spell Focus]], [[Extra Performance]].')],
          [(1, '[[Lightning Performance]]; [[Extra Mythic Power]]'), (2, '[[Inspired Defense]]; +2 Cha'),
           (3, '[[Words of Hope]]; [[Mythic Spell Lore]]'), (4, '[[Confidence]]; +2 Cha'),
           (5, '[[Flexible Confidence]]; [[Mythic Spell Focus]]'), (6, '[[Inspiring Assault]]; +2 Cha'),
           (7, '[[Words of Valor]]; [[Potent Surge]]'), (8, '[[Inspire Minions]]; +2 Con'),
           (9, '[[Aura of Perseverance]]; [[Mythic Paragon]]'), (10, 'Visionary commander; [[Telepathic Mindlink]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', ''), ('[[Cloak of Resistance]]', '')],
          ['Inspiring Assault ends if you don\'t damage a foe: keep a damaging cantrip or attack ready.', 'Your swift action is busy: plan which ability uses it each round.'])

    _path(c, 'The Warlord', 5, ['action', 'melee'], 'Cavalier',
          'A cavalier whose challenge spreads to the whole party, whose best ally strikes again every round, and who leads a charge of everyone at once.',
          'Tier 1 ([[Decisive Strike]] and [[Clarion Call]]); peaks at tier 6 with [[Inspiring Assault]].',
          'Challenge the boss and [[Clarion Call]] so that every ally shares the bonus. Each round, [[Decisive Strike]] gives your hardest hitter an extra '
          'attack through its DR. Open fights with [[Glorious Charge]].',
          [('Base class', '[[class:Cavalier]] (order of the dragon or lion).'), ('Race', 'Human.'), ('Scores', 'Str 17, Dex 12, Con 14, Int 10, Wis 10, Cha 14.'),
           ('Order', '[[Decisive Strike]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Cha at 4 and 8.'),
           ('Normal feats', '[[Power Attack]], [[Mounted Combat]], [[Spirited Charge]], [[Outflank]].')],
          [(1, '[[Clarion Call]]; [[Mythic Power Attack]]'), (2, '[[Tactical Genius]]; +2 Str'),
           (3, '[[Glorious Charge]]; [[Mythic Spirited Charge]]'), (4, '[[Mounted Marshal]]; +2 Cha'),
           (5, '[[Confidence]]; [[Legendary Teamwork]]'), (6, '[[Inspiring Assault]]; +2 Str'),
           (7, '[[Flexible Confidence]]; [[Extra Mythic Power]]'), (8, '[[Aura of Perseverance]]; +2 Cha'),
           (9, '[[Fight On]]; [[Mythic Mounted Combat]]'), (10, 'Visionary commander; [[Additional Order]]; +2 Str')],
          [('[[Belt of Giant Strength]]', ''), ('a mount with barding', '')],
          ['Mounted play needs open terrain; Glorious Charge and Clarion Call still work on foot.', 'Power Attack changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Holy Banner', 4, ['lifesaver', 'paladin'], 'Paladin',
          'A paladin whose smite passes to the whole party, whose aura keeps allies standing at 0 hit points, and whose shout heals the battlefield.',
          'Tier 1 ([[Rally]] and [[Clarion Call]]); peaks at tier 6 with [[Beacon of Hope]].',
          'Smite and [[Clarion Call]]: every ally gains the smite\'s bonuses against the evil foe. [[Aura of Perseverance]] keeps the party fighting, and '
          '[[Shout of Defiance]] heals everyone within 100 ft.',
          [('Base class', '[[class:Paladin]].'), ('Race', 'Human or aasimar.'), ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
           ('Order', '[[Rally]].'), ('Mythic scores', 'Cha at tiers 2, 6 and 10; Str at 4 and 8.'),
           ('Normal feats', '[[Power Attack]], [[Extra Lay On Hands]], [[Weapon Focus]], [[Channel Smite]], [[Toughness]].')],
          [(1, '[[Clarion Call]]; [[Mythic Weapon Focus]]'), (2, '[[Smiting Aura]]; +2 Cha'),
           (3, '[[Aura of Perseverance]]; [[Mythic Channel Smite]]'), (4, '[[Shout of Defiance]]; +2 Str'),
           (5, '[[Master of Mercy]]; [[Extra Mythic Power]]'), (6, '[[Beacon of Hope]]; +2 Cha'),
           (7, '[[Fight On]]; [[Mythic Power Attack]]'), (8, '[[Words of Hope]]; +2 Str'),
           (9, '[[Words of Valor]]; [[Mythic Toughness]]'), (10, 'Visionary commander; [[Fearless]]; +2 Cha')],
          [('[[Belt of Giant Strength]]', ''), ('[[Headband of Alluring Charisma]]', '')],
          ['Smite needs an evil foe: against others, rely on Rally and the auras.'], ask=[])

    _path(c, 'The Mastermind', 5, ['tactician', 'flanking'], 'Inquisitor',
          'An inquisitor whose allies share teamwork feats and gain sneak attack against the chosen foe, then strike it again with every critical hit.',
          'Tier 1 ([[Decisive Strike]] and [[Deadly Guidance]]); peaks at tier 3 with [[Concentrated Barrage]].',
          'Mark the target with [[Deadly Guidance]]: allies who flank it deal +1d6 or more sneak attack. [[Decisive Strike]] gives the rogue an extra '
          'attack; [[Concentrated Barrage]] sends two more.',
          [('Base class', '[[class:Inquisitor]].'), ('Race', 'Human.'), ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 15, Cha 8.'),
           ('Order', '[[Decisive Strike]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Wis at 4 and 8.'),
           ('Normal feats', '[[Outflank]], [[Precise Strike]], [[Power Attack]], [[Weapon Focus]], [[Toughness]].')],
          [(1, '[[Deadly Guidance]]; [[Legendary Teamwork]]'), (2, '[[Tactical Genius]]; +2 Str'),
           (3, '[[Concentrated Barrage]]; [[Mythic Weapon Focus]]'), (4, '[[Deadly Guidance]] again; +2 Wis'),
           (5, '[[Distracting Assailant]]; [[Extra Mythic Power]]'), (6, '[[Inspiring Assault]]; +2 Str'),
           (7, '[[Directed Assault]]; [[Mythic Power Attack]]'), (8, '[[Shatter Resilience]]; +2 Wis'),
           (9, '[[Deadly Guidance]] again; [[Mythic Toughness]]'), (10, 'Visionary commander; [[Tactical Genius]] again; +2 Str')],
          [('[[Belt of Giant Strength]]', '')],
          ['Sneak attack needs flanks or denied Dex: plan positions.', 'Teamwork feats and Power Attack change under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Surge Captain', 4, ['surge', 'support'], 'Skald',
          'A skald with a deep pool of free surges, which it hands to allies who miss or fail a save, while the raging song carries the front line.',
          'Tier 1 ([[Rally]] and [[Lightning Performance]]); peaks at tier 6 with [[Surge of Inspiration]].',
          'Start raging song as a swift action. When an ally misses the big attack or fails the big save, [[Surge of Inspiration]] adds your surge die to it.',
          [('Base class', '[[class:Skald]].'), ('Race', 'Human or half-orc.'), ('Scores', 'Str 16, Dex 10, Con 14, Int 10, Wis 10, Cha 16.'),
           ('Order', '[[Rally]].'), ('Mythic scores', 'Cha at tiers 2, 6 and 10; Str at 4 and 8.'),
           ('Normal feats', '[[Power Attack]], [[Lingering Performance]], [[Extra Performance]].')],
          [(1, '[[Lightning Performance]]; [[Potent Surge]]'), (2, '[[Greater Surge]]; +2 Cha'),
           (3, '[[Confidence]]; [[Lucky Surge]]'), (4, '[[Flexible Confidence]]; +2 Str'),
           (5, '[[Confidence]] again; [[Extra Mythic Power]]'), (6, '[[Surge of Inspiration]]; +2 Cha'),
           (7, '[[Lend Power]]; [[Mythic Power Attack]]'), (8, '[[Focus]]; +2 Str'),
           (9, '[[Confidence]] again; [[Maximize Surge]]'), (10, 'Visionary commander; [[Inspiring Assault]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', ''), ('[[Belt of Giant Strength]]', '')],
          ['Focus and Lend Power need mythic allies: in a party of one mythic hero, take Rise Up.', 'Power Attack changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Silver Tongue', 3, ['face', 'social'], 'Mesmerist',
          'A mesmerist who walks into a room and changes everyone\'s mind, sways crowds, and demoralizes every foe with a word.',
          'Tier 1 ([[Advance]] and [[Persuasive Countenance]]); peaks at tier 6 with [[Fast Friends]] and [[Castigate]].',
          'Out of combat, start friendlier and finish helpful. In combat, demoralize everything within 30 ft. with [[Menacing Presence]] or [[Castigate]], '
          'and [[Advance]] the party into position.',
          [('Base class', '[[class:Mesmerist]].'), ('Race', 'Human or half-elf.'), ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 17.'),
           ('Order', '[[Advance]].'), ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Con at 8.'),
           ('Normal feats', '[[Persuasive]], [[Dazzling Display]], [[Skill Focus]] (Diplomacy), [[Intimidating Prowess]].')],
          [(1, '[[Persuasive Countenance]]; [[Mythic Persuasive]]'), (2, '[[Menacing Presence]]; +2 Cha'),
           (3, '[[Demagogue]]; [[Mythic Dazzling Display]]'), (4, '[[Assured Skill]]; +2 Cha'),
           (5, '[[Mob Ruler]]; [[Extra Mythic Power]]'), (6, '[[Fast Friends]]; +2 Cha'),
           (7, '[[Castigate]]; [[Mythic Skill Focus]]'), (8, '[[Commanding Entrance]]; +2 Con'),
           (9, '[[Unswerving Loyalty]]; [[Mythic Intimidating Prowess]]'), (10, 'Visionary commander; [[Mythic Presence]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', '')],
          ['Social abilities shine only in intrigue campaigns: check the campaign style.', 'Combat support is thin: keep mesmerist tricks for allies.'])

    _path(c, 'The Lord of Hosts', 4, ['leadership', 'army'], 'Cleric',
          'A cleric with a loyal cohort and followers, whose minions fight far above their level and whose speeches send armies into battle.',
          'Tier 1 ([[Advance]] and [[Loyalty]]); peaks at tier 6.',
          'Buff the party and your cohort; [[Inspire Minions]] adds +2 to every bonus for low-level followers. [[Rise Up]] gives non-mythic allies a surge each.',
          [('Base class', '[[class:Cleric]].'), ('Race', 'Human.'), ('Scores', 'Str 10, Dex 10, Con 14, Int 10, Wis 16, Cha 16.'),
           ('Order', '[[Advance]].'), ('Mythic scores', 'Wis at tiers 2, 6 and 10; Cha at 4 and 8.'),
           ('Normal feats', '[[Selective Channeling]], [[Leadership]] (from Loyalty), [[Spell Focus]].')],
          [(1, '[[Loyalty]]; [[Mythic Selective Channeling]]'), (2, '[[Inspire Minions]]; +2 Wis'),
           (3, '[[Shout of Defiance]]; [[Mythic Spell Lore]]'), (4, '[[Rise Up]]; +2 Cha'),
           (5, '[[Inspiring Surge]]; [[Extra Mythic Power]]'), (6, '[[Beacon of Hope]]; +2 Wis'),
           (7, '[[Inspiring Surge]] again; [[Mythic Spell Focus]]'), (8, '[[Resurging Words]]; +2 Cha'),
           (9, '[[Inspiring Surge]] again; [[Mythic Paragon]]'), (10, 'Visionary commander; [[Mythic Spellcasting]]; +2 Wis')],
          [('[[Headband of Mental Prowess]]', 'Wis and Cha')],
          ['Leadership is often banned or limited: check first.', 'Inspire Minions helps only creatures 4 or more Hit Dice below you.'])
