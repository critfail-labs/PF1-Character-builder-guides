"""Legendary Samurai tome: techniques, kiai arts, social talents, archetypes and alternate features.

Facts are from data/third-party/legendary-samurai.json. Social talent levels: the class counts its level as the vigilante level.
"""
from . import numbers


def techniques(g, ref, ask):
    c = g.chapter('Iaijutsu Techniques', 'The rider on every strike: slashes change the foe, cuts change the reach', key='techniques')
    c.bottom('At 1st take [[Nightmare Slash]] or [[Utility Slash]], and add [[Ranged Cut]] soon. Add [[Hindering Slash]] as a feat at 7th and [[Soul '
             'Slash]] at 9th. From 10th you use a slash and a cut together, so own at least one good cut by then.')
    c.p('You gain a technique at 1st, 5th, 9th, 13th and 17th. Each [[Extra Iaijutsu Technique]] feat adds one, and so does every six levels of '
        'the favored class bonus. Lvl is the earliest level the technique can be taken.', 'small')
    c.rated('technique', f'''
5 | Nightmare Slash | Will or shaken for Cha rounds. From 8th also frightened for 1 round, from 14th cowering, then frightened. No use against foes immune to fear. | lvl=1; save=Will
5 | Utility Slash | No save: a free trip, disarm, sunder, reposition or bull rush with no attack of opportunity. From 8th it counts as the Greater feat, so a tripped foe provokes from your whole party. | lvl=1; save=none (CMD)
5 | Hindering Slash | Reflex or staggered 1 round, stunned from 12th, paralyzed then staggered from 18th. Takes a foe\'s turn away. | lvl=6; save=Reflex; ask={ask["typo"]}
5 | Soul Slash | Reflex or 2 negative levels, 3 from 16th. Stacks with every hit. | lvl=9; save=Reflex
5 | Death Slash | Reflex or die. A death effect, so some foes are immune. | lvl=17; save=Reflex
4 | Bloody Slash | No save: bleed equal to 1/2 level + Cha. Best early in a long fight. | lvl=5; save=none
4 | Crippling Slash | Reflex or 1d4 Str or Dex damage, 1d6 from 12th, 1d8 from 18th. It adds up. | lvl=5; save=Reflex
4 | Armor-rending Slash | Reflex or –2 AC for Cha rounds, –4 from 6th, –6 from 12th. Sets up full attacks for everyone. | lvl=1; save=Reflex
4 | Forceful Slash | A free bull rush with no attack of opportunity. From 8th a pushed foe also falls prone, from 16th staggered. | lvl=1; save=none (CMD)
4 | Lethargy Slash | Fortitude or fatigued for Cha rounds, exhausted from 8th, staggered too from 14th. Aim it at casters, not brutes. | lvl=1; save=Fortitude; ask={ask["typo"]}
4 | Dispelling Slash | A targeted dispel magic on each hit, greater from 14th. Once per creature per 24 hours. | lvl=9; save=none
4 | Limb-cutting Slash | Reflex or lose a limb: no flying, no casting with that arm, 1 Con bleed. | lvl=15; save=Reflex
3 | Hidden Slash | The foe may not notice it was cut, and you delay the damage for Cha minutes (hours from 12th, days from 18th). An assassin\'s story piece. | lvl=5; save=Perception
3 | Dimensional Slash | Reflex or teleported up to 30 ft., 60 ft. from 17th. Moves a foe to your allies or away from them. | lvl=13; save=Reflex
2 | Vacuum Slash | Pull a creature your size or smaller 5 ft. before you strike (Reflex), farther from 10th. Stepping closer usually does the same. | lvl=5; save=Reflex
''', title='Slashes (what happens to the foe)', extra='save')
    c.rated('technique', f'''
5 | Ranged Cut | Strike at 30 ft., 60 ft. from 6th, 120 ft. from 12th, with your melee attack and damage. Weapon dice one size smaller. The answer to flying and faraway foes. | lvl=1; save=none
4 | Tornado Cut | One attack roll against everyone adjacent, 10 ft. from 10th. Leave out Cha squares for allies. | lvl=1; save=none; ask={ask["vital"]}
4 | Flowing River Cut | Full round: move your speed without provoking and strike along the way. From 8th move twice your speed and strike two foes, from 16th any number. | lvl=1; save=none; ask={ask["vital"]}
4 | Long Cut | A 30-ft. line, 60 ft. from 11th: Reflex for half instead of an attack roll. Dice one size smaller. | lvl=5; save=Reflex half; ask={ask["vital"]}
4 | Explosive Cut | A 10-ft. burst within 60 ft., 20 ft. from 16th: Reflex for half. Dice one size smaller. With a slash from 10th it weakens a whole group. | lvl=9; save=Reflex half; ask={ask["vital"]}
3 | Lunging Cut | +5 ft. reach on the strike, 10 ft. from 10th. Doesn\'t stack with [[Lunge]]. Ranged Cut reaches farther. | lvl=1; save=none
''', title='Cuts (where the strike lands)', extra='save')
    c.rated('technique', f'''
4 | Bullet Slash | Gunblade Duelist only: fire the sword cane pistol as a free action with the strike. From 10th it rides along with another slash. | lvl=1; save=none; ask={ask["cane"]}
''', title='Archetype only', extra='save')
    c.h('Will it land?')
    c.table(['Level', 'Your DC', 'Fortitude', 'Reflex', 'Will'], numbers.save_rows(ref), [0.12, 0.16, 0.24, 0.24, 0.24],
            title='Typical monster saves, and the chance each one fails')
    c.p('Your DC assumes Cha 16 at 1st and a headband of +2 at 8th, +4 at 16th and +6 at 20th. Saves are the middle values for monsters of that '
        'Challenge Rating in the reference files. Will is the soft spot at low levels and Reflex from about 8th. [[Iaijutsu Expert]] adds '
        '10 percentage points to your main technique.', 'small')


