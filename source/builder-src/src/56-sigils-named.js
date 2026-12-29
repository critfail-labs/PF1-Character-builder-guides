/* ---------- named magic armor, shields and weapons as sigils (Gambit) ----------
   "Flame Tongue" is a +1 flaming burst longsword with powers of its own. As a sigil all it does goes onto another masterwork weapon, as a
   change against the plain item it is made on: Celestial Armor turned medium armor into light, so it turns full plate into medium armor.
   The rows' names say it all, so a save has no field for it:
     "Celestial Armor"                                      the item of the rules: its base with its sigil
     "+1 flaming burst greatsword (Flame Tongue sigil)"     the sigil on something else
     "Flame Tongue sigil"                                   taken off; "Flame Tongue sigil (+2 flaming burst)" when its plus was changed
   namedArms(rec)     what a named item is made of { rec, mode, base, mat, mw, enh, abil, more: what its own powers cost }, or null
   namedSigil(name)   the record of the sigil in a row's name, or null
   armorChange(rec)   what it changes on body armor and shields, worked out from its record: AC, max Dex, check penalty, spell failure,
                      weight class, and its other effects
   NAMED_WEAPON       what it changes on a weapon, read from its text by hand:
                        range +N ft (throws: it can be thrown even if the plain one can't), reach +N ft, dice: sizes up,
                        type: its damage type, plus: a damage type more, light, finesse, trip, say: lines for the table
   NAMED_BASE         what the items are made on whose record doesn't say it (rec.arm.b, for most armor). A new named item needs a line here.
   Everything works without the Gambit switch too, so such a name never loses its numbers. Moving sigils: 56-sigils.js. */
