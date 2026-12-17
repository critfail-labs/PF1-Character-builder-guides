"""Medium tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/rules.json,
# text/feats.json, text/spells.json). Traps quote the rules text they name.
FAQS = [
    ('Any appropriate location will do', 'You can channel a legend from any appropriate location; the favored locations are only a place to start. '
     'A medium should generally reach a legend if he finds, or even sets up, a location with a good conceptual tie: hunt a deer, then channel a '
     'champion spirit of a legendary hunter there.', ['Spirit']),
    ('Shaken stops emotion components', 'The shaken condition from Intimidate and similar effects counts as a fear effect for blocking spells with '
     'emotion components. A demoralized medium can\'t cast most medium spells until it ends. Archmage and hierophant picks use verbal and somatic '
     'components instead, so they still work.', ['Logical Spell']),
    ('Quicken a spontaneous metamagic spell', 'A spell whose casting time became a full round because a spontaneous caster added metamagic can still '
     'be quickened, and so can a 1-round spell such as enlarge person.', ['Quicken Spell']),
    ('Haste and unarmed strikes', 'Unarmed strikes and other attacks made in a full attack get the extra attack from haste; single touch attacks '
     'from a held charge don\'t. It stacks with sudden attack, which says so itself.', ['Haste']),
    ('Power Attack with a two-handed weapon in one hand', 'A two-handed weapon used in one hand (a lance while mounted) still gets the +50% Power '
     'Attack damage.', ['Power Attack']),
    ('Protection from evil and control', 'It blocks only charm and compulsion effects where the caster keeps control (command, charm person, dominate '
     'person), not sleep or confusion, and its possession block works only against evil sources.', ['Protection from Evil']),
]

TRAPS = [
    ['Spirit surge works on any roll', 'Only after a failed d20 roll that your spirit bonus modified, once a round. A champion can\'t surge a Will '
     'save; an archmage can\'t surge an attack roll. The marshal is the exception, through marshal\'s order.'],
    ['Influence wears off during the day', 'It stays until the spirit leaves after 24 hours. Only propitiation (9th, once a day, 10 minutes) lowers it, '
     'and never below 1.'],
    ['Free surges come from the taboo even if you break it', 'Breaking the taboo costs –2 on attacks, damage, checks and saves for an hour and 1 '
     'influence. If a broken taboo takes the spirit to 5, it leaves: no spirit bonus, surge or powers until the next seance, and that legend is '
     'closed to you for a week.'],
    ['The champion\'s weapons are yours every day', 'Martial weapon proficiency comes from champion\'s prowess, only while you channel the champion. '
     'On an archmage day your greatsword is a nonproficient weapon (–4).'],
    ['The guardian lets you wear your heavy armor every day', 'Only on guardian days. Heavy armor on any other day is nonproficient armor.'],
    ['Archmage spells are psychic', 'They count as arcane and need verbal and somatic components: silence stops them, and arcane spell failure from '
     'armor applies to arcane spells with somatic components. Your medium list spells are still psychic.'],
    ['Legendary Influence feats work as prerequisites', 'Only for feats granted by a spirit power (legendary champion). A Power Attack from Legendary '
     'Influence can\'t open Furious Focus as a normal feat.'],
    ['Trance of three gives the second spirit\'s bonus', 'It gives only the other legend\'s intermediate power. The spirit bonus and any influence stay '
     'with your primary spirit.'],
    ['Metamagic is free for a spontaneous caster', 'It lengthens the casting time (Core Rulebook pg. 113). [[Quicken Spell]] is the exception. Arcane '
     'surge and wild arcana allow no metamagic at all.'],
    ['A pearl of power refills a slot', 'A pearl recalls prepared spells. A spontaneous caster needs a [[Runestone of Power]].'],
    ['Haunt channeler is a free win against haunts', 'Funnelling a haunt into yourself means you suffer its full effect and it controls your body for '
     '24 hours (a Will save each minute to end it). Use it to save a party member, not as routine.'],
]

GAMBIT = [
    ['Psychic casters at the Gambit (R0001 and the reference files)', 'HOUSE RULE: EitR (R0001) changes no spell or psychic rule. It only rewrites '
     'feats, so it touches the champion medium most (Power Attack, Furious Focus, Weapon Focus; see the EitR chapter).'],
    ['The best medium favored class bonus (R0002)', 'With any race\'s bonus allowed, the gillman\'s +1/6 spirit bonus is the strongest for every build '
     '(+3 by 18th, on every roll your spirit covers); the human, half-orc and wayang extra free surge with a taboo is next.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." A medium knows few spells: take one more '
     'buff or escape. The rule doesn\'t say whether it means per class level or per spell level: agree with the GM.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: firearms count as simple weapons at a tenth of the cost, so a medium is proficient on '
     'every day, and the champion\'s spirit bonus applies to the attack and damage. A ranged champion becomes a real option.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The medium has no Unchained version.'],
    ['Spontaneous progression option (R0005, adopted)', 'The medium is already a spontaneous caster with its own table, so the option changes nothing. '
     'ASK YOUR GM if your table reads it otherwise.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special belt '
     'holds one nonmagical tool, explosive or potion usable as a swift action. Fleet charge uses your swift action, so on champion days use the belt '
     'only when you don\'t charge.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for psychic casters (R0031 to R0037)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE '
     'RULE: read the full text in the Gambit rules; other world spells name class lists that don\'t include the medium.'],
    weapon_talents('A medium has 3/4 BAB, so weapon talents grow slower than for a fighter; a champion medium uses them on champion days.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) changes feats only, so spirits, spells and most archetypes '
              'are untouched. It matters for the champion paths: Power Attack gives way to Risky Strike, a free combat option for everyone (so Furious Focus has nothing '
              'to build on), Weapon Focus covers a weapon group, and Exotic and Martial Weapon Proficiency give way to weapon groups.')

EITR_ROWS = [
    ['Power Attack', 'Removed as a feat; Risky Strike is a free combat option for anyone with BAB +1.', 'Every champion path saves its 3rd-level feat. '
     'Legendary Influence picks something else for the champion.', 'Table 2-1'],
    ['Furious Focus', 'Not in EitR, but its prerequisite (Power Attack) is gone.', 'Ask whether it works with Risky Strike; otherwise drop it '
     'from champion plans. ASK YOUR GM.', 'Table 2-1'],
    ['Weapon Focus', 'Covers a whole fighter weapon group.', 'One feat covers every heavy blade the champion picks up.', 'App. I'],
    ['Exotic and Martial Weapon Proficiency', 'Both removed; Weapon Proficiency gives one fighter weapon group.', 'Champion\'s prowess (martial weapons and one exotic weapon) needs a '
     'ruling under EitR: usual reading, all martial groups plus one exotic weapon. ASK YOUR GM.', 'Ch. 1'],
    ['Weapon Finesse', 'Removed; finesse weapons always use Dex on attacks.', 'A Dex trickster or Medium of the Master saves a feat.', 'App. IV'],
    ['Dodge and Mobility', 'Merged into one feat.', 'The Medium of the Master\'s Crane Style line is a feat cheaper.', 'Table 2-2'],
    ['Improved Unarmed Strike', 'Removed; Unarmed Combatant combines it with Improved Grapple.', 'The Medium of the Master\'s bonus feat becomes '
     'Unarmed Combatant (as EitR does for the Unchained monk).', 'Table 2-1; App. III'],
    ['Metamagic, Spell Focus, Spirit Focus and Legendary Influence', 'Unchanged.', 'No change for caster and support paths.', 'Table 1-1'],
]
