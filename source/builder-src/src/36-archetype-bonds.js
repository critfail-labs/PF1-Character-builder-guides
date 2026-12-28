/* ---------- archetypes and the animal companion, mount, domain or blessing ----------
   BOND_RULES says what an archetype changes about the animal it lets the character have and about nature bond; DOMAIN_RULES
   says which domains or blessings a cleric, inquisitor or warpriest archetype may take and how many. The pickers, the to-do
   list, the numbers (effective druid level) and the checks on the Rulings tab all read them, so a new archetype is one row here.
   BOND_RULES fields:
     cls, arch   the class and the archetype       what   the allowed animals in words, for the page
     is          (companion record, class level) => allowed                kind    'mount' when it must carry its rider
     at, lv      this archetype gives the companion itself: from which class level, and class level => effective druid level
     must        'companion' or 'domain': nature bond has to be that one; none: no animal companion at all
     doms, more  the druid domains it may take instead of, or besides, the usual ones (names as in DOMAIN_RULES); not: usual ones it can't
     keeps       true: the archetype replaces nature bond (its repl says so) by a bond that works the same way        second  druid level of a second domain
     split       true: several companions that share the level (75-companion-pack.js)
   A domain name stands for itself; "Air+" also for its subdomains. */
const compNamed = re => r => re.test(r.n), compText = r => String(r.text || ''), compType = t => r => new RegExp(`Companion Type ${t}`).test(compText(r));
const compMoves = (r, mode) => new RegExp(`Speed [^;]*\\b${mode} \\d+`).test(compText(r).split(/\d+\w\w-Level Advancement/)[0]);
const COMP_DINOSAUR = r => /^(Dinosaur|Pterosaur) /.test(r.n) || (DINOSAUR.test(r.n) && compType('Animal')(r)), COMP_MEGAFAUNA = r => /^Megafauna |therium$|^(Moa|Kaprosuchus|Titanoboa)$/.test(r.n);
const isMed = () => raceSizeName() !== 'Small';
/** The usual riding animals: camel or horse, for a Small rider pony or wolf, and from class level "later" boar or dog. */
const steeds = later => (r, n) => (isMed() ? /^(Camel|Horse)$/ : n >= later ? /^(Pony|Wolf|Boar|Dog)$/ : /^(Pony|Wolf)$/).test(r.n);
const steedText = later => `a camel or horse (Small riders: a pony or wolf, from ${later}th level also a boar or dog)`;
const HORSE_PONY = compNamed(/^(Horse|Pony)$/), BIRDS = /^Bird \(|^Falcon$|Vulture|Raven|Owl|Roc$|Heron|Egret|Shrike/;
const RIDER_4 = /Allosaurus|Ankylosaurus|Arsinoitherium|Aurochs|Brachiosaurus|Elephant|Glyptodon|^Hippopotamus|Megaloceros|Snapping\)?$|Triceratops|Tyrannosaurus/;
const beastRider = (r, n) => steeds(99)(r, n) || (n >= 4 && (RIDER_4.test(r.n) || (isMed() ? /^Cat, Big/ : /^(Boar|Dog)$/).test(r.n))) || (n >= 7 && (isMed() ? compType('Animal')(r) && !compMoves(r, 'fly') && /Size (Medium|Large|Huge)/.test(compText(r)) && !/Dinosaur|Snake|Python|Titanoboa/.test(r.n) : /Deinonychus|Velociraptor/.test(r.n)));
const JUNGLE = /^(Ape|Axe Beak|Baboon|Bear|Boar|Dog|Rhinoceros|Wolf)$|^Cat, |^Bird \(|^Crocodile|Deinonychus|Pteranodon|Velociraptor|^Elephant|Chameleon|Gecko|^Vulture, Giant|^Snake, /;
const druidShaman = (arch, what, re, doms) => ({ cls: 'Druid', arch, what, is: typeof re === 'function' ? re : compNamed(re), doms });
const BOND_RULES = [
  { cls: 'Druid', arch: 'Goliath Druid', what: 'a dinosaur or megafauna', is: r => COMP_DINOSAUR(r) || COMP_MEGAFAUNA(r), doms: ['Animal', 'Destruction', 'Strength', 'Ferocity', 'Growth', 'Rage'] },
  druidShaman('Aerie Protector', 'an animal that flies', r => compMoves(r, 'fly'), ['Air+', 'Eagle', 'Earth+', 'Mountain', 'Weather+']),
  druidShaman('Sky Druid', 'an animal that flies', r => compMoves(r, 'fly'), ['Air+', 'Animal+', 'Liberation+', 'Weather+']),
  druidShaman('Ape Shaman', 'an ape or related primate', /^(Ape|Baboon|Chimpanzee|Megaprimatus|Devil Monkey)$/, ['Animal+', 'Community', 'Family', 'Destruction', 'Rage', 'Strength+']),
  druidShaman('Bat Shaman', 'a bat', /\bBat$/, ['Air+', 'Animal+', 'Darkness', 'Night', 'Trickery', 'Deception']), druidShaman('Bear Shaman', 'a bear', /\bBear$/, ['Animal+', 'Earth+', 'Protection+', 'Strength+']),
  druidShaman('Boar Shaman', 'a boar', /\bBoar$/, ['Animal+', 'Destruction', 'Rage', 'Protection+', 'Strength+']), druidShaman('Eagle Shaman', 'a bird (eagle)', /^Bird \(/, ['Air+', 'Animal+', 'Nobility+', 'Weather+']),
  druidShaman('Lion Shaman', 'a lion', /^Cat, Big/, ['Animal+', 'Glory+', 'Nobility+', 'Sun+']), druidShaman('Serpent Shaman', 'a snake', /Snake|Python|Cobra|Titanoboa/, ['Animal+', 'Charm+', 'Trickery+', 'Water+']),
  druidShaman('Shark Shaman', 'a shark', /\bShark$/, ['Animal+', 'Death+', 'War+', 'Water+']), druidShaman('Wolf Shaman', 'a wolf', /^Wolf$/, ['Animal+', 'Community+', 'Liberation+', 'Travel+']),
  druidShaman('Dragon Shaman', 'a crocodile or monitor lizard', /^Crocodile|Monitor Lizard/, ['Air+', 'Animal+', 'Destruction+', 'Earth+', 'Fire+', 'War+', 'Water+']), druidShaman('Saurian Shaman', 'a dinosaur', COMP_DINOSAUR, ['Animal+', 'Destruction+', 'Strength+', 'War+']),
  { cls: 'Druid', arch: 'Dinosaur Druid', must: 'companion', what: 'a dinosaur', is: COMP_DINOSAUR }, { cls: 'Druid', arch: 'Sunrider', must: 'companion', what: 'a horse or pony', is: HORSE_PONY },
  { cls: 'Druid', arch: 'Devolutionist', must: 'companion', what: 'a devolved humanoid: the statistics of an ape (it stays Medium at 4th level)', is: compNamed(/^Ape$/) },
  ...['Feral Child', 'Survivor', 'Season Keeper'].map(arch => ({ cls: 'Druid', arch, must: 'companion' })), { cls: 'Druid', arch: 'Pack Lord', must: 'companion', keeps: true, split: true },
  { cls: 'Druid', arch: 'Ancient Guardian', must: 'domain', doms: ['Community', 'Healing', 'Knowledge', 'Protection', 'Repose'] }, { cls: 'Druid', arch: 'Hidden Mirror Lady Adept', must: 'domain' },
  { cls: 'Druid', arch: 'Blight Druid', must: 'domain', more: ['Darkness+', 'Death+', 'Destruction+'] }, { cls: 'Druid', arch: 'Cave Druid', more: ['Darkness+'], not: ['Air+', 'Weather+'] },
  { cls: 'Druid', arch: 'Drovier', must: 'domain', doms: ['Animal', 'Eagle', 'Wolf'] }, { cls: 'Druid', arch: 'Fungal Pilgrim', doms: ['Plant'] }, { cls: 'Druid', arch: 'Life Channeler', must: 'domain', doms: ['Plant', 'Growth'] },
  { cls: 'Druid', arch: 'Leshy Warden', must: 'domain', keeps: true, doms: ['Plant'] }, { cls: 'Druid', arch: 'Treesinger', keeps: true, what: 'a plant', is: compType('Plant'), doms: ['Plant', 'Growth', 'Jungle', 'Swamp'] },
  { cls: 'Druid', arch: 'Nature Priest', doms: () => clericDomains().map(d => d.n.replace(/ Subdomain$/, '')) }, { cls: 'Druid', arch: 'Planar Extremist', must: 'domain', doms: () => [['L', 'Law'], ['C', 'Chaos'], ['G', 'Good'], ['E', 'Evil']].filter(([l]) => !C.alignment || C.alignment.includes(l)).map(x => x[1]) },
  { cls: 'Druid', arch: 'Road Keeper', doms: ['Community+', 'Liberation+', 'Protection+', 'Travel+', 'Weather+'] }, { cls: 'Druid', arch: 'Rot Warden', doms: ['Destruction', 'Erosion', 'Repose', 'Vermin'] },
  { cls: 'Druid', arch: 'Storm Druid', must: 'domain', doms: ['Air', 'Weather', 'Cloud', 'Storms', 'Wind'], second: 9 }, { cls: 'Druid', arch: 'Tempest Druid', must: 'domain', doms: ['Air', 'Aquatic', 'Cloud', 'Storms', 'Swamp', 'Weather', 'Wind'] },
  { cls: 'Druid', arch: 'Undine Adept', doms: ['Community+', 'Water+'] }, { cls: 'Druid', arch: 'Urban Druid', must: 'domain', doms: ['Charm', 'Community', 'Knowledge', 'Nobility', 'Protection', 'Repose', 'Rune', 'Weather'] },
  // hunters
  { cls: 'Hunter', arch: 'Pelagic Hunter', what: 'an aquatic animal', is: r => compMoves(r, 'swim') }, { cls: 'Hunter', arch: 'Treestrider', what: 'an ape', is: compNamed(/^Ape$/) }, { cls: 'Hunter', arch: 'Verminous Hunter', what: 'a vermin', is: compType('Vermin') },
  { cls: 'Hunter', arch: 'Urban Hunter', what: 'an axe beak, badger, bird, camel, dire rat, dog, horse, llama, ostrich, pony, ram or trumpeter swan', is: compNamed(/^(Axe Beak|Badger|Bird \(|Camel|Dire Rat|Dog|Horse|Llama|Ostrich|Pony|Ram|Swan, Trumpeter)/) },
  { cls: 'Hunter', arch: 'Packmaster', at: 1, lv: n => n, split: true }, { cls: 'Hunter', arch: 'Plant Master', at: 1, lv: n => n, what: 'a plant', is: compType('Plant') },
  // rangers: at which level the bond starts and its druid level are in CLASS_RULES.Ranger.companionLevel, unless "at" is given
  { cls: 'Ranger', arch: 'Beast Master', split: true }, { cls: 'Ranger', arch: 'Horse Lord', kind: 'mount', what: 'a camel or horse (Small riders: a pony or wolf, from 7th level also a boar or dog)', is: steeds(7) },
  { cls: 'Ranger', arch: 'Falconer', at: 1, lv: n => n, must: 'companion', what: 'a bird or falcon', is: compNamed(/^Bird \(|^Falcon$/) }, { cls: 'Ranger', arch: 'Raven Master', must: 'companion', what: 'a bird', is: compNamed(BIRDS) },
  { cls: 'Ranger', arch: 'Jungle Lord', must: 'companion', split: true, what: 'one of the jungle animals the archetype lists', is: compNamed(JUNGLE) }, { cls: 'Ranger', arch: 'Realm Wanderer', must: 'companion' },
  ...['Battle Scout', 'Dandy', 'Transporter'].map(arch => ({ cls: 'Ranger', arch, none: true })),
  // cavaliers and paladins
  { cls: 'Cavalier', arch: 'Beast Rider', kind: 'mount', what: `${steedText(4)}; from 4th level great beasts such as a tiger, elephant or triceratops, from 7th more`, is: beastRider },
  { cls: 'Cavalier', arch: 'Saurian Champion', kind: 'mount', what: 'a dinosaur', is: COMP_DINOSAUR }, { cls: 'Cavalier', arch: 'Hidden Desert Satrapy Horselord', kind: 'mount', what: 'a horse or pony', is: HORSE_PONY },
  { cls: 'Cavalier', arch: 'Oceanrider', kind: 'mount', what: 'a giant seahorse or orca (Small riders: a dolphin)', is: r => (isMed() ? /^(Seahorse, Giant|Orca)$/ : /^Dolphin$/).test(r.n) }, { cls: 'Cavalier', arch: "First Mother's Fang", kind: 'mount', what: 'a giant riding constrictor (constrictor snake)', is: compNamed(/^Snake, Constrictor$/) },
  { cls: 'Cavalier', arch: 'Vermin Tamer', kind: 'mount', what: 'a giant beetle, centipede, gecko, slug or spider', is: compNamed(/^(Beetle|Centipede|Slug|Spider), Giant$|Giant Gecko/) }, { cls: 'Cavalier', arch: 'Wave Rider', kind: 'mount', what: 'a hippocampus', is: compNamed(/^Hippocampus$/) },
  { cls: 'Cavalier', arch: 'Huntmaster', at: 1, lv: n => n, split: true, what: 'a bird or dog', is: compNamed(/^Bird \(|^Dog$/) }, { cls: 'Cavalier', arch: 'Castellan', at: 4, lv: n => n - 3 }, { cls: 'Cavalier', arch: 'Standard Bearer', kind: 'mount', at: 5, lv: n => n, what: steedText(4), is: steeds(4) },
  { cls: 'Paladin', arch: 'Shining Knight', bond: ['Mount'] }, { cls: 'Paladin', arch: 'Empyreal Knight', bond: ['Mount'] }, { cls: 'Paladin', arch: 'Pearl Seeker', bond: ['Mount'], what: 'a hippocampus', is: compNamed(/^Hippocampus$/) },
  { cls: 'Paladin', arch: 'Kraken Slayer', what: 'an animal suited to water, such as an elasmosaurus, giant seahorse or orca', is: r => compMoves(r, 'swim') }, { cls: 'Paladin', arch: 'Scion of Hidden Unicorn Lord', at: 5, lv: n => n, what: 'a bird (eagle)', is: compNamed(/^Bird \(/) },
  // classes that have no companion of their own
  { cls: 'Barbarian', arch: 'Mad Dog', at: 1, lv: n => n }, { cls: 'Barbarian', arch: 'Mounted Fury', kind: 'mount', at: 5, lv: n => n - 4, what: steedText(8), is: steeds(8) }, { cls: 'Barbarian', arch: 'Hidden Plateau Clans Burn Rider', kind: 'mount', at: 4, lv: n => n - 3, what: 'a horse or pony', is: HORSE_PONY },
  { cls: 'Bloodrager', arch: 'Bloodrider', kind: 'mount', at: 5, lv: n => n - 4, what: steedText(8), is: steeds(8) }, { cls: 'Brawler', arch: 'Wild Child', at: 1, lv: n => n }, { cls: 'Vigilante', arch: 'Mounted Fury', kind: 'mount', at: 1, lv: n => n, what: steedText(4), is: steeds(4) },
  { cls: 'Alchemist', arch: 'Winged Marauder', kind: 'mount', at: 1, lv: n => n, what: 'a dire bat or giant vulture', is: compNamed(/^(Dire Bat|Vulture, Giant)$/) }, { cls: 'Alchemist', arch: 'Construct Rider', kind: 'mount', at: 1, lv: n => n, what: `${steedText(4)}, built as a construct`, is: steeds(4) },
  { cls: 'Antipaladin', arch: 'Seal-Breaker', kind: 'mount', at: 5, lv: n => n, optional: true, what: 'a corpse mount with the statistics of a horse, pony, boar, camel or dog', is: compNamed(/^(Horse|Pony|Boar|Camel|Dog)$/) },
  { cls: 'Inquisitor', arch: 'Sacred Huntsmaster', at: 1, lv: n => n }, { cls: 'Legendary Samurai', arch: 'Steed Lord', kind: 'mount', at: 1, lv: n => n, what: steedText(4), is: steeds(4) }, { cls: 'Kineticist', arch: 'Hidden Ash Plains Adept', kind: 'mount', at: 4, lv: n => n - 3, what: 'a horse or pony', is: HORSE_PONY }, { cls: 'Warpriest', arch: 'Divine Commander', kind: 'mount', at: 1, lv: n => n, what: steedText(4), is: steeds(4) },
];
/** A class with its unchained version, which uses the same archetypes, and the levels held in either. */
const CLASSES_OF = cls => Object.keys(D.classes).filter(c => archKey(c) === archKey(cls)), levelsOf = cls => { const k = archKey(cls); return heldClasses().reduce((t, [c]) => archKey(c) === k ? t + levelsIn(c, C.level) : t, 0); };
const bondFits = r => hasArch(r.arch) && levelsOf(r.cls) > 0 && archFits(ARCH.get(lc(r.arch)) || {}, new Set([archKey(r.cls)]));
const bondRules = cls => BOND_RULES.filter(r => (!cls || archKey(r.cls) === archKey(cls)) && bondFits(r));
/** The archetype that forbids a companion ('' = it may have one), and why. */
const compBarred = (rec, rules = bondRules()) => { for (const r of rules) if (r.is && !r.is(rec, r.count ?? levelsOf(r.cls))) return `${r.arch}: must be ${r.what}`; return ''; };
/** The animals the character may take, and what an archetype says about them. */
const companionList = () => { const all = D.companions || [], rules = bondRules().filter(r => r.is); if (!rules.length) return all;
  const now = rules.map(r => ({ ...r, count: levelsOf(r.cls) })); return all.filter(r => !compBarred(r, now)); }; // levels counted once, not for every animal
/** The animals a class's own text names; a class that isn't here takes any animal (druid, hunter, the Animal domain). An archetype's row above goes first. */
const CLASS_ANIMALS = {
  Ranger: compNamed(/^(Badger|Bird \(|Camel|Cat, Small|Dire Rat|Dog$|Horse|Pony|Snake, |Wolf$|Manta Ray|Octopus|Squid$)/), Cavalier: steeds(4), Samurai: steeds(4),
  Paladin: r => (isMed() ? /^(Horse|Camel)$/ : /^(Pony|Boar|Dog)$/).test(r.n),
};
/** The classes that give the companion, and whether one of them may take any animal a druid may. */
const companionGivers = () => { const out = []; hookAll('companionLevel', (h, n, cls) => { if (h(n) > 0) out.push(cls); }); return out; };
const anyAnimal = (by = companionGivers()) => !by.length || by.some(c => !CLASS_ANIMALS[c]);
const companionType = r => (/Companion Type (\w+)/.exec(compText(r)) || [])[1] || 'Animal';
/** Whether an animal is one the character's classes name, so that it takes no feat and no word from the GM. */
const companionUsual = (r, by = companionGivers()) => bondRules().some(x => x.is) || (anyAnimal(by) ? companionType(r) === 'Animal' : by.some(c => CLASS_ANIMALS[c](r, levelsOf(c))));
/** The animals to choose from in groups [heading, records]: first what the character's classes name, then what takes a feat, an archetype or the GM. */
function companionGroups() {
  const list = companionList(); if (bondRules().some(r => r.is)) return [['', list]];
  const by = companionGivers(), free = anyAnimal(by), G = new Map(['usual', 'ask', 'Vermin', 'Plant', 'Monstrous'].map(k => [k, []]));
  for (const r of list) { const type = companionType(r); G.get(companionUsual(r, by) ? 'usual' : type === 'Animal' ? 'ask' : type).push(r); }
  const name = { usual: free ? 'Animals' : `On the ${lc(by[0])}'s list`, Vermin: free ? 'Vermin (mindless: no feats)' : 'Vermin (ask your GM)', Plant: 'Plants (Treesinger, Plant Master)', Monstrous: 'Monstrous (needs the feat Monstrous Companion or Monstrous Mount)', ask: 'Other animals (ask your GM)' };
  return [...G].filter(x => x[1].length).map(([k, l]) => [name[k], l]);
}
const compLimitText = () => bondRules().filter(r => r.what).map(r => `${r.arch}: ${r.what}.`).join(' ');
/** A rule by which the archetype itself gives the companion, for class level n. */
const bondGiven = (cls, n) => bondRules(cls).find(r => r.at && n >= r.at && (!r.optional || C.comp.kind));
/** The effective druid level of the companion described, when several share the level (C.comp.levels). */
const compSplits = () => bondRules().some(r => r.split);
const compShare = lv => { const own = +(C.comp || {}).levels || 0; return !lv || PACK_AT < 0 || !compSplits() ? lv : Math.min(own || (PACK_AT ? 1 : lv), Math.max(1, lv - packLevels())); }; // the pack: 75-companion-pack.js
/** What a paladin archetype leaves of divine bond ([] = everything). */
const bondOnly = cls => bondRules(cls).flatMap(r => r.bond || []);

/* Nature bond: the archetype may decide between companion and domain. */
const druidRules = () => bondRules('Druid');
const druidBond = () => (druidRules().find(r => r.must) || { must: C.bond }).must;
/** The archetype that takes nature bond away without a bond that works the same way, or null. */
const bondLost = () => druidRules().some(r => r.keeps) ? null : replacedBy('nature bond');
const domainBare = d => d.n.replace(/ (Domain|Subdomain)$/, ''), domainIn = (d, list) => list.some(e => e.endsWith('+') ? domainBare(d) === e.slice(0, -1) || d.parent === e.slice(0, -1) : domainBare(d) === e);
const listOfDoms = v => typeof v === 'function' ? v() : v;
function druidDomainFits(d, rs = druidRules()) {
  const only = rs.filter(r => r.doms); if (only.length) return only.every(r => domainIn(d, listOfDoms(r.doms)));
  return (druidDomainOk(d) && !rs.some(r => r.not && domainIn(d, r.not))) || rs.some(r => r.more && domainIn(d, r.more));
}
const druidDomainList = () => { const rs = druidRules(); return D.domains.filter(d => druidDomainFits(d, rs)); }; // the rules are read once, not per domain
/** The druid's chosen domains; one the archetype leaves no choice about counts without picking it. */
function druidDomainNames() {
  if (druidBond() !== 'domain') return []; const all = druidRules().some(r => r.doms) ? druidDomainList() : [];
  const first = C.domain || (all.length === 1 ? all[0].n : ''), two = druidRules().find(r => r.second);
  return [first, two && levelsIn('Druid', C.level) >= two.second ? C.domain2 : ''].filter(Boolean);
}

/* Domains of clerics and inquisitors, blessings of warpriests.
     count   how many it takes (default two for a cleric or warpriest, one for an inquisitor)       only   all must come from this list
     one     one of them must come from this list      noSlots  no domain spell slots      slots   domain spell slots per spell level */
const LIBERTY = ['Chaos', 'Community', 'Liberation', 'Luck', 'Travel', 'Weather', 'Exploration', 'Fate', 'Freedom', 'Trade', 'Seasons'];
const DOMAIN_RULES = [
  ...['Cloistered Cleric', 'Crusader', 'Hidden Crusader Land Priest', 'Cardinal', 'Divine Strategist', 'Evangelist', 'Herald Caller', 'Roaming Exorcist', 'Sacred Attendant', 'Stoic Caregiver', 'Theologian', 'Triadic Priest'].map(arch => ({ cls: 'Cleric', arch, count: 1 })),
  { cls: 'Cleric', arch: 'Hidden Hell Prince Advocate', count: 1, only: ['Trickery'] }, { cls: 'Cleric', arch: 'Channeler of the Unknown', count: 1, only: ['Darkness', 'Destruction', 'Luck', 'Madness', 'Void'], slots: 2 }, { cls: 'Cleric', arch: 'Demonic Apostle', count: 1, only: ['Chaos', 'Evil', 'Demon'] },
  { cls: 'Cleric', arch: 'Elder Mythos Cultist', count: 1, only: ['Chaos+', 'Madness+', 'Void+'] }, { cls: 'Cleric', arch: 'Forgemaster', count: 1, only: ['Artifice'] }, { cls: 'Cleric', arch: 'Lawspeaker', count: 1, only: ['Law+'] }, { cls: 'Cleric', arch: 'Merciful Healer', count: 1, only: ['Healing+'] },
  { cls: 'Cleric', arch: 'Undead Lord', count: 1, only: ['Death', 'Undead'] }, { cls: 'Cleric', arch: 'Appeaser', count: 0 }, { cls: 'Cleric', arch: 'Divine Scourge', count: 1, one: ['Curse'] }, { cls: 'Cleric', arch: 'Fiendish Vessel', one: ['Daemon', 'Demon', 'Devil'] },
  { cls: 'Cleric', arch: 'Hidden Frontier Pilgrim', one: LIBERTY }, { cls: 'Cleric', arch: 'Blossoming Light', noSlots: true },
  { cls: 'Inquisitor', arch: 'Abolisher', only: ['Air+', 'Animal+', 'Earth+', 'Fire+', 'Plant+', 'Water+', 'Weather+'] }, { cls: 'Inquisitor', arch: 'Suit Seeker', only: ['Knowledge', 'Luck', 'Memory', 'Fate', 'Fate Inquisition', 'Fervor Inquisition', 'Illumination Inquisition'] },
  { cls: 'Inquisitor', arch: 'Green Faith Marshal', only: () => ['Animal', ...D.domains.filter(d => d.grp === 'druid-domains').map(domainBare)] }, { cls: 'Inquisitor', arch: 'Umbral Stalker', only: ['Night'] },
  { cls: 'Warpriest', arch: 'Forgepriest', count: 1 }, { cls: 'Warpriest', arch: 'Feral Champion', count: 1, only: ['Animal'] }, { cls: 'Warpriest', arch: 'Hidden Ancient Imperium Magistrate', count: 1, only: ['Air', 'Earth', 'Fire', 'Water'] }, { cls: 'Warpriest', arch: "Liberty's Blade", count: 1, only: ['Liberation'] },
  { cls: 'Warpriest', arch: 'Hidden Imperial Province Arsenal Chaplain', count: 1, only: ['War'] }, { cls: 'Warpriest', arch: 'Calamity Caller', one: ['Earthquake', 'Flood', 'Tornado', 'Wildfire'] }, { cls: 'Warpriest', arch: 'Champion of the Faith', one: ['Chaos', 'Evil', 'Good', 'Law'] },
  { cls: 'Warpriest', arch: 'Fist of the Hidden Five-Claw Order', only: ['Law', 'Hidden Five-Claw Order'] },
];
const domainRules = cls => DOMAIN_RULES.filter(r => r.cls === cls && bondFits(r));
const domainPicks = cls => Math.min(...domainRules(cls).map(r => r.count ?? 9), cls === 'Inquisitor' ? 1 : 2), domainCount = () => domainPicks('Cleric');
const blessBare = b => ({ n: b.n.replace(/ Blessing$/, ''), parent: '' });
/** Whether an archetype lets the class take a domain (or blessing record made by blessBare). */
const domainFits = (cls, d, rules = domainRules(cls)) => rules.every(r => !r.only || domainIn(d, listOfDoms(r.only)));
/** The picks (records), with the ones an archetype leaves no choice about, cut to the number it takes. */
function domainsPicked(cls, names, all) {
  const n = domainPicks(cls), got = (names || []).filter(Boolean), rules = domainRules(cls), only = rules.some(r => r.only) ? all.filter(d => domainFits(cls, d, rules)) : []; // the rules are read once, not per domain
  if (only.length && only.length <= n) return only.map(d => d.n);
  return got.slice(0, n);
}
/** What is wrong with the picks, in words: [text]. */
function domainProblems(cls, recs) {
  const what = cls === 'Warpriest' ? 'blessing' : 'domain', out = [];
  for (const r of domainRules(cls)) {
    if (r.only) for (const d of recs) if (!domainIn(d, listOfDoms(r.only))) out.push(`${d.n}: ${r.arch} can only take ${listOfDoms(r.only).map(x => x.replace('+', ' (or a subdomain)')).join(', ')}`);
    if (r.one && recs.length >= domainPicks(cls) && !recs.some(d => domainIn(d, r.one))) out.push(`${r.arch}: one ${what} must be ${r.one.join(', ')}`);
  }
  return out;
}
const domainRuleText = cls => domainRules(cls).map(r => `${r.arch}: ${[r.count === 1 && `one ${cls === 'Warpriest' ? 'blessing' : 'domain'}`, r.count === 0 && 'no domains', r.only && `from ${listOfDoms(r.only).map(x => x.replace('+', ' (or a subdomain)')).join(', ')}`, r.one && `one of them from ${r.one.join(', ')}`, r.noSlots && 'no domain spell slots', r.slots === 2 && 'two domain spell slots per spell level'].filter(Boolean).join(', ')}.`).join(' ');

/** Checks for the Rulings tab: a companion or domain that an archetype doesn't allow. */
function bondOpen(O) {
  const rec = compLevel() && C.comp.kind && COMP.get(lc(C.comp.kind)), why = rec && compBarred(rec);
  if (why) O.push({ id: 'comparch', label: 'CHECK', bad: true, title: `${rec.n} isn't allowed as your companion`, body: `${esc(why)}. Pick another animal on the Companion tab, or record your GM's ruling.` });
  if (levelsIn('Druid', C.level) && druidBond() === 'domain' && !bondLost()) for (const n of druidDomainNames()) { const d = domainRec(n); if (d && !druidDomainFits(d) && druidRules().length) O.push({ id: 'domarch:' + d.n, label: 'CHECK', bad: true, title: `${d.n} isn't one of your archetype's domains`, body: `${esc(druidRules().map(r => r.arch).join(', '))} may take: ${esc(druidDomainList().map(x => x.n).join(', '))}.` }); }
  for (const [cls, recs] of [['Cleric', domainsOf('Cleric')], ['Warpriest', (C.blessings || []).filter(Boolean).map(b => ({ n: b.replace(/ Blessing$/, '') }))], ['Inquisitor', pickedFor('Inquisitor', 'domain').map(n => domainRec(n) || { n })]])
    if (levelsIn(cls, C.level)) for (const t of domainProblems(cls, recs)) O.push({ id: 'domrule:' + t, label: 'CHECK', bad: true, title: `${cls} ${cls === 'Warpriest' ? 'blessing' : 'domain'} and archetype`, body: esc(t) + '.' });
}
/** Extra slots of each spell level for domain spells (a channeler of the unknown has two) or for a wizard's school (a Hidden Sin Empire specialist has two: 62-sin-magic.js). */
const domainSlotCount = cls => cls === 'Cleric' ? Math.max(1, ...domainRules('Cleric').map(r => r.slots || 0)) : cls === 'Wizard' ? sinSlots() : 1;

/** Whether an archetype forbids something the guide rates, so that no advice list offers it. */
function adviceBarred(kind, name) {
  if (techBarred(kind, name)) return true;
  if (kind === 'companion') { const c = COMP.get(lc(name)); return !!c && !!compBarred(c); }
  if (kind === 'blessing') return !domainFits('Warpriest', blessBare({ n: name }));
  if (kind !== 'domain') return false;
  const d = domainRec(name); if (!d) return false;
  return C.cls === 'Druid' ? druidRules().length > 0 && !druidDomainFits(d) : ['Cleric', 'Inquisitor'].some(c => C.cls === c && !domainFits(c, d));
}
