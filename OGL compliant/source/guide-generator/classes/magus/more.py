"""Magus tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the magus class, and what it costs', key='multiclass')
    c.bottom('Most magi should stay magus to 20th: every level elsewhere delays spells, arcana, the arcane pool\'s enhancement bonus and the '
             'bonus feats. The exceptions are the [[Hidden Order Knight Signifer]] (full spellcasting progression, a lawful Hidden Order Knight), the '
             '[[Eldritch Knight]] (full BAB and combat feats for nine caster levels out of ten) for a gish who wants raw attacks, and the '
             '[[Arcane Archer]] for a bow magus who wants imbued arrows. Spell combat and spellstrike follow magus level only.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | One or two combat feats, heavy armor and tower shield proficiency, and fighter levels stack with fighter training for Weapon Specialization and Greater Weapon Focus. Costs a spell level\'s timing. | ref=no
2 | Rogue (Unchained) 1 to 3 | Sneak attack for a flanking magus, and 8 + Int skills. Lawful characters can take it. Delays your 2nd-level spells by up to three levels. | ref=no
2 | Wizard or Sorcerer 1 | A second arcane caster for [[Broad Study]] (spell combat with that class\'s spells) and a familiar or bloodline. Only for the multiclass gish. | ref=no
2 | Paladin 2 | Divine grace adds Cha to all saves. Lawful good only; a magus has low Charisma. | ref=no
1 | Any other dip | Your spells, arcane pool, arcana and spell combat all follow magus level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
4 | Hidden Order Knight Signifer | d8, 3/4 BAB, good Will. +1 level of spellcasting at every level, so your magus spells keep pace. Arcane armor expertise and signifer armor training for spells in heavier armor, an aura of law, discern lies and a signifer mask. Needs a lawful alignment, medium armor proficiency (magus 7), [[Arcane Armor Training]], Intimidate 2, Knowledge (planes) 5 and Spellcraft 5 ranks, 3rd-level spells and Hidden Order Knight membership. Entry at magus 7, so signifer from 8th. You give up the magus\'s later arcana, bonus feats and capstone. | ask={ask["regional"]}
3 | Eldritch Knight | d10, full BAB, a bonus combat feat at 1st, 5th and 9th, and +1 level of arcane casting at nine of ten levels. Needs martial weapon proficiency and 3rd-level arcane spells: magus 7, so EK from 8th. You lose magus arcana, spell combat improvements and pool growth past magus 7. Better from a fighter-wizard; a magus already has most of what it gives. |
3 | Arcane Archer | d10, full BAB, +1 level of arcane casting at seven of ten levels, enhanced and imbued arrows (an area spell centered where the arrow lands). Needs BAB +6, [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (longbow or shortbow) and 1st-level arcane spells: magus 8 at the earliest. For a bow magus who isn\'t an eldritch archer. |
2 | Duelist | d10, full BAB, canny defense (Int to AC in light armor), precise strike and parry. Needs BAB +6, Acrobatics 2 and Perform 2 ranks, [[Dodge]], [[Mobility]] and [[Weapon Finesse]]. A Dex magus has Perform (dance) for Dervish Dance and treats the scimitar as a one-handed piercing weapon, so precise strike works. No spell progression: you stop at the spells you have. |
1 | Dragon Disciple | Needs spontaneous arcane spells; a magus prepares spells (only the Eldritch Scion and Mindblade cast spontaneously). |
1 | Arcane Trickster | Needs sneak attack +2d6 and a nonlawful alignment; caster level and BAB both fall behind. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. A prestige class that '
        'adds "+1 level of existing arcane spellcasting class" advances your magus spells per day and caster level, nothing else: no arcana, '
        'pool, spell combat improvements or bonus feats. Each prestige class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A scimitar or longsword you can make keen and flaming with the pool, a [[Mithral]] chain shirt (then a mithral breastplate from 7th), '
             'a [[Cloak of Resistance]] and a [[Headband of Vast Intelligence]]. Buy a plain +1 weapon early and let the pool add properties; '
             'a [[Pearl of Power]] gives back a spell the way spell recall does.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A [[Scimitar]] (Dex build) or [[Longsword]] (Str build), a [[Chain Shirt]], a spellbook, potions of cure light wounds, a '
                   'backup weapon. Composite longbow and arrows for the archer.'],
        ['4 to 6', 'A +1 weapon (the pool adds keen at 5th), [[Cloak of Resistance]] +1, a [[Mithral]] chain shirt, a [[Headband of Vast '
                   'Intelligence]] +2, a 1st-level [[Pearl of Power]].'],
        ['7 to 9', 'A mithral breastplate (medium armor from 7th), a [[Belt of Incredible Dexterity]] or [[Belt of Giant Strength]] +2, '
                   '[[Spellguard Bracers]] until improved spell combat, a [[Handy Haversack]].'],
        ['10 to 12', '+2 weapon, [[Ring of Protection]], [[Amulet of Natural Armor]], [[Boots of Speed]] if no one casts haste, a [[Blessed Book]] '
                     'for spare spells.'],
        ['13 and up', '[[Ring of Freedom of Movement]], [[Belt of Physical Might]], headband +4 to +6, [[Winged Boots]], a mithral full plate if '
                      'you are a Strength magus (heavy armor from 13th).'],
    ], [0.15, 0.85], small=False)
    c.h('Weapons for spell combat')
    c.p('Spell combat needs a light or one-handed melee weapon in one hand and nothing in the other. Damage and critical ranges below are from '
        'the weapon entries; keen doubles the threat range.', 'small')
    c.rated('item', '''
5 | Scimitar | 1d6, 18–20/x2, one-handed martial. With keen 15–20, and the only weapon that works with Dervish Dance. The default. |
4 | Longsword | 1d8, 19–20/x2, one-handed martial. The Strength magus\'s blade: keen makes it 17–20. |
4 | Katana | 1d8, 18–20/x2, an exotic weapon. A kensai can pick it as his one martial or exotic weapon: the best kensai crit range. |
3 | Rapier | 1d6, 18–20/x2. Finesse works, but Fencing Grace doesn\'t work with spell combat (FAQ on its twin, Slashing Grace). A black blade can be a rapier. |
3 | Bastard Sword | 1d10, 19–20/x2, one-handed with Exotic Weapon Proficiency (a kensai\'s pick). |
3 | Hidden Dueling School Dueling Sword | 1d8, 19–20/x2, exotic. A kensai or Hidden Dueling School-themed duelist\'s blade. |
2 | Kukri | 1d4, 18–20/x2, light. Finesse works, but no Dervish Dance. |
2 | Battleaxe | 1d8, x3. For a crit-multiplier kensai using perfect strike. |
2 | Falcata | 1d8, 19–20/x3, exotic. A kensai\'s keen falcata threatens 17–20 at x3. |
2 | Sword Cane | 1d6, x2. A black blade option for a hidden blade. |
''', sort=True, title='Weapons')
    c.rated('item', '''
5 | Headband of Vast Intelligence | +2 to +6 Int: spells, DCs, arcane pool, Arcane Accuracy, Spell Shield. Your most important item. |
5 | Mithral | Lighter armor: a mithral breastplate counts as light armor for movement and has a lower check penalty. Your armor from 7th. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Reflex. |
4 | Pearl of Power | Recalls one prepared spell of its level a day. A magus prepares spells, so it works; cheap extra shocking grasps. |
4 | Belt of Incredible Dexterity | +2 to +6 Dex: attack, damage (with Dervish Dance), AC and Reflex. |
4 | Belt of Giant Strength | +2 to +6 Str for a Strength magus. |
4 | Spellguard Bracers | +2 on concentration to cast defensively, and three times a day roll twice. For spell combat before 8th. |
4 | Boots of Speed | Haste for 10 rounds a day: the extra attack works with spell combat. |
4 | Ring of Protection | Deflection AC, which works against touch attacks. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Spell Storing | A spell of up to 3rd level stored in the weapon and released on a hit: a second spellstrike in a round. |
3 | Blessed Book | A 1,000-page spellbook in a small volume, with free spell copying. Lighter than several spellbooks. |
3 | Handy Haversack | Draw any item as a move action. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic: a grappled magus can\'t use spell combat. |
3 | Belt of Physical Might | Two physical scores at once: Dex and Con, or Str and Con. |
3 | Winged Boots | Fly on command. |
2 | Rod of Metamagic, Intensified | Three intensified spells a day. A rod in your free hand stops spell combat, so use it outside spell combat or on buffs. |
2 | Gloves of Arcane Striking | More from Arcane Strike for a magus who uses it. |
2 | Dueling | +4 initiative with a finesse weapon, and feint and disarm bonuses. Pricey. |
2 | Runestone of Power | The spontaneous version of a pearl of power: for the Eldritch Scion and Mindblade, not a prepared magus. |
''')
    c.h('Answers to common problems')
    c.p('Every magus meets the same handful of problems. Most answers are a pool property, a spell you already know, or one item.', 'small')
    c.table(['Problem', 'Answer'], [
        ['Spell resistance', 'Shocking grasp and most strike spells allow SR. Take [[Spell Penetration]], use a [[Magic Missile]] or plain '
                             'weapon damage, or switch to a spell with no SR such as [[Acid Arrow]].'],
        ['Damage reduction', '[[Arcane Strike]] makes your weapon magic for DR. Energy damage from a spellstrike spell isn\'t reduced by DR at all.'
],
        ['Incorporeal foes', 'Put [[Ghost Touch]] on the weapon with the pool. [[Magic Missile]] and other force effects work as well.'],
        ['High armor class', '[[Brilliant Energy]] ignores armor and shield bonuses. Touch spells delivered without the weapon, and rays, target touch AC.'],
        ['Flying foes', '[[Fly]] from 3rd-level spells, a bow, or [[Winged Boots]]. Rays and [[Scorching Ray]] reach them on the ground.'],
        ['Grappled or entangled', 'A grappled magus can\'t use spell combat. [[Ring of Freedom of Movement]], or [[Dimension Door]] out.'],
        ['Miss chance and invisibility', '[[Glitterdust]] reveals invisible foes. [[True Seeing]] at 6th level, [[Arcane Sight]] to spot casters.'],
        ['Swarms and crowds', 'Area spells: [[Burning Hands]], [[Fireball]], [[Lightning Bolt]], [[Black Tentacles]].'],
        ['Out of spells', 'Spell recall and a [[Pearl of Power]] give spells back. After that, the pool still makes you a good weapon user.'],
        ['Taking too many hits', '[[Shield]], [[Mirror Image]], [[Blur]] then [[Displacement]], and a [[Ring of Protection]] against touch attacks.'],
    ], [0.24, 0.76], small=False)
    c.h('Wands and scrolls')
    c.p('Wands and scrolls of spells on the magus list need no Use Magic Device check. A wand or scroll fills your free hand, so it is for '
        'buffs before the fight and for utility, not for spell combat. Scrolls carry the spells you seldom prepare. Wands carry the spells '
        'you cast every day, so your slots go to strike spells.', 'small')
    c.table(['Item', 'Spell', 'Why'], [
        ['Wand', '[[Shield]]', 'A long-lasting AC bonus before every fight, without spending a slot.'],
        ['Wand', '[[Infernal Healing]]', 'Cheap healing between fights.'],
        ['Wand', '[[Enlarge Person]]', 'Reach and a bigger weapon die for a Strength magus.'],
        ['Wand', '[[Mirror Image]]', 'Defense before a hard fight.'],
        ['Wand', '[[Blur]]', 'A miss chance for minutes per level.'],
        ['Scroll', '[[Feather Fall]], [[Spider Climb]], [[Levitate]]', 'Movement problems you meet a few times a campaign.'],
        ['Scroll', '[[Invisibility]], [[Vanish]]', 'Scouting and escapes.'],
        ['Scroll', '[[Fly]], [[Dimension Door]]', 'Backup copies of spells you also prepare.'],
        ['Scroll', '[[Dispel Magic]], [[Arcane Sight]]', 'Answers to enemy casters that you don\'t prepare every day.'],
        ['Scroll', '[[Teleport]], [[Overland Flight]]', 'Travel spells at 5th-level spells.'],
    ], [0.12, 0.38, 0.50], small=False)
