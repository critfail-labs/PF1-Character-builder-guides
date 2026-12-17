"""Antipaladin tome: all 9 antipaladin archetypes, rated. Summaries were written from each archetype's text in builder-ref
(text/archetypes.json); /tmp/ap/arch.txt holds the dump. replaces= is given where the stored list mixes in altered features."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 9 antipaladin archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Dread Vanguard]] (an aura that buffs the whole party, in place of spells), [[Knight of the Sepulcher]] '
             '(immunities and fortification that turn you undead at 20th), [[Insinuator]] (any evil alignment, bonus combat feats and '
             'self-healing) and [[Fearmonger]] (heal yourself whenever foes fail fear saves). [[Iron Tyrant]] suits a sword-and-board tank.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to one faith or order are Ask Your GM '
        f'#{ask["regional"]}. An archetype that gives up spells also loses spell trigger and spell completion items unless its text says '
        f'otherwise.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Dread Vanguard | Beacon of evil: spend a touch of corruption use (one extra use at 4th and every 4 levels) for a 30-ft. aura that gives you and allies +1 morale to AC, attack and damage for a minute; fast healing 3 and ranged touches of corruption at 8th; +2 at 12th, when you may also widen one of your other auras to 30 ft.; fast healing 5 at 16th; +4, 60 ft. and +1d6 unholy damage at 20th. Dark emissary at 14th. No spells. | replaces=spells, aura of sin
4 | Knight of the Sepulcher | Touch of the crypt at 5th (+2 against mind-affecting, death and poison, healed by negative energy, 25% fortification); immunity to poison and darkvision at 8th; immune to energy drain at 10th; 75% fortification and many immunities at 15th; DR 5/bludgeoning and good at 17th; undead at 20th. No fiendish boon. | replaces=fiendish boon, aura of despair, the 10th-level smite, aura of vengeance, aura of sin, 15th-level cruelty, aura of depravity, unholy champion
4 | Insinuator | Any evil alignment; invoke an outsider each day. Smite impudence (Cha to hit, half level to damage, temporary hit points) against foes not of that alignment; selfish healing (lay on hands on yourself) and greeds (mercies on yourself); a bonus combat feat at 4th and every 3 levels in place of spells; buffing auras for allies. | replaces=aura of evil, smite good, touch of corruption, aura of cowardice, plague bringer, cruelty, spells, aura of despair, aura of vengeance, aura of sin, aura of depravity, unholy champion
4 | Fearmonger | Feed on fear at 2nd: the first creature each round that fails a save against your fear effect heals you 1 per two levels (or gives temporary hit points), 1/2 level + Cha times a day. Fixed cruelties (shaken, dazed, frightened) and panicked at 12th. Loses touch of corruption, so cruelties need another way to land (Ask Your GM). | replaces=touch of corruption. alters cruelty; ask={ask["interactions"]}
3 | Iron Tyrant | Improved Unarmed Strike and sacred-weapon gauntlet damage at 2nd; a bonus armor or shield combat feat at 3rd and every 3 levels; unstoppable in heavy armor at 4th; the boon goes into your armor (dastard, fortification, invulnerability, spell resistance, unrighteous). | replaces=touch of corruption, cruelty, channel negative energy, fiendish boon
3 | Seal-Breaker | Mindless undead leave you alone (3rd); corpse rider at 5th: a fiendish weapon, or an undead mount at your full level as a druid\'s companion; aura of death for undead allies (8th); aura of rebirth raises a slain foe as a mohrg (11th). Serves the Hidden Tyrant King. | replaces=aura of cowardice, aura of despair, aura of vengeance. alters fiendish boon; {R}
3 | Blighted Myrmidon | Smite nature in place of smite good: works on any animal, plant or vermin regardless of alignment, with the first-hit bonus against elementals, fey and druids, hunters, rangers and shifters. Summon nature\'s ally as the servant boon; aura of decay at 11th; enervating touch at 15th. |
2 | Rough Rampager | Bleed-themed auras: worse checks against bleeding and dying (3rd), 1 bleed a round to injured enemies near you (8th), and enemy healing fails near you (14th). Weaker than the auras it replaces. Hidden World-Eater only. | {R}
2 | Tyrant | Lawful evil, may work with good allies while manipulating them; Diplomacy instead of Ride as a class skill; a lawful evil servant. Official FAQ: the weapon boon takes axiomatic instead of anarchic, and anti-chaos spells replace anti-law ones. | replaces=-. alters code of conduct, class skills, fiendish boon
''', extra='replaces', sort=True)
