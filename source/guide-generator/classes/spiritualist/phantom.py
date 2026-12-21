"""Spiritualist tome: the phantom. Base statistics, Table 1-11 level by level, the two manifestation forms, the phantom's own features,
the rules for calling, healing and losing it, and the phantom's feats.

Everything is from the Phantom class record in builder-ref (text/classes.json, "Phantom": Table 1-11, Phantom Statistics, Full Manifestation
Forms) and the phantom passages of the Spiritualist record. The 9th-level skill entry of Table 1-11 is printed as 24 there; every other row is
2 ranks per Hit Die, so this tome shows 14 and says why (Ask Your GM). Table 1-12 (Small and Large slam damage) is not in the reference files."""

# Table 1-11 as printed in the reference files (class level, HD, BAB, good saves, bad save, skills, feats, armor bonus, Dex/Cha bonus,
# slam damage for a Medium phantom, special).
TABLE = [
    (1, 1, 1, 2, 0, '2', 1, 0, 0, '1d6', 'Darkvision, link, share spells'),
    (2, 2, 2, 3, 0, '4', 1, 2, 1, '1d6', '—'),
    (3, 3, 3, 3, 1, '6', 2, 2, 1, '1d6', 'Deliver touch spells (30 ft.)'),
    (4, 3, 3, 3, 1, '6', 2, 2, 1, '1d6', 'Magic attacks'),
    (5, 4, 4, 4, 1, '8', 2, 4, 2, '1d8', 'Ability score increase'),
    (6, 5, 5, 4, 1, '10', 3, 4, 2, '1d8', 'Devotion'),
    (7, 6, 6, 5, 2, '12', 3, 6, 2, '1d8', '—'),
    (8, 6, 6, 5, 2, '12', 3, 6, 3, '1d8', '—'),
    (9, 7, 7, 5, 2, '14*', 4, 6, 3, '1d10', 'Incorporeal flight'),
    (10, 8, 8, 6, 2, '16', 4, 8, 4, '1d10', 'Ability score increase'),
    (11, 9, 9, 6, 3, '18', 5, 8, 4, '1d10', '—'),
    (12, 9, 9, 6, 3, '18', 5, 10, 5, '1d10', 'Deliver touch spells (50 ft.)'),
    (13, 10, 10, 7, 3, '20', 5, 10, 5, '2d6', '—'),
    (14, 11, 11, 7, 3, '22', 6, 10, 5, '2d6', '—'),
    (15, 12, 12, 8, 4, '24', 6, 12, 6, '2d6', 'Ability score increase'),
    (16, 12, 12, 8, 4, '24', 6, 12, 6, '2d6', '—'),
    (17, 13, 13, 8, 4, '26', 7, 14, 7, '2d8', '—'),
    (18, 14, 14, 9, 4, '28', 7, 14, 7, '2d8', '—'),
    (19, 15, 15, 9, 5, '30', 8, 14, 7, '2d8', '—'),
    (20, 15, 15, 9, 5, '30', 8, 16, 8, '2d8', '—'),
]

ECTO_DR = {1: '5/slashing', 5: '5/magic', 10: '10/magic', 15: '15/magic', 20: '15/—'}


def _dr(lvl):
    best = '5/slashing'
    for k, v in ECTO_DR.items():
        if lvl >= k:
            best = v
    return best


