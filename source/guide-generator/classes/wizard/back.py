"""Wizard tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room, Ask your GM, sources, index."""


def faqs(g):
    c = g.chapter('Official FAQs Every Wizard Needs', 'Official answers that change how the class plays', key='faqs')
    c.p('Short summaries. Every rated entry with a FAQ carries the salmon OFFICIAL FAQ tag; the full answer is on Archives of Nethys through the entry\'s link.', 'small')
    g.faqs = [
        ('Prestige classes and spellcasting', 'Prestige classes that advance spellcasting give caster level, spells per day and spells known only. They do not advance school powers, '
         'and a wizard gets no free spellbook spells from those levels.', ['Loremaster', 'Eldritch Knight', 'Mystic Theurge']),
        ('Headband of Vast Intelligence', 'Its fixed skill ranks are the retroactive ranks for the Int bonus. You do not also get a second set to assign.', ['Headband of Vast Intelligence']),
        ('Magical Lineage', 'The trait cannot lower a spell below its original level.', ['Magical Lineage']),
        ('Selective Spell', 'Works only on instantaneous area spells: not on [[Black Tentacles]], [[Stinking Cloud]] or antimagic field.', ['Selective Spell']),
        ('Arcane bond', 'A bonded object radiates magic to detect magic, even with no other enchantment.', []),
        ('Dismissing a familiar', 'You can dismiss a familiar and take a new one (1 week and 200 gp), or replace it at once with Improved Familiar.', ['Improved Familiar']),
        ('Open slots', 'A wizard can leave slots open and prepare them later in the day; Fast Study makes this quick.', ['Fast Study']),
        ('Bonus spells from Intelligence', 'You can use a bonus spell only once your class level gives you that spell level.', []),
        ('Crafting', 'You can take 10 on the Spellcraft check to craft. You can skip any requirement except the feat and the spell for potions, scrolls and wands by adding +5 to the DC.', ['Craft Wondrous Item']),
        ('Ability enhancement items', 'Belts and headbands come only in even bonuses; odd bonuses come from inherent bonuses (manuals and tomes).', ['Belt of Physical Might']),
        ('Metamagic rods', 'Rods cannot alter spell-like abilities.', ['Metamagic Rod, Quicken']),
        ('Items are not spellcasting', 'Wands, scrolls, staves and potions do not get Spell Focus, Augment Summoning or school powers unless an ability says so.', ['Augment Summoning']),
        ('Rays are weapons', 'Rays count as weapons for effects that affect weapons: Point-Blank Shot, Precise Shot, Weapon Focus (ray), inspire courage.', ['Point-Blank Shot', 'Weapon Focus']),
        ('Ranged touch spells provoke twice', 'Casting provokes, and the ranged attack provokes again (once for a multi-ray spell such as scorching ray).', ['Scorching Ray']),
        ('Weapon Specialization (ray)', 'A legal choice, adding only to hit point damage from rays.', []),
        ('Dispelling with opposed spells', 'Used as a counterspell, haste just cancels slow; used as a dispel, there can be spillover.', ['Dispel Magic']),
    ]
    c.auto('faq_list')


def traps(g):
    c = g.chapter('Traps and Common Misreadings', 'Rules that wizards often get wrong', key='traps')
    c.table(['The misreading', 'What the rules say'], [
        ['Opposition school spells are banned', 'You can prepare them; each one takes two slots of that level. Cantrips from them take two cantrip slots. (The Hidden Sin Empire Specialist is the exception: fully banned.)'],
        ['A specialist\'s school slot can hold any spell', 'Only a spell of your specialty school (a metamagic version uses a higher slot).'],
        ['The bonded object can cast with metamagic', 'No: its daily spell cannot be modified by metamagic and cannot come from an opposition school.'],
        ['Magical Lineage can make a spell cost less than normal', 'Official FAQ: the trait cannot reduce a spell below its original level.'],
        ['A headband of Int gives extra skill points each level', 'No. Its fixed skill ranks are the retroactive ranks (official FAQ).'],
        ['Prestige classes advance school powers', 'Only spells per day, spells known and caster level (official FAQ).'],
        ['Invisibility lasts through your attack spells', 'It ends when you attack. [[Greater Invisibility]] does not.'],
        ['Quickened spells let you cast three spells a round', 'One quickened (swift) spell plus one standard-action spell per round.'],
        ['Selective Spell protects allies from any area spell', 'Only instantaneous area spells (feat text and official FAQ).'],
        ['Contingency can hold any spell', 'Only a spell that affects you, of a level no higher than one-third your caster level (max 6th).'],
        ['A Spellslinger can fire fireball through the gun', 'Only ranged touch, cone, line and ray spells. [[Fireball]] is a burst: use [[Lightning Bolt]] (line) or [[Cone of Cold]] (cone) instead.'],
        ['Polymorph spells let you cast in animal form', 'You cannot cast spells with verbal or somatic components in most beast and dragon forms. [[Natural Spell]] needs wild shape under official rules (EitR lets it work with the transmutation school\'s change shape).'],
        ['Transformation makes a wizard a fighter who still casts', 'You cannot cast spells while [[Transformation]] lasts. Buff first, then transform.'],
        ['Polymorph effects stack', 'Only one polymorph spell at a time; a new one ends the old one. Size bonuses from enlarge person do not stack with a form\'s size change.'],
    ], [0.36, 0.64], small=False)


