"""Mythic Player's Guide: mythic feats, mythic spells, legendary items and mythic flaws."""
from classes.common import mythic_feat_rows
from classes.common import mythic_rules as R
from guidegen.extra import mythic

POWER_FEATS = ['Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge', 'Maximize Surge',
               'Marked for Glory', 'Mythic Companion', 'Mythic Spell Lore', 'Mythic Iron Will', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes',
               'Mythic Improved Initiative', 'Mythic Toughness']


def feats(g, ask):
    c = g.chapter('Mythic Feats', 'How they work, the feats that change mythic itself, and the best first pick for each role', key='feats')
    c.p(f'Every mythic feat in the reference files ({len(mythic.feats())} of them) is rated in the **Mythic Feat Guide**. Here are the rules, the feats '
        'every path considers, and where to start.', 'small')
    c.bullets([
        'You get a mythic feat slot at tiers **1, 3, 5, 7 and 9**. It can take a mythic feat or a normal feat (you must qualify).',
        'Mythic feats can be taken **only** in those slots, or through an ability that grants one ([[Extra Mythic Feat]]), never with normal feat slots or class bonus feats.',
        'Most need the normal feat of the same name and make it far stronger. If you have nothing to upgrade yet, you may wait and take the mythic feat at '
        'your next tier or level.',
        'A bonus based on a fraction of your tier (such as +1 per 3 tiers) is always at least 1.',
        'If you stop being mythic you keep the feats but lose their benefits until you are mythic again.',
        f'If your table uses The Elephant in the Room, several base feats are removed or merged: agree how their mythic feats are reached (Ask Your GM #{ask["eitr"]}).',
    ])
    c.h('Feats every path considers')
    c.rated('mythic', mythic_feat_rows.lines(ask['eitr'], POWER_FEATS), sort=True)
    c.h('The best first mythic feat for each role')
    c.table(['Role', 'Usual paths', 'First pick', 'Then'], [
        ['Two-handed or one-handed melee', 'Champion, guardian', '[[mythic:Mythic Power Attack|Mythic Power Attack]]', '[[mythic:Mythic Weapon Focus|Mythic Weapon Focus]], [[mythic:Mythic Improved Critical|Mythic Improved Critical]]'],
        ['Dex melee', 'Champion, trickster', '[[mythic:Mythic Weapon Finesse|Mythic Weapon Finesse]]', '[[mythic:Mythic Critical Focus|Mythic Critical Focus]], [[mythic:Mythic Dodge|Mythic Dodge]]'],
        ['Archer', 'Champion, trickster', '[[mythic:Mythic Rapid Shot|Mythic Rapid Shot]]', '[[mythic:Mythic Manyshot|Mythic Manyshot]], [[mythic:Mythic Deadly Aim|Mythic Deadly Aim]]'],
        ['Tank', 'Guardian', '[[mythic:Mythic Toughness|Mythic Toughness]] or [[mythic:Mythic Shield Focus|Mythic Shield Focus]]', '[[mythic:Mythic Iron Will|Mythic Iron Will]], [[mythic:Mythic Combat Reflexes|Mythic Combat Reflexes]]'],
        ['Arcane caster', 'Archmage', '[[Mythic Spell Lore]]', '[[mythic:Mythic Spell Focus|Mythic Spell Focus]], [[mythic:Mythic Spell Penetration|Mythic Spell Penetration]]'],
        ['Divine caster or channeler', 'Hierophant', '[[Mythic Spell Lore]]', '[[mythic:Mythic Improved Channel|Mythic Improved Channel]], [[mythic:Mythic Selective Channeling|Mythic Selective Channeling]]'],
        ['Leader or support', 'Marshal', '[[Mythic Improved Initiative]]', '[[Extra Mythic Power]], [[mythic:Mythic Persuasive|Mythic Persuasive]]'],
        ['Face and skills', 'Trickster', '[[mythic:Mythic Persuasive|Mythic Persuasive]]', '[[mythic:Mythic Skill Focus|Mythic Skill Focus]], [[mythic:Mythic Magical Aptitude|Mythic Magical Aptitude]]'],
    ], [0.22, 0.16, 0.28, 0.34])
    c.bottom('Plan your normal feats so each mythic slot has something worth upgrading. Most heroes want their engine feat first, a mythic save feat for '
             'their weak save, and [[Extra Mythic Power]] if they spend power every round.')


