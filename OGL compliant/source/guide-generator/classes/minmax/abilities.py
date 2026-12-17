"""Min-Max Tome: ability scores (shared sources, then one section per score)."""
from . import src

FEEDS = {
    'Strength': 'melee attack rolls, melee and thrown weapon damage (×1.5 two-handed, ×0.5 off-hand), CMB and CMD, Climb and Swim, carrying capacity',
    'Dexterity': 'ranged attack rolls, AC and touch AC (up to your armor\'s maximum Dex), Reflex saves, initiative, CMD, Acrobatics, Disable Device, '
                 'Escape Artist, Fly, Ride, Sleight of Hand and Stealth',
    'Constitution': 'hit points (1 per Hit Die per +1 modifier), Fortitude saves, and rounds of rage and bloodrage (permanent increases only)',
    'Intelligence': 'skill ranks per level (permanent bonuses only), Knowledge, Appraise, Craft, Linguistics and Spellcraft; spell DCs, bonus spells '
                    'and spells per day for wizards, magi, witches, alchemists, investigators and arcanists',
    'Wisdom': 'Will saves, Heal, Perception, Profession, Sense Motive and Survival; spell DCs and bonus spells for clerics, druids, inquisitors, rangers, '
              'hunters, shamans and warpriests; a monk\'s AC and CMD',
    'Charisma': 'Bluff, Diplomacy, Disguise, Handle Animal, Intimidate, Perform and Use Magic Device; spell DCs and bonus spells for sorcerers, '
                'bards, oracles, paladins, summoners, skalds and bloodragers; channel energy DCs, a paladin\'s saves (divine grace), lay on hands',
}

SHARED = '''
base | Point buy and race | +2 race | 25-point buy (the project standard); most races give +2 to one or two scores | get=character creation; lasts=permanent
- | Level increases | +1 each | +1 to any score at 4th, 8th, 12th, 16th and 20th. Put them where the modifier ticks over | get=4th, 8th, 12th, 16th, 20th; lasts=permanent
- | Mythic tiers | +2 each | +2 to any score at tiers 2, 4, 6, 8 and 10 (Mythic Adventures) | get=mythic tiers; lasts=permanent
enhancement | Belt (Str, Dex, Con) or headband (Int, Wis, Cha) | +2, +4, +6 | One score: 4,000 / 16,000 / 36,000 gp. Two scores: 10,000 / 40,000 / 90,000. All three: 16,000 / 64,000 / 144,000 | get=belt or headband slot; lasts=worn (permanent after 24 hours)
- | Ability ioun stones (normal) | +2 | 8,000 gp each, slotless, one per score. An enhancement bonus, so only for a score your belt or headband doesn't cover | get=8k · slotless; lasts=orbits your head
- | The ability buff spells | +4 | [[Bull's Strength]], [[Cat's Grace]], [[Bear's Endurance]], [[Fox's Cunning]], [[Owl's Wisdom]], [[Eagle's Splendor]]: 2nd level, 1 min/lvl, touch. Useless once you own the +4 item | get=2nd level (most lists); lasts=1 min/lvl · std · touch
- | The mass ability buffs | +4 | Six-level versions (bull's strength, mass and so on): one creature per level | get=6th level; lasts=1 min/lvl · std · range
inherent | [[Wish]] | +1 to +5 | One wish (25,000 gp diamond each) per +1, cast in immediate succession for +2 to +5. +5 is the cap per score. Cheaper than a manual | lasts=permanent (instant)
- | Manuals and tomes | +1 to +5 | 27,500 gp per +1 (137,500 for +5). Read over 6 days. One item per score: see each score below | get=27.5k per +1 · slotless; lasts=permanent
alchemical | Mutagen or cognatogen (alchemist) | +4 to +8 | Alchemist only: mutagen +4 to one physical score (greater: +6/+4, grand: +8/+6/+4), cognatogen to a mental score. –2 to the paired score | get=alchemist 1st; lasts=10 min/lvl · std
'''

