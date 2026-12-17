"""The Elephant in the Room (THIRD-PARTY) facts the prestige guides need: what EitR does to each feat a prestige
class can require. Source: the EitR PDF in Reference files (extracted text: class-guides/ref-text/eitr.txt).

EitR never mentions prestige classes. For a removed feat, the suggested replacement is EitR's own swap table:
the sorcerer bloodline table in Appendix III ("replace removed feats according to the following table"), then
Table 2-3 (monster feats) where the sorcerer table has no entry. A requirement that names a removed feat is
always an ASK YOUR GM item in the guide that uses it.

rows_for(feats) returns [EitR change, what it does, effect, where] for each listed feat EitR touches, so a guide
can never leave one out. Feats EitR leaves alone return nothing.
"""

# feat -> (what EitR does, suggested ruling for a prestige requirement, where in EitR)
REMOVED = {
    'Combat Expertise': ('Removed; Defensive Stance (-1 attack for +1 dodge AC, free at BAB +1) replaces it.',
                         'Swap table: Deft Maneuvers (Dex 13).', 'App. I, II, III'),
    'Deadly Aim': ('Removed; Risky Strike (free at BAB +1) covers ranged attacks.', 'Table 2-3 swaps it for Far Shot.', 'App. I, II; Table 2-3'),
    'Power Attack': ('Removed; Risky Strike (-1 attack for +2 damage, rising, free at BAB +1) replaces it.',
                     'Swap table: Powerful Maneuvers (Str 13, BAB +1).', 'App. I, II, III'),
    'Weapon Finesse': ('Removed; anyone may use Dex to hit with finesse (light) weapons, unarmed strikes, natural attacks and agile '
                       'weapons (elven curve blade, rapier, spiked chain, whip).', 'Swap table: Agile Combatant (no prerequisite).', 'App. I, III, IV'),
    'Mobility': ('Merged into Dodge (Dex 13): +1 dodge AC and +4 against attacks of opportunity from movement.',
                 'Swap table: Spring Attack (Dex 13, Dodge, BAB +4).', 'Table 2-2; App. III'),
    'Improved Unarmed Strike': ('Merged into Unarmed Combatant (Dex 13).', 'Swap table: Unarmed Combatant.', 'Table 2-1; App. III'),
    'Improved Grapple': ('Merged into Unarmed Combatant (Dex 13).', 'Swap table: Greater Grapple.', 'Table 2-1; App. III'),
    'Improved Trip': ('Merged into Deft Maneuvers (Dex 13).', 'Swap table: Greater Trip (Deft Maneuvers, BAB +6).', 'Table 2-1; App. III'),
    'Improved Disarm': ('Merged into Deft Maneuvers (Dex 13).', 'Swap table: Greater Disarm (Deft Maneuvers, BAB +6).', 'Table 2-1; App. III'),
    'Improved Feint': ('Merged into Deft Maneuvers (Dex 13).', 'Swap table: Greater Feint (Deft Maneuvers, BAB +6).', 'Table 2-1; App. III'),
    'Improved Bull Rush': ('Merged into Powerful Maneuvers (Str 13, BAB +1).', 'Swap table: Greater Bull Rush.', 'Table 2-1; App. III'),
    'Improved Overrun': ('Merged into Powerful Maneuvers (Str 13, BAB +1).', 'Swap table: Greater Overrun.', 'Table 2-1; App. III'),
    'Improved Sunder': ('Merged into Powerful Maneuvers (Str 13, BAB +1).', 'Swap table: Greater Sunder.', 'Table 2-1; App. III'),
    'Improved Two-Weapon Fighting': ('Removed; Greater Two-Weapon Fighting (Dex 15, BAB +6) grants all iterative off-hand attacks.',
                                     'Table 2-3 swaps it for Greater Two-Weapon Fighting.', 'App. I; Table 2-3'),
    'Stand Still': ('Removed; the new hamstring maneuver and Greater Hamstring replace it.', 'Table 2-3 swaps it for Greater Hamstring.',
                    'App. I, II; Table 2-3'),
    'Scorpion Style': ('Removed; Scorpion Stance replaces it.', 'Scorpion Stance.', 'Table 2-1'),
    'Throw Anything': ('Absorbed into Catch Off-Guard.', 'Table 2-3 swaps it for Catch Off-Guard.', 'Table 2-2; Table 2-3'),
    'Martial Weapon Proficiency': ('Removed; Weapon Proficiency gives one fighter weapon group.', 'Weapon Proficiency (the matching group).',
                                   'Table 2-1'),
    'Exotic Weapon Proficiency': ('Removed; Weapon Proficiency gives one fighter weapon group.', 'Weapon Proficiency (the matching group).',
                                  'App. I; Table 2-1'),
}

