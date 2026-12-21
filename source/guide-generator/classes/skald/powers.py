"""Skald tome: rage powers a skald can share through inspired rage, rated for the song; the ones he can't take; the narrow ones.

The skald text points to the Core barbarian list ("see pages 32-34 of the Core Rulebook"), so every name here is a power in the
barbarian-rage-powers group of builder-ref. Summaries were written from each power's text. Lvl is the first skald rage power level (3rd,
6th, 9th, 12th, 15th, 18th) at or after the minimum level the power's own text gives ("at least Nth level"); set_lvl reads it at build time.
Powers that need a standard action or rounds of rage to activate are listed apart, as the class text forbids them.
"""
import re

from guidegen.dsl import Table

GROUP = 'barbarian-rage-powers'
MIN_LVL = re.compile(r'(?:at least|be) (\d+)(?:st|nd|rd|th) level', re.I)
PICKS = (3, 6, 9, 12, 15, 18)


def _text(ref, hit):
    t = ref.text(hit['cat'], hit['idx'])
    return t.get('t', '') if isinstance(t, dict) else str(t or '')


def set_lvl(ref, entries):
    """lvl = the first skald rage power level at or after the power's own minimum level."""
    for e in entries:
        if 'lvl' in e.opts:
            continue
        hit = ref.find('option', e.opts.get('db') or e.name, group=GROUP)
        m = MIN_LVL.search(_text(ref, hit)) if hit else None
        lo = int(m.group(1)) if m else 3
        e.opts['lvl'] = str(next(p for p in PICKS if p >= lo))


