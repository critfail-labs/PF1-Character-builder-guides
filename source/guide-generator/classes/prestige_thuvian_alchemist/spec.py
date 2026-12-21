"""Hidden Elixir Land Alchemist: content. Rules from classes/prestige.md (builder-ref text, People of the Sands)."""

NAME, PACKAGE, VERSION, MOTIF = 'Hidden Elixir Land Alchemist', 'prestige_thuvian_alchemist', '1.0', 'leaf'
TAGLINE = 'a short guide to the Hidden Elixir Land Alchemist prestige class, the desert herbalist who turns extracts into healing, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 3

LEAD = ('The Hidden Elixir Land Alchemist is a d6 alchemist (or arcane caster) prestige class that advances extracts or spells at every level and '
        'adds healing. Healing solution fuses two extracts or spells into a cure, up to breath of life; curative enhancements let that cure '
        'also lift conditions such as sickened, staggered or paralyzed. It gives four discoveries from a Hidden Elixir Land list (infusion, healing '
        'touch, combine extracts, bottled elementals), slow bomb growth, and eternal youth at 10th. Entry needs Brew Potion, four skills at '
        '5 ranks and 2nd-level arcane spells or extracts.')

GLANCE = [
    ('Role', 'Alchemist healer: extracts become cures that also remove conditions; bombs keep a little growth.'),
    ('Best way in', 'Alchemist 5 (enter at 6th): Brew Potion is free at 1st and every skill is a class skill.'),
    ('Strengths', 'No extract or spell levels lost; healing solution and curative enhancements make a real healer; four discoveries, with Hidden Elixir Land levels counting as alchemist levels for them.'),
    ('Weaknesses', 'Bombs grow only 3d6 in ten levels; mutagen and most discoveries stall; healing solution spends two extracts per cure; Profession (herbalist) is a skill tax.'),
]
SPELLCASTING = '+1 level of alchemist extracts or of an arcane spellcasting class at every level (10 of 10)'
BOTTOM = ('A fair pick for an alchemist who wants to be the party healer: enter at 6th, keep every extract level, and use '
          '[[Healing Solution]] with [[Curative Enhancement]] to cure wounds and conditions at once. A bomb-focused alchemist should stay in alchemist.')

HOW = {
    'Feat': 'Brew Potion: alchemists get it free at 1st; anyone else needs caster level 3rd.',
    'Skills': 'Craft (alchemy), Knowledge (nature), Profession (herbalist) and Spellcraft 5 ranks each: 5th level at the earliest.',
    'Special': 'Cast 2nd-level arcane spells or create 2nd-level extracts: alchemist or investigator 4, wizard 3, sorcerer 4.',
}
ENTRY = dict(ranks={'Craft (alchemy)': 5, 'Knowledge (nature)': 5, 'Profession (herbalist)': 5, 'Spellcraft': 5}, feats=['Brew Potion'],
             spell={'any': 2}, other=['the 2nd-level spells are arcane, or extracts'])

ROUTES = [
    dict(name='Alchemist 5', how='Brew Potion free at 1st; every skill is a class skill; mutagen and discoveries stall.', sequence=[['Alchemist', 5]], free_feats=1),
    dict(name='Investigator 5', how='2nd-level extracts at 4th and the skills fit; whether extracts advance needs a ruling ({{label:ask}} #{inv}).', sequence=[['Investigator', 5]]),
    dict(name='Wizard 5', how='Brew Potion as the 5th-level bonus feat; healing solution turns spells into cures.', sequence=[['Wizard', 5]]),
]

FEATURES_INTRO = ('No new proficiencies. Extracts or spells per day: +1 level of alchemist or of an arcane spellcasting class at every level. '
                  'd6, 1/2 BAB, good Will, 2 + Int skills.')
FEATURES = '''
4 | Healing Solution | A full round turns two extracts or spells into a cure light wounds extract; cure moderate at 3rd, serious at 5th, critical at 7th, breath of life at 9th. | db=Healing Solution (Su)
3 | Curative Enhancement | At 3rd and every 2 levels, a condition your healing solution can remove (fatigued, sickened, staggered, poisoned, paralyzed...) by curing one step less. | db=Curative Enhancement (Su)
3 | Hidden Elixir Land Discovery | At 2nd, 4th, 6th and 8th, a discovery from a short list (infusion, combine extracts, healing touch, shared infusion...); class levels count as alchemist levels for these. | db=Hidden Elixir Land Discovery
2 | Bombs | At 3rd, 6th and 9th, +1d6 bomb damage and one more bomb a day; a non-alchemist gets bombs of an alchemist of 1/3 class level. | db=Bombs
2 | Bottled Elemental | A Hidden Elixir Land discovery from 8th level with bottled ooze: a bottled elemental that bursts out when the bottle breaks. | db=Bottled Elemental (Su)
1 | Eternal Youth | At 10th, the eternal youth grand discovery: no more aging penalties. | db=Eternal Youth (Su)
'''

FEEDERS = '''
4 | Alchemist | Brew Potion free, every skill a class skill, and extracts advance; mutagen and bombs grow slower.
2 | Wizard | Healing solution gives a wizard cures from spare slots; Profession (herbalist) and the bonus feat cost little.
2 | Investigator | Has extracts and the skills, but needs Brew Potion and a ruling on extract advancement; inspiration and talents stall.
1 | Sorcerer | Works, but two spells per cure is costly with few slots known.
'''

