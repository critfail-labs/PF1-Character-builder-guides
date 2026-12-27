/* ---------- spells an archetype adds, takes away or swaps ----------
   CASTING (14-casting-archetypes.js) says how an archetype's class casts; ARCH_SPELLS says which spells it casts. castingOf()
   puts both into the class's record, so the spell pickers, chips, guide ratings, sheet and exports all follow. Row fields:
     cls, arch   the class and the archetype (or, with when: () => bool, the class choice or feat that gives the spells: an arcane school, a bloodline)
     by          in place of cls and arch: a prestige class whose picks add to the class it advances
     add         { spell level: 'spell, spell' } put on the class list at that level
     known       [[class level, spell level, 'spell, spell']]: known for free from that class level on (they are on the list too)
     also        [{ lists, is }]: every spell of these other lists for which is(spell) holds, at its lowest level there
     only        true: nothing but what the row adds is on the list
     drop        spell => true: not on the list any more
     swap        [from, to]: every spell whose name starts with "from" leaves the list and its "to" version comes in
     from        { grp, only, at, list, slot }: the spells of a domain, patron, spirit or mystery. grp: 'domain' or a class option
                 group; only: names it is limited to (one name: nothing to choose); at: class level it is chosen at;
                 known: spell level => class level that makes its spell known (left out: on the list only); slot: true: they
                 fill an extra slot of each spell level; of: names the character already chose elsewhere (nothing to choose)
     pick        spells the player chooses, one row each on the Class tab (CLASS_CHOICES): { at (class levels, repeated for
                 more than one), lists | of ({ level: names }), is, below (levels under the highest castable), plus (counts
                 as that many levels higher), exact (spell level => class level: each pick is of the level gained then),
                 known (known for free too; 'onList': only if it is on the class list already), id (when a class has two such rows), optional, label }
     note        a sentence for the Spells tab */