const NAMED_BASE = (() => { const m = new Map(), t = {
  '+1 madu (leather)': ['Hidden Name 165 Madu'], '+2 madu (leather)': ['Elephant Shield'], '+1 aklys': ['Lashing Aklys'], '+1 ankus': ['Goad of Obedience'],
  '+1 battle aspergillum': ['Alchemist\'s Aspergillum', 'Channeler\'s Aspergillum', 'Everflowing Aspergillum'], '+1 bane battleaxe': ['Undercutting Axe'],
  '+1 battleaxe': ['Axe of the Imperative', 'Runechill Hatchet', 'Shields\' Bane (Hidden Viking)'], '+1 frost wounding battleaxe': ['Frostblood Axe'],
  '+3 battleaxe': ['Axe of Forced Life'], 'adamantine battleaxe': ['Adamantine Battleaxe'], '+1 bill': ['Hidden Name 434 Blade'],
  '+1 heartseeker elven curve blade': ['Hidden Revenge Goddess Kiss'], '+1 spring blade': ['Grafting Blade'],
  '+3 holy bane cold iron elven curve blade': ['Demonsorrow Curve Blade'], '+1 keen claw blades': ['Rending Claw Blade'], '+1 seeking blowgun': ['Savage Sting'],
  '+3 distance sniping (greater) blowgun': ['Skulking Sniper\'s Blowgun'], '+2 reliable blunderbuss': ['Depth Charger'], '+2 sonic boom blunderbuss': ['Shockwave Blunderbuss'],
  '+1 bolas': ['Grasping Bolas', 'Hammertail'], '+1 hidden plateau clans bolas': ['Hidden Name 81 Spirit Bolas'], '+1 earth breaker': ['Judicial Hammer', 'Hidden Plateau\'s Thunder (Hidden Plateau Clans)'],
  '+1 thundering earth breaker': ['Earthcracker'], '+2 anarchic flaming earth breaker': ['Earth Breaker of Righted Injustice'], '+3 earth breaker': ['Density Hammer'],
  '+1 ghost touch nine-ring broadsword': ['Nine-Fold Spirit Sword'], '+2 nine-ring broadsword': ['Ten-Ring Sword'], '+1 blinding buckler': ['Brilliant Bulwark'],
  '+2 buckler': ['Starsling Buckler'], '+1 sword cane': ['Diplomat\'s Traveling Stick'], '+2 sword cane': ['Scoundrel’s Sword Cane'], '+1 cestus': ['Cestus of Security'],
  '+1 spiked chain': ['Hooked Massacre', 'Umbral Chain'], '+1 vicious spiked chain': ['Shadowbound Chains'], '+2 adamantine spiked chain': ['Grasp of Torment'],
  '+1 club': ['Beaststrike Club', 'Censuring Placard'], '+1 ghost touch mere club': ['Spirit Caller'], '+1 thundering club': ['Korrigan Club'],
  '+2 mithral armored coat': ['Lifecollar Coat'], '+1 bane light crossbow': ['Fugitive Finder'], '+1 bane seeking repeating heavy crossbow': ['Crossbow of Retribution'],
  '+1 distance hand crossbow': ['Skyrocket Crossbow'], '+1 hand crossbow': ['Secret Crossbow'], '+1 light crossbow': ['Wyvernsting'],
  '+1 repeating heavy crossbow': ['Nightpiercer'], '+1 repeating light crossbow': ['Vaultbow'], '+1 seeking light crossbow': ['Cornerstone Crossbow'],
  '+2 distance light crossbow': ['Shade Bow'], '+2 endless ammunition light crossbow': ['Silent Sentry Crossbow'], '+2 frost repeating heavy crossbow': ['Frozen Crossbow'],
  '+2 light crossbow': ['Mage\'s Crossbow'], '+3 bane conserving heavy crossbow': ['Cerebrum Drill'], '+3 seeking light crossbow': ['Stalker\'s Crossbow'],
  '+1 cutlass': ['Cutlass of Waves', 'Tidewater Cutlass'], '+1 adamantine swordbreaker dagger': ['Shrivelblade'], '+1 bane dagger': ['Dagger of Repose'],
  '+1 dagger': ['Arachnid\'s Fang', 'Hidden Name 355\'s Love', 'Dagger of Black Sands', 'Dagger of Doubling', 'Dagger of Repossession', 'Dagger of Venom', 'Hidden Poisoners Guild Blade', 'Deadly Kiss', 'Fate Blade', 'Heartripper Blade', 'Sacrificial Dagger', 'Serpent\'s Fang', 'Triple-Stinging Blade (Hidden Revenge Goddess)', 'Master\'s Woe Stiletto', 'Snakebite Dagger'],
  '+1 dancing dagger': ['Hateful Sting'], '+1 frost dagger': ['Icicle Wand', 'Shard of Cocytus', 'Shard of Winter'], '+1 ghost touch adamantine dagger': ['Keyhole Stiletto'],
  '+1 keen returning mithral dagger': ['Dagger of a Thousand Bites'], '+1 vicious punching dagger': ['En-Nebi, Blade of the Leopard'],
  '+1 wounding dagger': ['Bone Bearer\'s Cutter'], '+2 dagger': ['Assassin\'s Dagger', 'Mind\'s Eye Blade'], '+2 keen dagger': ['Shadow\'s Touch'],
  '+2 keen wounding punching dagger': ['Spider\'s Fang'], '+2 wounding dagger': ['Bloodthirst Dagger', 'Traitor\'s Blade'], '+3 ghost touch dagger': ['Spirit Blade'],
  '+3 keen vicious dagger': ['Blade of the Willing Martyr'], 'adamantine dagger': ['Adamantine Dagger'], 'masterwork silver dagger': ['Masterwork Silver Dagger'],
  '+1 bane dogslicer': ['Junkblade (Goblin)'], '+2 falcata': ['Purging Falcata'], '+1 flaming falchion': ['Redlust\'s Daughter'], '+1 unholy falchion': ['Fanged Falchion'],
  '+3 keen vicious falchion': ['Warbringer'], '+1 fighting fan': ['Courtesan\'s Ire'],
  '+1 heavy flail': ['Earthenflail', 'Obliviating Flail', 'Reaper\'s Lantern'], '+1 speed heavy flail': ['Serpent-Necked Flail'], '+2 heavy flail': ['Spine Flail'],
  '+1 gauntlet': ['Constrictor\'s Gauntlets'], '+1 spiked gauntlet': ['Fist of the Pit'], '+2 wounding spiked gauntlet': ['Goreclaw of Hidden Name 464'],
  '+1 shock gladius': ['Lizardmarked Blade'], '+1 glaive': ['Blade of Three Fancies'], '+2 cold iron glaive': ['Summoner\'s Sorrow'],
  '+1 glaive-guisarme': ['Glaive-Guisarme of the Vanguard'], '+1 adamantine greataxe': ['Brutal Axe'],
  '+1 greataxe': ['Cave Dweller\'s Greataxe', 'Life Drinker', 'Rusting Teeth of the Rough Beast'], '+1 keen greataxe': ['Swift Obsidian Greataxe'],
  '+2 keen greataxe': ['Crowcaller'], '+2 keen vorpal greataxe': ['Hidden Name 870\'s Harm'], '+3 impact greataxe': ['Labrys of the Stone Idol'],
  '+3 unholy greataxe': ['Boneshaking Cleaver'], '+1 seaborne greatclub': ['Pirate\'s Arm'],
  '+1 greatsword': ['Black Eagle\'s Blade', 'Blade of Binding', 'Bloodlight', 'Shearing Sword'], '+1 holy greatsword': ['Sword of Vengeance'],
  '+1 keen greatsword': ['Hidden Battle God\'s Thorn', 'Headsman\'s Blade'], '+2 greatsword': ['Hellcaller\'s Edge'], '+3 adamantine greatsword': ['Executioner\'s Hand'],
  '+3 frost greatsword': ['Frost Brand'], '+3 greatsword': ['True Warrior\'s Blade (Hidden North Tribes)'], '+3 wounding bane greatsword': ['Hidden Name 311'],
  '+1 bane guisarme': ['Dragoncatch Guisarme'], '+2 bane guisarme': ['Dragon\'s Tail'], '+1 halberd': ['Flaying Halberd'], '+2 bane halberd': ['Dragon\'s Doom'],
  '+1 light hammer': ['Hidden Ale God Fighting Tankard'], '+1 meteor hammer': ['Polarity Hammer'], '+1 returning light hammer': ['Ricochet Hammer'], '+1 hook hand': ['Wizard Hook'],
  '+1 handwraps': ['Infested Bandages'], '+1 harpoon': ['Buoyant Harpoon'], '+1 returning harpoon': ['Vindictive Harpoon'], '+2 ominous harpoon': ['Leviathan\'s Terror'],
  '+2 wounding harpoon': ['Errani Hidden Name 862 (Gillmen)'], '+1 bolstering dragonhide hide': ['Hide of the Dragonrider'], '+1 glorious bane katana': ['Blade of the Rising Sun'],
  '+1 merciful katana': ['Dueling Bokken (Tengu)'], '+3 ki intensifying katana': ['Blade of the Sword-Saint'], '+1 khopesh': ['Natron Fang', 'Riddling Khopesh'],
  '+2 flaming khopesh': ['Risen Blade'], '+1 klar': ['Hidden Plateau\'s Fang'], '+1 kukri': ['Bloodletting Kukri'], '+1 kusarigama': ['Dancing Wasp'],
  '+1 keen lance': ['Shieldsplitter Lance'], '+1 lance': ['Lance of Jousting'], '+2 lance': ['Knight-Captain\'s Lance', 'Mammoth Lance'], '+3 lance': ['War Lance'],
  '+1 heavy wrist launcher': ['Biting Bracelet', 'Launcher of Distraction'], '+1 adaptive flaming composite longbow': ['Bow of Ashes'],
  '+1 adaptive seeking composite longbow': ['Windreader\'s Bow'], '+1 composite longbow': ['Angelfall Bow'],
  '+1 endless ammunition distance composite longbow': ['Bow of the Hidden Hunt God'], '+1 longbow': ['Kinbonded Bow'], '+2 bane longbow': ['Hidden Name 578'],
  '+2 composite longbow': ['Oathbow'], '+2 designating (lesser) composite longbow': ['Thorn Bow'], '+2 flaming burst longbow': ['Dragonbreath Bow'],
  '+2 seeking composite longbow': ['Daikyu of Commanding Presence'], '+3 composite longbow': ['Starbow'], '+5 second chance longbow': ['Arrow Splitter'],
  '+1 bane longspear': ['Heartspit'], '+1 longspear': ['Impaler of Thorns', 'Fiend\'s Relief'], '+1 benevolent mithral longsword': ['Rose Knight\'s Blade'],
  '+1 flaming burst brilliant energy longsword': ['Sword of Inner Fire'], '+1 flaming burst longsword': ['Flame Tongue'],
  '+1 holy bane cold iron longsword': ['Crusader\'s Longsword'], '+1 longsword': ['Inheritor\'s Light', 'Shatterspike'], '+2 cold iron longsword': ['Holy Avenger'],
  '+2 cruel longsword': ['Pactseeker\'s Blade'], '+2 holy mithral longsword': ['Hidden Unicorn Lord Blade'],
  '+2 longsword': ['Hero\'s Blade', 'Nine Lives Stealer', 'Scalerazor (Hidden Sunken Empire)', 'Screaming Blade', 'Sword of Life Stealing', 'Sword of Tempests', 'Devil\'s Key'],
  '+3 cold iron longsword': ['Sacred Avenger'], '+3 longsword': ['Sword of the Planes'], 'masterwork cold iron longsword': ['Cold Iron Masterwork Longsword'],
  '+1 adamantine light mace': ['Slaver\'s Cane'], '+1 axiomatic heavy mace': ['Mace of Keys'], '+1 flaming light mace': ['Hell\'s Eye'],
  '+1 heavy mace': ['Battlepot Cauldron', 'Boulderhead Mace'], '+1 light mace': ['Signifer\'s Fist'], '+2 heavy mace': ['Mace of Terror'],
  '+1 morningstar': ['Enduring Bloom', 'Everbloom Thorn', 'Everbloom\'s Rose'], '+1 returning huntsman hunga munga': ['Hunter\'s Mambele (Hidden Jungle)'],
  '+2 shock musket': ['Withershot'], '+1 thundering naginata': ['The Thundering Blade of the House of Hidden Name 471'], '+1 distance net': ['Net of Snaring'],
  '+1 ghost touch net': ['Force Net'], '+1 net': ['Devil Catcher'], '+3 nodachi': ['Hidden Name 537, the Cutting Light'], '+2 nunchaku': ['Dragonmaw Nunchaku'],
  '+1 putrid padded': ['Bilgewater Coat'], '+1 thundering pepperbox': ['Doubleshot Pepperbox'], '+2 bane greater lucky pepperbox': ['Gun with No Name'],
  '+1 adamantine heavy pick': ['Pick of Stonecleaving'], '+1 light pick': ['Chupar Pick'], '+1 vicious heavy pick': ['Hidden Name 970\'s Tusks'],
  '+2 adamantine heavy pick': ['Mount-Splitting Pick (Dwarf)'], '+4 adamantine heavy pick': ['Blancher'], '+1 boarding pike': ['Boarding Pike of Repelling'],
  '+1 double-barreled pistol': ['Loudshot Pistol', 'Shieldmarshal\'s Pistol', 'Traitorous Blaster'], '+1 flaming dragon pistol': ['Guns of the Twin Drakes'],
  '+1 flaming pistol': ['Firedrake Pistol'], '+1 merciful pistol': ['Peacekeeping Pistol'], '+1 reliable distance pistol': ['Enervating Pistol'],
  '+2 double-barreled pistol': ['Seraphic Pistol'], '+5 pistol': ['Pistol of the Infinite Sky'], '+1 darkwood quarterstaff': ['Quarterstaff of Vaulting'],
  '+1 disruption invigorating quarterstaff': ['Hourglass Quarterstaff'],
  '+1 quarterstaff': ['Hurricane Quarterstaff', 'Quarterstaff of Entwined Serpents', 'Treekeeper\'s Staff (Elf)'], '+2 cruel quarterstaff': ['Shadow Spike'],
  '+2 quarterstaff': ['Quarterstaff of Contemplation'], '+3 defending darkwood quarterstaff': ['Staff of the Hooded Cobra'], '+3 quarterstaff': ['Spellbreaker'],
  '+1 ranseur': ['Ranseur of the Gargoyle'], '+1 bane mithral rapier': ['Silverfang'], '+1 dueling rapier': ['Disarming Blade'],
  '+1 holy rapier': ['Luthier\'s Rapier'], '+1 keen rapier': ['Gentleman\'s Foil (Hidden Old Empire)'],
  '+1 rapier': ['Brine’s Sting', 'Carouser\'s Retort', 'Grudge Blade', 'Lacerating Rapier', 'Swashbuckler\'s Rapier'], '+2 countering dueling rapier': ['Duelist\'s Comate'],
  '+2 injecting wounding rapier': ['Snakebite'], '+2 rapier': ['Rapier of Battlefield Movement'], '+2 wounding rapier': ['Rapier of Puncturing'],
  '+3 rapier': ['Banshee\'s Howl', 'Red Crusader\'s Quill'], '+1 war razor': ['Final Word'], '+3 vorpal war razor': ['Mournful Razor'],
  '+1 corrosive sawtooth sabre': ['Fuming Blood Sabre'], '+2 speed sawtooth sabre': ['Crimson Bluff'], '+2 adamantine sai': ['Hidden Name 124, the Silent Crane'],
  '+3 shock sansetsukon': ['Hidden Name 405, the Raging Cyclone'], '+1 bladed scarf': ['Wanderer\'s Scarf'], '+1 mithral bladed scarf': ['Channeler\'s Scarf', 'Trailwalker'],
  '+1 flaming scimitar': ['Fire Goddess\'s Blade'], '+1 frost scimitar': ['Rimeblade'], '+1 keen heartseeker spellstealing scimitar': ['Scimitar of the Spellthief'],
  '+1 scimitar': ['Dawnfire'], '+1 transformative scimitar': ['Erratic Blade'], '+1 valiant scimitar': ['Valorous Blade'], '+2 cruel furyborn scimitar': ['Spiteful Scimitar'],
  '+2 dancing keen ghost touch scimitar': ['Ghost Iron Scimitar'], '+2 scimitar': ['Scimitar of the Striking Wing'], '+2 vicious scimitar': ['The Brazen Claw'],
  '+3 scimitar': ['Emerald-Eyed Blade', 'Sylvan Scimitar'], '+1 brilliant energy scythe': ['Void Scythe'], '+1 scythe': ['Death Bill', 'Nail of the Princess'],
  '+2 keen unholy scythe': ['Reaver\'s Scythe'], '+2 scythe': ['Harbinger\'s Scythe'], '+3 scythe': ['Rotcarver'], '+1 shortbow': ['Serpentseeker Bow'],
  '+2 composite shortbow': ['Swarmbow'], '+2 shortbow': ['Cavalryman\'s Bow'], '+1 shortspear': ['Fang of Erebus', 'Hidden Name 120 Spear'], '+3 bane shortspear': ['Seaspike'],
  '+1 frost sickle': ['Emberchill'], '+1 spell storing mithral sickle': ['Midsummer Sickle'], '+1 frost sling': ['Frostbite Sling'],
  '+1 sling': ['Scatter Sling', 'Smuggler\'s Sling'], '+1 monk\'s spade': ['Trailblazor\'s Spade'], '+1 bane boar spear': ['Dinosaur-Killer'],
  '+1 boar spear': ['Spear of Manhunting'], '+1 ghost touch spear': ['Spear of the Honored Ancestors'], '+1 keen shock spear': ['Stormcaller'],
  '+1 keen spear': ['Bloodstone Impaler'], '+1 returning spear': ['Skirmishing Spear'], '+1 spear': ['Spear of the Watchful Guardian'], '+2 bane spear': ['Heartswood Spear'],
  '+2 keen returning spear': ['Chada\'s Harpoon'], '+2 spear': ['Farspear'], '+3 halfling sling staff': ['Avalanche Sling Staff'],
  '+3 seeking halfling sling staff': ['Clever Sling Staff (Halfling)'], '+1 shock starknife': ['Sparkwake Starknife'], '+1 starknife': ['Shooting Starknife'],
  '+2 returning starknife': ['Starknife of the Void'], '+2 starknife': ['Crystalline Starknife'], '+2 wounding starknife': ['Hunter\'s Starknife'],
  '+1 animated light fortification heavy steel': ['Hidden Name 268\'s Iron'], '+1 heavy steel': ['Breach Barrier'], '+1 cold iron short sword': ['Whisper and Shadow'],
  '+1 dancing short sword': ['Cutthroat\'s Apprentice', 'Guarding Blade'], '+1 frost keen short sword': ['Blade of the Ice Stalker'],
  '+1 keen short sword': ['Clicking Blade', 'Murderer\'s Machete'], '+1 ki focus temple sword': ['Monastic Warden'], '+1 limning short sword': ['Arrow Slicer'],
  '+1 short sword': ['Black Alibi', 'Doppelganger\'s Sword', 'Gloom Blade', 'Shadow Cleaver (Elf)', 'Sword of Subtlety'], '+1 two-bladed sword': ['Shifter\'s Sorrow'],
  '+2 adamantine bastard sword': ['Bastard\'s Sting'], '+2 bastard sword': ['Sacrificial Sword', 'Sun Blade'], '+2 cold iron bastard sword': ['Iron Lash'],
  '+2 countering impervious hidden dueling school dueling sword': ['Hidden South Lands Edge'], '+2 defending bastard sword': ['Talonstrike Sword'], '+2 frost short sword': ['Ice Fang'],
  '+2 holy bastard sword': ['Valor\'s Minion'], '+2 huntsman bastard sword': ['Wolflord\'s Fang'], '+2 keen short sword': ['Sporeblade'],
  '+2 keen wounding short sword': ['Murderer\'s Machete, Greater'], '+2 short sword': ['Closing Offer', 'Rabbit\'s Blade'], '+1 keen hidden name 112': ['Wavecutter'],
  '+1 tetsubo': ['Oathtaker'], '+3 tetsubo': ['Wandering Punishment'], '+1 bane trident': ['Zul', 'Triton\'s Trident'],
  '+1 trident': ['Barracuda\'s Bite', 'Fighter\'s Fork', 'Stormstrike', 'Trident of Fish Command', 'Trident of Stability'], '+2 trident': ['Trident of Warning'],
  '+4 shock trident': ['Trident of the Storm Captain'], '+1 mighty cleaving urumi': ['Steadfast Urumi'], '+1 wakizashi': ['Whispering Shrike'],
  '+1 bane dwarven waraxe': ['Axe of Felling'], '+1 anarchic warhammer': ['Chaos Hammer'], '+1 flaming warhammer': ['Hidden Name 308'],
  '+1 ghost touch disruption warhammer': ['Ghoul\'s Lament'], '+1 warhammer': ['Hidden Republic Emancipation Hammer', 'Dwarfbond Hammer', 'Hidden Name 6\'s Sledge', 'Shatterstone Hammer'],
  '+2 mighty cleaving warhammer': ['Marrowcracker'], '+2 warhammer': ['Dwarven Thrower', 'Frost-Thunder Hammer'], '+3 adamantine warhammer': ['Hearthhammer'],
  '+3 impact warhammer': ['Hammer of Seismic Assault'], '+3 warhammer': ['Molvënn'], '+1 bane whip': ['Tamer\'s Whip'], '+1 deadly whip': ['Vengeful Kiss'],
  '+1 dueling scorpion whip': ['Tigress\'s Strand'], '+1 flaming whip': ['Balor\'s Lash'], '+1 frost vorpal whip': ['Frostkiss Whip'],
  '+1 ghost touch bane whip': ['Lady\'s Spiral'], '+1 scorpion whip': ['Fleshwarped Scorpion\'s Tail', 'Nimble Whip'], '+1 shock whip': ['Hidden Name 376, the Kyton Scourge'],
  '+1 unholy scorpion whip': ['Hellscourge'], '+1 vicious scorpion whip': ['Lash of the Howler'], '+1 whip': ['Hangman\'s Noose', 'Perfectionist Hidden Name 717'],
  '+1 wounding whip': ['Sadist\'s Lash'], '+2 corrosive whip': ['Greenblood Scourge'], '+2 scorpion whip': ['Scorpion Tail Whip'], '+2 whip': ['Mokele-Mbembe Tail Whip'],
  '+5 flaming burst whip': ['Master\'s Lash'],
}; for (const b in t) for (const n of t[b]) m.set(n, b); return m; })();
const NAMED_WEAPON = {
  'Dwarfbond Hammer': { range: 20, throws: true, say: ['In a dwarf\'s hands: +2 instead of +1, returning', 'Thrown: +1d8 damage against giants'] },
  'Dwarven Thrower': { range: 30, throws: true, say: ['In a dwarf\'s hands: +3 instead of +2, returning', 'Thrown: +1d8 damage, +2d8 against giants'] },
  'Fang of Erebus': { range: 10 },
  'Spine Flail': { reach: 5, near: true, type: 'S' },
  'Barracuda\'s Bite': { say: [k => `3 times a day, swift: reach ${k(10)} ft. for one attack`] },
  'Boarding Pike of Repelling': { say: [k => `On command, swift: reach ${k(10)} ft. for 1 round, but not against foes nearer than that`] },
  'Hooked Massacre': { say: [k => `Free action: reach ${k(5)} ft. for 1 round, but not against adjacent foes`] },
  'Fighter\'s Fork': { say: [k => `Swift, made longer: two-handed, reach ${k(5)} ft.`, 'Swift, made shorter: light, or thrown like a javelin (30 ft.)'] },
  'Trailwalker': { say: [k => `In a full attack: reach ${k(5)} ft., adjacent foes too`] },
  'Farspear': { say: ['Standard action: one melee attack against a foe within 60 ft.'] },
  'Frostkiss Whip': { dice: 1, say: ['On command: lethal damage, and armor doesn\'t stop it'] },
  'Lizardmarked Blade': { say: ['Once a day, 10 minutes: damage as if one size larger'] },
  'Dueling Bokken (Tengu)': { type: 'B' }, 'Molvënn': { plus: 'P', say: ['In a barbarian\'s hands: +5 thundering, twice the Strength bonus two-handed'] },
  'Murderer\'s Machete': { plus: 'S' }, 'Murderer\'s Machete, Greater': { plus: 'S' },
  'Hammer of Seismic Assault': { say: ['Swift: piercing damage for one blow'] }, 'Heartswood Spear': { say: ['Swung as a staff: bludgeoning damage and disruption'] },
  'Mournful Razor': { light: true }, 'Seaspike': { finesse: true }, 'Scoundrel’s Sword Cane': { finesse: true },
  'Axe of Felling': { trip: true, say: ['Trips foes up to two sizes larger'] }, 'Ranseur of the Gargoyle': { say: ['+2 more on disarm checks'] },
  'Mokele-Mbembe Tail Whip': { say: ['+1d6 sonic damage'] }, 'Hidden Plateau\'s Thunder (Hidden Plateau Clans)': { say: ['+1d6 electricity damage', '+1d6 sonic damage'] },
  'Fate Blade': { say: ['Counts as silver'] }, 'Knight-Captain\'s Lance': { say: ['Counts as silver'] }, 'Everflowing Aspergillum': { say: ['Counts as good'] },
  'Firedrake Pistol': { say: ['All its damage can be fire damage'] }, 'Glaive-Guisarme of the Vanguard': { say: ['Braced against a charge: +3 instead of +1, and +2d6 damage'] },
  'Sun Blade': { say: ['Against evil creatures: +4 instead of +2', 'Against undead: double damage, critical one step higher (×2 to ×3)'], light: true },
};

