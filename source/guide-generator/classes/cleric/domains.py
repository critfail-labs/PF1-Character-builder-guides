"""Cleric tome: domains, subdomains and the deity-specific domain powers (all 177 entries in the cleric-domains group).

Every power summary was written from the domain's own text in builder-ref (Reference files/classes/cleric-domains.md). Deity lists come
from the same texts through deities.py; a deity named in a note was checked there.
"""
from classes.common import deities as D

MAIN = ['Air', 'Animal', 'Artifice', 'Chaos', 'Charm', 'Community', 'Darkness', 'Death', 'Destruction', 'Earth', 'Evil', 'Fire', 'Glory',
        'Good', 'Healing', 'Knowledge', 'Law', 'Liberation', 'Luck', 'Madness', 'Magic', 'Nobility', 'Plant', 'Protection', 'Repose', 'Rune',
        'Scalykind', 'Strength', 'Sun', 'Travel', 'Trickery', 'Void', 'War', 'Water', 'Weather']

# Deities whose domain lists were checked with deities.domains_of (shown in the deity table).
TABLE_DEITIES = ['Hidden Coin God', 'Hidden Hell Prince', 'Hidden Revenge Goddess', 'Hidden Ale God', 'Hidden Star Goddess', 'Hidden Hunt God', 'Hidden Battle God', 'Hidden Storm God', 'Hidden Valor Goddess', 'Hidden Perfection God', 'Hidden Monster Mother',
                 'Hidden Magic God', 'Hidden Secrets God', 'Hidden Fate Goddess', 'Hidden World-Eater', 'Hidden Sun Goddess', 'Hidden Beauty Goddess', 'Hidden Forge God', 'Hidden Undeath Goddess', 'Hidden Pain God', 'Hidden End God', 'Hidden Uprising Goddess',
                 'Hidden Strongman God', 'Hidden Pirate Queen', 'Hidden Mantis God', 'Hidden Hag Goddess']