def kiai(g, ask):
    c = g.chapter('Kiai Arts', 'Shouts that spend spirit; you learn every one of your level', key='kiai')
    c.bottom('You don\'t choose these: at 3rd, 7th, 11th, 15th and 19th you gain the whole set. The ratings say how often each is worth your '
             'spirit. They need your voice, so [[Silence]] stops them (all but [[Regroup]]).')
    c.rated('kiai', '''
5 | Follow My Lead | 1 spirit, free, when you hit: allies within 60 ft. add 1/2 your level to damage against that foe for Cha rounds. The more they attack, the better. | lvl=3
5 | Soul-Rending Shout | Standard, 1 spirit: demoralize every enemy within 60 ft., even those immune to fear. 1 more spirit makes them frightened. A move action for 2 spirit. | lvl=3
4 | To Your Last Breath | Swift, 1 spirit: temporary hit points equal to level + Cha for Cha rounds. With 2 spirit, 1/2 level more each turn. | lvl=7
4 | Ghost Blade | Free, 1 spirit: your weapon is ghost touch and you ignore blur, invisibility and other miss chances of your challenge target. 2 spirit: against everyone. | lvl=7
4 | Spirit Charge | Full round, 1 spirit: pass 60 ft. through anything and cut everyone you go by, each with its own slash. A standard action for 2 spirit. | lvl=11
4 | Rebuke Sorcery | Immediate, 2 spirit: you and allies within 60 ft. add your Cha to saves against spells for 1 round a level. Use it before the first spell. | lvl=15
4 | Yojimbo\'s Presence | Move, 2 spirit: swap places with any ally within 60 ft. who is attacked, and strike the attacker first. | lvl=15
4 | Shogun\'s Demand | Standard, 3 spirit: for 1 minute no flying, no teleporting, no illusions and no leaving a 60-ft. field. | lvl=19
3 | Regroup | Standard, 1 spirit: freedom of movement for you, and allies may move 60 ft. toward you. 2 spirit teleports them. Gets a party out of trouble. | lvl=11
3 | Duty\'s Call | Standard, 1 spirit: touch an ally under a fear effect for a new save with your Cha as a bonus. | lvl=3
3 | Duty\'s Call, Charm | Duty\'s Call works on charms. | lvl=7
4 | Duty\'s Call, Compulsion | Duty\'s Call works on compulsions, such as dominate person. This one saves lives. | lvl=11
3 | Duty\'s Call, Possession | Duty\'s Call works on possession. | lvl=15
3 | Duty\'s Call, Mind | Duty\'s Call works on any mind-affecting effect. | lvl=19
''', sort=True)
    c.callout('note', 'Two powers called Spirit Charge',
              'The class feature at 7th level doubles the spirit you gain from a strike. The kiai art at 11th is a ghostly dash. They share a '
              'name and nothing else.')


