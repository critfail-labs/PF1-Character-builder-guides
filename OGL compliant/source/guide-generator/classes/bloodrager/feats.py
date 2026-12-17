"""Bloodrager tome: feats by role and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. lvl is the earliest single-class bloodrager level that
meets the prerequisites (full BAB; ability scores aside); the build fills in or checks it. Bloodline feats (6th, 9th, 12th, 15th, 18th)
must still meet their prerequisites. EitR notes are from The Elephant in the Room (Table 1-1, Tables 2-1 and 2-2, Appendices I to III).
"""

PLAN_COLUMNS = ['Two-handed (Abyssal)', 'Claws (Draconic)', 'Spell-breaker with a polearm (Arcane)']
# Normal feats at odd levels (a human adds one at 1st: the second feat shown). Bloodline feats at 6th, 9th, 12th, 15th, 18th ("bloodline:").
PLANS = [
    ('1', 'Power Attack · Furious Focus (human)', 'Power Attack · Weapon Focus (claw) (human)', 'Power Attack · Combat Reflexes (human)'),
    ('3', 'Improved Initiative', 'Iron Will', 'Furious Focus'),
    ('5', 'Arcane Strike', 'Improved Natural Attack (claw)', 'Arcane Strike'),
    ('6', 'bloodline: Intimidating Prowess', 'bloodline: Improved Initiative', 'bloodline: Disruptive'),
    ('7', 'Blooded Arcane Strike', 'Eldritch Claws', 'Blooded Arcane Strike'),
    ('9', 'Improved Critical (greatsword) · bloodline: Toughness', 'Rending Claws · bloodline: Toughness', 'Step Up · bloodline: Improved Initiative'),
    ('11', 'Iron Will', 'Combat Reflexes', 'Stand Still'),
    ('12', 'bloodline: Cleave', 'bloodline: Great Fortitude', 'bloodline: Spellbreaker'),
    ('13', 'Raging Brutality', 'Critical Focus', 'Improved Critical (glaive)'),
    ('15', 'Critical Focus · bloodline: Great Fortitude', 'Improved Critical (claw) · bloodline: Blind-Fight', 'Critical Focus · bloodline: Iron Will'),
    ('17', 'Staggering Critical', 'Staggering Critical', 'Staggering Critical'),
    ('18', 'bloodline: Improved Sunder', 'bloodline: Cleave', 'bloodline: Quick Draw'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Improved Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Bloodrage feats, then feats by role; feat plans to 20th', key='feats')
    c.bottom('[[Power Attack]] at 1st, [[Arcane Strike]] at 4th or 5th and [[Blooded Arcane Strike]] after it (a free +1 to +3 damage on every '
             'hit while you rage), then the critical line or the natural-attack line. [[Raging Vitality]] is the best rage feat if your Con is 15. '
             'Spend bloodline feats on what your list offers: [[Improved Initiative]], [[Toughness]], [[Combat Reflexes]], [[Iron Will]].')
    c.p(f'Lvl is the earliest bloodrager level that meets the prerequisites (ability scores aside). Bloodrage counts as the rage class feature '
        f'and greater bloodrage as greater rage for feat prerequisites, so rage feats are open to you. Bloodline feat lists that name feats EitR '
        f'removes are Ask Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Blooded Arcane Strike | While bloodraging, Arcane Strike is always on with no swift action, and its damage bonus multiplies with Vital Strike. Free damage on every hit. | lvl=4
5 | Arcane Strike | A swift action: +1 damage (+1 per 5 caster levels) and your weapons count as magic. Needs arcane spells, so 4th at the earliest. | lvl=4
4 | Raging Vitality | +2 more Con while raging, and the rage doesn\'t end if you fall unconscious (you still spend rounds). Con 15 before the rage. | lvl=1
3 | Extra Rage | 6 more rounds of bloodrage a day. Useful at low levels or with a low Con. | lvl=1
3 | Raging Concentration | Your bloodrage Con bonus applies to concentration checks while raging. For a caster-leaning bloodrager. | lvl=4
3 | Blasting Charge | In a bloodrage, burn a slot at the end of a charge for +1d6 force damage per slot level (1d8 of your bloodline energy if it has one). BAB +7 and 2nd-level bloodrager spells. | lvl=7
3 | Raging Brutality | While raging and using Power Attack, spend 3 rounds as a swift action to add your Con bonus (1-1/2 times two-handed) to melee damage. BAB +12. | lvl=12; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
3 | Mad Magic | Cast spells from any class while bloodraging, and +1 to your spell DCs in a bloodrage once you have greater bloodrage. For a multiclassed bloodrager. | lvl=1
3 | Lightning Rager | If caught in a surprise round, enter a rage as an immediate action and gain +2 insight AC for that round. | lvl=1
3 | Unfettered Rage | While raging, spend an extra round on a full attack for one more attack at your best BAB, with –2 on attacks and AC. Not with an ally within 5 ft. of you or your threatened squares, and it doesn\'t stack with haste. | lvl=6
2 | Rage Casting | Take 1d6 damage per spell level you choose to add +1 DC per die. For a save-spell bloodrager only. | lvl=4
2 | Raging Absorption | Regain bloodrage rounds when you save against a damaging arcane spell and take no damage. | lvl=7
2 | Raging Deathblow | Gain extra rounds of rage when you drop a foe of your CR or higher. Greater rage (11th). | lvl=11
2 | Furious Finish | A maximized Vital Strike while raging; it ends your rage and fatigues you. | lvl=6
2 | Skilled Rager | Use one Cha, Dex or Int skill while raging. | lvl=1
2 | Draconic Manifestation | Draconic bloodrager with claws: 3 + Cha rounds a day of a bonus by dragon family (chromatic: immunity to paralysis and sleep). | lvl=1
2 | Fighting Frenzy | No rage AC penalty when an ally with this feat is also raging within 60 ft. Cha 13. Needs a raging partner. | lvl=1
2 | Amplified Rage | Half-orc or orc: +4 to the rage Str and Con bonus next to or flanking with a raging ally who has the feat. Needs a partner. | lvl=1
2 | Gore Fiend | Half-orc or orc: regain 1 round of rage when you confirm a critical, or one is confirmed on you, once a round. | lvl=1
1 | Bear\'s Balance | Rage instead of failing against fear, but you can\'t end it early. Bloodrage already gives +2 Will. | lvl=1
''', title='Bloodrage feats', sort=True)
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage, rising every 4 BAB, +50% with two hands or a lone primary natural attack. | lvl=1; eitr=X:Removed. Risky Strike gives the same trade to everyone.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a weapon held in two hands. | lvl=1; eitr=3:Its prerequisite Power Attack is removed by EitR. {E}
4 | Improved Critical | Double one weapon\'s threat range. Best with a scythe, falchion, glaive or greatsword. | lvl=8; eitr=4:Applies to a whole weapon group.
3 | Weapon Focus | +1 attack with one weapon. Needed for Dazzling Display and the Vestige bloodline\'s Weapon Specialization line. | lvl=1; eitr=3:Applies to a whole weapon group.
3 | Vital Strike | Double the weapon dice on one attack action. Good with Large or enlarged weapons and Blooded Arcane Strike. | lvl=6
3 | Critical Focus | +4 to confirm criticals, and the gate to the critical feats. Fey, kyton and aberrant bloodlines trigger on crits. | lvl=9
3 | Staggering Critical | Criticals stagger (Fortitude). It stacks with the aberrant bloodline\'s staggering strike. | lvl=13
3 | Cleave | A standard action: if you hit, attack an adjacent second foe. | lvl=1; eitr=3:Needs only Str 13 and BAB +1.
3 | Lunge | +5 ft. reach until your turn ends for –2 AC. | lvl=6
3 | Cornugon Smash | Power Attack damage lets you demoralize as a free action. Intimidate 6 ranks. | lvl=6; eitr=2:Its prerequisite Power Attack is removed by EitR. {E}
3 | Dazzling Display | A full-round action to demoralize every foe within 30 ft. | lvl=1
3 | Shatter Defenses | Shaken or worse foes you hit are flat-footed to you. BAB +6. | lvl=6
2 | Great Cleave | Cleave keeps going while you hit. | lvl=4
2 | Improved Vital Strike | Triple the weapon dice. | lvl=11
2 | Hurtful | After you demoralize a foe in reach, a swift-action attack. | lvl=1; eitr=2:Its prerequisite Power Attack is removed by EitR. {E}
2 | Disruptive | +4 to enemies\' defensive casting DCs near you. Needs fighter 6: the Arcane bloodline counts your bloodrager levels as fighter levels. | lvl=6; bonus=Arcane bloodline feat
2 | Spellbreaker | Enemies who fail to cast defensively near you provoke. Fighter 10 (Arcane bloodline). | lvl=12; bonus=Arcane bloodline feat
2 | Greater Weapon Focus | +1 more attack. Fighter 8 (Vestige bloodline). | lvl=9; bonus=Vestige bloodline feat
2 | Weapon Specialization | +2 damage with one weapon. Fighter 4 (Vestige bloodline). | lvl=6; bonus=Vestige bloodline feat
''', title='Weapon feats', sort=True)
    c.rated('feat', f'''
4 | Improved Natural Attack | One natural attack deals damage as one size larger. | lvl=4
3 | Rending Claws | +1d6 when both claws hit a foe in one turn. BAB +6. | lvl=6
3 | Eldritch Claws | Natural weapons count as magic and silver. Str 15, BAB +6. | lvl=6
2 | Multiattack | –2 instead of –5 on secondary natural attacks. Needs three natural attacks (claws plus a bite, for example). | lvl=1
''', title='Natural attacks', sort=True)
    c.rated('feat', f'''
4 | Combat Reflexes | Extra attacks of opportunity (Dex bonus). With reach from the aberrant or black blood bloodline, a polearm or Lunge. | lvl=1
4 | Improved Initiative | +4 initiative. On many bloodline lists. | lvl=1
4 | Iron Will | +2 Will, your weak save outside a rage. | lvl=1
3 | Improved Iron Will | Reroll one Will save a day. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. | lvl=1
3 | Step Up | Follow a foe who 5-foot steps away. | lvl=1
3 | Stand Still | A maneuver as your attack of opportunity stops a moving foe. | lvl=1; eitr=X:Removed. The hamstring maneuver replaces it.
3 | Intimidating Prowess | Add Str to Intimidate. With Dazzling Display or Cornugon Smash. | lvl=1
2 | Great Fortitude | +2 Fortitude. | lvl=1
2 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
2 | Diehard | Stay up below 0 hit points. Needs Endurance. | lvl=1
2 | Dodge | +1 dodge AC. Dex 13. | lvl=1; eitr=3:Includes Mobility.
2 | Quick Draw | Draw a weapon as a free action. | lvl=1
2 | Blind-Fight | Reroll concealment misses. | lvl=1
''', title='Defence and general', sort=True)
    c.rated('feat', f'''
3 | Extend Spell | Twice the duration, one slot higher. A metamagic rager adds it for rounds of rage instead. | lvl=4
3 | Combat Casting | +4 on concentration to cast defensively or while grappled. | lvl=4
3 | Furious Spell | +2 damage per spell level, castable while enraged, one slot higher. | lvl=4
2 | Reach Spell | Touch to close range and so on, one slot higher per step. | lvl=4
2 | Intensified Spell | Raise a damage spell\'s dice cap by 5 levels, one slot higher. | lvl=4
1 | Eschew Materials | Free at 4th: don\'t take it. | lvl=1
''', title='Spellcasting and metamagic', sort=True)
    c.rated('feat', f'''
4 | Mounted Combat | Once a round, a Ride check to negate a hit on your mount. For the bloodrider. | lvl=1
4 | Ride-By Attack | Move before and after a mounted charge. | lvl=1
4 | Spirited Charge | Double damage on a mounted charge (triple with a lance). | lvl=1
3 | Improved Unarmed Strike | Unarmed strikes without provoking. Free for the bloody-knuckled rowdy; the gate to grappling. | lvl=1; eitr=3:Merged into Unarmed Combatant with Improved Grapple.
3 | Improved Grapple | +2 to grapple and no attack of opportunity. Dex 13. For the blood conduit. | lvl=1; eitr=3:Merged into Unarmed Combatant.
3 | Improved Bull Rush | +2 to bull rush and no attack of opportunity. Pairs with Knockback for a primalist. | lvl=1; eitr=X:Removed. Powerful Maneuvers covers bull rush, overrun and sunder.
2 | Improved Sunder | +2 to sunder and no attack of opportunity. | lvl=1; eitr=X:Removed. Powerful Maneuvers covers it.
2 | Improved Trip | +2 to trip; needs Int 13 and Combat Expertise, a tax for a bloodrager. | lvl=1; eitr=3:Replaced by Deft Maneuvers, with no Int prerequisite.
''', title='Mounted and maneuvers', sort=True)
    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Bloodline feats must meet their prerequisites. Arcane Strike needs arcane spells (4th); Blooded Arcane Strike needs Arcane Strike '
                 'and bloodrage; Eldritch Claws Str 15 and BAB +6; Rending Claws and Step Up BAB +1 or +6 as listed; Improved Critical BAB +8; '
                 'Critical Focus BAB +9; Raging Brutality Power Attack and BAB +12; Staggering Critical BAB +13. The Arcane bloodline counts '
                 'bloodrager levels as fighter levels for Disruptive (6th) and Spellbreaker (10th). A non-human drops the second 1st-level feat '
                 'and moves the 3rd-level pick back. Under EitR, drop Power Attack (Risky Strike is free) and Furious Focus becomes a GM call; '
                 'see [[ch:the-elephant-in-the-room]].')
