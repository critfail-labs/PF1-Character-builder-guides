"""Psychic tome: every psychic discipline (data group psychic-disciplines), its phrenic pool ability, bonus spells and discipline powers.

Each discipline's text was read in full from text/class-options.json. The group also holds a summary record ("Psychic Disciplines"),
which is not a discipline and is not counted. Discipline powers are rated under their own names and link to their discipline (db=...).
Bonus spell lists are quoted from each discipline's text in plain type; spell levels are psychic levels at which the spell is learned."""

# name: (ability, rating, bonus spells, verdict, power rows)
DISC = [
    ('Abomination', 'Cha', 5,
     'ray of enfeeblement (1st), alter self (4th), excruciating deformation (6th), black tentacles (8th), explode head (10th), repulsion (12th), '
     'insanity (14th), orb of the void (16th), telekinetic storm (18th)',
     'Dark half is the best combat power of any discipline: +1 DC on every psychic spell and immunity to fear, the effect that shuts other '
     'psychics down. Strong bonus spells (black tentacles, insanity, telekinetic storm). No way to regain pool points.',
     '''
5 | Dark Half | Swift action: +1 DC on your psychic spells, +2 morale on Will saves, immune to fear, and 1 bleed (2 at 5th, 1d6 at 13th) on one creature your damaging spell hits. 3 + 1/2 level + Cha rounds a day. No Cha-, Dex- or Int-based skills except Acrobatics, Fly, Intimidate and Ride, and returning early needs a concentration check (DC 10 + caster level). | lvl=1; db=Abomination
3 | Morphic Form | 5th: DR 5 while in your dark half, its type rolled each time (bludgeoning, cold iron or magic). | lvl=5; db=Abomination
4 | Psychic Safeguard | 13th: spell resistance 8 + caster level at all times, 16 + caster level in your dark half. | lvl=13; db=Abomination
'''),
    ('Bleaching', 'Wis', 3,
     'decrepit disguise (1st), steal voice (4th), cup of dust (6th), enervation (8th), pessimism (10th), disintegrate (12th), waves of exhaustion '
     '(14th), greater spell immunity (16th), energy drain (18th)',
     'A gnome\'s void of emotion. A melee touch that regains pool points, +4 against charm, emotion and fear at 5th (which protects your '
     'emotion components), and an area negative-level drain at 13th. Disintegrate and energy drain are good extra spells.',
     '''
3 | Draining Touch | Melee touch, Fortitude or 1d2 Cha damage, once per creature a day. You regain 1 pool point each time a creature is drained. Wis modifier uses a day. Touch range on a d6 caster. | lvl=1; db=Bleaching
4 | Emotionally Distant | 5th: +4 on saves against charm, emotion and fear effects. Guards the emotion components of your own spells. | lvl=5; db=Bleaching
3 | Drain Vibrancy | 13th: three times a day, standard action, 30-ft. radius: living creatures that fail a Fortitude save gain 1 temporary negative level (2 from 17th). Hits allies too. | lvl=13; db=Bleaching
'''),
    ('Dream', 'Cha', 3,
     'sleep (1st), oneiric horror (4th), deep slumber (6th), sleepwalk (8th), nightmare (10th), cloak of dreams (12th), ethereal jaunt (14th), '
     'dream voyage (16th), microcosm (18th)',
     'An intrigue discipline built on sleeping targets: plant suggestions in dreams, read a sleeper\'s mind, and at 13th ride a sleeping body '
     'as magic jar. Strong in a social or horror campaign, weak in a dungeon. Sleep and deep slumber feed the powers.',
     '''
2 | Dream Leech | Swift action, adjacent to a sleeping or unconscious creature (Will negates): +4 on your next Bluff, Diplomacy or Intimidate against it and 1 pool point back. Cha modifier uses a day, once an hour. | lvl=1; db=Dream
3 | Oneiromancy | Standard action, adjacent to a sleeper: a Diplomacy or Intimidate check changes its attitude or asks a service, and it wakes unaware. Also works through dream or nightmare. 3 + Cha uses a day. | lvl=1; db=Dream
2 | Mind Heist | 5th: detect thoughts on an adjacent sleeper, or the full 3-round effect on a target of your dream or nightmare (Will negates). Cha modifier uses a day. | lvl=5; db=Dream
4 | Waking Dream | 13th: standard action, take over a sleeping creature within 30 ft. for 1 hour a level, as magic jar with no receptacle; its mind keeps dreaming. Cha bonus uses a day. | lvl=13; db=Dream
'''),
    ('Enlightenment', 'Wis', 3,
     'acute senses (1st), identify (4th), clairaudience/clairvoyance (6th), thoughtsense (8th), atonement (10th), greater arcane sight (12th), '
     'circle of clarity (14th), protection from spells (16th), overwhelming presence (18th)',
     'A sense-and-knowledge discipline with no pool recovery. Empty mind at 13th (1 point, free action: end blinded, confused, dazed, deafened, '
     'staggered or stunned) is a strong defence, but you wait a long time for it.',
     '''
3 | Expanded Awareness | Move action: blindsense 10 ft., darkvision 30 ft., low-light vision or scent for 1 round a level. See in darkness or thoughtsense at 11th, lifesense at 15th. Wis modifier uses a day. | lvl=1; db=Enlightenment
2 | Patient Insight | 1 pool point: roll a Heal, Knowledge, Sense Motive or Survival check twice and take the higher. | lvl=1; db=Enlightenment
2 | Focused Trance | 5th: 1d6 rounds of move actions only, then one Appraise, Knowledge or Spellcraft check at +20. Out of combat only. | lvl=5; db=Enlightenment
4 | Empty Mind | 13th: 1 point, free action on your turn: remove blinded, confused, dazed, deafened, staggered or stunned from yourself. | lvl=13; db=Enlightenment
'''),
    ('Faith', 'Wis', 5,
     'bless (1st), spiritual weapon (4th), magic vestment (6th), guardian of faith (8th), commune (10th), psychic surgery (12th), greater '
     'scrying (14th), greater planar ally (16th), miracle (18th)',
     'The healer\'s discipline: convert one spell per level a day into a cure (or inflict) spell and regain pool points doing it, a resistance '
     'bonus on all saves from 5th (+2 to +5), a prayer aura at 13th, and miracle at 18th. Needs a deity.',
     '''
5 | Divine Energy | Convert one spell of each level a day into a cure or inflict spell (by alignment, as a cleric), regaining 1 pool point each time (up to your Wis modifier a day). The only real healing a psychic gets. | lvl=1; db=Faith
1 | Deity | Choose a deity; stay within one step of its alignment or lose the bonus spells and powers. | lvl=1; db=Faith; ask=DEITY
5 | Resilience of the Faithful | 5th: +2 resistance bonus on all saves, +1 more at 10th, 15th and 20th. Doesn't stack with a cloak of resistance, so you save its cost. | lvl=5; db=Faith
4 | Prayer Aura | 13th: free action, psychic level rounds a day: prayer on allies and foes (–2 to foes of an opposed alignment). | lvl=13; db=Faith
'''),
    ('Ferocity', 'Wis', 4,
     'anticipate peril (1st), bull\'s strength (4th), heroism (6th), freedom of movement (8th), stoneskin (10th), transformation (12th), greater '
     'arcane sight (14th), mind blank (16th), foresight (18th)',
     'A survival discipline: scent, harder to kill, ferocity, and a primal fury that turns you into a fighter for a few rounds. The real draw '
     'is the bonus list: freedom of movement, stoneskin, mind blank and foresight are some of the best defences in the game. No pool recovery.',
     '''
3 | Enhanced Senses | Scent; 1 point and a standard action for blindsense 30 ft. for 1 minute. At 11th the blindsense is constant and 1 point buys blindsight 30 ft. | lvl=1; db=Ferocity
3 | Survival Instinct | Add your Wis bonus (min. 1) to Con for the negative hit points at which you die, and to Con checks to stabilize. | lvl=1; db=Ferocity
3 | Ferocity | 5th: ferocity (act below 0 hp), +4 Str and Dex and +2 Fortitude while at 0 or fewer hit points. At 8th, not staggered and you auto-stabilize. | lvl=5; db=Ferocity
3 | Primal Fury | 13th: free action, transformation for psychic level rounds a day (you can't cast while it lasts, as the spell). Fatigued afterward for twice the rounds. | lvl=13; db=Ferocity
'''),
    ('Hag-Called', 'Cha', 3,
     'ill omen (1st), enthrall (4th), bestow curse (6th), charm monster (8th), threefold aspect (10th), veil (12th), control weather (14th), trap '
     'the soul (16th), dominate monster (18th)',
     'A changeling\'s curse-caster. Mother\'s embrace adds 1d4 to a failed Will save for 2 Wis damage, and cruelty refills the pool. Deceptive '
     'shapes (alter self at will, looks only) is a fine disguise. Veil and dominate monster are good bonus spells.',
     '''
2 | Threefold Casting | +2 insight on ritual magic checks with two secondary casters; aid another gives +1 caster level to a hag, psychic or witch within 30 ft. | lvl=1; db=Hag-Called
3 | Mother's Embrace | When you would fail a Will save, add 1d4 (take 2 Wis damage either way). An act of cruelty regains 1 pool point. Cha modifier uses of each a day. | lvl=1; db=Hag-Called; ask=EVIL
3 | Deceptive Shapes | 5th: change into any Small or Medium humanoid at will as alter self, with no abilities or score changes. Can't copy a specific person. | lvl=5; db=Hag-Called
3 | Curse Mastery | 13th: immune to curses, +1 DC on your curse spells, and overpowering mind and synaptic shock can be linked to curse spells. | lvl=13; db=Hag-Called
'''),
    ('Haunted', 'Cha', 3,
     'detect undead (1st), calm spirit (4th), halt undead (6th), speak with haunt (8th), disrupting weapon (10th), undeath to death (12th), '
     'ethereal jaunt (14th), greater possession (16th), etherealness (18th)',
     'A ghost-hunter. Swift-action mage hand, ghost sound or telekinetic projectile keeps your standard action free, saves against haunts and '
     'possession from 5th, and at 13th your psychic damage spells hurt undead. Rate it 4 in a horror campaign.',
     '''
3 | Lingering Spirits | Swift action: mage hand, ghost sound, grave words or telekinetic projectile as a spell-like ability, 3 + Cha times a day. A free 1d6 force each round next to your main spell. | lvl=1; db=Haunted
2 | Spiritual Bulwark | 5th: Cha modifier on saves against haunts, incorporeal undead and outsiders, and possession. | lvl=5; db=Haunted
3 | Phantasmal Assault | 13th: mind-affecting damage spells (mind thrust, psychic crush, synapse overload) work on haunts and undead, even mindless ones, as positive energy. | lvl=13; db=Haunted
'''),
    ('Lore', 'Wis', 4,
     'comprehend languages (1st), hypercognition (4th), dispel magic (6th), mind probe (8th), retrocognition (10th), legend lore (12th), greater '
     'arcane sight (14th), moment of prescience (16th), divide mind (18th)',
     'The scholar: divinations refill your pool, a perfect memory, commune through automatic writing at 8th, and a library mansion at 13th. '
     'Dispel magic, moment of prescience and divide mind are excellent bonus spells. The investigator\'s choice.',
     '''
3 | Illuminating Answers | Regain 1 pool point when a spell or spell-like ability gives you at least one answer (augury, blood biography, contact other plane), up to your Wis modifier a day. | lvl=1; db=Lore
2 | Mnemonic Cache | Perfect recall of about 10 pages or 30 minutes of speech (more each level), transferable by telepathy, and you can erase written magical traps (as Disable Device). | lvl=1; db=Lore
3 | Superior Automatic Writing | 5th: psychic level + Wis bonus as Linguistics ranks for automatic writing. At 8th, a DC 35 check gives commune-quality answers. | lvl=5; db=Lore
3 | Memory Palace | 13th: a mage's magnificent mansion library once a day, +4 on one Knowledge (more from 14th) inside and +2 outside. A safe rest every night. | lvl=13; db=Lore
'''),
    ('Mindtech', 'Wis', 2,
     'technomancy (1st), protection from technology (4th), irradiate (6th), malfunction (8th), lightning arc (10th), destroy robot (12th), '
     'memory of function (14th), prismatic wall (16th), time stop (18th)',
     'A technology discipline (Occult Realms): pool points from batteries, +1 DC with cybertech implants at 5th, control a construct at 13th. '
     'Good only in a Hidden Star-Metal Land-style campaign with technology; time stop is the one great spell.',
     '''
2 | Synergized Energy | Regain 1 pool point when you recharge technology with a battery, generator or psychic battery, up to your Wis modifier a day. | lvl=1; db=Mindtech; ask=TECH
3 | Attune Implants | 5th: once a day, full-round action, +1 DC on psychic spells for psychic level minutes. Needs one cybertech implant. | lvl=5; db=Mindtech; ask=TECH
2 | Dominate Technology | 13th: once a day, control construct on one construct, with an easier Spellcraft check (15 + HD). | lvl=13; db=Mindtech; ask=TECH
'''),
    ('Pageantry', 'Cha', 4,
     'bless (1st), calm emotions (4th), slow (6th), overwhelming presence (8th, see Ask Your GM), seeming (10th), heroes\' feast (12th), '
     'mage\'s magnificent mansion (14th), divine vessel (16th), heroic invocation (18th)',
     'A ritual caster: 1 point turns a standard-action spell into a full-round one with +2 caster level and +2 DC, aid another refills the pool, '
     'and at 5th you concentrate as a swift action while casting other spells. Slow, heroes\' feast and heroic invocation are strong bonus spells.',
     '''
3 | Ritual Unity | +2 on occult ritual checks. Aid another on a DC 20 check gives +4 and regains 1 pool point. An easy refill out of combat. | lvl=1; db=Pageantry
5 | Power from Pageantry | 1 point: a spell of 1 standard action or less becomes a full-round casting with +2 caster level and +2 DC. Opening control spells and long buffs before the fight. | lvl=1; db=Pageantry
4 | Force of Habit | 5th: 1 point as you cast a concentration spell lets you maintain it as a swift action, and you can cast other psychic spells while concentrating. Telekinesis, id insinuation and hypnotic pattern every round. | lvl=5; db=Pageantry
3 | Unrivaled Focus | 13th: 1 point, treat a concentration check's die as 20. | lvl=13; db=Pageantry
'''),
    ('Pain', 'Cha', 4,
     'persuasive goad (1st), pain strike (4th), vampiric touch (6th), mass pain strike (8th), synapse overload (10th), mass inflict pain (12th), '
     'waves of exhaustion (14th), horrid wilting (16th), mass suffocation (18th)',
     'A blaster that hurts itself to heal: a swift-action 1d6 to 3d6 on a foe you hit with a spell that refills the pool, self-only lay on hands '
     'and mercies from 5th, and frightened or sickened riders on every damage spell at 13th. Synapse overload and horrid wilting are strong.',
     '''
3 | Painful Reminder | Swift action: 1d6 nonlethal (2d6 at 8th, 3d6 at 15th) to an enemy you damaged with a spell since your last turn. 3 + Cha uses a day. | lvl=1; db=Pain
3 | Power from Pain | When painful reminder deals 5 or more damage, regain 1 pool point, up to your Wis modifier a day (Wis, not Cha, as written). | lvl=1; db=Pain
4 | Live On | 5th: lay on hands and mercies as a paladin 3 levels lower, on yourself only. Swift-action healing for a d6 caster. | lvl=5; db=Pain
4 | Agonizing Wound | 13th: a creature your spell damages is frightened or sickened for Cha rounds (Will negates); two uses for dazed, nauseated or panicked for 1 round. 3 + Cha uses a day. | lvl=13; db=Pain
'''),
    ('Psychedelia', 'Wis', 4,
     'polypurpose panacea (1st), mad hallucination (4th), synesthesia (6th), confusion (8th), mirage arcana (10th), joyful rapture (12th), waves '
     'of ecstasy (14th), euphoric tranquility (16th), astral projection (18th)',
     'A cognatogen once a day (+4 Int, +2 natural armor for 1 minute a level) is +2 on every DC in the big fight. Warped brain punishes anyone '
     'who targets your mind, and a 30-ft. confusion aura at 13th. No pool recovery. The drug theme needs table buy-in.',
     '''
1 | Drug Resistance | Half ability damage from drugs and +4 on addiction saves. | lvl=1; db=Psychedelia; ask=DRUGS
5 | Cognatogen | Once a day: +4 alchemical bonus to Int, Wis or Cha and +2 natural armor for 1 minute a level, with –2 to a physical score (Str for Int) and 2 points of that ability damage afterward. +2 DC on every spell for one fight. Discoveries can improve it. | lvl=1; db=Psychedelia
3 | Warped Brain | 5th: any creature that uses a mind-affecting spell or ability on you must make a Will save or be nauseated for 1 round, even if you save. | lvl=5; db=Psychedelia
4 | Hallucinogenic Aura | 13th: creatures within 30 ft. save (Will) or are confused for 1d4 rounds, then immune for 24 hours. Hits allies too unless they drink your antidote (Craft (alchemy) DC 15). | lvl=13; db=Psychedelia
'''),
    ('Rapport', 'Cha', 4,
     'charm person (1st), enthrall (4th), coordinated effort (6th), lesser geas (8th), telepathy (10th), battlemind link (12th), mass hold person '
     '(14th), mass charm monster (16th), overwhelming presence (18th)',
     'The team player: an emotional bond with allies (status from 4th), a Cha bonus on any bonded ally\'s save that refills your pool, share '
     'memory, two bonus teamwork feats and a shared skill. Good support, modest spells.',
     '''
3 | Emotional Bond | 10 minutes: link with Cha-modifier allies until you next regain spells. You sense their emotions and condition; status on them from 4th. | lvl=1; db=Rapport
4 | Emotional Push | Immediate action: you or a bonded ally adds your Cha bonus on a save. 1 + 1 per 4 levels a day. A successful save regains 1 pool point. | lvl=1; db=Rapport
2 | Share Memory | 5th: share memory at will on a willing target. | lvl=5; db=Rapport
3 | Team Player | 5th and 13th: a bonus teamwork feat. Your bonded allies rarely have the same feat. | lvl=5; db=Rapport
2 | Shared Skill | 13th: bonded allies use your bonus in one Int- or Cha-based psychic class skill. | lvl=13; db=Rapport
'''),
    ('Rebirth', 'Cha', 5,
     'burst of insight (1st), false life (4th), contact other plane (6th), ancestral memory (8th), reincarnate (10th), transformation (12th), '
     'ethereal jaunt (14th), bilocation (16th), akashic form (18th)',
     'Mnemonic esoterica adds one spell a day from any other spellcasting class\'s list (1 level below your highest), cast as psychic magic: '
     'a cleric\'s heal, a wizard\'s fireball, a druid\'s spell. Knowledge bonuses, an emergency heal at 5th and polymorph at 13th. The most '
     'flexible discipline. Akashic form is a strong last bonus spell.',
     '''
4 | Past-Life Memories | +1/2 psychic level on all Knowledge checks, and every Knowledge can be used untrained. The party's monster identifier. | lvl=1; db=Rebirth
5 | Mnemonic Esoterica | Once a day when you prepare, add one spell from a chosen spellcasting class's list to your spells known and list for 24 hours (1 level below your highest), cast as psychic magic. Change the class each level. | lvl=1; db=Rebirth
4 | Resurgence | 5th: 2 points, immediate action when an attack drops you to 0 or fewer: heal 1d8 + level (3d8 + level at 10th), auto-stabilize, and a 30-ft. heal for allies if it can't save you. | lvl=5; db=Rebirth
3 | Physical Regression | 13th: 2 points, once a day: polymorph on yourself for 10 minutes a caster level. | lvl=13; db=Rebirth
'''),
    ('Hidden Name 90', 'Cha', 3,
     'heightened awareness (1st), bear\'s endurance (4th), aura sight (6th), persistent vigor (8th), true seeing (10th), thought shield V (12th), '
     'mind blank (14th), iron body (16th), akashic form (18th)',
     'A dwarven spirit-caller. A +1 to +5 enhancement bonus to a physical score from a 24-hour metamorphosis, +1 pool point when not '
     'metamorphosed, and a shaman spirit ability at 5th (greater at 13th). True seeing and mind blank are good bonus spells.',
     '''
2 | Agitating Cognizance | +1 maximum pool point while you are not keeping an altered form from metamorphosis. | lvl=1; db=Hidden Name 90
3 | Metamorphosis | 1 hour to start a 24-hour change of appearance: +1 enhancement to Str, Dex or Con (+1 per 5 levels). 1 point for a size change or an alter self ability instead, lasting 1 hour a level. | lvl=1; db=Hidden Name 90
4 | Spirit Channeling | 5th: host a wandering spirit as a shaman while metamorphosed: its 1st-level spirit ability (the shaman spirit rules are in the shaman tome). | lvl=5; db=Hidden Name 90
3 | Greater Spirit Channeling | 13th: also that spirit's greater spirit ability. | lvl=13; db=Hidden Name 90
'''),
    ('Self-Perfection', 'Wis', 4,
     'expeditious retreat (1st), bear\'s endurance (4th), haste (6th), freedom of movement (8th), echolocation (10th), transformation (12th), '
     'ethereal jaunt (14th), iron body (16th), akashic form (18th)',
     'The monk-psychic: Wis to AC and CMD unarmored (also against touch and when flat-footed), a bonus on physical checks that refills the '
     'pool, a self-healing dice pool from 5th, and immunity to poison and disease at 13th. Haste and freedom of movement come free.',
     '''
5 | AC Bonus | Unarmored and unencumbered: your Wis bonus to AC and CMD, even against touch and when flat-footed. +3 to +6 AC for a d6 caster. Lost in armor or with a shield. | lvl=1; db=Self-Perfection
3 | Physical Push | Add your Wis bonus to a Str-, Dex- or Con-based ability or skill check, Wis modifier times a day. Success regains 1 pool point: Acrobatics, Climb, Escape Artist. | lvl=1; db=Self-Perfection
4 | Bodily Purge | 5th: a pool of 3d8 (+1d8 per 2 levels) to heal yourself as a standard action. 2 dice for lesser restoration, 3 for neutralize poison, remove disease or restoration (7th), all on yourself. | lvl=5; db=Self-Perfection
3 | Pure Body | 13th: immune to diseases and poisons. | lvl=13; db=Self-Perfection
'''),
    ('Shadow', 'Wis', 3,
     'blurred movement (1st), fear the sun (4th), deeper darkness (6th), shadow step (8th), shadow evocation (10th), shadow walk (12th), lunar '
     'veil (14th), umbral strike (16th), polar midnight (18th)',
     'Convert one spell a level a day into a Darkness domain spell (and regain a point), +2 or +4 deflection AC while you have concealment, and '
     'hide in plain sight near shadows at 13th. Pairs with blur and displacement.',
     '''
3 | Twilight Influence | Convert one spell of each level a day into a Darkness domain spell (as a cleric's cure conversion), regaining 1 pool point each time, up to your Wis modifier a day. | lvl=1; db=Shadow
3 | Dark Defense | 5th: +2 deflection AC against an attack while you have concealment from it, +4 with total concealment. With blur or displacement up, all fight long. | lvl=5; db=Shadow
2 | Adumbration | 13th: +1/2 level on Stealth, and Stealth while observed within 10 ft. of a shadow (not in bright light). | lvl=13; db=Shadow
'''),
    ('Sorrow', 'Cha', 4,
     'sanctuary (1st), silence (4th), nondetection (6th), crushing despair (8th), mind fog (10th), eyebite (12th), sequester (14th), maze '
     '(16th), imprisonment (18th)',
     'Despair is an immediate-action –1 to –4 on a foe\'s attack, save against fear or skill check that refills your pool when it fails: a '
     'reliable refill in every fight. Cha on saves against mind-affecting effects, an area penalty at 5th and a private demiplane at 13th. '
     'Mind fog, maze and imprisonment are strong spells.',
     '''
3 | Numb to the Pain | Morale bonus equal to your Cha bonus (max psychic level) on saves against mind-affecting effects. | lvl=1; db=Sorrow
5 | Despair | Immediate action before a roll: a creature within 30 ft. takes –1 (–2 at 7th, –3 at 13th, –4 at 19th) on an attack, a save against fear or a skill check. A failed roll regains 1 pool point. 3 + Cha uses a day. Mind-affecting emotion. | lvl=1; db=Sorrow
3 | Wave of Gloom | 5th: spend a despair use, standard action: creatures within 30 ft. save (Will) or take the despair penalty on attacks, fear saves and skills for 1d4 minutes. | lvl=5; db=Sorrow
3 | Fortress of Sorrow | 13th: a permanent lesser create demiplane on the Astral Plane, enter and leave once a day each (as plane shift). You alone. | lvl=13; db=Sorrow
'''),
    ('Superiority', 'Cha', 4,
     'moment of greatness (1st), deflect blame (4th), unflappable mien (6th), majestic image (8th), mage\'s private sanctum (10th), '
     'transformation (12th), project image (14th), clone (self only, 16th), overwhelming presence (18th)',
     'Self-assurance is an immediate +1/2 level morale bonus on one attack, save, ability or skill check that refills your pool when it works. '
     'Reach Spell free at 5th, with range bought by pool points instead of slot levels. Clone (self only) at 16th is a lifeline.',
     '''
5 | Self-Assurance | Immediate action before a roll: +1/2 psychic level (min. 1) morale bonus on one ability check, attack roll, save or skill check. Success regains 1 pool point. Cha modifier uses a day. A +5 save at 10th. | lvl=1; db=Superiority
4 | At Arm's Length | 5th: Reach Spell as a bonus feat, and 1 pool point per range step instead of a higher slot. Synapse overload or touch spells from close or medium range. | lvl=5; db=Superiority
3 | Magical Hoarder | 13th: 1 point, immediate action: add yourself as a target of a beneficial spell cast within 30 ft. (more points out of range or for personal spells). | lvl=13; db=Superiority
'''),
    ('Symbiosis', 'Cha', 3,
     'hide from animals (1st), hold animal (4th), dominate animal (6th), command plants (8th), awaken (10th), liveoak (12th), greater scrying '
     '(14th), control plants (16th), dominate monster (18th)',
     'A nature psychic: ride an animal\'s senses (and control it from 7th), detect animals or plants at will, scry through plants from 5th, '
     'and animate trees at 13th. A scout in a wilderness campaign.',
     '''
3 | Animal Mastery | Standard action: share the senses of an animal you see (HD up to your level, Will negates) for 1 hour a level, up to 1 mile a level; control it as dominate animal from 7th. Your body is helpless. 3 + Cha uses a day. | lvl=1; db=Symbiosis
2 | One with Nature | Detect animals or plants at will, +2 Knowledge (nature) (+4 to identify), and speak with any animal you identify from 7th. | lvl=1; db=Symbiosis
3 | Bionetwork | 5th: once a day (more from 9th), 10 minutes: clairaudience/clairvoyance or scrying through plants within 250 ft. a level. Not in deserts, cities or bare caves. | lvl=5; db=Symbiosis
3 | Animate Trees | 13th: standard action, animate a tree within 180 ft. as a treant, 3 + Cha a day, controlling one (more from 15th). | lvl=13; db=Symbiosis
'''),
    ('Tranquility', 'Wis', 4,
     'telempathic projection (1st), silence (4th), mantle of calm (6th), mass daze (8th), serenity (10th), psychic surgery (12th), mind blank '
     '(14th), euphoric tranquility (16th), time stop (18th)',
     'The answer to the psychic\'s weakness: +2 or +4 on a Will save as an immediate action (allies get +1 or +2) that refills your pool, calm '
     'emotions at 5th, and immunity to fear and confusion at 13th. Mind blank and time stop come free.',
     '''
4 | Mental Placidity | Immediate action: +2 on a Will save (+4 against enchantment), and allies saving against the same effect get +1 (+2). A success regains 1 pool point. Wis modifier uses a day. | lvl=1; db=Tranquility
3 | Calming Presence | 5th: calm emotions as a spell-like ability, Wis modifier times a day. Ends rage and fear on allies too. | lvl=5; db=Tranquility
5 | Purge Disquiet | 13th: immune to fear and confusion. Standard action: suppress fear, confused, cowering, frightened, panicked or shaken on a willing creature within 30 ft. or in telepathic contact for 1 round a level. | lvl=13; db=Tranquility
'''),
    ('Warp', 'Cha', 4,
     'entropic shield (1st), apport object (4th), displacement (6th), dimension door (8th), dismissal (10th), ethereal jaunt (12th), greater '
     'teleport (14th), dimensional lock (16th), interplanetary teleport (18th)',
     'A ratfolk teleporter. Rift reach lets you cast touch spells from 10 ft. away (20 ft. at 11th, 30 ft. at 15th), Deflect Arrows and a '
     'pool-point deflection bonus at 5th, and short teleports as a move action at 13th. Displacement and dimension door come early.',
     '''
2 | Planar Scent | Constant detect magic for calling, summoning, teleportation and shadow effects, +2 to identify them. | lvl=1; db=Warp; ask=RACES
4 | Rift Reach | Move action: a rift lets your arm act up to 10 ft. away (20 ft. at 11th, 30 ft. at 15th) for 1 round a level: deliver touch spells, manipulate objects. 3 + Cha uses a day. Synapse overload from safety. | lvl=1; db=Warp
3 | Turn Aside | 5th: Deflect Arrows as a bonus feat, and 1 point as an immediate action for +4 deflection against one ranged attack. | lvl=5; db=Warp
4 | Sidestep | 13th: teleport 10 ft. a psychic level a day as a move action, in 5-ft. steps, without provoking. Bring willing creatures at the same cost each. | lvl=13; db=Warp
'''),
]


