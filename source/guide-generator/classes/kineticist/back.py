"""Kineticist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# FAQ summaries come from the FAQ text attached to the entry in the reference files (text/classes.json for the kineticist,
# text/class-options.json for talents, text/feats.json for feats).
FAQS = [
    ('Gather power reduces more than infusions', 'Gather power can reduce the burn of infusions, metakinesis and the 1 extra burn of omnikinesis '
     'for an unknown blast: all of them add to the blast\'s cost. It never reduces utility talents (or omnikinesis\'s swap of a utility talent); '
     'use the internal buffer for those.', ['Gather power', 'Metakinesis', 'Internal buffer']),
    ('Favored class bonuses apply only with elemental overflow', 'The dwarf and half-orc kineticist bonuses, like the elf\'s, apply only to blasts '
     'that apply elemental overflow (so not to kinetic blade or kinetic whip).', ['Elemental overflow']),
    ('Telekinetic invisibility is self only', 'Telekinetic invisibility works only on you, though it says it works like invisibility.',
     ['Telekinetic Invisibility']),
    ('Torrent works with lightning blasts', 'Torrent was meant to list electric blast among its associated blasts; the errata adds it.',
     ['Torrent']),
    ('Point-Blank Shot and splash', 'Point-Blank Shot\'s extra damage applies only to the target of a direct hit, never to splash damage.',
     ['Point-Blank Shot']),
]

TRAPS = [
    ['Burn is free', 'Each point is nonlethal damage equal to your character level that no magic heals before you rest. At 10th, 5 burn is 50 '
     'nonlethal damage: one big hit and you are unconscious. Keep your burn total low unless you have the hit points.'],
    ['Gathering power is always safe', 'If you take damage while gathering, a failed concentration check turns the gathered points into burn. '
     'Gather for a full round only when nobody can reach you.'],
    ['A kinetic blast is a weapon you full-attack with', 'A blast is a standard action. No iterative attacks, no Rapid Shot, no Vital Strike, until '
     'metakinesis (twice) at 17th. Kinetic blade is the way to put blast damage on a full attack.'],
    ['Kinetic blade adds your overflow and Strength', 'It adds neither: blade damage is blast damage without the overflow damage bonus and without '
     'Strength. It still adds Con as a blast does (UNVERIFIED blast rules: see the At a Glance chapter).'],
    ['Expanding into a new element gives you its defense', 'It doesn\'t. Take Expanded Defense (a 4th-level universal talent) to get it.'],
    ['Any composite blast is yours once you expand', 'You need the exact simple blasts it names: magma needs earth blast and fire blast, blizzard '
     'needs air blast and cold blast. Pick air, water, wood and void\'s simple blasts with that in mind.'],
    ['Positive blast is a fine first blast', 'It only damages undead and creatures harmed by positive energy. Take wood blast first.'],
    ['Telekinetic blast always has ammunition', 'It needs an unattended object weighing up to 5 lb. per kineticist level within range. Carry a bag of '
     'rocks.'],
    ['An overwhelming soul can blast with infusions from 1st', 'It can\'t accept burn at all, so every blast must be reduced to 0 burn by gather '
     'power and infusion specialization. Before 5th, a 1-burn infusion needs a move action to gather every time.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. For a '
     'kineticist it changes little: Precise Shot comes before Point-Blank Shot, Weapon Focus becomes a weapon-group feat (agree how kinetic blast '
     'fits), and Weapon Finesse, Power Attack and Deadly Aim become free options. Background skills help a 4 + Int class a lot.'],
    ['Any race\'s favored class bonus (R0002, adopted)', 'HOUSE RULE: with any race\'s kineticist bonus allowed, the human\'s 1/6 Extra Wild Talent '
     '(an extra talent every 6 levels) or the elf and half-elf\'s +1/4 overflow damage are the strongest; the vanara\'s +1/3 maximum burn suits a '
     'burn-heavy build.'],
    ['Extra spell known per level (R0002, adopted)', 'A kineticist has no spells known, so this does nothing. Agree with your GM whether an extra '
     'utility wild talent is a fair equivalent. ASK YOUR GM.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: a kineticist is proficient with simple weapons, so firearms become an option. A '
     'blast is almost always better, but a cheap pistol is a backup when your hands are tied up gathering power.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The kineticist has no Unchained version. The Unchained monk is the dip for a kinetic fist build (see '
     '[[ch:multiclass]]).'],
    ['Spontaneous progression option (R0005, adopted)', 'A kineticist casts no spells, so this does not apply.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of cure light wounds is the '
     'default; a telekineticist might keep a throwing object there. Whether that counts is ASK YOUR GM.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one) matters only if a caster in the '
     'party has it. A kineticist has no spell list for the other world spells. HOUSE RULE: read the full text in the Gambit rules.'],
    weapon_talents('A kineticist has 3/4 BAB and rarely uses a manufactured weapon; a kinetic knight or Energize Weapon user might. Whether kinetic '
                   'blade counts for a talent group is ASK YOUR GM.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no kineticist errata. Its feat changes touch a few '
              'kineticist feats: Precise Shot, Point-Blank Shot, Weapon Focus, Weapon Finesse, Power Attack, Deadly Aim, Dodge and Mobility. '
              'Class features, wild talents, archetypes and gear do not depend on it.')

EITR_ROWS = [
    ['Precise Shot and Point-Blank Shot', 'Precise Shot has no prerequisite; Point-Blank Shot needs Precise Shot.', 'A blaster takes Precise Shot '
     'first. Every blaster path swaps its 1st- and 3rd-level picks.', 'Ch. 1 feat table'],
    ['Weapon Focus', 'Covers one fighter weapon group and needs BAB +1.', 'Kinetic blast is in no fighter weapon group. Agree that Weapon Focus '
     '(kinetic blast) still works as written. ASK YOUR GM.', 'App. I'],
    ['Weapon Finesse', 'Removed: finesse weapons always use Dex.', 'A Dex blade path saves a feat if your GM treats a light kinetic blade as a '
     'finesse weapon. ASK YOUR GM.', 'App. I'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'Whether Risky Strike adds to kinetic blade or blast '
     'damage is the same table call as Power Attack and Deadly Aim were.', 'App. I; App. II'],
    ['Dodge and Mobility', 'Merged into one feat.', 'A blade or ascetic path gets both for one feat.', 'Table 2-2'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option.', 'The kinetic knight already counts as having Combat Expertise for '
     'prerequisites; nothing changes.', 'App. I'],
]
