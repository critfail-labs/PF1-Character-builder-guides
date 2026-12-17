"""Magic Item Guide: creating magic armor and shields, and armor and shield special abilities."""
from .data import gp, n, armor_bonus_price, weapon_bonus_price, base_cost, MW_ARMOR, MW_WEAPON
from .rows import rated


def _ex(ref):
    cs, bp, fp, hs, lt = (base_cost(ref, 'Chain shirt'), base_cost(ref, 'Breastplate'), base_cost(ref, 'Full plate'),
                          base_cost(ref, 'Heavy steel'), base_cost(ref, 'Leather'))
    out = []
    out.append(('+1 chain shirt', f'{n(cs)} chain shirt + {MW_ARMOR} masterwork + {n(armor_bonus_price(1))} (+1)', cs + MW_ARMOR + armor_bonus_price(1)))
    out.append(('+1 mithral chain shirt', f'{n(cs)} + 1,000 mithral (light armor, includes masterwork) + {n(armor_bonus_price(1))}', cs + 1000 + armor_bonus_price(1)))
    out.append(('+2 light fortification mithral breastplate', f'{n(bp)} + 4,000 mithral (medium) + {n(armor_bonus_price(3))} (+2, light fortification +1 = +3)',
                bp + 4000 + armor_bonus_price(3)))
    out.append(('+1 shadow leather armor', f'{n(lt)} + {MW_ARMOR} + {n(armor_bonus_price(1))} + 3,750 (shadow is a flat price)', lt + MW_ARMOR + armor_bonus_price(1) + 3750))
    out.append(('+5 heavy fortification full plate', f'{n(fp)} + {MW_ARMOR} + {n(armor_bonus_price(10))} (+5, heavy fortification +5 = +10)', fp + MW_ARMOR + armor_bonus_price(10)))
    out.append(('+2 heavy steel shield, +1 to bash', f'{n(hs)} + {MW_ARMOR} + {n(armor_bonus_price(2))} (shield +2) + {n(weapon_bonus_price(1))} (a +1 weapon) + {MW_WEAPON} (masterwork weapon)',
                hs + MW_ARMOR + armor_bonus_price(2) + weapon_bonus_price(1) + MW_WEAPON))
    return out


