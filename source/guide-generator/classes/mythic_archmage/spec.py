"""Mythic Archmage tome: content. Rules from classes/mythic-paths.md and mythic-path-abilities-archmage-guardian.md; tiers from data/mythic-tiers.json."""

PATH, PACKAGE, VERSION, MOTIF = 'Archmage', 'mythic_archmage', '1.2', 'book'
PREVIOUS = 'MathFinder 1e Mythic Archmage Guide v1.1.pdf (v1.2 writes "an archmage" for "a archmage" in headings and text, and corrects five shared mythic feat notes; v1.1 added missing base feats to Build Paths and applied the rules review fixes)'
TAGLINE = 'a tome for the archmage path, the mythic arcane caster, in MathFinder 1st Edition'
CASTER = True
N_PATHS = 7
PATHS_SUB = 'Seven mythic archmages, planned tier by tier'

LEAD = ('The archmage draws magic from the fabric of reality: a second spell every round, spells that ignore spell resistance and cripple even '
        'saves that succeed, and knowledge few mortals reach. This tome explains the mythic rules every hero uses, then rates the archmage arcana, all '
        '56 archmage path abilities, every universal ability and the mythic feats a caster wants, and plans seven Build Paths tier by tier.')

GLANCE = [
    ('Role', 'Add enormous power to your arcane spells: blast through defences and cripple foes. The path text adds that your knowledge and your '
             'skill with magic items help the whole party, and warns you gain little defence: stay out of melee.'),
    ('Classes', 'The path text names sorcerers and wizards first, then bards, summoners and witches. Arcanists, magi and psychic casters (who choose '
                'to count as arcane) use it well too.'),
    ('Path features', '+3 bonus hit points per tier (the fewest of any path); **archmage arcana** at tier 1; a path ability every tier; **true archmage** at tier 10.'),
    ('Strengths', 'A spell every swift action with Arcane Surge, metamagic for free, saves rolled twice, spell resistance ignored, and the best mythic feats '
                  'in the game for casters.'),
    ('Weaknesses', 'Fragile: few defensive abilities and the lowest bonus hit points. Mythic spells, surge and the arcana all draw on one small pool.'),
]

ROLES = '''
5 | Battlefield controller | Arcane Surge doubles your spells, Abundant Casting adds targets and non-mythic foes roll saves twice. Save-or-lose spells become reliable. | ref=no
5 | Blaster | [[Channel Power]] (+50% damage, -4 saves, no spell resistance), [[Elemental Bond]] and mythic blasting spells. The archmage hits harder than anyone. | ref=no
4 | Witch hexer | [[Mythic Hexes]] makes every hex land for a round with no save. | ref=no
4 | Utility wizard | [[Wild Arcana]] casts any spell on your list, [[Flash of Omniscience]] answers questions and [[Rapid Preparation]] fills empty slots. | ref=no
4 | Summoner | [[Speedy Summons]] makes summon monster a standard or swift action; [[mythic:Mythic Augment Summoning|Mythic Augment Summoning]] makes the summons mythic. | ref=no
3 | Spellblade | [[Mage Strike]] turns spare slots into extra attacks for a magus or gish. | ref=no
3 | Shapeshifter | [[Shapeshifting Mastery]], [[Shifting Mastery]] and [[Many Forms]] for polymorph casters. | ref=no
'''

GLANCE_BOTTOM = ('Take [[Arcane Surge]], then [[Mythic Spell Lore]] and the [[Mythic Spellcasting]] universal ability. Pick [[Arcane Metamastery]] at tier 3 and '
                 '[[Channel Power]] at tier 6. Spend the rest on more mythic power and on defences, because nothing else protects you. Agree the campaign\'s '
                 'mythic pace first (Ask Your GM #{campaign}).')

BUDGET = ('Every mythic choice competes for one daily pool, and an archmage wants to spend it everywhere: Arcane Surge (1 use for a whole extra spell), '
          'every mythic spell (1 use, 2 or more augmented, +1 each for potent or resilient), surge on saves, and many path abilities. At tier 1 you have 5 uses: '
          'five extra spells, or a couple of mythic spells and a surge. That is why [[Extra Mythic Power]] and [[Mythic Spellpower]] (free mythic spells) '
          'are archmage staples.')

BUILDING = dict(
    feats='**Plan Spell Focus, Spell Penetration, Elemental Focus or Augment Summoning: each is a mythic feat later.**',
    path_pick='**Archmage for any arcane caster.** Psychic casters can count their spells as arcane (a permanent choice; Heroes of MathFinder World pg. 28, Mythic Occult Classes). Martial characters: champion; tanks: guardian.',
    tier1='**Arcane Surge for nearly everyone; Wild Arcana for a utility caster; Mage Strike for a magus.**',
    scores='**Your casting score first** (Int or Cha): +1 to every save DC each even step.',
    budget='**Arcane Surge spends 1 use a round, and mythic spells spend more.** Take [[Extra Mythic Power]] or [[Mythic Spellpower]] early.',
    weak='**Archmages are fragile:** consider [[Mirror Dodge]], [[Enduring Armor]], [[Mythic Toughness]] and Con increases.',
)

