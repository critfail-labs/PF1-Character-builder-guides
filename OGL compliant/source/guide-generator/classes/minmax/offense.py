"""Min-Max Tome: attack rolls, damage, combat maneuvers, initiative."""
from . import src

ATTACK_ROWS = '''
base | Base attack bonus + ability | — | Str for melee and thrown, Dex for ranged. [[Weapon Finesse]] lets light and finesse melee weapons use Dex | get=class; lasts=always; eitr=Weapon Finesse is removed: anyone may use Dex to hit with finesse (light) weapons, and agile weapons (rapier, whip, spiked chain, elven curve blade)
enhancement | Magic weapon | +1 to +5 | 2,000 gp × bonus² plus the masterwork weapon. Doesn\'t stack with masterwork\'s +1 | get=2k/8k/18k/32k/50k; lasts=held
- | Masterwork weapon | +1 | Attack only; replaced by any magic enhancement | get=+300 gp; lasts=held
- | [[Magic Weapon]] | +1 | One weapon, 1 min/lvl. Until you own a magic weapon
- | [[Magic Weapon, Greater]] | +1 to +5 | +1 per 4 caster levels; 1 hour/level. A cheap +5 for a party with a caster
- | [[Amulet of Mighty Fists]] | +1 to +5 | Unarmed strikes and natural weapons; 4,000 gp × bonus² (slotted at double the weapon price)
- | [[Magic Fang, Greater]] | +1 to +5 | Natural weapons or unarmed strike; +1 per 4 CL, 1 hr/lvl
morale | [[Bless]] | +1 | Allies in 50 ft, 1 min/lvl. The cheapest party buff
- | [[Heroism]] | +2 | 10 min/lvl, touch; also saves and skills
- | [[Good Hope]] | +2 | Also damage, saves, skills and checks; a group
- | [[Heroism, Greater]] | +4 | Plus fear immunity and temporary hit points
luck | [[Prayer]] | +1 | Also damage, saves, skills; foes take –1 (a 2-point swing)
- | [[Divine Favor]] | +1 to +3 | +1 per 3 caster levels; also damage; personal, 1 minute
- | [[Divine Power]] | +1 to +6 | +1 per 3 caster levels; also damage, Str checks and an extra attack on a full attack
- | [[Deadly Juggernaut]] | +1 to +5 | Melee; +1 each time you drop a foe, to +5, with DR up to 10/–. Grows through a fight: best early in a long one
- | [[Cloak of Good Fortune]] | +1 | 12,500 gp shoulders: a permanent luck bonus to attack (it competes with a cloak of resistance)
- | Hero point | +8 | Before the roll; +4 after | get=hero points (optional); lasts=one roll; ask=3
competence | Inspire courage (bard) | +1 to +4 | Also weapon damage; +1, +1 at 5th, 11th and 17th | get=bard 1st; lasts=performance · std (move at 7th, swift at 13th)
- | Inspire greatness (bard 9th) | +2 | Also 2 bonus Hit Dice and +1 Fort | get=bard 9th; lasts=performance
- | [[Aspect of the Falcon]] | +1 ranged | Also +3 Perception and a ×3 bow and crossbow multiplier
- | [[Bracers of Archery (Lesser)]] | +1 bows | The greater version is +2 attack and +1 damage
- | [[Bracers of Archery (Greater)]] | +2 bows | 25,000 gp; also +1 competence damage
- | [[Pale Green Prism (Normal) Ioun Stone]] | +1 | All attacks, saves, skills and checks
insight | [[True Strike]] | +20 | One attack roll: the strongest single-roll bonus. Costs your standard action, so it is worth it only for one big attack
- | [[Anticipate Thoughts]] | +2 | Against one creature that fails a Will save; also damage and AC against it
sacred | Justice judgment (inquisitor) | +1 to +5 | +1, +1 per 5 levels; doubled to confirm crits at 10th | get=inquisitor 1st; lasts=one combat · swift
- | [[Hunter's Blessing]] | +2 | Against one creature type for an hour per level, a party of one creature per level; also damage, initiative and skills
untyped | [[Weapon Focus]] | +1 | One weapon; [[Greater Weapon Focus]] +1 more at fighter 8th | eitr=Each covers a whole fighter weapon group
- | [[Point-Blank Shot]] | +1 | Ranged within 30 ft; also +1 damage
- | [[Haste]] | +1 | Plus the extra attack: the haste +1 is untyped and stacks with everything
- | Flanking | +2 | Melee, an ally opposite the foe | get=positioning; lasts=while flanking
- | Charging | +2 | Melee, after a charge; –2 AC until your next turn | get=charge action; lasts=one attack
- | Weapon training (fighter) | +1 to +4 | +1 per 4 fighter levels from 5th with one group | get=fighter 5th; lasts=always
- | Favored enemy (ranger) | +2 to +10 | Against the chosen type; also damage | get=ranger 1st; lasts=always
- | Smite evil (paladin) | + Cha | Against the target; also +level damage and deflection AC | get=paladin 1st; lasts=until the target dies · swift
size | Small or smaller | +1 | The size modifier: Small +1, Tiny +2; Large –1. [[Reduce Person]] +1, [[Enlarge Person]] –1 | get=race or spell; lasts=—
trait | [[Fate's Favored]] | +1 to every luck bonus | Raises each luck bonus you have by 1: prayer +2, luckstone +2 |
penalty | Power Attack, two-weapon fighting, Rapid Shot | –1 to –6 | The trade-offs you choose; see [[ch:math]] for when they pay | get=feats; lasts=chosen each turn
'''

