"""Druid tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every summary below comes from the FAQ text attached to the entry in the reference files.
FAQS = [
    ('Augment Summoning on spell-like abilities', 'It applies to creatures summoned with a summon nature\'s ally spell-like ability too.',
     ['Augment Summoning']),
    ('Quicken a summon', 'Spells with a casting time of 1 round (summon nature\'s ally) or 1 full round can be quickened. It costs four spell levels.',
     ['Quicken Spell']),
    ('Selective Spell is for instantaneous spells', 'It works only on spells with an instantaneous duration, not on lasting areas like entangle '
     'or sleet storm.', ['Selective Spell']),
    ('Wild armor has penalties in form', 'If melded armor gives you any benefit (as wild armor does), you take its armor check penalty, speed '
     'reduction and spell failure in your new form. Armor that gives no benefit while melded has no penalties.', ['Wild']),
    ('Amulet of mighty fists and speed', 'A speed amulet doesn\'t give an extra attack with each natural weapon.', ['Amulet of Mighty Fists']),
    ('Vital Strike needs the attack action', 'It works neither on a charge nor with Spring Attack, so not with pounce.', ['Vital Strike']),
    ('Celestial Servant changes type only', 'The companion becomes a magical beast with the celestial template; its Hit Dice, saves and skill ranks '
     'don\'t change.', ['Celestial Servant']),
    ('Awaken keeps the animal\'s numbers', 'An awakened companion becomes a magical beast in type only; its 2 new Hit Dice are d8s.', ['Awaken']),
    ('Magic fang on an unarmed strike', 'A creature\'s unarmed strike is its whole body, so one magic fang covers all its unarmed strikes.',
     ['Magic Fang']),
]

TRAPS = [
    ['Wild shape gives you the whole monster', 'You get only what the matching beast shape, elemental body or plant shape spell lists. A wolf '
     'form doesn\'t trip until beast shape II (6th); a big cat doesn\'t rake until beast shape III (8th).'],
    ['You can cast in animal form', 'Not without [[Natural Spell]]. Take it at 5th if you will ever shift in a fight.'],
    ['A druid can wear any non-metal armor', 'Only padded, leather or hide (darkleaf cloth counts), or wood treated with ironwood, and only wooden '
     'shields. Metal shuts off your spells and supernatural abilities for 24 hours.'],
    ['Spontaneous casting gives cures', 'A druid converts prepared spells into summon nature\'s ally only. The [[Restorer]] archetype changes that.'],
    ['The companion obeys you in a fight', 'It acts on its own tricks; pushing it costs Handle Animal checks and actions. Teach attack, guard and '
     'heel with its bonus tricks.'],
    ['Feats work in every form', 'A feat that needs a claw, three natural attacks or a high Strength works only while your form meets it.'],
    ['A domain is as good as a companion', 'A domain gives one spell a day per spell level and a few powers; a companion is a second combatant. '
     'Most druids should take the companion.'],
    ['Your gear works in wild shape', 'It melds into an animal, elemental or plant form. Items with constant bonuses (belt, headband, cloak of resistance, amulet of mighty fists) keep working; armor and shield bonuses stop unless the item has the [[Wild]] ability, and items you activate can\'t be used.'],
    ['A tyrannosaurus or roc form', 'Wild shape tops out at Huge animals: a Gargantuan tyrannosaurus or roc is not a legal form.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Power Attack and the maneuver feats are gone (Risky Strike and Powerful Maneuvers instead), and the companion uses the EitR feat list.'],
    ['Spontaneous progression option (R0005, adopted)', 'A prepared caster may use sorcerer spell progression instead, with its boons and flaws '
     '(more slots, fewer spells known). For a druid that means picking spells known from the druid list; agree how spontaneous summoning works '
     'with it before you choose.'],
    ['25-point buy (R0006, adopted)', 'The Gambit uses 25-point buy. The Build Paths use it; the sample builds keep the 20 points of their source, so add 5 points (Con or Dex '
     'for most druids) to them.'],
    ['Unchained is used (R0004, adopted)', 'The druid has no Unchained version, so this changes little: Unchained feats such as Signature Skill are options.'],
    ['World spells for druids (R0034, R0035, R0037)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally, or take one), Four '
     'Layered Insight (druid 1: learn a creature\'s plan for its next action) and Lily Brush (Plant domain 1: a line of entangling flowers that is '
     'difficult terrain). HOUSE RULE: read the full text in the Gambit rules.'],
]

EITR_INTRO = ('EitR doesn\'t touch druid spells, wild shape or the companion itself. It changes the martial feats a wild shape brawler and a '
              'companion take: Power Attack and the maneuver feats are removed or merged, Risky Strike is free, and natural attacks are always '
              'finesse.')

EITR_ROWS = [
    ['Power Attack', 'Removed; Risky Strike is a free combat option with the same numbers.', 'A brawler and every companion save a feat. Take '
     'Powerful Maneuvers instead for bull rush, overrun, hamstring and sunder.', 'App. I, II'],
    ['Improved Bull Rush, Improved Overrun', 'Merged into Powerful Maneuvers (Str 13, BAB +1).', 'Huge forms and companions push and trample '
     'without provoking for one feat.', 'App. I'],
    ['Improved Grapple, Improved Unarmed Strike', 'Merged into Unarmed Combatant (Dex 13).', 'Grab forms grapple better; Feral Combat Training '
     'and Domain Strike lose their prerequisite (ASK YOUR GM).', 'App. I'],
    ['Combat Expertise, Improved Trip', 'Replaced by Deft Maneuvers (Dex 13); Defensive Stance is free.', 'Trip forms and Pack Flanking (which '
     'needed Combat Expertise) need a ruling.', 'App. I'],
    ['Weapon Finesse, Agile Maneuvers', 'Natural attacks are always finesse; Agile Maneuvers is renamed Agile Combatant.', 'Small Dex forms and Dex '
     'companions hit with Dex for free.', 'App. I'],
    ['Dodge and Mobility', 'Merged into Dodge; Spring Attack needs only Dex 13, Dodge and BAB +4.', 'Hit-and-run flyers cost a feat less.', 'App. I'],
    ['Scorpion Stance', 'Bull rush, hamstring, overrun or trip foes two sizes larger; count one size larger while grappling. Prerequisites read '
     '"Unarmed Combatant, Deft Maneuvers or Powerful Maneuvers".', 'Sample Build B takes it at 13th reading this as any one of the three; ASK '
     'YOUR GM, and how it stacks with Powerful Shape.', 'Feats'],
    ['Animal companion feats', 'A shorter list: Acrobatic, Armor Proficiency, Athletic, Blind-Fight, Combat Reflexes, Diehard, Dodge, Endurance, '
     'Great Fortitude, Improved Initiative, Improved Natural Attack, Intimidating Prowess, Iron Will, Lightning Reflexes, Powerful Maneuvers, Run, '
     'Skill Focus, Spring Attack, Stealthy, Toughness, Weapon Focus. Int 3 or more: any feat.', 'Improved Natural Armor and the companion-only '
     'feats (Intercept Blow and others) need Int 3 or your GM\'s approval.', 'App. III'],
    ['Monster feat swap table', 'EitR swaps removed feats in monster stat blocks (Improved Trip becomes Greater Trip, Power Attack becomes '
     'Powerful Maneuvers, Weapon Finesse becomes Agile Combatant).', 'Applying it to feats a domain, archetype or companion grants is a table '
     'call (ASK YOUR GM).', 'Table 2-3'],
]
