"""Vigilante tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements are from the prestige records in builder-ref (core.json classes[].req) and their texts. Item notes are from
the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the vigilante class, and what it costs', key='multiclass')
    c.bottom('Most vigilantes should stay single-classed: talents, hidden strike and the appearance features all follow vigilante level, and the '
             'class has no dead levels. An avenger\'s BAB from vigilante levels stacks with BAB from other classes, so a dip costs him less than '
             'a stalker. The prestige classes that fit are the [[Shadowdancer]] (stalker), the [[Assassin]] (evil stalker), the [[Master Spy]] '
             '(social infiltrator) and, at the GM\'s call, the [[Eldritch Knight]] for a warlock.')
    c.p('Dual identity: you qualify for a class, feat or ability by alignment only if both your alignments meet it (the Splintersoul needs '
        'only one). A paladin, assassin or Hidden Order Knight needs both identities to fit.', 'small')
    c.rated('multiclass', f'''
3 | Fighter 1 to 2 | One or two combat feats at once, heavy armor proficiency, good Fort. For an avenger the full BAB carries on; for a stalker it delays hidden strike. | ref=no
3 | Paladin 2 | Divine grace adds Cha to every save, lay on hands and smite evil. Both identities must be lawful good, so your vigilante identity is lawful good or neutral good at most one step away: only lawful good works. | ref=no
3 | Oracle or Sorcerer 1 | Cha casting: a 1st-level spell list (shield, cure light wounds or vanish) and a reason to take transformation sequence. | ref=no
2 | Rogue (Unchained) 2 | Finesse training (Dex to damage at 3rd only), trapfinding and 1d6 sneak attack, which is a separate feature from hidden strike. Costs a social and a vigilante talent. | ref=no
2 | Barbarian 1 | Rage and fast movement for an avenger. Both identities must be nonlawful. Rage and changing identities mix badly. | ref=no
1 | Any other dip | Every level elsewhere delays talents, hidden strike dice and the appearance features. | ref=no
''', title='Short dips')
    c.p('**Vigilante as a dip for other classes:** 1 level (stalker) gives a rogue, slayer or investigator 1d8 hidden strike, a social talent, dual '
        'identity and seamless guise; 2 levels (avenger) give a fighter-type full BAB, a social talent and signature weapon; 1 level of [[Warlock]] gives '
        'mystic bolts and 1st-level casting.', 'small')
    c.rated('prestige', f'''
4 | Shadowdancer | 3/4 BAB, good Ref. Hide in plain sight (the stalker\'s talent version comes at 8th), darkvision, evasion and uncanny dodge, a shadow companion and shadow jump. Needs Stealth 5 ranks, Perform (dance) 2 ranks, [[Combat Reflexes]], [[Dodge]] and [[Mobility]]: entry at stalker 6. You stop gaining hidden strike dice. |
3 | Assassin | 3/4 BAB. Death attack after studying a foe, sneak attack, poison use, hidden weapons and quiet death. Needs Disguise 2, Stealth 5 and an evil alignment (both identities). The [[Serial Killer]] archetype gives a death attack without leaving. |
3 | Master Spy | 3/4 BAB, good Ref and Will. Art of deception, master of disguise, sneak attack, glib lie, mask alignment, its own quick change and slippery mind: the social infiltrator\'s class. Needs [[Deceitful]], [[Iron Will]], Bluff and Disguise 7 ranks, Perception and Sense Motive 5 ranks. Entry at vigilante 7. |
3 | Eldritch Knight | Full BAB, good Fort, +1 level of arcane spellcasting at 9 of 10 levels, a bonus combat feat. Needs 3rd-level arcane spells and martial proficiency: a [[Warlock]] at 7th qualifies. Whether its +1 spellcasting advances an archetype that casts "as a magus" is a ruling. | ask={ask["spells"]}
2 | Duelist | Full BAB, good Ref. Int to AC, precise strike and parries. Needs BAB +6, [[Dodge]], [[Mobility]], [[Weapon Finesse]] (lethal grace gives it), Acrobatics and Perform 2 ranks. |
2 | Hidden Order Knight | Full BAB, good Fort. Orders, smite chaos, disciplines. Needs lawful (both identities), heavy armor proficiency (heavy training or the [[Faceless Enforcer]]), BAB +5 and Intimidate 5. | ask={ask["ap"]}
''', title='Prestige classes')
    c.p('Requirements are from the prestige class records. The Arcane Trickster needs sneak attack +2d6, which hidden strike is not (except '
        'for the [[Serial Killer]]). Prestige levels don\'t advance talents, hidden strike or the appearance features.', 'small')


def gear(g, ref, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A breastplate or chain shirt, your main weapon, a [[Disguise kit]] and a second set of clothes. Then a [[Cloak of Resistance]], a '
             'Str or Dex belt, a [[Headband of Alluring Charisma]] (talent DCs) and a [[Ring of Protection]]. A [[Hat of Disguise]] and '
             '[[Sleeves of Many Garments]] help a third face but don\'t shorten your identity change. Stalkers want [[Boots of Elvenkind]], '
             'a [[Cloak of Elvenkind]] and a [[Ring of Invisibility]].')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'Your weapon, a [[Breastplate]] (avenger) or [[Chain Shirt]] (stalker), a [[Disguise kit]], two sets of clothes, potions of '
                   'cure light wounds.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, a [[Mithral]] chain shirt or breastplate, [[Boots of Elvenkind]] for a stalker.'],
        ['7 to 9', '[[Belt of Giant Strength]] or [[Belt of Incredible Dexterity]] +2, [[Headband of Alluring Charisma]] +2, [[Ring of '
                   'Protection]] +1, [[Amulet of Natural Armor]] +1, a [[Glamered]] armor so it looks like clothes in your social identity.'],
        ['10 to 12', '[[Ring of Invisibility]] (stalker), [[Boots of Speed]], [[Ring of Mind Shielding]] if someone reads your thoughts.'],
        ['13 and up', '[[Belt of Physical Might]], [[Ring of Freedom of Movement]], a +5 total weapon.'],
    ], [0.15, 0.85], small=False)
    c.rated('item', f'''
5 | Cloak of Resistance | +1 to +5 on all saves; Fortitude is your weak one. |
5 | Belt of Giant Strength | +2 to +6 Str: attack and damage for an avenger. |
4 | Belt of Incredible Dexterity | +2 to +6 Dex: a finesse stalker\'s attack, AC, Reflex and Stealth. |
4 | Headband of Alluring Charisma | +2 to +6 Cha: talent DCs, frightening and stunning appearance, every social skill. |
4 | Glamered | Your armor looks like clothing on command: walk around armored in your social identity. |
4 | Ring of Invisibility | Invisibility at will: make a foe unaware for startling appearance and hidden strike. |
4 | Boots of Elvenkind | +5 Acrobatics; with the cloak, the stalker\'s sneak kit. |
4 | Cloak of Elvenkind | +5 Stealth. |
4 | Ring of Protection | Deflection AC. |
4 | Mithral | A mithral breastplate counts as light armor for many purposes and lowers the armor check penalty. |
4 | Boots of Speed | Haste for up to 10 rounds a day: an extra attack each round. |
4 | Agile | Dex to damage with a finesse weapon. Lethal grace adds Str and half level instead; take one or the other. |
3 | Hat of Disguise | Disguise self at will. It does not shorten the 1-minute identity change, but makes a third face (or a quick cover) easy. |
3 | Sleeves of Many Garments | Change your clothes\' look at will; a costume change on demand. |
3 | Ring of Mind Shielding | Immune to detect thoughts, discern lies and alignment detection: hides what your two alignments would give away. |
3 | Amulet of Proof against Detection and Location | Nondetection all the time, covering both identities. |
3 | Ring of Chameleon Power | +10 Stealth and disguise self at will. |
3 | Mask of Stony Demeanor | +10 on Bluff to lie and +5 to feint; a mask for the vigilante identity. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Quick Runner's Shirt | An extra move action once a day: reach the foe or get away. |
3 | Blinkback Belt | Thrown weapons teleport back to the belt: a returning weapon without the talent. |
3 | Ring of Freedom of Movement | Immune to grapples and paralysis. |
2 | Disguise kit | +2 on Disguise checks. Cheap and always useful. |
2 | Amulet of Mighty Fists | Enhancement for unarmed strikes and natural attacks (brute, wildsoul, fist of the avenger). |
2 | Furious | A two-hander\'s enhancement boost while raging; only for a barbarian dip. |
''')
    armor_table(c, ref)


def armor_table(c, ref):
    """Light and medium armor from the equipment records."""
    rows = []
    for r in ref.records('equipment'):
        if r.get('grp') in ('armor-light', 'armor-medium'):
            md = r.get('maxdex') or '—'
            rows.append([r['n'], 'light' if r['grp'] == 'armor-light' else 'medium', r.get('ac', ''), md,
                         (r.get('acp') or '0').replace('-', '–'), r.get('cost', '')])
    rows.sort(key=lambda x: (x[1], -int((x[2] or '0').strip('+') or 0), x[0]))
    c.h('Light and medium armor')
    c.p(f'All {len(rows)} light and medium armors in the reference files. A vigilante is proficient with all of them (the warlock, cabalist, '
        'magical child, brute and gunmaster lose medium armor). Armor skin removes the check penalty on Acrobatics, Escape Artist and '
        'Stealth.', 'small')
    c.table(['Armor', 'Type', 'AC', 'Max Dex', 'ACP', 'Cost'], rows, [0.34, 0.12, 0.08, 0.12, 0.1, 0.24], small=True)
