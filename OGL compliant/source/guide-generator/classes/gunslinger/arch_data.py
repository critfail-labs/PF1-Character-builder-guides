"""What each gunslinger archetype replaces, read by hand from each archetype's full text in builder-ref (text/archetypes.json).

The builder-ref 'repl' field is messy for several of them (Bushwhacker "that ability", Planar Rifter "shot deed", Thronewarden misses
bleeding wound, Bolt Ace puts gunsmith under 'mod'), so the lists here are written from the text. Deed names match the deed rows.
"""

# name: (deeds replaced, other class features replaced or changed)
REPLACES = {
    'Black Powder Vaulter': (['deadeye', "gunslinger's dodge", 'gunslinger initiative', 'startling shot', 'expert loading'], []),
    'Blatherskite': (["gunslinger's dodge", 'gunslinger initiative', 'pistol-whip', 'startling shot'], ['class skills']),
    'Bolt Ace': (['deadeye', 'quick clear', 'utility shot', 'startling shot', 'expert loading', 'lightning reload', 'menacing shot'],
                 ['gunsmith', 'firearm proficiency', 'grit (crossbows)', 'gun training']),
    'Buccaneer': (['quick clear', 'pistol-whip', 'dead shot', 'lightning reload'], ['grit (Cha)', 'nimble', 'gun training at 5th, 9th, 17th']),
    'Bushwhacker': (['utility shot', 'targeting'], ['grit (Wis - 1)', 'bonus feats']),
    'Commando': (['utility shot', 'expert loading', 'lightning reload', "slinger's luck"], ['class skills', 'nimble', 'bonus feat at 4th',
                                                                                          'gun training (traps optional)']),
    'Experimental Gunsmith': ([], ['gunsmith', 'gun training']),
    'Firebrand': (['deadeye', 'dead shot'], ['gunsmith (dragon pistol)', 'grit (Cha)', 'bonus feats', 'gun training']),
    'Graveslinger': (['deadeye', 'startling shot', 'bleeding wound', 'menacing shot'], ['bonus feat at 4th']),
    'Gulch Gunner': (['deadeye', 'pistol-whip', 'menacing shot'], ['class skills', 'grit from critical hits', 'gun training at 9th, 13th, 17th']),
    'Gun Scavenger': (['quick clear', 'targeting'], ['gunsmith', 'nimble']),
    'Gun Tank': (["gunslinger's dodge", 'evasive'], ['armor proficiency', 'nimble', 'bonus feats']),
    'Gunner Squire': (["gunslinger's dodge", 'gunslinger initiative'], ['nimble +1']),
    'Maverick': (["gunslinger's dodge", 'pistol-whip', 'gunslinger initiative'], []),
    'Musket Master': (["gunslinger's dodge", 'utility shot'], ['proficiency (two-handed firearms only)', 'gunsmith (musket)', 'gun training']),
    'Mysterious Stranger': (['quick clear', 'bleeding wound'], ['grit (Cha)', 'nimble', 'gun training at 5th']),
    'Pistolero': (['deadeye', 'startling shot', 'bleeding wound'], ['proficiency (one-handed firearms only)', 'gunsmith (pistol)', 'gun training']),
    'Planar Rifter': (['deadeye', 'dead shot', 'menacing shot', "death's shot"], ['grit', 'nimble', 'gun training']),
    'Scatter Gunner': (['deadeye', 'utility shot', 'dead shot', 'targeting'], ['gunsmith (blunderbuss or dragon pistol)']),
    'Siege Gunner': (['deadeye', 'gunslinger initiative'], ['grit (Int)', 'nimble', 'bonus feats']),
    'Techslinger': (['deadeye', 'quick clear', 'expert loading'], ['gun training']),
    'Thronewarden': (['startling shot', 'bleeding wound'], ['class skills', 'nimble', 'bonus feat at 4th']),
    'Wyrm Sniper': (['startling shot', 'lightning reload', 'menacing shot'], []),
}


def replaces_text(name):
    deeds, other = REPLACES[name]
    parts = [d + ' deed' for d in deeds] + other
    return ', '.join(parts) if parts else 'nothing'


def replaced_by(deed):
    """Archetypes whose text replaces this deed (deed name in lower case)."""
    return [n for n, (deeds, _) in sorted(REPLACES.items()) if deed in deeds]
