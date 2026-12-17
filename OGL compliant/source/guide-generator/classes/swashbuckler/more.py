"""Swashbuckler tome: multiclassing and prestige classes, gear and magic items.

Prestige class requirements and level features were read from each class's table and text in builder-ref (bq.py class NAME --text).
Dip facts are from the class texts (Paladin divine grace, Rogue (Unchained) finesse training, Gunslinger grit, Cavalier Daring Champion).
Item notes are from the item texts in builder-ref.
"""


def multiclass(g, ask):
    c = g.chapter('Multiclassing and Prestige Classes', 'When to leave the swashbuckler class, and what it costs', key='multiclass')
    c.bottom('A swashbuckler loses a lot by leaving: precise strike, nimble, weapon training and the deed levels all follow swashbuckler level, and '
             'the 11th-level deeds (evasive) are a big step. Most builds should stay single-classed; the dips below each cost more than they look. The prestige '
             'class that fits is the [[Duelist]], entered at 7th; it trades your deed progression for parries, Int to AC and a second precise '
             'strike, so it suits an Int-heavy swashbuckler more than the default build.')
    c.rated('multiclass', f'''
3 | Paladin 2 | Divine grace adds your Cha bonus to every save all day, plus lay on hands and smite evil. But by the official FAQ on ability bonuses, divine grace counts as your Charisma bonus, and charmed life also adds your Cha modifier, so the two don\'t stack on one save: charmed life becomes nearly useless. Lawful good only. | ref=no
3 | Fighter 1 to 2 | Two more combat feats at once, and heavy armor proficiency you won\'t wear. Swashbuckler levels count as fighter levels for combat feat prerequisites, so the two add up (Weapon Specialization still comes at character level 4). | ref=no
3 | Gunslinger 1 | Grit and panache share one pool, so the gunslinger\'s 1st-level deeds (deadeye, gunslinger\'s dodge, quick clear) cost the same points. Good Fortitude at 1st and a firearm. For a pistol-and-rapier character. | ref=no
3 | Rogue (Unchained) 3 | Finesse training gives Dex to damage with one weapon type at 3rd (no feat), plus 2d6 sneak attack and trapfinding. Expensive: three levels of deeds. | ref=no
2 | Oracle or Sorcerer 1 | Cha casting: [[Shield]] from a wand is cheaper, but a 1st-level spell list and a Cha-based class skill or two. Opens prestige classes that want spells. | ref=no
2 | Cavalier (Daring Champion) | The Daring Champion archetype gets panache and three deeds at 4th; its panache pools with yours. Taking cavalier levels for it is slow, but an order\'s challenge adds damage. | ref=no
1 | Any other dip | Every level elsewhere delays precise strike damage, nimble, charmed life and the next deeds. | ref=no
''', title='Short dips')
    c.rated('dipin', '''
4 | Swashbuckler 1 | Panache, three 1st-level deeds (opportune parry and riposte is the prize), swashbuckler finesse and its Cha-for-Int rule, d10 and good Reflex. For a Dex fighter, slayer or paladin. | ref=no
4 | Swashbuckler 3 | Adds charmed life (Cha to three saves a day) and precise strike (+3 damage now, but it adds only swashbuckler level). | ref=no
3 | Swashbuckler 4 | A bonus combat feat, and swashbuckler levels count as fighter levels for combat feats. | ref=no
2 | Swashbuckler 5 | Weapon training +1 and Improved Critical with light or one-handed piercing weapons. By now, stay. | ref=no
''', title='Swashbuckler as a dip for other classes')
    c.p('Amateur Swashbuckler is the reverse direction: another class buys 1 panache and one 1st-level deed with a feat. A character with any '
        'level in a panache class can\'t take it, and trades it for Extra Panache on taking swashbuckler levels.', 'small')
    c.page_break()
    c.rated('prestige', f'''
4 | Duelist | d10, full BAB, good Reflex. Canny defense (Int to AC, up to duelist level) in light armor without a shield (a buckler is a shield, so drop it), its own precise strike (+duelist level), parry and riposte from a full attack, +2/+4 initiative, Combat Reflexes free, crippling critical at 10th. Needs BAB +6, Acrobatics and Perform 2 ranks, [[Dodge]], [[Mobility]] and Weapon Finesse (swashbuckler finesse counts). Entry at swashbuckler 6. Whether the two precise strikes stack is not stated in the reference files: ASK YOUR GM. | ask={ask["prestige"]}
3 | Hidden Dueling School Swordlord | d10, full BAB, good Reflex. Deft strike (Dex to damage with a Hidden Dueling School dueling sword, even two-handed), Quick Draw or Hidden Dueling School Dueling Mastery free, defensive parry, demoralize after crits, a chance to turn crits into normal hits. Needs [[Dazzling Display]], Exotic Weapon Proficiency (Hidden Dueling School dueling sword), Weapon Finesse, Weapon Focus (Hidden Dueling School dueling sword) and Acrobatics 3, Intimidate 5, Knowledge (nobility) 3 and Sense Motive 3 ranks. A [[Hidden South Lands Bravo]] has most of it by 5th. | ask={ask["ap"]}
3 | Shadowdancer | 3/4 BAB, good Reflex. Hide in plain sight, evasion and uncanny dodge, a shadow companion and shadow jump. Needs Stealth 5 ranks, Perform (dance) 2 ranks, [[Combat Reflexes]], [[Dodge]] and [[Mobility]]. You already get evasion at 11th; you lose full BAB. |
2 | Student of War | d10, full BAB, good Will. Know your enemy (a bonus to attack and AC after a Knowledge check), combat feats, anticipate. Needs BAB +5, [[Combat Expertise]] (Cha counts for its Int 13), [[Dodge]], Skill Focus in a Knowledge skill and two Knowledge skills at 4 ranks. Knowledge is not on your class list. |
2 | Pit Fighter | d10, full BAB, good Fortitude. Showmanship and arena weapon expertise. Needs [[Dazzling Display]], Intimidate 5 ranks, Perform (act, comedy or dance) 3 ranks, and orc ferocity (a half-orc) or rage. Nonlawful. |
2 | Hidden Republic Agent | Full BAB, good Fortitude. Bonuses against slavers, luck of the eagle and support abilities. Needs a good alignment, [[Iron Will]], Diplomacy and Sense Motive 5 ranks, Knowledge (history) and (local) 2 ranks, and an invitation from the Hidden Eagle Order. | ask={ask["ap"]}
1 | Hidden Middle Sea Pirate | 3/4 BAB and sneak attack; the Shackles Pirate is similar but needs 8 ranks in four skills and sneak attack +2d6. Skill-heavy pirate classes; a [[Shackles Corsair]] fits the story better. Nonlawful. | ask={ask["ap"]}
''', title='Prestige classes')
    c.p('Requirements and level features above are from each prestige class\'s rules text and table in the reference files. Prestige class '
        'levels don\'t advance panache, deeds, precise strike, nimble or weapon training unless the class says so. Each prestige class may also '
        'have its own short guide in this project.', 'small')


