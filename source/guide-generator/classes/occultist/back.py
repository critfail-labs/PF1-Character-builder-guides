"""Occultist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json,
# text/archetypes.json, text/feats.json, text/spells.json). Traps quote the rules text they name.
FAQS = [
    ('Shaken stops emotion components', 'The shaken condition from Intimidate and similar effects counts as a fear effect for blocking spells with '
     'emotion components. A demoralized occultist can\'t cast most of his spells until it ends; focus powers still work.', ['Logical Spell']),
    ('Augment Summoning and summon spell-like abilities', 'Augment Summoning applies to monsters summoned with summon monster or summon nature\'s '
     'ally spell-like abilities. Servitor is a spell-like ability that functions as summon monster, which is why this tome assumes the feat '
     'works on it.', ['Augment Summoning', 'Servitor']),
    ('Quicken a spontaneous metamagic spell', 'A spell whose casting time became a full round because a spontaneous caster added metamagic can still be '
     'quickened, and so can a 1-round spell such as [[Enlarge Person]].', ['Quicken Spell']),
    ('The battle host\'s unbreakable implement', 'The bonded item suffers no penalties while broken, but it can still gain the broken condition, '
     'and it counts as broken for effects that escalate (such as one that destroys an already broken item).', ['Battle Host']),
    ('Extricate haunt timing', 'A haunt collector can use extricate haunt as soon as he has a haunted implement, so at 2nd level at the earliest.',
     ['Haunt Collector']),
    ('Secret broker and outside contact', 'The secret broker keeps outside contact without magic circles: calling the outsider still takes 1 minute '
     'and costs 2 points of mental focus.', ['Secret Broker']),
    ('Haste and attacks', 'Haste adds an extra attack to any full attack, including unarmed strikes, but not to single touch attacks delivered '
     'round by round. Quickness works as haste, so the same applies.', ['Haste', 'Quickness']),
    ('Mirror image and magic missile', 'Magic missile needs no attack roll, so it ignores the images. With a miss chance and mirror image, roll the miss '
     'chance only when the attack would hit you, not an image.', ['Mirror Image']),
    ('Vital Strike needs an attack action', 'Vital Strike works only with the attack action, not with a charge or Spring Attack.', ['Vital Strike']),
]

TRAPS = [
    ['Spending focus lowers the resonant power', 'It doesn\'t. The bonus is set when you invest and stays until the last point leaves the implement. '
     'Shift focus is the one way to lower it.'],
    ['Generic focus is flexible, so keep a lot of it', 'Generic focus costs double for every power and gives no resonant power. Invest nearly all '
     'of it each morning.'],
    ['Lend every implement to the party', 'A lent implement\'s focus can\'t be spent and its spells need a concentration check at minimum caster level. '
     'Lend only implements whose powers you won\'t use that day.'],
    ['Focus powers are spells', 'They are spell-like or supernatural abilities. Spell Focus, Elemental Focus and metamagic don\'t touch them, and '
     'fear doesn\'t stop them (it does stop your spells).'],
    ['A cloak of resistance stacks with warding talisman', 'Both are resistance bonuses. The same goes for a belt of physical might and physical '
     'enhancement (both enhancement bonuses).'],
    ['Pick any focus power at any level', 'Many need a minimum level (quickness and energy blast 5th, binding pattern and side step 7th, shadow '
     'beast 9th, globe of negation 11th), and each can be taken only once.'],
    ['Learn a new school, gain only its base power', 'You also add one spell of every level you can cast from it at once, and a knack.'],
    ['Implement-less casting is just a check', 'It is a DC 20 + spell level concentration check and the spell is cast at its minimum caster level. '
     'Carry spare 10 gp implements.'],
    ['Legacy weapon never stacks with a magic weapon', 'Its text says its bonus stacks with the weapon\'s own enhancement bonus, to +5 in all. '
     'Whether a temporary [[Magic Weapon, Greater|greater magic weapon]] counts as the weapon\'s own bonus is a GM call; spending legacy '
     'weapon\'s value on special abilities sidesteps the question.'],
    ['Metamagic is free for a spontaneous caster', 'It lengthens the casting time (Core Rulebook pg. 113). [[Quicken Spell]] is the exception.'],
    ['A pearl of power refills a slot', 'A pearl recalls prepared spells. A spontaneous caster needs a [[Runestone of Power]].'],
]

GAMBIT = [
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. It changes no '
     'spell, focus power or class feature. A weapon occultist gains most: Power Attack becomes the free Risky Strike option, Weapon Finesse is '
     'gone (finesse weapons use Dex), and Weapon Focus covers a weapon group. Background skills help with Knowledge and Appraise.'],
    ['Any race\'s favored class bonus (R0002, adopted)', 'HOUSE RULE: with any race\'s occultist bonus allowed, the elf and halfling +1/2 mental '
     'focus (ten more points at 20th) is the strongest for every build; the human, ratfolk and vanara 1/6 focus power is next. Take +1/2 focus '
     'on any race.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." An occultist knows one spell of '
     'each level per school, so this is a big gain. ASK YOUR GM whether the extra spell must come from a school you know (the class text says '
     'your list holds no other school), and whether it means per class level or per spell level.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: firearms count as simple weapons at a tenth of the cost. An occultist is already '
     'proficient with martial weapons; a pistol or musket targets touch AC at short range and legacy weapon can enchant it.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The occultist has no Unchained version, and no Unchained class makes a good occultist dip.'],
    ['Spontaneous progression option (R0005, adopted)', 'The occultist is already a spontaneous caster with its own table, so the option changes '
     'nothing. ASK YOUR GM if your table reads it otherwise.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special '
     'belt holds one nonmagical tool, explosive or potion usable as a swift action. Keep a spare implement there? It is a tool, but whether '
     'drawing it counts is ASK YOUR GM. A potion is the safe choice.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for psychic casters (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read '
     'the full text in the Gambit rules; other world spells name class lists that don\'t include the occultist.'],
    weapon_talents('An occultist has 3/4 BAB and martial weapons, so a weapon occultist reaches the BAB 1 talents at 2nd. Talents don\'t combine '
                   'with caster tools: ASK YOUR GM whether legacy weapon counts as one.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no occultist errata. It changes feats only, so spells, '
              'mental focus, implements, focus powers and archetypes are untouched. It matters for the weapon and ray paths: Power Attack and '
              'Weapon Finesse are removed, Precise Shot comes before Point-Blank Shot, Weapon Focus covers a group, and Dodge absorbs Mobility.')

EITR_ROWS = [
    ['Power Attack, Cleave', 'Power Attack removed: Risky Strike (a combat option for BAB +1) gives the same trade to everyone. Cleave needs '
     'only Str 13 and BAB +1.', 'The weapon paths save a feat at 3rd. Furious Focus names Power Attack: ASK YOUR GM whether it works with '
     'Risky Strike.', 'App. I; App. II'],
    ['Weapon Finesse', 'Removed; finesse weapons always use Dex on attacks.', 'A Dex gish with a rapier or a ray occultist saves a feat.', 'App. IV'],
    ['Weapon Focus', 'Covers a whole fighter weapon group.', 'One feat covers every heavy blade (or every bow).', 'App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'The ray and bow paths take '
     'Precise Shot first.', 'Ch. 1 feat table'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for a melee occultist.', 'Table 2-2'],
    ['Shield Focus', 'Adds +4 AC against ranged attacks.', 'The sword-and-board tank and the battle host get a stronger feat.', 'Table 2-2'],
    ['Metamagic, Spell Focus, Augment Summoning, occultist feats', 'Unchanged.', 'No change for casters, summoners and focus builds.', 'Table 1-1'],
]
