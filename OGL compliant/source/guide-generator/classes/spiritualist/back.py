"""Spiritualist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json, text/feats.json,
# text/spells.json, text/magic-items.json). Traps quote the rules text they name.
FAQS = [
    ('Phantoms can\'t wear armor', 'The spiritualist text conflicted; the answer is that phantoms can\'t wear armor. The sentence was meant to say '
     'they can wear other magic items (which use the slots they share with you).', ['Phantom']),
    ('Shaken stops emotion components', 'The shaken condition from Intimidate and similar effects counts as a fear effect for blocking spells with '
     'emotion components. A demoralized spiritualist can\'t cast most of her spells until it ends; [[Logical Spell]] removes the emotion component.',
     ['Logical Spell']),
    ('Amulet of mighty fists price', 'The price was lowered: 4,000 gp for +1, 16,000 gp for +2, 36,000 gp for +3, 64,000 gp for +4 and 100,000 gp for '
     '+5, to make it fairer for creatures that rely on natural attacks, such as your phantom.', ['Amulet of Mighty Fists']),
    ('Magic fang on an unarmed strike', 'A creature\'s unarmed strike is its whole body, so magic fang on it affects all its unarmed strikes. A '
     'phantom\'s slams are natural attacks: magic fang picks one slam; greater magic fang covers both.', ['Magic Fang']),
]

TRAPS = [
    ['The phantom heals overnight', 'It never heals naturally: only magic, or the Heal skill while it is ectoplasmic. It manifests with the hit '
     'points it had when it left.'],
    ['Bonded manifestation works with the phantom out', 'The phantom must be confined in your consciousness. While it is fully manifested you have '
     'no shield, tendrils or haze (phantom recall into your mind can start bonded manifestation as part of the action).'],
    ['The phantom can be called in round 1', 'Full manifestation is a 1-minute ritual. In an ambush, use bonded manifestation instead.'],
    ['An incorporeal phantom fights anything', 'It can attack only incorporeal creatures (and deliver your touch spells), unless a focus or '
     'archetype says otherwise (hatred at 17th, Geist Channeler).'],
    ['Its feats and skills grow with your choices', 'Phantom feats and skill ranks are set once chosen. Plan the whole feat line at 1st.'],
    ['It has three attacks with Multiattack', 'Two slams only, and no iterative attacks from BAB. Multiattack needs three natural attacks.'],
    ['Every phantom gets stronger', 'Most foci add the Dex/Cha bonus to Dexterity and Charisma, not Strength. Without [[Weapon Finesse]] a phantom\'s '
     'attack bonus barely rises after its BAB (anger and lust are the exceptions, and lust gets Constitution).'],
    ['Its gear is extra', 'It shares your item slots: a ring on you leaves it one ring, and in a clash your item works and its item goes dormant.'],
    ['Spiritual interference works anywhere', 'Only within the ectoplasmic phantom\'s reach (shield and saves) or 30 ft. of an incorporeal one '
     '(mind-affecting saves), and not while the phantom is grappled, helpless or unconscious.'],
    ['Metamagic is free for a spontaneous caster', 'It lengthens the casting time (Core Rulebook pg. 113). [[Quicken Spell]] is the exception.'],
    ['A pearl of power refills a slot', 'A pearl recalls prepared spells. A spontaneous caster needs a [[Runestone of Power]].'],
]

GAMBIT = [
    ['Psychic casters at the Gambit (R0001 and the reference files)', 'HOUSE RULE: EitR (R0001) changes no spell or psychic rule. It only rewrites '
     'feats, so it touches phantom feat lines (Power Attack, Weapon Finesse) and bonded-melee spiritualists most; see the EitR chapter.'],
    ['The best spiritualist favored class bonus (R0002)', 'With any race\'s bonus allowed, the tengu\'s 1/6 phantom bonus feat is the strongest (three '
     'more phantom feats by 18th); the human and half-orc +1 phantom hit point a level is next.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." A spiritualist knows few spells: take one '
     'more cure or buff. The rule doesn\'t say whether it means per class level or per spell level: agree with the GM.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: firearms count as simple weapons at a tenth of the cost, so a spiritualist is '
     'proficient. A pistol from behind the phantom becomes a real option.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The spiritualist has no Unchained version. The Ward Spiritualist already uses the Unchained monk\'s unarmed strike.'],
    ['Spontaneous progression option (R0005, adopted)', 'The spiritualist is already a spontaneous caster with its own table, so the option changes '
     'nothing. ASK YOUR GM if your table reads it otherwise.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special '
     'belt holds one nonmagical tool, explosive or potion usable as a swift action. Bonded manifestation and the phantom\'s auras also use swift '
     'actions, so plan which comes first.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for psychic casters (R0031 to R0037)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE '
     'RULE: read the full text in the Gambit rules; other world spells name class lists that don\'t include the spiritualist.'],
    weapon_talents('A spiritualist has 3/4 BAB and only simple weapons, kukris, saps and scythes; weapon talents matter only for a '
                   'bonded-manifestation melee spiritualist or a Phantom Blade.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) changes feats only, so the phantom\'s table, focus powers, '
              'spells and most archetypes are untouched. It matters for phantom feat lines and melee spiritualists: Power Attack gives way to Risky '
              'Strike, a free combat option for everyone with BAB +1, Weapon Finesse is gone because natural attacks and light weapons are always '
              'finesse, Weapon Focus covers a weapon group, and Dodge absorbs Mobility.')

EITR_ROWS = [
    ['Power Attack', 'Removed as a feat; Risky Strike is a free combat option at BAB +1.', 'Every phantom and bonded-melee plan saves a feat. The '
     f'anger phantom\'s bonus Power Attack becomes Powerful Maneuvers by the druid companion swap (ASK YOUR GM).', 'Table 2-1; App. III'],
    ['Weapon Finesse', 'Removed; natural attacks are always finesse weapons.', 'Every Dex phantom saves its 1st feat. The hatred phantom\'s bonus feat '
     'becomes Agile Combatant by the same swap (ASK YOUR GM).', 'App. IV; App. III'],
    ['Furious Focus', 'Not in EitR, but its prerequisite (Power Attack) is gone.', 'Ask whether it works with Risky Strike; otherwise drop it. ASK YOUR GM.', 'Table 2-1'],
    ['Weapon Focus', 'Covers a whole fighter weapon group.', 'The phantom\'s slam pick covers the natural group; a scythe pick covers its group.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'A phantom or spiritualist taking both saves a feat.', 'Table 2-2'],
    ['Improved Unarmed Strike', 'Removed; Unarmed Combatant replaces it.', 'The Phantom Blade\'s harbored-weapon Improved Unarmed Strike becomes '
     'Unarmed Combatant (as EitR does for the monk).', 'Table 2-1; App. III'],
    ['Martial Weapon Proficiency', 'Removed; Weapon Proficiency gives one weapon group.', 'The Phantom Blade\'s "all martial weapons" needs a group '
     'ruling (usual reading: all martial groups). ASK YOUR GM.', 'Ch. 1'],
    ['Combat Expertise', 'Removed into Deft Maneuvers.', 'The whimsey phantom gets Improved Dirty Trick without prerequisites, so nothing changes.', 'Table 2-1'],
    ['Metamagic, Spell Focus, Toughness, Iron Will, Combat Reflexes', 'Unchanged.', 'No change for caster and support paths.', 'Table 1-1'],
]
