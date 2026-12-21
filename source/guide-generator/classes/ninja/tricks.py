"""Ninja tome: every ninja trick (class-options group ninja-tricks), rated, and the rogue talents a ninja can take.

Each note was written from the trick's own text in builder-ref. Lvl is 2 (a ninja's first trick) unless the trick needs another
trick first or is a master trick (10th). Master tricks are not marked in the data: see Ask Your GM "Which tricks are master
tricks" in guide.py for the evidence used. One stored minimum disagrees with the text and follows the text here: Ki Charge
carries min 18, but its text names 18th only as the damage cap, so it is lvl 2.

Rogue talents come from the Core list (rogue-talents), through the Rogue Talent trick (and Advanced Talent for advanced ones).
"""
import re

SUFFIX = ('', ' (Su)', ' (Ex)', ' (Sp)', '* (Ex)', '* (Su)')


def find_trick(ref, name):
    """Ninja tricks are stored as "Name (Su)", "Name (Ex)" or "Name* (Ex)" (a few have no suffix)."""
    for s in SUFFIX:
        h = ref.find('option', name + s, group='ninja-tricks')
        if h:
            return h
    return None


def find_rogue_talent(ref, name):
    """A Core rogue talent, stored as "Name (Ex)" and the like."""
    for s in SUFFIX:
        h = ref.find('option', name + s, group='rogue-talents')
        if h:
            return h
    return None


KI = '''
5 | Vanishing Trick | Swift action, 1 ki: invisibility for 1 round a level. Your next attack is a sneak attack, then it ends. The reason to play a ninja. | lvl=2
4 | Shadow Clone | Standard action, 1 ki: 1d4 images as mirror image at your level. The best defense a d8 flanker can buy. | lvl=2
3 | Sudden Disguise | Swift action, 1 ki: disguise self for 1 minute a level. An infiltrator\'s staple. | lvl=2
4 | Flurry of Stars | Swift action, 1 ki, before a full attack with shuriken: two more throws at your highest bonus, all at –2. The shuriken ninja\'s engine. | lvl=2
3 | Ki Venom | Full-round action, 1 ki: a 24-hour injury poison (1d4 Str or Dex a round for Cha rounds, DC 10 + 1/2 level + Cha). More ki for d6, a mental score or a second save. Free poison every day. | lvl=2
3 | Hidden Name 859 | Once a day, immediate action, 1 ki: a Stealth check against the attacker\'s Perception turns a hit into a hit on an object, and you move and hide. Needs cover or concealment. | lvl=2
3 | Kamikaze | 1 ki: your weapons and unarmed strikes gain the vicious weapon ability for 1 round a level. More damage, some of it to you. | lvl=2
2 | Acrobatic Master | Swift action, 1 ki: +20 on one Acrobatics check. Tumble past anything. | lvl=2
2 | Darkvision | Standard action, 1 ki: darkvision 60 ft. for an hour. Less needed with a darkvision race. | lvl=2
2 | Feather Fall | Immediate action, 1 ki: feather fall at your level. | lvl=2
2 | Forgotten Trick | 2 ki plus the trick\'s cost: use a ninja trick you don\'t know for rounds equal to your level. Flexible but costly. | lvl=2
2 | Ki Charge | Standard action, 1 ki: a thrown weapon explodes in a 5-ft. burst, 1d6 fire plus 1d6 per 4 levels above 2nd (4d6 at 18th), Reflex half. | lvl=2
2 | Occulted Soul | 1 ki: nondetection on yourself at your level. Long-term protection from scrying. | lvl=2
2 | Greater Ki Venom | 2 more ki makes ki venom deal d8s or Con damage. Needs ki venom. | lvl=4
2 | Herbal Compound | Move action, 1 ki: +4 on Will saves for 10 minutes a level, at –2 AC and Reflex. Helps your weak save before a known fight. | lvl=2
2 | Deep Cover | A vigilante\'s dual identity and seamless guise; change identity as a move action for 1 ki. For an intrigue campaign. | lvl=2
2 | Breath of the Ancestors | Standard action, up to 2 ki: a 15-ft. cone (or 30-ft. line) of your sneak attack dice in one imperial dragon\'s energy, Reflex half (Int-based DC). Recharge 1d4 rounds. | lvl=2
1 | Ventriloquism | Swift action, 1 ki: ventriloquism for 1 minute a level. | lvl=2
1 | Strangler | No penalty with a scarf garrote; 1 ki on a grapple adds constrict for half your sneak attack dice. A grappling ninja is rare. | lvl=2
1 | Blood Debt | In Harm\'s Way free; 1 ki can later pass an attack on to the ally you saved. Fiddly. | lvl=2
1 | Redirect Force | Provoke on a combat maneuver and add the damage you take as a bonus. Niche and painful. | lvl=2
'''

