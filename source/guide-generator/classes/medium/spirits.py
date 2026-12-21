"""Medium tome: the six legends (data group medium-spirits), rated as a whole and part by part, with every spirit power.

Every summary was written from the spirit's own text in builder-ref (text/class-options.json, group medium-spirits). Spirit powers live
inside each legend's record, so each power row links to its legend (db=<Legend>). Counts are printed from the data."""

# (legend, overall rating, verdict, [(part, rating, note)], power rows)
def _spirits(ask):
  return [
    ('Archmage', 5,
     'The caster day: the mesmerist spell table, a sorcerer/wizard spell of every level, free casts at 6th and any sorcerer/wizard spell at 11th.',
     [('Spirit bonus', 3, 'Concentration checks, Intelligence checks and Int-based skills (Knowledge, Spellcraft, Linguistics).'),
      ('Seance boon', 4, 'Damaging spells deal +2 damage of the same type to each target. Shared, the party wizard\'s fireball gains +2 per foe.'),
      ('Influence penalty', 2, 'Like a frail old scholar: –spirit bonus on Str and Con checks, Str skills, attack rolls and non-spell damage. You stop fighting with weapons.'),
      ('Taboos', 3, 'No willing divine spells (save even against harmless ones), never pass up significant new knowledge, or always use your own magic first. The third is the easiest to keep.'),
      ('Favored locations', 3, 'Arcane redoubts, areas of unusual magic, libraries, schools.')],
     f'''
5 | Archmage Arcana | Use the mesmerist table of spells per day (1st-level slots at 1st, up to 6th-level at 16th) and add one sorcerer/wizard spell of each level you can cast to your spells known for the day. They count as arcane and use verbal and somatic components. [[Haste]], [[Fireball]], [[Black Tentacles]] for a day. | lvl=1; db=Archmage; ask={ask["arcana"]}
4 | Arcane Surge | 1 influence: cast a medium spell known without a slot, at +1 caster level and +1 DC, no metamagic. Extra spells when the slots run dry. | lvl=6; db=Archmage
5 | Wild Arcana | 1 influence and a slot: cast any sorcerer/wizard spell of a level you can cast, no metamagic. The whole wizard list from 11th. | lvl=11; db=Archmage
5 | Legendary Archmage | Once a day, any sorcerer/wizard spell of any level, no slot and no influence. A 9th-level spell at 17th. | lvl=17; db=Archmage
'''),
    ('Champion', 5,
     'The warrior day: martial weapons, the spirit bonus on attack and damage, an extra attack at 6th, move and full attack at 11th.',
     [('Spirit bonus', 5, 'Attack rolls, non-spell damage, Str checks and Str skills, Fortitude saves. +6 attack and damage at 20th.'),
      ('Seance boon', 4, '+2 on non-spell damage rolls. Shared, every martial ally gains +2 damage on every hit.'),
      ('Influence penalty', 3, '–spirit bonus on Int checks and skills and to caster level, and no effects that raise caster level. Fine on a day you don\'t cast.'),
      ('Taboos', 4, 'No willing arcane spells, attack only with one named manufactured weapon, or accept every challenge. The named weapon taboo costs a champion nothing.'),
      ('Favored locations', 4, 'Arenas, battlefields, places of violence, practice yards. Easy to find or make.')],
     f'''
4 | Champion's Prowess | Proficiency with all martial weapons and one exotic weapon you choose each seance. A greatsword or a falchion for a two-handed build. | lvl=1; db=Champion; ask={ask["exotic"]}
5 | Sudden Attack | One more attack at your highest bonus on every full attack. Stacks with haste, not with flurry or spell combat. Works with two-weapon fighting. | lvl=6; db=Champion
4 | Fleet Charge | A swift action and a full-round action: move your speed, then full attack. Not with sudden attack, but works with haste. | lvl=11; db=Champion
5 | Legendary Champion | Two combat feats of your choice each seance, with your medium level as BAB and as levels of a full-BAB class (fighter) for those two feats. Weapon Specialization, Greater Weapon Focus, Improved Critical. | lvl=17; db=Champion
'''),
    ('Guardian', 3,
     'The tank day: heavy armor and shields, the spirit bonus on AC and two saves, DR and resistances. Its penalty makes you fight defensively.',
     [('Spirit bonus', 5, 'AC, Constitution checks, Fortitude and Reflex: your two poor saves and your AC, +6 at 20th.'),
      ('Seance boon', 1, '+1 CMD. The weakest boon to share.'),
      ('Influence penalty', 1, 'Always fight and cast defensively, and –spirit bonus on damage. At 3 influence your damage collapses.'),
      ('Taboos', 2, 'Always protect others, stay above half hit points, or speak no words and avoid sonic effects (and break it when enraged, frightened or panicked).'),
      ('Favored locations', 3, 'City walls, forts, gates, keeps.')],
     f'''
3 | Guardian's Shield | Proficiency with heavy armor and all shields, tower shields included. Your best AC needs owned heavy armor you can wear only on guardian days. | lvl=1; db=Guardian
4 | Absorb Blow | DR/— and resistance to acid, cold, electricity, fire and sonic equal to 1/2 your medium level, and [[Paladin's Sacrifice]] as a 2nd-level spell known. | lvl=6; db=Guardian
4 | Sudden Block | Spend a spirit surge after an attack would hit you or an adjacent ally: add the surge die to the victim's AC. A miss gives you an immediate attack. | lvl=11; db=Guardian
3 | Legendary Guardian | Once a day, immediate action: ignore one attack or spell against you. | lvl=17; db=Guardian
'''),
    ('Hierophant', 4,
     'The healer day: the mesmerist table with cleric spells, channel energy at 6th with free cure spells known.',
     [('Spirit bonus', 3, 'Wisdom checks, Wisdom skills and Will saves. Your good save gets better; Perception and Sense Motive too.'),
      ('Seance boon', 3, 'Healing spells and abilities heal +2 per target (not items or fast healing). Shared, the party cleric\'s channel heals +2 each.'),
      ('Influence penalty', 2, 'Strike for nonlethal damage whenever possible, and –spirit bonus on Charisma checks and skills with followers of other faiths.'),
      ('Taboos', 3, 'No metal armor or shields, a paladin or antipaladin code, or tell no lies at all. The first fits a hide or leather medium.'),
      ('Favored locations', 4, 'Altars, churches, sacred groves, shrines. Every town has one.')],
     f'''
5 | Divine Surge | As archmage arcana, with cleric/oracle spells (divine, divine focus needed): the mesmerist table and a cleric spell of each level for the day. [[Bless]], [[Prayer]], [[Breath of Life]]. | lvl=1; db=Hierophant; ask={ask["arcana"]}
4 | Energy Font | Channel positive or negative energy 1 + Cha times a day (matching the spirit's faith), and cure (or inflict) spells of each level you can cast join your spells known. | lvl=6; db=Hierophant; ask={ask["font"]}
2 | Overflowing Grace | Healing a creature to full (or already full) gives it +1 sacred on attacks, skills, checks and saves for 1 round. Small. | lvl=11; db=Hierophant
3 | Legendary Hierophant | Once a day, ask for a minor miracle (no diamond-cost options). The deity may refuse. | lvl=17; db=Hierophant
'''),
    ('Marshal', 4,
     'The leader day: surge any ally\'s roll from 1st, a party-wide bonus at 6th, extra attacks for allies at 11th, and the best social bonus.',
     [('Spirit bonus', 4, 'Charisma checks and skills, and your spirit surge rolls: on a Charisma skill it counts twice. A face day.'),
      ('Seance boon', 5, 'Choose any other legend\'s boon, and each participant picks his own with shared seance: the fighter takes +2 damage, the wizard +2 spell damage.'),
      ('Influence penalty', 3, '–spirit bonus on Wisdom checks and skills, and if you are not at least nominally in charge you lose the bonus and boon.'),
      ('Taboos', 3, 'Let fleeing enemies escape, never leave an ally behind, or always spread your party\'s legend.'),
      ('Favored locations', 3, 'Council rooms, stages, theaters, throne rooms.')],
     f'''
5 | Marshal's Order | Use spirit surge on attack rolls, saves, ability, concentration and skill checks by you or any seance ally within 30 ft. you can see. Your surge saves the party, once a round. | lvl=1; db=Marshal
5 | Inspiring Call | Standard action: every ally who sees and hears you gains a competence bonus equal to your spirit bonus on saves, or on attack and damage, for 1 round. Move action at 11th, swift at 17th. | lvl=6; db=Marshal
4 | Decisive Strike | 1 influence, swift action: an ally within 30 ft. makes one attack on your turn. As a standard action, the ally takes any standard action. | lvl=11; db=Marshal
4 | Legendary Marshal | A lesser surge (1d6, no spirit bonus) with no influence, still once a round. Surges every round without cost. | lvl=17; db=Marshal
'''),
    ('Trickster', 4,
     'The skill day: two skills at full ranks, the spirit bonus on every skill, precision damage at 6th, a free natural 20 on a skill at 17th.',
     [('Spirit bonus', 5, 'Dexterity checks, all skill checks and Reflex saves. Every skill you own, and your poor Reflex save.'),
      ('Seance boon', 2, '+1 on one skill, which becomes a class skill. Small but every ally can pick his own.'),
      ('Influence penalty', 2, 'You never count as an ally for others\' abilities, aren\'t a willing target, beneficial touch spells need a touch attack, and aid another doesn\'t help you.'),
      ('Taboos', 2, 'Never reveal your identity, never tell the truth, or always take the better offer. All hard to keep.'),
      ('Favored locations', 4, 'Alleys, mazes, taverns, trap-filled locations.')],
     f'''
5 | Trickster's Edge | Two skills of your choice become class skills, and you add ranks equal to your medium level (up to your character level). Disable Device and Stealth, or Acrobatics and Escape Artist, with no investment. | lvl=1; db=Trickster
3 | Surprise Strike | +1d6 precision damage per 3 levels against foes denied their Dex bonus, and each foe is flat-footed against your first attack on it each day (even with uncanny dodge). | lvl=6; db=Trickster
3 | Transfer Magic | 1 influence, melee touch: steal the highest-level harmless spell on a creature (haste, stoneskin) with its remaining duration. | lvl=11; db=Trickster
4 | Legendary Trickster | Once a day choose your d20 result on a skill check, and change form at will as greater polymorph, even into a specific person. | lvl=17; db=Trickster
'''),
]


