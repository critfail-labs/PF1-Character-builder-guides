"""Mythic Player's Guide: choosing a path. The six paths, all 18 tier-1 choices, capstones, which path suits each class, Dual Path."""
from classes.common import mythic_rules as R

# Base classes and the paths that suit them. Judgments are this guide's; the "Classes" line of each path (classes/mythic-paths.md)
# is followed where it names the class.
CLASS_PATHS = [
    ('Alchemist', 'Trickster', 'Archmage', 'The trickster text names alchemists; Deadly Throw works with bombs. Extracts are not arcane spells, so most archmage abilities don\'t apply.'),
    ('Antipaladin', 'Champion', 'Guardian', 'Full BAB fighter with touch of corruption; no smite evil, so no Mythic Smite.'),
    ('Arcanist', 'Archmage', '—', 'Prepared-and-spontaneous arcane casting: Arcane Surge and Wild Arcana both shine.'),
    ('Barbarian', 'Champion', 'Guardian', 'Named by both paths. Mythic Rage and Titan\'s Rage (champion), or a rage tank (guardian).'),
    ('Bard', 'Marshal', 'Archmage', 'Named by marshal, archmage and trickster. Marshal multiplies inspire courage; archmage for a spell-focused bard.'),
    ('Bloodrager', 'Champion', 'Archmage', 'A rager first; Mage Strike or Arcane Surge for a casting bloodrager.'),
    ('Brawler', 'Champion', 'Guardian', 'Maneuvers and unarmed strikes: the champion grapple abilities.'),
    ('Cavalier', 'Champion', 'Marshal', 'Named by champion, guardian and marshal. Mounted charger (champion) or banner leader (marshal).'),
    ('Cleric', 'Hierophant', 'Marshal', 'Named by hierophant and marshal. Channeling and divine casting.'),
    ('Druid', 'Hierophant', 'Guardian', 'Named by hierophant; guardian for the companion and wild shape powers.'),
    ('Fighter', 'Champion', 'Guardian', 'Named by both. Champion for damage, guardian for a tank.'),
    ('Gunslinger', 'Champion', 'Trickster', 'Distant Barrage (champion) or Surprise Strike against flat-footed targets (trickster, which names gunslingers).'),
    ('Hunter', 'Guardian', 'Champion', 'Companion powers (guardian) or archery (champion).'),
    ('Inquisitor', 'Hierophant', 'Guardian', 'Named by hierophant, guardian and marshal. Judgments and divine casting.'),
    ('Investigator', 'Trickster', 'Archmage', 'Skills and studied strike: the skill monkey\'s path.'),
    ('Kineticist', 'Champion', 'Archmage', 'Champion has Overcharged Blast, Kinetic Font and Unorthodox Infusion; Mythic Burn is universal.'),
    ('Magus', 'Archmage', 'Champion', 'Named by champion; Mage Strike and Arcane Surge are built for spell combat.'),
    ('Medium', 'Any', '—', 'Borrow Mythic Power (universal) uses the channeled spirit\'s path.'),
    ('Mesmerist', 'Trickster', 'Archmage', 'Psychic casting counts as arcane or divine for mythic abilities (your choice, permanent).'),
    ('Monk', 'Champion', 'Guardian', 'Named by champion, guardian and trickster. Mythic Ki and Shatter Spells.'),
    ('Ninja', 'Trickster', 'Champion', 'Sneak attack and tricks: Surprise Strike.'),
    ('Occultist', 'Archmage', 'Hierophant', 'Expanded Implement Knowledge (archmage); psychic spells count as arcane or divine.'),
    ('Oracle', 'Hierophant', 'Marshal', 'Named by hierophant. Spontaneous divine casting and mysteries.'),
    ('Paladin', 'Champion', 'Guardian', 'Named by champion, guardian, hierophant and marshal. Mythic Smite, or a guardian with mercies.'),
    ('Psychic', 'Archmage', 'Hierophant', 'Psychic spells count as arcane or divine (choose once); Mythic Amplification is archmage.'),
    ('Ranger', 'Champion', 'Trickster', 'Named by champion and trickster. Archery or two-weapon styles.'),
    ('Rogue', 'Trickster', 'Champion', 'Named by trickster and champion. Surprise Strike makes every target flat-footed.'),
    ('Samurai', 'Champion', 'Marshal', 'A cavalier variant.'),
    ('Shaman', 'Hierophant', '—', 'Divine casting and hexes; hierophant\'s spell abilities fit.'),
    ('Shifter', 'Champion', 'Guardian', 'Natural attacks; guardian\'s Partial Transformation and Pack Wild Shape.'),
    ('Skald', 'Marshal', 'Champion', 'Raging song for the whole party.'),
    ('Slayer', 'Champion', 'Trickster', 'Full BAB and sneak attack.'),
    ('Sorcerer', 'Archmage', '—', 'Named by archmage; bloodline abilities (Mythic Bloodline, Bloodline Intensity).'),
    ('Spiritualist', 'Hierophant', 'Guardian', 'Phantom Possession is universal; psychic casting counts as arcane or divine.'),
    ('Summoner', 'Archmage', 'Guardian', 'Named by archmage and guardian. Speedy Summons (archmage) or eidolon powers (guardian).'),
    ('Swashbuckler', 'Champion', 'Trickster', 'Dex duelist: Incredible Parry and the finesse feats.'),
    ('Vigilante', 'Trickster', 'Champion', 'Social identity and stealth (trickster), or a martial vigilante.'),
    ('Warpriest', 'Champion', 'Hierophant', 'Fervor and sacred weapon; hierophant for a casting warpriest.'),
    ('Witch', 'Archmage', '—', 'Named by archmage. Mythic Hexes.'),
    ('Wizard', 'Archmage', '—', 'Named by archmage; school abilities (Mythic School, Flexible School).'),
]


