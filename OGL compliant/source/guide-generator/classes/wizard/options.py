"""Wizard tome: arcane schools, arcane bond and familiars, arcane discoveries, archetypes."""


def schools(g):
    c = g.chapter('Arcane Schools', 'Your school decides your powers, your extra slots and the schools you give up', key='schools')
    c.bottom('Conjuration (or its teleportation focus) and divination are the two strongest picks. Illusion and transmutation follow; '
             'transmutation (shapechange focus) is the school for a melee wizard. Universalist trades away the extra slots.')
    c.rated('school', '''
5 | Conjuration School | Summoner's charm (longer summons), acid dart, dimensional steps at 8th. The best school list: almost every control spell is here. | community=Iluzry 4/5
5 | Divination School | Forewarned (always act in the surprise round, +1/2 level initiative), diviner's fortune touch buff, scrying adept. The best powers. | community=Iluzry 4/5
4 | Illusion School | Extended illusions, blinding ray and, at 8th, invisibility field: swift-action greater invisibility for rounds equal to your level. The sniper's school if you are not a Spellslinger. | community=Iluzry 4/5
4 | Transmutation School | Physical enhancement (+1 to a physical score, rising), telekinetic fist and, at 8th, change shape (beast shape II or elemental body I for rounds equal to your level; III/II at 12th). Great buffs on the list. | community=Iluzry 3/5
4 | Void (Elemental School) | Five-elements school: +2 insight on saves against spells, reveal weakness (AC and save penalty) and an ally aura at 8th. Only one opposed element. | community=Iluzry 5/5
3 | Abjuration School | Energy resistance, protective ward (party deflection AC) and energy absorption at 6th. Solid defence, weak school list. | community=Iluzry 2/5
3 | Evocation School | Intense spells (+1/2 level damage), force missile and elemental wall at 8th. The blaster's school. | community=Iluzry 2.5/5
3 | Air (Elemental School) | Air supremacy (Fly bonus, fly at will from 10th), lightning flash, cyclone at 8th. Strong for a flying sniper. | community=Iluzry 4/5
3 | Metal (Elemental School) | Iron skin (+2 armor bonus for 10 minutes, rising) and metal rending (+1/2 level damage against metal-armored foes). Shrapnel burst at 8th. |
3 | Wood (Elemental School) | Flexible enhancement (+1 Dex, Con or Wis, rising), a splintered spear that uses Int to hit, and cooperative defense at 8th. |
2 | Aether (Elemental School) | Telekinetic protection (swift-action DR 5/magic) and receptive vibrations at 8th. A thin spell list. |
2 | Earth (Elemental School) | Earth supremacy (CMD against maneuvers), acid cloud and earth glide at 8th. |
2 | Fire (Elemental School) | Fire resistance, a fire jet line and dancing flame at 8th. Evocation does the same job better. |
2 | Water (Elemental School) | Cold blast around you, a wave at 8th. Swim and breath-holding are its best parts. |
2 | Necromancy School | Power over undead (Command or Turn Undead), grave touch and life sight. Needs an undead-focused campaign. | community=Iluzry 3.5/5
2 | Enchantment School | Enchanting smile, dazing touch, aura of despair at 8th. Many foes are immune to mind-affecting magic. | community=Iluzry 1.5/5
2 | Universalist School | No extra slots and no opposition schools. Metamagic mastery at 8th is good but rarely worth the lost slots. | community=Iluzry 1/5
''', title='Core and elemental schools')
    c.p('Elemental schools replace the two opposition schools with one opposed element (air against earth, fire against water, and so on; the five-elements '
        'schools oppose one of their own). Each adds a few spells to your list.', 'small')
    c.h('Focused schools')
    c.p('A focused school keeps its parent school (slots, spell list, opposition schools) and swaps one or two school powers. Each row names what it replaces.', 'small')
    c.rated('school', '''
5 | Teleportation School | Conjuration: shift (swift-action short teleport, 3 + Int a day) replaces acid dart. The sample build's school. | db=Conjuration School; src=Advanced Player's Guide
5 | Foresight School | Divination: prescience (roll a d20 at the start of your turn and use it for any d20 roll before your next turn) and foretell at 8th replace diviner's fortune and scrying adept. Keeps forewarned. | db=Divination School; src=Advanced Player's Guide
4 | Creation School | Conjuration: create gear (a temporary simple object). Replaces acid dart and dimensional steps. | db=Conjuration School; src=Advanced Player's Guide
4 | Shadow School | Illusion: binding darkness (ranged-touch entangle) and shadow step (teleport through shadows). | db=Illusion School; src=Advanced Player's Guide
4 | Shapechange School | Transmutation: battleshaping (swift action: a claw, bite or gore for 1 round, +1 per four levels; two at 11th) replaces telekinetic fist. Keeps change shape. The melee wizard's school. | db=Transmutation School; src=Advanced Player's Guide
4 | Admixture School | Evocation: versatile evocation changes an energy spell's damage type; elemental manipulation at 8th. Replaces intense spells and elemental wall. | db=Evocation School; src=Advanced Player's Guide
3 | Scryer School | Divination: send senses (a scrying sensor within medium range) replaces diviner's fortune. | db=Divination School; src=Advanced Player's Guide
3 | Prophecy School | Divination: inspiring prediction (swift action, +4 luck on allies' next roll within 50 ft.) replaces forewarned and scrying adept. Loses the best divination power. | db=Divination School; src=Disciple's Doctrine
3 | Enhancement School | Transmutation: augment (+2 to an ally's ability score) and perfection of self. Replaces telekinetic fist and change shape. | db=Transmutation School; src=Advanced Player's Guide
3 | Counterspell School | Abjuration: disruption touch and counterspell mastery at 6th (immediate-action counterspell). | db=Abjuration School; src=Advanced Player's Guide
3 | Phantasm School | Illusion: terror touch and a bedeviling aura at 8th. | db=Illusion School; src=Advanced Player's Guide
3 | Deception School | Illusion: +2 Bluff and Disguise (rising) and subtle misdirection. Replaces blinding ray and extended illusions. An infiltrator's school. | db=Illusion School; src=Adventurer's Guide
2 | Banishment School | Abjuration: unstable bonds (touch: summoned creature shaken and staggered) and aura of banishment at 8th. For a campaign full of summoners and outsiders. | db=Abjuration School; src=Advanced Player's Guide
2 | Extradimension School | Conjuration: reshape space (longer extradimensional spaces) replaces summoner's charm. | db=Conjuration School; src=Black Markets
2 | Generation School | Evocation: lingering evocations and wind servant. Gives up intense spells. | db=Evocation School; src=Advanced Player's Guide
2 | Undead School | Necromancy: bolster undead allies. | db=Necromancy School; src=Advanced Player's Guide
2 | Life School | Necromancy: healing grace and share essence. A little healing, weak overall. | db=Necromancy School; src=Advanced Player's Guide
2 | Controller School | Enchantment: telepathy with charmed or dominated creatures and irresistible demand at 8th. | db=Enchantment School; src=Advanced Player's Guide
2 | Manipulator School | Enchantment: beguiling touch (charm monster on a non-hostile creature) replaces dazing touch and aura of despair. Social only. | db=Enchantment School; src=Advanced Player's Guide
2 | Hidden Capital City: Hidden Arcane Academy Crafter School | Universalist: a bonus item creation or metamagic feat at 3rd. Replaces hand of the apprentice. | db=Universalist School; src=Hidden Middle Sea Primer
''', title='')


