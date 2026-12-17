"""Min-Max Tome: skill checks."""
from . import src

SKILL_ROWS = '''
base | Ranks | up to your level | One rank per level per skill, at most your character level | get=skill ranks; lasts=permanent
- | Class skill | +3 | Once you have at least 1 rank in a class skill. A trait can make any skill a class skill | get=class or trait; lasts=permanent
ability | The key ability | — | Raise the score: see [[ch:abilities]]. Armor check penalty applies to Str and Dex skills | get=—; lasts=—
competence | Skill items | +5 / +10 | 100 gp × bonus²: +5 for 2,500 gp, +10 for 10,000. Most skills have a +5 item in some slot (list below) | get=2.5k (+5), 10k (+10); lasts=worn
- | Inspire competence (bard) | +2 to +6 | One ally, one skill; +1 per 4 levels after 3rd | get=bard 3rd; lasts=performance
- | [[Guidance]] | +1 | One roll; a 0-level spell
- | [[Elixir of Hiding]] | +10 Stealth | One hour, 250 gp. Elixirs rent a +10 for a scene
- | [[Pale Green Prism (Normal) Ioun Stone]] | +1 | Every skill at once
circumstance | [[Masterwork Tool]] | +2 | 50 gp: thieves\' tools, a climber\'s kit, an artisan\'s tools. Stacks with other circumstance bonuses from different sources
- | Aid another | +2 | Each ally who beats DC 10 adds +2; several helpers stack | get=an ally\'s action; lasts=one check
morale | [[Heroism]] | +2 | Every skill, 10 min/lvl; [[Heroism, Greater]] +4
- | [[Good Hope]] | +2 | Every skill
luck | [[Stone of Good Luck (Luckstone)]] | +1 | Every skill, and ability checks
- | [[Prayer]] | +1 | Every skill, 1 rd/lvl
racial | Race traits | +2 typical | Keen senses (Perception), stonecunning, and dozens of alternates | get=race; lasts=always
trait | Skill traits | +1 and class skill | Most skill traits make the skill a class skill too: in effect +4 at 1 rank | get=trait; lasts=always
feat | [[Skill Focus]] | +3 / +6 | +6 at 10 ranks. The biggest untyped skill bonus
- | Two-skill feats | +2 / +4 each | [[Alertness]], [[Deceitful]], [[Persuasive]], [[Stealthy]], [[Magical Aptitude]] and their siblings: +4 at 10 ranks | get=feat; lasts=always
untyped | [[Glibness]] | +20 Bluff | Against lie detection too; 10 min/lvl
size | Size (Stealth and Fly) | +4 Small, –4 Large | Stealth: Small +4, Tiny +8; Fly is half that (Small +2, Large –2). Intimidate: +4 against smaller creatures, –4 against larger | get=race or spell; lasts=—
other | Take 10 and take 20 | +10 / +20 on the die | Take 10 when not threatened or distracted; take 20 with time and no penalty for failure. Turns a static bonus into certain success | get=anyone; lasts=—
'''

