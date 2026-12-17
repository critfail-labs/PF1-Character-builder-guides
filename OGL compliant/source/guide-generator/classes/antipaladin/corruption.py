"""Antipaladin tome: touch of corruption, cruelties and channel negative energy; the fiendish boon (weapon and servant).

Every rule here is from the antipaladin class text (text/classes.json). Weapon property costs and effects are from each property's item
record in builder-ref. The reference files have no class-option group for cruelties, so cruelty rows link to the Antipaladin class entry.
"""


def touch_of_corruption(g, ask):
    c = g.chapter('Touch of Corruption and Cruelties', 'Wounds that carry a curse; channel negative energy', key='touch-of-corruption')
    c.bottom('Touch of corruption is your damage-and-debuff button: a standard-action touch that deals 1d6 per two levels and adds one cruelty '
             'the target must save against. Pick cruelties that end fights: sickened or shaken at 3rd, staggered at 6th, nauseated or '
             'frightened at 9th, stunned or paralyzed at 12th. Your auras of cowardice and despair make every one of those saves harder.')
    c.table(['Antipaladin level', '2', '4', '6', '8', '10', '12', '14', '16', '18', '20'], [
        ['Touch damage', '1d6', '2d6', '3d6', '4d6', '5d6', '6d6', '7d6', '8d6', '9d6', '10d6 (max at 20th)'],
        ['Uses a day', '1 + Cha', '2 + Cha', '3 + Cha', '4 + Cha', '5 + Cha', '6 + Cha', '7 + Cha', '8 + Cha', '9 + Cha', '10 + Cha'],
    ], [0.19] + [0.081] * 10, small=True, title='Touch of corruption by level')
    c.table(['', 'How it works'], [
        ['**Action**', 'A standard-action melee touch attack that doesn\'t provoke. Not a swift action, so it costs you a full attack; most '
                       'builds use it on a foe that must be shut down, not every round.'],
        ['**Cruelty**', 'Each damaging touch adds one cruelty you know, chosen when you touch. The target saves (Fortitude, DC 10 + 1/2 your '
                        'level + Cha) or suffers it; it takes the damage either way.'],
        ['**Undead**', 'The same touch heals an undead creature 1d6 per two levels instead.'],
        ['**Feats**', 'Anything that works with lay on hands works with touch of corruption: [[Extra Lay On Hands]] gives two more uses, and '
                      '[[Crusader\'s Fist]] adds it to an unarmed strike.'],
        ['**Channel energy**', 'From 4th, spend two uses to channel negative energy as a cleric of your level (1d6 per two levels, rounded up, '
                               'in a 30-ft. burst, Cha-based). It harms the living and heals undead. [[Channel Smite]] puts it into a weapon '
                               'hit against a living foe.'],
    ], [0.18, 0.82], small=False)
    c.h('Cruelties')
    c.p('You learn one cruelty at 3rd level and one more every three levels (6 by 18th). Each list opens at the level shown; a cruelty can\'t be '
        'changed once chosen. Durations count your antipaladin level. A drow\'s favored class option adds +1/4 cruelty a level. The '
        '[[Fearmonger]] must take shaken, dazed and frightened and also gains panicked at 12th.', 'small')
    c.rated('cruelty', '''
5 | Sickened | –2 on attacks, damage, saves and checks for 1 round per level. The best 3rd-level pick for a fighter. | lvl=3; db=Antipaladin
4 | Shaken | Shaken for 1 round per level; the gate to frightened. Stacks with aura of cowardice and Intimidate. | lvl=3; db=Antipaladin
3 | Fatigued | Fatigued with no duration limit; the gate to exhausted. | lvl=3; db=Antipaladin
5 | Staggered | Staggered for 1 round per two levels: one action a turn, no full attacks. Ends a martial foe\'s threat. | lvl=6; db=Antipaladin
4 | Dazed | Dazed for 1 round: no actions. Short, but strong when your party acts next. | lvl=6; db=Antipaladin
3 | Diseased | The target contracts a disease as contagion. Slow; plague bringer keeps you safe from it. | lvl=6; db=Antipaladin
5 | Nauseated | Nauseated for 1 round per three levels: only a move action. Needs sickened. | lvl=9; db=Antipaladin
4 | Frightened | Frightened for 1 round per two levels: the foe flees. Needs shaken; creatures immune to fear lose that immunity near you. | lvl=9; db=Antipaladin
4 | Cursed | The target is cursed as bestow curse (CL = your level). Permanent until removed. | lvl=9; db=Antipaladin
3 | Exhausted | Exhausted with no duration limit. Needs fatigued. | lvl=9; db=Antipaladin
2 | Poisoned | Poisoned as the poison spell (CL = your level). | lvl=9; db=Antipaladin
5 | Stunned | Stunned for 1 round per four levels: drops what it holds and loses its Dex to AC. | lvl=12; db=Antipaladin
4 | Paralyzed | Paralyzed for 1 round: helpless, so a coup de grace is possible. | lvl=12; db=Antipaladin
4 | Blinded | Blinded for 1 round per level. | lvl=12; db=Antipaladin
2 | Deafened | Deafened for 1 round per level. Rarely matters. | lvl=12; db=Antipaladin
''', title='Cruelties, rated', sort=False)
    c.callout('tip', 'Plan cruelties for your party',
              'You get cruelties at 3rd, 6th, 9th, 12th, 15th and 18th. A martial default: sickened, staggered, nauseated, stunned, then '
              'shaken and frightened. A fearmonger or Intimidate build: shaken, staggered, frightened, stunned. Because the cruelty rides on a '
              'standard-action touch, the best cruelties stop the target acting at all.')