def choosing(g, ask):
    c = g.chapter('Choosing a Path', 'The six paths, all 18 tier-1 choices, and which path suits your class', key='paths')
    c.p('Your path is chosen at ascension and never changes. It decides your bonus hit points, your tier-1 ability, the list most of your path '
        'abilities come from, and your tier-10 capstone. Any class can take any path; pick the one whose list does what your character already does every round.', 'body')
    R.six_paths_table(c)
    c.h('Tier-1 choices: one per path, permanent')
    c.p('At tier 1 every path offers three options; you pick one and keep it forever. Each costs 1 use of mythic power. Ratings are for the characters '
        'the path is built for; each path tome rates its three for every build.', 'small')
    c.rated('call', '''
5 | Arcane Surge | **Archmage.** Swift action: cast a spell you prepared today (even one already cast) or know, without using a slot. Non-mythic foes roll saves twice and take the worse; roll caster level checks against spell resistance twice. No metamagic. A second spell every round. | ref=no; path=Archmage
4 | Wild Arcana | **Archmage.** Standard action: cast any spell on your arcane class lists of a level you can cast (casting time a standard action or less), unprepared and unknown, at +2 caster level, with metamagic you know. Unmatched versatility. | ref=no; path=Archmage
3 | Mage Strike | **Archmage.** Swift action: an extra melee attack. Burn a spell or slot for double its level to hit and 2d6 energy damage per level; the weapon damage bypasses all DR. For magi and gishes. | ref=no; path=Archmage
5 | Sudden Attack | **Champion.** Swift action: an extra melee attack at your highest bonus + tier, rolled twice (take the better); damage bypasses all DR. | ref=no; path=Champion
5 | Distant Barrage | **Champion.** Swift action: an extra ranged attack at your highest bonus + tier, ignoring cover and concealment (not total cover); damage bypasses all DR. | ref=no; path=Champion
4 | Fleet Charge (champion) | **Champion.** Swift action: move up to your speed and make one melee or ranged attack at your highest bonus + tier at any point; damage bypasses all DR. | ref=no; path=Champion
4 | Absorb Blow | **Guardian.** Immediate action: cut the damage from one source (a breath, a spell, a weapon) by 5 per tier. Each 10 points prevented gives DR 1/epic and resist 5 to every energy for a minute. | ref=no; path=Guardian
4 | Sudden Block | **Guardian.** Immediate action: + tier to your or an adjacent ally\'s AC against one melee attack, and the attacker rolls twice and takes the worse; then you or the ally may attack it back, bypassing all DR. | ref=no; path=Guardian
4 | Beast's Fury (guardian) | **Guardian.** Swift action: your animal companion, cohort, eidolon, familiar or bonded mount moves its speed and makes a natural attack, rolled twice, bypassing all DR. For companion builds. | ref=no; path=Guardian
5 | Recalled Blessing | **Hierophant.** Cast a divine spell you prepared today or know without using a slot (no metamagic). Non-mythic foes roll saves twice and take the worse; healing and caster level checks to cure roll twice and take the better. | ref=no; path=Hierophant
4 | Inspired Spell | **Hierophant.** Standard action: cast any spell on your divine class lists (or domain or mystery list) of a level you can cast, unprepared, at +2 caster level, with metamagic you know. The FAQ makes it match Wild Arcana. | ref=no; path=Hierophant
4 | Beast's Fury (hierophant) | **Hierophant.** As the guardian\'s: your companion moves and attacks, rolled twice, bypassing DR. For druids and hunters. | ref=no; path=Hierophant
5 | Rally | **Marshal.** Swift action: you and every ally within 30 ft. may reroll any one d20 before your next turn (the reroll stands). | ref=no; path=Marshal
4 | Decisive Strike | **Marshal.** Swift action: one ally within 30 ft. makes an immediate melee or ranged attack at + tier, bypassing all DR, outside its own actions. | ref=no; path=Marshal
4 | Advance | **Marshal.** Swift action: you and every ally within 30 ft. take a free move action or 5-ft. step, outside their own actions. Lets the party close and still full attack. | ref=no; path=Marshal
5 | Surprise Strike | **Trickster.** Swift action: an extra melee or ranged attack on a target within 30 ft. at + tier; the target is flat-footed whatever its abilities (so sneak attack applies), and damage bypasses DR. | ref=no; path=Trickster
4 | Fleet Charge (trickster) | **Trickster.** As the champion\'s: move your speed and attack once at + tier, bypassing DR. | ref=no; path=Trickster
3 | Deadly Throw | **Trickster.** Swift action: draw and throw a weapon or alchemical item without provoking, rolled twice at + tier. A miss lands next to the target. Best for alchemists with bombs. | ref=no; path=Trickster
''', extra='path')
    c.h('Tier-10 capstones')
    c.table(['Path', 'Capstone', 'What it does'], [
        ['Archmage', '**True archmage**', 'Non-mythic targets of your arcane spells roll saves twice and take the worse; spell resistance 15 + arcane caster level against '
                                          'arcane spells; regain 1 use when it stops a mythic foe\'s spell (once a round).'],
        ['Champion', '**Legendary champion**', 'Reroll every miss against a non-mythic foe (the second roll stands); regain 1 use on a natural 20 attack (once a round).'],
        ['Guardian', '**True defender**', 'Damage from non-mythic attackers\' melee and ranged attacks is halved, after DR; regain 1 use when a foe crits you (once a round).'],
        ['Hierophant', '**Divine vessel**', 'Non-mythic targets of your spells roll saves twice and take the worse; healing on you is maximized; DR 10/epic; regain 1 use '
                                           'when you take more than 20 damage (once a round).'],
        ['Marshal', '**Visionary commander**', 'You and allies within 30 ft. roll initiative twice and take either; full actions in a surprise round; regain 1 use when one of you '
                                               'crits a mythic foe (once a round).'],
        ['Trickster', '**Supreme trickster**', 'Every non-mythic foe you attack is flat-footed; regain 1 use on a natural 20 opposed skill check against a mythic foe (once a round).'],
    ], [0.14, 0.22, 0.64], small=False)
    c.h('Which path for your class')
    c.p('First choice and runner-up for every base class. Where a path\'s own text names the class, the note says so. Psychic casters choose once whether their spells count as arcane or divine for mythic abilities (Heroes of MathFinder World pg. 28, Mythic Occult Classes).', 'small')
    c.table(['Class', 'First choice', 'Also good', 'Why'], [[f'**{a}**', b, c_, d] for a, b, c_, d in CLASS_PATHS], [0.14, 0.13, 0.13, 0.6])
    c.h('More than one path')
    c.bullets([
        f'**[[Dual Path]]** (mythic feat, tier 1): gain a second path\'s tier-1 ability, and pick every later path ability from either list or the universal list. '
        f'Strong pairs: champion and guardian (a tank who hits back), archmage and hierophant (a mixed caster), marshal and any combat path (Ask Your GM #{ask["dual"]}).',
        '**[[trickster:Path Dabbling|Path Dabbling]]** (trickster, tier 1): one path ability from any other path, meeting its tier and other requirements.',
        '**[[Extra Path Ability]]** (mythic feat, tier 3): one more path ability from your path or the universal list.',
        '**Universal path abilities** ([[ch:abilities]]) are open to every path in place of a path ability.',
    ])
    c.bottom('Weapon users: champion. Tanks: guardian. Arcane casters: archmage. Divine casters: hierophant. Supporters and leaders: marshal. Skill and '
             'sneak characters: trickster. Take Dual Path only when the second path\'s tier-1 ability and list add something your own path lacks.')
