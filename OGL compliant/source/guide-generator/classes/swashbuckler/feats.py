"""Swashbuckler tome: feats by role and feat plans 1 to 20.

Every note is checked against the feat text in builder-ref (bq.py get NAME --type feat --text). lvl= is filled in by guidegen/checks.py
from the prerequisites when left out; swashbuckler levels count as fighter levels for combat feats (Guide.bonus_feat_bab='level'), and
Cha counts as Int 13 for combat feats (Guide.feat_ability_floor). EitR lines are from The Elephant in the Room Table 1-1 and Appendix I.
"""

PLAN_COLUMNS = ['Rapier duelist (human)', 'Mobile skirmisher', 'Defender and parrier']
# Feats at odd levels, a bonus combat feat at 4th, 8th, 12th, 16th and 20th (marked B). A human adds one at 1st.
PLANS = [
    ('1', 'Weapon Focus (rapier) · Fencing Grace', 'Weapon Focus (rapier) · Fencing Grace', 'Weapon Focus (rapier) · Fencing Grace'),
    ('3', 'Combat Reflexes', 'Dodge', 'Combat Reflexes'),
    ('4 (B)', 'Weapon Specialization', 'Weapon Specialization', 'Weapon Specialization'),
    ('5', 'Dodge', 'Mobility', 'Bodyguard'),
    ('7', 'Extra Panache', 'Spring Attack', 'Extra Panache'),
    ('8 (B)', 'Greater Weapon Focus', 'Greater Weapon Focus', 'Greater Weapon Focus'),
    ('9', 'Critical Focus', 'Wind Stance', 'Iron Will'),
    ('11', 'Iron Will', 'Critical Focus', 'In Harm\'s Way'),
    ('12 (B)', 'Greater Weapon Specialization', 'Greater Weapon Specialization', 'Greater Weapon Specialization'),
    ('13', 'Staggering Critical', 'Lightning Stance', 'Critical Focus'),
    ('15', 'Extra Panache', 'Iron Will', 'Staggering Critical'),
    ('16 (B)', 'Blinding Critical', 'Staggering Critical', 'Blinding Critical'),
    ('17', 'Lightning Reflexes', 'Extra Panache', 'Improved Iron Will'),
    ('19', 'Improved Iron Will', 'Improved Iron Will', 'Extra Panache'),
    ('20 (B)', 'Critical Mastery', 'Critical Mastery', 'Critical Mastery'),
]