CAPSTONE = ('Non-mythic creatures targeted by your arcane spells roll their saves twice and take the lower result. You gain spell resistance 15 + your '
            'highest arcane caster level against arcane spells, and once a round, when it stops a spell from an enemy mythic creature, you regain 1 use.')

CALL_INTRO = ('Pick one at tier 1; it can never be changed. Each costs 1 use of mythic power. An official FAQ gives Wild Arcana its present wording, '
              'which matches the hierophant\'s Inspired Spell.')
CALL = '''
5 | Arcane Surge | Swift action: cast any arcane spell you prepared today (even one already cast) or know, without a slot. Non-mythic creatures roll saves twice and take the lower; roll caster level checks against spell resistance twice (+ tier). No metamagic. A second spell every round you have power: the default. | ref=no
4 | Wild Arcana | Standard action: cast any spell on your arcane class lists of a level you can cast, casting time a standard action or less, unprepared and unknown, at +2 caster level, with metamagic you know (total level no higher than you can cast). The ultimate utility pick, but it uses your standard action. | ref=no
3 | Mage Strike | Swift action: an extra melee attack. Spend a prepared spell or slot for + double its level to hit and 2d6 energy damage per level; the weapon damage bypasses all DR. Rated for magi and gishes, who rate it 4. | ref=no
'''
CALL_BOTTOM = ('[[Arcane Surge]] for almost every archmage: it is quicken spell on anything for 1 use, and makes non-mythic foes roll saves twice. [[Wild Arcana]] '
               'if you want any spell on your list on demand. [[Mage Strike]] only for a magus or gish.')

ABIL_INTRO = ('Grouped by what they do. An ability that needs a class feature (bloodline, arcane school, hexes, a familiar) is rated for the characters who have it.')

