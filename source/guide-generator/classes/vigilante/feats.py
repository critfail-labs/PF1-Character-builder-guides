"""Vigilante tome: feats by role and feat plans 1 to 20.

Every note is checked against the feat text in builder-ref (bq.py get NAME --type feat --text). lvl= is filled in by guidegen/checks.py
from the prerequisites when left out. The guide sets bonus_feat_bab='level', so for a combat feat the filled-in level uses the avenger's
full BAB; feats that need fighter levels are open to a vigilante only through the combat skill talent (fighter level = half vigilante
level), so their lvl= is written by hand. EitR lines are from The Elephant in the Room Table 1-1 and Appendices I and II.
"""

PLAN_COLUMNS = ['Avenger two-hander (human)', 'Stalker, finesse melee (human)', 'Stalker archer (human)']
PLANS = [
    ('1', 'Power Attack · Furious Focus', 'Toughness · Dodge', 'Point-Blank Shot · Precise Shot'),
    ('3', 'Dazzling Display', 'Weapon Focus', 'Rapid Shot'),
    ('5', 'Combat Reflexes', 'Improved Initiative', 'Deadly Aim'),
    ('7', 'Shatter Defenses', 'Outflank', 'Weapon Focus'),
    ('9', 'Improved Critical', 'Shadows of Fear', 'Manyshot'),
    ('11', 'Cornugon Smash', 'Improved Critical', 'Clustered Shots'),
    ('13', 'Critical Focus', 'Critical Focus', 'Improved Critical'),
    ('15', 'Dreadful Carnage', 'Iron Will', 'Improved Precise Shot'),
    ('17', 'Staggering Critical', 'Great Fortitude', 'Critical Focus'),
    ('19', 'Great Fortitude', 'Staggering Critical', 'Improved Initiative'),
]


def feats(g, ask):
    E = ask['eitr']
    c = g.chapter('Feats', 'Feats by role, the vigilante feats, and plans to 20th', key='feats')
    c.bottom('A vigilante has no bonus feats, so talents that grant feats matter: signature weapon (Weapon Focus and Specialization), shield '
             'of blades (Power Attack), lethal grace (Weapon Finesse), combat skill (any combat feat). Avenger: [[Power Attack]], [[Furious '
             'Focus]], [[Dazzling Display]] and [[Shatter Defenses]], then criticals. Stalker: [[Weapon Focus]], [[Outflank]] and '
             '[[Shadows of Fear]]. Archer: the Point-Blank chain. Everyone: [[Toughness]] or [[Great Fortitude]] for your weak Fortitude.')
    c.p('Feats at every odd level (a human adds one at 1st). Lvl is the earliest vigilante level that meets the prerequisites (ability scores '
        'aside); for a combat feat it counts an avenger\'s full BAB, so a stalker may need a level or two more. Feats that need fighter '
        'levels (Weapon Specialization and the rest) are open only through the avenger\'s combat skill talent, which counts half your '
        'vigilante level as fighter level.', 'small')

    c.h('Melee damage and two-handed weapons')
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), rising with BAB. The shield of blades talent gives it free. | eitr=X:Removed. Risky Strike gives the same trade to anyone with BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn. | eitr=X:Removed with Power Attack. ASK YOUR GM.; ask={E}
4 | Weapon Focus | +1 attack with one weapon. Signature weapon gives it free; take it with your feats only if you are a stalker or skip that talent. | eitr=5:Covers a whole weapon group.
4 | Weapon Specialization | +2 damage with one weapon. Needs fighter 4: an avenger gets it free from signature weapon at 8th, or through combat skill at 8th. | lvl=8; eitr=4:Covers a weapon group.
4 | Dazzling Display | Full-round action: demoralize every foe within 30 ft. that sees you. With renown\'s Intimidate bonus it lands. Needs Weapon Focus. |
4 | Shatter Defenses | Shaken or frightened foes are flat-footed against you: a stalker\'s hidden strike in d8s against a foe you demoralized, and frightening appearance sets it up. |
4 | Cornugon Smash | Demoralize as a free action when you hit with Power Attack. Needs Intimidate 6 ranks. | eitr=3:Power Attack removed, works with Risky Strike. ASK YOUR GM.; ask={E}
3 | Vital Strike | Double weapon dice on a single standard-action attack. The vital punishment talent gives it free and puts it on attacks of opportunity. |
3 | Improved Vital Strike | Triple dice. |
3 | Cleave | An extra attack on an adjacent foe when you hit. Sweeping strike gives it free. | eitr=3:Needs only Str 13 and BAB +1.
3 | Great Cleave | Keep cleaving. Sweeping strike gives it free at 6th. |
3 | Dreadful Carnage | Demoralize everyone within 30 ft. when you drop a foe. Needs Power Attack, Furious Focus and BAB +11. | eitr=2:Loses Power Attack and Furious Focus. ASK YOUR GM.; ask={E}
3 | Step Up | Follow a foe that steps away. |
3 | Pushing Assault | Push a foe back 5 ft. instead of the Power Attack damage. |
3 | Improved Critical | Double threat range. |
3 | Critical Focus | +4 to confirm. |
3 | Staggering Critical | Your crits stagger. |
3 | Greater Weapon Focus | Another +1. Needs fighter 8: combat skill at 16th. | lvl=16; eitr=3:Covers a weapon group.
2 | Disruptive | Foes casting next to you take +4 on concentration DCs. Needs fighter 6: combat skill at 12th. | lvl=12
''', sort=True)

    c.h('Hidden strike, flanking and finesse')
    c.rated('feat', f'''
