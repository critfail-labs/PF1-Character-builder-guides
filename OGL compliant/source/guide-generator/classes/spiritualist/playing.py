"""Spiritualist tome: Playing a Spiritualist. Action economy with a phantom, bonded manifestation turn by turn, the tether, level-by-level
advice and tactics.

Everything here is drawn from the Spiritualist and Phantom texts and the focus texts in builder-ref; no new rules."""


def playing(g, ask):
    c = g.chapter('Playing a Spiritualist', 'Two bodies, one set of actions: the phantom, bonded manifestation and advice for every level',
                  key='playing')
    c.bottom('Decide before each fight whether the phantom is out or in. Out: manifest it a minute ahead, buff it, fight beside it for spiritual '
             'interference and spend your hit points to keep it standing. In: keep shared consciousness and use bonded manifestation for the shield '
             'or the haze. From 10th (fused consciousness) you keep most of the in-mind benefits with it out, and phantom recall lets you switch '
             'states as a swift action in an emergency.')
    c.h('Out or in? The decision for each fight')
    c.table(['Situation', 'Phantom', 'Why'], [
        ['A planned fight (you open the door)', 'Fully manifested, ectoplasmic', 'A full-BAB body with its aura; you get spiritual interference.'],
        ['Ambush, no minute to spare', 'In your mind: bonded manifestation', 'A swift action for +4 shield AC, or concealment against archers.'],
        ['Mind-control casters, harpies, vampires', 'In your mind (or out from 10th)', '+4 to +8 on your saves and the shunt; fused consciousness keeps them.'],
        ['Ghosts and haunts', 'Incorporeal, or incorporeal bonded manifestation (8th)', 'It slams incorporeal foes; ghost touch on your own weapon.'],
        ['Scouting a fortress', 'Incorporeal, with bonded senses', 'It passes walls and flies at 9th; you watch through its eyes.'],
        ['Exploring for hours', 'Out, if the tether allows', 'It can stay out all day, but sleep sends it back (zeal fixes that at 12th).'],
        ['It is nearly banished', 'Phantom recall into your mind', 'Swift or immediate action from 6th. It keeps its damage, but it is safe.'],
    ], [0.32, 0.28, 0.4], small=False)
    c.h('A round with a manifested phantom')
    c.table(['Who', 'Swift', 'Move', 'Standard or full round', 'Free or immediate'], [
        ['Phantom', 'Its aura (7th), hated target (7th), flagrant disregard', 'Close in; phase lurch around cover', 'Full attack with both slams, or '
         'opening strike (kindness), or a daily power', 'Nothing; deliver your touch spell (immediate, 3rd+)'],
        ['You', 'Bonded manifestation is not usable while it is out; quickened spells', 'Stay in its reach (spiritual interference); center '
         'yourself for a thought component', 'Your spell: [[Haste]], [[Heroism]], control, or a touch spell it delivers', 'Etheric tether: '
         'your hit points for its; phantom recall (6th, swift or immediate)'],
    ], [0.12, 0.22, 0.2, 0.26, 0.2], small=False)
    c.p('The phantom acts on your initiative and takes orders through the link as a free action, even off your turn. Decide its action before your '
        'turn comes so the table keeps moving. It provokes and is flanked like any creature: put it where foes must deal with it.', 'small')
    c.h('Bonded manifestation, turn by turn')
    c.table(['Level', 'Ectoplasmic (choose for melee)', 'Incorporeal (choose against archers and ghosts)'], [
        ['3rd', '+4 shield bonus to AC, also against incorporeal touch attacks; no check penalty or spell failure.', 'Concealment against ranged attacks.'],
        ['8th', 'Tendrils: once a round, a swift or standard action, attack with one or both tendrils using the phantom\'s ectoplasmic attack bonus '
                'and slam dice (or manipulate objects).', 'Your unarmed strikes and melee weapons count as ghost touch.'],
        ['13th', '+6 armor bonus with no check penalty, spell failure or speed loss: drop your armor.', 'Standard action: invisible (as invisibility) '
                 'until the start of your next turn.'],
        ['18th', 'Full-round action: one attack roll (roll twice, take the better) against every creature in your reach.', 'The incorporeal '
                 'subtype and fly 30 ft. (good).'],
    ], [0.08, 0.5, 0.42], small=False)
    c.callout('tip', 'The free tendril attack',
              'From 8th, ectoplasmic bonded manifestation gives you a swift-action tendril attack every round that uses the phantom\'s attack bonus and '
              'slam dice, not your own. A spiritualist who stays in her mind can cast a spell (standard) and still attack with a tendril (swift), or '
              'full attack with a scythe and add the tendrils. Rounds: 3 + level a day, doubled by dual bond at 17th; phantom recall into your mind can '
              'start it for 1 extra round.')
    c.h('The tether and keeping the phantom alive')
    c.bullets([
        'Stay within 50 ft. An ectoplasmic phantom 50 to 100 ft. away costs you a full-round concentration (a spell-level 1 to 6 check if disturbed) '
        'each turn; beyond 100 ft. it is banished for 24 hours. An incorporeal one must stay within 50 ft. and in line of effect.',
        'Spend hit points through etheric tether when a hit would banish it. You heal faster than it does, and a banished phantom is a day lost.',
        'Heal it after each fight: [[Cure Light Wounds]] through [[Cure Critical Wounds]] are on your list, and wands of them are cheap. The Heal '
        'skill works only while it is ectoplasmic.',
        'At 14th, spiritual bond turns the phantom into your own spare hit points; keep it healthy for your sake too.',
        'Dismissal and banishment work on a manifested phantom. Against foes with them, pull it back into your mind (phantom recall) when they start casting.',
    ], 'small')
    c.h('Level by level')
    c.table(['Level', 'What changes and what to do'], [
        ['1st', 'Phantom (one feat, 1 HD), shared consciousness, tether. Manifest it for every planned fight; it is your front line.'],
        ['2nd to 3rd', 'Bonded senses (2nd) for scouting. Bonded manifestation (3rd): a +4 shield for surprise fights. Deliver touch spells at 3rd.'],
        ['4th to 6th', 'Spiritual interference (4th): stand in its reach. 2nd-level spells (4th). Phantom 1d8 slams and DR 5/magic at 5th; phantom recall (6th).'],
        ['7th', 'The focus aura and 3rd-level spells ([[Haste]], [[Heroism]], [[Fly]], [[Dispel Magic]]). The biggest jump in the class.'],
        ['8th to 9th', 'Tendrils or ghost touch in bonded manifestation (8th). Incorporeal flight for the phantom (9th).'],
        ['10th', 'Fused consciousness: Skill Focus and the shunt with the phantom out. DR 10/magic, aligned slams, 4th-level spells.'],
        ['12th', 'Greater spiritual interference (party +2 AC and saves), +8 against mind-affecting effects, the 12th-level focus power.'],
        ['13th to 14th', '+6 armor or invisibility in bonded manifestation (13th), 5th-level spells, 2d6 slams; spiritual bond (14th).'],
        ['16th to 17th', '6th-level spells ([[Heal]], [[Heroism, Greater|greater heroism]], [[Disintegrate]]); dual bond and the 17th-level focus power.'],
        ['18th to 20th', 'Whirlwind tendrils or incorporeal flight (18th), DR 15/— (20th), and the capstone ([[Potent Phantom]] is the pick).'],
    ], [0.14, 0.86], small=False)
    c.h('Tactics by role')
    c.table(['Role', 'Tactics'], [
        ['Phantom striker', 'Buff before the door: [[Magic Fang, Greater|greater magic fang]] (hours), then [[Haste]] in round 1. Send the phantom '
                            'at the biggest melee threat and stay 10 ft. behind it, in its reach for spiritual interference but out of the foe\'s.'],
        ['Aura support', 'Put the phantom where its aura covers the most allies (zeal, dedication) or foes (despair, jealousy, whimsey). Incorporeal '
                         'form keeps the aura up while most attacks miss it; auras marked "either form" work there.'],
        ['Caster with a guard', 'A dedication or jealousy phantom stands between you and the enemy. Cast control spells ([[Slow]], [[Black Tentacles]], '
                                '[[Phantasmal Killer]]) while it punishes anything that reaches you.'],
        ['Bonded melee', 'Phantom in your mind: swift action for bonded manifestation, then fight with a scythe or kukri. At 8th, a tendril attack '
                         'every round; at 13th, drop your armor for the +6 armor bonus.'],
        ['Healer', 'A kindness phantom heals with lay on hands; you cure. Deliver touch spells lets the phantom carry a cure across the room as '
                   'an immediate action.'],
    ], [0.2, 0.8], small=False)