ABILITIES = [
    ('Spell power', 'What makes the archmage the strongest caster in the game.', '''
5 | Arcane Metamastery | Swift action, 1 use: for 10 rounds apply one metamagic feat you know (up to +1 level) to every arcane spell, with no higher slot or longer casting time; scrolls, staves and wands too. Each retake raises the limit by 1, to +4. Quicken everything. | req=more than once
5 | Channel Power | 1 use when casting an arcane spell: +50% damage, double duration over 1 round, -4 on saves (-2 for mythic creatures), and the spell ignores spell resistance. |
4 | Abundant Casting | Spells with a limited number of targets get your tier more; 1 use gives a single-target spell (disintegrate, hold monster) a second target. |
4 | Eldritch Breach | Roll caster level checks twice (take the better) to dispel, beat spell resistance or affect a target. |
4 | Arcane Potency | Four bonus 1st-level slots for one arcane class; each retake for that class gives four slots of the next level. Never more spells known. | req=more than once
4 | Mythic Spellpower | Cast a mythic spell without spending mythic power twice a day; each retake adds two more (up to three times). | req=up to three times
4 | Infectious Spell | 1 use on a limited-target spell lasting over a round: each round it jumps to tier more enemies from an affected creature, at the original DC. Spell level up to double your tier. Mythic Origins. | req=Mythic Origins
3 | Elemental Bond | Choose air, earth, fire or water: + tier caster level on spells of that descriptor, and resistance 10 (20 at tier 6, 30 at 9) to its energy. |
3 | Enhance Magic Items | + half tier caster level on potions, scrolls, staves and wands, and 1 use activates a staff or wand instead of a charge. |
2 | Arcane Endurance | Caster level +4 for spell durations only. |
2 | Competent Caster | Automatically succeed at concentration checks for arcane spells below your highest level. |
2 | Component Freedom | Ignore one component (focus or material up to 100 gp per tier); retakes ignore more. | req=more than once
2 | Energy Conversion | 1 use: change an acid, cold, electricity or fire spell to another of those types. |
2 | Resilient Arcana | + tier to the DC to identify or dispel your spells. |
2 | Throw Spell | 1 use: a melee touch spell becomes a ranged touch out to 10 ft. per tier. |
2 | Flexible Counterspell | Immediate action, 1 use: counter a spell by spending any spell or slot of equal or higher level. |
2 | Spell Sieve | After you counter an arcane spell on your list, cast it as a spell-like ability next turn. |
1 | Spellbane Counterstrike | After a counter, move your speed and attack the caster if its spell would have provoked. |
2 | Necromantic Mastery | Free action, 1 use: + tier caster level (minimum 2) on a necromancy spell. Needs the Cenotaph (Mythic Realms). | req=needs the Cenotaph; ask={realms}
'''),
    ('Class features', 'For the bloodline, school, hex, familiar, occult and summoning characters.', '''
5 | Mythic Hexes | Non-mythic targets of a hex that allows a save are affected for 1 round with no save, then save normally. Take again for major hexes. Rated for witches. | req=hex class feature; can_take=twice
4 | Speedy Summons | Summon monster takes a standard action (a swift action for 1 use); a summoner can call the eidolon as a full-round action for 1 use. Rated for summoners. |
3 | Mythic Bloodline | Bloodline powers work as if 4 levels higher, and multi-use powers gain half tier uses. Rated for sorcerers. | req=bloodline
3 | Bloodline Intensity | One more bloodline feat, and each bloodline spell once a day for free. Rated for sorcerers. | req=bloodline
2 | Bloodline Immunity | Immune to harmful spells on your bloodline spell list, and 1 use turns one back as spell turning. | req=bloodline
3 | Mythic School | School powers work as if 4 levels higher, and multi-use powers gain half tier uses. Rated for wizards. | req=arcane school
3 | Flexible School | Gain a second school\'s powers at your tier as wizard level (not an opposition school). Up to three times. | req=arcane school
2 | Harmonious Mage | Two opposition schools stop being opposition schools. | req=arcane school, not universalist
3 | Coupled Arcana | When you use a school power, performance, bloodline power, hex or magus arcana, activate a mythic ability of the same or faster action as a free action. |
2 | Coupled Phenomena | As Coupled Arcana for mesmerist tricks, discipline, focus and spirit powers, touch treatments and utility wild talents. | req=Heroes of MathFinder World
3 | Rapid Preparation | Prepare a spell in an open slot in 1 minute (all slots in 15), or as a swift action for 1 use. |
1 | Perfect Preparation | Prepare spells without your spellbook or familiar. |
2 | Greater Familiar Link | Split damage between you and your familiar as shield other. | req=familiar
2 | Sensory Link | See and hear through your familiar, and 1 use casts a spell from its square. | req=familiar
2 | Transformative Familiar | Your familiar becomes an intelligent masterwork item you can enchant. Mythic Origins. | req=familiar
3 | Expanded Implement Knowledge | One more spell known per spell level from one implement school, and 1 use (swift) adds 2 mental focus. Rated for occultists. | req=implements
3 | Mythic Amplification | 1 use: add a phrenic amplification to a psychic spell for free, beyond the one-per-spell limit. Rated for psychics. | req=phrenic amplifications
2 | Divine Knowledge | Three 1st-level cleric or druid spells become arcane spells on your list (up to three times, to 3rd level). | req=magus, witch or wizard
1 | Remixer | 1 use: change the spell in a potion or extract to one you have prepared of the same level. Mythic Origins. |
3 | Tangible Illusion | Full round, 1 use: an object from your illusion becomes real for 10 minutes per tier. Rated for illusionists. |
3 | Shifting Mastery | Your polymorph targets can switch forms during the spell; 1 use allows a specific individual\'s shape. |
3 | Shapeshifting Mastery | + half tier caster level on polymorph spells, and use caster level instead of BAB for natural attacks in the new form. Rated for polymorph gishes. | req=Mythic Origins
3 | Many Forms | Alter self at will; 1 use for polymorph (caster level 10 + tier) for tier minutes. |
3 | Dominion over Outsiders | + tier on Charisma checks to bargain with called outsiders; spend uses equal to half its HD to bind one for a year and a day (those uses stay spent). Rated for binders. | req=Mythic Origins
'''),
    ('Defence, knowledge and travel', '', '''
4 | Mirror Dodge | Immediate action, 1 use when hit: an illusory double takes the hit and you teleport up to 30 ft. The archmage\'s best defence. |
3 | Enduring Armor | A force armor bonus of 3 + tier, renewable as a swift action. Better than mage armor from tier 2. |
3 | Eldritch Flight | + tier on Fly; 1 use to fly for tier minutes; at tier 6, a permanent fly speed of 60 ft. |
3 | Flash of Omniscience | + tier when taking 10 on Int skills; free action, 1 use: ask one question as divination, never cryptic. |
3 | Crafting Mastery | Craft any magic item without the item creation feat; with the feat, roll twice and make double progress. |
2 | Deep Understanding | Identify arcane spells cast within 60 ft. and a magic item\'s properties with detect magic in one round. |
2 | Reverse Scrying | 1 use: spy back through a scrying sensor; 1 more feeds the scryer false vision. |
2 | Sanctum | A permanent extradimensional mansion that stores your things, with unseen servants. |
2 | Telekinetic Master | Mage hand and open/close at will, and +2 caster level on levitate and telekinesis. |
2 | Eldritch Reciprocation | Take maximized damage from an arcane spell to regain 1 use (at 25+ damage). |
2 | Teleportation Master | 1 use: see your teleport destination first and shift it up to 100 ft. Mythic Origins. |
1 | Star Walker | 2 uses: a flying bubble at 240 ft., able to cross space. Mythic Origins. |
3 | Reactive Ward | Immediate action, 1 use: roll Spellcraft instead of a save against a spell; success means no effect at all. Needs the Mana Well (Mythic Realms). | req=needs the Mana Well; ask={realms}
'''),
]
ABIL_BOTTOM = ('Every archmage: [[Arcane Metamastery]] at tier 3 and [[Channel Power]] at tier 6. Fill tiers 1 and 2 with [[Abundant Casting]], [[Eldritch Breach]] or '
               'your class feature ability ([[Mythic Hexes]], [[Mythic Bloodline]], [[Mythic School]]), then [[Mythic Spellpower]] and [[Mirror Dodge]].')

