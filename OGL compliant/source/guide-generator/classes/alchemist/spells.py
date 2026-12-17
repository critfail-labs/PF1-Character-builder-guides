"""Alchemist tome: extracts 1st to 6th. Rated formulae first at each level, then every other formula on the alchemist list by name
(added by the generator).

Each note was written from the spell's text in builder-ref (bq.py get NAME --type spell --text). Levels are the alchemist levels.
An extract affects only the drinker unless the alchemist has the infusion discovery, so ally-targeted spells are rated as self-buffs
here, with a note where infusion matters.
"""


def spells(g, ask):
    c = g.chapter('Extracts, 1st to 6th Level', 'The alchemist formula list: self-buffs first, then healing, utility and forms', key='spells')
    c.bottom('Your extracts are the wizard\'s best self-buffs. Every alchemist wants [[Shield]], [[Enlarge Person]] (brute), [[Barkskin]], '
             '[[Invisibility]], [[Haste]], [[Displacement]], [[Heroism]], [[Greater Invisibility|greater invisibility]], [[Freedom of Movement]], '
             '[[Stoneskin]] and later [[Polymorph]] and [[Transformation]]. With [[Infusion]] they go to the party too.')
    c.p('Each level starts with the rated formulae, best first. After the table, every other formula on the alchemist list at that level appears by '
        'name with a link to its rules. You get 1st-level extracts at 1st, 2nd at 4th, 3rd at 7th, 4th at 10th, 5th at 13th and 6th at 16th, at '
        'caster level = alchemist level, and you need Int 10 + the extract level. Every extract is personal: "touch" spells work only on you '
        'unless you have [[Infusion]]. Tags: **bomb** for a bomber, **melee** for a brute, **def** defense, **heal** healing, **mob** movement, '
        '**util** utility, **form** shapechanging, **face** social and skills.', 'small')
    c.spells(1, '''
5 | Shield | +4 shield AC and immunity to magic missile for a minute a level. The best defense at 1st level. **def** |
5 | Enlarge Person | Large: +2 Str, reach and bigger natural attacks for a minute a level. The brute\'s first extract. **melee** |
4 | Targeted Bomb Admixture | For a round a level, your bombs hit only their target (no splash) but add twice your Int to damage. **bomb** |
4 | True Strike | +20 on your next attack: lands the bomb that must hit, or a blinding bomb. An official FAQ lets you infuse it for an ally. **bomb** |
4 | Cure Light Wounds | Healing, and wands of it work for you. Infused for the party with [[Infusion]] (or always, as a chirurgeon). **heal** |
4 | Reduce Person | Small: +2 Dex, +1 attack and AC. A good Dex bomber\'s buff. **bomb** |
4 | Heightened Awareness | +2 Perception and trained Knowledge for 10 minutes a level, and you can end it for +4 initiative. **util** |
4 | Expeditious Retreat | +30 ft. speed for a minute a level: stay out of reach. **mob** |
3 | Bomber\'s Eye | +10 ft. range for thrown weapons and +1 insight to hit with them for a round a level. **bomb** |
3 | Long Arm | +5 ft. reach. With [[Enlarge Person]], 15 ft. **melee** |
3 | Shock Shield | +2 shield AC; end it early to deal electricity damage nearby. **def** |
3 | Blurred Movement | Blur only while you move 10 ft. or more: protects against attacks of opportunity. **def** |
3 | Abjuring Step | Take two 5-ft. steps a round while drinking and throwing. **mob** |
3 | Disguise Self | Look like someone else for 10 minutes a level. **face** |
3 | Jump | +10 or more on jumps. **mob** |
3 | Keen Senses | +2 Perception and low-light vision. **util** |
3 | Anticipate Peril | An insight bonus on your next initiative roll. **util** |
3 | Adhesive Spittle | Spit a tanglefoot bag that needs no attack roll. **util** |
3 | Firebelly | Fire resistance 5 and a small fire breath. **util** |
3 | Endure Elements | Ignore heat and cold for a day. **util** |
3 | Comprehend Languages | Read and hear any language. **util** |
3 | Identify | +10 on Spellcraft to identify items. **util** |
2 | Stone Fist | Unarmed strikes deal 1d6 lethal and ignore some hardness. For an internal alchemist. **melee** |
2 | Linebreaker | +20 ft. on a charge and better bull rush and overrun. **melee** |
2 | Ant Haul | Triple carrying capacity. **util** |
2 | Crafter\'s Fortune | +5 luck on your next Craft check: craft alchemical items. **util** |
2 | Polypurpose Panacea | Small comforts: stay awake, sober up, ignore pain. **util** |
2 | Monkey Fish | Climb and swim speeds of 10 ft. **mob** |
2 | Touch of the Sea | Swim speed 30 ft. **mob** |
''')
    c.spells(2, '''
5 | Invisibility | Invisible for a minute a level: scout, set up a sneak attack, or get away. **def** |
5 | Barkskin | +2 natural armor enhancement, rising to +5; 10 minutes a level. Stacks with the mutagen\'s natural armor. **def** |
4 | Bull\'s Strength | +4 Str for a minute a level (stacks with a Str mutagen\'s alchemical bonus). **melee** |
4 | Cat\'s Grace | +4 Dex: attack and AC for a bomber or finesse fighter. **bomb** |
4 | Fox\'s Cunning | +4 Int for a minute a level: +2 bomb damage, DCs and Int skills. **bomb** |
4 | Alter Self | Small or Medium humanoid form: +2 size bonus to Str or Dex, and sometimes darkvision, swim or natural attacks. **form** |
4 | Blur | 20% miss chance for a minute a level. **def** |
4 | False Life | 1d10 + level temporary hit points for an hour a level. Drink it in the morning. **def** |
4 | Resist Energy | Resistance 10 (later 20 and 30) to one energy. **def** |
4 | Restoration, Lesser | Heals 1d4 ability damage and ends fatigue. **heal** |
4 | See Invisibility | See invisible creatures for 10 minutes a level. **util** |
4 | Spider Climb | Climb speed 20 ft. on walls and ceilings. **mob** |
3 | Ablative Barrier | +2 armor AC, and the first 5 lethal damage of each attack becomes nonlethal. Lasts an hour a level. **def** |
3 | Ironskin | +4 enhancement to natural armor (stacks with the mutagen\'s natural armor; not with barkskin). **def** |
3 | Bear\'s Endurance | +4 Con for a minute a level. **def** |
3 | Levitate | Rise and fall straight up. **mob** |
3 | Cure Moderate Wounds | More healing. **heal** |
3 | Delay Poison | Immune to poison for an hour a level. **heal** |
3 | Darkvision | 60 ft. darkvision for an hour a level. **util** |
3 | Protection from Arrows | DR 10/magic against ranged weapons. **def** |
3 | Pouncing Fury | Full attack with your claws at the end of a charge. With [[Feral Mutagen]], a charge is a full attack. **melee** |
3 | Fire Breath | Three cones of fire (4d6, 2d6, 1d6). Area damage before you have explosive bombs. **bomb** |
3 | Elemental Touch | Your touch deals 1d6 energy damage with a rider. For a brute who lacks claws. **melee** |
3 | Investigative Mind | Roll twice on Knowledge, Appraise, Linguistics and Spellcraft. **face** |
3 | Perceive Cues | +5 Perception and Sense Motive. **util** |
3 | Detect Thoughts | Read surface thoughts. **face** |
3 | Eagle\'s Splendor | +4 Cha: Use Magic Device and talk. **face** |
3 | Owl\'s Wisdom | +4 Wis: Will and Perception. **util** |
3 | Aid | Temporary hit points and +1 attack and fear saves. **def** |
3 | Human Potential | +2 to one ability score. **util** |
3 | Shadow Bomb Admixture | Bombs make up to four foes hit see everything as concealed (Fortitude negates). **bomb** |
3 | Touch Injection | Hold a potion, extract or poison in your body and deliver it with a touch. **util** |
3 | Hidden Dueling School Alacrity | +10 ft. speed and +1 dodge AC. **mob** |
2 | Animal Aspect | One animal trait (claws, speed, scent). **melee** |
2 | Certain Grip | +4 CMD against trips and bull rushes, and immune to disarm. **def** |
2 | Stalwart Resolve | Ignore ability damage to one score for a while. **heal** |
2 | Nondetection, Lesser | Hide from divination. **util** |
2 | Vomit Swarm | A spider swarm that attacks around you. **util** |
''')
    c.spells(3, '''
5 | Haste | An extra attack in a full attack (a bomb with [[Fast Bombs]]), +1 attack and AC, +30 ft. speed. The best 3rd-level extract. **bomb** |
5 | Displacement | 50% miss chance for a round a level. **def** |
5 | Heroism | +2 morale on attacks, saves and skills for 10 minutes a level. **def** |
4 | Fly | Fly 60 ft. for a minute a level. **mob** |
4 | Beast Shape I | Small or Medium animal: +2 Str or Dex and natural armor, with pounce, climb or scent. **form** |
4 | Protection from Energy | Absorbs 12 points per level of one energy. Choose the energy when you drink it (FAQ). **def** |
4 | Cure Serious Wounds | More healing. **heal** |
4 | Remove Curse | Ends curses (needed often at mid levels). **heal** |
4 | Monstrous Physique I | Small or Medium monstrous humanoid form with fly, climb, darkvision or scent. **form** |
4 | Nondetection | Hide from divination for an hour a level. **util** |
3 | Gaseous Form | Escape through cracks; DR 10/magic. **mob** |
3 | Tongues | Speak and understand any language. **face** |
3 | Water Breathing | Breathe water. **util** |
3 | Arcane Sight | See and identify magic auras. **util** |
3 | Remove Disease | Ends diseases. **heal** |
3 | Draconic Reservoir | Protection from energy that lets you release the stored energy into your attacks. **def** |
3 | Elemental Aura | 2d6 energy damage to everyone next to you each turn. A brute\'s aura. **melee** |
3 | Thorn Body | Attackers take 1d6 + level piercing; your unarmed strikes and grapples hurt. **melee** |
3 | Rage | +2 Str and Con, +1 Will, –2 AC. **melee** |
3 | Animal Aspect, Greater | A stronger animal trait. **melee** |
3 | Amplify Elixir | Potions and elixirs you drink are empowered for a round a level. **heal** |
3 | Bouncing Bomb Admixture | Your next bomb treats one creature in the splash as a direct hit. **bomb** |
3 | Lightning Lash Bomb Admixture | Bombs mark up to four foes; they take 1d6 electricity whenever they move far (Reflex negates). **bomb** |
3 | Countless Eyes | All-around vision: you can\'t be flanked. **def** |
3 | Resinous Skin | DR 5/piercing and a sticky coat that grabs weapons. **def** |
3 | Burst of Speed | +20 ft. speed this turn and no attacks of opportunity for moving through. **mob** |
3 | Phase Step | A short dimension door to a spot you can see. **mob** |
3 | Paragon Surge | Half-elf only: elf and human traits and a feat you qualify for. **util** |
3 | Fey Form I | Small or Medium fey form. **form** |
3 | Undead Anatomy I | Undead form with claws and a bite. **form** |
2 | Seek Thoughts | Find creatures thinking of a subject. **face** |
2 | Delay Poison, Communal | Poison immunity split among touched creatures. **heal** |
2 | Absorbing Touch | Hide a small object inside your body. **util** |
''')
    c.spells(4, '''
5 | Invisibility, Greater | Invisible while you attack, for a round a level. Foes lose their Dex to AC against a vivisectionist\'s sneak attack. **def** |
5 | Freedom of Movement | Immune to grapples, paralysis and slowing magic for 10 minutes a level. **def** |
5 | Stoneskin | DR 10/adamantine (250 gp of diamond dust). **def** |
4 | False Life, Greater | 2d10 + level temporary hit points for an hour a level. **def** |
4 | Death Ward | Immune to death effects and negative energy. **def** |
4 | Dragon\'s Breath | A dragon\'s breath weapon (cone or line, 6d6 or more). Area damage for any alchemist. **bomb** |
4 | Fire Shield | Attackers take damage; resist fire or cold. **def** |
4 | Beast Shape II | Tiny or Large animal: Large gives +4 Str, reach and pounce. **form** |
4 | Elemental Body I | Small elemental form with energy immunities. **form** |
4 | Cure Critical Wounds | More healing. **heal** |
4 | Restoration | Removes negative levels and ability drain. **heal** |
4 | Universal Formula | Becomes any formula of 3rd level or lower you know. A flexible slot. **util** |
4 | Air Walk | Walk on air for 10 minutes a level. **mob** |
4 | Spell Immunity | Immune to one spell of 4th level or lower per four levels. **def** |
3 | Persistent Vigor | Fast healing 2 and immunity to bleed, sickened and nauseated. **heal** |
3 | Viper Bomb Admixture | Bombs release vipers that bite up to four foes and poison them. **bomb** |
3 | Hobbling Bomb Admixture | Bombs cut up to three foes\' speed by 20 ft. (Fortitude negates). **bomb** |
3 | Mutagenic Touch | Pass your mutagen to another creature (half the bonus, twice the penalty). **melee** |
3 | Monstrous Physique II | Tiny or Large monstrous humanoid form. **form** |
3 | Neutralize Poison | Ends poisons. **heal** |
3 | Detonate | You explode: energy damage around you. **bomb** |
3 | Echolocation | Blindsight 40 ft. **util** |
3 | Discern Lies | Know when a creature lies. **face** |
3 | Arcane Eye | An invisible scouting eye. **util** |
3 | Bit of Luck | A small pool of luck: +1d8 on attacks or skill checks. **util** |
3 | Vitriolic Mist | Fire shield with acid. **def** |
3 | Fluid Form | Liquid body: reach, DR, and squeeze through gaps. **melee** |
2 | Earth Glide | Move through stone. **mob** |
2 | Darkvision, Greater | 120 ft. darkvision that sees through magical darkness. **util** |
''')
    c.spells(5, '''
5 | Polymorph | Alter self, beast shape II, elemental body I or plant shape I in one formula, for a minute a level. The best form extract. **form** |
4 | Overland Flight | Fly 40 ft. for an hour a level. **mob** |
4 | Spell Resistance | SR 12 + level. **def** |
4 | Beast Shape III | Huge animal or Large magical beast: +6 Str, pounce, flight. **form** |
4 | Elemental Body II | Medium elemental form. **form** |
4 | Languid Bomb Admixture | Bombs fatigue up to four foes (Will negates). **bomb** |
4 | Stoneskin, Communal | Stoneskin split among creatures you touch. **def** |
3 | Planar Adaptation | Breathe and ignore the harm of one plane. **util** |
3 | Contact Other Plane | Ask questions of a powerful being. **util** |
3 | Sending | A 25-word message to anyone. **util** |
3 | Dream | Send a message in a dream. **util** |
3 | Delayed Consumption | Drink a second extract now that takes effect when you choose. **util** |
3 | Resurgent Transformation | When you fall to 1/4 hit points, you heal and grow stronger for a while. **def** |
3 | Plant Shape I | Small or Medium plant form. **form** |
3 | Monstrous Physique III | Huge monstrous humanoid form. **form** |
3 | Undead Anatomy II | Large undead form. **form** |
3 | Fey Form II | Fey form with more abilities. **form** |
2 | Elude Time | Suspended animation: wait out danger. **util** |
2 | Air Walk, Communal | Air walk for several touched creatures. **mob** |
''')
    c.spells(6, '''
5 | Transformation | For a round a level: +4 Str, Dex and Con, +4 natural armor, +5 Fort, martial weapons, and BAB equal to your level (full BAB). You can\'t use extracts or spell items meanwhile. For a brute or vivisectionist. **melee** |
5 | True Seeing | See through illusions, invisibility and shapechanges. **util** |
4 | Heal | Heals 10 hp a level and ends many conditions. **heal** |
4 | Form of the Dragon I | Medium dragon form with flight, breath and bite. **form** |
4 | Giant Form I | Large giant form: +6 Str, rock throwing. **melee** |
4 | Legendary Proportions | One size larger with +6 Str, +4 Con, +6 natural armor and DR 10/adamantine. **melee** |
4 | Caging Bomb Admixture | A bomb\'s direct hit traps everyone in its splash area in a cube of force. **bomb** |
4 | Twin Form | A double of you that acts as you do. **util** |
4 | Elemental Body III | Large elemental form. **form** |
4 | Beast Shape IV | Huge magical beast. **form** |
3 | Shadow Walk | Fast travel through the plane of shadow. **mob** |
3 | Wind Walk | Fast travel as a cloud. **mob** |
3 | Statue | Turn to stone and back at will. **def** |
3 | Eyebite | Sicken, panic or put creatures into a coma. **util** |
3 | Mislead | Invisible, with an illusory double. **def** |
3 | Analyze Dweomer | Learn every property of a magic item. **util** |
3 | Neutralize Poison, Greater | Ends poisons, with a wider reach. **heal** |
3 | Walk through Space | Teleport 30 ft. as a move action for a round a level. **mob** |
2 | Plant Shape II | Large plant form. **form** |
2 | Monstrous Physique IV | Huge monstrous humanoid form. **form** |
2 | Borrowed Time | An extra swift action each turn, at a cost to your health. **util** |
''')
