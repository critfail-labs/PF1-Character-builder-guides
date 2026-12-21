"""Occultist tome: playing the class. Action economy, a level-by-level guide, lending implements, and tactics by foe.

Action types and costs are from the focus power texts in builder-ref (text/class-options.json, occultist-implements); class numbers
(spell levels, school and focus power counts) are from the class table and text. Advice is the tome's own."""


def playing(g, ask):
    c = g.chapter('Playing an Occultist', 'Action economy, a level-by-level guide, lending implements and tactics by foe', key='play')
    c.bottom('Your standard action is precious: most focus powers and all your spells use it. Spend round 1 on the action that changes the fight '
             '(quickness, a servitor, energy blast, binding pattern), then fall back on your weapon or a 1-point power. Use the swift and '
             'immediate powers (mind barrier, sudden insight, danger sight, sudden speed) every round you can: they are the occultist\'s hidden '
             'action economy. Never end a day with focus left over.')

    c.h('Actions: what each power costs you')
    c.p('Every focus power by the action it takes. Points are the base cost from an implement (double from generic focus).', 'small')
    c.table(['Action', 'Focus powers (cost)', 'Use it for'], [
        ['Free', 'servitor extension (1), shape mastery (up to Int), metamagic master, spell power (2)', 'Stretching what you already cast.'],
        ['Immediate', 'mind barrier (2), energy shield (2), danger sight (1), warrior\'s resilience, counterstrike (1), shield ally (2), '
                      'martyr\'s benediction (1), necromantic servant rebuild (1)', 'Saving yourself or an ally off-turn. Uses next round\'s swift action.'],
        ['Swift', 'mind barrier (1), energy shield (1), sudden insight (1), sudden speed (1)', 'Every round: a buff that costs no standard action.'],
        ['Move', 'side step (1, part of a move), combat trick (3), footsteps of the rough beast (1)', 'Repositioning without provoking.'],
        ['Standard', 'servitor, legacy weapon, aegis, quickness, size alteration, energy ray, energy blast, flesh mend, binding pattern, '
                     'mind slumber, cloud mind, unseen, color beam, pain wave, spirit shroud, mind over gravity and most others (1 to 3)',
                     'Your main action: one per round. Plan the fight around it.'],
        ['Full-round', 'object seer, soulbound puppet, guardian aura (3)', 'Out of combat, or when nothing else matters.'],
        ['1 minute or more', 'shift focus, magic circles, outside contact, conjure implement, false persona', 'Between fights.'],
    ], [0.14, 0.56, 0.3], small=True)
    c.callout('tip', 'Buff before the door opens',
              'Legacy weapon and aegis last 1 minute, mind over gravity and spirit shroud 1 minute a level, servitor 1 minute: cast them in the '
              'round before a fight when you can. A standard action spent in combat on a buff is one not spent on the foe. Quickness lasts only 1 '
              'round a level, so cast it in combat, on the ally who will full-attack.')

    c.h('Level by level')
    c.p('What a single-classed occultist gets at each step (class table and text) and what most builds do with it. See [[ch:build-paths]] for '
        'complete plans.', 'small')
    c.table(['Lvl', 'You gain', 'What to do with it'], [
        ['1', 'Two schools, both base powers and one more, knacks, mental focus (level + Int), 1st-level spells',
         'Pick the two schools that make your role. Spend focus on the base powers freely: you have 5 to 6 points and nothing else to buy.'],
        ['2', 'Third school, magic item skill, object reading', 'A support school (abjuration or conjuration). Buy a wand of [[Cure Light Wounds]].'],
        ['3', 'Focus power', 'Flesh mend, energy shield, mind slumber, danger sight or unseen: the first powers with a level minimum.'],
        ['4', 'Shift focus, 2nd-level spells', '[[Glitterdust]] or [[Mirror Image]]. Shift focus rescues a spent implement after a long fight.'],
        ['5', 'Aura sight, focus power', 'Quickness or energy blast: the class\'s first big power. Unraveling for dispels.'],
        ['6', 'Fourth school', 'Resonant powers reach +4 on physical enhancement. Pick a school for its spells now: one of each level at once.'],
        ['7', 'Focus power, 3rd-level spells', '[[Haste]], [[Fireball]] or [[Displacement]]; binding pattern, side step or mind over gravity. '
                                               'Extend Resonant Power opens.'],
        ['8', 'Magic circles, outside contact', 'A safe camp each night and one divination a day. BAB +6: Vital Strike.'],
        ['9', 'Focus power', 'Shadow beast, wall of power or telekinetic mastery.'],
        ['10', 'Fifth school, 4th-level spells', '[[Dimension Door]], [[Confusion]] or [[Freedom of Movement]].'],
        ['11', 'Focus power', 'Globe of negation for a caster duel, or one more combat power.'],
        ['12', 'Binding circles, more outside contact', 'Physical enhancement +6. Bind a foe you can lure.'],
        ['13', 'Focus power, 5th-level spells', '[[Teleport]], [[Wall of Force]] or [[Dominate Person]]. Third eye blindsense at 12 points.'],
        ['14', 'Sixth school', 'A school for its spells only is fine now.'],
        ['16', 'Fast circles, 6th-level spells', '[[Disintegrate]], [[Heal]] or [[Chain Lightning]]. Binding circles in a fight.'],
        ['18', 'Seventh school', 'Physical enhancement +8.'],
        ['20', 'Implement mastery', '+4 DC and level on one school\'s powers, or a Chronicle of Legends capstone (see [[ch:class-features]]).'],
    ], [0.06, 0.34, 0.6], small=True)

    c.h('Lending implements')
    c.p('Any ally who carries an implement gets its resonant power. While it is away you can\'t spend its focus and you cast its spells as without an '
        'implement. Lend implements whose resonant power matters more to the ally than to you, and whose spells you rarely cast in combat.', 'small')
    c.table(['Implement', 'Who wants it', 'What you lose while it is lent'], [
        ['Transmutation (belt or boots)', 'The fighter or barbarian: up to +8 Str. Better than a belt of giant strength until 16th.', 'Legacy weapon, '
         'quickness and transmutation spells. A gish keeps this one.'],
        ['Abjuration (cloak or amulet)', 'The weakest-save ally. Doesn\'t stack with a cloak of resistance.', 'Mind barrier, energy shield, abjuration spells.'],
        ['Illusion (ring or hat)', 'A back-line caster or archer: distortion concealment (standard action to start).', 'Unseen, illusion spells.'],
        ['Divination (goggles or lenses)', 'The scout or rogue: Perception, darkvision, see invisibility.', 'Sudden insight, danger sight.'],
        ['Enchantment (crown or necklace)', 'The face: Charisma-based checks.', 'Binding pattern, mind slumber.'],
    ], [0.24, 0.42, 0.34], small=True)

    c.h('Tactics by foe')
    c.table(['Foe', 'What works', 'What fails'], [
        ['Big brute', 'Binding pattern or mind slumber (Will is often low), [[Slow]], mind barrier and danger sight against its hits.', 'Melee trades '
         'at a d8.'],
        ['Caster', 'Mental discord (no concentration, hard casting), unraveling and [[Dispel Magic]], globe of negation, cloud mind.', 'Will saves '
         'against enchantments.'],
        ['Swarm or mob', 'Energy blast, [[Fireball]], pain wave, wall of power.', 'Single-target powers.'],
        ['Undead and constructs', 'Energy ray, energy blast, legacy weapon with the right special ability, philosopher\'s touch, [[Disintegrate]].',
         'Enchantment and mind fear (mind-affecting).'],
        ['Incorporeal', 'Legacy weapon ghost touch, energy ray (force is not an option: pick an energy).', 'Plain weapons.'],
        ['Flying foe', 'Mind over gravity, energy ray, [[Glitterdust]].', 'Melee from the ground.'],
        ['Invisible foe', 'Third eye see invisibility (9 points from 7th), [[See Invisibility]], [[Glitterdust]].', 'Area powers you can\'t aim.'],
        ['Outsiders and summons', 'Planar ward (–4 to hit you), [[Dismissal]], unraveling on summons, a magic circle.', 'Mind-affecting powers on '
         'many outsiders.'],
    ], [0.17, 0.53, 0.3], small=True)
    c.callout('note', 'Fear is your off switch',
              'Your spells have emotion components, so a frightened or shaken occultist can\'t cast most of them (focus powers still work: they '
              'are not spells). Carry [[Remove Fear]] on a scroll or potion for an ally to use on you, take [[Logical Spell]] as a backup, and '
              'lean on focus powers while shaken.')
