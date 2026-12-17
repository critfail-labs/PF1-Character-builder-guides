"""Mythic Champion tome v1.1: content. Rules from classes/mythic-paths.md and mythic-path-abilities-archmage-guardian.md; tiers from data/mythic-tiers.json.
v1.1: verified tier groups (v1.0 inferred them), shared mythic rules chapters, universal abilities from classes/common/mythic_universal.py."""
from . import paths

PATH, PACKAGE, VERSION, MOTIF = 'Champion', 'mythic_champion', '1.4', 'sword'
PREVIOUS = ('MathFinder 1e Mythic Champion Guide v1.3.pdf (v1.4: Disabling Strike disables an arm or a leg, not a wing, and five shared mythic '
            'feat notes are corrected; v1.3 corrected which creatures are immune to critical hits)')
TAGLINE = 'a tome for the champion path, and for building any mythic warrior, in MathFinder 1st Edition'
CASTER = False
N_PATHS = 12
PATHS_SUB = 'Twelve mythic champions, planned tier by tier'
build_paths = paths.build_paths

LEAD = ('Mythic power turns a good warrior into a legend: extra attacks, rerolls, damage that ignores every defence, and full attacks on the move. '
        'This tome explains the mythic rules every hero uses, then covers the champion, the path for weapon users: the champion\'s strike, all 59 '
        'champion path abilities, every universal ability, the mythic feats a champion wants, the base classes that suit it, and twelve Build Paths '
        'planned tier by tier.')

GLANCE = [
    ('Role', 'Take the fight to the enemy and dominate any melee you charge into: control foes, move freely across the battlefield, take on many foes at once.'),
    ('Classes', 'The path text names barbarians, cavaliers, fighters, monks, paladins and rangers, and says magi and rogues can use it too.'),
    ('Path features', '+5 bonus hit points per tier; a **champion\'s strike** at tier 1 (an extra swift-action attack for 1 mythic power); '
                      'a path ability every tier; **legendary champion** at tier 10.'),
    ('Strengths', 'Extra attacks every round, damage that bypasses all damage reduction, full attacks on the move, and one-attack-hits-everything abilities.'),
    ('Weaknesses', 'Almost nothing for saving throws or utility: spend universal abilities on defence. Mythic power runs out fast in long days.'),
]

ROLES = '''
5 | Full-attack damage dealer | [[Fleet Warrior]] and [[Precision]] fix the two problems of full attacks (standing still, and missing with iteratives). The default champion. | ref=no
5 | Archer | [[Distant Barrage]] ignores cover and concealment and bypasses all DR every round; [[Precision]] works on ranged iteratives too. | ref=no
4 | Crowd breaker | [[Sweeping Strike]] and [[Fistful of Daggers]] hit everything in reach or in a cone with one roll; [[Groundshaker]] knocks crowds prone. | ref=no
4 | Class-feature amplifier | [[Mythic Smite]], [[Mythic Rage]], [[Mythic Ki]] and [[Overcharged Blast]] turn a class feature into a mythic one. | ref=no
3 | Maneuver master | [[Maneuver Expert]] and the grapple abilities make maneuvers safe and devastating; strongest for grapplers. | ref=no
3 | Mounted charger | [[Fleet Charge]], [[Mounted Maniac]] and [[Burst Through]] make the charge reliable; mounts are still awkward indoors. | ref=no
2 | Defender | The champion has few defensive abilities; take the guardian path, or [[Dual Path]], for a tank. | ref=no
'''

GLANCE_BOTTOM = ('A champion does one thing: hit harder, more often and more reliably than anyone else. Take [[Sudden Attack]] or [[Distant Barrage]], '
                 'then [[Fleet Warrior]] and [[Precision]] at tier 3, and spend the universal abilities on more mythic power and on defences. Agree the '
                 'campaign\'s mythic pace first (Ask Your GM #{campaign}).')

