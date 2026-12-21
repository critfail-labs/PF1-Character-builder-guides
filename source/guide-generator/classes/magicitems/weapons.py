"""Magic Item Guide: creating magic weapons (pricing recipe, tables, worked examples) and weapon special abilities."""
from .data import (gp, n, weapon_bonus_price, base_cost, abilities, MW_WEAPON, MW_AMMO, WEAPON_K)
from .rows import rated


def _ex(ref):
    """Worked examples, each computed from builder-ref base costs: (item, the sum written out, total)."""
    ls, gs, bow, qs, arrows = (base_cost(ref, 'Longsword'), base_cost(ref, 'Greatsword'), base_cost(ref, 'Composite longbow'),
                               base_cost(ref, 'Quarterstaff'), base_cost(ref, 'Arrows (20)'))
    out = []
    t = ls + MW_WEAPON + weapon_bonus_price(1)
    out.append(('+1 longsword', f'{n(ls)} longsword + {MW_WEAPON} masterwork + {n(weapon_bonus_price(1))} (+1)', t))
    t = ls + MW_WEAPON + weapon_bonus_price(2)
    out.append(('+1 flaming longsword', f'{n(ls)} + {MW_WEAPON} + {n(weapon_bonus_price(2))} (+1 enhancement, flaming +1 = +2 total)', t))
    t = ls + MW_WEAPON + weapon_bonus_price(5)
    out.append(('+2 keen speed longsword', f'{n(ls)} + {MW_WEAPON} + {n(weapon_bonus_price(5))} (+2, keen +1, speed +3 = +5 total)', t))
    t = gs + 3000 + weapon_bonus_price(3)
    out.append(('+1 holy adamantine greatsword', f'{n(gs)} + 3,000 adamantine (includes masterwork) + {n(weapon_bonus_price(3))} (+1, holy +2 = +3)', t))
    t = 2 * ls + MW_WEAPON + weapon_bonus_price(1) + 2000
    out.append(('+1 cold iron longsword', f'{n(2 * ls)} (cold iron doubles the base cost) + {MW_WEAPON} + {n(weapon_bonus_price(1))} + 2,000 (enchanting cold iron)', t))
    t = bow + MW_WEAPON + weapon_bonus_price(1) + 1000
    out.append(('+1 adaptive composite longbow', f'{n(bow)} + {MW_WEAPON} + {n(weapon_bonus_price(1))} + 1,000 (adaptive is a flat price)', t))
    t = qs + 2 * MW_WEAPON + 2 * weapon_bonus_price(1)
    out.append(('+1/+1 quarterstaff', f'{n(qs)} + {2 * MW_WEAPON} (masterwork twice) + {n(2 * weapon_bonus_price(1))} (each end is a +1 weapon)', t))
    each = arrows / 20
    t = 50 * (each + MW_AMMO) + weapon_bonus_price(1)
    out.append(('50 +1 arrows', f'50 × ({each:g} arrow + {MW_AMMO} masterwork) + {n(weapon_bonus_price(1))} (one price covers 50)', t))
    return out


