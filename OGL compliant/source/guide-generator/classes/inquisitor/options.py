"""Inquisitor tome: all 38 inquisitor archetypes, rated, with what each replaces.

Replaced features are from each archetype's record in builder-ref (repl_f; "Alignment" there is detect alignment) and its text (dumps in
/tmp/inq/arch.txt and archab.txt).
"""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 38 inquisitor archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The [[Sacred Huntsmaster]] trades judgment for an animal companion that shares your teamwork feats: the strongest trade. The '
             '[[Sanctified Slayer]] trades judgment for studied target and sneak attack. The [[Tactical Leader]] and [[Vigilant Defender]] '
             'give the party your teamwork feats or judgments. The [[Monster Tactician]] summons monsters that share your teamwork feats.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes bound to one deity, region or people are '
        f'Ask Your GM #{ask["regional"]}.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Sacred Huntsmaster | An animal companion at your level (as the hunter\'s); it gets your teamwork feats free (3rd); animal focus as a swift action (4th); a second focus at 17th. | replaces=judgment, solo tactics, slayer, true judgment
5 | Sanctified Slayer | Studied target at your level (1st) and sneak attack +1d6 at 4th, +1d6 every 3 levels; slayer talents at 8th, 16th, 17th and 20th. No judgment. | replaces=judgment, slayer, true judgment
4 | Tactical Leader | +1/2 level on Diplomacy; teamwork feats at 3rd, 9th and 18th that you grant to allies within 30 ft. for several rounds (a swift action from 12th, two feats at 18th); battle acumen (14th) shares a judgment. | replaces=stern gaze, solo tactics, teamwork feat, exploit weakness
4 | Vigilant Defender | Shared judgments: as a swift action, give all allies within 60 ft. your judgments for 1 round, then that use ends. Protect the faithful; bolster the wounded (14th). | replaces=stern gaze, exploit weakness
4 | Monster Tactician | Summon monster as a spell-like ability 3 + Wis times a day, rising with level; summoned creatures share one of your teamwork feats (5th). No judgment. | replaces=judgment, discern lies, second and third judgment, slayer, true judgment
4 | Preacher | Determination at 3rd, once a day (more later): reroll an attack, +4 insight AC against one attack, or warn an ally. | replaces=solo tactics
4 | Living Grimoire | Your holy book is a weapon with the warpriest\'s sacred weapon damage; blessed script tattoos a spell (5th); word of god at 20th. No judgment or bane. | replaces=monster lore, cunning initiative, judgment, bane, greater bane, second and third judgment, true judgment
3 | Infiltrator | Wis on Bluff and Diplomacy; misdirection on your aura; cast spells of opposed alignment; resist lie detection. | replaces=stern gaze, monster lore, track, discern lies
3 | Heretic | An escape judgment; Wis on Bluff and Stealth; hide tracks. | replaces=monster lore
3 | Exorcist | Verdicts at 8th, 16th and 20th: end a judgment to daze a foe, exile it or harm all foes near you. | replaces=second judgment, third judgment, slayer, true judgment
3 | Spellbreaker | Roll twice on Will against mind-affecting effects; saves against chosen arcane schools; foil casting in your reach; immune to one school at 20th. No teamwork feats. | replaces=monster lore, all teamwork feats, solo tactics, true judgment
3 | Witch Hunter | Wis on Spellcraft to identify spells; witch-hunting powers; a witch\'s bane judgment at 14th. | replaces=monster lore, detect alignment, discern lies, true judgment, track, exploit weakness
3 | Umbral Stalker | Darkness domain (Night subdomain); a stalking judgment (+2 attack against unaware foes, rising) in place of justice; +1/2 level on Acrobatics and Stealth. A stealth inquisitor. | replaces=justice judgment, stern gaze
3 | Traceless Operative | Conceal evidence, trackless, uncanny dodge (5th) and improved uncanny dodge (12th). No bane. | replaces=monster lore, stern gaze, track, bane, greater bane
3 | Cloaked Wolf | Lure prey keeps you harmless-looking; Quick Draw (3rd) and bonuses when you start a fight from a parley. | replaces=stern gaze, monster lore, solo tactics, teamwork feats
3 | Reaper of Secrets | Soul-piercing gaze on one creature; mind-game tactics. Hidden Secrets God only. | replaces=monster lore, stern gaze, solo tactics; {R}
3 | Urban Infiltrator | Wis as well as Cha on Bluff, Disguise and gathering information; alter self at will from 11th. | replaces=monster lore, stalwart
3 | Hexenhammer | Witch hexes (blight, misfortune or slumber) and witch spells, with a pride-and-penance drawback; trade a judgment use for a hex. | replaces=monster lore, stern gaze, cunning initiative, teamwork feat, solo tactics
3 | Expulsionist | Alignment Channel and Turn Undead free with your own channel; lore against haunts and incorporeal foes. No domain. | replaces=domain, monster lore, discern lies
3 | Royal Accuser | +1/2 level on Perception; favored enemy at 3rd; detect monsters and secrets; greater detect magic at 12th. Hidden Gothic Kingdom. | replaces=stern gaze, detect alignment, solo tactics, all teamwork feats; {R}
3 | Iconoclast | +2 against magic item effects; detect magic; dispelling attack (5th); negating critical (14th). | replaces=monster lore, detect alignment, discern lies, exploit weakness, true judgment
3 | Immolator | An immolation judgment for fire damage; burnt offering gives a flaming weapon in place of bane. Needs the Fire domain\'s deity. | replaces=bane, greater bane
3 | Faith Hunter | Sworn enemy against one alignment; bane works only on it. | replaces=domain, detect alignment. Changes judgment, bane
3 | Exarch | Fearsome jurist (a jurist weapon) in place of bane; auras of repetition and reversion. Dwarf. | replaces=monster lore, detect alignment, bane, second judgment, greater bane, third judgment; {R}
3 | Sin Eater | Eat a slain foe\'s sins for temporary hit points and bonuses; speak with dead (6th); burden of sin (14th). | replaces=domain, the 6th-level teamwork feat, exploit weakness
2 | Secret Seeker | Occult skill unlocks; detect thoughts and its kin (5th). No bane. | replaces=monster lore, bane, greater bane, exploit weakness
2 | Kinslayer | A slayer\'s brand judgment against undead and undead sense. Dhampir. | replaces=destruction judgment, detect alignment, a teamwork feat for each greater brand; {R}
2 | Vampire Hunter | Bane only against undead, but it persists when you drop the weapon; sun strike. | replaces=detect alignment
2 | Abolisher | Revealing gaze, expose aberration and protection against aberrations. Elemental or nature domains only. | replaces=stern gaze, detect alignment, discern lies. Changes bane
2 | Cold Iron Warden | Track teleportation, Alignment Channel against fiends, smaller bane against others. Demon campaigns. | replaces=track, solo tactics, all teamwork feats, discern lies
2 | Green Faith Marshal | A nature domain, wild lore and wild step. | replaces=stern gaze, monster lore, discern lies, stalwart
2 | Keeper of Construct | Weapons count as adamantine against constructs; construct lore and control. | replaces=domain, stern gaze, monster lore, exploit weakness
2 | Oathkeeper | Seal agreements and hunt oathbreakers. | replaces=monster lore, track
2 | Relic Hunter | Occultist implements as relics in place of judgment and the domain; school-limited spells. | replaces=judgment, domain, bane, greater bane
2 | Suit Seeker | Judgments chosen with harrow cards. | replaces=detect alignment, true judgment
2 | Sworn of the Eldest | Cha in place of Wis for class features; fey powers. | replaces=monster lore, stern gaze, solo tactics, teamwork feat
1 | Keeper of the Current | Underwater tracking and bane. Aquatic campaigns. | replaces=track, discern lies
1 | Ravener Hunter | A catfolk nature hunter; solo tactics delayed to 6th. | replaces=domain, the 3rd-level teamwork feat; {R}
''', extra='replaces', sort=True)