BUDGET = ('Every mythic choice competes for the same daily pool. A champion typically spends 1 use a round on the champion\'s strike, plus surges '
          'on key rolls and amazing initiative in big fights. At tier 1 that is five rounds of strikes, so the pool decides how many fights a day you can '
          'be mythic in.')

BUILDING = dict(
    feats='**Plan Power Attack, Weapon Focus, Improved Critical, Vital Strike or Rapid Shot: each is a mythic feat later.**',
    path_pick='**Champion for any weapon user or maneuver specialist.** Casters: archmage or hierophant. Tanks: guardian. Leaders: marshal. Skill and precision characters: trickster.',
    tier1='**Sudden Attack for melee, Distant Barrage for ranged.**',
    scores='**Your attack score first;** odd scores are wasted until the next +2.',
    budget='**A champion spends 1 use a round on the strike;** if you also want surges and amazing initiative, take [[Extra Mythic Power]] early.',
    weak='**Champions have poor mental defences:** consider [[Pure Destiny]], [[Fearless]], [[Unchanging]] and mythic save feats.',
)

CAPSTONE = ('When you miss a non-mythic foe, roll the attack again and take the second roll. Once a round, a natural 20 on an attack roll restores 1 use of mythic power.')
PATH_BULLETS = ['**The action economy:** a turn can hold a full attack (or a standard and a move), **one** swift action (your champion\'s strike, or a feat such as '
                'Mythic Weapon Focus), **one** immediate action (surge, force of will) and free actions (amazing initiative\'s extra standard action, '
                'Mythic Power Attack\'s penalty negation). At tier 4 a typical big round is strike + amazing initiative + one surge = 3 uses of 11.']

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs 1 use of mythic power and a **swift action**, is **in addition** to your other '
              'attacks that round, adds your tier to the attack roll, and its damage **bypasses all damage reduction**.')
CALL = '''
5 | Sudden Attack | One extra melee attack at your highest bonus; roll twice and take the better result. The most accurate extra attack in the game, every round you have power. Default for melee. | ref=no
5 | Distant Barrage | One extra ranged attack at your highest bonus that ignores cover and concealment (except total cover). Rated for archers, gunslingers and throwers; it makes the ranged champion as good as the melee one. | ref=no
4 | Fleet Charge | Move up to your speed, attacking (melee or ranged) once at your highest bonus at any point in the move. The move is a swift action, separate from your other actions, so many tables let you full attack after it: agree that with your GM. Best for skirmishers and mounted builds. | ref=no
'''
CALL_BOTTOM = ('Melee: [[Sudden Attack]]. Ranged: [[Distant Barrage]]. Take [[Fleet Charge]] if your build lives on mobility and you have no other way '
               'to move and full attack before [[Fleet Warrior]] comes online at tier 3.')

