"""Cavalier tome: challenge and the orders, rated.

Order summaries were written from each order's text in builder-ref (class-option group cavalier-orders, shared with the samurai);
/tmp/cav/orders.txt holds the dump. Each order gives a challenge effect (rising by 1 every 4 levels unless noted), two class skills and
abilities at 2nd, 8th and 15th.
"""


def orders(g, ask):
    c = g.chapter('Orders', 'Your cause: what it adds to your challenge, and what you get at 2nd, 8th and 15th', key='orders')
    c.bottom('The order is the biggest choice after the mount. The [[Order of the Dragon]] makes the whole party better (allies get +attack '
             'against your challenge target, aid another becomes +3, and strategy at 8th). The [[Order of the Lion]] gives AC against your '
             'target and Charisma to every ally\'s attack and damage once a combat. The [[Order of the Sword]] is the mounted lancer\'s: '
             '+attack while mounted, a free mounted feat and mount Strength on charge damage at 8th. The [[Order of the Cockatrice]] is the '
             'solo damage order. In a party of melee fighters, the dragon or the lion adds more than any personal bonus.')
    c.p(f'Each order has edicts; breaking one costs the challenge benefit for 24 hours (Ask Your GM #{ask["edicts"]}). Changing order takes a '
        f'full level with no order benefits. Orders tied to one region, faith or organization are Ask Your GM #{ask["regional"]}. Orders '
        f'written for the samurai (warrior, eclipse, songbird, ronin) are open to a cavalier too unless your GM says otherwise.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('order', f'''
5 | Order of the Dragon | Challenge: allies get +1 on melee attacks against your target while you threaten it. Aid another gives +3 (2nd, rising); strategy at 8th: a standard action gives each ally within 30 ft. +2 AC, +2 attack or a free move; act as one at 15th: you and every ally within 30 ft. move and attack (or charge) at +2. The best party order. | db=Order of the Dragon
5 | Order of the Lion | Challenge: +1 dodge AC against your target. Lion\'s call (2nd): allies get Cha on saves against fear and +1 attack for rounds equal to your level; for the king (8th): a swift action gives allies within 30 ft. your Cha on attack and damage for a round, once a combat; shield of the liege (15th). | db=Order of the Lion
4 | Order of the Sword | Challenge: +1 attack while you are astride your mount. By my honor (+2 on one save); mounted mastery at 8th: no armor check penalty on Ride, +4 AC against set weapons, your mount\'s Str on charge damage and a mounted bonus feat; knight\'s challenge at 15th (Cha to attack and damage once a day). The lancer\'s order. | db=Order of the Sword
4 | Order of the Cockatrice | Challenge: +1 damage while you alone threaten your target. Braggart (2nd): Dazzling Display as a bonus feat and +2 attack against demoralized foes; steal glory (8th): an attack of opportunity when an ally crits; moment of triumph (15th). Selfish edicts. | db=Order of the Cockatrice
4 | Order of the Star | Challenge: +1 on all saves while you threaten your target, fixing your weak saves. Calling (2nd): Cha on four kinds of roll after a prayer; for the faith (8th): Cha on attack for a round, half to allies of your faith; retribution (15th). Needs a faith. | db=Order of the Star
4 | Order of the Flame | No challenge bonus: when your target drops, issue a free glorious challenge to a foe within 15 ft. (more damage, –2 more AC). Foolhardy rush (2nd), daunting success (8th), blaze of glory (15th). For a reckless striker. | db=Order of the Flame
3 | Order of the Shield | Challenge: +1 attack against your target after it attacks someone else. Resolute (2nd): convert lethal damage in heavy armor; Stand Still as a bonus feat with an attack instead of a maneuver (8th); protect the meek (15th). A defender\'s order. | db=Order of the Shield
3 | Order of the Blue Rose | Challenge: +1 attack against an intelligent foe offered surrender. Flat of the blade (2nd), inner peace (8th: ignore level + Cha damage once a day), shield of blades (15th). | db=Order of the Blue Rose
3 | Order of the Hammer | Challenge: a free grapple or sunder whenever you full attack your target. Mighty bash (2nd), Chokehold at 8th, inspiring flex (15th). A grappler on foot. | db=Order of the Hammer
3 | Order of the Seal | Challenge: a free bull rush or trip whenever you full attack your target. Keeper (2nd), I shall not be moved (8th), staggering assault (15th). A guardian. | db=Order of the Seal
3 | Order of the Warrior | Written for the samurai. Challenge: DR 1/— against your target, rising. Honor in all things (2nd), way of the samurai (8th), strike true (15th). | db=Order of the Warrior
3 | Order of the Penitent | Challenge: +1 CMD against your target. Expert captor (2nd), Improved Disarm at 8th, saving grace (15th: knock out instead of kill). | db=Order of the Penitent; {R}
3 | Order of the Land | Challenge: +1 on ranged attacks against your target. Catch Off-Guard (2nd), terrain training for allies (8th), wild charge (15th). | db=Order of the Land; {R}
3 | Order of the Saddle | Challenge: charge your target and keep moving, as with Ride-By Attack. Mounted Combat and +2 initiative mounted (2nd), Toughness for your mount (8th), protective partner (15th). | db=Order of the Saddle; {R}
3 | Order of the Hero | Challenge: +1 damage against a target at least one size larger. Monster expert (2nd), resist energy (8th), counterstriking challenge (15th). For a monster hunter. | db=Order of the Hero
3 | Order of the Tome | Challenge: +2 on saves against your target\'s spells and on Bluff and Sense Motive against it. Knowledge (2nd), use scrolls at level –4 (8th), defensive knowledge (15th). | db=Order of the Tome
3 | Order of the Beast (ISC) | Challenge: +1 damage with Cleave against your target. Improved Sunder and object damage (2nd), trample for your mount (8th), unstoppable ravager (15th). A destroyer. | db=Order of the Beast (ISC)
3 | Order of the Beast (ACG) | Challenge: your mount gets +1 attack against your target. Wild empathy (2nd), turn your mount into another animal once a day (8th), ferocious charge (15th). | db=Order of the Beast (ACG)
3 | Order of the Paw | Challenge: your mount gets +1 dodge AC while it threatens your target. Danger ward (2nd), canine ferocity for a dog or wolf (8th), giant slayer (15th). For a halfling or gnome on a wolf. | db=Order of the Paw
3 | Order of the Reins | Challenge: allied animals within 60 ft. get +1 attack and +2 AC against your target. Control the herd (2nd), teamwork tricks (8th), stampede (15th). | db=Order of the Reins
3 | Order of the Scales | Challenge: +1 on combat maneuvers and attacks of opportunity against your target. Step Up as a bonus feat, usable mounted (2nd). | db=Order of the Scales
3 | Order of Vengeance | Challenge: +1 attack against a foe whose kind you met in the past day. Air grievances (2nd), Critical Focus and tactician grants critical feats (8th), retribution (15th). | db=Order of Vengeance; {R}
3 | Order of the Eastern Star | Challenge: +1 dodge AC and insight on saves against your target in light armor. Guarded (2nd: DR and saves while fighting defensively), pierce the guard (8th). For a light-armor duelist. | db=Order of the Eastern Star
2 | Order of the Asp | Challenge: +1 attack and damage against a target with a condition. Indiscriminate demoralizing (2nd). Mean-spirited edicts. | db=Order of the Asp; {R}
2 | Order of the Guard | Challenge: protects a chosen ward each day. Prepared for the journey (2nd), close at hand (8th), quick retort (15th). | db=Order of the Guard
2 | Order of the Staff | Challenge: your target takes –1 on saves against spells for a round after you hit it. Spell aid (2nd), arcane vessel (8th). For a party with casters. | db=Order of the Staff; {R}
2 | Order of the Monument | Challenge: AC when flanked and saves. Sworn defender (2nd), protector of the people (8th). Tied to one settlement. | db=Order of the Monument; {R}
2 | Order of the Green | Can\'t challenge animals or plants; +1 attack, more against aberrations and undead. Favored terrain (2nd), cut the corruption (8th). | db=Order of the Green
2 | Order of the Shroud | Challenge works only on undead. Spiritual shield (2nd), destroyer of the undead (8th). An undead campaign only. | db=Order of the Shroud
2 | Order of the First Law | Challenge: temporary hit points each round you attack your target. Refuse all divine magic (2nd), threat of reason (8th), godslayer (15th). | db=Order of the First Law; {R}
2 | Order of the Ennead Star | Challenge: bonuses against chaotic foes and lawbreakers. Hidden Order Knight cavaliers. | db=Order of the Ennead Star; {R}
2 | Order of the Blossom | Challenge: your target takes a penalty on saves against fey and your spell-like abilities. Sneak attack (2nd), fey enchantments (8th). | db=Order of the Blossom
2 | Order of the Eel | Challenge: allies of other races get +1 attack against your target. Temporary alliance (2nd). | db=Order of the Eel
2 | Order of the Whip | Challenge: +1 damage if you hit the target last round. Whip Mastery (2nd). A slaver\'s order; most tables won\'t allow it. | db=Order of the Whip
2 | Ronin | Written for the samurai. Challenge: +attack only against a foe that challenged or smote you first. Self reliant (2nd), without master (8th). | db=Ronin
2 | Order of the Songbird | Written for the samurai. Challenge: +1 dodge AC and sacred bonus on saves against your target. Versatile performance (2nd). | db=Order of the Songbird
1 | Order of the Eclipse | Written for the samurai. Challenge: +Intimidate against your target. Darkness tricks. | db=Order of the Eclipse; {R}
1 | Order of the Waves | Challenge: +saves only underwater. An aquatic campaign only. | db=Order of the Waves
''', sort=True)
    c.h('Banners (Chronicle of Legends)')
    c.p('Chronicle of Legends gives four other standards a cavalier or samurai can carry in place of the normal banner bonuses. Each grows at '
        '10th and every 5 levels, adds a 14th-level effect, and does something when you wave it.', 'small')
    c.rated('banner', '''
4 | Fleet Standard | Allies get +5 ft. speed and +1 dodge AC in a round they moved 10 ft.; at 14th +2 on Reflex against areas. Waving it: every ally within 60 ft. moves its speed as an immediate action. | db=Fleet Standard (Ex)
3 | Stalwart Standard | Allies get +2 morale CMD and +1 attack against foes threatening an ally; at 14th they count as a size larger against maneuvers. Waving it: allies move 10 ft. without provoking. | db=Stalwart Standard (Ex)
3 | Knave Standard | Allies get +2 dodge AC against movement attacks of opportunity and +1 attack when flanking; at 14th sneak attack +1d6. Waving it: Cha-mod allies feint as an immediate action. | db=Knave Standard (Ex)
2 | Jinx Standard | Allies get +1 on caster level checks against spell resistance and +1 to hex, necromancy and enchantment DCs. For a party of casters. | db=Jinx Standard (Ex)
''', sort=True)