def gambit(g, ask):
    c = g.chapter('Gambit House Rules for a Wizard', 'Only for the Gambit campaign; every line is a HOUSE RULE', key='gambit')
    c.callout('house', 'House rules (Gambit only)',
              'These come from the Gambit home rules (Discord). They apply only to Gambit characters, never to the main ratings.')
    c.table(['House rule', 'What it means for a wizard'], [
        ['Hero points, background skills, race points capped at 25', 'The level-12 standard already uses 25 RP. Background skills give you extra ranks for Knowledge and Craft skills a wizard loves.'],
        ['**The Elephant in the Room is in use**', 'At the Gambit table, read every teal EitR line as the live rating. The Elephant in the Room chapter lists what changes.'],
        ['Third-party material is banned until asked', 'EitR is the exception (it is listed as in use).'],
        ['Firearms are simple weapons and cost a tenth', 'Huge for the Spellslinger sniper ([[bp:The Invisible Spell Sniper (Spellslinger)]]): cheap guns, and a non-Spellslinger can use one without a feat. Only firearms up to advanced.'],
        ['An extra spell known per level', 'Written for spontaneous casters. For a wizard it may mean one extra free spellbook spell per level: ask your GM.'],
        ['Any favored class bonus, regardless of race, "within reason"', 'Pick the best wizard favored class bonus for your build.'],
        ['HP on level-up: average rounded up after 1st', 'The sample builds show this as the HOUSE RULE value beside the RAW number.'],
        ['Caster tools (#caster-tools)', 'Gambit-only implements such as **Puppet hands** (cast touch spells through 15 to 30 ft. arms) and **Rendering Diagnosis** (bleed). Weapon talents and caster tools cannot be combined. Read the full text in the home rules before you build around one.'],
    ], [0.36, 0.64], small=False)


def eitr(g):
    c = g.chapter('The Elephant in the Room', 'THIRD-PARTY · optional feat rework: what changes for a wizard, and what in this tome depends on it', key='the-elephant-in-the-room')
    c.callout('eitr', 'THIRD-PARTY · off by default',
              '**The Elephant in the Room: Feat Taxes in MathFinder** (Mammoth Island, 2021) is a third-party rework of the Core Rulebook feat tree. It is not official '
              'content and is OFF unless your GM uses it (it is ON at the Gambit table). A pure-casting wizard is the class it touches least: the spellcasting '
              'feats keep their Core prerequisites. The melee, ray and gish Build Paths change the most.')
    c.table(['EitR change', 'What it does', 'Effect on a wizard', 'Where in EitR'], [
        ['Elemental Spell', 'Changes energy type with no level increase.', 'An evoker swaps energy types for free; drop the Admixture school\'s main reason or keep both.', 'Ch. 1; App. I'],
        ['Elemental Focus feats', 'Elemental Focus and Greater Elemental Focus join the Core tree.', 'Same as the official feats for a blaster.', 'App. I'],
        ['Natural Spell', 'Works with the wizard\'s change shape (transmutation school).', 'A transmuter or shapechange-school wizard with Wis 13 can cast in change shape forms.', 'App. I, Table 2-2'],
        ['Greater Shield Focus', 'Its AC bonus applies against rays and ranged touch attacks.', 'Shield users shrug off rays: prefer save spells against them.', 'App. I, Table 2-2'],
        ['Power Attack, Deadly Aim, Combat Expertise', 'Removed; the free Risky Strike and Defensive Stance options replace them (BAB +1).', 'Melee wizards get Power Attack\'s effect free. Risky Strike never adds to touch attacks or rays.', 'App. II'],
        ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A ray wizard takes Precise Shot first.', 'Ch. 1 feat table'],
        ['Martial Weapon Proficiency, Weapon Finesse', 'Removed. Weapon Proficiency picks a whole weapon group; finesse weapons always use Dex.', 'The weapon gish needs one feat for a whole group, and a Dex gish needs no Finesse.', 'Ch. 1; App. II'],
        ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for the melee paths.', 'Ch. 1'],
        ['Light Armor Proficiency', 'Free for every class except monks, sorcerers and wizards.', 'No change: Arcane Armor Training still needs the proficiency feat.', 'Ch. 1'],
    ], [0.2, 0.27, 0.38, 0.15])
    c.h('What in this tome depends on EitR')
    c.p('Every entry, Build Path and plan whose rating or advice changes with EitR on. Nothing else in the tome changes.', 'small')
    c.auto('eitr_table')


def ask_gm(g):
    c = g.chapter('Ask Your GM', 'Rulings to settle before the campaign starts', key='ask-your-gm')
    c.p('Each entry that depends on one of these carries an ASK YOUR GM tag that links here; the list under each item links back.', 'small')
    c.auto('ask_list')


def sources(g):
    c = g.chapter('Sources and Method', 'Where every rating and rule came from', key='sources')
    c.bullets([
        '**Rules text** comes from the reference files (builder-ref, generated from the Markdown masters in Reference files). Every rated name was checked '
        'against it by the build; the Index gives each entry\'s file and lines.',
        '**Ratings** are this tome\'s own. Community ratings in grey are from Iluzry\'s and Professor Q\'s wizard guides (fan opinions). No RPGBOT text or ratings appear anywhere.',
        '**Build Paths** were checked against the reference files for every feat, spell, item and archetype they name. Ideas drew on the community guides in the '
        'reference library (The Muscle Wizard, the Spellslinger guide, the polymorph guides, the siege caster guide); the rules are from the reference files.',
        '**The Elephant in the Room** content comes from the EitR PDF in Reference files and is labelled THIRD-PARTY wherever it appears.',
        '**Gambit house rules** come from Gambit-Home-Rules.pdf and are labelled HOUSE RULE.',
        '**Wealth by level** (108,000 gp at 12th, 880,000 gp at 20th) is the project standard; the table itself is not in the reference files.',
        '**Made by** the shared class guide generator (source\\class-guides\\), from classes\\wizard\\. Rebuild with build_guide.py.',
    ])


def index(g):
    c = g.chapter('Index', 'Every rated entry with its page and reference citation', key='index')
    c.auto('index')