ABIL_INTRO = ('Grouped by what they do. An ability that needs a class feature or a fighting style (smite, rage, ki, kinetic blasts, grappling, throwing) is rated for the characters who have it. v1.0 inferred the tier groups; they are now verified, and several changed.')
ABILITIES = [
    ('Weapon attacks', '', '''
5 | Fleet Warrior | When you full attack, move up to your speed before or after the attacks (it provokes as normal). Solves the biggest problem of every melee build. | 
5 | Precision | On a full attack, your extra attacks from high BAB get +5 (never above your BAB): +12/+12/+7 at BAB 12. Take it twice for +12/+12/+12 at BAB 12. Works with bows. Not for two-weapon or flurry extra attacks. | req=more than once
4 | Perfect Strike | Standard action, 1 use: one attack at full BAB that deals double damage, bypasses all DR and hardness, and adds 1 to the critical multiplier. With amazing initiative, two a turn. Damage not multiplied on a crit (such as Vital Strike dice) isn't doubled. | 
4 | Sweeping Strike | When you could full attack, make one attack at your highest bonus against every opponent within reach; roll damage once. No precision damage. Superb with reach and a larger size. | 
4 | Critical Master | Every critical threat against a non-mythic creature is confirmed and deals maximum damage. Take it again to include mythic creatures. Best with a high threat range. | req=twice
3 | Maximized Critical | Your weapon's damage dice are maximized on every critical hit (other dice, such as sneak attack, are rolled). | 
3 | Penetrating Damage | Each attack overcomes one DR type of your choice: chaotic, cold iron, evil, good, lawful, magic or silver. Less needed with Sudden Attack or a smite. | 
3 | Disabling Strike | After a critical hit on an adjacent creature, 1 use to mangle a limb: 1d4 Con damage and a disabled arm (drops what it holds) or leg (half speed). Non-mythic foes get no save. | 
3 | Ever Ready | Add your tier to attack and damage on attacks of opportunity, make them while flat-footed, and one more a round at tiers 3, 6 and 9. Strong for reach lockdown builds. | 
3 | Impossible Speed | +30 ft. base land speed; 1 use adds 10 ft. per tier for an hour. Great with Fleet Warrior and charges. | 
3 | Elemental Fury | Move action, 1 use: for tier rounds, immune to one energy type (acid, cold, electricity or fire) and every attack deals +1d6 of it (3d6 on a critical). | 
4 | Titan's Rage | Standard action (free if you have rage), 1 use: one size larger for tier rounds: +4 size bonus to Str and Con, -2 Dex, +2 natural armor, +5 reach, bigger weapon damage. Doesn't stack with other size changes. | 
4 | Groundshaker | Standard action, 1 use: creatures within 5 ft. per tier save (Reflex, DC 10 + tier + Str) or fall prone and are staggered; non-mythic foes are staggered even if they save. You choose up to tier creatures it ignores. | 
3 | Destroyer | Your attacks ignore an object's hardness, even a wall of force. A clean answer to walls and barriers. | 
3 | Incredible Parry | You gain the duelist's parry, and 1 use adds your tier to the parry roll; with the duelist's own parry, block two attacks a round. | 
3 | To the Death | Below 0 hit points you are staggered, not unconscious, losing 1 hit point a turn you take a standard action. With hard to kill you fight to negative double your Con. | 
2 | Blowback | Standard action, 1 use: one attack at full BAB that knocks the foe 10 ft. per tier away, with damage if it hits something. | 
2 | Punishing Blow | A foe you hit loses regeneration and fast healing for 1 round; on a critical, also its DR. Good against trolls and demons. | 
2 | Devastating Smash | Hardness or DR of constructs and objects is 10 lower and you add tier to damage against them; 1 use treats it as 0 and adds double tier. | 
3 | Clean Blade | After a critical hit, a free ranged touch attack against another foe within 30 ft.: sickened for tier rounds, blinded on a critical. | 
1 | Backlash | An adjacent foe that confirms a critical against you provokes an attack of opportunity. | 
1 | Always a Chance | A natural 1 on an attack roll is not an automatic miss. | 
2 | Lesson Learned | After you fail a save against a supernatural or spell-like ability, +5 on later saves against that ability for tier minutes. | 
3 | Mythic Weapon Training | Proficiency with one fighter weapon group, and feats such as Weapon Focus apply to the whole group; +tier CMD against disarm and sunder with it. | req=more than once
2 | Armor Master | Light armor and shields: no armor check penalty, no arcane spell failure, no maximum Dex. Take it again for medium armor, a third time for heavy. | req=up to three times
3 | Burst Through | When charging, move through allies freely and overrun enemies in your path without provoking, to reach the target. | 
2 | Titan's Bane | Move through and share the space of creatures two or more sizes larger without provoking; you gain cover from them and they are flat-footed to you. | 
2 | Always Armed | No penalties with improvised weapons, and they crit at x3 but break. Only for an improvised-weapon build. | 
2 | Juggernaut | When charging, a free Strength check to break through a door or wall; 1 use adds +10. | 
3 | Myth Slayer | Surge against a higher-tier creature adds the tier difference (and extra damage on attacks); two free surges a day against mythic creatures. Only if your power comes from a cyclops myth-speaker. | ask={realms}
'''),
    ('Ranged and thrown', '', '''
3 | Unstoppable Shot | Standard action: one ranged attack against every creature in a line out to your weapon's maximum range; 1 use lets the line bend twice. | 
4 | Fistful of Daggers | When you could full attack with thrown weapons, one attack roll against any number of creatures in a 30-ft. cone, throwing one weapon at each; roll damage once, no precision damage. Rated for throwers: their capstone. | 
3 | Sniper's Riposte | Your ranged attacks never provoke; 1 use (swift) removes the Stealth penalty for sniping for a round. | 
2 | Limitless Range | Your ranged weapons gain a much longer range increment and no maximum range; you can throw melee weapons (20-ft. increment). | 
2 | Mighty Hurler | Rock throwing and rock catching with any solid object (10 ft. per tier increment). Take up to three times. | req=up to three times
'''),
    ('Class features', '', '''
4 | Mythic Smite | Free action, 1 use: regain a use of smite evil, and that turn your attacks on evil creatures bypass all DR. Needs smite evil. Rated for paladins. | req=needs smite evil
4 | Mythic Rage | Free action, 1 use: regain a quarter of your rage rounds (minimum 4), and that turn your raging attacks bypass all DR. Needs rage. Rated for barbarians. | req=needs rage
4 | Mythic Ki | Free action, 1 use: regain 2 ki, and that turn your unarmed strikes and monk weapons bypass all DR. Needs a ki pool. Rated for monks. | req=needs ki pool
3 | Endless Hatred | Free action, 1 use: +2 to all favored enemy bonuses for a minute, and that turn your attacks on a favored enemy bypass all DR. Needs favored enemy; rated for rangers. Weaker than the smite and rage versions because it only works on your favored enemies. | req=needs favored enemy
2 | Flash of Rage | When you or an ally within 30 ft. is critically hit, rage as a free action next turn for tier rounds, with no fatigue. Gives a non-barbarian a rage. | 
5 | Overcharged Blast | Free action, 1 use: one more infusion on a kinetic blast beyond the normal limit, and 2 less burn. Rated for kineticists. | 
4 | Kinetic Font | Swift action, 1 use: for half your tier rounds, each blast or utility talent costs 1 less burn. Rated for kineticists. | 
3 | Unorthodox Infusion | Learn one infusion from outside your elements and apply it to any of your blasts. Rated for kineticists. | 
4 | Shatter Spells | 1 use and a melee touch attack with an unarmed strike or natural weapon: targeted greater dispel magic at caster level double your tier, on a creature or an effect such as a wall of fire. Rated for monks, brawlers and natural attackers. | 
2 | Crusader | Followers as if you had Leadership, adding your tier; followers within 100 ft. can surge once a day. | 
'''),
    ('Maneuvers, grappling and mounts', '', '''
4 | Maneuver Expert | Your combat maneuvers never provoke, and for 1 use you get the Improved and Greater feat benefits for that maneuver. Rated for maneuver builds. | 
3 | Uncanny Grapple | On a successful check to maintain a grapple, also throw (10 ft. per tier), crush (1d6 nonlethal per tier) or swing the foe as a weapon. Opens Master Grappler. Rated for grapplers. | 
3 | Master Grappler | Upgrades Uncanny Grapple: thrown foes damage what they hit and can be thrown into other creatures as a bull rush. Needs Uncanny Grapple. | req=needs Uncanny Grapple
3 | Meat Shield | While grappling, an immediate-action grapple check redirects an attack against you to your grappled foe. Rated for grapplers. | 
2 | Tear Apart | Standard-action sunder that cuts the foe's armor, natural armor or shield bonus by half your tier. | 
2 | Sunder Storm | Full-round action, 1 use: sunder one item on every foe in reach, ignoring hardness; a destroyed item wounds its owner. | 
2 | Wall Smasher | After a bull rush, reposition or ki throw, slam the foe into a wall for unarmed strike damage to both. | 
3 | Mounted Maniac | Charging while mounted, demoralize every enemy within 30 ft. of the target (+tier on the check); 1 use makes them frightened. Rated for mounted builds. | 
2 | Aerial Assault | Charge at flying foes or over obstacles with a jump (+10 ft. per tier), adding falling damage to the hit; or grapple the foe and bring it down. | 
'''),
    ('Movement and utility', '', '''
2 | Climbing Master | Climb speed equal to your land speed and +8 on Climb; climb smooth surfaces. | 
2 | Swimming Master | Swim speed equal to your land speed, +8 on Swim and long breath-holding. | 
2 | Seven-League Leap | Add tier to jumps, which aren't limited by speed; 1 use after a minute's sprint for a huge travel leap. | 
1 | Imprinting Hand | Touch a foe to track it within a mile and learn its weaknesses. | 
1 | Mule's Strength | Count Strength as 5 higher for carrying capacity; take it more than once. | 
'''),
]
ABIL_BOTTOM = ('Core picks for almost every champion: [[Fleet Warrior]] and [[Precision]] at tier 3, then one of [[Perfect Strike]], [[Sweeping Strike]] or '
               '[[Critical Master]] at tier 6. Fill tiers 1 and 2 with your class-feature ability ([[Mythic Smite]], [[Mythic Rage]], [[Mythic Ki]]), '
               '[[Impossible Speed]], [[Ever Ready]] or universal abilities such as [[Extra Mythic Power]].')

