"""Inquisitor tome: domains and inquisitions.

Inquisition texts are class-option group inquisitor-inquisitions (dump in /tmp/inq/inquisitions.txt); domain powers are cleric-domains,
used at inquisitor level with no domain spells or slots. Deity lists printed in the inquisition texts are left out: which deity grants
what is Ask Your GM.
"""


def faith(g, ask):
    c = g.chapter('Domains and Inquisitions', 'Your deity\'s gift: a domain\'s powers, or an inquisition built for the class', key='faith')
    c.bottom('An inquisition replaces the domain. Take [[Conversion Inquisition|conversion]] or [[Heresy Inquisition|heresy]] to move '
             'Bluff, Diplomacy and Intimidate to Wisdom; [[Tactics Inquisition|tactics]] for party haste and initiative; [[Anger '
             'Inquisition|anger]] for rage. Of the domains, [[Travel]] (+10 ft. speed, teleport hops at 8th) and [[Luck]] are the best for any '
             'inquisitor.')
    c.p(f'You pick one domain or one inquisition your deity grants (Ask Your GM #{ask["deity"]} and #{ask["inquisition"]}). Domain powers use your '
        f'inquisitor level as cleric level; you get no domain spells. Subdomains are allowed (official FAQ). Inquisition powers use your inquisitor '
        f'level and usually Wisdom.', 'small')
    I = f'ask={ask["inquisition"]}'
    c.rated('inquisition', f'''
5 | Conversion Inquisition | Use Wis instead of Cha for Bluff, Diplomacy and Intimidate. Swaying word (8th): once a day, dominate a creature for 1 minute (Will negates). The face\'s pick. | {I}
5 | Tactics Inquisition | Inquisitor\'s direction: forgo your turn to haste one ally within 30 ft. for a round, 3 + Wis times a day. Grant the initiative (8th): you and allies within 30 ft. add your Wis to initiative. | {I}
4 | Heresy Inquisition | Wis for Bluff and Intimidate; roll twice on Bluff, Diplomacy or Stealth Wis-bonus times a day (4th); word of anathema (8th): a 1-minute bestow curse. | {I}
4 | Anger Inquisition | Hateful resort: once a day an immediate-action attack on whoever hit you. Divine anger (6th): rage as a barbarian of level –3. | {I}
4 | Justice Inquisition | Judicious force: +4 to confirm a critical threat for you or an ally within 10 ft., Wis-bonus times a day. Chains of justice (6th): you and a foe share damage. | {I}
4 | Persistence Inquisition | Step Up free; +10 ft. speed as a swift action 3 + Wis times a day; inner strength (6th): once a day heal 1d6 per two levels and end a condition as a swift action. | {I}
4 | Order Inquisition | Protection from chaos minutes equal to your level a day; commanding order (8th): single-target greater command 3 + Wis times a day. | {I}
4 | Imprisonment Inquisition | Caging strike: confirmed criticals can entangle (Fortitude) 3 + Wis times a day; divine prison (8th): once a day a hit can hold monster (Will). | {I}
4 | Clandestine Inquisition | Invisibility as a standard action, 3 + Wis times a day; roll twice on Bluff, Disguise, Sleight of Hand or Stealth (4th); delayed spells (8th). | {I}
3 | Chivalry Inquisition | A mount as the cavalier\'s; from 8th it shares one of your judgments, two at 16th. For a mounted inquisitor. | {I}
3 | Valor Inquisition | Remove fear 3 + Wis times a day; immune to fear at 8th. | {I}
3 | Zeal Inquisition | Once a day heal level + Wis when dropped to 0 or fewer; favored enemy against a rival religion\'s members (8th). | {I}
3 | Truth Inquisition | A touch gives +1/2 level insight on one roll, 3 + Wis times a day; grasp of honesty (8th). | {I}
3 | Fervor Inquisition | Fire of belief: a ranged touch for 1d6 + 1/2 level fire against nongood (or nonevil) foes. | {I}
3 | Illumination Inquisition | A touch gives +1/2 level on one Will save or Knowledge, Perception or Sense Motive check; aura of enlightenment (4th). | {I}
3 | Final Rest Inquisition | Disrupt undead with Wis to damage, 3 + Wis times a day; unravel animation (8th): undead bane can be disruption instead. For an undead campaign. | {I}
3 | Vengeance Inquisition | Divine retribution: 1d6 + 1/2 level damage at 30 ft. (Reflex half), 3 + Wis times a day; final vengeance (8th). | {I}
3 | Politics Inquisition | Wis as well as Cha on Bluff to lie and Diplomacy to influence; heart\'s desire (8th). An intrigue face. | {I}
3 | Reformation Inquisition | Wis for Diplomacy, Intimidate and Perform (oratory). | {I}
3 | Spellkiller Inquisition | Disruptive free; +2 AC for a minute a level after you defeat a foe. | {I}
3 | Black Powder Inquisition | Firearm proficiency and Gunsmithing free; your firearm hits make arcane casters and spell-like users save or take –4 on concentration. Ask about guns. | ask={ask["guns"]}; {I}
3 | Execution Inquisition | Chosen victim: +2 on social checks and tracking against one creature a day. | {I}
3 | Banishment Inquisition | Unarmed touch attacks awe evil creatures (Will). Against fiends. | {I}
3 | True Death Inquisition | +2 damage per die when your cure spells harm undead. | {I}
3 | Restoration Inquisition | Mend the broken: heal a broken object or a creature with the broken condition. | {I}
2 | Fate Inquisition | Augury once a day; agent of fate (8th). | {I}
2 | Oblivion Inquisition | Life anchor: an aura that helps dying creatures stay alive. | {I}
2 | Recovery Inquisition | Focused search: find one person or object a day. | {I}
2 | Torture Inquisition | +2 Intimidate and touch of fatigue. | {I}
2 | Crime Inquisition | Criminal minds: fill a touched creature with criminal impulses. | {I}
2 | Secrets Inquisition | Detect secrets with detect thoughts and its kin. | {I}
2 | Sedition Inquisition | Stealth as a class skill; undermine authority. | {I}
2 | Seduction Inquisition | Disarming flirtation. Campaign-specific. | {I}
2 | Sin Inquisition | Sin sense: learn the sin that drives a target. | {I}
2 | Damnation Inquisition | Fear the flames: order a creature to act or suffer. | {I}
2 | Possession Inquisition | +2 against charm and compulsion; beast ride (4th). | {I}
2 | Revelation Inquisition | Burn shroud: an unarmed touch that burns and reveals. | {I}
2 | Excommunication Inquisition | Touch of silence: a melee touch that silences. For hunting heretical casters. | {I}
2 | Redemption Inquisition | Patient sensibility, for bringing foes back to the faith. | {I}
''')
    c.rated('domain', '''
5 | Travel | +10 ft. base speed; agile feet ignores difficult terrain, 3 + Wis times a day; dimensional hop (8th): teleport 10 ft. per level a day as a move action. |
4 | Luck | Bit of luck: a touch lets a creature roll twice on every d20 for a round, 3 + Wis times a day; good fortune (6th): reroll a d20. |
4 | Strength | Strength surge: +1/2 level on melee attacks and Str checks for a round; might of the gods (8th). |
4 | War | Battle rage: +1/2 level on melee damage for a round; weapon master (8th): borrow a combat feat. |
4 | Protection | +1 on saves (+1 per 5 levels), and lend it with a touch. |
3 | Destruction | Destructive smite: +1/2 level damage on one attack, 3 + Wis times a day; destructive aura (8th). |
3 | Good | Touch of good: +1/2 level on rolls for a round; holy lance (8th). |
3 | Law | Touch of law: a creature treats every d20 as 11 for a round; staff of order (8th). |
3 | Knowledge | Every Knowledge is a class skill; lore keeper; remote viewing (6th). |
3 | Trickery | Bluff, Disguise and Stealth as class skills; copycat: a mirror image as a move action. |
3 | Nobility | Inspiring word: +2 morale for 1/2 level rounds; Leadership at 8th. |
3 | Liberation | Freedom of movement for rounds equal to your level a day. |
2 | Healing | Rebuke death and empowered cure spells (6th). An inquisitor knows few cures. |
2 | Glory | Touch of glory on Cha checks. Better for a cleric. |
2 | Sun | Boosts channel energy, which an inquisitor doesn\'t have. |
''', title='Domains for an inquisitor')
