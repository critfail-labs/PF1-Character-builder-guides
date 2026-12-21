"""Swashbuckler tome: how to use, at a glance, abilities/races/traits, class features, panache, precise strike weapons, capstones.

Class features, favored class bonuses and capstones are from the swashbuckler class text in builder-ref (bq.py get swashbuckler --type
class --text). Race scores are from the race records in builder-ref. Weapon facts are from data/equipment.json. Every array below was
checked against the 25-point cost table (tools/tools_pointbuy.py).
"""
from guidegen import chapters


def how_to_use(g):
    chapters.how_to_use(
        g,
        'A swashbuckler is the fighter\'s Dexterity cousin: full BAB, d10 Hit Die, good Reflex, five bonus combat feats and fighter-level feat '
        'prerequisites, plus a pool of panache that pays for deeds. The class does one thing very well: it stabs one foe hard with a light or '
        'one-handed piercing weapon (precise strike adds your whole level to damage) and turns enemy attacks aside (opportune parry and riposte). '
        'This tome is meant to be the one book you need: every class feature and capstone, all 23 deeds and the 4 dares, every archetype, the '
        'panache feats and the Dexterity-to-damage feats, feat plans to 20th, multiclassing and prestige classes, gear and fifteen Build Paths, '
        'from the classic rapier duelist to a dagger-thrower, a whip-wielding avenger and a teamwork captain.',
        'is the earliest swashbuckler level at which a single-classed swashbuckler can take the option. Swashbuckler levels count as fighter '
        'levels for combat feat prerequisites, so Weapon Specialization is open at 4th. For a deed, Lvl is the level the deed comes online.')


def glance(g):
    c = g.chapter('The Swashbuckler at a Glance', 'Who should play one, how a swashbuckler wins fights, and which style to pick', key='glance')
    c.table(['Hit Die', 'BAB', 'Good saves', 'Skills', 'Spells', 'Key ability'],
            [['d10', 'Full', 'Ref', '4 + Int', 'None', 'Dex, then Cha']], [1 / 6] * 6, small=False)
    c.table(['', 'In short'], [
        ['**Role**', 'A single-target striker and duelist. You lock down one enemy, parry its attacks and riposte, and add your level to every '
                     'hit. Outside combat you are a decent face (Bluff, Diplomacy, Intimidate, Sense Motive) and an acrobat.'],
        ['**Chassis**', 'd10 Hit Die, full BAB, good Reflex, 4 + Int skills. Proficient with simple and martial weapons, light armor and '
                        'bucklers. Swashbuckler finesse is Weapon Finesse with light or one-handed piercing weapons, and Cha replaces Int as a '
                        'combat feat prerequisite.'],
        ['**Key abilities**', 'Dexterity for attack, AC and Reflex. Charisma sets your panache pool and charmed life. Constitution for hit '
                              'points: you will be in melee. Strength and Intelligence can be 10.'],
        ['**Strengths**', 'Precise strike adds your swashbuckler level to damage from 3rd. Opportune parry and riposte negates a hit and strikes '
                          'back. Charmed life adds Cha to saves several times a day. Nimble and swashbuckler weapon training (with free Improved '
                          'Critical) climb all game. Evasion and uncanny dodge from 11th.'],
        ['**Weaknesses**', 'Weak Fortitude and Will (charmed life helps). One weapon type: light or one-handed piercing, unless a feat or '
                           'archetype widens it. Dex to damage costs a feat ([[Fencing Grace]] or [[Slashing Grace]]). Precise strike fails '
                           'against creatures immune to sneak attacks (oozes, elementals and incorporeal creatures such as ghosts). Panache runs dry if you '
                           'never crit or kill.'],
    ], [0.16, 0.84], small=False)
    c.h('Roles, ranked')
    c.p('What a swashbuckler does well, from strongest to weakest at a typical table. Every role has a Build Path in [[ch:build-paths]].', 'small')
    c.rated('role', '''
5 | One-on-one duelist | A rapier, [[Fencing Grace]] and precise strike: the most reliable single-target damage the class has, with parry and riposte to blunt the enemy's best attack. | ref=no
4 | Defender of a caster | Stand next to the wizard, parry what reaches you, and punish whoever closes. [[Combat Reflexes]] gives you more parries a round. | ref=no
4 | Mobile skirmisher | [[Dodge]], [[Mobility]] and [[Spring Attack]], nimble and swashbuckler's grace: in and out of the fray, hard to pin down. | ref=no
3 | Face and social fencer | Cha, Bluff, Diplomacy, Intimidate and Sense Motive are class skills; the Noble Fencer adds a d6 to social checks. | ref=no
3 | Thrown or ranged blade | The Flying Blade throws daggers or starknives with precise strike out to 60 ft.; the Arrow Champion adds a bow. | ref=no
3 | Team captain | The Guiding Blade shares teamwork feats and charmed life with allies. Less personal damage. | ref=no
2 | Two-weapon fighter | Precise strike is off whenever you attack with an off-hand weapon. Only the Picaroon (rapier and pistol) makes two weapons work. | ref=no
''')
    c.h('A typical day')
    c.table(['When', 'What to do'], [
        ['Before the fight', 'Know your panache: you start each day with Cha modifier points. Keep 1 point in reserve, since many deeds (precise '
                             'strike, swashbuckler initiative, evasive) work only while you have at least 1.'],
        ['Round 1', 'Swashbuckler initiative (+2) lets you act early. Close in and attack, or ready yourself next to the ally you guard.'],
        ['Round 2+', 'Full attack with precise strike on every hit. Spend panache on opportune parry and riposte when a big hit comes your way, '
                     'and win it back with critical hits (weapon training gives Improved Critical) and killing blows.'],
        ['After the fight', 'Charmed life uses come back each day; panache comes back on crits and kills. A [[Plume of Panache]] gives a free '
                            'point once a day.'],
    ], [0.2, 0.8], small=False)
    c.h('Find your build path')
    chapters.path_list_intro(g, c)