def creating(g, ref, ask):
    c = g.chapter('Making a Magic Weapon', 'Enhancement bonuses, special abilities, and the gold cost of each step', key='weapons')
    c.p('Every magic weapon is priced the same way, whether you buy it, craft it or upgrade it. The weapon\'s **total bonus** is its enhancement '
        'bonus plus the "+N" of each special ability, and the magic costs **total bonus² × 2,000 gp**. Add the masterwork weapon underneath, and any '
        'ability with a flat gold price on top.', 'body')
    c.callout('tip', 'The recipe: five steps to price any magic weapon',
              '**1. Start with a masterwork weapon.** Base weapon cost + 300 gp (Core Rulebook pg. 149). A special material may replace this step: '
              'adamantine and mithral prices already include masterwork ([[ch:materials]]).',
              '**2. Pick an enhancement bonus from +1 to +5.** A weapon needs at least +1 before it can have any special ability.',
              '**3. Add special abilities.** Each "+N" ability adds N to the total bonus. The total can\'t pass **+10**, and a weapon can\'t have the same ability twice.',
              '**4. Price the magic:** total bonus² × 2,000 gp, from the table below.',
              '**5. Add flat-priced abilities and material surcharges** (dueling +14,000 gp, cold iron +2,000 gp to enchant). They don\'t count toward the +10 limit.')
    rows = []
    for b in range(1, 11):
        price = weapon_bonus_price(b)
        step = price - weapon_bonus_price(b - 1)
        note = {1: 'Overcomes DR/magic', 3: 'Counts as cold iron and silver for DR', 4: 'Counts as adamantine for DR (not hardness)',
                5: 'Counts as aligned for DR; the most enhancement a weapon can have'}.get(b, 'Only with special abilities: enhancement stops at +5')
        if b == 10: note = 'The hard cap on total bonus (official FAQ, Weapon Bonuses)'
        rows.append([f'+{b}', gp(price), '+' + n(step), str(3 * b) if b <= 5 else '—', note])
    c.table(['Total bonus', 'Magic price', 'Cost of this step', 'Min. CL (enh.)', 'Notes'], rows, [0.13, 0.17, 0.17, 0.13, 0.4],
            title='Table: the price of a weapon\'s total bonus (Core Rulebook Table 15-8 and 15-29)')
    c.p('The DR column is the rule for enhancement bonuses overcoming damage reduction (Core Rulebook pg. 562; the official FAQ on the amulet of mighty fists '
        'confirms it applies to that amulet too). Only a weapon\'s own enhancement counts: an archer\'s +3 bow makes its arrows magic, but not cold iron or silver '
        '(official FAQ, Magic Ranged Weapons and Ammunition). **Caster level:** an item with only an enhancement bonus needs a creator of caster level 3 × the bonus; '
        'with an ability, the higher of that and the ability\'s caster level (both can be skipped for +5 to the craft DC: [[ch:crafting]]).', 'small')
    c.h('Worked examples')
    c.table(['Weapon', 'The sum', 'Price'], [[f'**{a}**', b, gp(t)] for a, b, t in _ex(ref)], [0.25, 0.58, 0.17],
            title='Table: magic weapon prices, worked out (base costs from the reference files)')
    c.h('The rules that change the price')
    c.table(['Rule', 'What it means for the price'], [
        ['**Enhancement +5 cap**', 'Enhancement stops at +5; past that, only special abilities raise the total (to +10). [[wability:Bane]] can push the '
                                   'enhancement past +5, but only against its foe (official FAQ, Weapon Bonuses).'],
        ['**Masterwork is included, not stacked**', 'All magic weapons are masterwork. The masterwork +1 on attacks doesn\'t stack with the magic enhancement bonus.'],
        ['**Double weapons**', 'Each end is a separate weapon: pay masterwork twice and enchant each end on its own (Core Rulebook pg. 551).'],
        ['**Ammunition**', 'One price buys 50 arrows, bolts or bullets. A bow\'s and its arrow\'s enhancement don\'t stack: use the higher. A magic arrow '
                           'is destroyed when it hits and breaks half the time when it misses.'],
        ['**Ranged weapons share alignment**', 'Ammunition fired from a +1 or better bow counts as magic, and from a holy bow as good, for DR.'],
        ['**Extra dice don\'t multiply**', 'Flaming, frost, shock and other extra dice are never multiplied on a critical hit. Burst abilities add their own crit dice instead.'],
        ['**Upgrading costs the difference**', 'Turning a +1 sword into a +2 flaming sword costs the price of the new weapon minus the old one. Weapons are '
                                              'not "worn in a slot", so there is no 50% surcharge (Core Rulebook pg. 553, Adding New Abilities).'],
        ['**Glow, hardness and hit points**', 'The creator decides if it glows. Each +1 of enhancement adds +2 hardness and +10 hit points.'],
        ['**Odd sizes**', 'A weapon for a Large or Tiny creature changes only the mundane cost; masterwork and magic prices stay the same.'],
    ], [0.27, 0.73], title='Table: magic weapon rules (Core Rulebook pg. 468)')
    c.h('Upgrade costs: what the next step costs you')
    rows = []
    for frm in range(1, 10):
        row = [f'+{frm}']
        for to in range(2, 11):
            row.append(n(weapon_bonus_price(to) - weapon_bonus_price(frm)) if to > frm else '')
        rows.append(row)
    c.table(['From → to', *[f'+{t}' for t in range(2, 11)]], rows,
            [0.1] + [0.1] * 9, title='Table: gold to upgrade a weapon\'s total bonus (buying; crafting costs half)')
    c.h('Enhancement or special abilities?')
    c.p('A +1 of enhancement gives +1 to hit and +1 damage on every attack. A +1 ability such as [[wability:Flaming]] gives 3.5 damage and no '
        'attack bonus. So, at the same price:', 'body')
    c.bullets([
        '**Buy +1 enhancement first.** It overcomes DR/magic, and every special ability needs it.',
        '**Then take the cheap damage abilities.** A +1 flaming or [[wability:Shock]] weapon (8,315 gp for a longsword) out-damages a +2 weapon at the same price; '
        'take a second energy type before raising the enhancement to +3.',
        '**Raise enhancement to +3, +4 and +5 when you need DR-beating.** +3 counts as cold iron and silver, +4 as adamantine, +5 as aligned. '
        'A party that meets many devils or demons values +5 more.',
        '**Save the expensive abilities for later.** [[wability:Speed]] (+3) is the best one-ability upgrade for anyone who full-attacks, but only once '
        'you lack [[Haste]] in the party. [[wability:Keen]] only pays on weapons with a wide crit range (scimitar, rapier, falchion).',
        '**Spellcasters in the party change the maths.** [[Greater Magic Weapon]] gives +1 enhancement per four caster levels for hours: if your caster '
        'will cast it every day, spend your own gold on special abilities and let the spell provide the enhancement.',
    ], 'small')
    c.bottom('Price = weapon + 300 masterwork + (total bonus)² × 2,000 + flat extras. Enhancement to +1, cheap damage abilities next, then enhancement '
             'for DR; never more than +5 enhancement or +10 total.')
    return c