def bond(g):
    c = g.chapter('Arcane Bond and Familiars', 'A free spell a day, or a companion that scouts and buffs you', key='bond')
    c.table(['Rating', 'Bond', 'Why'], [
        ['4', '**Bonded object**', 'One extra spell a day from your book, cast without preparing it. Amulet or ring is safest (worn, not dropped). '
                               'You can enchant it as if you had the creation feats. A weapon gish bonds a weapon.'],
        ['3', '**Familiar**', 'Alertness, a master bonus, share spells and a scout. Fragile, and you lose its benefits if it dies; strong with the right familiar archetype.'],
    ], [0.08, 0.17, 0.75], small=False)
    c.callout('note', 'Bonded object rules',
              'A bonded object must be worn or held: without it, casting needs a concentration check (DC 20 + spell level). Its daily spell cannot '
              'come from an opposition school and cannot be modified by metamagic.')
    c.h('Familiars')
    c.rated('familiar', '''
4 | Compsognathus dinosaur | Master gains +4 on initiative checks. | db=Compsognathus dinosaur
4 | Scorpion, greensting | Master gains +4 on initiative checks (within 1 mile). |
3 | Toad | Master gains 3 hit points. |
3 | Rat | Master gains +2 on Fortitude saves, your weak save. |
3 | Weasel | Master gains +2 on Reflex saves. |
3 | Fox | Master gains +2 on Reflex saves. |
2 | Cat | +3 Stealth. Good for the sniper who hides. |
2 | Hawk | +3 on sight-based Perception in bright light. |
4 | Dragon, faerie | Improved familiar: 7th, chaotic good (within 1 step). |
3 | Imp (Devil) | Improved familiar: arcane spellcaster level 7th, lawful evil. Read its Bestiary statistics before you pick it. |
3 | Pseudodragon | Improved familiar: 7th, neutral good. |
3 | Sprite | Improved familiar: 5th, chaotic neutral. The earliest improved option here. |
''', title='Familiars')
    c.rated('familiar-archetype', '''
4 | Valet | Counts as having Cooperative Crafting and shares your Craft skills and item creation feats; prestidigitation at will. The crafter's familiar. |
3 | Protector | Bodyguard and Combat Reflexes to raise your AC; at 5th it can split damage with you. Replaces alertness and improved evasion. |
3 | School Familiar | Shares only your school's spells, but casts one school cantrip at will and can use your school powers. Cannot be combined with other familiar archetypes. |
3 | Sage | Int equals 5 + your class level and all Knowledge checks untrained, at the cost of slower natural armor. |
3 | Decoy | Deceitful, mimics your voice from 7th and takes your shape (alter self) from 11th. Replaces alertness. |
2 | Mauler | A fighting familiar that cannot speak. Wizards rarely want the familiar in melee. |
''', title='Familiar archetypes')