DAMAGE_ROWS = '''
ability | Strength | ×1, ×1.5, ×0.5 | One-handed ×1; two-handed (and a primary natural attack alone) ×1.5; off-hand ×0.5. Bows only with a composite Str rating | get=your Str; lasts=always
enhancement | Magic weapon | +1 to +5 | The same item as the attack bonus: it adds to damage too | get=2k/8k/18k/32k/50k; lasts=held
- | [[Magic Weapon, Greater]] | +1 to +5 | Attack and damage, 1 hr/lvl
dice | Bigger weapon dice | one or two steps | Size increases ([[Enlarge Person]]) and effective size increases ([[Lead Blades]] melee, [[Gravity Bow]] ranged, [[Strong Jaw]] natural attacks, two steps). One of each works together (official FAQ) | get=spells; lasts=1 min/lvl
- | Energy properties | +1d6 | [[Flaming]] and its siblings; [[Holy]] +2d6 against evil; [[item:Bane|bane]] +2 enhancement and +2d6 against one type. Not multiplied on a crit | get=weapon properties; lasts=held
- | [[Vital Strike]] | +1 weapon die | Extra weapon dice on a single attack (attack action only); Improved and Greater add more. Not multiplied on a crit
- | Sneak attack and precision | +1d6 per 2 levels | Rogue, slayer, investigator studied strike. Not multiplied on a crit; no effect on creatures immune to precision | get=class; lasts=when it applies
feat | [[Power Attack]] | +2 per step | ×1.5 two-handed, ×0.5 off-hand; –1 attack per step | eitr=Removed: everyone gets Risky Strike (same numbers, no feat)
- | [[Deadly Aim]] | +2 per step | Ranged; –1 attack per step | eitr=Removed: Risky Strike covers ranged attacks too
- | [[Weapon Specialization]] | +2 | Fighter 4th; [[Greater Weapon Specialization]] +2 more at fighter 12th | eitr=Each covers a whole weapon group
- | [[Arcane Strike]] | +1 to +5 | Swift action, any arcane caster; +1 per 5 caster levels
- | [[Point-Blank Shot]] | +1 | Ranged within 30 ft
morale | [[Good Hope]] | +2 | Weapon damage, with attack, saves and skills
luck | [[Prayer]] | +1 | Weapon damage
- | [[Divine Favor]] | +1 to +3 | Weapon damage
- | [[Divine Power]] | +1 to +6 | Weapon damage
- | [[Deadly Juggernaut]] | +1 to +5 | Melee weapon damage, grows with each kill
competence | Inspire courage (bard) | +1 to +4 | Weapon damage
- | [[Bracers of Archery (Greater)]] | +1 bows | Also +2 attack
sacred | Destruction judgment (inquisitor) | +1 to +7 | +1, +1 per 3 inquisitor levels | get=inquisitor 1st; lasts=one combat · swift
- | [[Weapon of Awe]] | +2 | Also shakes a creature you crit
- | [[Hunter's Blessing]] | +2 | Against the chosen creature type
untyped | Favored enemy, challenge, smite | varies | Ranger favored enemy (+2 per step), cavalier challenge (+cavalier level), paladin smite evil (+paladin level) | get=class; lasts=when it applies
- | Weapon training (fighter) | +1 to +4 | Also adds to attack | get=fighter 5th; lasts=always
- | Rage (Unchained barbarian) | +2 to +4 | Melee and thrown damage; also attack and Will (the Core barbarian\'s rage is +4 Str instead) | get=barbarian 1st; lasts=rounds/day
mult | Critical hits | ×2 to ×4 | Multiply dice, Str, enhancement and flat bonuses; not extra dice. Threat range: [[Improved Critical]] or [[Keen]] (double, don\'t stack), [[Critical Focus]] +4 to confirm | get=weapon; lasts=—
'''