# (title, intro, rows). Ratings are for the power shared through the song with a typical martial party.
GROUPS = [
    ('Totem powers', 'A skald can take totem powers from one totem group only, as a barbarian can (the [[Totem Channeler]] is the exception). '
     'Beast and spirit are the two best groups for a party; pick one at 3rd.', '''
5 | Beast Totem, Lesser | Two primary claws (1d6 + Str) for every raging ally. They matter when an ally fights with no weapon or pounces with none in hand, and they open the line. |
5 | Beast Totem | Needs lesser beast totem. A natural armor bonus for every raging ally: +1, rising every 4 levels. |
5 | Beast Totem, Greater | Needs beast totem. Pounce for every raging ally: a full attack at the end of a charge. Claws grow to 1d8, ×3. The skald\'s signature power. |
5 | Spirit Totem, Lesser | Every raging ally gets a spirit slam each round at an adjacent living foe: full BAB plus your Cha modifier, 1d4 + your Cha negative energy. The class text names this power: allies use your Cha. |
4 | Spirit Totem | Needs lesser spirit totem. A 20% miss chance against ranged attacks and reach attacks for every raging ally. |
4 | Spirit Totem, Greater | Needs spirit totem. Living foes adjacent to each ally take 1d8 negative energy at the start of the ally\'s turn, and the wisps reach 15 ft. |
3 | Celestial Totem, Lesser | Cure spells heal every raging ally 1 more point per caster level; other healing adds the healer\'s class level. |
3 | Celestial Totem | 9th (barbarian 8th); unlike the other totems its text doesn\'t require the lesser power. Daylight and an invisibility purge (nongood creatures only) around each ally. |
3 | Celestial Totem, Greater | Needs celestial totem. Spell resistance 11 + your level against evil spells and +2 on saves against evil creatures. |
3 | Cult Totem, Lesser | Morale and flanking bonuses on attack go to damage instead. Pairs badly with your own spells\' morale attack bonuses. |
3 | Cult Totem | An attack of opportunity on a foe in reach who damages an ally in melee, once a day per foe. |
3 | Cult Totem, Greater | Stay conscious and raging until the end of your next turn when hit point damage would drop you. |
3 | Moon Totem, Lesser | Darkvision 30 ft. (or +30 ft.) for every raging ally. |
3 | Moon Totem | Needs lesser. +1/2 level on Perception to pinpoint unseen foes, who gain no bonus to hit you. |
3 | Moon Totem, Greater | Needs moon totem. Ignore concealment miss chances; total concealment counts as concealment. |
2 | Fiend Totem, Lesser | A gore attack for every raging ally. |
2 | Fiend Totem | Needs lesser. Anyone who hits an ally in melee takes 1d6 piercing. |
3 | Fiend Totem, Greater | Needs fiend totem. Adjacent good creatures are shaken and take 2d6 each turn. Evil-leaning. |
2 | Chaos Totem, Lesser | +1 deflection AC against lawful foes and a save bonus against confusion and lawful effects, rising with more chaos totem powers. |
2 | Chaos Totem | Needs lesser. +4 Escape Artist and a 25% chance to ignore critical hits and sneak attacks. |
2 | Chaos Totem, Greater | Needs chaos totem. DR/lawful equal to half your level, and chaotic weapons. |
2 | Daemon Totem, Lesser | A save bonus against acid, death effects, disease and poison. |
2 | Daemon Totem | A temporary negative level on a confirmed critical hit. |
2 | Daemon Totem, Greater | Heal 5 when you kill a foe of at least half your CR. |
2 | Atavism Totem, Lesser | A bite for every raging ally. |
2 | Atavism Totem | Ferocity for every raging ally. |
2 | Atavism Totem, Greater | Trample for every raging ally. |
2 | Spire Totem, Lesser | +1 morale on attacks against a foe that attacked an ally last round. Doesn\'t stack with other morale attack bonuses. |
2 | Spire Totem | Nonlethal damage with no penalty, plus half your level on it. |
2 | Spire Totem, Greater | Allies within 30 ft. of each raging ally gain +2 morale on Will saves (overlaps the song\'s own Will bonus) and roll twice against fear. |
2 | Dragon Totem | Needs animal fury and intimidating glare. +1 Perception and +1 morale on saves against fear, paralysis and sleep. |
2 | Dragon Totem Resilience | Energy resistance tied to the dragon\'s colour. |
2 | Psychopomp Totem, Lesser | +1 deflection AC against undead and a bonus on saves against death effects and disease. |
2 | Psychopomp Totem | Creatures with fast healing or regeneration you strike must save or lose it. |
2 | Psychopomp Totem, Greater | Blindsight for undead within 30 ft. and weapons that harm undead better. |
2 | Ancestor Totem, Lesser | +2 insight on one skill the ally can use while raging. |
2 | Ancestor Totem | Needs lesser. +4, on any skill, even one rage forbids. |
2 | Sun Totem, Lesser | Immunity to heat and +2 Fortitude against its effects. |
2 | Sun Totem | Fire resistance 10. |
2 | Sun Totem, Greater | Fire resistance 20 and a halo that burns adjacent foes. |
2 | Elemental Totem, Lesser | A save bonus against spells of one element. Opens that element\'s totem at 6th and its greater totem at 12th (barbarian 10th); only one element. |
2 | World Serpent Totem | +1 insight AC against outsiders and aberrations. |
2 | World Serpent Spirit | Weapons count as every alignment for DR. |
2 | World Serpent Totem Unity | Doubles fast movement and the insight AC; can\'t be knocked prone. Few allies have fast movement. |
'''),
    ('Offensive powers', 'Damage and accuracy for every raging ally. Elemental rage is the strongest pure damage boost a skald can share; '
     'reckless abandon and the linnorm curses add a little to every swing.', '''
5 | Elemental Rage | Needs lesser elemental rage. Every melee attack of every raging ally deals +1d6 acid, cold, electricity or fire, all song long. |
4 | Elemental Rage, Lesser | Once per rage, a swift action: +1d6 energy on melee attacks for 1 round. Weak alone, the gate to elemental rage. |
4 | Elemental Rage, Greater | Needs elemental rage. Critical hits add 1d10 energy (2d10 at ×3, 3d10 at ×4). |
4 | Reckless Abandon | Each raging ally may take –1 AC for +1 attack, both growing every 4 levels. Free to use, ally by ally. |
3 | Linnorm Death Curse, Fjord | +1 cold damage on every melee attack, and a curse on whoever drops you (Will negates). Ice, taiga, tarn and crag work the same with cold, electricity, acid and fire. |
3 | Linnorm Death Curse, Cairn | +1 negative energy damage on melee attacks; a curse of decay on whoever drops you. The tor curse is the same with fire. |
3 | Knockback | Once a round, a bull rush in place of a melee attack, dealing Str damage. No attack of opportunity. For Str allies with high CMB. |
3 | Knockdown | Once per rage, a trip in place of a melee attack, dealing Str damage. |
3 | Intimidating Glare | A move action: demoralize an adjacent foe. Raging allies can still use Intimidate. |
3 | Strength Surge | Once per rage, an immediate action: add your skald level to one Str check, combat maneuver or CMD. |
3 | Witch Hunter | Needs superstition. +1 damage against creatures with spells or spell-like abilities, +1 every 4 levels. |
3 | Quick Reflexes | One more attack of opportunity a round for every raging ally. |
3 | Mighty Swing | Once per rage, automatically confirm a critical threat. |
3 | Ghost Rager | Full damage to incorporeal creatures with any weapon, and a morale bonus to touch AC. |
3 | Summer Rage | Creatures in each raging ally\'s reach are fatigued (Fortitude negates for a day). Only one season power. |
2 | Autumn Rage | +2 on trip, reposition and critical confirmation. Only one season power. |
2 | Powerful Blow | Once per rage, a swift action: +1 damage on one hit, +1 every 4 levels. Opens bleeding and crippling blow. |
2 | Surprise Accuracy | Once per rage, a swift action: +1 morale on one attack, +1 every 4 levels. Opens the accuracy line. |
2 | Bleeding Blow | Needs powerful blow. Bleed equal to the powerful blow bonus. |
2 | Crippling Blow | Needs powerful blow. Trade the bonus for ability damage. |
2 | Deadly Accuracy | Needs surprise accuracy. Double it on a critical confirmation. |
2 | Sharpened Accuracy | Needs surprise accuracy. Ignore concealment and cover on that attack. |
2 | Lethal Accuracy | Needs surprise and deadly accuracy, 16th level. +1 critical multiplier on that attack. |
2 | Come and Get Me | A free action: foes get +4 on attacks and damage against you, but every attack provokes from you first. Dangerous for an ally who didn\'t ask for it. |
2 | Battle Roar | Needs intimidating glare. 1d6 sonic on a successful glare. |
2 | Unexpected Strike | Once per rage, an attack of opportunity on a foe who moves into your reach. |
2 | Savage Dirty Trick | Once a round, a dirty trick in place of a melee attack, no attack of opportunity. |
2 | Impelling Disarm | Once per rage, a disarm in place of a melee attack. |
2 | Animal Fury | A bite for every raging ally (at –5 beside weapons). Opens the bite powers. |
2 | Brawler | Counts as Improved Unarmed Strike (1d6 if you have it). For a monk or brawler ally. |
2 | Brawler, Greater | Needs brawler. Two-Weapon Fighting with unarmed strikes. |
2 | Erratic Charge | A 5-ft. jog at the start of a charge. With pounce, it opens more charge lanes. |
2 | Erratic Charge, Greater | Needs erratic charge. 10 ft. instead. |
2 | Raging Grappler | Extra effects on a successful grapple. For a grappling ally. |
2 | Hidden Name 597\'s Curse | An aura that saps the Str of foes who start their turn next to the ally (Fortitude negates). |
2 | Smasher | Once per rage, ignore hardness on a sunder or an object. |
2 | Furious Draw | Counts as Quick Draw. |
2 | Furious Barrage | Needs furious draw. Rapid Shot with thrown weapons. |
'''),
    ('Defensive powers', 'Saves, damage reduction and condition immunities for every raging ally. These are what make a skald\'s party hard to '
     'shut down. Superstition has a cost: read its row.', '''
4 | Superstition | +2 morale on saves against spells, supernatural and spell-like abilities (+1 every 4 levels). But a raging ally can\'t be a willing target of any spell and must save against your [[Haste]] too. Cast buffs before the song. |
4 | Increased Damage Reduction | +1 DR/— for every raging ally, on top of the skald\'s shared DR. Up to three times. |
4 | Internal Fortitude | Immune to sickened and nauseated. |
4 | Fearless Rage | Immune to shaken and frightened. |
4 | Clear Mind | Once per rage, an immediate action: reroll a failed Will save. |
4 | Eater of Magic | Needs superstition. Once per rage, reroll a failed save against a spell or supernatural ability; success gives temporary hit points. |
4 | Disruptive | Needs superstition. Every raging ally gains the Disruptive feat: foes casting next to them pay +4 on defensive casting. |
4 | Spellbreaker | Needs disruptive. Every raging ally gains Spellbreaker: attacks of opportunity on foes who fail to cast defensively. |
3 | Spell Sunder | Needs witch hunter. Once per rage, sunder a spell effect with a combat maneuver: suppress it, or dispel it on a big success. |
3 | Sunder Enchantment | Needs spell sunder. A successful sunder suppresses a magic item for a round or more. |
3 | Energy Resistance | Resistance to one energy type equal to half your level. Take it again for another type. |
3 | Guarded Life | Below 0 hit points, 1 point of lethal damage per level becomes nonlethal, and you stabilize. |
3 | Flesh Wound | Once per rage, a Fortitude save to take half damage from one attack, as nonlethal. |
3 | Fierce Fortitude | +4 on saves against disease and poison. A skald must be trained in Intimidate to take it. |
3 | Celestial Blood, Greater | Once per rage, reroll an ability check, skill check or save. |
3 | Infernal Blood, Greater | +4 on saves against enchantment and fear. |
2 | Guarded Life, Greater | Needs guarded life. One more point per level converted. |
3 | Deathless Frenzy | At 0 or fewer hit points, ignore the effects for 1 round, even death, so healing can save you. At least 12th level. |
2 | Energy Resistance, Greater | Needs energy resistance. Once per rage, halve one attack\'s damage before resistance. |
2 | Energy Absorption | Once per rage, absorb one attack of the chosen energy as temporary hit points. |
2 | Energy Eruption | Once per rage, absorb an energy attack and throw it back. |
2 | Guarded Stance | A move action: +1 dodge AC against melee for Con rounds (+1 every 6 levels). Each ally spends their own move action. |
2 | Rolling Dodge | The same against ranged attacks. |
2 | Reflexive Dodge | Needs rolling dodge. The dodge bonus on Reflex too. |
2 | Renewed Vitality | Ignore ability damage while raging. Needs renewed vigor, which a skald can\'t take: only a skald with renewed vigor from another source qualifies. |
2 | Abyssal Blood, Greater | Resistance 5 to acid, cold and fire. |
2 | Celestial Blood | Resistance 5 to acid and cold. |
2 | Infernal Blood | Fire resistance 5 and +2 on saves against poison. |
2 | Undead Blood, Greater | Cold resistance 10 and DR 10/— against nonlethal damage. |
'''),
    ('Blood powers', 'Twenty-one blood powers from the Advanced Class Guide. Their texts give no prerequisites; whether the lesser one comes '
     'first is the same open question the barbarian tome asks. Abyssal blood is the standout for a party.', '''
4 | Abyssal Blood | Once a day when the ally enters the song, they can grow one size category (as enlarge person). A Large party for one fight a day. |
3 | Draconic Blood | Resistance 5 to one energy type and +1 natural armor. |
3 | Draconic Blood, Greater | A breath weapon once a day for every raging ally: 1d6 per 2 levels, cone or line. |
3 | Elemental Blood, Greater | A movement mode: burrow 30 (acid), swim 60 (cold), +30 ft. land speed (fire) or fly 60 good (electricity). Electricity gives every raging ally flight. |
3 | Elemental Blood, Lesser | Three times a day, a swift action: +1d6 energy on melee attacks for a round. |
3 | Infernal Blood, Lesser | Three times a day, a swift action: flaming weapons for a round. |
3 | Fey Blood, Greater | Blur for a round whenever the ally moves 10 ft. |
3 | Celestial Blood, Lesser | Good-aligned melee attacks and +1d6 against evil outsiders. |
2 | Elemental Blood | Energy resistance 10 to the type chosen with lesser elemental blood. |
2 | Abyssal Blood, Lesser | Two claws. |
2 | Draconic Blood, Lesser | Two claws. |
2 | Fey Blood, Lesser | A confirmed critical confuses for a round (Will negates). |
2 | Fey Blood | Charges ignore difficult terrain. |
2 | Undead Blood | Ghost touch melee attacks. |
2 | Undead Blood, Lesser | A charge hit shakes the foe for rounds equal to half your level. |
'''),
    ('Senses, movement and other powers', 'Senses for the whole party are worth more from a skald than from a barbarian: one pick lets every '
     'raging ally see in the dark or smell hidden foes.', '''
3 | Scent | Scent for every raging ally: locate unseen foes. |
3 | Primal Scent | Needs scent. +1/2 level on tracking by scent and on pinpointing creatures. |
3 | Night Vision | Darkvision 60 ft. Needs low-light vision as a rage power or racial trait (yours, not each ally\'s). |
3 | Low-Light Vision | Low-light vision while raging. Opens night vision. |
3 | Swift Foot | +5 ft. speed for every raging ally. Up to three times. |
3 | Air Totem, Greater | Needs air totem (and lesser elemental totem, air). An aura of winds: casters adjacent to the ally need a concentration check and ranged attacks against them take –4. | lvl=12
3 | Water Totem | Needs lesser elemental totem (water). Every raging ally breathes water. | lvl=6
2 | Sprint | Needs swift foot. Once per rage, run 6 times speed or charge 3 times speed. |
2 | No Escape | Once per rage, follow a withdrawing foe at double speed. |
2 | Hidden Name 171\'s Veil | Stealth while raging, +1/2 level on it, and concealment against ranged attacks and attacks of opportunity. |
2 | Dissipating Rage | Fog and smoke give no concealment near the ally. |
2 | Water Totem, Greater | Needs water totem. Tremorsense 30 ft. underwater, and freedom of movement in water. | lvl=12
2 | Air Totem | Needs lesser elemental totem (air). Once per rage, air walk for 1 round. | lvl=6
2 | Earth Totem | Needs lesser elemental totem (earth). Burrow 20 ft. through loose earth. | lvl=6
2 | Earth Totem, Greater | Needs earth totem. Manufactured weapons that hit the ally take damage. | lvl=12
2 | Fire Totem | Needs lesser elemental totem (fire). A foe who confirms a critical with a slashing or piercing weapon is burned. | lvl=6
2 | Fire Totem, Greater | Needs fire totem. A 10-foot cloud of smoke around the raging ally; creatures in it save each round against heavy smoke, and the ally is immune. | lvl=12
2 | Raging Climber | +level on Climb. Opens bestial climber. |
2 | Raging Swimmer | +level on Swim. Opens bestial swimmer. |
2 | Raging Leaper | +level on jumps. Opens raging flier and bestial leaper. |
2 | Bestial Climber | Needs raging climber. A climb speed equal to land speed. |
2 | Bestial Swimmer | Needs raging swimmer. A swim speed equal to land speed. |
2 | Bestial Leaper | Needs raging leaper. Move and act at any point of the move (a move action, not a standard one). |
2 | Raging Flier | Needs raging leaper. Once per rage, fly your speed as a move action, even as part of a charge. |
'''),
]

