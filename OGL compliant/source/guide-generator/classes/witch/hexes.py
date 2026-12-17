"""Witch tome: every witch hex (group witch-hexes), sorted into hexes, major hexes and grand hexes.

The reference files carry no hex / major hex / grand hex tag. A hex is listed as a major or grand hex only where a rules text in the refs says
so: the "Major Hexes:" and "Grand Hexes:" lists in the witch archetype texts (text/archetypes.json), the Death Interrupted text ("this grand
hex"), and the official FAQ on ice tomb ("like most major hexes"). Seven hexes whose power reads like more than a normal hex, but whose tier no
ref text states, have their own table and no lvl=. Every summary was written from the hex's own text.
"""


def hexes(g, ref, ask):
    n = len(ref.options('witch-hexes'))
    c = g.chapter('Hexes, Major Hexes and Grand Hexes', f'All {n} witch hexes in the reference files, rated', key='hexes')
    c.bottom('Take [[Slumber]] or [[Misfortune]] at 1st and the other at 2nd, then [[Evil Eye]] and [[Cackle]]: that is the witch\'s whole '
             'combat engine, and it costs no spells. Add [[Fortune]], [[Healing]] or [[Ward]] for the party and [[Flight]] for mobility. At 10th '
             'take [[Agony]] (nauseated for rounds equal to your level), then [[Retribution]] or [[Ice Tomb]]. At 18th, [[Eternal Slumber]] or '
             '[[Life Giver]]. [[Accursed Hex]] gives your once-a-day hexes a second try; [[Split Hex]] (10th) hits two foes.')
    c.h('How hexes work')
    c.bullets([
        'You learn a hex at 1st, 2nd and every even level: eleven by 20th, plus [[Extra Hex]] feats. No hex twice. From 10th any new hex can be a '
        'major hex; from 18th, a grand hex.',
        'Unless a hex says otherwise it is a standard action that doesn\'t provoke, and its save DC is 10 + 1/2 your witch level + your Int modifier. '
        'Most targeted hexes reach 30 feet. Major hexes reach 60 feet (official FAQ on ice tomb: "like most major hexes").',
        'Most targeted hexes can\'t affect the same creature again for a day, whether it saved or not. The limit is per witch: another witch with '
        'the same hex can still use hers (official FAQ).',
        'From 3rd level your familiar can deliver a touch hex for you, and it need not be touching you when you use the hex.',
        f'The refs carry no hex tag. Major and grand hexes below are the ones a ref text names as such. The rest are listed as hexes; for any '
        f'hex not in the tables you plan to take before 10th, check its tier with your GM (Ask Your GM #{ask["hextier"]}).',
    ], 'small')
    c.rated('hex', f'''
5 | Slumber | Will or asleep for rounds equal to your level, any Hit Dice. Noise won't wake it; damage or an ally's standard action will. Once a day per target. The party gets a coup de grace or a free round. | lvl=1
5 | Misfortune | Will or the target rolls twice and takes the worse on every ability check, attack, save and skill check for 1 round (2 at 8th, 3 at 16th). Cast it, then a save spell. Once a day per target. | lvl=1
5 | Evil Eye | –2 (–4 at 8th) on AC, ability checks, attacks, saves or skill checks for 3 + Int rounds; a save still gives 1 round. No daily limit, and by official FAQ several uses stack if each picks a different penalty. | lvl=1
5 | Cackle | Move action: your agony, charm, evil eye, fortune and misfortune hexes on creatures within 30 ft. last 1 round longer. Once a round; you must be heard (official FAQ: silence stops it). | lvl=1
4 | Fortune | An ally within 30 ft. rerolls one roll a round for 1 round (2 at 8th, 3 at 16th). By official FAQ the reroll works each round until the hex ends. Once a day per creature. | lvl=1
4 | Healing | Cure light wounds by touch (cure moderate wounds from 5th) at your caster level. Once a day per creature; by official FAQ it also damages undead. Free healing after every fight. | lvl=1
4 | Flight | Feather fall at will and +4 Swim at 1st, levitate once a day at 3rd, fly for minutes equal to your level at 5th. Self only (official FAQ). | lvl=1
4 | Ward | +2 deflection AC and +2 resistance on saves for one ally (not you) until it is hit or fails a save; +3 at 8th, +4 at 16th. One at a time. | lvl=1
4 | Protective Luck | Attacks against an ally roll twice and take the worse for 1 round (longer at 8th and 16th). Cackle extends it, by its text. | lvl=1
4 | Distraction | Will or the target must make a concentration check (DC 15 + twice the spell level) to cast for 1 round (longer at 8th and 16th). Cackle extends it. The anti-caster hex. | lvl=1
4 | Restless Slumber | Slumber that also deals 1d10 a turn without waking the target, then confuses it for rounds equal to half your level when it wakes. Needs Slumber. | lvl=2
4 | Iceplant | +2 natural armor and constant endure elements for you and your familiar. Always on: real AC for a witch in no armor. | lvl=1
3 | Cursed Wound | The victim can't heal its last 10 points of damage for 3 + Int days (a save cuts it to 1 round); –2 Fort against disease and poison from 5th. A curse. | lvl=1
3 | Delicious Fright | Shaken for 3 + Int rounds (1 on a save) and +1 morale on your attacks and saves while within 30 ft. Stacks with fear spells. | lvl=1
3 | Beast of Ill-Omen | Your familiar carries a bane curse to the nearest enemy who sees it within 60 ft. Once a day per creature. | lvl=1
3 | Prehensile Hair | 10-ft. reach hair with Str equal to your Int: a third hand and a 1d3 secondary attack, minutes equal to your level a day. | lvl=1
3 | Swamp's Grasp | One 10-ft. square per level within 90 ft. becomes difficult terrain for 3 + Int rounds. | lvl=1
3 | Charm | Will or an animal or humanoid's attitude improves one step (two at 8th) for Int rounds. Cackle extends it. | lvl=1
3 | Tongues | Comprehend languages for minutes equal to your level a day, then speak any language (as tongues) from 5th. | lvl=1
3 | Scar | Melee touch (official FAQ). The scarred target can be hexed from up to 1 mile, and you count as having its body part for scrying. Int-bonus scars at once. | lvl=1
3 | Coven | Count as a hag to join a hag's coven; aid another gives another coven witch within 30 ft. +1 caster level on spells and hexes. | lvl=1
3 | Combat Hypnosis | Hypnotism on one creature, without its +2 on the save for being in combat. Once a day per target. | lvl=1
3 | Swine | –2 on Will saves for Int rounds; from 8th the target's hands become hooves, so no claws and no action that needs fingers. | lvl=1
3 | Summer's Heat | Nonlethal damage equal to your level and fatigued; a Fort save halves the damage and stops the fatigue. Once a day per target. | lvl=1
3 | Soothsayer | Delay an evil eye, fortune, misfortune or retribution until the target's next roll it would change. | lvl=1
3 | Witch's Charge | Each day one willing creature gets a constant status link, and you can give it beneficial touch spells from 30 ft. | lvl=1
3 | Disrupt Connection | Will or a summoned creature is confused for 1d4 rounds and sometimes fights for you (more often at 8th and 16th). | lvl=1
3 | Cauldron | Brew Potion as a bonus feat (usable at 1st, by official FAQ) and +4 insight on Craft (alchemy). Needed for several other hexes. | lvl=1; ask={ask["crafting"]}
3 | Steal Voice | Tiefling only. Will or the target loses speech, verbal spells and auditory performances for Int-bonus rounds. Shuts down casters. | lvl=1; ask={ask["races"]}
3 | Animal Skin | Become a Tiny to Large animal whose skin you wear, like beast shape II, looking like that individual. You need the skins. | lvl=1
3 | Prophecy | Divination once a day; an hour of casting replaces the material component. | lvl=1
3 | Verdant Familiar | Your familiar becomes a plant, with plant traits. | lvl=1
3 | Pariah | Allies trying to help the target with a harmless spell or aid another must save or lose the action, for Int rounds. | lvl=1
2 | Disguise | Disguise self for hours equal to your level a day (official FAQ). | lvl=1
2 | Seduction | Will or fascinated while you keep dancing (a standard action each round), up to your level in rounds. | lvl=1
2 | Peacebond | Will or the target can't draw a weapon (or arrows) for rounds equal to your level. | lvl=1
2 | Discord | Will or an animal or humanoid's attitude toward another creature drops a step (two at 8th) for Int rounds. | lvl=1
2 | City Sight | Fort or the target loses darkvision and other special sight for 1 minute (10 at 8th). | lvl=1
2 | Beast's Gift | An ally gains a bite and another natural attack, or two claws, for minutes equal to your level. | lvl=1
2 | Ameliorating | Suppress dazzled, fatigued, shaken or sickened by touch, or +4 on saves against two of them for a day. | lvl=1
2 | Minor Prophecy | Augury once a day. | lvl=1
2 | False Hospitality | Glibness once a day. | lvl=1
2 | Feral Speech | Speak with one class of animals (vermin too from 12th). | lvl=1
2 | Water Lung | Water breathing (or air breathing) for 1 minute on a target; you can keep it while you sleep. | lvl=1
2 | Poison Steep | Food steeped in your cauldron acts as a poison spell for 24 hours. Needs Cauldron. | lvl=2
2 | Witch's Bottle | Once a day, a 10-minute ritual puts one of your hexes in a potion; you can't use that hex until it is drunk. Needs Cauldron. | lvl=2
2 | Gift of Consumption | Immediate action: a creature within 30 ft. shares a Fort save effect that targets you. Once a day per creature. | lvl=1
2 | Greater Gift of Consumption | The proxy takes –4 on that save, and when you fail you can send the whole effect to it. Needs Gift of Consumption. | lvl=2
2 | Poison Touch | You or an ally gain a poisonous claw (1d2 Str a round for 6 rounds) for minutes equal to your level. | lvl=1
2 | Floating Lotus | Water walk and big jump bonuses for minutes equal to your level a day. | lvl=1
2 | Aura of Purity | A 10-ft. aura that negates diseases, inhaled poisons and gases like stinking cloud, minutes equal to your level a day. | lvl=1
2 | Leshy Summoning | Grow leshys, and add five leshys to summon monster I to V. | lvl=1
2 | Witch's Bounty | A plant grows goodberries, twice your level each day. | lvl=1
2 | Drugged | Your crafted poisons can use a Will save instead of Fortitude. | lvl=1
2 | Mud Witch | Become mud (an ooze): squeeze anywhere, DR 10/slashing, no spellcasting, minutes equal to your level. Needs Swamp Hag. | lvl=2
2 | No Place Like Home | ±2 (±4 at 8th, ±6 at 16th) on AC and Reflex against traps for 1 minute. | lvl=1
1 | Blight | Kill plants on a plot of land, or curse an animal or plant creature for 1 Con a day. | lvl=1
1 | Swamp Hag | Trackless step in swamps; walk through mud and quicksand. | lvl=1
1 | Unnerve Beasts | Animals become aggressive around the target for Int hours. | lvl=1
1 | Child-Scent | Scent, but only for children and young animals. | lvl=1
1 | Nails | 1d3 secondary claw attacks. | lvl=1
1 | Dark Apothecary | +4 to craft and apply poison. | lvl=1
1 | Deathcall | –1 to –3 on stabilization checks within 120 ft. | lvl=1
1 | Enemy Ground | –4 (–8 at 8th) on Acrobatics on bad terrain for 1 minute. | lvl=1
1 | Murksight | See through fog, mist and murky water. | lvl=1
1 | Sink | –4 Swim and –10 ft. swim speed for 1 minute. | lvl=1
1 | Congeal | Water within 10 ft. becomes difficult terrain for swimmers for 1 minute. | lvl=1
1 | Pollute Water | Blight, for standing water or aquatic creatures; drinkers are nauseated. | lvl=1
1 | Polluting Glance | Turn nonmagical liquid items within 30 ft. into polluted water. Needs Pollute Water. | lvl=2
1 | Heralding Bloom | A plant repeats a 25-word message for 24 hours. | lvl=1
1 | Mother's Eye | See through plant matter (greensight) for minutes equal to your level a day. | lvl=1
''', title='Hexes', sort=True)
    c.rated('hex', '''
5 | Agony | Fort or nauseated for rounds equal to your level, with a new save each round. 60 ft. Once a day per target. The best major hex: a nauseated foe can only move. | lvl=10
4 | Retribution | Will or for Int rounds the target takes half of every melee damage it deals, through DR, resistance and immunity. | lvl=10
4 | Ice Tomb | 3d8 cold (Fort half); on a failed save, paralyzed and unconscious inside 20-hp ice for 1 minute per level (official FAQ). Cold-immune creatures are unaffected. | lvl=10
4 | Waxen Image | A full-round action makes a wax doll: Int uses of standard-action control (move, drop, lie down, hit itself) or sickened and staggered. A new save each use. | lvl=10
3 | Major Healing | Cure serious wounds by touch (cure critical from 15th). Once a day per creature. | lvl=10
3 | Hoarfrost | Fort or 1 Con damage a minute until it saves or is cured. Out-of-combat murder. | lvl=10
3 | Speak in Dreams | Dream on Int-bonus creatures a day. | lvl=10
3 | Hag's Eye | Arcane eye for minutes equal to your level a day. | lvl=10
3 | Harrowing Curse | Touch with a Hidden Tarot card: bestow curse on the ability of the card's suit; major curse from 15th. You need a Hidden Tarot deck. | lvl=10
2 | Infected Wounds | Fort or 1 Con damage a day until it saves. A disease effect. | lvl=10
2 | Weather Control | Control weather once a day after an hour of chanting. | lvl=10
2 | Beast Eye | Project your senses into animals within 100 ft., leaping from one to the next, minutes equal to your level a day. | lvl=10
2 | Nightmares | Will or nightmare each time the target tries to rest, until it saves. | lvl=10
2 | Cook People | Cook a humanoid for an hour-long buff meal or a homunculus. An evil act. Needs Cauldron. | lvl=10
2 | Witch's Brew | Two potions for double cost in a day (three from 15th). Needs Cauldron. | lvl=10
1 | Hidden Home | Mirage arcana over a 200-ft. home territory. | lvl=10
1 | Vision | A 1-minute touch gives a creature an unreliable glimpse of the future. | lvl=10
''', title='Major hexes (10th; named as major hexes in the reference files)', sort=True)
    c.rated('hex', '''
5 | Eternal Slumber | Touch: Will or asleep forever until wish or your death; you can also poison food or drink with it. Once a day per target. | lvl=18
5 | Life Giver | Once a day, a full-round touch works as resurrection with no material component. Saves 10,000 gp a use. | lvl=18
4 | Death Curse | Will or fatigued, then exhausted, then on the third round Fort or die (4d6 + level damage on a save). 30 ft. | lvl=18
4 | Forced Reincarnation | Will or the target dies and is reincarnated at once into a random new body. 30 ft. | lvl=18
4 | Dire Prophecy | Will or –4 on AC, attacks, saves and checks until you spend the curse for a penalty equal to your caster level on one roll. | lvl=18
3 | Summon Spirit | Greater planar ally for the ghost of a humanoid up to 18 HD, paid partly with one temporary negative level. | lvl=18
3 | Natural Disaster | Storm of vengeance plus an earthquake on round two; concentration; once a day. | lvl=18
3 | Witch's Hut | Animate a hut for 24 hours: a guard, a hidden house and a mount that walks at speed 60. | lvl=18
3 | Death Interrupted | Hold a dead ally's soul in your familiar for hours equal to your level, then return it to life at 5d8 + caster level hit points. | lvl=18
''', title='Grand hexes (18th; named as grand hexes in the reference files)', sort=True)
    c.p(f'The seven hexes below read like more than a normal hex, but no text in the reference files says whether they are hexes, major hexes or '
        f'grand hexes. They have no level here. Ask your GM before you plan on one (Ask Your GM #{ask["hextier"]}).', 'small')
    c.rated('hex', f'''
5 | Animal Servant | Will or a humanoid becomes an animal (beast shape II) under your control as dominate monster, with no further saves; only wish or your death ends it. | ask={ask["hextier"]}
4 | Abominate | Baleful polymorph into a Small to Large aberration, within 30 ft. Once a day per target. | ask={ask["hextier"]}
3 | Withering | Fort or the target ages one category; you gain 1d10 + level temporary hit points and +2 Str, Dex or Con. A target that saves is immune for good. | ask={ask["hextier"]}
3 | Major Ameliorating | Suppress blinded, deafened, curse, disease or poison by touch (two at 15th), or +4 on saves against two of them for a day. | ask={ask["hextier"]}
3 | Regenerative Sinew | Fast healing 5 for half your level in rounds, or heal 4 points from two damaged abilities; regenerate limbs too from 15th. | ask={ask["hextier"]}
3 | Lay to Rest | Undeath to death on one undead (Will negates). Once a day per target. | ask={ask["hextier"]}
3 | Curse of Nonviolence | Will or the target can't harm creatures with fewer Hit Dice than itself until they attack it. Permanent. | ask={ask["hextier"]}
''', title='Hexes whose tier the reference files don\'t state', sort=True)
    c.callout('tip', 'Hexes by build',
              'Hexer: slumber, misfortune, evil eye, cackle, fortune, then agony, retribution, ice tomb, eternal slumber. Healer: healing, ward, '
              'fortune, major healing, life giver. Controller: slumber, evil eye, swamp\'s grasp, distraction, waxen image. Crafter: cauldron, '
              'witch\'s bottle, witch\'s brew. Every build: flight by 5th unless you have another way to fly.')
