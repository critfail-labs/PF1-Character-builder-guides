"""Mythic Guardian tome: content. Rules from classes/mythic-paths.md and mythic-path-abilities-archmage-guardian.md; tiers from data/mythic-tiers.json."""
from classes.common import mythic_path_tome

PATH, PACKAGE, VERSION, MOTIF = 'Guardian', 'mythic_guardian', '1.2', 'sword'
PREVIOUS = 'MathFinder 1e Mythic Guardian Guide v1.1.pdf (v1.2: the Beast Warden no longer takes the Extra Mythic Power feat twice, two tier-10 Extra Mythic Power picks are labelled as the path ability, the Unkillable Berserker names its two-handed weapon for Furious Focus, and five shared mythic feat notes are corrected)'
TAGLINE = 'a tome for the guardian path, the mythic defender, in MathFinder 1st Edition'
CASTER = False
N_PATHS = 7
PATHS_SUB = 'Seven mythic guardians, planned tier by tier'

LEAD = ('The guardian stands where others fall: it shrugs off blows that would kill a dragon, takes hits meant for its friends, and punishes every '
        'foe that tries to slip past. This tome explains the mythic rules every hero uses, then rates the guardian\'s call, all 60 guardian path '
        'abilities, every universal ability and the mythic feats a defender wants, and plans seven Build Paths tier by tier.')

GLANCE = [
    ('Role', 'The path text puts you at the front of the battle: stand your ground, stop the enemy\'s advance, put yourself in the path of peril, '
             'and take every hit your enemies can give.'),
    ('Classes', 'The path text names barbarians, cavaliers, fighters, inquisitors, monks and paladins, and adds druids, rangers and summoners for the '
                'companion powers.'),
    ('Path features', '+5 bonus hit points per tier (tied with the champion for the most); **guardian\'s call** at tier 1; a path ability every tier; '
                      '**true defender** at tier 10.'),
    ('Strengths', 'Huge damage reduction, saves rerolled, death postponed, and real tools to protect allies: take their hits, draw their arrows and '
                  'lock enemies in place.'),
    ('Weaknesses', 'Few ways to add damage: the guardian makes you hard to kill, not deadly. Many of its best abilities spend mythic power as reactions, '
                   'so the pool drains fast in long fights.'),
]

ROLES = '''
5 | Unkillable tank | [[Absorb Blow]], [[Impervious Body]], [[Invincible Stand]], [[To the Death]] and [[Mythic Resolve]]. Nothing in the game is harder to kill. | ref=no
5 | Bodyguard | [[Sudden Block]], [[Take the Hit]], [[Shield of the Martyr]] and [[Draw Fire]] move the enemy\'s attacks onto you. | ref=no
4 | Lockdown | [[Ever Ready]], [[Retributive Reach]], [[Cage Enemy]] and [[Impassable]]: no one leaves your reach. | ref=no
4 | Companion master | [[Beast\'s Fury]], [[Mythic Companion]], [[Companion Power]] and [[Impervious Companion]] make an animal companion or eidolon mythic too. | ref=no
3 | Field medic | [[Empathic Healing]], [[Relentless Healing]] and [[Mythic Mercy]] keep the party alive. | ref=no
3 | Kinetic wall | [[Guarded Gathering]], [[Opportunistic Blast]] and [[Energy Conduit]] for a kineticist who stands in front. | ref=no
'''

GLANCE_BOTTOM = ('Take [[Sudden Block]] (or [[Absorb Blow]] if you fight alone), then [[Armored Might]] or [[Ever Ready]]. Pick [[Impervious Body]] at tier 3 '
                 'and [[Invincible Stand]] or [[Mythic Resolve]] at tier 6. Add [[Extra Mythic Power]], because nearly every guardian ability is paid for with it. '
                 'Agree the campaign\'s mythic pace first (Ask Your GM #{campaign}).')

BUDGET = ('A guardian spends mythic power as reactions: Sudden Block on each big melee hit, Absorb Blow on each breath weapon, Cage Enemy, Fast Healing, '
          'Mythic Resolve rerolls and surge on saves. At tier 1 you have 5 uses, which is two or three good reactions a fight. Pick a few abilities that '
          'work for free ([[Armored Might]], [[Impervious Body]], [[Ever Ready]], [[To the Death]]) so the pool goes to the moments that matter, and take '
          '[[Extra Mythic Power]] early.')