# Powers a skald can't choose: they need a standard action or rounds of rage to activate (class text), or need one that does.
CANT = [
    ['Standard action', 'Terrifying howl, renewed vigor, ground breaker, hissing rage, master of the deep, winter rage, dragon totem wings.'],
    ['Rounds of rage', 'Auspicious mark, greater ancestor totem, feasting bite, ferocious beast, ferocious mount, fueled by vengeance, flight '
                       'response, pack rage, Hidden Fire Queen\'s pyre.'],
    ['Need one of those first', 'Regenerative vigor and renewed vitality (renewed vigor), renewed life (renewed vitality), greater ground breaker '
                                '(ground breaker), greater ferocious beast and greater ferocious mount (their lesser powers).'],
    ['Unclear (Ask Your GM)', 'Moment of clarity (its round "still counts" against the day), perfect clarity and ultimate clarity (need it), '
                              'unrestrained rage and savage intuition (they start a rage).'],
]

# Powers rated 1 for a skald: they need a bite, a mount, drink, or something the party rarely has.
NARROW = [
    ['Bites and gores', 'Greater animal fury, bloody bite (half-orcs), savage jaw, penetrating bite, viper\'s kiss, viper\'s breath, enhance venom, '
                        'tyrant totem (all three), hive totem (all three), boar\'s charge, disemboweling tusks, armor ripper.'],
    ['Mounts and companions', 'Ferocious trample, greater ferocious trample, spirit steed, contagious rage.'],
    ['Drink', 'Liquid courage, roaring drunk, staggering drunk, good for what ails you. A [[Bacchanal]] may like them.'],
    ['Grapples, hurls and gore', 'Suffocating grip (both), body bludgeon, bloody fist, feast of blood, breathtaker, kelizandri\'s tide, lesser '
                                 'hurling, hurling, greater hurling, hurling charge, savage hurl, two-fanged pounce, overbearing advance, '
                                 'overbearing onslaught.'],
    ['Inspire ferocity', 'Gives your reckless abandon to allies who already have it from your song.'],
    ['Odd or narrow', 'Bestial flyer (needs a fly speed), raging flyer, eclipsing rage (both), lizard stride, water sense, spring rage, roused '
                      'anger, boasting taunt (rewards drinking), raging whirlwind (after a critical hit), gearbreaker, linnorm curses beyond the first, spiritual awareness (needs trap sense), inured to the dead.'],
]


