"""Kineticist tome: elements, blasts and defenses, infusions and utility wild talents.

Every one of the 278 wild talents in builder-ref (kineticist-talents-a-s, 213, and kineticist-talents-t-w, 65) is rated once.
Element, type, level and burn come from talent_data.TALENTS (parsed from the 'Element ...; Type ...; Level ...; Burn ...'
header in text/class-options.json); ratings and notes from rate_data.R. Lvl is the earliest kineticist level for a
primary-element kineticist: a level-N talent needs kineticist level 2N (1st-level talents at 1st), defenses come at 2nd,
composite blasts at 7th (expanded element). An expanded element's talents come 4 levels later.
"""
from .talent_data import TALENTS
from .rate_data import R

ELEMENTS = ['aether', 'air', 'earth', 'fire', 'water', 'wood', 'void']


def _kind(t):
    if 'blast' in t:
        return 'blast'
    if t == 'defense':
        return 'defense'
    if 'infusion' in t:
        return 'infusion'
    return 'utility'


def _lvl(name):
    el, t, lv, burn = TALENTS[name]
    if t.startswith('simple'):
        return 1
    if t.startswith('composite'):
        return 7
    if t == 'defense':
        return 2
    n = int(lv)
    return 1 if n == 1 else 2 * n


def _info(name, show_el=True):
    el, t, lv, burn = TALENTS[name]
    bits = []
    if show_el:
        bits.append(el)
    if 'infusion' in t:
        bits.append(t.replace(' infusion', ''))
    elif 'blast' in t:
        bits.append(t)
    if lv != '—':
        bits.append(f'level {lv}')
    bits.append(f'burn {burn}' if burn != '—' else 'no burn')
    return ' · '.join(bits)


def _rows(names, show_el=False):
    out = []
    for n in names:
        r, note = R[n]
        out.append(f'{r} | {n} | {note} | lvl={_lvl(n)}; info={_info(n, show_el)}')
    return '\n'.join(out)


def _pick(kind, el=None, shared=False):
    out = []
    for n, (e, t, lv, b) in TALENTS.items():
        if _kind(t) != kind:
            continue
        multi = ',' in e
        if shared:
            if multi:
                out.append(n)
        elif not multi and e == el:
            out.append(n)
    return out


def count(kind):
    return sum(1 for v in TALENTS.values() if _kind(v[1]) == kind)


def elements(g, ask):
    c = g.chapter('Elements and Blasts', 'The seven elements, every simple and composite blast, and the elemental defenses', key='elements')
    c.bottom('Pick your element for its defense and talents first, its blast second. **Earth** (flesh of stone) and **water** (shroud of water, '
             'kinetic healer) are the safest; **fire** has the most damage infusions; **air** flies at 6th; **aether** throws foes and heals; '
             '**wood** and **void** come from Player Companions and are solid. At 7th, expanding into your own element gives the strongest '
             'composite blast (blue flame, metal, ice, force, thunderstorm, verdant, void); expanding into another gives a second defense '
             'option (with Expanded Defense) and its utility talents.')
    c.p('An element gives two class skills, a basic utility talent, one simple blast (air, water, wood and void each offer two to choose from) and its '
        'defense at 2nd. You take talents only from your elements and the universal list. Talents from an expanded element come 4 levels late. '
        'The element texts and talent lists are from the reference files (kineticist-elements).', 'small')
    c.rated('element', '''
5 | Earth | Flesh of stone is the best defense in the class, earth blast picks its damage type, and metal blast (earth/earth) beats DR. Climb, burrow and stone shaping. Class skills: Climb, Knowledge (dungeoneering). | info=geokineticist
4 | Water | Shroud of water (AC), kinetic healer, two blasts (water and cold), and the best control talents: slick, entangling, chilling. Ice blast at water/water. Class skills: Knowledge (nature), Swim. | info=hydrokineticist
4 | Fire | The most damage infusions (fan of flames, burning, flash, explosion) and blue flame blast at fire/fire. Searing flesh is a weak defense, so expand into earth or water and take Expanded Defense. Class skills: Escape Artist, Knowledge (nature). | info=pyrokineticist
4 | Air | Electric blast targets touch AC, wings of air flies at 6th, enveloping winds stops arrows, and celerity hastes the party. Class skills: Fly, Knowledge (nature). | info=aerokineticist
4 | Aether | Foe throw, telekinetic maneuvers, kinetic healer and force ward. Telekinetic blast needs objects to throw: carry a bag of rocks. Class skills: Knowledge (engineering), Sleight of Hand. | info=telekineticist
4 | Wood | Wood blast, entangling, impale and toxic infusions, wood healer with positive blast, and wood soldiers late. Flesh of wood is a middling defense. Class skills: Handle Animal, Knowledge (nature). | info=phytokineticist (Occult Origins, Ultimate Wilderness)
3 | Void | Gravity blast with pushing, pulling and weighing, flight at 6th through gravity control, and emptiness, a weak defense. Negative blast is poor against undead. Class skills: Escape Artist, Knowledge (dungeoneering). | info=chaokineticist (Occult Origins)
- | Universal | Not an element you choose: the talents every kineticist can take (kinetic blade, extended range, wall, expanded defense). | info=all kineticists
''', extra='info', sort=True)
    c.h('Expanded element: which pairing gives what')
    c.table(['Primary', 'Expand into', 'Composite blasts you gain'], [
        ['Any', 'Same element', 'Force (aether), thunderstorm (air), metal (earth), blue flame (fire), ice (water), verdant (wood), void blast (void); '
                                'plus one extra talent of your element. Twice at 7th and 15th: +1 attack, damage, caster level and DCs.'],
        ['Air', 'Earth / Fire / Water / Wood', 'Sandstorm / plasma / blizzard and charged water / spring.'],
        ['Earth', 'Fire / Water / Wood', 'Magma / mud / autumn.'],
        ['Fire', 'Water / Wood', 'Steam / summer.'],
        ['Water', 'Wood', 'Winter.'],
        ['Aether', 'Any (expanded element)', 'Aetheric boost: +1 damage per die on a simple blast.'],
        ['Void', 'Any physical / energy blast', 'Gravitic boost (gravity plus another physical blast), negative admixture (negative plus another energy blast).'],
        ['Wood', 'Any energy blast', 'Positive admixture (positive plus another energy blast).'],
    ], [0.13, 0.25, 0.62], title='Composite blasts (prerequisites from the reference files)')
    c.p('You also gain the expanded element\'s basic talent and a simple blast, but not its defense: take Expanded Defense (4th-level universal '
        'talent) for that. Many composites need two specific simple blasts (magma needs earth blast and fire blast), so choose air, water, wood '
        'or void\'s simple blast with the composite you want in mind.', 'small')
    c.h('Simple blasts')
    c.rated('talent', _rows([n for n in TALENTS if TALENTS[n][1].startswith('simple')], True), extra='info', sort=True)
    c.h('Composite blasts')
    c.p('Composite blasts cost 2 burn (1 from 16th with composite specialization), so gather power as a move action or accept the burn. Lvl 7 is '
        'the earliest: you need expanded element.', 'small')
    c.rated('talent', _rows([n for n in TALENTS if TALENTS[n][1].startswith('composite')], True), extra='info', sort=True)
    c.h('Elemental defenses')
    c.p('You get your primary element\'s defense at 2nd; Expanded Defense adds an expanded element\'s. Each defense grows with burn you accept '
        'into it, and that burn stays until you rest, so it raises your elemental overflow bonus all day.', 'small')
    c.rated('talent', _rows([n for n in TALENTS if TALENTS[n][1] == 'defense'], True), extra='info', sort=True)


