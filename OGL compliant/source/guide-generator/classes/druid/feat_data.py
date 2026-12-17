"""Druid tome: feat rows by group (from the Druid Feat Guide v2 and Complete Guide v1.1, each checked against the feat text in the reference files)."""

FEAT_GROUPS = [
    ('Wild shape and natural attacks', '''
5 | Natural Spell | Cast spells while in wild shape. Every druid who wild shapes takes it. | lvl=5
4 | Power Attack | The main damage feat in melee forms: −1 attack for +2 damage, rising every 4 BAB; +50% on a lone primary attack. | lvl=3; eitr=X:Removed. Everyone gets Risky Strike free (same numbers, no feat), so this slot goes elsewhere.
3 | Planar Wild Shape | Spend an extra daily use to add the celestial or fiendish template to an animal form: smite, resistances and DR. | lvl=5
3 | Energized Wild Shape | Every form gains resistance 10 to one energy type and +1d6 of that energy on one natural attack. | lvl=9
3 | Mutated Shape | Every wild shape form gains one extra natural attack. | lvl=9
3 | Powerful Shape | In wild shape you count one size larger for CMB, CMD, grab, swallow whole and trample. | lvl=9
3 | Combat Reflexes | Extra attacks of opportunity with Large and Huge reach forms. | lvl=1
2 | Pacify Animal | Full-round wild empathy check makes a hostile animal or low-Int magical beast indifferent. | lvl=1
2 | Greater Wild Empathy | +2 on wild empathy, use it to intimidate, and influence one extra creature kind. | lvl=5
2 | Multiattack | Secondary natural attacks take −2 instead of −5. | lvl=5
2 | Weapon Shift | A melee weapon melds into your form: natural attacks take its damage type. | lvl=5
2 | Wild Vigor | Temporary hit points equal to your BAB when you take a form. | lvl=5
2 | Eldritch Claws | Natural weapons count as magic and silver against DR. | lvl=9
2 | Improved Weapon Shift | Natural attacks also gain the melded weapon's special abilities. | lvl=9
2 | Lunge | +5 ft. reach for a turn at −2 AC. | lvl=9
2 | Quick Wild Shape | Shape as a move action (forms of druid level −2) or swift action (−4). | lvl=9
2 | Vital Strike | Double weapon dice on a single attack-action hit; for big forms that cannot full attack. | lvl=9
2 | Grasping Strike | Your Vital Strike also entangles the target. | lvl=11
2 | Greater Weapon Shift | Natural attacks also gain the melded weapon's enhancement bonus. | lvl=11
2 | Winter's Strike | Your Vital Strike also fatigues the target. | lvl=11
2 | Improved Grapple | Grapple without provoking, +2 grapple CMB and CMD; for grab forms that already grapple well. | lvl=3; eitr=X:Removed. Unarmed Combatant (Dex 13) gives the same benefits and is a better feat.
2 | Weapon Finesse | Dex instead of Str to hit with natural attacks; only for Small and Diminutive Dex forms. | lvl=1; eitr=X:Removed. Natural attacks are always finesse weapons, so you get this free.
1 | Improved Unarmed Strike | Only as a prerequisite. | lvl=1; eitr=X:Removed, folded into Unarmed Combatant.
2 | Improved Bull Rush | No provoke and +2 on bull rush; for big forms and Awesome Blow. | lvl=3; eitr=X:Removed, merged into Powerful Maneuvers, which also covers overrun, sunder and hamstring.
2 | Improved Overrun | No provoke and +2 on overrun; for trample-style forms. | lvl=3; eitr=X:Removed, merged into Powerful Maneuvers.
1 | Improved Trip | Needs Combat Expertise and Int 13; too expensive for a druid. | lvl=3; eitr=X:Removed, merged into Deft Maneuvers (Dex 13), which a druid can afford.
1 | Combat Expertise | Int 13 and no use beyond prerequisites. | lvl=1; eitr=X:Removed. Defensive Stance is free for everyone.
1 | Dodge | +1 dodge AC. | lvl=1; eitr=2:Dodge also gives +5 AC against attacks of opportunity from movement (Mobility merged into it).
1 | Mobility | +4 AC against attacks of opportunity from moving. | lvl=1; eitr=X:Removed, merged into Dodge.
1 | Spring Attack | Move, attack, move; needs Dodge and Mobility. | lvl=7; eitr=2:Needs only Dex 13, Dodge and BAB +4, so it is cheaper.
2 | Defensive Combat Training | Use your Hit Dice instead of BAB for CMD; helps against grapples. | lvl=1
1 | Awesome Blow | Huge Str-heavy forms only; Str 25 and Improved Bull Rush. | lvl=13; eitr=1:Needs Powerful Maneuvers instead of Improved Bull Rush.
1 | Aspect of the Beast | One small permanent trait (vision, claws, a running jump or +2 initiative and Survival). | lvl=5
1 | Fast Empathy | Wild empathy takes a standard action. | lvl=5
1 | Feral Combat Training | Lets one natural weapon use feats that need Improved Unarmed Strike. | lvl=5; eitr=1:Its prerequisite Improved Unarmed Strike no longer exists. ASK YOUR GM.; ask={ASK_EITR}
1 | Shaping Focus | Wild shape counts 4 druid levels higher, up to character level; only for multiclass druids. | lvl=5
1 | Voice of Beasts | Speak with animals while in wild shape. | lvl=5
1 | Improved Natural Attack | One natural attack type deals damage one size step higher; locked to a form you have. | lvl=7
1 | Intimidate Animals | Add Wis to Intimidate against animals. | lvl=7
1 | Wild Speech | Speak normally in animal form. | lvl=7
1 | Rending Claws | +1d6 precision damage when two claws hit in one turn. | lvl=9
1 | Elemental Claws | +1d6 energy on one natural-weapon hit, once a day per 4 levels. | lvl=11
1 | Faerie's Strike | Your Vital Strike also outlines the target in faerie fire. | lvl=11
1 | Frightful Shape | Attacks in wild shape can frighten foes. | lvl=13
1 | Improved Vital Strike | Triple weapon dice on one attack. | lvl=15
'''),
    ('Casting and metamagic', '''
4 | Extend Spell | +1 level: doubles duration. Barkskin, greater magic fang and strong jaw for hours. | lvl=1
4 | Improved Initiative | +4 initiative; a controller has to act first. | lvl=1
4 | Quicken Spell | +4 levels: cast as a swift action. A quickened entangle or obscuring mist plus a full spell each round. | lvl=9
3 | Spell Focus | +1 DC for one school; conjuration for Augment Summoning, transmutation for baleful polymorph. | lvl=1
3 | Dazing Spell | +3 levels: creatures damaged by the spell are dazed. | lvl=7
3 | Fey Spell Lore | Adds enchantment and illusion spells (charm person, invisibility, confusion and more) to your list. | lvl=1
3 | Persistent Spell | +2 levels: targets who save must save again; strong on baleful polymorph. | lvl=5
3 | Rime Spell | +1 level: cold damage also entangles. | lvl=3
3 | Preferred Spell | Cast one chosen spell spontaneously from any slot of equal or higher level. | lvl=5
3 | Divine Interference | Give up a prepared spell to make an enemy reroll a hit on an ally. | lvl=11
3 | Hidden Frontier Tattoo | +1 caster level for one school where you have Spell Focus, and a cantrip-like spell-like ability. | lvl=1
2 | Bouncing Spell | +1 level: redirect a single-target spell that fails. | lvl=1
2 | Cherry Blossom Spell | +3 levels: damaged creatures take 2 damage to three physical or three mental abilities. | lvl=1
2 | Combat Casting | +4 concentration to cast defensively. | lvl=1
2 | Elemental Focus | +1 DC for spells of one energy type. | lvl=1
2 | Elemental Spell | +1 level: change a spell's energy type. | lvl=1
2 | Empower Spell | +2 levels: +50% to variable numbers. | lvl=1
2 | Heighten Spell | Cast a spell as a higher-level spell. | lvl=1
2 | Intensified Spell | +1 level: raises a damage spell's dice cap by 5 levels. | lvl=1
2 | Lingering Spell | +1 level: an instantaneous area spell lingers a round. | lvl=1
2 | Maximize Spell | +3 levels: maximum results. | lvl=1
2 | Reach Spell | +1 level per range step. | lvl=1
2 | Spell Penetration | +2 against spell resistance. | lvl=1
2 | Widen Spell | +3 levels: doubles a burst, emanation or spread. | lvl=1
2 | Flaring Spell | +1 level: fire, light or electricity spells also dazzle. | lvl=1
2 | Sickening Spell | +2 levels: damaged creatures are sickened. | lvl=1
2 | Thundering Spell | +2 levels: damaged creatures are deafened. | lvl=1
2 | Greater Spell Focus | Another +1 DC in the same school. | lvl=3
2 | Greater Spell Penetration | Another +2 against SR. | lvl=3
2 | Sacred Geometry | Free metamagic through a math ritual. Slows play, and many tables ban it. | lvl=3
2 | Selective Spell | +1 level: exclude some targets from an area spell. | lvl=11
2 | Spell Perfection | One chosen spell gets one metamagic feat free. | lvl=15
1 | Enlarge Spell | +1 level: doubles range. | lvl=1
1 | Eschew Materials | Ignore cheap material components. | lvl=1
1 | Silent Spell | +1 level: no verbal component. | lvl=1
1 | Studied Spell | +2 levels: ignore racial energy resistance after a Knowledge check. | lvl=1
1 | Verdant Spell | +2 levels: mind-affecting spells work only on plant creatures. | lvl=7
'''),
    ('Summoning', '''
5 | Augment Summoning | Every summoned creature gets +4 Str and +4 Con: about +2 to hit and damage and +2 hp per Hit Die. | lvl=1
4 | Superior Summoning | One extra creature whenever a summon brings more than one. | lvl=5
3 | Summon Guardian Spirit | Adds one remembered guardian spirit creature to your SNA III list, lasting 1 minute per level. | lvl=5
2 | Summon Plant Ally | Adds leshys and other plant creatures to your SNA lists. | lvl=1
2 | Moonlight Summons | Summons count as silver against DR and are immune to confusion and sleep. | lvl=3
2 | Spontaneous Metafocus | Metamagic summon nature's ally keeps its normal casting time; needs Cha 13. | lvl=3
2 | Starlight Summons | Summons count as cold iron and gain Blind-Fight in darkness. | lvl=3
2 | Sunlight Summons | Summons count as magic and are immune to blindness and dazzling. | lvl=3
2 | Ferocious Summons | Half-orc or orc only: summons gain ferocity. | lvl=5
2 | Versatile Summon Nature's Ally | Instead of Augment's bonus, give summoned animals a template. | lvl=5
2 | Proxy Summoning | A creature you summoned can carry your touch spell and deliver it. | lvl=5
2 | Retributive Summoning | When you counter an enemy's summoning spell, you summon creatures of your own. | lvl=5
1 | Nimble Natural Summons | Hidden Hunt God worshipers only; summons move through undergrowth at full speed. | lvl=7
'''),
    ('Companion feats you take', '''
3 | Animal Soul | Refuse spells and effects that could not affect both your type and an animal. | lvl=1
3 | Celestial Servant | Aasimar only: the companion gains the celestial template and becomes a magical beast. | lvl=1
3 | Evolved Companion | One 1-point eidolon evolution for the companion. | lvl=1
3 | Totem Beast | The companion permanently gains one hunter animal aspect. | lvl=1
3 | Improved Share Spells | Non-instantaneous spells you cast on yourself also affect the companion nearby. | lvl=11
2 | Curious Companion | Plant and vermin companions become legal choices. | lvl=1
2 | Improved Spell Sharing | Teamwork: split a spell with an adjacent companion. | lvl=1
2 | Mounted Combat | A Ride check negates a hit on your mount once a round. | lvl=1
2 | Pack Tactics | The companion counts as having your teamwork feats. | lvl=1
2 | Spirit's Gift | Once a day, give the companion a shaman spirit animal ability. | lvl=1
2 | Undersized Mount | Ride a companion of your own size. | lvl=1
2 | Vermin Heart | Animal-only spells work on vermin, and wild empathy too. | lvl=1
2 | Distant Spell Link | Share spells works at close range. | lvl=3
2 | Stalker's Focus | Once a day, you or the companion gain one hunter animal focus. | lvl=3
2 | Beast Rider | Half-orc or orc only. | lvl=7
2 | Beast Speaker | Choose a magical beast companion from a short list. | lvl=7
2 | Bully Breed | The companion intimidates as you do. | lvl=4
1 | Beastmaster Style | Immediate action: Handle Animal to negate a hit on the companion. | lvl=1
1 | Boon Companion | Companion counts 4 levels higher, capped at character level; only for multiclass druids. | lvl=1
1 | Corpse Companion | Ghoul only. | lvl=1
1 | Genie-Touched Companion | A genie-touched horse companion. | lvl=1
1 | Huntmaster | Human only: +2 Handle Animal and Knowledge (nature) with a bird, dog, small cat or horse companion, which counts one level higher. | lvl=1
1 | Vermin Companion | Adds vermin to your companion list; needs Vermin Heart. | lvl=3
1 | Beastmaster Salvation | Use your Handle Animal result for the companion's save. | lvl=5
1 | Monstrous Companion | Trade the companion for a magical-beast cohort. | lvl=7
1 | Ooze Companion | Adds oozes to your companion list from 7th; needs Ooze Whisperer. | lvl=7
1 | Beastmaster Ire | Bonus against a foe that attacks your companion. | lvl=9
1 | Vampiric Companion | Dhampir or vampire only. | lvl=11
'''),
    ('Teamwork with your companion', '''
2 | Paired Opportunists | +4 on attacks of opportunity while adjacent; foes that provoke from one partner provoke from both. | lvl=1
2 | Share Healing | Split healing you receive with the adjacent companion. | lvl=1
2 | Outflank | Flanking bonus becomes +4. | lvl=7
1 | Escape Route | The partner can move past you without provoking. | lvl=1
1 | Linnorm Hunter Style | +2 on attacks of opportunity after your partner hits. | lvl=1
1 | Pack Flanking | You flank any foe you both threaten while adjacent. | lvl=3; eitr=1:Its prerequisite Combat Expertise no longer exists. ASK YOUR GM.; ask={ASK_EITR}
1 | Precise Strike | +1d6 precision damage while flanking with the partner. | lvl=3
1 | Broken Wing Gambit | Bait a foe into provoking from your partners. | lvl=5
1 | Coordinated Charge | Charge as an immediate action when your partner charges. | lvl=15
'''),
    ('General, healing and item creation', '''
4 | Craft Wondrous Item | Belts, headbands and cloaks at half price; the best item feat for anyone. | lvl=3
4 | Leadership | A cohort and followers. Often banned or limited. | lvl=7; ask={ASK_LEAD}
3 | War Blessing | Two warpriest minor blessings tied to your domain. | lvl=1
2 | Warrior Priest | +1 initiative and +2 concentration to cast defensively. | lvl=1
2 | Healer's Hands | Treat deadly wounds faster and more often. | lvl=1
2 | Incredible Healer | Treat deadly wounds heals more. | lvl=5
2 | Signature Skill | Unlocks a skill's special abilities (the Unchained skill unlocks). | lvl=5
2 | Armor Proficiency, Heavy | Druids cannot wear metal, but ironwood and dragonhide work. | lvl=1
2 | Lightning Reflexes | +2 Reflex, your weak save. | lvl=1
2 | Scribe Scroll | Scrolls of situational spells. | lvl=1
2 | Toughness | +3 hp, +1 per Hit Die past 3. | lvl=1
2 | Brew Potion | Potions of your buffs. | lvl=3
2 | Craft Magic Arms and Armor | Wild armor and ironwood armor. | lvl=5
2 | Craft Wand | Wands of cures and buffs. | lvl=5
2 | Cultivate Magic Plants | Magic plants whose fruit delivers a spell. | lvl=7
2 | Forge Ring | Rings at half price. | lvl=7
2 | Craft Staff | Staves you recharge from your own slots. | lvl=11
1 | Believer's Boon | A 1st-level cleric domain power from your deity, a few times a day; needs a deity. | lvl=1
1 | Nature Soul | +2 Knowledge (nature) and Survival. | lvl=1
1 | Domain Strike | Deliver a domain power through an unarmed strike. | lvl=3; eitr=1:It needs Improved Unarmed Strike, which no longer exists. ASK YOUR GM.; ask={ASK_EITR}
1 | Animal Ally | Only without a companion (a domain druid): a companion from a short list at character level -3. Needs Nature Soul. | lvl=5
1 | Great Fortitude | +2 Fortitude, already a strength. | lvl=1
1 | Iron Will | +2 Will, already a strength. | lvl=1
1 | Vaporous Potion | Throw a potion to give its effect at range. | lvl=5
'''),
]