SCORES = {
    'Strength': '''
enhancement | [[Belt of Giant Strength]] | +2, +4, +6 | The core item. A [[Belt of Physical Might]] covers Str and Dex or Con in one slot
- | [[Mighty Strength]] | +8 | The biggest Str enhancement spell, but personal only |
- | [[Heart of the Mammoth]] | +8 | Str and Con, plus immunity to fear and +4 morale to Will
- | [[Transformation]] | +4 | Also Dex and Con +4, +4 natural armor, BAB = level; but you can\'t cast spells
- | [[Aspect of the Wolf]] | +4 | Also Dex +4, scent and swift-action trips
inherent | [[Manual of Gainful Exercise]] | +1 to +5 | 27,500 gp per +1
size | [[Enlarge Person]] | +2 | Humanoids only. Large: reach, –1 attack and AC, bigger weapon dice. The classic 1st-level buff
- | [[Righteous Might]] | +4 | Also +4 size Con and +2 enhancement natural armor; –2 Dex. Grows you one size
- | [[Beast Shape II]] | +4 | Large animal form: also +4 natural armor
- | [[Form of the Dragon I]] | +4 | Also +2 size Con, +4 natural armor, flight and a breath weapon
- | [[Giant Form I]] | +6 | Also +4 Con, +4 natural armor; [[Giant Form II]] is +8 / +6
morale | Rage (barbarian, bloodrager) | +4 | +6 at 11th (greater rage), +8 at 20th (mighty rage). Also Con and Will. Free action, rounds per day | get=barbarian 1st; lasts=rounds/day · free
- | [[Rage]] | +2 | The spell: Str and Con +2, +1 Will. Stacks with nothing else morale
profane | [[Unliving Rage]] | +2 | Also +2 profane Cha and +1 profane Will; –2 AC
alchemical | Mutagen (Str) | +4 | –2 Int while it lasts | get=alchemist 1st; lasts=10 min/lvl · std
''',
    'Dexterity': '''
enhancement | [[Belt of Incredible Dexterity]] | +2, +4, +6 | The core item for every Dex build
- | [[Cat's Grace]] | +4 | 2nd level, touch
- | [[Fiery Body]] | +6 | 9th level; also a fly speed
- | [[Paragon Surge]] | +2 | Half-elves only: also Int +2 and a temporary feat
inherent | [[Manual of Quickness of Action]] | +1 to +5 | 27,500 gp per +1
size | [[Reduce Person]] | +2 | Humanoids only. Small: +1 attack and AC, –2 Str, smaller weapon dice
- | [[Alter Self]] | +2 | Small humanoid form
- | [[Beast Shape II]] | +4 | Tiny animal form: –2 Str; [[Beast Shape III]] diminutive: +6 Dex
- | [[Elemental Body II]] | +4 | Air or fire elemental form; also +3 natural armor
alchemical | Mutagen (Dex) | +4 | –2 Wis while it lasts | get=alchemist 1st; lasts=10 min/lvl · std
''',
    'Constitution': '''
enhancement | [[Belt of Mighty Constitution]] | +2, +4, +6 | Hit points and Fortitude; usually the second score on a two-score belt
- | [[Bear's Endurance]] | +4 | 2nd level, touch. Bonus hit points (not temporary hit points), added and removed with it
inherent | [[Manual of Bodily Health]] | +1 to +5 | 27,500 gp per +1
size | [[Righteous Might]] | +4 | See Strength
- | [[Giant Form I]] | +4 | See Strength
morale | Rage (barbarian, bloodrager) | +4 | +6 / +8 at 11th / 20th. Doesn\'t add rounds of rage | get=barbarian 1st; lasts=rounds/day · free
alchemical | Mutagen (Con) | +4 | –2 Cha while it lasts | get=alchemist 1st; lasts=10 min/lvl · std
''',
    'Intelligence': '''
enhancement | [[Headband of Vast Intelligence]] | +2, +4, +6 | Each +2 also gives ranks in one chosen skill once it is permanent
- | [[Fox's Cunning]] | +4 | Raises DCs; it gives no new slots once you have prepared
- | [[Paragon Surge]] | +2 | Half-elves only
inherent | [[Tome of Clear Thought]] | +1 to +5 | Permanent: skill ranks and bonus spells
alchemical | Cognatogen (Int) | +4 | Alchemist discovery; –2 Str, then 2 Str damage when it ends | get=alchemist 2nd; lasts=10 min/lvl · std
''',
    'Wisdom': '''
enhancement | [[Headband of Inspired Wisdom]] | +2, +4, +6 | The core item for every divine caster and monk
- | [[Owl's Wisdom]] | +4 | Raises DCs; it gives no new slots once you have prepared
inherent | [[Tome of Understanding]] | +1 to +5 | 27,500 gp per +1
alchemical | Cognatogen (Wis) | +4 | Alchemist discovery; –2 Dex, then 2 Dex damage | get=alchemist 2nd; lasts=10 min/lvl · std
''',
    'Charisma': '''
enhancement | [[Headband of Alluring Charisma]] | +2, +4, +6 | The core item for every Cha caster, paladin and face
- | [[Eagle's Splendor]] | +4 | Raises DCs; it gives no new slots once you have prepared
inherent | [[Tome of Leadership and Influence]] | +1 to +5 | 27,500 gp per +1
profane | [[Unliving Rage]] | +2 | Also Str; –2 AC
alchemical | Cognatogen (Cha) | +4 | Alchemist discovery; –2 Con, then 2 Con damage | get=alchemist 2nd; lasts=10 min/lvl · std
''',
}