RIDERS = '''
3 | Slow Reactions | A foe hurt by your sneak attack can\'t make attacks of opportunity for 1 round: move freely to the next flank. | lvl=2; ask={ASK}
3 | Pressure Points | 1 point of Str or Dex damage with every sneak attack. Adds up over a full attack. | lvl=2; ask={ASK}
2 | Bleeding Attack | Bleed equal to your sneak attack dice each round, until healed. Doesn\'t stack with itself. | lvl=2; ask={ASK}
1 | Ki Block | Sneak attack damage can stop a foe spending ki (Will negates). Only against monks and ninjas. | lvl=2; ask={ASK}
'''

BOMBS = '''
3 | Smoke Bomb | Standard action, 1 ki: a 15-ft.-radius smokestick cloud on yourself or thrown 20 ft. Escape and Stealth. The smoke gives concealment, which stops your own sneak attacks. | lvl=2
3 | Choking Bomb | Your smoke bombs stagger living creatures inside (Fort negates, DC 10 + 1/2 level + Cha) for 1d4 rounds. Needs poison bomb. | lvl=6
2 | Poison Bomb | Add one dose of an inhaled poison you own to a smoke bomb; it affects everyone in the smoke. Needs smoke bomb. | lvl=4
'''

FEATS = '''
4 | Rogue Talent | A rogue talent in place of a trick, as often as you like, but not one named like a ninja trick. See [[ch:talents]]. | lvl=2; ask={ASK_T}
4 | Combat Trick | A bonus combat feat. With BAB +1 at 2nd, Weapon Focus, Power Attack or Two-Weapon Fighting are all open. | lvl=2
3 | Weapon Training | Weapon Focus as a bonus feat. Opens [[Slashing Grace]] and Dazzling Display a feat early. | lvl=2
3 | Deadly Range | +10 ft. to your sneak attack range. Stackable. The shuriken and bow ninja\'s trick. | lvl=2
3 | Fast Stealth | Move at full speed with Stealth with no penalty. | lvl=2
3 | Wall Climber | A climb speed of 20 ft. on vertical surfaces. Permanent and free. | lvl=2
3 | Swift Poisoner | Apply poison to a weapon as a swift action. | lvl=2
2 | Style Master | A style feat you qualify for, as a bonus feat. | lvl=2
2 | Unarmed Combat Training | Improved Unarmed Strike as a bonus feat. Needed for deflect arrows and unarmed combat mastery. | lvl=2; ask={ASK_E}
2 | Deflect Arrows | The Deflect Arrows feat. Needs Improved Unarmed Strike and a free hand. | lvl=4; ask={ASK_E}
2 | Hidden Weapons | Add your level to Sleight of Hand to conceal weapons; draw hidden weapons as a move action. | lvl=2
2 | Arcane Backfire | A hit lets you make a UMD check to drain uses or charges (equal to your sneak attack dice) from a magic item the foe holds. | lvl=2
2 | Swarming Attack | Ratfolk only: while sharing a square with a swarming ally, +1 damage per sneak attack die that ally has. | lvl=2
2 | Many Guises | The vigilante social talent of that name. Needs deep cover. | lvl=4
1 | Snatch Arrows | The Snatch Arrows feat. Needs Improved Unarmed Strike and Deflect Arrows. | lvl=6; ask={ASK_E}
1 | High Jumper | Half the DC for high jumps. Needs acrobatic master. | lvl=4
1 | Slow Metabolism | Hold your breath twice as long; poisons strike half as often. | lvl=2
1 | Undetected Sabotage | Sabotage a device so no one notices without beating your Stealth check. | lvl=2
'''

MASTER = '''
5 | Invisible Blade | Vanishing trick becomes greater invisibility: it doesn\'t end when you attack, so every attack is a sneak attack. Needs vanishing trick. | lvl=10; ask={ASK_M}
4 | Evasion | No damage on a successful Reflex save against half-damage effects, in light or no armor. Needed for improved evasion. | lvl=10; ask={ASK_M}
4 | Advanced Talent | An advanced rogue talent in place of a trick (improved evasion only with evasion). See [[ch:talents]]. | lvl=10; ask={ASK_M}
4 | See the Unseen | Swift action, 1 ki: see invisibility at your level. Your answer to invisible foes, and the concealment they bring. | lvl=10; ask={ASK_M}
3 | Feat | Any feat you qualify for in place of a trick. | lvl=10; ask={ASK_M}
3 | Ghost Step | Swift action, 1 ki: pass through walls up to 5 ft. thick a level until the end of your turn. | lvl=10; ask={ASK_M}
3 | Assassinate | Study a target for a round (standard action), then a sneak attack while it is denied Dex can kill it (Fort, DC 10 + 1/2 level + Cha). Fails if it knows you are an enemy. | lvl=10; ask={ASK_M}
3 | Master Disguise | Sudden disguise lasts 10 minutes a level, or copies a specific person (Will save for those who know them). Needs sudden disguise. | lvl=10; ask={ASK_M}
3 | Unbound Steps | 1 ki: light steps walks on air, rising or falling. A flying move, once a round. | lvl=10; ask={ASK_M}
3 | Blinding Bomb | Smoke bombs blind living creatures for 1d4 rounds (Fort negates). Needs choking bomb; can\'t combine with it. | lvl=10; ask={ASK_M}
2 | Unarmed Combat Mastery | Unarmed strikes deal monk damage at your level –4 (stacking with monk levels). Needs Improved Unarmed Strike. | lvl=10; ask={ASK_M}
2 | Deadly Shuriken | Full-round action: one shuriken, all your attack rolls; each extra hit adds 1d6. Sneak attack applies once. Weaker than a full attack with flurry of stars. | lvl=10; ask={ASK_M}
1 | Shadow Split | 1 ki: an illusory double runs away in one direction (Will to see through). Needs shadow clone. | lvl=10; ask={ASK_M}
'''