def creating(g, ref, ask):
    c = g.chapter('Making Magic Armor and Shields', 'Enhancement bonuses, special abilities, and what each step costs', key='armor')
    c.p('Armor and shields price exactly like weapons at **half the rate**: the magic costs **total bonus² × 1,000 gp**, on top of a '
        'masterwork suit or shield. Armor and shield enhancement bonuses stack with each other and with the armor or shield bonus itself.', 'body')
    c.callout('tip', 'The recipe: five steps to price any magic armor or shield',
              '**1. Start with masterwork armor or a masterwork shield:** base cost + 150 gp. Mithral, adamantine, dragonhide and most other special '
              'materials already include masterwork ([[ch:materials]]).',
              '**2. Pick an enhancement bonus from +1 to +5.** At least +1 before any special ability.',
              '**3. Add special abilities.** Each "+N" ability adds N to the total bonus, to a maximum total of **+10**.',
              '**4. Price the magic:** total bonus² × 1,000 gp (table below).',
              '**5. Add flat-priced abilities** (shadow +3,750 gp, energy resistance +18,000 gp). They don\'t count toward +10.')
    rows = []
    for b in range(1, 11):
        price = armor_bonus_price(b)
        rows.append([f'+{b}', gp(price), '+' + n(price - armor_bonus_price(b - 1)), str(3 * b) if b <= 5 else '—',
                     'Only with special abilities: enhancement stops at +5' if b > 5 else ('The most enhancement armor can have' if b == 5 else '')])
    c.table(['Total bonus', 'Magic price', 'Cost of this step', 'Min. CL (enh.)', 'Notes'], rows, [0.13, 0.17, 0.17, 0.13, 0.4],
            title='Table: the price of armor\'s or a shield\'s total bonus (Core Rulebook Table 15-3 and 15-29)')
    c.h('Worked examples')
    c.table(['Armor or shield', 'The sum', 'Price'], [[f'**{a}**', b, gp(t)] for a, b, t in _ex(ref)], [0.27, 0.56, 0.17],
            title='Table: magic armor and shield prices, worked out (base costs from the reference files)')
    c.h('The rules that change the price')
    c.table(['Rule', 'What it means'], [
        ['**Masterwork included**', 'All magic armor is masterwork: its armor check penalty is 1 lower.'],
        ['**Shield bashes**', 'A shield\'s enhancement to AC does nothing for a shield bash. To attack with it, also pay for it as a magic weapon (+1 = 2,000 gp, '
                              'plus a 300 gp masterwork weapon), or give it the [[aability:Bashing]] ability.'],
        ['**Armor bonus vs. bracers**', '[[Bracers of Armor]] give an armor bonus too, so they don\'t stack with worn armor. They are for monks and casters '
                                       'with no armor, and they can take armor special abilities.'],
        ['**Caster level**', '3 × the enhancement bonus, or the ability\'s caster level if higher (skippable for +5 to the craft DC).'],
        ['**Odd sizes and shapes**', 'Armor for a Large or non-humanoid creature changes only the mundane cost; masterwork and magic prices stay the same.'],
        ['**Upgrading costs the difference**', 'New price minus old price, with no 50% surcharge (Core Rulebook pg. 553).'],
        ['**Armor only or shield only**', 'Some abilities say "armor quality" or "shield quality" (the grey line on the AoN page): arrow deflection and '
                                          'animated are shields only; shadow, slick and glamered are armor only.'],
    ], [0.25, 0.75], title='Table: magic armor and shield rules (Core Rulebook pg. 461 and 550)')
    c.h('Armor enhancement or a ring?')
    c.p('Armor enhancement is the cheapest AC in the game: +1 for 1,000 gp, the same rate as a [[Cloak of Resistance]] and half the price of a '
        '[[Ring of Protection]] or [[Amulet of Natural Armor]]. Each step costs more than the last, so mix them: the AC ladder in the Min-Max Tome '
        'buys armor +1, shield +1, ring +1, armor +2, amulet +1 and so on. A character without a shield just skips those steps.', 'small')
    c.bottom('Price = armor + 150 masterwork + (total bonus)² × 1,000 + flat extras. Armor and shield enhancement first, then a ring and amulet, and '
             'fortification once enemies with sneak attack or big crits show up.')
    return c


