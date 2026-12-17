"""Gunslinger tome: all gunslinger archetypes, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json). The Replaces column comes from arch_data.REPLACES (read by hand), because the stored 'repl' lists are messy for
several of them. The archetype count is printed from the data."""
from .arch_data import REPLACES, replaces_text

ROWS = [
    (5, 'Mysterious Stranger', 'Grit from Charisma. Focused aim: a swift action and 1 grit add your Cha modifier to every firearm damage roll '
     'this turn (multiplied by your hits on a dead shot). Lucky (+1 to +5 luck on Will) replaces nimble; stranger\'s fortune ignores Cha misfires '
     'a day in place of the first gun training, which returns at 9th. Clipping shot at 11th deals half damage on a miss. Dex to hit, Cha to '
     'damage and grit, Dex to damage again from 9th: the strongest damage archetype.', ''),
    (4, 'Musket Master', 'Two-handed firearms only (one-handed ones need a feat). Rapid Reload (muskets) free at 1st. Steady aim: a move action '
     'for +10 ft. range. Fast musket at 3rd: reload any two-handed gun as if one-handed, so a musket with paper cartridges reloads as a free '
     'action. Musket training: Dex to damage like gun training, +1 more at 9th, 13th and 17th. The sniper\'s archetype.', ''),
    (4, 'Pistolero', 'One-handed firearms only. Up close and deadly: 1 grit for +1d6 precision damage on a hit (half on a miss), rising to 5d6 at '
     '20th. Deadeye arrives at 7th instead of 1st. Twin shot knockdown at 11th: two hits in a turn and 1 grit knock the target prone. Pistol '
     'training: Dex to damage, +1 more at 9th, 13th and 17th. Precision damage fails against creatures immune to it.', ''),
    (4, 'Black Powder Vaulter', 'Mobile reload (reload as part of a move), daring vault (+20 ft. and a second jump off a wall), the Shot on the '
     'Run feat\'s benefit at 3rd while you have grit, art of the gun at 7th (no attacks of opportunity for shooting or reloading, and you threaten '
     'with your gun), and two shots on the run at 11th. Keeps gun training and nimble. A mobile pistol fighter.', ''),
    (3, 'Thronewarden', 'Hair-trigger reflexes: act in every surprise round, +1 initiative (rising), and at 10th a standard and a move action in '
     'the surprise round. Eye for trouble: 1 grit for +1d6 on Perception or Sense Motive. Warning shot staggers at 7th; opening shot lets allies '
     'act in the surprise round at 11th. Costs nimble and the 4th-level bonus feat; keeps gun training.', 'ask'),
    (3, 'Buccaneer', 'Grit from Charisma, and liquid courage (grog points from drinking, Con a day) instead of nimble. Seadog\'s gait, pirate\'s '
     'jargon (+2 Bluff and Intimidate, a confusing shout), rope swing and captain\'s curse. An exotic pet that grants evasion at 5th, [[Sword and '
     'Pistol]] free at 9th, raider\'s riposte at 17th. Gun training only at 13th: much less damage. Siege and driving feats on the bonus list.', ''),
    (3, 'Bushwhacker', 'Grit is Wis - 1, but a kill on a helpless or unaware foe refills it. Shifty shot: +1d6 sneak attack with firearms while you '
     'have grit, and sneak shot adds 1d6 more at 4th and every 4 levels (5d6 at 20th) in place of every bonus feat. Long range shifty shot at '
     '7th: 60 ft. for 1 grit. For an ambusher with Stealth.', ''),
    (3, 'Bolt Ace', 'Crossbows instead of firearms: proficiency, a masterwork crossbow, crossbow training (Dex to damage and +1 critical '
     'multiplier). Sharp shoot: touch AC in the first increment, but 1 grit per shot. Vigilant loading (no AoO), shooter\'s resolve, distracting '
     'shot, inexplicable reload, pinning shot. For a campaign with no guns; outside the Gambit it saves a fortune in ammunition.', ''),
    (3, 'Gulch Gunner', 'Ratfolk. Grit from adjacent shots that provoke, not from critical hits. Flash and shock (+4 AC against a foe you shoot), '
     'powder burns (+1d6 fire adjacent), belly shot (+1d6 to +3d6 adjacent precision damage in place of the later gun trainings), staggering shot '
     'at 15th. Point-blank brawler; the first gun training stays.', ''),
    (3, 'Scatter Gunner', 'Blunderbuss or dragon pistol. Careful shot (allies in the cone are spared), scatter artist (line, extra square or '
     'wind), overload (a doubled cone with +1d6 to +3d6) and satchel shot (a 10-ft. explosive shell that sets foes on fire) at 7th. Keeps gun '
     'training. The area-damage gunslinger.', ''),
    (3, 'Firebrand', 'A dragon pistol, grit and deed DCs from Charisma, and bombs as an alchemist of level - 4 from 5th (always explosive bombs) in '
     'place of gun training. Dragon fire adds Cha to dragon\'s breath DCs; scorched earth adds 1d6 fire per 4 levels to your first dragon\'s breath '
     'each round in place of every bonus feat. Big boom at 7th: a 30-ft. cone of gun plus bomb. Area damage, little single-target damage.', ''),
    (3, 'Gun Tank', 'All armor and shields, armor training in place of the bonus feats, and bullet deflection: half your armor bonus as '
     'deflection against firearms and splash weapons. Gun tank\'s resolve: 1 grit for a fortification-style chance to negate a critical or sneak '
     'attack. Gun tank\'s resilience at 15th. No nimble and no bonus feats, so fewer feats overall.', ''),
    (3, 'Siege Gunner', 'Grit from Intelligence, engineer training (+1/2 level on Knowledge (engineering)), [[feat:Siege Engineer]] at 4th and '
     '[[Master Siege Engineer]] at 8th without prerequisites. Targeted blast adds +1 per level to one creature in your area attack; scattershot '
     'widens cones. For a campaign with cannons; loses nimble and gunslinger initiative.', 'ask'),
    (2, 'Experimental Gunsmith', 'An experimental firearm with one innovation (extra barrel, bigger chamber for +1 damage, grapple launcher, '
     'recoilless +10 ft., vial launcher), and another at 5th, 9th, 13th and 17th in place of gun training. Losing Dex to damage costs more than any '
     'innovation gives.', ''),
    (2, 'Wyrm Sniper', 'Light siege engine proficiency, and gun training may pick a light siege engine. Munitions master, skeleton crew and '
     'anti-air targeting (a wing shot drops a flier) at 7th, 11th and 15th. Dragon hunting campaigns only.', 'ask'),
    (2, 'Gunner Squire', 'Spotter (a knight ally\'s range penalty drops by your Wis), side arm (reload several barrels or guns with cartridges) and '
     'safe handling (-1 misfire). A support role for a party with a gun-using knight.', 'ask'),
    (2, 'Maverick', 'Stacked deck (+1d6, exploding, on Bluff, Profession (gambler) or Sleight of Hand), Improved Unarmed Strike while you have '
     'grit, and gun twirl (Dazzling Display with any firearm). A con-artist flavor archetype.', ''),
    (2, 'Blatherskite', 'Escape Artist and Stealth as class skills. Blatherskite\'s stagger (take minimum damage from a ranged hit and fall back), '
     'hide during initiative, cheap shot (+1d6 against unarmed foes) and blatherskite\'s surprise. Fun, but weaker than the deeds it replaces.', ''),
    (2, 'Planar Rifter', 'Grit attuned to an element or alignment: bullets bypass that DR or deal half energy damage, planar resistance (2 per '
     'level against one energy) in place of nimble, planar strike +1d6 (2d6 at 13th) in place of gun training, a planar rift at 15th and a '
     'banishing shot at 19th. Kills only refill grit against outsiders.', 'ask'),
    (2, 'Commando', 'Favored terrain instead of nimble, track, a ranger trap in place of the first gun training, trap shot, sniping shot, and '
     'camouflage and hide in plain sight while you have grit. Knowledge (geography) and (nature) and Stealth as class skills.', ''),
    (2, 'Gun Scavenger', 'A mishmash gun others treat as broken, misfires always possible on a 1, change out (quick fixes that add scatter, '
     'range or pistol-whip damage), jury-rig (distance, flaming or thundering for rounds) and arbitrary aim (ignore part of a target\'s dodge and '
     'insight AC).', 'ask'),
    (2, 'Graveslinger', 'Ghostbane bullets (ghost touch against incorporeal undead, later undead bane), ectoplasmic anchor, staggering shot, and '
     'Blind-Fight with surprise-round awareness of haunts. For an undead campaign.', 'ask'),
    (2, 'Techslinger', 'Covet charge, reliable, charge recycling and heavy weapon deeds for technological guns; technic training replaces gun '
     'training. Only with Technology Guide weapons.', 'ask'),
]

