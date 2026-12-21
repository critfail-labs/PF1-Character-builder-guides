"""Psychic tome: playing the class. Action economy, a level-by-level guide, the phrenic pool in a fight, and tactics by foe.

Action types are from the spell, amplification and discipline texts in builder-ref; class numbers (spell levels, amplification
picks) are from the class table and text. Advice is the tome's own."""


def playing(g, ask):
    c = g.chapter('Playing a Psychic', 'Action economy, a level-by-level guide, spending the pool and tactics by foe', key='play')
    c.bottom('Open every fight with the spell that removes the most enemy actions, amplified. Keep your swift and immediate actions busy: '
             'dark half, despair, self-assurance, mental placidity, emotional push, mental barrier and thought shield are the psychic\'s '
             'hidden action economy. Stay out of reach, keep [[Remove Fear]] handy, and switch to force or plain damage against undead and '
             'constructs.')

    c.h('Actions: what you do with each one')
    c.table(['Action', 'Psychic options', 'Use it for'], [
        ['Free', 'Prayer aura (Faith), primal fury (Ferocity), empty mind (Enlightenment, 1 point), returning from dark half (a check)',
         'Turning on an aura or clearing a condition without losing your turn.'],
        ['Immediate', 'Mental barrier, thought shield, intellect fortress, tower of iron will, burst of insight, feather fall; despair (Sorrow), '
                      'self-assurance (Superiority), mental placidity (Tranquility), emotional push (Rapport), resurgence (Rebirth), turn '
                      'aside (Warp)', 'Saving yourself off-turn. Uses next round\'s swift action.'],
        ['Swift', 'Dark half (Abomination), painful reminder (Pain), lingering spirits (Haunted), dream leech (Dream), quickened spells, force '
                  'field (psi-tech), physical mutation (Mutation Mind)', 'A second effect every round.'],
        ['Move', 'Centering yourself before a thought-component spell (normal concentration DCs), rift reach (Warp), expanded awareness '
                 '(Enlightenment), sidestep (Warp, 13th)', 'Casting safely in melee, and reaching with touch spells.'],
        ['Standard', 'Almost every spell; draining touch, oneiromancy, calming presence, animal mastery, bodily purge', 'Your main action.'],
        ['Full-round', 'Spells with metamagic (spontaneous casting), power from pageantry casts, rend body', 'Big openers before foes close.'],
    ], [0.12, 0.56, 0.32], small=True)
    c.callout('tip', 'The move action that saves your spell',
              'A thought component adds 10 to every concentration check for that spell: casting defensively next to a foe becomes DC 25 + twice '
              'the spell level. Take a move action first to center yourself and the DC drops back to normal. In melee, center, then cast '
              'defensively, or 5-foot step away. [[Intense Focus]] and [[Combat Casting]] help a psychic who can\'t spare the move action.')

    c.h('Level by level')
    c.p('What a single-classed psychic gets at each step (class table and text) and what most builds do with it. See [[ch:build-paths]] for '
        'complete plans.', 'small')
    c.table(['Lvl', 'You gain', 'What to do with it'], [
        ['1', 'Discipline (spell and power), 2 spells of 1st level, 4 knacks, phrenic pool, 1 amplification',
         '[[Color Spray]] or [[Sleep]] and [[Shield]] or [[Mage Armor]]. Overpowering mind for an enchanter, defensive prognostication for a '
         'mind thrust blaster.'],
        ['2', 'Detect thoughts', 'A free interrogation tool: spend a spare slot after the fight.'],
        ['3', 'Amplification', 'Relentless casting, or a second control or defence amplification.'],
        ['4', '2nd-level spells, discipline spell', '[[Hold Person]], [[Mirror Image]], [[Id Insinuation I|id insinuation]].'],
        ['5', 'Discipline power', 'Many disciplines turn on here (bodily purge, resurgence, resilience of the faithful, live on).'],
        ['6', '3rd-level spells, discipline spell', '[[Haste]], [[Slow]], [[Synaptic Pulse]], [[Dispel Magic]], [[Fly]].'],
        ['7', 'Amplification', 'Will of the dead, or a second overpowering mind step (4 points for +2 from 8th).'],
        ['8', '4th-level spells, discipline spell', '[[Black Tentacles]], [[Dimension Door]], [[Confusion]], [[Invisibility, Greater|greater invisibility]].'],
        ['9', 'Telepathic bond', 'The party talks silently all day; any 4th-level slot recasts it.'],
        ['10', '5th-level spells, discipline spell', '[[Teleport]], [[Wall of Force]], [[Hold Monster]], [[Feeblemind]]. Quicken a 1st-level spell.'],
        ['11', 'Amplification or major amplification', 'Mimic metamagic, synaptic shock or dual amplification.'],
        ['12', '6th-level spells', '[[Disintegrate]], [[Dispel Magic, Greater|greater dispel magic]], [[Getaway]], [[Contingency]].'],
        ['13', 'Discipline power', 'The capstone power of your discipline (purge disquiet, waking dream, empty mind, prayer aura).'],
        ['14', '7th-level spells', '[[Mind Blank]], [[Forcecage]], [[Insanity]], [[Teleport, Greater|greater teleport]].'],
        ['15', 'Amplification or major', 'A second major amplification.'],
        ['16', '8th-level spells', '[[Moment of Prescience]], [[Maze]], [[Power Word Stun]].'],
        ['17', 'Telepathy', 'Talk to any creature with a language within 100 ft.'],
        ['18', '9th-level spells, last discipline spell', '[[Time Stop]], [[Dominate Monster]], [[Foresight]], [[Wish]].'],
        ['19', 'Amplification or major', 'Fill the gaps.'],
        ['20', 'Remade self', 'Constant haste and a free 1-point amplification on every spell, or a Chronicle of Legends capstone.'],
    ], [0.06, 0.32, 0.62], small=True)

    c.h('Tactics by foe')
    c.table(['Foe', 'What works', 'What fails'], [
        ['Big brute', '[[Hold Monster]], [[Black Tentacles]], [[Slow]], [[Mind Fog]] then an enchantment; mirror image and displacement on '
                      'yourself.', 'Standing within reach of a d6.'],
        ['Caster', '[[Feeblemind]] (casters save at –4), [[Emotive Block]] then a fear spell, [[Dispel Magic]], dispelling pulse.',
         'Mind thrust against high Will.'],
        ['Undead', 'Will of the dead on your enchantments, [[Black Tentacles]], [[Disintegrate]], force spells; Haunted psychics damage them '
                   'with mind spells at 13th.', 'Plain mind-affecting spells.'],
        ['Constructs', '[[Disintegrate]], [[Wall of Force]], [[Forcecage]], [[Telekinesis]] and force damage.', 'Every mind-affecting spell.'],
        ['Swarm or mob', '[[Synaptic Pulse]], [[Burst of Force]], [[Telekinetic Storm]], [[Confusion]].', 'Single-target spells.'],
        ['Outsiders', 'Relentless casting against spell resistance, [[Dismissal]], [[Banishment]], [[Dimensional Anchor]].', 'Spells that '
                      'allow SR without a way past it.'],
        ['Invisible foe', '[[See Invisibility]], thoughtsense, expanded awareness, detect thoughts to count minds.', 'Area spells you can\'t aim.'],
        ['Fear users', '[[Remove Fear]], intellect fortress, [[Heroism, Greater|greater heroism]], Abomination\'s dark half, Tranquility\'s '
                       'purge disquiet, [[Logical Spell]].', 'Waiting it out: shaken alone stops your emotion components.'],
    ], [0.15, 0.55, 0.3], small=True)
    c.callout('note', 'Fear is your off switch',
              'Most psychic spells have emotion components, so any non-harmless fear or emotion effect stops them, and an official FAQ counts plain '
              'shaken from Intimidate. A shaken psychic can still cast spells with only thought components, use spell-like abilities (detect '
              'thoughts, telepathic bond) and supernatural discipline powers. Carry [[Remove Fear]], take [[Logical Spell]] or a rod of it, or '
              'pick a discipline that guards you (Abomination, Tranquility, Bleaching, Sorrow).')
