"""Mesmerist tome: every mesmerist archetype, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json). Replaces= is written by hand for every row, because several stored lists are split oddly ("3rd-", "10th-")."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('mesmerist'))
    c = g.chapter('Archetypes', f'All {n} mesmerist archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most mesmerists take no archetype: the stare, tricks and spell list already work. The strong trades are the [[Material Manipulator]] '
             '(every glamer, shadow and transmutation spell on the sorcerer/wizard list joins yours: [[Haste]], [[Fly]], [[Polymorph]]), the '
             '[[Umbral Mesmerist]] (shadow summons for minutes a level), the [[Chart Caster]] (stack several tricks in one ally), the [[Spirit Walker]] '
             '(charms and holds that work on undead) and the [[Vexing Daredevil]] (a real feint fighter).')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature (most of them trade touch treatment or consummate liar, so few '
        f'combine). Archetypes that replace painful stare also turn off the stare feats in [[ch:stares]]. Race-locked and regional archetypes are '
        f'Ask Your GM #{ask["races"]} and #{ask["regional"]}.', 'small')
    c.rated('archetype', f'''
5 | Material Manipulator | Every illusion (glamer), illusion (shadow) and transmutation spell of 6th level or lower on the sorcerer/wizard list joins your list as a psychic spell: [[Enlarge Person]], [[Haste]], [[Fly]], [[Slow]], [[Polymorph]], [[Disintegrate]], [[Shadow Evocation]]. Revision (touch polymorph of looks, age, later type) replaces touch treatment. Loses consummate liar, the 2nd-level trick, manifold tricks and rule minds. The strongest caster archetype. | replaces=consummate liar, 2nd-level trick, touch treatment, manifold tricks, rule minds (changes spellcasting)
4 | Umbral Mesmerist | Shadow summoning: summon monster I as a spell-like ability 3 + Cha times a day, lasting a minute a level, rising one spell level every 4 levels (VI at 20th). Foes can disbelieve (Will) and take half damage then. Ephemeral stare makes you invisible to your stare target at 5th. Costs six tricks, towering ego, mental potency and one spell a day of each level. | replaces=tricks at 1st, 4th, 8th, 12th, 16th and 20th, towering ego, mental potency (one fewer spell a day)
4 | Chart Caster | Spend 5 minutes to implant several tricks in one ally, even several copies of the same trick (four [[Psychosomatic Surge|psychosomatic surges]] in the fighter). More subjects from 5th. Feign destiny (an immediate +1, +2 or +5 that can turn a failed roll into a success) replaces touch treatment. Knowledge (nature) and (planes) as class skills. | replaces=touch treatment (changes tricks, manifold tricks, class skills); ask={ask["regional"]}
4 | Spirit Walker | Your stare and mind-affecting spells work on undead (fully from 5th), so charms, holds and dominate control them. Continued animation keeps a dying humanoid fighting for you; Command Undead at 6th (1 + Cha a day, DC +2 at 10th); permanent control of one undead at 20th. Adds [[Hide from Undead]], [[Command Undead]], [[Halt Undead]] and [[Speak with Haunt]] to your list. | replaces=consummate liar, mental potency, touch treatment, rule minds (adds spells); ask={ask["undead"]}
4 | Vexing Daredevil | Proficiency with one martial weapon, Acrobatics as a class skill, Improved Feint at 3rd, Greater Feint at 6th and Greater Mesmerizing Feint at 10th free, and a stare feat at 14th. Dazzling feints (blind, extra attack, d8 painful stare dice) on each feint against your stare target. The feint fighter. Loses every bold stare. | replaces=1st-level trick, touch treatment, bold stare, glib lie
3 | Autohypnotist | Your stare, bold stares and stare feats each count 1 more, but you take the same penalties (you can halve or drop yours for a round at a risk of losing the stare). Wide stare at 5th: a standard action spreads the stare (2 weaker) to every creature within 10 ft. of the target, allies included. | replaces=mental potency (changes hypnotic stare)
3 | Cult Master | Fanatical stare gives an ally +1 to +4 attack and weapon damage and a bonus on Will saves (in place of painful stare). +1/2 level on Diplomacy, false healing (temporary hit points), Leadership at 7th, cult tricks for followers and a clone-like rebirth at 20th. Strong if your table allows Leadership. | replaces=consummate liar, painful stare, touch treatment, 7th-level bold stare, rule minds; ask={ask["leadership"]}
3 | Enigma | Your stare makes you invisible to its target (greater invisibility from 8th) instead of lowering its Will save, so your spells lose their edge. Sneak attack +1d6 at 5th and every 4 levels, +1/4 level Stealth, nondetection at 11th. A spy or skirmisher, not an enchanter. | replaces=consummate liar, painful stare, manifold tricks, glib lie, rule minds (changes stare, touch treatment)
3 | Eyebiter | An eyeball familiar that flies and can carry your stare (one trick use). Ocular occlusion by touch or range, 3 + Cha a day: dazzle and miss chance at 3rd, blind at 6th, blinded and shaken at 10th, a spellblight at 14th (Will negates). All-around vision at 11th. | replaces=consummate liar, 1st-level trick, touch treatment, mental potency, glib lie
3 | Fey Trickster | Casts divine spells from the druid and ranger lists (as a hunter) instead of the mesmerist list, with your spells per day and known. Fey veils (skill bonus, a perfect disguise, alter self at 14th) replace touch treatment. Fey at 20th. A Charisma druid with a stare; you lose the enchantment list. | replaces=towering ego, touch treatment, rule minds (changes spellcasting, class skills)
3 | Hate-Monger | Two extra emotion spells known in place of a trick whenever you like, from a long list ([[Rage]], [[Crushing Despair]], [[Fear]], [[Song of Discord]], [[Insanity]]), with longer durations. Touch treatment hides a spell in the touch (–2 on the save). A favored enemy at 5th; painful stare adds bleed from 7th. Nongood only. | replaces=consummate liar, mental potency, manifold tricks, 7th-level bold stare, glib lie (changes tricks, touch treatment); ask={ask["evil"]}
3 | Mindwyrm Mesmer | Phantasmagorical breath: a 30-ft. cone or 60-ft. line, 1d6 energy at 1st plus 1d6 at 3rd and every 2 levels (10d6 at 19th), Will negates, Cha bonus times a day. +1/2 level on Intimidate and two draconic tricks. Real area damage, but you lose painful stare and all the stare feats. | replaces=consummate liar, painful stare
3 | Vexing Trickster | +1 to +6 on Bluff, Disguise, Sleight of Hand and Stealth, Combat Expertise free at 2nd (Int counts as 13 for combat feats), trick feats at 3rd and 10th, and two or three modified tricks in one subject at 6th and 14th. | replaces=consummate liar, towering ego, touch treatment
3 | Vizier | Allies carrying your tricks take your stare penalty against your spells and social skills (a way to keep a party in line), Susceptibility free at 3rd, and power behind the throne makes onlookers think an ally cast your spells. Loses towering ego and mental potency. | replaces=consummate liar, 3rd-level bold stare, towering ego, mental potency
3 | Vox | Compelling voice replaces the stare (works on anyone who can hear, fails in silence). Sonic spells join your list ([[Shout]], [[Sonic Thrust]], [[Greater Shout]]); spells need verbal components. Wounding words (1d6 + level sonic by touch or weapon) and a multi-target subsonic strike at 10th. | replaces=touch treatment, towering ego, 10th-level trick (changes stare, spellcasting)
3 | Aromaphile | A 10-ft. aroma lowers Will saves of every creature in it (allies too) for a minute, with debilitating aromas in place of bold stares. Aromatic manipulation can fascinate, calm, stun or put to sleep by touch. Ghoran only; loses painful stare and towering ego. | replaces=hypnotic stare, painful stare, towering ego, bold stare, mental potency (changes touch treatment); ask={ask["races"]}
2 | Toxitician | Injections by melee touch replace the stare (–2 or –3 Will for minutes), painful injection deals the extra damage by itself, and injection improvements replace bold stares (Fortitude, Reflex, ability penalties, slow). Treatment vials anyone can use. A touch attack each time is a big cost. | replaces=consummate liar, hypnotic stare, painful stare, bold stare, glib lie (changes touch treatment)
2 | Dreamstalker | Painful stare deals nonlethal damage. The slumber hex (two trick uses), sleep spells in place of tricks, immunity to sleep, and Traumatic Spell at 11th. Favored terrain in dreams. Loses manifold tricks. | replaces=1st-level trick, towering ego, manifold tricks, glib lie (changes painful stare, touch treatment)
2 | Projectionist | Fixed spells known at 4th, 7th, 10th, 13th and 16th ([[Enter Image]] to [[Object Possession, Greater|greater object possession]]), a trick that lets you project into a statue or painting of yourself, Hidden Presence at 5th. Narrow. | replaces=4th- and 8th-level tricks, mental potency (changes spellcasting)
2 | Gaslighter | Horrid mask (no save, needs a mirror) lets painful stare hurt without an attack; later fear and flanking effects through mirrors and 1 Wisdom damage on failed saves at 14th. +1/2 level Intimidate and free dirty trick feats. Evil only; mirrors make it fiddly. | replaces=consummate liar, touch treatment (changes painful stare); ask={ask["evil"]}
2 | Thought Eater | Disguise as your stare target (+level), its alignment for detection, its Knowledge ranks, and at 20th consume its identity. A spy\'s ribbons for real class features. | replaces=consummate liar, towering ego, touch treatment, rule minds
''', extra='replaces', sort=True)
    c.h('Archetypes that combine')
    c.p('Read from the Replaces column: two archetypes combine only if they share no replaced or changed feature. Almost every mesmerist archetype '
        'trades touch treatment or consummate liar, so real combinations are few.', 'small')
    c.table(['Combination', 'Why it works', 'Check'], [
        ['Autohypnotist + Vexing Daredevil', 'The autohypnotist changes only the stare and mental potency; the daredevil trades bold stares and '
         'touch treatment. A feint fighter whose stare (and stare feats) count 1 more, at the cost of sharing the penalties.', 'No shared feature.'],
        ['Autohypnotist + Chart Caster', 'A stronger stare plus stacked tricks.', 'No shared feature.'],
        ['Mindwyrm Mesmer + Chart Caster', 'Breath and Intimidate, with tricks stacked in the fighter.', 'No shared feature.'],
        ['Mindwyrm Mesmer + Umbral Mesmerist', 'Breath plus shadow summons.', 'No shared feature; you lose most tricks.'],
        ['Vox + Autohypnotist', 'No: both change hypnotic stare.', 'Illegal.'],
    ], [0.27, 0.48, 0.25], small=False)
    c.h('Dazzling feints (Vexing Daredevil)')
    c.rated('dazzling-feint', '''
5 | Surprise Strike | If your next attack hits, another attack at your highest bonus –5 as a free action. 7th level or higher. | ref=no; lvl=7
4 | Blinding Strike | If your next attack hits, Fortitude or blinded for 1 round. | ref=no
4 | Piercing Strike | Painful stare dice become d8s on a hit. | ref=no
3 | Sloppy Defense | +1 to hit on your next attack per 5 levels. | ref=no
3 | Combat Maneuver | Your chosen maneuver against the target provokes no attack of opportunity this round. | ref=no
2 | Critical Strike | +1 per 3 levels to confirm a critical threat. | ref=no
2 | Outmanuever | +4 Acrobatics through the target\'s space and a free half move after a hit. | ref=no
''', title='Dazzling feints: one at 3rd and every 4 levels', sort=True)
    c.h('Injection improvements (Toxitician)')
    c.rated('injection', '''
4 | Slow | Speed –10 ft. and –1 attack (–2 at 11th). | ref=no
4 | Reflex Decrease | –2 Reflex (–4 at 11th): pairs with a party blaster. | ref=no
4 | Fortitude Decrease | –2 Fortitude (–4 at 11th): pairs with [[Phantasmal Killer]] and poisons. | ref=no
3 | Ability Decrease | –2 to one ability (–4 at 11th). | ref=no
3 | Excruciating | Painful injection deals 2 + 1 per 3 levels more. | ref=no
2 | Natural Armor Decrease | –2 natural armor (–4 at 11th). | ref=no
''', title='Injection improvements: one at 3rd and every 4 levels', sort=True)