UNIVERSAL = {
    'Extra Mythic Power': 5, 'Extra Mythic Feat': 3, 'Legendary Item': 4, 'Mythic Spellcasting': 5, 'Enhanced Ability': 3,
    'Pure Destiny': 3, 'Unchanging': 3, 'Fearless': 3, 'Pure Body': 2, 'Pure Senses': 2, 'Sleepless': 3, 'Mythic Presence': 2,
    'Mythic Sight': 3, 'Farwalker': 2, 'Tongues': 2, 'Pierce the Darkness': 2, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 2,
    'Commune with Power': 2, 'Ultimate Versatility': 3, 'Beyond Morality': 1, 'Divine Source': 1,
    'Display of Strength': 1, 'Display of Dexterity': 1, 'Display of Constitution': 2, 'Display of Intelligence': 2, 'Display of Wisdom': 1,
    'Display of Charisma': 2, 'Interplanar Prestige': 2, 'Binding Ritual': 3, 'Returning Flasks': 1, 'Splash Back': 1, 'Mythic Burn': 1,
    'Borrow Mythic Power': 1, 'Mythic Contact': 2, 'Occult Mastery': 2, 'Phantom Possession': 1, 'Seal of the Star Tower': 2,
    'Voice of the Spire': 3, 'Spellscarred': 3, 'Defy Death': 2, 'Hidden Name 434 Physiology': 1, 'Touched by the Depths': 1, 'Dampen Magic': 2,
    'Telepathic Mindlink': 2, 'Waters of Contemplation': 1, 'Mortal Herald': 1, 'As Foretold': 3, 'Seat of Power': 1,
}
UNIVERSAL_NOTES = {
    'Extra Mythic Power': '+ Arcane Surge and mythic spells spend power every round: take it early, maybe twice.',
    'Mythic Spellcasting': '+ The core of a mythic caster; take it (or Mythic Spell Lore) at tier 1 or 2, and again for more spells.',
    'Legendary Item': '+ A staff, headband or ring with Metamagician and Powerful.',
    'Enhanced Ability': '+ Your casting score: +1 DC.',
    'Ultimate Versatility': '+ Swap a school, bloodline or patron choice for the day\'s problem (spells from the old choice are lost while it lasts).',
    'Binding Ritual': '+ For callers: the planar bindings on your list.',
}
UNIVERSAL_BOTTOM = ('[[Mythic Spellcasting]] and [[Extra Mythic Power]] first. Then [[Legendary Item]] on a staff or headband, and defences ([[Pure Destiny]], '
                    '[[Unchanging]], [[Mythic Sight]]) to cover a fragile body.')

FEATS_SUB = 'The mythic feats an arcane caster wants, by role'
FEATS = ['Mythic Spell Lore', 'Mythic Spell Focus', 'Mythic Elemental Focus', 'Mythic Spell Penetration', 'Mythic Augment Summoning',
         'Mythic Eschew Materials', 'Fabulous Figments', 'Mythic Spell Mastery', 'Mythic Spontaneous Metafocus', 'Mythic Improved Counterspell',
         'Mythic Arcane Armor Training', 'Mythic Arcane Shield', 'Mythic Eldritch Heritage', 'Mythic Improved Familiar', 'Mythic Accursed Hex',
         'Mythic Witch Knife', 'Mythic Fire Music', 'Mythic Arcane Strike', 'Ascendant Spell (Metamagic)',
         'Extra Mythic Power', 'Dual Path', 'Extra Path Ability', 'Mythic Paragon', 'Lucky Surge', 'Potent Surge',
         'Mythic Improved Initiative', 'Mythic Toughness', 'Mythic Great Fortitude', 'Mythic Lightning Reflexes', 'Mythic Iron Will',
         'Mythic Magical Aptitude', 'Mythic Dodge']