BUILDING = dict(
    feats='**Plan Toughness, Combat Reflexes, Shield Focus and the save feats: each has a mythic version a guardian wants.**',
    path_pick='**Guardian for a tank, a bodyguard or a companion character.** If you want to deal the damage, take champion; if you lead, marshal.',
    tier1='**Sudden Block if allies stand beside you; Absorb Blow for spells and breath weapons; Beast\'s Fury for a companion.**',
    scores='**Your attack score first, then Con:** Con adds hit points and Fortitude, and a guardian is built to soak.',
    budget='**Every reaction costs 1 use.** Mix in abilities that work for free, and take [[Extra Mythic Power]] early.',
    weak='**Guardians deal modest damage:** add [[Mythic Power Attack]] or a damage-dealing ally, and see the champion for offence.',
)

CAPSTONE = ('Damage from a melee or ranged attack by a non-mythic creature is halved, after resistances and damage reduction. Once a round, when an '
            'enemy scores a critical hit against you, you regain 1 use.')

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs 1 use of mythic power. [[Additional Call]] lets you learn a second, and a third.')
CALL = '''
5 | Sudden Block | Immediate action against a melee attack on you or an adjacent ally: add your tier to AC, the attacker rolls twice and takes the lower, then you or the ally attack back, bypassing all DR. Defence and offence in one reaction. | ref=no
4 | Absorb Blow | Immediate action when one source damages you: reduce it by 5 per tier, before other reductions. Every 10 points prevented gives DR 1/epic and resist 5 to all five energies for 1 minute. Works on spells and breath. | ref=no
4 | Beast\'s Fury | Swift action: your animal companion, cohort, eidolon, familiar or bonded mount moves its speed and makes a natural attack, rolled twice, ignoring all DR, on top of its own turn. Rated for companion builds. | ref=no
'''
CALL_BOTTOM = ('[[Sudden Block]] for a melee tank in a party: it protects an ally, makes the attack likely to miss and hits back. [[Absorb Blow]] if your '
               'danger is spells and breath weapons rather than swords. [[Beast\'s Fury]] only with a strong companion.')

ABIL_INTRO = ('Grouped by what they do. Abilities that need a class feature (mercy, wild shape, a companion, kinetic blast) are rated for the characters who have them.')

