"""Spiritualist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array costs 25 points before racial modifiers (checked by guidegen/checks.py). Archetype features were read from each archetype's text
in builder-ref. Phantom feats, class features, focus powers and archetype features are written in lower case on level lines, so the feat and
spell checks (which test the spiritualist's own BAB, scores and spell levels) never mistake them for the spiritualist's own picks."""

LEVELS_NOTE = ('Spiritualist spell level N arrives at spiritualist level 1, 4, 7, 10, 13 and 16 for N = 1 to 6. Feats at every odd level; the '
               'phantom\'s own feats ("phantom:") at 1st, 3rd, 6th, 9th, 11th, 14th, 17th and 19th. Focus powers at 1st, 7th, 12th and 17th.')

MASTER = 'Str 10, Dex 14, Con 14, Int 10, Wis 20 (18 + 2), Cha 8.'
MELEE = 'Str 18 (16 + 2), Dex 14, Con 14, Int 10, Wis 15, Cha 8.'

PHANTOM_EITR = ('Weapon Finesse and Power Attack are gone: natural attacks are always finesse and Risky Strike is free at BAB +1, so the '
                'phantom spends those feats on Combat Reflexes and Toughness. Weapon Focus (slam) covers the natural weapon group.')
MELEE_EITR = ('Power Attack is gone (Risky Strike is free at BAB +1) and Furious Focus has nothing to build on: take Combat Reflexes at 3rd and '
              'Dodge at 5th. Weapon Focus covers the scythe\'s whole group.')


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play a spiritualist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, focus, traits, feats for you and for the phantom, and spells known, then a level table '
        'from 1st to 20th. Use it with the rated chapters: every linked name goes to its rating. Paths assume 25-point buy and official rules; scores '
        'include racial modifiers. ' + LEVELS_NOTE + ' Level tables list the spells known worth taking; fill the rest from [[ch:spells]]. The '
        'teal EitR line says what changes if your table uses The Elephant in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Brute Phantom', rating=5, tags=['phantom', 'striker', 'default'],
           pitch='The default spiritualist: an [[Anger]] phantom does the fighting while you buff it and control the field. It adds the Dex/Cha '
                 'bonus to Strength, slams as a size larger and has Power Attack free; [[Magic Fang, Greater|greater magic fang]], [[Haste]] and '
                 '[[Heroism]] from you make it hit like a fighter. Its aura of fury (7th) helps the party\'s melee, and ferocious mien (12th) '
                 'enlarges and enrages it.',
           online='1st (a full-BAB phantom with Power Attack); strong at 7th (haste, greater magic fang, aura) and 12th (ferocious mien).',
           round='Before the fight: manifest the phantom (1 minute) and cast greater magic fang (hours). Round 1: [[Haste]] while the phantom '
                 'closes and starts its aura (swift). Then the phantom full attacks with Power Attack; you stay in its reach for spiritual '
                 'interference, cast control or cures, and spend hit points through etheric tether when a hit would banish it.',
           build=[('Race', '[[Human]]: a bonus feat, and +1 hit point to the phantom as favored class.'),
                  ('Scores', MASTER),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Anger]]. Emotional Conduit adds burst of adrenaline, rage, howling agony, telekinetic charge, vengeful outrage and transformation.'),
                  ('Traits', '[[Reactionary]], [[Seeker]].'),
                  ('Feats', '[[Emotional Conduit]], [[Improved Initiative]], [[Toughness]], [[Extend Spell]], [[Craft Wondrous Item]], [[Phantom Fortification]], '
                            '[[Spell Focus]] and [[Greater Spell Focus]] (necromancy), [[Quicken Spell]], [[Lightning Reflexes]], [[Persistent Spell]].'),
                  ('Phantom feats', 'Power Attack (free), weapon focus (slam), toughness, improved natural attack (slam), lightning reflexes, improved '
                                    'critical (slam), combat reflexes, iron will, lunge. (Furious Focus needs a two-handed weapon, so it does nothing for slams.)'),
                  ('Spells known', '[[Mage Armor]], [[Cure Light Wounds]], [[Blur]], [[Cure Moderate Wounds]], [[Haste]], [[Heroism]], [[Magic Fang, Greater|greater '
                                   'magic fang]], [[Black Tentacles]], [[Freedom of Movement]], [[Teleport]], [[Breath of Life]], [[Heal]].')],
           levels=[(1, 'Emotional Conduit, Improved Initiative (human); phantom: weapon focus (slam); Mage Armor, Cure Light Wounds'),
                   (2, 'bonded senses'), (3, 'Toughness; phantom: toughness; bonded manifestation'),
                   (4, 'spiritual interference; Blur, Cure Moderate Wounds'), (5, 'Extend Spell; phantom slams 1d8, DR 5/magic'),
                   (6, 'phantom recall; phantom: improved natural attack (slam)'),
                   (7, 'Craft Wondrous Item; aura of fury; Haste, Heroism, Magic Fang, Greater'), (8, 'tendrils in bonded manifestation'),
                   (9, 'Phantom Fortification; phantom: lightning reflexes; incorporeal flight'), (10, 'fused consciousness; Black Tentacles, Freedom of Movement'),
                   (11, 'Spell Focus (necromancy); phantom: improved critical (slam)'), (12, 'greater spiritual interference; ferocious mien'),
                   (13, 'Quicken Spell; Teleport, Breath of Life'), (14, 'spiritual bond; phantom: combat reflexes'),
                   (15, 'Lightning Reflexes; phantom DR 15/magic'), (16, 'Heroism, Greater, Heal'),
                   (17, 'Greater Spell Focus (necromancy); dual bond, furious wail; phantom: iron will'), (18, 'frightful presence with ferocious mien'),
                   (19, 'Persistent Spell; phantom: lunge'), (20, 'potent phantom (second focus: zeal, for its aura)')],
           items=[('[[Amulet of Mighty Fists]]', 'for the phantom: both slams'), ('[[Headband of Inspired Wisdom]]', 'DCs and slots'),
                  ('[[Cloak of Resistance]]', 'your saves'), ('Wand of [[Cure Light Wounds]]', 'the phantom never heals on its own')],
           weak=['Aura of fury gives foes +2 on melee attacks too, and costs everyone in it 2 AC.',
                 'A minute to manifest: in an ambush you fight with bonded manifestation until you can call it.',
                 f'Ferocious mien makes the phantom Large; the Large slam damage step is not in the reference files (unverified: Ask Your GM #{ask["size"]}).'],
           eitr=PHANTOM_EITR + f' The anger focus\'s bonus Power Attack becomes Powerful Maneuvers (ASK YOUR GM #{ask["eitr"]}).',
           classes=[['Spiritualist', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Guardian Spirit', rating=4, tags=['phantom', 'tank', 'support'],
           pitch='A [[Dedication]] phantom that never leaves your side: dutiful strike punishes anyone who attacks you, defending aura (7th) gives '
                 'allies within 10 ft. +2 AC, CMD and saves, and with greater spiritual interference (12th) the party stands in a fortress of '
                 'stacked shield, deflection and save bonuses. You cast protection and cures from the middle.',
           online='4th (spiritual interference); strong at 7th (defending aura) and 12th (greater spiritual interference).',
           round='Keep the party within 10 ft. of the phantom and the phantom within reach of you. Swift: its aura. It takes attacks of '
                 'opportunity with Combat Reflexes and Bodyguard; you cast [[Haste]], [[Freedom of Movement]] or cures.',
           build=[('Race', '[[Dwarf]]: Con and Wis, and a bigger ectoplasmic shield as favored class.'),
                  ('Scores', 'Str 10, Dex 14, Con 16 (14 + 2), Int 10, Wis 20 (18 + 2), Cha 6 (8 – 2).'),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Dedication]]: Iron Will for you while it is in your mind. Emotional Conduit adds spiritual weapon, cure serious wounds, spell immunity and greater heroism.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Emotional Conduit]], [[Toughness]], [[Extend Spell]], [[Focused Phantom]], [[Phantom Fortification]], [[Quicken Spell]], '
                            '[[Dodge]], [[Lightning Reflexes]], [[Spell Focus]] (enchantment), [[Improved Initiative]].'),
                  ('Phantom feats', 'weapon finesse, combat reflexes, bodyguard, in harm\'s way, toughness, improved natural attack (slam), dodge, lightning reflexes.'),
                  ('Spells known', '[[Shield]], [[Cure Light Wounds]], [[Protection from Arrows]], [[Life Pact]], [[Haste]], [[Displacement]], '
                                   '[[Death Ward]], [[Freedom of Movement]], [[Break Enchantment]], [[Breath of Life]], [[Heal]].')],
           levels=[(1, 'Emotional Conduit; phantom: weapon finesse; Shield, Cure Light Wounds'), (2, 'bonded senses'),
                   (3, 'Toughness; phantom: combat reflexes; bonded manifestation'), (4, 'spiritual interference; Protection from Arrows, Life Pact'),
                   (5, 'Focused Phantom'), (6, 'phantom recall; phantom: bodyguard'), (7, 'Extend Spell; defending aura; Haste, Displacement'),
                   (8, 'tendrils in bonded manifestation'), (9, 'Phantom Fortification; phantom: in harm\'s way'),
                   (10, 'fused consciousness; Death Ward, Freedom of Movement'), (11, 'Quicken Spell; phantom: toughness'),
                   (12, 'greater spiritual interference; devoted servant'), (13, 'Dodge; Break Enchantment, Breath of Life'),
                   (14, 'spiritual bond; phantom: improved natural attack (slam)'), (15, 'Lightning Reflexes'), (16, 'Heal'),
                   (17, 'Spell Focus (enchantment); steadfast devotion; phantom: dodge'), (18, 'phantom recall 4/day'),
                   (19, 'Improved Initiative; phantom: lightning reflexes'), (20, 'potent phantom (second focus: suffering)')],
           items=[('[[Ring of Protection]]', 'yours; its deflection stacks with nothing from the aura'), ('[[Amulet of Mighty Fists]]', 'for the phantom'),
                  ('[[Cloak of Resistance]]', 'your saves'), ('[[Headband of Inspired Wisdom]]', 'DCs and slots')],
           weak=['Little damage: the phantom protects more than it kills.', 'Every bonus needs the party bunched within 10 ft.: area spells punish that.'],
           eitr='Weapon Finesse is gone (natural attacks are always finesse): the phantom takes Combat Reflexes at 1st and Bodyguard at 3rd.',
           classes=[['Spiritualist', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Hateful Stalker', rating=4, tags=['phantom', 'striker', 'finesse'],
           pitch='A [[Hatred]] phantom marks one foe a round (swift action from 7th) for +2 attack and +1/2 its Hit Dice on damage, fights with '
                 'Dexterity through its free Weapon Finesse, and adds sneak attack +3d6 (+5d6 at 18th) against that foe from 12th. At 17th the '
                 'whole party gets +2 attack and +4 damage against its target. Your [[Invisibility, Greater|greater invisibility]] turns it into an '
                 'assassin.',
           online='1st (hated target); strong at 7th (swift hated target, haste) and 12th (sneak attack).',
           round='Phantom: mark the target (swift from 7th), full attack. You: [[Haste]], then [[Invisibility, Greater|greater invisibility]] on the '
                 'phantom (10th) so every slam gets sneak attack. Your control spells keep other foes away from it.',
           build=[('Race', '[[Human]]: a bonus feat, and +1 hit point to the phantom.'),
                  ('Scores', MASTER),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Hatred]]. Emotional Conduit adds murderous command, disfiguring touch, bestow curse, debilitating portent, foster hatred and phantasmal revenge.'),
                  ('Traits', '[[Reactionary]], [[Seeker]].'),
                  ('Feats', '[[Emotional Conduit]], [[Improved Initiative]], [[Toughness]], [[Extend Spell]], [[Vigilant Phantom]], [[Phantom Fortification]], '
                            '[[Spell Focus]] and [[Greater Spell Focus]] (necromancy), [[Quicken Spell]], [[Lightning Reflexes]], [[Persistent Spell]].'),
                  ('Phantom feats', 'Weapon Finesse (free), weapon focus (slam), dodge, improved natural attack (slam), combat reflexes, improved critical (slam), toughness, improved initiative.'),
                  ('Spells known', '[[Mage Armor]], [[Doom]], [[Invisibility]], [[Blur]], [[Haste]], [[Magic Fang, Greater|greater magic fang]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Dimension Door]], [[Dominate Person]], [[Teleport]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Emotional Conduit, Improved Initiative (human); phantom: weapon focus (slam); Mage Armor, Doom'), (2, 'bonded senses'),
                   (3, 'Toughness; phantom: dodge; bonded manifestation'), (4, 'spiritual interference; Invisibility, Blur'), (5, 'Extend Spell'),
                   (6, 'phantom recall; phantom: improved natural attack (slam)'), (7, 'Vigilant Phantom; hated target as a swift action, hateful aura; Haste, Magic Fang, Greater'),
                   (8, 'tendrils in bonded manifestation'), (9, 'Phantom Fortification; phantom: combat reflexes'),
                   (10, 'fused consciousness; Invisibility, Greater, Dimension Door'), (11, 'Spell Focus (necromancy); phantom: improved critical (slam)'),
                   (12, 'greater spiritual interference; sneak attack +3d6 against its hated target'), (13, 'Quicken Spell; Dominate Person, Teleport'),
                   (14, 'spiritual bond; phantom: toughness'), (15, 'Lightning Reflexes'), (16, 'Heroism, Greater'),
                   (17, 'Greater Spell Focus (necromancy); shared hatred; phantom: improved initiative'), (18, 'sneak attack +5d6'),
                   (19, 'Persistent Spell'), (20, 'potent phantom (second focus: zeal)')],
           items=[('[[Amulet of Mighty Fists]]', 'for the phantom'), ('[[Belt of Physical Might]]', 'for the phantom (Dex and Con)'),
                  ('[[Headband of Inspired Wisdom]]', 'DCs'), ('Wand of [[Cure Light Wounds]]', 'phantom healing')],
           weak=['Before 7th, marking costs the phantom a move action and –2 against everyone else.', 'Hated target needs ectoplasmic form (until 17th).'],
           eitr=PHANTOM_EITR + f' The hatred focus\'s bonus Weapon Finesse becomes Agile Combatant (ASK YOUR GM #{ask["eitr"]}).',
           classes=[['Spiritualist', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Zeal Captain', rating=5, tags=['phantom', 'support', 'party'],
           pitch='A [[Zeal]] phantom fights beside the martials with 19-20/×3 slams while its determination aura (7th) gives every ally within '
                 '20 ft. +2 on attack rolls and saves. You add [[Haste]] and [[Heroism]], and Emotional Conduit gives you freedom of movement and '
                 'greater heroism free. At 12th the phantom stays out while you sleep.',
           online='1st (ruthless slams); strong at 7th (determination aura, haste) and 12th (greater spiritual interference).',
           round='Swift: the aura. The phantom flanks with the party\'s melee; you cast [[Haste]] on round 1, then control or cures. Keep the aura '
                 'over the most allies: in incorporeal form it works too, and most attacks miss the phantom.',
           build=[('Race', '[[Half-Orc]]: a flexible +2 and +1 phantom hit point a level.'),
                  ('Scores', MASTER),
                  ('Archetype', 'None (or [[Fractured Mind]] for bless and spiritual weapon spell-like abilities on Charisma).'),
                  ('Focus', '[[Zeal]]. Emotional Conduit adds delusional pride, false life, heroism, freedom of movement, joyful rapture and greater heroism.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', '[[Emotional Conduit]], [[Toughness]], [[Extend Spell]], [[Craft Wondrous Item]], [[Phantom Fortification]], [[Quicken Spell]], '
                            '[[Improved Initiative]], [[Lightning Reflexes]], [[Spell Focus]] (enchantment), [[Persistent Spell]].'),
                  ('Phantom feats', 'weapon finesse, weapon focus (slam), improved natural attack (slam), combat reflexes, toughness, dodge, improved initiative, lunge.'),
                  ('Spells known', '[[Remove Fear]], [[Shield]], [[Aid]], [[Restoration, Lesser|lesser restoration]], [[Haste]], [[Slow]], '
                                   '[[Magic Fang, Greater|greater magic fang]], [[Black Tentacles]], [[Dimension Door]], [[Teleport]], [[Heal]].')],
           levels=[(1, 'Emotional Conduit; phantom: weapon finesse; Remove Fear, Shield'), (2, 'bonded senses'),
                   (3, 'Toughness; phantom: weapon focus (slam); bonded manifestation'), (4, 'spiritual interference; Aid, Restoration, Lesser'),
                   (5, 'Extend Spell'), (6, 'phantom recall; phantom: improved natural attack (slam)'),
                   (7, 'Craft Wondrous Item; determination aura; Haste, Slow, Magic Fang, Greater'), (8, 'tendrils in bonded manifestation'),
                   (9, 'Phantom Fortification; phantom: combat reflexes'), (10, 'fused consciousness; Black Tentacles, Dimension Door'),
                   (11, 'Quicken Spell; slams ×3; phantom: toughness'), (12, 'greater spiritual interference; steadfast servant'),
                   (13, 'Improved Initiative; Teleport'), (14, 'spiritual bond; phantom: dodge'), (15, 'Lightning Reflexes'), (16, 'Heal'),
                   (17, 'Spell Focus (enchantment); zeal\'s resolve, dual bond; phantom: improved initiative'), (18, 'phantom recall 4/day'),
                   (19, 'Persistent Spell; phantom: lunge'), (20, 'potent phantom (second focus: dedication)')],
           items=[('[[Amulet of Mighty Fists]]', 'for the phantom'), ('[[Headband of Inspired Wisdom]]', 'DCs'),
                  ('[[Rod of Metamagic, Extend]]', 'greater magic fang and heroism all day'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Ruthless combatant doesn\'t stack with Improved Critical.', 'The aura helps only allies within 20 ft. of the phantom.'],
           eitr=PHANTOM_EITR, classes=[['Spiritualist', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Bonded Reaper', rating=4, tags=['bonded', 'melee', 'scythe'],
           pitch='The phantom stays inside and you fight. Ectoplasmic bonded manifestation (swift) gives a +4 shield bonus from 3rd, a tendril attack '
                 'with the phantom\'s attack bonus and slam dice every round from 8th, and a +6 armor bonus at 13th that replaces your armor. You '
                 'swing a scythe (2d4, ×4) with Power Attack, and keep shared consciousness for +4 to +8 against mind control.',
           online='3rd (Power Attack and the +4 shield); strong at 8th (tendril attacks) and 13th (+6 armor, drop your armor).',
           round='Swift: bonded manifestation (a round of 3 + level a day; 37 rounds from 17th). Full attack with the scythe; from 8th, a tendril '
                 'attack as a swift action on later rounds, or cast a spell (standard) and attack with the tendrils (swift). At 18th, a full-round '
                 'tendril sweep against everyone in reach.',
           build=[('Race', '[[Human]]: a bonus feat, and +1 skill rank or hit point as favored class.'),
                  ('Scores', MELEE),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Anger]]: the tendrils use the phantom\'s bigger slam dice. Skill Focus (Intimidate, Survival) while it is in your mind.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Emotional Conduit]], [[Armor Proficiency, Medium]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (scythe), '
                            '[[Toughness]], [[Improved Critical]] (scythe), [[Lunge]], [[Iron Will]], [[Step Up]], [[Lightning Reflexes]].'),
                  ('Phantom feats', 'For the days it fights: weapon focus (slam), combat reflexes, improved natural attack (slam), toughness.'),
                  ('Spells known', '[[Cure Light Wounds]], [[Anticipate Peril]], [[Blur]], [[False Life]], [[Haste]], [[Heroism]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Freedom of Movement]], [[Teleport]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Emotional Conduit, Armor Proficiency, Medium (human); scythe; Cure Light Wounds, Anticipate Peril'), (2, 'bonded senses'),
                   (3, 'Power Attack; bonded manifestation (+4 shield)'), (4, 'spiritual interference (phantom days); Blur, False Life'),
                   (5, 'Furious Focus'), (6, 'phantom recall (into your mind, with bonded manifestation)'), (7, 'Weapon Focus (scythe); Haste, Heroism'),
                   (8, 'tendril attacks'), (9, 'Toughness'), (10, 'fused consciousness; Invisibility, Greater, Freedom of Movement'),
                   (11, 'Improved Critical (scythe)'), (12, 'greater spiritual interference; +8 against mind-affecting effects'),
                   (13, 'Lunge; +6 armor bonus (drop your armor); Teleport'), (14, 'spiritual bond'), (15, 'Iron Will'),
                   (16, 'Heroism, Greater'), (17, 'Step Up; dual bond'), (18, 'tendril sweep'), (19, 'Lightning Reflexes'),
                   (20, 'Perfect Body, Flawless Mind (Str and Wis)')],
           items=[('Breastplate, then nothing at 13th', 'the +6 armor bonus replaces it'), ('+1 scythe', 'your weapon'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Inspired Wisdom]]', 'spells')],
           weak=['3/4 BAB and Wis 15: a melee spiritualist hits like a cleric, not a fighter.', 'Bonded manifestation rounds run out in long days before 17th.'],
           eitr=MELEE_EITR, classes=[['Spiritualist', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Ghost Hunter', rating=3, tags=['archetype', 'undead', 'melee'],
           pitch='An [[Usher of Lost Souls]] who hunts undead and haunts: positive energy channel as a cleric of your level (only to harm undead), '
                 'a phantom that damages haunts, ghost touch on your scythe from incorporeal bonded manifestation (8th), and [[Purge Spirit]] and '
                 'calm spirit for incorporeal foes. A [[Suffering]] phantom\'s numbing aura adds +4 against curse, disease, evil, fear and poison effects.',
           online='1st (channel against undead); strong at 8th (ghost touch strikes) and 13th (invisibility in bonded manifestation).',
           round='Against a mob of undead: channel. Against a ghost: incorporeal bonded manifestation and a ghost touch scythe, or send the '
                 'incorporeal phantom to slam it. Against a haunt: the phantom attacks the haunt directly.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 14, Dex 12, Con 14, Int 10, Wis 18 (16 + 2), Cha 13.'),
                  ('Archetype', '[[Usher of Lost Souls]]: etheric channel, spirit senses (2nd), disrupting phantom (4th), locate haunts (9th), disruptive influence (14th).'),
                  ('Focus', '[[Suffering]]. Emotional Conduit has no suffering list, so the path takes other feats.'),
                  ('Traits', '[[Spiritual Attachment]], [[Reactionary]].'),
                  ('Feats', '[[Extra Channel]], [[Improved Channel]], [[Power Attack]], [[Ectoplasmic Spell]], [[Weapon Focus]] (scythe), [[Improved Critical]] '
                            '(scythe), [[Quicken Spell]], [[Toughness]], [[Lightning Reflexes]], [[Iron Will]].'),
                  ('Phantom feats', 'weapon finesse, combat reflexes, bodyguard, toughness, improved natural attack (slam), dodge.'),
                  ('Spells known', '[[Protection from Evil]], [[Cure Light Wounds]], [[Purge Spirit]], [[Restoration, Lesser|lesser restoration]], '
                                   '[[Spirit-Bound Blade]], [[Haste]], [[Death Ward]], [[Anti-Incorporeal Shell]], [[Breath of Life]], [[Wall of Ectoplasm]], [[Heal]], [[Ectoplasmic Eruption]].')],
           levels=[(1, 'Extra Channel, Improved Channel (human); etheric channel; phantom: weapon finesse; Protection from Evil, Cure Light Wounds'),
                   (2, 'spirit senses'), (3, 'Power Attack; bonded manifestation; phantom: combat reflexes'), (4, 'disrupting phantom; Purge Spirit, Restoration, Lesser'),
                   (5, 'Ectoplasmic Spell'), (6, 'phantom recall; phantom: bodyguard'), (7, 'Weapon Focus (scythe); numbing aura; Spirit-Bound Blade, Haste'),
                   (8, 'ghost touch strikes (incorporeal bonded manifestation)'), (9, 'Toughness; locate haunts; phantom: toughness'),
                   (10, 'fused consciousness; Death Ward, Anti-Incorporeal Shell'), (11, 'Improved Critical (scythe); phantom: improved natural attack (slam)'),
                   (12, 'suffer in stead'), (13, 'Quicken Spell; invisibility in bonded manifestation; Breath of Life, Wall of Ectoplasm'),
                   (14, 'disruptive influence; phantom: dodge'), (15, 'Lightning Reflexes'), (16, 'Heal, Ectoplasmic Eruption'),
                   (17, 'Iron Will; willing martyr, dual bond'), (18, 'incorporeal and flying in bonded manifestation'), (19, 'Weapon Focus (light crossbow)'),
                   (20, 'Empowered consciousness')],
           items=[('+1 ghost touch scythe', 'until 8th'), ('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Cloak of Resistance]]', 'saves'),
                  ('Holy water and wands of [[Cure Light Wounds]]', 'undead and phantom')],
           weak=['Channel harms only undead and haunts: no healing.', 'Outside an undead campaign, you gave up spiritual interference for little.'],
           eitr='Power Attack is gone (Risky Strike is free at BAB +1): take Combat Reflexes at 3rd. Weapon Finesse is gone for the phantom.',
           classes=[['Spiritualist', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Dread Weaver', rating=4, tags=['phantom', 'control', 'caster'],
           pitch='A [[Despair]] phantom walks into the enemy line and its aura (7th) gives every foe within 10 ft. –2 on all saves. Then you cast: '
                 'necromancy and fear with [[Spell Focus]] and [[Greater Spell Focus]], [[Phantasmal Killer]], [[Confusion]], [[Feeblemind]], '
                 '[[Eyebite]]. At 12th the phantom adds crushing despair three times a day, and its slams punish shaken foes.',
           online='7th (aura of despair); strong at 10th (4th-level spells) and 12th (despairing shout).',
           round='Phantom: walk into the cluster (incorporeal if they hit hard), aura on (swift), slam the weakest. You: the save-or-suck spell of the '
                 'round against the foes in its aura. [[Doom]] and [[Scare]] early feed its power from despair.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 12, Wis 20 (18 + 2), Cha 8.'),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Despair]]. Emotional Conduit adds touch of gracelessness, death knell, ray of exhaustion, crushing despair, suffocation and eyebite.'),
                  ('Traits', '[[Magical Lineage]] ([[Phantasmal Killer]]), [[Focused Mind]].'),
                  ('Feats', '[[Emotional Conduit]], [[Spell Focus]] and [[Greater Spell Focus]] (necromancy), [[Toughness]], [[Persistent Spell]], '
                            '[[Phantom Fortification]], [[Quicken Spell]], [[Spell Penetration]], [[Improved Initiative]], [[Lightning Reflexes]], [[Logical Spell]].'),
                  ('Phantom feats', 'weapon finesse, weapon focus (slam), dazzling display, toughness, improved natural attack (slam), combat reflexes, improved initiative, dodge.'),
                  ('Spells known', '[[Doom]], [[Cause Fear]], [[Scare]], [[Inflict Pain]], [[Slow]], [[Bestow Curse]], [[Phantasmal Killer]], [[Fear]], '
                                   '[[Confusion]], [[Mind Fog]], [[Feeblemind]], [[Waves of Fatigue]], [[Circle of Death]], [[Banshee Blast]].')],
           levels=[(1, 'Emotional Conduit, Spell Focus (necromancy) (human); phantom: weapon finesse; Doom, Cause Fear'), (2, 'bonded senses'),
                   (3, 'Toughness; phantom: weapon focus (slam); bonded manifestation'), (4, 'spiritual interference; Scare, Inflict Pain'),
                   (5, 'Greater Spell Focus (necromancy)'), (6, 'phantom recall; phantom: dazzling display'),
                   (7, 'Persistent Spell; aura of despair; Slow, Bestow Curse'), (8, 'tendrils in bonded manifestation'),
                   (9, 'Phantom Fortification; phantom: toughness'), (10, 'fused consciousness; Phantasmal Killer, Fear, Confusion'),
                   (11, 'Quicken Spell; phantom: improved natural attack (slam)'), (12, 'despairing shout; greater spiritual interference'),
                   (13, 'Spell Penetration; Mind Fog, Feeblemind, Waves of Fatigue'), (14, 'spiritual bond; phantom: combat reflexes'),
                   (15, 'Improved Initiative'), (16, 'Circle of Death, Banshee Blast'), (17, 'Lightning Reflexes; inescapable despair; phantom: improved initiative'),
                   (18, 'phantom recall 4/day'), (19, 'Logical Spell; phantom: dodge'), (20, 'potent phantom (second focus: fear)')],
           items=[('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Rod of Metamagic, Extend]]', 'or a persistent rod for key spells'),
                  ('[[Amulet of Mighty Fists]]', 'for the phantom'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Mind-affecting and fear-immune foes (undead, constructs) shrug off much of it.', 'The aura is only 10 ft.: the phantom must stand among foes.'],
           eitr='Weapon Finesse is gone (natural attacks are always finesse): the phantom takes Toughness at 1st.',
           classes=[['Spiritualist', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Kind Ghost', rating=4, tags=['phantom', 'healer', 'support'],
           pitch='The party healer with a second pair of hands: a [[Kindness]] phantom grants an ally an extra attack each time its opening strike '
                 'hits, lays on hands from 7th (a swift action on you), and aids another as a move action at 12th. You carry every cure to '
                 '[[Heal]], plus [[Restoration]], [[Breath of Life]] and [[Raise Dead]], and the phantom delivers your touch cures 30 ft. away.',
           online='1st (cures and opening strike); strong at 7th (lay on hands) and 13th (breath of life).',
           round='Phantom: opening strike next to the party\'s best melee (it gets an immediate attack). You: cure, buff or control; deliver a cure '
                 'through the phantom as an immediate action. Out of combat: the phantom\'s lay on hands and your wands.',
           build=[('Race', '[[Aasimar]]: Wisdom and Charisma, darkvision.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 20 (18 + 2), Cha 12 (10 + 2).'),
                  ('Archetype', 'None.'),
                  ('Focus', '[[Kindness]]. Emotional Conduit adds charm person, blessing of courage and life, good hope, mass charm person, waves of ecstasy and sympathy.'),
                  ('Traits', '[[Indomitable Faith]], [[Reactionary]].'),
                  ('Feats', '[[Emotional Conduit]], [[Extend Spell]], [[Craft Wand]], [[Quicken Spell]], [[Toughness]], [[Improved Initiative]], '
                            '[[Lightning Reflexes]], [[Vigilant Phantom]], [[Persistent Spell]], [[Dodge]].'),
                  ('Phantom feats', 'weapon finesse, combat reflexes, bodyguard, toughness, improved natural attack (slam), dodge, in harm\'s way, iron will.'),
                  ('Spells known', '[[Cure Light Wounds]], [[Remove Fear]], [[Cure Moderate Wounds]], [[Restoration, Lesser|lesser restoration]], '
                                   '[[Cure Serious Wounds]], [[Haste]], [[Remove Disease]], [[Restoration]], [[Death Ward]], [[Cure Critical Wounds]], '
                                   '[[Breath of Life]], [[Raise Dead]], [[Break Enchantment]], [[Heal]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Emotional Conduit; opening strike; phantom: weapon finesse; Cure Light Wounds, Remove Fear'), (2, 'bonded senses'),
                   (3, 'Extend Spell; deliver touch spells; phantom: combat reflexes'), (4, 'spiritual interference; Cure Moderate Wounds, Restoration, Lesser'),
                   (5, 'Craft Wand'), (6, 'phantom recall; phantom: bodyguard'), (7, 'Quicken Spell; etheric healing; Cure Serious Wounds, Haste, Remove Disease'),
                   (8, 'tendrils in bonded manifestation'), (9, 'Toughness; phantom: toughness'),
                   (10, 'fused consciousness; Restoration, Death Ward, Cure Critical Wounds'), (11, 'Improved Initiative; phantom: improved natural attack (slam)'),
                   (12, 'expanded aid; greater spiritual interference'), (13, 'Lightning Reflexes; Breath of Life, Raise Dead, Break Enchantment'),
                   (14, 'spiritual bond; phantom: dodge'), (15, 'Vigilant Phantom'), (16, 'Heal, Heroism, Greater'),
                   (17, 'Persistent Spell; exceptional aid; phantom: in harm\'s way'), (18, 'phantom recall 4/day'), (19, 'Dodge; phantom: iron will'),
                   (20, 'Deep Magics')],
           items=[('Wands of [[Cure Light Wounds]] and [[Cure Moderate Wounds]]', 'crafted at half price'), ('[[Headband of Inspired Wisdom]]', 'slots'),
                  ('[[Runestone of Power]]', 'an extra cure'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['Little damage of your own.', 'No mass cures or channel: one target at a time.'],
           eitr='Weapon Finesse is gone (natural attacks are always finesse): the phantom takes Toughness at 1st.',
           classes=[['Spiritualist', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Spectral Swordsman', rating=4, tags=['archetype', 'melee', 'gish'],
           pitch='A [[Phantom Blade]]: no phantom, but a sentient ectoplasmic longsword that gains +1 to +5, ghost touch and energy properties from an '
                 'ectoplasmic pool, magus spell combat and spellstrike, martial weapons and medium armor, and four bonus combat feats with your level '
                 'as BAB. Touch spells from the spiritualist list ride your sword: [[Chill Touch]], [[Ghoul Touch]], [[Vampiric Touch]], [[Slay Living]], [[Harm]].',
           online='2nd (spellstrike); strong at 5th (ectoplasmic pool) and 8th (Improved Critical as a bonus feat).',
           round='Spell combat: a full attack with the blade and a touch spell delivered through it (spellstrike). Swift: an ectoplasmic pool property '
                 '(flaming, keen, later speed). Center yourself with etheric focus (swift at 4th, free at 12th) so thought components don\'t break your concentration.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', MELEE),
                  ('Archetype', '[[Phantom Blade]]: phantom weapon, spell combat, spellstrike (2nd), spirit of war (3rd, 8th, 13th, 18th), etheric focus (4th).'),
                  ('Focus', 'None: the phantom blade has no phantom.'),
                  ('Traits', '[[Focused Mind]], [[Reactionary]].'),
                  ('Feats', '[[Improved Initiative]], [[Toughness]], [[Power Attack]], [[Great Fortitude]], [[Combat Casting]], [[Lightning Reflexes]], '
                            '[[Quicken Spell]], [[Combat Reflexes]], [[Step Up]], [[Dodge]]; spirit of war: [[Weapon Focus]], [[Improved Critical]], [[Lunge]], [[Greater Weapon Focus]].'),
                  ('Spells known', '[[Shield]], [[Chill Touch]], [[Ghoul Touch]], [[Blur]], [[Vampiric Touch]], [[Haste]], [[Invisibility, Greater|greater '
                                   'invisibility]], [[Dimension Door]], [[Slay Living]], [[Teleport]], [[Harm]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Improved Initiative, Toughness (human); phantom weapon (longsword), spell combat; Shield, Chill Touch'), (2, 'spellstrike'),
                   (3, 'Power Attack; spirit of war: Weapon Focus (bonus: longsword); quick manifest'), (4, 'etheric focus; Ghoul Touch, Blur'),
                   (5, 'Great Fortitude; ectoplasmic pool'), (7, 'Combat Casting; reshape; Vampiric Touch, Haste'),
                   (8, 'spirit of war: Improved Critical (bonus: longsword)'), (9, 'Lightning Reflexes; phantom tether'),
                   (10, 'Invisibility, Greater, Dimension Door'), (11, 'Quicken Spell; burst properties'), (12, 'center yourself as a free action'),
                   (13, 'Combat Reflexes; spirit of war: Lunge (bonus); Slay Living, Teleport'), (15, 'Step Up; speed property'),
                   (16, 'Harm, Heroism, Greater'), (17, 'Dodge; etheric strikes'), (18, 'spirit of war: Greater Weapon Focus (bonus: longsword)'),
                   (19, 'soul eater'), (20, 'Perfect Body, Flawless Mind (the phantom blade traded the capstone away, so ASK YOUR GM)')],
           items=[('Mithral breastplate', 'medium armor'), ('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Inspired Wisdom]]', 'spells'),
                  ('[[Cloak of Resistance]]', 'saves')],
           weak=['The weapon has an ego: a black blade can resist you (ASK YOUR GM).', 'Few touch spells per level on the spiritualist list.'],
           eitr='Power Attack is gone (Risky Strike is free at BAB +1): take Combat Reflexes at 3rd. Harbored-weapon Improved Unarmed Strike becomes '
                'Unarmed Combatant, and "all martial weapons" needs a weapon-group ruling (ASK YOUR GM).',
           ask=[ask['blade']], classes=[['Spiritualist', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Ecstatic', rating=3, tags=['archetype', 'melee', 'rage'],
           pitch='An [[Exciter]] and [[Fractured Mind]]: the phantom merges into you, rapture works like bloodrage, and you cast from Charisma with '
                 'anger spell-like abilities (enlarge person, rage, longstrider, shout). Excitation borrows the anger focus\'s strength focus and '
                 'powerful strike for your tendrils, its aura of fury surrounds you from 7th, and rage powers arrive at 10th, 14th and 18th.',
           online='3rd (rapture with Power Attack); strong at 8th (tendrils with powerful strike) and 10th (share rapture, rage power).',
           round='Before: buffs (you can\'t cast thought-component spells in rapture). Round 1: rapture, bonded manifestation (swift), close in. '
                 'Then scythe full attacks with tendril attacks; excitation (2 rounds of rapture) on the big round.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 16, Dex 12, Con 14, Int 10, Wis 8, Cha 18 (16 + 2).'),
                  ('Archetype', '[[Exciter]] (rapture, fast movement, excitation, perfect passion, rage powers) and [[Fractured Mind]] (Charisma casting, anger spell-like abilities).'),
                  ('Focus', '[[Anger]]. Emotional Conduit adds burst of adrenaline, rage, howling agony, telekinetic charge, vengeful outrage and transformation.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Emotional Conduit]], [[Armor Proficiency, Medium]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (scythe), '
                            '[[Toughness]], [[Improved Critical]] (scythe), [[Lunge]], [[Combat Reflexes]], [[Step Up]], [[Lightning Reflexes]].'),
                  ('Spells known', '[[Cure Light Wounds]], [[Anticipate Peril]], [[False Life]], [[Blur]], [[Haste]], [[Heroism]], [[Freedom of Movement]], '
                                   '[[Dimension Door]], [[Teleport]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Emotional Conduit, Armor Proficiency, Medium (human); rapture, fast movement; Cure Light Wounds, Anticipate Peril'),
                   (2, 'excitation'), (3, 'Power Attack; bonded manifestation'), (4, 'perfect passion; False Life, Blur'),
                   (5, 'Furious Focus; enlarge person (spell-like)'), (7, 'Weapon Focus (scythe); aura of fury centered on you; rage (spell-like); Haste, Heroism'),
                   (8, 'tendrils with powerful strike'), (9, 'Toughness; longstrider (spell-like)'),
                   (10, 'overwhelming excitement; rage power (powerful blow); Freedom of Movement, Dimension Door'), (11, 'Improved Critical (scythe)'),
                   (12, 'greater rapture'), (13, 'Lunge; +6 armor bonus; Teleport'), (14, 'rage power (knockback)'), (15, 'Combat Reflexes'),
                   (16, 'shout (spell-like); Heroism, Greater'), (17, 'Step Up; dual bond'), (18, 'rage power; tendril sweep'), (19, 'Lightning Reflexes'),
                   (20, 'Empowered consciousness')],
           items=[('Breastplate, then nothing at 13th', 'the +6 armor bonus'), ('+1 scythe', 'your weapon'),
                  ('[[Belt of Physical Might]]', 'Str and Con'), ('Headband of Alluring Charisma', 'spells and DCs')],
           weak=['In rapture you cast only emotion-component spells: buff first.', 'Wisdom 8: Will is a good save, but Perception and Sense Motive suffer.'],
           eitr=MELEE_EITR, ask=[ask['exciter'], ask['fractured']], classes=[['Spiritualist', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Shrine Keeper', rating=4, tags=['archetype', 'divine', 'caster'],
           pitch='An [[Onmyoji]]: divine spiritualist spells with an ofuda, a cleric spell added to your spells known at 4th and every 3 levels '
                 '(usable while the phantom is in your mind), and +2 to +5 on saves against fey, outsiders and incorporeal undead. A [[Jealousy]] '
                 'phantom guards you: foes it hits take –2 against anyone else, and its resentful aura (7th) staggers foes who ignore it.',
           online='4th (the first cleric spell); strong at 7th (prayer, resentful aura) and 10th (4th-level spells).',
           round='Planned fights: the phantom manifests and staggers the enemy line; you cast spiritualist spells. Ambushes: phantom in your mind, '
                 'cast your cleric picks ([[Haste]] and cures work either way).',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', MASTER),
                  ('Archetype', '[[Onmyoji]]: divine spellcasting, spiritual resistance, divine teachings.'),
                  ('Focus', '[[Jealousy]]. Emotional Conduit adds compel hostility, life pact, ectoplasmic snare, entrap spirit, dominate person and unwilling shield.'),
                  ('Traits', '[[Reactionary]], [[Indomitable Faith]].'),
                  ('Feats', '[[Emotional Conduit]], [[Improved Initiative]], [[Toughness]], [[Extend Spell]], [[Craft Wondrous Item]], [[Phantom Fortification]], '
                            '[[Quicken Spell]], [[Spell Focus]] and [[Greater Spell Focus]] (enchantment), [[Lightning Reflexes]], [[Persistent Spell]].'),
                  ('Phantom feats', 'weapon finesse, combat reflexes, bodyguard, toughness, improved natural attack (slam), in harm\'s way, dodge, improved initiative.'),
                  ('Spells known', '[[Shield]], [[Cure Light Wounds]], [[Restoration, Lesser|lesser restoration]], [[Blur]], [[Haste]], [[Slow]], '
                                   '[[Black Tentacles]], [[Freedom of Movement]], [[Teleport]], [[Breath of Life]], [[Heal]].')],
           levels=[(1, 'Emotional Conduit, Improved Initiative (human); phantom: weapon finesse; Shield, Cure Light Wounds'), (2, 'bonded senses'),
                   (3, 'Toughness; phantom: combat reflexes; bonded manifestation'), (4, 'divine teachings: shield other; Restoration, Lesser, Blur'),
                   (5, 'Extend Spell'), (6, 'phantom recall; spiritual resistance +3; phantom: bodyguard'),
                   (7, 'Craft Wondrous Item; divine teachings: prayer; resentful aura; Haste, Slow'), (8, 'tendrils in bonded manifestation'),
                   (9, 'Phantom Fortification; phantom: toughness'), (10, 'divine teachings: divine power; Black Tentacles, Freedom of Movement'),
                   (11, 'Quicken Spell; phantom: improved natural attack (slam)'), (12, 'retribution; spiritual resistance +4'),
                   (13, 'Spell Focus (enchantment); divine teachings: righteous might; Teleport, Breath of Life'), (14, 'spiritual bond; phantom: in harm\'s way'),
                   (15, 'Lightning Reflexes'), (16, 'divine teachings: blade barrier; Heal'), (17, 'Greater Spell Focus (enchantment); mine to take; phantom: dodge'),
                   (18, 'spiritual resistance +5'), (19, 'Persistent Spell; divine teachings: a 6th-level cleric spell; phantom: improved initiative'),
                   (20, 'potent phantom (second focus: dedication)')],
           items=[('Ofuda (a wooden or silver holy symbol\'s cost)', 'your divine focus'), ('[[Headband of Inspired Wisdom]]', 'DCs'),
                  ('[[Amulet of Mighty Fists]]', 'for the phantom'), ('[[Cloak of Resistance]]', 'saves')],
           weak=['No spiritual interference or shared consciousness bonus against mind control.', 'Cleric picks work only with the phantom in your mind.'],
           eitr='Weapon Finesse is gone (natural attacks are always finesse): the phantom takes Combat Reflexes at 1st.',
           ask=[ask['arcane']], classes=[['Spiritualist', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Shade Stalker', rating=3, tags=['archetype', 'stealth', 'scout'],
           pitch='A [[Shadow Caller]]: a shade lives in your shadow, giving +4 (+8 at 12th) Stealth and darkvision, darkness spells, shadow jumps from '
                 '6th, see in darkness at 9th, and from 10th 50% concealment and hide in plain sight. The shade fights next to you with Strength-'
                 'sapping slams and casts shadow conjuration or evocation from 12th.',
           online='6th (shadow jump); strong at 10th (umbral aura: concealment and hide in plain sight).',
           round='Scout ahead in darkness and shadow-jump past guards. In a fight, the shade stays adjacent (5 ft. farther per 5 levels): its slams and '
                 'umbral shroud protect you while you cast [[Invisibility, Greater|greater invisibility]], control or shadow spells.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 12, Wis 18 (16 + 2), Cha 8.'),
                  ('Archetype', '[[Shadow Caller]]: shadowcaster, shade, inhabit shadow, shadow bound, shadow jump (6th), see in darkness (9th), umbral aura (10th), living darkness (20th).'),
                  ('Focus', 'None: the shade is emotionless (Intimidate and Stealth, good Reflex and Will, Lightning Reflexes).'),
                  ('Traits', '[[Seeker]], [[Reactionary]].'),
                  ('Feats', '[[Skill Focus]] (Stealth), [[Improved Initiative]], [[Toughness]], [[Extend Spell]], [[Vigilant Phantom]], [[Phantom Fortification]], '
                            '[[Quicken Spell]], [[Lightning Reflexes]], [[Dodge]], [[Persistent Spell]], [[Spell Focus]] (illusion).'),
                  ('Phantom feats', 'weapon finesse, weapon focus (slam), dodge, toughness, improved natural attack (slam), combat reflexes, improved initiative, blind-fight.'),
                  ('Spells known', '[[Mage Armor]], [[Obscuring Mist]], [[Invisibility]], darkness (added), [[Haste]], deeper darkness (added), '
                                   '[[Invisibility, Greater|greater invisibility]], [[Shadow Step]], [[Shadow Conjuration]], [[Shadow Evocation]], [[Teleport]], [[Shadow Walk]], [[Mislead]].')],
           levels=[(1, 'Skill Focus (Stealth), Improved Initiative (human); shade, inhabit shadow; phantom: weapon finesse; Mage Armor, Obscuring Mist'),
                   (3, 'Toughness; bonded manifestation; phantom: weapon focus (slam)'), (4, 'spiritual interference; Invisibility, darkness'),
                   (5, 'Extend Spell'), (6, 'shadow jump; phantom: dodge'), (7, 'Vigilant Phantom; umbral shroud; Haste, deeper darkness'),
                   (9, 'Phantom Fortification; see in darkness; phantom: toughness'), (10, 'umbral aura; Invisibility, Greater, Shadow Step, Shadow Conjuration'),
                   (11, 'Quicken Spell; phantom: improved natural attack (slam)'), (12, 'shadow caster; +8 Stealth'), (13, 'Lightning Reflexes; Shadow Evocation, Teleport'),
                   (14, 'spiritual bond; phantom: combat reflexes'), (15, 'Dodge'), (16, 'Shadow Walk, Mislead'), (17, 'Persistent Spell; midnight shroud; phantom: improved initiative'),
                   (18, 'shadow caster up to 6th-level spells'), (19, 'Spell Focus (illusion); phantom: blind-fight'), (20, 'living darkness')],
           items=[('[[Cloak of Resistance]]', 'saves'), ('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Belt of Physical Might]]', 'Dex and Con'),
                  ('Mithral chain shirt', 'no check penalty on Stealth')],
           weak=['The shade must stay adjacent (15 ft. at 10th) unless both of you are in total darkness.', 'No shared consciousness: no Emotional '
                 'Conduit and no bonus against mind control.'],
           eitr='Weapon Finesse is gone (natural attacks are always finesse): the shade takes Toughness at 1st.',
           classes=[['Spiritualist', 20]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Ectoplasmic Lasher', rating=3, tags=['archetype', 'melee', 'reach', 'gish'],
           pitch='An [[Ectoplasmatist]]: no phantom, but ectoplasmic lashes that gain +1 to +5, 5 ft. of extra reach at 4th and 10 ft. at 8th, ghost '
                 'touch at 8th and spirit-bound blade properties at 12th and 16th. Spiritual combat (3rd) lets you attack with a one-handed lash '
                 'and cast a spell in the same round; ectoplasmic armor adds +4 (+6 at 12th).',
           online='3rd (spiritual combat); strong at 8th (15-ft. reach without provoking, ghost touch).',
           round='Spiritual combat: a full attack with the one-handed lash (1d8, 19-20) and a standard-action spell, often a touch spell delivered '
                 'through the lash. With Combat Reflexes and 15-ft. reach you control the space around you.',
           build=[('Race', '[[Human]]: a bonus feat.'),
                  ('Scores', MELEE),
                  ('Archetype', '[[Ectoplasmatist]]: ectoplasmic lash, spiritual combat (3rd), ectoplasmic armor (4th).'),
                  ('Focus', 'None until 12th: then one focus for the lashes\' spirit-bound blade property, a second at 16th.'),
                  ('Traits', '[[Focused Mind]], [[Reactionary]].'),
                  ('Feats', '[[Combat Reflexes]], [[Toughness]], [[Power Attack]], [[Weapon Focus]], [[Combat Casting]], [[Great Fortitude]], [[Improved Critical]], '
                            '[[Quicken Spell]], [[Step Up]], [[Lightning Reflexes]], [[Iron Will]].'),
                  ('Spells known', '[[Shield]], [[Chill Touch]], [[Ghoul Touch]], [[Blur]], [[Haste]], [[Vampiric Touch]], [[Invisibility, Greater|greater '
                                   'invisibility]], [[Black Tentacles]], [[Slay Living]], [[Teleport]], [[Harm]], [[Heroism, Greater|greater heroism]].')],
           levels=[(1, 'Combat Reflexes, Toughness (human); ectoplasmic lash; Shield, Chill Touch'), (2, 'lashes +1'), (3, 'Power Attack; spiritual combat'),
                   (4, 'reach +5 ft., ectoplasmic armor +4; Ghoul Touch, Blur'), (5, 'Weapon Focus (ectoplasmic lash)'), (6, 'lashes +2'),
                   (7, 'Combat Casting; Haste, Vampiric Touch'), (8, 'reach +10 ft., ghost touch'), (9, 'Great Fortitude'),
                   (10, 'lashes +3; Invisibility, Greater, Black Tentacles'), (11, 'Improved Critical (ectoplasmic lash)'), (12, 'first focus property, armor +6'),
                   (13, 'Quicken Spell; Slay Living, Teleport'), (14, 'lashes +4'), (15, 'Step Up'), (16, 'second focus property; Harm, Heroism, Greater'),
                   (17, 'Lightning Reflexes'), (18, 'lashes +5'), (19, 'Iron Will'), (20, 'Perfect Body, Flawless Mind (the archetype traded the capstone away, so ASK YOUR GM)')],
           items=[('[[Belt of Physical Might]]', 'Str and Con'), ('[[Headband of Inspired Wisdom]]', 'spells'), ('[[Cloak of Resistance]]', 'saves'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['No phantom, no shared consciousness, no Emotional Conduit.', 'Reach attacks provoke until 8th.'],
           eitr=MELEE_EITR, classes=[['Spiritualist', 20]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Many-Souled', rating=4, tags=['archetype', 'phantom', 'flexible'],
           pitch='A [[Plague Eater]] chooses the phantom\'s focus each night: [[Anger]] for a dungeon of brutes, [[Zeal]] when the party fights '
                 'together, [[Despair]] against casters with big saves, [[Kindness]] when someone is hurt. The phantom is a level behind, but you '
                 'gain disease immunity, remove sickness at will and remove disease three times a day.',
           online='1st (the right focus every day); strong at 7th (every aura on demand) and 12th (disease immunity).',
           round='As the path for the focus you chose today: the brute, the aura captain or the debuff partner. Pick phantom feats that work for '
                 'every focus (finesse, Weapon Focus, Toughness, Combat Reflexes).',
           build=[('Race', '[[Human]]: a bonus feat, and +1 hit point to the phantom.'),
                  ('Scores', MASTER),
                  ('Archetype', '[[Plague Eater]]: plague ward, spiritual inoculation (4th), remove sickness (5th), disfiguring touch (7th), remove disease '
                                '(9th), fused well-being (10th), greater spiritual inoculation (12th), withdraw affliction (16th).'),
                  ('Focus', 'Any, chosen each night. Skill Focus in one focus skill, fixed per focus.'),
                  ('Traits', '[[Reactionary]], [[Seeker]].'),
                  ('Feats', '[[Toughness]], [[Improved Initiative]], [[Extend Spell]], [[Craft Wand]], [[Craft Wondrous Item]], [[Phantom Fortification]], '
                            '[[Quicken Spell]], [[Spell Focus]] (necromancy), [[Lightning Reflexes]], [[Persistent Spell]], [[Dodge]].'),
                  ('Phantom feats', 'weapon finesse, weapon focus (slam), improved natural attack (slam), toughness, combat reflexes, dodge, improved initiative, iron will.'),
                  ('Spells known', '[[Cure Light Wounds]], [[Shield]], [[Restoration, Lesser|lesser restoration]], [[Blur]], [[Haste]], [[Heroism]], '
                                   '[[Magic Fang, Greater|greater magic fang]], [[Freedom of Movement]], [[Black Tentacles]], [[Teleport]], '
                                   '[[Break Enchantment]], [[Heal]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); plague ward; phantom: weapon finesse; Cure Light Wounds, Shield'),
                   (3, 'Extend Spell; bonded manifestation'), (4, 'spiritual inoculation; Restoration, Lesser, Blur'), (5, 'Craft Wand; remove sickness at will'),
                   (6, 'phantom recall; phantom: weapon focus (slam)'), (7, 'Craft Wondrous Item; disfiguring touch; Haste, Heroism, Magic Fang, Greater'),
                   (8, 'focus aura (the phantom is 7th level)'), (9, 'Phantom Fortification; remove disease 3/day; phantom: improved natural attack (slam)'),
                   (10, 'fused well-being; Freedom of Movement, Black Tentacles'), (11, 'Quicken Spell; phantom: toughness'),
                   (12, 'greater spiritual inoculation (immune to disease)'), (13, 'Spell Focus (necromancy); 12th-level focus power; Teleport, Break Enchantment'),
                   (14, 'spiritual bond; phantom: combat reflexes'), (15, 'Lightning Reflexes'), (16, 'withdraw affliction; Heal'),
                   (17, 'Persistent Spell; dual bond; phantom: dodge'), (18, '17th-level focus power'), (19, 'Dodge; phantom: improved initiative'),
                   (20, 'potent phantom')],
           items=[('[[Amulet of Mighty Fists]]', 'for the phantom'), ('[[Headband of Inspired Wisdom]]', 'DCs'), ('[[Cloak of Resistance]]', 'saves'),
                  ('Wand of [[Cure Light Wounds]]', 'phantom healing')],
           weak=['Every focus power arrives a level late (the aura at 8th).', 'Phantom feats are fixed: finesse is wasted on anger days.'],
           eitr=PHANTOM_EITR, ask=[ask['regional']], classes=[['Spiritualist', 20]])
