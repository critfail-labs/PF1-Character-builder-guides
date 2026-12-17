"""Magus tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/rules.json,
# text/archetypes.json, text/feats.json, text/spells.json).
FAQS = [
    ('Spell combat with cantrips', 'Spell combat is not limited to spells of 1st level or higher: cantrips work.', ['Spell combat']),
    ('Cast, move, then spellstrike', 'You can cast a touch spell with spellstrike, take a move, then make the free melee attack with your weapon '
     'to deliver it, all in one round. Touching your own weapon doesn\'t discharge the spell; if you are disarmed you keep the charge in your hand, '
     'and you can pick a weapon up with that hand and still deliver it. Touching anything else discharges it.', ['Spellstrike']),
    ('Unarmed strikes and natural weapons in spell combat', 'The weapon may be an unarmed strike, claw or slam: a light or one-handed melee weapon '
     'associated with that hand. A tail slap is not. You must attack with the weapon in that hand, not a mix such as armor spikes and bites.',
     ['Spell combat', 'Natural Spell Combat']),
    ('Spell combat is a full attack', 'Spell combat counts as a full attack action for haste and similar effects (revised 9/9/13), and you make as '
     'many weapon attacks as a full attack allows: an 8th-level magus (BAB +6/+1) makes two.', ['Spell combat', 'Haste', 'Hasted Assault']),
    ('Spellstrike with multi-touch spells', 'A spell with several touches, such as [[Chill Touch]], can deliver one touch per weapon attack, '
     'in that round and later rounds, as long as uses remain.', ['Spellstrike', 'Chill Touch', 'Frostbite']),
    ('Which spells spell combat allows', 'The spell must be a magus spell you know, prepared in one of your magus slots, unless an ability such as '
     'broad study says otherwise.', ['Spell combat', 'Broad Study']),
    ('Shocking grasp through spellstrike', 'The +3 bonus against a foe with metal armor or a metal weapon applies when you deliver the spell '
     'through your weapon.', ['Shocking Grasp']),
    ('Slashing Grace and spell combat', 'Slashing Grace doesn\'t work with spell combat, two-weapon fighting or flurries; a buckler is fine.',
     ['Slashing Grace']),
    ('Spell Mastery for a magus', 'As written, a magus can\'t take Spell Mastery (it needs 1st-level wizard), but official calls it a reasonable '
     'house rule to allow it for a magus spellbook.', []),
    ('Preparing spells in open slots', 'A magus, like a wizard, can leave slots open and prepare spells in them later in the day.', []),
    ('Mithral armor and class limits', 'Mithral armor counts as one category lighter for class features that limit armor: the FAQ\'s example is a '
     'bard casting in a mithral breastplate without spell failure. The same reading lets a magus cast in mithral medium armor before 7th, but '
     'proficiency follows the armor\'s real category (ask your GM).', ['Mithral']),
    ('Black blade and crafting', 'You can\'t raise a black blade\'s enhancement or add properties with Craft Magic Arms and Armor; use the arcane '
     'pool. A black blade can be sundered and destroyed: its immunity covers only the broken condition.', ['Bladebound']),
    ('Kensai chosen weapon', 'The kensai\'s "chosen weapon" is the single martial or exotic melee weapon picked by its weapon proficiency feature.',
     ['Kensai']),
    ('Myrmidarch weapon and armor training with fighter levels', 'They stack with fighter levels. Myrmidarch armor training 1 (8th) lets you move '
     'at full speed in medium armor, armor training 2 (14th) in heavy armor; fighter 3 plus myrmidarch 8 counts as armor training 2.',
     ['Myrmidarch']),
]

TRAPS = [
    ['Power Attack at 1st', 'A magus has BAB +0 at 1st. Power Attack, Weapon Focus, Deadly Aim and Quick Draw need BAB +1: take them at 3rd.'],
    ['Keen plus Improved Critical', 'They don\'t stack. A crit-fisher gets keen from the arcane pool and spends feats elsewhere.'],
    ['Spellstrike works with every spell', 'Only spells with a range of touch. Personal spells like [[Elemental Touch]] and rays need the close '
     'range arcana or a ranged archetype.'],
    ['Spell combat while moving', 'Spell combat is a full-round action: a 5-foot step only. To move and strike, cast a touch spell, move, then '
     'deliver it (spellstrike FAQ).'],
    ['A shield or a two-handed weapon', 'Spell combat needs one hand free and a light or one-handed melee weapon. A rod or spellbook in that hand '
     'counts as holding something.'],
    ['Dervish Dance at 1st', 'It needs Perform (dance) 2 ranks: 3rd at the earliest, 1 rank a level.'],
    ['Extra Arcana as a bonus feat', 'The 5th, 11th and 17th-level bonus feats must be combat, item creation or metamagic feats. Extra Arcana, '
     'Extra Arcane Pool, Combat Casting and Toughness are not.'],
    ['Intensified Spell before 6th', 'Shocking grasp caps at 5d6 until caster level 6; intensifying it earlier does nothing.'],
    ['Metamagic for an Eldritch Scion', 'Spontaneous metamagic makes a spell take a full round, which doesn\'t fit spell combat. Use Quicken Spell '
     'or the metamagic arcana.'],
    ['Critical Focus at 9th', 'It needs BAB +9: magus 12th (only the kensai gets it at 9th through critical perfection).'],
]

GAMBIT = [
    ['Magi and firearms (R0002)', 'A magus is proficient with martial weapons, but spell combat needs a light or one-handed melee weapon, so '
     'guns are a backup at most. Ranged spellstrike archetypes name ranged weapons: agree with the GM whether a firearm counts.'],
    ['The best magus favored class bonus (R0002)', 'With any race\'s bonus allowed, the elf\'s or halfling\'s 1/6 of an arcana and the human\'s, '
     'half-elf\'s, tiefling\'s or fetchling\'s +1/4 arcane pool point are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The magus has no Unchained version. The Unchained rogue is the dip to take (see [[ch:multiclass]]).'],
    ['Spontaneous progression option (R0005, adopted)', 'A prepared caster may use sorcerer spell progression instead. The magus is a six-level '
     'caster with no sorcerer-style table (the Eldritch Scion already casts spontaneously from the bard table), and spontaneous metamagic would '
     'lengthen casting past spell combat. Agree the details with your GM first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option or play an Eldritch Scion or '
     'Mindblade, whose spells known are scarce: one more touch spell or buff at each level.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A swift action competes with the arcane '
     'pool and Arcane Accuracy; a potion of cure light wounds in the belt is a good default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the full text '
     'in the Gambit rules, and ask the GM whether any other world spell is on the magus list.'],
    ['Caster tools (#caster-tools)', 'Gambit-only implements such as Puppet hands (cast touch spells through 15 to 30 ft. arms) and Rendering '
     'Diagnosis. Whether a caster tool can deliver spellstrike is not stated: ASK YOUR GM. Weapon talents and caster tools can\'t be combined.'],
    weapon_talents('A magus has 3/4 BAB, so weapon talents grow more slowly than for a fighter, and they can\'t be combined with caster tools. '
                   'The Heavy blades or Light blades group suits a scimitar or rapier magus.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no magus errata: its Appendix III covers only Core '
              'Rulebook classes. What changes is the feat tree under the magus\'s weapon: Weapon Finesse, Power Attack, Deadly Aim and Combat '
              'Expertise are removed, which reaches the Dex magus (Dervish Dance), the Strength magus, the archers and the archetypes that grant '
              'removed feats. Class features, arcana, archetypes, spells and gear don\'t depend on it.')

EITR_ROWS = [
    ['Weapon Finesse', 'Removed; finesse weapons use Dex to hit with no feat.', 'Dervish Dance, Slashing Grace and Fencing Grace still name it as a '
     'prerequisite: agree that it is met (Ask Your GM). A Dex magus saves a feat.', 'App. I; App. IV'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'Every Strength and archer path gains a feat, but Risky '
     'Strike\'s damage never applies to touch attacks.', 'App. I; App. II'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option at BAB +1. Deft Maneuvers replaces it in the swap table.', 'The Spire '
     'Defender\'s free Combat Expertise and the staff magus\'s Tripping Staff chain need a GM ruling.', 'App. I; App. III'],
    ['Improved Unarmed Strike', 'Removed; Unarmed Combatant replaces it in the swap table.', 'The Esoteric, Iron-Ring Striker and Hidden Ancient Imperium '
     'Artificer grant Improved Unarmed Strike: read it as Unarmed Combatant (Ask Your GM).', 'App. I; App. III'],
    ['Improved Bull Rush, Disarm, Sunder, Trip', 'Removed; Deft Maneuvers and Powerful Maneuvers cover them.', 'The Iron-Ring Striker\'s 5th-level '
     'bonus feat list needs the swap table.', 'App. I; Table 2-1'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'The archer paths take '
     'Precise Shot first.', 'Table 1-1'],
    ['Weapon Focus, Improved Critical', 'Each covers a whole fighter weapon group; Weapon Focus needs BAB +1.', 'One feat covers all heavy blades '
     'or all bows.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'The Spire Defender and Duelist entry are cheaper.', 'Table 2-2'],
    ['Elemental Spell', 'Changes energy type with no level increase.', 'An energy-swapping magus beats resistances for free.', 'Ch. 1'],
    ['Arcane Strike, Intensified Spell, Combat Casting, metamagic', 'Unchanged.', 'No change for the magus\'s core feats.', 'Table 1-1'],
]
