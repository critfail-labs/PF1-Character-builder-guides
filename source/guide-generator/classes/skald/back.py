"""Skald tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

Every FAQ summary comes from the FAQ text attached to the entry in the reference files (text/classes.json for the skald record, which
carries three FAQs; text/class-options.json; text/feats.json; text/spells.json; text/equipment.json). Trap rows quote the rules text they name.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Perform (wind)', 'Perform (wind) is a skald class skill, and a skald can choose it for versatile performance, standing in for Diplomacy '
     'and Handle Animal.', ['Versatile performance']),
    ('Rages don\'t stack', 'When a new rage affects you (a skald\'s raging song, a barbarian\'s rage, a bloodrage, the rage spell), you choose '
     'whether to keep the current one or take the new one, as with polymorph effects. A rage you can\'t end yourself can\'t be swapped. The '
     'skald\'s master skald ability is the one exception: it lets the raging song stack with other rages.', ['Inspired rage', 'Master skald', 'Rage']),
    ('Rage powers from "another source"', 'Your allies gain only the rage powers you got at 3rd level and every 3 levels after. Rage powers from '
     'barbarian levels, [[Extra Rage Power]] or a magic item work for you alone during an inspired rage.', ['Rage powers', 'Extra Rage Power']),
    ('Who the spirits attack', 'With lesser spirit totem, the creature who has the spirits chooses their target each round. The spirits ignore '
     'effects that help or hurt their attacks (bardic performance, bless, bane), always strike from that creature\'s direction, and don\'t flank.',
     ['Spirit Totem, Lesser']),
    ('Mithral armor', 'Mithral armor counts as one category lighter when a class feature limits your armor. Official\'s example is a bard '
     'casting in a mithral breastplate; by the same rule a skald casts without spell failure in mithral heavy armor.', ['Mithral']),
    ('Quicken Spell on a spontaneous metamagic spell', 'A spell whose casting time grew to a full round because you added metamagic as you cast '
     'can still be quickened.', ['Quicken Spell']),
    ('Haste and extra attacks', 'Haste adds an attack to full attacks, unarmed strikes included, but not to single attacks such as a held '
     'touch spell.', ['Haste']),
    ('Power Attack with a two-hander in one hand', 'A two-handed weapon used in one hand (a lance while mounted) still gets the two-handed bonus; '
     'a weapon an ability lets you treat as one-handed uses the one-handed bonus.', ['Power Attack']),
]

TRAPS = [
    ['Inspired rage helps everyone', 'Allies other than you can\'t use Cha-, Dex- or Int-based skills (except Acrobatics, Fly, Intimidate and '
     'Ride) or anything that needs patience or concentration, spellcasting included. Casters refuse it, turn by turn.'],
    ['You can\'t cast while singing', 'You can. The limits apply to "allies other than the skald".'],
    ['Superstition is free', 'A raging ally with superstition can\'t be a willing target of any spell and must save against yours. Buff before '
     'the song, or skip it on a caster-heavy party.'],
    ['Allies use their own rage powers in your song', 'Not unless they rage themselves: inspired rage doesn\'t switch on another class\'s rage '
     'powers, bloodline or blood casting, until master skald.'],
    ['Any rage power works', 'Not ones that need a standard action or rounds of rage to activate (terrifying howl, renewed vigor). Check '
     '[[ch:rage-powers]].'],
    ['Extra Rage Power is shared', 'Powers from a feat, an item or barbarian levels are yours alone (official FAQ).'],
    ['A masterpiece runs beside the song', 'One performance at a time: a masterpiece replaces inspired rage while it runs, unless you cast '
     '[[Virtuoso Performance]].'],
    ['Lingering Performance carries into a new song', 'Starting a new performance ends the old one\'s lingering effects at once.'],
    ['Spell kenning is a free extra spell', 'It uses one of your skald slots of the same level and takes at least a full round.'],
    ['Song of the fallen raises the dead', 'Only while you keep paying rounds; the ally dies when the song ends.'],
    ['Dirge of doom frightens shaken foes', 'The class text says it never makes a creature frightened or panicked.'],
    ['Heavy armor is fine', 'Somatic skald spells risk arcane spell failure in heavy armor (mithral counts as medium).'],
]

GAMBIT = [
    ['Unchained is used (R0004, adopted)', 'The skald has no Unchained version. Whether a skald may take Unchained rage powers is not in the '
     'skald text, which points to the Core list. ASK YOUR GM.'],
    ['The best skald favored class bonus (R0002)', 'With any race\'s bonus allowed, the human or merfolk extra spell known is the strongest; '
     'the half-elf, half-orc or grippli +1 raging song round is the steady pick (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Firearms are simple weapons (R0002)', 'A skald is proficient with them anyway (simple and martial weapons): a pistol or musket is a ranged '
     'backup for flying foes. Inspired rage adds nothing to firearm damage.'],
    ['Spontaneous progression option (R0005, adopted)', 'A skald is already a spontaneous caster on its own six-level table. Whether the option '
     'changes anything for it is unclear. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." With two to six spells known of each '
     'level, this is a big gain: take [[Good Hope]] and [[Displacement]] both. Agree whether it means per class level or per spell level.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. From 13th your song starts with a swift '
     'action too, so the two compete.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the full text in '
     'the Gambit rules, and ask which other world spells the bard list gets.'],
    weapon_talents('A skald has 3/4 BAB, so weapon talents grow more slowly than a fighter\'s. The Heavy blades or Axes talents suit a two-hander.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no skald errata: its Appendix III covers only Core '
              'Rulebook classes. Raging song, rage powers, spells and the performance feats (Extra Performance is listed as kept; Lingering '
              'Performance, Skald\'s Vigor and Discordant Voice are not listed) are unchanged. It matters for the front-line paths: Power '
              'Attack and Deadly Aim are removed, and the archer takes Precise Shot first.')

EITR_ROWS = [
    ['Skald class errata', 'None. Appendix III covers the Core Rulebook classes only.', 'Class features, rage powers, archetypes and spells are '
     'unchanged.', 'App. III'],
    ['Power Attack', 'Removed; Risky Strike (–1 attack and maneuvers for +2 damage, +50% two-handed, rising with BAB) is free at BAB +1.', 'Every '
     'front-line path gains its 3rd-level feat back. Reckless Rage and Furious Focus still name Power Attack. ASK YOUR GM.', 'App. I, App. II'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot. Deadly Aim is removed.', 'The archer takes Precise '
     'Shot first and gains a feat at 5th.', 'Ch. 1 feat table'],
    ['Weapon Focus, Improved Critical', 'Weapon Focus needs BAB +1; both cover a whole weapon group.', 'One feat covers every heavy blade or axe.',
     'Ch. 1 feat table'],
    ['Cleave', 'Needs Str 13 and BAB +1, not Power Attack.', 'Cleave stays open without Power Attack.', 'Ch. 1 feat table'],
    ['Maneuver feats', 'Improved Bull Rush, Overrun and Sunder become Powerful Maneuvers; Improved Trip, Disarm and Feint become Deft Maneuvers.',
     'Knockback and knockdown work as before; a maneuver skald saves feats.', 'Table 2-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defense for a light-armored skald.', 'Table 2-2'],
]
