"""Mythic Trickster tome: content. Rules from classes/mythic-paths.md and the trickster path-ability reference; tiers from data/mythic-tiers.json."""
from classes.common import mythic_path_tome

PATH, PACKAGE, VERSION, MOTIF = 'Trickster', 'mythic_trickster', '1.2', 'sword'
PREVIOUS = 'MathFinder 1e Mythic Trickster Guide v1.1.pdf (v1.2: the Mythic Sight note says blindsense alone does not allow sneak attacks; the Jester, Master of All Trades and Puppeteer no longer take the Extra Mythic Power feat twice; five shared mythic feat notes corrected)'
TAGLINE = 'a tome for the trickster path, the mythic rogue, in MathFinder 1st Edition'
CASTER = False
N_PATHS = 7
PATHS_SUB = 'Seven mythic tricksters, planned tier by tier'

LEAD = ('The trickster wins by being where no one expects: an extra sneak attack every round, foes always flat-footed, skills that never fail, and '
        'lies no magic can detect. This tome explains the mythic rules every hero uses, then rates the trickster attack, all 63 trickster path '
        'abilities, every universal ability and the mythic feats a rogue wants, and plans seven Build Paths tier by tier.')

GLANCE = [
    ('Role', 'The path text calls your role deception and manipulation: confound foes physically and mentally, steer cities and nations with a jest '
             'or a twist of phrase, and rely on a dagger from the shadows when that fails.'),
    ('Classes', 'The path text names alchemists, bards and rogues, and adds gunslingers, monks and rangers. Investigators, slayers, ninjas and mesmerists '
                'use it well too.'),
    ('Path features', '+4 bonus hit points per tier; **trickster attack** at tier 1; a path ability every tier; **supreme trickster** at tier 10.'),
    ('Strengths', 'Extra precision attacks every round, flat-footed foes, the best skill abilities in mythic play, stealth and escape, and huge variety.'),
    ('Weaknesses', 'Low hit points, and many abilities are narrow (one skill, one class feature, one situation). Damage depends on sneak attack or '
                   'a similar precision source.'),
]

ROLES = '''
5 | Sneak attacker | [[Surprise Strike]], [[Bloody Streak]], [[Precision Critical]] and [[Slayer\'s Cyclone]] turn sneak attack into a storm. | ref=no
4 | Skirmisher | [[Fleet Charge]], [[Vanishing Move]], [[Deadly Dodge]] and [[Mirror Dodge]] hit and vanish. | ref=no
4 | Ranged precision | [[Deadly Throw]], [[Aim for the Eye]], [[Sniper\'s Riposte]] and [[Fickle Attack]] for archers, gunslingers and bomb throwers. | ref=no
4 | Skill monkey | [[Assured Skill]], [[Master Dilettante]], [[This Might Just Work]] and [[Critical Skill]]: every skill, every time. | ref=no
3 | Deceiver | [[Perfect Lie]], [[Perfect Mimic]], [[No One of Consequence]] and [[Menacing Whisper]] for spies and faces. | ref=no
3 | Thief of powers | [[Class Mimic]], [[Bottled Talent]], [[Transfer Magic]] and [[Steal Power]] borrow what others have. | ref=no
'''

GLANCE_BOTTOM = ('Take [[Surprise Strike]] for a sneak attacker, then [[Compelling Feint]] or [[Fickle Attack]] (tier 3). Plan [[Vanishing Move]] or '
                 '[[Mirror Dodge]] at tier 3 and [[Bloody Streak]] or [[Precision Critical]] at tier 6. Agree the campaign\'s mythic pace first '
                 '(Ask Your GM #{campaign}).')

BUDGET = ('The trickster attack costs a swift action and 1 use each round. At tier 1 you have 5 uses: five extra sneak attacks, but nothing left for '
          'surge or other abilities. Many of the best trickster abilities work for free ([[Fickle Attack]], [[Precision Critical]], [[Master Dilettante]], '
          '[[Unwavering Skill]]), and [[Extra Mythic Power]] keeps the attacks coming.')