COMBOS = [
    ['Mysterious Stranger + Black Powder Vaulter', 'No overlap: Cha damage on a mobile pistol fighter who doesn\'t provoke from 7th.'],
    ['Musket Master + Thronewarden', 'No overlap: a sniper who always acts in the surprise round. Costs nimble and the 4th-level bonus feat.'],
    ['Pistolero + Gun Tank', 'No overlap: a heavy-armored pistol fighter. Gives up nimble, the dodge deed and every bonus feat.'],
    ['Musket Master + Bushwhacker', 'Both replace utility shot: they do not combine.'],
    ['Mysterious Stranger + Thronewarden', 'Both replace nimble: they do not combine.'],
    ['Pistolero + Mysterious Stranger', 'Both replace bleeding wound and the first gun training: they do not combine.'],
    ['Musket Master + Pistolero', 'Both replace gun training and proficiency: they do not combine.'],
]


# name: (grit from, gun training, nimble, bonus feats)
GLANCE = {
    'Black Powder Vaulter': ('Wis', 'Yes', 'Yes', 'Yes'), 'Blatherskite': ('Wis', 'Yes', 'Yes', 'Yes'),
    'Bolt Ace': ('Wis (crossbow crits and kills)', 'Crossbow training', 'Yes', 'Yes'), 'Buccaneer': ('Cha', '13th only', 'No (liquid courage)', 'Yes, wider list'),
    'Bushwhacker': ('Wis - 1', 'Yes', 'Yes', 'No (sneak shot)'), 'Commando': ('Wis', 'Yes (or a ranger trap)', 'No (favored terrain)', 'Not at 4th'),
    'Experimental Gunsmith': ('Wis', 'No (innovations)', 'Yes', 'Yes'), 'Firebrand': ('Cha', 'No (bombs)', 'Yes', 'No (scorched earth)'),
    'Graveslinger': ('Wis', 'Yes', 'Yes', 'Not at 4th'), 'Gulch Gunner': ('Wis (adjacent shots, not crits)', '5th only (belly shot)', 'Yes', 'Yes'),
    'Gun Scavenger': ('Wis', 'Yes', 'No (arbitrary aim)', 'Yes'), 'Gun Tank': ('Wis', 'Yes', 'No (bullet deflection)', 'No (armor training)'),
    'Gunner Squire': ('Wis', 'Yes', 'Loses +1 at 2nd', 'Yes'), 'Maverick': ('Wis', 'Yes', 'Yes', 'Yes'),
    'Musket Master': ('Wis', 'Musket training', 'Yes', 'Yes'), 'Mysterious Stranger': ('Cha', 'From 9th', 'No (lucky)', 'Yes'),
    'Pistolero': ('Wis', 'Pistol training', 'Yes', 'Yes'), 'Planar Rifter': ('Wis (attuned)', 'No (planar strike)', 'No (planar resistance)', 'Yes'),
    'Scatter Gunner': ('Wis', 'Yes', 'Yes', 'Yes'), 'Siege Gunner': ('Int', 'Yes', 'No (engineer training)', 'Siege feats at 4th, 8th'),
    'Techslinger': ('Wis', 'Technic training', 'Yes', 'Yes, plus Technologist'), 'Thronewarden': ('Wis', 'Yes', 'No (hair-trigger reflexes)', 'Not at 4th'),
    'Wyrm Sniper': ('Wis', 'Yes (or siege engines)', 'Yes', 'Yes, plus siege feats'),
}