ABILITIES = [
    ('Taking the hits', 'What makes the guardian the hardest hero to kill.', '''
5 | Impervious Body | DR 5/epic, rising to 10 at tier 6 and 15 at tier 9 if retaken. Epic DR stops nearly everything. | req=up to three times
5 | Invincible Stand | Swift action, 1 use: DR 20/- for tier rounds, until you move or are moved. |
5 | Mythic Resolve | 1 use after any saving throw: roll again, as often as you have uses, and keep the best. No action needed. |
4 | Armored Might | The armor bonus of your armor counts 50% higher, up to + half tier. Always on. |
4 | To the Death | Below 0 hit points you stay up, staggered, losing 1 hit point only on turns you take a standard action. |
4 | Fast Healing | Swift action, 1 use: fast healing 5 for 1 minute; 10 and 15 if retaken at tiers 3 and 6. | req=up to three times
4 | Shrug It Off | Immediate action, 1 use: a confirmed critical hit on you or your companion becomes a normal hit. |
4 | Lesson Learned | After failing a save against a supernatural or spell-like ability, +5 on later saves against it for tier minutes. |
4 | Adamantine Mind | + tier on saves against mind-affecting effects; a failed attacker must save or be stunned for a round. |
3 | Cling to Life | When you die, healing still works on you at half value; healed to full, you return with negative levels. A safety net. |
3 | Indomitable | Immune to one condition: staggered, confused, frightened, blinded and so on. Lesser and greater versions still apply. |
3 | Quick Recovery | Dazed, dazzled, deafened, sickened and stunned last half as long; retake to add blinded, nauseated and paralyzed. | can_take=twice
3 | Irrepressible Soul | Free action, 1 use: a new save against a charm, compulsion, domination, polymorph or disguising effect on you. |
3 | Sacrificial Shield | Once a round, block a weapon hit with your shield: its hardness and hit points absorb the damage (1 use spares the shield). | req=a shield
3 | Incredible Parry | The duelist\'s parry; 1 use adds your tier to the parry roll. |
3 | Parry Spell | Immediate action, 1 use: block a ray or single-target spell (level up to your tier) on you or an adjacent ally with an attack roll. |
3 | Immovable | + tier to CMD against bull rush, drag, reposition and trip; 1 use makes a successful one fail. |
3 | Earth Protection | Standard action, 1 use while touching earth or stone: you and allies within 30 ft. gain DR 10/adamantine for 1 minute. |
2 | Armor Master | No armor check penalty, spell failure or max Dex with light armor and shields; retakes add medium and heavy armor. | req=up to three times
2 | Affliction Resistance | One successful save cures a disease or poison and grants immunity for half tier hours. |
2 | Unbreakable Resilience | Recover physical (or mental) ability damage at 1 point an hour; 1 use restores a point. Retake for all six. | req=6th tier; can_take=twice
2 | Uncanny Adaptability | Standard action, 1 use: a sphere of planar adaptation (5 ft. per tier) for the party, for tier hours. |
3 | Shadow\'s Embrace | Immediate action, 1 use: corporeal and incorporeal at once for a round, shifting as an immediate action. | req=needs the Star Tower; ask={realms}
3 | World\'s Heart | While touching the ground, + half tier to Strength checks and CMD; 1 use removes fatigue and adds + half tier to attack and damage. | req=needs the Star Tower; ask={realms}
'''),
    ('Protecting allies', 'The bodyguard\'s tools: move the danger onto yourself.', '''
5 | Take the Hit | Immediate action when an adjacent ally is hit: take half the damage yourself (your DR does not apply), with none of its other effects. |
4 | Shield of the Martyr | 1 use: Take the Hit on an ally within 30 ft., or take all of an adjacent ally\'s damage and effects. | req=Take the Hit
4 | Draw Fire | Immediate action (or free with 1 use): a ranged attack on an ally within 30 ft. targets you instead. |
4 | Additional Call | Learn a second guardian\'s call; take again for the third. | can_take=twice
3 | Guardian\'s Shout | 1 use when you save against an area effect: allies within 100 ft. add your tier to their saves against it. |
3 | Empathic Healing | 1 use: move 10 damage per tier from a touched ally to yourself; 2 uses move a disease or poison. |
3 | Relentless Healing | 1 use: your healing spell or class feature raises a creature dead for under a round. |
3 | Mythic Mercy | Mercies always remove non-mythic curses, diseases and poisons; 1 use adds break enchantment. Rated for paladins. | req=mercy class feature
2 | Knowledgeable Guardian | + double tier on Knowledge checks to identify monsters; 1 use shares the answer telepathically. |
'''),
    ('Holding the line', 'Lock enemies down and punish them for moving.', '''
5 | Ever Ready | + tier to attack and damage on attacks of opportunity, attacks of opportunity while flat-footed, and one more per round at tiers 3, 6 and 9. |
4 | Retributive Reach | Your reach counts 5 ft. longer for attacks of opportunity; 1 use adds your tier to one. |
4 | Cage Enemy | Immediate action, 1 use: until your next turn, any movement out of your reach (even a 5-foot step) provokes, and a hit stops the movement. Or a charge that pins the target. |
3 | Impassable | Cage Enemy hits also let you trip, dirty trick or sunder for free at +2. | req=Cage Enemy
3 | Turn the Tables | Immediate action, 1 use: when a maneuver against you fails, try the same maneuver back at +10. |
3 | Avenging Maneuver | A creature that confirms a melee critical hit on you provokes a free bull rush, disarm, sunder or trip. |
3 | Drive Back | Full-round action: one bull rush against every foe in reach (free with Whirlwind Attack hits). |
2 | Burst Through | Charge through allies, and overrun foes in the way. |
2 | Dimensional Grappler | A creature you grapple that tries to teleport: save to block it or go along. |
2 | Ranged Disarm | Disarm at range with Dex + tier; beat CMD by 10 and both hands drop their items. |
2 | Mighty Hurler | Rock throwing and catching with any object two sizes smaller than you. Retakes extend it. | req=up to three times
2 | Borrow Elements | Store half the energy damage you take; spend 5 for +1d6 on a hit, or 1 use for a ray. |
'''),
    ('Companions and class features', 'For druids, hunters, rangers, cavaliers, summoners and kineticists.', '''
4 | Mythic Companion | Your animal companion, cohort, eidolon, familiar or mount can surge tier times a day. |
4 | Companion Power | Your companion gains one guardian path ability as a 1st-tier guardian (a power-costing one three times a day). |
4 | Impervious Companion | Your companion gains your Impervious Body DR. | req=Impervious Body
3 | Guarded Gathering | Gathering power gives a deflection bonus of half tier. Rated for kineticists. | req=gather power
3 | Opportunistic Blast | Immediate action, 1 use: when an ally makes an attack of opportunity, you blast the same foe, with infusions. Rated for kineticists. | req=kinetic blast
3 | Energy Conduit | Immediate action, 1 use: for tier rounds ignore 5 energy damage per hit and turn it into burn reduction. Rated for kineticists. | req=kinetic blast
3 | Pack Wild Shape | 1 use: up to tier allies take your wild shape form, sharing its duration. Rated for druids. | req=wild shape
2 | Partial Transformation | 1 use: change part of your body in wild shape, keeping hands, voice or armor. | req=wild shape
2 | Possess Companion | 1 use: project your soul into your companion, as magic jar, sharing its memories. |
2 | Raise Animal | 1 use: raise a buried animal or companion overnight (raise dead; resurrection at tier 3, true resurrection at 6). |
'''),
    ('Travel and utility', '', '''
2 | Imprinting Hand | Touch a foe to learn its weaknesses (mythic flaw included) and track it within a mile. |
2 | Supreme Tracker | 1 use with something that carries a creature\'s scent: sense its direction and state while it is on your plane. |
2 | Indefatigable Traveler | Run and charge while fatigued or exhausted; 1 use to hustle for tier hours. |
1 | Mule\'s Strength | Carrying capacity as if Strength were 5 higher, per pick. | req=more than once
1 | Stasis | Full round, 1 use: a trance where a year passes like a minute. A story tool. |
'''),
]
ABIL_BOTTOM = ('Every guardian: [[Impervious Body]] at tier 3 and [[Invincible Stand]] or [[Mythic Resolve]] at tier 6. Fill tiers 1 and 2 with [[Armored Might]], '
               '[[Ever Ready]] or [[Adamantine Mind]]; bodyguards add [[Take the Hit]] at 6 and [[Shield of the Martyr]] after it.')