WEAPON_ROWS = '''
5 | Flaming | +1d6 fire on every hit, on command. The standard first ability: the cheapest +3.5 damage per hit in the game. Frost, shock and corrosive work the same with another energy type: take two different types before any burst ability, so one resistance never stops them all.
4 | Frost | As flaming, cold. Pick a different energy type from your first one.
4 | Shock | As flaming, electricity. Fewer monsters resist electricity than fire.
4 | Corrosive | As flaming, acid. Acid is the least resisted of the four common energy types.
5 | Speed | One extra attack at full bonus when you full-attack. Doesn't stack with haste or a second speed weapon (official FAQ, Speed Weapons). The best +3 ability for a character who full-attacks without a haste caster.
5 | Holy | Good-aligned (beats DR/good) and +2d6 against evil creatures, which is most of what you fight. Gives a negative level to an evil wielder.
4 | Bane | +2 enhancement and +2d6 damage against one creature type. Great on ammunition and backup weapons, or when the campaign has one enemy type (undead, dragons, giants). Can exceed +5 enhancement against that foe.
4 | Keen | Doubles the threat range. Only piercing or slashing melee weapons. Doesn't stack with Improved Critical or keen edge: buy one, not both. Best on 18-20 weapons. | eitr=4:EitR makes Improved Critical cover a whole weapon group, so keen still competes with it the same way.
4 | Agile | Dexterity to damage instead of Strength for a character with Weapon Finesse. A Dex fighter's main damage fix. | eitr=4:Weapon Finesse is removed (everyone may finesse light and agile weapons), so the "has Weapon Finesse" requirement needs a ruling.; ask=ASK_FINESSE
4 | Ghost Touch | Full damage to incorporeal creatures (no 50% miss for magic weapons). Every party needs one ghost touch weapon by the mid levels.
4 | Defending | Move any part of the enhancement bonus to AC each turn, but only on a turn you attack with the weapon (official FAQ, Defending Weapon Property). Best on high-enhancement weapons.
4 | Seeking | Ranged weapons ignore concealment miss chances. Archers' answer to blur, displacement and fog.
4 | Distance | Doubles a ranged weapon's range increment. Cheap and lets an archer stay out of reach. Low priority once you have Far Shot.
4 | Training | The wielder gains one combat feat while the weapon is drawn (must meet its prerequisites, and it can't be a prerequisite for other feats). A cheap feat for a +1. | ask=ASK_TRAINING
4 | Furious | +2 enhancement while raging. A barbarian's +1 that is worth +2.
4 | Impact | Damage as one size larger and a bull rush bonus. Only non-light melee weapons. Doesn't stack with lead blades (official FAQ, Impact). +2 for about +1 damage die step.
3 | Allying | Move part of the enhancement bonus to an ally's weapon each turn. Useful when a weaker ally lacks a magic weapon.
3 | Called | Teleport the weapon to your hand as a swift action from up to 100 feet. Stops disarm and theft cold.
3 | Thundering | +1d8/2d8/3d8 sonic on a critical hit (×2/×3/×4) and a deafening save. Strong on ×3 and ×4 weapons.
3 | Flaming Burst | Flaming plus +1d10 fire on a critical (+2d10 on ×3, +3d10 on ×4). Only worth it over flaming plus a second energy type on high-crit builds.
3 | Spell Storing | Store a targeted spell of up to 3rd level and release it free on a hit. A caster refills it daily: harm-type touches, dispel magic or debuffs.
3 | Merciful | +1d6 nonlethal damage, switchable. Take prisoners without penalty.
3 | Menacing | +2 more flanking bonus for every ally flanking a creature next to you. Good for a melee party that flanks.
3 | Courageous | A morale bonus on saves against fear equal to the enhancement bonus (official FAQ, Courageous Weapon Property).
3 | Mighty Cleaving | One more attack in a Cleave chain. Only for Cleave users.
3 | Returning | A thrown weapon returns before your next turn. Needed for a thrown-weapon build without a blinkback belt.
3 | Ki Focus | Monks' ki strike, quivering palm and Stunning Fist work through the weapon.
3 | Disruption | Bludgeoning weapons only: undead struck must save (Will DC 14) or be destroyed. Strong early in an undead campaign; the DC stays at 14.
3 | Heartseeker | Melee weapons ignore concealment miss chances against most living targets.
3 | Huntsman | +1d6 damage to creatures you tracked in the last day, and Survival bonuses. A ranger's or slayer's ability.
3 | Answering | +4 enhancement (max +5) for swashbuckler opportune parry and riposte. Swashbucklers only.
3 | Valiant | +1d6 damage against the target of your cavalier challenge, and disarm/sunder bonuses. Cavaliers only.
3 | Conductive | Spend two uses of a touch-attack class ability (domain or bloodline power, lay on hands) to deliver one through a weapon hit, once a round. Strong with sorcerer and cleric touch powers.
3 | Cunning | +4 to confirm crits if you have 5 ranks in the Knowledge skill for the target. Cheap crit insurance.
3 | Limning | Outlines invisible or displaced creatures in faerie fire on a hit.
3 | Planar | Ignores 5 points of outsiders' DR.
3 | Vicious | +2d6 damage to the foe and 1d6 to you on every hit. Average +7 to them, 3.5 to you: fine with fast healing or a healer.
3 | Brilliant Energy | Ignores armor and shield bonuses (touch attacks) against living creatures. Can't harm undead, constructs or objects. +4 for touch AC: only for builds that miss a lot.
3 | Dancing | Fights alone for 4 rounds. +4 for a second weapon you can't flank with: a poor deal.
3 | Igniting | Flaming plus sets the target on fire on a crit. A burst alternative.
2 | Throwing | Gives a melee weapon a 10-foot range increment. Rarely worth a +1.
2 | Wounding | 1 bleed per hit, stacking. +2 for a few points a round: weak until long fights.
2 | Vorpal | Beheads on a confirmed natural 20, and only against creatures that can lose their heads. +5 for a rare instant kill.
2 | Endless Ammunition | Bows and crossbows make their own nonmagical arrows. +2 for saving a few gold: buy arrows instead.
2 | Defiant | Keeps the weapon in hand while stunned or unconscious and helps stabilize. Narrow.
2 | Nimble Shot | Ranged weapon doesn't provoke when fired. +4 for something Point-Blank Master or a style does cheaper.
2 | Second Chance | Bows: once per round a missed arrow swerves and attacks again at the same bonus. Good, but +4 is a lot next to speed (+3).
'''

