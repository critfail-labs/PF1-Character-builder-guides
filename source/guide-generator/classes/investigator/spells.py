"""Investigator tome: extracts 1st to 6th. The investigator list (spell class 'investigator') is the alchemist formula list. Notes are
written from each spell's text in builder-ref and weighed for an investigator who drinks extracts on themself: personal and touch buffs
first, then skills, defense and travel. Every rated name and level was checked against the investigator list in builder-ref.
"""


def spells(g, ask):
    c = g.chapter('Extracts, 1st to 6th Level', 'The alchemist formula list, as an investigator uses it: buffs for yourself first', key='spells')
    c.bottom('Your extracts are buffs you drink. [[Shield]] and [[True Strike]] at 1st; [[Cat\'s Grace]], [[Invisibility]] and [[Blur]] at 4th; '
             '[[Haste]], [[Heroism]] and [[Displacement]] at 7th; [[Greater Invisibility]] and [[Freedom of Movement]] at 10th; polymorphs and '
             '[[Overland Flight]] later. Keep a utility slot each day for the problem you didn\'t expect: you can learn any number of formulae.')
    c.callout('tip', 'How to use extracts',
              'You know any number of formulae: two 1st-level ones + your Int modifier at 1st, one more each level, and any you copy from a '
              'wizard\'s spellbook or another alchemist\'s book. Mixing takes a minute and an extract lasts a day, so prepare buffs in the morning '
              'and drink them when needed (a standard action). Extracts work only for you: [[Infusion]] lets an ally drink one. Spells with a focus '
              'component can\'t be made into extracts. Through your class you can\'t use wands or staves (official FAQ): a scroll or wand needs Use '
              f'Magic Device (Ask Your GM #{ask["wands"]}).')
    c.p('Each level starts with the rated extracts, best first. After the table, every other formula on the investigator list at that level '
        'appears by name with a link to its rules. Tags: **buff** attack or damage, **def** defense, **skill** skills, **move** movement, **shape** '
        'polymorph, **heal** healing, **util** utility. Most are personal (*self*); touch extracts still work only on you unless infused.', 'small')
    c.spells(1, '''
5 | Shield | +4 shield AC and immunity to magic missile for a minute a level. Your best defense in light armor. **def** |
4 | True Strike | +20 on your next attack: a sure hit for a big studied strike. With infusion, an ally\'s sure hit (official FAQ). **buff** |
4 | Heightened Awareness | +2 Perception and trained Knowledge for 10 minutes a level; dismiss for +4 initiative. **skill** |
4 | Enlarge Person | Large: reach and +2 Str, –2 Dex. For a reach or Strength build only. **buff** |
4 | Cure Light Wounds | Healing in a pinch; buy potions for between fights. **heal** |
4 | Disguise Self | Change your look for 10 minutes a level: the detective\'s cover. **skill** |
3 | Anticipate Peril | An insight bonus on your next initiative equal to caster level (max +5). **buff** |
3 | Expeditious Retreat | +30 ft. speed for a minute a level. **move** |
3 | Comprehend Languages | Read the coded letter. **util** |
3 | Identify | +10 on Spellcraft to identify items. **util** |
3 | Keen Senses | +2 Perception and low-light vision. **skill** |
3 | True Skill | Half your caster level on your next check with one skill. **skill** |
3 | Long Arm | +5 ft. reach for a minute a level: attack from outside a foe\'s reach. **buff** |
3 | Polypurpose Panacea | Several small effects: stay awake, see clearly, sober up. **util** |
3 | Blurred Movement | Blur while you move: safer approaches. **def** |
3 | Reduce Person | Small: +2 Dex. For a Dex build, and for squeezing through. **buff** |
2 | Jump | Better jumps. **move** |
2 | Ant Haul | Triple carrying capacity. **util** |
''')
    c.spells(2, '''
5 | Cat\'s Grace | +4 Dex for a minute a level: attack, AC and Reflex for a finesse investigator. **buff** |
4 | Invisibility | Invisible until you attack: scout or open with a studied strike. **util** |
4 | Blur | 20% miss chance against you. **def** |
4 | Alter Self | Small or Medium humanoid forms: +2 Str or Dex and a disguise. **shape** |
4 | Perceive Cues | +5 Perception and Sense Motive for 10 minutes a level. **skill** |
4 | Investigative Mind | Roll twice on Knowledge, Sense Motive and Spellcraft, uses equal to caster level. **skill** |
4 | Fox\'s Cunning | +4 Int: Int skill checks and extract DCs. **skill** |
3 | Barkskin | Natural armor +2, rising with level. **def** |
3 | See Invisibility | See invisible creatures for 10 minutes a level. **util** |
3 | Restoration, Lesser | Ends ability damage and fatigue. **heal** |
3 | Ablative Barrier | +2 armor (doesn\'t stack with armor) and soaks lethal damage into nonlethal. **def** |
3 | Spider Climb | Walk on walls and ceilings. **move** |
3 | Levitate | Rise and fall. **move** |
3 | Darkvision | See in the dark for hours. **util** |
3 | Detect Thoughts | Read surface thoughts: the interrogation extract. **skill** |
3 | False Life | Temporary hit points. **def** |
3 | Bull\'s Strength | +4 Str. For a Strength build. **buff** |
3 | Delay Poison | Ignore poison for an hour a level. **heal** |
3 | Acute Senses | +10 Perception (+20 at 8th). **skill** |
2 | Resist Energy | Resistance 10 to one energy. **def** |
2 | Aram Zey\'s Focus | Reroll a failed Disable Device. **skill** |
''')
    c.spells(3, '''
5 | Haste | One extra attack in a full attack, +1 attack and AC, +30 ft. On you alone unless infused. **buff** |
5 | Heroism | +2 on attacks, saves and skill checks for 10 minutes a level. All day long. **buff** |
4 | Displacement | 50% miss chance against you. **def** |
4 | Fly | Fly at 60 ft. **move** |
4 | Hypercognition | Recall anything: an insight bonus equal to caster level (max +10) on a Knowledge check made instantly. **skill** |
4 | Monstrous Physique I | Monstrous humanoid forms with climb or fly speeds and natural attacks. **shape** |
4 | Beast Shape I | Animal forms: pounce, climb, swim or fly. **shape** |
3 | Gaseous Form | Escape anything. **move** |
3 | Remove Curse | Lift a curse. **heal** |
3 | Remove Disease | Cure a disease. **heal** |
3 | Protection from Energy | Absorb 12 points of one energy a level. **def** |
3 | Nondetection | Hide from divinations. **util** |
3 | Arcane Sight | See and identify magic auras. **util** |
3 | Seek Thoughts | Scan a crowd\'s thoughts for an answer. **skill** |
3 | Tongues | Speak any language. **util** |
3 | Water Breathing | Breathe water. **util** |
3 | Cure Serious Wounds | Bigger healing. **heal** |
3 | Countless Eyes | Can\'t be flanked. **def** |
''')
    c.spells(4, '''
5 | Invisibility, Greater | Stay invisible while you attack: every foe is flat-footed and studied strikes land. **buff** |
5 | Freedom of Movement | Immune to grapple, paralysis and slow. **def** |
4 | Stoneskin | DR 10/adamantine. Costly: 250 gp of diamond dust each. **def** |
4 | Death Ward | Immune to death effects and negative levels. **def** |
4 | Restoration | Ends negative levels and ability drain. **heal** |
4 | Universal Formula | Duplicate any formula of 3rd level or lower you know. **util** |
4 | Discern Lies | Know when a target lies. **skill** |
4 | Elemental Body I | Elemental forms: fly as air, burrow as earth. **shape** |
3 | Arcane Eye | Scout with an invisible eye. **util** |
3 | Fire Shield | Damage those who hit you and resist cold or fire. **def** |
3 | Neutralize Poison | Ends a poison. **heal** |
3 | Spell Immunity | Immunity to a few named spells. **def** |
3 | Cure Critical Wounds | Bigger healing. **heal** |
3 | Echolocation | Blindsight 40 ft. **util** |
3 | Dragon\'s Breath | A cone or line of energy. Your rare damage extract. **util** |
''')
    c.spells(5, '''
4 | Overland Flight | Fly for hours a level. **move** |
4 | Polymorph | Animal, elemental, humanoid, magical beast or plant forms. **shape** |
4 | Spell Resistance | SR 12 + caster level. **def** |
4 | Stoneskin, Communal | Stoneskin split into rounds. **def** |
4 | Elude Time | Time stops for you: no force can harm you. An emergency escape. **def** |
3 | Delayed Consumption | Drink an extract now and trigger it later as an immediate action. **util** |
3 | Sending | A message across any distance. **util** |
3 | Contact Other Plane | Ask a power questions (you can\'t take 10 on the Int check, official FAQ). **util** |
3 | Dream | Send a message in a dream. **util** |
3 | Planar Adaptation | Survive another plane. **util** |
''')
    c.spells(6, '''
5 | Transformation | +4 Str, Dex and Con, +4 natural armor, +5 Fort and BAB equal to your character level for a round a level. Uses a potion of bull\'s strength each time; no extracts while it lasts. **buff** |
4 | True Seeing | See through illusions, invisibility and disguises (and phantasmal killer, official FAQ). **util** |
4 | Heal | Heals 10 a level and ends many conditions. **heal** |
4 | Giant Form I | Large or Huge giant forms. **shape** |
4 | Form of the Dragon I | A Large dragon with flight and breath. **shape** |
3 | Shadow Walk | Fast travel through the Plane of Shadow. **move** |
3 | Mislead | Greater invisibility and a decoy. **def** |
3 | Statue | Turn to stone at will. **def** |
3 | Analyze Dweomer | Learn an item\'s or effect\'s full properties. **util** |
3 | Wind Walk | Travel as a cloud. **move** |
''')