def abilities(g, ask):
    c = g.chapter('Ability Scores', 'Every way to raise each score, and what each score feeds', key='abilities')
    c.p('An ability score feeds every roll that uses its modifier, so it is the most efficient number to raise: +2 Strength is +1 to hit, '
        '+1 damage (+1.5 two-handed), +1 CMB, +1 CMD and +1 on Climb and Swim at once. Five bonus types can raise a score (enhancement, inherent, '
        'size, morale and alchemical), plus a handful of profane, sacred and racial bonuses, and they all stack with each other.', 'body')
    c.callout('note', 'How ability bonuses behave',
              '**Modifier = (score – 10) ÷ 2, rounded down.** Only even totals matter, so plan your score so that every bonus lands on an even number.',
              '**Temporary (1 day or less):** a +1 for every 2 points to the stats that use the score, spell DCs rise; '
              'Con adds bonus hit points removed with it. Slots and skill ranks are set when you prepare or level, so a short buff adds neither in practice.',
              '**Permanent (more than 1 day):** belts and headbands count as temporary for the first 24 hours you wear them, then become permanent. '
              'Inherent bonuses, level increases and mythic increases are permanent at once.')
    c.h('Sources for any score')
    src.table(c, g._ref, SHARED, 'Any ability score', g=g)
    c.callout('tip', 'The max stack for one score',
              'Level increases (+5), a +6 item, a +5 inherent bonus: a human fighter who starts with Str 18 (16 + 2) reaches **34** permanently by '
              '20th level, before mythic. In a fight, add one morale bonus (mighty rage +8), one size bonus (giant form +6) and one alchemical bonus: '
              'they are three different types, so all of them count.')
    for score, rows in SCORES.items():
        c.h(score)
        c.p(f'**Feeds:** {FEEDS[score]}.', 'small')
        src.table(c, g._ref, rows, score, g=g)
    c.h('The best ability sources, rated')
    c.rated('item', '''
5 | Belt of Physical Might | Two physical scores in one slot: the belt every martial ends up wearing. 10,000 gp (+2) and 40,000 gp (+4) |
5 | Headband of Mental Prowess | Two mental scores in one slot: casting stat plus Wis (Will) or Cha (UMD) |
4 | Belt of Physical Perfection | All three physical scores; worth it from about 12th level (64,000 gp for +4)
4 | Headband of Mental Superiority | All three mental scores; for characters who use two mental scores heavily
3 | Manual of Gainful Exercise | Permanent +1 to +5 (and its siblings for each score). Expensive: buy belt +6 first
''')
    c.rated('spell', '''
4 | Enlarge Person | +2 size Str and reach for a 1st-level slot or a 50 gp potion; size stacks with every Str item | lvl=1
4 | Bull's Strength | +4 enhancement Str until you own a +4 belt; cheap as a potion or wand charge | lvl=3
3 | Righteous Might | +4 size Str and Con, natural armor and DR: the divine self-buff | lvl=9
3 | Transformation | +4 to all physical scores and full BAB, but no spellcasting for the duration | lvl=11
''')
