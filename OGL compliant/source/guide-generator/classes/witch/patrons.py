"""Witch tome: every patron theme (group witch-patrons) and every unique patron (group witch-unique-patrons), with its spells.

The spell lists are read from each patron's own text in builder-ref at build time (so they can't drift from the refs); the rating and the
comment are written here. Counts are printed from the data. The record "Unique Witch Patrons" is the rules intro, not a patron.
"""
import re

# rating, comment (comment: what the list adds that the witch list lacks, and who wants it)
THEMES = {
    'Agility': (5, 'Haste at 6th, freedom of movement, polymorph and shapechange: the best buff list a witch can get.'),
    'Time': (5, 'Haste at 6th, then teleport, disintegrate and time stop. The other top pick.'),
    'Ancestors': (4, 'Bless, aid and prayer for the party, greater heroism and refuge. A buffer\'s patron.'),
    'Fate': (4, 'Contingency and maze, then wish at 18th.'),
    'Healing': (4, 'Restoration, greater restoration, mass cures and true resurrection. The healer\'s patron.'),
    'Wisdom': (4, 'Shield of faith, globes of invulnerability, spell turning and mage\'s disjunction. Defence.'),
    'Trickery': (4, 'Mirror image at 4th, major image, mislead, reverse gravity and time stop.'),
    'Deception': (4, 'Invisibility at 4th, confusion, mass invisibility and time stop.'),
    'Insanity': (4, 'Hideous laughter at 4th, confusion and insanity. The enchanter-controller\'s patron.'),
    'Elements': (4, 'Fireball, wall of ice, freezing sphere, fire storm and meteor swarm: the blaster\'s patron.'),
    'Endurance': (4, 'Protection from energy, spell resistance, greater restoration, then miracle at 18th.'),
    'Shadow': (4, 'Shadow conjuration and evocation: a little of every list. Shades at 18th.'),
    'Protection': (4, 'Stoneskin at 8th, interposing hand, prismatic wall and freedom.'),
    'Death': (4, 'Circle of death, finger of death and power word kill: kill spells late.'),
    'Aurora': (3, 'Color spray at 2nd and hypnotic pattern at 4th, then the prismatic spells.'),
    'Enchantment': (3, 'Dominate person, geas, demand, dominate monster. Several are on the witch list already. Required for some Seducers.'),
    'Animals': (3, 'Summon nature\'s ally IV and IX, animal growth, beast shape IV.'),
    'Strength': (3, 'Divine favor, divine power and righteous might: the melee witch\'s patron.'),
    'Transformation': (3, 'Beast shape, form of the dragon and shapechange: a shapeshifter\'s patron.'),
    'Occult': (3, 'Command undead, black tentacles, create undead and trap the soul.'),
    'Plague': (3, 'Animate dead at 8th, create undead and create greater undead: the necromancer\'s patron.'),
    'Portents': (3, 'Divination, legend lore, vision, moment of prescience, foresight.'),
    'Spirits': (3, 'Invisibility, spiritual ally, planar ally and etherealness.'),
    'Peace': (3, 'Sanctuary, dismissal, forcecage and antipathy.'),
    'Recovery': (3, 'Remove paralysis, freedom of movement, heroes\' feast and mass heal.'),
    'Storms': (3, 'Call lightning, ice storm, wind walk and storm of vengeance.'),
    'Winter': (3, 'Ice storm, wall of ice, cone of cold and polar ray: for a Winter Witch.'),
    'Devotion': (3, 'Divine favor, magic vestment, flame strike, holy aura and mass heal.'),
    'Mercy': (3, 'Cure light wounds, remove curse, restoration, heroes\' feast and true resurrection.'),
    'Boundaries': (3, 'Magic circle, dimensional anchor, banishment, dimensional lock and gate.'),
    'Conspiracies': (3, 'Disguise other, tongues, dominate person and symbol of persuasion.'),
    'Nightmares': (3, 'Phantasmal killer, nightmare and symbol of weakness.'),
    'Jynx': (3, 'Bestow curse, eyebite, spell turning, energy drain. Required for some Hagbound witches.'),
    'Thorns': (3, 'Thorny entanglement, wall of thorns, blade barrier and mage\'s sword.'),
    'Spring': (3, 'Alter self, lightning arc, chain lightning and time stop.'),
    'Autumn': (3, 'Create pit, acid fog, horrid wilting and wail of the banshee.'),
    'Vengeance': (2, 'Pain strike, shout and incendiary cloud.'),
    'Moon': (2, 'Darkness, owl\'s wisdom, aspect of the wolf and meteor swarm.'),
    'Light': (2, 'Daylight, rainbow pattern, sunbeam and sunburst.'),
    'Summer': (2, 'Goodberry, flaming sphere, wall of fire, sunbeam and sunburst.'),
    'Water': (2, 'Water breathing, control water, elemental body III and IV (water only) and tsunami. For a sea campaign.'),
    'Mountain': (2, 'Stone shape, spike stones, wall of stone and flesh to stone.'),
    'Revenge': (2, 'Rage, beast shape III and storm of vengeance.'),
    'Rot': (2, 'Fungal infestation, epidemic, creeping doom and horrid wilting.'),
    'Space': (2, 'Twisted space, blink, repulsion and bilocation.'),
    'Stars': (2, 'Guiding star, dream and astral projection.'),
    'Decadence': (2, 'Charm monster, dream and symbol of strife.'),
    'Entropy': (2, 'Lesser confusion, feeblemind, antimagic field and insanity.'),
    'Ethereal': (2, 'Ectoplasmic spells and etherealness. For a ghost-hunting campaign.'),
    'Mind': (2, 'Mindscape spells from Occult Adventures. Table-dependent.'),
    'Plant': (2, 'Entangle, tree stride, animate plants and shambler. The same list as Woodlands.'),
    'Woodlands': (2, 'Entangle, tree stride, animate plants and shambler. The same list as Plant.'),
}