def abilities(g, ref, ask):
    c = g.chapter('Ability Scores, Races and Traits', 'Dexterity first, then Charisma and Constitution', key='abilities')
    c.bottom('Dexterity 17 or 18 before race, Constitution 14, Charisma 14 (panache 2 at 1st, rising with a headband). Strength 10 and Intelligence '
             '10 are fine; Wisdom 10 to 12 for Perception and your weak Will save. An Inspired Blade wants Intelligence too.')
    c.table(['Rating', 'Ability', 'Why'], [
        ['5', '**Dexterity**', 'Attack (swashbuckler finesse), AC, Reflex, initiative, Acrobatics, and damage with [[Fencing Grace]] or '
                               '[[Slashing Grace]]. Deadly stab and stunning stab DCs.'],
        ['4', '**Charisma**', 'Panache pool and its maximum, charmed life\'s bonus, dodging panache\'s AC bonus, Bluff, Diplomacy and Intimidate. '
                              'Also counts as Int 13 for [[Combat Expertise]] and the feint feats.'],
        ['4', '**Constitution**', 'Hit points and Fortitude, your weak save. You stand in melee in light armor.'],
        ['2', '**Wisdom**', 'Will and Perception. 10 to 12.'],
        ['2', '**Strength**', 'Damage until you get Dex to damage, carrying capacity, Climb and Swim. 10 is enough with a Dex-to-damage feat.'],
        ['1', '**Intelligence**', 'Skill ranks only (you already get 4 + Int). Cha replaces Int for combat feat prerequisites. The Inspired '
                                  'Blade adds Int to its panache pool.'],
    ], [0.08, 0.16, 0.76], small=False)
    c.table(['Array (25-point buy)', 'Str', 'Dex', 'Con', 'Int', 'Wis', 'Cha', 'Note'], [
        ['Rapier duelist', '10', '17', '14', '10', '12', '14', 'Dex 19 after a +2 race. Raise Dex at every increase.'],
        ['Panache-heavy', '10', '17', '14', '10', '10', '15', 'Cha 17 after a +2 race (kitsune, halfling).'],
        ['Inspired Blade', '10', '17', '12', '14', '10', '14', 'Int 16 after an elf\'s +2: panache 5 at 1st.'],
        ['Arrow Champion', '12', '17', '14', '10', '10', '14', 'Str 12 for a composite bow\'s strength rating.'],
        ['Strength swashbuckler', '17', '14', '14', '10', '10', '12', 'No Dex-to-damage feat needed; a rapier and Str 19 after race.'],
    ], [0.27, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.37], title='Sample arrays')
    c.h('Races')
    c.p('Favored class bonuses below are the swashbuckler entries in the class text. A race with no swashbuckler entry takes +1 hit point or +1 '
        'skill rank a level. A Small swashbuckler loses nothing important: precise strike adds the same damage at any size.', 'small')
    c.rated('race', f'''
5 | Human | A bonus feat at 1st (Weapon Focus and [[Fencing Grace]] together) and a flexible +2. Favored class: +1/4 panache point, so +5 at 20th. | abilities=+2 any
5 | Half-Elf | A flexible +2, Skill Focus and low-light vision. Favored class: +1/4 use of charmed life a day. | abilities=+2 any
4 | Kitsune | Dex and Cha, the two scores you want; Str penalty doesn't matter. Favored class: +1/4 panache point. | abilities=+2 Dex, +2 Cha, –2 Str; ask={ask["races"]}
4 | Halfling | Dex and Cha, Small (+1 attack and AC), luck on saves. Favored class: +1/4 use of charmed life. The [[Mouser]]'s race. | abilities=+2 Dex, +2 Cha, –2 Str
4 | Elf | Dex and Int, low-light vision. Favored class: +1/4 panache point. The [[Inspired Blade]]'s race. | abilities=+2 Dex, +2 Int, –2 Con
4 | Half-Orc | A flexible +2, darkvision, orc ferocity. Favored class: +1/3 on critical confirmations while using precise strike (max +5); doesn't stack with Critical Focus. | abilities=+2 any
4 | Catfolk | Dex and Cha. No swashbuckler favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Ifrit | Dex and Cha, fire resistance. The [[Whirling Dervish]]\'s flavour. No swashbuckler favored class entry. | abilities=+2 Dex, +2 Cha, –2 Wis
4 | Fetchling | Dex and Cha, darkvision and low-light vision. | abilities=+2 Dex, +2 Cha, –2 Wis
3 | Vishkanya | Dex and Cha, poison use. | abilities=+2 Dex, +2 Cha, –2 Wis; ask={ask["races"]}
3 | Drow | Dex and Cha, darkvision, spell resistance; Con penalty. | abilities=+2 Dex, +2 Cha, –2 Con
3 | Aasimar | Wis and Cha; Dex comes from the point buy. | abilities=+2 Wis, +2 Cha
3 | Tengu | Dex and Wis, swordtrained. Favored class: +1/2 on derring-do checks. The [[Courser]] is a tengu archetype. | abilities=+2 Dex, +2 Wis, –2 Con; ask={ask["races"]}
3 | Gnome | Con and Cha, Small. Favored class: +1/4 use of charmed life. Slow speed. | abilities=+2 Con, +2 Cha, –2 Str
3 | Hobgoblin | Dex and Con with no penalty, darkvision. | abilities=+2 Dex, +2 Con
3 | Grippli | Dex and Wis, Small. Favored class: +1/2 on derring-do checks. | abilities=+2 Dex, +2 Wis, –2 Str; ask={ask["races"]}
2 | Ratfolk | Dex and Int, Small. Favored class: +1/4 to the AC bonus from cover. | abilities=+2 Dex, +2 Int, –2 Str; ask={ask["races"]}
2 | Dwarf | Con and Wis, Cha penalty. Favored class: +1/4 level of precise strike with a light or heavy pick (or a battleaxe or handaxe with Slashing Grace). Slow speed. | abilities=+2 Con, +2 Wis, –2 Cha
''', extra='abilities')
    c.p(f'Races printed only in bestiaries or regional books (kitsune, vishkanya, tengu, grippli, ratfolk and others) are Ask Your GM '
        f'#{ask["races"]} at some tables. Speeds and racial traits are in each race record in the reference files.', 'small')
    race_table(c, ref, ask)
    c.h('Traits')
    c.rated('trait', '''
4 | Reactionary | +2 initiative, on top of swashbuckler initiative. |
4 | Indomitable Faith | +1 Will, your weak save. |
3 | Elven Reflexes | +2 initiative. Half-elf only. |
3 | Anatomist | +1 to confirm critical hits. Crits return panache, and weapon training gives Improved Critical. |
3 | Killer | Extra damage equal to your weapon\'s critical multiplier on a critical hit. |
3 | Fencer | +1 on attacks of opportunity with daggers, swords and similar blades: your parry roll is an attack of opportunity roll. |
3 | Resilient | +1 Fortitude, your other weak save. |
2 | Heirloom Weapon | A family weapon: proficiency with it, +1 on attacks of opportunity with it, or +2 on one maneuver with it. |
2 | Fate's Favored | Luck bonuses are 1 higher. Only worth it if your party or gear gives luck bonuses. |
2 | Dangerously Curious | +1 Use Magic Device, and it becomes a class skill. Wands of [[Cure Light Wounds]] and [[Shield]]. |
2 | Dueling Cloak Adept | +2 Bluff to feint with a Hidden Dueling School dueling sword while wearing a cloak. For a [[Hidden South Lands Bravo]]. |
''')
    c.p('Two traits at 1st level, from different categories: Reactionary, Anatomist, Killer and Fencer are Combat traits; Indomitable Faith is '
        'Faith.', 'small')