CMB_ROWS = '''
base | BAB + Str + special size | — | Tiny or smaller use Dex. Large +1, Huge +2 | get=class; lasts=always
feat | Improved maneuver feats | +2 | [[Improved Trip]], [[Improved Grapple]] and the rest: +2 on that maneuver, +2 to CMD against it, and no attack of opportunity | eitr=Merged: Deft Maneuvers (trip, disarm, feint) and Powerful Maneuvers (bull rush, overrun, sunder, hamstring) give +2 to several at once, Unarmed Combatant gives grapple
- | Greater maneuver feats | +2 | [[Greater Trip]] and the rest: +2 more, and a bonus effect |
- | [[Agile Maneuvers]] | Dex for Str | Use Dex instead of Str for CMB | eitr=Renamed Agile Combatant, with a finesse weapon you may use Dex for disarm, sunder and trip without the feat
enhancement | Weapon enhancement | +1 to +5 | Only on maneuvers made with that weapon (trip, disarm, sunder); not grapple or bull rush unless it is your weapon | get=weapon; lasts=held
- | [[Aspect of the Bear]] | +2 | Enhancement on CMB and natural armor |
- | [[Aspect of the Wolf]] | +2 trip | Plus swift-action trips and +4 Str and Dex
competence | Maneuver items | +2 to +5 | Items that name one maneuver | get=items; lasts=worn
- | [[Inescapable Gloves]] | +4 grapple | 9,000 gp hands slot
other | Morale, luck, insight and other attack bonuses | as attack | Every bonus on attack rolls counts on a CMB check made with that attack (bless, prayer, inspire courage, haste\'s +1) | get=see Attack Rolls; lasts=—
size | Size | Large +1 to Colossal +8 | The special size modifier, the reverse of the attack size modifier: [[Enlarge Person]] is +1 CMB (and +1 CMD) | get=race or spell; lasts=—
untyped | Flanking, charging | +2 | Count on maneuvers made as melee attacks | get=positioning; lasts=—
'''

CMD_ROWS = '''
base | 10 + BAB + Str + Dex + special size | — | Flat-footed: no Dex | get=class; lasts=always
other | Dodge, deflection, insight, luck, morale, sacred, profane and circumstance AC bonuses | as AC | The rules let these AC bonuses count on CMD; armor, shield and natural armor never do | get=see Armor Class; lasts=—
feat | Improved maneuver feats | +2 | Against that maneuver only | eitr=Merged as above
class | Monk AC bonus | Wis + up to +5 | Monks add it to CMD too | get=monk 1st; lasts=always
'''

INIT_ROWS = '''
ability | Dexterity | — | Initiative is a Dex check | get=your Dex; lasts=always
feat | [[Improved Initiative]] | +4 | The best initiative source for a feat |
trait | [[Reactionary]] | +2 | Some race traits match it ([[Warrior of Old]] for elves); only one trait bonus counts
- | [[Arcane Temper]] | +1 | Also +1 concentration. A trait bonus too: it doesn\'t stack with Reactionary
enhancement | [[item:Dueling|dueling]] weapon | +4 | Weapon property, +14,000 gp; the weapon must be drawn. Also feint and disarm bonuses
insight | [[Anticipate Peril]] | +1 to +5 | +1 per caster level on one initiative check (max +5), cast before the fight
- | [[Rod of Alertness]] | +1 | Also +1 insight on Perception and alarm-like warnings
competence | [[Elixir of Countless Eyes]] | +2 | For 1 hour
- | [[Dusty Rose Prism (Cracked) Ioun Stone]] | +1 | 500 gp, slotless: the cheapest permanent initiative bonus
circumstance | [[Banner of the Ancient Kings]] | +4 | 18,000 gp, wielded on a longspear or pole in two hands; also +2 resistance against mind-affecting for allies
morale | [[Mask of the Rabbit Prince]] | +2 | 12,000 gp head slot; also +2 against fear
sacred | [[Righteous Medal]] | +1 | 6,000 gp, the Dex medal; also a +2 sacred Dex swift-action boost
- | [[Hunter's Blessing]] | +2 | In the chosen terrain
class | Mythic amazing initiative | + tier | Tier 2 on; also an extra standard action for mythic power | get=mythic 2nd; lasts=always
'''