const namedLabel = rec => rec.n.replace(/\s*\(([^()]*)\)/g, ', $1'); // "Goblin Plate (Goblin)": no brackets inside brackets
let NAMED_LABELS = null; const NAMED_ARMS = new Map(), ARMOR_CHANGES = new Map(), CHANGED_WEAPONS = new Map();
/** Every named item that can be a sigil, by the name its sigil has. */
const namedLabels = () => NAMED_LABELS || (NAMED_LABELS = new Map(D.items.filter(x => namedArms(x)?.enh).map(x => [lc(namedLabel(x)), x])));
function namedArms(rec) {
  if (!rec || !NAMED_BASE.has(rec.n) && !rec.arm) return null; if (NAMED_ARMS.has(rec.n)) return NAMED_ARMS.get(rec.n);
  const A = rec.gp != null && !rec.kind && readArms(NAMED_BASE.get(rec.n) || rec.arm.b); let N = null;
  if (A && !A.left && mkGroupOk(A.mode, A.e.g)) {
    N = { rec, mode: A.mode, base: A.e.n, mat: A.mat, mw: A.mw, enh: A.enh, abil: A.abil.map(it => it.n), more: 0 };
    const own = sigilPrice(N); N.more = Math.max(-own, rec.gp - armsQuote(N).total + (+priceOf(A.e) || 0) - (+A.e.gp || 0)); // its price has the gun's normal one in it
  }
  NAMED_ARMS.set(rec.n, N); return N;
}
const namedSigil = name => { const m = SIGIL_TAIL.exec(name) || /^(.+) sigil(?: \([^()]*\))?$/i.exec(oneName(name)); return m ? namedLabels().get(lc(m[1])) || null : null; };
/** The named item's record when this is its sigil on another weapon or armor, not the loose one. */
const namedOn = name => SIGIL_TAIL.test(name) ? namedSigil(name) : null;