def class_features(g, ref, ask):
    c = g.chapter('Class Features and Capstones', 'd10 · full BAB · good Ref · 4 + Int skills · panache, deeds and four bonus feats',
                  key='class-features')
    c.bottom('Panache and deeds are the class (see [[ch:deeds]]). Precise strike at 3rd is your damage, opportune parry and riposte at 1st your '
             'defense. Swashbuckler finesse gives Weapon Finesse with light or one-handed piercing weapons, but not Dex to damage: take '
             '[[Fencing Grace]] (rapier) or [[Slashing Grace]] early. Charmed life covers your weak saves; nimble and weapon training grow all game.')
    c.rated('feature', '''
5 | Panache | A pool of Cha modifier points (minimum 1) each day, usually capped at Cha modifier. Regain 1 for a confirmed critical hit or a killing blow with a light or one-handed piercing melee weapon (not against helpless or unaware foes, or foes under half your character level in Hit Dice). Panache and grit share one pool. | lvl=1; db=Swashbuckler
5 | Deeds | Spend or hold panache for deeds: three at 1st and more at 3rd, 7th, 11th, 15th and 19th. See [[ch:deeds]]. | lvl=1; db=Swashbuckler
5 | Swashbuckler weapon training | 5th: +1 attack and damage with light or one-handed piercing melee weapons, and Improved Critical while wielding one. +1 more every 4 levels (+4 at 17th). More crits mean more panache. | lvl=5; db=Swashbuckler
4 | Swashbuckler finesse | Weapon Finesse with light or one-handed piercing melee weapons (counts as the feat for prerequisites), and Cha in place of Int for combat feat prerequisites. Dex to attack, not to damage. | lvl=1; db=Swashbuckler
4 | Charmed life | 2nd: three times a day, an immediate action before a save to add your Cha modifier to it. One more use at 6th and every 4 levels (7 at 18th). | lvl=2; db=Swashbuckler
4 | Bonus feats | A combat feat at 4th and every 4 levels. Swashbuckler levels count as fighter levels for combat feat prerequisites ([[Weapon Specialization]] at 4th). You can swap one bonus feat at each of those levels. | lvl=4; db=Swashbuckler
4 | Nimble | 3rd: +1 dodge AC in light or no armor, +1 more every 4 levels (+5 at 19th). Lost when you lose your Dex bonus. | lvl=3; db=Swashbuckler
4 | Swashbuckler weapon mastery | 20th: critical threats with light or one-handed piercing melee weapons auto-confirm, and their critical multiplier rises by 1. | lvl=20; db=Swashbuckler
2 | Weapon and armor proficiency | Simple and martial weapons, light armor and bucklers. A [[Mithral]] chain shirt and a buckler are your armor. | lvl=1; db=Swashbuckler
''')
    c.callout('tip', 'Panache in practice',
              'Panache usually can\'t go above your Cha modifier, so a full pool wastes the next crit or kill: spend freely when you are full. '
              'Several deeds (precise strike, swashbuckler initiative, kip-up, evasive, subtle blade) work only while you hold at least 1 point, '
              'so your last point is worth more than the others. [[Extra Panache]] raises both the pool and the cap by 2. Panache from a crit '
              'needs a real threat: no panache from helpless or unaware foes, or from foes with fewer Hit Dice than half your character level.')
    c.h('Precise strike: which weapons qualify')
    c.p('Panache, precise strike, weapon training and most deeds need a light or one-handed piercing melee weapon. Weapon data below is from the '
        'equipment records in the reference files (Medium damage). A weapon listed as piercing or slashing (dagger, wakizashi) can deal '
        'piercing damage; whether it counts as a piercing weapon for the class is not settled in the reference files (Ask Your GM '
        f'#{ask["ptype"]}), and most tables allow it. Slashing weapons count only through [[Slashing Grace]], [[Dervish Dance]] (scimitar) or an archetype.', 'small')
    c.table(['Weapon', 'Kind', 'Damage', 'Critical', 'Notes'], [
        ['[[Rapier]]', 'Martial, one-handed, P', '1d6', '18–20/x2', 'The default. [[Fencing Grace]] gives Dex to damage. With weapon training '
                                                                   '(Improved Critical) it threatens on 15–20.'],
        ['[[Short Sword]]', 'Martial, light, P', '1d6', '19–20/x2', 'Light: can be used while grappled, and with [[Piranha Strike]].'],
        ['[[Dagger]]', 'Simple, light, P or S', '1d4', '19–20/x2', 'Thrown 10 ft.; precise strike works on thrown attacks within 30 ft. The '
                                                                     '[[Flying Blade]]\'s weapon.'],
        ['[[Starknife]]', 'Martial, light, P', '1d4', 'x3', 'Thrown; [[Starry Grace]] gives Dex to damage. x3 critical.'],
        ['[[Sword Cane]]', 'Martial, one-handed, P', '1d6', 'x2', 'Concealed in a cane. For a [[Veiled Blade]].'],
        ['[[Dueling Dagger]]', 'Martial, light, P or S', '1d4', '19–20/x2', 'Thrown. See its text in the reference files.'],
        ['[[Heavy Pick]] / [[Light Pick]]', 'Martial, P', '1d6 / 1d4', 'x4', 'x4 critical; a dwarf\'s favored class bonus adds precise strike damage.'],
        ['[[Shortspear]] / [[Trident]]', 'One-handed, P', '1d6 / 1d8', 'x2', 'Thrown; the trident is the biggest die in the list.'],
        ['[[Estoc]]', 'Exotic, one-handed, P', '2d4', '18–20/x2', 'Needs Exotic Weapon Proficiency. The largest damage on a one-handed piercing '
                                                                  'blade, but [[Fencing Grace]] names the rapier only.'],
        ['[[Wakizashi]]', 'Exotic, light, P or S', '1d6', '18–20/x2', 'Exotic proficiency needed.'],
        ['Slashing blades', 'Martial or exotic, S', '1d6–1d8', 'varies', 'Longsword, scimitar, cutlass, Hidden Dueling School dueling sword, temple sword: only '
                                                                          'with [[Slashing Grace]] (or the archetype that names them).'],
    ], [0.2, 0.18, 0.1, 0.12, 0.4], small=True)
    c.callout('warn', 'Precise strike limits',
              'No attack with a weapon in your off hand and no shield other than a buckler while you use it. Creatures immune to sneak attacks are '
              'immune to the extra damage, and anything that protects against critical hits (fortification) protects against it too. It is '
              'precision damage, not multiplied on a critical hit. Thrown light or one-handed piercing weapons work within 30 ft. Spending 1 '
              'panache as a swift action doubles it on the next attack; no ability can lower that cost.')
    weapon_list(c, ref, ask)
    c.h('Level table (swashbuckler 1 to 20)')
    c.blocks.append(chapters.progression_table(ref, 'Swashbuckler', casting=False))
    c.p('Source: the swashbuckler class table in the reference files. "Deeds" at 1st, 3rd, 7th, 11th, 15th and 19th are listed in [[ch:deeds]].',
        'small')
    c.h('Capstones')
    c.p('Chronicle of Legends lets a 20th-level character take an alternate capstone in place of swashbuckler weapon mastery. A character who traded '
        'the capstone away through an archetype (the Flying Blade, Inspired Blade, Arrow Champion) can\'t take one.', 'small')
    c.rated('capstone', f'''
5 | Perfect Body, Flawless Mind | +8 to ability scores, split as you like: +4 Dex and +4 Cha is more attack, damage, AC, panache and charmed life. | lvl=20; db=Swashbuckler; src=Chronicle of Legends
4 | Swashbuckler weapon mastery (default) | Auto-confirmed criticals and a higher multiplier: with Improved Critical a rapier crits on 15–20 and every crit refills panache. | lvl=20; db=Swashbuckler
4 | Incredible Luck | Three more uses of charmed life a day, used as a free action even outside your turn. | lvl=20; db=Swashbuckler; src=Chronicle of Legends
4 | Old Dog, New Tricks | Four combat feats. The swashbuckler gets five bonus combat feats, so it qualifies. | lvl=20; db=Swashbuckler; src=Chronicle of Legends
4 | Won't Stay Dead | Once a week you survive being killed or removed from play. GM-driven. | lvl=20; db=Swashbuckler; src=Chronicle of Legends
3 | With This Sword | One item becomes a minor artifact with 100,000 gp of new powers, chosen with the GM. | lvl=20; db=Swashbuckler; src=Chronicle of Legends
2 | The Boss | Leadership with ten times the followers. | lvl=20; db=Swashbuckler; src=Chronicle of Legends; ask={ask["leadership"]}
''')