LEGENDARY = '''
4 | Foe-Biting | 1 use of legendary power doubles one attack\'s total damage (2 uses on a confirmed critical), weapon special abilities and precision damage included. Weapons only; minor or major artifact. | ref=no; req=weapon, artifact
4 | Powerful | +2 uses of legendary power a day. Up to three times (second needs a minor artifact, third a major). | ref=no; req=persistent
4 | Metamagician | Apply a metamagic feat you know as you cast, spending legendary power equal to its level increase (minimum 1), with no extra casting time. Head, headband, staff, ring or rod. | ref=no; req=caster item
4 | Unstoppable Strike | 1 use: one attack against touch AC; 2 uses also ignore deflection. Weapons only; minor or major artifact. | ref=no; req=weapon, artifact
3 | Legendary Fortification | 1 use: negate a critical hit or sneak attack against the wearer. | ref=no; req=worn item
3 | Rejuvenating | Standard action: 1 use heals 10 per tier, or 2 uses remove one condition. Minor or major artifact. | ref=no; req=artifact
3 | Flexible Bond | Standard action: lend full use of the item\'s legendary abilities to up to tier creatures. | ref=no
3 | Upgradable | Raise the item\'s normal bonus (a +1 sword to +2) by paying half the price difference. | ref=no
3 | Adroit | Swift action, 1 use: +20 insight on the next check with one skill the item\'s surge covers. | ref=no; req=skill surge
3 | Returning | 1 use of mythic power teleports the item to your hand (across planes if taken again, major artifact). | ref=no
3 | Intelligent | The item becomes intelligent (Int, Wis, Cha 10, speech, senses 30 ft.); take again to raise scores and add powers such as spellcasting or telepathy. | ref=no; req=persistent
3 | Perfect Surge | The legendary surge works on any d20 roll, +2 on its original rolls. Major artifact. | ref=no; req=major artifact
2 | Unyielding | Double hardness, triple hit points, and non-mythic creatures can\'t sunder it. | ref=no; req=persistent
2 | Dedicated Bond | Only the bonded creature can use it, and it can be sealed in stone or a tree. Minor or major artifact. | ref=no; req=artifact
2 | Eternal Bond | The item stays bonded to the creature who gave it this ability while it lives and is mythic. Minor or major artifact. | ref=no; req=artifact
2 | Undetectable | While invisible and touching the item, you can\'t be detected or scried by any means. | ref=no
2 | Everlasting | You don\'t age, need food, water or air, or suffer from extreme heat or cold. Major artifact. | ref=no; req=major artifact
'''