/* ---- armor and shields ---- */
const BODY_FX = { maxdex: /^maxdex =(\d+)$/i, acp: /^acp =-?(\d+)$/i, asf: /^asf =(\d+)$/i }, fxParts = fx => S(fx).split(';').map(p => p.trim()).filter(Boolean);
const isBodyFx = p => /^ac (armor|shield) \+/i.test(p) || Object.values(BODY_FX).some(re => re.test(p));
/** The numbers of the armor itself in a line of effects: { ac, acp, asf } and maxdex, Infinity without a limit. */
function bodyNumbers(fx) {
  const l = fxParts(fx), num = (re, none) => { for (const p of l) { const m = re.exec(p); if (m) return +m[1]; } return none; };
  return { ac: num(/^ac (?:armor|shield) \+(\d+)/i, 0), maxdex: num(BODY_FX.maxdex, Infinity), acp: num(BODY_FX.acp, 0), asf: num(BODY_FX.asf, 0) };
}
const WEIGHTS = ['light', 'medium', 'heavy'];
function armorChange(rec) {
  let X = ARMOR_CHANGES.get(rec.n); if (X) return X; const base = NAMED_BASE.get(rec.n) || rec.arm.b, plain = gearEffectGuess(base, '', null), all = gearEffectGuess(rec.n, '', null), a = bodyNumbers(all), b = bodyNumbers(plain), had = fxParts(plain);
  const at = w => WEIGHTS.indexOf(w), was = armorTypeNamed(base, ''), now = armorTypeOf({ item: rec.n, effects: all }), known = a.ac > 0; // no numbers known: nothing to compare
  X = { ac: known ? a.ac - b.ac : 0, maxdex: !known || a.maxdex === b.maxdex ? 0 : a.maxdex - b.maxdex, acp: known ? a.acp - b.acp : 0, asf: known ? a.asf - b.asf : 0, weight: was && now ? at(now) - at(was) : 0, fx: fxParts(all).filter(p => !isBodyFx(p) && !had.includes(p)) };
  ARMOR_CHANGES.set(rec.n, X); return X;
}
const changedWeight = (w, X) => w && WEIGHTS[Math.max(0, Math.min(2, WEIGHTS.indexOf(w) + X.weight))];
/** What a named sigil makes of this armor's weight class, in armorOfItem's form (50-templates.js). made: the class it was made in, for proficiency. */
function sigilArmor(name) {
  const rec = namedOn(name), N = namedArms(rec), b = bareArms(name); if (!N || N.mode === 'weapon') return null;
  return { b, cat: changedWeight(armorTypeNamed(b, ''), armorChange(rec)), made: changedWeight(armorTypeNamed(b, '', true), armorChange(rec)) };
}
/** The effects of a weapon, armor or shield with a named sigil on it. */
function namedEffects(name) {
  const rec = namedOn(name), bare = bareArms(name); if (namedArms(rec).mode === 'weapon') return gearEffectGuess(rec.n, '', null);
  const X = armorChange(rec), l = fxParts(armorEffect(bare)), b = bodyNumbers(l.join(';')); if (!l.length) return X.fx.join('; ');
  const dex = b.maxdex + X.maxdex, acp = Math.max(0, b.acp + X.acp), asf = Math.max(0, b.asf + X.asf);
  return [l[0].replace(/\d+$/, v => Math.max(0, +v + X.ac)), dex < Infinity && `maxdex =${Math.max(0, dex)}`, acp && `acp =-${acp}`, asf && `asf =${asf}`, ...l.filter(p => !isBodyFx(p)), armorAbilities(bare), ...X.fx].filter(Boolean).join('; ');
}

