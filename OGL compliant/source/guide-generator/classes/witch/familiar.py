"""Witch tome: the witch's familiar (wizard familiar rules plus the witch differences), familiar choices, improved familiars and every familiar
archetype.

Witch familiar rules are from the witch class text in builder-ref; familiar abilities from group familiar-wizard-familiars; familiar
archetypes from the archetype records with cls 'familiar' (their full text). The count of familiar archetypes is printed from the data.
"""


def familiar(g, ask, ref):
    n_fa = len(ref.archetypes('familiar'))
    c = g.chapter('The Witch\'s Familiar', f'What a witch\'s familiar does differently, the best familiars, improved familiars and all {n_fa} '
                  'familiar archetypes', key='familiar')
    c.bottom('Your familiar is your spellbook with legs: it stores every spell you know, and you prepare only from it. Pick for its master bonus '
             'and its safety. A [[Compsognathus dinosaur|compsognathus]] or [[Scorpion, greensting|greensting scorpion]] (+4 initiative) or a '
             '[[Toad]] (+3 hit points) is the default; [[Improved Familiar]] at 7th opens a flying outsider. The [[Arcane Amplifier]] and '
             '[[Valet]] archetypes keep touch delivery; most others give it up, and with it your hex delivery.')
    c.h('What a witch\'s familiar does differently')
    c.bullets([
        'It follows the wizard familiar rules with your witch level as wizard level: Alertness, empathic link, share spells, improved evasion, a '
        'master bonus, natural armor and Intelligence that rise with your level, then speak with master, speak with animals of its kind, spell '
        'resistance and scry on familiar. Any familiar a wizard can choose is allowed, plus witch-only ones such as the giant flea.',
        'Store spells: it holds every spell you know, and you can\'t prepare a spell it doesn\'t store. It starts with all witch cantrips plus '
        'three 1st-level spells and Int-modifier more; two more each level; patron spells are added for free. It can\'t cast them.',
        'You commune with it for an hour, after 8 hours of sleep, to prepare spells.',
        'Deliver touch spells (3rd): touching you when you cast, it delivers the touch spell. When you use a hex, it can make the touch, and it '
        'need not be touching you. A familiar archetype that replaces deliver touch spells takes this away.',
        'Levels in other classes that grant a familiar stack with witch levels for its abilities, but it always uses the witch rules. It stores '
        'only witch spells.',
        'If it is lost or dies, replace it a day later with an 8-hour ritual costing 500 gp per witch level. The new one knows all cantrips and '
        'two spells of each level you can cast, plus patron and favored class spells. Everything else must be relearned.',
    ], 'small')
    c.callout('tip', 'Keeping your familiar alive',
              'Keep it in a pocket, a backpack or a [[Handy Haversack]] during fights, away from area spells. It has your saves (or its own, if '
              'better) and improved evasion. Buy it an [[Amulet of Natural Armor]] if it can wear one (ask your GM), and keep scrolls of your best '
              'spells so a dead familiar costs you days, not your build. The [[Iceplant]] hex gives it +2 natural armor too.')
    c.rated('familiar', '''
5 | Compsognathus dinosaur | Master gains +4 on initiative. Acting first matters most for a hexer. | db=Compsognathus dinosaur
5 | Scorpion, greensting | Master gains +4 on initiative while within 1 mile. You can leave it hidden at camp. |
4 | Toad | Master gains 3 hit points: a lot on a d6. |
4 | Rat | +2 on Fortitude saves, a weak save. |
4 | Snapping turtle | +2 on Fortitude saves, and a sturdier body. |
3 | Weasel | +2 on Reflex saves. |
3 | Fox | +2 on Reflex saves. |
3 | Hedgehog | +2 on Will saves: your good save gets better. |
3 | Raven | +3 Appraise, and it can speak a language. |
3 | Thrush | +3 Diplomacy, and it can speak a language. |
2 | Owl | +3 on Perception in shadows or darkness. A night scout. |
2 | Bat | +3 Fly. Flies, a good scout. |
2 | Cat | +3 Stealth. |
2 | Monkey | +3 Acrobatics, and hands for small tasks. |
1 | Giant flea | Witch only: +3 on Fortitude saves against disease. |
''', title='Familiars (master bonuses)', sort=True)
    c.p('Improved familiars come with the [[Improved Familiar]] feat. Their entries give an *arcane spellcaster level* (5th or 7th): your witch '
        'level counts. By official FAQ an improved familiar loses speak with animals of its kind, so it can\'t take a familiar archetype that changes '
        'that ability. The alignment limit (one step from yours) applies. The [[Demon-Sworn]] gets a quasit and the [[Pact Witch]] an outsider '
        'from its plane without the feat.', 'small')
    c.rated('familiar', f'''
4 | Lyrakien azata | Level 7th, chaotic good. A flying good outsider with spell-like abilities. [3.5e-era, reprinted] | ask={ask["old"]}
4 | Silvanshee agathion | Level 7th, neutral good. A sturdy celestial cat. |
4 | Dragon, faerie | Level 7th, chaotic good (within 1 step). A breath weapon and invisibility. |
4 | Nosoi (Psychopomp) | Level 7th, true neutral. Any neutral witch. |
3 | Pseudodragon | Level 7th, neutral good. |
3 | Imp (Devil) | Level 7th, lawful evil. Read its Bestiary statistics first. |
3 | Quasit (Demon) | Level 7th, chaotic evil. The Demon-Sworn's familiar. |
3 | Elemental, Small (any type) | Level 5th, neutral. The earliest improved option. |
3 | Sprite | Level 5th, chaotic neutral. |
3 | Mephit (any type) | Level 7th, neutral. |
2 | Homunculus | Level 7th, any alignment. |
''', title='Improved familiars')
    c.p(f'Familiar archetypes ({n_fa} in the reference files) replace some familiar abilities. Two combine only if they replace different abilities. '
        'Ratings are for a witch: losing deliver touch spells also loses hex delivery.', 'small')
    c.rated('familiar-archetype', '''
4 | Arcane Amplifier | Once a day it extends a touch spell it delivers (more at 8th and 13th); empower or heighten at 7th; maximize at 13th. Keeps deliver touch spells. |
4 | Valet | Shares your Craft skills and item creation feats (Cooperative Crafting), prestidigitation at will, your teamwork feats; delivers harmless touch spells with a move before and after. Great with [[Cauldron]]. |
4 | Protector | Bodyguard and Combat Reflexes to raise your AC; at 5th it splits damage with you as shield other; In Harm's Way at 11th. Replaces deliver touch spells. |
3 | Patron Familiars | Witch only. A power by patron (Agility speed, Elements energy touch, Strength swaps Str and Int, Wisdom gains Wis, and more), but every patron spell arrives a level late. |
3 | Sage | Int equals 5 + your level and every Knowledge untrained; slower natural armor. A walking library. |
3 | Mascot | Its empathic link, share spells and touch delivery extend to party members at caster level –2; at 13th it can use a teammate's statistics. |
3 | Decoy | Deceitful, speaks your languages at 5th, mimics your voice at 7th, takes your shape at 11th. Keeps deliver touch spells. |
3 | Elemental Familiar | An elemental subtype and an element's gift (fire spit, fly speed, swim or natural armor). |
3 | Infiltrator | Uncanny dodge, scrying on it at 7th, a telepathic bond at 11th. It shares only divination spells. |
3 | Emissary | Guidance at will and a shared Will save against mind control. Needs a master who worships a single deity. Replaces deliver touch spells. |
2 | Pilferer | Constant nondetection and theft feats. Replaces deliver touch spells. |
2 | Ambassador | Persuasive, social class skills and higher Cha. Needs a familiar that can speak. |
2 | Animal Exemplar | Wild empathy and later charm and dominate animal for its own kind. Replaces deliver touch spells. |
2 | Egotist | It takes Alertness and the master bonus for itself. Replaces deliver touch spells. |
2 | Prankster | Ghost sound, mage hand and prestidigitation at will and dirty tricks. Replaces deliver touch spells. |
2 | Occult Messenger | Psychic Sensitivity nearby and help with psychic skill unlocks. Replaces deliver touch spells. |
2 | Mauler | +1 Str every 2 levels and morale bonuses, but it can never speak and loses deliver touch spells. Your spellbook shouldn't be in melee. |
1 | Parasite | Burrows into a host and later controls it. Dangerous to your spellbook. |
1 | Figment | Can never be a witch's familiar, by its own text. |
1 | Soulbound Familiar | Can never be a witch's familiar, by its own text. |
1 | School Familiar | Built on a wizard's arcane school: a witch has none. |
1 | Bloodline Familiars | A sorcerer or bloodrager option. |
''', title='Familiar archetypes', sort=True)
    c.h('Archetypes that replace the familiar')
    c.p('About a third of the witch archetypes swap the familiar for an object that stores spells the same way: no walking spellbook to protect, but '
        'usually no Alertness, master bonus or hex delivery either. See [[ch:archetypes]].', 'small')
    c.table(['Archetype', 'Spells live in', 'Touch delivery'], [
        ['[[Bonded Witch]]', 'A bonded item (amulet, ring, staff, wand or weapon)', 'None; a daily item spell instead'],
        ['[[Gravewalker]]', 'A skin poppet', 'Ranged touch through the poppet inside your aura'],
        ['[[Cartomancer]]', 'A Hidden Tarot deck', 'A thrown card (Deadly Dealer)'],
        ['[[Scarred Witch Doctor]]', 'A fetish mask', 'None; +2 Int for spells and hexes'],
        ['[[Ashiftah]]', 'A veil', 'A strip of the veil, 20 ft.'],
        ['[[Bouda]]', 'A fetish', 'Ranged touch, 1/4 level times a day'],
        ['[[Mirror Witch]]', 'A mirror (an immobile familiar)', 'None'],
        ['[[Wyrm Witch]]', 'A treasure hoard', 'None'],
        ['[[Ley Line Guardian]]', 'No familiar (spontaneous casting)', 'None'],
    ], [0.25, 0.42, 0.33])
