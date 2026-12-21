"""Shaman tome: the 17 general shaman hexes (group shaman-hexes), the witch hexes worth taking through Witch Hex (group witch-hexes), and the
wandering spirit and wandering hex picks. Every summary was written from the hex's own text in builder-ref.
"""


def hexes(g, ask):
    c = g.chapter('Hexes, Wandering Spirits and Wandering Hexes', 'The 17 general hexes, witch hexes through Witch Hex, and what to bond each morning',
                  key='hexes')
    c.bottom('You learn eight hexes by 20th (plus Extra Hex feats). Take [[Misfortune]] or [[Evil Eye]] at 2nd, then your spirit\'s best curse '
             '(confusion curse, enveloping void, bone lock), then [[Fortune]], [[Ward]] or [[Healing]] for the party. [[Witch Hex]] opens '
             '[[Slumber]], the best single-target hex in the game. Every hex uses DC 10 + 1/2 your level + Wis and is a standard action unless it says '
             'otherwise. Most targeted hexes work once a day per creature, which [[Accursed Hex]] stretches to a second try.')
    c.h('How hexes work for a shaman')
    c.bullets([
        'Hexes at 2nd, 4th, 8th, 10th, 12th, 16th, 18th and 20th: eight in all. Each comes from the general list below or your main spirit\'s list '
        '([[ch:spirits]]). A hex can\'t be taken twice unless it says so (wings can).',
        'From 3rd, your spirit animal can deliver a touch hex for you, and you need not be in contact with it.',
        'Wandering hex (6th): each morning, borrow one hex from your main or wandering spirit (two from 14th). A hex from the wandering spirit is lost '
        'if you change that spirit.',
        'Shaman hexes and witch hexes with the same name are different texts. [[Witch Hex]] can\'t pick a witch hex that shares a shaman hex\'s name, '
        'nor a major or grand hex.',
    ], 'small')
    c.rated('shaman-hex', f'''
5 | Misfortune | Will or the target rolls twice and takes the worse on every ability check, attack, save and skill check for 1 round (2 at 8th, 3 at 16th). Once a day per target. Cast before your save spells. | lvl=2
5 | Witch Hex | Any witch hex except major and grand hexes and those named like a shaman hex, using Wis for Int and shaman level for witch level. The way to [[Slumber]]. See the table below. | lvl=2; ask={ask["witchhex"]}
4 | Evil Eye | –2 (–4 at 8th) on AC, attacks, saves, ability or skill checks for 3 + Wis rounds; a save still gives 1 round. No once-a-day limit: use it every round you have nothing better. | lvl=2
4 | Fortune | An ally rerolls one roll a round for 1 round (2 at 8th, 3 at 16th). Once a day per creature. | lvl=2
4 | Ward | +2 deflection AC and +2 resistance on saves for one ally (not you) until it is hit or fails a save; +3 at 8th, +4 at 16th. One at a time. | lvl=2
4 | Healing | Cure light wounds by touch (cure moderate wounds from 5th), at your caster level. Once a day per creature: free healing after every fight. | lvl=2
4 | Chant | Move action: your charm, evil eye, fortune, fury and misfortune hexes last 1 round longer on every creature within 30 ft. The shaman's cackle (you can't take both). | lvl=2
3 | Secret | A metamagic feat you qualify for. A free [[Extend Spell]] or [[Quicken Spell]]. | lvl=2
3 | Wings | A 1d3 wing attack, feather fall at 3rd, then a clumsy 30-ft. fly (land each turn) at 7th; take it again at 8th for average flight and twice the minutes. | lvl=2
3 | Silkstring Snare | Reflex or entangled and anchored in place for 3 + Wis rounds. Once a day per target. A hold for a runner or a caster. | lvl=2
3 | Fury | +2 morale on attacks and +2 on saves against fear for Wis rounds (+3 at 8th, +4 at 16th). Once a day per creature. | lvl=2
3 | Shapeshift | Alter self for minutes equal to your level a day, then beast shape I at 8th, II at 12th, III at 16th, IV at 20th. | lvl=2
3 | Fetish | Craft Wondrous Item as a bonus feat and +4 to identify items. | lvl=2; ask={ask["crafting"]}
3 | Draconic Resilience | Touch: immune to magical sleep (and paralysis from 7th) for rounds equal to your level. Once a day per creature. | lvl=2
2 | Charm | Will or an animal or humanoid's attitude improves one step (two at 8th) for Wis rounds. A social trick. | lvl=2
2 | Tongues | Comprehend languages for minutes equal to your level, then speak any language (as the tongues spell) from 5th. | lvl=2
2 | Intimidating Display | Dazzling Display as a bonus feat, with no weapon needed. | lvl=2
''', title='The 17 general shaman hexes', sort=True)
    c.p(f'Witch hexes for the [[Witch Hex]] hex. The reference files don\'t say which witch hexes are major or grand, so the rows below are the ones '
        f'that work as normal hexes; confirm each pick (Ask Your GM #{ask["witchhex"]}). Each uses your Wis in place of Int.', 'small')
    c.rated('hex', f'''
5 | Slumber | Will or asleep for rounds equal to your level, any Hit Dice. Once a day per target. The best single-target hex: the party kills the sleeper. | lvl=2; ask={ask["witchhex"]}
4 | Protective Luck | Attacks against an ally roll twice and take the worse for 1 round (longer at 8th and 16th). Its text lets anything that extends fortune extend it, so chant may too; agree that with your GM. | lvl=2; ask={ask["witchhex"]}
4 | Flight | Feather fall at will and +4 Swim, levitate at 3rd, fly for minutes equal to your level at 5th. Flight two levels before wings. | lvl=2; ask={ask["witchhex"]}
4 | Distraction | Will or the target must make a concentration check (DC 15 + twice the spell level) to cast for 1 round. Against enemy casters; extended like misfortune, so chant may lengthen it. | lvl=2; ask={ask["witchhex"]}
3 | Restless Slumber | Slumber that also deals 1d10 a turn and confuses on waking. Needs Slumber. | lvl=2; ask={ask["witchhex"]}
3 | Cursed Wound | The victim can't heal its last 10 points of damage for days. A curse for a recurring villain. | lvl=2; ask={ask["witchhex"]}
3 | Delicious Fright | Shaken for 3 + Wis rounds and +1 morale for you on attacks and saves. Stacks with fear hexes. | lvl=2; ask={ask["witchhex"]}
3 | Beast of Ill-Omen | Your spirit animal carries a bane curse to the next enemy who sees it. | lvl=2; ask={ask["witchhex"]}
3 | Prehensile Hair | A 10-ft. reach secondary attack and a third hand, with Str equal to your Wis here. | lvl=2; ask={ask["witchhex"]}
3 | Swamp's Grasp | Ten-foot squares of difficult terrain within 90 ft. for 3 + Wis rounds. | lvl=2; ask={ask["witchhex"]}
3 | Cauldron | Brew Potion and +4 Craft (alchemy). | lvl=2; ask={ask["witchhex"]}
3 | Ameliorating | Suppress dazzled, fatigued, shaken or sickened by touch. | lvl=2; ask={ask["witchhex"]}
2 | Disguise | Disguise self for hours equal to your level. | lvl=2; ask={ask["witchhex"]}
2 | Peacebond | Will or the target can't draw a weapon for rounds equal to your level. Narrow. | lvl=2; ask={ask["witchhex"]}
2 | Cackle | The same as Chant, and you can't take both. Pointless for a shaman with Chant on her own list. | lvl=2; ask={ask["witchhex"]}
''', title='Witch hexes through Witch Hex', sort=True)

    c.h('Wandering spirit: what to bond each morning')
    c.p('From 4th you bond a second spirit each day: its spirit ability (greater version at 12th, true at 20th) and its spirit magic list, but not its '
        'hexes. Pick for the day ahead, and pick one that covers your main spirit\'s gaps.', 'small')
    c.table(['Pick', 'When', 'What it adds'], [
        ['**Life**', 'Any day you expect damage', 'Channel (1 + Cha) and spirit magic restoration, [[Breath of Life]], [[Heal]] and greater '
                                                  'restoration. The default pick for a party without a cleric.'],
        ['**Heavens**', 'Invisible or hidden foes', 'Stardust (no save, no concealment, –1 to –6 attacks) and [[Hypnotic Pattern]] or '
                                                    '[[Rainbow Pattern]]; void adaptation at 12th means no need to breathe.'],
        ['**Battle**', 'A big fight with martial allies', '+1 to +3 morale on attacks and damage for the party, and [[Righteous Might]] as spirit magic.'],
        ['**Lore**', 'Unknown monsters', 'Monstrous insight (identify plus +2 attack and AC) and [[Time Stop]] at 17th.'],
        ['**Slums**', 'Cities and indoor fights', 'Doors to everywhere teleports, [[Hold Person]] and [[Confusion]] as spirit magic, evasion in cities at 12th.'],
        ['**Wind** or **Frost**', 'You need area damage', 'Spark soul or frigid blast at 12th: a free blast three times a day.'],
        ['**Nature**', 'Wilderness travel', 'Storm burst against an archer or brute, and utility spirit magic.'],
        ['**Bones**', 'Undead or a necromancer day', '[[Animate Dead]] as spirit magic, false life and fear.'],
    ], [0.17, 0.25, 0.58], small=False)
    c.h('Wandering hex: the best borrowed hexes')
    c.p('A wandering hex (6th, two from 14th) borrows a hex from your main or wandering spirit for the day. Borrow what you can use without a build, '
        'or a curse your foes of the day are weak to.', 'small')
    c.table(['Hex (spirit)', 'Why borrow it'], [
        ['Fluid Magic (Waves)', 'Prepare your other spirit\'s spirit magic in normal slots: a second spell list for the day.'],
        ['Enhanced Cures (Life)', 'Every cure spell and wand heals full level-based bonuses.'],
        ['Air Barrier (Wind)', '+4 to +12 armor bonus and ranged miss chance for a caster without armor.'],
        ['Arcane Enlightenment (Lore)', 'A few wizard spells for the day (you need Int 10 + spell level).'],
        ['Enveloping Void (Heavens)', 'A near-blinding curse on the boss.'],
        ['Bone Lock (Bones)', 'Staggers a full-attacking brute for rounds from 8th.'],
        ['Friend to Animals (Nature)', 'Spontaneous summon nature\'s ally for a day.'],
        ['Lure of the Heavens (Heavens)', 'Flight for minutes equal to your level from 10th.'],
    ], [0.3, 0.7], small=False)
    c.callout('tip', 'Flexible Hex and Spirit Talker',
              '[[Flexible Hex]] lets you swap your wandering hex once a day as a swift action (it must come from your current wandering spirit). '
              '[[Spirit Talker]] (6th) borrows a hex from any spirit for an hour after 10 minutes of communing. Both are in [[ch:feats]].')
