"""Bloodrager tome: all bloodrager bloodlines and bloodline mutations, rated, crossblooded pairings, and rage powers for the primalist.

Every summary was written from the bloodline's own text in builder-ref (group bloodrager-bloodlines; the "Bloodrager Bloodlines" entry in that
group is the index page, not a bloodline). Mutations are the group bloodrager-bloodline-mutations. Rage powers are from barbarian-rage-powers.
"""

import re


def _bloodline_data(ref):
    """[(name, powers by level, bonus spells, bonus feats)] read from each bloodline's text in builder-ref."""
    out = []
    for rec in ref.options('bloodrager-bloodlines'):
        if rec['n'] == 'Bloodrager Bloodlines':
            continue
        t = ref.text('class-options', rec['_i'])
        t = t.get('t', '') if isinstance(t, dict) else str(t or '')
        feats = re.search(r'Bonus Feats:\s*(.*)', t)
        spells = re.search(r'Bonus Spells:\s*(.*)', t)
        powers = re.findall(r'^\*?([A-Z][^\n:(]{2,40}?)\s*\((?:Su|Ex|Sp)(?:, (?:Su|Ex|Sp))?\)\*?\s*:', t, re.M)
        powers = [p.replace('\u2019', "'").strip() for p in powers][:6]
        if len(powers) == 5:        # the hag's 8th-level benefit is part of its 4th-level power
            powers.insert(2, powers[1] + ' (more)')
        clean = lambda x: re.sub(r'[*\\]', '', x or '').strip().rstrip('.').replace('\u2019', "'")
        fl = clean(feats.group(1) if feats else '')
        fl = re.sub(r'\s*\(Your bloodrager levels.*|\s*\(The bloodrager counts.*', '', fl).rstrip('.')
        out.append((rec['n'].replace(' Bloodline', ''), powers, clean(spells.group(1) if spells else ''), fl))
    return out


