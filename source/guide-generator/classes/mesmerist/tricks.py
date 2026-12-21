"""Mesmerist tome: every mesmerist trick and masterful trick (data group mesmerist-tricks), the trick feats, and the archetype-only tricks.

Trick texts are from text/class-options.json; a trick is masterful when its text says "This is a masterful trick". Counts are
printed from the data. Trick feat texts are from text/feats.json."""


def _count(ref):
    rows = ref.options('mesmerist-tricks')
    master = 0
    for r in rows:
        t = ref.text('class-options', r['_i'])
        t = t.get('t', '') if isinstance(t, dict) else str(t)
        if 'This is a masterful trick' in t:
            master += 1
    return len(rows), master


def tricks(g, ref, ask):
    n, m = _count(ref)
    c = g.chapter('Mesmerist Tricks', f'All {n} tricks rated: {n - m} tricks and {m} masterful tricks, plus the trick feats', key='tricks')
    c.bottom('Take [[Psychosomatic Surge]] or [[Mesmeric Mirror]] at 1st: both fire when an ally is hurt or attacked and work at every level. '
             'Add [[Gift of Will]] (an ally uses your huge Will save) and [[Astounding Avoidance]] (evasion for anyone), then [[Spectral Smoke]], '
             '[[Compel Alacrity]] and [[Misdirection]] for the fighters. At 12th, [[Spatial Switch]], [[Mental Fallback]] and [[Vision of Blood]] '
             'are the masterful tricks to take.')
    c.table(['Rule', 'What it means at the table'], [
        ['Uses a day', '1/2 mesmerist level (minimum 1) + Charisma bonus. [[Extra Mesmerist Tricks]] adds two. Gnomes, halflings, kitsune and gathlains add 1/3 a level.'],
        ['Implant', 'A standard action: touch a willing creature, or implant it in yourself. It lasts until you next regain spells. Some tricks can\'t go in yourself.'],
        ['How many at once', 'One until 5th; then two, three at 9th, four at 13th and five at 17th (manifold tricks). Each creature carries only one of your tricks.'],
        ['Trigger', 'A free action when the trigger happens, even on another creature\'s turn, while the subject is within medium range (100 ft. + 10 ft. a level). No line of sight needed; anything that blocks telepathy blocks it.'],
        ['DC', '10 + 1/2 mesmerist level + Charisma modifier for any save or skill check a trick calls for.'],
        ['Known', 'One at 1st, then one at 2nd and every 2 levels (11 at 20th). From 12th, any of them can be a masterful trick, which costs two uses.'],
    ], [0.18, 0.82], small=False)
    c.p(f'The best tricks protect an ally the moment something bad happens, so the trick earns its use whether or not you act that round. Plan to '
        f'implant your best defensive trick in the front-liner each morning and to keep a use or two for after the first fight. Lvl 12 marks the '
        f'masterful tricks. Trick timing at the table: Ask Your GM #{ask["tricks"]}.', 'small')
    c.rated('trick', '''
5 | Psychosomatic Surge | When the subject takes damage: temporary hit points equal to 1d8 + 1/2 your level, and 1d8 more if the hit would have dropped her. Lasts an hour. The reliable healing trick. |
5 | Mesmeric Mirror | When the subject is attacked: one mirror image, plus one per 5 levels (up to five), lasting minutes. Put it in the front-liner; it often eats several attacks. |
5 | Gift of Will | When the subject makes a Will save: she uses your Will save bonus (good save, towering ego) instead of hers. Stops the fighter from being dominated. Can\'t go in yourself. |
4 | Astounding Avoidance | Before a save for half damage: no damage on a success, half on a failure from 12th. Evasion for the cleric or fighter. Doesn\'t stack with evasion. |
4 | Spectral Smoke | When the subject is targeted by an attack: a fog cloud figment around her (10 ft., growing to 30 ft.), concealment against every attack. Can\'t be blown away. Blocks your own allies\' sight too. |
4 | Compel Alacrity | When the subject starts her turn in an enemy\'s reach: a free 10-ft. move (up to 30 ft. at 20th) that provokes nothing and doesn\'t use her speed. Lets a caster escape or a fighter reach a full attack. |
4 | Misdirection | When the subject attacks: you feint with Bluff (huge, thanks to consummate liar) and the target loses its Dex bonus. Turns on sneak attack for a rogue, even at range. |
4 | Shadow Splinter | When the subject takes damage from an attack: reduce it by 3 + Cha and hit another creature near the attack for that much (Will disbelieves). Damage reduction and damage in one. |
4 | Levitation Buffer | When an enemy comes adjacent to the subject: lift all adjacent enemies (half speed, Will negates) or bull rush them away with your level + Cha. Protects the wizard. |
3 | False Flanker | When the subject threatens a foe: an illusory you flanks it for the turn. +2 to hit and sneak attack for a rogue or vexing daredevil. |
3 | Mask Misery | When the subject gains a minor condition: ignore it for 1d4 rounds; from 6th, minor ones end entirely and moderate ones (confused, frightened, sickened) are suppressed. Doesn\'t need touch treatment. |
3 | Reflection of Weakness | When an enemy deals ability damage, bleed or a minor or moderate condition: 2 less damage and 2 ability damage back, or the attacker takes a condition (Will negates). |
3 | Vanish Arrow | Before a ranged attack roll: Sleight of Hand against the attacker\'s Perception, and the shot misses. Only one shot of a full attack, and not rays or boulders. |
3 | Fearsome Guise | The subject wears a disguise self; when she attacks, you demoralize the target with your Intimidate. Good with a fear build. |
3 | Reflect Fear | When the subject is hit by fear or demoralized: suppress it for 1d4 rounds and the source is shaken (Will negates). |
3 | Meek Facade | When the subject misses: the enemy must attack only her, and she has +2 dodge AC against it (more every 5 levels). A taunt for a tank. Tengu add to the bonus. |
3 | Linked Reaction | When you or the subject is surprised and the other isn\'t: both act in the surprise round. Can\'t go in yourself. |
3 | Mesmeric Pantomime | When the subject makes a Str or Dex skill check: she uses your bonus or adds your Cha bonus. Gives the fighter your Stealth or Acrobatics. Can\'t go in yourself. |
3 | Break Stupor | Ends fascination, magical sleep or confusion on the subject (a confused one attacks you next). A cheap answer to sleep and hypnotism. |
3 | Slip Bonds | +2 Escape Artist while implanted; when grappled or bound, the subject becomes incorporeal long enough to slip free (until your next turn at 12th). |
2 | Enchanting Words | When the subject uses Diplomacy or Intimidate on attitudes: she uses your Cha modifier. Useful when the face is someone else. |
2 | Telepathic Link | When the subject\'s side is outnumbered: telepathy with you for minutes. Narrow trigger. |
2 | Chain of Eyes | Close your eyes and see and hear through the subject for minutes a level. A scout trick; you are flat-footed while you watch. |
2 | Fleet in Shadows | When the subject enters dim light: double speed through darkness for a round. For a shadow party. |
2 | See in Darkness | When the subject enters darkness: darkvision 60 ft. for a minute. A potion does the same. |
2 | Unwitting Messenger | The subject unknowingly delivers a short spoken message to a named recipient within a day. Intrigue only. |
2 | Voice of Reason | Your Cha modifier as an insight bonus on the subject\'s save to disbelieve a sight-based illusion. |
2 | Life Revier | The subject uses your Cha modifier on an Int or Knowledge check to remember something, even untrained. |
1 | Psychic Impression | Learn the emotional state of the last thinking creature to touch an object. Flavour. |
1 | Umbral Shield | Ignore harmful bright light for a minute and immunity to dazzled. Only for a party of light-sensitive races or undead. |
''', title='Tricks', sort=True)
    c.rated('trick', '''
5 | Spatial Switch | When an enemy moves adjacent to or attacks you or the subject: you swap places (teleportation), before the hit is checked. Pull the wizard out and put the fighter in. Can\'t go in yourself. | lvl=12
5 | Mental Fallback | When the subject is charmed or compelled by an enemy: you control it instead and can ignore its penalties, for up to your level in rounds. Turns a dominated fighter back. Can\'t go in yourself. | lvl=12
5 | Vision of Blood | When the subject hits with a weapon or natural attack: the target is stunned 1 round (Will negates, no save on a critical hit). | lvl=12
4 | Free in Body | When the subject starts her turn grappled, paralyzed, slowed or webbed: freedom of movement for a minute. | lvl=12
4 | Cursed Sanction | When the subject is attacked: the attacker takes –4 on attacks, saves, checks for minutes a level, including that attack (Will negates). A curse. | lvl=12
4 | Spell Anticipation | Couple a spell slot and a spell you know; when an enemy casts a spell at the subject, your spell hits the caster. Your [[Hold Monster]] or [[Feeblemind]] as a reaction. | lvl=12
4 | Faked Death | When the subject is damaged: she seems to die (a figment) and turns invisible for rounds. A safe escape for a dying ally. | lvl=12
3 | Avian Escape | When the subject takes damage: she turns into a raven (beast shape III) and flies away. | lvl=12
3 | Greater Mask Misery | As Mask Misery, and also ignores greater conditions (stunned, nauseated, panicked). Needs Mask Misery. | lvl=12
3 | Umbral Transformation | The subject becomes a living shadow (shadow body) for a round, then is staggered. Short. | lvl=12
3 | Shadow Blend | When the subject uses Stealth in dim light: total concealment (concealment against darkvision) for rounds. | lvl=12
2 | Concealing Veil | The subject gains nondetection for rounds. Two uses for a short spell effect. | lvl=12
2 | Willful Ignorance | One lie by the subject resists truth-detecting magic (as your glib lie). | lvl=12
1 | Allay Pain | DR 15/— against one nonlethal attack. Almost never matters. | lvl=12
''', title='Masterful tricks (12th level, two uses each)', sort=True)
    c.h('Trick picks by role')
    c.table(['Role', '1st to 4th', '6th to 10th', 'Masterful (12th+)'], [
        ['Enchanter', 'Psychosomatic Surge, Mesmeric Mirror, Gift of Will', 'Astounding Avoidance, Spectral Smoke, Compel Alacrity', 'Mental Fallback, Spatial Switch'],
        ['Trick support', 'Psychosomatic Surge, Mesmeric Mirror, Gift of Will', 'Astounding Avoidance, Compel Alacrity, Spectral Smoke, Linked Reaction', 'Spatial Switch, Mental Fallback, Free in Body, Vision of Blood'],
        ['Feint or weapon fighter', 'Psychosomatic Surge, Mesmeric Mirror (on yourself), Misdirection', 'False Flanker, Compel Alacrity, Spectral Smoke', 'Vision of Blood, Spatial Switch'],
        ['Face and spy', 'Mesmeric Mirror, Enchanting Words, Mesmeric Pantomime', 'Misdirection, Chain of Eyes, Slip Bonds', 'Willful Ignorance, Faked Death, Concealing Veil'],
        ['Fear party', 'Fearsome Guise, Psychosomatic Surge, Reflect Fear', 'Meek Facade, Mask Misery', 'Cursed Sanction, Vision of Blood'],
    ], [0.18, 0.27, 0.3, 0.25], small=True)
    c.h('Trick feats and trick tools')
    c.p('Feats that change how tricks work. Trick feats (Bouncing, Reflexive, Split, Swap, Spell Trick) apply one at a time to a trick as you implant it; the '
        'Vexing Trickster gets two free and can stack modified tricks in one subject. Rated here, not again in [[ch:feats]].', 'small')
    c.rated('feat', '''
4 | Extra Mesmerist Tricks | Two more trick uses a day. Stackable. The best feat for a support mesmerist. | lvl=1
4 | Reflexive Trick | When the trigger of a trick you have not implanted in yourself happens to you, implant it in yourself as an immediate action and trigger it at once. A free personal trick every time. | lvl=1
3 | Split Trick | Implant one trick in two creatures; when it triggers, pick which one gets it. Covers two allies with one use. | lvl=1
3 | Bouncing Trick | Spend extra uses (up to your Cha modifier) and the trick jumps to a new target within 30 ft. after it triggers. | lvl=1
3 | Spell Trick | Implant one of your spells as a trick with a trigger you choose, cast from a slot. Needs masterful tricks and 4th-level spells. | lvl=12
3 | Ready for Battle | Every subject of your tricks gets +2 morale on initiative until the trick ends. | lvl=1
2 | Swap Trick | Change an implanted trick for another as a standard action by touch, at no extra use. | lvl=1
2 | Ready for Pain | Subjects of your tricks gain DR 1/— against nonlethal damage (more every 5 levels). | lvl=1
''', title='Trick feats', sort=True)
    c.rated('trick', '''
4 | Die for Me | Cult Master, 12th: half the damage you take goes to a cohort or follower within 60 ft. | ref=no
3 | Threatening Mien | Mindwyrm Mesmer: foes adjacent to the subject take –4 to attack anyone else for rounds. A tank\'s trick. | ref=no
3 | Frightful Countenance | Mindwyrm Mesmer, 12th: when the subject is attacked, the attacker saves or misses and is shaken. | ref=no
3 | Double | Cult Master: an attack on you has a 50% miss chance and hits the adjacent follower instead. | ref=no
2 | Extol | Cult Master: a follower aids your Diplomacy for +4. | ref=no
2 | Avenge Me | Cult Master, 12th: a follower rages when you are hurt. | ref=no
''', title='Archetype-only tricks', sort=True)
    c.p('The archetype tricks are printed in the Cult Master and Mindwyrm Mesmer texts (see [[ch:archetypes]]); they are not in the trick list of the '
        'reference data, so they have no separate entry. Cult tricks go only in a cohort or follower.', 'small')
