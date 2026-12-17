"""Paladin tome: all 47 paladin archetypes, rated. Summaries were written from each archetype's text in builder-ref; the Replaces column is
read from builder-ref unless a row gives replaces= (where the stored list is garbled or mixes in altered features)."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 47 paladin archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Sacred Shield]] (protect allies from your smite target), [[Divine Hunter]] (a paladin archer), '
             '[[Hospitaler]] (channel without spending lay on hands), [[Undead Scourge]] (save-or-destroy undead at 11th), [[Virtuous Bravo]] '
             '(Dex and panache, no spells), [[Holy Tactician]] (teamwork feats for the whole party) and [[Shining Knight]] for a mounted knight. '
             '[[Legate]], [[Divine Defender]] and [[Holy Guide]] cost only mercies.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature, and the same goes for oaths. Archetypes tied to one '
        f'deity, region or Adventure Path are Ask Your GM #{ask["regional"]}; deity-bound ones also depend on Ask Your GM #{ask["deity"]}. An '
        f'archetype that gives up spells also loses spell trigger and spell completion items unless its text says otherwise.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Sacred Shield | Bastion of good in place of smite: the target deals half damage to allies within 10 ft. of you, and you gain rising deflection AC against it. Holy shield at 4th gives adjacent allies your shield bonus (replaces channel). Your divine bond goes into your shield (fortification, reflecting, spell resistance). |
4 | Hospitaler | Channel positive energy at paladin level –3, 3 + Cha times a day, without spending lay on hands. Aura of healing at 11th stabilizes, heals and grants new saves against afflictions. Smite comes more slowly (+1 at 7th and every 6 levels). |
4 | Divine Hunter | Precise Shot free at 1st; shares Precise Shot with allies within 10 ft. on a hit (3rd); ranged divine bond with distance, returning or seeking; distant mercy (6th); hunter\'s blessing at 11th gives the party Deadly Aim and Improved Precise Shot. No heavy armor. | replaces=heavy armor proficiency, aura of courage, divine bond (now ranged only), 6th-level mercy, aura of resolve, aura of justice, aura of faith
4 | Undead Scourge | Smite deals 2 per level on every hit against evil undead (but not the first-hit bonus against outsiders and dragons). Aura of life at 8th; undead annihilation at 11th: one smite, one hit, and the undead saves or is destroyed. For an undead campaign. |
4 | Holy Tactician | Weal\'s champion in place of smite (Cha to hit, half level to damage, and an attack and damage bonus for allies against what you hit); a teamwork feat at 3rd and every 4 levels; battlefield presence gives allies one of your teamwork feats; guide the battle at 8th. |
4 | Virtuous Bravo | Dex to hit with light or one-handed piercing weapons, counts as Weapon Finesse, Cha for combat feat Int prerequisites. Nimble dodge AC in place of mercies, and panache and swashbuckler deeds in place of spells. No heavy armor or shields. |
4 | Shining Knight | No Ride armor penalty and divine grace for your mount (3rd); the mount bond; knight\'s charge at 11th (no attacks of opportunity on a mounted charge, and a smite target you hit saves or panics). The mounted paladin\'s archetype. |
3 | Legate | Celestial armor at 3rd: instant armor as a standard action, gaining +1 every 3 levels from 6th to spend on fortification, spell resistance and more. In place of every mercy. |
3 | Divine Defender | Shared defense: one lay on hands use gives nearby allies sacred AC, CMD and saves (in place of every mercy). Divine bond with armor instead (fortification and more). |
3 | Holy Gun | A battered gun, Amateur Gunslinger and Gunsmithing; smiting shot (1 grit, a standard-action shot with smite damage) in place of smite evil; firearm divine bond; grit and deeds at 11th. Light armor only. See [[ch:gambit]] for cheap firearms. | ask={ask["guns"]}
3 | Sacred Servant | A cleric domain at paladin level –3 with domain slots; the bond goes into your holy symbol (+1 caster level, +1d6 channel or +1 lay on hands use per bonus); lesser planar ally once a week at 8th. Smite comes more slowly. | ask={ask["deity"]}
3 | Warrior of the Holy Light | Extra lay on hands uses, and power of faith: a 30-ft. nimbus that gives allies +1 morale to AC, attack and damage for a minute per use, adding restoration, energy resistance and fortification later. No spells. Shining light at 14th. |
3 | Tempered Champion | A bonus weapon feat at 4th and every 4 levels (fighter levels for prerequisites) and warpriest sacred weapon damage, in place of spells. Weapon bond only. Must use your deity\'s favored weapon. | ask={ask["deity"]}
3 | Holy Guide | Favored terrain at 3rd and a teamwork feat at 6th you can share by spending a smite, in place of two mercies. |
3 | Hidden Perfection God Paladin | Improved Unarmed Strike and monk unarmed damage at half level; Cha bonus (1 per level) to AC in light or no armor; personal trial (insight bonuses) in place of smite; a ki pool at 4th. Hidden Perfection God only. | {R}
3 | Gray Paladin | Lawful good, lawful neutral or neutral good, with a code that only forbids evil acts. No aura of good or divine grace, smite from 2nd, auras without immunities; smite foe at 4th (two smites on a non-evil foe). For a table that hates the strict code. | replaces=aura of good, divine grace, divine health, channel positive energy, aura of justice, code of conduct. alters alignment, smite evil and the auras
2 | Empyreal Knight | Celestial resistances (3rd) and summon a celestial ally at 4th (summon monster, rising); a flying celestial mount; outsider traits at 20th. Loses divine grace, lay on hands, mercies and channel: all your healing. |
2 | Martyr | Stigmata: bardic performances (inspire courage and more) that bleed you, in place of smite evil; auras at 20 ft. without your own immunities; any mercy you qualify for on each lay on hands, at a cost. Also loses divine grace and divine health. |
3 | Soul Sentinel | Reprieve and greater reprieve (lay on hands removes corruption effects) and immunity to hexes and curses at 11th. Costs two mercies and aura of justice. |
3 | Hunting Paladin | Hunt evil: track and mark one evil creature (smite arrives at 4th as level –3); ranger spells in place of some paladin spells; tireless aura at 8th. |
3 | Wilderness Warden | Natural defense (energy resistance and CMD), favored terrain, druid spells in some slots; smite at 4th as level –3. |
3 | Banishing Warden | Smite deals its bonus damage against any evil outsider; banishing smite on a confirmed critical at 3rd (replaces that mercy); allies can banish with aura of justice. For a planar campaign. |
3 | Ghost Hunter | Smite counts as ghost touch against the target (no DR bypass beyond DR/good); exorcise possession at 6th; speak to the restless at 9th. |
3 | Chosen One | An emissary familiar that becomes an outsider improved familiar at 7th and shares lay on hands and smite. No divine bond, and slower saves at first. | replaces=divine bond. alters divine grace, smite evil, lay on hands, channel positive energy
3 | Mind Sword | A telekinetic melee attack (as the universalist\'s hand of the apprentice) in place of lay on hands, mercies and channel; psychic spells added. Loses all healing. |
3 | Kraken Slayer | Smite\'s first-hit bonus works only against evil aquatic creatures; immunity to their poisons; aura of elusion against grapples at 14th. Aquatic campaigns. | {R}
3 | Champion of the Cascade | No armor penalty on Acrobatics and Swim; lay on hands grants water walk; rising tide reshapes water and terrain. In place of divine health, mercies and divine bond. | {R}
2 | Redeemer | Merciful smite (nonlethal without penalty), +2 Diplomacy with monstrous creatures, pact of peace at 8th. Allows evil associates who can be redeemed. |
2 | Divine Guardian | Divine troth: protect one ally a day; Bodyguard and In Harm\'s Way for that ally at 3rd; bonus defensive feats at 7th, 10th and 13th. No spells. |
2 | Combat Healer Squire | Heal-skill tricks: stabilize without provoking, dress wounds, first aid as a swift action. Costs detect evil, divine grace and divine health: a high price. |
2 | Dusk Knight | Smite grants concealment against the target but no extra damage; darkvision for allies; Blind-Fight and Stealth in darkness. |
2 | Forest Preserver | Favored terrain (forest or jungle), woodland stride, druid plant spells, fire resistance aura. Costs most of your auras. |
2 | Tranquil Guardian | Touch of Serenity, serene strike on criticals, aura of calm. A pacifist paladin with no smite. |
2 | Invigorator | Bestow hope (temporary hit points and bonuses for allies) in place of smite; holy fount at 11th; breath of life at 20th. |
2 | Knight of Coins | Detect forgeries and blessings of prosperity in place of three mercies; more skills. A merchant\'s paladin. | {R}
2 | Pearl Seeker | Psychic Sensitivity, an aquatic domain power, spontaneous casting from the bloodrager table, and a hippocampus mount. | replaces=detect evil, aura of courage, aura of resolve, channel positive energy. alters armor proficiency, class skills, spells, divine bond; {R}
2 | Scion of Hidden Unicorn Lord | Share divine grace with allies, an eagle companion, consensus votes, summon an avoral at 11th. Hidden Republic. | {R}
2 | Hidden Name 884 Enforcer | Detect chaos and smite chaos in place of detect evil and smite evil; aura of order. Hidden Valor Goddess only. | {R}
2 | Sword of Valor | Act in a surprise round for a smite or lay on hands use; temporary hit points from channel; worthy enemy at 11th. Hidden Valor Goddess only. | {R}
2 | Hidden Name 6\'s Seeker | Detect constructs and smite constructs only; adamantine aura at 14th. Hidden Forge God only; very narrow. | {R}
2 | Stonelord | Stonestrike, natural armor and DR/adamantine, defensive stance, an earth elemental servant. Loses smite, grace, mercies, bond and channel. Dwarf only. | {R}
2 | Silver Champion | A drake companion and dragon domain spells instead of the paladin list. Hidden Dragon Father only. | {R}
2 | Temple Champion | A domain power and a warpriest minor blessing in place of spells, divine bond and aura of justice. | ask={ask["deity"]}
2 | Chaos Knight | Entropic touch and maelstrom blessings in place of lay on hands and mercies. Chaotic good. | {R}
2 | Faithful Wanderer | No aura; stalk evil instead of limited smites; a wasteland survivor\'s skills. Hidden Demon Rift campaigns. | replaces=aura of good, detect evil, aura of justice, holy champion. alters smite evil, divine bond, the auras, class skills; {R}
2 | Tortured Crusader | Torment, more skills, no healing for others, second chance and last stand. A grim horror-campaign paladin. | replaces=detect evil, divine grace. alters smite evil, lay on hands, channel energy, divine bond, the auras, mercy, spellcasting, class skills
2 | Vindictive Bastard | An ex-paladin archetype: vindictive smite against whoever hurt you or an ally, solo tactics and teamwork feats, gang up. Taken only after you fall. |
''', extra='replaces', sort=True)
