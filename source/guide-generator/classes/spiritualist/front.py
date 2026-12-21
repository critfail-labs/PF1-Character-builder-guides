"""Spiritualist tome: how to use, at a glance, abilities/races/traits, class features and capstones.

Race scores are from the race records in builder-ref; favored class bonuses are the spiritualist entries in the class text
(text/classes.json). Trait summaries are from text/traits.json. Every array below was checked against the 25-point costs used by
guidegen/checks.py.
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A spiritualist is a six-level spontaneous psychic caster who casts from Wisdom and shares her mind with a phantom: the spirit of someone who '
        'died with a strong emotion still burning. She can keep the phantom inside her consciousness (Skill Focus in two skills, +4 on saves '
        'against mind-affecting effects, and a once-a-day escape from a failed save), pull it partly into her own body (bonded manifestation: a '
        'shield, tendrils and armor, or a ghostly haze, ghost touch and invisibility), or call it out as a full d10-Hit-Die combatant with full BAB, '
        'two slams and the powers of its emotional focus. This tome is meant to be the one book you need to build any spiritualist: every class '
        'feature and capstone, the phantom level by level, every emotional focus and its powers, bonded manifestation, every archetype, rated '
        'spells from 0 to 6th, feats for you and for the phantom, multiclassing and prestige classes, gear and fourteen Build Paths.',
        'is the earliest spiritualist level at which a single-classed spiritualist can take or use the option; for spells, the level at which a '
        'spiritualist can cast that spell level (1st at 1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th, 6th at 16th). For phantom feats, '
        'the spiritualist level at which the phantom can take the feat.')


def glance(g):
    c = g.chapter('The Spiritualist at a Glance', 'Who should play one, how a spiritualist wins fights, and which role to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d8', '3/4', 'Fort, Will', '4 + Int', 'Spontaneous psychic, 0 to 6th', 'Wisdom']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A caster with a second body. The phantom fights, guards or harasses while you buff, heal and control with a six-level psychic '
                     'list that borrows from the cleric, wizard and psychic lists. Or the phantom stays inside and you fight yourself, wrapped in its '
                     'ectoplasm.'],
        ['**Chassis**', 'd8 Hit Die, 3/4 BAB, good Fortitude and Will, 4 + Int skills. Simple weapons, kukri, sap and scythe, light armor.'],
        ['**Key abilities**', 'Wisdom runs your spells. Constitution next (your hit points shield the phantom through etheric tether). Charisma '
                              'and Strength matter only for some archetypes and for melee in bonded manifestation.'],
        ['**Strengths**', 'Two bodies in a fight from 1st level. A phantom with full BAB and the best focus abilities (auras that buff allies or '
                          'weaken foes from 7th) stays relevant to 20th. Strong saves: good Fortitude and Will, +4 to +8 against mind-affecting '
                          'effects. A list with [[Haste]], [[Heroism]], cures, [[Dimension Door]], [[Black Tentacles]], [[Teleport]] and [[Heal]].'],
        ['**Weaknesses**', 'The phantom takes a minute to call, heals only by magic or Heal, and a banished phantom is gone for 24 hours. The '
                           'phantom shares your magic item slots. You get its in-mind benefits or its manifested body, rarely both, until 10th. '
                           'Perception isn\'t a class skill.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a spiritualist does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | Phantom master (striker) | An anger, zeal or hatred phantom with full BAB, two slams and buffs from you ([[Haste]], [[Magic Fang, Greater|greater magic fang]], [[Heroism]]) hits like a martial class while you cast. | ref=no
5 | Aura support and control | Every focus has an aura at 7th: +2 attack and saves for allies (zeal), +2 AC and saves (dedication), –2 saves for foes (despair), staggered foes (jealousy). Add the spiritualist list's control spells. | ref=no
4 | Tank and bodyguard | A dedication, jealousy or suffering phantom guards you and the party; spiritual interference adds +2 (later +4) shield AC and saves when you stand in its reach. | ref=no
4 | Healer | Cure spells to [[Heal]], [[Breath of Life]] and [[Restoration]], plus a kindness phantom\'s lay on hands. Not a cleric, but a real healer. | ref=no
4 | Bonded-manifestation melee | The phantom stays inside: a +4 shield bonus from 3rd, a free tendril attack from 8th, a +6 armor bonus at 13th, and a scythe. Or a Phantom Blade, Ectoplasmatist or Exciter. | ref=no
3 | Stealth and scouting | An incorporeal phantom flies through walls (bonded senses lets you see through it), or a Shadow Caller hides in plain sight. | ref=no
2 | Blaster | The list has few damage spells before [[Banshee Blast]] and [[Disintegrate]] at 6th. Let the phantom deal the damage. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Morning', 'Regain spells. If the phantom was banished, it is back in your mind after 24 hours, with half its hit points. Heal it (cure '
                    'spells, wands or the Heal skill in ectoplasmic form): it never heals on its own.'],
        ['Before trouble', 'The phantom needs a 1-minute ritual to fully manifest: call it before you open the dungeon door, not in round 1. '
                           'Then buff it: [[Magic Fang, Greater|greater magic fang]] lasts an hour per level.'],
        ['Round 1', 'Phantom: move in, start its aura (7th+, swift) and slam. You: [[Haste]], [[Heroism]] or a control spell. With the phantom in your '
                    'mind instead, bonded manifestation (swift) for a +4 shield bonus and fight.'],
        ['Round 2+', 'Phantom full attacks; you stay inside its reach for spiritual interference (4th+). If it is about to drop, etheric tether '
                     'lets you spend your hit points to keep it up, and phantom recall (6th+) pulls it back to your side.'],
        ['After the fight', 'Cure the phantom and yourself. A phantom you return to your mind keeps its damage until you heal it.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Wisdom first; then Constitution and Dexterity', key='abilities')
    c.bottom('Put 17 or 18 in Wisdom (20 after a +2 race): DCs, bonus spells and 6th-level spells (Wis 16). Constitution 14 for hit points you '
             'will spend on the phantom through etheric tether. Dexterity 14 for AC in light armor and Reflex, your poor save. A spiritualist who '
             'fights in bonded manifestation wants Strength 16 and Wisdom 15. The phantom\'s scores never depend on yours.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Wisdom**', 'Spell DCs and bonus spells; spells need Wis 10 + spell level. Heal, Sense Motive and Profession use it.'],
        ['4', '**Constitution**', 'Hit points and Fortitude. Etheric tether and spiritual bond trade your hit points for the phantom\'s.'],
        ['3', '**Dexterity**', 'AC in light armor, initiative and Reflex, your only poor save.'],
        ['2', '**Strength**', 'Only for a spiritualist who fights herself (scythe, kukri, Phantom Blade, Ectoplasmatist, Exciter). Tendrils use the phantom\'s attack bonus, not yours.'],
        ['2', '**Intelligence**', 'Only 4 + Int skills, and every Knowledge is a class skill.'],
        ['1', '**Charisma**', 'Bluff and Intimidate, and Use Magic Device. The Fractured Mind and Exciter use it; others can dump it.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Phantom master', '10', '14', '14', '10', '18', '8', 'Wis 20 after a +2 race. The default.'],
        ['Skilled caster', '8', '14', '14', '14', '17', '9', 'More skill ranks; Wis 19 after a +2 race.'],
        ['Bonded melee', '16', '14', '14', '10', '15', '8', 'Str 18 after a +2 race; Wis rises at 4th, 8th, 12th and 16th.'],
        ['Fractured Mind or Exciter', '14', '14', '14', '9', '8', '17', 'Charisma casting; Cha 19 after a +2 race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the spiritualist entries in the class text. The strongest are the tengu\'s 1/6 of a bonus feat for the '
        'phantom (three more phantom feats by 18th), the human and half-orc\'s +1 hit point for the phantom every level, and the dwarf\'s and '
        'elf\'s bigger ectoplasmic shield. A race with no spiritualist entry takes +1 hit point or +1 skill rank a level. A Small spiritualist may '
        f'have a Large phantom (Ask Your GM #{ask["size"]}).', 'small')
    c.rated('race', f'''
5 | Human | A flexible +2 for Wisdom and a bonus feat. Favored class: +1 skill rank or +1 hit point to the phantom (20 more phantom hit points by 20th). | abilities=+2 any
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1 hit point to the phantom. | abilities=+2 any
4 | Aasimar | Wisdom and Charisma, darkvision, a native outsider. No spiritualist favored class entry. | abilities=+2 Wis, +2 Cha
4 | Dwarf | Constitution and Wisdom, darkvision. Favored class: +1/6 to the ectoplasmic bonded manifestation shield (+3 by 18th), or +1/4 damage on the tendril slams. The bonded-melee race. Slow speed. | abilities=+2 Con, +2 Wis, –2 Cha
4 | Tengu | Dexterity and Wisdom. Favored class: the phantom gains 1/6 of a bonus feat (three more phantom feats by 18th). Con –2 hurts. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Half-Elf | A flexible +2, Skill Focus at 1st. Favored class: +1 skill rank to the phantom. | abilities=+2 any
3 | Duskwalker | Dexterity and Wisdom, darkvision, a native outsider. Favored class: +1 ft. phantom speed (only every fifth pick matters). | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Undine | Dexterity and Wisdom, darkvision. No spiritualist favored class entry. Pairs with the Drowned Channeler. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
3 | Samsaran | Intelligence and Wisdom, low-light vision. No spiritualist favored class entry. | abilities=+2 Int, +2 Wis, –2 Con; ask={ask["races"]}
3 | Oread | Strength and Wisdom, darkvision. A bonded-melee spiritualist with no favored class entry. | abilities=+2 Str, +2 Wis, –2 Cha; ask={ask["races"]}
3 | Changeling | Wisdom and Charisma, claws and darkvision. No spiritualist favored class entry. | abilities=+2 Wis, +2 Cha, –2 Con; ask={ask["races"]}
3 | Ratfolk | Dexterity and Intelligence, Small (a Large phantom). Favored class: +1/2 hit point and +1/2 skill rank to the phantom. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
3 | Gnome | Constitution and Charisma, Small (a Large phantom). Favored class: +1/6 to the spiritual interference shield bonus. | abilities=+2 Con, +2 Cha, –2 Str
2 | Halfling | Dexterity and Charisma, Small (a Large phantom). Favored class: +1/4 round an incorporeal phantom may stay out of sight. | abilities=+2 Dex, +2 Cha, –2 Str
2 | Elf | Dexterity and Intelligence. Favored class: +1/6 to the ectoplasmic bonded manifestation shield. | abilities=+2 Dex, +2 Int, –2 Con
2 | Shabti | Constitution and Charisma. Favored class: +1 ft. to the etheric tether limits. | abilities=+2 Con, +2 Cha; ask={ask["races"]}
2 | Kitsune | Dexterity and Charisma. Favored class: 1/6 of a Magical Tail feat. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
1 | Wayang | Wisdom –2. Favored class: as the halfling. | abilities=+2 Dex, +2 Int, –2 Wis; ask={ask["races"]}
''', extra='abilities')
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative: the round you act first is the round your phantom closes in. |
4 | Seeker | +1 Perception, and Perception becomes a class skill. Spiritualists lack it. |
3 | Focused Mind | +2 on concentration checks; thought components add 10 to the DC unless you center yourself. |
3 | Magical Lineage | One spell counts as 1 level lower for metamagic (an extended [[Heroism]] or [[Haste]]). |
3 | Indomitable Faith | +1 Will. |
3 | Deft Dodger | +1 Reflex, your poor save. |
3 | Fate's Favored | +1 to every luck bonus you get. Good with luck items and allies' spells. |
2 | Classically Schooled | +1 Spellcraft. |
2 | Spiritual Attachment | +4 to notice haunts, and +2 on social skills against a creature possessed by incorporeal undead. A haunted campaign trait. |
1 | Occult Bargain | A drawback: –1 concentration and a daily invocation, for a third trait. |
''')
    c.h('Skills')
    c.p('Four ranks a level plus Int, on a short list: Bluff, Craft, Fly, Heal, Intimidate, all Knowledge skills, Linguistics, Profession, Sense '
        'Motive, Spellcraft and Use Magic Device. Perception is missing: take the [[Seeker]] trait or the [[Vigilant Phantom]] feat, or pick a focus '
        'with Perception (hatred, pride, remorse, whimsey) for Skill Focus. The phantom has its own ranks (Table 1-11) and two focus skills at full '
        'ranks, so it can scout for you.', 'small')
    c.table(['Skill', 'Priority', 'Why'], [
        ['Heal', 'Max', 'The only non-magic way to heal a phantom (in ectoplasmic form). Wisdom-based.'],
        ['Knowledge (planes, religion, arcana)', 'High', 'Identify outsiders, undead and magic; all Knowledge skills are class skills.'],
        ['Sense Motive', 'High', 'Wisdom-based; dedication and remorse phantoms give Skill Focus.'],
        ['Use Magic Device', 'Medium', 'Wands of [[Cure Light Wounds]] for the phantom are cheaper as your own spell list; UMD covers what the list lacks.'],
        ['Spellcraft', 'Medium', 'Identify spells and items.'],
        ['Perception', 'Medium', 'Cross-class without a trait, but still the most rolled skill.'],
        ['Intimidate', 'Low', 'Anger, despair, fear and pride phantoms give Skill Focus; a demoralized foe feeds a despair phantom.'],
        ['Fly', 'Low', 'Only if you fly often ([[Fly]] is a 3rd-level spiritualist spell).'],
    ], [0.3, 0.1, 0.6], small=False)
    c.p('Two traits at 1st level, from different categories (Reactionary and Deft Dodger are Combat; Focused Mind, Magical Lineage, Classically '
        'Schooled and Spiritual Attachment are Magic; Indomitable Faith and Fate\'s Favored are Faith; Seeker is Social).', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd8 · 3/4 BAB · good Fort and Will · 4 + Int skills · 6 levels of psychic spells', key='class-features')
    c.bottom('The phantom is the class: a second body with full BAB and its own focus powers ([[ch:phantom]] and [[ch:foci]]). Bonded manifestation '
             '(3rd) is the other half: the phantom stays inside and you get a shield, tendrils and armor, or ghost touch and invisibility. '
             'Spiritual interference (4th), phantom recall (6th), fused consciousness (10th), greater spiritual interference (12th) and spiritual '
             'bond (14th) are the best later features; the spell-like abilities are small.')
    c.rated('feature', f'''
5 | Phantom | A spirit with its own emotional focus that lives in your mind or manifests in a 1-minute ritual as an ectoplasmic or incorporeal outsider: d10 Hit Dice, BAB equal to its Hit Dice, two slams, focus powers at 1st, 7th, 12th and 17th. See [[ch:phantom]]. | lvl=1; db=Spiritualist
5 | Bonded Manifestation | Swift action, 3 + level rounds a day, phantom in your mind. Ectoplasmic: +4 shield bonus (also against incorporeal touch), tendril attacks with the phantom\'s attack bonus at 8th, +6 armor bonus at 13th, a whirlwind of tendrils at 18th. Incorporeal: concealment against ranged attacks, ghost touch strikes at 8th, invisibility at 13th, incorporeal and flying at 18th. | lvl=3; db=Spiritualist
4 | Shared Consciousness | While the phantom is in your mind: Skill Focus in its two focus skills, +4 on saves against mind-affecting effects (+8 at 12th), and once a day shunt a failed mind-affecting save into the phantom (you lose these benefits and can\'t manifest it for the effect\'s duration). | lvl=1; db=Spiritualist
4 | Spells | Spontaneous psychic casting to 6th from the spiritualist list, Wisdom-based, with knacks at will. Spell level N arrives at 1st, 4th, 7th, 10th, 13th and 16th. A spell swap at 5th and every 3 levels. See [[ch:spells]]. | lvl=1; db=Spiritualist; ask={ask["psychic"]}
4 | Etheric Tether | When damage would send the manifested phantom back to the Ethereal Plane, spend any number of your hit points to prevent that much damage, no action. Keep the phantom within 50 ft. (an ectoplasmic one can stretch to 100 ft. with concentration; an incorporeal one must stay within 50 ft. and in line of effect). | lvl=1; db=Spiritualist
4 | Spiritual Interference | Within reach of your ectoplasmic phantom: +2 shield AC and +2 on saves. Within 30 ft. of an incorporeal one: +2 on saves against mind-affecting effects. Stand next to your phantom. | lvl=4; db=Spiritualist
4 | Greater Spiritual Interference | Allies in the ectoplasmic phantom\'s reach gain +2 shield AC and +2 on saves; you gain +4. Incorporeal: allies within 30 ft. get +2 against mind-affecting effects (you +4). A party buff on a body. | lvl=12; db=Spiritualist
4 | Phantom Recall | Swift or immediate action, as dimension door: call the manifested phantom to your side, or back into your mind (and start bonded manifestation for 1 extra round). 1/day at 6th, +1 per 4 levels (4/day at 18th). A rescue button. | lvl=6; db=Spiritualist
4 | Fused Consciousness | Bonded senses always on while the phantom is out, its focus skill benefits even when it is manifested, and the shunt even when manifested (the phantom then retreats). The end of choosing between body and mind. | lvl=10; db=Spiritualist
4 | Spiritual Bond | Damage that would drop you below 0 hit points goes to the phantom instead, while it has hit points (down to minus its Constitution). A second hit point pool. | lvl=14; db=Spiritualist
4 | Dual Bond | Bonded manifestation for 3 + twice your level rounds a day (37 at 17th). All day, every fight. | lvl=17; db=Spiritualist
3 | Bonded Senses | Standard action, level rounds a day: see and hear through the manifested phantom at any range on the same plane. Scouting with an incorporeal phantom through walls. | lvl=2; db=Spiritualist
3 | Knacks | Known 0-level spells cast at will: [[Detect Magic]], [[Guidance]], [[Stabilize]], [[Telekinetic Projectile]]. | lvl=1; db=Spiritualist
2 | Weapon and armor proficiency | Simple weapons, kukris, saps and scythes, light armor. A scythe (2d4, ×4) is the melee pick. | lvl=1; db=Spiritualist
2 | Detect Undead | At will, caster level equal to your level. | lvl=5; db=Spiritualist
2 | Calm Spirit | The spell, 1/day at 7th to 4/day at 19th. Strong only against haunts and incorporeal undead. | lvl=7; db=Spiritualist
2 | Call Spirit | The spell once a day: question a dead spirit. | lvl=16; db=Spiritualist
1 | See Invisibility | The spell once a day for only 10 minutes. Buy a wand or learn it ([[See Invisibility]] is a 2nd-level spiritualist spell). | lvl=9; db=Spiritualist
''', sort=True)
    c.callout('note', 'Mind, partial or full: the three states of your phantom',
              '**Confined** in your consciousness: shared consciousness (Skill Focus, +4/+8 against mind-affecting effects, the daily shunt), and you can '
              'use bonded manifestation. **Bonded manifestation** (3rd+): the phantom is still confined, can\'t be harmed, and lends its ectoplasm or '
              'haze for rounds. **Fully manifested**: a separate creature with its focus powers; you lose shared consciousness (until fused '
              'consciousness at 10th) and gain spiritual interference near it. Switching costs time: 1 minute to manifest, a standard action to '
              'return it, a full-round action that provokes to change its form, a swift action with phantom recall.',
              'Sleep or unconsciousness pulls the phantom back into your mind (the zeal focus fixes this at 12th). If it is reduced to negative hit '
              'points equal to its Constitution, it is banished for 24 hours and comes back with half its hit points.')
    c.h('Level table (spiritualist 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Spiritualist', casting=True))
    c.p('Source: the spiritualist class table in the reference files. Spells per day only; your Wisdom adds bonus spells. Spells known: 4 knacks and 2 '
        '1st-level spells at 1st, rising to 6/6/6/6/6/5/5 at 20th. The phantom\'s own table is in [[ch:phantom]].', 'small')
    c.h('Capstones')
    c.p('A spiritualist\'s 20th-level capstone is empowered consciousness. Chronicle of Legends lets you take one of the capstones below in its place. '
        'A character who traded empowered consciousness away through an archetype (Ectoplasmatist, Phantom Blade, Shadow Caller, Soul Warden, '
        'Priest of the Fallen) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Potent Phantom | The phantom gains a second emotional focus: all its skills and powers (two auras, two 17th-level powers), but not its saves. The spiritualist\'s own alternate capstone and the best. | lvl=20; db=Spiritualist; src=Chronicle of Legends
4 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: Wisdom for DCs, Constitution for hit points. | lvl=20; db=Spiritualist; src=Chronicle of Legends
4 | Deep Magics | One more spell known of each level from 1st to 6th. | lvl=20; db=Spiritualist; src=Chronicle of Legends
4 | Won\'t Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Spiritualist; src=Chronicle of Legends
3 | Empowered Consciousness | While the phantom is in your mind, immunity to mind-affecting effects and possession. Strong, but only while it is not manifested. | lvl=20; db=Spiritualist
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Spiritualist; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Spiritualist; src=Chronicle of Legends; ask={ask["leadership"]}
''')