BUILDING = dict(
    feats='**Plan Weapon Finesse, Two-Weapon Fighting or Rapid Shot, and Skill Focus: each has a mythic version.**',
    path_pick='**Trickster for any precision striker or skill user.** A melee bruiser does better as champion, a caster as archmage.',
    tier1='**Surprise Strike for sneak attack; Fleet Charge for a mobile fighter; Deadly Throw for throwers and bomb alchemists.**',
    scores='**Dex first** for most tricksters, then Int (skills) or Cha (bluff, performance).',
    budget='**The trickster attack spends 1 use a round.** Pair it with abilities that work for free, and take [[Extra Mythic Power]].',
    weak='**Tricksters are fragile:** take [[Mirror Dodge]], [[Deadly Dodge]] or [[Vanishing Move]], and good saves.',
)

CAPSTONE = ('Non-mythic foes are always flat-footed against your attacks, even if they have uncanny dodge. Once a round, when you roll a natural 20 '
            'on an opposed skill check against a mythic foe, you regain 1 use.')

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs a swift action and 1 use of mythic power. [[Additional Trick]] lets you learn a second, and a third.')
CALL = '''
5 | Surprise Strike | An extra melee or ranged attack against a target within 30 ft., + tier to hit, bypassing DR, and the target is flat-footed whatever its abilities. An extra sneak attack every round. | ref=no
4 | Fleet Charge | Move your speed and make one attack at your highest bonus, + tier to hit, bypassing all DR. Rated for mobile fighters. | ref=no
4 | Deadly Throw | Draw and throw a weapon or alchemical item without provoking, rolling twice + tier to hit. Rated for throwers and bomb alchemists. | ref=no
'''
CALL_BOTTOM = ('[[Surprise Strike]] for any sneak attacker: the target is flat-footed, so the extra attack always gets sneak attack. [[Fleet Charge]] for '
               'a mobile fighter, and [[Deadly Throw]] for an alchemist with bombs.')

ABIL_INTRO = ('Grouped by what they do. An ability that needs a class feature (bardic performance, hypnotic stare, tricks, sneak attack) is rated for the characters who have it.')