COL = '''
4 | Acceleration of Form | Standard action, 1 ki: displacement and haste for 1 round per 2 levels. The text gives no level. | lvl=2; ask={ASK_M}
3 | Fractured Mirror | More shadow clones (one per 3 levels, up to eight), and you can send clones off to provide flanking. Needs shadow clone. | lvl=4; ask={ASK_M}
3 | Spiritual Companion | An improved familiar (calligraphy wyrm, pipefox, shikigami kami or spirit oni) at your level as wizard level. | lvl=2; ask={ASK_M}
3 | False Face | Change shape (any Small or Medium humanoid, alter self) while you have 1 ki. | lvl=2; ask={ASK_M}
2 | Kami Warden | Bodyguard and In Harm\'s Way free; 1 ki gives DR 10/cold iron and resistance 10 to three energies when you take a hit for an ally. | lvl=2; ask={ASK_M}
2 | All the Stars in the Sky | A set of 50 magic shuriken you buy never runs out, and can be upgraded like one weapon. Late-game gold saver for a thrower. | lvl=2; ask={ASK_M}
'''


def _base(n):
    return re.sub(r'\*|\s*\((Ex|Su|Sp)\)', '', n).strip()


def tricks(g, ref, ask):
    n = len(ref.options('ninja-tricks'))
    c = g.chapter('Ninja Tricks', f'All {n} ninja tricks and master tricks, rated, with the level each one needs', key='tricks')
    c.bottom('Take [[Vanishing Trick]] at 2nd: invisible for 1 ki, so your next attack is a sneak attack. Then [[Shadow Clone]] for defense, '
             '[[Combat Trick]] or [[Weapon Training]] for your style\'s feat, and [[Rogue Talent]] for anything the rogue list does better. At 10th '
             'take [[Invisible Blade]], then [[Evasion]], [[See the Unseen]] and [[Advanced Talent]] for improved evasion.')
    c.p(f'You get a trick at 2nd and every even level, and each one once unless its text says otherwise. Trick DCs are 10 + 1/2 ninja level + Cha '
        f'unless the text says otherwise. Lvl 10 marks a master trick; which tricks those are is Ask Your GM #{ask["master"]}. A ninja with the '
        f'[[Extra Ninja Trick]] feat gets one more. Archetype-only powers are rated with their archetype in [[ch:archetypes]].', 'small')
    fill = lambda s: (s.replace('{ASK}', str(ask['asterisk'])).replace('{ASK_T}', str(ask['talents']))
                      .replace('{ASK_E}', str(ask['eitr'])).replace('{ASK_M}', str(ask['master'])))
    rated = []
    for title, rows in (('Ki powers', KI), ('Sneak attack riders (marked * in the reference files)', RIDERS), ('Smoke bombs', BOMBS),
                        ('Feats, talents and passive tricks', FEATS), ('Master tricks (10th)', MASTER),
                        ('Chronicle of Legends tricks (no level given)', COL)):
        rated += c.rated('trick', fill(rows), title=title)
    c.h('Ki tricks at the table')
    c.table(['Trick', 'Action', 'Ki', 'Lasts'], [
        ['Ki pool: extra attack', 'Swift (in a full attack)', '1', 'That attack'],
        ['Ki pool: speed or Stealth', 'Swift', '1', '1 round'],
        ['Vanishing Trick', 'Swift', '1', '1 round a level, until you attack (invisible blade: no end on attack)'],
        ['Shadow Clone', 'Standard', '1', 'As mirror image'],
        ['Smoke Bomb', 'Standard', '1', 'As a smokestick'],
        ['Flurry of Stars', 'Swift', '1', 'That full attack'],
        ['Sudden Disguise', 'Swift', '1', '1 minute a level'],
        ['See the Unseen', 'Swift', '1', 'As see invisibility'],
        ['Ghost Step', 'Swift', '1', 'Until the end of your turn'],
        ['Acrobatic Master', 'Swift', '1', 'One check'],
        ['Feather Fall', 'Immediate', '1', 'As feather fall'],
        ['Hidden Name 859', 'Immediate', '1', 'Once a day'],
        ['Ki Charge', 'Standard', '1', 'One throw'],
        ['Acceleration of Form', 'Standard', '1', '1 round per 2 levels'],
        ['Hidden master', 'Standard', '3', 'As greater invisibility'],
    ], [0.3, 0.22, 0.08, 0.4], small=True)
    c.p('Most ki powers take your one swift action a round: plan which one you need before your turn.', 'small')
    c.h('Trick plans, 2nd to 20th')
    c.table(['Lvl', 'Vanishing blade', 'Shuriken storm', 'Infiltrator', 'Smoke master'], [
        ['2', 'Vanishing Trick', 'Flurry of Stars', 'Sudden Disguise', 'Smoke Bomb'],
        ['4', 'Shadow Clone', 'Vanishing Trick', 'Vanishing Trick', 'Poison Bomb'],
        ['6', 'Combat Trick (Shadow Strike)', 'Deadly Range', 'Deep Cover', 'Choking Bomb'],
        ['8', 'Rogue Talent (offensive defense)', 'Rogue Talent (sniper\'s eye)', 'Many Guises', 'Vanishing Trick'],
        ['10', 'Invisible Blade', 'Invisible Blade', 'Master Disguise', 'Blinding Bomb'],
        ['12', 'Evasion', 'Evasion', 'Invisible Blade', 'Invisible Blade'],
        ['14', 'See the Unseen', 'See the Unseen', 'Occulted Soul', 'Evasion'],
        ['16', 'Advanced Talent (improved evasion)', 'Advanced Talent (improved evasion)', 'Evasion', 'See the Unseen'],
        ['18', 'Advanced Talent (opportunist)', 'Deadly Range', 'See the Unseen', 'Advanced Talent (improved evasion)'],
        ['20', 'Ghost Step', 'Ghost Step', 'Advanced Talent (improved evasion)', 'Ghost Step'],
    ], [0.06, 0.235, 0.235, 0.235, 0.235], small=True)
    c.p('Each column matches a Build Path in [[ch:build-paths]]. Master tricks (10th on) can also be ordinary tricks: a late Shadow Clone or '
        'Wall Climber is always legal.', 'small')
    have = {e.name for e in rated}
    missing = sorted(_base(r['n']) for r in ref.options('ninja-tricks') if _base(r['n']) not in have)
    assert not missing, f'ninja tricks not rated: {missing}'