def spells_items(g, ask):
    c = g.chapter('Mythic Spells and Legendary Items', 'Casting mythic spells, and making an item grow with you', key='magic')
    c.h('Mythic spells')
    c.bullets([
        'You learn mythic spells from the [[Mythic Spellcasting]] universal path ability or the [[Mythic Spell Lore]] feat: a number equal to your tier, and one more '
        'each new tier. Each must be a spell you can cast or have on your list of spells known.',
        'Mythic spells are not new spells known. You cast the normal spell and spend 1 use of mythic power as you cast it to make it mythic. Prepared casters '
        'never prepare a mythic version. The slot level, and unless the spell says so the casting time, don\'t change.',
        'A mythic spell keeps all the normal spell\'s effects unless it says it replaces or upgrades one. It still counts toward any limits (a mythic animate dead\'s '
        'zombies still count toward your control limit).',
        '**Augmented** versions cost the uses listed, which include the first one, and may need a minimum tier ("Augmented (4th)"). You know them automatically when you '
        'reach that tier. Choose the version as you cast: you can\'t upgrade a spell already cast.',
        '**Potent** form: 1 more use for +2 to the save DC and +2 on caster level checks against spell resistance. **Resilient** form: 1 more use for -4 on checks to '
        'dispel it, and it can\'t be countered unless the counterspeller also spends a use. Both can be combined, also with augmented versions.',
        'References to "tier" in a mythic spell mean the caster\'s tier; half your tier is at least 1.',
        'Mythic spells can\'t go into potions, scrolls, wands or other items unless the item is an artifact.',
    ])
    c.callout('tip', 'Example from the rules',
              'A 9th-level wizard/6th-tier archmage with animate dead prepared and mythic animate dead known: casting it normally costs nothing; mythic costs 1 use; '
              'augmented costs 2 uses in total, not 3.')
    c.h('Legendary items')
    c.p('A legendary item starts as a normal non-consumable magic item (usually a weapon, armor or a slotted item) and ascends, typically when you take the '
        '[[Legendary Item]] universal path ability. It can grow into a minor artifact (take the ability again at tier 3) and a major artifact (again at tier 6). '
        f'The GM can also set a trial to bond you to an existing legendary item (Ask Your GM #{ask["legendary"]}).', 'body')
    c.table(['Feature', 'How it works'], [
        ['**Mythic bond**', 'One legendary item per mythic creature, one bonded creature per item. You can use as many of its legendary abilities as your tier, '
                            'and spend your own mythic power as its legendary power. Others can use its normal powers and legendary surge (with its power) only.'],
        ['**Legendary power**', 'At least 2 uses a day, recharging daily, spent only on the item\'s abilities. Anyone holding it can spend it on its surge.'],
        ['**Legendary surge**', 'Add 1d6 to the rolls the item\'s type covers (table below). A mythic bearer rolls her surge die instead; bonded, one step larger.'],
        ['**Abilities**', 'Up to 3 (no more than your tier), 6 as a minor artifact, 10 as a major artifact, added one a day, and permanent once chosen.'],
        ['**Artifacts**', 'Minor and major artifacts are difficult to destroy: only a specific task the GM sets destroys them.'],
        ['**Breaking the bond**', 'Your death, a 24-hour ritual, becoming non-mythic, or the item gaining the broken condition.'],
    ], [0.2, 0.8], small=False)
    c.h('What each item type\'s legendary surge adds to')
    c.table(['Item', 'Legendary surge adds to'], [
        ['Weapon', 'Attack rolls and combat maneuver checks made with it'],
        ['Armor, shield, neck, shoulders', 'Saving throws'],
        ['Belt, body, chest', 'Str- and Dex-based skill checks, and Con checks'],
        ['Eyes, head, headband', 'Int-, Wis- and Cha-based skill checks'],
        ['Feet', 'Dex-based skill checks, initiative and Reflex saves'],
        ['Hands', 'Attack rolls and combat maneuver checks'],
        ['Ring', 'Saving throws, or concentration and caster level checks'],
        ['Rod, staff', 'Concentration and caster level checks'],
        ['Wrists', 'Saving throws or ranged attack rolls'],
    ], [0.34, 0.66])
    c.h('Legendary abilities')
    c.p('Rated for the bonded hero. "Persistent" abilities work whoever holds the item.', 'small')
    c.rated('legendary', LEGENDARY, extra='req', sort=True)
    c.bottom('Make your weapon (or a caster\'s staff or headband) legendary. A weapon wants [[Foe-Biting]] and [[Powerful]]; a caster\'s item wants [[Metamagician]] '
             'and [[Powerful]]. Everyone likes [[Legendary Fortification]] on armor.')


def flaws(g, ask):
    c = g.chapter('Mythic Flaws', 'Optional weaknesses the GM may attach at ascension', key='flaws')
    c.p(f'Flaws are optional, give no benefit, and exist for drama: legendary heroes with legendary weaknesses. If your table uses them they come at '
        f'ascension, chosen by the GM or by you (Ask Your GM #{ask["flaws"]}). They can\'t be removed or worked off.', 'body')
    c.table(['Flaw', 'What it does'], [
        ['**Dependency**', 'You must eat or drink one specific thing daily. Miss a day: no more mythic power regained. Two: lose your path abilities. Three: lose '
                           'all mythic abilities except ability increases, bonus hit points and mythic feats. Everything returns as soon as you have it.'],
        ['**Elemental Vulnerability**', 'Double damage from one energy type, no resistance or immunity to it, and its effects on you always count as mythic.'],
        ['**Furious Rage**', 'A critical hit on you or being demoralized sends you into an uncontrolled rage (no Str or Con bonus, -2 AC) for 1d4 + tier rounds, with no fatigue afterward.'],
        ['**Hubris**', '+4 morale on saves against fear, but a save that stops shaken, frightened or panicked leaves you staggered instead (boasting), and a failed save '
                       'lasts twice as long.'],
        ['**Material Weakness**', 'Cold iron, silver or wood weapons auto-confirm critical hits on you at +1 multiplier (max x4) and bypass your DR.'],
        ['**Mercurial Mind**', 'A critical hit on you, or a failed save against a mind-affecting effect, also confuses you for 1d4 rounds.'],
        ['**School Aversion**', '-4 on saves against one school (not divination); failed effects last twice as long and always count as mythic; and the GM may rule you can\'t benefit from that school\'s spells.'],
        ['**Weapon Weakness**', 'One fighter weapon group gets +4 to hit and damage you, +1 critical multiplier (max x4), and bypasses your DR.'],
    ], [0.24, 0.76], small=False)
    c.p('Planning tip: a flaw is a weakness your foes will learn about. Cover it where you can: Material Weakness and Weapon Weakness argue for a high AC and '
        'critical immunity (Legendary Fortification); School Aversion for a save bonus or Spellscarred.', 'small')