def phantom(g, ref, ask):
    c = g.chapter('The Phantom', 'Base statistics, Table 1-11, ectoplasmic and incorporeal forms, and the phantom\'s own feats', key='phantom')
    c.bottom('Manifest the phantom in ectoplasmic form for fights: it can hit corporeal foes, has DR and natural armor, and its reach gives you '
             'spiritual interference. Incorporeal form is for scouting (it flies at 9th and passes through walls) and for fighting ghosts. Most '
             'phantoms gain Dexterity and Charisma, not Strength, as you level: give them [[Weapon Finesse]] unless the focus raises Strength (anger, '
             'lust). Keep it healed, keep it within 50 ft., and buff it with your own spells through share spells.')
    c.h('Base statistics')
    c.table(['Statistic', 'Every phantom starts with'], [
        ['Type and size', 'Outsider (phantom). Your size or one smaller; a Small or smaller spiritualist may have one a size larger. Humanoid-shaped. '
                          f'Phantoms count as outsiders for which spells affect them (Ask Your GM #{ask["size"]} for Small and Large slam damage).'],
        ['Speed', '30 ft. Incorporeal flight (fly 40 ft., good) in incorporeal form from 9th.'],
        ['AC', '+2 natural armor (ectoplasmic) or +2 dodge (incorporeal), plus the Armor Bonus column of Table 1-11. Incorporeal phantoms also add '
               'their Charisma modifier as a deflection bonus. A phantom can\'t wear armor (official FAQ), but can use other magic items.'],
        ['Attacks', 'Two slams, 1d6 each (1d4 if Small), growing with Table 1-11. No iterative attacks from BAB. It can\'t wield weapons, whatever it looks like.'],
        ['Ability scores', 'Str 12, Dex 14, Con 13, Int 7, Wis 10, Cha 13. The Dex/Cha column adds to Dexterity and Charisma (to Strength or Constitution instead for anger and lust).'],
        ['Skills', 'Class skills: Bluff, Craft, Fly, Intimidate, Knowledge (planes), Perception, Sense Motive, Stealth, one skill of your choice, and the two focus '
                   'skills, which always have ranks equal to its Hit Dice. Ranks once chosen are set.'],
        ['Alignment and languages', 'Your alignment; it speaks every language you know.'],
    ], [0.2, 0.8], small=False)
    c.h('Table 1-11: the manifested phantom by spiritualist level')
    rows = [[str(lv), str(hd), f'+{bab}', f'+{gs}', f'+{bs}', sk, str(ft), f'+{ar}', f'+{dc}', slam, _dr(lv), sp]
            for lv, hd, bab, gs, bs, sk, ft, ar, dc, slam, sp in TABLE]
    c.table(['Lvl', 'HD', 'BAB', 'Good', 'Bad', 'Skills', 'Feats', 'Armor', 'Dex/Cha', 'Slam', 'Ecto DR', 'Special'], rows,
            [0.05, 0.05, 0.06, 0.06, 0.05, 0.07, 0.06, 0.07, 0.08, 0.07, 0.1, 0.28])
    c.p('Source: Table 1-11 in the Phantom record of the reference files; the Ecto DR column is from the ectoplasmic form text. Slam damage is for '
        f'a Medium phantom. *Misprinted as 24 in the reference table; every row is 2 ranks per Hit Die, so 14 at 9th. The phantom '
        'has two good saves and one bad save, set by its emotional focus; its Hit Dice are d10s modified by its Constitution. Feats and skill ranks are '
        'totals, chosen once and kept.', 'small')
    c.h('Ectoplasmic or incorporeal?')
    c.table(['', 'Ectoplasmic', 'Incorporeal'], [
        ['Attacks', 'Two slams against anyone; magic for DR from 4th, aligned from 10th.', 'Slams only against incorporeal creatures. Delivers your '
                    'touch spells. Some focus powers let it do more (hatred at 17th).'],
        ['Defense', 'Natural armor (Table 1-11) and DR 5/slashing, 5/magic at 5th, 10/magic at 10th, 15/magic at 15th, 15/— at 20th.', 'Deflection '
                    '(Table 1-11 plus its Charisma), the incorporeal subtype; holy water and positive energy don\'t hurt it.'],
        ['Movement', 'Phase lurch: through walls if it starts and ends its turn outside them, at half speed. Leaves silvery mucus.', 'Flies at '
                     '40 ft. from 9th; passes through objects as an incorporeal creature.'],
        ['Tether', 'Within 50 ft.; you can concentrate (full-round action) to hold it out to 100 ft.', 'Within 50 ft. and in line of effect, or it '
                   'breaks after 1 round per level.'],
        ['Your benefits', 'Spiritual interference: +2 shield AC and saves in its reach (4th); greater at 12th.', '+2 on saves against '
                          'mind-affecting effects within 30 ft. (4th); greater at 12th.'],
        ['Healing', 'Magic, or the Heal skill.', 'Magic only.'],
        ['Use it for', 'Every fight against corporeal foes.', 'Scouting with bonded senses, ghosts and haunts, touch spells, auras from safety.'],
    ], [0.14, 0.43, 0.43], small=False)
    c.h('Phantom features')
    c.rated('phantom-feature', f'''
5 | Share Spells | Cast any spell with a target of "you" on the phantom as a touch spell, and any spiritualist spell on it even if outsiders are normally excluded. Your buffs are its buffs: [[Magic Fang, Greater|greater magic fang]], [[Haste]], [[Heroism]], [[Shield]]. | lvl=1; db=Phantom
5 | Damage reduction (ectoplasmic) | DR 5/slashing, then 5/magic at 5th, 10/magic at 10th, 15/magic at 15th and 15/— at 20th. Most foes can\'t get through it before the high levels. | lvl=1; db=Phantom
4 | Incorporeal form | The incorporeal subtype and Charisma as deflection. It can\'t hurt corporeal foes, but most attacks miss it or do half. The safe way to keep an aura up. | lvl=1; db=Phantom
4 | Link | Telepathy with the phantom as a free action at any range on the same plane. But you share magic item slots: a ring on you and a ring on it, and its items go dormant in a conflict. Plan gear for two bodies with one set of slots. | lvl=1; db=Phantom
4 | Deliver Touch Spells | The phantom delivers your touch spells within 30 ft. (50 ft. at 12th) as an immediate action, making the attack roll with its BAB. [[Cure Light Wounds]] on an ally across the room, [[Inflict Light Wounds]] or [[Vampiric Touch]] on a foe. | lvl=3; db=Phantom
4 | Phase Lurch | An ectoplasmic phantom can pass through walls and obstacles at half speed if it begins and ends its turn outside them. Ambush from inside a pillar is not allowed; flanking from the next room is. | lvl=1; db=Phantom
4 | Incorporeal Flight | Fly 40 ft. (good) in incorporeal form. A flying scout. | lvl=9; db=Phantom
3 | Magic Attacks | Ectoplasmic slams count as magic for DR from 4th, and as the phantom\'s alignment from 10th. | lvl=4; db=Phantom
3 | Ability Score Increase | +1 to one ability at 5th, 10th and 15th. Into its attack ability. | lvl=5; db=Phantom
3 | Devotion | +4 morale on Will saves against enchantments. Its Will is usually a good save already. | lvl=6; db=Phantom
3 | Darkvision | 60 ft. It sees what you can\'t, and bonded senses lets you look through its eyes. | lvl=1; db=Phantom
''', sort=True)
    c.callout('note', 'Calling, losing and healing a phantom',
              'Full manifestation is a 1-minute ritual. Returning it to your mind is a standard action; switching its form is a full-round action that '
              'provokes. It manifests with the hit points it had when it left, never healing on its own: heal it with magic, or with the Heal skill '
              'while it is ectoplasmic. If it reaches negative hit points equal to its Constitution, it is banished to the Ethereal Plane for 24 hours '
              'and returns with half its hit points. Dispel magic can\'t send it back, but dismissal and banishment can; inside your mind it is safe '
              'from both. It drops everything it carried when it returns to your mind.',
              'It refuses to manifest near an eidolon or shadow you summoned, and retreats if one appears. If you die it goes to the Ethereal Plane '
              'until 24 hours after you are raised. When you sleep or fall unconscious it returns to your mind.')
    c.callout('tip', 'Your hit points are its hit points',
              'Etheric tether lets you spend your own hit points to keep the phantom from being banished, with no action. A banished phantom is gone '
              'for a day; a wounded spiritualist can be healed in a round. Spend freely when the alternative is a day without your phantom, and '
              'take [[Toughness]] or the human or half-orc favored class bonus for the phantom.')
    c.h('Phantom feats')
    c.p('The phantom picks its own feats (Feats column of Table 1-11: one at 1st, eight by 19th), qualifying with its own BAB (equal to its Hit '
        'Dice) and scores. Lvl below is the spiritualist level at which the phantom first qualifies. Strength stays at 12 for most foci, so Power '
        'Attack needs the 5th-level ability increase unless the focus raises Strength. A phantom has only two slams, so [[Multiattack]] (three '
        'natural attacks) is not open to it, and it uses no manufactured weapons.', 'small')
    c.rated('phantom-feat', '''
5 | Weapon Finesse | Dexterity on slam attacks. Most phantoms add the Dex/Cha column to Dexterity (Dex 22 by 20th before items), so this is their best attack feat. Hatred phantoms get it free. Skip it for anger and lust phantoms. | lvl=1; eitr=X:Removed under EitR: natural attacks are always finesse.
5 | Power Attack | –1 attack for +2 damage per slam, growing with BAB. Anger phantoms get it free and have the Strength for it; others need Str 13 (the 5th-level increase). | lvl=1; eitr=X:Removed under EitR (Risky Strike is a free combat option at BAB +1).
4 | Improved Natural Attack | One step more slam damage. BAB +4. Pick slam. | lvl=5
4 | Weapon Focus | +1 attack with slams. Opens Dazzling Display. | lvl=1; eitr=5:Covers the natural weapon group under EitR.
4 | Combat Reflexes | Attacks of opportunity with Dexterity; a guardian phantom stops foes from walking past. Desperation phantoms get it free. | lvl=1
4 | Toughness | +3 hit points, +1 per Hit Die beyond 3: fewer of your own hit points spent through etheric tether. | lvl=1
4 | Improved Critical | Double the slam threat range. BAB +8. Not with zeal or greed, whose ruthless combatant already sets 19-20 (zeal says it doesn\'t stack). | lvl=10
3 | Bodyguard | Aid another to an adjacent ally\'s AC as an attack of opportunity. Needs Combat Reflexes. A dedication or suffering phantom\'s job. | lvl=3
3 | In Harm's Way | Take an attack aimed at an ally you protect with Bodyguard. | lvl=6
1 | Furious Focus | No Power Attack penalty on the first attack each round, but only with a two-handed weapon (or a one-handed weapon in two hands): useless with slams. | lvl=3
3 | Iron Will | +2 Will. Dedication phantoms get it free. | lvl=1
3 | Improved Initiative | +4 initiative. | lvl=1
3 | Dodge | +1 dodge AC. The phantom has Dex 14. | lvl=1; eitr=4:Merged with Mobility under EitR.
3 | Step Up | Follow a foe who steps away. | lvl=1
3 | Intimidating Prowess | Strength to Intimidate. Anger, despair, fear and pride phantoms have Intimidate as a focus skill. | lvl=1
3 | Dazzling Display | Demoralize every foe within 30 ft. with a full-round action. Feeds despair, fear and pride phantoms. | lvl=3
2 | Lunge | +5 ft. reach for a round at –2 AC. BAB +6. | lvl=7
2 | Blind-Fight | Reroll miss chance from concealment. | lvl=1
2 | Lightning Reflexes | +2 Reflex, for foci with a bad Reflex. | lvl=1
2 | Great Fortitude | +2 Fortitude, for foci with a bad Fortitude. | lvl=1
2 | Vital Strike | Double slam dice on a single attack. Useful only when the phantom must move. BAB +6. | lvl=7
2 | Skill Focus | +3 on Stealth or Perception for a scout phantom. | lvl=1
1 | Multiattack | Needs three natural attacks; a phantom has two slams. |
''', title='Phantom feats', sort=True)
    c.table(['Phantom type', 'Feats at 1st, 3rd, 6th, 9th, 11th, 14th, 17th, 19th'], [
        ['Anger brute (Power Attack free)', 'Weapon Focus (slam), Lightning Reflexes, Improved Natural Attack (slam), Toughness, Improved Critical (slam), Combat Reflexes, Iron Will, Lunge'],
        ['Dex striker (hatred, zeal, jealousy)', 'Weapon Finesse (free for hatred: take Weapon Focus), Weapon Focus (slam), Improved Natural Attack (slam), Combat Reflexes, Toughness, Power Attack, Dodge, Improved Initiative'],
        ['Bodyguard (dedication, suffering)', 'Combat Reflexes, Bodyguard, In Harm\'s Way, Weapon Finesse, Toughness, Improved Natural Attack (slam), Dodge, Lightning Reflexes'],
        ['Fear and despair harrier', 'Weapon Finesse, Weapon Focus (slam), Dazzling Display, Intimidating Prowess, Improved Natural Attack (slam), Toughness, Combat Reflexes, Improved Initiative'],
    ], [0.3, 0.7], title='Phantom feat plans')