ARMOR_ROWS = '''
5 | Fortification | Light (+1): 25% chance to negate a critical hit or sneak attack. Moderate (+3): 50%. Heavy (+5): 75%. Light fortification is the best +1 armor ability for front-liners; a rogue's sneak attack or a ×4 crit is where characters die.
4 | Spell Resistance | SR 13 (+2), 15 (+3), 17 (+4) or 19 (+5). Too low to matter by the time you can afford it, and it blocks friendly spells too. Worth it only against enemy casters at the level it is bought.
4 | Ghost Touch | Armor and enhancement bonuses count against incorporeal attackers. +3 is steep, but incorporeal touch attacks drain and kill. Late game, for the front line.
4 | Invulnerability | DR 5/magic. Good at 8th to 10th level; by 12th most attackers have magic weapons.
4 | Spell Dodging | +4 dodge AC against spell and spell-like attacks (rays, touch spells). Cheap insurance against ray-heavy casters.
4 | Wild | Keep your armor and shield bonus in wild shape. Required for a druid or shifter who fights in animal form.
4 | Champion | +2 sacred AC against your smite evil or challenge target. Good paladins and cavaliers only (dastard is the evil version).
4 | Benevolent | When you aid another to give an ally AC, add the armor's enhancement bonus to it. Stronger with Bodyguard.
3 | Balanced | As an immediate action, move the armor's enhancement bonus to one save (chosen when made) until your next turn. Medium armor only. An emergency save boost.
3 | Bolstering | +2 competence on saves against a creature's abilities after you damage it. Medium or heavy armor or a shield (not a buckler).
3 | Defiant | +2 enhancement to AC and DR 2/— against one creature type, like bane for armor. Great in a campaign with one enemy type.
3 | Deathless | Absorbs 10 positive or negative energy damage per attack and a 25% chance to ignore negative levels. Armor only. For undead campaigns.
3 | Impervious | Double the enhancement bonus to hardness and hit points. Stops sunder.
3 | Mirrored | Roll the miss chance twice when averting your eyes from a gaze, and add the enhancement bonus to touch AC against rays. Metal armor or shields only.
3 | Stanching | Reduces bleed damage by the enhancement bonus and helps you stabilize. Cheap if bleed is common.
3 | Spell Storing | Stores a touch spell of up to 3rd level that goes off on a creature that hits you in melee.
3 | Arrow Catching | Shield: +1 deflection AC against ranged weapons, and draws shots aimed at allies within 5 feet.
3 | Arrow Deflection | Shield: once a round, a Reflex save (DC 20 + enhancement) to deflect a ranged weapon. Shield Focus users like it.
3 | Animated | Loose it as a move action and it defends you on its own for 4 rounds, so your hands are free. Good for two-handed fighters who want a shield bonus.
3 | Bashing | Shield bashes as if two sizes larger, +1 attack and damage. For shield-bash builds.
2 | Blinding | Shield flashes twice a day: Reflex DC 14 or blinded 1d4 rounds. The DC falls off fast.
2 | Reflecting | Shield: spell turning once a day. +5 is a lot for one use.
2 | Brawling | +2 unarmed attack and damage, and grapple. Light armor only. A +3 for +2: monks and brawlers get more from an amulet of mighty fists.
2 | Titanic | Count as one size larger against swallow whole and trample, enlarge person once a day, and a once-a-minute bonus to a Strength or maneuver check. Raises the armor check penalty.
2 | Warding | End challenge, judgment and smite effects on you once a day.
'''

ARMOR_FLAT = '''
4 | Shadow | +5 competence on Stealth. The standard sneaky armor ability; improved (+10) and greater (+15) versions exist.
3 | Slick | +5 competence on Escape Artist. Grappled often? It also helps escape webs.
3 | Glamered | The armor looks like normal clothes. For infiltrators and social campaigns.
3 | Energy Resistance | Absorbs the first 10 points of one energy type per attack. Improved (20) and greater (30) versions exist. A [[Ring of Energy Resistance]] does the same from a ring slot for less.
3 | Expeditious | Three times a day, +10 ft. speed for 1 round as a swift action.
3 | Determination | Once a day, at 0 hit points or less, a breath of life on yourself. Expensive, but it works when no one else can act.
3 | Righteous | Righteous might once a day for 10 rounds (good). Unrighteous (evil), vigilant (law) and unbound (chaos) are the same. Size, Strength and DR in one item.
2 | Etherealness | Ethereal once a day for as long as you like. A great escape, at a great price.
'''


def ability_chapter(g, ref, ask):
    c = g.chapter('Armor and Shield Special Abilities', 'What each one costs and does, best first', key='armor-abilities')
    c.p('"+1" or "+3" under a name adds to the armor\'s total bonus ([[ch:armor]]); a gold price is added on top. Fortification and spell resistance '
        'come in grades: the price line lists each.', 'body')
    rated(c, ref, 'aability', ARMOR_ROWS, title='Table: armor and shield abilities priced as a bonus (best first)')
    rated(c, ref, 'aability', ARMOR_FLAT, title='Table: armor and shield abilities with a flat gold price')
    c.p('Every other official armor and shield ability, with its price, caster level and what it does, is in [[ch:cat-armor]].', 'small')
    c.bottom('Light fortification on the front line, spell dodging against rays, wild for wild-shapers, shadow for scouts. Most flat-price '
             'abilities are cheaper as a separate wondrous item in an empty slot.')
    return c