# feat -> (what EitR changes, effect on meeting a prestige requirement, where)
CHANGED = {
    'Dodge': ('Now includes Mobility (Dex 13).', 'Still a feat, and easier to justify: it does two feats\' work.', 'Table 2-2'),
    'Point-Blank Shot': ('Needs Precise Shot.', 'Take Precise Shot first (it has no prerequisite).', 'Table 1-1'),
    'Precise Shot': ('No prerequisite.', 'Can be taken at 1st level.', 'Table 1-1'),
    'Rapid Shot': ('Needs Dex 13 and Precise Shot.', 'Precise Shot replaces Point-Blank Shot as its prerequisite.', 'Table 1-1'),
    'Weapon Focus': ('Applies to a whole fighter weapon group.', 'Meets a "Weapon Focus (one weapon)" requirement for every weapon in the group (ASK YOUR GM if the class names one weapon).', 'Table 1-1'),
    'Improved Critical': ('Applies to a whole fighter weapon group.', 'As Weapon Focus.', 'Table 1-1'),
    'Weapon Specialization': ('Applies to a whole fighter weapon group.', 'As Weapon Focus.', 'Table 1-1'),
    'Spring Attack': ('Needs Dex 13, Dodge and BAB +4 (no Mobility).', 'One feat fewer on the way.', 'Table 1-1'),
    'Whirlwind Attack': ('Needs Dex 13, Combat Reflexes, Spring Attack and BAB +4 (no Int 13 or Combat Expertise).', 'Reachable by Dex builds.', 'Table 1-1'),
    'Cleave': ('Needs only Str 13 and BAB +1 (no Power Attack).', 'One feat fewer on the way.', 'Table 1-1'),
    'Great Cleave': ('Needs Str 13, Cleave and BAB +4.', 'No Power Attack on the way.', 'Table 1-1'),
    'Two-Weapon Fighting': ('Wording changed for the Weapon Finesse rules; prerequisite Dex 15.', 'Unchanged in practice.', 'Table 2-2'),
    'Shield Focus': ('Also gives +4 AC against ranged weapons.', 'Unchanged as a prerequisite; better to own.', 'Table 2-2'),
    'Deflect Arrows': ('Dex 13 and Unarmed Combatant or Shield Focus.', 'A shield user can take it.', 'Table 2-2'),
    'Stunning Fist': ('Needs Dex 13, Wis 13, Unarmed Combatant and BAB +8.', 'Much later for a non-monk: BAB +8.', 'Table 1-1'),
    'Agile Maneuvers': ('Renamed Agile Combatant.', 'Agile Combatant meets it.', 'Table 2-2'),
    'Catch Off-Guard': ('Includes Throw Anything; the feat entry adds Unarmed Combatant and Dex 13 (Table 1-1 still lists no prerequisite).',
                        'May cost a second feat (Unarmed Combatant) and Dex 13: ASK YOUR GM which EitR text applies.',
                        'Table 1-1; Table 2-2; feat entry'),
    'Shatter Defenses': ('Needs Dazzling Display and BAB +6.', 'Unchanged in practice.', 'Table 1-1'),
}


def rows_for(feats):
    """[EitR change, what it does, effect, where] for each feat in `feats` that EitR removes or changes."""
    out = []
    for f in feats:
        if f in REMOVED:
            what, swap, where = REMOVED[f]
            out.append([f'**{f}** (requirement)', what,
                        f'**Removed, so the requirement needs a ruling** ({{{{label:ask}}}}). {swap}', where])
        elif f in CHANGED:
            what, effect, where = CHANGED[f]
            out.append([f'**{f}** (requirement)', what, effect, where])
    return out


def removed(feats):
    return [f for f in feats if f in REMOVED]