ABILITIES = [
    ('Precision and damage', 'Making every hit hurt.', '''
5 | Bloody Streak | Swift action, 1 use after a sneak attack: each later round you sneak attack adds a cumulative +1d6 (up to tier d6). | req=sneak attack
5 | Precision Critical | Critical hits double precision dice such as sneak attack. |
5 | Fickle Attack | Natural 1s on weapon and alchemical damage dice count as the maximum; retakes add 2s and 3s. | req=up to three times
4 | Slayer\'s Cyclone | Full round: attack a flat-footed foe, move, attack another, and so on until you miss (up to double speed). |
4 | Compelling Feint | Feint every foe within 10 ft. with one Bluff; 1 use makes them flat-footed against the first attack. |
4 | Aim for the Eye | Ranged sneak attacks to 60 ft., one increment closer; 1 use on a ranged crit against a flat-footed foe blinds it. |
4 | Additional Trick | Learn a second trickster attack; take again for the third. | can_take=twice
3 | Treacherous Critical | On a threat, a free dirty trick, disarm, reposition or trip using the confirmation roll + tier. |
3 | Unintentional Feint | 1 use: a missed attack can hit a second nearby target instead. |
3 | Titan\'s Bane | Move through and share the space of creatures two sizes larger; they are flat-footed against you there. |
3 | Sniper\'s Riposte | Ranged attacks don\'t provoke; 1 use negates the sniping penalty for a round. |
3 | Ricochet | Bounce shots around cover; attack a creature in total concealment if you know its square. |
3 | Down Like Dominoes | After a trip, keep tripping adjacent foes at -4 until one fails. |
2 | Combat Trickery | One Bluff-based maneuver check bull rushes, drags or repositions every adjacent foe. |
2 | Combat Saboteur | A sunder that doesn\'t provoke, at + tier, breaks an item without damage. |
2 | Knot Expert | Tie knots as a swift action, and constrict with whips, lassos and spiked chains. |
2 | Crime Spree | 1 use in combat: steal from every creature in reach without provoking. |
'''),
    ('Defence and escape', 'Not getting hit.', '''
5 | Mirror Dodge | Immediate action, 1 use when hit: an illusory duplicate takes the hit and you teleport 30 ft. |
4 | Vanishing Move | Swift action: invisible until your turn ends if you only move; 1 use for greater invisibility. |
4 | Deadly Dodge | Swift action, 1 use: +4 dodge AC; foes who miss in melee provoke, or reroll against an adjacent creature. |
3 | Master of Escape | Escape Artist ends entangled, grappled, paralyzed, pinned, staggered or stunned effects once a round. |
3 | Defensive Move | Your movement provokes no attacks from one chosen foe per round (more with retakes). | req=more than once
3 | Shadow Stealth | Full speed in darkness without Stealth penalties; 1 use teleports between areas of darkness within 100 ft. |
3 | Supreme Stealth | Blindsight, scent or tremorsense can\'t automatically find you (up to all three). | req=up to three times
3 | Feather Step | + tier on Acrobatics, run over fragile surfaces and liquids, and leave no tracks. |
2 | Impeccable Balance | Always balance on ledges, no surface penalties, +10 CMD against trip. |
2 | Nimble Glide | Fall without damage, gliding 5 ft. per 10 ft. fallen. |
2 | Wall Run | Run across vertical surfaces as floors. |
'''),
    ('Skills and deception', 'The trickster\'s heart.', '''
5 | Assured Skill | Free action, 1 use: roll a skill check twice, take the higher and add your tier. |
4 | Master Dilettante | + tier on untrained skills, and use any skill untrained. |
4 | Unwavering Skill | Always take 10 or 20 on class skills, even when threatened. |
4 | Perfect Lie | 1 use: a lie that neither Sense Motive nor magic can detect. |
3 | Critical Skill | A natural 20 on a skill check makes it faster (often a swift action). |
3 | This Might Just Work | Use a class skill in place of another skill with the same ability, at -5. |
3 | Perfect Mimic | Disguise as a full round; 1 use reads the impersonated creature\'s thoughts. |
3 | No One of Consequence | Creatures struggle to remember you or what you did. |
3 | Menacing Whisper | Demoralize an adjacent creature that can\'t see you as a swift action; 1 use adds a suggestion. |
3 | Subtle Magic | Hide spellcasting and item use with Bluff, and mask your magical auras. |
2 | Persuasive Countenance | Creatures at least indifferent start one step friendlier; +5 on requests of helpful ones. |
2 | Redirect Attention | 1 use: tier creatures look where you point. |
2 | Faster than the Eye | Sleight of Hand as a move action; victims take - tier to notice. |
2 | Improbable Prestidigitation | Hide objects in a small personal extradimensional space. |
2 | Thwart Detection | Bypass constructs, spells and traps keyed to passwords or creature types. |
2 | Astounding Disable | Disarm traps and open locks as a move action without provoking. |
2 | Ranged Disable | Disable Device with a thrown or reach weapon, at -5. |
2 | Trap Taker | Disable magical traps with Use Magic Device, or re-key them for your party. |
3 | Ethereal Trapsmith | Full round, 1 use: create a mechanical trap (CR up to your tier) within 30 ft. |
'''),
    ('Class features and stolen power', 'For bards, alchemists, mesmerists and power thieves.', '''
4 | Class Mimic | Standard action, 1 use: copy a willing ally\'s class feature (not limited-use or companion ones) for 10 minutes per tier. |
4 | Enduring Elixir | One elixir, extract or potion of 10 minutes per level or longer lasts a day; at tier 9 retake for 1-minute ones. Rated for alchemists. |
4 | Unending Performance | One creature keeps your morale or competence bonus for 24 hours. Rated for bards. |
4 | Ghostly Performance | Bardic performance needs no action to maintain. Rated for bards. | req=bardic performance
3 | Bottled Talent | Standard action, 1 use: copy a creature\'s limited-use class feature into an item for 10 minutes per tier. |
3 | Path Dabbling | One path ability from another path, meeting its requirements. |
3 | Assured Drinker | Drinking doesn\'t provoke; swift action, 1 use: draw and drink. Rated for alchemists. |
3 | Rebounding Stare | 1 use: hypnotic stare affects one more creature for a round (up to your tier). Rated for mesmerists. | req=hypnotic stare
3 | Quick Trick | Immediate action, 1 use: implant and trigger a mesmerist trick at once. Rated for mesmerists. | req=mesmerist tricks
3 | Transfer Magic | Standard action, 1 use: a touch steals the highest-level spell effect on a creature. |
3 | Enhance Magic Items | + half tier caster level on potions, scrolls, staves and wands; 1 use instead of a charge. |
3 | Inspire Minions | Your morale and competence bonuses are 2 higher for creatures 4 or more Hit Dice below you. |
2 | Steal Power | Standard action: a touch and an opposed roll take one use of mythic power from a foe (once a day per creature). |
2 | Sardonic Wit | Move action, 1 use: end one mind-affecting effect on a creature within 30 ft. |
2 | Clown | Standard action, 1 use: hideous laughter (DC 10 + tier + Cha); out of combat, a burst. |
2 | Control the Mindless | Standard action: a Knowledge check against CMD gives an order to a mindless construct or undead. |
'''),
]
ABIL_BOTTOM = ('Every sneak attacker: [[Fickle Attack]] and [[Vanishing Move]] or [[Mirror Dodge]] at tier 3, [[Bloody Streak]] and [[Precision Critical]] '
               'at tier 6. Skill users add [[Assured Skill]] and [[Master Dilettante]]; alchemists [[Enduring Elixir]].')

