"""Antipaladin tome: spells 1st to 4th. Rated spells first at each level, then every other spell on the antipaladin list by name (added by
the generator).

Each note was written from the spell's text in builder-ref (casting time, duration, save and effect); /tmp/ap/spells.txt holds the dump.
Spell levels are the antipaladin levels. The antipaladin list has no cure spells and no divine favor.
"""


def spells(g, ask):
    c = g.chapter('Spells, 1st to 4th Level', 'The antipaladin list: swift litanies, fear and weapon buffs', key='spells')
    c.bottom('Your best spells are swift-action litanies you cast while you attack: [[Litany of Sloth]] and [[Litany of Weakness]] at 1st, '
             '[[Litany of Entanglement]] at 2nd, [[Litany of Admonition]] (staggered) at 3rd and [[Litany of Vengeance]] (+5 damage for '
             'everyone who hits) at 4th. Before a fight, [[Bull\'s Strength]] or [[Eagle\'s Splendor]], [[Magic Weapon, Greater|greater magic '
             'weapon]] and later [[Unholy Sword]]. The list has no healing spells: buy potions.')
    c.p('Each level starts with the rated spells, best first. After the table, every other spell on the antipaladin list at that level appears '
        'by name with a link to its rules. You cast 1st-level spells from 4th, 2nd from 7th, 3rd from 10th and 4th from 13th, at caster level = '
        'antipaladin level –3. Litanies are swift actions, and a creature can be the target of only one litany at a time. Tags: **swift** swift '
        'or immediate action, **buff** buff, **smite** works with smite good, **def** defense, **fear** fear effect, **ctrl** control, '
        '**util** utility. *Self* means only you.', 'small')
    c.spells(1, '''
5 | Litany of Sloth | A swift action: the target can\'t make attacks of opportunity or cast defensively for a round (Will negates). **swift** **ctrl**
4 | Litany of Weakness | A swift action: the target is fatigued for a round, no save. **swift** **ctrl**
4 | Litany of the Red Crusader | A swift action: piercing and slashing damage also makes the target bleed 1, stacking, for a round (Fortitude negates). **swift**
4 | Doom | The target is shaken for a minute a level (Will negates). Aura of cowardice makes the save worse. **fear**
4 | Protection from Good | +2 deflection AC and resistance against good attackers. **def**
4 | Magic Weapon | +1 enhancement for a minute a level. Your boon replaces it from 5th. **buff**
3 | Bane | Enemies within 50 ft. take –1 on attacks and on saves against fear (Will negates). **fear**
3 | Cause Fear | One creature under 6 HD is frightened, or shaken for a round on a save. **fear**
3 | Command | One word the target obeys for a round (Will negates). **ctrl**
3 | Murderous Command | The target attacks its nearest ally on its next turn (Will negates). **ctrl**
3 | Bleeding Strike | Your slashing weapon adds 1 bleed on a hit; hard to stop. **buff**
3 | Death Knell | Touch a dying creature: it dies (Will negates), and you gain temporary hit points and +2 Str. **buff**
3 | Hedging Weapons | Floating force weapons give +1 deflection AC each (self). **def**
3 | Pesh Vigor | +2 Str, raised further as a free action at the cost of nonlethal damage. **buff**
2 | Desperate Weapon | A swift action conjures an improvised weapon for a minute a level. **swift** **util**
2 | Darting Duplicate | A swift action: foes that threaten an adjacent square save or waste an attack of opportunity on an image. **swift**
2 | Disguise Self | Change your look for 10 minutes a level. **util**
''')
    c.spells(2, '''
5 | Litany of Entanglement | A swift action: the target is entangled for a round (Will negates). **swift** **ctrl**
4 | Bull\'s Strength | +4 Str for a minute a level. **buff**
4 | Eagle\'s Splendor | +4 Cha: saves, smite, touch uses, cruelty DCs and spells. **buff**
4 | Litany of Defense | A swift action: your armor\'s enhancement bonus doubles and you are immune to fear for a round (self). **swift** **def**
4 | Mortal Terror | The target is shaken and must save again each round it takes damage or become more afraid. **fear**
4 | Inflict Pain | –4 on attacks, skill and ability checks for a round a level (a save cuts it to 1 round). **ctrl**
4 | Vestment of the Champion | Magic vestment on your own armor or shield. **def**
3 | Litany of Warding | A swift action: two more attacks of opportunity and +2 AC against them this round (self). **swift** **def**
3 | Hold Person | A humanoid is paralyzed (Will negates, new save each round). **ctrl**
3 | Scare | Every targeted creature under 6 HD is frightened. **fear**
3 | Sickening Strikes | Every creature you hit saves or is sickened for a minute (self). **ctrl**
3 | Blindness/Deafness | Permanent blindness or deafness (Fortitude negates). **ctrl**
3 | Widen Auras | Your antipaladin auras reach twice as far. **def**
3 | Blade Tutor\'s Spirit | Reduces the attack penalty from Power Attack and similar options (self). **buff**
3 | Desecrate | Undead in the area grow stronger, and your negative channel DC rises. **util**
2 | Invisibility | Invisible for a minute a level, until you attack. **util**
2 | Undetectable Alignment | Hide your evil aura for a day. A must in a town with paladins. **util**
''')
    c.spells(3, '''
5 | Litany of Admonition | A swift action: the target is staggered for a round (Fortitude negates). **swift** **ctrl**
4 | Blade of Dark Triumph | Your boon weapon gains ghost touch and changes damage type as a swift action; protection against disarm and sunder. **buff**
4 | Black Sword of War | Your weapon adds bleed equal to half your caster level (max 5) on every damaging hit. **buff**
4 | Magic Weapon, Greater | +1 enhancement per four caster levels for an hour a level. Frees boon points for properties. **buff**
4 | Deadly Juggernaut | A growing luck bonus on melee attacks and damage, and DR, each time you drop a foe (self). **buff**
4 | Bestow Curse | A permanent curse: –6 to a score, –4 on attacks, saves and checks, or 50% chance to lose each turn (Will negates). **ctrl**
4 | Defile Armor | Your armor gives DR 5/good while you smite. **smite** **def**
3 | Litany of Sight | A swift action: see invisible creatures within 30 ft. for a round (self). **swift**
3 | Litany of Escape | A swift action: an ally is freed from a grapple and teleported 10 ft. **swift**
3 | Vampiric Touch | 1d6 per two caster levels and temporary hit points equal to the damage. The closest you get to healing yourself. **buff**
3 | Battle Trance | Ferocity, temporary hit points and +4 against mind-affecting effects; you can\'t retreat (self). **buff**
3 | Burst of Speed | A swift action: extra speed and no attacks of opportunity for your move this turn. **swift**
3 | Bestow Auras | Move one of your auras onto an ally so it reaches other foes. **util**
3 | Contagion | The target contracts a disease (Fortitude negates). Slow. **ctrl**
3 | Dispel Magic | Ends one spell or suppresses an item. **util**
3 | Animate Dead | Skeletons and zombies that obey you. For a seal-breaker or an Agent of the Grave. **util**
2 | Magic Circle against Good | Protection from good in a 10-ft. radius. **def**
''')
    c.spells(4, '''
5 | Litany of Vengeance | A swift action: everyone who hits the target adds +5 profane damage for a round. **swift**
5 | Unholy Sword | Your weapon becomes a +5 unholy weapon with magic circle against good for a round a level. **buff** **smite**
4 | Litany of Madness | A swift action: the target is confused until it saves. **swift** **ctrl**
4 | Litany of Thunder | A swift action: the target is deafened and confused for a round (Fortitude negates). **swift** **ctrl**
4 | Fear | A 30-ft. cone: every living creature saves or panics. Aura of cowardice strips fear immunity near you. **fear**
4 | Resounding Blow | Your hits add 1d6 sonic, and a smite target can be staggered. **smite** **buff**
4 | Slay Living | A touch deals 12d6 + caster level (3d6 + caster level on a Fortitude save). **ctrl**
4 | Invisibility, Greater | Invisible for a round a level, even while attacking. **buff**
4 | Dispel Good | Protection against good creatures, and a touch that sends a good extraplanar creature home. **def**
3 | Cruel Jaunt | Teleport to a creature suffering from fear as a standard action, a round a level. **fear** **util**
3 | Profane Nimbus | A shadowy nimbus that harms good foes who strike you (self). **def**
3 | Banishing Blade | Your weapon makes a free bull rush on its first hit each round. **ctrl**
3 | Poison | 1d3 Con damage a round for 6 rounds (Fortitude ends it). **ctrl**
2 | Shadowform | Foes must disbelieve to strike the target. **def**
2 | Malediction | A creature that dies within a minute is damned. Flavor more than power. **util**
''')