TALENTS = '''
4 | Offensive Defense | A melee sneak attack gives +1 dodge AC per sneak attack die for a round. Official FAQ: likely only against that foe. |
3 | Surprise Attack | Foes are always flat-footed to you in the surprise round, even after they act. |
3 | Finesse Rogue | Weapon Finesse as a bonus feat: saves a feat for every Dex ninja. | eitr=X:Weapon Finesse is removed by EitR, so this does nothing. ASK YOUR GM.; ask={ASK_E}
3 | Sniper\'s Eye | Ranged sneak attacks within 30 ft. against foes with concealment (not total). Fixes the ninja\'s concealment problem for a thrower. |
3 | Resiliency | Once a day, temporary hit points equal to your level when you drop below 0. |
3 | Unwitting Ally | Swift action, Bluff against Sense Motive: a foe counts as your ally for flanking. Bluff is a class skill. |
2 | Befuddling Strike | A sneak attack gives the foe –2 on attacks against you for 1d4 rounds. |
2 | Positioning Attack | Once a day after a melee hit, move 30 ft. without provoking to another square next to that foe. |
2 | Swift Poison | Apply poison as a move action. The [[Swift Poisoner]] trick makes it a swift action. |
2 | Ki Pool | A ninja with a ki pool gains half her Wisdom bonus (minimum 1) as bonus ki, and +10 ft. movement for 1 ki. |
2 | Minor Magic | A sorcerer/wizard cantrip three times a day (Int 10). [[Detect Magic]] is the usual pick. |
2 | Major Magic | A 1st-level sorcerer/wizard spell twice a day (Int 11, minor magic first). Needed for dispelling attack. |
2 | Trap Spotter | An automatic Perception check when you come within 10 ft. of a trap. A ninja has no trapfinding. |
2 | Charmer | Roll Diplomacy twice once a day (more every 5 levels). |
2 | Honeyed Words | Roll Bluff twice once a day (more every 5 levels). |
2 | Fast Getaway | After a sneak attack, withdraw as a move action. |
2 | Deadly Cocktail | Two doses of poison on one weapon. |
2 | Underhanded | +4 to conceal a weapon; a surprise-round sneak attack with it deals maximum damage. |
2 | Assault Leader | Once a day when you miss a flanked foe, an ally flanking it makes a melee attack as an immediate action. |
2 | Distracting Attack | Give up a melee sneak attack\'s damage to make the foe flat-footed against one ally until your next turn. |
2 | Powerful Sneak | –2 on attacks for a full attack, and 1s on sneak attack dice count as 2s. |
2 | Another Day | Once a day, a 5-foot step as an immediate action to dodge a melee blow that would drop you to 0. Staggered next turn. |
2 | Redirect Attack | Once a day, a melee hit on you is rerolled against an adjacent creature. |
2 | Knock-Out Blow | Once a day, trade a sneak attack\'s dice for unconsciousness for 1d4 rounds. |
2 | Fast Picks | Open a lock as a standard action. |
2 | Quick Disable | Disarm traps in half the time. |
2 | Canny Observer | +4 Perception to overhear and to find hidden doors, objects and traps. |
2 | Hard to Fool | Roll Sense Motive twice once a day (more every 5 levels). |
2 | Black Market Connections | Treat settlements as one size bigger for magic items. |
2 | Firearm Training | Exotic Weapon Proficiency (firearms). |
1 | Expert Leaper | Jumps always count as running starts: your ki pool already gives that. |
1 | Ledge Walker | Narrow surfaces at full speed. Light steps does more from 6th. |
1 | Stand Up | Stand up as a free action (still provokes). |
1 | Strong Impression | Intimidating Prowess: Str to Intimidate, rarely your stat. |
'''