4 | Shadows of Fear | The first hit each round on a creature under a fear effect counts as flanking for hidden strike (d4s). Frightening appearance and Dazzling Display keep foes shaken. Needs hidden strike +2d8. | lvl=3
4 | Outflank | +4 flanking bonus (instead of +2) with an ally who has it; your crits give the ally an attack of opportunity. |
3 | Paired Opportunists | +4 on attacks of opportunity next to an ally with the feat. |
3 | Weapon Finesse | Dex to attack with light weapons. Lethal grace gives it free and adds half your level to damage. | eitr=X:Removed: anyone uses Dex with finesse and agile weapons.
3 | Two-Weapon Fighting | Lower two-weapon penalties: twice the hidden strikes when foes are flat-footed or flanked. Needs Dex 15. | eitr=4:Unchanged. Greater Two-Weapon Fighting later gives every off-hand attack.
3 | Improved Two-Weapon Fighting | A second off-hand attack. Dex 17 and BAB +6. | eitr=X:Merged into Greater Two-Weapon Fighting.
3 | Double Slice | Full Str on off-hand damage. |
3 | Dodge | +1 dodge AC. Opens Mobility and Spring Attack (or fantastic stride gives Spring Attack free). | eitr=4:Includes Mobility.
2 | Mobility | +4 AC against attacks of opportunity from movement. | eitr=X:Merged into Dodge.
2 | Spring Attack | Move, attack and move on. | eitr=3:Needs Dex 13, Dodge and BAB +4.
2 | Improved Feint | Feint as a move action. Cunning feint does it without the feat. | eitr=3:Merged into Deft Maneuvers (Dex 13).
2 | Greater Feint | A feinted foe loses its Dex for a full round. Needs Combat Expertise (the combat expertise talent covers it). | eitr=3:Needs Deft Maneuvers and BAB +6.
2 | Blind-Fight | Reroll concealment misses. Strike the unseen gives it free. |
''', sort=True)

    c.h('Ranged and thrown')
    c.rated('feat', f'''
4 | Point-Blank Shot | +1 attack and damage within 30 ft., the range of hidden strike without the sniper talent. | eitr=3:Needs Precise Shot first.
4 | Precise Shot | No –4 for shooting into melee. | eitr=4:No prerequisite.
4 | Rapid Shot | An extra shot at –2 in a full attack. |
4 | Deadly Aim | –1 attack for +2 damage with ranged attacks. | eitr=X:Removed. Risky Strike covers it.
3 | Manyshot | Two arrows with your first shot. Dex 17, BAB +6. |
3 | Clustered Shots | Total damage of a full attack against one foe for DR. |
3 | Improved Precise Shot | Ignore cover and concealment short of total. Dex 19, BAB +11. |
2 | Quick Draw | Draw as a free action; thrown builds need it (the unexpected strike talent gives it). |
2 | Throw Anything | No penalty with improvised thrown weapons. |
''', sort=True)

    c.h('Vigilante and social feats')
    c.rated('feat', f'''
4 | Sinister Reputation | Swift-action demoralize against weaker foes in your area of renown, for half your level + Cha days after a day of work; always on in a vigilante\'s area of renown. Needs Cha 13, Intimidate 5 ranks and Persuasive or renown. |
3 | Masked Renown | The renown social talent as a feat, and great renown from 9th: frees two social talents. Needs Cha 13 and Disguise 2 ranks. |
3 | Masked Symbol | +3 Intimidate (fear) or Diplomacy (hope), or +2 on both against a faith, in your vigilante identity; change the symbol each level. |
3 | Persuasive | +2 Diplomacy and Intimidate (+4 at 10 ranks); opens Sinister Reputation. |
3 | Notorious Vigilante | Dazzling Display as a standard action, with +2 when you wield your Weapon Focus weapon. Needs great renown, Dazzling Display, Weapon Focus and a nongood alignment. | lvl=7
3 | Enforcer | Demoralize a foe when you deal nonlethal damage. Pairs with the take \'em alive and sucker punch talents. |
2 | Intimidating Prowess | Str to Intimidate as well as Cha. |
2 | Willing Accomplice | Aid an ally\'s Disguise with Bluff; +5 when helping a vigilante keep a social identity. For the party, not you. |
2 | Antagonize | Goad a foe into attacking you. The mockery talent gives it free. |
2 | Skill Focus | +3 on one skill (+6 at 10 ranks): Stealth for a stalker, Disguise for an infiltrator. |
''', sort=True)

    c.h('Shields, mounts and unarmed')
    c.rated('feat', f'''