FEATS_BOTTOM = ('Slot 1: [[Mythic Spell Lore]] (or the universal ability, then [[Mythic Spell Focus]]). Then [[Mythic Spell Focus]] or [[Mythic Elemental Focus]], '
                '[[Mythic Spell Penetration]] and [[Extra Mythic Power]]. Witches add [[Mythic Accursed Hex]]; summoners [[Mythic Augment Summoning]].')

CLASSES_INTRO = ('The archmage path stacks on any class but works only with arcane spells (and psychic spells counted as arcane). It pays most on a full caster '
                 'with a class feature that has its own archmage ability.')
CLASSES = '''
5 | Wizard | The path text\'s first class. [[Mythic School]], [[Flexible School]], Arcane Surge on any prepared spell and the widest list for Wild Arcana. |
5 | Sorcerer | Named first with the wizard. [[Mythic Bloodline]], [[Bloodline Intensity]], and Arcane Surge on spells known. |
5 | Witch | Named by the path. [[Mythic Hexes]] is one of the best path abilities in the game for a hex witch. |
5 | Arcanist | Prepared and spontaneous at once: Arcane Surge from the day\'s prepared list, Wild Arcana from the whole spellbook. |
4 | Psychic | Psychic spells count as arcane (choose once). [[Mythic Amplification]] adds phrenic amplifications free. |
4 | Summoner | Named by the path. [[Speedy Summons]] makes your summons fast and calls the eidolon for 1 use. |
4 | Summoner (Unchained) | As the summoner. |
4 | Magus | [[Mage Strike]] and Arcane Surge fit spell combat; the champion path also suits a magus. |
3 | Bard | Named by the path. A 6-level caster; the marshal often suits a bard better. |
3 | Occultist | [[Expanded Implement Knowledge]]; psychic spells count as arcane. |
3 | Mesmerist | [[Coupled Phenomena]] with tricks; the trickster also suits. |
2 | Skald | A 6-level caster whose song suits the marshal more. |
2 | Bloodrager | Mage Strike works, but the champion suits a rager. |
2 | Alchemist | Extracts are not arcane spells; only [[Remixer]] and a few universal abilities help. Take trickster. |
'''

TRAPS = [
    ['Arcane Surge works with metamagic', 'No metamagic can be added to a spell cast with Arcane Surge. Use Arcane Metamastery or prepared metamagic.'],
    ['Wild Arcana can cast any spell', 'Only spells with a casting time of a standard action or less, of a level you can cast, from your arcane class lists.'],
    ['Channel Power stacks with Empower Spell freely', 'It adds +50% damage itself; check with your GM how it combines with Empower Spell (both multiply damage).'],
    ['Mythic spells give extra spells known', 'They are mythic versions of spells you already cast, and each costs mythic power.'],
    ['Abundant Casting doubles every spell', 'It adds tier targets to limited-target spells; only for 1 use does a single-target spell gain one more target.'],
    ['True archmage stops all spells', 'Its spell resistance works only against arcane spells, and the save penalty only on non-mythic targets.'],
]
FAQS = [
    ('Why do inspired spell and wild arcana read differently?', 'They should work the same: Official gave matching proposed text, which this tome uses '
     '(standard action, spells on your class lists of a level you can cast, standard action or less, +2 caster level, metamagic allowed within your highest level).', ['Wild Arcana']),
]
GAMBIT = [['Archmages and EitR', 'EitR changes very few caster feats; the archmage plans in this tome mostly don\'t change (see The Elephant in the Room).']]


