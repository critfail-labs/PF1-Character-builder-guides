"""Bloodrager tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the bloodrager class, and what it costs', key='multiclass')
    c.bottom('Stay a bloodrager. Every level elsewhere delays greater bloodrage (11th), your bloodline powers and your spells. The one great exit '
             'is the [[Dragon Disciple]] for a draconic bloodrager: by official FAQ its levels raise your draconic bloodline powers, it gives Str '
             'and Con, natural armor, a bite and wings, and seven of its ten levels advance your bloodrager spells.')
    c.rated('multiclass', '''
3 | Fighter 1 to 2 | One or two bonus combat feats and heavy armor proficiency (heavy armor brings back spell failure for somatic spells unless you are a steelblood). | ref=no
2 | Paladin 2 | Divine grace adds Cha to every save. Lawful good only, and every level delays your bloodline. | ref=no
2 | Barbarian (Unchained) 1 to 2 | Uncanny dodge from two classes gives improved uncanny dodge, but rage and bloodrage don\'t stack: a new rage replaces the old one (official FAQ). Lawful characters can\'t take barbarian. | ref=no
2 | Sorcerer 1 | Your bloodlines must be the same type. Sorcerer spells can\'t be cast in a bloodrage unless you take [[Mad Magic]]. Robes of arcane heritage don\'t work for bloodrager levels (official FAQ). | ref=no
1 | Any other dip | Your bloodline powers, spells and DR all follow bloodrager level. | ref=no
''', title='Short dips')
    c.rated('prestige', f'''
5 | Dragon Disciple | d12, BAB 3/4, good Fort and Will. Natural armor +1 at 1st, 4th and 7th; Str +2 at 2nd and 4th, Con +2 at 6th, Int +2 at 8th; a bite when your claws are out; a breath weapon at 3rd; blindsense; form of the dragon I at 7th; wings at 9th; a draconic bloodline feat at 2nd, 5th and 8th. Its levels add to your draconic bloodline powers (official FAQ), and levels 2 to 4, 6 to 8 and 10 advance your bloodrager spells. Needs Knowledge (arcana) 5 ranks, Draconic, and 1st-level arcane spells cast without preparation (bloodrager 4). Entry at character level 6 after bloodrager 5. |
3 | Stalwart Defender | d12, full BAB, good Fort and Will. A defensive stance (+2 dodge AC, morale bonuses that don\'t stack with bloodrage\'s, and you can\'t move), uncanny dodge, DR and defensive powers. Needs BAB +7, [[Dodge]], [[Endurance]] and [[Toughness]]. For a tank who doesn\'t mind standing still. |
3 | Mammoth Rider | d12, full BAB. Your mount grows to Huge with big Str and Con bonuses and reach. Needs BAB +6, Handle Animal and Ride 9 ranks, Survival 5 ranks, and a mount that progresses as an animal companion with 6 Hit Dice. A [[Bloodrider]]\'s feral mount runs at level –4, so entry comes late. |
2 | Eldritch Knight | d10, full BAB, nine of ten levels advance casting, bonus combat feats. Needs 3rd-level arcane spells, which a bloodrager casts only from 10th. Too late to be worth it for most. |
2 | Arcane Archer | Needs BAB +6, [[Point-Blank Shot]], [[Precise Shot]], [[Weapon Focus]] (longbow or shortbow) and 1st-level arcane spells. A bloodrager is a melee class; only for a campaign that forces you to shoot. |
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance bloodrage, bloodline powers or DR unless the class says so (the Dragon Disciple\'s blood of dragons does, for '
        'draconic bloodragers). Each prestige class also gets its own short guide in this project.', 'small')


def gear(g, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A two-handed weapon you can enchant (or an [[Amulet of Mighty Fists]] for claws), a [[Mithral]] breastplate, a [[Belt of Giant '
             'Strength]] and a [[Cloak of Resistance]]. [[Furious]] is the bloodrager\'s weapon ability: +2 more enhancement whenever you rage, '
             'which is every fight. A [[Runestone of Power]] gives a spontaneous caster one more spell a day.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A greatsword, greataxe, falchion, scythe or glaive; a breastplate or chain shirt; potions of cure light wounds. Cold iron and '
                   'silver backup weapons.'],
        ['4 to 6', 'A +1 weapon, [[Cloak of Resistance]] +1, a [[Mithral]] breastplate, a [[Belt of Giant Strength]] +2 or [[Belt of '
                   'Thunderous Charging]] for a charger.'],
        ['7 to 9', '[[Furious]] on your weapon (+1 that acts as +3 in a rage), [[Amulet of Natural Armor]], [[Ring of Protection]], a 1st-level '
                   '[[Runestone of Power]].'],
        ['10 to 12', '[[Belt of Physical Might]] (Str and Con), [[Headband of Alluring Charisma]] for spells, [[Winged Boots]] if your bloodline '
                     'has no wings.'],
        ['13 and up', '[[Ring of Freedom of Movement]], a 2nd-level [[Runestone of Power]] for an extra greater bloodrage spell, a +5 total weapon.'],
    ], [0.15, 0.85], small=False)
    weapons(c)
    c.rated('item', '''
5 | Furious | Weapon ability (+1 price): +2 enhancement while you rage or are under a rage spell. Bloodrage counts as rage for magic items. |
5 | Belt of Giant Strength | +2 to +6 Str. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Will and Reflex. |
4 | Belt of Physical Might | +2 to +6 to two physical scores: Str and Con. |
4 | Amulet of Mighty Fists | Enhancement and abilities on all your natural attacks: the clawed bloodrager\'s weapon. |
4 | Mithral | A mithral breastplate counts as light armor for movement and other limitations. |
4 | Runestone of Power | Once a day, cast a spell of its level without using a slot. The spontaneous caster\'s pearl of power. |
4 | Amulet of Natural Armor | An enhancement bonus of +1 to +5 to natural armor, so it doesn\'t stack with Ironskin or the verdant bloodline\'s oaken skin. |
4 | Ring of Protection | +1 to +5 deflection AC. |
4 | Belt of Thunderous Charging | +2 Str, +2 to bull rush and overrun, and charge attacks deal damage as one size larger. |
3 | Impact | Weapon ability (+2): damage as one size larger. It doesn\'t stack with [[Lead Blades]] (official FAQ). |
3 | Boots of Speed | Haste for up to 10 rounds a day. Only if you don\'t cast [[Haste]] yourself. |
3 | Winged Boots | Fly on command, for a bloodline with no wings. |
3 | Ring of Freedom of Movement | Immune to grapples, paralysis and slowing magic. |
3 | Headband of Alluring Charisma | +2 to +6 Cha: bonus spells and higher DCs. |
2 | Rod of Metamagic, Extend | Extend a spell without a higher slot. Spontaneous casters still take longer to cast. |
2 | Necklace of Adaptation | Breathe anywhere, ignore gases. |
''')


def weapons(c):
    c.h('Weapons')
    c.table(['Weapon', 'Damage', 'Critical', 'Special', 'Why'], [
        ['Greatsword', '2d6 S', '19–20/×2', '—', 'The default: high average damage and a good threat range.'],
        ['Falchion', '2d4 S', '18–20/×2', '—', 'The critical build\'s weapon ([[ch:build-paths]], the fey quickling).'],
        ['Greataxe', '1d12 S', '×3', '—', 'Bigger crits, lower average than a greatsword.'],
        ['Earth breaker', '2d6 B', '×3', '—', 'A greatsword\'s dice with a ×3 critical; bludgeoning.'],
        ['Scythe', '2d4 P or S', '×4', 'trip', 'Huge crits for a Staggering Critical build.'],
        ['Glaive', '1d10 S', '×3', 'reach', 'The cheap reach weapon for the reach controller and spell-breaker.'],
        ['Guisarme / Ranseur', '2d4', '×3', 'reach, trip / disarm', 'Reach plus a maneuver.'],
        ['Bardiche', '1d10 S', '19–20/×2', 'reach, brace', 'Reach with a 19–20 threat.'],
        ['Lance', '1d8 P', '×3', 'reach', 'Double damage on a mounted charge: the bloodrider\'s weapon.'],
        ['Composite longbow', '1d8 P', '×3', 'range 110 ft.', 'Your answer to flyers. Buy it with your Str rating.'],
    ], [0.18, 0.12, 0.12, 0.17, 0.41], small=True)
    c.p('Weapon numbers are for a Medium wielder, from the weapon tables in the reference files. Bloodragers are proficient with every simple '
        'and martial weapon, light and medium armor, and shields except tower shields, and cast bloodrager spells in light or medium armor '
        'with no spell failure. Heavy armor or a shield brings back spell failure for somatic spells.', 'small')


def tactics(g, ask):
    c = g.chapter('Playing the Bloodrager', 'Rounds of bloodrage, casting in a rage, and problem foes', key='tactics')
    c.bottom('Bloodrage at the start of every real fight and end it as the last foe falls: you are fatigued for twice the rounds you raged, '
             'and you can\'t rage again while fatigued. Cast your long buffs before the fight and your short ones in the rage. From 11th, '
             'greater bloodrage puts a 2nd-level touch or personal spell on you as you rage, so pick spells that work that way.')
    c.h('Budgeting rounds of bloodrage')
    c.table(['Level', 'Rounds a day (Con 14)', 'What it means'], [
        ['1st', '6', 'One or two short fights. A fight of 3 rounds leaves you fatigued for 6 rounds, so you can\'t rage again at once.'],
        ['5th', '14', 'Three or four fights. The human favored class bonus adds a round each level.'],
        ['10th', '24', 'Enough for most days if you end every rage as the fight ends.'],
        ['17th+', '38+', 'Tireless bloodrage: no fatigue, so you can rage again in the next fight or the next round.'],
    ], [0.12, 0.26, 0.62], small=False)
    c.p('Rounds are 4 + Con modifier at 1st, plus 2 a level after 1st. Temporary Con increases, including bloodrage\'s own and bear\'s '
        'endurance, don\'t add rounds. You can enter a bloodrage more than once in a fight if you aren\'t fatigued. If you fall unconscious, the '
        'bloodrage ends.', 'small')
    c.h('Casting and the bloodrage')
    c.bullets([
        '**Blood casting (4th):** you can cast bloodrager spells in a bloodrage, cast defensively and make concentration checks. You can\'t '
        'cast spells from any other class while raging, so a sorcerer or wizard dip doesn\'t help mid-rage.',
        '**Before the fight:** spells measured in minutes or hours ([[False Life]], [[Resist Energy]], [[Stoneskin]]) go on before you open '
        'the door. Bloodrage is a free action, so casting first costs you nothing in the rage.',
        '**Round 1:** rage, then cast [[Haste]] or [[Blood Armor]] if you can\'t reach a foe this round, or charge if you can.',
        '**Greater bloodrage (11th):** as you enter a bloodrage, apply a bloodrager spell of 2nd level or lower with a range of touch or '
        'personal to yourself, using its slot. If it lasts more than 1 round, it lasts the whole rage. [[Blood Armor]], [[Mirror Image]], '
        '[[False Life]], [[Pouncing Fury]] and [[Blur]] are the usual picks. From 20th, any level works.',
        '**Blood sanctuary (3rd):** +2 on saves against your own and allies\' spells, so stand in the party\'s area spells when you have to.',
        '**Eschew Materials (4th):** components with a gp cost, such as [[Stoneskin]]\'s diamond dust, are still needed.',
    ])
    c.h('Problem foes')
    c.table(['Problem', 'The bloodrager\'s answer'], [
        ['**Flyers**', 'A composite longbow with your Str rating. The celestial, draconic, infernal and phoenix bloodlines grow wings '
                       'at 12th; otherwise learn [[Fly]] or buy [[Winged Boots]].'],
        ['**Casters**', '[[Disruptive]] and [[Spellbreaker]] (from 10th), a reach weapon, and the arcane bloodline\'s disruptive bloodrage. '
                        'Charge the caster first.'],
        ['**Fear and mind control**', 'Bloodrage\'s Will bonus, indomitable will at 14th (+4 against enchantments in a bloodrage), and a '
                                      '[[Cloak of Resistance]].'],
        ['**Damage reduction**', 'Cold iron and silver backup weapons, and bloodrager DR of your own. Draconic claws count as magic from '
                                 '4th.'],
        ['**Grapplers**', '[[Ring of Freedom of Movement]] or [[Freedom of Movement]] at 13th.'],
        ['**Long days**', 'Out of rounds, you lose the +4 Str and Con, and fatigue after a rage costs you –2 Str and Dex. Save rounds '
                      'for the fights that matter.'],
    ], [0.26, 0.74], small=False)
    c.h('With the party')
    c.p('Bloodrage gives morale bonuses to Str, Con and Will, so other morale bonuses to those (the rage spell, for example) don\'t stack '
        'with it, but morale bonuses to attack rolls from [[Heroism]] or good hope do, as do a bard\'s competence bonuses. Haste, enlarge '
        'person (unless your bloodline already makes you Large) and bull\'s strength cast by an ally save your own slots. The extra hit '
        'points from bloodrage\'s Con vanish when it ends, so a wounded bloodrager should be healed before the rage runs out.')
