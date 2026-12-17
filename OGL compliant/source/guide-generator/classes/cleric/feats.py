"""Cleric tome: feats by role, and feat plans 1 to 20. Channel feats are rated in channel.py.

Prerequisites and benefits were checked against each feat's text in builder-ref. EitR notes come from The Elephant in the Room feat list.
"""

PLAN_COLUMNS = ['Caster and buffer', 'Battle priest (two-handed)', 'Channel healer']
PLANS = [
    ('1', 'Extend Spell · Improved Initiative (human)', 'Extend Spell · Improved Initiative (human)', 'Selective Channeling · Extra Channel (human)'),
    ('3', 'Spell Focus (enchantment)', 'Power Attack', 'Improved Channel'),
    ('5', 'Toughness', 'Furious Focus', 'Quick Channel'),
    ('7', 'Reach Spell', 'Martial Focus or Divine Fighting Technique', 'Reviving Channel'),
    ('9', 'Quicken Spell', 'Quicken Spell', 'Extend Spell'),
    ('11', 'Divine Interference', 'Improved Critical', 'Channeled Revival'),
    ('13', 'Selective Spell', 'Critical Focus', 'Quicken Spell'),
    ('15', 'Persistent Spell', 'Divine Interference', 'Divine Interference'),
    ('17', 'Spell Perfection', 'Toughness', 'Extra Channel'),
    ('19', 'Greater Spell Focus (enchantment)', 'Staggering Critical', 'Iron Will'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Casting, faith, summoning, necromancy and melee feats; then feat plans to 20th', key='feats')
    c.bottom('A cleric gets only the ten normal feats (eleven for a human). Take [[Extend Spell]] early, [[Quicken Spell]] when you have 5th-level '
             'slots to spare, and [[Divine Interference]] at 11th. Then follow your role: [[Selective Channeling]] for a channeler, [[Augment '
             'Summoning]] for a summoner, [[Power Attack]] for a battle priest. Most channel feats only pay off if you build around channel energy.')
    c.p('Lvl is the earliest cleric level at which a single-classed cleric can take the feat. Channel feats are in [[ch:channel]].', 'small')
    c.rated('feat', f'''
5 | Extend Spell | Doubles the duration of minute-per-level buffs (Bless, Prayer, Divine Power) so they cover two fights. An extend rod does it without the higher slot. | lvl=1
5 | Quicken Spell | Cast a spell as a swift action for four levels higher: a buff and an attack spell in one round. | lvl=1
4 | Divine Interference | Immediate action: sacrifice a prepared spell to make a foe reroll a hit on an ally, at a penalty equal to the spell\'s level. Caster level 10th. | lvl=11
4 | Improved Initiative | +4 initiative. Buffers want to act before the enemy. | lvl=1
4 | Selective Spell | Leave up to your Wis modifier in targets out of an instantaneous area spell such as flame strike. Spellcraft 10 ranks. | lvl=10
3 | Persistent Spell | A foe that saves must save again. Good on hold person or chains of light. | lvl=1
3 | Spell Focus | +1 DC for one school: enchantment (command, hold person), conjuration for Augment Summoning, or necromancy for Undead Master. | lvl=1
3 | Greater Spell Focus | +1 more. | lvl=1
3 | Spell Perfection | Double the bonuses of feats on one spell, and one free metamagic on it. Spellcraft 15 ranks and three metamagic feats. | lvl=15
3 | Reach Spell | Cast touch spells at close range. One level higher per step. Strong on [[Breath of Life]] and cures. | lvl=1
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Deific Obedience | A daily ritual for a bonus, then your deity\'s boons at 12, 16 and 20 Hit Dice. Knowledge (religion) 3 ranks. | lvl=3; ask={ask["obedience"]}
3 | Combat Casting | +4 to cast defensively. Useful for a front-line caster. | lvl=1
3 | Spell Penetration | +2 to beat spell resistance; Greater Spell Penetration adds +2 more. | lvl=1
3 | Fey Foundling | 1st level only. +2 hit points per die of magical healing you receive, and +2 on saves against death effects. [3.5e-era, reprinted] | lvl=1; ask={ask["old"]}
2 | Dazing Spell | Damage spells daze on a failed save. Clerics have few damage spells, so it rarely fits. | lvl=1
2 | Heighten Spell | Prepare a spell at a higher level for a better DC. | lvl=1
2 | Iron Will | +2 Will. You already have a good Will save. | lvl=1
2 | Leadership | A cohort and followers. Character level 7th. | lvl=7; ask={ask["leadership"]}
2 | Craft Wondrous Item | Make your own gear at half cost. | lvl=3; ask={ask["crafting"]}
2 | Craft Wand | Make your own wands of cure light wounds and lesser restoration. | lvl=5; ask={ask["crafting"]}
1 | Scribe Scroll | Clerics prepare from the whole list, so scrolls matter less than for a wizard. | lvl=1; ask={ask["crafting"]}
''', title='Casting and general feats')
    c.rated('feat', f'''
5 | Augment Summoning | +4 Str and Con for your summons. Spell Focus (conjuration) first. The Herald Caller gets it free at 4th. | lvl=1
4 | Superior Summoning | One more creature each time you summon more than one. Caster level 3rd. | lvl=3
4 | Sacred Summons | Summon monster as a standard action if the creature matches your aura\'s alignment. The best cleric summoning feat. | lvl=1
3 | Evolved Summoned Monster | Each summon gains a 1-point eidolon evolution. Needs Augment Summoning. | lvl=3
3 | Expanded Summon Monster | Add two creatures to each summon monster list, 1st to 9th. | lvl=1
''', title='Summoning feats')
    c.rated('feat', f'''
4 | Undead Master | Animate dead and Command Undead count you as four levels higher for Hit Dice controlled, and command undead lasts twice as long. Spell Focus (necromancy). | lvl=1
3 | Skeleton Summoner | Add a human skeleton to summon monster I and a skeletal champion to summon monster III. Spell Focus (necromancy). | lvl=1
''', title='Necromancy feats')
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Every Strength build. Str 13 and BAB +1. | lvl=3; eitr=X:Removed. Risky Strike gives the same numbers free from BAB +1.
4 | Weapon Focus | +1 attack with one weapon. Needed for many style feats. BAB +1. | lvl=3; eitr=5:Needs BAB +1 and covers a whole fighter weapon group.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=3; eitr=3:Still names Power Attack. Agree it applies to Risky Strike.
4 | Armor Proficiency, Heavy | Full plate for a battle cleric. Or buy mithral full plate (counts as medium). | lvl=1
3 | Divine Fighting Technique | Your deity\'s fighting technique, if your deity has one. Several are strong for their weapon. | lvl=1; ask={ask["deity"]}
3 | Improved Critical | Doubles the threat range. BAB +8. | lvl=11
3 | Shield Focus | +1 shield AC. For Shield of the Faith. BAB +1. | lvl=3
3 | Combat Reflexes | More attacks of opportunity; good with a reach weapon. | lvl=1
3 | Critical Focus | +4 to confirm critical hits. BAB +9. | lvl=13
2 | Staggering Critical | A confirmed crit staggers for 1d4+1 rounds (Fort for 1). BAB +13. | lvl=19
2 | Martial Focus | +1 damage with every weapon in a fighter weapon group. BAB +5. | lvl=7
2 | Arcane Strike | Not for clerics: it needs arcane spells. |
''', title='Melee feats')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Power Attack, Weapon Focus and Shield Focus need BAB +1, which a cleric reaches at 2nd. Check every prerequisite against your '
                 'own scores: Selective Channeling needs Cha 13, Quick Channel needs Knowledge (religion) 5 ranks, and Selective Spell needs '
                 'Spellcraft 10 ranks.')