def attack(g, ask):
    c = g.chapter('Attack Rolls', 'Hit more often: every bonus to attack, and when to trade it for damage', key='attack')
    c.p('**Melee attack = BAB + Str + size + bonuses; ranged = BAB + Dex + size + bonuses – range penalties.** Your iterative attacks at BAB +6, '
        '+11 and +16 are at –5, –10 and –15, so every +1 matters most on your last attack. A full attack lives or dies on the second and third '
        'swings: that is where stacking types pays off most.', 'body')
    src.table(c, g._ref, ATTACK_ROWS, 'Attack rolls', g=g)
    c.callout('tip', 'A 10th-level fighter\'s attack stack',
              'BAB +10, Str 22 (+6), +2 sword, Weapon Focus and Greater Weapon Focus (+2), weapon training (+2): **+22** before buffs. The bard adds '
              'inspire courage (+2 competence), the cleric [[Prayer]] (+1 luck), the wizard [[Haste]] (+1 untyped, an extra attack), flanking (+2): '
              '**+28**, three types (competence, luck, untyped: haste and flanking are both untyped and stack). Add [[Heroism]] (+2 morale) and the last iterative attack still hits on a 10 against AC 35.')
    c.rated('spell', '''
5 | Haste | +1 attack and an extra attack for everyone in range: the best buff in the game | lvl=5
4 | Bless | +1 morale to attack for the party for a 1st-level slot: stacks with every non-morale bonus | lvl=1
4 | Magic Weapon, Greater | +1 to +5 enhancement for hours: your weapon\'s bonus for the price of a 3rd-level spell | lvl=5
3 | Divine Favor | +1 to +3 luck to attack and damage; personal, 1 minute | lvl=1
3 | Divine Power | Luck to attack and damage up to +6 and an extra attack: the divine haste | lvl=7
3 | True Strike | +20 on one attack: for one big hit (a spell-storing or vital strike attack) | lvl=1
''')
    c.rated('feat', '''
4 | Weapon Focus | +1 attack with one weapon: the gateway to the fighter feats | lvl=1; eitr=5:Covers a whole weapon group
3 | Greater Weapon Focus | +1 more for fighters | lvl=8; eitr=4:Covers a whole weapon group
3 | Point-Blank Shot | +1 attack and damage at 30 ft: every archer takes it | lvl=1
''')
    c.rated('trait', '''
5 | Fate's Favored | +1 to every luck bonus you get: a luckstone, prayer and divine favor each go up
''')


def damage(g, ask):
    c = g.chapter('Damage', 'Bigger hits: flat bonuses, extra dice, crits and the trade-offs', key='damage')
    c.p('**Weapon damage = weapon dice + Str (×1.5 two-handed) + enhancement + every bonus.** Damage bonuses come in three kinds that behave '
        'differently on a critical hit: **flat bonuses** (Str, enhancement, feats, buffs) are multiplied; **extra dice** (flaming, sneak attack, '
        'vital strike) are not; **effective size increases** grow the weapon\'s own dice, which are multiplied. Flat bonuses apply to every attack '
        'of a full attack, so they scale with your number of attacks; dice bonuses that apply once (vital strike) don\'t.', 'body')
    src.table(c, g._ref, DAMAGE_ROWS, 'Damage', g=g)
    c.callout('note', 'Damage bonus types are scarce',
              'Damage has fewer typed bonuses than attack. Morale ([[Good Hope]]), luck ([[Prayer]], [[Divine Favor]], [[Divine Power]]), '
              'competence (inspire courage), sacred (judgments, [[Weapon of Awe]]) and enhancement: one each. Everything else is untyped and stacks: '
              'feats, class features, Str and dice. That is why damage builds lean on Str, Power Attack and class features.')
    c.rated('feat', '''
5 | Power Attack | +2 damage per step (+3 two-handed) for –1 attack: the biggest damage feat for a melee character | lvl=1; eitr=X:Removed, Risky Strike gives the same trade to everyone
4 | Deadly Aim | Power Attack for ranged attacks | lvl=1; eitr=X:Removed, Risky Strike covers it
4 | Arcane Strike | +1 to +5 damage as a swift action for any arcane caster: a magus or bard feat tax worth paying | lvl=1
3 | Weapon Specialization | +2 damage with one weapon; fighters only | lvl=4; eitr=4:Covers a whole weapon group
3 | Vital Strike | Extra weapon dice on a standard action attack: for the turns you can\'t full attack | lvl=6
''')
    c.rated('spell', '''
4 | Lead Blades | Melee weapons deal damage as one size larger; stacks with enlarge (one actual and one effective size change) | lvl=1
4 | Gravity Bow | Lead blades for ranged weapons | lvl=1
3 | Weapon of Awe | +2 sacred damage, a type almost nothing else gives | lvl=3
''')