def disciplines(g, ref, ask):
    recs = [r for r in ref.options('psychic-disciplines') if r['n'] != 'Psychic Disciplines']
    n = len(recs)
    assert n == len(DISC), (n, len(DISC))
    c = g.chapter('Psychic Disciplines', f'All {n} disciplines, rated, with every discipline power and bonus spell list', key='disciplines')
    c.bottom('Pick a discipline for its powers first and its bonus spells second. The strongest are [[Abomination]] (+1 DC on every spell and '
             'immunity to fear), [[Faith]] (healing, +2 to +5 on all saves, miracle), [[Rebirth]] (a spell from any class list every day), '
             'and for support or defence [[Tranquility]], [[Sorrow]], [[Superiority]] and [[Pageantry]]. A discipline that refills your '
             'phrenic pool in every fight (Sorrow, Superiority, Tranquility, Pain) lets you amplify more spells.')
    c.table(['Rule', 'What it means at the table'], [
        ['Pool ability', 'Wisdom or Charisma, named by the discipline. It sets the phrenic pool (1/2 level + modifier) and the daily uses of most '
                         'powers. Discipline power DCs are 10 + 1/2 psychic level + Int modifier unless the power names another ability.'],
        ['Bonus spells', 'Nine extra spells known: at 1st, then 4th, 6th, 8th and every 2 levels to 18th, each of the highest level you can cast '
                         'at that point. They can\'t be swapped later. A bonus spell already on your list frees a pick; one from another list '
                         '(miracle, bless) joins your list.'],
        ['Powers', 'At 1st (some disciplines give two or three), 5th and 13th. Most are supernatural; a few are spell-like.'],
        ['Pool refills', 'Fourteen disciplines have a power that regains pool points in play (Bleaching, Dream, Faith, Hag-Called, Lore, Mindtech, Pageantry, '
                         'Pain, Rapport, Self-Perfection, Shadow, Sorrow, Superiority, Tranquility). The rest live on the morning pool alone.'],
    ], [0.16, 0.84], small=False)
    rows = []
    for name, abil, rating, _spells, verdict, _p in DISC:
        rows.append(f'{rating} | {name} | {verdict} | ability={abil}')
    c.rated('discipline', '\n'.join(rows), title='Disciplines, best first', extra='ability', sort=True)
    c.h('Discipline by discipline')
    c.p('Each discipline\'s powers, rated, with its bonus spells (the psychic level at which each is learned). Read the discipline row above '
        'for the verdict.', 'small')
    subs = {'DEITY': str(ask['deity']), 'EVIL': str(ask['evil']), 'TECH': str(ask['tech']), 'DRUGS': str(ask['drugs']), 'RACES': str(ask['races'])}
    for name, abil, rating, spells, verdict, powers in DISC:
        p = powers
        for k, v in subs.items():
            p = p.replace('ask=' + k, 'ask=' + v)
        c.rated('dpower', p, title=f'{name} ({abil})')
        note = f'**Bonus spells:** {spells}.'
        if name == 'Pageantry':
            note += f' Ask Your GM #{ask["pageantry"]} for the 8th-level pick.'
        c.p(note, 'small')