def gear(g, ref, ask):
    c = g.chapter('Gear and Magic Items', 'What to buy, by level', key='gear')
    c.bottom('A rapier (or your chosen blade), a chain shirt, a buckler and a [[Plume of Panache]] at 1st to 3rd. Then a +1 weapon, a [[Mithral]] '
             'chain shirt, a [[Cloak of Resistance]] and a [[Belt of Incredible Dexterity]]. A [[Headband of Alluring Charisma]] raises your '
             'panache pool, charmed life and its cap. The [[Agile]] ability gives Dex to damage without a feat.')
    c.table(['Levels', 'Buy or craft first'], [
        ['1 to 3', 'A rapier or your chosen weapon, a chain shirt, a buckler, a [[Plume of Panache]] (1,000 gp) once you can afford it, potions of '
                   'cure light wounds.'],
        ['4 to 6', 'A +1 weapon, a [[Mithral]] chain shirt, [[Cloak of Resistance]] +1, a [[Swordmaster\'s Flair]] in the off hand.'],
        ['7 to 9', '[[Belt of Incredible Dexterity]] +2, [[Headband of Alluring Charisma]] +2, [[Ring of Protection]] +1, [[Amulet of Natural '
                   'Armor]] +1, an [[Agile]] weapon if you have no Grace feat.'],
        ['10 to 12', '[[Boots of Speed]], [[Winged Boots]], [[Keen]] is wasted (weapon training gives Improved Critical, and they don\'t stack).'],
        ['13 and up', '[[Belt of Physical Perfection]], [[Ring of Freedom of Movement]], [[Dueling]] on your weapon, a +5 total weapon.'],
    ], [0.15, 0.85], small=False)
    armor_table(c, ref)
    c.rated('item', f'''
5 | Belt of Incredible Dexterity | +2 to +6 Dex: attack, damage with a Grace feat, AC, Reflex and initiative. |
5 | Cloak of Resistance | +1 to +5 on all saves, including your weak Fort and Will. |
4 | Headband of Alluring Charisma | +2 to +6 Cha: more panache, a higher cap, a bigger charmed life bonus and better social skills. |
4 | Plume of Panache | 1,000 gp, head slot: once a day, 1 free panache point for a deed. The cheapest panache in the game. |
4 | Mithral | Lighter armor: a mithral chain shirt has a higher maximum Dex bonus and keeps you in light armor for nimble. |
4 | Agile | A +1 equivalent weapon ability: with Weapon Finesse (swashbuckler finesse counts), Dex to damage with that weapon. Frees the feat a Grace would cost, or covers a weapon no Grace feat names. |
4 | Boots of Speed | Haste for up to 10 rounds a day: an extra attack in a full attack, each with precise strike. |
4 | Ring of Protection | Deflection AC; your armor is light. |
3 | Swordmaster's Flair | Tokens held in the off hand; each grants an ability for 1 panache (the blue scarf adds 5 ft. of reach for 1 minute). The FAQ counts carrying one as a free hand. |
3 | Amulet of Natural Armor | Natural armor AC. |
3 | Swashbuckler's Rapier | A +1 rapier; 1 panache as a swift action gives it bane against one humanoid subtype for 1 round. Good value at 7,320 gp. |
3 | Dueling | +14,000 gp: +4 initiative with the weapon drawn, +2 on disarm and feint. Expensive for what it gives. |
3 | Ring of Freedom of Movement | Immune to grapples and paralysis; a light-armored duelist hates being grappled. |
3 | Winged Boots | Fly on command: reach flying foes. |
2 | Gloves of Dueling | +4 CMD against disarm and sunder. Its +2 to weapon training is for the fighter\'s feature; the reference files don\'t say whether swashbuckler weapon training counts, so it is a GM call. |
2 | Buckler | +1 shield AC that leaves the hand free enough for precise strike. With Fencing Grace see [[ch:feats]]. |
1 | Keen | Doesn\'t stack with the Improved Critical that weapon training gives. Skip it. |
''')


def armor_table(c, ref):
    """Light armor and bucklers from the equipment records: nimble works in light armor (or mithral one category lighter, by the FAQ)."""
    rows = []
    for r in ref.records('equipment'):
        if r.get('grp') == 'armor-light' or r['n'] == 'Buckler':
            md = r.get('maxdex') or '—'
            rows.append([r['n'], r.get('ac', ''), md, (r.get('acp') or '0').replace('-', '–'), r.get('cost', ''), r.get('wt', '')])
    rows.sort(key=lambda x: (-int(x[1].strip('+') or 0), x[0]))
    c.h('Light armor')
    c.p(f'All {len(rows) - 1} light armors in the reference files and the buckler. Nimble needs light or no armor; a mithral breastplate also '
        'qualifies (official FAQ). Pick the highest armor bonus whose maximum Dex fits your Dex modifier, or buy mithral to raise it by 2.', 'small')
    c.table(['Armor', 'AC', 'Max Dex', 'ACP', 'Cost', 'Weight'], rows, [0.34, 0.1, 0.12, 0.1, 0.17, 0.17], small=True)