def maneuvers(g, ask):
    c = g.chapter('Combat Maneuvers', 'CMB to trip, grapple and disarm; CMD to stop it happening to you', key='maneuvers')
    c.p('**CMB = BAB + Str + special size modifier + bonuses; CMD = 10 + BAB + Str + Dex + special size modifier + bonuses.** The core rule that '
        'makes CMB stackable: "add any bonuses you currently have on attack rolls due to spells, feats, and other effects", as long as they apply '
        'to the weapon or attack used. So every attack buff is also a maneuver buff. CMD counts circumstance, deflection, dodge, insight, luck, '
        'morale, profane and sacred bonuses to AC, but never armor, shield or natural armor, and it takes every AC penalty.', 'body')
    c.h('Raising CMB')
    src.table(c, g._ref, CMB_ROWS, 'CMB', g=g)
    c.h('Raising CMD')
    src.table(c, g._ref, CMD_ROWS, 'CMD', g=g)
    from .targets import stats
    S, _ = stats(g._ref)
    rows = []
    for lv in (3, 5, 7, 10, 13, 15, 17, 20):
        o = S[lv]
        rows.append([str(lv), str(o['cmd']), str(o['cmd90']), f"+{o['cmd'] - 11}", f"+{o['cmd'] - 6}", f"+{lv + 4}",
                     f"{max(5, min(95, 5 * (21 - (o['cmd'] - lv - 4))))}%"])
    c.table(['Level = CR', 'Median CMD', '90th CMD', 'CMB for 50%', 'CMB for 75%', 'Full BAB + Str 18 alone', 'Its chance vs median'], rows,
            [0.12, 0.13, 0.12, 0.14, 0.14, 0.2, 0.15], title='Table: the CMB a maneuver needs (from the Target Numbers chapter)')
    ch = {lv: max(5, min(95, 5 * (21 - (S[lv]['cmd'] - lv - 4)))) for lv in (3, 10)}
    c.p(f'**Why maneuvers need a build.** A full-BAB character with Str 18 and nothing else goes from {ch[3]}% against the median CMD at 3rd '
        f'level to {ch[10]}% at 10th: CMD climbs faster than BAB. A dedicated tripper stacks the maneuver feats (+2/+2), a weapon enhancement, enlarge person (+1 size) and '
        'the party\'s attack buffs to stay at 75%.', 'small')
    c.p('**Size works backwards for maneuvers.** On attack rolls and AC a bigger creature takes a penalty; on CMB and CMD it gets a bonus. '
        '[[Enlarge Person]] is –1 attack but +1 CMB, so a tripper wants to be big.', 'small')
    c.rated('feat', '''
4 | Improved Trip | +2 trip, +2 CMD against trips, no attack of opportunity | lvl=1; eitr=X:Removed, Deft Maneuvers gives trip, disarm and feint at once
4 | Improved Grapple | +2 grapple and CMD against it, no attack of opportunity | lvl=1; eitr=X:Removed, Unarmed Combatant gives it
3 | Greater Trip | +2 more and a free attack when you trip someone | lvl=6
2 | Agile Maneuvers | Dex for CMB for a Dex build that maneuvers | lvl=1; eitr=3:Renamed Agile Combatant, finesse weapons already use Dex for disarm, sunder and trip
''')


def initiative(g, ask):
    c = g.chapter('Initiative', 'Act first: the cheapest way to make every other number matter', key='initiative')
    c.p('**Initiative = d20 + Dex + bonuses.** Acting first means acting while foes are flat-footed (no Dex, no dodge), pre-empting their buffs, '
        'and getting one more of your rounds into a 3 to 5 round fight. At your table\'s baseline, winning initiative is worth a quarter to a third '
        'of a whole fight\'s worth of actions for a caster who ends fights.', 'body')
    src.table(c, g._ref, INIT_ROWS, 'Initiative', g=g)
    c.rated('feat', '''
5 | Improved Initiative | +4 initiative: the best untyped bonus for a feat anywhere in the game | lvl=1
''')
    c.rated('trait', '''
5 | Reactionary | +2 trait bonus on initiative: the best combat trait for casters and strikers
''')


