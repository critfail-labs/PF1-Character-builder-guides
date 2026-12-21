"""Brawler tome: feats by role and feat plans 1 to 20."""

PLAN_COLUMNS = ['Striker (sample build)', 'Grappler', 'Tripper', 'Mutagenic Mauler']
PLANS = [
    ('1', 'Power Attack · Improved Initiative (race)', 'Power Attack · Improved Grapple (race)', 'Power Attack · Combat Expertise (race)',
     'Power Attack · Improved Initiative (race)'),
    ('2', 'Jabbing Style (B)', 'Grabbing Style (B)', 'Improved Trip (B)', 'Jabbing Style (B)'),
    ('3', 'Dodge', 'Kraken Style', 'Combat Reflexes', 'Dodge'),
    ('5', 'Mobility · Jabbing Dancer (B)', 'Iron Will · Pummeling Style (B)', 'Vicious Stomp · Jabbing Style (B)', 'Mobility · Jabbing Dancer (B)'),
    ('7', 'Pummeling Style', 'Greater Grapple', 'Greater Trip', 'Pummeling Style'),
    ('8', 'Jabbing Master (B)', 'Pummeling Charge (B)', 'Pummeling Style (B)', 'Jabbing Master (B)'),
    ('9', 'Weapon Focus (unarmed strike)', 'Chokehold', 'Iron Will', 'Improved Grapple'),
    ('11', 'Iron Will · Pummeling Charge (B)', 'Kraken Wrack · Rapid Grappler (B)', 'Dazing Assault · Pummeling Charge (B)', 'Iron Will · Pummeling Charge (B)'),
    ('13', 'Weapon Specialization', 'Stunning Fist', 'Weapon Focus (unarmed strike)', 'Combat Expertise'),
    ('14', 'Greater Weapon Focus (B)', 'Stunning Pin (B)', 'Ki Throw (B)', 'Improved Trip (B)'),
    ('15', 'Greater Weapon Specialization', 'Improved Iron Will', 'Improved Iron Will', 'Greater Trip'),
    ('17', 'Improved Critical · Combat Reflexes (B)', 'Weapon Focus (unarmed strike) · Dazing Assault (B)', 'Weapon Specialization · Disruptive (B)',
     'Combat Reflexes · Vicious Stomp (B)'),
    ('19', 'Improved Iron Will', 'Weapon Specialization', 'Spellbreaker', 'Weapon Focus (unarmed strike)'),
    ('20', 'Stunning Fist (B)', 'Greater Weapon Focus (B)', 'Greater Weapon Focus (B)', 'Dazing Assault (B)'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Unarmed damage, styles, maneuvers, defence and teamwork', key='feats')
    c.bottom('Own [[Power Attack]] and one damage chain: [[Jabbing Style]] to [[Jabbing Master]], and [[Pummeling Style]] to [[Pummeling Charge]]. '
             'Then [[Iron Will]] for your weak save. Borrow the rest with martial flexibility: a feat you use once a day is a feat you should not own. '
             'Brawler bonus feats (B) must improve your defences or melee attacks.')
    c.p('Brawler levels count as fighter and monk levels for prerequisites (martial training), and Int counts as 13 for combat feats (brawler\'s cunning). '
        'Lvl is the earliest brawler level the feat can be taken.', 'small')
    c.rated('feat', f'''
5 | Improved Unarmed Strike | Free at 1st from the unarmed strike class feature. Listed because so many feats need it. | eitr=5:Becomes Unarmed Combatant (Ask Your GM #{ask["eitr"]}), which adds the Improved Grapple benefits.
5 | Power Attack | –4/+8 at 12th on every flurry attack. Off-hand flurry attacks get half the damage by RAW (Ask Your GM #{ask["offhand"]}). | eitr=X:Removed. Risky Strike is a free option at BAB +1 with the same numbers.
4 | Improved Initiative | +4 initiative. A brawler who acts first reaches the caster before it casts. |
3 | Weapon Focus | Take it for unarmed strike: +1 on every flurry attack. | lvl=1
3 | Weapon Specialization | +2 damage per hit: +10 to +14 on a full flurry. Martial training makes brawler levels count as fighter levels. | lvl=4
2 | Greater Weapon Focus | Another +1 to hit. Fine for a late bonus feat once the style chain is done. | lvl=8
2 | Greater Weapon Specialization | +2 more damage per hit, for a fourth feat in the chain. A long campaign only. | lvl=12
2 | Improved Critical | Unarmed strikes threaten on a 20 only, so this doubles a small number. | lvl=8
4 | Stunning Fist | Martial training counts you as a monk, so you get one attempt per brawler level a day. DC 10 + 1/2 level + Wis. | lvl=8
3 | Medusa's Wrath | Two extra unarmed strikes at full BAB on a full attack against a dazed, flat-footed, paralyzed, staggered, stunned or unconscious foe. Pairs with Stunning Fist and knockout. | lvl=11
2 | Gorgon's Fist | A standard-action stagger. Mostly a step towards Medusa\'s Wrath. | lvl=6
2 | Scorpion Style | A standard-action unarmed strike that cuts speed to 5 ft. A tax for Medusa\'s Wrath. | eitr=2:Replaced by Scorpion Stance.
3 | Dazing Assault | –5 on every attack to daze each foe you hit (Fort DC 10 + BAB). A great borrow against a crowd. | lvl=11
2 | One-Inch Punch | Trade flurry attacks for one big hit and a bull rush. A full flurry almost always does more. | lvl=6
2 | Elemental Fist | +1d6 energy a few times a day. Too small to spend a feat on. | lvl=8
2 | Feral Combat Training | Its FAQ lets a monk flurry with a natural attack, but brawler\'s flurry bans natural weapons (Ask Your GM #{ask["feral"]}). |
2 | Cornugon Smash | A free demoralize on a Power Attack hit. Low-Cha brawlers fail the check. | lvl=6
3 | Intimidating Prowess | Adds Strength to Intimidate. With Str 29 you demoralize like a bard. |
3 | Combat Reflexes | More attacks of opportunity with reach. Needed for Vicious Stomp and Bodyguard. |
2 | Lunge | +5 ft. reach for a turn at –2 AC. Better as a borrow. | lvl=6
1 | Vital Strike | Needs the attack action: no help on a full attack, and not on a charge (official FAQ). You always want to flurry. | lvl=6
1 | Furious Focus | Needs a two-handed weapon or a one-handed weapon in two hands. No help to unarmed strikes. |
2 | Barroom Brawler | For a brawler: one more martial flexibility use a day. Not a combat feat. | lvl=4
3 | Extra Martial Flexibility | Three more martial flexibility uses a day. Not a combat feat, so it takes a character-level slot. |
3 | Combat Stamina | A stamina pool for combat tricks; Barroom Brawler\'s trick speeds up flexibility. Optional rule (Ask Your GM #{ask["stamina"]}). |
''', title='Unarmed strike and damage feats', sort=True)
    c.rated('feat', f'''
5 | Jabbing Style | +1d6 each time you hit a foe you already hit with an unarmed strike this round. Built for flurries. | lvl=2
3 | Jabbing Dancer | A free 5-ft. step around the foe on each hit. Mostly a step to Jabbing Master. | lvl=5; eitr=3:Needs Mobility, which EitR folds into Dodge (Ask Your GM).
5 | Jabbing Master | The Jabbing Style bonus becomes 2d6 on the second hit and 4d6 on the third and later hits (Ask Your GM #{ask["jabbing"]}): about +40 damage on a full flurry. | lvl=8; eitr=5:Still names Power Attack and Mobility (Ask Your GM #{ask["eitr"]}).
4 | Pummeling Style | Total all hits on one foe before damage reduction. Unarmed strikes only (official FAQ). | lvl=2
5 | Pummeling Charge | A full attack at the end of a charge: pounce for a brawler. Every attack must qualify for Pummeling Style. | lvl=8
3 | Pummeling Bully | A free trip or reposition after a Pummeling full attack. Costs Improved Trip and Improved Reposition, so borrow them. | lvl=5; eitr=3:Needs Deft Maneuvers in place of the two removed feats (Ask Your GM).
3 | Dragon Style | 1.5 × Str on the first unarmed hit each round, charge through allies and difficult terrain, +2 on saves against sleep, paralysis and stun. Needs Str 15 and Acrobatics 3 ranks. |
2 | Dragon Ferocity | Per the official FAQ, 2 × Str on the first hit and 1.5 × Str on the rest. Needs Stunning Fist and Acrobatics 5 ranks. | lvl=8
3 | Snake Style | Immediate action: a Sense Motive check as your AC or touch AC against one attack. Wis brawlers love it. |
2 | Snake Sidewind | +4 CMD against trip and a critical-confirmation trick. A step to Snake Fang. | lvl=6
3 | Snake Fang | An attack of opportunity when a foe misses you, and a second strike if it hits. Needs Sense Motive 9 ranks. | lvl=9
2 | Crane Style | Fighting defensively costs only –2, with +1 more dodge AC. A defensive borrow. | lvl=2
3 | Crane Wing | +4 dodge AC against melee while fighting defensively with a hand free. Borrow it against one big melee brute. | lvl=5
2 | Crane Riposte | A counterattack after Crane Wing deflects. Defensive brawlers only. | lvl=7
2 | Boar Style | 2d6 once a round when two unarmed hits land on one foe (official FAQ: not ongoing bleed). Jabbing Style does more. |
1 | Boar Ferocity | Piercing damage and a demoralize. Weak. | lvl=6
2 | Tiger Style | Slashing unarmed strikes, bleed on a crit and +2 CMD against bull rush, overrun and trip. | lvl=3
2 | Tiger Claws | A standard-action two-handed strike with a free bull rush. The Dragon Ferocity FAQ corrects its Strength wording. | lvl=5
3 | Kraken Style | Wis to damage on each successful grapple check. The grappler\'s style. | lvl=3
2 | Kraken Wrack | Kraken damage rises to Wis + 4, and you can crush the foe when you maintain. Grappler only. | lvl=7
3 | Grabbing Style | Grapple one-handed without the –4, and keep your Dex bonus to AC while pinning. | lvl=2
2 | Panther Style | A swift-action unarmed strike back when a foe takes an attack of opportunity on your movement. Needs Wis 13 and Combat Reflexes. |
2 | Snapping Turtle Style | +1 shield AC with a hand free. A cheap early defence. |
1 | Charging Stag Style | Charge around corners and through allies, but only one attack at the end: the opposite of Pummeling Charge. |
2 | Combat Style Master | Switch style as a free action and start combat in one. You still use one style at a time. | lvl=5
1 | Outslug Style | Close weapons only, not unarmed strikes. |
''', title='Style feats', sort=True)
    c.rated('feat', f'''
3 | Combat Expertise | The gate to trip, disarm, dirty trick, reposition and steal. Owning it makes every borrow in those trees one use cheaper. | eitr=X:Removed. Defensive Stance is a free option at BAB +1.
4 | Improved Trip | Trip in place of flurry attacks without provoking, +2. Large brawlers trip almost anything. | eitr=X:Folded into Deft Maneuvers.
4 | Greater Trip | A tripped foe provokes. With reach and Combat Reflexes that is a free hit each trip. | lvl=6; eitr=4:Needs Deft Maneuvers.
3 | Vicious Stomp | An unarmed attack of opportunity whenever a foe falls prone next to you. With Greater Trip a trip provokes twice (official FAQ). |
2 | Ki Throw | Choose where the tripped foe lands: into a flank or away from the wizard. |
2 | Felling Smash | A swift-action trip after a Power Attack hit with the attack action. For standard-action rounds only. | lvl=6
4 | Improved Grapple | Grapple without provoking, +2. The best borrow against a caster. Needs Dex 13. | eitr=X:Folded into Unarmed Combatant.
3 | Greater Grapple | Maintain as a move action, so you can grapple and damage twice a round. | lvl=6
3 | Chokehold | A pinned foe can\'t breathe or speak, so no verbal spells. The caster killer. | lvl=5
2 | Rapid Grappler | After a Greater Grapple maintain, a swift-action grapple check at –5. | lvl=9
2 | Pinning Knockout | Double nonlethal damage against a pinned foe. For taking prisoners. | lvl=9
2 | Stunning Pin | Spend a Stunning Fist use when you pin. | lvl=8
3 | Improved Dirty Trick | Blind, entangle, sicken, deafen or shake without provoking, +2. | eitr=X:Folded into Deft Maneuvers.
3 | Greater Dirty Trick | The condition lasts 1d4 rounds and takes a standard action to remove. | lvl=6
4 | Quick Dirty Trick | A dirty trick in place of your first flurry attack: blind the foe, then hit it. | lvl=6
2 | Improved Disarm | Disarm without provoking, +2. | eitr=X:Folded into Deft Maneuvers.
2 | Disarming Strike | A free disarm on a critical hit. You rarely crit. | lvl=9
2 | Improved Reposition | Pull a foe into a flank or away from an ally. Pummeling Bully needs it. | eitr=X:Folded into Deft Maneuvers.
2 | Improved Bull Rush | Bull rush without provoking. Free to the Living Avalanche. | eitr=X:Folded into Powerful Maneuvers.
2 | Greater Bull Rush | A bull-rushed foe provokes from your allies. | lvl=6
2 | Improved Overrun | Run through a line of foes. Living Avalanche territory. | eitr=X:Folded into Powerful Maneuvers.
2 | Improved Steal | Take a holy symbol, wand or component pouch. | eitr=X:Folded into Deft Maneuvers.
1 | Improved Sunder | Destroys the loot you came for. | eitr=X:Folded into Powerful Maneuvers.
2 | Agile Maneuvers | Dex instead of Str to CMB: essential for a Dex brawler, useless for a Str one. | eitr=2:Renamed Agile Combatant.
3 | Dirty Fighting | When you flank, your maneuver doesn\'t provoke, or the flanking bonus on it doubles to +4. |
''', title='Combat maneuver feats', sort=True)
    c.rated('feat', '''
3 | Dodge | +1 dodge AC. A step to Mobility and the Jabbing chain. Needs Dex 13. | eitr=4:Includes Mobility.
2 | Mobility | +4 AC against attacks of opportunity from movement. Taken for Jabbing Dancer. | eitr=X:Merged into Dodge.
1 | Spring Attack | A single attack: you give up your flurry. | lvl=4
4 | Iron Will | +2 to your weakest save. A dominated brawler is the party\'s worst enemy. |
3 | Improved Iron Will | One Will reroll a day. |
1 | Great Fortitude | Fortitude is already your best save. |
2 | Lightning Reflexes | +2 Reflex. Take Iron Will first. |
2 | Toughness | +15 hit points at 12th. Fine, never exciting. |
3 | Step Up | Follow a foe that 5-ft. steps away, so it can\'t escape your flurry. | lvl=1
2 | Following Step | Follow up to 10 ft. |
3 | Step Up and Strike | Attack the foe as you follow it. | lvl=6
3 | Deflect Arrows | Stop one ranged weapon attack a round with a free hand. Borrow it against archers. Needs Dex 13. |
1 | Snatch Arrows | Dex 15 is hard for a Strength brawler. |
3 | Blind-Fight | Reroll concealment misses. The borrow against invisible foes and darkness. |
3 | Disruptive | +4 to the DC for foes casting defensively next to you. With reach you cover a lot of squares. Needs 6th-level fighter: martial training covers it. | lvl=6
3 | Spellbreaker | Foes who fail to cast defensively provoke from you. Needs 10th-level fighter. | lvl=10
3 | Bodyguard | Use an attack of opportunity to aid an adjacent ally\'s AC. |
3 | In Harm's Way | Take the hit for an ally. Big hit points make you a good shield. |
2 | Dazzling Display | Demoralize every foe within 30 ft. as a full-round action. A step to Shatter Defenses. | lvl=1
3 | Shatter Defenses | Shaken foes are flat-footed against you, which also turns on Medusa\'s Wrath. | lvl=6
2 | Enforcer | A free demoralize when you deal nonlethal damage, which a brawler can switch to with no penalty. |
''', title='Defence, mobility and utility feats', sort=True)
    c.rated('feat', '''
3 | Outflank | +4 flanking bonus with an ally who has it. An Exemplar can hand it to the party. | lvl=4
2 | Paired Opportunists | Attacks of opportunity with an adjacent ally who has it. |
2 | Gang Up | Flank whenever two allies threaten the foe. Needs Combat Expertise. |
2 | Feint Partner | When an ally with the feat feints, the foe loses its Dex bonus against your next attack too. |
2 | Precise Strike | +1d6 precision damage on each hit while you and an ally with the feat flank the same foe. Needs Dex 13. | lvl=1
''', title='Teamwork feats', sort=True)
    c.rated('feat', '''
1 | Two-Weapon Fighting | Brawler\'s flurry already gives it while you flurry. Take it as a real feat only for the shield feats (Dex 15). | eitr=1:Prerequisite stays Dex 15.
2 | Improved Shield Bash | Keep your shield\'s AC bonus when you bash. The Shield Champion\'s first feat. |
2 | Shield Focus | +1 shield AC. |
2 | Shield Slam | A free bull rush on every shield bash hit. Needs Two-Weapon Fighting. | lvl=6
3 | Shield Master | No penalties for bashing while you hold another weapon, and the shield\'s enhancement bonus applies to bashes. Free to the Shield Champion at 11th if you qualify. | lvl=11
2 | Bashing Finish | A free shield bash when you confirm a critical hit. | lvl=11
2 | Greater Overrun | +2 more on overrun, and a foe knocked prone by your overrun provokes attacks of opportunity. For the Living Avalanche. | lvl=6
2 | Extra Performance | Exemplar only: +6 rounds of inspiring prowess a day. Agree that the exemplar qualifies (its prowess counts as bardic performance for feats). |
2 | Lingering Performance | Exemplar only: inspire courage lasts 2 rounds after you stop. Same qualification question as Extra Performance. |
''', title='Shield, archetype and other feats', sort=True)
    c.h('Feat plans, 1st to 20th level')
    c.p('Four plans. Each Build Path in [[ch:build-paths]] has its own level table. Character feats at odd levels; (B) marks a brawler bonus combat feat '
        '(2nd and every 3 levels); a human or a 25 RP custom race with Flexible Bonus Feat adds one more at 1st (marked "race"). '
        'The Mutagenic Mauler has no martial flexibility, so it owns more of its feats.', 'small')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Under EitR, unarmed strike gives Unarmed Combatant (Ask your GM), Power Attack and Combat Expertise become free options, '
                 'and Deft Maneuvers replaces Improved Trip and Improved Dirty Trick in every column.')
    g.feat_plans = {'page': None, 'columns': PLAN_COLUMNS, 'rows': [{'lvl': l, 'plans': list(p)} for l, *p in PLANS]}
