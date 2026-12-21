"""Psychic tome: every psychic archetype, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json). Replaces= is written by hand from the text, since the stored lists mix "replaces" and "alters"."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('psychic'))
    c = g.chapter('Archetypes', f'All {n} psychic archetypes, rated, with what each one gives up', key='archetypes')
    c.bottom('Most psychics should take no archetype: the discipline and amplifications are the class. The exceptions are the [[Esoteric '
             'Starseeker]] (an extra spell slot of every level each day from a chosen constellation, for two amplifications and the discipline '
             'spells), the [[Psychic Marauder]] (a confusion aura and Cha on Will saves) and the [[Terror Weaver]] (an all-day fear aura that '
             'makes foes flee from 11th). The [[Mutation Mind]] is the melee psychic.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Region- and race-tied archetypes are Ask Your GM '
        f'#{ask["regional"]}.', 'small')
    c.rated('archetype', f'''
4 | Esoteric Starseeker | Each night, attune to one constellation of the Cosmic Caravan (two from 11th): one bonus spell slot of every level you can cast, filled with that constellation's spell of that level (the Thrush ends in wish, the Wagon in time stop, the Daughter in freedom of movement and hypnotic pattern). One school of your choice casts as a full-round action that day. Major amplifications only from 15th. Keeps the discipline's powers. | replaces=discipline bonus spells, phrenic amplifications at 1st and 11th (changes major amplifications)
4 | Psychic Marauder | Cha instead of Wis on Will saves from 2nd. Aura of insanity from 3rd: 1 point and a standard action, a 10-ft. aura (+5 ft. per 3 levels) that confuses every non-excluded creature starting its turn there (Will negates, DC uses Cha) for Cha-modifier rounds; you roll their confusion twice at 11th and pick it at 19th. Immune to confusion and insanity at 9th, to all mind-affecting effects at 20th. Must be nonlawful. | replaces=detect thoughts, phrenic amplifications at 3rd, 11th and 19th, telepathic bond, remade self
4 | Terror Weaver | Charm person once a day and from any slot from 2nd. Aura of doom once a day and from any 4th-level or higher slot from 9th: a 20-ft. aura that shakes foes for 10 minutes a level, frightens them from 11th and panics them from 19th. Persistent nightmare at 15th (2 points after a mind-affecting spell lands: nightmare, then –2 Will against you). A Hidden Underworld half-orc archetype. | replaces=detect thoughts, telepathic bond, phrenic amplifications at 11th, 15th and 19th; ask={ask["regional"]}
3 | Mutation Mind | Physical mutation from 1st: swift action, +4 Str (+6 at 12th) and –2 Int for level minutes a day, fatigued after. From 3rd any amplification pick can be a bodily mutation (claws, bite, natural armor, DR 2/–, reach for touch spells, +10 ft. speed); improved mutations from 11th (enlarge two sizes, fast healing 5, wings). Phrenic empowerment adds Str when you amplify, at a risk to Int. The melee psychic. | replaces=1st-level phrenic amplification (changes phrenic amplifications, major amplifications)
3 | Formless Adept | No discipline: Cha sets the pool. Blurred body from 1st, gaseous body from 5th and incorporeal body from 13th, for 3 + Cha rounds a day each (minutes later). Bonus spells (two a step, from chill touch and expeditious retreat to dominate monster and telekinetic storm) count only while formless. Formless spell casts a spell as you change form. Psychic possession at 15th, formless master at 20th. Incorporeal at 13th is very strong. | replaces=psychic discipline, discipline powers, discipline spells, 1st- and 15th-level phrenic amplifications, remade self (changes phrenic pool)
3 | Hidden Jungle Academy Telepath | One druid spell of each level joins your list and spells known (in place of discipline spells). Nature's command: 2 points to affect plant creatures with mind-affecting spells, and at 11th plants and animals as if humanoid. Commune with nature at 9th. Wild mind at 17th. A Hidden Jungle archetype that trades two amplifications for druid spells. | replaces=discipline spells, phrenic amplifications at 1st and 11th, telepathic bond (changes telepathy); ask={ask["regional"]}
2 | Psychic Duelist | Instigate psychic duel known at 4th (+1 DC, from 3rd-level slots at 6th), d8 offensive manifestations, manifestation amplifications from 7th, offensive manifestations without a duel (thought made real) at 9th, +1 manifestation point at 17th. Depends on the psychic duel rules, which aren't in the reference files. | replaces=4th-level discipline spell, 7th-level phrenic amplification, telepathic bond, telepathy (changes phrenic amplifications); ask={ask["duel"]}
2 | Amnesiac | Half your spells known (rounded up) are yesterday's spells each day; the rest are amnesia slots you fill by rolling spell recollection (a swift action, once an hour, 1d10 more in combat) for any psychic spell of your two highest levels. Full recall of a spell level when you reach two levels above it. Knacks and discipline spells are normal. Flexible but random. | replaces=nothing (changes spellcasting); ask={ask["amnesiac"]}
''', extra='replaces', sort=True)
    c.h('Archetypes that combine')
    c.p('Read from the Replaces column. Nearly every psychic archetype trades away amplifications, telepathic bond or remade self, so most pairs '
        'clash. The Amnesiac changes only spellcasting and pairs with any one other archetype.', 'small')
    c.table(['Combination', 'Why it works', 'Check'], [
        ['Amnesiac + Psychic Marauder', 'A random but flexible caster with a confusion aura.', 'No shared feature.'],
        ['Amnesiac + Esoteric Starseeker', 'Constellation slots on top of recollected spells: a lot of flexibility.', 'No shared feature.'],
        ['Mutation Mind + Psychic Marauder', 'A brute in a confusion aura.', 'Clashes: both change phrenic amplifications.'],
        ['Esoteric Starseeker + Terror Weaver', 'Constellation slots and an aura of doom.', 'Clashes: both replace the 11th-level amplification.'],
    ], [0.32, 0.4, 0.28], small=False)
    c.callout('tip', 'Esoteric Starseeker constellations worth knowing',
              'The Wagon (expeditious retreat, twisted space, haste, mirror transport, teleport, fluid form, walk through space, etherealness, '
              'time stop) is a mobility day. The Mother (identify, aid, invisibility purge, stoneskin, spell resistance, contingency, mind '
              'blank, refuge, wall of suppression) a defence day. The Thrush ends in wish and the Hidden Lantern Bearer in meteor swarm, '
              'spells no other psychic gets. Each night you also pick one school that casts slowly that day: name one you won\'t use.')
