"""Psychic tome: the phrenic pool, every phrenic and major amplification (psychic-phrenic-amplifications) and the psi-tech
discoveries (psychic-psi-tech).

Texts are from text/class-options.json. An amplification is major when its text says "This is a major amplification". Two data
records carry min=8 (Conjured Armor, Overpowering Mind); that number comes from a scaling step in the text, not a prerequisite, so
both are rated at 1st. The rule saying how a psychic gains psi-tech discoveries is not in the reference files (Ask Your GM)."""


def amplifications(g, ref, ask):
    n = len(ref.options('psychic-phrenic-amplifications'))
    n_tech = len(ref.options('psychic-psi-tech'))
    c = g.chapter('Phrenic Pool and Amplifications', f'Spending the pool, all {n} phrenic and major amplifications, and the {n_tech} psi-tech '
                  'discoveries', key='amplifications')
    c.bottom('Take [[Overpowering Mind]] first if you cast enchantments (+1 to +3 Will DC), [[Relentless Casting]] for spell resistance, '
             '[[Defensive Prognostication]] (mind thrust is a divination, so every thrust buys +2 or +4 AC) and [[Will of the Dead]] to charm '
             'undead. From 11th, [[Mimic Metamagic]] (quicken without a bigger slot), [[Synaptic Shock]] and [[Dual Amplification]] are the best '
             'majors. Spend the pool every fight: it comes back each morning.')
    c.table(['Rule', 'What it means at the table'], [
        ['Pool size', '1/2 psychic level + your discipline\'s ability modifier, refilled after 8 hours of rest or meditation. Points over the '
                      'maximum are lost. [[Expanded Phrenic Pool]] adds 2; elf and gnome favored class bonuses add 1/3 a level.'],
        ['Using one', 'Only while casting a psychic spell, as part of its casting action. One amplification per spell (remade self and dual '
                      'amplification add a second). Spell-like abilities can\'t be amplified.'],
        ['Picks', 'One at 1st, 3rd, 7th, 11th, 15th and 19th. From 11th any pick may be a major amplification. [[Extra Amplification]] adds a '
                  'normal one; half-elf, ratfolk, drow and wyrwood favored class bonuses add 1/6 a level. Picks are permanent.'],
        ['Refills', 'Most disciplines regain points when a power succeeds (see [[ch:disciplines]]). Without one, ration points for the fights '
                    'that matter.'],
    ], [0.14, 0.86], small=False)
    c.table(['Psychic level', '1', '5', '10', '15', '20'], [
        ['Pool, ability +2', '2', '4', '7', '9', '12'],
        ['Pool, ability +4', '4', '6', '9', '11', '14'],
    ], [0.3, 0.14, 0.14, 0.14, 0.14, 0.14], title='Phrenic pool by level (before feats and favored class bonuses)')

    c.h('Phrenic amplifications')
    c.p('Lvl is 1 for all of them: no amplification has a level prerequisite. Costs are in pool points.', 'small')
    c.rated('amp', '''
5 | Overpowering Mind | 2 points: +1 Will DC on a mind-affecting spell; 4 points for +2 from 8th, 6 points for +3 from 15th. The enchanter's first pick: every hold, confusion and dominate sticks more often. | lvl=1
4 | Relentless Casting | 1 point: roll caster level checks against spell resistance twice and take the better. Nearly every psychic spell allows SR, and outsiders and dragons have plenty. | lvl=1
4 | Defensive Prognostication | 1 point with a divination spell: +2 insight AC for rounds equal to the spell's level (2 points for +4). Mind thrust I to VI, synapse overload and anticipate thoughts are divinations, so a blaster gets AC for free. | lvl=1
4 | Will of the Dead | 2 points: a mind-affecting spell ignores undead immunity, even on mindless undead. Opens a whole creature type to your best spells. | lvl=1
3 | Focused Force | 1 point: force damage dice one step larger (d4 to d6, d6 to d8). Magic missile, force punch, burst of force and telekinetic storm. The telekinetic's pick. | lvl=1
3 | Undercast Surge | 2 points per level: cast an undercast spell from a lower slot as a higher version you know (mind thrust III from a 2nd-level slot). Stretches slots for a blaster. | lvl=1
3 | Mindshield | 1 point: one target of the linked spell gets +2 morale on Will saves for 1 round a level (max 10); 2 points for +4. Pay per target on a multi-target buff. | lvl=1
3 | Psychofeedback | 2 points and a 2nd-level or higher spell sacrificed: +1 enhancement to Str, Dex or Con per spell level for 1 minute a level. A melee psychic's buff, or +Con for hit points. | lvl=1
2 | Mindtouch | 1 point per target: read the surface thoughts of a creature your spell hits or that fails its save. Interrogation in combat. | lvl=1
2 | Complex Countermeasures | 1 point: +2 on the DCs of concentration and caster level checks your spell forces, and to dispel or identify it (2 points for +4). Protects long buffs and nondetection. | lvl=1
2 | Intense Focus | 1 point: +2 on a concentration check for the spell (2 points for +4). Thought components add 10 to concentration DCs, so this matters in melee. | lvl=1
2 | Mind's Eye | 2 points: +4 insight on a spell's ranged attack roll, 1 more to ignore cover. Few psychic spells are rays. | lvl=1
2 | Biokinetic Healing | 1 point with a transmutation spell: heal 2 hp per spell level. A trickle of healing on haste or fly. | lvl=1
2 | Dragon's Breath | 2 points: a line or burst spell becomes a 30-ft. cone from your mouth. Reshapes burst of force or a burst you couldn't place safely. | lvl=1
2 | Conjured Armor | 1 point: creatures you summon or call with the linked spell get +2 deflection AC (+3 at 8th, +4 at 15th). Few summons on the psychic list. | lvl=1
2 | Phrenic Strike | With at least 1 point in the pool, use an unarmed strike in place of a touch attack for a touch spell (it still provokes). For a monk-psychic. | lvl=1
2 | Psychic Defense | 1 point: +4 on your next Bluff, Diplomacy, Intimidate or Sense Motive check after casting in a social scene. | lvl=1
1 | Perfect Body | 1 point with a transmutation spell: +2 on your next Reflex or Fortitude save. | lvl=1
1 | Whisper of Ancients | 1 or 2 points: +2 or +4 on a skill check tied to a divination spell. | lvl=1
1 | Ongoing Defense | 1 point: thought shield, mental barrier, intellect fortress or tower of iron will lasts 1 more round. | lvl=1
1 | Telempathic Restoration | 1 point with telepathic bond: move dazed, frightened, panicked, shaken or stunned from an ally to yourself. | lvl=1
1 | Transfer Fear | 1 point when your fear effect lands: end a fear effect on yourself or an ally in telepathic contact. | lvl=1
''', sort=True)

    c.h('Major amplifications (11th level)')
    c.rated('amp', '''
5 | Mimic Metamagic | Pick two metamagic feats (you need not have them; take this again for two more). Spend 2 points per level the feat would add (minimum 2) to apply it with no higher slot and no longer casting time. Quicken a 1st-level spell for 8 points at 11th, or persist hold person for 4. | lvl=11
4 | Synaptic Shock | 1 point per target: targets of an area or multi-target mind-affecting spell are confused for 1 round after it ends, or at once if they save. Turns a failed synaptic pulse into a win. | lvl=11
4 | Dual Amplification | 1 point plus both costs: two amplifications on one spell. Overpowering mind with relentless casting, or will of the dead with synaptic shock. | lvl=11
4 | Dispelling Pulse | 3 points: a single-target spell that hits or is failed also dispels (as targeted dispel magic) spells of its level or lower. Mind thrust strips a caster's buffs. | lvl=11
3 | Space-rending Spell | 10 ft. of dimension door per point, up to the spell's level in points, as you cast. Escape melee and cast in the same action. | lvl=11
3 | Subordinate Spell | Cast a 5th-level or higher spell and, alongside it, a self-only spell at least 5 levels lower (3 + twice its level in points, using its slot). Two spells a round late in the game. | lvl=11
3 | Telepathic Targeting | 2 points: a mind-affecting spell can target any creature in telepathic contact with you, out of range. With telepathic bond, a buff or fix at any distance. | lvl=11
3 | Turning Shield | Points equal to the spell's level: spell turning for that many spell levels for 1 round a level. | lvl=11
1 | Deflection Field | 2 points with a spell that gives you a deflection bonus: reflect the first ranged attack that misses you. Few psychic spells give deflection. | lvl=11
''', sort=True)

    c.h('Psi-tech discoveries')
    c.p(f'Nine technology-flavored powers from Occult Realms, for a psychic in a campaign with Technology Guide items. The rule that grants them '
        f'is not in the reference files; they are usually taken in place of a phrenic amplification (Ask Your GM #{ask["psitech"]}). The '
        f'Mindtech discipline ties into psychic battery. Lvl is the minimum level each text names.', 'small')
    c.rated('psitech', f'''
3 | Force Field | Swift action, 1 point: temporary hit points 5 + level (max 10) for level minutes; 2 points for 10 + level (max 20); 3 points for twice the duration and fast healing 2. Once spent, not again for 24 hours. A d6 caster's emergency shield. | lvl=3; ask={ask["psitech"]}
3 | Laser Blast | Standard action: sacrifice a 1st-level or higher slot for a 30-ft. ranged touch ray of 2d6 fire + 1d6 per slot level. Turns leftover slots into damage. | lvl=11; ask={ask["psitech"]}
2 | Kinetic Enhancement | Int modifier on combat maneuver checks, CMD and Str checks to break or lift. A big CMD for a caster. | lvl=1; ask={ask["psitech"]}
2 | Disease Transference | Diagnose disease at will, and a caster level check (10 + disease DC) moves a disease out of a creature, 3 + Int times a day. | lvl=7; ask={ask["psitech"]}
2 | Mind Over Augmentation | Your cybertech limit is Int + 4 instead of Con. | lvl=1; ask={ask["psitech"]}
2 | Artificial Ascension | 20th: upload your mind into a 10-HD robot and become an artificial intelligence. Your body dies for good. | lvl=20; ask={ask["psitech"]}
1 | Psychic Battery | Swift action: spend a slot (1 charge per spell level) or pool points (2 per charge) to power a touched device for the round. | lvl=7; ask={ask["psitech"]}
1 | Radiation Resistance | Int modifier on Fortitude saves against radiation. | lvl=1; ask={ask["psitech"]}
1 | Techsmith | Craft one type of technological item 25% faster with +4 on the check. | lvl=1; ask={ask["psitech"]}
''', sort=True)
    c.callout('tip', 'How to spend the pool',
              'Plan for two or three amplified spells a fight. Put points into the spell that decides the fight (overpowering mind on the opening '
              'hold or confusion, relentless casting on a dominate against an outsider), not into every cast. Keep 2 points for an emergency '
              '(resurgence for Rebirth, a force field, space-rending spell). A discipline that refills the pool in play changes this: a Sorrow, '
              'Superiority or Tranquility psychic can amplify most casts.')