def build_paths(c, ask):
    A = ask['eitr']
    c.path(name='The Mythic Evoker', rating=5, tags=['blaster', 'default'], classes=[['Sorcerer', 20], ['Archmage', 10]],
           pitch='A fire sorcerer whose blasts ignore spell resistance, deal half again as much damage and come twice a round.',
           online='Tier 1 ([[Arcane Surge]] for a second fireball); peaks at tier 6 with [[Channel Power]].',
           round='Cast your main blast as a standard action and a second as a swift action with [[Arcane Surge]]. In the big fight, spend 1 more use on '
                 '[[Channel Power]] for +50% damage, -4 on saves and no spell resistance.',
           build=[('Base class', '[[class:Sorcerer]], draconic (red) or another fire bloodline.'),
                  ('Race', 'Human or half-elf.'), ('Scores', 'Str 7, Dex 14, Con 14, Int 10, Wis 12, Cha 18.'),
                  ('Arcana', '[[Arcane Surge]].'), ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Con at 8.'),
                  ('Normal feats', '[[Spell Focus]] (evocation), [[Elemental Focus]] (fire), [[Spell Penetration]], [[Toughness]], [[Quicken Spell]].')],
           levels=[(1, '[[Elemental Bond]] (fire); [[Mythic Spell Lore]]'), (2, '[[Extra Mythic Power]]; +2 Cha'),
                   (3, '[[Arcane Metamastery]]; [[Mythic Elemental Focus]]'), (4, '[[Mythic Spellpower]]; +2 Cha'),
                   (5, '[[Eldritch Breach]]; [[Mythic Spell Penetration]]'), (6, '[[Channel Power]]; +2 Cha'),
                   (7, '[[Mirror Dodge]]; [[Extra Mythic Power]]'), (8, '[[Mythic Spellpower]] again; +2 Con'),
                   (9, '[[Pure Destiny]]; [[Mythic Spell Focus]]'), (10, 'True archmage; [[Extra Mythic Power]] again; +2 Cha')],
           items=[('[[Headband of Alluring Charisma]]', 'Cha'), ('[[Cloak of Resistance]]', 'saves'), ('[[Rod of Metamagic, Empower]]', '')],
           weak=['Fire-immune foes: [[Energy Conversion]] or a non-fire spell list helps.', 'Fragile: stay behind the front line.'],
           eitr='', ask=[])

    c.path(name='The Save-or-Lose Controller', rating=5, tags=['control', 'default'], classes=[['Wizard', 20], ['Archmage', 10]],
           pitch='A wizard whose hold, slow and dominate spells hit two or more targets, force non-mythic foes to roll twice, and come twice a round.',
           online='Tier 1 ([[Arcane Surge]] and [[Abundant Casting]]); peaks at tier 6.',
           round='Open with a control spell, adding [[Abundant Casting]] targets, then a second spell with [[Arcane Surge]]: non-mythic foes roll each save '
                 'twice. On mythic foes, [[Channel Power]] (-4 on the save) and potent mythic spells.',
           build=[('Base class', '[[class:Wizard]], enchantment or conjuration school.'),
                  ('Race', 'Human or elf.'), ('Scores', 'Str 7, Dex 14, Con 14, Int 18, Wis 12, Cha 10.'),
                  ('Arcana', '[[Arcane Surge]].'), ('Mythic scores', 'Int at tiers 2, 4, 6, 8 and 10.'),
                  ('Normal feats', '[[Spell Focus]], [[Greater Spell Focus]], [[Spell Penetration]], [[Persistent Spell]], [[Quicken Spell]].')],
           levels=[(1, '[[Abundant Casting]]; [[Mythic Spell Lore]]'), (2, '[[Eldritch Breach]]; +2 Int'),
                   (3, '[[Arcane Metamastery]]; [[Mythic Spell Focus]]'), (4, '[[Extra Mythic Power]]; +2 Int'),
                   (5, '[[Arcane Metamastery]] again (+2 metamagic, Persistent Spell); [[Mythic Spell Penetration]]'), (6, '[[Channel Power]]; +2 Int'),
                   (7, '[[Mythic School]]; [[Mythic Paragon]]'), (8, '[[Mirror Dodge]]; +2 Int'),
                   (9, '[[Pure Destiny]]; [[Extra Mythic Power]]'), (10, 'True archmage; [[Mythic Spellpower]]; +2 Int')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('[[Cloak of Resistance]]', '')],
           weak=['Mythic foes don\'t roll twice: save the potent and channelled spells for them.', 'Mind-affecting immunity: keep a non-enchantment plan.'],
           eitr='', ask=[])

    c.path(name='The Wild Arcanist', rating=4, tags=['utility'], classes=[['Arcanist', 20], ['Archmage', 10]],
           pitch='An arcanist who casts any spell in the spellbook on demand at +2 caster level, answers any question, and never runs out of the right spell.',
           online='Tier 1 ([[Wild Arcana]]); strong from tier 3.',
           round='Most rounds: cast from your prepared list. When the fight needs a spell you didn\'t prepare, [[Wild Arcana]] casts it from your whole list. '
                 'Out of combat, [[Flash of Omniscience]] and [[Rapid Preparation]] solve the day\'s problems.',
           build=[('Base class', '[[class:Arcanist]].'), ('Race', 'Human.'), ('Scores', 'Str 7, Dex 14, Con 14, Int 18, Wis 12, Cha 10.'),
                  ('Arcana', '[[Wild Arcana]].'), ('Mythic scores', 'Int at tiers 2, 4, 6 and 10; Con at 8.'),
                  ('Normal feats', '[[Spell Focus]], [[Quicken Spell]], [[Extend Spell]], [[Spell Penetration]].')],
           levels=[(1, '[[Flash of Omniscience]]; [[Mythic Spell Lore]]'), (2, '[[Enhance Magic Items]]; +2 Int'),
                   (3, '[[Arcane Metamastery]]; [[Mythic Spell Focus]]'), (4, '[[Rapid Preparation]]; +2 Int'),
                   (5, '[[Arcane Potency]]; [[Extra Mythic Power]]'), (6, '[[Channel Power]]; +2 Int'),
                   (7, '[[Eldritch Flight]]; [[Mythic Spell Penetration]]'), (8, '[[Mirror Dodge]]; +2 Con'),
                   (9, '[[Sanctum]]; [[Mythic Paragon]]'), (10, 'True archmage; [[Pure Destiny]]; +2 Int')],
           items=[('[[Headband of Vast Intelligence]]', ''), ('a staff', 'with Enhance Magic Items, charges cost mythic power instead')],
           weak=['Wild Arcana is a standard action: it doesn\'t add spells per round the way Arcane Surge does.'], eitr='', ask=[])

    c.path(name='The Hex Queen', rating=5, tags=['control', 'witch'], classes=[['Witch', 20], ['Archmage', 10]],
           pitch='A witch whose hexes land with no save for a round, every round, on every non-mythic foe.',
           online='Tier 1 ([[Mythic Hexes]]); again at tier 5 for major hexes.',
           round='Slumber or misfortune a foe as a standard action: a non-mythic target is affected for a round with no save. Cast a spell with [[Arcane Surge]] the same round.',
           build=[('Base class', '[[class:Witch]] with slumber, misfortune and evil eye.'), ('Race', 'Human or half-elf.'),
                  ('Scores', 'Str 7, Dex 14, Con 14, Int 18, Wis 12, Cha 10.'), ('Arcana', '[[Arcane Surge]].'),
                  ('Mythic scores', 'Int at tiers 2, 4, 6 and 10; Con at 8.'), ('Normal feats', '[[Accursed Hex]], [[Extra Hex]], [[Spell Focus]], [[Quicken Spell]], [[Witch Knife]].')],
           levels=[(1, '[[Mythic Hexes]]; [[Mythic Accursed Hex]]'), (2, '[[Coupled Arcana]]; +2 Int'),
                   (3, '[[Arcane Metamastery]]; [[Mythic Spell Lore]]'), (4, '[[Extra Mythic Power]]; +2 Int'),
                   (5, '[[Mythic Hexes]] again (major hexes); [[Mythic Witch Knife]]'), (6, '[[Channel Power]]; +2 Int'),
                   (7, '[[Mirror Dodge]]; [[Mythic Spell Focus]]'), (8, '[[Abundant Casting]]; +2 Con'),
                   (9, '[[Pure Destiny]]; [[Extra Mythic Power]]'), (10, 'True archmage; [[Eldritch Breach]]; +2 Int')],
           items=[('[[Headband of Vast Intelligence]]', '')],
           weak=['Mythic foes are not affected by Mythic Hexes: rely on Accursed Hex and spells there.', 'Major hexes need witch level 10.'],
           eitr='', ask=[])

    c.path(name='The Mythic Spellblade', rating=4, tags=['gish', 'melee'], classes=[['Magus', 20], ['Archmage', 10]],
           pitch='A magus whose spare slots become extra attacks with huge energy damage, in force armor, with a mirror dodge when hit.',
           online='Tier 1 ([[Mage Strike]]); peaks at tier 3.',
           round='Spell combat with shocking grasp, then a swift [[Mage Strike]] burning a spare slot for + double its level to hit and 2d6 energy per level.',
           build=[('Base class', '[[class:Magus]] with a scimitar or rapier.'), ('Race', 'Human.'),
                  ('Scores', 'Str 16, Dex 14, Con 14, Int 16, Wis 9, Cha 7.'), ('Arcana', '[[Mage Strike]].'),
                  ('Mythic scores', 'Str at tiers 2 and 6, Int at 4 and 10, Con at 8.'), ('Normal feats', '[[Arcane Strike]], [[Weapon Focus]], [[Power Attack]], [[Intensified Spell]].')],
           levels=[(1, '[[Enduring Armor]]; [[mythic:Mythic Arcane Strike|Mythic Arcane Strike]]'), (2, '[[Throw Spell]]; +2 Str'),
                   (3, '[[Mirror Dodge]]; [[Mythic Spell Lore]]'), (4, '[[Arcane Metamastery]]; +2 Int'),
                   (5, '[[Extra Mythic Power]]; [[mythic:Mythic Power Attack|Mythic Power Attack]]'), (6, '[[Channel Power]]; +2 Str'),
                   (7, '[[Arcane Potency]]; [[Extra Mythic Power]]'), (8, '[[Eldritch Flight]]; +2 Con'),
                   (9, '[[Pure Destiny]]; [[mythic:Mythic Weapon Focus|Mythic Weapon Focus]]'), (10, 'True archmage; [[Unchanging]]; +2 Int')],
           items=[('[[Belt of Physical Might]]', ''), ('[[Headband of Vast Intelligence]]', '')],
           weak=['Mage Strike and spell combat both want your best slots: count them.', 'Swift actions collide (Mage Strike, Arcane Metamastery, quickened spells).'],
           eitr=f'Power Attack is removed under EitR, so [[mythic:Mythic Power Attack|Mythic Power Attack]] needs a ruling (Ask Your GM #{A}).', ask=[A])

    c.path(name='The Swift Summoner', rating=4, tags=['summoner'], classes=[['Summoner (Unchained)', 20], ['Archmage', 10]],
           pitch='A summoner who calls monsters as a swift action and fields mythic summons that beat damage reduction.',
           online='Tier 3 ([[Speedy Summons]]); strong from tier 4.',
           round='Swift action, 1 use: summon monster with [[Speedy Summons]], then a standard-action spell or a second summon. Summons count as mythic.',
           build=[('Base class', '[[class:Summoner (Unchained)]].'), ('Race', 'Human.'),
                  ('Scores', 'Str 8, Dex 14, Con 14, Int 10, Wis 10, Cha 18.'), ('Arcana', '[[Arcane Surge]].'),
                  ('Mythic scores', 'Cha at tiers 2, 4, 6 and 10; Con at 8.'), ('Normal feats', '[[Augment Summoning]], [[Spell Focus]] (conjuration), [[Superior Summoning]], [[Spell Penetration]].')],
           levels=[(1, '[[Abundant Casting]]; [[Mythic Augment Summoning]]'), (2, '[[Extra Mythic Power]]; +2 Cha'),
                   (3, '[[Speedy Summons]]; [[Mythic Spell Lore]]'), (4, '[[Arcane Metamastery]]; +2 Cha'),
                   (5, '[[Extra Mythic Power]] again; [[Extra Mythic Power]]'), (6, '[[Channel Power]]; +2 Cha'),
                   (7, '[[Mirror Dodge]]; [[Mythic Spell Focus]]'), (8, '[[Eldritch Breach]]; +2 Con'),
                   (9, '[[Pure Destiny]]; [[Mythic Spell Penetration]]'), (10, 'True archmage; [[Unchanging]]; +2 Cha')],
           items=[('[[Headband of Alluring Charisma]]', '')],
           weak=['Swift-action summoning costs a use each time: power runs out fast.'], eitr='', ask=[])

    c.path(name='The Shapeshifting Wizard', rating=3, tags=['gish', 'polymorph'], classes=[['Wizard', 20], ['Archmage', 10]],
           pitch='A transmuter who fights in polymorph forms using caster level for attacks, swapping shapes every round.',
           online='Tier 1 ([[Shapeshifting Mastery]]); strong from tier 3.',
           round='Cast a polymorph spell on yourself; with [[Shifting Mastery]] switch forms as a swift action, and attack with caster level as BAB.',
           build=[('Base class', '[[class:Wizard]], transmutation school.'), ('Race', 'Human.'), ('Scores', 'Str 10, Dex 14, Con 14, Int 18, Wis 12, Cha 7.'),
                  ('Arcana', '[[Arcane Surge]].'), ('Mythic scores', 'Int at tiers 2, 4 and 10; Con at 6 and 8.'), ('Normal feats', '[[Extend Spell]], [[Spell Focus]], [[Toughness]], [[Dodge]].')],
           levels=[(1, '[[Shapeshifting Mastery]]; [[Mythic Spell Lore]]'), (2, '[[Shifting Mastery]]; +2 Int'),
                   (3, '[[Many Forms]]; [[Mythic Toughness]]'), (4, '[[Arcane Metamastery]]; +2 Int'),
                   (5, '[[Mythic School]]; [[Extra Mythic Power]]'), (6, '[[Channel Power]]; +2 Con'),
                   (7, '[[Mirror Dodge]]; [[Mythic Spell Focus]]'), (8, '[[Extra Mythic Power]]; +2 Con'),
                   (9, '[[Unchanging]]; [[Mythic Dodge]]'), (10, 'True archmage; [[Pure Destiny]]; +2 Int')],
           items=[('[[Belt of Physical Might]]', 'polymorph forms still use your Str and Dex'), ('[[Headband of Vast Intelligence]]', '')],
           weak=['Shapeshifting Mastery is from Mythic Origins: check your table allows it.', 'A real champion out-damages this build.'],
           eitr='', ask=[])