def rage_powers(g, ref, ask):
    c = g.chapter('Rage Powers', 'The powers a skald shares through inspired rage, rated for the song', key='rage-powers')
    c.bottom('Pick one line at 3rd and follow it: the beast totem line (natural armor at 6th, pounce for every ally at 12th), the spirit totem '
             'line (a Cha-powered slam for every ally at 3rd), or the elemental rage line (+1d6 on every ally\'s melee attack at 9th). '
             'Superstition, increased damage reduction, internal fortitude and fearless rage fill the gaps.')
    c.p(f'From the skald text: a rage power at 3rd and every 3 levels after, chosen from the Core Rulebook barbarian list (the Unchained list '
        f'is Ask Your GM #{ask["unchained"]}). It can\'t be one that needs a standard action or rounds of rage to activate. When you start an '
        f'inspired rage you choose which of your powers to add, and every ally in the song gets them at your skald level, using your ability '
        f'modifier where the power names one. A power that needs another power works only if you can grant both. Once-per-rage powers work '
        f'once per inspired rage for each ally. Powers from another source (barbarian levels, [[Extra Rage Power]], an item) work for you but '
        f'not your allies (official FAQ).', 'small')
    c.h('Quick picks by level')
    c.p('Rage powers for four common skalds, in the order the Build Paths take them. Each pick meets its level and power prerequisites.', 'small')
    c.table(['Lvl', 'Beast pack', 'Spirit chorus', 'Elemental fury', 'Spell-breaker'], [
        ['3', 'Beast totem, lesser', 'Spirit totem, lesser', 'Reckless abandon', 'Superstition'],
        ['6', 'Beast totem', 'Spirit totem', 'Elemental rage, lesser', 'Witch hunter'],
        ['9', 'Internal fortitude', 'Increased damage reduction', 'Elemental rage', 'Disruptive'],
        ['12', 'Beast totem, greater', 'Spirit totem, greater', 'Elemental rage, greater', 'Spellbreaker'],
        ['15', 'Increased damage reduction', 'Internal fortitude', 'Increased damage reduction', 'Eater of magic'],
        ['18', 'Fearless rage', 'Fearless rage', 'Fearless rage', 'Fearless rage'],
    ], [0.07, 0.235, 0.235, 0.23, 0.23], small=True)
    for title, intro, rows in GROUPS:
        c.h(title)
        c.p(intro, 'small')
        es = c.rated('power', rows, sort=True)
        set_lvl(ref, es)
    c.h('Powers a skald can\'t take')
    c.p(f'The class text bars any power that needs a standard action or rounds of rage to activate. Unclear cases are Ask Your GM #{ask["eligible"]}.', 'small')
    c.blocks.append(Table(['Why', 'Powers'], CANT, [0.22, 0.78], small=True))
    c.h('Narrow powers (1 for a skald)')
    c.p('Legal picks that rarely help a party. Read the power before you take one for a special campaign.', 'small')
    c.blocks.append(Table(['Kind', 'Powers'], NARROW, [0.22, 0.78], small=True))