def bloodlines(g, ref, ask):
    n = g.meta['counts']
    c = g.chapter('Bloodlines', f'All {n["bloodlines"]} bloodlines and {n["mutations"]} mutations: which one to take', key='bloodlines')
    c.bottom('Your bloodline never changes, so pick it for the powers you use every fight: the 1st, 4th and 8th-level ones. The best all-round '
             'picks are [[Abyssal Bloodline|Abyssal]] (claws, then a free size increase every rage from 4th) and [[Arcane Bloodline|Arcane]] '
             '(blur or protection from arrows from 4th, haste or displacement from 8th, every rage, no slot). [[Draconic Bloodline|Draconic]], '
             '[[Aberrant Bloodline|Aberrant]] (reach at 4th), [[Elemental Bloodline|Elemental]] and [[Fey Bloodline|Fey]] are close behind.')
    c.table(['Every bloodline gives', 'When', 'What to look for'], [
        ['Bloodline powers', '1st, 4th, 8th, 12th, 16th, 20th', 'Most work only while bloodraging. The 20th-level power works all the time. The '
                                                                '4th and 8th-level powers decide most fights from 4th to 15th.'],
        ['Bonus feats', '6th, 9th, 12th, 15th, 18th', 'One feat from the bloodline\'s list each time, and you must meet its prerequisites. Lists '
                                                      'with Power Attack, Improved Initiative and Combat Reflexes are best.'],
        ['Bonus spells', '7th, 10th, 13th, 16th', 'One extra spell known of 1st, 2nd, 3rd and 4th level, fixed. Good lists ([[Enlarge Person]], '
                                                  '[[Shield]], [[Haste]], [[Stoneskin]]) save your own picks.'],
    ], [0.2, 0.25, 0.55], small=False)
    c.p('Ratings assume a single-classed bloodrager who rages most fights. Most power DCs are 10 + 1/2 bloodrager level + Con modifier; the hag, '
        'kyton and sphinx gaze or roar powers use Charisma. Every name links to the full bloodline text.', 'small')
    c.rated('bloodline', f'''
5 | Abyssal Bloodline | Claws (1d6, magic at 4th, 1d8 at 8th, flaming at 12th). Demonic bulk at 4th: grow one size as you rage, as enlarge person, with no spell and no slot. Resistance 5 to acid, cold and fire at 8th; +2 more Str in a rage at 12th (AC penalty –4), rising later; a fire aura at 16th. Feats include Power Attack, Cleave and Improved Bull Rush. The default brute. | lvl=1
5 | Arcane Bloodline | Disruptive bloodrage at 1st (+2 to defensive casting DCs near you). At 4th, apply blur, protection from arrows, resist energy or spider climb for the whole rage; at 8th add displacement or haste. Caster\'s scourge at 12th, transformation or form of the dragon I on rage at 16th. Bloodrager levels count as fighter levels for Disruptive and Spellbreaker. Bonus spells include [[Invisibility]] and [[Dimension Door]]. | lvl=1
4 | Draconic Bloodline | Claws (1d6, magic at 4th, 1d8 at 8th, +1d6 energy at 12th). Resistance 5 and +1 natural armor at 4th (10 and +2 at 8th, +4 at 16th). Breath weapon at 8th (1d6 per level, 1/day). Wings at 12th (fly 60 ft.), form of the dragon II at 16th. Bonus spells [[Shield]] and [[Fly]]. The Dragon Disciple\'s bloodline (its levels raise these powers, by official FAQ). | lvl=1
4 | Aberrant Bloodline | Staggering strike on critical hits at 1st. Abnormal reach at 4th: +5 ft. reach, so a polearm threatens 15 ft. Immune to sickened and nauseated at 8th; 50% to negate crits and sneak attacks at 12th; many immunities at 16th. Feats include Combat Reflexes, Improved Initiative and Improved Grapple. Bonus spells [[Enlarge Person]] and [[Displacement]]. | lvl=1
4 | Elemental Bloodline | Elemental strikes at 1st (+1d6 energy for a round, swift, 3/day, 5/day at 8th). Resistance 10 to your energy at 4th. Movement at 8th: fly 60 ft. (air), burrow, +30 ft. speed (fire) or swim. Strikes ignore resistance at 12th; elemental body IV once a day at 16th. Feats include Power Attack, Cleave and Improved Initiative. | lvl=1
4 | Fey Bloodline | Confusing critical at 1st. Leaping charger at 4th (charge through difficult terrain). Blurring movement at 8th (blur for a round when you move 10 ft.). Quickling bloodrage at 12th: haste every time you rage. Feats include Combat Reflexes, Step Up and Improved Initiative. Bonus spells [[Entangle]] and [[Haste]]. | lvl=1
4 | Celestial Bloodline | Angelic attacks at 1st (good-aligned, +1d6 against evil outsiders). Acid and cold resistance 5 at 4th. Conviction at 8th (one reroll a rage). Wings of heaven at 12th (fly 60 ft., good). Protection from evil and +4 deflection against evil at 16th. Feats include Mounted Combat and Ride-By Attack. Bonus spells [[Bless]] and [[Heroism]]. | lvl=1
4 | Destined Bloodline | Destined strike at 1st (insight bonus of half your level on one attack, 3/day). Fated bloodrager at 4th: +1 luck to AC and saves, rising to +5. One attack reroll a rage at 8th; defy death at 12th; every threat confirms at 16th. Feats include Diehard, Improved Initiative and Leadership. Bonus spells [[Shield]], [[Blur]] and [[Freedom of Movement]]. | lvl=1
4 | Shapechanger Bloodline | Aspect of the Beast while raging at 1st. Spontaneous change at 4th: as you rage, cast a transmutation bloodrager spell that affects only you (casting time 1 round or less) as a swift action, and it lasts the whole rage. Personal-range picks such as [[Long Arm]], [[Beast Shape I]] and [[Monstrous Physique I]] clearly qualify. A permanent Aspect of the Beast at 8th; +2 DR at 12th. Bonus spells [[Enlarge Person]] and [[Alter Self]]. | lvl=1
4 | Verdant Bloodline | Fast healing 1 while raging at 1st, rising to 6. +2 natural armor in a rage at 4th, rising by 1 every 4 levels. +5 ft. reach as a swift action at 8th; animated plants at 12th. Feats include Power Attack, Raging Vitality and Toughness. The survivor\'s bloodline. | lvl=1
4 | Phoenix Bloodline | Dispelling strikes on critical hits at 1st. Fire resistance and extra healing from cure spells at 4th. Blazing vitality at 8th: allies ending a turn within 10 ft. gain temporary hit points equal to your Con modifier. Wings at 12th; self-resurrection (breath of life) at 16th. A team player. | lvl=1
3 | Black Blood Bloodline | At 1st, when a slashing or piercing attack damages you in a rage, give your melee attacks frost for 2 rounds (an immediate action, 3/day). Abnormal reach at 4th, like the aberrant bloodline. Save bonuses at 8th, a cold spray at 12th. Feats include Combat Reflexes, Diehard and Improved Initiative. | lvl=1
3 | Salamander Bloodline | A serpent tail (tail slap, can\'t be tripped, speed –10 ft. until 4th) at 1st. Fire resistance and natural armor at 4th. Bloodsmith at 8th: greater magic weapon or magic vestment on one item as you rage. Fire damage at 12th. Feats include Power Attack and Cleave. Bonus spell [[Lead Blades]]. | lvl=1
3 | Infernal Bloodline | Hellfire strike at 1st (flaming for a round, swift, 3/day). Fire resistance and poison save bonus at 4th, +4 against enchantment and fear at 8th, wings at 12th. Feats include Combat Reflexes and Improved Sunder. Bonus spells [[Protection from Good]] and [[Scorching Ray]]. | lvl=1
3 | Undead Bloodline | Frightful charger at 1st (shaken on a charge hit). Ghost strike at 4th: your melee attacks count as ghost touch, the answer to incorporeal foes. Cold resistance and DR against nonlethal at 8th; frightful strikes at 12th. Feats include Diehard, Dodge and Toughness. | lvl=1
3 | Sphinx Bloodline | Claws at 1st (19–20 at 12th). Roar at 4th: 3 + Cha times a day, a standard action, enemies within 60 ft. frightened (Will), later panicked, stunned or paralyzed; once a day per creature. Resistances at 8th, rend at 12th. Feats include Improved Critical and Dazzling Display. | lvl=1
3 | Vestige Bloodline | Warrior\'s discipline at 1st (halve the morale bonuses for a round to use Int or Cha skills). Ancient tactics at 4th (+1 flanking and cover bonuses for you and allies). One style feat while raging at 8th. Bloodrager levels count as fighter levels for Greater Weapon Focus and Weapon Specialization. | lvl=1
3 | Kyton Bloodline | Painful strike on criticals at 1st (sickened, harder casting). Climb bonus at 4th; armor of chains at 8th (+4 armor bonus with no penalties, +8 at 16th; as an armor bonus it does not stack with worn armor). Shaken gaze at 16th. Feats include Blind-Fight and Improved Dirty Trick. | lvl=1; ask={ask["regional"]}
3 | Martyred Bloodline | Ancestral strikes at 1st (+1d6 good or evil damage for a round, 3/day). Fire resistance and fear saves at 4th, a save reroll a rage at 8th, 2d6 against opposed alignments at 12th. Feats include Diehard, Heroic Defiance and Toughness. | lvl=1
3 | Medusa Bloodline | Gaze at 1st: a standard action, halve one creature\'s speed for Con-modifier rounds (Fortitude), and stagger it from 8th. Save bonuses at 4th, venomous claws at 12th, petrification at 20th. The feat list names "Greater Fortitude", which is not a feat in the reference files. | lvl=1
3 | Naga Bloodline | A bite at 1st (1d8, magic at 4th). Swim speed at 4th; natural armor and poison saves at 8th; Con poison on the bite at 12th; naga shape III at 16th. Feats include Power Attack, Combat Reflexes and Combat Casting. | lvl=1
2 | Hag Bloodline | Evil eye at 1st (a standard action, –2 AC and attack, 3 + Cha a day). Disease and poison immunity at 4th and 8th; hag transformation (+2 Str, –2 Dex and Wis) at 12th. Mother\'s Gift on the list needs a changeling. Bonus spells [[Blindness/Deafness]] and [[Bestow Curse]]. | lvl=1
2 | Shadow Bloodline | Low-light vision (or darkvision 30 ft. if you have it) at 1st, darker light around you at 4th, cold damage equal to your weapon\'s critical multiplier at 8th, a touch-AC strike at 12th. Feats include Combat Reflexes and Step Up. | lvl=1
2 | Aquatic Bloodline | Ignore underwater penalties for slashing and bludgeoning at 1st, swim 30 ft. and water breathing at 4th, haste and reach underwater at 12th. Great in a sea campaign, weak anywhere else. | lvl=1
''', extra='', sort=True)
    data = _bloodline_data(ref)
    c.h('Bloodline powers by level')
    c.p('The power names of every bloodline, read from the bloodline texts. Most work only while you bloodrage; the 20th-level powers are '
        'always on. Use it to compare what you get at the levels your campaign will reach.', 'small')
    c.table(['Bloodline', '1st', '4th', '8th', '12th', '16th', '20th'],
            [[f'**{n}**'] + (p + [''] * 6)[:6] for n, p, _, _ in data],
            [0.13, 0.145, 0.145, 0.145, 0.145, 0.145, 0.145], title='Powers')
    c.h('Bonus spells and bonus feats')
    c.p('Bonus spells are learned at 7th, 10th, 13th and 16th and can\'t be swapped. Bonus feats come at 6th, 9th, 12th, 15th and 18th, and you '
        'must meet their prerequisites. The arcane and vestige bloodlines count bloodrager levels as fighter levels for their marked feats '
        '(Disruptive and Spellbreaker; Greater Weapon Focus and the Weapon Specialization feats).', 'small')
    c.table(['Bloodline', 'Bonus spells (7th, 10th, 13th, 16th)', 'Bonus feats'],
            [[f'**{n}**', sp, ft] for n, _, sp, ft in data], [0.14, 0.40, 0.46], title='Spells and feats')
    c.h('Bloodline mutations')
    c.p('A mutation replaces one bloodline power. Each one is about damage spells, which a bloodrager casts little, and two of them replace the '
        '4th-level power, usually the best power a bloodline has. Take one only if the power it replaces is weak in your bloodline.', 'small')
    c.rated('mutation', '''
3 | Blood Havoc | +1 damage per die on bloodrager spells of a school you have Spell Focus in, or on your bloodline spells. Replaces the 4th-level power. For an elemental or draconic blaster with [[Burning Hands]] and [[Scorching Ray]] as bloodline spells. | lvl=4
2 | Blood Intensity | Raise a damage spell\'s maximum dice by your Str or Cha modifier, once a day at 3rd caster level and more later (as Intensified Spell). Replaces the 8th-level power. | lvl=8
2 | Blood Piercing | Targets of your damage spells lower their energy resistance and spell resistance by your Str or Cha modifier, a few times a day. Replaces the 4th-level power. | lvl=4
''')
    c.h('Crossblooded pairings')
    c.p('The [[Crossblooded Rager]] takes two bloodlines: both feat lists, either bonus spell, and one power at each power level. The price is '
        f'–2 on all Will saves and no +2 Will in a bloodrage (+1 from 11th). Ask Your GM #{ask["crossblood"]} covers powers that build on lower ones.',
        'small')
    c.table(['Pair', 'Take at 1st / 4th / 8th / 12th', 'Why'], [
        ['Abyssal + Arcane', 'Abyssal claws / demonic bulk / greater arcane bloodrage (haste) / abyssal bloodrage', 'Large size and haste every '
         'rage with no slots. The strongest pairing for a two-handed fighter.'],
        ['Aberrant + Arcane', 'Staggering strike / abnormal reach / greater arcane bloodrage / unusual anatomy', 'Reach 15 ft. with a polearm, '
         'plus haste. A control fighter with Combat Reflexes.'],
        ['Abyssal + Draconic', 'Draconic claws / demonic bulk / breath weapon / dragon wings', 'Large claws, a breath weapon and wings.'],
        ['Destined + Arcane', 'Destined strike / fated bloodrager / greater arcane bloodrage / defy death', 'Luck to AC and saves partly makes '
         'up the Will penalty.'],
        ['Verdant + Abyssal', 'Verdant growth / demonic bulk / botanical plasticity / abyssal bloodrage', 'Fast healing and Large size.'],
    ], [0.18, 0.42, 0.40], small=False)


