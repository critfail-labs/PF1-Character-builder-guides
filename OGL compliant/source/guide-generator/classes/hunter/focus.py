"""Hunter tome: animal focus and animal companions.

Focus rows were checked against the hunter-animal-focus entries in builder-ref (dump in /tmp/hun/hunter-animal-focus.txt); each aspect's
bonus grows at 8th and 15th. A hunter's effective druid level is their hunter level, so the companion ratings are the druid's, shared through
classes/common/companion_rows.py.
"""
from classes.common.companion_rows import COMPANION_ARCHETYPES, COMPANIONS_FULL, OTHER_COMPANIONS


def animal_focus(g, ask):
    c = g.chapter('Animal Focus', 'All 12 aspects, for you and for your companion', key='animal-focus')
    c.bottom('Give the companion bull (or tiger for a Dexterity companion) and leave it there: it never runs out. Take the same on yourself '
             'when a fight starts, or bear for hit points. At 8th you hold two aspects each: bull and tiger, or bull and bear, for fights; '
             'mouse when area spells come; falcon or owl for scouting. Bat\'s darkvision fixes a race without it.')
    c.p('A swift action sets your aspect and the companion\'s together. Your own aspect lasts minutes a day equal to your hunter level, in '
        '1-minute blocks; the companion\'s lasts until you change it. If the companion is dead, you take its aspect on yourself, also without '
        'a time limit. The numbers below are at 1st / 8th / 15th level. Archetype-only aspects are described with their archetype in '
        '[[ch:archetypes]].', 'small')
    c.rated('focus', '''
5 | Bull | +2 / +4 / +6 enhancement to Strength: attack and damage for a melee hunter or companion. Doesn\'t stack with a belt of giant strength. | lvl=1
5 | Tiger | +2 / +4 / +6 enhancement to Dexterity: attack for an archer, AC and Reflex for anyone. Doesn\'t stack with a belt of incredible dexterity. | lvl=1
4 | Bear | +2 / +4 / +6 enhancement to Constitution: hit points and Fortitude. A good second aspect from 8th. | lvl=1
4 | Mouse | Evasion; improved evasion at 12th. A companion has evasion already; for you against fireballs and breath. | lvl=1
3 | Snake | +2 / +4 / +6 on attacks of opportunity, and dodge AC against them. With Paired Opportunists and a reach weapon. | lvl=1
3 | Falcon | +4 / +6 / +8 on Perception. The scout\'s pick, for you or a companion on watch. | lvl=1
3 | Owl | +4 / +6 / +8 on Stealth. | lvl=1
3 | Bat | Darkvision 60 ft. (90 ft. at 8th), blindsense 10 ft. at 15th. | lvl=1
3 | Stag | +5 / +10 / +20 ft. land speed. Helps a companion that charges or a Small rider\'s mount. | lvl=1
2 | Wolf | Scent 10 / 20 / 30 ft. Your companion likely has scent already. | lvl=1
2 | Frog | +4 / +6 / +8 on Swim and on Acrobatics to jump. | lvl=1
2 | Monkey | +4 / +6 / +8 on Climb. | lvl=1
''')
    c.callout('tip', 'Belts and foci',
              'Animal focus gives an enhancement bonus, the same type as a belt or headband. On yourself, bull or tiger replaces the belt early and '
              'stops mattering once the belt matches it (+4 at 8th, +6 at 15th): from then on use bear, mouse or the skill aspects. On the '
              'companion it stays good for longer, because few companions wear a belt.')


def companions(g, ask):
    c = g.chapter('Animal Companions', 'What every companion gets, the best ones by role, and companion archetypes', key='companions')
    c.bottom('A pouncing cat or dinosaur is the benchmark: [[Cat, Big (Lion, Tiger)]] or [[Dinosaur (Deinonychus)]] get a full attack on every '
             'charge from 7th, and with Outflank and Pack Flanking they flank beside you all fight. For a mount take a [[Wolf]] (Small hunter) '
             'or a horse; for a flying mount a [[Roc]]; for a grappler a [[Crocodile (Alligator)]].')
    c.p(f'Your effective druid level is your hunter level, so the druid\'s list and progression apply exactly. Statistics are from the companion '
        f'entries in the reference files: "at 7th" means the 7th-level advancement. Companions from Adventure Paths and regional books are Ask '
        f'Your GM #{ask["ap"]}; item slots for odd body shapes are Ask Your GM #{ask["slots"]}.', 'small')
    c.h('What every companion gets')
    c.table(['Hunter level', 'What changes'], [
        ['1st', 'Link and share spells (cast a "you" spell on it instead). Two bonus tricks; teach more with Handle Animal. Its animal focus.'],
        ['2nd and up', 'Evasion at 2nd; more Hit Dice, BAB, saves, skill ranks and feats as you level (the companion table in the reference files). '
                       'Outflank at 2nd if you take it with precise companion.'],
        ['3rd', 'Every teamwork feat you have, without their prerequisites (hunter tactics), from now on.'],
        ['4th or 7th', 'Size and ability advancement for most companions (the companion\'s own entry gives the level and the new statistics).'],
        ['6th', 'Devotion: +4 morale on Will saves against enchantments.'],
        ['7th, 13th, 19th', 'A bonus trick from the hunter class, beside the companion table\'s own.'],
        ['8th', 'A second animal focus.'],
        ['9th', 'Multiattack as a bonus feat if it has three or more natural attacks (otherwise a second attack at –5).'],
        ['15th', 'Improved evasion.'],
    ], [0.16, 0.84], small=False)
    c.p('If the companion dies or you release it, a 24-hour ceremony gets a new one; from 10th you can raise it with raise animal companion '
        'instead.', 'small')
    c.h('The best companions')
    c.rated('companion', COMPANIONS_FULL)
    c.h('Every other companion')
    c.p('These are on the druid companion list in the reference files and are rated 2 or lower here: fine for a theme or a campaign (a horse or '
        'pony for a mount, a dog in town, a shark at sea), weaker in a fight than the ones above. ' + OTHER_COMPANIONS, 'small')
    c.h('Companion feats')
    c.table(['Feat', 'Why'], [
        ['[[Power Attack]]', 'For any companion with Str 13: its natural attacks are primary, so it gets the full damage. Removed under EitR.'],
        ['[[Improved Natural Attack]]', 'One natural attack deals more damage. A big cat\'s or deinonychus\'s bite.'],
        ['[[Weapon Focus]]', '+1 to hit with its best attack.'],
        ['[[Toughness]]', 'Hit points for a companion that takes the hits.'],
        ['[[Combat Reflexes]]', 'More attacks of opportunity: with Paired Opportunists, foes that provoke from you provoke from it too.'],
        ['[[Armor Proficiency, Light]]', 'Lets it wear barding without penalties; Medium follows.'],
    ], [0.3, 0.7], small=False)
    c.p('A companion gains feats as the companion table says and can take only feats it qualifies for; teamwork feats come free through hunter '
        'tactics, so don\'t spend its own feats on them.', 'small')
    c.h('Companion archetypes')
    c.p('A companion archetype replaces some of the companion\'s own features. It is chosen when the companion is gained.', 'small')
    c.rated('companion-archetype', COMPANION_ARCHETYPES)
