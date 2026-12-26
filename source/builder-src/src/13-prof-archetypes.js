/* ---------- archetypes that change what a class is proficient with ----------
   What an archetype ADDS is read from its text (profFromText, 13-proficiency.js). What it TAKES AWAY stands here, because the
   books word that in too many ways to read safely. ARCH_PROF: class (as in ARCH, lower case) => archetype => changes:
     own    true: the class's own weapon proficiencies are gone; only what the archetype's text grants is left
     no     words: 'simple', 'martial', 'firearms', 'deity' (the deity's favored weapon) are gone
     lose   single weapons that are gone                     fits   fit(name for the sheet, (weapon) => true): proficient with these as well
     armor  the whole armor list instead of the class's      less, more   kinds taken from it or added to it
     at     { class level: kinds added from there }          unsure  the player picks a weapon, so "can't tell" is the answer
   Armor kinds: L light, M medium, H heavy, S shields, B bucklers only, T tower shields. */
const ARMOR_KINDS = { L: ['light armor'], M: ['medium armor'], H: ['heavy armor'], S: ['buckler', 'shield'], B: ['buckler'], T: ['tower shield'] };
const oneHanded = w => ['Light', 'One-Handed'].includes(w.cat), basicWeapon = w => ['Simple', 'Martial'].includes(w.prof);
const fit = (says, test) => Object.assign(test, { says });
const ARCH_PROF = {
  'alchemist': { 'Gun Chemist': { own: true, armor: 'L' } },
  'arcanist': { 'Blade Adept': { unsure: true } }, 'mesmerist': { 'Vexing Daredevil': { unsure: true } },
  'barbarian': { 'Armored Hulk': { more: 'H' }, 'Feral Gnasher': { no: 'martial', fits: fit('greatclub', w => lc(w.n) === 'greatclub'), less: 'M' }, 'Savage Technologist': { armor: 'LS' }, 'Sea Reaver': { less: 'M' }, 'True Primitive': { own: true },
    'Urban Barbarian': { less: 'M' }, 'Wildborn': { no: 'martial', less: 'S' } },
  'bard': { 'Arcane Duelist': { at: { 10: 'M', 16: 'H' } }, 'Arrowsong Minstrel': { lose: ['longsword', 'rapier', 'whip'] }, 'Hidden Devil Empire Diva': { at: { 5: 'M', 11: 'H' } }, 'Hidden Sun Goddess Dervish': { lose: ['rapier', 'whip'] },
    'Dervish Dancer': { lose: ['rapier', 'whip'] }, 'Dragon Herald': { own: true, armor: 'L' }, 'Dwarven Scholar': { less: 'S', unsure: true }, 'Geisha': { own: true, armor: '', unsure: true },
    'Juggler': { own: true, fits: fit('martial thrown weapons', w => w.prof === 'Martial' && W_IS.thrown(w)), less: 'S' }, 'Lotus Geisha': { own: true } },
  'bloodrager': { 'Hag-Riven': { no: 'martial' }, 'Steelblood': { more: 'H' }, 'Urban Bloodrager': { less: 'S' } },
  'brawler': { 'Battle Dancer': { less: 'S' }, 'Hinyasi': { less: 'S' }, 'Shield Champion': { own: true, fits: fit('shields as weapons', w => /shield/i.test(w.n)) } },
  'cavalier': { 'Beast Rider': { less: 'H' }, 'Charger': { less: 'H' }, 'Daring Champion': { armor: 'LMB' }, 'Emissary': { less: 'H' }, "First Mother's Fang": { unsure: true }, 'Huntmaster': { less: 'H' }, 'Hussar': { armor: 'L' }, 'Musketeer': { less: 'H' },
    'Oceanrider': { less: 'H' }, 'Hidden Name 164 Outrider': { less: 'H' }, 'Hidden Desert Satrapy Horselord': { less: 'H' }, 'Saurian Champion': { less: 'MH' }, 'Hidden Scarred Desert Drifter': { armor: 'L' }, 'Wave Rider': { armor: 'LM' } },
  'cleric': { 'Angelfire Apostle': { less: 'M' }, 'Blossoming Light': { armor: '' }, 'Cardinal': { armor: 'L' }, 'Channeler of the Unknown': { no: 'deity' }, 'Cloistered Cleric': { own: true, armor: 'L' }, 'Ecclesitheurge': { own: true, armor: '' },
    'Evangelist': { less: 'MS' }, 'Herald Caller': { less: 'MS' }, 'Hidden Crusader Land Priest': { more: 'H' }, 'Roaming Exorcist': { less: 'MS' }, 'Sacred Attendant': { less: 'LM' }, 'Separatist': { no: 'deity' }, 'Hidden Frontier Pilgrim': { less: 'MS' } },
  'druid': { 'Aerie Protector': { lose: ['scimitar', 'scythe'], less: 'M' }, 'Ancient Guardian': { own: true }, 'Feral Child': { lose: ['scimitar', 'scythe', 'sickle'], less: 'S' }, 'Feyspeaker': { less: 'M' }, 'Sky Druid': { less: 'M' },
    'Sunrider': { lose: ['scythe', 'sickle', 'quarterstaff'] }, 'Supernaturalist': { less: 'LM' } },
  'fighter': { 'Airborne Ambusher': { less: 'HT' }, 'Aquanaut': { armor: 'LM' }, 'Cad': { less: 'MHT' }, 'Hidden Revenge Goddess Hunter': { armor: 'LMS' }, 'Child of the Hidden Moon Goddess and the Hidden Wizard God': { no: 'martial', fits: fit('martial weapons that are not two-handed', w => w.prof === 'Martial' && w.cat !== 'Two-Handed'), less: 'T' },
    'Dragoon': { less: 'T' }, 'Gladiator': { less: 'HT' }, 'Gloomblade': { armor: 'LM' }, 'Lore Warden': { armor: 'L' }, 'Lore Warden (PFS Field Guide)': { armor: 'L' }, 'Seasoned Commander': { less: 'HT' }, 'Sensate': { armor: 'LMS' }, 'Skirmisher': { armor: 'LS' },
    'Spear Fighter': { less: 'HT' }, 'Swarm Fighter': { armor: 'LM' }, 'Tactician': { less: 'HT' }, 'Unarmed Fighter': { armor: 'L', fits: fit('monk weapons', w => /\bmonk\b/.test(w.spec || '')) }, 'Unbreakable': { less: 'T' }, 'Hidden Gothic Kingdom Duelist': { armor: 'LMS' }, 'Viking': { less: 'HT' } },
  'gunslinger': { 'Bolt Ace': { no: 'firearms', fits: fit('crossbows', w => W_IS.crossbow(w)) }, 'Gun Tank': { armor: 'LMHST' }, 'Musket Master': { no: 'firearms', fits: fit('two-handed firearms', w => W_IS.firearm(w) && w.cat === 'Two-Handed') }, 'Pistolero': { no: 'firearms', fits: fit('one-handed firearms', w => W_IS.firearm(w) && w.cat === 'One-Handed') } },
  'hunter': { 'Roof Runner': { less: 'MS' } },
  'investigator': { 'Gravedigger': { own: true }, 'Natural Philosopher': { own: true }, 'Star Watcher': { lose: ['rapier'] }, 'Steel Hound': { own: true, unsure: true } },
  'kineticist': { 'Kinetic Knight': { at: { 2: 'MHS' } } },
  'magus': { 'Deep Marshal': { more: 'MS' }, 'Esoteric': { no: 'martial' }, 'Iron-Ring Striker': { no: 'martial' }, 'Hidden Name 103 Dancer': { own: true, armor: '' }, 'Skirnir': { more: 'ST' }, 'Kensai': { own: true, armor: '', unsure: true }, 'Spire Defender': { own: true, no: 'simple martial', fits: fit('light and one-handed simple and martial weapons', w => basicWeapon(w) && oneHanded(w)), armor: '', unsure: true },
    'Staff Magus': { no: 'martial' } },
  'medium': { 'Medium of the Master': { armor: 'L' } },
  'monk': { 'Hellcat': { own: true }, 'Menhir Guardian': { own: true }, 'Monk of the Empty Hand': { own: true }, 'Softstrike Monk': { own: true, fits: fit('bludgeoning monk weapons', w => /\bmonk\b/.test(w.spec || '') && /\bB\b/.test(w.type || '')) }, 'Sohei': { own: true, armor: 'L' } },
  'occultist': { 'Battle Host': { armor: 'LMHST' }, 'Silksworn': { no: 'martial', armor: '' } },
  'oracle': { 'Purifier': { at: { 11: 'H' } } },
  'paladin': { 'Champion of the Cascade': { less: 'H' }, 'Divine Hunter': { less: 'H' }, 'Holy Gun': { armor: 'L' }, 'Hunting Paladin': { less: 'H' }, 'Hidden Perfection God Paladin': { armor: 'L' }, 'Pearl Seeker': { armor: 'LM' }, 'Virtuous Bravo': { armor: 'LMB' } },
  'ranger': { 'Hidden Eye of Storms Diver': { less: 'S' }, 'Hidden Forest Rebels Irregular': { armor: 'L' } },
  'rogue': { 'Eldritch Scoundrel': { armor: '' }, 'Gun Smuggler': { own: true, no: 'firearms', fits: fit('one-handed firearms', w => W_IS.firearm(w) && w.cat === 'One-Handed') }, 'Makeshift Scrapper': { own: true }, 'Skulking Slayer': { lose: ['rapier', 'hand crossbow'] }, 'Toxic Talon': { lose: ['hand crossbow'], fits: fit('blowgun', w => lc(w.n) === 'blowgun') } },
  'samurai': { 'Brawling Blademaster': { armor: 'L' }, 'Warrior Poet': { armor: 'L' } },
  'shifter': { 'Oozemorph': { own: true, armor: 'L' }, 'Style Shifter': { less: 'MS' } },
  'skald': { 'Urban Skald': { less: 'M' } },
  'slayer': { 'Bloody Jake': { less: 'MS' }, 'Bounty Hunter': { armor: 'LS' }, 'Stygian Slayer': { armor: 'L' }, 'Toxic Sniper': { own: true, armor: 'L' }, 'Velvet Blade': { less: 'MS' } },
  'spiritualist': { 'Phantom Blade': { more: 'M' } },
  'swashbuckler': { 'Musketeer': { no: 'firearms', fits: fit('one-handed and two-handed firearms', w => W_IS.firearm(w) && /-Handed$/.test(w.cat)) }, 'Mysterious Avenger': { less: 'B', fits: fit('whip', w => lc(w.n) === 'whip') }, 'Hidden Name 153 Corsair': { own: true, armor: 'LB' }, 'Picaroon': { no: 'firearms', fits: fit('one-handed firearms', w => W_IS.firearm(w) && w.cat === 'One-Handed') }, 'Hidden South Lands Bravo': { less: 'B' } },
  'legendary samurai': { 'Gunblade Duelist': { own: true, fits: fit('sword cane pistol', w => /sword cane/i.test(w.n)) }, 'Master Striker': { own: true, armor: 'L' }, 'Samurai Spherelord': { own: true, armor: 'L' },
    'Oni Warrior': { own: true, fits: fit('two-handed bludgeoning melee weapons', w => w.cat === 'Two-Handed' && /\bB\b/.test(w.type || '')) }, 'Yumi Sniper': { own: true, fits: fit('all ranged weapons', w => w.cat === 'Ranged' || W_IS.firearm(w)) },
    'Alternate feature: AC Bonus': { armor: '' }, 'Alternate feature: Armor Proficiencies': { armor: 'LMST' },
    'Alternate feature: Weapon Proficiencies': { own: true, fits: fit('one-handed slashing weapons and the exotic weapons you chose', w => SLASHERS(w) || lsPicks('exotic').some(p => sameWeapon(p.v, w.n))) } },
  'vigilante': { 'Brute': { no: 'martial', less: 'M' }, 'Cabalist': { less: 'M' }, 'Experimenter': { no: 'martial', less: 'MS' }, 'Faceless Enforcer': { more: 'H', less: 'S' }, 'Gunmaster': { no: 'martial', less: 'M' }, 'Hangman': { less: 'S' }, 'Magical Child': { less: 'M' },
    'Teisatsu': { own: true, armor: 'LM' }, 'Warlock': { less: 'M' } },
  'warpriest': { 'Cult Leader': { own: true, armor: 'LS' }, 'Mantis Zealot': { armor: 'L' }, 'Proselytizer': { no: 'martial', less: 'H' }, 'Sacred Fist': { own: true, armor: '' }, 'Sixth Wing Bulwark': { more: 'T' } },
};
// weapons a class names by kind, not one by one; an archetype with its own weapon list (own) drops them
const SLASHERS = fit('one-handed slashing weapons', w => w.cat === 'One-Handed' && /\bS\b/.test(w.type || ''));
const CLASS_FITS = { 'Legendary Samurai': SLASHERS };
// armor a class gains at a later level, by the feature that gives it: [class level, armor kinds, feature]
const ARMOR_LATER = { 'Magus': [[7, 'M', 'medium armor'], [13, 'H', 'heavy armor']], 'Skyseeker': [[4, 'H', 'heavy armor proficiency']] };
/** What one held class is proficient with, its archetypes counted: { simple, martial, armor (Set), names (Set), lost (Set), fits, unsure, L (texts read) }. */
function classProf(cls) {
  const own = PROFS[cls] || { armor: [] }, archs = (C.archetypes || []).map(n => ARCH.get(lc(n))).filter(a => a && archClassOf(a) === cls);
  const rules = archs.map(a => (ARCH_PROF[a.cls] || {})[a.n]).filter(Boolean), gone = w => rules.some(r => (' ' + (r.no || '') + ' ').includes(` ${w} `)), kinds = s => [...s].flatMap(k => ARMOR_KINDS[k]);
  const fresh = rules.some(r => r.own), base = fresh ? null : profFromText(profParagraph(cls)), texts = archs.map(a => profFromText(a.text)), L = [...(base ? [base] : []), ...texts], any = k => L.some(x => x[k]);
  const armor = new Set([...(own.armor || []), ...(rulesFor(cls).armor || [])]);
  for (const r of rules) {
    if (r.armor != null) { armor.clear(); kinds(r.armor).forEach(k => armor.add(k)); }
    kinds(r.less || '').forEach(k => armor.delete(k)); kinds(r.more || '').forEach(k => armor.add(k));
    for (const [l, k] of Object.entries(r.at || {})) if (levelsIn(cls) >= +l) kinds(k).forEach(x => armor.add(x));
  }
  for (const [l, k, feature] of ARMOR_LATER[cls] || []) if (levelsIn(cls) >= l && !replacedBy(feature)) kinds(k).forEach(x => armor.add(x));
  const lost = new Set(rules.flatMap(r => r.lose || []));
  return { L, armor, simple: !gone('simple') && ((!fresh && own.simple) || texts.some(t => t.simple)), martial: !gone('martial') && ((!fresh && own.martial) || texts.some(t => t.martial)),
    firearms: !gone('firearms') && any('firearms'), deity: !gone('deity') && any('deity'), names: L.flatMap(x => x.names).filter(n => !lost.has(n)),
    fits: [fresh ? null : CLASS_FITS[cls], ...rules.map(r => r.fits)].filter(Boolean), unsure: rules.some(r => r.unsure) };
}
const classProfs = () => heldClasses().map(([c]) => classProf(c));