def domains(g, ref, ask):
    c = g.chapter('Domains and Subdomains', 'All 35 domains, their 136 subdomains and six deity powers: which two to take', key='domains')
    c.bottom('Pick one domain for its 1st-level power and one for its higher power or spells. [[Travel]] (free-action mobility, then '
             'teleporting move actions), [[Luck]] (rerolls), [[Liberation]] (a 30-ft. aura against grapple, paralysis and fear) and '
             '[[Protection]] are the best all-round picks; [[Good]] and [[Nobility]] have the best touch and word buffs; [[Trickery]], '
             '[[Madness]] and [[Charm]] add the strongest spells. Subdomains swap one power and a few spells: [[Feather Subdomain]], [[Fate '
             'Subdomain]], [[Archon Subdomain]], [[Agathion Subdomain]], [[Restoration Subdomain]] and [[Day Subdomain]] are upgrades. Your '
             'deity decides the list, so choose the god with the build.')
    c.h('How domains work')
    c.bullets([
        'You choose two domains from your deity\'s list (Chaos, Evil, Good and Law only if your alignment matches). Each gives a 1st-level power, a '
        'higher-level power and one domain spell per spell level. You get one domain slot per spell level and fill it each day from either '
        'domain. A domain spell not on the cleric list can be prepared only in that slot; domain spells can\'t be converted into cure spells.',
        'Domain powers are standard actions unless the text says otherwise. Save DCs are 10 + 1/2 cleric level + Wis modifier.',
        'A subdomain replaces one power and some spells of its domain. Your deity must offer both the domain and the subdomain; you can\'t take a '
        'subdomain and its own domain together; a subdomain counts as its domain for every prerequisite. A subdomain with two parent domains '
        'fills only one of your choices, and replaces the matching power of the parent you take it under; where a row names one '
        'replaced power, it is the first parent\'s (Archon replaces holy lance as Good, staff of order as Law).',
        'Some subdomains need the [[Acolyte of Apocrypha]] trait (marked "apocryphal" below); a few need the Kobold Faith trait. Official FAQ: the '
        'outsider subdomains (Archon, Azata, Demon and the rest) can use their planar binding domain spell without the opposed magic circle.',
    ], 'small')
    c.p('Each row shows the powers that matter, then which one a subdomain replaces. Ratings assume a two-domain cleric; a one-domain archetype '
        'should weigh the 1st-level power more.', 'small')

    c.rated('domain', f'''
5 | Travel | Agile feet (free action: ignore difficult terrain for a round, 3 + Wis a day) and +10 ft. speed. 8th: dimensional hop, 10 ft. per level of move-action teleport a day without provoking. Spells: [[Fly]], [[Dimension Door]], [[Teleport]], [[Greater Teleport]]. |
5 | Luck | Bit of luck (touch: roll every d20 twice for a round, 3 + Wis a day). 6th: good fortune, reroll one of your own d20s once a day per 6 levels. Spells: [[Aid]], [[Freedom of Movement]], [[Break Enchantment]], [[Moment of Prescience]], [[Miracle]]. |
5 | Liberation | Move freely (as freedom of movement) for rounds equal to your level. 8th: a 30-ft. aura in which allies ignore confusion, grapple, fear, paralysis and pinning. Spells: [[Remove Curse]], [[Freedom of Movement]], [[Break Enchantment]], [[Mind Blank]]. |
4 | Protection | +1 resistance bonus on saves (+1 per 5 levels), which you can lend by touch. 8th: a 30-ft. aura of +1 deflection AC and resist 5 against all elements. Spells: [[Sanctuary]], [[Spell Immunity]], [[Spell Resistance]], [[Mind Blank]]. |
4 | Good | Touch of good: a sacred bonus of half your level on attacks, checks and saves for a round. 8th: holy weapon. Spells: [[Protection from Evil]], [[Holy Smite]], [[Blade Barrier]], [[Holy Aura]]. Good clerics only. |
4 | Nobility | Inspiring word at 30 ft.: +2 morale on attacks, checks and saves for half your level in rounds. 8th: Leadership as a bonus feat (+2 score). Spells: [[Divine Favor]], [[Magic Vestment]], [[Greater Command]], [[Geas/Quest]]. | ask={ask["leadership"]}
4 | Trickery | Copycat (move action: one mirror image for rounds equal to your level) and Bluff, Disguise and Stealth as class skills. 8th: veil over you and your allies. Spells: [[Invisibility]], [[Nondetection]], [[Mislead]], [[Mass Invisibility]], [[Time Stop]]. |
4 | Madness | Vision of madness: touch for +1/2 level on one kind of roll and the same as a penalty on another. 8th: a 30-ft. confusion aura (Will). Spells: [[Confusion]], [[Phantasmal Killer]], [[Insanity]], [[Weird]]. |
4 | Animal | Speak with animals; Knowledge (nature) as a class skill. 4th: an animal companion at cleric level –3. Spells: [[Dominate Animal]], [[Antilife Shell]], [[Animal Shapes]]. |
4 | Repose | Gentle rest: touch to stagger a living foe for a round, or put a staggered one to sleep (no save in the text). 8th: a 30-ft. aura of immunity to death effects and negative levels. Spells: [[Speak with Dead]], [[Death Ward]], [[Undeath to Death]]. |
4 | Magic | Hand of the acolyte: a melee attack at 30 ft., using Wis to hit. 8th: dispelling touch. Spells: [[Dispel Magic]], [[Imbue with Spell Ability]], [[Spell Resistance]], [[Antimagic Field]], [[Mage's Disjunction]]. |
3 | Glory | Touch of glory (your level on one Cha check); +2 to the save DC when your positive channel harms undead. 8th: sanctuary aura on allies. Spells: [[Shield of Faith]], [[Searing Light]], [[Righteous Might]], [[Gate]]. |
3 | Knowledge | Lore keeper (Knowledge check by touch); all Knowledge skills are class skills. 6th: clairvoyance at will. Spells: [[Divination]], [[True Seeing]], [[Find the Path]], [[Foresight]]. |
3 | Strength | Strength surge: touch for an enhancement bonus of half your level on melee attacks and Str checks for a round. 8th: your level as a bonus to Str checks. Spells: [[Enlarge Person]], [[Bull's Strength]], [[Righteous Might]], [[Stoneskin]]. |
3 | War | Battle rage: touch for +1/2 level melee damage for a round. 8th: any combat feat as a swift action for rounds equal to your level. Spells: [[Magic Weapon]], [[Spiritual Weapon]], [[Divine Power]], [[Blade Barrier]]. |
3 | Destruction | Destructive smite: +1/2 level morale damage on one attack (3 + Wis a day). 8th: a 30-ft. aura of +1/2 level damage and auto-confirmed crits. Spells: [[Inflict Critical Wounds]], [[Harm]], [[Disintegrate]], [[Implosion]]. |
3 | Sun | Sun's blessing: + your level to positive channel damage against undead, and undead lose channel resistance. 8th: nimbus of daylight that burns undead. Spells: [[Searing Light]], [[Flame Strike]], [[Sunbeam]], [[Sunburst]]. The undead hunter's domain. |
3 | Charm | Dazing touch (one round, creatures up to your level in HD). 8th: swift-action charm person. Spells: [[Suggestion]], [[Heroism]], [[Charm Monster]], [[Geas/Quest]], [[Dominate Monster]]. |
3 | Law | Touch of law: treat every d20 as an 11 for a round. 8th: axiomatic weapon. Spells: [[Order's Wrath]], [[Hold Monster]], [[Dictum]]. Lawful clerics only. |
3 | Community | Calming touch (heal nonlethal, remove fatigued, shaken and sickened), 3 + Wis a day. 8th: allies use your saves. Spells: [[Bless]], [[Prayer]], [[Heroes' Feast]], [[Miracle]]. |
3 | Darkness | Touch of darkness (20% miss chance on all the target's attacks); Blind-Fight as a bonus feat. 8th: see in any darkness. Spells: [[Deeper Darkness]], [[Shadow Walk]], [[Power Word Blind]]. |
3 | Healing | Rebuke death (heal a dying creature). 6th: your cure spells are empowered. Spells: every cure spell, [[Breath of Life]], [[Heal]], [[Regenerate]], [[Mass Heal]]. Fine for a healer, but the spells are already on your list. |
3 | Rune | Blast rune in an adjacent square; Scribe Scroll as a bonus feat. 8th: attach a spell to a rune. Spells: [[Glyph of Warding]], [[Explosive Runes]], [[Greater Glyph of Warding]], [[Teleportation Circle]]. |
3 | Scalykind | Venomous stare: a 30-ft. gaze that deals nonlethal damage and fascinates for a round (Will negates). 4th: a viper or constrictor companion at level –2. Spells: [[Poison]], [[Eyebite]], [[Shapechange]]. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Void | +2 insight on saves against mind-affecting effects. 8th: part the veil (swift: a single-target Will spell also confuses). Spells: [[Fly]], [[Overland Flight]], [[Planar Binding]], [[Reverse Gravity]]. [3.5e-era, reprinted] | ask={ask["old"]}
3 | Plant | Wooden fist (free action: unarmed strikes deal lethal damage +1/2 level and don't provoke). 6th: bramble armor. Spells: [[Entangle]], [[Barkskin]], [[Wall of Thorns]], [[Shambler]]. |
2 | Fire | Fire bolt (ranged touch, 1d6 + 1/2 level). 6th: fire resistance. Spells: [[Fireball]], [[Wall of Fire]], [[Fire Shield]], [[Incendiary Cloud]]. |
2 | Water | Icicle (ranged touch, cold). 6th: cold resistance. Spells: [[Water Breathing]], [[Control Water]], [[Ice Storm]], [[Cone of Cold]]. |
2 | Earth | Acid dart. 6th: acid resistance. Spells: [[Stone Shape]], [[Spike Stones]], [[Wall of Stone]], [[Stoneskin]], [[Earthquake]]. |
2 | Air | Lightning arc. 6th: electricity resistance. Spells: [[Wind Wall]], [[Gaseous Form]], [[Air Walk]], [[Chain Lightning]]. |
2 | Weather | Storm burst (nonlethal, –2 on attacks). 8th: call down lightning bolts. Spells: [[Call Lightning]], [[Sleet Storm]], [[Control Weather]], [[Storm of Vengeance]]. |
2 | Artifice | Artificer's touch (mending, damage objects and constructs). 8th: dancing weapon. Spells: [[Minor Creation]], [[Fabricate]], [[Major Creation]], [[Wall of Iron]]. |
2 | Chaos | Touch of chaos: the target rolls twice and takes the worse d20 for a round. 8th: anarchic weapon. Spells: [[Chaos Hammer]], [[Animate Objects]], [[Word of Chaos]]. Chaotic clerics only. |
2 | Evil | Touch of evil (sickened). 8th: unholy weapon. Spells: [[Unholy Blight]], [[Create Undead]], [[Blasphemy]], [[Unholy Aura]]. Evil clerics only. |
2 | Death | Bleeding touch (1d6 a round for half your level in rounds). 8th: negative channels heal you. Spells: [[Death Knell]], [[Animate Dead]], [[Slay Living]], [[Create Undead]], [[Wail of the Banshee]]. The necromancer's domain. |
''', title='The 35 domains', sort=True)

    c.rated('domain', f'''
5 | Feather Subdomain | Animal. Replaces speak with animals with eyes of the hawk: + half your level on Perception and +2 initiative in a surprise round. Spells add [[Fly]] and [[Mass Fly|mass fly]]. |
5 | Fate Subdomain | Luck. Replaces good fortune with tugging strands (8th): force any creature in sight to reroll a roll, once a day per 6 levels. Spells add [[Augury]], [[Borrow Fortune]]. |
5 | Archon Subdomain | Good or Law. Replaces holy lance with an 8th-level aura: foes within 30 ft. take –2 on AC, attacks and saves. Spells add [[Divine Favor]], [[Prayer]]. |
5 | Agathion Subdomain | Good. Replaces holy lance with an 8th-level aura: allies get +2 deflection AC, +2 resistance on saves and protection from evil. |
4 | Restoration Subdomain | Healing. Replaces rebuke death with restorative touch: remove dazed, fatigued, shaken, sickened or staggered, 3 + Wis a day. Spells add [[Remove Disease]], [[Neutralize Poison]], [[Break Enchantment]]. |
4 | Day Subdomain | Sun. Replaces nimbus of light with day's resurgence: 10 minutes to restore a creature as if after 8 hours of rest (spells excluded). Spells add [[Continual Flame]], [[Daylight]]. |
4 | Curse Subdomain | Luck. Replaces bit of luck with malign eye: –2 on saves against your spells for a minute. Spells add [[Bane]], [[Bestow Curse]], [[Eyebite]]. Required by the [[Divine Scourge]]. |
4 | Defense Subdomain | Protection. Replaces resistant touch with a once-a-day 20-ft. aura of +2 deflection AC and CMD. Spells add [[Shield]], [[Barkskin]], [[Deflection]]. |
4 | Purity Subdomain | Protection. Replaces aura of protection with purifying touch (8th): new saves against every effect on an ally. |
4 | Heroism Subdomain | Glory. Replaces divine presence with a swift-action 30-ft. heroism aura (8th). Spells add [[Heroism]], [[Greater Heroism|greater heroism]]. |
4 | Leadership Subdomain | Nobility. Replaces inspiring word with inspiring command: +2 on attacks, AC, CMD and skill checks for several allies. Spells add [[Bless]], [[Prayer]], [[Brilliant Inspiration]]. |
4 | Demon Subdomain | Chaos or Evil. Replaces touch of chaos with fury of the Abyss: swift action, + half your level on melee attacks, damage and CMB for a round (–2 AC). A battle priest's power. |
4 | Inevitable Subdomain | Law. Replaces touch of law with command as a supernatural power, 3 + Wis a day. Spells add [[Greater Command]]. |
4 | Tactics Subdomain | War. Replaces battle rage with seize the initiative: an ally rolls initiative twice. Spells add [[Aid]], [[Greater Command]]. |
4 | Ferocity Subdomain | Strength. Replaces strength surge with ferocious strike: + half your level damage on one hit. |
4 | Growth Subdomain | Plant. Replaces wooden fist with swift-action enlarge person for a round, 3 + Wis a day. Spells add [[Enlarge Person]], [[Righteous Might]]. Strong for a reach battle priest. |
4 | Thought Subdomain | Knowledge. Replaces remote viewing with read minds (detect thoughts on everyone near you). Spells add [[Seek Thoughts]], [[Mind Blank]]. |
4 | Night Subdomain | Darkness. Replaces touch of darkness with night hunter: invisible in dim light or darkness to creatures without darkvision. |
4 | Insect Subdomain | Animal (apocryphal). Replaces speak with animals with a swift-action exoskeleton: natural armor and temporary hp. |
4 | Lightning Subdomain | Air (apocryphal). Replaces electricity resistance with lightning rod: empower one target's share of an electricity spell. |
4 | Medicine Subdomain | Healing (apocryphal). Replaces rebuke death with blessed surgery: roll Heal twice, and treat deadly wounds better. |
4 | Lust Subdomain | Charm. Replaces charming smile with anything to please (8th): the target fights for you for a round (Will). Spells add [[Touch of Idiocy]], [[Confusion]]. |
4 | Revelry Subdomain | Chaos. Replaces chaos blade: your morale spells are extended for free (8th). Spells add [[Good Hope]], [[Heroes' Feast]]. |
4 | Protean Subdomain | Chaos. Replaces chaos blade with an aura of chaos (8th) that hinders foes. Spells add [[Displacement]]. |
4 | Aeon Subdomain | Knowledge. Replaces remote viewing with void form (6th): immune to crits and +1 deflection, growing. |
4 | Ash Subdomain | Fire. Replaces fire resistance with a wall of ashes (8th) that blocks sight and blinds. |
4 | Loyalty Subdomain | Law. Replaces touch of law with touch of loyalty: +4 sacred on saves against charm, compulsion and fear for an hour. |
4 | Self-Realization Subdomain | Liberation or Strength (apocryphal). Replaces liberation with perfected form: sacred bonus on saves against polymorph and more. Spells add [[Paragon Surge]]. |
3 | Freedom Subdomain | Liberation. Replaces liberation with liberty's blessing: a touch that lets an ally make a new save as a swift action. |
3 | Resolve Subdomain | Strength. Replaces might of the gods with bestow resolve: temporary hp to all allies within 20 ft. (8th). |
3 | Resurrection Subdomain | Healing. Replaces healer's blessing with gift of life (8th): a creature dead under a minute returns for rounds. Spells add [[Raise Dead]], [[Resurrection]], [[True Resurrection]]. |
3 | Ancestors Subdomain | Repose. Replaces ward against death with speak with dead as a power (8th). |
3 | Souls Subdomain | Repose. Replaces gentle rest with touch the spirit world: a weapon hurts incorporeal foes. |
3 | Psychopomp (Repose) Subdomain | Repose. Spirit touch (6th): ghost touch on your weapons, a swift action. Spells add [[Chain of Perdition]], [[Trap the Soul]]. |
3 | Psychopomp (Death) Subdomain | Death. Same spirit touch power and spells, replacing death's embrace. |
3 | Undead Subdomain | Death. Replaces bleeding touch with death's kiss: a living target is treated as undead for positive and negative energy. Required by the [[Undead Lord]] where available. |
3 | Murder Subdomain | Death. Replaces death's embrace with killing blow (8th): bleed on a confirmed crit. Spells add [[Keen Edge]], [[Suffocation]]. |
3 | Blood Subdomain | War. Replaces weapon master with a wounding weapon (8th). Spells add [[Vampiric Touch]], [[Wall of Thorns]]. |
3 | Duels Subdomain | War. Replaces battle rage with divine challenge: +1 sacred AC against one foe and feint bonuses. |
3 | Rage Subdomain | Destruction. Replaces destructive aura with barbarian rage (8th) and rage powers at 12th and 16th. Rage blocks spellcasting while it lasts. |
3 | Catastrophe Subdomain | Destruction. Replaces destructive aura with deadly weather (8th): a storm around you. Spells add [[Call Lightning]], [[Control Weather]]. |
3 | Hatred Subdomain | Destruction. Replaces destructive aura with a 30-ft. aura of hatred (8th, Will). Spells add [[Murderous Command]]. |
3 | Torture Subdomain | Destruction. Replaces destructive smite with painful smite: nonlethal + Wis damage and a free Intimidate. |
3 | Honor Subdomain | Glory. Replaces touch of glory with honor bound: a new save against charms and compulsions. |
3 | Chivalry Subdomain | Glory. Replaces touch of glory with bolstering touch against the first fear effect. Spells add [[Remove Fear]], [[Heroism]]. |
3 | Legend Subdomain | Glory (apocryphal). Replaces divine presence with witness the legend (8th). |
3 | Hubris Subdomain | Glory or Nobility (apocryphal). Replaces divine presence with divine demand (6th): boost a spell that has a partial effect on a save. |
3 | Martyr Subdomain | Nobility. Replaces Leadership with sacrificial bond (8th): take an ally's damage as an immediate action. Avoids the Leadership question. |
3 | Aristocracy Subdomain | Nobility. Replaces inspiring word with noble visage (Cha checks against your own type). |
3 | Love Subdomain | Charm. Replaces dazing touch with adoration: immediate-action sanctuary against one attack. |
3 | Captivation Subdomain | Charm (apocryphal). Replaces charming smile with an entrancing aura (8th): –5 Perception and more. |
3 | Deception Subdomain | Trickery. Replaces copycat with sudden shift: immediate-action 10-ft. teleport after a melee miss. |
3 | Innuendo Subdomain | Trickery. Replaces copycat with fool's privilege (retry failed social checks). Spells add [[Mass Suggestion]]. |
3 | Espionage Subdomain | Knowledge or Trickery. Replaces lore keeper with deep cover (a cover identity). Spells add [[Mind Blank]]. |
3 | Thievery Subdomain | Trickery. Replaces master's illusion: roll Disable Device and Sleight of Hand twice (8th). |
3 | Greed Subdomain | Trickery. Replaces copycat with more for me: steal the benefit of an ally's ranged spell. |
3 | Imagination Subdomain | Luck. Replaces good fortune with haze of daydreams (6th). Spells add illusions ([[Major Image]], [[Dream]]). |
3 | Moon Subdomain | Darkness. Replaces eyes of darkness with moonfire (8th): a ranged touch blast. |
3 | Loss Subdomain | Darkness. Replaces eyes of darkness with an aura of forgetfulness (8th). Spells add [[Enervation]], [[Modify Memory]], [[Energy Drain]]. |
3 | Shadow Subdomain | Darkness or Death. Replaces touch of darkness (Darkness) or bleeding touch (Death) with whispering shadows: force a reroll of a concealment miss chance or of a save against an illusion or necromancy spell. |
3 | Light Subdomain | Sun. Replaces sun's blessing with blinding flash (blinds creatures of lower HD). |
3 | Revelation Subdomain | Sun. Replaces sun's blessing: Perception is a class skill and +4 to find hidden things. |
3 | Thirst Subdomain | Sun (apocryphal). Replaces sun's blessing with wilting glare, and nimbus of light with withering nimbus. |
3 | Exploration Subdomain | Travel. Replaces agile feet with door sight (see through a surface). Agile feet is better. |
3 | Trade Subdomain | Travel. Replaces agile feet with + half your level on Bluff, Diplomacy or Sense Motive. |
3 | Portal Subdomain | Travel (apocryphal). Sacred threshold and travel as one (teleport more creatures). Spells add [[Knock]], [[Teleportation Circle]]. |
3 | Wind Subdomain | Air. Replaces lightning arc with wind blast: a bull rush on each creature in a 30-ft. line. |
3 | Cloud Subdomain | Air. Replaces electricity resistance with thundercloud (8th). Spells add [[Solid Fog]], [[Storm of Vengeance]]. |
3 | Smoke Subdomain | Fire. Replaces fire bolt with cloud of smoke (–2 attacks and Perception). Spells add [[Stinking Cloud]]. |
3 | Arson Subdomain | Fire. Replaces fire bolt with call fire. Spells add [[Flame Strike]], [[Delayed Blast Fireball]]. |
3 | Metal Subdomain | Earth. Replaces acid dart with metal fist (1d6 unarmed strikes that don't provoke). Spells add [[Heat Metal]], [[Iron Body]]. |
3 | Caves Subdomain | Earth. Replaces acid resistance with tunnel runner (8th). Spells add pit spells ([[Create Pit]], [[Spiked Pit]], [[Hungry Pit]]). |
3 | Petrification Subdomain | Earth (apocryphal). Replaces acid dart with fossil form (hardness, staggered). Spells add [[Stoneskin]], [[Flesh to Stone]]. |
3 | Oceans Subdomain | Water. Replaces icicle with surge (a bull rush or drag at range). |
3 | Rivers Subdomain | Water. Replaces icicle with current flow (+10 ft. speed or swim speed). |
3 | Flowing Subdomain | Water. Replaces icicle with go with the flow (calm emotions by touch). Spells add [[Freedom of Movement]], [[Mind Blank]]. |
3 | Ice Subdomain | Water. Replaces cold resistance with body of ice (8th). |
3 | Storms Subdomain | Weather. Replaces lightning lord with gale aura (6th): no 5-ft. steps and slowed approach for foes. |
3 | Seasons Subdomain | Weather. Replaces storm burst with endure elements by touch. |
3 | Monsoon Subdomain | Weather (apocryphal). Replaces lightning lord with refreshing rain (8th): heals nonlethal and ends fatigue. |
3 | Construct Subdomain | Artifice. Replaces dancing weapon with animate objects (8th). |
3 | Alchemy Subdomain | Artifice or Magic (apocryphal). Replaces the 1st-level power with divine alchemy: turn prepared spells into potions for allies. |
3 | Arcane Subdomain | Magic. Replaces hand of the acolyte with arcane beacon (boost arcane allies' spells). |
3 | Divine Subdomain | Magic. Replaces hand of the acolyte with divine vessel (allies get +2 when you are targeted by a divine spell). Spells add [[Cleanse]], [[Resurrection]], [[Miracle]]. |
3 | Rites Subdomain | Magic (apocryphal). Replaces hand of the acolyte with enduring ritual (longer durations). |
3 | Language Subdomain | Rune. Replaces spell rune with rune shift (6th). Spells add [[Tongues]], [[Telepathic Bond]]. |
3 | Wards Subdomain | Rune. Replaces spell rune with warding rune (6th): a damaged creature can't attack you (Will). |
3 | Legislation Subdomain | Law or Rune. Replaces touch of law with prohibition (forbid an action). |
3 | Judgment Subdomain | Law. Replaces touch of law with chastisement: a strengthened spell at a creature that hurt you. |
3 | Tyranny Subdomain | Law. Replaces staff of order with tyrannical strike (8th): greater command on a hit. |
3 | Slavery Subdomain | Law. Replaces staff of order with master's yoke (8th, Will). Spells add [[Dominate Person]]. |
3 | Sovereignty Subdomain | Law. Replaces staff of order with demand subjugation (8th). |
3 | Kyton Subdomain | Evil or Law. Replaces scythe of evil (Evil) or staff of order (Law) with pain is power (8th): blessing of fervor after taking damage (concentration DC 25). |
3 | Devil Subdomain | Evil or Law. Replaces touch of evil with hell's corruption: –2 on saves and opposed checks twice. |
3 | Daemon Subdomain | Evil. Replaces scythe of evil with whispering evil (8th): a fascinate aura. |
3 | Fear Subdomain | Evil. Replaces scythe of evil with feed on fear (8th): +2d6 damage and temporary hp against frightened foes. |
3 | Corruption Subdomain | Evil. Replaces scythe of evil with spark malfeasance (8th): sickened by guilt. |
3 | Sahkil Subdomain | Evil. Replaces touch of evil with touch of paranoia: the target has no allies. |
3 | Azata Subdomain | Chaos or Good. Replaces touch of chaos with Elysium's call (reroll failed saves, move freely). Spells add [[Fly]]. |
3 | Entropy Subdomain | Chaos. Replaces chaos blade with hasten the end (8th): shorten a foe's buffs on a hit. |
3 | Riot Subdomain | Chaos. Replaces chaos blade with aura of bedlam (8th): –4 concentration for foes. |
3 | Whimsy Subdomain | Chaos. Unexpected whimsy: foes within 30 ft. save or are distracted. |
3 | Friendship Subdomain | Good. Replaces touch of good with powerful bond (telepathy with an ally). Spells add [[Shield Other]], [[Telepathic Bond]]. |
3 | Redemption Subdomain | Good. Replaces holy lance with an aura of sanctification (8th). Spells add [[Atonement]]. |
3 | Competition Subdomain | Strength. Replaces strength surge with athletic exploit (halve armor penalties on physical skills). |
3 | Fist Subdomain | Strength. Replaces strength surge with wooden fist. Spells add [[Greater Magic Fang]], [[Force Punch]]. |
3 | Saurian Subdomain | Scalykind. Replaces serpent companion with a dinosaur companion at level –2. |
3 | Dragon Subdomain | Scalykind. Replaces serpent companion with a breath weapon (4th), once a day (twice at 9th, three times at 14th). Spells add [[Form of the Dragon I]]. |
3 | Venom Subdomain | Scalykind. Replaces venomous stare with venomous saliva (poison your weapon). Spells add [[Cloudkill]]. |
3 | Isolation Subdomain | Void. Replaces part the veil with aura of isolation (difficult terrain for foes). Spells add [[Wall of Force]]. |
3 | Stars Subdomain | Void. Replaces part the veil: cast Stars spells spontaneously if you prepared under the stars. Spells add [[Meteor Swarm]]. |
3 | Dark Tapestry Subdomain | Void. Replaces guarded mind: one summoned creature a day gets the advanced template. |
3 | Decay Subdomain | Plant. Replaces bramble armor with an aura of decay (8th): damage and Strength penalties. |
3 | Thorns Subdomain | Plant (apocryphal). Replaces wooden fist with cruel thicket (bleeding difficult terrain). |
3 | Leshy Subdomain | Plant. Replaces wooden fist with leshy caller: domain spells convert into summon nature's ally (leshies). |
3 | Fur Subdomain | Animal. Replaces speak with animals with predator's grace (swift: +10 ft. speed and low-light vision). |
3 | Education Subdomain | Community or Knowledge. Replaces unity with teaching moment (8th). |
3 | Cooperation Subdomain | Community. Replaces calming touch with synergistic touch: lend a teamwork feat. |
3 | Family Subdomain | Community. Replaces calming touch with binding ties (take an ally's condition). |
3 | Home Subdomain | Community. Replaces unity with guarded hearth (8th). |
3 | Industry Subdomain | Artifice. Replaces dancing weapon with an aura of efficiency (8th). |
3 | Toil Subdomain | Artifice. Replaces dancing weapon with an aura of repetition (8th, Will). |
3 | Plague Subdomain | Death or Evil. Replaces death's embrace with touch of virulence against diseased foes. |
3 | Cannibalism Subdomain | Evil. Replaces touch of evil with consume the enemy (an evil act). |
3 | Demodand Subdomain | Chaos or Evil. Replaces touch of evil (Evil) or touch of chaos (Chaos) with faith-stealing strike against divine casters. |
3 | Insanity Subdomain | Madness. Replaces vision of madness with insane focus (+4 against mind-affecting effects). |
3 | Nightmare Subdomain | Madness. Replaces vision of madness with fearful touch. Spells add [[Phantasmal Killer]]. |
3 | Truth Subdomain | Madness (apocryphal). Replaces aura of madness with dawning realization (8th). |
3 | Memory Subdomain | Knowledge. Replaces lore keeper with recall (retry a Knowledge check). |
3 | Revolution Subdomain | Liberation. Replaces freedom's call with powerful persuader (roll Diplomacy or Intimidate twice). Freedom's call is better. |
3 | Fortifications Subdomain | Protection. Replaces resistant touch with sheltering walls (partial cover by touch). |
3 | Solitude Subdomain | Protection. Replaces resistant touch with taboo (save penalty on those who touch you). |
2 | Flotsam Subdomain | Water. Replaces cold resistance with sift (pull a broken item from water). |
2 | Ambush Subdomain | Trickery. Kobold Faith trait only. Chameleon aspect (concealment at range). | ask={ask["races"]}
2 | Radiation Subdomain | Earth. Kobold Faith trait only. Irradiate an object. | ask={ask["races"]}
2 | Trap Subdomain | Artifice. Kobold Faith trait only. A supernatural ranger trap (8th). | ask={ask["races"]}
''', title='Subdomains', sort=True)

    c.rated('domain', '''
3 | Hidden Fate Goddess | Repose, for clerics of Hidden Fate Goddess: exorcism of undeath (end an undead creature's possession or mental control), replacing ward against death. |
3 | Hidden Perfection God | Healing, for clerics of Hidden Perfection God: exorcise haunt (a burst that damages haunts), replacing rebuke death. |
3 | Hidden Hell Prince | Trickery, for clerics of Hidden Hell Prince: deceptive reprieve (a new save against mental control or possession), replacing copycat. |
3 | Hidden Ale God | Chaos, for clerics of Hidden Ale God: drunken autonomy (act freely under mind control), replacing touch of chaos. |
2 | Hidden Undeath Goddess | Death, for clerics of Hidden Undeath Goddess: necrotic tending (heal undead and haunts), replacing bleeding touch. |
2 | Hidden Tragedy Goddess | Nobility, for clerics of Hidden Tragedy Goddess: Command Undead or Turn Undead as a bonus feat, replacing Leadership. |
''', title='Deity powers (Haunted Heroes Handbook)')
    c.p('These six replace one power of a domain for clerics of the named deity only; they are mostly anti-haunt and anti-possession tools.', 'small')

    c.h('Which deities grant which domains')
    rows = []
    for d in TABLE_DEITIES:
        rows.append([f'**{d}**', ', '.join(D.domains_of(ref, d, MAIN))])
    c.table(['Deity', 'Domains (from the domain texts)'], rows, [0.25, 0.75], title='Domains of common deities')
    pairs = [('Luck', 'Travel'), ('Liberation', 'Travel'), ('War', 'Strength'), ('Healing', 'Sun'), ('Protection', 'Good'),
             ('Luck', 'Trickery'), ('Knowledge', 'Magic'), ('Madness', 'Trickery')]
    prow = []
    for a, b in pairs:
        gods = D.granting_all(ref, [a, b])
        shown = ', '.join(gods[:8]) + (f' and {len(gods) - 8} more' if len(gods) > 8 else '')
        prow.append([f'{a} + {b}', shown or 'none'])
    c.table(['Pair', 'Deities offering both'], prow, [0.25, 0.75], title='Popular pairs')
    c.p('Built from each domain\'s deity line in the reference files. Favored weapons and deity alignments are not in those files, so this tome '
        f'never states them: check your deity\'s entry (Ask Your GM #{ask["deity"]}).', 'small')
