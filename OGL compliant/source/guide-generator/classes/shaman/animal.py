"""Shaman tome: the spirit animal (familiar rules), familiar choices, improved familiars and every familiar archetype.

Spirit animal rules are from the shaman class text in builder-ref; familiar abilities from group familiar-wizard-familiars; familiar archetypes
from the archetype records with cls 'familiar' (their full text). The count of familiar archetypes is printed from the data.
"""


def spirit_animal(g, ask, ref):
    n_fa = len(ref.archetypes('familiar'))
    c = g.chapter('The Spirit Animal', f'Familiar rules, the best familiars, improved familiars and all {n_fa} familiar archetypes', key='spirit-animal')
    c.bottom('Your spirit animal is a wizard familiar at your shaman level, plus a trait from your main spirit, and you need it to prepare spells. '
             'Pick for defence first: a [[Compsognathus dinosaur|compsognathus]] or [[Scorpion, greensting|greensting scorpion]] (+4 initiative) or '
             'a [[Toad]] (+3 hit points) is the best master bonus, and the Stone spirit\'s DR 5/adamantine or the Bones spirit\'s blur keep it alive. '
             'The [[Protector]] archetype turns it into a bodyguard; the [[Arcane Amplifier]] extends and empowers the touch spells it delivers.')
    c.h('How the spirit animal works')
    c.bullets([
        'It follows the wizard familiar rules with your shaman level as wizard level: Alertness while it is within arm\'s reach, empathic link, share '
        'spells, improved evasion, a master bonus from its kind, natural armor and Intelligence that rise with your level, and later speak with '
        'master, speak with animals of its kind, spell resistance and scry on familiar.',
        'Any familiar a wizard can choose is allowed. It counts as an outsider (native) for spells and effects, and as a familiar for every spell, '
        'effect and ability that affects familiars (so familiar feats and familiar archetypes apply).',
        'You commune with it for an hour to prepare spells. It doesn\'t store spells like a witch\'s familiar (unless you also have witch levels, '
        'when it serves your patron too).',
        'From 3rd it delivers touch spells, and touch hexes without being in contact with you.',
        'Levels in other classes that grant a familiar stack with shaman levels for its abilities; it always uses the shaman rules.',
        'If it dies: after 24 hours, an 8-hour ritual with 500 gp of components per shaman level replaces it with the same kind of creature. Until '
        'then you can\'t prepare spells or use spirit magic.',
    ], 'small')
    c.rated('familiar', '''
5 | Compsognathus dinosaur | Master gains +4 on initiative. Acting first matters most for a hexer. | db=Compsognathus dinosaur
5 | Scorpion, greensting | Master gains +4 on initiative while within 1 mile. The same bonus, and you can leave it safely at camp. |
4 | Toad | Master gains 3 hit points. |
4 | Rat | +2 on Fortitude saves, your weak save. |
4 | Snapping turtle | +2 on Fortitude saves, and a sturdier body. |
3 | Weasel | +2 on Reflex saves. |
3 | Fox | +2 on Reflex saves. |
3 | Hedgehog | +2 on Will saves: your good save gets better. |
3 | Thrush | +3 Diplomacy, and it can speak a language: suits the Ambassador archetype. |
3 | Raven | +3 Appraise, and it can speak a language. |
2 | Owl | +3 on Perception in shadows or darkness. A night scout with the Heavens spirit's fly speed. |
2 | Hawk | +3 on Perception in bright light. Already flies. |
2 | Bat | +3 Fly. Flies, a good scout. |
2 | Cat | +3 Stealth. |
2 | Monkey | +3 Acrobatics, and hands for small tasks. |
''', title='Familiars (master bonuses)', sort=True)
    c.p('Improved familiars come with the [[Improved Familiar]] feat. Their entries give an *arcane spellcaster level* (5th or 7th). An official FAQ '
        'settles it for a shaman: use your effective wizard level (your shaman level) in its place, and a shaman\'s spirit animal can be an improved '
        'familiar. An improved familiar loses speak with animals of its kind, so it can\'t take a familiar archetype that changes that ability. The '
        'alignment limit (one step from yours) applies.', 'small')
    c.rated('familiar', f'''
4 | Lyrakien azata | Level 7th, chaotic good. A flying, good-aligned outsider with spell-like abilities. [3.5e-era, reprinted] | ask={ask["old"]}
4 | Silvanshee agathion | Level 7th, neutral good. A sturdy celestial cat. |
4 | Dragon, faerie | Level 7th, chaotic good (within 1 step). A breath weapon and invisibility. |
4 | Nosoi (Psychopomp) | Level 7th, true neutral. Any neutral shaman; fits the Bones and Ancestors spirits. |
3 | Pseudodragon | Level 7th, neutral good. |
3 | Imp (Devil) | Level 7th, lawful evil. Read its Bestiary statistics first. |
3 | Elemental, Small (any type) | Level 5th, neutral. The earliest improved option; pairs with the elemental spirits. |
3 | Sprite | Level 5th, chaotic neutral. |
3 | Mephit (any type) | Level 7th, neutral. |
2 | Homunculus | Level 7th, any alignment. |
''', title='Improved familiars')
    c.p(f'Familiar archetypes ({n_fa} in the reference files) replace some familiar abilities. Two can be combined only if they replace different '
        'abilities. Ratings are for a spirit animal: a familiar archetype that gives up deliver touch spells costs you hex and touch-spell delivery.',
        'small')
    c.rated('familiar-archetype', '''
4 | Protector | Bodyguard and Combat Reflexes to raise your AC with aid another; at 5th, split damage with you as shield other while touching; at 11th, In Harm's Way and hit points equal to yours. Replaces deliver touch spells, so no hex delivery. |
4 | Arcane Amplifier | Once a day it extends a touch spell it delivers (more at 8th and 13th); empower or heighten +2 at 7th; maximize at 13th. Keeps deliver touch spells. Strong on cures and touch buffs. |
4 | Valet | Shares your Craft skills and item creation feats with Cooperative Crafting, casts prestidigitation at will, has your teamwork feats; delivers harmless touch spells with a move before and after. Great with the Fetish hex. |
3 | Sage | Int equals 5 + your level and every Knowledge untrained with + half your level; slower natural armor. A walking library for a Lore shaman. |
3 | Emissary | Guidance at will and a shared Will save against mind control. Needs a master who worships a single deity; most shamans don't. Replaces deliver touch spells. |
3 | Mascot | Its empathic link, share spells and touch delivery extend to party members at caster level –2; at 13th it can use a teammate's statistics. |
3 | Decoy | Deceitful, speaks your languages at 5th and mimics your voice at 7th, takes your shape at 11th. Keeps deliver touch spells. |
3 | Elemental Familiar | An elemental subtype and an element's gift (a fire spit, a fly speed, swim, extra natural armor), and an elemental language. Suits the elemental spirits. |
3 | Infiltrator | Uncanny dodge, scrying on it at 7th and a telepathic bond at 11th. A spy; it shares only divination spells. |
2 | Pilferer | Constant nondetection and theft feats. Replaces deliver touch spells. |
2 | Ambassador | Persuasive, social class skills and a high Cha. Needs a familiar that can speak (raven, thrush or improved). |
2 | Animal Exemplar | Wild empathy and later charm and dominate animal, for its own kind only. Replaces deliver touch spells. |
2 | Egotist | It takes Alertness and your master bonus for itself. Replaces deliver touch spells with a reach-style trick. A roleplaying pick. |
2 | Prankster | Ghost sound, mage hand and prestidigitation at will and dirty tricks. Replaces deliver touch spells. |
2 | Occult Messenger | Psychic Sensitivity while it is close and help with psychic skill unlocks. Replaces deliver touch spells. |
2 | Mauler | +1 Str every 2 levels and morale bonuses when you drop a foe, but it can never speak and loses deliver touch spells. A spirit animal shouldn't be in melee. |
1 | Parasite | Burrows into a host (1d6 Con damage) and later controls it. Horror flavour, dangerous to your own conduit. |
1 | Figment | Can't be a shaman's spirit animal, by its own text. |
1 | Soulbound Familiar | Can't be a shaman's spirit animal, by its own text. |
1 | School Familiar | Built on a wizard's arcane school: a shaman has none. |
1 | Bloodline Familiars | A sorcerer or bloodrager option, not for shamans. |
1 | Patron Familiars | A witch option, not for shamans (a shaman-witch's animal still uses the shaman rules). |
''', title='Familiar archetypes', sort=True)
    c.h('Spirit animals by spirit')
    c.table(['Spirit', 'Its spirit animal gains', 'Good pairing'], [
        ['Stone', 'DR 5/adamantine', 'Any small familiar: it shrugs off most hits.'],
        ['Bones', 'Constant blur', 'A flying familiar that stays out of reach.'],
        ['Heavens', 'Fly 5 ft. (or +10 ft.)', 'An owl or bat that becomes a faster flier.'],
        ['Life', 'Fast healing 1', 'A toad or turtle that heals between fights.'],
        ['Battle', '+2 natural armor', 'A Protector bodyguard.'],
        ['Lore', '+2 initiative, +4 Stealth', 'A Sage scout.'],
        ['Slums', '+4 initiative', 'A rat in the gutters.'],
        ['Nature and Mammoth', 'Woodland movement; +2 Str', 'Both turn it into an animal companion at 16th (true ability).'],
    ], [0.18, 0.32, 0.5])
    c.p(f'When the Nature or Mammoth true ability turns your spirit animal into an animal companion, it keeps its spirit animal abilities and '
        f'Intelligence. How familiar and companion abilities combine is Ask Your GM #{ask["companion"]}.', 'small')