4 | Improved Shield Bash | Keep your shield AC when you bash. Shield of fury gives it free. |
4 | Shield Slam | A free bull rush on a shield bash hit. Needs Two-Weapon Fighting (shield of fury counts it from 6th) and BAB +6. |
3 | Shield Master | No two-weapon penalties with a shield, and its enhancement adds to bash attacks. BAB +11. |
3 | Shield Focus | +1 shield AC. |
4 | Mounted Combat | Negate a hit on your mount with Ride. The [[Mounted Fury]]\'s first feat. |
4 | Ride-By Attack | Move, attack on the charge and keep moving. |
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). | eitr=3:Unchanged.
3 | Trample | Overrun on horseback; the mount gets a hoof attack. |
3 | Improved Unarmed Strike | Fist of the avenger and the brute give it free. | eitr=X:Merged into Unarmed Combatant.
3 | Dragon Style | Better charges and Str to unarmed damage for an unarmed avenger. |
2 | Stunning Fist | A stun attempt with your fist. Dex 13, Wis 13, BAB +8. |
''', sort=True)

    c.h('Defense, saves and casting')
    c.rated('feat', f'''
4 | Toughness | +3 hit points, +1 per Hit Die past 3rd, on a d8. |
4 | Great Fortitude | +2 Fortitude, your weak save. |
4 | Combat Reflexes | More attacks of opportunity. The vigilante\'s reflexes talent gives it free. |
3 | Improved Initiative | +4 initiative: act before foes see you. |
3 | Iron Will | +2 Will (already good). |
3 | Arcane Strike | +1 damage (more at higher caster levels) on all weapon attacks, mystic bolts included. Needs arcane spells: the warlock\'s arcane striker talent gives it free. |
3 | Combat Casting | +4 on defensive casting for a gish. |
3 | Spell Focus | +1 save DC for one school: necromancy for a cabalist (necromantic focus gives it free). |
2 | Endurance | Opens Diehard; the unkillable talent gives Diehard without it. |
2 | Lightning Reflexes | +2 Reflex (already good). |
''', sort=True)

    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Each plan is for a human (two feats at 1st). Talents carry the rest: the avenger takes signature weapon at 2nd (Weapon Focus, '
                 'then Weapon Specialization at 8th) and shield of blades at 4th (Power Attack already taken, so swap it for Toughness); the '
                 'finesse stalker takes lethal grace (Weapon Finesse) and the archer sniper. Prerequisites: Shatter Defenses BAB +6 (avenger 6th, '
                 'stalker 8th); Improved Critical BAB +8; Critical Focus BAB +9; Staggering Critical BAB +13 (stalker 18th); Dreadful Carnage '
                 'BAB +11; Cornugon Smash Intimidate 6; Outflank BAB +4; Manyshot Dex 17 and BAB +6; Improved Precise Shot Dex 19 and BAB +11. '
                 'Under EitR, Power Attack, Furious Focus and Deadly Aim are gone (Risky Strike is free), Precise Shot comes before '
                 'Point-Blank Shot, and Weapon Focus covers a weapon group.')

    c.h('Key feats by archetype')
    c.table(['Archetype', 'Take early', 'Skip'], [
        ['None, avenger', '[[Power Attack]], [[Furious Focus]], [[Dazzling Display]], [[Shatter Defenses]]', 'Weapon Focus (signature weapon)'],
        ['None, stalker', '[[Weapon Focus]], [[Outflank]], [[Shadows of Fear]], [[Two-Weapon Fighting]] with Dex 15', 'Power Attack on a '
                                                                                                                   'finesse weapon'],
        ['[[Warlock]]', '[[Point-Blank Shot]], [[Precise Shot]], [[Combat Casting]], Weapon Focus (mystic bolt)', 'Arcane Strike (talent gives it)'],
        ['[[Cabalist]]', '[[Weapon Focus]], [[Combat Casting]], [[Spell Focus]] (necromancy) unless the talent', 'Power Attack (Int caster)'],
        ['[[Zealot]]', '[[Power Attack]], [[Weapon Focus]], [[Combat Casting]], [[Toughness]]', 'Dex feats'],
        ['[[Mounted Fury]]', '[[Mounted Combat]], [[Ride-By Attack]], [[Spirited Charge]], [[Power Attack]]', 'Two-weapon feats'],
        ['[[Brute]]', '[[Power Attack]], [[Dragon Style]], [[Combat Reflexes]] (reach when Large)', 'Skill and social feats (can\'t use them)'],
        ['[[Gunmaster]]', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Rapid Reload]], [[Deadly Aim]]', 'Melee feats'],
        ['[[Magical Child]]', '[[Combat Casting]], [[Toughness]], [[Improved Initiative]]', 'Weapon feats'],
        ['[[Wildsoul]]', 'As your specialization; falconine: [[Power Attack]]; ursine: [[Power Attack]] (natural attacks)', '—'],
    ], [0.2, 0.52, 0.28], small=True)