ADVANCED = '''
4 | Improved Evasion | Half damage even on a failed Reflex save. Needs evasion (a master trick) first. | lvl=12
3 | Opportunist | Once a round, an attack of opportunity against a foe an ally just hit in melee. A sneak attack if you flank. | lvl=10
3 | Crippling Strike | 2 Strength damage with every sneak attack. | lvl=10
3 | Slippery Mind | A second save, a round later, against a failed enchantment. Will is your weak save. | lvl=10
3 | Defensive Roll | Once a day, a Reflex save halves a blow that would drop you to 0 or fewer hit points. | lvl=10
2 | Dispelling Attack | A sneak attack dispels the lowest-level spell on the foe. Needs major magic. | lvl=10
2 | Skill Mastery | Take 10 under stress on 3 + Int skills. | lvl=10
2 | Hide in Plain Sight | Stealth while observed, in one favored terrain. Its own text calls it an advanced talent. | lvl=10
2 | Unlock Ki | Its own text calls it advanced. 2 ki, swift action: one skill's unlocks for 1 minute. The ki pool boost names the rogue's ki pool talent, so read that part with your GM. | lvl=10
1 | Glib Facade | Its own text calls it advanced. Glibness once a day. Needs innocent facade, which needs minor magic. | lvl=10
'''


STRIKES = '''
4 | Petrifying Strike | 2 Dexterity damage with every sneak attack. Not marked advanced in its text, so it is open from 2nd. |
3 | Hamstring Strike | Trade a sneak attack's dice: the foe falls prone and cannot take move actions next turn. Fortitude negates (DC 10 + 1/2 level + Dex). |
3 | Silencing Strike | A sneak attack mutes the foe for 1 round, Will negates (Cha-based DC). Half your level in uses a day. A caster's nightmare. |
3 | Hunter's Surprise | Once a day, pick an adjacent foe: sneak attack on every attack against it until the end of your next turn. |
3 | Shadow Duplicate | Once a day (more every 5 levels), immediate action when hit: one mirror image that may soak that very hit. |
3 | Underhanded Trick | Improved Dirty Trick as a bonus feat with no prerequisites. A blinded foe cannot clear it the first round. |
2 | Unbalancing Trick | Improved Trip as a bonus feat with no prerequisites, and Greater Trip open from 6th. |
2 | Set-Up | Trade a melee sneak attack's dice: an adjacent ally's next melee attack treats the foe as flanked. |
2 | Sneaky Maneuver | In place of sneak attack damage, take –2 on the attack and try a dirty trick, disarm, steal, sunder or trip as a swift action. |
2 | Hidden Tarot Strike | Once a day (more at 15th and 20th), a Hidden Tarot card turns sneak attack dice into that much ability damage. Needs a Hidden Tarot deck. |
2 | Armor Piercer | Trade sneak attack dice to lower natural armor by that much until your next turn. |
2 | Obscuring Blow | Once a day, trade sneak attack damage for a 20% miss chance on all the foe's attacks. The DC uses Int. |
2 | Emboldening Strike | A melee sneak attack gives +1 on saves per 2 dice for 1 round. |
2 | Entanglement of Blades | A melee sneak attack stops the foe's 5-foot step until your next turn. |
2 | Disabling Stunt | Disable Device against a construct's CMD lets your sneak attack ignore its DR for 1 minute. Trained in Disable Device. |
2 | Feint from Shadows | Feint with a ranged weapon within 30 ft. while you have concealment (not total). |
2 | Stealth Stunt | With concealment, trade an attack of opportunity for a Stealth check: the foe is flat-footed against your next melee attack. |
2 | Bomber | Int-mod bombs a day (minimum 1) that deal your sneak attack damage. Low Int still gets one. |
1 | Bomber's Discovery | An alchemist bomb discovery. Needs bomber. | lvl=4
1 | Demand Attention | Trade sneak attack dice: Will or the foe watches only you, so allies can hide. |
1 | Ambuscading Grapple | A grapple on an unaware foe deals your sneak attack. |
1 | Focusing Attack | A melee sneak attack ends your own confused, shaken or sickened (one chosen each time you take it). |
1 | Mien of Despair | A demoralize or feint strips morale bonuses for 1d4+1 rounds. |
1 | Extinguishing Strike | A melee sneak attack puts out the foe's mundane lights. Good with darkness tricks. |
1 | Aligned Sneak Attack | Sneak attack lowers alignment-based DR by the number of dice. |
1 | Sever Alignment | Trade sneak attack damage to strip aligned DR, regeneration and aligned spells. Needs aligned sneak attack. | lvl=4
1 | Sacred Sneak Attack | Sneak attack counts as good against undead and evil outsiders. Good alignment only. |
1 | Stem the Flow | Trade 3d6 of sneak attack to stop a foe channeling energy. |
1 | Resonating Rumbles | Trade 3 dice to switch off a foe's tremorsense. |
1 | Shadow's Chill | Part of melee sneak attack damage becomes cold. Needs cold resistance from a racial trait. |
1 | Improved Shadow's Chill | All melee sneak attack damage becomes cold. Needs shadow's chill. | lvl=4
1 | Confounding Blades | A melee sneak attack stops the foe's attacks of opportunity. It needs the slow reactions rogue talent, which a ninja cannot take (its name matches a trick). ASK YOUR GM. |
1 | Deadly Sneak | 1s and 2s count as 3s with powerful sneak. Needs powerful sneak. | lvl=4
1 | Swimming Stunt | Underwater, trade sneak attack dice to cut a foe's held breath. |
1 | Flying Stunt | A Fly check while charging from above adds Dex as precision damage. |
1 | Card Sharp | Deadly Dealer as a bonus feat: thrown cards count as darts. Shuriken are better. |
1 | Combat Swipe | Improved Steal as a bonus feat. |
1 | Weapon Snatcher | Sleight of Hand in place of disarm. |
1 | Dance of Disorienting Shadows | Perform (dance) in place of reposition. |
1 | Careful Stab | Precision damage can leave a foe stable at –1 hp. |
1 | Snap Shot | Act first in the surprise round, but only a ranged attack action. | 
'''