UNIVERSAL = {
    'Extra Mythic Power': 5, 'Extra Mythic Feat': 3, 'Legendary Item': 4, 'Mythic Spellcasting': 2, 'Enhanced Ability': 3,
    'Pure Destiny': 3, 'Unchanging': 3, 'Fearless': 3, 'Pure Body': 2, 'Pure Senses': 3, 'Sleepless': 3, 'Mythic Presence': 2,
    'Mythic Sight': 4, 'Farwalker': 2, 'Tongues': 3, 'Pierce the Darkness': 3, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 2,
    'Commune with Power': 1, 'Ultimate Versatility': 2, 'Beyond Morality': 1, 'Divine Source': 1,
    'Display of Strength': 1, 'Display of Dexterity': 3, 'Display of Constitution': 2, 'Display of Intelligence': 2, 'Display of Wisdom': 1,
    'Display of Charisma': 2, 'Interplanar Prestige': 2, 'Binding Ritual': 1, 'Returning Flasks': 3, 'Splash Back': 2, 'Mythic Burn': 1,
    'Borrow Mythic Power': 1, 'Mythic Contact': 1, 'Occult Mastery': 2, 'Phantom Possession': 1, 'Seal of the Star Tower': 2,
    'Voice of the Spire': 2, 'Spellscarred': 2, 'Defy Death': 3, 'Hidden Name 434 Physiology': 1, 'Touched by the Depths': 1, 'Dampen Magic': 2,
    'Telepathic Mindlink': 2, 'Waters of Contemplation': 1, 'Mortal Herald': 1, 'As Foretold': 3, 'Seat of Power': 1,
}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ The trickster attack costs 1 use a round: take it early.',
    'Legendary Item': '+ A weapon or a cloak with legendary powers.',
    'Enhanced Ability': '+ Dex for most tricksters.',
    'Mythic Sight': '+ Blindsense only pinpoints unseen foes: they keep total concealment, so no sneak attack. The second pick\'s true seeing sees non-mythic invisibility and darkness, and then you can sneak attack them.',
    'Returning Flasks': '+ For bomb and alchemical-item throwers.',
}
UNIVERSAL_BOTTOM = ('[[Extra Mythic Power]] first. Then [[Mythic Sight]] (sneak attack needs targets you can see), [[Legendary Item]], and defences '
                    '([[Pure Destiny]], [[Defy Death]]).')