UNIVERSAL = {
    'Extra Mythic Power': 5, 'Extra Mythic Feat': 3, 'Legendary Item': 4, 'Mythic Spellcasting': 2, 'Enhanced Ability': 3,
    'Pure Destiny': 4, 'Unchanging': 3, 'Fearless': 4, 'Pure Body': 3, 'Pure Senses': 3, 'Sleepless': 3, 'Mythic Presence': 2,
    'Mythic Sight': 3, 'Farwalker': 2, 'Tongues': 2, 'Pierce the Darkness': 3, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 1,
    'Commune with Power': 2, 'Ultimate Versatility': 1, 'Beyond Morality': 1, 'Divine Source': 1,
    'Display of Strength': 3, 'Display of Dexterity': 2, 'Display of Constitution': 3, 'Display of Intelligence': 1, 'Display of Wisdom': 2,
    'Display of Charisma': 2, 'Interplanar Prestige': 2, 'Binding Ritual': 1, 'Returning Flasks': 1, 'Splash Back': 1, 'Mythic Burn': 2,
    'Borrow Mythic Power': 1, 'Mythic Contact': 1, 'Occult Mastery': 1, 'Phantom Possession': 1, 'Seal of the Star Tower': 2,
    'Voice of the Spire': 2, 'Spellscarred': 2, 'Defy Death': 4, 'Hidden Name 434 Physiology': 2, 'Touched by the Depths': 1, 'Dampen Magic': 3,
    'Telepathic Mindlink': 2, 'Waters of Contemplation': 1, 'Mortal Herald': 1, 'As Foretold': 3, 'Seat of Power': 1,
}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ Almost every guardian ability is a reaction that costs 1 use: take it early, maybe twice.',
    'Legendary Item': '+ Armor or a shield with legendary powers fits the path.',
    'Enhanced Ability': '+ Con for hit points, or your attack score.',
    'Fearless': '+ A front-liner must not run: fear immunity keeps you in place.',
    'Defy Death': '+ Stacks with To the Death and Cling to Life for the hardest-to-kill hero.',
    'Mythic Burn': '+ For a kineticist guardian.',
}
UNIVERSAL_BOTTOM = ('[[Extra Mythic Power]] first. Then [[Fearless]], [[Pure Destiny]] and [[Defy Death]] for a front-liner, and [[Legendary Item]] on your armor or shield.')

FEATS_SUB = 'The mythic feats a defender wants, by role'
FEATS = ['Mythic Toughness', 'Mythic Combat Reflexes', 'Mythic Shield Focus', 'Mythic Saving Shield', 'Mythic Shield Slam', 'Mythic Two-Weapon Defense',
         'Mythic Missile Shield', 'Mythic Iron Will', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes', 'Mythic Endurance', 'Mythic Dodge',
         'Mythic Defensive Combat Training', 'Mythic Combat Expertise', 'Mythic Power Attack', 'Mythic Weapon Focus', 'Mythic Vital Strike',
         'Mythic Improved Initiative', 'Mythic Disruptive', 'Mythic Spellbreaker', 'Mythic Strike Back', 'Mythic Lunge',
         'Mythic Improved Trip', 'Mythic Improved Bull Rush', 'Mythic Improved Grapple', 'Mythic Improved Unarmed Strike', 'Mythic Stunning Fist',
         'Mythic Mounted Combat', 'Mythic Point-Blank Shot', 'Mythic Natural Spell', 'Mythic Channel Smite',
         'Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge']