def archetypes(g, ref, ask):
    n = len(ref.archetypes('gunslinger'))
    assert n == len(ROWS) == len(REPLACES) == len(GLANCE), f'gunslinger archetypes: {n} in builder-ref, {len(ROWS)} rated, {len(REPLACES)} in arch_data'
    c = g.chapter('Archetypes', f'All {n} gunslinger archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('[[Mysterious Stranger]] (Charisma to damage on top of Dex), [[Musket Master]] (a musket that reloads as fast as a pistol), '
             '[[Pistolero]] (precision dice on every pistol hit) and [[Black Powder Vaulter]] (shoot and move without provoking) are the strong '
             'picks. Many others are regional or campaign-specific and trade away gun training, the class\'s damage: check before you take one.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes tied to a region, an order, an Adventure Path, '
        f'siege engines or Technology Guide weapons are Ask Your GM #{ask["ap"]}. Every archetype text was read in full; the Replaces line is '
        f'written from it.', 'small')
    lines = []
    for rating, name, note, flag in ROWS:
        opts = f'replaces={replaces_text(name)}'
        if flag:
            opts += f'; ask={ask["ap"]}'
        lines.append(f'{rating} | {name} | {note} | {opts}')
    c.rated('archetype', '\n'.join(lines), extra='replaces', sort=True)
    c.h('Archetypes at a glance')
    c.p('What each archetype does to the four features a gunslinger leans on. "Yes" means kept as written.', 'small')
    c.table(['Archetype', 'Grit from', 'Gun training (Dex to damage)', 'Nimble', 'Bonus feats'],
            [[f'**{n}**', *GLANCE[n]] for n in sorted(GLANCE)], [0.24, 0.2, 0.2, 0.18, 0.18])
    c.h('Archetypes that combine')
    c.table(['Combination', 'Why it works (or doesn\'t)'], COMBOS, [0.34, 0.66])