def fiendish_boon(g, ask):
    c = g.chapter('Fiendish Boon', 'A weapon that grows to +6, or a fiendish servant that never leaves', key='fiendish-boon')
    c.bottom(f'Take the weapon unless you want a summoner\'s companion. It adds up to +6 of enhancement or properties for a minute a level and '
             f'adapts to each fight: unholy against good foes, speed for an extra attack, keen on a high-threat weapon. The servant is a '
             f'summoned chaotic evil creature or fiendish animal that stays until slain, from summon monster III at 5th to IX at 17th '
             f'(Ask Your GM #{ask["servant"]}).')
    c.table(['Antipaladin level', '5', '8', '9', '11', '13', '14', '17', '20'], [
        ['Weapon bonus', '+1', '+2', '+2', '+3', '+3', '+4', '+5', '+6'],
        ['Uses a day (weapon or servant call)', '1', '1', '2', '2', '3', '3', '4', '4'],
        ['Servant (summon monster)', 'III', 'IV', 'V', 'VI', 'VII', 'VII', 'IX', 'IX'],
    ], [0.30] + [0.0875] * 8, small=True, title='Fiendish boon by level')
    c.table(['', 'Weapon boon'], [
        ['**Action and duration**', 'A standard action calls a fiendish spirit into the weapon for 1 minute per antipaladin level. It sheds '
                                    'unholy light as a torch.'],
        ['**Bonus**', 'Add the bonus as enhancement (to a maximum of +5) or spend it on properties: anarchic (+2), flaming (+1), flaming burst '
                      '(+2), keen (+1), speed (+3), unholy (+2), vicious (+1), vorpal (+5), wounding (+2). A nonmagical weapon needs +1 '
                      'enhancement first. Duplicate properties don\'t stack. Only one end of a double weapon.'],
        ['**If it breaks**', 'Lose the boon for 30 days or until you gain a level, with –1 on attack and weapon damage meanwhile.'],
        ['**Good picks**', 'Against good foes: [[Unholy]] (+2d6 against good). Against anything: [[Vicious]] (+2d6, 1d6 to you) at 5th, '
                           '[[Speed]] from 11th, [[Keen]] on a high-threat weapon, [[Wounding]] for bleed. The [[Tyrant]] takes axiomatic '
                           'instead of anarchic (official FAQ).'],
    ], [0.18, 0.82], small=False)
    c.table(['', 'Servant boon'], [
        ['**What you get**', 'One creature, as summon monster III but permanent, that must have the chaotic and evil subtypes or be a fiendish '
                             'animal. You may change it when you gain a level. The spell level rises by one at 7th and every two levels '
                             'after, to IX at 17th.'],
        ['**Calling it**', 'Once a day at 5th (+1 use every four levels), a full-round action calls it to your side, as a spell of 1/3 your level.'],
        ['**Later**', 'At 11th it gains the advanced template; at 15th spell resistance equal to your level + 11.'],
        ['**If it dies**', 'No new servant for 30 days or until you gain a level, with –1 on attack and weapon damage meanwhile.'],
    ], [0.18, 0.82], small=False)
    c.rated('boon', '''
5 | Weapon boon | Free enhancement or unholy, speed and vicious on demand, a minute a level. The default for every melee build. | lvl=5; db=Antipaladin
3 | Servant boon | A permanent summoned ally that grows with you. Strong at 5th to 9th; it falls behind a full companion later unless your GM allows strong summon choices. | lvl=5; db=Antipaladin
''', title='Which boon?')
    c.p('Archetypes change the boon: the [[Iron Tyrant]] bonds their armor (dastard, fortification, invulnerability, spell resistance, '
        'unrighteous), the [[Seal-Breaker]] can raise an undead mount instead, the [[Blighted Myrmidon]] calls a nature\'s ally, the '
        '[[Insinuator]]\'s weapon or servant follows the outsider they invoke, and the [[Knight of the Sepulcher]] gives the boon up. See '
        '[[ch:archetypes]].', 'small')
