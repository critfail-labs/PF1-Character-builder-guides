"""Summoner tome: evolutions. Every Unchained evolution (eidolon-unchained-summoner-ucevolutions) and every Core evolution
(eidolon-summoner-evolutions), rated.

Lvl is the summoner level the evolution's own text requires ("Requirements: Summoner level 9th", "The summoner must be at least 9th level"),
not the stored minimum, which is wrong for several (Resistance is stored as 10th; it has no level requirement). Point costs are printed in
the headings of the books, which the reference files don't hold: a cost is given only where some reference text states it (the evolution's
own upgrade text, the broodmaster's Large cost, the kami subtype's 4-point fast healing, and the Advanced Race Guide wild caller's list of
1- to 4-point Core evolutions).
"""

S8 = 'agathion, daemon, demon, devil, div, elemental, protean or psychopomp'


def evolutions(g, ref, ask):
    n_u = len(ref.options('eidolon-unchained-summoner-ucevolutions'))
    n_c = len(ref.options('eidolon-summoner-evolutions'))
    c = g.chapter('Evolutions', f'All {n_u} Unchained and {n_c} Core evolutions, rated', key='evolutions')
    c.bottom('Spend the first points on attacks and the things that let the eidolon reach foes: a quadruped\'s pounce at 7th (Unchained), '
             'flight from 5th for a slow or wingless eidolon, Large at 8th, and reach. Then improved natural armor and ability increases. Senses, '
             'resistances and utility come last, and many subtypes grant them free. You rebuild the eidolon every level, so a pick that was '
             'right at 3rd can be dropped at 8th.')
    c.p(f'Costs: an evolution\'s point cost is in its heading in the book, which the reference files don\'t include (Ask Your GM #{ask["costs"]}). '
        f'Costs printed below come from reference texts that state them. "{S8.capitalize()}" is shortened to **the eight subtypes**: only '
        f'they may buy bite, claws, gore, pincers, tail, tail slap, sting and swallow whole. Lvl is the summoner level an evolution\'s text '
        f'requires. With the aspect class feature you may take up to 2 points (6 at 18th) on yourself.', 'small')
    c.h('Unchained evolutions (the default)')
    T = f'ask={ask["third"]}'
    c.rated('uevolution', f'''
5 | Pounce | A full attack after a charge. Quadruped base form only. The single best evolution for a melee eidolon. | lvl=7
5 | Large | Large: +4 Str, +2 Con, +2 natural armor, –2 Dex, 10 ft. reach for a biped. 6 more points make it Huge (+8 Str, +4 Con, +5 natural armor, –4 Dex, 10 ft. reach, 15 ft. for a biped) from 13th. Ability increases on Str or Con then cost 4 points. | lvl=8
5 | Flight | Fly at base speed (good maneuverability when Medium or smaller). +2 points to fly by magic with perfect maneuverability, +1 point per 20 ft. more. Many subtypes give it free at 8th. | lvl=5
5 | Ability Increase | +2 to one ability score; once per score, plus once more per 6 summoner levels. Strength (or Dex) first; Con for hit points. |
4 | Claws | Two primary claws (1d4, 1d6 if Large). Needs limbs. The eight subtypes only. Can be taken again for another pair of limbs. |
4 | Bite | A primary bite (1d6, 1d8 Large); taken on an existing bite, it adds 1-1/2 times Str to damage. The eight subtypes only. |
4 | Improved Natural Armor | +2 natural armor, once plus once more per 5 summoner levels. Cheap AC. |
4 | Reach | +5 ft. reach with one attack (one attack, not one attack type: Official FAQ on the Core version). On a weapon arm, threatens far more squares. |
4 | Weapon Training | Simple weapon proficiency; 2 more points for all martial weapons. Azata, genie and kami get the martial version free. A biped with a reach weapon is a strong build. |
4 | Rend | Two claw hits on one foe add claw damage plus 1-1/2 times Str. Needs claws. | lvl=6
4 | Rake | Two rakes (1d4) on a grappled foe; counts as one attack toward the maximum. Quadruped only. | lvl=4
4 | Grab | A free grapple attempt (+4) after a hit with one attack type, on foes a size smaller. The protean gets it free. |
4 | Constrict | Grab damage again on every successful grapple. Serpentine and grab. |
4 | Gore | A primary gore (1d6, 1d8 Large). The eight subtypes only. |
4 | Magic Attacks | Natural attacks count as magic for damage reduction, and as the eidolon's alignment from 10th. |
4 | Energy Attacks | +1d6 acid, cold, electricity or fire on every natural attack. | lvl=5
3 | Trip | A free trip after every bite hit, on foes its size or smaller. Daemon, demon, devil, elemental or protean, with a bite. |
3 | Slam | A primary slam (1d8, 2d6 Large). Needs arms; can replace the base form's claws for the same cost. The angel, archon and inevitable\'s attack. |
3 | Limbs | Another pair of arms (to wield more weapons or add claws) or legs (+10 ft. speed). |
3 | Tail | +2 Acrobatics to balance; the gate to tail slap and sting. The eight subtypes only. |
3 | Tail Slap | A secondary tail slap (1d6). The eight subtypes only. |
3 | Sting | A primary sting (1d4); the poison evolution can use it. The eight subtypes only, with a tail. |
3 | Pincers | Two secondary pincers (1d6), +2 to grapple with grab on them. The eight subtypes only. |
3 | Tentacle | A secondary tentacle (1d4). Daemon, demon or protean. |
3 | Spell Resistance | SR 11 + your level, which doesn't block your own spells. Your buffs still land; enemy casters struggle. | lvl=9
3 | Fast Healing | Fast healing 1, +1 per 2 more points (max 5). The kami subtype text names a "4-point version". Solves out-of-combat healing. | lvl=11
3 | Breath Weapon | A 30-ft. cone or 60-ft. line of 1d6 per Hit Die, Reflex half (DC 10 + 1/2 HD + Con), once a day; 1 point per extra use (max 3). | lvl=9
3 | Frightful Presence | Shaken for 3d6 rounds within 30 ft. on a failed Will save when it attacks; frightened if it has 4 more Hit Dice. | lvl=11
3 | Immunity | Immunity to one energy type. Many subtypes swap a resistance for this at 16th. | lvl=7
3 | Damage Reduction | +5 to the DR the subtype grants. | lvl=15
3 | Blindsense | Pinpoint unseen creatures within 30 ft. | lvl=9
3 | Blindsight | Ignore darkness, invisibility and most concealment within 30 ft. Needs blindsense. | lvl=11
3 | Poison | 1d4 Str damage poison on a bite or sting (Con damage for 2 more points), DC 10 + 1/2 HD + Con. Daemon, demon, devil, elemental or protean. | lvl=7
3 | Swallow Whole | Swallow a grappled creature a size smaller. The eight subtypes only, with grab (bite). | lvl=9
3 | Trample | A full-round overrun that damages each smaller creature in its path (Reflex half). Biped or quadruped. |
3 | Mount | A combat-trained mount at least one size larger than its rider. Daemon, demon, devil, elemental or protean, quadruped or serpentine. The [[Eidolon Mount]] feat is open to every subtype. |
3 | Web | Eight webs a day as ranged touch attacks that entangle. Daemon, demon or protean, with climb. | lvl=7
3 | Tentacle Mass | A primary 1d8 tentacle mass that can grapple foes of its own size. Aberrant subtype only. | {T}
3 | Advanced Psychic Magic | Psychic energy for darkness, detect thoughts, mind thrust II and others. Aberrant, Cha 12. | lvl=7; {T}
3 | Intermediate Psychic Magic | Psychic energy for lesser confusion, hypnotism, vanish and others. Aberrant, Cha 11. | lvl=5; {T}
3 | Superior Psychic Magic | Confusion, displacement or similar. Aberrant, Cha 13. | lvl=11; {T}
2 | Basic Psychic Magic | An at-will cantrip as a psychic spell. Aberrant, Cha 10. | {T}
2 | Amorphous | No critical hits or sneak attacks. Aberrant or elemental. | lvl=9; {T}
2 | Blood Frenzy | +2 morale on attacks and damage when hurt, but it attacks the nearest creature, friend or foe. Aberrant, daemon or demon. | lvl=7; {T}
2 | Alien Consciousness | Mind readers take Wisdom damage. Aberrant or protean. | lvl=9; {T}
2 | Disease | A natural weapon carries a disease with no onset. Aberrant, daemon, demon or devil. | lvl=7; {T}
2 | Improved Damage | One natural attack's damage die rises one step. |
2 | Pull | Pull a foe 5 ft. closer after a hit (needs 10 ft. reach). Keeps foes in a reach eidolon's zone. |
2 | Push | Push a foe 5 ft. away after a hit. |
2 | Burrow | Burrow speed of half its base speed. | lvl=9
2 | Climb | Climb speed equal to its base speed; +20 ft. each extra time. |
2 | Swim | Swim speed equal to its base speed; +20 ft. each extra time. Doesn't let it breathe water. |
2 | Wing Buffet | Two secondary wing buffets (1d4). Needs flight with wings. |
2 | Tremorsense | Tremorsense 30 ft. | lvl=7
2 | Resistance | Resistance 5 to one energy (10 at 5th, 15 at 10th). Most subtypes give two or three free. |
2 | Scent | The scent special quality. |
2 | Skilled | +8 racial bonus on one skill. Stealth or Perception for a scout. |
1 | Gills | Breathe underwater. |
3 | Shared Evolution | Twinned eidolon only: touch you to lend you a 1- or 2-point evolution, as aspect. |
3 | Extra Feat | Twinned eidolon only: an extra feat. |
2 | Shared Slot | Twinned eidolon only: one magic item slot the eidolon can use beside yours. |
''', sort=True)
    c.p('Core evolutions on an Unchained eidolon (basic magic, celestial appearance, head, hooves, undead appearance and others that appear only '
        f'on the Core list) are Ask Your GM #{ask["unchained"]}.', 'small')

    c.h('Core evolutions (Advanced Player\'s Guide and later)')
    c.p('The Core list has no subtype limits: any eidolon may buy claws, bites and the rest. Its costs are higher in places (Large gives +8 Str and '
        '+4 Con), but the Core pool is also larger (26 points at 20th against 15). Costs marked "pt" are from the wild caller list in the Advanced '
        'Race Guide or from the evolution\'s own text.', 'small')
    c.rated('evolution', '''
5 | Pounce | A full attack after a charge. Quadruped base form only, and no level requirement on the Core list: a 1st-level pouncer. |
5 | Large | +8 Str, +4 Con, +2 natural armor, –2 Dex, 10 ft. reach for a biped. Huge for 6 more points (+16 Str, +8 Con) from 13th. The broodmaster text puts Large at 4 points. | lvl=8
5 | Flight | Fly at base speed; more points for speed or magical flight. | lvl=5
5 | Ability Increase | +2 to one ability score; once per score, plus once more per 6 summoner levels. |
4 | Claws | Two primary claws. Needs limbs. |
4 | Bite | A primary bite; on an existing bite, 1-1/2 times Str. |
4 | Improved Natural Armor | +2 natural armor, once at 1st and again at 5th, 10th, 15th and 20th (official FAQ). |
4 | Reach | +5 ft. reach with one attack. |
4 | Rend | Two claw hits add extra damage. Needs claws. | lvl=6
4 | Rake | Two rakes on a grappled foe. | lvl=4
4 | Grab | A free grapple after a hit with one attack type. |
4 | Constrict | Grab damage again on a successful grapple. |
4 | Gore | A primary gore. |
4 | Magic Attacks | Natural attacks count as magic (and as its alignment from 10th) for damage reduction. 1 pt. |
4 | Energy Attacks | +1d6 energy on every natural attack. 2 pts. | lvl=5
4 | Weapon Training | Simple weapons; martial for 2 more points. 2 pts on the wild caller list. |
3 | Trip | A free trip after each bite hit. Needs bite. |
3 | Slam | A primary slam. Needs arms. |
3 | Limbs | More arms or legs. |
3 | Tail | The gate to tail slap and sting. |
3 | Tail Slap | A secondary tail slap. Needs a tail. |
3 | Sting | A primary sting. Needs a tail. |
3 | Pincers | Two secondary pincers. Needs arms. |
3 | Tentacle | A secondary tentacle. |
3 | Hooves | Two secondary hooves. Needs legs. |
3 | Head | An extra head, so it can take another bite or gore. 2 pts. |
3 | Bleed | 1d6 bleed on one attack type. |
3 | Spell Resistance | SR 11 + your level, not against your spells. 4 pts. | lvl=9
3 | Fast Healing | Fast healing 1, more for more points. | lvl=11
3 | Breath Weapon | A cone or line, 1d6 per Hit Die. 4 pts. | lvl=9
3 | Frightful Presence | Shaken or frightened foes within 30 ft. 3 pts. | lvl=11
3 | Damage Reduction | DR 5 of an alignment opposed to its own (DR 10 for 2 more points at 12th). 3 pts. | lvl=9
3 | Immunity | Immunity to one energy type. 2 pts. | lvl=7
3 | Blindsense | Pinpoint unseen creatures within 30 ft. | lvl=9
3 | Blindsight | Blindsight 30 ft. Needs blindsense. | lvl=11
3 | Poison | A poison bite or sting. | lvl=7
3 | Swallow Whole | Swallow a grappled creature. Needs grab (bite). | lvl=9
3 | Trample | A full-round overrun that damages smaller creatures. |
3 | Mount | A combat-trained mount (aquatic, quadruped or serpentine). |
3 | Web | Entangling webs; needs climb. | lvl=7
3 | Celestial Appearance | Counts as a celestial; +2 on saves against disease, petrification, poison and electricity and SR 5 + HD against evil spells, improving at 7th and 12th for 2 more points each. |
3 | Fiendish Appearance | The evil version: counts as a fiend, +2 against acid, disease, fire and poison, SR against good spells. Evil summoners only. |
3 | Undead Appearance | Healed by negative energy and harmed by positive energy, +2 against disease, fatigue, paralysis, poison, sleep and stun, improving at 7th and 12th. 2 pts. |
3 | Alignment Smite | Once a day, +1d6 on one natural weapon against a foe of an opposed alignment until it dies; a second use at 10th for 1 more point. Not for evil or true neutral summoners. | lvl=5
3 | Major Magic | A 2nd-level spell (acid arrow, invisibility (self), see invisibility, scorching ray and others) once a day; three times from 10th for 2 more points. Cha 12 and minor magic. 3 pts. | lvl=7
3 | Minor Magic | A 1st-level spell (cure light wounds, magic missile, vanish and others) once a day; three times from 7th for 2 more points. Cha 11 and basic magic. 2 pts. | lvl=4
3 | Ultimate Magic | A 3rd-level spell (fly, fireball, stinking cloud and others) once a day. Cha 13 and major magic. 4 pts. | lvl=11
3 | Dimension Door | Dimension door once a day. Cha 14. 4 pts. | lvl=13
3 | Shadow Blend | 20% concealment outside bright light (50% with shadow form). |
3 | Shadow Form | Constant 20% concealment and ghost touch melee, but half damage to corporeal foes. A trap for a striker. |
2 | Basic Magic | A cantrip (daze, detect magic, light and others) once a day, three times from 4th for 2 more points. Cha 10. 1 pt. |
2 | Incorporeal Form | Incorporeal once a day for rounds equal to your level. 4 pts. | lvl=15
2 | Lifesense | Locate living creatures within 60 ft. Needs undead appearance. 4 pts. | lvl=11
2 | Channel Resistance | +2 on saves against channel energy. Needs undead appearance. 2 pts. | lvl=7
2 | See in Darkness | See through any darkness, even deeper darkness. | lvl=9
2 | No Breath | Immune to effects that need breathing. 4 pts. | lvl=11
2 | Sacrifice | Spend 2 hit points per Hit Die to heal another creature half that much. |
2 | Sickening | Living creatures within 20 ft. are sickened for a round (Fortitude negates, once a day each). |
2 | Sticky | +4 on combat maneuver checks to start or maintain a grapple. |
2 | Rider Bond | You add half your summoner level on Ride checks and gain Mounted Combat while riding it. Needs mount. |
2 | Improved Damage | One natural attack's damage die rises a step. |
2 | Pull | Pull a foe closer after a hit (10 ft. reach). |
2 | Push | Push a foe away after a hit. |
2 | Burrow | Burrow at half speed. | lvl=9
2 | Climb | A climb speed. |
2 | Swim | A swim speed. |
2 | Wing Buffet | Two secondary wing buffets. Needs flight with wings. |
2 | Tremorsense | Tremorsense 30 ft. | lvl=7
2 | Resistance | Resistance 5 to one energy, rising with level. |
2 | Scent | Scent. |
2 | Skilled | +8 on one skill. 1 pt. |
2 | Slippery | +4 CMD to escape grapples and on Escape Artist. |
1 | Low-Light Vision | Low-light vision; it has darkvision already. |
1 | Keen Scent | Scent underwater to 180 ft. Needs gills and scent. |
1 | Unnatural Aura | Animals won't approach it. 1 pt. Only a drawback in practice. |
1 | Gills | Breathe underwater. |
3 | Shared Evolution | Twinned eidolon only: lend you a small evolution. |
3 | Extra Feat | Twinned eidolon only: an extra feat. |
2 | Shared Slot | Twinned eidolon only: an extra usable item slot. |
''', sort=True)
    c.h('Spending the pool, level by level')
    c.table(['Summoner level', 'Unchained quadruped striker (demon)', 'Unchained weapon biped (azata)'], [
        ['1st (pool 1)', 'Claws (free from the subtype are bite and legs). Feat: Power Attack (eidolon BAB +1).',
         'Martial weapon training is free; improved natural armor. Wield a glaive or longspear.'],
        ['4th (pool 3)', 'Claws and rake.', 'Reach (weapon arm), improved natural armor, ability increase later.'],
        ['7th (pool 6)', 'Pounce, keeping claws and rake; improved natural armor with what is left.', 'Ability increase (Str), magic attacks or energy attacks.'],
        ['8th (pool 6, +1 demon)', 'Large (4 points by the broodmaster text): +4 Str and +2 Con. Drop rake or armor to pay for it.',
         'Large: +4 Str and 10 ft. natural reach, and a reach weapon reaches further. Free wings from the subtype.'],
        ['13th (pool 10, +1 demon)', 'More attacks (gore, a tail and tail slap) and ability increases. Huge would cost 6 more points on top of Large.', 'Huge: 6 more points on top of Large, so nearly the whole pool, but the subtype pays for weapons and wings. 15 ft. natural reach for a biped.'],
    ], [0.17, 0.43, 0.4], title='A sketch of two eidolons (exact costs from the book; Ask Your GM)')
