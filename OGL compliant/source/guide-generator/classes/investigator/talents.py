"""Investigator tome: investigator talents, and the alchemist discoveries and rogue talents they open.

Every talent row was checked against its text in builder-ref (class-option group investigator-talents; dump in /tmp/inv/talents.txt).
Minimum levels (lvl=) are the ones each talent's own text gives; talents come at 3rd and every odd level, so a talent that needs 6th
level is taken at 7th. The discovery list and the rogue talent list are the ones the alchemist discovery and rogue talent talents name.
"""


def talents(g, ask):
    c = g.chapter('Investigator Talents', 'Every talent, rated, by what it does: study, inspiration, skills and the rest', key='talents')
    c.bottom('Take [[Quick Study]] first, at 3rd: studying as a swift action lets you full attack the same turn. Then a strike talent you will use '
             'every fight ([[Sapping Offensive]] at 5th, [[Toppling Strike]] or [[Combat Inspiration]] at 9th), [[Amazing Inspiration]] at 7th, '
             'and [[Alchemist Discovery]] for infusion or mutagen if your build wants them. Skill builds take [[Expanded Inspiration]] early.')
    c.p('You gain a talent at 3rd and every odd level after; each can be taken once unless it says otherwise. Talents marked * add an effect to '
        'studied combat or studied strike: only one applies to an attack, and you choose when the damage is dealt. Lvl is the level each talent\'s '
        'own text sets (taken at the next odd level). The [[Extra Investigator Talent]] feat buys more.', 'small')
    c.h('Studied combat and studied strike')
    c.rated('talent', '''
5 | Quick Study | Study as a swift action instead of a move action: study and full attack in the same turn. The investigator\'s best talent. | lvl=3
4 | Sapping Offensive | The studied foe you damage can\'t make attacks of opportunity for 1 round: move around it freely. | lvl=5
4 | Toppling Strike | A free trip, without provoking, against the foe your studied strike damages. Prone foes take –4 on melee attacks. | lvl=9
4 | Studied Defense | Put the study\'s insight bonus on your AC against the foe instead of on your attacks (the damage bonus stays). For a defensive tank. | lvl=9
3 | Sickening Offensive | The studied foe you damage is sickened for 1 round, no save. | lvl=7
3 | Domino Effect | A studied strike lets you study a foe adjacent to the first as a free action: two foes in one turn. | lvl=5
3 | Prolonged Study | Studied combat lasts twice your Int modifier in rounds. | lvl=13
3 | Timed Strike | +1 damage on the studied strike for each round you kept studying the foe. Small. | lvl=3
3 | Blinding Strike | Studied strike blinds permanently (Fort: dazzled 1d4 rounds). DC 10 + half level + Int. | lvl=17
3 | Confusing Strike | Studied strike confuses for 1d4+1 rounds (Fort: 1 round). Many types are immune. | lvl=19
3 | Numerical Strike | Once a day, a confirmed critical studied strike deals average damage; a second time for one inspiration. Better with the greater and masterful versions. | lvl=5
3 | Numerical Strike, Greater | Once a day, a confirmed critical studied strike deals maximum damage. Needs numerical strike. | lvl=13; db=Numerical Strike, Greater*
3 | Numerical Strike, Masterful | Both numerical strikes three times a day, free. Needs both. | lvl=17
3 | Slowing Strike | Studied strike: Fort or speeds drop by 5 ft. until healed. | lvl=7
3 | Didactic Strike | Give up the studied strike to show allies within 30 ft. a weak spot: each one\'s first hit adds a third of your level, or one ally deals your studied strike. A support pick. | lvl=3
2 | Deafening Strike | Studied strike deafens permanently (Fort: 1 round). | lvl=15
2 | Silencing Strike | Studied strike stops the foe speaking for 1d4+1 rounds (Fort: 1 round). Shuts down casters, but late. | lvl=15
2 | Repositioning Strike | A free reposition, without provoking, against the foe your studied strike damages. | lvl=13
2 | Stealing Strike | A free steal, without provoking, after a studied strike. | lvl=13
2 | Iconclastic Strike | A free sunder after a studied strike; holy symbols and divine scrolls take maximum damage. | lvl=13
2 | Twilight Talon Improvisation | A dirty trick after a studied strike with an improvised weapon. It still provokes. | lvl=3
''', sort=True)
    c.h('Inspiration')
    c.rated('talent', '''
5 | Amazing Inspiration | Roll d8s instead of d6s for inspiration (2d8 at 20th). | lvl=7
5 | Combat Inspiration | Inspiration on attacks and saves costs one use instead of two. Makes the pool a combat resource. | lvl=9
4 | Expanded Inspiration | Free inspiration on trained Diplomacy, Heal, Perception, Profession and Sense Motive. Perception and Sense Motive every day. | lvl=3
4 | Underworld Inspiration | Free inspiration on trained Bluff, Disable Device, Disguise, Intimidate and Sleight of Hand. | lvl=3
4 | Tenacious Inspiration | Roll two inspiration dice and keep the higher. | lvl=13
3 | Unconventional Inspiration | Free inspiration on one skill of your choice (Use Magic Device or Stealth). | lvl=3
3 | Greater Combat Inspiration | Free inspiration on attacks with one weapon type while you have at least 1 point left. Needs combat inspiration. | lvl=19
3 | Inspired Intelligence | Free inspiration on all Knowledge, Linguistics and Spellcraft checks, even untrained. | lvl=3
3 | Inspirational Expertise | After a Knowledge check identifies a monster, one use gives allies within 30 ft. +4 insight on attacks against it for 1 round. | lvl=7
2 | Sustained Inspirational Expertise | Keep that bonus going a round at a time (it drops by 1 each round). | lvl=11
3 | Inspired Alertness | One use ignores being flat-footed. | lvl=3
3 | Empathy | Roll Sense Motive twice; once a day read a creature\'s surface thoughts (Will negates). | lvl=5
2 | Inspired Intimidator | Spend inspiration to lengthen a demoralize. | lvl=3
2 | Atheist Inspiration | Free inspiration on saves against divine spells. | lvl=3
2 | Hidden Agendas | Free inspiration on saves against divinations; better forgeries and secret messages. | lvl=11
''', sort=True)
    c.h('Skills, alchemy and utility')
    c.rated('talent', f'''
4 | Alchemist Discovery | One of ten alchemist discoveries, using your investigator level as alchemist level to qualify; can be taken again. Infusion and mutagen are the prizes. Rated in [[ch:discoveries]]. | lvl=3
4 | Rogue Talent | One rogue talent from a fixed list, at your class level; can be taken again. Rated in [[ch:discoveries]]. | lvl=3
3 | Device Talent | Use Magic Device untrained, and free inspiration on it when trained. How you use wands. | lvl=3; ask={ask["wands"]}
3 | Eidetic Recollection | Always take 10 on Knowledge; one use takes 20. | lvl=11
3 | Item Lore | Spellcraft identifies items without detect magic. | lvl=7
3 | Effortless Aid | Aid another as a move action, or a swift action for one use. | lvl=3
3 | Perceptive Tracking | Track with Perception instead of Survival. Trained in Perception. | lvl=3
3 | Numerical Alchemy | One use mixes an extract in 1 round instead of 1 minute. | lvl=3
3 | Numerical Alchemy, Greater | One use mixes an extract as a standard action. Needs numerical alchemy. | lvl=11
3 | Unbalancing Trick | Improved Trip free without prerequisites; Greater Trip\'s prerequisites met at 6th. With toppling strike. | lvl=3; eitr=3:Improved Trip is folded into Deft Maneuvers: agree what this talent grants. ASK YOUR GM.; ask={ask["eitr"]}
3 | Chronicler\'s Insight | With a MathFinder Chronicle, one use gives a benefit for hours: studied strike that beats DR (arcana, nature, planes, religion), half studied strike against creatures immune to sneak attack (dungeoneering), and more. | lvl=3
3 | The Whole Time | Use spell-trigger items of invisibility, greater invisibility and vanish; slip back into the crowd after attacking. | lvl=3; ask={ask["wands"]}
3 | Occult Dungeoneer | Use spell-trigger items of five detection and opening spells; knock once a day. | lvl=3; ask={ask["wands"]}
2 | Spell Storing | Hold one harmless 2nd-level spell cast on you, and release it on yourself later. 1 rank of Use Magic Device. | lvl=3
2 | One of Those Faces | Disguise self as a spell-like ability, 10 minutes a level a day; needs one of several listed traits. | lvl=3
2 | Anathema | One use turns a poison into an anathema that lowers one defense (DR, resistance, fast healing, speed or SR) of one creature type by 5. | lvl=3
2 | Greater Anathema | Lowers it by 10 and reaches DR/— and regeneration. Needs anathema. | lvl=3
2 | Lingering Venom | Your poisons need one more save to cure. | lvl=5
2 | Applied Engineering | Use Knowledge (engineering) for a Strength check to break things or a Perception check. | lvl=3
2 | False Spellcaster | Drink extracts covertly as oils and fake a spell with Bluff. | lvl=3
2 | Favored Beat | The renown social talent in one community. | lvl=3
2 | Just a Face in the Crowd | Half your level on Disguise and Perception in a crowd of 10. | lvl=3
2 | Eldritch Conduit | Use two potions, wands or scrolls at once, one at the other\'s caster level. | lvl=3
2 | Scrying Familiarity | Roll twice against scrying and to notice sensors. | lvl=3
2 | Castling | Soft cover from larger creatures counts as cover. | lvl=3
1 | Fortified Position | Cover\'s Reflex bonus also applies to Fortitude. | lvl=3
1 | Extra Earthcraft | Only with the earthcraft ability, which an investigator doesn\'t have. | lvl=3
''', sort=True)