def weapon_list(c, ref, ask):
    """Every light or one-handed weapon with piercing among its damage types, from the equipment records (shields and armor left out)."""
    rows = []
    for r in ref.records('equipment'):
        if r.get('grp') not in ('weapons-simple', 'weapons-martial', 'weapons-exotic'):
            continue
        if r.get('cat') not in ('Light', 'One-Handed') or 'P' not in (r.get('type') or ''):
            continue
        if any(w in r['n'].lower() for w in ('shield', 'armor')):
            continue
        dmg = (r.get('dmg') or '').split(', ')[-1].replace(' (medium)', '')
        note = '; '.join(x for x in (('thrown ' + r['rng']) if r.get('rng') else '',
                                     (r.get('spec') or '') if (r.get('spec') or '') not in ('-', 'See text') else '') if x)
        rows.append([r['n'], r['grp'][8:].capitalize(), r['cat'].lower(), r.get('type', ''), dmg, (r.get('crit') or '').replace('-', '–'),
                     note or '—'])
    rows.sort(key=lambda x: (['Simple', 'Martial', 'Exotic'].index(x[1]), x[0].lower()))
    c.h('Every qualifying weapon')
    c.p(f'All {len(rows)} light or one-handed weapons in the reference files with piercing among their damage types (shields and armor '
        'spikes left out: a shield turns off precise strike). P or S and B and P weapons are Ask Your GM '
        f'#{ask["ptype"]}. Exotic weapons need Exotic Weapon Proficiency. Damage is for a Medium wielder.', 'small')
    c.table(['Weapon', 'Prof.', 'Size', 'Type', 'Dmg', 'Crit', 'Special'], rows,
            [0.25, 0.1, 0.12, 0.1, 0.1, 0.12, 0.21], small=True)


