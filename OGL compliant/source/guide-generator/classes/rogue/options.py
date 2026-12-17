"""Rogue tome: archetypes. Rows came from the Rogue Complete Guide v1.1 and were checked against the archetype texts;
the Replaces column is read from builder-ref."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 78 rogue archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Most rogue archetypes trade trapfinding, trap sense or the uncanny dodge lines, which are cheap, so many are free power. '
             '[[Knife Master]] is the best pure-damage pick for a dagger rogue; [[Scout]] and [[Bandit]] give sneak attacks without a flank; '
             '[[Sniper]] is the bow rogue\'s archetype; [[Eldritch Scoundrel]] turns the rogue into a caster. The rest are for a theme or a campaign.')
    c.p(f'The Replaces column comes from the reference files. Two archetypes combine only if they don\'t replace or change the same feature. '
        f'Most of these were printed for the Core rogue; on the Unchained rogue a trap sense replacement replaces danger sense, and the rest is '
        f'Ask Your GM #{ask["archetypes"]}.', 'small')
    c.rated('archetype', f'''
5 | Knife Master | Sneak attack dice are d8s with daggers, kukris, starknives and similar blades (d4s with anything else); +1 dodge AC against light blades from 3rd, rising. The best pure-damage archetype; gives up only trapfinding and trap sense. |
4 | Bandit | Ambush (4th): a move, a standard and a swift action in the surprise round. Fearsome strike (8th): Cha times a day, a sneak-attack critical can frighten the foe. Gives up only the uncanny dodge lines. |
4 | Eldritch Scoundrel | Wizard spells to 6th level on the magus table at the cost of slower sneak attack and talents. The single-class caster-rogue; also the fastest trickster entry. |
4 | Scout | Sneak attack on any charge (4th) and on any attack after moving more than 10 ft. (8th), no flank needed. Gives up only uncanny dodge lines. Huge for melee rogues without a reliable flanker. |
4 | Sniper | Halves range-increment penalties with bows and crossbows; deadly range adds 10 ft. to ranged sneak attack range at 3rd and every 3 levels after. The bow rogue's archetype. |
4 | Waylayer | +1/2 level on initiative when acting in a surprise round, never flat-footed at the start of combat, d8 sneak dice in the surprise round (4th), always acts in surprise rounds (8th). |
3 | Acrobat | No armor check penalty on Acrobatics, Climb, Fly, Sleight of Hand and Stealth in light armor; reroll an Acrobatics, Climb or Fly check at -5 from 3rd. Gives up trapfinding and trap sense. |
3 | Burglar | Careful disarm and distraction: the trapfinder's archetype. Keeps trapfinding. |
3 | Carnivalist | A familiar as a wizard of your level; pet performances through Handle Animal; your familiar steals for you from 6th. Sneak attack starts at 2nd. |
3 | Chameleon | A daily pool of stealth points equal to your Bluff ranks (misdirection); take 10 on Stealth in one favored terrain from 3rd. A strong infiltrator. |
3 | Counterfeit Mage | +1/2 level on UMD for scrolls and wands; a signature wand used without a check (4th); Dex for UMD with wands (6th). The wand-user archetype. |
3 | Cutpurse | Measure the mark and steal as part of an attack. Theme with modest power. |
3 | Dark Lurker | Shadow strike (Unchained: attacks of opportunity against foes with cover) and the Blind-Fight line as bonus feats; replaces evasion and four talents. Strong with darkness. |
3 | Deadly Courtesan | Bardic performance (inspire competence) and a performance strike. A party-support face. |
3 | Discretion Specialist | +1/2 level on Bluff, Diplomacy and Intimidate, plus evidence disposal. A social specialist. |
3 | Escapologist | +1/2 level on Disable Device and Escape Artist (counts as trapfinding). Escape Artist against mind-affecting effects at 3rd; Escape Artist in place of a failed Reflex save or AC at 8th. |
3 | Fey Prankster | Improved Dirty Trick at 2nd and Greater Dirty Trick at 6th without prerequisites; distracting plants; steal appearance at 4th. A dirty-trick specialist. | eitr=3:Dirty trick feats are not in EitR, ASK YOUR GM.; ask={ask["eitr"]}
3 | Filcher | Steal in plain sight; replaces evasion and uncanny dodge lines. For heist games. |
3 | Guerrilla | Skilled liar bonus, night stealth and sniping tricks. |
3 | Guild Agent | Must stay a guild member in good standing. Black market connections at 2nd, pull rank at 8th. Strong in city campaigns. |
3 | Heister | Planning, locks without tools and unseen movement. Gives up several talents. |
3 | Kitsune Trickster | Kitsune only. Int on Bluff, Diplomacy, Disguise and Sense Motive; charm person as a spell-like ability. |
3 | Master of Disguise | Big Disguise bonuses and quick disguises. |
3 | Nameless Shadow | Vigilante dual identity tricks; replaces many talents. |
3 | Phantom Thief | Every Knowledge and several more skills become class skills, and one rogue skill gets +1/2 level (more later). Can take combat trick, minor and major magic more than once. A skill monkey. |
3 | Rake | Bravado's blade: trade 1d6 sneak damage for a free demoralize; morale bonus on Bluff and Diplomacy from 3rd. Good Intimidate face. |
3 | Relic Raider | Sense and disable curses. Strong in tomb-raiding campaigns. |
3 | Sanctified Rogue | +1 sacred bonus on Fortitude and Will from 4th (patches the weak Will) and a later epiphany. Gives up uncanny dodge lines. |
3 | Shadow Scion | Shadow step and shadow powers; darkvision. Replaces several talents and master strike. |
3 | Shadow Walker | Growing darkvision and light control. |
3 | Sharper | Scams, sticky fingers and luck; replaces many talents. |
3 | Skulking Slayer | Half-orc only. A Strength rogue: dirty trick or steal in place of a sneak attack, d8 sneak dice on two-handed charges, swift-action feint before a charge (9th). |
3 | Sly Saboteur | Disable magic devices and catastrophic failures for traps. |
3 | Snoop | An investigator's inspiration pool from 1st, and investigator talents in place of rogue talents. +2 Intimidate to extract information at 4th; rumormonger at 8th. |
3 | Spy | +1/2 level on Bluff to deceive and poison use. |
3 | Swashbuckler | One martial weapon proficiency, and the combat trick talent can be taken twice. +1 morale on Acrobatics and saves against fear from 3rd, rising. Simple and solid. |
3 | Swordmaster | Trances give temporary combat bonuses. Interesting with a single blade. |
3 | Sylvan Trickster | Fey tricks: a witch hex in place of a rogue talent (major hexes from 10th). Wild empathy, resist nature's lure at 4th, DR 2/cold iron at 8th. |
3 | Thug | Demoralized foes stay shaken longer and can be frightened; trade 1d6 sneak damage to sicken (3rd). Pairs with an Intimidate build. |
3 | Underground Chemist | Int to splash weapon damage and an alchemist discovery. Fun bomb-thrower. |
3 | Vexing Dodger | Small races fighting giants: climb foes, dirty tricks, underfoot defense. |
2 | Hidden Slaver Tribes Kidnapper | Capture and abduction tricks. |
2 | Hidden Halfling Railroad Irrigator | Hidden Halfling Railroad network killer with poison grafting. |
2 | Cat Burglar | Catfolk only. Trap sabotage and phantom presence. |
2 | Charlatan | Lies and hoaxes; replaces trapfinding. |
2 | Consigliere | Advisor with bonus feats; gives up evasion, uncanny dodge and more. |
2 | Construct Saboteur | Arcane Strike and construct-breaking. Narrow but great against golems. |
2 | Desert Raider | Desert survival and ambushes. |
2 | Dreamthief | Dream abilities: lucid dreaming, stealing emotions and entering dreams. A non-combat rogue for a dream-heavy campaign. |
2 | Driver | Vehicle chases. |
2 | Earthshadow | Earthcraft powers; replaces evasion and several talents. |
2 | Eldritch Raider | ARG gillman archetype: detect magic and lore skills; 6 + Int skills. |
2 | False Medium | Occult con artist. |
2 | Hidden Revolution Land Agitator | Revolutionary leadership and influence. |
2 | Gun Smuggler | One-handed firearms with sneak tricks. |
2 | Investigator | Roll Diplomacy twice to gather information. Costs only trapfinding. |
2 | Hidden Rebel City Rebel | Stealth and misdirection for rebellion games. |
2 | Makeshift Scrapper | Improvised weapons with Catch Off-Guard and Throw Anything. | eitr=2:EitR merges Throw Anything into Catch Off-Guard, ASK YOUR GM.; ask={ask["eitr"]}
2 | Needler | Covert poison delivery. |
2 | Hidden Star-Metal Land Scavenger | Technology traps and robot slaying. |
2 | Hidden Name 165 Liberator | Escape and slave-liberation skills. |
2 | Pirate | Sea legs and swinging repositions. |
2 | Planar Sneak | Planar saves and elemental execution. |
2 | Poisoner | Master poisoner: make poisons quickly and cheaply. |
2 | River Rat | Swamp stealth and resilience. |
2 | Roof Runner | Urban parkour. |
2 | Rotdrinker | Drink poisons for buffs; loses evasion. |
2 | Sapper | Siege engineering and destroying obstacles. |
2 | Scroll Scoundrel | MathFinder Society flavoured improviser. |
2 | Hidden Wanderer Gangs Swindler | Luck and cheating tricks. |
2 | Seeker of the Lost | Aquatic elf ruin-delver. |
2 | Smuggler | Hide and move contraband. |
2 | Snare Setter | Ranger traps from 1st with bonus damage from 3rd; sneak attack starts only at 5th. A trapper, weaker in a straight fight. |
2 | Survivalist | Endure harsh environments. |
2 | Swamp Poisoner | Grippli with toxic skin only. |
2 | Tidal Trickster | Aquatic campaigns: swim speed and water tricks. |
2 | Toxic Talon | Poison breath and toxins. |
2 | Trapsmith | Build and disarm traps; loses uncanny dodge. |
''', extra='replaces')
