"""Sorcerer tome: all 51 bloodlines and the 24 wildblooded mutations, rated, plus crossblooded pairings.

Every summary was written from the bloodline's own text in builder-ref (groups sorcerer-bloodlines and sorcerer-wildblooded).
Wildblooded parents come from the Wildblooded table in the same group.
"""


def bloodlines(g, ref, ask):
    c = g.chapter('Bloodlines', 'All 51 bloodlines and 24 wildblooded mutations: which one to take', key='bloodlines')
    c.bottom('Your bloodline is the one choice you can never change, so pick it for the arcana (it shapes every spell you cast) and the 1st and 3rd '
             'level powers (you use them for the whole campaign). The best all-round picks are [[Arcane Bloodline|Arcane]] (+1 DC on metamagic spells '
             'and metamagic without the longer casting time), [[Fey Bloodline|Fey]] (+2 DC on compulsions) and [[Draconic Bloodline|Draconic]] or '
             '[[Orc Bloodline|Orc]] for blasting. [[Sage]] and [[Empyreal]] let you cast from Intelligence or Wisdom instead of Charisma.')
    c.table(['Every bloodline gives', 'When', 'What to look for'], [
        ['Class skill', '1st', 'One extra class skill. Minor.'],
        ['Bloodline arcana', '1st', 'A permanent effect on your spells. The most important part: a +1 or +2 DC on your main school beats almost any power.'],
        ['Bloodline powers', '1st, 3rd, 9th, 15th, 20th', 'The 1st-level power is usually 3 + Cha uses a day of a ray or touch: useful at 1st, weak by 5th. The 3rd and 9th-level '
                                                         'powers are often resistances, wings or a big blast.'],
        ['Bonus spells', '3rd, 5th, 7th ... 19th', 'One extra spell known of each level, from a fixed list. Good lists save you spells known; bad ones are just extra.'],
        ['Bonus feats', '7th, 13th, 19th', 'One feat from the bloodline\'s short list each time. Lists with Quicken Spell, Improved Initiative or Spell Focus are best.'],
    ], [0.2, 0.22, 0.58], small=False)
    c.p('Ratings are for a sorcerer who casts as her main job. A bloodline built for melee ([[Abyssal Bloodline|Abyssal]], [[Draconic Bloodline|Draconic]]) '
        'is rated higher in its Build Path. Every name links to the full bloodline text.', 'small')

    c.rated('bloodline', '''
5 | Arcane Bloodline | Arcana: +1 DC on any spell raised a level by metamagic. Metamagic adept at 3rd (metamagic without the longer casting time, once a day, up to 5 a day), a free extra spell known at 9th, +2 DC in one school at 15th, and all metamagic at normal speed at 20th. Arcane bond at 1st (an item or a familiar). Bonus feats include Improved Initiative and Spell Focus. The best general bloodline. | lvl=1
4 | Fey Bloodline | Arcana: +2 DC on compulsion spells ([[Hideous Laughter]], [[Hold Person]], [[Dominate Person]]). Laughing touch at 1st, woodland stride at 3rd, invisibility for rounds at 9th, reroll spell resistance checks at 15th. Bonus feats include Quicken Spell and Improved Initiative. The enchanter's bloodline. | lvl=1
4 | Draconic Bloodline | Arcana: +1 damage per die on spells of your dragon's energy type. Claws at 1st, resistance and +1 natural armor at 3rd (rising to +4), a breath weapon at 9th (1d6 per level), wings at 15th. Bonus spells include [[Mage Armor]] and [[Fly]]; bonus feats include Quicken Spell and Improved Initiative. The blaster's and the Dragon Disciple's bloodline. | lvl=1
4 | Orc Bloodline | Arcana: +1 damage per die on every damage spell, any energy; you gain the orc subtype and darkvision but also light sensitivity. Touch of rage at 1st, +4 on saves against fear and +1 natural armor at 3rd (fear immunity at 9th), +2 to +6 inherent Strength from 9th. Pairs with Draconic as a crossblooded blaster. | lvl=1
4 | Infernal Bloodline | Arcana: +2 DC on charm spells ([[Charm Person]], [[Charm Monster]]). Corrupting touch (shaken) at 1st, fire resistance at 3rd, a hellfire burst at 9th, wings at 15th. Bonus spells include [[Suggestion]] and [[Dominate Person]]. The face and charmer. | lvl=1
4 | Abyssal Bloodline | Arcana: your summoned creatures gain DR/good equal to half your level. Claws at 1st, +2 to +6 inherent Strength from 9th, one extra demon or fiendish creature per summon monster at 15th. Bonus feats include Augment Summoning and Empower Spell. Both the summoner's and the brawler's bloodline. | lvl=1
4 | Celestial Bloodline | Arcana: summons gain DR/evil equal to half your level. Heavenly fire (hurts evil, heals good) at 1st, acid and cold resistance at 3rd, wings with good maneuverability at 9th, reroll once a day at 15th. Bonus spells [[Bless]] and [[Remove Curse]] cover gaps in the arcane list. | lvl=1
4 | Destined Bloodline | Arcana: a luck bonus on saves equal to the spell's level for 1 round after a personal-range spell. Touch of destiny (insight bonus of half your level on one creature's rolls for a round) at 1st, luck bonus to saves at 3rd, rerolls at 9th, a once-a-day save from death at 15th. Bonus spells [[Blur]], [[Freedom of Movement]] and [[Spell Turning]]. The survivor. | lvl=1
4 | Elemental Bloodline | Arcana: change the energy type of any energy spell to your element. An elemental ray at 1st, resistance 10 at 3rd, a 20-ft. blast once a day at 9th that leaves foes vulnerable to your element, movement at 15th. A free Elemental Spell for every spell; acid gets past the most resistances. | lvl=1
4 | Astral Bloodline | Arcana: each spell you cast can raise the next spell's DC by 1. Astral warp at 1st, extra speed at 3rd, lesser astral projection at 9th. Bonus feats include Quicken Spell and Improved Initiative. Distant Realms. | lvl=1
4 | Psychic Bloodline | Arcana: your spells become psychic, with thought and emotion components in place of verbal and somatic ones: cast while grappled, silenced or bound. Psychic strike at 1st, +2 on saves against mind-affecting effects at 3rd, bonus psychic spells that scale up from 9th. Occult Adventures. | lvl=1
3 | Imperious Bloodline | Arcana: an Intimidate bonus against creatures harmed by your spells. Diplomacy and Knowledge skills at 1st, +1 to morale bonuses you receive at 3rd (and shared), bardic inspire greatness or heroics at 15th. A buffer's bloodline for a human. | lvl=1
3 | Maestro Bloodline | Arcana: +1 caster level on spells with only a verbal component. Beguiling voice at 1st, fascinate with Perform at 3rd, greater heroism as a spell-like ability at 15th. Bonus feats include Spell Focus and Greater Spell Focus (enchantment). | lvl=1
3 | Kobold Sorcerer Bloodline | Arcana: +2 DC against creatures denied their Dex bonus to AC. Trap runes at 1st, trap sense at 3rd, arcane ambush (an attack and damage bonus for flanking allies) at 9th. Strong with an ally who blinds or trips foes. | lvl=1
3 | Undead Bloodline | Arcana: corporeal undead that were once humanoids count as humanoids for your mind-affecting spells, so [[Hold Person]] works on zombies. Grave touch at 1st, cold resistance at 3rd, a swarm of skeletal arms at 9th, incorporeal form at 15th. Bonus spells include [[Animate Dead]]. | lvl=1
3 | Aberrant Bloodline | Arcana: +50% duration on polymorph spells. Acidic ray at 1st, +5 ft. reach on touch attacks at 3rd, a 25% chance to ignore crits and sneak attacks at 9th. Bonus spells include [[Black Tentacles]] and [[Feeblemind]]. | lvl=1
3 | Dreamspun Bloodline | Arcana: an insight bonus to AC and saves against a creature you target with a single-target spell. Lullaby at 1st, +1 initiative at 3rd and every 4 levels, modify memory at 9th. | lvl=1
3 | Shadow Bloodline | Arcana: a Stealth bonus after darkness and shadow spells. Shadowstrike at 1st, darkvision at 3rd, Stealth while observed and a shadow swap with allies at 9th. Bonus spells [[Shadow Conjuration]] and [[Shadow Evocation]]. | lvl=1
3 | Starsoul Bloodline | Arcana: targets that fail a save against your evocation spells are dazzled. Minute meteors at 1st, resistances at 3rd, +3 caster level on teleportation spells at 15th. Bonus feats include Quicken Spell. | lvl=1
3 | Stormborn Bloodline | Arcana: +1 DC on electricity and sonic spells. Thunderstaff (shock weapon) at 1st, resistances at 3rd, a lightning column at 9th. Bonus spells [[Lightning Bolt]] and [[Chain Lightning]]. | lvl=1
3 | Boreal Bloodline | Arcana: +1 DC on cold spells. Cold steel at 1st, cold resistance at 3rd. Bonus spells include [[Wall of Ice]] and [[Cone of Cold]]. A cold blaster. | lvl=1
3 | Rakshasa Bloodline | Arcana: others find your spells harder to identify and may misread them. Silver tongue (lying) at 1st, detect thoughts at 3rd, constant nondetection at 9th, alter self at will at 15th. Bonus spells include [[Charm Person]] and [[Suggestion]]. The spy. | lvl=1
3 | Serpentine Bloodline | Arcana: your mind-affecting spells affect animals, magical beasts and monstrous humanoids as if they were humanoids. Fangs at 1st, speak with reptiles at 3rd. Bonus spells include [[Hold Monster]]. | lvl=1
3 | Verdant Bloodline | Arcana: a natural armor bonus equal to the spell's level after any personal-range spell. Tanglevine at 1st, reduced need to eat and sleep at 3rd. Bonus spells include [[Barkskin]] and [[Wall of Thorns]], which the arcane list lacks. | lvl=1
3 | Daemon Bloodline | Arcana: +1 caster level for a round after a spell kills an intelligent creature. Wasting ray at 1st, resistances at 3rd, age out of harmful effects at 9th. Bonus spells include [[Vampiric Touch]] and [[Circle of Death]]. | lvl=1
3 | Div Bloodline | Arcana: +1 DC on all your spells for 1d4 rounds after an area spell damages more than one creature. Spoiling touch at 1st, a corrupting aura at 9th. Blasters who open with an area spell gain the most. | lvl=1
3 | Djinni Bloodline | Arcana: change the energy of any energy spell to electricity. Electricity ray at 1st, electricity resistance 10 at 3rd, a whirlwind at 9th, a 60-ft. fly speed at 15th. Bonus spells include [[Fly]] and [[Chain Lightning]]. | lvl=1
3 | Marid Bloodline | Arcana: change any energy spell to cold. Frost ray at 1st, cold resistance at 3rd, a water attack at 9th, a swim speed at 15th. | lvl=1
3 | Shaitan Bloodline | Arcana: change any energy spell to acid, which few creatures resist. Acid ray at 1st, acid resistance at 3rd, an avalanche at 9th, a burrow speed at 15th. Bonus spells include [[Glitterdust]] and [[Wall of Stone]]. | lvl=1
3 | Accursed Bloodline | Arcana: count as a hag for joining a hag's coven. Horrific visage at 1st, save bonuses at 3rd, dread gaze at 9th. Bonus spells [[Bestow Curse]], [[Feeblemind]] and [[Eyebite]]. | lvl=1
3 | Naga Bloodline | Arcana: +2 DC on poison spells. Invisibility at 1st, +2 on saves against mind-affecting and poison at 3rd, cast without hands at 15th. Bonus spells include [[Dominate Person]] and [[Limited Wish]]. | lvl=1
3 | Oni Bloodline | Arcana: a Bluff, Diplomacy and Intimidate bonus after charm and compulsion spells. Touch of agony at 1st, alter self for minutes at 3rd, gaseous form at 9th, regeneration below 0 hp at 15th. Dragon Empires. | lvl=1
3 | Phoenix Bloodline | Arcana: a fire damage spell can heal its targets instead. Detect and read magic at 1st, a fire aura at 3rd, wings at 9th, greater restoration at 15th. A healer who still knows [[Fireball]]. | lvl=1
3 | Unicorn Bloodline | Arcana: each spell you cast also heals one creature twice the spell's level. Insight AC on touch at 1st, saves against charm at 3rd. Bonus spells are the cure spells, [[Heal]] and [[Heal, Mass|mass heal]]: a full healer on the arcane list. | lvl=1
3 | Ghoul Bloodline | Arcana: necromancy damage spells heal you 1 hp per spell level. Claws at 1st, natural armor at 3rd, haste for rounds at 9th, a burrow speed at 15th. | lvl=1
3 | Shapechanger Bloodline | Arcana: +1 caster level on transmutation spells you cast only on yourself. Hardened fists at 1st, extended self-transmutations at 3rd. Bonus spells [[Alter Self]], [[Beast Shape II]], [[Polymorph]] and [[Transformation]]: the shapechanger's list. Legacy of the First World. | lvl=1
3 | Solar Bloodline | Arcana: +1 damage per die on fire damage spells. Sunsight at 1st, fire resistance at 3rd, cleansing flame (a healing touch) at 9th, channel energy (healing fire) at 15th. Bonus spells [[Searing Light]], [[Flame Strike]] and [[Sunburst]]. | lvl=1
2 | Aquatic Bloodline | Arcana: +1 caster level on water spells and morale bonuses for aquatic summons. Dehydrating touch at 1st, a swim speed at 3rd. Strong only in a water campaign. | lvl=1
2 | Deep Earth Bloodline | Arcana: +1 DC when you and your target are both underground. Tremor at 1st, stonecunning at 3rd, earth glide at 15th. For a Hidden Underworld campaign. | lvl=1
2 | Protean Bloodline | Arcana: +4 to the DC to dispel your transmutation and creation spells. Protoplasm at 1st, resistances at 3rd, a reality wrinkle at 9th. | lvl=1
2 | Ectoplasm Bloodline | Arcana: incorporeal creatures take 75% damage from your spells and save twice against the rest. Entangling ectoplasm at 1st, reach on touch attacks at 3rd. For a haunted campaign. | lvl=1
2 | Efreeti Bloodline | Arcana: change any energy spell to fire, the most resisted energy. Fire ray at 1st, fire resistance at 3rd. Take Draconic or Elemental instead for fire. | lvl=1
2 | Hidden Tarot Bloodline | Arcana: better percentile rolls on divinations. Twisted fortune at 1st, a luck bonus on one save at 3rd, Hidden Tarot card effects at 9th. | lvl=1
2 | Impossible Bloodline | Arcana: constructs are affected by your compulsions and spells that target living creatures. Disorienting touch at 1st. For a construct-heavy campaign. | lvl=1
2 | Martyred Bloodline | Arcana: +1 caster level on your next turn after you take damage. Sacrificial boon at 1st, a rallying cry at 3rd. | lvl=1
2 | Nanite Bloodline | Arcana: +50% duration on transmutations cast only on yourself. Nanite strike at 1st. For a Hidden Star-Metal Land campaign. | lvl=1
2 | Pestilence Bloodline | Arcana: vermin are affected by your mind-affecting spells. Plague's caress at 1st, sickened immunity at 3rd. From an Adventure Path. | lvl=1
2 | Possessed Bloodline | Arcana: after a spell, roll twice on your next Will save against a mind-affecting effect. Aggressive possession at 1st. | lvl=1
2 | Salamander Bloodline | Arcana: +2 DC against creatures taking ongoing fire damage. Craft Magic Arms and Armor at 3rd. A crafter's bloodline. | lvl=1
2 | Vestige Bloodline | Arcana: a Knowledge, Craft or Appraise bonus after divinations. A bonded object at 1st. Bonus feats include Augment Summoning. | lvl=1
1 | Scorpion Bloodline | Arcana: poison use without risk. Its powers are about poison onset. A poison-user's bloodline, not a caster's. | lvl=1
''', title='Bloodlines', sort=True)

    c.h('Wildblooded mutations')
    c.p('A [[Wildblooded]] sorcerer takes a normal bloodline, keeps its class skill, bonus spells, bonus feats and most powers, and swaps in the mutated '
        'arcana and one or two new powers. The line under each name says which bloodline it mutates. Wildblooded and crossblooded both change the bloodline '
        'feature, so one sorcerer can\'t take both.', 'small')
    c.rated('wildblooded', '''
4 | Sage | Cast from Intelligence instead of Charisma: DCs, bonus spells and power uses. +2 on Knowledge (arcana) and Spellcraft. Arcane bolt (a force ray) replaces arcane bond. More skill points, but you lose the free Charisma face. | parent=mutates Arcane; lvl=1
4 | Empyreal | Cast from Wisdom instead of Charisma, with +2 on Heal and Knowledge (religion). Channel energy once a day at 9th in place of wings. The way into a sorcerer-cleric Mystic Theurge with one casting score. | parent=mutates Celestial; lvl=1
4 | Sylvan | An animal companion at your sorcerer level –3 (minimum 1st), in place of the arcana and laughing touch. Fey wings at 15th. A pet-class sorcerer that keeps the Fey bonus spells and feats. | parent=mutates Fey; lvl=1
4 | Primal | +1 damage per die on spells of your element's energy. Summons gain energy resistance 10 from 9th. A blaster's arcana. | parent=mutates Elemental; lvl=1
4 | Rime-Blooded | Every cold spell can slow one target for a round (Fort negates). Freezing bolt at 9th. Strong control for a cold blaster. | parent=mutates Boreal; lvl=1
3 | Retribution | After a creature damages you, metamagic on a spell aimed at it costs one level less until your next turn. Vengeful strike at 9th. | parent=mutates Martyred; lvl=1
3 | Brutal | One target of each damage spell takes 2 more damage. Wings of the Abyss at 9th. Keeps the Abyssal claws and Strength. | parent=mutates Abyssal; lvl=1
3 | Umbral | +1 caster level when you cast in dim light or darkness. Cloak of shadows (a Stealth bonus) at 1st. | parent=mutates Shadow; lvl=1
3 | Karmic | If you fail a defensive casting check, one threatening creature provokes from the others. Fate's retribution curses a foe that hits you in melee. | parent=mutates Destined; lvl=1
3 | Linnorm | A natural armor bonus equal to the spell's level after spells of your energy type. Elemental spit at 1st. Keeps the draconic breath and wings. | parent=mutates Draconic; lvl=1
3 | Void-Touched | One target that fails its save against your evocation is silenced. Black motes and a voidfield. Silencing an enemy caster is strong. | parent=mutates Starsoul; lvl=1
3 | Dark Fey | +2 DC on curse spells ([[Bestow Curse]]). Fey fascination at 1st. People of the River. | parent=mutates Fey; lvl=1
3 | Sanguine | +1 caster level on necromancy spells. Drink blood for sustenance at 1st. For the necromancer. | parent=mutates Undead; lvl=1
3 | Lifewater | Temporary hit points after cold and water spells, shareable with allies. A healing stream at 9th. Blood of the Elements. | parent=mutates Elemental (water); lvl=1
2 | Pit-Touched | An Intimidate bonus after each spell. +2 to +6 inherent Constitution from 9th. Loses the Infernal +2 charm DC. | parent=mutates Infernal; lvl=1
2 | Visionary | Only one hour of sleep before regaining spells. Prophetic visions at 9th. | parent=mutates Dreamspun; lvl=1
2 | Warped | Your polymorph spells add one random benefit. Warp touch at 1st. | parent=mutates Aberrant; lvl=1
2 | Groveborn | Your compulsions affect plant creatures. Summons can appear with plant cover at 3rd. | parent=mutates Verdant; lvl=1
2 | Bedrock | Summons gain DR/adamantine. Iron hide (DR 10/adamantine) at 9th. | parent=mutates Deep Earth; lvl=1
2 | Aerial | +2 caster level outdoors in precipitation. Control winds at 9th. | parent=mutates Stormborn; lvl=1
2 | Envenomed | +2 on Acrobatics, Climb and Stealth. Poison a weapon at 3rd. | parent=mutates Serpentine; lvl=1
1 | Anarchic | A failed concentration check creates a random cantrip. Wild feedback on counterspells. | parent=mutates Protean; lvl=1
1 | Seaborn | +1 caster level while floating in water. A water blast at 1st. | parent=mutates Aquatic; lvl=1
1 | Shahzada | A swim speed after water spells. Sweeping waves at 15th. | parent=mutates Marid; lvl=1
''', title='Wildblooded mutations', extra='parent', sort=True)

    c.h('Crossblooded pairings')
    c.p('The [[Crossblooded]] archetype takes two bloodlines: both arcanas, either bloodline\'s spells and feats, and one of the two powers at each '
        'level. The price is one fewer spell known at every level (cantrips too) and –2 on Will saves. It is worth it only when the two arcanas work '
        'together on every spell you cast.', 'small')
    c.table(['Pairing', 'Why it works', 'Watch out'], [
        ['[[Orc Bloodline|Orc]] + [[Draconic Bloodline|Draconic]]', '+1 damage per die from each arcana on spells of your dragon\'s energy: '
         '+2 per die on [[Fireball]] or [[Scorching Ray]].', f'Whether two "+1 per die" arcanas stack is a GM call (Ask Your GM #{ask["stack"]}).'],
        ['[[Orc Bloodline|Orc]] + [[Elemental Bloodline|Elemental]]', 'Change every energy spell to your element, then add +1 per die from Orc.', 'Only +1 per die, but on every energy spell.'],
        ['[[Fey Bloodline|Fey]] + [[Infernal Bloodline|Infernal]]', '+2 DC on compulsion and +2 DC on charm: every enchantment spell gets +2.', 'Will –2 on the class that most fears domination.'],
        ['[[Arcane Bloodline|Arcane]] + [[Draconic Bloodline|Draconic]]', '+1 DC on metamagic spells and +1 per die on energy spells; take metamagic adept at 3rd.', 'Fewer spells known on the most spell-hungry build.'],
        ['[[Abyssal Bloodline|Abyssal]] + [[Celestial Bloodline|Celestial]]', 'Your summons gain DR/good or DR/evil, whichever fits the creature.', 'The DR from two arcanas does not stack.'],
    ], [0.24, 0.46, 0.30], small=False)