CRIT_ROWS = '''
base | Weapon threat range | 20, 19–20 or 18–20 | Rapier, scimitar, falchion, kukri, elven curve blade 18–20/×2; longsword, greatsword and most blades 19–20/×2; axes, picks, bows and scythes 20/×3 or ×4 | get=weapon; lasts=—
other | [[Improved Critical]] | doubles it | One weapon. Doubling a range of 18–20 gives 15–20. Doesn\'t stack with keen or any other range expander | eitr=Covers a whole weapon group
- | [[Keen]] | doubles it | +1 equivalent on a slashing or piercing weapon. Doesn\'t stack with Improved Critical
- | [[Keen Edge]] | doubles it | The spell version of keen: slashing and piercing weapons, 10 min/lvl
- | [[Aspect of the Falcon]] | bows 19–20/×3 | Bows and crossbows become 19–20/×3 (a range and a multiplier); doesn\'t stack with Improved Critical
circumstance | [[Critical Focus]] | +4 to confirm | Base attack +9; the gateway to the critical feats
competence | [[Assassin's Sight, Greater]] | +4 to confirm | Against a target within its set range
sacred | Justice judgment (inquisitor 10th) | doubled to confirm | The justice bonus counts twice on confirmation rolls | get=inquisitor 10th; lasts=one combat · swift
other | Every attack bonus | applies | A confirmation roll is an attack roll with all the same bonuses: bless, flanking, haste all help confirm | get=—; lasts=—
mult | Critical multiplier | ×2 to ×4 | Multiplies weapon dice, Str, enhancement and every flat bonus; not extra dice (sneak attack, flaming, vital strike dice). Two multipliers add: ×2 and ×2 makes ×3 | get=weapon; lasts=—
dice | [[Flaming Burst]] | +1d10 per ×1 | +1d10 fire on a crit (+2d10 with a ×3 weapon, +3d10 with ×4), on top of flaming\'s 1d6. Icy, shocking and corrosive burst work the same way
other | Critical feats | a rider | [[Bleeding Critical]], [[Staggering Critical]] and the rest add a condition when you confirm; [[Critical Mastery]] (fighter 14th) applies two | get=feats; lasts=—
'''

PROFILES = [('20/×3 (battleaxe, longbow)', 1, 3), ('19–20/×2 (longsword, greatsword)', 2, 2), ('20/×4 (scythe, pick)', 1, 4),
            ('18–20/×2 (scimitar, falchion)', 3, 2), ('19–20/×3 (falcata, falcon-blessed bow)', 2, 3),
            ('17–20/×2 (keen longsword)', 4, 2), ('19–20/×4 (keen scythe)', 2, 4), ('15–20/×2 (keen scimitar)', 6, 2),
            ('17–20/×3 (keen falcata)', 4, 3)]


def crit_uplift(faces, mult, hit, confirm_bonus=0):
    """Extra multiplied damage from crits as a share of normal damage: threat faces that also hit x confirm chance x (mult-1) / hit chance."""
    need = 21 - round(hit * 20)                 # the lowest d20 face that hits
    threat_hits = max(0, min(faces, 21 - need))
    conf = min(0.95, hit + confirm_bonus * 0.05)
    return threat_hits / 20 * conf * (mult - 1) / hit