UNIVERSAL = {'Extra Mythic Power': 4, 'Pure Destiny': 4, 'Legendary Item': 4, 'Enhanced Ability': 3, 'Extra Mythic Feat': 3, 'Unchanging': 3, 'Fearless': 3,
             'Mythic Presence': 3, 'Mythic Sight': 3, 'Mythic Spellcasting': 3, 'Sleepless': 3, 'Pure Body': 2, 'Pure Senses': 2, 'Pierce the Darkness': 2,
             'Farwalker': 2, 'Display of Strength': 2, 'Display of Constitution': 2, 'Display of Dexterity': 2, 'Display of Intelligence': 1,
             'Display of Wisdom': 1, 'Display of Charisma': 2, 'Mythic Sustenance': 2, 'Tongues': 2, 'Commune with Power': 2, 'Ultimate Versatility': 2,
             'Beyond Morality': 2, 'Divine Source': 2, 'Longevity': 1, 'Mythic Craft': 1, 'Interplanar Prestige': 2, 'Binding Ritual': 1,
             'Returning Flasks': 2, 'Splash Back': 2, 'Mythic Burn': 4, 'Borrow Mythic Power': 2, 'Mythic Contact': 1, 'Occult Mastery': 1,
             'Phantom Possession': 1, 'Seal of the Star Tower': 3, 'Voice of the Spire': 3, 'Spellscarred': 3, 'Defy Death': 2,
             'Hidden Name 434 Physiology': 2, 'Touched by the Depths': 2, 'Dampen Magic': 1, 'Telepathic Mindlink': 1, 'Waters of Contemplation': 1,
             'Mortal Herald': 2, 'As Foretold': 3, 'Seat of Power': 1}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ A champion spends power every round: the best universal pick.',
    'Pure Destiny': '+ No more dominated fighters.',
    'Legendary Item': '+ Your weapon: legendary surge on attacks and maneuvers.',
    'Mythic Spellcasting': '+ Rated for casting champions (paladin, ranger, magus, warpriest).',
    'Mythic Burn': '+ Rated for kineticists.',
}
UNIVERSAL_BOTTOM = ('Take [[Extra Mythic Power]] once or twice, cover your Will save with [[Pure Destiny]], and consider [[Legendary Item]] for your main weapon. '
                    'Everything else is campaign-dependent.')