FEATS_BOTTOM = ('Slot 1: [[Mythic Toughness]] or [[Mythic Combat Reflexes]]. Then [[Mythic Shield Focus]] and [[Mythic Saving Shield]] for a shield bearer, '
                'the save feats, and [[Extra Mythic Power]]. Add [[Mythic Power Attack]] so you still threaten damage.')

CLASSES_INTRO = ('The guardian stacks on any class. It pays most on a front-liner who already wears heavy armor or has a companion, and on classes with a '
                 'class feature that has its own guardian ability (mercy, wild shape, kinetic blast).')
CLASSES = '''
5 | Paladin | Named by the path. [[Mythic Mercy]], strong saves, lay on hands to fuel [[Take the Hit]]. The classic bodyguard. |
5 | Fighter | Named by the path. Heavy armor and shield feats make [[Armored Might]], [[Sacrificial Shield]] and the shield mythic feats shine. |
5 | Barbarian | Named by the path. Rage hit points plus guardian DR and [[To the Death]] make a nearly unkillable brute. |
4 | Cavalier | Named by the path. A mount for [[Mythic Companion]], and challenge draws enemies to you. |
4 | Monk | Named by the path. Good saves, [[Adamantine Mind]] and [[Incredible Parry]]; the champion suits a damage monk better. |
4 | Monk (Unchained) | As the monk. |
4 | Inquisitor | Named by the path. Judgments for protection; a solid second-line guardian. |
4 | Druid | Named for the companion powers. [[Pack Wild Shape]], [[Partial Transformation]] and [[Companion Power]]. |
4 | Kineticist | [[Guarded Gathering]], [[Opportunistic Blast]] and [[Energy Conduit]] were written for kineticists. |
3 | Ranger | Named for the companion powers; [[Supreme Tracker]] fits too. |
3 | Hunter | A companion class; [[Beast\'s Fury]] and [[Companion Power]] double its pet. |
3 | Summoner (Unchained) | Named for the companion powers: the eidolon becomes the tank. |
3 | Warpriest | Heavy armor and self-buffs; [[Relentless Healing]] works with fervor. |
2 | Oracle | Only with a front-line mystery; the hierophant usually suits better. |
'''

TRAPS = [
    ['Take the Hit uses your damage reduction', 'Your DR and resistances don\'t apply to the half you take; the ally\'s own defences apply before the split.'],
    ['Invincible Stand lasts the whole fight', 'It lasts tier rounds and ends the moment you move or are moved.'],
    ['Sudden Block works on ranged attacks', 'Only on melee attacks against you or an adjacent ally. Use Draw Fire for ranged attacks.'],
    ['Absorb Blow stacks after resistance', 'It applies before any other reduction, then your resistances and DR apply to what remains.'],
    ['Impervious Body can be taken at tier 3 three times', 'The second pick needs tier 6 and the third tier 9.'],
    ['True defender halves everything', 'Only melee and ranged attacks by non-mythic creatures, and only after other reductions.'],
]
FAQS = [
    ('Does Impervious Companion need Impervious Body?', 'Yes: the companion gains the epic DR you have from Impervious Body, so take Impervious Body first.', ['Impervious Companion']),
]
GAMBIT = [['Guardians and EitR', 'EitR removes Power Attack and Combat Expertise and changes the shield feats; see The Elephant in the Room for the mythic feats that need a ruling.']]


def _path(c, *args, **kw):
    mythic_path_tome.plan(c, PATH, *args, **kw)


