"""Fighter tome: archetypes. Notes are written from each archetype's text in Reference files/classes/fighter-archetypes.md; the Replaces
column is read from builder-ref."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 67 fighter archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('[[Two-Handed Fighter]], [[Archer]], [[Lore Warden]] and [[Mutation Warrior]] are the strongest general picks; [[Weapon Master]] '
             'and [[Polearm Master]] trade little for a lot. Most archetypes replace bravery and armor training, which a Dex or two-handed '
             'fighter barely misses. Losing weapon training costs more: it is your attack and damage bonus, and it opens advanced weapon '
             'training.')
    c.p(f'The Replaces column comes from the reference files. Two archetypes combine only if they don\'t replace or change the same feature. '
        f'Archetypes from comics, Adventure Paths and regional books are Ask Your GM #{ask["ap"]}.', 'small')
    A = f'ask={ask["ap"]}'
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('archetype', f'''
5 | Two-Handed Fighter | Overhand chop (double Str on a single attack) at 3rd, backswing (double Str on full attacks) at 7th, piledriver (a free bull rush or trip) at 11th, and Power Attack damage doubled (not +50%) at 15th. The two-handed weapon specialist. |
5 | Archer | Hawkeye: +1 Perception and +5 ft. bow range (2nd), disarm, feint or sunder with arrows (3rd), expert archer (+1 attack and damage with bows, rising), safe shot (no AoOs, 9th), volley and DR 5 against ranged attacks. |
5 | Lore Warden | 2 extra Int skill ranks, counts as having Combat Expertise from 2nd (the feat free at 6th, +2 effective BAB for it at 10th), swords secrets from 3rd (crit confirmation, know thy enemy, maneuver training). Loses medium and heavy armor and shields. The best Int fighter. |
5 | Mutation Warrior | An alchemist\'s mutagen from 3rd at fighter level, and a mutagen discovery every 4 levels from 7th (greater and grand mutagen, feral mutagen, wings and more). Loses armor training and armor mastery. |
4 | Weapon Master | Weapon training with one chosen weapon from 3rd (in place of armor training), and a +1 rising bonus to CMD against disarm and sunder. Reroll an attack, confirmation, miss chance or damage roll once a day from 5th (more uses every 5 levels), mirror move, deadly critical and unstoppable strike, all with one chosen weapon. Takes Advanced Weapon Training at 4th as a bonus feat (feat text). |
4 | Polearm Master | Shorten the grip to attack adjacent foes with a reach weapon (2nd), polearm training (+1 attack and damage with spears and polearms, rising), and flexible flanker at 9th. |
4 | Martial Master | Martial flexibility from 5th: a move action to use a combat feat you don\'t have, as the brawler. Loses weapon training. | replaces=replaces weapon training, weapon mastery
4 | Unbreakable | Endurance and Diehard, Will bonuses, Heroic Recovery (5th) and Heroic Defiance (9th) as bonus feats, faster recovery. A hard-to-kill fighter. |
4 | Viking | Demoralize as a move action (2nd), shield defense (3rd), barbarian rage from 5th at full fighter level, and rage powers in place of bonus feats from 6th. |
2 | Weapon Bearer Squire | Sharpen and repair your ally\'s weapons. Little for the fighter himself. A support pick only. |
4 | Seasoned Commander | 4 + Int skills, cavalier tactician at 3rd (share teamwork feats), inspiring speech from 5th, greater and master tactician. A teamwork leader. |
4 | Tactician | 4 + Int skills, Skill Focus or teamwork feats as bonus feats, +initiative from 2nd, cavalier tactician at 5th. |
4 | Free Hand Fighter | One weapon, one empty hand: +1 dodge AC (3rd, rising), singleton (+1 attack and damage, rising), timely tip and interference (disarm or trip as a move action). A one-handed duelist. |
4 | Two-Weapon Warrior | Defensive flurry (+1 dodge AC), twin blades (+1 attack and damage on full attacks, rising), doublestrike as a standard action at 9th, smaller two-weapon penalties at 11th and 15th. |
4 | Phalanx Soldier | Wield a polearm or spear one-handed with a shield (3rd), ready pike, and shield ally (partial cover for allies) at 9th. Reach and a tower shield. |
4 | Hidden Dueling School Defender | Hidden Dueling School dueling sword specialist: a shield bonus on full attacks (3rd), disarm and damage (6th), counterattack at 10th. |
4 | Crossbowman | Deadshot on readied crossbow attacks (Dex to damage, later foes lose Dex), +1 attack and damage with crossbows, safe shot and Pinpoint Targeting as a bonus feat. |
4 | Dragoon | Mounted Combat and Skill Focus (Ride) at 1st, spear weapon training, spinning lance and a banner. A mounted lancer. |
4 | Roughrider | Mounted fighter: a tougher mount, +1 attack and damage mounted (5th, rising), leap from the saddle, and DR 5 for you and your mount at 19th. | replaces=replaces bravery, armor training 1 to 4, weapon training 1 to 4, armor mastery
4 | Shielded Fighter | Active defense with a shield (3rd), +1 attack and damage on shield bashes (5th, rising), shield buffet, DR 5 with a shield at 19th, evasion at 20th. |
4 | Tower Shield Specialist | Shield bonus against bursts (2nd), armor training applies to the tower shield, no attack penalty with it from 5th, its bonus against touch attacks (9th) and evasion (16th). |
4 | Brawler | Close weapons: +1 bull rush and grapple (2nd), +1 attack and +3 damage with close weapons (3rd, rising), menacing stance (-1 to adjacent foes) and Stand Still at 13th. |
4 | Unarmed Fighter | Improved Unarmed Strike and a style feat at 1st, DR against nonlethal damage (3rd), grapple and trip tricks; some bonus feats are traded for them. |
4 | Dirty Fighter | Dirty trick specialist: sidestep (+1 dodge AC), +2 dirty trick (5th), speedy tricks (a dirty trick in place of an attack, 9th), double tricks (13th). |
3 | Armor Master | Deflective shield (+1 touch AC, 2nd), fortification from armor (9th), immune to crits and sneak attack at 20th. Loses weapon training and weapon mastery. |
3 | Foehammer | Hammer specialist: +2 bull rush, overrun and trip with hammers (3rd), rhythmic blows, piledriver and devastating blow. |
3 | Siegebreaker | Bull rush and overrun without provoking from 1st, breaker momentum, Step Up or Disruptive free (4th) and disorienting blow (8th). |
3 | Mobile Fighter | Leaping attack (+1 attack and damage after moving 5 ft., 5th), rapid attack (move and full attack minus one attack) at 11th, a full attack as a standard action at 20th. |
3 | Savage Warrior | +1 attack and damage with natural weapons (5th, rising) and a bigger charge with them. For races or classes with natural attacks. | replaces=replaces bravery, weapon training 1 to 4, weapon mastery
3 | Titan Fighter | Two-handed weapons one size larger at -2 from 1st, less penalty from 3rd, maneuver bonuses. Big dice, but penalties early. |
3 | Opportunist | 2 extra skill ranks and rogue skills, Improved Dirty Trick at 1st, cunning edges every 4 levels from 4th (bombs, poison use, rogue talents). |
3 | Sensate | Uncanny dodge (3rd), centered senses (insight to AC and Perception, 5th), improved uncanny dodge and evasion while centered. A perceptive skirmisher. |
3 | Skirmisher | Light-armor mobility training (+1 dodge AC, 3rd) and terrain training options. |
3 | Eldritch Guardian | A familiar at 1st that shares your combat feats (2nd), and a Will bonus against fear and mind effects. Good for teamwork feats. |
3 | Drill Sergeant | Cavalier tactician at 2nd, greater tactician at 9th and master tactician at 17th: share teamwork feats with allies. Loses weapon training steps. |
3 | High Guardian | Bodyguard: guard one ally, a 5-foot step to their side as an immediate action, Combat Reflexes with Str, Bodyguard and In Harm\'s Way. |
3 | Corsair | Pirate weapon training, Cleave at 2nd and Great Cleave at 6th without prerequisites. |
3 | Cad | Dirty fighting skills, Catch Off-Guard, payback (+1 against foes who hit you), deadly surprise and improvised weapons. |
3 | Spear Fighter | Spears: balanced stride and a swashbuckler-style parry with a spear from 3rd. |
3 | Hidden Gothic Kingdom Duelist | Light armor duelist with light blades: a dodge bonus, light blade weapon training, and extra Vital Strike damage at 9th. |
3 | Thunderstriker | Two-handed weapon and buckler, buckler bashes with bigger penalties removed by 17th. An odd mix of styles. |
3 | Relic Master | Item mastery feats: use one with an item that doesn\'t qualify once a day (3rd), and relic channeler. |
3 | Hidden Frontier Free-Style Fighter | Martial flexibility as a brawler and mixing two styles at once from 3rd. | {A}
3 | Dragonheir Scion | Arcane Strike and a draconic bloodline at 1st, natural armor and energy resistance, Dazzling Display at 5th, wings at 15th. |
3 | Swarm Fighter | A kobold archetype (Kobolds of MathFinder World): share a larger foe\'s space, bonus teamwork feats, foes you share space with lose their Dex bonus (9th). | replaces=replaces the 1st-level bonus feat, bravery, the bonus feats at 2nd, 6th, 10th, 14th and 18th (teamwork feats instead), weapon training 1 to 4, weapon mastery
2 | Child of Hidden Moon Goddess and Hidden Wizard God | 4 + Int skills and limited arcane spells from 5th in place of weapon training and bonus feats. | {A}
2 | Hidden Revenge Goddess Hunter | Revenge: bleed on creatures that hurt you (5th), ranger quarry at 13th. Worshipers of Hidden Revenge Goddess. | {A}
2 | Gladiator | Performance feats as bonus feats and a fame bonus in performance combat. Only for performance combat. |
2 | Pack Mule | 4 + Int skills and better carrying. A support or smuggler concept. |
2 | Scrapper | Salvage scrap armor (3rd) and maneuver bonuses with one weapon group. |
2 | Armiger | Hidden Order Knight squire: Hidden Order Knight feats as bonus feats, 2 extra ranks in Intimidate and Knowledge (planes). | {A}
2 | Hidden Merchant Land Hidden Rebel Hero | Teamwork feats as bonus feats and blackjacket tactics with other Hidden Rebel Heroes. Needs Hidden Rebel Hero allies. | {A}
2 | Cavern Sniper | Drow only: imbued shots with faerie fire and darkness, stealthy reloading, +2 with bows or crossbows. | {A}
2 | Venomblade | Nagaji only: spit venom, a little sneak attack at 6th, viper strike. | {A}
2 | Aerial Assaulter | Fighting while flying: Fly bonuses and take the high ground. Needs a fly speed. |
2 | Airborne Ambusher | Flying races: Flyby Attack and Hover as bonus feats, aerobatics and plummeting charge. |
2 | Aquanaut | Underwater fighting: swim speed (3rd) and underwater weapon training. A water campaign only. |
2 | Hidden Desert Satrapy: Hidden Sun Goddess Dervish | Scimitar dervish: less charge penalty, desert stride and rapid attack (11th). | {A}
2 | Hidden Old Empire: Hidden Name 94 Duelist | Falcata and buckler: buckler bash and catch, +1 attack and damage with both. | {A}
2 | Tribal Fighter | Tribal weapons and armor only; unarmed and tribal weapon training. |
2 | Steelbound Fighter | One weapon that awakens as an intelligent weapon at 5th. A story archetype. | {A}
2 | Gloomblade | A shadow weapon you create as a move action, with weapon training for it. Fetchling-flavoured shadow fighter. |
1 | Cyber-Soldier | Technology Guide cybertech fighter. Needs a campaign with cybertech. | {A}
1 | Trench Fighter | Modern firearms only (a "guns everywhere" campaign). | {A}
2 | Hidden Imperial Province Defender | Heavy-armor anchor: armored defense adds to CMD against most maneuvers and to Acrobatics DCs to move past you (+3 in heavy armor at 3rd, rising), and half the armor training bonus on one maneuver. | replaces=replaces armor training 1 to 4 (still counts as armor training for feats and prestige classes)
1 | Lore Warden (PFS Field Guide) | The older MathFinder Society version; the Adventurer\'s Guide Lore Warden above replaces it. | replaces=replaces proficiency with medium armor, heavy armor and shields, bravery, armor training 1 to 4, armor mastery
''', extra='replaces', sort=True)
