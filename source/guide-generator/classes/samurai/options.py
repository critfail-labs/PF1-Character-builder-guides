"""Samurai tome: all 7 samurai archetypes, rated, with what each replaces.

Replaced features are from each archetype's record in builder-ref (repl_f) and its text (dumps in /tmp/sam/).
"""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 7 samurai archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The [[Sword Saint]] trades the mount and banner for iaijutsu: a huge opening strike against your challenge target. The '
             '[[Yojimbo]] guards an ally and shares your resolve with it. The [[Warrior Poet]] is a Dex and Cha duelist in no armor. The '
             '[[Brawling Blademaster]] fights with a blade and fists and never loses AC to challenge.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Most samurai archetypes come from Hidden Far East books '
        f'(Ask Your GM #{ask["regional"]}).', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Sword Saint | Iaijutsu strike: against your challenge target, from a sheathed sword, +1d6 damage at 1st rising to +10d6 at 19th (a standard action from 10th), once a day per foe; +1/2 level to confirm its criticals (3rd); it shakes foes within 30 ft. (5th) and deafens them (14th). Katana or wakizashi only. | replaces=mount, mounted archer, banner, greater banner. alters weapon expertise
4 | Yojimbo | Name a ward with each challenge; while adjacent you can spend resolve, greater resolve and true resolve on it. Armor training with one armor type (3rd); Bodyguard free at 4th. | replaces=mount, weapon expertise, mounted archer
4 | Warrior Poet | AC bonus equal to Cha in no armor; Weapon Finesse with the katana, naginata and glaive; +1/2 level damage when finessing (4th); Spring Attack and its line as bonus feats; seven flourishes. Challenge damage applies only to your first hit each round. | replaces=armor and shield proficiency, mount, weapon expertise, banner, greater banner, mounted archer, demanding challenge, bonus feats. alters challenge; {R}
4 | Brawling Blademaster | Improved Unarmed Strike with monk damage; nimble (2nd); Two-Weapon Fighting at 3rd and bonus feats that ignore its Dex prerequisites; no two-weapon penalty mixing a blade and a fist against your target (4th); no AC penalty during challenge (5th). Light armor, no shields. | replaces=mount, weapon expertise, mounted archer, banner, greater banner
3 | Ironbound Sword | Nonlethal attacks with any weapon at no penalty and +2 on maneuvers after one; samurai levels count as fighter levels for all fighter prerequisites (3rd); subduing knockout (5th); blade reversal (14th). | replaces=weapon expertise, banner, greater banner; {R}
3 | Sovereign Blade | +2 on saves against alignment-descriptor spells; spend resolve for energy resistance (4th); a sonic breath cone (6th). Must be partly neutral. | replaces=mount, mounted archer, bonus feats at 6th, 12th and 18th; {R}
2 | Ward Speaker | Rituals at kami shrines for fortunes in place of resolve. Needs shrines in the campaign. Nonevil. | replaces=resolve, greater resolve, true resolve (changes alignment, honorable stand); {R}
''', extra='replaces', sort=True)