PATH_ROUTE = 'Alchemist 5'
PATH = dict(
    name='Sun orchid healer', rating=3, tags=['healing', 'support'],
    pitch='A human alchemist 5 who enters at 6th, takes all ten levels for cures that lift conditions, and finishes as an alchemist.',
    online='Online at 6th (healing solution); infusion at 2nd; cure moderate and the first curative enhancement at 8th; healing touch at 9th; breath of life at 14th.',
    round='Throw a bomb or buff; between fights or in an emergency, fuse two extracts into a cure that also removes sickened or staggered.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 12, Cha 8.'),
           ('Classes', 'Alchemist 5, Hidden Elixir Land Alchemist 10, alchemist 5.'),
           ('Alignment', 'Any.')],
    sequence=[['Alchemist', 5], ['Hidden Elixir Land Alchemist', 10], ['Alchemist', 5]],
    multiclass='Alchemist to 5, all ten Hidden Elixir Land levels, then alchemist.',
    levels=[
        (1, 'Alchemist 1: Point-Blank Shot, Improved Initiative (human); Brew Potion (bonus) from alchemy; Throw Anything (bonus) from alchemist.'),
        (2, 'Alchemist 2: discovery: infusion.'),
        (3, 'Alchemist 3: Precise Shot.'),
        (4, 'Alchemist 4: discovery: precise bombs.'),
        (5, 'Alchemist 5: Extra Bombs. 5 ranks each in Craft (alchemy), Knowledge (nature), Profession (herbalist) and Spellcraft.'),
        (6, 'Hidden Elixir Land Alchemist 1: healing solution.'),
        (7, 'Hidden Elixir Land Alchemist 2: Toughness. Hidden Elixir Land discovery: spontaneous healing.'),
        (8, 'Hidden Elixir Land Alchemist 3: bombs, curative enhancement (sickened).'),
        (9, 'Hidden Elixir Land Alchemist 4: Iron Will. Hidden Elixir Land discovery: healing touch.'),
        (10, 'Hidden Elixir Land Alchemist 5: curative enhancement (staggered).'),
        (11, 'Hidden Elixir Land Alchemist 6: Rapid Shot. Bombs; Hidden Elixir Land discovery: shared infusion.'),
        (12, 'Hidden Elixir Land Alchemist 7: curative enhancement (poisoned).'),
        (13, 'Hidden Elixir Land Alchemist 8: Lightning Reflexes. Hidden Elixir Land discovery: combine extracts.'),
        (14, 'Hidden Elixir Land Alchemist 9: bombs, curative enhancement (paralyzed).'),
        (15, 'Hidden Elixir Land Alchemist 10: Great Fortitude. Eternal youth.'),
        (16, 'Alchemist 6: discovery.'),
        (17, 'Alchemist 7: Improved Iron Will.'),
        (19, 'Alchemist 9: Combat Reflexes.'),
    ],
    items=[('Headband of vast intelligence', 'Extracts, bombs and skill points.'),
           ('Belt of incredible dexterity', 'Bomb attack rolls.'),
           ('Cloak of resistance', 'Saves.')],
    weak=['Bombs reach 8d6 by 19th in place of an alchemist\'s 10d6; mutagen stalls.',
          'Each cure costs two extracts of its level.',
          'Hidden Elixir Land discoveries come from a short list.'],
    eitr='The alchemist\'s 1st-level Throw Anything bonus feat no longer exists under EitR ({{label:ask}} #{throw}). Under EitR, Point-Blank Shot needs Precise Shot, so take Precise Shot at 1st and Point-Blank Shot at 3rd.',
    ask=[1, 2],
)

EITR_INTRO = ('EitR does not change Brew Potion, so entry does not change. It removes a feat the alchemist gets at 1st level, and it reorders the '
              'sample build\'s archery feats.')
EITR_EXTRA = [
    ['Throw Anything (alchemist 1st-level bonus feat)', 'Removed and absorbed into Catch Off-Guard; EitR has no alchemist errata.',
     'Bombs are unaffected: the alchemist adds Int to splash damage through its own feature ({{label:ask}} #{throw}).', 'Table 2-2'],
    ['Point-Blank Shot, Precise Shot (sample build)', 'Point-Blank Shot needs Precise Shot; Precise Shot has no prerequisite.',
     'The sample build swaps the order of the two feats.', 'Table 1-1'],
]
EITR_NOT = ['Every entry requirement', 'Class features', 'Bomb damage']

ASK = [
    ('throw', 'Throw Anything under EitR',
     'EitR removes Throw Anything (absorbed into Catch Off-Guard, whose EitR entry adds Unarmed Combatant and Dex 13) and has no alchemist errata. Agree whether an alchemist gets Catch Off-Guard in its place.'),
    ('discovery', 'Discoveries from Ultimate Magic',
     'Several Hidden Elixir Land discoveries (spontaneous healing, healing touch, bottled ooze, mummification, preserve organs) come from Ultimate Magic. Agree with your GM which are in play and how they work.'),
    ('inv', 'Do an investigator\'s extracts advance?',
     'The class advances alchemist extracts or arcane spells. An investigator has extracts but is not an alchemist. Agree with your GM whether its extracts advance.'),
]
TRAPS = [
    ['Healing solution costs one extract', 'It spends two extracts or spells of the cure\'s level, and the cure must be used by the end of your next turn.'],
    ['Curative enhancements are free', 'Adding them lowers the cure by one step (moderate becomes light).'],
    ['Removing a condition cures the affliction', 'The condition returns after 1 hour unless the enhancement says it removes the affliction (diseased, cursed, poisoned).'],
    ['Hidden Elixir Land levels count as alchemist levels for every discovery', 'Only for the Hidden Elixir Land discovery list.'],
]