DEFENSE_T = '''
2 | Castling | Soft cover from creatures your size or larger counts as cover. |
2 | Against the Wall | You flank any foe next to a stone wall. Dungeon only, but no ally needed. |
2 | Escaping Stunt | Escape Artist in place of a Reflex save against entangle, and in place of CMD against grapples. Trained in Escape Artist. |
2 | Fast Tumble | Tumbling at full speed through threatened squares costs no +10 DC. |
2 | Stony Skin | DR 2/adamantine, +1 each time you take it again (three times at most). |
2 | Hard Minded | A free save each round to disbelieve illusions you see, and a second save a round later against other illusions. |
1 | Acrobatic Stunt | Once a day when flanked, an Acrobatics check moves you 5 ft. out of the flank. Trained in Acrobatics. |
1 | Maneuvering Dodge | A big foe's miss gives +2 (+4 at 8th) on Acrobatics, Climb, Fly and Swim for a round. |
1 | Fortified Position | Cover bonuses to Reflex also apply to Fortitude. |
1 | Rogue Crawl | Move at half speed while prone. |
1 | Got Your Back | Spend an attack of opportunity to aid a flanking ally's attack. |
1 | Acrobatic Assist | Spend an attack of opportunity to aid an ally's Acrobatics. |
1 | Heads Up | An adjacent ally shares your Perception result. |
1 | Without a Trace | After evasion saves you, hide as an immediate action (–20, +1 per damage die). Needs evasion, a master trick. | lvl=10
1 | Sacrifice Self | Give up evasion to halve an adjacent ally's damage. Needs evasion, a master trick. | lvl=10
1 | Shove Aside | –4 on your save for +4 on an adjacent ally's. Needs evasion, a master trick. | lvl=10
1 | Reflexive Shadow Shield | Once a day, brief cold or electricity resistance. Needs resiliency. | lvl=4
1 | Pierce the Darkness | Blindsense 5 ft., only against creatures hidden by darkness or your blindness. |
'''

SHADOW_T = '''
3 | See in Darkness | See through any darkness, even magic. Needs darkvision first. Pairs with darkness from gloom magic. |
2 | Gloom Magic | Darkness twice a day that does not block your sight. Int 12 and minor magic first. | lvl=4
2 | Greater Gloom Magic | Deeper darkness once a day, same benefit. Int 13, gloom magic and minor magic first. | lvl=6
2 | Hidden Mind | Nondetection on yourself at your level. |
2 | Scry Slip | Scrying on you needs a caster level check (DC 15 + level). |
2 | The Whole Time | Use wands and scrolls of invisibility, greater invisibility and vanish as if on your list. If revealed, Bluff or Disguise to look innocent. |
2 | False Attacker | After striking from hiding, Bluff to blame someone else. Keep cover or concealment and you stay hidden. |
2 | Eerie Disappearance | Full-round move to cover or concealment, then Stealth to lose watchers and demoralize foes within 60 ft. 6th level. | lvl=6
1 | Umbral Gear | Make tools or a light weapon from shadow in dim light, 10 + level minutes a day. |
1 | Cloying Shades | Teleporting by dimension door entangles adjacent foes. Needs dimension door as a spell or spell-like ability first. |
1 | Scrying Familiarity | Roll twice against scrying, and Stealth to dodge a sensor you notice. |
1 | Shades of Gray | Undetectable alignment at will while conscious. |
1 | Stealthy Sniper | Sniping costs –10 Stealth, not –20. A thrower who hides between throws. |
1 | Camouflage | +4 Stealth in matching foliage, 1 minute to prepare. |
1 | Dampen Presence | Dampen Presence as a bonus feat. |
'''

