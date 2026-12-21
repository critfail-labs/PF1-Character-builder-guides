"""Shaman tome: feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref. EitR notes come from The Elephant in the Room feat list.
A shaman's BAB reaches +1 at 2nd, +6 at 8th, +8 at 11th, +9 at 12th and +13 at 18th.
"""

PLAN_COLUMNS = ['Hexer and controller', 'Battle shaman (two-handed)', 'Life healer (channel)']
PLANS = [
    ('1', 'Extend Spell · Improved Initiative (human)', 'Extend Spell · Combat Reflexes (human)', 'Selective Channeling · Extend Spell (human)'),
    ('3', 'Accursed Hex', 'Power Attack', 'Reach Spell'),
    ('5', 'Extra Hex', 'Furious Focus', 'Quick Channel'),
    ('7', 'Spell Focus (enchantment)', 'Accursed Hex', 'Extra Channel'),
    ('9', 'Quicken Spell', 'Quicken Spell', 'Quicken Spell'),
    ('11', 'Extra Hex', 'Improved Critical', 'Channeled Revival'),
    ('13', 'Persistent Spell', 'Extra Hex', 'Extra Hex'),
    ('15', 'Greater Spell Focus (enchantment)', 'Critical Focus', 'Selective Spell'),
    ('17', 'Extra Hex', 'Toughness', 'Accursed Hex'),
    ('19', 'Spell Perfection', 'Staggering Critical', 'Divine Interference'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Hex, casting, spirit animal, channel, summoning and melee feats; then feat plans to 20th', key='feats')
    c.bottom('Hexes are the shaman\'s cheapest power, so [[Extra Hex]] and [[Accursed Hex]] come first for most builds. Then [[Extend Spell]] for '
             'long buffs, [[Quicken Spell]] at 9th and [[Divine Interference]] at 10th. A Life shaman adds the channel feats; a battle shaman takes '
             '[[Power Attack]] at 3rd. [[Split Hex]] is a witch-only feat (witch level 10th), so a shaman can\'t take it.')
    c.p('Lvl is the earliest shaman level at which a single-classed shaman can take the feat. Hex feats need the hex class feature, which arrives at 2nd.',
        'small')
    c.rated('feat', f'''
5 | Extra Hex | One more hex from your main spirit or the general list (not from a wandering spirit). Take it more than once. | lvl=2
5 | Accursed Hex | When a target saves against a once-a-day hex, try it again before the end of your next turn. Doubles your misfortune, slumber and bone lock odds. | lvl=2
4 | Flexible Hex | Once a day, swap your wandering hex as a swift action for another hex of your current wandering spirit (either one from 12th). | lvl=6
3 | Amplified Hex | Spend a spell slot (1st level, then 2nd, and so on each use) for +1 DC, +30 ft. range or +1 round on a hex. | lvl=2
3 | Spirit Talker | Once a day, 10 minutes of communing gives you one hex of any spirit for an hour. Shaman level 6th. | lvl=6
2 | Hex Strike | Deliver a single-target hex with an unarmed strike as a swift action. Needs Improved Unarmed Strike; for a Mammoth shaman. | lvl=2
2 | Ritual Hex | An occult ritual that borrows a hex for a while. Knowledge (arcana) and (history) 4 ranks. The True Silvered Throne gets it free. | lvl=4
''', title='Hex feats')
    c.rated('feat', f'''
5 | Extend Spell | Doubles minute-per-level durations: [[Bless]], [[Aid]], [[Barkskin]], [[Magic Vestment]] last two fights. | lvl=1
5 | Quicken Spell | A spell as a swift action, four levels higher: a hex and a spell in one round. | lvl=1
4 | Divine Interference | Immediate action: sacrifice a prepared spell to make a foe reroll a hit on an ally, at a penalty equal to the spell\'s level. Caster level 10th. | lvl=10
4 | Improved Initiative | +4 initiative. Hex before the enemy moves. | lvl=1
4 | Spell Focus | +1 DC in one school: enchantment ([[Hold Person]], [[Confusion]]) for most shamans, necromancy for Bones, conjuration for summoners. | lvl=1
3 | Persistent Spell | A foe who saves must save again: [[Hold Person]], [[Feeblemind]]. | lvl=1
3 | Greater Spell Focus | +1 more DC in the same school. | lvl=1
3 | Selective Spell | Leave Wis-modifier targets out of an instantaneous area spell. Spellcraft 10 ranks. | lvl=10
3 | Reach Spell | Cast touch spells at close range: cures and [[Breath of Life]] without walking into melee. | lvl=1
3 | Spell Perfection | Double feat bonuses on one spell and a free metamagic on it. Spellcraft 15 ranks and three metamagic feats. | lvl=15
3 | Toughness | +3 hit points, +1 per Hit Die past 3. | lvl=1
3 | Combat Casting | +4 to cast defensively. | lvl=1
3 | Spell Penetration | +2 against spell resistance. | lvl=1
2 | Craft Wondrous Item | Make your gear at half cost. The Fetish hex gives it free. | lvl=3; ask={ask["crafting"]}
2 | Craft Wand | Wands of [[Cure Light Wounds]] with Enhanced Cures. | lvl=5; ask={ask["crafting"]}
2 | Iron Will | +2 Will on your one good save. | lvl=1
''', title='Casting and general feats')
    c.rated('feat', f'''
4 | Improved Familiar | An improved familiar as your spirit animal when you could gain a new one. Level 5th or 7th by creature, counting your shaman level (official FAQ); see [[ch:spirit-animal]]. | lvl=5
3 | Unfettered Familiar | Once a day, deliver a touch spell through your spirit animal within 30 ft. without contact. Caster level 5th. | lvl=5
3 | Spirit's Gift | Once a day, give your spirit animal another spirit's spirit animal ability for a minute per level. | lvl=1
2 | Evolved Familiar | A 1-point eidolon evolution for your spirit animal. Int 13 and Cha 13. | lvl=1
2 | Familiar Spell | Your spirit animal stores one of your prepared spells to cast later. | lvl=1
''', title='Spirit animal feats')
    c.rated('feat', f'''
4 | Selective Channeling | Leave up to your Wis modifier in creatures out of a channel. Cha 13. The Life spirit's channel (1 + Cha a day) counts as channel energy. | lvl=1
4 | Quick Channel | Channel as a move action for two uses. Knowledge (religion) 5 ranks. | lvl=5
3 | Extra Channel | Two more channels a day: with Cha 14 that doubles your uses. | lvl=1
3 | Channeled Revival | Spend three channels to raise a creature dead for less than a round. Channel 6d6 (11th). | lvl=11
3 | Reviving Channel | A channel heals more on dying creatures. Channel 3d6 (5th). | lvl=5
2 | Improved Channel | +2 on channel DCs against undead. | lvl=1
''', title='Channel feats (Life spirit, Witch Doctor, Spirit Warden)')
    c.rated('feat', f'''
4 | Augment Summoning | +4 Str and Con for summoned creatures. Spell Focus (conjuration) first. With the Nature spirit\'s friend to animals. | lvl=1
3 | Superior Summoning | One more creature when you summon several. Caster level 3rd. | lvl=3
3 | Undead Master | Control more undead with animate dead and command them longer. Spell Focus (necromancy). For the Bones spirit. | lvl=5
''', title='Summoning and necromancy feats')
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Str 13 and BAB +1. | lvl=3; eitr=X:Removed. Risky Strike gives the same numbers free from BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=3; eitr=3:Still names Power Attack. Agree it applies to Risky Strike.
4 | Combat Reflexes | More attacks of opportunity. With a reach weapon and the battle master hex. | lvl=1
3 | Weapon Focus | +1 attack with one weapon. BAB +1. | lvl=3; eitr=4:Needs BAB +1 and covers a whole fighter weapon group.
3 | Improved Critical | Doubles the threat range. BAB +8. | lvl=11
3 | Critical Focus | +4 to confirm critical hits. BAB +9. | lvl=12
3 | Armor Proficiency, Heavy | Full plate for a battle shaman, or buy mithral full plate. | lvl=1
2 | Staggering Critical | A confirmed crit staggers. BAB +13. | lvl=18
2 | Improved Unarmed Strike | For Hex Strike and the Mammoth spirit\'s smash. | lvl=1
1 | Arcane Strike | Not for shamans: it needs arcane spells. |
''', title='Melee feats')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Hex feats need the hex class feature (2nd), so none sits at 1st. Power Attack '
                 'needs BAB +1 (2nd). Selective Channeling needs Cha 13, Quick Channel needs Knowledge (religion) 5 ranks, Selective Spell needs '
                 'Spellcraft 10 ranks and Spell Perfection needs Spellcraft 15 ranks and three metamagic feats.')