ITEMS = [
    ['Acrobatics (Dex)', '[[Boots of Elvenkind]] +5 (feet, 2,500 gp); [[Boots of Striding and Springing]] +5 to jump', '[[Elixir of Tumbling]] +10 (250 gp); [[Jump]] +10/+20/+30 enhancement to jump', '[[Acrobatic]]', 'Speed adds to jumps; armor check penalty'],
    ['Appraise (Int)', '[[Pendant of the Souk]] +5 (neck, 4,000 gp)', '—', '—', 'Rarely worth ranks; detect magic and identify do the job'],
    ['Bluff (Cha)', '[[Badge of Veiled Authority]] +5 (slotless, 3,500 gp, while active)', '[[Glibness]] +20 to lie; [[Circlet of Persuasion]] +3', '[[Deceitful]]', 'Feint uses Bluff: the combat use'],
    ['Climb (Str)', '[[Ring of Climbing]] +5 (2,500 gp)', '[[Spider Climb]]: climb speed and +8 racial', '[[Athletic]]', 'A climb speed gives +8 racial and take 10 always'],
    ['Craft (Int)', 'A [[Masterwork Tool|masterwork tool]] +2 circumstance (50 gp)', 'Inspire competence; [[Cooperative Crafting]] +2', '[[Master Craftsman]], [[Prodigy]]', 'See [[ch:crafting]]'],
    ['Diplomacy (Cha)', '[[Living Garments]] +5 (body, 5,000 gp)', '[[Honeyed Tongue]] +5 to gather information; [[Circlet of Persuasion]] +3', '[[Persuasive]]', 'Take 20 is not allowed: it is a failure-has-consequences skill'],
    ['Disable Device (Dex)', '[[Goggles of Minute Seeing]] +5 (eyes, 2,500 gp)', '[[Masterwork Tool|masterwork thieves\' tools]] +2 circumstance; [[Vest of Escape]] +4', '[[Deft Hands]]', 'Trapfinding adds half level to find and disarm traps'],
    ['Disguise (Cha)', '[[Hat of Disguise]] (disguise self at will: +10, 1,800 gp)', '[[Disguise Self]] +10', '[[Deceitful]]', 'Magic disguises still need the check to pass as someone specific'],
    ['Escape Artist (Dex)', '[[Vest of Escape]] +6 (chest, 5,200 gp); [[Slick]] armor +5', '[[Slick, Improved]] +10, [[Slick, Greater]] +15 armor', '[[Stealthy]]', 'Against grapples, [[Freedom of Movement]] skips the check'],
    ['Fly (Dex)', '[[Winged Boots]] +4 while flying', '[[Fly]] adds half caster level', '[[Acrobatic]]', 'Good or perfect maneuverability adds +4 or +8; size modifier: Small +2, Large –2'],
    ['Handle Animal (Cha)', '[[Turquoise Sphere (Normal) Ioun Stone]] resonance +2', '—', '[[Animal Affinity]]', 'Druids and rangers get +4 with their companion'],
    ['Heal (Wis)', '[[Healer\'s Gloves]] +5 (hands, 2,500 gp)', 'A healer\'s kit +2 circumstance', '[[Self-Sufficient]]', 'Treat deadly wounds and long-term care stretch healing'],
    ['Intimidate (Cha)', '[[Maiden\'s Helm]] +5 (head, 3,500 gp)', '+4 against smaller creatures, –4 against larger', '[[Persuasive]]', 'Demoralize (shaken) is the combat use; Str instead of Cha with some traits and feats'],
    ['Knowledge (Int)', '[[Scholar\'s Ring]] +5 to history only', '[[Heightened Awareness]] +2 competence to all Knowledge', '[[Skill Focus]]', 'Bardic knowledge adds half level to every Knowledge'],
    ['Linguistics (Int)', '—', '[[Tongues]] makes it moot', '—', 'One language per rank'],
    ['Perception (Wis)', '[[Eyes of the Eagle]] +5 (eyes, 2,500 gp); [[Lenses of Detection]] +5', '[[Acute Senses]] +10/+20/+30 enhancement; [[Perceive Cues]] +5 competence; [[Elixir of Vision]] +10', '[[Alertness]]', 'Keen senses +2 racial; the most-rolled skill'],
    ['Perform (Cha)', '[[Festival Garment]] +5 dance at a festival', 'Masterwork instrument +2 circumstance', '[[Skill Focus]]', 'Versatile performance turns ranks into Bluff, Diplomacy and more'],
    ['Ride (Dex)', '[[Turquoise Sphere (Normal) Ioun Stone]] +5 (6,000 gp)', 'Military saddle +2 circumstance to stay in the saddle', '[[Animal Affinity]]', 'Mounted combat lives on Ride'],
    ['Sense Motive (Wis)', '[[Inquisitor\'s Monocle]] +5 (eyes, 6,800 gp)', '[[Perceive Cues]] +5 competence', '[[Alertness]]', 'Inquisitors add half their level (stern gaze)'],
    ['Sleight of Hand (Dex)', '[[Silent Blade Vest]] +5 (chest, 4,300 gp)', '—', '[[Deft Hands]]', '—'],
    ['Spellcraft (Int)', '[[Armillary Amulet]] +5 (neck, 2,500 gp)', '[[Identify]] +10 enhancement to identify items', '[[Magical Aptitude]]', 'Also the crafting check for most magic items'],
    ['Stealth (Dex)', '[[Cloak of Elvenkind]] +5 (shoulders, 2,500 gp); [[Shadow]] armor +5', '[[Elixir of Hiding]] +10; [[Invisibility]] +20 moving, +40 still', '[[Stealthy]]', 'Size: Small +4, Tiny +8'],
    ['Survival (Wis)', '[[Lenses of Detection]] +5 to track', '—', '[[Self-Sufficient]]', 'Rangers add favored terrain and favored enemy bonuses'],
    ['Swim (Str)', '[[Ring of Swimming]] +5 (2,500 gp)', '[[Elixir of Swimming]] +10 (250 gp)', '[[Athletic]]', 'A swim speed gives +8 racial and take 10 always'],
    ['Use Magic Device (Cha)', 'A headband of alluring charisma', '[[Circlet of Persuasion]] +3', '[[Magical Aptitude]]', 'Any trait that makes it a class skill is +3 at 1 rank; you can never take 10 or 20'],
]