POISON_T = '''
2 | Signature Poison | +2 DC with one chosen poison. Can be taken again for other poisons. |
2 | Knockout Queen | Once a day, make drow poison at 25 gp a dose (1 per 3 levels). It spoils in 24 hours. |
2 | Toxic Regurgitation | Hold a swallowed poison and spit it as a 10 ft. ranged touch. |
1 | Lasting Poison | One application lasts two hits, but saves get +2. |
1 | Accurate Poisoner | Trade sneak attack damage for +2 to a poison's duration. |
1 | Lingering Poison | Delay a poison's onset by up to a day. |
1 | Suppress Poison | A second save against a poison you just failed delays it. |
1 | Iron Guts | +1 against ingested poison, +4 against nausea and sickness. |
1 | Developed Poison Immunity | Immune to one animal or plant poison you survived. |
1 | Disease Use | Smear filth on a weapon for filth fever. |
'''

MAGIC_T = '''
2 | Shrinewalk | Word of recall once a day to a mark you set in a city. |
2 | Founders' Blessing | Once a day, a luck bonus equal to your level in one untrained skill for 8 hours. |
1 | Expert Cypher | Fast deciphering, and Int for Use Magic Device. A ninja uses Cha anyway. |
1 | Spell Storing | Hold one harmless 2nd-level spell cast on you and release it later. 1 rank of Use Magic Device. |
1 | Occult Dungeoneer | Five utility spells count as on your list for items. Knock once a day. |
1 | Eldritch Conduit | Use two wands, scrolls or potions at once and take one's effect at the other's caster level. |
1 | Wild Magic | One druid cantrip three times a day. Wis 10. |
1 | Familiar | A familiar at wizard level = your level –4. Minor and major magic first. | lvl=6
1 | Innocent Facade | Innocence once a day. Minor magic first. | lvl=4
1 | Demon Lantern | Swap dancing lights for a one-target hypnotic pattern. Minor magic with dancing lights. | lvl=4
1 | Hidden Name 358's Mysticism | Psychic Sensitivity as a bonus feat. |
1 | Grig Jig | Once a day, Perform (dance) makes a humanoid dance with you. Int 12. |
1 | Grit | Amateur Gunslinger and one grit feat. Firearm training first. | lvl=4
1 | Stalker Talent | One vigilante talent as a 10th-level stalker. Asterisked talents do not work with your sneak attack. |
'''

SKILL_T = '''
2 | Rapid Perception | Search as a swift action, and invisibility's Stealth bonus is halved against you. |
2 | Coax Information | Bluff or Diplomacy in place of Intimidate to make someone act friendly. |
2 | Face in the Crowd | –2 (–4 in a crowd) on Perception and Sense Motive against your Bluff, Disguise, Sleight of Hand and Stealth among people. |
2 | Innocuous Servant | +2 (+4 at 8th) to pass as a servant, and quiet information gathering. |
1 | Just a Face in the Crowd | Half your level on Disguise and Perception with 10 or more creatures of your size within 30 ft. |
1 | One of Those Faces | Disguise self for 10 minutes a level a day, free, where sudden disguise costs ki. |
1 | Aligned Disguise | Fake your alignment aura while using disguise self as a spell-like ability. |
1 | Convincing Lie | People you fooled repeat your lie with your Bluff. |
1 | False Friend | +4 Bluff to claim you know someone. |
1 | Follow Along | Pretend to fail a save against enchantment, and the caster is flat-footed to your first attack. |
1 | Master of Disguise | +10 on one Disguise check a day. |
1 | Quick Disguise | Disguises in a round or a minute. |
1 | Obfuscate Story | Diplomacy to muddle a witness's account. |
1 | Steal the Story | Turn a muddled story into a penalty for the teller. Needs obfuscate story. | lvl=4
1 | Rumormonger | Bluff to spread rumors through a town. |
1 | Claimed Turf | The renown social talent, and more social talents later. |
1 | Hidden Wanderer Gangs Smuggler | Easy forgeries and bribes, and an edge in urban pursuits. |
1 | Deft Palm | Conceal a weapon in plain sight with Sleight of Hand. |
1 | Fast Fingers | Roll Sleight of Hand twice once a day (more every 5 levels). |
1 | Rapid Boost | The same as fast fingers. |
1 | Scavenger | Pick up and stow as one swift action. |
1 | Peerless Maneuver | Roll Acrobatics twice once a day (more every 5 levels). |
1 | Esoteric Scholar | One untrained Knowledge check a day. |
1 | Thoughtful Reexamining | Reroll Knowledge, Sense Motive or Perception once a day. |
1 | Guileful Polyglot | Two or four more languages. |
1 | Green Tongue | One extra planar language and talk to magical beasts. |
1 | Philologist | Reroll Linguistics to decipher. |
1 | Follow Clues | Track with Perception. |
1 | Swift Tracker | Track at full speed. |
1 | Survivalist | Heal and Survival as class skills. |
1 | Favored Terrain | A ranger favored terrain. 5th level. | lvl=5
1 | Terrain Mastery | A favored terrain that does not grow. |
1 | Quick Scrounge | Search faster. |
1 | Wall Scramble | Roll Climb twice. |
1 | Climbing Stunt | Climb at full speed for –10. |
1 | Strong Stroke | Roll Swim twice. |
1 | Hold Breath | Hold your breath 2 rounds longer. |
1 | Rope Master | Better rope climbing and balancing. |
1 | Riding Stunt | Better riding. |
1 | Getaway Artist | Fly, Handle Animal and Ride as class skills, +2 driving. |
1 | Getaway Master | +10 drive checks. Needs getaway artist. | lvl=4
1 | Thrill of the Chase | A reroll in chases, and Run as a bonus feat. |
'''

