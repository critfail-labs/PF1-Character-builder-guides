"""Oracle tome: feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (featb.py). EitR notes come from The Elephant in the
Room feat list (data/eitr.json).
"""

PLAN_COLUMNS = ['Caster or healer', 'Charisma-AC caster', 'Battle oracle (two-handed)']
PLANS = [
    ('1', 'Extend Spell · Expanded Arcana (human)', 'Improved Initiative · Expanded Arcana (human)', 'Extend Spell · Toughness (human)'),
    ('3', 'Extra Revelation', 'Extra Revelation', 'Power Attack'),
    ('5', 'Expanded Arcana', 'Spell Focus (enchantment)', 'Furious Focus'),
    ('7', 'Reach Spell', 'Persistent Spell', 'Improved Initiative'),
    ('9', 'Quicken Spell', 'Quicken Spell', 'Quicken Spell'),
    ('11', 'Divine Interference', 'Divine Interference', 'Extra Revelation'),
    ('13', 'Extra Revelation', 'Greater Spell Focus (enchantment)', 'Critical Focus'),
    ('15', 'Expanded Arcana', 'Expanded Arcana', 'Divine Interference'),
    ('17', 'Toughness', 'Toughness', 'Iron Will'),
    ('19', 'Iron Will', 'Extra Revelation', 'Staggering Critical'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Casting, revelation, channel, summoning and melee feats; then feat plans to 20th', key='feats')
    c.bottom('Two feats are made for the oracle: [[Extra Revelation]] (another pick from your mystery, as often as you like) and [[Expanded '
             'Arcana]] (one more spell known, or two of lower levels). Take one of them at most levels until your build is complete. Then the '
             'caster staples: [[Extend Spell]], [[Quicken Spell]] and [[Divine Interference]] at 11th. A battle oracle adds [[Power Attack]] and '
             '[[Furious Focus]].')
    c.p('Lvl is the earliest oracle level at which a single-classed oracle can take the feat. Metamagic on a spontaneous spell makes it a '
        'full-round action, except [[Quicken Spell]].', 'small')
    c.rated('feat', f'''
5 | Extra Revelation | One more revelation from your mystery. Take it again for each revelation your build wants: a second armor or AC revelation, wings, a companion. | lvl=1
5 | Expanded Arcana | One more spell known from the cleric list, or two at least one level below your highest. The fix for few spells known. | lvl=1
5 | Quicken Spell | Cast a spell as a swift action for four levels higher: a buff and a second spell in one round. The one metamagic that doesn\'t make a spontaneous spell a full-round action. | lvl=1
4 | Extend Spell | Doubles minute-per-level buffs. With a spontaneous caster the full-round casting time hurts, so use it before a fight or get an extend rod. | lvl=1
4 | Divine Interference | Immediate action: spend an unused spell slot to make a foe reroll a hit on an ally, at a penalty equal to the slot\'s level. Caster level 10th. | lvl=11
4 | Improved Initiative | +4 initiative. Controllers and buffers want to act first. | lvl=1
3 | Spell Focus | +1 DC for one school: enchantment for [[Command]] and [[Hold Person]], conjuration for summoners, illusion for a heavens oracle\'s patterns. | lvl=1
3 | Greater Spell Focus | +1 more in the same school. | lvl=1
3 | Persistent Spell | A foe that saves must save again. Strong on [[Hold Person]] and other save-or-lose spells. | lvl=1
3 | Reach Spell | Cast touch spells at close range: cures and [[Breath of Life]] from safety. | lvl=1
3 | Selective Spell | Leave allies out of an instantaneous area spell. Spellcraft 10 ranks. | lvl=10
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. | lvl=1
3 | Combat Casting | +4 to cast defensively. Useful for a front-line oracle. | lvl=1
3 | Spell Penetration | +2 to beat spell resistance; Greater Spell Penetration adds +2 more. | lvl=1
3 | Iron Will | +2 Will. Good Will already, but Will saves end games. | lvl=1
3 | Lightning Reflexes | +2 Reflex, a bad save, unless your mystery gives Charisma to Reflex. | lvl=1
3 | Great Fortitude | +2 Fortitude, a bad save. | lvl=1
3 | Eldritch Heritage | A sorcerer bloodline\'s 1st-level power, using Charisma. Cha 13, Skill Focus in the bloodline\'s skill, character level 3rd. | lvl=3
3 | Spell Perfection | Free metamagic and doubled feat bonuses on one spell. Spellcraft 15 ranks and three metamagic feats. | lvl=15
2 | Dazing Spell | Damage spells daze. For a blaster with arcane bonus spells (flame, heavens). | lvl=1
2 | Heighten Spell | Raise a spell\'s level for its DC. Spontaneous casters can heighten on the fly. | lvl=1
2 | Leadership | A cohort and followers. Character level 7th. | lvl=7; ask={ask["leadership"]}
2 | Craft Wondrous Item | Make your own gear at half cost. | lvl=3; ask={ask["crafting"]}
2 | Craft Wand | Make your own wands of cure light wounds and lesser restoration. | lvl=5; ask={ask["crafting"]}
''', title='Casting, revelation and general feats')
    c.rated('feat', '''
4 | Selective Channeling | Leave up to your Cha modifier in creatures out of your channel. Cha 13 and channel energy (the life mystery\'s channel revelation). | lvl=1
3 | Extra Channel | Two more channels a day. | lvl=1
3 | Improved Channel | +2 on your channel\'s DC. | lvl=1
3 | Quick Channel | Channel as a move action for two uses. Knowledge (religion) 5 ranks. | lvl=5
3 | Channeled Revival | Spend three channels to raise a creature dead for a round or less. Channel 6d6 (11th for a life oracle). | lvl=11
''', title='Channel feats (life oracle)')
    c.rated('feat', '''
4 | Augment Summoning | +4 Str and Con for your summons. Spell Focus (conjuration) first. | lvl=1
3 | Superior Summoning | One more creature each time you summon more than one. Caster level 3rd. | lvl=3
3 | Boon Companion | Your companion counts as four levels higher, up to your character level. Useless for a single-classed nature or lunar oracle, whose companion already uses full level; for a multiclassed one it closes the gap. | lvl=1
''', title='Summoning and companion feats')
    c.rated('feat', f'''
5 | Power Attack | –1 attack for +2 damage (+3 two-handed), growing every 4 BAB. Every battle oracle. Str 13 and BAB +1. | lvl=3; eitr=X:Removed. Risky Strike gives the same numbers free from BAB +1.
4 | Furious Focus | No Power Attack penalty on your first attack each turn with a two-handed weapon. | lvl=3; eitr=3:Still names Power Attack. Agree it applies to Risky Strike.
4 | Weapon Focus | +1 attack with one weapon. Battle\'s weapon mastery gives it free. BAB +1. | lvl=3; eitr=5:Needs BAB +1 and covers a whole fighter weapon group.
4 | Armor Proficiency, Heavy | Full plate, if your mystery has no skill at arms. Or buy mithral full plate (counts as medium for movement only). | lvl=1
3 | Critical Focus | +4 to confirm critical hits. BAB +9. | lvl=13
3 | Staggering Critical | A confirmed crit staggers. Critical Focus, BAB +13. | lvl=19
3 | Combat Reflexes | More attacks of opportunity; with a reach weapon. Needed for Bodyguard. | lvl=1
3 | Bodyguard | Use an attack of opportunity to aid another on an adjacent ally\'s AC. Succor\'s perfect aid gives it free. Combat Reflexes. | lvl=1
3 | Mounted Combat | Ride check to negate a hit on your mount: for a nature oracle on a bonded mount. Ride 1 rank. Ride-By Attack and Spirited Charge follow. | lvl=1
3 | Shield Focus | +1 shield AC. BAB +1. | lvl=3
2 | Dodge | +1 dodge AC. Waves\' fluid nature gives it free at 5th. Dex 13. | lvl=1
2 | Improved Unarmed Strike | Ascetic\'s martial disciple gives it free. | lvl=1
2 | Arcane Strike | Not for oracles: it needs arcane spells. |
''', title='Melee feats')
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Power Attack needs Str 13 and BAB +1, which an oracle reaches at 2nd. A battle '
                 'oracle with weapon mastery has Weapon Focus free, and Improved Critical at 8th. Check every prerequisite against your own '
                 'scores: Selective Spell needs Spellcraft 10 ranks, and Critical Focus BAB +9 (13th for an oracle).')
