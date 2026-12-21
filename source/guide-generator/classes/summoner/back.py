"""Summoner tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json, official FAQ via AoN).
FAQS = [
    ('Life bond triggers below 0', 'Life bond triggers when damage would reduce you below 0 hit points, not only when it would kill you (fixed in '
     'the 2nd printing of the Advanced Player\'s Guide).', ['Life bond']),
    ('Eidolon hit points when resummoned', 'An eidolon that was dismissed or banished (not killed) comes back with the hit points it had when it '
     'left. A slain eidolon returns with half its hit points.', ['Eidolon']),
    ('Life link is not an action', 'You can sacrifice hit points to save the eidolon at any time it would be sent home, even on another creature\'s '
     'turn or while you are paralyzed or held. The Advanced Player\'s Guide\'s "as a free action" was deleted; the Unchained text already says '
     'it takes no action.', ['Life link']),
    ('Reach covers one attack', 'The reach evolution applies to one attack, not one attack type: pick "claw" and only one claw gains reach.',
     ['Reach']),
    ('Synthesist: own attacks and eidolon attacks', 'A synthesist may use his own weapons or natural attacks and the eidolon\'s in the same round, '
     'but all natural attacks count against the eidolon\'s maximum attacks, and the eidolon needs enough limbs for every attack.', ['Synthesist']),
    ('Synthesist: Hit Dice and BAB', 'Evolutions based on Hit Dice (breath weapon, web) use the eidolon\'s Hit Dice. While fused, use the '
     'eidolon\'s BAB in place of your summoner BAB, plus BAB from other classes.', ['Synthesist']),
    ('Synthesist: armor and skills', 'Your own armor stops working while fused (it starts again when the eidolon leaves). The skilled evolution '
     'helps you; an ability increase on a mental score does nothing, since you keep your own Int, Wis and Cha.', ['Synthesist']),
    ('Synthesist: healing the eidolon', 'Cure spells don\'t restore the eidolon\'s temporary hit points; spells that heal an eidolon, such as '
     'rejuvenate eidolon, do. You may still cast spells on yourself that don\'t affect outsiders, as share spells allows.',
     ['Synthesist', 'Rejuvenate Eidolon']),
    ('Synthesist: damage, drain and lingering effects', 'Str, Dex and Con damage or drain hits the eidolon; Int, Wis and Cha hit you. Penalties, '
     'afflictions and ongoing spells on the fused creature stay with you when the eidolon leaves. Swallow whole uses your own hit points for '
     'the stomach.', ['Synthesist']),
]

TRAPS = [
    ['Power Attack for yourself', 'A summoner has BAB +0 at 1st and few feats. Leave the fighting feats to the eidolon, whose BAB is +1 at your 1st level.'],
    ['Forgetting the subtype limits', 'Unchained angels, archons, azatas, inevitables and most later subtypes can\'t buy bite, claws or other attack '
     'evolutions. Plan a slam and a weapon, or pick a demon, elemental, daemon, agathion, psychopomp or protean.'],
    ['Pounce at 1st (Unchained)', 'Unchained pounce needs summoner level 7th. Below that, a quadruped charges for one attack.'],
    ['Weapon attacks don\'t count (Unchained)', 'On the Unchained table, weapon attacks, including iteratives from a high BAB, count against the '
     'maximum attacks. A weapon eidolon with claws runs out of attacks fast.'],
    ['Standing far from the eidolon', 'Shield ally and greater shield ally need you inside its reach, and life link costs half its hit points past 100 ft.'],
    ['Dropping unconscious', 'The eidolon vanishes the moment you fall. Take Resilient Eidolon, keep your Con up and stay out of reach.'],
    ['Summoning with the eidolon out', 'Your summon monster ability works only while the eidolon is not summoned (the master summoner aside). '
     'Cast summon monster spells from your list instead if you must have both.'],
    ['Metamagic in the middle of a fight', 'A spontaneous caster\'s metamagic lengthens casting time. Use a metamagic rod, or extend buffs before '
     'the fight.'],
    ['Enlarge person on the eidolon', 'It works only on humanoids. Use the Large evolution or an evolution surge.'],
    ['Core costs on an Unchained eidolon', 'The Unchained Large evolution gives +4 Str and +2 Con, not +8 and +4, and Unchained pounce has a level '
     'requirement. Check which list you are reading.'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. For a '
     'summoner the changes fall on the eidolon: Power Attack becomes the free Risky Strike, and Dodge and Mobility merge. Background skills give '
     'a 2 + Int class more ranks for Knowledge and Use Magic Device.'],
    ['Unchained is used (R0004, adopted)', 'Use the Unchained summoner and the subtype eidolon: this tome\'s default. The Core summoner, its larger '
     'evolution pool and its spell list are covered for tables that still use it. Core archetypes need a ruling for the Unchained class.'],
    ['The best summoner favored class bonus (R0002)', 'With any race\'s bonus allowed, the half-elf\'s or vanara\'s +1/4 evolution point is the '
     'strongest, especially on the small Unchained pool (see [[ch:abilities]]). Whether it applies to the Unchained summoner is Ask Your GM.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Spontaneous progression option (R0005, adopted)', 'The summoner is already a spontaneous caster with its own table; the option changes '
     'nothing for it. ASK YOUR GM if you want it applied to something else.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." With two to six spells known at each '
     'level, this is a big gain: take both [[Haste]] and [[Stinking Cloud]] at 7th. Agree whether it means per class level or per spell level.'],
    ['Hit points (Gambit HOUSE RULE)', 'HOUSE RULE: average hit points rounded up after 1st. Agree whether it also applies to the eidolon\'s d10 Hit Dice.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. The belt shares the eidolon\'s slot rules: '
     'ASK YOUR GM whether the special belt counts as a magic item slot.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the full text in '
     'the Gambit rules, and ask which other world spells the summoner list gets.'],
    ['Caster tools (#caster-tools)', 'Gambit-only implements for casters. Whether an eidolon can use a caster tool is not stated: ASK YOUR GM.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no summoner errata: its Appendix III covers only Core '
              'Rulebook classes, and it doesn\'t name the summoner or the eidolon. What changes is the feat tree: Power Attack, Weapon Finesse, '
              'Combat Expertise and Improved Grapple are removed, Dodge and Mobility merge, and Weapon Focus covers a weapon group. That reaches '
              'the eidolon\'s feats far more than yours. Monster feats (Multiattack, Improved Natural Attack, Flyby Attack, Ability Focus) are '
              'virtually unchanged. Class features, the eidolon, subtypes, evolutions, archetypes, spells and gear don\'t depend on it.')

EITR_ROWS = [
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1, with the +50% for a two-handed weapon or a primary natural weapon that adds '
     '1-1/2 times Str.', 'The eidolon gains a feat at 1st. Furious Focus and Cleave name Power Attack: agree a replacement (Ask Your GM).',
     'App. I; App. II'],
    ['Weapon Finesse', 'Removed; finesse weapons use Dex to hit with no feat.', 'A Dex serpentine eidolon saves a feat; whether natural attacks '
     'count as finesse weapons is Ask Your GM.', 'App. I; App. IV'],
    ['Improved Grapple', 'Removed; Unarmed Combatant replaces it in the swap table.', 'Grappling eidolons rely on the grab evolution\'s +4, which '
     'EitR doesn\'t change.', 'App. I; Table 2-1'],
    ['Combat Expertise', 'Removed; Defensive Stance is a free option at BAB +1.', 'An eidolon with Int 7 couldn\'t take it anyway.', 'App. I'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Combat Patrol for a reach eidolon comes a feat sooner.', 'Table 2-2'],
    ['Weapon Focus, Improved Critical', 'Each covers a whole fighter weapon group; Weapon Focus needs BAB +1.', 'A weapon eidolon\'s Weapon Focus '
     'covers all polearms or all heavy blades.', 'Table 1-1'],
    ['Augment Summoning, Spell Focus, metamagic', 'Unchanged.', 'No change for the summoning and caster feats.', 'Table 1-1'],
    ['Monster feats', 'Virtually unchanged.', 'Multiattack, Improved Natural Attack, Flyby Attack and Ability Focus work as printed.', 'Ch. 3'],
]
