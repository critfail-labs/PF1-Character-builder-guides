"""Spiritualist tome: spells 0 to 6th. Rated spells first at each level, then every other spell on the spiritualist list by name.

Every rated name was checked against the spiritualist list in builder-ref (bq.py spells --class spiritualist --level N); the level each spell sits
at on that list is the level it is rated at. Notes were written from each spell's text in builder-ref. The psychic magic rules (components,
undercasting) are from the rules sections in builder-ref (Occult Adventures, Psychic Magic)."""


def spells(g, ask):
    c = g.chapter('Spells, 0 to 6th Level', 'Psychic casting, choosing spells known, and every spell on the spiritualist list', key='spells')
    c.bottom('The spiritualist list is a support list with a necromancer\'s edge. Take [[Mage Armor]] or [[Shield]] and a cure at 1st, '
             '[[Invisibility]] or [[Blur]] and [[Restoration, Lesser|lesser restoration]] at 2nd, [[Haste]], [[Heroism]] and [[Magic Fang, Greater|greater '
             'magic fang]] at 3rd (your phantom\'s best buffs), [[Black Tentacles]], [[Dimension Door]] and [[Freedom of Movement]] at 4th, [[Teleport]] '
             'and [[Breath of Life]] at 5th, and [[Heal]] or [[Heroism, Greater|greater heroism]] at 6th. Share spells puts every "you" buff on the phantom too.')
    c.callout('note', 'Psychic spellcasting in short',
              'Spiritualist spells are psychic: an emotion component replaces a somatic one and a thought component replaces a verbal one; only '
              'expensive material components remain, and an item of significant meaning and equal value can stand in for them. You can cast while '
              'pinned, paralyzed or silenced. A thought component adds 10 to concentration DCs, unless you take a move action first to center '
              'yourself. A non-harmless fear or emotion effect blocks emotion components (an official FAQ counts shaken from Intimidate). Some psychic '
              'spells can be undercast. Knacks are cast at will. A spell swap comes at 5th and every 3 levels. Your caster level is your spiritualist '
              f'level. Armor and psychic spells: Ask Your GM #{ask["psychic"]}.')
    c.callout('tip', 'Choosing spells known',
              'You know two to six spells per level and they are fixed until a swap, so pick spells that work every day: buffs that also go on the '
              'phantom ([[Haste]], [[Heroism]], [[Magic Fang, Greater|greater magic fang]]), healing (the phantom heals only by magic), and one '
              'escape. Leave investigation spells ([[Speak with Dead]], [[Call Spirit]]) to scrolls. [[Emotional Conduit]] adds six free spells known.')
    c.p('Each level starts with the rated spells, best first; the rest of the spiritualist list at that level follows by name with a link to its rules. '
        'Tags: **phantom** buffs or works through your phantom, **sup** support, **heal** healing, **util** utility and travel, **ctrl** control, '
        '**dmg** damage.', 'small')

    c.spells(0, '''
4 | Detect Magic | Finds auras and items. You will cast it every day. **util** |
4 | Guidance | +1 on one attack, save or check. **sup** |
4 | Stabilize | Saves a dying ally from range. **heal** |
3 | Telekinetic Projectile | A ranged attack with no spell resistance for the rounds your phantom does the work. **dmg** |
3 | Mage Hand | Fetch keys and spring traps from range. **util** |
3 | Resistance | +1 on saves for a minute. **sup** |
3 | Light | Light without a torch. **util** |
3 | Message | Silent talk across the battlefield. **util** |
3 | Mending | Repairs gear. **util** |
2 | Read Magic | Read scrolls you don\'t know. **util** |
2 | Virtue | 1 temporary hit point. **sup** |
2 | Daze | One low-HD humanoid loses its action. Weak after 3rd. **ctrl** |
2 | Detect Psychic Significance | Spots strong psychic auras. **util** |
2 | Open/Close | Opens doors and chests from range. **util** |
2 | Grave Words | Make a corpse speak a few words. **util** |
1 | Bleed | Keeps a dying foe dying. |
''')
    c.spells(1, '''
5 | Mage Armor | +4 armor for an hour a level. On you, or on the phantom through share spells (a spell, not worn armor). Doesn\'t stack with the +6 bonded manifestation armor at 13th. **phantom** |
5 | Shield | +4 shield bonus and immunity to magic missile. Bonded manifestation gives a shield bonus too, so use it with the phantom out. **sup** |
4 | Cure Light Wounds | Heals you or the phantom, which never heals on its own. The phantom can deliver it 30 ft. away. **heal** |
4 | Remove Fear | +4 against fear for a group; fear effects stop emotion components. **sup** |
4 | Protection from Evil | +2 AC and saves, and blocks possession and mental control. **sup** |
4 | Anticipate Peril | A big bonus on the next initiative. **sup** |
4 | Magic Fang | +1 attack and damage on one slam. Replace it with greater magic fang at 7th. **phantom** |
4 | Sanctuary | Foes must save to attack you while your phantom fights. **sup** |
3 | Burst of Adrenaline | +8 Strength, Dexterity or Constitution for one roll, then fatigued. Save a failed Fortitude save. **sup** |
3 | Burst of Insight | +8 Wisdom for one roll (a concentration check), then dazed. **sup** |
3 | Doom | Shaken, no attack roll. Feeds a despair or fear phantom and blocks foes\' emotion components. **ctrl** |
3 | Cause Fear | Frightens one low-HD foe. **ctrl** |
3 | Touch of Gracelessness | Dexterity damage and fumbling by touch; the phantom can deliver it. **ctrl** |
3 | Fumblestep | –1 Reflex, then a trip using your Wisdom later. **ctrl** |
3 | Obscuring Mist | A fog bank for escapes. **util** |
3 | Expeditious Retreat | +30 ft. speed. **util** |
3 | Endure Elements | All-day protection from heat and cold. **util** |
3 | Telempathic Projection | +5 on a social check or a better attitude. **util** |
3 | Summon Monster I | A body on the battlefield. Phantoms object only to eidolons and shadows, so summons are fine. | db=Summon Monster 1 (Summon Monster I)
2 | Chill Touch | Touch damage and Strength damage, delivered by the phantom. **dmg** |
2 | Inflict Light Wounds | Damage by touch; heals undead allies. **dmg** |
2 | Comprehend Languages | Read and hear any language. **util** |
2 | Identify | Learn item properties. **util** |
2 | Unseen Servant | Carries, fetches and springs traps. **util** |
2 | Feather Fall | Immediate-action fall protection. **util** |
2 | Deathwatch | See who is dying. **heal** |
2 | Remove Sickness | Suppresses nausea and sickness. **heal** |
''')
    c.spells(2, '''
5 | Restoration, Lesser | Removes ability damage, fatigue and the dazed condition. **heal** |
5 | Invisibility | Scouting and escape; the phantom can scout invisible too. **util** |
4 | Blur | 20% miss chance on you or the phantom. **phantom** |
4 | Cure Moderate Wounds | Heals you or the phantom. **heal** |
4 | Spiritual Weapon | A force weapon that attacks each round at range with your BAB. **dmg** |
4 | False Life | Temporary hit points for hours: more to spend through etheric tether. **sup** |
4 | Resist Energy | Resistance 10 on you or the phantom. **sup** |
4 | Protection from Arrows | DR 10/magic against ranged attacks for hours. **sup** |
4 | See Invisibility | See the invisible for 10 minutes a level (the class feature lasts only 10 minutes). **util** |
4 | Life Pact | Allies at 0 hit points drain 1 from each other target to stay alive. **heal** |
4 | Remove Paralysis | Frees held allies. **heal** |
3 | Aid | +1 attack and fear saves, temporary hit points. **sup** |
3 | Purge Spirit | Damage to incorporeal, ethereal and astral foes and haunts. Your answer to ghosts. **dmg** |
3 | Calm Spirit | Stops a haunt or calms an incorporeal undead; you get it as a spell-like ability at 7th. **ctrl** |
3 | Inflict Pain | A pain penalty on attacks and checks. **ctrl** |
3 | Scare | Frightens a group of low-HD foes. **ctrl** |
3 | Levitate | Up and down. **util** |
3 | Detect Thoughts | Read surface thoughts. **util** |
3 | Augury | A weal or woe answer. **util** |
3 | Death Knell | Kill a dying foe for temporary hit points and +2 Str. **sup** |
3 | Ghoul Touch | Paralysis by touch through the phantom. **ctrl** |
3 | Force Sword | A +1 force longsword (+2 at 8th, +3 at 13th). You aren\'t proficient with longswords: give it to an ally. **sup** |
3 | Summon Monster II | A small summon. | db=Summon Monster 2 (Summon Monster II)
2 | Ghost Whip | A ghost touch whip with reach that hits as an incorporeal touch. **dmg** |
2 | Gentle Repose | Keeps a body fresh for raising. **util** |
2 | Status | Know allies\' condition and location. **util** |
2 | Misdirection | Fools divinations. **util** |
2 | Object Reading | Learn an object\'s history. **util** |
2 | Animate Dead, Lesser | One small undead servant. **util** |
''')
    c.spells(3, '''
5 | Haste | An extra attack on full attacks for the party and the phantom (two more slams), +1 attack, AC and Reflex, +30 ft. speed. **phantom** |
5 | Heroism | +2 attack, saves and skills for 10 minutes a level, on you or the phantom. **phantom** |
5 | Magic Fang, Greater | +1 per 4 levels on all the phantom\'s slams for an hour a level. Cast it in the morning. **phantom** |
5 | Fly | A fly speed for minutes a level. **util** |
5 | Dispel Magic | Ends spells on a foe or an area. **util** |
4 | Slow | Slows a group, Will negates. Counters haste. **ctrl** |
4 | Displacement | 50% miss chance on the phantom or an ally. **phantom** |
4 | Cure Serious Wounds | Heals you or the phantom. **heal** |
4 | Protection from Energy | Absorbs energy damage. **sup** |
4 | Spirit-Bound Blade | Ghost touch and a focus property on a weapon. **sup** |
4 | Remove Disease | Ends diseases. **heal** |
4 | Remove Blindness/Deafness | Ends blindness and deafness. **heal** |
4 | Ray of Exhaustion | Exhausted, or fatigued on a save. **ctrl** |
4 | Ectoplasmic Snare | Grapples or entangles a foe. **ctrl** |
3 | Condensed Ether | Half speed for everyone in the area (incorporeal too), –2 AC and Reflex, ranged attacks blocked. **ctrl** |
3 | Bestow Curse | A long debuff by touch, delivered by the phantom. **ctrl** |
3 | Vampiric Touch | Damage and temporary hit points by touch. **dmg** |
3 | Gaseous Form | Escape through cracks. **util** |
3 | Speak with Dead | Question a corpse; with Spirit Symbiosis it swaps your phantom\'s focus. **util** |
3 | Tongues | Speak and understand any language. **util** |
3 | Clairaudience/Clairvoyance | Scout from a distance. **util** |
3 | Nondetection | Blocks divinations. **util** |
3 | Animate Dead | Undead servants (a body count for the Agent of the Grave). **util** |
3 | Summon Monster III | A real summon at 7th. | db=Summon Monster 3 (Summon Monster III)
3 | Twilight Knife | A floating knife that flanks and attacks with you. **dmg** |
2 | Wind Wall | Blocks arrows and gases. **util** |
2 | Locate Object | Find an object. **util** |
2 | Phantom Steed | A fast mount for hours. **util** |
''')
    c.spells(4, '''
5 | Black Tentacles | Grapples a whole area; foes stuck in reach of your phantom. **ctrl** |
5 | Dimension Door | Teleport up to long range, with allies. **util** |
5 | Freedom of Movement | No grapples, paralysis or slowing for you or the phantom. **sup** |
4 | Invisibility, Greater | Invisible while attacking: the phantom gets flat-footed foes. **phantom** |
4 | Death Ward | Immunity to death effects and energy drain. **sup** |
4 | Restoration | Ends negative levels and ability drain. **heal** |
4 | Cure Critical Wounds | Heals you or the phantom. **heal** |
4 | Phantasmal Killer | Save or die (two saves). **ctrl** |
4 | Confusion | A group acts at random. **ctrl** |
4 | Crushing Despair | –2 on attacks, damage, saves, checks for a cone of foes. **ctrl** |
4 | Fear | A cone of panic. **ctrl** |
4 | Solid Fog | Slows and blocks an area. **ctrl** |
4 | Dimensional Anchor | Stops teleporting foes. **ctrl** |
4 | Spell Immunity | Immunity to a few named spells. **sup** |
3 | Spiritual Ally | A force guardian that attacks each round. **dmg** |
3 | Etheric Shards | A hidden area of slashing, bleeding shards. **ctrl** |
3 | Possession | Take over a body. **ctrl** |
3 | Remove Curse | Ends curses. **heal** |
3 | Neutralize Poison | Ends poison. **heal** |
3 | Enervation | Negative levels by ray. **dmg** |
3 | Shadow Conjuration | A partly real conjuration spell. **util** |
3 | Anti-Incorporeal Shell | Keeps incorporeal creatures out. **sup** |
3 | Telekinetic Maneuver | A combat maneuver from range with your caster level. **ctrl** |
3 | Summon Monster IV | A real summon at 10th. | db=Summon Monster 4 (Summon Monster IV)
2 | Locate Creature | Find a creature. **util** |
2 | Divination | Useful advice. **util** |
2 | Shadow Step | Short teleport between shadows. **util** |
''')
    c.spells(5, '''
5 | Teleport | Cross a continent with the party. **util** |
5 | Breath of Life | Raises an ally who just died. **heal** |
4 | Break Enchantment | Frees allies from charms, curses and transmutations. **heal** |
4 | Dominate Person | Make a humanoid your servant. **ctrl** |
4 | Feeblemind | Int and Cha drop to 1 on a failed Will save (arcane casters save at –4). **ctrl** |
4 | Telekinesis | Move objects, throw them, or combat maneuvers. **ctrl** |
4 | Overland Flight | Flight for hours. **util** |
4 | Plane Shift | Travel to another plane. **util** |
4 | Raise Dead | Raises the dead for a diamond (or an item of equal value and meaning). **heal** |
4 | Mind Fog | –10 on Wisdom checks and Will saves in an area: then cast your Will spells. **ctrl** |
4 | Waves of Fatigue | Fatigues everyone in a cone, no save. **ctrl** |
3 | Dismissal | Banish an outsider. **ctrl** |
3 | Wall of Ectoplasm | A wall that also stops incorporeal creatures. **ctrl** |
3 | Cloudkill | A poison cloud that rolls over foes. **dmg** |
3 | Slay Living | Death by touch (Fortitude for damage), delivered by the phantom. **dmg** |
3 | Suffocation | Save or fall to 0 hit points over rounds. **dmg** |
3 | Telepathic Bond | The party talks mind to mind. **util** |
3 | Sending | Talk across any distance. **util** |
3 | Scrying | Spy on a target. **util** |
3 | Spell Resistance | Spell resistance on an ally. **sup** |
3 | Shadow Evocation | A partly real evocation spell. **dmg** |
3 | Mage\'s Private Sanctum | Blocks spying. **util** |
3 | Summon Monster V | A strong summon. | db=Summon Monster 5 (Summon Monster V)
2 | Call Spirit | Question a dead spirit; you get it once a day at 16th. **util** |
2 | Nightmare | Damage and fatigue from afar. **ctrl** |
2 | Incorporeal Chains | Grapples incorporeal creatures. **ctrl** |
''')
    c.spells(6, '''
5 | Heal | Full healing and condition removal for you or the phantom. **heal** |
5 | Heroism, Greater | +4 attack, saves and skills, fear immunity and temporary hit points, for minutes a level. **phantom** |
4 | Disintegrate | Kills or removes walls. **dmg** |
4 | Dispel Magic, Greater | Area or multi-target dispel. **util** |
4 | Eyebite | Sicken, panic or put a foe to sleep each round. **ctrl** |
4 | Banishment | Banish several outsiders. **ctrl** |
4 | True Seeing | See through illusions and invisibility. **util** |
4 | Mislead | Invisible, with a decoy. **util** |
4 | Banshee Blast | A cone of up to 15d4 damage that panics on two failed saves. **dmg** |
4 | Shadow Walk | Fast overland travel through the Shadow Plane. **util** |
3 | Circle of Death | Slay a group of low-HD foes. **dmg** |
3 | Harm | Huge damage by touch, delivered by the phantom. **dmg** |
3 | Ectoplasmic Eruption | 6d6 and entangled in an area, and incorporeal foes pushed into the Material Plane. **ctrl** |
3 | Umbral Strike | A ray of cold and negative energy that blinds. **dmg** |
3 | Repulsion | Keep foes away. **ctrl** |
3 | Find the Path | Always know the way. **util** |
3 | Legend Lore | Learn tales of a person, place or thing. **util** |
3 | Unwilling Shield | A foe takes half the damage aimed at you. **sup** |
3 | Possession, Greater | A stronger possession. **ctrl** |
3 | Summon Monster VI | A strong summon. | db=Summon Monster 6 (Summon Monster VI)
2 | Create Undead | Undead servants. **util** |
2 | Transformation | Fighter BAB and +4 Str, Dex, Con, but no spells. Better as Emotional Conduit\'s free pick (anger). **sup** |
''')
    c.table(['Level', 'Buff the phantom', 'Survive and heal', 'Control', 'Utility'], [
        ['1st', 'Mage Armor, Magic Fang', 'Cure Light Wounds, Shield, Remove Fear', 'Doom, Fumblestep', 'Comprehend Languages'],
        ['2nd', 'Blur, Resist Energy', 'Lesser Restoration, False Life', 'Scare, Ghoul Touch', 'Invisibility, See Invisibility'],
        ['3rd', 'Haste, Heroism, Greater Magic Fang', 'Cure Serious Wounds, Protection from Energy', 'Slow, Ray of Exhaustion', 'Fly, Dispel Magic'],
        ['4th', 'Greater Invisibility, Freedom of Movement', 'Restoration, Death Ward', 'Black Tentacles, Phantasmal Killer', 'Dimension Door'],
        ['5th', 'Spell Resistance', 'Breath of Life, Break Enchantment', 'Dominate Person, Mind Fog', 'Teleport, Overland Flight'],
        ['6th', 'Greater Heroism', 'Heal', 'Eyebite, Banishment', 'True Seeing, Shadow Walk'],
    ], [0.07, 0.25, 0.25, 0.23, 0.2], title='Top spells by job')