def feats(g, ask):
    E = ask['eitr']
    c = g.chapter('Feats', 'Panache feats, Dexterity to damage, and feats by role', key='feats')
    c.bottom('Take [[Weapon Focus]] and [[Fencing Grace]] (or [[Slashing Grace]]) at 1st: Dex to damage is the single biggest boost a '
             'swashbuckler can buy. [[Weapon Specialization]] at 4th (your levels count as fighter levels), [[Combat Reflexes]] for more '
             'parries, [[Extra Panache]] once or twice, and [[Iron Will]] for your weak save. Skip Improved Critical: weapon training gives it.')
    c.p(f'Lvl is the earliest swashbuckler level that meets the prerequisites (ability scores aside). Cha counts as Int for combat feats, so a '
        f'swashbuckler with Cha 13 qualifies for [[Combat Expertise]] and the feint feats. With Unchained stamina, combat feats also gain a combat '
        f'trick (Ask Your GM #{ask["stamina"]}).', 'small')

    c.h('Dexterity to damage and weapon feats')
    c.rated('feat', f'''
5 | Fencing Grace | Dex instead of Str to damage with a rapier wielded one-handed (nothing in the other hand: a buckler is fine by the Slashing Grace FAQ, which shares the wording). Needs Weapon Focus (rapier). | eitr=5:Its Weapon Finesse prerequisite is removed by EitR, and a rapier is an agile weapon anyone uses with Dex. ASK YOUR GM.; ask={E}
5 | Slashing Grace | Pick a light or one-handed slashing weapon: Dex to damage with it one-handed, and it counts as a one-handed piercing weapon for every feat and class ability (panache, precise strike, weapon training). Opens the longsword, scimitar, cutlass, Hidden Dueling School sword or temple sword. Melee only. | eitr=5:Its Weapon Finesse prerequisite is removed. ASK YOUR GM.; ask={E}
5 | Weapon Focus | +1 attack with one weapon. Opens the Grace feats. | lvl=1; eitr=5:Covers a whole weapon group (light blades: rapier, dagger, short sword, starknife).
4 | Weapon Specialization | +2 damage with one weapon. Your swashbuckler levels count as fighter levels, so it is open at 4th. | lvl=4; eitr=4:Covers a weapon group.
4 | Dervish Dance | Scimitar one-handed: Dex to attack and damage, and it counts as a one-handed piercing weapon. Needs Perform (dance) 2 ranks; nothing in the off hand. The [[Whirling Dervish]] gets it free at 4th. | eitr=4:Weapon Finesse prerequisite removed. ASK YOUR GM.; ask={E}
3 | Starry Grace | Dex to damage with a starknife. Whether it works when thrown is not stated; the Slashing Grace FAQ says that feat is melee only. | ask={ask["thrown"]}; eitr=3:Weapon Finesse prerequisite removed. ASK YOUR GM.
3 | Greater Weapon Focus | Another +1 attack. Needs fighter 8: swashbuckler 8. | lvl=8; eitr=3:Covers a weapon group.
3 | Greater Weapon Specialization | Another +2 damage. Needs fighter 12: swashbuckler 12. | lvl=12; eitr=3:Covers a weapon group.
3 | Piranha Strike | Light weapons only (not the rapier): –1 attack for +2 damage, rising with BAB. For a short sword, dagger or starknife. | eitr=1:Redundant: Risky Strike gives the same trade to everyone.
2 | Exotic Weapon Proficiency | For an estoc, wakizashi or Hidden Dueling School dueling sword. The estoc\'s 2d4 is the best one-handed piercing die, but [[Fencing Grace]] names the rapier only. | eitr=2:Removed. Weapon Proficiency gives a whole fighter weapon group.
1 | Improved Critical | Swashbuckler weapon training gives it from 5th with light or one-handed piercing weapons, and it doesn\'t stack with itself. |
''', sort=True)

    c.h('Panache and deed feats')
    c.p('Panache feats need the panache class feature or [[Amateur Swashbuckler]]. Grit feats work too: panache counts as grit for feat '
        'prerequisites, and swashbuckler levels count as gunslinger levels for [[Signature Deed]]. Feats marked Combat can be bonus feats.',
        'small')
    c.rated('feat', f'''
5 | Extra Panache | +2 panache at the start of each day and +2 to your maximum. A swashbuckler can take it more than once. The best non-combat feat for the class. | lvl=1
3 | Signature Deed | Once a round, one deed you spend panache on costs 1 less (minimum 0), while you hold 1 panache. Precise strike\'s doubling, parry and riposte and inspired strike can\'t be reduced: pick targeted strike, bleeding wound or stunning stab. Needs gunslinger 11 (swashbuckler levels count). | lvl=11
3 | Musketeer's Sidestep | Dodging panache no longer provokes from anyone and gives +2 more dodge AC. | lvl=3
3 | Confounding Tumble Deed | Tumble through a foe\'s threatened area without provoking and hit it in the same round: 1 panache denies it its Dex bonus until the end of your next turn. Needs [[Canny Tumble]] and Acrobatics 7 ranks. | lvl=7
3 | Dueling Cape Deed | Wrap a cape on your arm as a buckler (move action); when a foe misses you in melee, 1 panache entangles it in the cape. Needs [[Dodge]] and Sleight of Hand 1 rank. |
3 | Enrage Opponent | Swift action and 1 panache: demoralize-style Intimidate; on a success the creature takes –2 AC until it attacks you. Draws fire off your allies. Needs Cha 13 and [[Persuasive]]. |
3 | Structural Strike | Your precise strike works (as a single standard-action attack) against a foe otherwise immune to it, and 1 panache adds precise strike to a sunder. Needs Knowledge (engineering) 5 ranks. Your answer to constructs and oozes. | lvl=5
2 | Musketeer's Daring | Derring-do also explodes on a 5, once per use. Needs Dex 15 and swashbuckler 6. | lvl=6
2 | Lightning Draw | 1 panache: draw light or one-handed piercing weapons as you roll initiative, even when surprised. Needs [[Quick Draw]] and swashbuckler 7. | lvl=7
2 | Pommel Strike Deed | 1 panache: a standard-action pommel bash for 1d6 bludgeoning, with your finesse bonuses. Your swashbuckler bonuses don\'t apply. |
2 | Dastardly Trick | 1 panache on a successful dirty trick: removing the condition takes a Will save. Needs Combat Expertise and Improved Dirty Trick. | eitr=2:Combat Expertise is removed. ASK YOUR GM.; ask={E}
2 | Daring Exploit | Once a day (more at higher levels), roll the derring-do (or a dare\'s) bonus die twice and keep the higher. |
2 | Kick Up | Swift action: pick up a light weapon or item from the ground (no foe threatening that square), and +2 on a feint right after. Needs [[Acrobatic]], Acrobatics 1 rank and Dex 12. |
1 | Disarming Threat Deed | After an Intimidate check makes a foe friendly, 1 panache leaves it indifferent rather than hostile when the effect ends. Needs Diplomacy and Intimidate 2 ranks. |
1 | Amateur Swashbuckler | Not for a swashbuckler (it needs no levels in a panache class). For a fighter, slayer or rogue: 1 panache and one 1st-level deed (not parry and riposte); trade it for Extra Panache if you later take swashbuckler levels. |
''', sort=True)

    c.h('Defense, mobility and saves')
    c.rated('feat', f'''
5 | Combat Reflexes | More attacks of opportunity a round: each opportune parry costs one. Dex 18 gives four a round. | eitr=5:Unchanged.
4 | Dodge | +1 dodge AC. Opens Mobility, the stances and Spring Attack, and the Duelist prestige class. | eitr=5:Also gives Mobility\'s +4 against attacks of opportunity from movement.
4 | Iron Will | +2 Will, your weakest save. |
4 | Improved Initiative | +4 initiative; stacks with swashbuckler initiative. |
3 | Mobility | +4 AC against attacks of opportunity from moving. Needed for Spring Attack and the [[Duelist]]. | eitr=X:Merged into Dodge.
3 | Spring Attack | Move, attack and move on. A skirmisher\'s feat; it gives up your full attack, so precise strike carries the damage. | eitr=3:Needs only Dex 13, Dodge and BAB +4.
3 | Wind Stance | 20% concealment when you move more than 5 ft. | eitr=3:Needs Dex 15, Dodge and BAB +6.
3 | Lightning Stance | 50% concealment when you take two move actions or a withdraw. | eitr=3:Needs Dex 17, Wind Stance and BAB +11.
3 | Canny Tumble | Tumbling through a foe\'s space doesn\'t provoke, and a foe you tumble past is easier to hit (see its text). Needs Dodge, Mobility and Acrobatics 5 ranks. | eitr=3:Mobility is merged into Dodge. ASK YOUR GM.; ask={E}
3 | Bodyguard | Use an attack of opportunity to aid another for an adjacent ally\'s AC. Pairs with Combat Reflexes. |
3 | Great Fortitude | +2 Fortitude, your other weak save. |
3 | Toughness | +3 hit points, +1 per Hit Die past 3rd. You live in melee in light armor. |
3 | Improved Iron Will | Reroll a Will save once a day. |
3 | Quick Draw | Draw a weapon as a free action, and swashbuckler initiative draws it as you roll. Thrown builds need it. |
2 | In Harm's Way | Take the hit for an ally you protect with Bodyguard. |
2 | Lightning Reflexes | +2 Reflex, already your good save. |
2 | Acrobatic Steps | Move through 15 ft. of difficult terrain a round as normal terrain. Needs Dex 15 and Nimble Moves. |
1 | Nimble Moves | Ignore 5 ft. of difficult terrain. Only as a prerequisite. |
''', sort=True)

    c.h('Feints, intimidation and criticals')
    c.rated('feat', f'''
4 | Critical Focus | +4 to confirm critical hits. With weapon training\'s Improved Critical you threaten often; each confirmed crit returns panache. | eitr=4:Unchanged.
3 | Dazzling Display | Full-round action: demoralize every foe within 30 ft. that can see you. The [[Hidden South Lands Bravo]] gets it free. |
3 | Shatter Defenses | Shaken or frightened foes are flat-footed against you. Pairs with menacing swordplay. |
3 | Staggering Critical | Your crits stagger (Fort save negates). |
3 | Blinding Critical | Your crits blind permanently (Fort save to only be dazzled). |
3 | Sickening Critical | Your crits sicken for 1 minute. |
3 | Bleeding Critical | Your crits deal 2d6 bleed. |
3 | Critical Mastery | Two critical feats on every crit. Needs fighter 14 (swashbuckler 14) and two critical feats. | lvl=14
2 | Tiring Critical | Your crits fatigue. |
2 | Deadly Stroke | Standard action: double damage and 1 Con bleed against a stunned or flat-footed foe. A long chain (Greater Weapon Focus, Shatter Defenses). |
2 | Combat Expertise | –1 attack for +1 dodge AC, rising. Cha counts as Int 13 for you. A prerequisite more than a feat. | eitr=X:Removed. Defensive Stance gives the same trade free.
2 | Improved Feint | Feint as a move action. Superior feint and the stab deeds like a flat-footed foe. | eitr=3:Merged into Deft Maneuvers (Dex 13), which also gives +2 trip and disarm.
2 | Greater Feint | Feinted foes lose their Dex bonus for a full round. | eitr=3:Needs Deft Maneuvers, Dex 13 and BAB +6.
''', sort=True)

    c.h('Ranged, teamwork and other weapon styles')
    c.rated('feat', f'''
4 | Whip Mastery | No attacks of opportunity for whip attacks, lethal damage, and damage through armor. Essential for a [[Mysterious Avenger]]. Needs Weapon Focus (whip) and BAB +2. |
3 | Improved Whip Mastery | Threaten with your whip out to your reach plus 5 ft., and grab objects or swing. More parries and attacks of opportunity. |
3 | Point-Blank Shot | +1 attack and damage within 30 ft. For thrown daggers or an [[Arrow Champion]]\'s bow. | eitr=3:Needs Precise Shot first.
3 | Precise Shot | No –4 for shooting or throwing into melee. | eitr=4:No prerequisite.
3 | Rapid Shot | An extra ranged attack at –2 in a full attack. Works with thrown weapons. |
3 | Outflank | +4 flanking bonus with an ally who has it, and your crits give them an attack of opportunity. |
3 | Paired Opportunists | +4 on attacks of opportunity next to an ally with it, and you share provocations. |
3 | Shake It Off | +1 on saves per adjacent ally with the feat. A [[Guiding Blade]] shares it. |
3 | Hidden Dueling School Dueling Mastery | +2 initiative with the sword drawn and +2 shield AC with a Hidden Dueling School dueling sword alone in hand. Needs Quick Draw and Weapon Focus (Hidden Dueling School dueling sword). |
2 | Rapid Reload | Reload a one-handed firearm faster. For a [[Picaroon]] or [[Musketeer]]. |
2 | Greater Whip Mastery | Grapple with your whip. |
2 | Deadly Aim | –1 attack for +2 damage with ranged attacks. | eitr=X:Removed. Risky Strike covers it.
2 | Combat Stamina | Stamina points and a combat trick for each combat feat. | ask={ask["stamina"]}
''', sort=True)

    c.h('Feat plans, 1st to 20th')
    c.plans(PLAN_COLUMNS, [(lvl, list(cols)) for lvl, *cols in PLANS],
            note='Each plan is for a human (two feats at 1st); others move the 1st-level Grace feat to 3rd. Prerequisites are checked: Weapon '
                 'Specialization fighter 4; Greater Weapon Focus fighter 8; Greater Weapon Specialization fighter 12; Critical Mastery fighter 14 '
                 '(swashbuckler levels count); Critical Focus BAB +9; Staggering Critical BAB +13; Blinding Critical BAB +15; Spring Attack BAB +4 '
                 'with Dodge and Mobility; Wind Stance Dex 15 and BAB +6; Lightning Stance Dex 17 and BAB +11; In Harm\'s Way needs Bodyguard. '
                 '(B) marks a bonus combat feat. Under EitR, Fencing Grace loses its Weapon Finesse prerequisite, Dodge includes Mobility (take '
                 'Spring Attack at 5th), and Weapon Focus and Specialization cover all light blades.')

    c.h('Key feats by archetype')
    c.table(['Archetype', 'Take early', 'Skip'], [
        ['None (core)', '[[Weapon Focus]] and [[Fencing Grace]], [[Combat Reflexes]], [[Extra Panache]]', 'Improved Critical (weapon training)'],
        ['[[Inspired Blade]]', '[[Fencing Grace]] (Weapon Focus is free), [[Extra Panache]], [[Critical Focus]]', 'Any non-rapier weapon feat'],
        ['[[Whirling Dervish]]', '[[Weapon Focus]] (scimitar), [[Combat Reflexes]], [[Dodge]]', 'Dervish Dance (free at 4th), Slashing Grace'],
        ['[[Mysterious Avenger]]', '[[Slashing Grace]] (whip), [[Whip Mastery]], [[Improved Whip Mastery]], [[Improved Critical]]',
         'Buckler feats (no proficiency)'],
        ['[[Flying Blade]]', '[[Quick Draw]], [[Point-Blank Shot]], [[Rapid Shot]], [[Precise Shot]]', 'Fencing Grace (melee only)'],
        ['[[Courser]]', '[[Fencing Grace]], [[Wind Stance]], [[Lightning Stance]]', 'Dodge, Mobility, Spring Attack (free or not needed)'],
        ['[[Hidden South Lands Bravo]]', '[[Slashing Grace]] (Hidden Dueling School dueling sword), [[Quick Draw]], [[Hidden Dueling School Dueling Mastery]], [[Shatter Defenses]]',
         'Dazzling Display (free at 3rd)'],
        ['[[Guiding Blade]]', 'Teamwork feats the party can use: [[Outflank]], [[Paired Opportunists]], [[Shake It Off]]',
         'Fighter-level feats (no bonus feats)'],
        ['[[Mouser]]', '[[Combat Expertise]], [[Improved Dirty Trick]], [[Greater Dirty Trick]]', 'Bodyguard (no parry)'],
        ['[[Picaroon]]', '[[Rapid Reload]], [[Point-Blank Shot]], [[Improved Two-Weapon Fighting]]', 'Two-Weapon Fighting (free), the Grace feats'],
        ['[[Arrow Champion]]', '[[Point-Blank Shot]], [[Precise Shot]], [[Rapid Shot]], [[Manyshot]], [[Quick Draw]]', 'Improved Critical for the rapier'],
        ['[[Noble Fencer]]', '[[Persuasive]], [[Enrage Opponent]], [[Iron Will]] (no charmed life)', 'Dodging panache feats (Musketeer\'s Sidestep)'],
        ['[[Musketeer]]', '[[Point-Blank Shot]], [[Precise Shot]], [[Deadly Aim]] (Rapid Reload and Gunsmithing are free)', 'Dodging panache feats'],
    ], [0.2, 0.52, 0.28], small=True)