def social(g, ask):
    c = g.chapter('Social Talents (Warrior\'s Grace)', 'Vigilante social talents at 2nd, 6th, 10th, 14th and 18th', key='social')
    c.bottom('These help between fights. Take [[Social Grace]] for Intimidate or Diplomacy first and let the campaign decide '
             'the rest. If yours is all fighting, trade warrior\'s grace for rogue talents or shifter aspects ([[ch:alternates]]).')
    c.p(f'Your level counts as your vigilante level. Samurai\'s renown gives you the renown talents free at 3rd, 8th and 14th. Five more names on '
        f'the class list have no text in the reference files (Ask Your GM #{ask["talents"]}).', 'small')
    c.rated('social', '''
4 | Social Grace | +4 on one Int, Wis or Cha skill, such as Intimidate or Diplomacy (not Perception or Use Magic Device). It counts whenever you are in your social identity, which for you is always. Another skill at 5th and every four levels. | lvl=2
3 | Gossip Collector | Gather information in 1d4 × 10 minutes where you are known. | lvl=2
3 | Loyal Aid | In your area of renown, +1/2 level on Diplomacy to gather information, and allies who spread false trails for you. | lvl=6
3 | Celebrity Discount | 10% off items of 500 gp or less in your area of renown. The limit rises to 2,000 gp with great renown and 8,000 gp with incredible renown. | lvl=6
3 | Safe House | A hidden refuge in your area of renown, up to 10 ft. a side per level. | lvl=2
3 | Well-Known Expert | Take 10 to aid another on Appraise, Craft and Knowledge checks, and +1/2 level on Bluff to seem an expert. | lvl=2
2 | Feign Innocence | The effect of an innocence spell in your area of renown. | lvl=6
2 | Celebrity Perks | Free meals, lodging and small gifts in your area of renown. | lvl=6
2 | Triumphant Return | Three days in place of a week to win back renown somewhere you had it. The gate to Instant Recognition. | lvl=6
2 | Instant Recognition | Four hours to move your renown to a new community. Needs incredible renown and Triumphant Return. | lvl=14
''')


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 10 archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('[[Ancestral Inheritor]] is the strongest: a full eidolon that fights with your weapons beside you. [[Ronin]] is the most flexible, '
             'since it can swap the challenge it can\'t use for something better. [[Oni Warrior]], [[Yumi Sniper]] and [[Master Striker]] change '
             'the weapon you strike with.')
    c.p('Two archetypes or alternate features combine only if they don\'t replace or change the same thing, except where a text says so.', 'small')
    c.rated('archetype', f'''
5 | Ancestral Inheritor | A biped eidolon at your full level that uses your weapon proficiencies. It can share your resolve, and from 4th you give it evolutions on the fly. No extra natural attacks. | replaces=challenge, kiai arts, banner, greater banner. changes resolve
4 | Ronin | No challenge, but you may trade it for any feature that replaces challenge, such as Weapon Training. Improved and Greater Dirty Trick free (2nd, 6th), rogue talents, uncanny dodge (4th, 10th). | replaces=determined (resolve), banner, greater banner. changes renown, warrior\'s grace
4 | Yojimbo | Name a bonded ally with your challenge: it gains your Cha as dodge AC against the foe, and you share resolve with it. Temporary hit points at 4th, DR/adamantine at 9th, take a blow for it at 5th. Challenge damage is halved. | replaces=banner, greater banner, dragon defense. changes challenge, resolve, greater resolve
4 | Oni Warrior | A barbarian\'s rage at full level and one rage power. Strike with any bludgeoning melee weapon and no sheath. Gore attacks from 6th. No cuts. | replaces=challenge, sheath control, sheathe block, advanced blade, iaijutsu mastery, last stand. changes weapon proficiencies, iaijutsu strike and technique
4 | Master Striker | Strike with your fists: a monk\'s unarmed damage, no sheath, and your Cha to AC in light or no armor. Take [[Improved Unarmed Strike]] yourself. | replaces=sheath control, sheathe block. changes proficiencies, iaijutsu strike; ask={ask["fist"]}
4 | Yumi Sniper | Strike with a bow. [[Precise Shot]] free. From 10th, two arrows with [[Rapid Shot]], both carrying the slash. No cuts. Challenge is melee only, so swap it for Studied Target. | replaces=sheath control, iaijutsu mastery. changes weapon proficiencies, iaijutsu strike and technique
4 | Soul Blade | A spirit weapon that grows to +5 and pays for itself. It stores spirit between fights and gains some on critical hits. No challenge and no free Vital Strike. | replaces=challenge, advanced blade, last stand; ask={ask["soul"]}
3 | Steed Lord | A cavalier\'s mount at your full level. It moves, you strike. Weaker indoors. | replaces=unstoppable (resolve), all duty\'s call kiai arts; ask={ask["indoors"]}
3 | Gunblade Duelist | A free sword cane pistol: cut and shoot in one strike. No resolve and no cuts. | replaces=resolve, greater resolve, iaijutsu mastery. changes weapon proficiencies, sheath control, iaijutsu technique; ask={ask["cane"]}
- | Samurai Spherelord | Spheres of Power spellcasting in place of challenge, techniques and kiai arts. Not rated: the reference files don\'t hold the Spheres rules. | replaces=challenge, iaijutsu technique, kiai arts. changes proficiencies; ask={ask["spheres"]}
''', extra='replaces')