TRAP_T = '''
1 | Hairpin Trick | Disable Device with improvised tools, or none at –4. |
1 | Papercraft Tools | A card works as thieves' tools once. |
1 | Last Ditch Effort | Once a day, a second try when you set off a trap. |
1 | Cunning Trigger | Set off your own trap as a swift action. |
1 | Frugal Trapsmith | Traps cost 75%. |
1 | Quick Trapsmith | Set a small trap in a round. |
'''

NARROW_T = '''
2 | Vicious Claws | (Catfolk only) d8 sneak attack dice with claws. Needs the cat's claws trait. |
1 | Deadly Scratch | (Catfolk only) Poison your claws safely. Needs cat's claws and poison use. |
1 | Graceful Faller | (Catfolk only) Land on your feet. |
1 | Nimble Climber | (Catfolk only) +4 Climb. |
1 | Disarming Luck | (Catfolk only) Reroll a badly failed Disable Device once a day. |
1 | Single-Minded Appraiser | (Catfolk only) Take 10 to appraise gems. |
1 | Grazing Shot | (Drow) One hand crossbow shot hits two foes for 1 damage each, and the poison hits both. |
1 | Extra Earthcraft | Needs earthcraft, which a ninja does not have. |
1 | Bardic Pretender | Counts as inspire competence for prestige classes only. |
1 | Sneak Training | Counts as rogue sneak attack for prestige classes. You already have sneak attack. |
1 | Poison Use | You already have poison use. |
1 | Ninja Trick | For rogues. A ninja already picks tricks. |
1 | Master Tricks | For rogues. A ninja already gets master tricks. |
'''


def talents(g, ask):
    c = g.chapter('Rogue Talents for Ninjas', 'Through the rogue talent trick and the advanced talent master trick', key='talents')
    c.bottom('[[Rogue Talent]] gives any rogue talent not named like a ninja trick; it can be taken many times. [[Offensive Defense]] and '
             '[[Surprise Attack]] are the strong ones for a fighter, [[Sniper\'s Eye]] for a thrower. At 10th, [[Advanced Talent]] opens '
             '[[Improved Evasion]] (after the evasion master trick), [[Opportunist]] and [[Crippling Strike]].')
    c.p(f'Talents named like a ninja trick are not allowed: bleeding attack, combat trick, fast stealth, feat, slow reactions and weapon training. '
        f'Rows below are the Core versions; whether the Unchained rewrites count, which talents are advanced, and how talents that count rogue '
        f'levels count a ninja\'s, are Ask Your GM #{ask["talents"]}. Every other rogue talent in the refs is rated after the advanced list, so the list here is complete.', 'small')
    fill = lambda s: s.replace('{ASK_E}', str(ask['eitr']))
    c.rated('talent', fill(TALENTS), title='Rogue talents (from 2nd, one per rogue talent trick)')
    c.rated('talent', fill(ADVANCED), title='Advanced talents (from 10th, one per advanced talent master trick)')
    c.h('Every other rogue talent')
    c.p('The Rogue Talent trick allows any rogue talent, so the whole list is here. Most are narrow: the good ones are rated 3 or more. '
        'Talents that need another talent first carry the level you can reach them at.', 'small')
    c.rated('talent', STRIKES, title='Sneak attack riders and combat talents')
    c.rated('talent', DEFENSE_T, title='Defense and movement')
    c.rated('talent', SHADOW_T, title='Darkness, hiding and anti-scrying')
    c.rated('talent', POISON_T, title='Poison')
    c.rated('talent', MAGIC_T, title='Magic and odd powers')
    c.rated('talent', SKILL_T, title='Skills and social')
    c.rated('talent', TRAP_T, title='Traps and tools')
    c.rated('talent', NARROW_T, title='Race-only and not for ninjas')