EXTRA_ROWS = '''
base | Iterative attacks | +1 at BAB +6, +11, +16 | Each at –5 from the one before; only on a full attack (a full-round action) | get=class; lasts=full attack
other | [[Haste]] | +1 at full BAB | On a full attack. Doesn\'t stack with speed, [[Divine Power]] or [[Blessing of Fervor]]\'s extra attack
- | [[Speed]] | +1 at full BAB | A +3 weapon property; doesn\'t stack with haste. Buy it if nobody casts haste
- | [[Boots of Speed]] | haste 10 rounds/day | 12,000 gp for haste on demand, split into any rounds
- | [[Divine Power]] | +1 at full BAB | The divine haste, with up to +6 luck to attack and damage
- | Flurry of blows (Unchained monk) | +1 at full BAB (+2 at 11th) | Stacks with haste, unlike most extra attacks | get=monk 1st; lasts=full attack
- | [[Two-Weapon Fighting]] | +1 off-hand | –2/–2 with a light off-hand weapon. Improved (BAB 6) and Greater (BAB 11) add off-hand attacks at –5 and –10. Off-hand gets half Str to damage | eitr=Improved Two-Weapon Fighting is merged into Greater Two-Weapon Fighting: BAB 6 for the second off-hand attack, the third at BAB 11
- | [[Rapid Shot]] | +1 ranged at full BAB | –2 on every attack that round | eitr=Prerequisite is Precise Shot (which no longer needs Point-Blank Shot)
- | [[Manyshot]] | +1 arrow on the first attack | Bows only, BAB 6. Precision damage and crits apply to one arrow
- | Natural attacks | one per limb | Primary natural attacks at full BAB; secondary at –5 and half Str. Alongside a weapon, natural attacks become secondary | get=race or polymorph; lasts=always
- | Pounce | full attack on a charge | Barbarian rage power, some eidolons, animal forms: turn a move into a full attack | get=class or form; lasts=always
dice | [[Vital Strike]] | extra weapon dice | Not an extra attack: the standard-action alternative when you have to move. Improved and Greater add more dice
'''


def crits(g, ask):
    c = g.chapter('Critical Hits', 'Threat range, confirmation and multipliers: when crit-fishing pays', key='crits')
    c.p('**A critical hit = a threat (a natural roll in your threat range that also hits) + a confirmation roll (another attack roll at the same '
        'bonus) → the multiplier.** The multiplier applies to everything a normal hit deals except extra dice: weapon dice, Str, enhancement, '
        'Power Attack and every flat bonus are multiplied; sneak attack, flaming and vital strike dice are not. Threat range expanders do not '
        'stack with each other: pick one of Improved Critical, keen or keen edge.', 'body')
    src.table(c, g._ref, CRIT_ROWS, 'Critical hits', g=g)
    c.h('What crits add to your damage')
    c.p('With confirmation at the same bonus as the hit, crits add about **(threat faces ÷ 20) × (multiplier – 1)** to your multiplied damage: '
        'a 19–20/×2 weapon adds 10%, 18–20/×2 adds 15%, and a keen scimitar (15–20/×2) adds 30%. A confirmation bonus raises that by '
        'its share of your hit chance. The table works it out at three hit chances; read it as "% more average damage than the same weapon '
        'with no crits".', 'body')
    c.page_break()
    hits = (0.5, 0.65, 0.8)
    rows = []
    for name, faces, mult in PROFILES:
        rows.append([name] + [f'+{round(100 * crit_uplift(faces, mult, h))}%' for h in hits]
                    + [f'+{round(100 * crit_uplift(faces, mult, 0.65, 4))}%'])
    c.table(['Weapon profile'] + [f'Hit on {21 - round(h * 20)}+ ({round(h * 100)}%)' for h in hits] + ['65% + Critical Focus'], rows,
            [0.36, 0.16, 0.16, 0.16, 0.16], title='Table: extra multiplied damage from crits')
    c.p('**Reading it.** Crit fishing pays best with a wide range and ordinary hit chances. A 15–20/×2 weapon gets about a third more damage '
        'from crits; a 20/×3 weapon gets a tenth. Keen (+1 equivalent) on a scimitar is worth more than a +1 enhancement at most levels: +1 '
        'enhancement adds about 5% hit chance and a point of damage, keen adds 15% more multiplied damage. The 20/×4 weapons look scary but '
        'crit one swing in twenty. Remember that dice from sneak attack and energy properties are not in this table: a rogue gains less.', 'small')
    c.callout('tip', 'The crit-fisher\'s stack (fighter 12th, keen scimitar)',
              '15–20/×2 with keen (Improved Critical would do the same and doesn\'t stack). [[Critical Focus]] (+4 to confirm), '
              'a [[Bleeding Critical]] or [[Staggering Critical]] rider, and every attack buff the party gives (each also helps confirm). '
              'At 65% to hit, crits add about 39% to multiplied damage with Critical Focus. Add an energy burst property for the dice on top.')
    c.rated('feat', '''
4 | Improved Critical | Doubles one weapon\'s threat range for a feat: the same as keen without the gold | lvl=8; eitr=5:Covers a whole weapon group
3 | Critical Focus | +4 to confirm and the door to the critical feats | lvl=9
3 | Staggering Critical | A crit staggers: no full attacks for the target next round | lvl=13
2 | Bleeding Critical | 2d6 bleed on a crit | lvl=11
''')
    c.rated('item', '''
4 | Keen | Doubles the threat range for +1: the best property on an 18–20 weapon
3 | Flaming Burst | 1d6 fire plus 1d10 per multiplier step on a crit
''')
    c.rated('spell', '''
3 | Keen Edge | Keen for one weapon or 50 projectiles for 10 min/lvl, without paying for the property | lvl=5
''')