/* ---- weapons ---- */
const weaponReach = w => (/\breach\b/i.test(w.spec || '') ? sameWeapon('whip', w.n) || sameWeapon('scorpion whip', w.n) ? 15 : 10 : 5);
/** The weapon's record as a named sigil changes it; the record itself without a change to its numbers. */
function changedWeapon(w, rec) {
  const X = w && rec && NAMED_WEAPON[rec.n]; if (!X || !/^weapons-/.test(w.g || '')) return w; const key = rec.n + '|' + w.n; if (CHANGED_WEAPONS.has(key)) return CHANGED_WEAPONS.get(key);
  const now = {}, ft = +(/(\d+)\s*ft/.exec(S(w.rng)) || [])[1] || 0, spec = s => { if (!new RegExp(`\\b${s}\\b`, 'i').test(S(now.spec ?? w.spec))) now.spec = [now.spec ?? w.spec, s].filter(v => v && v !== '—').join(', '); };
  if (X.range && (ft || X.throws)) now.rng = `${ft + X.range} ft.`; if (X.reach && W_IS.melee(w)) spec('reach'); if (X.trip) spec('trip');
  if (X.type) now.type = X.type; else if (X.plus && !W_IS.dmg(w, X.plus)) now.type = `${w.type} and ${X.plus}`;
  if (X.dice) now.dmg = S(w.dmg).replace(/\d+d\d+/g, d => DIE_UP[d] || d); if (X.light && W_IS.melee(w)) now.cat = 'Light'; if (X.finesse) now.finesse = true;
  const out = Object.keys(now).length ? Object.create(w, Object.fromEntries(Object.entries(now).map(([k, value]) => [k, { value, enumerable: true }]))) : w; CHANGED_WEAPONS.set(key, out); return out;
}
const DAMAGE_TYPES = { B: 'bludgeoning', P: 'piercing', S: 'slashing' };
/** What a named sigil does to an attack with this weapon, as lines: reach and range with the weapon's own worked in. */
function namedLines(name) {
  const rec = namedOn(S(name)), X = rec && NAMED_WEAPON[rec.n], w = X && weaponOf(bareArms(name)).w; if (!w) return [];
  const n = changedWeapon(w, rec), melee = W_IS.melee(w), own = weaponReach(w), types = t => S(t).replace(/\b[BPS]\b/g, c => DAMAGE_TYPES[c]);
  return [X.reach && melee && `Reach ${own + X.reach} ft. instead of ${own}${X.near ? ', adjacent foes too' : ''}`, n.rng !== w.rng && (W_IS.ranged(w) ? `Range ${n.rng} instead of ${w.rng}` : `Can be thrown, range ${n.rng}`),
    n.type !== w.type && `Damage type: ${types(n.type)}`, n.dmg !== w.dmg && 'Damage dice one size larger', n.cat !== w.cat && 'Handled like a light weapon', n.finesse && n.cat !== 'Light' && 'Works with Weapon Finesse',
    ...(X.say || []).map(s => typeof s === 'string' ? s : melee ? s(ft => own + ft) : '')].filter(Boolean).map(s => `${rec.n}: ${s}`);
}