FEATS_SUB = 'The mythic feats a precision striker or skill user wants, by role'
FEATS = ['Mythic Weapon Finesse', 'Mythic Two-Weapon Fighting', 'Mythic Two-Weapon Rend', 'Mythic Weapon Focus', 'Mythic Deadly Stroke',
         'Mythic Rapid Shot', 'Mythic Deadly Aim', 'Mythic Point-Blank Shot', 'Mythic Far Shot', 'Mythic Rapid Reload', 'Mythic Shot on the Run',
         'Mythic Throw Anything', 'Mythic Distance Thrower', 'Mythic Quick Draw', 'Mythic Catch Off-Guard',
         'Mythic Dodge', 'Mythic Mobility', 'Mythic Combat Expertise', 'Mythic Improved Dirty Trick', 'Mythic Improved Steal', 'Mythic Improved Trip',
         'Mythic Improved Unarmed Strike', 'Mythic Stunning Fist', 'Mythic Deceitful', 'Mythic Stealthy', 'Mythic Skill Focus', 'Mythic Spell Lore',
         'Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge',
         'Mythic Improved Initiative', 'Mythic Toughness', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes', 'Mythic Iron Will']
FEATS_BOTTOM = ('Slot 1: [[Mythic Weapon Finesse]] for a finesse fighter (see EitR), [[Mythic Two-Weapon Fighting]] or [[Mythic Rapid Shot]]. Then '
                '[[Extra Mythic Power]], [[Mythic Improved Initiative]] (sneak attack loves acting first) and [[Mythic Skill Focus]].')

CLASSES_INTRO = ('The trickster stacks on any class. It pays most on a character with sneak attack (or another precision source) or a deep skill list.')
CLASSES = '''
5 | Rogue (Unchained) | Named by the path. Sneak attack every round with [[Surprise Strike]], plus skill unlocks and debilitating injury. |
5 | Rogue | Named by the path. As the unchained rogue, with fewer tricks. |
5 | Slayer | Studied target and sneak attack, and a full BAB to land the extra attacks. |
4 | Alchemist | Named by the path. [[Deadly Throw]] with bombs, [[Fickle Attack]], [[Assured Drinker]] and [[Enduring Elixir]]. |
4 | Bard | Named by the path. [[Ghostly Performance]], [[Unending Performance]] and the skill abilities; marshal is a strong rival. |
4 | Investigator | Studied strike and the best skills: [[Assured Skill]], [[Master Dilettante]], [[Critical Skill]]. |
4 | Ninja | A rogue variant with ki tricks: [[Vanishing Move]] and [[Shadow Stealth]] fit. |
3 | Gunslinger | Named by the path. [[Sniper\'s Riposte]], [[Aim for the Eye]] and [[Ricochet]]; champion\'s Distant Barrage is the rival. |
3 | Mesmerist | [[Rebounding Stare]] and [[Quick Trick]] were written for mesmerists. |
3 | Monk (Unchained) | Named by the path. [[Fleet Charge]], [[Titan\'s Bane]] and [[Treacherous Critical]]; champion suits a damage monk too. |
3 | Ranger | Named by the path. Archery with [[Aim for the Eye]], or a skill ranger. |
2 | Fighter | Without sneak attack, the champion suits better. |
'''

TRAPS = [
    ['Surprise Strike works at any range', 'Only against a target within 30 ft.'],
    ['Bloody Streak keeps growing all fight', 'It ends the first round you fail to deal sneak attack, and caps at tier d6.'],
    ['Precision Critical multiplies sneak attack', 'Precision dice are doubled, not multiplied by the weapon\'s critical multiplier.'],
    ['Fickle Attack works on spells', 'Only weapon and alchemical item damage dice.'],
    ['Class Mimic copies spellcasting or rage', 'It can\'t copy limited-use or companion abilities; Bottled Talent copies limited-use ones.'],
    ['Supreme trickster works on mythic foes', 'Only non-mythic foes are always flat-footed.'],
]
FAQS = [
    ('Does Path Dabbling let me pick another path\'s tier 6 ability early?', 'No: you must meet its requirements, including the minimum tier.', ['Path Dabbling']),
]
GAMBIT = [['Tricksters and EitR', 'EitR removes Weapon Finesse (finesse weapons use Dex automatically) and Combat Expertise; see The Elephant in the Room for the mythic feats that need a ruling.']]


def _path(c, *args, **kw):
    mythic_path_tome.plan(c, PATH, *args, **kw)


def build_paths(c, ask):
    A = ask['eitr']
    _path(c, 'The Shadow Knife', 5, ['sneak attack', 'default'], 'Rogue (Unchained)',
          'An unchained rogue who sneak attacks twice a round against foes that are always flat-footed, with damage that climbs every round.',
          'Tier 1 ([[Surprise Strike]]); peaks at tier 6 with [[Bloody Streak]] and [[Precision Critical]].',
          'Flank and full attack, then a swift [[Surprise Strike]]: the target is flat-footed, so it always takes sneak attack. From tier 6, '
          '[[Bloody Streak]] adds +1d6 each round you keep it up.',
          [('Base class', '[[class:Rogue (Unchained)]], two-weapon fighting with finesse weapons.'), ('Race', 'Half-elf or halfling.'),
           ('Scores', 'Str 10, Dex 18, Con 14, Int 14, Wis 10, Cha 8.'), ('Trickster attack', '[[Surprise Strike]].'),
           ('Mythic scores', 'Dex at tiers 2, 4, 6 and 10; Con at 8.'), ('Normal feats', '[[Weapon Finesse]] (from the unchained rogue\'s finesse training), [[Two-Weapon Fighting]], [[Weapon Focus]], [[Combat Expertise]], [[Improved Initiative]].')],
          [(1, '[[Compelling Feint]]; [[Mythic Two-Weapon Fighting]]'), (2, '[[Defensive Move]]; +2 Dex'),
           (3, '[[Fickle Attack]]; [[Mythic Weapon Finesse]]'), (4, '[[Vanishing Move]]; +2 Dex'),
           (5, '[[Extra Mythic Power]]; [[Mythic Improved Initiative]]'), (6, '[[Bloody Streak]]; +2 Dex'),
           (7, '[[Precision Critical]]; [[Extra Mythic Power]]'), (8, '[[Mirror Dodge]]; +2 Con'),
           (9, '[[Slayer\'s Cyclone]]; [[Mythic Weapon Focus]]'), (10, 'Supreme trickster; [[Fickle Attack]] again; +2 Dex')],
          [('[[Belt of Incredible Dexterity]]', ''), ('[[Cloak of Resistance]]', '')],
          ['Sneak-attack immune foes: [[Fickle Attack]] still helps.', 'Weapon Finesse and Combat Expertise change under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Bombardier', 5, ['ranged', 'alchemist'], 'Alchemist',
          'An alchemist who throws a second bomb every round, rolling twice to hit, whose damage dice never roll low and whose mutagen lasts all day.',
          'Tier 1 ([[Deadly Throw]]); peaks at tier 6 with [[Enduring Elixir]].',
          'Throw bombs as a full attack, then a swift [[Deadly Throw]] bomb rolled twice + tier. [[Fickle Attack]] turns low bomb dice into maximum damage.',
          [('Base class', '[[class:Alchemist]] (bomber).'), ('Race', 'Human or tiefling.'), ('Scores', 'Str 10, Dex 16, Con 12, Int 18, Wis 10, Cha 7.'),
           ('Trickster attack', '[[Deadly Throw]].'), ('Mythic scores', 'Int at tiers 2, 4 and 10; Dex at 6 and 8.'),
           ('Normal feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Throw Anything]], [[Distance Thrower]].')],
          [(1, '[[Assured Drinker]]; [[Mythic Point-Blank Shot]]'), (2, '[[Enhance Magic Items]]; +2 Int'),
           (3, '[[Fickle Attack]]; [[Mythic Throw Anything]]'), (4, '[[Fickle Attack]] again; +2 Int'),
           (5, '[[Fickle Attack]] again; [[Mythic Rapid Shot]]'), (6, '[[Enduring Elixir]]; +2 Dex'),
           (7, '[[Mirror Dodge]]; [[Extra Mythic Power]]'), (8, '[[Returning Flasks]]; +2 Dex'),
           (9, '[[Precision Critical]]; [[Mythic Distance Thrower]]'), (10, 'Supreme trickster; [[Extra Mythic Power]] (path ability); +2 Int')],
          [('[[Headband of Vast Intelligence]]', ''), ('[[Belt of Incredible Dexterity]]', '')],
          ['Fire-immune foes: carry other bomb types.', 'Point-Blank Shot and Throw Anything change under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Ghost Gun', 4, ['ranged', 'sniper'], 'Gunslinger',
          'A gunslinger who shoots without provoking, bounces shots around cover, and blinds what it crits.',
          'Tier 1 ([[Surprise Strike]] and [[Sniper\'s Riposte]]); peaks at tier 6.',
          'Full attack with a pistol, then a swift [[Surprise Strike]] within 30 ft. against a flat-footed target. [[Ricochet]] ignores cover.',
          [('Base class', '[[class:Gunslinger]].'), ('Race', 'Human.'), ('Scores', 'Str 10, Dex 18, Con 14, Int 10, Wis 14, Cha 8.'),
           ('Trickster attack', '[[Surprise Strike]].'), ('Mythic scores', 'Dex at tiers 2, 4, 6 and 10; Wis at 8.'),
           ('Normal feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Deadly Aim]], [[Rapid Reload]], [[Improved Initiative]].')],
          [(1, '[[Sniper\'s Riposte]]; [[Mythic Rapid Shot]]'), (2, '[[Ricochet]]; +2 Dex'),
           (3, '[[Fickle Attack]]; [[Mythic Deadly Aim]]'), (4, '[[Mirror Dodge]]; +2 Dex'),
           (5, '[[Unintentional Feint]]; [[Mythic Rapid Reload]]'), (6, '[[Precision Critical]]; +2 Dex'),
           (7, '[[Extra Mythic Power]]; [[Mythic Point-Blank Shot]]'), (8, '[[Mythic Sight]]; +2 Wis'),
           (9, '[[Fickle Attack]] again; [[Mythic Improved Initiative]]'), (10, 'Supreme trickster; [[Defy Death]]; +2 Dex')],
          [('[[Belt of Incredible Dexterity]]', '')],
          ['Without sneak attack, Precision Critical needs another precision source: check yours.', 'Deadly Aim changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Jester', 4, ['bard', 'support'], 'Bard',
          'A bard whose performance runs on its own, whose best bonus lasts all day on one ally, and whose jokes floor enemies with laughter.',
          'Tier 1 ([[Surprise Strike]] and [[Ghostly Performance]]); peaks at tier 6 with [[Unending Performance]].',
          'Start inspire courage; it keeps going with no action. Cast, or [[Clown]] a foe into laughter, and use [[Surprise Strike]] when a foe is close.',
          [('Base class', '[[class:Bard]].'), ('Race', 'Gnome or half-elf.'), ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 18.'),
           ('Trickster attack', '[[Surprise Strike]].'), ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Dex at 8.'),
           ('Normal feats', '[[Lingering Performance]], [[Spell Focus]] (enchantment), [[Weapon Finesse]], [[Deceitful]], [[Skill Focus]] (Bluff).')],
          [(1, '[[Ghostly Performance]]; [[Mythic Spell Lore]]'), (2, '[[Clown]]; +2 Cha'),
           (3, '[[Sardonic Wit]]; [[Extra Mythic Power]]'), (4, '[[Perfect Lie]]; +2 Cha'),
           (5, '[[Inspire Minions]]; [[Mythic Deceitful]]'), (6, '[[Unending Performance]]; +2 Cha'),
           (7, '[[Mirror Dodge]]; [[Mythic Skill Focus]]'), (8, '[[Assured Skill]]; +2 Dex'),
           (9, '[[Persuasive Countenance]]; [[Mythic Weapon Finesse]]'), (10, 'Supreme trickster; [[Mythic Spellcasting]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', '')],
          ['Surprise Strike is weak without sneak attack: it is there for flat-footed bonuses.', 'The marshal gives a bard more party power.'])

    _path(c, 'The Master of All Trades', 5, ['skills'], 'Investigator',
          'An investigator who can attempt any skill, never fails the one that matters, and copies an ally\'s class feature when the day demands it.',
          'Tier 1 ([[Surprise Strike]] and [[Assured Skill]]); peaks at tier 6 with [[Class Mimic]].',
          'Out of combat, [[Assured Skill]] makes the crucial check: roll twice and add your tier. In combat, studied combat and [[Surprise Strike]] for studied strike.',
          [('Base class', '[[class:Investigator]].'), ('Race', 'Human or elf.'), ('Scores', 'Str 10, Dex 14, Con 14, Int 18, Wis 10, Cha 8.'),
           ('Trickster attack', '[[Surprise Strike]].'), ('Mythic scores', 'Int at tiers 2, 4, 6 and 10; Dex at 8.'),
           ('Normal feats', '[[Skill Focus]], [[Weapon Finesse]], [[Improved Initiative]].')],
          [(1, '[[Assured Skill]]; [[Mythic Skill Focus]]'), (2, '[[Master Dilettante]]; +2 Int'),
           (3, '[[Critical Skill]]; [[Mythic Improved Initiative]]'), (4, '[[Unwavering Skill]]; +2 Int'),
           (5, '[[This Might Just Work]]; [[Extra Mythic Power]]'), (6, '[[Class Mimic]]; +2 Int'),
           (7, '[[Perfect Mimic]]; [[Mythic Weapon Finesse]]'), (8, '[[Mirror Dodge]]; +2 Dex'),
           (9, '[[Path Dabbling]]; [[Mythic Paragon]]'), (10, 'Supreme trickster; [[Mythic Sight]]; +2 Int')],
          [('[[Headband of Vast Intelligence]]', '')],
          ['Skill abilities don\'t add damage: combat stays an investigator\'s.', 'Weapon Finesse changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Puppeteer', 3, ['mesmerist', 'control'], 'Mesmerist',
          'A mesmerist whose stare bounces between foes, whose tricks fire the instant they are needed, and whose whispers plant suggestions.',
          'Tier 1 ([[Rebounding Stare]]); peaks at tier 3 with [[Quick Trick]].',
          'Stare at the main foe and bounce it to others with [[Rebounding Stare]]. When an ally is attacked, [[Quick Trick]] implants and fires a trick at once.',
          [('Base class', '[[class:Mesmerist]].'), ('Race', 'Human.'), ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 12, Cha 17.'),
           ('Trickster attack', '[[Surprise Strike]].'), ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Con at 8.'),
           ('Normal feats', '[[Spell Focus]] (enchantment), [[Extra Mesmerist Tricks]], [[Improved Initiative]], [[Deceitful]].')],
          [(1, '[[Rebounding Stare]]; [[Mythic Spell Lore]]'), (2, '[[Persuasive Countenance]]; +2 Cha'),
           (3, '[[Quick Trick]]; [[Extra Mythic Power]]'), (4, '[[Menacing Whisper]]; +2 Cha'),
           (5, '[[Perfect Lie]]; [[Mythic Deceitful]]'), (6, '[[Sardonic Wit]]; +2 Cha'),
           (7, '[[Mirror Dodge]]; [[Mythic Improved Initiative]]'), (8, '[[No One of Consequence]]; +2 Con'),
           (9, '[[Steal Power]]; [[Mythic Paragon]]'), (10, 'Supreme trickster; [[Mythic Spellcasting]]; +2 Cha')],
          [('[[Headband of Alluring Charisma]]', '')],
          ['Rebounding Stare costs 1 use per extra creature each round.', 'Quick Trick and Rebounding Stare are from Heroes of MathFinder World: check your table allows them.'])

    _path(c, 'The Dirty Fighter', 3, ['maneuvers', 'monk'], 'Monk (Unchained)',
          'An unchained monk who trips whole lines of foes, turns critical threats into free maneuvers, and dances through giants\' spaces.',
          'Tier 1 ([[Fleet Charge]] and [[Treacherous Critical]]); peaks at tier 3.',
          'Flurry; on a threat, trip or dirty trick for free with [[Treacherous Critical]], then [[Down Like Dominoes]] down the line. [[Fleet Charge]] for '
          'a move and an extra attack.',
          [('Base class', '[[class:Monk (Unchained)]].'), ('Race', 'Human.'), ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 15, Cha 8.'),
           ('Trickster attack', '[[Fleet Charge]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Wis at 4 and 8.'),
           ('Normal feats', '[[Improved Unarmed Strike]], [[Combat Expertise]], [[Improved Trip]], [[Improved Dirty Trick]].')],
          [(1, '[[Treacherous Critical]]; [[Mythic Improved Trip]]'), (2, '[[Down Like Dominoes]]; +2 Str'),
           (3, '[[Titan\'s Bane]]; [[Mythic Improved Dirty Trick]]'), (4, '[[Deadly Dodge]]; +2 Wis'),
           (5, '[[Combat Trickery]]; [[Mythic Improved Unarmed Strike]]'), (6, '[[Combat Saboteur]]; +2 Str'),
           (7, '[[Mirror Dodge]]; [[Extra Mythic Power]]'), (8, '[[Fickle Attack]]; +2 Wis'),
           (9, '[[Master of Escape]]; [[Mythic Combat Expertise]]'), (10, 'Supreme trickster; [[Pure Destiny]]; +2 Str')],
          [('[[Amulet of Mighty Fists]]', ''), ('[[Belt of Physical Might]]', '')],
          ['The maneuver feats are replaced under EitR (Ask Your GM #{0}).'.format(A), 'Champion gives a monk more damage.'], ask=[A])