def discoveries(g):
    c = g.chapter('Arcane Discoveries', "Every wizard-only discovery, rated", key='discoveries')
    c.callout('ask', 'Access (Ask your GM #3)',
              'Arcane discoveries come from Ultimate Magic. The rule that lets a wizard take one in place of a feat or wizard bonus feat is not written out '
              'in the reference files: confirm it with your GM. Lvl is the minimum wizard level the discovery itself sets.')
    c.rated('discovery', '''
5 | Opposition Research | One opposition school costs one slot again, and its –4 crafting penalty ends. Fixes the specialist's biggest drawback. | lvl=9; ask=3; community=Iluzry 4/5 · Professor Q 4/4
4 | Split Slot | Once a day, one open slot becomes two slots two levels lower. Turns a spare 6th into two 4ths. | ask=3; community=Iluzry 2/5 · Professor Q 1/4
4 | Time Stutter | A one-round time stop once a day (more from 15th): a free round of buffs. | lvl=10; ask=3; community=Iluzry 5/5
4 | Idealize | +2 more on enhancement bonuses your transmutations grant. Great for a [[Bull's Strength]] buffer and the shapechanger. | lvl=10; ask=3; community=Iluzry 1/5
3 | Fast Study | Prepare all your spells in 15 minutes, and your minimum preparation time drops to 1 minute. Makes leaving slots open practical. | lvl=5; ask=3; community=Iluzry 4/5 · Professor Q 3/4
3 | Knowledge Is Power | Int modifier on CMB and CMD: a wizard who can resist grapples. | ask=3
3 | Resilient Illusions | Disbelief uses your caster level check if it beats the DC. | lvl=8; ask=3
3 | Infectious Charms | A charm or compulsion can jump to a second creature within 30 ft. | lvl=11; ask=3; community=Iluzry 4/5
3 | Alchemical Affinity | +1 caster level and DC on spells shared with the alchemist list ([[Haste]], [[Fly]], [[Invisibility]] and more). | lvl=5; ask=3
3 | Yuelral's Blessing | +1 caster level and DC on spells shared with the druid list, and gems replace material components. | lvl=5; ask=3; community=Iluzry 3/5
3 | Multimorph | Change shape again during a polymorph spell for 1 minute of its duration. The shapechanger's best discovery. | lvl=5; ask=3; community=Iluzry 4/5 · Professor Q 2/4
3 | Faith Magic | Once a day, prepare one domain spell of your god (at least 2 levels below your highest) in a slot 1 level higher, cast as a divine spell. A buff your list lacks for the melee wizard. | ask=3
3 | Psychic Preparation | Once a day, prepare one spell (at least 2 levels below your highest) as a psychic spell in a slot 1 level higher: thought and emotion components instead of verbal and somatic. Cast it bound, silenced or hidden. | ask=3
3 | True Name | Call one specific outsider (up to 12 HD) once a day; greater planar binding and 18 HD if taken at 15th. | lvl=11; ask=3
2 | Werewolf Shape | Beast shape IV or shapechange can make you a werewolf, with the whole werewolf template. Flavour for the late shapechanger. | lvl=15; ask=3
2 | Balanced Summoning | Summon two creatures from the list 1 level lower, of opposed alignments. More bodies, weaker ones; [[Augment Summoning]] helps both. | ask=3
2 | Beyond Morality | A neutral wizard picks the best alignment when alignment-based spells (such as holy word) hit him. Campaign-dependent. | lvl=9; ask=3
1 | Bonded Mask | A funerary mask as your bonded object: –1 to gather information about you and +1 on saves against scrying and mind reading. Adventure Path flavour. | ask=3
2 | Creative Destruction | Damaging evocation spells give you temporary hit points equal to their damage dice. Nice padding for a blaster. | ask=3
2 | Defensive Feedback | When your abjuration prevents damage, the attacker within 30 ft. takes 1d6 per 10 points prevented. | ask=3
2 | Observant Illusion | See and hear through your own figment or shadow illusions (3rd level and up). A scout's trick. | lvl=9; ask=3
2 | Arcane Builder | Craft one item type 25% faster with +4 on the check. | ask=3
2 | Staff-Like Wand | Use your Int and caster level with wands. Needs Craft Staff. | lvl=11; ask=3
2 | Golem Constructor | Count as having the golem crafting feats for one golem type. | lvl=9; ask=3
2 | Steward of the Great Beyond | Immediate-action opposed caster level check to stop a teleport or summon within 30 ft. | lvl=9; ask=3
2 | Ioun Bond | An ioun stone as your bonded object. | ask=3
1 | Feral Speech | Speak with animals of one class. | ask=3
1 | Immortality | No ageing penalties. Flavour. | lvl=20; ask=3
''')