const everyLevel = (from, step, to) => { const out = []; for (let k = from; k <= to; k += step) out.push(k); return out; };
const twice = l => l.flatMap(k => [k, k]);
const ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'];
const summonAdd = (name, n) => Object.fromEntries(everyLevel(1, 1, n).map(s => [s, `${name} ${ROMAN[s]}`]));
const summonKnown = (name, n, at) => everyLevel(1, 1, n).map(s => [at(s), s, `${name} ${ROMAN[s]}`]);
const SNA = "Summon Nature's Ally", SM = 'Summon Monster';
const at6 = s => 3 * s - 2, at4 = s => 3 * s + 1; // class level that opens spell level s for a bard-like and a bloodrager-like class
const spellHas = (sp, field, word) => new RegExp('\\b' + word + '\\b', 'i').test(sp[field] || '');
const school = (...l) => sp => l.includes(lc(sp.sch)), descr = w => sp => spellHas(sp, 'desc', w);
const ARCANE_ANY = ['wizard', 'witch', 'bard', 'magus', 'summoner', 'bloodrager'], ANY_LIST = [...ARCANE_ANY, 'cleric', 'druid', 'inquisitor', 'paladin', 'ranger', 'psychic', 'occultist', 'mesmerist', 'medium', 'spiritualist', 'shaman', 'alchemist', 'antipaladin'];
const PRIMAL_SUMMONS = "Primal summons: summon nature's ally can also bring I Compsognathus · II Dimorphodon · III Velociraptor · IV ogre, Parasaurolophus · V Glyptodon, Iguanodon · VI Baluchitherium, megalania · VII cliff giant · VIII Spinosaurus · IX Diplodocus.";
/** Did the player pick this feat? Read from the slots themselves: hasFeat() asks the class choices, which ask these rows. */
const featWritten = n => [...Object.values(C.feats || {}), ...(C.bonusFeats || []).map(b => b.n)].some(x => lc(x) === lc(n));
const ARCH_SPELLS = [
  // alchemist (extracts)
  { cls: 'Alchemist', arch: 'Dimensional Excavator', known: [[4, 2, 'Create Pit']], add: { 3: 'Spiked Pit', 4: 'Acid Pit', 5: 'Hungry Pit' } },
  { cls: 'Alchemist', arch: 'Ectoplasm Master', also: [{ lists: ['wizard'], is: school('necromancy') }] },
  { cls: 'Alchemist', arch: 'Energist', note: 'If you chose negative energy, harm (6th) and the inflict spells are extracts for you, and heal and the cure spells are not. The list here is the positive energy one.' },
  { cls: 'Alchemist', arch: 'Fire Bomber', known: [[8, 3, 'Elemental Body I'], [10, 4, 'Elemental Body II'], [14, 5, 'Elemental Body IV']] },
  { cls: 'Alchemist', arch: 'Herbalist', pick: { at: twice(everyLevel(1, 3, 16)), lists: ['druid'], exact: at6, label: 'Druid spell as an extract', is: sp => /creature|you\b|personal/i.test(`${sp.tgt || ''} ${sp.rng || ''}`) } },
  { cls: 'Alchemist', arch: 'Horticulturist', add: summonAdd(SNA, 6) },
  // arcanist
  { cls: 'Arcanist', arch: 'Harrowed Society Student', pick: { at: everyLevel(5, 2, 19), lists: ANY_LIST, is: school('divination'), known: true, label: 'Divine the mysteries: divination' } },
  { cls: 'Arcanist', arch: 'Hidden Jungle Academy Initiate', pick: { at: everyLevel(1, 1, 20), lists: ['druid', 'cleric'], is: sp => sp.lv.druid != null || spellHas(sp, 'desc', 'good'), label: 'Halcyon spell lore' }, note: 'A halcyon spell also costs arcane reservoir points: half its spell level (at least 1).' },
  { cls: 'Arcanist', arch: 'Occultist', add: { 4: 'Lesser Planar Ally', 5: 'Plane Shift', 6: 'Planar Ally', 8: 'Greater Planar Ally' } },
  { cls: 'Arcanist', arch: 'White Mage', note: 'Spend 1 point from your arcane reservoir to cast any cure spell of the cleric list with one of your spell slots.' },
  // bard
  { cls: 'Bard', arch: 'Animal Speaker', known: summonKnown(SNA, 6, at6) }, { cls: 'Bard', arch: 'Fey Courtier', known: summonKnown(SNA, 6, at6) },
  { cls: 'Bard', arch: 'Arrowsong Minstrel', pick: { at: [1, 1, 1, ...everyLevel(4, 4, 20)], lists: ['wizard'], is: sp => lc(sp.sch) === 'evocation' || /^(acid arrow|arrow eruption|flame arrow|gravity bow|magic weapon(, greater)?|longshot|protection from arrows|spectral hand|true strike)$/i.test(sp.n), label: 'Arcane archery: wizard spell on your list', info: 'At 1st level you add as many as your Charisma modifier (at least 1). Leave the rows above it blank.' } },
  { cls: 'Bard', arch: 'Brazen Deceiver', known: [[2, 0, 'Bleed, Touch of Fatigue'], [6, 2, 'Darkness, Darkvision'], [10, 4, 'Shadow Conjuration, Shadow Step'], [14, 5, 'Shadow Evocation, Shadow Walk'], [18, 6, 'Greater Shadow Conjuration, Greater Shadow Evocation']] },
  { cls: 'Bard', arch: 'Cultivator', add: { 1: 'Entangle', 2: 'Greensight', 3: 'Plant Growth', 4: 'Antiplant Shell', 5: 'Tree Stride', 6: 'Green Caress' } },
  { cls: 'Bard', arch: 'Detective', add: { 1: 'Detect Chaos, Detect Evil, Detect Law, Detect Good', 2: 'Zone of Truth', 3: 'Arcane Eye, Speak with Dead, Speak with Plants', 4: 'Discern Lies', 5: 'Prying Eyes, Stone Tell', 6: 'Discern Location, Find the Path, Greater Prying Eyes, Moment of Prescience' },
    pick: { at: everyLevel(2, 4, 18), lists: ['bard'], is: school('divination'), of: { 1: 'Detect Chaos, Detect Evil, Detect Law, Detect Good', 2: 'Zone of Truth', 3: 'Arcane Eye, Speak with Dead, Speak with Plants', 4: 'Discern Lies', 5: 'Prying Eyes, Stone Tell', 6: 'Discern Location, Find the Path, Greater Prying Eyes, Moment of Prescience' }, known: true, label: 'Arcane investigation: spell known' } },
  { cls: 'Bard', arch: 'Dirge Bard', pick: { at: everyLevel(2, 4, 18), lists: ARCANE_ANY, is: school('necromancy'), known: true, label: 'Secrets of the grave: necromancy spell' } },
  { cls: 'Bard', arch: 'Disciple of the Forked Tongue', pick: { at: everyLevel(2, 4, 18), lists: ANY_LIST, is: descr('curse'), known: true, label: 'Serpent of the mind: curse spell' } },
  { cls: 'Bard', arch: 'First World Minstrel', swap: [SM, SNA] },
  { cls: 'Bard', arch: 'Flame Dancer', known: [[8, 1, 'Burning Hands'], [8, 2, 'Flaming Sphere'], [8, 3, 'Fireball']] },
  { cls: 'Bard', arch: 'Flamesinger', known: summonKnown(SM, 6, s => Math.max(4, at6(s))) },
  { cls: 'Bard', arch: 'Fortune-Teller', add: { 0: 'Guidance', 1: 'Object Reading', 2: 'Augury', 3: 'Analyze Aura', 4: 'Divination', 5: 'Retrocognition', 6: 'True Seeing, Vision' } },
  { cls: 'Bard', arch: 'Magician', pick: { at: everyLevel(2, 4, 18), lists: ARCANE_ANY, known: true, label: 'Expanded repertoire: arcane spell' } },
  { cls: 'Bard', arch: 'Mute Musician', pick: { at: twice(everyLevel(2, 4, 18)), lists: ['wizard'], is: sp => lc(sp.sch) === 'abjuration' || (lc(sp.sch) === 'conjuration' && /calling|summoning|teleportation/.test(sp.sub || '')), known: true, label: 'Insights from beyond' } },
  { cls: 'Bard', arch: 'Stonesinger', add: { 1: 'Magic Stone', 2: 'Stone Shield', 3: 'Stone Shape', 4: 'Earth Glide', 5: 'Stoneskin', 6: 'Stone Tell' } },
  { cls: 'Bard', arch: 'Studious Librarian', note: 'From 6th level, once per day, you can cast any bard, wizard or witch spell from a scroll or spellbook in hand with a bard slot of its level.' },
  { cls: 'Bard', arch: 'Voice of the Wild', pick: { at: everyLevel(1, 3, 16), lists: ['druid', 'ranger'], optional: true, label: 'Nature magic: spell on your list', info: 'Choose it among your spells known too: it takes the place of a bard spell.' } },
  { cls: 'Bard', arch: 'Watersinger', add: { 0: 'Create Water', 1: 'Hydraulic Push, Slipstream', 2: 'Aqueous Orb, Hydraulic Torrent, Water Walk', 3: 'Fluid Form, Ride the Waves', 4: 'Control Water, Communal Water Walk', 5: 'Vortex', 6: 'Seamantle' } },
  // bloodrager
  { cls: 'Bloodrager', arch: 'Ancestral Harbinger', known: [[5, 1, 'Summon Monster I']] },
  { cls: 'Bloodrager', arch: 'Enlightened Bloodrager', pick: { at: everyLevel(4, 3, 13), lists: ['druid'], exact: at4, known: true, label: 'Druid spell known' } },
  { cls: 'Bloodrager', arch: 'Greenrager', known: summonKnown(SNA, 4, at4) },
  { cls: 'Bloodrager', arch: 'Symbol Striker', add: { 1: 'Arcane Mark, Erase' } },
  { cls: 'Bloodrager', arch: 'Urban Bloodrager', pick: { at: everyLevel(7, 3, 19), lists: ['bard', 'magus'], known: true, label: 'Adopted magic: bard or magus spell' } },
  // cleric
  { cls: 'Cleric', arch: 'Ecclesitheurge', note: "You can prepare your primary domain's spells in normal slots too, and trade your secondary domain's spells for another of your deity's domains each day." },
  { cls: 'Cleric', arch: 'Forgemaster', add: { 1: "Crafter's Curse, Crafter's Fortune, Lead Blades", 2: 'Chill Metal, Heat Metal, Shatter', 3: 'Keen Edge, Versatile Weapon', 8: 'Iron Body, Repel Metal or Stone' } },
  // druid
  { cls: 'Druid', arch: 'Death Druid', add: { 0: 'Grave Words', 1: 'Sanctify Corpse', 2: 'Calm Spirit, False Life, Ghostbane Dirge, Spiritual Weapon', 3: 'Speak with Dead', 4: 'Speak with Haunt, Spiritual Ally', 5: 'Breath of Life, Call Spirit, Mass Ghostbane Dirge', 6: 'Circle of Death, Undeath to Death' } },
  { cls: 'Druid', arch: 'Feyspeaker', pick: { at: everyLevel(4, 2, 18), lists: ['wizard'], is: school('enchantment', 'illusion'), plus: 1, label: 'Fey magic: enchantment or illusion (1 level higher)' } },
  { cls: 'Druid', arch: 'Goliath Druid', add: { 1: 'Enlarge Person' }, note: `Primal size: <b>enlarge person</b> is on your list as a 1st-level spell. You can cast it only on yourself (and on your companion), and you can lose any prepared spell of 1st level or higher to cast it.<br>${PRIMAL_SUMMONS}` },
  { cls: 'Druid', arch: 'Halcyon Druid', from: { grp: 'domain', only: ['Good'] }, pick: { at: twice(everyLevel(4, 2, 20)), lists: ['wizard'], below: k => k >= 20 ? 0 : 1, label: 'Natural arcana: wizard spell on your list' }, note: 'You can lose a prepared spell to cast any Good domain spell of the same level or lower.' },
  { cls: 'Druid', arch: 'Naga Aspirant', pick: { at: everyLevel(1, 1, 20), optional: true, of: { 0: 'Acid Splash, Bleed, Daze, Mage Hand, Open/Close, Ray of Frost', 1: 'Charm Person, Divine Favor, Expeditious Retreat, Mage Armor, Magic Missile, Ray of Enfeeblement, Shield, Shield of Faith, Silent Image, True Strike', 2: 'Acid Arrow, Detect Thoughts, Invisibility, Mirror Image, Scorching Ray, See Invisibility', 3: 'Dispel Magic, Displacement, Fireball, Lightning Bolt, Suggestion', 4: 'Divine Power, Greater Invisibility' }, label: "Aspirant's bond: spell on your list" } },
  { cls: 'Druid', arch: 'Nature Priest', add: { 4: 'Lesser Planar Ally', 6: 'Planar Ally', 8: 'Greater Planar Ally' }, note: 'The planar ally spells are on your list from 9th level.' },
  { cls: 'Druid', arch: 'Planar Extremist', swap: [SNA, SM] },
  { cls: 'Druid', arch: 'Supernaturalist', pick: { at: everyLevel(3, 3, 18), lists: ['psychic'], label: 'Psychic spell on your list' } },
  { cls: 'Druid', arch: 'Toxicologist', add: { 1: 'Poisoned Egg', 2: 'Transmute Potion to Poison', 3: 'Stinking Cloud', 4: 'Toxic Gift', 5: 'Cloudkill' } },
  { cls: 'Druid', arch: 'Undine Adept', add: { 5: 'Commune' } },
  // hunter (the class itself: summon nature's ally is known for free), inquisitor, investigator
  { cls: 'Hunter', when: () => true, known: summonKnown(SNA, 6, at6) },
  { cls: 'Hunter', arch: 'Divine Hunter', from: { grp: 'domain', at: 3, label: 'Domain', known: s => 3 * s } },
  { cls: 'Inquisitor', arch: 'Green Faith Marshal', from: { grp: 'domain', of: () => pickedFor('Inquisitor', 'domain') } },
  { cls: 'Inquisitor', arch: 'Hexenhammer', pick: { at: everyLevel(5, 3, 20), lists: ['witch'], below: () => 1, optional: true, label: 'Witchcraft: witch spell on your list', info: 'It takes the place of a spell you know of the same level.' } },
  { cls: 'Inquisitor', arch: 'Keeper of the Current', pick: { at: everyLevel(5, 3, 20), lists: ['cleric', 'druid', 'wizard'], is: descr('water'), optional: true, label: 'Marine magic: water spell on your list', info: 'It takes the place of a spell you know.' } },
  { cls: 'Inquisitor', arch: 'Monster Tactician', add: summonAdd(SM, 6), note: "The summon monster spells count as on your list for wands and scrolls; you cast them as the archetype's spell-like ability." },
  { cls: 'Inquisitor', arch: 'Ravener Hunter', also: [{ lists: ['cleric'], is: descr('good') }] },
  { cls: 'Inquisitor', arch: 'Relic Hunter', note: 'You can know only spells of the relic schools you chose.' },
  { cls: 'Inquisitor', arch: 'Sworn of the Eldest', from: { grp: 'domain', of: () => pickedFor('Inquisitor', 'domain'), known: s => Math.max(3 * s, at6(s)) }, note: 'At 3rd level and every three levels after, you gain a bonus slot of your highest spell level, only for the domain spell of that level (not in the table above).' },
  { cls: 'Investigator', arch: 'Psychic Detective', add: { 1: 'Detect Chaos, Detect Evil, Detect Good, Detect Law, Find Traps', 3: 'Calm Spirit, Daylight', 4: 'Modify Memory', 6: 'Banishment, Moment of Prescience, Greater Scrying' } },
  { cls: 'Investigator', arch: 'Ruthless Agent', known: [[7, 4, 'Discern Lies']] },
  // magus
  { cls: 'Magus', arch: 'Deep Marshal', also: [{ lists: ['wizard'], is: sp => lc(sp.sch) === 'abjuration' || /^(crafter's (curse|fortune)|erase|expeditious excavation|fabricate|knock|(major|minor) creation|creation, (major|minor)|make whole(, greater)?|mending|move earth|passwall|stone shape|transmute mud to rock|transmute rock to mud)$/i.test(sp.n) }], drop: school('enchantment', 'illusion', 'necromancy') },
  { cls: 'Magus', arch: 'Hexbreaker', add: { 3: 'Remove Curse', 4: 'Break Enchantment' } },
  { cls: 'Magus', arch: 'Hexcrafter', also: [{ lists: ['wizard'], is: descr('curse') }, { lists: ['witch', 'cleric'], is: descr('curse') }] },
  { cls: 'Magus', arch: 'Magic Warrior', pick: { at: [1, 1, 4, 7, 10, 13, 16], lists: ['druid'], exact: s => s ? at6(s) : 1, label: 'Druid spell in your spellbook' } },
  { cls: 'Magus', arch: 'Mindblade', pick: { at: twice([4, 7, 11, 14, 19]), lists: ['psychic'], label: 'Psychic access: spell on your list' } },
  { cls: 'Magus', arch: 'Nature-Bonded Magus', pick: { at: [1, 1, 4, 7, 10, 13, 16], lists: ['druid'], exact: s => s ? at6(s) : 1, label: 'Natural magic: druid spell' } },
  { cls: 'Magus', arch: 'Puppetmaster', also: [{ lists: ['bard'] }] },
  // medium, mesmerist, occultist
  ...Object.entries({ Archmage: 'wizard', Hierophant: 'cleric' }).map(([s, list]) => ({ cls: 'Medium', arch: `${s} spirit`, when: () => pickedFor('Medium', 'spirit')[0] === s,
    pick: { id: 'spiritSpell', under: { id: 'spirit' }, at: everyLevel(1, 3, 16), lists: [list], exact: at6, known: true, label: `${s} spirit: ${list} spell known (chosen each day)` } })),
  { cls: 'Medium', arch: 'Storm Dreamer', from: { grp: 'domain', at: 1, label: "Your god's domain", only: ['Air', 'Animal', 'Plant', 'Water', 'Weather'] } },
  { cls: 'Medium', arch: 'Uda Hidden Name 93', from: { grp: 'domain', at: 1, label: 'Hidden Name 93 channeled: domain', optional: true, terrain: true, only: ['Air', 'Animal', 'Community', 'Darkness', 'Death', 'Destruction', 'Earth', 'Fire', 'Healing', 'Knowledge', 'Protection', 'Rune', 'Strength', 'Sun', 'Trickery', 'War', 'Water', 'Weather'], known: at4 } },
  { cls: 'Mesmerist', arch: 'Dreamstalker', pick: { at: twice(everyLevel(2, 2, 20)), optional: true, known: true, label: 'Somnomancer: spell instead of a trick (two for each trick)', of: { 1: 'Oneiric Horror, Sleep', 2: 'Detect Mindscape, Greater Oneiric Horror, Instigate Psychic Duel', 3: 'Deep Slumber, Minor Dream', 4: 'Create Mindscape, Dream, Forgetful Slumber, Mindscape Door, Sleepwalk, Sleepwalking Suggestion', 5: 'Cloak of Dreams, Dream Council, Dream Scan, Symbol of Sleep, Waves of Fatigue', 6: 'Dream Travel, Greater Create Mindscape, Waves of Exhaustion' } } },
  { cls: 'Mesmerist', arch: 'Hate-Monger', pick: { at: [1, ...twice(everyLevel(2, 2, 20))], optional: true, known: true, label: 'Mental manipulator: spell known', info: 'The one at 1st level is free. After that you may take two of these in place of a mesmerist trick.', of: { 1: 'Cause Fear, Compel Hostility, Delusional Pride, Demand Offering, Forbid Action, Lesser Confusion, Murderous Command, Scare, Sow Thought', 2: 'Aversion, Paranoia, Rage, Unadulterated Loathing', 3: 'Confusion, Crushing Despair, Curse of Disgust, Fear, Instant Enemy, Malicious Spite, Smug Narcissism, Spite', 4: 'Envious Urge, Feast on Fear, Greater Forbid Action, Modify Memory, Utter Contempt', 5: 'Foe to Friend, Foster Hatred, Song of Discord, Repress Memory, Unwilling Shield, Vengeful Outrage', 6: 'Eyebite, Insanity, Overwhelming Presence, Symbol of Persuasion' } } },
  { cls: 'Mesmerist', arch: 'Material Manipulator', also: [{ lists: ['wizard'], is: sp => lc(sp.sch) === 'transmutation' || (lc(sp.sch) === 'illusion' && /glamer|shadow/.test(sp.sub || '')) }] },
  { cls: 'Mesmerist', arch: 'Projectionist', add: { 6: 'Greater Object Possession' } },
  { cls: 'Mesmerist', arch: 'Vox', add: { 1: 'Ear-Piercing Scream', 2: 'Cacophonous Call, Disrupt Silence, Distracting Cacophony, Piercing Shriek, Sonic Scream', 4: 'Shout, Sonic Thrust, Wall of Sound', 5: 'Mass Cacophonous Call, Echolocation, Resonating Word', 6: 'Magnifying Chime, Greater Shout, Sonic Form' } },
  { cls: 'Mesmerist', arch: 'Spirit Walker', add: { 1: 'Hide from Undead', 2: 'Command Undead', 3: 'Halt Undead', 4: 'Speak with Haunt' } },
  { cls: 'Occultist', arch: 'Necroccultist', pick: { at: everyLevel(1, 1, 20), lists: ['wizard'], is: school('necromancy'), known: true, label: 'Necromancy spell known' } },
  { cls: 'Occultist', arch: 'Planar Harmonizer', add: { 5: 'Plane Shift' }, pick: { at: everyLevel(1, 1, 20), lists: ['wizard'], is: school('conjuration'), known: true, label: 'Conjuration spell known' } },
  { cls: 'Occultist', arch: 'Reliquarian', from: { grp: 'domain', at: 1, label: 'Domain', known: s => s === 1 ? 1 : at6(s) } },
  { cls: 'Occultist', arch: "Sha'ir", also: [{ lists: ['wizard'] }], note: "Only wizard spells of your jin's elemental schools (air, earth, fire, water) are on your list; the reference data doesn't mark those schools, so every wizard spell is offered here. You also know one spell of each spell level from each school of each jin." },
  // oracle
  { cls: 'Oracle', arch: 'Ancient Lorekeeper', pick: { at: everyLevel(2, 2, 18), lists: ['wizard'], below: () => 1, plus: 1, known: true, label: 'Elven arcana: wizard spell known (1 level higher)' } },
  { cls: 'Oracle', arch: 'Cyclopean Seer', pick: { at: everyLevel(2, 2, 18), lists: ANY_LIST, is: school('divination'), known: true, label: 'Divination known (instead of a mystery spell)' } },
  { cls: 'Oracle', arch: 'Spirit Guide', from: { grp: 'shaman-spirits', at: 3, optional: true, label: 'Bonded spirit (chosen each day)', known: s => Math.max(4, 2 * s) } },
  { cls: 'Oracle', arch: 'Tree Soul', known: [[11, 6, 'Animate Objects']] },
  // paladin
  // paladin oaths (paladin_oaths.py): one spell for the list at each spell level
  ...Object.entries({
    'Oath against Chaos': "Command|Calm Emotions|Suggestion|Order's Wrath",
    'Oath against Corruption': 'True Strike|Acute Senses|Touch of Idiocy|Spell Immunity',
    'Oath against Fiends': 'Resist Energy|Detect Thoughts|Invisibility Purge|Plane Shift',
    'Oath against Grotesquery': 'Sanctuary|Make Whole|Banish Seeming|True Form',
    'Oath against Savagery': 'Deathwatch|Protection from Arrows|Haste|Divine Power',
    'Oath against the Hidden Whispering Cult': 'Sanctify Corpse|Darkvision|Searing Light|Halt Undead',
    'Oath against the Wyrm': "Enlarge Person|Bear's Endurance|Fly|Stoneskin",
    'Oath against Undeath': 'Sanctify Corpse|Darkvision|Searing Light|Halt Undead',
    'Oath of Charity': 'Magic Stone|Make Whole|Magic Vestment|Imbue with Spell Ability',
    'Oath of Chastity': 'Remove Fear|Confess|Heroism|Freedom of Movement',
    'Oath of Loyalty': 'Wrath|Aid|Helping Hand|Sending',
    'Oath of the Hidden Crusader Land Crusade': 'Resist Energy|Detect Thoughts|Invisibility Purge|Plane Shift',
    "Oath of the People's Council": 'Comprehend Languages|Locate Object|Tongues|True Seeing',
    'Oath of the Skyseeker': 'Enlarge Person|Find Traps|Spiritual Ally|Blessing of Fervor',
    'Oath of Vengeance': "Wrath|Confess|Blessing of Fervor|Order's Wrath",
  }).map(([arch, l]) => ({ cls: 'Paladin', arch, add: Object.fromEntries(l.split('|').map((n, i) => [i + 1, n])) })),
  { cls: 'Paladin', arch: 'Forest Preserver', add: { 1: 'Detect Animals or Plants, Entangle, Goodberry, Shillelagh', 2: 'Barkskin, Eagle Eye, Tree Shape, Warp Wood, Wood Shape', 3: 'Diminish Plants, Plant Growth, Snare, Speak with Plants, Spike Growth', 4: 'Antiplant Shell, Awaken, Blight, Command Plants, Commune with Nature, Thorn Body, Tree Stride, Wall of Thorns' } },
  { cls: 'Paladin', arch: 'Hunting Paladin', also: [{ lists: ['ranger'] }], note: 'One spell per day of each spell level can come from the ranger list; the rest must be paladin spells.' },
  { cls: 'Paladin', arch: 'Wilderness Warden', also: [{ lists: ['druid'] }], note: 'One spell per day of each spell level can come from the druid list; the rest must be paladin spells.' },
  { cls: 'Paladin', arch: 'Mind Sword', add: { 1: 'Detect Psychic Significance, Mage Hand, Telekinetic Projectile, Thought Shield I', 2: 'Apport Object, Enshroud Thoughts, Mental Barrier I, Thought Shield II', 3: 'Intellect Fortress I, Mental Barrier II, Telekinetic Maneuver, Thought Shield III', 4: 'Intellect Fortress II, Telekinesis, Thought Shield IV, Thoughtsense, Tower of Iron Will I' } },
  { cls: 'Paladin', arch: 'Pearl Seeker', add: { 1: 'Hydraulic Push', 3: 'Hydraulic Torrent' }, known: [[7, 1, 'Slipstream'], [10, 2, 'Ride the Waves'], [13, 3, 'Fluid Form'], [16, 4, 'Seamantle']] },
  { cls: 'Paladin', arch: 'Sacred Servant', from: { grp: 'domain', at: 4, label: 'Domain', slot: true } },
  { cls: 'Paladin', arch: 'Silver Champion', only: true, from: { grp: 'domain', of: () => ['Artifice', 'Good', 'Law', 'Scalykind', 'Travel', 'Archon', 'Construct', 'Dragon', 'Exploration', 'Toil', 'Trade'] } },
  // psychic
  { cls: 'Psychic', arch: 'Hidden Jungle Academy Telepath', pick: { at: [1, ...everyLevel(4, 2, 18)], lists: ['druid'], exact: s => s === 1 ? 1 : 2 * s, known: true, label: 'Primal spell: druid spell known' } },
  { cls: 'Psychic', arch: 'Amnesiac', note: 'You hold on to half (rounded up) of the spells known of your two highest spell levels. The other half are amnesia slots, for spell recollection: once an hour, a swift action to try to remember any psychic spell of those levels.' },
  { cls: 'Psychic', arch: 'Psychic Duelist', known: [[4, 2, 'Instigate Psychic Duel']] },
  // ranger
  { cls: 'Ranger', arch: 'Hidden Eye of Storms Diver', also: [{ lists: ['cleric', 'wizard', 'druid'], is: sp => /^(buoyancy|control water|elemental speech|hydraulic push|hydraulic torrent|ride the waves|river whip|water breathing|wave shield)$/i.test(sp.n) }] },
  { cls: 'Ranger', arch: 'Corpse Hunter', add: { 1: 'Bless Water, Detect Undead, Hide from Undead, Sanctify Corpse', 2: 'Halt Undead', 3: 'Speak with Dead', 4: 'Searing Light' } },
  { cls: 'Ranger', arch: 'Hidden Forest Rebels Irregular', also: [{ lists: ['druid'] }], note: 'One prepared spell per day can be a druid spell at its druid level; the rest must be ranger spells.' },
  { cls: 'Ranger', arch: 'Raven Master', pick: { at: [6, 9, 12, 15], lists: ['bard'], exact: s => 3 * s + 3, label: 'Argent magic: bard spell on your list' } },
  { cls: 'Ranger', arch: 'Summit Sentinel', add: { 4: 'Stoneskin' } },
  { cls: 'Ranger', arch: 'Hidden Blight Wood Demonslayer', add: { 1: 'Protection from Evil', 2: 'Align Weapon, Magic Circle against Evil', 4: 'Dimensional Anchor, Dismissal' } },
  { cls: 'Ranger', arch: 'Toxic Herbalist', add: { 1: 'Nauseating Dart, Ray of Sickening', 2: 'Pernicious Poison, Pox Pustules', 3: 'Poison, Toxic Gift', 4: 'Absorb Toxicity, Cloudkill' } },
  { cls: 'Ranger', arch: 'Witchguard', from: { grp: 'witch-patrons', at: 4, label: 'Patron' } },
  // shaman
  { cls: 'Shaman', arch: 'Benefactor', drop: descr('curse') },
  { cls: 'Shaman', arch: 'Speaker for the Past', from: { grp: 'oracle-mysteries', of: () => ['Ancestor', 'Time'] } },
  // skald
  { cls: 'Skald', arch: 'Bacchanal', known: [[1, 1, 'Goodberry']] },
  { cls: 'Skald', arch: 'Dragon Skald', add: { 1: 'Alter Winds, Obscuring Mist', 2: 'Fog Cloud' } },
  { cls: 'Skald', arch: 'Hunt Caller', pick: { at: twice([5, 11, 17]), lists: ['druid'], known: true, label: 'Wilderness magic: druid spell known' } },
  { cls: 'Skald', arch: 'Red Tongue', known: ['Doom', 'Castigate', 'Charm Monster', 'Denounce', 'Greater Command', "Mass Eagle's Splendor"].map((n, i) => [at6(i + 1), i + 1, n]) },
  { cls: 'Skald', arch: 'Twilight Speaker', from: { grp: 'domain', only: ['Community'], known: s => Math.max(2, at6(s)) } },
  // sorcerer
  { cls: 'Sorcerer', arch: 'Hidden False God Priest', known: [[3, 2, 'Aid'], [5, 3, 'Remove Disease']] },
  { cls: 'Sorcerer', arch: 'Wishcrafter', pick: { at: everyLevel(3, 2, 19), lists: ['wizard'], below: () => 1, known: true, label: 'Expanded wishcraft: spell known' }, note: 'The spells of expanded wishcraft work only when another creature wishes for them.' },
  // spiritualist
  { cls: 'Spiritualist', arch: 'Drowned Channeler', also: [{ lists: ['cleric', 'wizard'], is: sp => /^(control water|fluid form|hydraulic push|hydraulic torrent|life current|pressure adaptation|ride the waves|slipstream|stabilize pressure|unlife current|water breathing|wave form)$/i.test(sp.n) }] },
  { cls: 'Spiritualist', arch: 'Fated Guide', known: [[1, 0, 'Disrupt Undead'], [1, 1, 'Sanctify Corpse']] },
  { cls: 'Spiritualist', arch: 'Hag-Haunted', known: [[7, 3, 'Bestow Curse'], [16, 6, 'Major Curse']] },
  { cls: 'Spiritualist', arch: 'Onmyoji', pick: { at: everyLevel(4, 3, 19), lists: ['cleric'], known: true, label: 'Cleric spell known' } },
  { cls: 'Spiritualist', arch: 'Priest of the Fallen', from: { grp: 'domain', at: 17, num: 2, label: 'Masterful faith: domain', known: s => 17 } },
  { cls: 'Spiritualist', arch: 'Shadow Caller', add: { 2: 'Darkness', 3: 'Deeper Darkness' } },
  // summoner
  { cls: 'Summoner', arch: 'First Worlder', add: summonAdd(SNA, 6) }, { cls: 'Summoner', arch: 'Leshy Caller', add: summonAdd(SNA, 6) }, { cls: 'Summoner', arch: 'Wild Caller (HotW)', add: summonAdd(SNA, 6) },
  { cls: 'Summoner', arch: 'Wild Caller (ARG)', swap: [SM, SNA] },
  { cls: 'Summoner', arch: 'Spirit Summoner', from: { grp: 'shaman-spirits', at: 1, label: 'Spirit' } },
  { cls: 'Summoner', arch: 'Storm Caller', add: { 3: 'Call Lightning', 5: 'Call Lightning Storm' } },
  // vigilante (the casting itself: CASTING)
  { cls: 'Vigilante', arch: 'Avenging Beast', from: { grp: 'witch-patrons', at: 1, label: 'Patron' } },
  { cls: 'Vigilante', arch: 'Magical Child', note: 'You can\'t choose spells that affect an eidolon.' },
  // warpriest
  { cls: 'Warpriest', arch: 'Forgepriest', add: { 1: 'Jury-Rig, Shield', 2: 'Heat Metal, Shatter', 3: 'Keen Edge, Quench, Versatile Weapon', 4: 'Wreath of Blades', 5: 'Fabricate, Major Creation', 6: "Mage's Sword" } },
  { cls: 'Warpriest', arch: 'Proselytizer', add: { 1: 'Charm Person, Rally Point, Wrath', 2: 'Castigate, Heroism, Suggestion', 3: 'Charm Monster, Lesser Geas', 4: 'Forced Repentance, Serenity', 5: 'Mass Castigate, Mass Suggestion', 6: 'Antipathy, Sympathy' } },
  // witch, wizard
  { cls: 'Witch', arch: 'Tatterdemalion', known: [[1, 1, 'Animate Rope']] },
  { cls: 'Witch', arch: 'Winter Witch', add: { 0: 'Ray of Frost' } },
  { cls: 'Wizard', arch: 'Elder Mythos Scholar', known: [[5, 2, 'See Invisibility'], [5, 3, 'Invisibility Purge'], [10, 5, 'Banish Seeming, True Seeing']], note: 'You can lose a prepared spell of the same or higher level to cast one of the spells your archetype gives, while you wear or wield your bonded item.' },
  { cls: 'Wizard', arch: 'Spell Sage', note: 'Once per day you can cast any bard, cleric or druid spell by using up two prepared spells of its level or higher (more often at higher levels).' },
  { cls: 'Wizard', arch: 'Undead Master', known: [[1, 1, 'Repair Undead'], [3, 2, 'Lesser Animate Dead'], [5, 4, 'Animate Dead'], [7, 5, 'Undead Anatomy I'], [9, 6, 'Create Undead'], [11, 6, 'Undeath to Death'], [13, 8, 'Create Greater Undead'], [15, 8, 'Undead Anatomy IV'], [17, 9, 'Cursed Earth']] },
  // not archetypes: elemental schools and bloodlines that add spells
  { cls: 'Wizard', arch: 'Aether school', when: () => isSchool(/^Aether/), add: { 0: 'Telekinetic Projectile', 2: 'Spiritual Weapon', 4: 'Spiritual Ally', 5: 'Ethereal Envelope', 6: 'Animate Objects', 7: 'Ectoplasmic Eruption', 9: 'Telekinetic Storm' } },
  { cls: 'Wizard', arch: 'Metal school', when: () => isSchool(/^Metal/), add: { 3: 'Chill Metal, Heat Metal', 5: 'Rusting Grasp', 9: 'Repel Metal or Stone' } },
  { cls: 'Wizard', arch: 'Void school', when: () => isSchool(/^Void/), add: { 1: 'Keen Senses', 3: 'Twilight Knife', 4: 'Wandering Star Motes', 6: 'True Seeing', 8: 'Moment of Prescience' } },
  { cls: 'Wizard', arch: 'Wood school', when: () => isSchool(/^Wood/), add: { 2: 'Entangle', 3: 'Tree Shape', 4: 'Plant Growth', 5: 'Command Plants', 6: 'Tree Stride', 7: 'Liveoak', 8: 'Transmute Metal to Wood', 9: 'Control Plants' } },
  { by: 'Veiled Illusionist', pick: { at: everyLevel(1, 1, 10), lists: ['wizard'], is: school('illusion'), known: 'onList', label: 'Veil illusion (added to your spell list)', info: 'Goes on your class list. If it is there already, you know it for free.' } },
  { cls: 'Sorcerer', arch: 'Arcane bloodline', when: () => bloodPowers(levelsIn('Sorcerer', C.level), null).some(p => p.n === 'New Arcana'), pick: { id: 'newArcana', at: [9, 13, 17], lists: ['wizard'], known: true, label: 'New arcana: spell known' } },
  { cls: 'Paladin', arch: 'Unsanctioned Knowledge', when: () => featWritten('Unsanctioned Knowledge'), pick: { id: 'unsanctioned', at: [4, 7, 10, 13], lists: ['bard', 'cleric', 'inquisitor'], exact: s => at4(s), label: 'Unsanctioned Knowledge: spell on your list' } }, // the feat's four spells, each at the level it can first be cast
  { cls: 'Sorcerer', arch: 'Phoenix bloodline', when: () => bloodPowers(1, null).some(p => p.n === 'The Unseen World'), known: [[1, 0, 'Detect Magic, Read Magic']] },
];
const archSpellRows = cls => [...ARCH_SPELLS.filter(r => r.by ? levelsIn(r.by) && cls === advancedCaster(r.by)[0] : archKey(r.cls) === archKey(cls) && (r.when ? r.when() : hasArch(r.arch))), ...hbItemSpells(cls)]; // hbItemSpells: 55-homebrew.js
/** The casting class a prestige class adds to and its caster level where the prestige class reaches its level k: [class, level]. */
function advancedCaster(by, k = levelsIn(by)) {
  const cls = (heldClasses().find(([c]) => c !== by && CLS(c).cast) || [])[0]; if (!cls) return [];
  return [cls, levelsIn(cls, charLevelOf(by, k)) + (CLS(by).adv || []).slice(0, k).filter(Boolean).length];
}
/** Lowest level of a spell on the given lists (undefined: on none). */
const lowestOn = (sp, lists) => { let v; for (const l of lists) if (sp.lv[l] != null && !(sp.lv[l] >= v)) v = sp.lv[l]; return v; };

/* Where the spells of a "from" row come from: { spell level: name } of the domain, patron, spirit or mystery called n. */
const fromSpells = (f, n) => { if (f.grp === 'domain') return domainSpellsOf(domainRec(n) || domainRec(n + ' Subdomain'));
  const r = (COPT.get(f.grp) || []).find(x => coptKey(x.n).replace(/ (spirit|mystery)$/, '') === coptKey(n).replace(/ (spirit|mystery)$/, '')); return (r && r.sp) || {}; };
const fromRecs = f => f.grp !== 'domain' ? COPT.get(f.grp) || [] : D.domains.filter(d => (d.grp === 'cleric-domains' && (!f.only || f.only.includes(domainBare(d)))) || (f.terrain && d.grp === 'druid-domains')).sort((a, b) => !!a.parent - !!b.parent);
const fromPicked = r => r.from.of ? r.from.of() : r.from.only && !r.from.at ? r.from.only : pickedFor(r.cls, 'spellsFrom');
/** The level a spell has when picked through a row's pick (undefined: it can't be). */
function pickLevel(p, sp) {
  if (p.of && !p.named) p.named = new Map(Object.entries(p.of).flatMap(([s, l]) => l.split(', ').map(n => [(spellNamed(n) || {}).n, +s])));
  let s = p.named && p.named.get(sp.n); if (s == null && p.lists && (!p.is || p.is(sp))) s = lowestOn(sp, p.lists);
  return s == null ? undefined : s + (p.plus || 0);
}
/** Every { n, s, at } a row's picks have chosen. */
const pickedSpellsOf = (cls, r) => Object.entries(((C.choices || {})[r.by || cls] || {})[r.pick.id || 'archSpell'] || {}).map(([key, n]) => { const sp = n && spellNamed(n), s = sp && pickLevel(r.pick, sp); return s == null || s === '' ? null : { n: sp.n, s, at: r.by ? (parseInt(key, 10) <= levelsIn(r.by) ? 1 : 99) : parseInt(key, 10) }; }).filter(Boolean);
/** The spells one pick at class level k may take: [{ n, lvl, holds, text }] (records as CLASS_CHOICES wants them). */
function pickOptions(cls, r, k) {
  const p = r.pick, top = castsUpTo(cls, k) + (p.below && p.plus ? p.plus : 0) - (p.below ? p.below(k) : 0), out = [];
  const memo = p.memo = p.memo || new Map(), key = [cls, k, top].join('|'); if (memo.has(key)) return memo.get(key); memo.set(key, out);
  const base = castingRecord(cls);
  for (const sp of D.spells) {
    const s = pickLevel(p, sp); if (s == null || s > top || (p.exact && p.exact(s) !== k)) continue;
    if (!p.known && spellLv(sp, base) <= s) continue; // on the class list already
    out.push({ n: sp.n, lvl: s, holds: true, get text() { return `(${nth(s)} level, ${sp.sch}) ${sp.text || ''}`; } });
  }
  return out;
}
/** Highest spell level a class casts at class level k. */
const castsUpTo = (cls, k) => { const SB = castingRecord(cls), row = SB.spd && SB.spd[k]; return row ? row.reduce((t, v, i) => v != null ? i + SB.spd_from : t, -1) : -1; };

/** Puts the archetypes' spells into a caster's record SB: added { name: level }, also, removed, onlyAdded, archKnown [{ n, s, at }], slotFrom. */
function addArchetypeSpells(cls, SB) {
  const rows = archSpellRows(cls); if (!rows.length || !SB.cast) return SB;
  const added = Object.assign({}, SB.added), also = [], drops = [], known = [], slots = [];
  const put = (n, s) => { const sp = spellNamed(n); if (sp) added[lc(sp.n)] = +s; return sp ? sp.n : n; };
  for (const r of rows) {
    for (const [s, names] of Object.entries(r.add || {})) for (const n of names.split(', ')) put(n, s);
    for (const [at, s, names] of r.known || []) for (const n of names.split(', ')) known.push({ n: put(n, s), s, at });
    if (r.also) also.push(...r.also);
    if (r.drop) drops.push(r.drop);
    if (r.only) SB.onlyAdded = true;
    if (r.swap) { const [out, into] = r.swap.map(lc); drops.push(sp => lc(sp.n).startsWith(out)); also.push({ lists: ['cleric', 'druid'], is: sp => lc(sp.n).startsWith(into) }); }
    if (r.from) for (const n of fromPicked(r)) { const sp = fromSpells(r.from, n); if (r.from.slot) { slots.push([{ n }, sp]); continue; }
      for (const [s, nm] of Object.entries(sp)) { const name = put(nm, s); if (r.from.known) known.push({ n: name, s: +s, at: r.from.known(+s) }); } }
    if (r.pick) for (const x of pickedSpellsOf(cls, r)) { const free = r.pick.known === 'onList' ? spellLv(spellNamed(x.n), SB) <= x.s : r.pick.known; if (x.at < 99) added[lc(x.n)] = x.s; if (free) known.push(x); }
  }
  return Object.assign(SB, { added, also, removed: drops.length ? sp => drops.some(f => f(sp)) : null, archKnown: known }, slots.length && { slotFrom: slots });
}
/** The spells known for free from archetypes at class level n: { spell level: [names] }, castable levels only. */
function archKnownAt(SB, n, top) { const out = {}; for (const x of SB.archKnown || []) if (n >= x.at && x.s <= top) { const l = out[x.s] = out[x.s] || []; if (!l.includes(x.n)) l.push(x.n); } return out; }

// the rows on the Class tab: a domain, patron or spirit, and the spells to choose
const ARCH_SPELL_CHOICES = ARCH_SPELLS.flatMap(r => [
  ...(r.from && r.from.at ? [{ cls: r.cls, id: 'spellsFrom', arch: r.arch, at: r.from.at, num: r.from.num || 1, optional: r.from.optional, from: () => fromRecs(r.from), label: r.from.label, info: (R, n, v) => v ? 'Spells: ' + esc(Object.entries(fromSpells(r.from, v)).filter(([s]) => s <= castsUpTo(r.cls, 20)).map(([s, x]) => `${s} ${x}`).join(' · ')) : '' }] : []),
  ...(r.pick ? [...new Set(r.pick.at)].map(k => ({ cls: r.by || r.cls, id: r.pick.id || 'archSpell', ...(r.by ? {} : r.when ? { hide: () => !r.when() } : { arch: r.arch }), at: k, num: r.pick.at.filter(x => x === k).length, optional: r.pick.optional, spell: true, known: !!r.pick.known, under: r.pick.under, from: s => { const [cls, n] = r.by ? advancedCaster(r.by, s.k) : [s.cls, s.k]; return cls ? pickOptions(cls, r, n) : []; }, label: r.pick.label, info: () => esc(r.pick.info || '') })) : []),
]);
/** What the Spells tab says about the archetypes: what they add, and their notes. */
function archSpellsNote(cls) {
  const rows = archSpellRows(cls); if (!rows.length) return '';
  return rows.map(r => { const bits = [];
    if (r.add && !r.note) bits.push('adds ' + Object.entries(r.add).filter(([s]) => +s <= R.maxSpell).map(([s, l]) => `<b>${s}</b> ${l.split(', ').map(spellLink).join(', ')}`).join(' · '));
    if (r.swap) bits.push(`${esc(r.swap[1])} spells take the place of ${esc(r.swap[0])}`);
    if (r.pick || (r.from && r.from.at)) bits.push(`<a data-tab="class">its spell choices are on the Class tab</a>`);
    if (r.note) bits.push(r.note);
    return bits.length ? `<p class="small"><b>${esc(r.arch)}:</b> ${bits.join('. ')}</p>` : ''; }).join('');
}

/* What a druid, cleric or warpriest archetype casts by losing a prepared spell instead of the class's usual spells ('' = nothing). */
const DOMAIN_SPONT = 'lose a prepared spell to cast a spell of your domain of the same level or lower', LOSE = l => 'lose a prepared spell of the same level or higher to cast ' + l;
const SPONTANEOUS = {
  'Druid': { 'Halcyon Druid': '', 'Feyspeaker': '', 'Mantella': '', 'Naga Aspirant': '', 'Hidden Mirror Lady Adept': '', 'Road Keeper': '', 'Toxicologist': '', 'Storm Druid': DOMAIN_SPONT, 'Tempest Druid': DOMAIN_SPONT, 'Urban Druid': DOMAIN_SPONT,
    'Ancient Guardian': 'from 3rd level, lose a prepared spell to cast calm emotions (Will save DC 10 + half your druid level + Wisdom modifier)', 'Planar Extremist': 'lose a prepared spell to cast a summon monster spell of the same level or lower', 'Restorer': 'lose a prepared spell to cast a cure spell of the same level or lower',
    'Rot Warden': LOSE('1 decompose corpse, 2 warp wood, 3 fungal infestation, 4 explosion of rot, 5 insect plague, 6 swarm skin, 7 creeping doom, 8 horrid wilting, 9 massacre') },
  'Cleric': { 'Cardinal': '', 'Elder Mythos Cultist': '', 'Channeler of the Unknown': 'lose a prepared spell (a domain spell too) to cast a spell of your domain of the same level or lower',
    'Evangelist': LOSE('1 command, 2 enthrall, 3 tongues, 4 suggestion, 5 greater command, 6 geas/quest, 7 mass suggestion, 8 sympathy, 9 demand'), 'Crashing Wave': "the spells listed in the archetype's text, not cure or inflict spells" },
};
/** The class's "Spontaneous casting" sentence for the Spells tab: its own text, or what an archetype puts in its place. */
function spontaneousText(cls, usual) { const t = SPONTANEOUS[cls] || {}, a = Object.keys(t).find(hasArch); return !a ? usual : t[a] ? `Spontaneous casting (${esc(a)}): ${esc(t[a])}.` : `Your archetype (${esc(a)}) gives up spontaneous casting.`; }