def infusions(g, ask):
    n = count('infusion')
    c = g.chapter('Infusions', f'All {n} form and substance infusions, by element', key='infusions')
    c.bottom('Your first picks: [[Extended Range]] (1st, opens most area infusions), one area form ([[Fan of Flames]], [[Torrent]], [[Impale]] or '
             '[[Cyclone]]), and one control substance ([[Entangling Infusion]], [[Pushing Infusion]], [[Bowling Infusion]] or [[Chilling Infusion]]). '
             'From 10th, [[Wall]] and [[Explosion]] or [[Deadly Earth]] carry big fights. Blade builds take [[Kinetic Blade]], [[Kinetic Whip]], '
             '[[Blade Whirlwind]] and [[Whip Hurricane]].')
    c.p('A blast takes at most one form and one substance infusion. Form infusion DCs use Dexterity; substance infusion DCs use Constitution; both '
        'use the blast\'s effective spell level (half your kineticist level). Infusion specialization cuts infusion burn by 1 at 5th and again every '
        '3 levels, and gather power cuts the whole blast\'s burn, so a 2-burn infusion is free for a mid-level kineticist who gathers as a move '
        'action. Infusions marked "needs membership" or tied to a race are Ask Your GM #' + str(ask['regional']) + '.', 'small')
    c.h('Universal infusions')
    c.rated('talent', _rows(_pick('infusion', 'universal')), extra='info', sort=True)
    c.h('Infusions shared by several elements')
    c.rated('talent', _rows(_pick('infusion', shared=True), True), extra='info', sort=True)
    for el in ELEMENTS:
        names = _pick('infusion', el)
        if names:
            c.h(f'{el.capitalize()} infusions')
            c.rated('talent', _rows(names), extra='info', sort=True)


def utility(g, ask):
    n = count('utility')
    c = g.chapter('Utility Wild Talents', f'All {n} utility wild talents, by element', key='utility')
    c.bottom('Every kineticist wants mobility (flight at 6th from [[Wings of Air]], or at 10th from [[Flame Jet, Greater|greater flame jet]], '
             '[[Self Telekinesis, Greater|greater self telekinesis]] or [[Gravity Control, Greater|greater gravity control]]), [[Kinetic Healer]] '
             'if aether or water is one of your elements, and [[Expanded Defense]] once you expand. Then pick for your party: [[Celerity]], '
             '[[Slick]], [[Telekinetic Invisibility]], [[Suffocate]].')
    c.p('You gain a utility talent at every even level, and swap one at 6th, 10th and 16th. Talents with no burn cost can be used at will; '
        'talents marked burn 1 take burn each use (or until your burn is removed, as the text says). Race-locked talents (aasimar, tiefling, '
        'kitsune, nagaji, samsaran, tengu, wayang) are rated for characters of that race.', 'small')
    c.h('Universal talents')
    c.rated('talent', _rows(_pick('utility', 'universal')), extra='info', sort=True)
    c.h('Talents shared by several elements')
    c.rated('talent', _rows(_pick('utility', shared=True), True), extra='info', sort=True)
    for el in ELEMENTS:
        c.h(f'{el.capitalize()} talents')
        c.rated('talent', _rows(_pick('utility', el)), extra='info', sort=True)
