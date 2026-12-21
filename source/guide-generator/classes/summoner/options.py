"""Summoner tome: every summoner archetype, Core (summoner) and Unchained (summoner-unchained) records, rated.

Summaries were written from each archetype's full text in builder-ref (text/archetypes.json); replaces= is written by hand for every row, because
many stored lists are cut or garbled (the blood god disciple's list is split into pieces, the shadow caller's names "his eidolon").
"""


def archetypes(g, ref, ask):
    n_c = len(ref.archetypes('summoner'))
    n_u = len(ref.archetypes('summoner-unchained'))
    c = g.chapter('Archetypes', f'All {n_c} Core and {n_u} Unchained archetype records, rated, with what each one replaces', key='archetypes')
    c.bottom('For the Unchained summoner, the [[Soulbound Summoner]] (no summon monster, but up to 12 extra evolution points and no subtype limits '
             'from 7th) and the [[Construct Caller]] (5 extra points for an inevitable eidolon) are the eidolon boosters. The [[Master Summoner]] '
             'and [[Synthesist]] are the strongest Core archetypes and the most often restricted. The [[Wild Caller (ARG)]] gives a half-elf a '
             'quarter of his level in extra evolution points. Most other archetypes trade the shield ally line or summon monster for flavor.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Core archetypes on an Unchained summoner need a ruling '
        f'(Ask Your GM #{ask["archetypes"]}); the god caller, leshy caller, morphic savant, unwavering conduit, storm caller and twinned summoner '
        f'texts say how they work for Unchained. Race-locked archetypes are Ask Your GM #{ask["races"]}, regional ones #{ask["regional"]}.',
        'small')
    H = f'ask={ask["hordes"]}'
    RC = f'ask={ask["races"]}'
    RG = f'ask={ask["regional"]}'
    c.h('Unchained archetypes')
    c.rated('uarchetype', f'''
5 | Soulbound Summoner | An oracle curse at your summoner level, and no summon monster or gate at all. In return the eidolon gains +1 evolution point at 3rd, 5th, 7th and 9th and +2 at 11th, 15th, 17th and 19th (12 in all), ignores subtype requirements from 7th, and casts your spells known with two of your slots from 13th. Life link heals it, even after it dies. The eidolon build's best friend; pick a mild curse (clouded vision, tongues). | replaces=summon monster (and gate). Changes eidolon (alignment matches yours, oracle curse), life link
4 | Construct Caller | An inevitable eidolon of any alignment with no Con score and construct bonus hit points, DR 5/adamantine at 12th. +1 evolution point at 3rd, 7th, 11th, 15th and 19th (5 in all). The text says it replaces summon monster I: whether you keep the higher summon monster levels needs a ruling. | replaces=summon monster I. Changes eidolon (inevitable subtype)
3 | Devil Binder | A devil eidolon whose BAB is half its Hit Dice and whose maximum attacks never rise, but which gains spell-like abilities every odd level (protection from chaos up to meteor swarm, three times a day at 19th) and smite chaos at 6th. You gain the infernal sorcerer bloodline powers. A caster-eidolon for a lawful evil or lawful neutral summoner. | replaces=summon monster I, bond senses, shield ally, maker's call, transposition, greater shield ally, merge forms, twin eidolon, eidolon devotion. Changes eidolon; {RG}
3 | Fey Caller | A fey eidolon subtype: cantrip and 1st- to 4th-level spell-like abilities, woodland stride at 4th, DR 5/cold iron and wings at 12th. Summon monster uses the summon nature's ally lists. Bluff, Diplomacy, Disguise, Knowledge (nature and planes) and Survival replace the other Knowledge skills. | replaces=nothing. Changes class skills, summon monster (summon nature's ally lists), eidolon (fey subtype)
3 | Storm Caller (Unchained) | Needs a subtype with electricity resistance or immunity at 1st (elemental or genie). Summon monster calls only storm creatures, or a call lightning storm (1d6 rising to 10d6 a bolt); a lightning line between you and the eidolon at 4th; you fly at 6th (free at 10th). Call lightning and call lightning storm join your list. | replaces=shield ally, greater shield ally, maker's call, transposition. Changes eidolon, summon monster
3 | Twinned Summoner | The eidolon looks like you (twinned subtype). A teamwork feat at 4th and 12th shared with the eidolon, a twinned swap at 6th (swift at 8th), and at 16th the eidolon can cast your spells with your slots. | replaces=shield ally, greater shield ally, maker's call, transposition, merge forms. Changes eidolon (twinned subtype)
3 | Leshy Caller | A plant eidolon subtype (cactus, conifer, fungus, leaf or seaweed forms, changeable by environment) and summon nature's ally with leshies added. | replaces=nothing. Changes eidolon (plant subtype), summon monster (summon nature's ally)
2 | Devil Impostor | The eidolon looks like a devil and radiates lawful evil to divinations; fiendish summons; skilled (Bluff) and fire resistance at 4th; you can take its shape with maker's call at 8th. Bluff and Intimidate become class skills. | replaces=bond senses, shield ally, greater shield ally, transposition. Changes class skills, eidolon, summon monster, maker's call
2 | God Caller | As the Core god caller below: guidance at will, Diplomacy and Intimidate, social boosts, but the eidolon must stay within 50 ft. | replaces=transposition, aspect, greater aspect, twin eidolon. Changes class skills, life link; {RG}
''', extra='replaces', sort=True)
    c.h('Core archetypes')
    c.rated('archetype', f'''
4 | Synthesist | You wear the eidolon: its Str, Dex, Con, BAB, armor, natural armor and evolutions while fused, and its hit points as temporary hit points. Your own armor stops working while fused. One creature, one set of actions, a fighter with your spells. Ten official FAQ answers. | replaces=eidolon, life link, bond senses, shield ally, maker's call, transposition, greater shield ally, life bond, merge forms; ask={ask["synthesist"]}
4 | Master Summoner | Summon monster 5 + Cha times a day, with no limit on how many summons you have out (one at a time while the eidolon is summoned), Augment Summoning free at 2nd. The eidolon uses half your level. | replaces=eidolon (half level), summon monster I (and its limits), shield ally, bond senses; {H}
4 | Wild Caller (ARG) | Bonus evolution points equal to 1/4 your level, but the eidolon can't take magical evolutions (energy attacks, immunity, weapon training, breath weapon, spell resistance and others) and skilled only for physical skills. Summon nature's ally replaces summon monster. Half-elves. | replaces=nothing. Changes spell list (summon nature's ally), eidolon (evolution limits, bonus points), summon monster; {RC}
3 | Broodmaster | Two Small eidolons at 2nd that split the Hit Dice, feats, armor, Str/Dex and pool, more and larger ones from 8th and 13th. Each has the full BAB and saves. | replaces=eidolon, life link, life bond, merge forms. Changes bond senses, shield ally, maker's call, transposition, greater shield ally; {H}
3 | Evolutionist | Rebuild the eidolon with a 24-hour ritual (200 gp a level) at 6th, change its base form each level from 8th, and transmogrify once a day at 12th. | replaces=maker's call, transposition, greater shield ally
3 | Naturalist | A hunter's animal focus on the eidolon at 4th (two at 10th, three at 18th), and on yourself from 14th. Summon nature's ally limited to animals, magical beasts and vermin. | replaces=summon monster I (nature's call), shield ally, greater shield ally, aspect, life bond, greater aspect
3 | Spirit Summoner | A shaman spirit (greater at 9th, true at 17th) whose spells you can learn as summoner spells, and shaman hexes at 6th, 8th, 10th and 16th (Wis-based DCs). The eidolon must suit the spirit. | replaces=summon monster, aspect, maker's call, transposition, merge forms. Changes eidolon
3 | Shaitan Binder | Free basic magic at 4th, minor at 6th, major (with glitterdust) at 8th and ultimate magic at 12th; earth glide with burrow at 10th, stone curse at 18th, limited wish at 20th. The eidolon loses share spells. | replaces=shield ally, greater shield ally, aspect, greater aspect, twin eidolon, share spells. Changes eidolon (+2 to one score as a biped); {RC}
3 | Blood Summoner | A blood offering for evil outsiders at 4th, the eidolon bursts from a wounded foe's blood at 8th, summon monster as lesser planar binding (evil outsiders) at 10th, planar binding at 13th, greater at 16th, and blood possession at 16th. | replaces=shield ally, transposition, greater shield ally, merge forms
3 | Storm Caller | As the Unchained storm caller, but the eidolon must take resistance or immunity (electricity). | replaces=shield ally, greater shield ally, maker's call, transposition. Changes eidolon, summon monster
3 | Twinned Summoner | As the Unchained version, with a biped eidolon. | replaces=shield ally, greater shield ally, maker's call, transposition, merge forms. Changes eidolon (biped)
3 | Leshy Caller | As the Unchained version, with plant base forms. | replaces=nothing. Changes eidolon, summon monster
3 | Wild Caller (HotW) | A plant eidolon (immune to paralysis, poison, sleep and stun; tree form with two slams), summon nature's ally, +4 against fey at 10th. Aspect moves to 18th. | replaces=aspect (gained at 18th), greater aspect. Changes eidolon, summon monster
3 | Morphic Savant | The eidolon has biped, quadruped and serpentine builds you pick each day, at 1 fewer evolution point and 1 fewer skill point a Hit Die. Summons are chaotic and sometimes one more (for rounds, not minutes), with a 1-point evolution from 2nd. Chaos spells replace one spell known a level. | replaces=nothing. Changes eidolon, summon monster, spells known
2 | God Caller | Diplomacy and Intimidate as class skills, guidance at will, roll twice on Diplomacy and Intimidate with the eidolon's aid at 8th, clairvoyance at 10th, epic attacks at 18th, overwhelming presence at 20th. The eidolon must stay within 50 ft. | replaces=transposition, aspect, greater aspect, twin eidolon. Changes class skills, life link; {RG}
2 | Unwavering Conduit | Lawful. Evolutions fixed once chosen (transmogrify still works), 1 fewer point, set numbers of summoned creatures, law spells replace one spell known a level. | replaces=nothing. Changes eidolon, summon monster, spells known
2 | Blood God Disciple | A half-orc's blood feast: the eidolon eats a fallen foe to give you its evolutions for a minute (more points every four levels), shared with allies at 3rd, a rage when you dismiss it at 7th, rage powers at 11th and 15th. | replaces=summon monster I to IX; {RC}
2 | Shadow Caller | Shadow creatures replace celestial and fiendish summons, with changed summon lists, and the eidolon is your shadow (no rune). Stealth replaces Use Magic Device. | replaces=summon monster lists, the summoner's rune. Changes class skills; {RC}
2 | Pyroclast | One fewer spell a day per level. A fire-resistant eidolon (–1 evolution point), detonate it for 1d6 per Hit Die at 6th, and +1 morale for earth and fire summons at 8th. | replaces=maker's call, transposition. Changes spells (one fewer a day), eidolon
2 | Story Summoner | Draw harrow cards to change the eidolon's alignment and add +4 to a score, template your summons by card, change base form each level from 8th. The eidolon can't pierce protection from evil. | replaces=bond senses, transposition. Changes eidolon
2 | First Worlder | A fey eidolon with d6 Hit Dice and half BAB, and summon nature's ally with fey added. A much weaker eidolon. | replaces=eidolon, summon monster
1 | Counter-Summoner | Counterspell conjurations as a swift or immediate action, detect summons, and weaken summoned creatures at 10th. Loses summon monster entirely. | replaces=summon monster, bond senses, aspect, greater aspect
''', extra='replaces', sort=True)
    c.h('The synthesist in short')
    c.table(['While fused you use', 'You keep', 'Watch out for'], [
        ['The eidolon\'s Str, Dex and Con; its BAB (plus BAB from other classes); its armor and natural armor; its evolutions and maximum attacks; '
         'its hit points as temporary hit points', 'Your Int, Wis and Cha, your spells, feats, skills and gear (but not your armor)',
         'Curing spells don\'t restore the temporary hit points: only rejuvenate eidolon does (official FAQ). You count as an outsider or your own '
         'type, whichever is worse. Dismissal and banishment end the fusion. Summon monster only while unfused.'],
    ], [0.38, 0.27, 0.35])
    c.h('Archetype pairs that work')
    c.table(['Pair', 'Why'], [
        ['Soulbound Summoner + Twinned Summoner', 'Unchained. One changes the eidolon and life link, the other the shield ally line: check the eidolon '
                                                  'changes don\'t conflict (twinned subtype). Ask your GM.'],
        ['Master Summoner + Evolutionist', 'Core. No overlap; a rebuildable half-level eidolon beside a horde. The halved eidolon makes it a summoner first.'],
        ['Construct Caller + Fey Caller', 'Both set the eidolon\'s subtype (inevitable and fey): they don\'t combine.'],
        ['Synthesist + anything that changes shield ally or maker\'s call', 'They overlap: the synthesist replaces both.'],
    ], [0.36, 0.64])
