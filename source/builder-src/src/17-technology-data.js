/* ---------- which rule elements need which technology ----------
   Read by techTags() (17-technology.js). Every entry was picked from its rules text, not by its name alone: something that
   only mentions guns (Rapid Reload also works for crossbows, Sword and Pistol too) is not listed. Names are written as in
   the rules data, separated by "; "; "Name|class" is for an archetype name that several classes share.
   A new element is one more name here. tests/technology.js checks that every name exists. The needs are explained in
   TECH_NEEDS. Firearms not listed under "gear" count as early guns. */
const TECH_CLASSES = { Gunslinger: ['gunner'], Shieldmarshal: ['gunner'], Technomancer: ['high'] };
const TECH_DATA = {
  feat: {
    gunner: "Gunsmithing; Amateur Gunslinger; Extra Grit; Secret Stash Deed; Named Bullet; Leaping Shot; Musketeer's Dodge; Musketeer's Reposition; Ricochet Shot Deed; Sizzling Shot; Deft Shootist; Signature Deed; Goblin Gunslinger; Redirected Shot; Battering Ram; Black Powder Spectacle; Gun Twirling; Whip-Shot Deed; Blowout Shot Deed; Casterbane Shot; Dragon Shot; Fabulist; No Name; Recall Ammunition; Stock-Striker Style; Stock-Striker Sweep; Stock-Striker Takedown; Poison Shot Deed",
    early: 'Gunslinger; Covering Fire; Grand Duchy Familiarity; Spell Cartridges; Infused Spell Cartridges; Protective Line; Create Enhanced Firearm',
    cannon: 'Cannon Master', siege: 'Siege Engineer; Master Siege Engineer; Siege Commander; Siege Gunner', powder: 'Grenade Expert',
    high: "Technologist; Craft Technological Arms and Armor; Craft Technological Item; Craft Robot; Craft Cybernetics; Craft Pharmaceutical; Technology Adept; Robot's Bane; Scavenger's Luck; Technophobe; Wrest Charge; Nanite Disruption; Extra Surge; Rapid Recovery; Rapid Repair",
  },
  trait: {
    early: 'Volatile Fuse; Black Powder Bravado; Black Powder Fortune; Black Powder Interjection; Just Like New; Never Stop Shooting; Armed Grit; Larger Than Life; Reckless Contempt; Resolve of the Rejected; Startling Report; Unblemished Barrel; Gunworker; Hidden Gun City Engineer',
    clock: 'Clockwork Engineer; Clockwork Surgeon',
    high: 'Hidden Star-Metal Land Archaeologist; Robot Slayer; Against the Hidden Tech Wizards; Nanite Revival; Cellular Match; Blood Algorithm; Experimental Escapee; Divine the Mystery; Tarnished Halls Runner; Technic Tinkerer; Technological Brewmaster; Hidden Star-Metal Land Fluid Indulger',
  },
  archetype: {
    gunner: 'Gun Chemist; Holy Gun; Spellslinger; Gun Smuggler; Hidden Scarred Desert Drifter; Musketeer; Gunmaster; Steel Hound; Picaroon; Trophy Hunter; Toxic Sniper; Warlord|fighter; Techslinger',
    trench: 'Trench Fighter', clock: 'Tinkerer|alchemist; Clocksmith', siege: 'Siege Mage; Wyrm Sniper', cannon: 'Siege Gunner', powder: 'Gunpowder Bombardier',
    high: 'Techslinger; Hidden Star-Metal Land Scavenger; Hidden Star-Metal Land Liberator; Savage Technologist; Galvanic Saboteur; Cyber-Soldier',
  },
  spell: {
    early: 'Stabilize Powder; Damp Powder; Destabilize Powder; Weaken Powder; Violent Misfire; Violent Misfire, Greater; Flash Fire; Recoil Fire; Thunder Fire',
    siege: 'Energy Siege Shot; Energy Siege Shot, Greater; Magic Siege Engine; Magic Siege Engine, Greater; Siege Scatter; Telekinetic Assembly', clock: 'Wall of Clockwork',
    high: 'Antitech Field; Destroy Robot; Discharge; Discharge, Greater; Infuse Robot; Irradiate; Detect Radiation; Magic Circle Against Technology; Protection from Technology; Rebuke Technology; Recharge; Remove Radioactivity; Remove Radioactivity, Greater; Technomancy; Memory of Function',
  },
  item: {
    early: "Lucky; Lucky, Greater; Reliable; Reliable (greater); Dry Load; Dazzling; Sonic Boom; Enervating Pistol; Firedrake Pistol; Gun with No Name; Guns of the Twin Drakes; Loudshot Pistol; Peacekeeping Pistol; Pistol of the Infinite Sky; Seraphic Pistol; Shieldmarshal's Pistol; Shockwave Blunderbuss; Depth Charger; Traitorous Blaster; Withershot; Doubleshot Pepperbox; Burrowing Bullet; Dispelling Bullet; Tracer Bullet; Reporting Cartridge; Scouting Cartridge; Mage Shot (Acid); Mage Shot (Cold); Mage Shot (Electricity); Mage Shot (Fire); Swarm Bullet; Dry Load Powder Horn; Endless Bandolier; Beneficial Bandolier; Far-Reaching Sight; See Invisibility Sight; Seeker's Sight; Gunman's Duster; Deadshot Vest; Holdout Ring",
    moderngun: 'Maxim of Suppressive Fire', powder: "Dimensional Grenade; Unerring Grenade; Fugitive's Grenade", cannon: 'Sirocco Cannon', siege: "Scope of Stormsight; Hidden Valor Goddess's Needle",
    clock: 'Clockwork Armor; Clockwork Key (Hidden Coin God); Clockwork Bug; Clockwork Arm; Clockwork Prosthesis', high: 'Hidden Star-Metal Land Resistance Plate; Oculus of Magnetic Fury; Eyes of Mind Reading (Android); Lightning Gun; Expended Lightning Gun',
  },
  gear: {
    advanced: 'Revolver; Rifle; Pepperbox rifle; Shotgun; Double-barreled shotgun; Metal cartridge',
    moderngun: 'Madsen light machine gun; Maxim M1910 machine gun; Mosin-Nagant M1891 rifle; Nagant M1895 revolver; Radium pistol; Radium rifle; Thark rifle',
    modern: 'Aasen mortar; Hotchkiss 6 pounder; Gas cylinder; Lawrence 1917 flamethrower; Lawrence 1917 flamethrower fuel tank; M1914 grenade (concussion); M1914 grenade (fragmentation); M1917 chemical grenade',
    blackpowder: 'Black powder (dose); Black powder (keg); Black Powder',
    early: "Firearm bullet; Firearm oil; Bore brush; Gunsmith's kit (Kits)", gunner: "Gunslinger's kit",
    powder: 'Pull-cord grenade; Chroma grenade; Dung grenade; Fuse grenade; Pellet grenade; Sting grenade', cannon: 'Cannon ball; Flak', siege: 'Ballista net',
    clock: 'Clockwork dial; Clockwork oar; Clockwork prowler; Clockwork prowler (advanced)', high: 'Hidden Star-Metal Land Fluids',
  },
  option: {
    early: 'Black Powder Inquisition', siege: 'Siege Bomb*', clock: 'Clockwork familiar; Clockwork Heart; Clockwork Puppet; Spark of Innovation',
    high: 'Mindtech; Artificial Ascension; Techsmith; Psychic Battery (Su); Mind Over Augmentation; Laser Blast (Su)',
  },
  race: { high: 'Android' }, familiar: { clock: 'Clockwork familiar' },
};
/** The needs of one kind of record: record -> [need]. */
function techNeeds(kind) {
  const T = TECH_DATA[kind]; if (!T) return null;
  const by = new Map(); for (const [need, names] of Object.entries(T)) for (const n of names.split('; ')) { const k = lc(n); by.set(k, [...(by.get(k) || []), need]); }
  return r => [...(by.get(lc(r.n)) || []), ...(r.cls ? by.get(lc(r.n) + '|' + r.cls) || [] : [])];
}