def _spells(text):
    """'2nd — jump, 4th — cat's grace, ...' -> '2nd jump · 4th cat's grace · ...' from the patron's own text."""
    t = text.replace('\n', ' ')
    t = re.sub(r'^.*?(?=2nd)', '', t, count=1)
    parts = re.findall(r'(\d+(?:st|nd|rd|th))\s*[—–-]\s*([^,.]+(?:\([^)]*\))?)', t)
    return ' · '.join(f'{lv} {sp.strip()}' for lv, sp in parts)


def patrons(g, ref, ask):
    recs = ref.options('witch-patrons')
    uniq = [r for r in ref.options('witch-unique-patrons') if r['n'] != 'Unique Witch Patrons']
    c = g.chapter('Patrons and Patron Spells', f'All {len(recs)} patron themes and {len(uniq)} unique patrons, with their spells',
                  key='patrons')
    c.bottom('A patron adds nine spells, one at 2nd and every two levels after, to your list and your familiar. Pick for the spells your list '
             'lacks: [[Agility]] or [[Time]] for haste at 6th, [[Ancestors]] for bless and prayer, [[patron:Healing|Healing]] for the restorations, '
             '[[Trickery]] for mirror image, [[Elements]] for a blaster. Patron spells follow witch level only: a prestige class that adds '
             'spellcasting doesn\'t add patron spells (official FAQ).')
    c.p('The level on each spell is the witch level that adds it (spell level is about half that: the 2nd-level spell is a 1st-level spell). A '
        'spell already on the witch list gains you nothing new but is still free to know. Several archetypes replace some patron spells: see '
        '[[ch:archetypes]].', 'small')
    missing = [r['n'] for r in recs if r['n'] not in THEMES]
    if missing:
        raise SystemExit(f'patrons.py: no rating for {missing}')
    rows = []
    for r in recs:
        rating, note = THEMES[r['n']]
        sp = _spells(ref.text('class-options', r['_i']).get('t', ''))
        rows.append(f"{rating} | {r['n']} | {note} Spells: {sp}. | lvl=1")
    c.rated('patron', '\n'.join(rows), title='Patron themes', sort=True)
    c.p('Unique patrons (Blood of the Coven) are a specific entity behind a theme. Each limits you to four themes, grants a hex at 1st, adds a '
        'drawback and swaps a few of the theme\'s spells. Once chosen, a specific patron can\'t be changed.', 'small')
    c.rated('patron', f'''
4 | Infernal Contract | A free misfortune hex at 1st. Each day you deal 1d6 damage to yourself (+1d6 at 5th and every 5 levels), and your soul goes to Abaddon, the Abyss or Hell. Themes: Enchantment, Strength, Trickery, Vengeance. Spells: 8th lesser planar ally · 12th planar ally · 16th greater planar ally (your patron's kind only). | lvl=1
4 | Celestial Agenda | A free ward hex at 1st. Must be good; –2 on skill checks to deceive or threaten. Themes: Endurance, Healing, Light, Portents. Spells: 4th castigate · 10th rebuke · 16th greater planar ally (good outsiders only). | lvl=1
3 | The Condition of All | A free scar hex at 1st. You lose spells and hexes (not the familiar) while your alignment differs from the one you started with. Themes: Elements, Time, Transformation, Wisdom. Spells: 2nd forbid action · 8th dismissal · 12th geas/quest. | lvl=1
2 | Empath | A free tongues hex at 1st; –5 on saves against emotion effects. Themes: Ancestors, Mind, Spirits, Wisdom. Spells: 2nd burst of insight · 6th analyze aura · 10th retrocognition. | lvl=1
2 | Hag's Calling | A free coven hex at 1st; you can't use or receive aid another. Themes: Moon, Plague, Shadow, Vengeance. Spells: 2nd disguise self · 8th sending · 10th commune. | lvl=1
2 | Fey Gifts | A free charm hex at 1st; once a day the GM can make you reroll a check, attack or save and take the worse. Themes: Agility, Enchantment, Trickery, Winter. Spells: 2nd disguise self · 4th hideous laughter · 16th irresistible dance. | lvl=1
2 | Green Whispers | A free feral speech hex at 1st; iron or steel burns you (1d3 a round) and metal armor stops your spells. Themes: Animals, Endurance, Moon, Transformation. Spells: 2nd entangle · 6th plant growth · 10th tree stride. | lvl=1
1 | Shadowbound | A free disguise hex at 1st, and light blindness. Themes: Death, Deception, Ethereal, Shadow. Spells: 8th shadow conjuration · 12th shadow walk · 16th greater shadow evocation. | lvl=1
1 | Touched by the Outer Gods | A free unnerve beasts hex at 1st; –2 on saves against confusion and emotion, and such effects last at least 1 round even on a save. Themes: Insanity, Occult, Stars, Transformation. Spells: 2nd lesser confusion · 8th dreadscape · 10th compelling rant. | lvl=1
''', title='Unique patrons', sort=True)
    c.callout('note', 'Patrons that archetypes replace',
              'The Pact Witch (planar pact spells), Rhetorician (its own list), Alley Witch (crowd patron), Havocker (a kineticist element) and '
              'Season Witch (a season) give up the normal patron; the Wyrm Witch must take one of six draconic patrons; the Dimensional Occultist '
              'must take Dimensions. Others (Dreamweaver, Flood Walker, Gravewalker, Hag of Hidden Hag Goddess, Mountain Witch, Sea Witch, Demon-Sworn) '
              'keep a patron but swap some of its spells.')