FEATS_SUB = 'The mythic feats a weapon user wants, by role'
FEATS = [

    'Mythic Power Attack',
    'Mythic Weapon Focus',
    'Mythic Weapon Specialization',
    'Mythic Improved Critical',
    'Mythic Critical Focus',
    'Mythic Critical Mastery',
    'Mythic Bleeding Critical',
    'Mythic Vital Strike',
    'Mythic Combat Reflexes',
    'Mythic Cleave',
    'Mythic Furious Focus',
    'Mythic Improved Initiative',
    'Mythic Toughness',
    'Mythic Iron Will',
    'Mythic Great Fortitude',
    'Mythic Lightning Reflexes',
    'Extra Mythic Power',
    'Dual Path',
    'Extra Path Ability',
    'Lucky Surge',
    'Potent Surge',
    'Maximize Surge',
    'Mythic Rapid Shot',
    'Mythic Manyshot',
    'Mythic Deadly Aim',
    'Mythic Point-Blank Shot',
    'Mythic Shot on the Run',
    'Mythic Rapid Reload',
    'Mythic Far Shot',
    'Mythic Elven Accuracy',
    'Mythic Weapon Finesse',
    'Mythic Dodge',
    'Mythic Mobility',
    'Mythic Spring Attack',
    'Mythic Lunge',
    'Mythic Two-Weapon Fighting',
    'Mythic Two-Weapon Rend',
    'Mythic Two-Weapon Defense',
    'Mythic Shield Focus',
    'Mythic Shield Slam',
    'Mythic Saving Shield',
    'Mythic Improved Grapple',
    'Mythic Improved Trip',
    'Mythic Improved Bull Rush',
    'Mythic Improved Unarmed Strike',
    'Titan Strike',
    'Mythic Stunning Fist',
    "Mythic Gorgon's Fist",
    'Mythic Spirited Charge',
    'Mythic Ride-By Attack',
    'Mythic Mounted Combat',
    'Valiant Vault',
    'Mythic Trample',
    'Mythic Dazzling Display',
    'Mythic Intimidating Prowess',
    'Mythic Shatter Defenses',
    'Mythic Dreadful Carnage',
    'Mythic Deadly Stroke',
    'Mythic Penetrating Strike',
    'Mythic Arcane Strike',
    'Mythic Spellbreaker',
    'Mythic Strike Back',
    'Mythic Disruptive',
    'Mythic Guided Hand',
    'Mythic Distance Thrower',
    'Mythic Quick Draw',
    'Mythic Throw Anything',
    'Mythic Catch Off-Guard',
    'Mythic Blind-Fight',
    'Mythic Combat Expertise',
    'Mythic Defensive Combat Training',
    'Mythic Endurance',
    'Mythic Fleet',
    'Mythic Charge Through',
]
FEATS_BOTTOM = ('Melee: [[Mythic Power Attack]] first, then [[Mythic Weapon Focus]] or [[Mythic Improved Critical]]. Ranged: [[Mythic Rapid Shot]], [[Mythic Manyshot]], '
                '[[Mythic Deadly Aim]]. Everyone: consider [[mythic:Extra Mythic Power]], [[Mythic Improved Initiative]] and [[Mythic Iron Will]].')