def archetypes(g):
    c = g.chapter('Archetypes', 'All 35 wizard archetypes, and what each one costs you', key='archetypes')
    c.bottom('Hidden Sin Empire Specialist is the strongest straight upgrade. Exploiter Wizard, Chronomancer and Spell Sage are great. Spellslinger is weak for a '
             'standard caster but is the heart of the sniper path, and Sword Binder carries the weapon gish. Most of the rest are campaign or region options.')
    c.rated('archetype', '''
5 | Hidden Sin Empire Specialist | Two extra slots of each level, both for the same spell of your school. Prohibited schools are fully banned: you cannot learn or cast their spells. | community=Professor Q 3/4
4 | Exploiter Wizard | The arcanist's arcane reservoir, plus an exploit at 1st and every 4 levels. | community=Iluzry 4/5
4 | Chronomancer | A temporal pool (half level + Int) for initiative boosts and other time tricks. |
4 | Spell Sage | +4 caster level on one spell a day (more at 8th and 16th) and, once a day, any bard, cleric or druid spell at +1 level from a cast-only slot. | community=Iluzry 4/5
3 | Scrollmaster | Fights with scrolls as blade and shield; casts scrolls with your own Int and feats at 10th. |
3 | Spellbinder | Choose bonded spells you can swap into any prepared slot of the same or higher level. |
3 | Shadowcaster | Extra spell levels prepared in your shadow (equal to your highest spell level), cast in normal or dim light. |
3 | Primalist | Cast without losing the spell on a concentration check (DC 20 + double spell level); failure risks primal magic. |
3 | Familiar Adept | A school familiar that stores your spells like a witch's familiar. |
3 | Wind Listener | Spontaneous divination: lose any prepared spell to cast a divination of that level or lower. |
3 | First World Caller | A fey familiar, fey summoning and warp reality at 10th. |
3 | Spellslinger | Casts ranged touch, cone, line and ray spells through an arcane gun; the gun's enhancement bonus adds to the spell's attack roll or save DC. Four opposition schools. Weak for a general wizard, the core of the sniper path. | community=Professor Q 1/4
3 | Sword Binder | A bound sword you send to strike foes. Gives up the school slots. The base for a weapon gish who stays single-classed. |
3 | Worldseeker | Planar travel: planar adaptation at 8th (allies at 15th), Improved Familiar at 5th, a permanent demiplane at 15th. Replaces Scribe Scroll and one school power. |
3 | Arcane Warden | Universalist only. Generous touch (longer touch buffs on allies), restorative shelter spells free, a bonus feat at 1st. Loses metamagic mastery. |
2 | Bonded Wizard | Bonded force through your bonded object at 5th; reshape it at 10th. |
2 | Spirit Whisperer | A shaman spirit and its hexes on a wizard. |
2 | Cruoromancer | Blood infusions on necromancy spells and command over more undead. |
2 | Hallowed Necromancer | A necromancer sworn never to create undead: turn undead and positive touch. |
2 | Undead Master | Evil only. Command Undead as a bonus feat and extra animation spells. Strong for the necromancer path at an evil-friendly table. |
2 | Instructor | A loyal apprentice; teamwork feats as wizard bonus feats. |
2 | Arcane Bomber | Alchemist-style bombs of one energy type. |
2 | Siege Mage | Bonds to siege engines. Campaign-specific, but the artillery path builds on it. |
2 | Hidden Name 157 Adherent | A bonded book with unlimited pages and a summoned mount; built for exploration. Replaces arcane bond and school. |
2 | Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder | Conjuration focus that seizes control of other casters' summons, with an imp familiar at 7th. Lawful or neutral, Hidden Devil Empire-flavoured. |
2 | Hidden Desert Satrapy: Mage of the Veil | Illusion focus: face in the crowd (blend in) and a party veil at 8th. An infiltrator's option. |
2 | Pact Wizard (HHH) | Prepare in 15 minutes and spend prepared spells on patron spells. Loses Scribe Scroll and all bonus feats. |
2 | Pact Wizard (FF) | A patron outsider and its improved familiar at 7th; an extra opposition school. |
2 | Spirit Binder | A soulbound familiar that gains feats. Loses Scribe Scroll and the bonus feats. |
2 | Clocksmith | A clockwork familiar that gains eidolon evolutions and Craft Construct as a bonus feat. Fun, expensive. |
2 | Runesage | A runic focus (an ioun-stone-like gem) that alters your spellcasting. Hidden Sin Empire-flavoured. |
1 | Arcane Physician | Brew Potion and healing extracts for item activation. Narrow. |
1 | Scroll Scholar | Universalist or diviner only. Knowledge bonuses and a once-a-day +5. Weak trade. |
1 | Elder Mythos Scholar | Horror campaign only. Costs two uses of your 1st-level school power for narrow defences. |
1 | Hidden Capital City: Hidden Arcane Academy Crafter | Universalist only; the focused school in [[ch:schools]] does the same job. |
''', extra='replaces')
    c.callout('tip', 'Stacking archetypes',
              'Two archetypes can be combined only if they do not replace or change the same class feature. Almost every wizard archetype changes arcane bond '
              'or arcane school, so most pairs conflict. The builder checks this for you from each archetype\'s "replaces" list.')