def alternates(g, ask):
    c = g.chapter('Alternate Features', 'All 16 one-for-one trades the class offers', key='alternates')
    c.bottom('[[Alternate feature: Weapon Training]] and [[Alternate feature: Studied Target]] are the good trades for challenge. For warrior\'s '
             'grace, take [[Alternate feature: Shifter Aspects]] or [[Alternate feature: Rogue Talents]] in a campaign with little talking. '
             'Kiai arts are rarely worth giving up.')
    A = 'Alternate feature: '
    c.rated('archetype', f'''
4 | {A}Studied Target | +1 on attacks, damage and your save DCs against one foe, rising to +5 against five foes. A move action, swift from 7th. Works with a bow, and with the Yumi Sniper. | show=Studied Target; replaces=challenge
4 | {A}Weapon Training | [[Weapon Focus]] at 1st, [[Weapon Specialization]] at 2nd, then +1 attack and damage from 5th, up to +4. Always on, against everyone. | show=Weapon Training; replaces=challenge
4 | {A}Shifter Aspects | Permanent animal aspects: Bull, Bear or Tiger add +2 to Str, Con or Dex, +4 at 8th and +6 at 15th. That saves a belt. | show=Shifter Aspects; replaces=warrior\'s grace; ask={ask["shifter"]}
4 | {A}Rogue Talents | A rogue talent at 2nd and every four levels, advanced ones from 10th. The advanced talent "feat" can even buy [[Extra Iaijutsu Technique]]. | show=Rogue Talents; replaces=warrior\'s grace
4 | {A}AC Bonus | Cha to AC with no armor, +1 at 4th and every four levels. Works on touch attacks and when flat-footed. | show=AC Bonus; replaces=armor proficiencies
4 | {A}Samurai\'s Finesse | [[Weapon Finesse]] free with every one-handed slashing or piercing weapon you know, plus spears and the naginata. The strike loses its two-handed damage. | show=Samurai\'s Finesse; replaces=nothing. changes iaijutsu strike; eitr=4:Weapon Finesse is removed from the feat list, and a katana is not a light or agile weapon, so this feature is still what lets you use Dex. ASK YOUR GM.
4 | {A}Skirmisher\'s Strike | Move 10 ft., then strike with any slashing or piercing melee weapon, two-handed ones too. No sheath needed. | show=Skirmisher\'s Strike; replaces=nothing. changes iaijutsu strike
3 | {A}Bonus Feats | A combat feat at 3rd, 7th, 11th, 15th and 19th, as a fighter of your level. You lose every kiai art. | show=Bonus Feats; replaces=kiai arts
3 | {A}Spellcasting | Ranger or bloodrager spells from 4th, with Cha. Few and late, but useful wands open up. | show=Spellcasting; replaces=kiai arts
3 | {A}Elemental Focus | A kineticist\'s utility talents, paid for with spirit in place of burn. | show=Elemental Focus; replaces=kiai arts
2 | {A}Favored Enemy | +2 on attacks and damage against chosen creature types, more later. Only as good as your guess about the campaign. | show=Favored Enemy; replaces=challenge
2 | {A}Sneak Attack | +1d6, up to +5d6, in place of every technique. You give up what makes the class. | show=Sneak Attack; replaces=iaijutsu technique
2 | {A}Bardic Performance | Performances without inspire courage and the other good ones. | show=Bardic Performance; replaces=warrior\'s grace
2 | {A}Armor Proficiencies | All shields, tower shields included, but no heavy armor. | show=Armor Proficiencies; replaces=nothing. changes armor proficiencies
2 | {A}Weapon Proficiencies | Three exotic weapons of your choice, but you lose martial weapons. | show=Weapon Proficiencies; replaces=nothing. changes weapon proficiencies
- | {A}Combat Training | Spheres of Might combat talents in place of iaijutsu. Not rated: the reference files don\'t hold the Spheres rules. | show=Combat Training; replaces=iaijutsu strike, iaijutsu technique; ask={ask["spheres"]}
''', extra='replaces')
    c.h('Trades that go together')
    c.bullets([
        '**Samurai\'s Finesse + AC Bonus:** a Dex and Cha duelist in plain clothes. See [[The Unarmored Duelist]].',
        '**Samurai\'s Finesse + Skirmisher\'s Strike**, or **Samurai\'s Finesse + Yumi Sniper:** the text allows either pair, not all three.',
        '**Ronin + Weapon Training:** the Ronin can\'t use challenge, so the trade is free. See [[The Ronin]].',
        '**Yumi Sniper + Studied Target:** the bonus works at range, where challenge doesn\'t. See [[The Yumi Sniper]].',
        '**Steed Lord + Bonus Feats:** allowed by the text, with feats at 3rd, 11th and 19th only.',
    ])