def extra_attacks(g, ask):
    c = g.chapter('Attacks per Round', 'More swings: every extra attack, and what each one is worth', key='attacks')
    c.p('**Attacks per round = iteratives from BAB + one extra at full BAB from haste-type effects + two-weapon, Rapid Shot, flurry and '
        'natural attacks.** An extra attack at your full bonus is usually the biggest single damage increase in the game, because it brings every '
        'flat damage bonus you own with it. Haste, speed and divine power are one bonus attack: only one of them counts. Flurry (Unchained monk) '
        'is the exception and stacks with haste.', 'body')
    src.table(c, g._ref, EXTRA_ROWS, 'Attacks per round', g=g)
    c.h('What an extra attack is worth')
    rows = _dpr_rows()
    c.table(['10th-level fighter, greatsword, against AC 24 (median CR 10)', 'Attacks', 'Damage per round', 'Change'], rows,
            [0.52, 0.14, 0.17, 0.17], title='Table: damage per round with one change at a time')
    c.p('Base: +21/+16 to hit (BAB 10, Str 22, +2 greatsword, Weapon Focus, weapon training), 2d6+15 damage (Str +9 two-handed, +2 sword, '
        'weapon training +2, Weapon Specialization +2). Crits counted at 19–20/×2. Each row changes one thing. [[Haste]] is worth more than '
        'every other buff on this table combined because the extra attack is at full bonus and carries the whole damage line.', 'small')
    c.table(['When you have to move first (same fighter, AC 24)', 'Damage per round'], _standard_rows(), [0.7, 0.3],
            title='Table: the standard-action options against a full attack')
    c.p('A full attack is worth close to twice a single attack at 10th level, and the gap grows with every iterative. When you must move, '
        'Vital Strike is the best of the single-attack options here: its extra dice aren\'t multiplied on a crit, but they still beat a charge\'s '
        '+2 when you already hit often. A charge pays against high AC, and pounce turns it into a full attack.', 'small')
    c.bottom('Get one haste-type extra attack (haste from a party caster, boots of speed or a speed weapon), then make your full attacks count: '
             'move less, full attack more. When you must move, a standard-action option (vital strike, a charge, a spell) beats a lonely single attack.')


def _dpr_rows():
    """A worked DPR table: one change at a time from a 10th-level two-handed fighter against AC 24."""
    def dpr(bonuses, dmg, ac=24, faces=2, mult=2):
        tot = 0
        for b in bonuses:
            need = max(2, min(20, ac - b))
            hit = (21 - need) / 20
            tot += hit * dmg + crit_uplift(faces, mult, hit) * hit * dmg
        return tot
    base_b, base_d = [21, 16], 22.0
    cases = [('As built', base_b, base_d),
             ('+1 attack ([[Bless]])', [22, 17], base_d),
             ('+2 attack and damage (inspire courage from a 5th-level bard)', [23, 18], base_d + 2),
             ('Risky Strike / Power Attack at –3 for +9', [18, 13], base_d + 9),
             ('[[Haste]]: +1 attack and an extra attack at full bonus', [22, 22, 17], base_d),
             ('Haste and Power Attack together', [19, 19, 14], base_d + 9)]
    b0 = dpr(base_b, base_d)
    rows = []
    for name, b, d in cases:
        v = dpr(b, d)
        rows.append([name, '/'.join(f'+{x}' for x in b), f'{v:.1f}', '—' if v == b0 else f'{100 * (v - b0) / b0:+.0f}%'])
    return rows


def _standard_rows():
    def one(b, dmg, ac=24, extra=0.0, faces=2, mult=2):
        need = max(2, min(20, ac - b)); hit = (21 - need) / 20
        return hit * (dmg + extra) + crit_uplift(faces, mult, hit) * hit * dmg
    full = one(21, 22) + one(16, 22)
    rows = [['Full attack (no move): +21/+16', f'{full:.1f}'],
            ['Move and attack once: +21', f'{one(21, 22):.1f}'],
            ['Move and [[Vital Strike]] (+2d6, not multiplied on a crit)', f'{one(21, 22, extra=7):.1f}'],
            ['Charge: +23, –2 AC until your next turn', f'{one(23, 22):.1f}']]
    return rows