def rage_powers(g, ask):
    c = g.chapter('Rage Powers for the Primalist', 'Two rage powers in place of a bloodline power, at 4th and every 4 levels', key='rage-powers')
    c.bottom('Only the [[Primalist]] gets rage powers, two at a time in place of the bloodline power at 4th, 8th, 12th, 16th or 20th (your choice '
             'each time). Bloodrager level counts as barbarian level for them. The best line is the beast totem: claws at 4th, natural armor at '
             '8th and pounce at 12th. Rage powers from the primalist are not the rage power class feature, so [[Extra Rage Power]] stays closed.')
    c.p(f'This tome rates the Core rage power list; whether you can pick from the Unchained list is Ask Your GM #{ask["primalist"]}. The Lvl '
        'column is the earliest level a primalist can take the power (its own level prerequisite, rounded up to the next primalist pick).', 'small')
    c.rated('ragepower', f'''
5 | Beast Totem, Lesser | Two claws at full BAB (1d6) while raging. The start of the pounce line. | lvl=4
5 | Beast Totem | +1 natural armor while raging, +1 per 4 levels. Needs lesser beast totem. | lvl=8
5 | Beast Totem, Greater | Pounce (a full attack after a charge) and claws 1d8 x3 while raging. Barbarian level 10 and beast totem. | lvl=12
4 | Superstition | +2 morale on saves against spells, supernatural and spell-like abilities, +1 per 4 levels. While raging you can\'t be a willing target of any spell and must save against all spells, even allies\'. | lvl=4; ask={ask["superstition"]}
4 | Witch Hunter | +1 damage per 4 levels against creatures with spells or spell-like abilities. Needs superstition. | lvl=4
4 | Spell Sunder | Once a rage, sunder an ongoing spell effect with a combat maneuver check. | lvl=4
4 | Come and Get Me | Foes get +4 on attacks and damage against you, but every attack against you provokes from you first. With Combat Reflexes, a killer. 12th level. | lvl=12
3 | Knockback | Once a round, a bull rush in place of a melee attack that deals your Str modifier. | lvl=4
3 | Quick Reflexes | One extra attack of opportunity a round while raging. | lvl=4
3 | Reckless Abandon | –1 AC for +1 attack while raging, growing every 4 levels. | lvl=4
3 | Increased Damage Reduction | +1 to your DR while raging; up to three times. 8th level. | lvl=8
3 | Elemental Rage, Lesser | +1d6 energy on melee attacks for a round, once a rage. 4th level. | lvl=4
3 | Elemental Rage | +1d6 energy on every melee attack while raging. Needs the lesser power; 8th level. | lvl=8
3 | Fearless Rage | Immune to shaken and frightened while raging. 12th level. | lvl=12
3 | Clear Mind | Reroll one failed Will save a rage. 8th level. | lvl=8
3 | Intimidating Glare | A move action to demoralize an adjacent foe. | lvl=4
3 | Spirit Totem, Lesser | Spirit wisps make one slam (1d4 negative energy + Cha) at an adjacent foe each round. | lvl=4
3 | Spirit Totem | 20% miss chance against ranged attacks and attacks from non-adjacent foes. Needs the lesser power; 6th level. | lvl=8
2 | Mighty Swing | Automatically confirm one critical threat a rage. 12th level. | lvl=12
2 | Unexpected Strike | One attack of opportunity a rage against a foe moving into your reach. 8th level. | lvl=8
2 | Swift Foot | +5 ft. speed while raging; up to three times. | lvl=4
2 | Renewed Vigor | A standard action to heal 1d8 + Con once a day while raging (more dice every 4 levels). | lvl=4
2 | Moment of Clarity | Once a rage, ignore the rage\'s penalties and limits for a round (you lose its bonuses too). | lvl=4
2 | Animal Fury | A bite at BAB –5 while raging. | lvl=4
4 | Eater of Magic | Once a rage, reroll a failed save against a spell, supernatural or spell-like ability; on a success you also gain temporary hit points. | lvl=4
3 | Ferocious Mount | Your mount rages with you while you ride or stand next to it, for one extra round of rage per round. Combines with the [[Bloodrider]] (that archetype doesn\'t touch bloodline powers). | lvl=4
2 | Spirit Steed | Your mount gains DR/magic equal to half your level while you rage and ride. Needs ferocious mount; 6th level. | lvl=8
3 | Disruptive | While raging you gain the Disruptive feat. Needs superstition; 8th level. | lvl=8
3 | Spellbreaker | While raging you gain the Spellbreaker feat. Needs disruptive; 12th level. | lvl=12
3 | Fiend Totem, Lesser | A gore (1d8) while raging; a secondary attack at –5 when you also use weapons. | lvl=4
3 | Knockdown | Once a rage, a trip in place of a melee attack that deals your Str modifier and doesn\'t provoke. | lvl=4
3 | Guarded Stance | A move action: +1 dodge AC against melee for Con-modifier rounds, +1 per 6 levels. | lvl=4
2 | Rolling Dodge | The same against ranged attacks. | lvl=4
3 | Internal Fortitude | Immune to sickened and nauseated while raging. 8th level. | lvl=8
3 | Unrestrained Rage | Immune to paralysis while raging, and you can rage as an immediate action when something would paralyze you. 12th level. | lvl=12
3 | Terrifying Howl | A standard action: shaken foes within 30 ft. save or are panicked. 8th level. | lvl=8
2 | Flesh Wound | Once a rage, a Fortitude save to halve one attack\'s damage and make it nonlethal. 10th level. | lvl=12
2 | Powerful Blow | Once a rage, +1 damage (+1 per 4 levels) on one hit. | lvl=4
2 | Surprise Accuracy | Once a rage, +1 morale (+1 per 4 levels) on one attack. | lvl=4
2 | Strength Surge | Once a rage, add your level to one Str check, maneuver check or CMD. | lvl=4
2 | No Escape | Once a rage, follow a withdrawing foe at double speed. | lvl=4
2 | Roused Anger | Rage while fatigued, but you are exhausted for 10 minutes per round afterwards. | lvl=4
2 | Sunder Enchantment | A successful sunder suppresses a magic item for a round or more. Needs spell sunder; 8th level. | lvl=8
2 | Raging Grappler | Starting a grapple while raging also deals grapple damage. For a blood conduit. | lvl=4
2 | Overbearing Advance | Successful overruns deal your Str bonus while raging. | lvl=4
1 | Scent | Scent while raging. | lvl=4
1 | Raging Leaper | Your level as a bonus on Acrobatics to jump while raging. | lvl=4
''', sort=True)