def build_paths(c, ask):
    A = ask['eitr']
    _path(c, 'The Living Wall', 5, ['tank', 'default'], 'Fighter',
          'A sword-and-board fighter whose armor counts half again, who blocks blows aimed at friends, and who shrugs off what still lands.',
          'Tier 1 ([[Sudden Block]] and [[Armored Might]]); peaks at tier 6 with [[Invincible Stand]].',
          'Stand beside the ally the enemy wants. When a big melee attack comes, [[Sudden Block]]: the attacker rolls twice against your boosted AC, '
          'and you hit back through its DR. In the boss fight, [[Invincible Stand]] for DR 20/- and hold your square.',
          [('Base class', '[[class:Fighter]], heavy armor and a heavy shield.'), ('Race', 'Human or dwarf.'),
           ('Scores', 'Str 18, Dex 13, Con 14, Int 10, Wis 12, Cha 8.'), ('Call', '[[Sudden Block]].'),
           ('Mythic scores', 'Str at tiers 2, 6 and 10; Con at 4 and 8.'),
           ('Normal feats', '[[Shield Focus]], [[Saving Shield]], [[Toughness]], [[Combat Reflexes]], [[Weapon Focus]], [[Power Attack]].')],
          [(1, '[[Armored Might]]; [[Mythic Shield Focus]]'), (2, '[[Ever Ready]]; +2 Str'),
           (3, '[[Impervious Body]]; [[Mythic Toughness]]'), (4, '[[Extra Mythic Power]]; +2 Con'),
           (5, '[[Sacrificial Shield]]; [[Mythic Saving Shield]]'), (6, '[[Invincible Stand]]; +2 Str'),
           (7, '[[Impervious Body]] again (DR 10/epic); [[Mythic Combat Reflexes]]'), (8, '[[Mythic Resolve]]; +2 Con'),
           (9, '[[Impervious Body]] again (DR 15/epic); [[Mythic Power Attack]]'), (10, 'True defender; [[Fearless]]; +2 Str')],
          [('[[Belt of Physical Might]]', 'Str and Con'), ('[[Cloak of Resistance]]', 'saves')],
          ['Sudden Block needs the ally next to you: plan formation.', 'Flying and ranged foes ignore you: add [[Draw Fire]] if they are common.'],
          'Power Attack and the shield feats change under EitR (Ask Your GM #{0}).'.format(A), ask=[A])

    _path(c, 'The Unkillable Berserker', 5, ['tank', 'damage'], 'Barbarian',
          'A raging barbarian who stays up below 0 hit points, soaks breath weapons, and grows harder to hurt the more damage it takes.',
          'Tier 1 ([[Absorb Blow]]); peaks at tier 6.',
          'Rage and charge. When a spell, breath or crit lands, [[Absorb Blow]] to cut it by 5 per tier and gain DR and resistances for the fight. '
          'Below 0 hit points, [[To the Death]] keeps you swinging.',
          [('Base class', '[[class:Barbarian]] with a greataxe or other two-handed weapon (Furious Focus needs a weapon wielded in two hands).'), ('Race', 'Half-orc or human.'), ('Scores', 'Str 18, Dex 14, Con 14, Int 8, Wis 12, Cha 8.'),
           ('Call', '[[Absorb Blow]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Con at 4 and 8.'),
           ('Normal feats', '[[Power Attack]], [[Toughness]], [[Furious Focus]], [[Iron Will]], [[Vital Strike]].')],
          [(1, '[[Lesson Learned]]; [[Mythic Power Attack]]'), (2, '[[Fast Healing]]; +2 Str'),
           (3, '[[To the Death]]; [[Mythic Toughness]]'), (4, '[[Impervious Body]]; +2 Con'),
           (5, '[[Shrug It Off]]; [[Extra Mythic Power]]'), (6, '[[Indomitable]] (staggered); +2 Str'),
           (7, '[[Mythic Resolve]]; [[Mythic Iron Will]]'), (8, '[[Defy Death]]; +2 Con'),
           (9, '[[Impervious Body]] again; [[Mythic Vital Strike]]'), (10, 'True defender; [[Cling to Life]]; +2 Str')],
          [('[[Belt of Physical Might]]', ''), ('[[Cloak of Resistance]]', '')],
          ['Rage ends with fatigue: [[World\'s Heart]] or a GM-approved option removes it.', 'Will saves stay weak: [[Mythic Iron Will]] and [[Mythic Resolve]] help.'])

    _path(c, 'The Martyr Knight', 5, ['bodyguard', 'healer'], 'Paladin',
          'A paladin who takes the hits meant for friends, heals them by taking their wounds, and lifts curses with every mercy.',
          'Tier 1 ([[Sudden Block]] and [[Mythic Mercy]]); peaks at tier 7 with [[Shield of the Martyr]].',
          'Stand by the wizard. [[Sudden Block]] the first big swing, [[Take the Hit]] on the rest, and lay on hands yourself afterwards. '
          'With [[Shield of the Martyr]], guard any ally within 30 ft.',
          [('Base class', '[[class:Paladin]].'), ('Race', 'Human or aasimar.'), ('Scores', 'Str 16, Dex 12, Con 14, Int 8, Wis 10, Cha 16.'),
           ('Call', '[[Sudden Block]].'), ('Mythic scores', 'Cha at tiers 2, 6 and 10; Str at 4 and 8.'),
           ('Normal feats', '[[Shield Focus]], [[Saving Shield]], [[Toughness]], [[Extra Lay On Hands]], [[Power Attack]], [[Channel Smite]].')],
          [(1, '[[Mythic Mercy]]; [[Mythic Toughness]]'), (2, '[[Draw Fire]]; +2 Cha'),
           (3, '[[Impervious Body]]; [[Mythic Shield Focus]]'), (4, '[[Empathic Healing]]; +2 Str'),
           (5, '[[Guardian\'s Shout]]; [[Extra Mythic Power]]'), (6, '[[Take the Hit]]; +2 Cha'),
           (7, '[[Shield of the Martyr]]; [[Mythic Saving Shield]]'), (8, '[[Mythic Resolve]]; +2 Str'),
           (9, '[[Relentless Healing]]; [[Mythic Channel Smite]]'), (10, 'True defender; [[Extra Mythic Power]] (path ability); +2 Cha')],
          [('[[Belt of Physical Might]]', ''), ('[[Headband of Alluring Charisma]]', '')],
          ['Take the Hit ignores your DR: keep your hit points high.', 'Damage is modest: smite carries it.'])

    _path(c, 'The Beast Warden', 4, ['companion'], 'Druid',
          'A druid whose animal companion surges, ignores DR, shares your epic damage reduction and gains a guardian power of its own.',
          'Tier 1 ([[Beast\'s Fury]]); peaks at tier 6 with [[Companion Power]].',
          'Buff with spells; when the companion is in place, [[Beast\'s Fury]] gives it a free move and a rolled-twice bite that ignores DR. '
          'Out of combat, [[Pack Wild Shape]] turns the party into wolves or eagles.',
          [('Base class', '[[class:Druid]] with an animal companion.'), ('Race', 'Human or half-elf.'),
           ('Scores', 'Str 13, Dex 12, Con 14, Int 10, Wis 18, Cha 8.'), ('Call', '[[Beast\'s Fury]].'),
           ('Mythic scores', 'Wis at tiers 2, 4, 6 and 10; Con at 8.'), ('Normal feats', '[[Natural Spell]], [[Augment Summoning]], [[Spell Focus]], [[Toughness]].')],
          [(1, '[[Mythic Companion]]; [[Mythic Natural Spell]]'), (2, '[[Pack Wild Shape]]; +2 Wis'),
           (3, '[[Impervious Body]]; [[Extra Mythic Power]]'), (4, '[[Impervious Companion]]; +2 Wis'),
           (5, '[[Partial Transformation]]; [[Mythic Spell Lore]]'), (6, '[[Companion Power]] (Ever Ready for the companion); +2 Wis'),
           (7, '[[Raise Animal]]; [[Mythic Toughness]]'), (8, '[[Mythic Resolve]]; +2 Con'),
           (9, '[[Fast Healing]]; [[Mythic Paragon]]'), (10, 'True defender; [[Mythic Spellcasting]]; +2 Wis')],
          [('[[Headband of Inspired Wisdom]]', ''), ('barding and an amulet for the companion', '')],
          ['The hierophant gives a druid stronger spells; take guardian for the companion.', 'Beast\'s Fury costs a swift action and 1 use each round.'])

    _path(c, 'The Gatekeeper', 4, ['control'], 'Fighter',
          'A reach fighter whom no foe can walk past: every step provokes, every hit stops movement, and every stopped foe is tripped.',
          'Tier 1 ([[Ever Ready]]); peaks at tier 6 with [[Impassable]].',
          'Stand with a polearm. Foes that move near you provoke, at + tier to hit and damage. When the fight matters, [[Cage Enemy]]: even 5-foot steps '
          'provoke, a hit ends their movement, and [[Impassable]] trips them too.',
          [('Base class', '[[class:Fighter]] with a glaive or guisarme.'), ('Race', 'Human.'), ('Scores', 'Str 18, Dex 14, Con 14, Int 10, Wis 10, Cha 8.'),
           ('Call', '[[Sudden Block]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Dex at 4 and 8.'),
           ('Normal feats', '[[Combat Reflexes]], [[Stand Still]], [[Power Attack]], [[Combat Expertise]], [[Improved Trip]], [[Disruptive]] (fighter 6th).')],
          [(1, '[[Ever Ready]]; [[Mythic Combat Reflexes]]'), (2, '[[Retributive Reach]]; +2 Str'),
           (3, '[[Cage Enemy]]; [[Mythic Improved Trip]]'), (4, '[[Armored Might]]; +2 Dex'),
           (5, '[[Impervious Body]]; [[Mythic Power Attack]]'), (6, '[[Impassable]]; +2 Str'),
           (7, '[[Turn the Tables]]; [[Mythic Disruptive]]'), (8, '[[Mythic Resolve]]; +2 Dex'),
           (9, '[[Invincible Stand]]; [[Extra Mythic Power]]'), (10, 'True defender; [[Fearless]]; +2 Str')],
          [('[[Belt of Physical Might]]', ''), ('[[Gloves of Dueling]]', '')],
          ['Flying and teleporting foes avoid you: [[Dimensional Grappler]] or ranged backup.', 'The trip feats change under EitR (Ask Your GM #{0}).'.format(A)],
          'Combat Expertise and Improved Trip are replaced under EitR (Ask Your GM #{0}).'.format(A), ask=[A])

    _path(c, 'The Iron Mind Monk', 4, ['tank', 'saves'], 'Monk (Unchained)',
          'An unchained monk whose saves are nearly perfect, who stuns anyone who tries to bewitch it, and who turns failed maneuvers back on the attacker.',
          'Tier 1 ([[Adamantine Mind]]); peaks at tier 6.',
          'Flurry the caster. Mind-affecting spells bounce and stun their caster; failed grapples and trips come back at +10 with [[Turn the Tables]].',
          [('Base class', '[[class:Monk (Unchained)]].'), ('Race', 'Human.'), ('Scores', 'Str 16, Dex 14, Con 14, Int 10, Wis 15, Cha 8.'),
           ('Call', '[[Sudden Block]].'), ('Mythic scores', 'Str at tiers 2, 6 and 10; Wis at 4 and 8.'),
           ('Normal feats', '[[Improved Unarmed Strike]], [[Stunning Fist]], [[Dodge]], [[Combat Reflexes]], [[Toughness]].')],
          [(1, '[[Adamantine Mind]]; [[Mythic Improved Unarmed Strike]]'), (2, '[[Quick Recovery]]; +2 Str'),
           (3, '[[Turn the Tables]]; [[Mythic Stunning Fist]]'), (4, '[[Incredible Parry]]; +2 Wis'),
           (5, '[[Impervious Body]]; [[Mythic Dodge]]'), (6, '[[Mythic Resolve]]; +2 Str'),
           (7, '[[Irrepressible Soul]]; [[Extra Mythic Power]]'), (8, '[[Indomitable]] (confused); +2 Wis'),
           (9, '[[Fast Healing]]; [[Mythic Toughness]]'), (10, 'True defender; [[Pure Destiny]]; +2 Str')],
          [('[[Amulet of Mighty Fists]]', ''), ('[[Belt of Physical Might]]', '')],
          ['Damage is modest: the champion is the damage monk.', 'Improved Unarmed Strike changes under EitR (Ask Your GM #{0}).'.format(A)], ask=[A])

    _path(c, 'The Kinetic Bulwark', 3, ['kineticist', 'ranged'], 'Kineticist',
          'An earth kineticist who stands in front, turns incoming energy into free burn and blasts every foe an ally strikes.',
          'Tier 1 ([[Guarded Gathering]]); peaks at tier 6 with [[Energy Conduit]].',
          'Gather power for a deflection bonus, then blast. When an ally makes an attack of opportunity, [[Opportunistic Blast]] the same foe.',
          [('Base class', '[[class:Kineticist]], earth.'), ('Race', 'Dwarf or human.'), ('Scores', 'Str 10, Dex 14, Con 18, Int 10, Wis 14, Cha 8.'),
           ('Call', '[[Absorb Blow]].'), ('Mythic scores', 'Con at tiers 2, 4, 6 and 10; Dex at 8.'),
           ('Normal feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Toughness]], [[Weapon Focus]] (blast), [[Iron Will]].')],
          [(1, '[[Guarded Gathering]]; [[Mythic Toughness]]'), (2, '[[Borrow Elements]]; +2 Con'),
           (3, '[[Opportunistic Blast]]; [[Mythic Point-Blank Shot]]'), (4, '[[Impervious Body]]; +2 Con'),
           (5, '[[Earth Protection]]; [[Extra Mythic Power]]'), (6, '[[Energy Conduit]]; +2 Con'),
           (7, '[[Mythic Burn]]; [[Mythic Weapon Focus]]'), (8, '[[Mythic Resolve]]; +2 Dex'),
           (9, '[[Lesson Learned]]; [[Mythic Iron Will]]'), (10, 'True defender; [[Extra Mythic Power]] (path ability); +2 Con')],
          [('[[Belt of Mighty Constitution]]', '')],
          ['The kineticist abilities are from Heroes of MathFinder World: check your table allows them.', 'Point-Blank Shot changes under EitR.'])