def discoveries(g, ask):
    c = g.chapter('Discoveries and Rogue Talents', 'What the alchemist discovery and rogue talent talents open', key='discoveries')
    c.bottom('Through [[Alchemist Discovery]], take [[Infusion]] if you want to hand extracts to the party, or [[Mutagen]] for +4 to a physical '
             'score and +2 natural armor in a fight. Through [[Rogue Talent]], [[Fast Stealth]], [[Trap Spotter]] and [[Resiliency]] are the '
             'useful picks; most of the list is rated 2.')
    c.p('Each pick costs one investigator talent. You qualify for a discovery using your investigator level as alchemist level, and rogue talents '
        'use your class level as rogue level; you must meet their prerequisites. The sleuth, psychic detective, questioner and gravedigger can\'t '
        'take discoveries.', 'small')
    c.h('Alchemist discoveries')
    c.rated('discovery', f'''
4 | Infusion | Your extracts work for others: hand out heroism, haste (yours affects several creatures) or a personal formula such as true strike. Each infusion keeps its slot used while it exists. | lvl=3; ask={ask["infusion"]}
4 | Mutagen | A standard action drink: +4 alchemical bonus to Str, Dex or Con and +2 natural armor for 10 minutes a level, with –2 to Int, Wis or Cha. Brewing takes an hour; one dose at a time. A Dex mutagen costs only Wisdom. | lvl=3; ask={ask["mutagen"]}
3 | Combine Extracts | Two formulae in one extract, two levels higher than the higher one. | lvl=8
2 | Extend Potion | Int-mod times a day, a potion you drink lasts twice as long (not extracts). | lvl=3
2 | Enhance Potion | Int-mod times a day, a potion you drink uses your class level as caster level. | lvl=3
2 | Elixir of Life | Once a day, a 25,000 gp true resurrection, or a resurrection on yourself for days equal to your Int modifier. | lvl=16
2 | Eternal Potion | Make one extended potion\'s effect permanent. Needs extend potion. | lvl=16
2 | Dilution | Once a day, split a potion or elixir into two doses. | lvl=12
2 | Concentrate Poison | Two doses into one with +2 DC and longer frequency. | lvl=3
2 | Poison Conversion | Change a poison\'s type (contact, ingested, inhaled, injury) in a minute with a lab. | lvl=6
''', sort=True)
    c.h('Rogue talents')
    c.rated('rtalent', f'''
4 | Fast Stealth | Move at full speed using Stealth with no penalty. | lvl=3
4 | Trap Spotter | An automatic Perception check for traps within 10 ft. | lvl=3
3 | Resiliency | Once a day, temporary hit points equal to your level when you drop below 0. | lvl=3
3 | Canny Observer | +4 on Perception to hear conversations and find concealed or secret objects. | lvl=3
3 | Quick Disable | Disable traps in half the time. | lvl=3
3 | Hard to Fool | Roll Sense Motive twice once a day, more often with level. | lvl=3
3 | Honeyed Words | Roll Bluff twice once a day, more often with level. | lvl=3
3 | Charmer | Roll Diplomacy twice once a day, more often with level. | lvl=3
3 | Minor Magic | A sorcerer/wizard cantrip three times a day. | lvl=3
3 | Major Magic | A 1st-level sorcerer/wizard spell twice a day. Needs minor magic and Int 11. | lvl=3
3 | Convincing Lie | Others repeat your lies as truth when questioned. | lvl=3
3 | Firearm Training | Exotic Weapon Proficiency (firearms). | lvl=3; ask={ask["firearms"]}; eitr=2:EitR replaces Exotic Weapon Proficiency with proficiency in a weapon group: agree which. ASK YOUR GM.
2 | Grit | Amateur Gunslinger and a grit feat. Needs firearm training. | lvl=3; ask={ask["firearms"]}
2 | Black Market Connections | Treat settlements as larger for buying magic items. | lvl=3
2 | Coax Information | Use Bluff or Diplomacy in place of Intimidate to make someone friendly. | lvl=3
2 | Quick Disguise | Disguise faster. | lvl=3
2 | Fast Picks | Open a lock as a standard action. | lvl=3
2 | Ledge Walker | Full speed on narrow surfaces, and not flat-footed there. | lvl=3
2 | Stand Up | Stand from prone as a free action (it still provokes). | lvl=3
2 | Camouflage | Once a day, Stealth without cover or concealment in natural terrain. | lvl=3
2 | Terrain Mastery | A favored terrain that doesn\'t grow. | lvl=3
2 | Guileful Polyglot | Two to four more languages. | lvl=3
2 | Peerless Maneuver | Roll Acrobatics twice once a day. | lvl=3
2 | Fast Fingers | Roll Sleight of Hand twice once a day. | lvl=3
2 | Deft Palm | Conceal a weapon in plain sight with Sleight of Hand. | lvl=3
2 | Lasting Poison | One poison dose lasts two hits, at +2 to saves against it. | lvl=3
2 | Got Your Back | Spend an attack of opportunity to aid a flanking ally\'s attack. | lvl=3
2 | Acrobatic Assist | Spend an attack of opportunity to aid an ally\'s Acrobatics. | lvl=3
2 | Combat Swipe | Improved Steal as a bonus feat. | lvl=3; eitr=X:Improved Steal is folded into Deft Maneuvers, so this talent is removed.
1 | Assault Leader | Needs a missed attack on a flanked foe; once a day. | lvl=3
1 | Demand Attention | Trades sneak attack dice, which an investigator doesn\'t have. | lvl=3
1 | Fast Getaway | Triggers on a sneak attack or a Sleight of Hand check; an investigator has no sneak attack. | lvl=3
1 | Cunning Trigger | Set off traps you built. | lvl=3
1 | Expert Leaper | Always a running start on jumps. | lvl=3
1 | Quick Trapsmith | Set simple traps as a full-round action. | lvl=3
1 | Rogue Crawl | Move at half speed while prone. | lvl=3
1 | Rope Master | Rope climbing and escape tricks. | lvl=3
1 | Wall Scramble | Roll Climb twice. | lvl=3
1 | Strong Stroke | Roll Swim twice. | lvl=3
1 | Hold Breath | Two more rounds of holding your breath. | lvl=3
1 | Iron Guts | Saves against ingested poison and nausea; you already resist poison. | lvl=3
1 | Nimble Climber | Catfolk only: +4 Climb. | lvl=3
''', sort=True)