def skills(g, ask):
    c = g.chapter('Skill Checks', 'The most stackable number in the game, with no natural 1', key='skills')
    c.p('**Skill check = ranks + 3 (class skill with 1+ rank) + ability + bonuses – armor check penalty.** Skills have no natural 1 or natural 20, '
        'so a skill bonus never stops paying until you succeed on any roll, and taking 10 turns a big bonus into automatic success. Competence '
        'items are the cheapest permanent bonus in the whole pricing table (100 gp × bonus²), so a skill monkey can reach +30 by 10th level.', 'body')
    src.table(c, g._ref, SKILL_ROWS, 'Skill checks', g=g)
    c.h('Skill by skill')
    c.table(['Skill (ability)', 'Permanent item', 'Rent it (buffs, elixirs, gear)', 'Feat', 'Notes'], ITEMS, [0.14, 0.27, 0.27, 0.12, 0.20],
            title='Table: every skill, its item, buff and feat')
    c.callout('tip', 'A Perception stack at 10th level',
              '10 ranks + 3 class skill + Wis 16 (+3) + [[Eyes of the Eagle]] (+5 competence) + keen senses (+2 racial) + [[Skill Focus]] (+6) + '
              '[[Alertness]] (+4) + luckstone (+1 luck) + [[Heroism]] (+2 morale): **+36** all day. Before a dungeon, [[Acute Senses]] from a '
              '10th-level caster adds **+20 enhancement**, a type nothing else here uses: **+56**, 21 more than the median CR 20 '
              'creature\'s own Perception. Taking 10, nothing the rules let you notice gets past you.')
    c.rated('feat', '''
4 | Skill Focus | +3, then +6 at 10 ranks: the single biggest permanent skill bonus | lvl=1
3 | Alertness | +2/+4 Perception and Sense Motive | lvl=1
3 | Magical Aptitude | +2/+4 Spellcraft and Use Magic Device | lvl=1
''')
    c.rated('item', '''
5 | Eyes of the Eagle | +5 Perception for 2,500 gp: the most-rolled skill in the game
4 | Circlet of Persuasion | +3 on every Cha-based check (Bluff, Diplomacy, Intimidate, Use Magic Device) for 4,500 gp
4 | Cloak of Elvenkind | +5 Stealth for 2,500 gp; competes with a cloak of resistance for the slot
3 | Masterwork Tool | +2 circumstance for 50 gp: the cheapest +2 in the game
''')
    c.rated('spell', '''
4 | Glibness | +20 on Bluff to lie, for 10 minutes per level | lvl=7
3 | Guidance | +1 competence on one roll: a free 0-level top-up | lvl=1
''')
