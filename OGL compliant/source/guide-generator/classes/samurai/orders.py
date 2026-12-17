"""Samurai tome: the samurai orders (warrior, ronin) and the cavalier orders a samurai may take, rated for a samurai.

Order texts are in builder-ref class-option group cavalier-orders (dump in /tmp/sam/). The class text says most samurai are in the order of
the warrior, ronin may switch at once, and samurai in cavalier orders are rare, so cavalier orders carry the edicts Ask Your GM. Order
abilities come at 2nd, 8th and 15th; challenge bonuses rise by 1 every 4 levels unless noted.
"""


def orders(g, ask):
    c = g.chapter('Orders', 'Your cause: what it adds to your challenge, and what you get at 2nd, 8th and 15th', key='orders')
    c.bottom('Take the [[Order of the Warrior]]: DR against your challenge target, +4 on a skill check or save several times a day, a '
             'triple-roll at 8th paid with resolve, and strike true at 15th. [[Ronin]] is for a samurai without a lord; its challenge '
             'bonus needs a foe that targeted you first. Of the cavalier orders, the [[Order of the Dragon]] and the [[Order of the Lion]] '
             'help a party most.')
    c.p(f'Each order has edicts; breaking one costs the challenge benefit for 24 hours. A samurai can become a ronin at once; any other change '
        f'takes a full level with no order benefits. The class text calls samurai in cavalier orders rare (Ask Your GM #{ask["edicts"]}).',
        'small')
    E = f'ask={ask["edicts"]}'
    c.rated('order', f'''
5 | Order of the Warrior | Challenge: DR 1/— against your target, +1 every four levels. Honor in all things (2nd): +4 morale on a skill check or save, once a day +1 per four levels. Way of the samurai (8th): spend resolve to roll an attack, skill check or save three times. Strike true (15th): once a day an automatic threat for maximum damage that ignores DR and blinds, deafens, sickens or staggers. | db=Order of the Warrior
4 | Ronin | Challenge: when a foe challenges, smites or marks you as quarry and you challenge it back, +1 attack and +1 dodge AC against it (rising to +6). Self reliant (2nd): a second Will save against long effects, and roll twice to stabilize. Without master (8th): once a combat, stay at 1 hit point, reroll a critical confirmation, or take 10. Chosen destiny (15th): roll twice against charm and compulsion, and a natural 20 once a day. You write your own edicts. | db=Ronin
4 | Order of the Dragon | Challenge: allies get +1 on melee attacks against your target while you threaten it. Aid another gives +3 (2nd); strategy (8th): allies get +2 AC, +2 attack or a free move; act as one (15th). The best party order. | db=Order of the Dragon; {E}
4 | Order of the Lion | Challenge: +1 dodge AC against your target. Lion\'s call (2nd); for the king (8th): allies add your Cha to attack and damage for a round, once a combat; shield of the liege (15th). | db=Order of the Lion; {E}
4 | Order of the Cockatrice | Challenge: +1 damage while you alone threaten your target. Braggart (2nd): Dazzling Display free and +2 attack against demoralized foes; steal glory (8th); moment of triumph (15th). Pairs with a sword saint\'s terrifying iaijutsu. | db=Order of the Cockatrice; {E}
3 | Order of the Flame | No challenge bonus: glorious challenges chain from foe to foe for more damage and less AC. Each kill also gives back resolve if it was your challenge target. | db=Order of the Flame; {E}
3 | Order of the Star | Challenge: +1 on all saves while you threaten your target. Calling (2nd), for the faith (8th), retribution (15th). Needs a faith. | db=Order of the Star; {E}
3 | Order of the Shield | Challenge: +1 attack against your target after it attacks someone else. Resolute (2nd), stem the tide (8th), protect the meek (15th). For a [[Yojimbo]]. | db=Order of the Shield; {E}
3 | Order of the Blue Rose | Challenge: +1 attack against an intelligent foe offered surrender. Flat of the blade (2nd), inner peace (8th), shield of blades (15th). For an [[Ironbound Sword]]. | db=Order of the Blue Rose; {E}
3 | Order of the Songbird | Written for the samurai. Challenge: +1 dodge AC and +1 sacred bonus on saves against your target (rising every 4 levels), only in light or no armor with no shield. Versatile performance (2nd). Poetic inspiration (8th): once a combat, a swift action gives allies within 30 ft. your Cha on attack and weapon damage for 1 round. Beautiful strike (15th): once a day a confirmed critical on your target becomes nonlethal and may charm it (Will). For a [[Warrior Poet]]. | db=Order of the Songbird; {E}
1 | Order of the Eclipse | Written for the samurai. Challenge: +Intimidate against your target, and darkness tricks. | db=Order of the Eclipse; {E}
''')
    c.p('Chronicle of Legends banners (fleet, stalwart, knave and jinx standards) work for a samurai\'s banner too; the Cavalier tome rates them.',
        'small')