CLASSES_INTRO = ('The champion path stacks on any class. It pays most on a class that full attacks well, has feats to upgrade, or has a class feature '
                 'with its own mythic ability. Casters usually do better as archmages or hierophants.')
CLASSES = """

5 | Fighter | Bonus feats feed every mythic feat; weapon training and armor training make the most of Precision and Fleet Warrior. The plainest, strongest champion. | 
5 | Paladin | [[Mythic Smite]] refills smite and bypasses all DR, divine grace covers saves, and lay on hands heals. The best all-round champion. | 
5 | Barbarian | [[Mythic Rage]] refills rage and bypasses DR, and [[Titan's Rage]] is a free action while raging. | 
5 | Barbarian (Unchained) | As the barbarian, with simpler rage math. | 
4 | Ranger | Archery or two-weapon styles, [[Endless Hatred]] with favored enemy, and spells for Mythic Spellcasting. | 
4 | Slayer | Full BAB, studied target and sneak attack; no class-feature ability, but strong with Precision. | 
4 | Monk (Unchained) | [[Mythic Ki]], [[Shatter Spells]] and the unarmed feats; full BAB flurry. | 
4 | Brawler | Maneuvers, unarmed strikes and martial flexibility; the natural grappler champion. | 
4 | Cavalier | Mounted charges with [[Fleet Charge]], [[Mounted Maniac]] and the mounted mythic feats. | 
4 | Kineticist | [[Overcharged Blast]], [[Kinetic Font]] and [[Mythic Burn]] remove burn as the limit on infusions. | 
3 | Monk | [[Mythic Ki]] and the unarmed feats; 3/4 BAB outside flurry. | 
3 | Bloodrager | Rage for [[Titan's Rage]], but [[Mythic Rage]] needs the rage class feature: ask whether bloodrage counts. | 
3 | Warpriest | Sacred weapon and fervor; casting may suit the hierophant better. | 
3 | Swashbuckler | [[Mythic Weapon Finesse]] and [[Incredible Parry]] fit the Dex duelist. | 
3 | Gunslinger | [[Distant Barrage]] ignores cover and DR every round. | 
3 | Samurai | A cavalier variant: mounted or two-handed. | 
3 | Hunter | An archer with an animal companion; less BAB than a ranger. | 
3 | Shifter | Natural attacks for [[Shatter Spells]] and Precision. | 
3 | Magus | The path text names magi; Sudden Attack adds an attack to spell combat. Many magi prefer archmage. | 
2 | Inquisitor | Judgments and bane work, but a hierophant or trickster often suits better. | 
2 | Antipaladin | No smite evil, so no Mythic Smite; still a full-BAB champion. | 
2 | Rogue (Unchained) | The trickster path suits a rogue better. | 
2 | Vigilante | A martial vigilante works; nothing in the path supports its social side. | 
"""