def race_table(c, ref, ask):
    """Every race in the reference files with a Dex or Cha bonus, or a swashbuckler favored class bonus."""
    rows = []
    for r in ref.core['races']:
        a = r.get('abil')
        if 'n' not in r or not isinstance(a, dict):
            continue
        fcb = [f for f in r.get('fcb') or [] if f[0] == 'Swashbuckler']
        if a.get('Dex', 0) <= 0 and a.get('Cha', 0) <= 0 and not fcb:
            continue
        mods = ', '.join(f'{v:+d} {k}'.replace('-', '–') for k, v in a.items())
        rows.append([r['n'], mods, r.get('size') or '—', f"{r['speed']} ft." if r.get('speed') else '—', 'yes' if fcb else '—'])
    rows.sort(key=lambda x: x[0])
    c.h('Every race with a Dex or Cha bonus')
    c.p(f'{len(rows)} races in the reference files raise Dex or Cha or have a swashbuckler favored class bonus. Abilities, size and speed are '
        f'from each race record (a dash where the record has none). Races outside the core books are Ask Your GM #{ask["races"]}.', 'small')
    c.table(['Race', 'Ability modifiers', 'Size', 'Speed', 'Swash. FCB'], rows, [0.22, 0.42, 0.12, 0.12, 0.12], small=True)