def spirits(g, ref, ask):
    n = len(ref.options('medium-spirits'))
    c = g.chapter('Spirits', f'All {n} legends: spirit bonus, seance boon, influence penalty, taboos and every spirit power', key='spirits')
    c.bottom('Channel the [[Champion]] when you will fight, the [[Archmage]] when you need spells, the [[Marshal]] when the party is strong and you '
             'want to make it stronger, the [[Hierophant]] when nobody else heals, the [[Trickster]] for traps, locks and talk, and the [[Guardian]] when '
             'you must survive. Plan your build around one or two of them; the rest are your answer to a strange day.')
    c.table(['Every spirit gives', 'When', 'What it means'], [
        ['Spirit bonus', '1st', '+1 to +6 on the rolls the legend names (untyped). Spirit surge can be used only on a failed roll it modified.'],
        ['Seance boon', '1st', 'A small constant benefit. Shared with every ally in the seance from 2nd.'],
        ['Lesser power', '1st', 'The legend\'s core: a new spell table, martial weapons, heavy armor, two skills, or surges for allies.'],
        ['Intermediate power', '6th', 'The power most builds wait for: sudden attack, inspiring call, energy font, arcane surge.'],
        ['Greater power', '11th', 'Fleet charge, decisive strike, wild arcana, sudden block.'],
        ['Supreme power', '17th', 'Two combat feats, any sorcerer/wizard spell, a minor miracle, a chosen d20.'],
        ['Influence penalty', '3 influence', 'Each legend\'s own drawback while you are melded (plus –2 initiative).'],
        ['Taboos', '2nd', 'Three examples per legend; accept one for two free surges.'],
    ], [0.2, 0.12, 0.68], small=False)
    SPIRITS = _spirits(ask)
    rows = '\n'.join(f'{r} | {name} | {verdict} | lvl=1' for name, r, verdict, parts, powers in SPIRITS)
    c.rated('spirit', rows, title=f'The {n} legends at a glance', sort=True)
    c.p(f'You may channel a legend from any appropriate location; the favored locations are just a start (official FAQ, Ask Your GM #{ask["location"]}). '
        'The Kami Medium, Outer Channeler, Uda Hidden Name 93, Voice of the Void and Hidden Wizard Nation Channeler change where and what you channel; see [[ch:archetypes]].',
        'small')
    for name, r, verdict, parts, powers in SPIRITS:
        c.h(f'{name} ({r})')
        c.table(['Part', 'Rating', 'What you get'], [[p, str(pr), note] for p, pr, note in parts], [0.2, 0.08, 0.72])
        c.rated('power', powers, title=f'{name} spirit powers')
    c.h('Which spirit for which day')
    c.table(['The day ahead', 'Channel', 'Why'], [
        ['A dungeon of fights', 'Champion', 'Sudden attack every full attack; the boon gives the party +2 damage.'],
        ['A boss with big saves or a dragon', 'Archmage or marshal', 'Wild arcana for the right spell, or inspiring call on saves for everyone.'],
        ['Undead or a long trek with wounds', 'Hierophant', 'Channel energy and cure spells; +2 healing for the party cleric.'],
        ['Traps, locks and a heist', 'Trickster', 'Disable Device and Stealth at full ranks, spirit bonus on every skill.'],
        ['Court intrigue', 'Marshal', 'Spirit bonus on Charisma skills, counted twice on a surge.'],
        ['You will be the target (siege, boss that hits hard)', 'Guardian', 'Spirit bonus to AC and two saves, DR, sudden block for allies.'],
        ['Party without a full caster', 'Archmage', 'The utility spells nobody else has: [[Fly]], [[Dimension Door]], [[Dispel Magic]].'],
    ], [0.3, 0.18, 0.52], small=False)
