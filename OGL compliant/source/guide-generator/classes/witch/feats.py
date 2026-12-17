"""Witch tome: feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. EitR notes come from The Elephant in the Room feat list.
A witch's BAB is 1/2: +1 at 2nd, +2 at 4th, +3 at 6th, +4 at 8th, +5 at 10th, +6 at 12th, +7 at 14th, +8 at 16th, +9 at 18th.
The hex class feature arrives at 1st, so hex feats can be taken at 1st.
"""

PLAN_COLUMNS = ['Hexer (slumber and misfortune)', 'Controller (conjuration)', 'Healer']
PLANS = [
    ('1', 'Accursed Hex · Improved Initiative (human)', 'Spell Focus (conjuration) · Accursed Hex (human)', 'Extend Spell · Reach Spell (human)'),
    ('3', 'Extra Hex', 'Improved Initiative', 'Accursed Hex'),
    ('5', 'Extend Spell', 'Extend Spell', 'Craft Wand'),
    ('7', 'Spell Focus (enchantment)', 'Persistent Spell', 'Improved Familiar'),
    ('9', 'Extra Hex', 'Quicken Spell', 'Quicken Spell'),
    ('11', 'Split Hex', 'Split Hex', 'Split Hex'),
    ('13', 'Quicken Spell', 'Greater Spell Focus (conjuration)', 'Extra Hex'),
    ('15', 'Greater Spell Focus (enchantment)', 'Dazing Spell', 'Selective Spell'),
    ('17', 'Persistent Spell', 'Extra Hex', 'Extra Hex'),
    ('19', 'Split Major Hex', 'Spell Perfection', 'Toughness'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Hex, casting, familiar and melee feats; then feat plans to 20th', key='feats')
    c.bottom('Hexes are the witch\'s cheapest power, so [[Accursed Hex]] and [[Extra Hex]] come first, and [[Split Hex]] the moment you reach '
             '10th (take it at 11th). Then [[Extend Spell]] and [[Quicken Spell]], [[Spell Focus]] in your main school, and [[Persistent '
             'Spell]] for your save-or-lose spells. A witch has 1/2 BAB: combat feats that need BAB arrive late, so leave them to the '
             '[[White-Haired Witch]].')
    c.p('Lvl is the earliest witch level at which a single-classed witch can take the feat. Feats come at odd levels (plus the human bonus feat '
        'at 1st), so a feat that needs BAB +1 (witch 2nd) is first taken at 3rd.', 'small')
    c.rated('feat', f'''
5 | Accursed Hex | When a target saves against a once-a-day hex, try it again before the end of your next turn. Doubles your slumber, misfortune and agony odds. | lvl=1
5 | Extra Hex | One more hex. Take it again and again; the best value feat a witch has. | lvl=1
5 | Split Hex | A single-target hex (not major or grand) also hits a second creature within 30 ft. of the first. Witch level 10th. | lvl=10
4 | Split Major Hex | The same for major hexes (not grand). Caster level 18th. | lvl=18
3 | Amplified Hex | Spend a spell slot (1st level, then 2nd, and so on each use that day) for +1 DC, +30 ft. range or +1 round on a hex. | lvl=1
3 | Spell Hex | A 1st-level witch spell becomes a hex usable three times a day with your hex DC ([[Ill Omen]], [[Sleep]]). Needs the major hex feature. | lvl=10
3 | Witch Knife | A masterwork or magic dagger as a focus: +1 DC on all your patron spells. Witch only. | lvl=1
3 | Night Sky Hex | +2 DC on one single-target hex under the night sky. Moon, Stars or Winter patron. | lvl=1
3 | Spirit Talker | Once a day, 10 minutes of communing gives you one shaman spirit hex for an hour. Witch level 6th. | lvl=6
2 | Wild Growth Hex | One single-target hex also covers the target's square in thorny difficult terrain. Summer, Thorns or Woodlands patron. | lvl=1
2 | Ritual Hex | An occult ritual that borrows a hex you don't know for a while. Knowledge (arcana) and (history) 4 ranks. | lvl=4
2 | Hex Strike | Deliver a single-target hex with an unarmed strike as a swift action. Needs Improved Unarmed Strike. | lvl=1; eitr=2:Improved Unarmed Strike becomes Unarmed Combatant: agree it still qualifies.
1 | Malicious Eye | Add your halfling jinx to evil eye. Needs the Halfling Jinx trait. | lvl=1
1 | Seeds of Doubt | Hexed creatures must save against divine spells, even helpful ones. Needs Divine Defiance. | lvl=1
''', title='Hex feats')
    c.rated('feat', f'''
5 | Extend Spell | Doubles minute-per-level durations: [[Mage Armor]], [[Heroism]], [[False Life]] and patron buffs last all day or two fights. | lvl=1
5 | Quicken Spell | A spell as a swift action, four levels higher: a hex and a spell in one round. | lvl=1
4 | Persistent Spell | A foe who saves must save again: [[Hold Person]], [[Baleful Polymorph]], [[Feeblemind]]. Two levels higher. | lvl=1
4 | Improved Initiative | +4 initiative. Hex before the enemy moves. | lvl=1
4 | Spell Focus | +1 DC in one school: enchantment ([[Hold Person]], [[Suggestion]]), conjuration ([[Stinking Cloud]], [[Glitterdust]]) or necromancy. | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Dazing Spell | A damaging spell dazes for rounds equal to its level. Three levels higher. For a blaster. | lvl=1
3 | Reach Spell | Touch spells at close range: cures and [[Bestow Curse]] without walking up. | lvl=1
3 | Selective Spell | Leave Int-modifier targets out of an instantaneous area spell. Spellcraft 10 ranks. | lvl=10
3 | Spell Perfection | Double feat bonuses on one spell and a free metamagic on it. Spellcraft 15 ranks and three metamagic feats. | lvl=15
3 | Toughness | +3 hit points, +1 per Hit Die past 3. Worth it on a d6. | lvl=1
3 | Combat Casting | +4 to cast defensively. Your hexes reach only 30 ft., so you are often threatened. | lvl=1
3 | Spell Penetration | +2 against spell resistance. | lvl=1
3 | Augment Summoning | +4 Str and Con for summoned creatures. Spell Focus (conjuration) first. | lvl=1
2 | Craft Wondrous Item | Make your gear at half cost. | lvl=3; ask={ask["crafting"]}
2 | Craft Wand | Wands of [[Cure Light Wounds]] and your best low spells. | lvl=5; ask={ask["crafting"]}
2 | Brew Potion | The [[Cauldron]] hex gives it free from 1st. | lvl=3; ask={ask["crafting"]}
2 | Iron Will | +2 Will on your one good save. | lvl=1
''', title='Casting and general feats')
    c.rated('feat', f'''
4 | Improved Familiar | An improved familiar when you could gain a new familiar; level 5th or 7th by creature, counting your witch level. See [[ch:familiar]]. | lvl=7
3 | Unfettered Familiar | Once a day, your familiar delivers a touch spell within 30 ft. without contact (more and farther each time you take it). Caster level 5th. | lvl=5
3 | Familiar Spell | Your familiar holds one of your prepared spells and casts it later. It must be able to speak for verbal spells. | lvl=1
2 | Evolved Familiar | A 1-point eidolon evolution for your familiar. Int 13 and Cha 13. | lvl=1
2 | Familiar Focus | A familiar feat: +1 caster level on your harmless spells on it. | lvl=1
2 | Far-Roaming Familiar | Your empathic link works at any distance. Int 13. | lvl=1
''', title='Familiar feats')
    c.page_break()
    c.rated('feat', f'''
4 | Weapon Finesse | Dex to hit with light weapons and natural weapons. For the [[White-Haired Witch]], official FAQ says the hair still uses Strength to hit, so this is how Dex can replace it. | lvl=1; eitr=X:Removed. Finesse weapons and natural attacks use Dex to hit with no feat.
3 | Weapon Focus | +1 attack with one weapon: Weapon Focus (hair) for the White-Haired Witch. BAB +1. | eitr=3:Covers a whole weapon group.
3 | Combat Reflexes | More attacks of opportunity with a 10-ft. or longer reach hair. | lvl=1
3 | Improved Grapple | +2 to grapple and no attack of opportunity. Dex 13 and Improved Unarmed Strike. The hair grapples with Int anyway. | lvl=1; eitr=X:Merged into Unarmed Combatant.
3 | Power Attack | –1 attack for +2 damage, growing every 4 BAB. Str 13 and BAB +1. | eitr=X:Removed. Risky Strike gives the same numbers free from BAB +1.
2 | Improved Unarmed Strike | For Hex Strike and Improved Grapple. | lvl=1; eitr=X:Becomes Unarmed Combatant, which includes Improved Grapple.
2 | Dodge | +1 dodge AC. | lvl=1; eitr=2:Merged with Mobility.
1 | Arcane Strike | Witch spells are arcane, so you qualify, but your BAB makes it a poor pick outside the Cartomancer. | lvl=1
''', title='Melee feats (White-Haired Witch)')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Split Hex needs witch level 10th, so it sits at 11th; Split Major Hex needs '
                 'caster level 18th (19th); Selective Spell needs Spellcraft 10 ranks and Spell Perfection Spellcraft 15 ranks and three '
                 'metamagic feats. Improved Familiar opens the 7th-level familiars at 7th.')
