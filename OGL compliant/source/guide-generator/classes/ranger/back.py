"""Ranger tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json, text/archetypes.json,
# text/classes.json). Rule summaries without an FAQ are quoted from the rules text they name.
FAQS = [
    ('Favored enemy and changed creatures', 'A human turned into a vampire loses the (human) subtype, so favored enemy (human) no longer applies. In '
     'general, favored enemy (humanoid) doesn\'t work against a creature whose type is no longer humanoid.', []),
    ('Companion levels from two classes stack', 'The animal companion rules say that if you get a companion from more than one source, your effective '
     'druid levels stack. A ranger-druid has one strong companion, not two weak ones.', ['Boon Companion']),
    ('Manyshot locks you into a full attack', 'Once you fire two arrows with Manyshot you can\'t cancel the full attack and move instead.', ['Manyshot']),
    ('Snap Shot and Combat Reflexes', 'With Snap Shot and Combat Reflexes you can make several ranged attacks of opportunity, as long as you can '
     'reload as a free action.', ['Snap Shot']),
    ('Two weapons without the penalty', 'If your extra attacks come only from BAB, you can switch weapons between them with no two-weapon penalty. '
     'The penalty applies only when you take the extra off-hand attack, and it ends with your full attack (attacks of opportunity are normal).',
     ['Two-Weapon Fighting']),
    ('Power Attack with a lance', 'A two-handed weapon used in one hand, such as a lance while mounted, still gets the two-handed Power Attack bonus.',
     ['Power Attack']),
    ('Who charges when you ride', 'On a mounted charge, rider and mount charge together, with the same AC penalty and attack bonus.', ['Mounted Combat']),
    ('Vital Strike on a charge', 'Vital Strike works only with the attack action, not with a charge or Spring Attack.', ['Vital Strike']),
    ('Infiltrator camouflage', 'An infiltrator can use camouflage and hide in plain sight whenever an adaptation is active, in any terrain.',
     ['Infiltrator']),
    ('Wild Stalker favored enemies', 'Its rage powers and wild talents are one ability: at 5th, 10th, 15th and 20th pick either a rage power or the '
     'skill bonus.', ['Wild Stalker']),
    ('Freebooter quarry', 'A freebooter\'s quarry must be the target of its freebooter\'s bane, as it has no favored enemy.', ['Freebooter']),
    ('Amulet of Mighty Fists price and DR', 'The price was lowered to 4,000 gp (+1), 16,000 (+2), 36,000 (+3), 64,000 (+4) and 100,000 (+5). A +3 '
     'amulet lets natural attacks bypass cold iron and silver DR; +4 adamantine (not hardness).', ['Amulet of Mighty Fists']),
    ('Two bane abilities', 'One weapon can carry several bane abilities, but against a creature two of them cover, they don\'t stack.', ['Bane']),
]

TRAPS = [
    ['Favored enemy covers everything you fight', 'Only the types you pick. Choose for your campaign, ask the GM what is common, and use [[Instant Enemy]] '
     'from 10th for the rest.'],
    ['Style feats need their prerequisites', 'Style feats ignore prerequisites; the same feats taken with a normal feat slot don\'t.'],
    ['Heavy armor is fine', 'Style feats, evasion and improved evasion all stop working in heavy armor. Stay in light or medium armor.'],
    ['The companion is as good as a druid\'s', 'It is three levels behind until [[Boon Companion]], and the ranger list is shorter.'],
    ['Spells start at 4th', 'They do, with 0 slots: you need Wis 12 for a 1st-level spell at 4th, and so on at 7th, 10th and 13th.'],
    ['Skirmishers and trappers can use wands', 'Not without Use Magic Device. Both archetypes\' texts say they have no caster level and cannot use spell trigger or spell completion items: wands, staves and scrolls need a Use Magic Device check.'],
    ['Quarry works on anyone', 'The quarry must be one of your favored enemy types, you can have only one, and after you dismiss it you wait 24 '
     'hours for a new one (1 hour if you see proof it is dead). Marking takes a standard action until improved quarry at 19th.'],
    ['Dex 15 for Two-Weapon Fighting', 'Not for a ranger\'s style feats: a Strength two-weapon ranger can keep Dex at 13 to 15 for AC alone.'],
    ['Teamwork feats work with any companion', 'Both of you need the feat, and a companion with Int 1 or 2 can only take feats from its list.'],
]

GAMBIT = [
    ['Rangers and firearms (R0002)', 'Rangers are already proficient with simple and martial weapons, so the rule mostly makes guns cheap. The archery '
     'style feats name ranged attacks in general, but some (Manyshot) name bows: agree with the GM which style feats work with a firearm.'],
    ['The best ranger favored class bonus (R0002)', 'With any race\'s bonus allowed, the human\'s +1 hit point or skill rank for the companion, the '
     'hobgoblin\'s +1/4 favored enemy bonus and the kobold\'s +1/4 hunter\'s bond target are the strongest (see [[ch:abilities]]).'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The ranger has no Unchained version. The Unchained rogue and barbarian are the dips to take (see '
     '[[ch:multiclass]]).'],
    ['Spontaneous progression option (R0005, adopted)', 'A ranger may use sorcerer spell progression instead, with its boons and flaws. For a '
     'four-level caster this is unclear (the ranger has no sorcerer-style table), so agree the details with your GM first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. Whether a ranger trap counts is not '
     'stated; ASK YOUR GM. A potion of [[Cure Light Wounds]] in the belt is a good default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for rangers (R0034, R0035, R0037)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one), Four '
     'Layered Insight (ranger 1: learn a creature\'s plan for its next action; the creature can end it with a Will save as a swift action) and '
     'Lily Brush (ranger 1: a 15-ft. line of flowers that entangles, Reflex partial). HOUSE RULE: read the full text in the Gambit rules.'],
    weapon_talents('A ranger has full BAB, so weapon talents grow as fast for it as for a fighter. The Bows talent suits an archer.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) rewrites the two most common ranger styles and removes Power '
              'Attack and Deadly Aim. Archery and two-weapon rangers get new style lists from its Appendix III; other styles that name removed '
              'feats need a GM ruling. Class features, spells, traps, tricks and archetypes do not depend on it.')

EITR_ROWS = [
    ['Archery style list', 'Far Shot, Point-Blank Shot, Precise Shot, Rapid Reload, Rapid Shot; 6th: Improved Precise Shot, Manyshot, Parting '
     'Shot, Point-Blank Master; 10th: Pinpoint Targeting, Shot on the Run.', 'Crossbow Mastery leaves the list; Parting Shot and Point-Blank '
     'Master join it at 6th.', 'App. III'],
    ['Two-weapon style list', 'Double Slice, Improved Shield Bash, Quick Draw, Shield Focus, Two-Weapon Fighting; 6th: Greater Two-Weapon '
     'Fighting, Two-Weapon Defense; 10th: Shield Slam, Two-Weapon Rend.', 'Improved Two-Weapon Fighting is removed; Greater Two-Weapon Fighting '
     'gives both extra off-hand attacks from 6th.', 'App. III; Table 2-2'],
    ['Other styles', 'No new lists for two-handed, weapon and shield, mounted, crossbow and the rest.', 'Where a list names a removed feat '
     '(Power Attack, Improved Sunder, Improved Bull Rush), agree a replacement such as Powerful Maneuvers. ASK YOUR GM.', 'App. I'],
    ['Power Attack and Deadly Aim', 'Removed; Risky Strike is a free option at BAB +1.', 'Every path gains a feat. Furious Focus and Dreadful '
     'Carnage still name Power Attack: agree they work with Risky Strike.', 'App. I; App. II'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'An archer takes Precise '
     'Shot first.', 'Ch. 1 feat table'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole fighter weapon group.', 'One feat covers all bows or all light blades.', 'App. I'],
    ['Weapon Finesse, Combat Expertise', 'Removed; finesse weapons always use Dex, and Defensive Stance is a free option.', 'A finesse two-weapon '
     'ranger saves a feat, and Pack Flanking loses its Combat Expertise prerequisite in practice. Slashing Grace\'s Weapon Finesse prerequisite '
     'is gone.', 'App. I; App. II'],
    ['Animal companion feats', 'A new list: Acrobatic, Armor Proficiency, Athletic, Blind-Fight, Combat Reflexes, Diehard, Dodge, Endurance, Great '
     'Fortitude, Improved Initiative, Improved Natural Attack, Intimidating Prowess, Iron Will, Lightning Reflexes, Powerful Maneuvers, Run, '
     'Skill Focus, Spring Attack, Stealthy, Toughness, Weapon Focus.', 'Companions with Int 3 or more can take any feat they can use.', 'App. III'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Shot on the Run is cheaper to reach.', 'Table 2-2'],
]