WEAPON_ROWS_FLAT = '''
4 | Adaptive | Composite bow whose Strength rating matches the wielder. A flat 1,000 gp: every archer with Strength buys it.
3 | Glamered | The weapon looks like another object and doesn't radiate magic. For infiltrators.
2 | Dueling | +4 initiative, +2 disarm and feint, for 14,000 gp flat. The initiative bonus is enhancement, so it doesn't stack with other enhancement initiative. | eitr=2:Its "can be used with Weapon Finesse" weapon limit needs a ruling (EitR removes the feat).; ask=ASK_FINESSE
3 | Transformative | Change into any melee weapon of the same shape and handedness. Lets one weapon cover every weapon group feat and favored weapon.
'''


def ability_chapter(g, ref, ask):
    c = g.chapter('Weapon Special Abilities', 'What each one costs and does, best first', key='weapon-abilities')
    c.p('"+1" or "+2" under a name means the ability adds that much to the weapon\'s total bonus ([[ch:weapons]]); a gold price is added on top. '
        'These tables cover the abilities worth knowing.', 'body')
    text = WEAPON_ROWS.replace('ASK_FINESSE', str(ask['finesse'])).replace('ASK_TRAINING', str(ask['training']))
    rated(c, ref, 'wability', text, title='Table: weapon special abilities priced as a bonus (best first)')
    rated(c, ref, 'wability', WEAPON_ROWS_FLAT.replace('ASK_FINESSE', str(ask['finesse'])), title='Table: weapon special abilities with a flat gold price')
    c.p('Every other official weapon ability, with its price, caster level and what it does, is in [[ch:cat-weapons]].', 'small')
    c.bottom('Two energy types, then speed or holy, then enhancement for DR. Keen only on wide-crit weapons, bane on arrows and backups, '
             'ghost touch somewhere in the party.')
    return c