TRAPS = [
    ['Precision lets later attacks exceed your BAB', 'No: the +5 can\'t raise an attack above your base attack bonus, and it doesn\'t touch two-weapon or flurry extra attacks.'],
    ['Sweeping Strike adds sneak attack to every target', 'No precision damage, damage rolled once, and only one target can be confirmed as a critical.'],
    ['Critical Master works on every foe', 'Only on non-mythic foes, until you take it a second time.'],
    ['Legendary champion rerolls every miss', 'Only misses against non-mythic foes, and you must keep the second roll.'],
    ['Titan\'s Rage stacks with enlarge person', 'It doesn\'t stack with any other size change.'],
    ['Distant Barrage and Sudden Attack replace an attack', 'They are extra attacks, in addition to your other attacks that round, each for a swift action and 1 use.'],
    ['Fleet Warrior and Precision are 1st-tier abilities', 'Both are 3rd-tier. Champion v1.0 placed several abilities by guesswork; v1.1 uses the verified groups.'],
]
FAQS = [('Are there mythic monsters? (champion)', 'Yes, and many champion abilities treat them differently: Critical Master needs a second pick for mythic foes, and legendary champion\'s reroll ignores them.', ['Critical Master'])]
GAMBIT = [['Firearms for a champion', 'A gunslinger or any character can be a [[Distant Barrage]] champion with a gun without a proficiency feat.']]
EITR_EXTRA = [['Weapon Proficiency (group)', 'Martial Weapon Proficiency becomes a whole-group feat.', 'Overlaps [[Mythic Weapon Training]]\'s free group proficiency.', 'Ch. 1']]