# Feats the animal companion takes. Its own feat list is in the companion rules; EitR (p.34) gives a shorter list (see the EitR notes).
COMPANION_FEATS = '''
4 | Power Attack | The companion's best damage feat (Str 13). | eitr=X:Removed. Risky Strike is free for the companion.
3 | Iron Will | Companions have a poor Will save; this guards against domination and fear.
3 | Improved Natural Attack | One natural attack deals damage one size step higher (BAB +4).
3 | Armor Proficiency, Light | Barding without penalties.
3 | Armor Proficiency, Medium | Heavier barding.
3 | Improved Natural Armor | +1 natural armor; can be taken more than once. | eitr=2:Not on the EitR companion list. Needs Int 3 or GM approval.
3 | Intercept Blow | Spend an attack of opportunity to intercept a melee attack on you. | eitr=2:Not on the EitR companion list. Needs Int 3 or GM approval.
3 | Combat Reflexes | More attacks of opportunity for a Large reach companion.
3 | Improved Initiative | The companion acts sooner and flanks first.
2 | Weapon Focus | +1 attack with its main natural attack.
2 | Toughness | +3 hp, +1 per Hit Die past 3.
2 | Weapon Finesse | Dex to hit for a Dex-based companion. | eitr=X:Removed. Natural attacks are finesse weapons automatically.
2 | Agile Maneuvers | Dex to CMB on every maneuver. | eitr=2:Renamed Agile Combatant and not on the EitR companion list. Needs Int 3 or GM approval.
2 | Armor Proficiency, Heavy | Heavy barding after Medium.
2 | Blind-Fight | Reroll concealment misses.
2 | Dodge | +1 dodge AC. | eitr=3:Also gives +5 AC against attacks of opportunity from moving (Mobility merged into it).
2 | Devotion against the Unnatural | +2 morale on saves against aberrations, outsiders and undead.
2 | Disruptive Companion | Harder for enemies to cast in the companion's reach.
2 | Flyby Attack | Move, attack and keep moving for a flier.
2 | Forceful Charge | Free bull rush when the companion hits on a charge. | eitr=1:Its prerequisites Improved Bull Rush and Power Attack no longer exist. ASK YOUR GM.; ask={ASK_EITR}
2 | Greater Tenacious Hunter | Perception as a swift action and pinpoint invisible foes.
2 | Hefty Brute | The companion counts one size larger for CMB, CMD and grab.
2 | Improved Intercept Blow | The companion takes all the intercepted damage.
2 | Spell Sponge | Harmless spells you share with the companion last twice as long.
1 | Improved Bull Rush | Bull rush without provoking. | eitr=X:Removed. Take Powerful Maneuvers.
1 | Improved Overrun | Overrun without provoking. | eitr=X:Removed. Take Powerful Maneuvers.
1 | Mobility | +4 AC against attacks of opportunity from moving. | eitr=X:Removed, merged into Dodge.
1 | Spring Attack | Move, attack, move. | eitr=2:Cheaper (Dex 13, Dodge, BAB +4) and on the EitR list.
1 | Great Fortitude | Already a strong save.
1 | Lightning Reflexes | Evasion covers most of this.
1 | Feral Grace | A Dex-based companion adds 1/4 its Hit Dice to damage with one natural attack. | eitr=1:Its prerequisite Weapon Finesse no longer exists. ASK YOUR GM.; ask={ASK_EITR}
1 | Ferocious Beast | The companion demoralizes using half your level.
1 | Ferocious Feint | The companion feints as a move action, using half your level instead of its Cha.
1 | Friendly Face | Similar animals start friendlier.
1 | Reflexive Interception | An evasion companion shields you from a Reflex effect.
1 | Share Feature | The companion gains one of your class features.
1 | Tenacious Hunter | Perception bonuses for finding hidden foes.
1 | Endurance | Rarely matters.
1 | Run | Rarely matters.
1 | Stealthy | Only for a scout companion.
'''
