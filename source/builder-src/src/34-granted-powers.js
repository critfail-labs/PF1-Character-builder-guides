/* ---------- domain, bloodline and school powers that are always on ----------
   A cleric's domain, a sorcerer's bloodline or a wizard's school gives powers. Most are used by the round or the day and
   stay text; the ones that are always on change the character: resistances, immunities, natural armor, saves, skills,
   ability scores, speeds, senses, bonus feats. POWER_FX lists those, checked against each option's text.
     POWER_FX[kind][option][power name] = effects (20-effects.js), as text or class level => text;
     POWER_FEATS                        = the bonus feats: [kind, option, power, class level, feat or what it may be].
   The power name '' is what the option gives outside a named power (a domain's "Granted Powers", a bloodline's arcana).
   Kinds: domain, bloodline, wildblooded, school. Options are named without "Domain", "Subdomain", "Bloodline" or "School".
   A power counts from the class level its text names ("At 9th level..."); levels inside a row are for what grows later.

   A subdomain, wildblooded bloodline or focused school keeps its parent's powers except the ones its text replaces:
   optionPowers() works that out from the text, so the lists on the Class tab, the uses per day and the numbers agree.
   A new option is one entry here and nothing else. */

/** The entry for the highest level reached: stepped({ 3: 'a', 9: 'b' })(10) = 'b'. */
const stepped = rows => n => { let out = ''; for (const [k, v] of Object.entries(rows)) if (n >= +k) out = v; return out; };
const plusEvery = (start, each, max = 99) => n => Math.min(max, start + Math.floor(n / each)); // "+2, and +1 for every five levels"
const fxAll = (...fs) => n => fs.map(f => typeof f === 'function' ? f(n) : f).filter(Boolean).join('; ');
const skillsFx = (names, tail) => names.split(', ').map(s => `skill:${s} ${tail}`).join('; ');
const resists = (types, v) => types.split(' ').map(t => `resist:${t} =${v}`).join('; ');
const immunes = names => names.split(', ').map(t => `immune:${t} =1`).join('; ');

// raceSenses(), what the race sees before any power, is in 19-race-senses.js: "darkvision 30 ft., or 30 ft. more if you already have it"
const seesDark = () => raceSenses().some(n => /darkvision/i.test(n)), seesLow = () => raceSenses().some(n => /low-light/i.test(n));
const darkvision = ft => `sense:darkvision ${seesDark() ? '+' : '='}${ft}`;
/** The sense names of the sheet and the exports: the race's, with what effects add ("sense:darkvision +30"). */
function sensesWith(names, E) {
  const seen = new Map(); // sense -> { base name, ft }
  for (const n of names) { const k = lc(n).replace(/[\s(]*\d+.*$/, '').replace(/^superior /, '').trim(), ft = +(/(\d+)\s*f/.exec(n) || [0, /darkvision/i.test(n) ? (/superior/i.test(n) ? 120 : 60) : 0])[1]; if (!seen.has(k) || seen.get(k).ft < ft) seen.set(k, { n, ft, base: ft }); }
  let more = new Map();
  for (const e of E) { const k = /^sense:(.+)$/.exec(e.t); if (!k) continue; const s = seen.get(k[1]) || seen.set(k[1], { ft: 0, base: -1 }).get(k[1]); if (e.set != null) s.ft = Math.max(s.ft, e.set); else more.set(k[1], (more.get(k[1]) || 0) + e.v); }
  for (const [k, v] of more) seen.get(k).ft += v;
  return [...seen].map(([k, s]) => s.ft === s.base ? s.n : cap(k) + (s.ft ? ` ${s.ft} ft.` : ''));
}
/** Damage reduction, resistances, immunities and spell resistance as the sheet and the exports list them: the best of
    each kind (they don't stack), and no resistance to what the character is immune to. [{ t, txt, v, vs, src }] */
function defenseList(E) {
  const best = new Map(), num = e => e.set != null ? e.set : e.v;
  for (const e of E) {
    if (num(e) == null || !/^(dr|sr|resist|immune|miss)\b/.test(e.t)) continue; const k = e.t + '|' + (e.vs || ''), o = best.get(k);
    if (!o || (e.own && o.e.own ? false : num(e) > o.v)) best.set(k, { e, v: num(e) });
  }
  const own = new Map(); for (const e of E) if (e.own && /^(dr|resist)\b/.test(e.t)) { const k = e.t + '|' + (e.vs || ''); if (best.get(k).e !== e) own.set(k, (own.get(k) || 0) + num(e)); }
  return [...best].map(([k, { e, v }]) => { v += own.get(k) || 0; const what = e.t.split(':')[1] || '';
    return { t: e.t, v, vs: e.vs, src: e.src, txt: e.t === 'dr' ? `DR ${v}${e.vs ? '/' + e.vs : ''}` : e.t === 'sr' ? `SR ${v}` : e.t === 'miss' ? `${v}% miss chance` : /^resist/.test(e.t) ? `Resist ${what} ${v}` : `Immune ${what}` }; })
    .filter(d => !(/^resist:/.test(d.t) && best.has('immune:' + d.t.slice(7) + '|')));
}

/* ----- the choices some powers ask for (cards on the Class tab: CLASS_CHOICES in 66-class-choices.js) ----- */
const DRAGON_TYPES = (() => { let l; return () => l || (l = [...((D.options.bloodline.find(b => /^Draconic/.test(b.n)) || {}).text || '').matchAll(/\n\| (?!Dragon Type)([^|]+) \| ([^|]+) \| ([^|]+) \|/g)]
  .flatMap(([, n, energy, breath]) => energy.replace('*', '').split(' or ').map((e, i, all) => ({ n: n.replace('Soverign', 'Sovereign') + (all.length > 1 ? ` (${lc(e)})` : ''), energy: lc(e), text: `${cap(lc(e))}; breath weapon: ${breath}.` })))); })();
const ELEMENT_TYPES = { Air: ['electricity', 'speed:fly =60'], Earth: ['acid', 'speed:burrow =30'], Fire: ['fire', 'speed +30'], Water: ['cold', 'speed:swim =60'] };
const ENERGY_KINDS = ['Acid', 'Cold', 'Electricity', 'Fire', 'Sonic'];
const sorcPick = id => pickedFor('Sorcerer', id)[0] || '', wizPick = id => pickedFor('Wizard', id)[0] || '';
const dragonEnergy = () => (DRAGON_TYPES().find(d => d.n === sorcPick('dragon')) || {}).energy || '';
const elementNow = () => ELEMENT_TYPES[hasWild('Lifewater') ? 'Water' : sorcPick('element')] || null;
const landNow = () => (E => landSpeed({ armor: null }, E).total)(builtTraits().flatMap(t => parseEffects(t.effect, ''))); // "a swim speed equal to your land speed"

/* ----- the powers ----- */
const resistUp = e => stepped({ 3: resists(e, 5), 9: resists(e, 10) }), genie = e => stepped({ 3: resists(e, 10), 9: resists(e, 20) });
const savesUp = (vs, type = '') => stepped({ 3: `saves ${type} +2 vs ${vs}`, 9: `saves ${type} +4 vs ${vs}` });
const domainElement = e => stepped({ 6: resists(e, 10), 20: immunes(e) });
const inherentUp = a => stepped({ 9: `${a} inherent +2`, 13: `${a} inherent +4`, 17: `${a} inherent +6` });
const physicalDragon = () => /bludgeoning|piercing/.test(dragonEnergy()); // damage reduction of half the resistance, against that damage only
const POWER_FX = {
  domain: {
    'Air': { 'Electricity Resistance': domainElement('electricity') }, 'Earth': { 'Acid Resistance': domainElement('acid') }, 'Fire': { 'Fire Resistance': domainElement('fire') }, 'Water': { 'Cold Resistance': domainElement('cold') },
    'Protection': { '': n => `saves resistance +${plusEvery(1, 5)(n)}` },
    'Travel': { '': 'speed +10' },
    'Void': { 'Guarded Mind': 'saves insight +2 vs mind-affecting effects' },
    'Feather': { 'Eyes of the Hawk': n => `skill:Perception racial +${halfLevel(n)}; init racial +2 when you act in the surprise round` },
    'Revelation': { 'Guided Eyes': 'skill:Perception sacred +4 when finding what is hidden or seeing through a disguise' },
    'Self-Realization': { 'Perfected Form': n => `saves ${/E/.test(C.alignment || '') ? 'profane' : 'sacred'} +${plusEvery(1, 5, 5)(n)} vs polymorph, petrification and transmutation` },
    'Cave': { 'Tremorsense': stepped({ 6: 'sense:tremorsense =30', 12: 'sense:tremorsense =60' }) },
    'Crocodile': { 'Ambush': n => `sneak +${Math.min(3, 1 + Math.floor((n - 6) / 5))}` },
    'Frog': { 'Webfoot': n => `speed:swim =${landNow()}${n >= 12 ? `; speed:climb =${landNow()}` : ''}` },
    'Panther': { "Hunter's Senses": () => seesDark() || seesLow() ? darkvision(30) : 'sense:low-light vision =0', 'Move in Darkness': n => ['skill:Stealth', 'init'].map(t => `${t} +${2 * Math.floor(n / 4)} when in darkness`).join('; ') },
    'Plane of Air': { 'Wind Savant': n => `saves +${halfLevel(n)} vs gases, breath of gas and inhaled poison` },
    'Plane of Fire': { 'Fire Hardened': resists('fire', 5) },
    'Serpent': { 'Venom Immunity': stepped({ 6: immunes('poison of snakes and reptiles'), 12: immunes('poison') }) },
    'Swamp': { 'Reed Hunter': 'sense:blindsense (through fog, vegetation, water) =30' },
  },
  bloodline: {
    'Aberrant': { 'Alien Resistance': n => `sr =${n + 10}`, 'Aberrant Form': `${immunes('critical hits, sneak attacks')}; sense:blindsight =60; dr =5 vs —` },
    'Abyssal': { 'Demon Resistances': fxAll(resistUp('electricity'), savesUp('poison')), 'Strength of the Abyss': inherentUp('Str'), 'Demonic Might': `${immunes('electricity, poison')}; ${resists('acid cold fire', 10)}; sense:telepathy =60` },
    'Accursed': { 'Wretched Endurance': savesUp('charm, cold, fear, fire and sleep'), 'Fearsome Survival': n => `dr =10 vs cold iron; sr =${n + 6}` },
    'Aquatic': { 'Aquatic Adaptation': fxAll(stepped({ 3: 'speed:swim =30', 15: 'speed:swim =60' }), stepped({ 9: 'ac natural +1; resist:cold =5' }), stepped({ 9: 'sense:blindsense (in water) =30', 15: 'sense:blindsense (in water) =60' })), 'Aquatic Telepathy': 'sense:telepathy =100', 'Deep One': 'sense:blindsense =60; dr =10 vs piercing; resist:cold =20' },
    'Arcane': { 'School Power': () => sorcPick('schoolPower') ? `spelldc:${lc(sorcPick('schoolPower'))} +2` : '' },
    'Boreal': { 'Icewalker': resistUp('cold'), 'Child of Ancient Winters': immunes('cold, fatigue, exhaustion, sneak attacks, critical hits') },
    'Celestial': { 'Celestial Resistances': resistUp('acid cold'), 'Ascension': `${immunes('acid, cold, petrification')}; ${resists('electricity fire', 10)}; saves racial +4 vs poison` },
    'Daemon': { 'Daemonic Resistances': fxAll(resistUp('acid'), savesUp('poison and death effects')), 'One with Abaddon': `${immunes('acid, death effects, poison')}; dr =5 vs good or silver; ${resists('cold electricity fire', 10)}` },
    'Deep Earth': { 'Rockseer': fxAll('skill:Perception +2 when noticing unusual stonework', stepped({ 9: 'sense:tremorsense =30' })), 'Earth Glide': () => `speed:burrow =${5 * Math.floor(landNow() / 10)}`, 'Strength of Stone': `dr =10 vs adamantine; ${immunes('petrification, bull rush, drag, grapple, reposition, trip')}` },
    'Destined': { 'Fated': n => ['saves', 'ac'].map(t => `${t} luck +${Math.min(5, 1 + Math.floor((n - 3) / 4))} when surprised or unaware of the attack`).join('; ') },
    'Div': { 'Div Resistances': fxAll(resistUp('fire'), savesUp('poison')), "Hidden Div Lord's Favor": `${immunes('fire, poison')}; ${resists('acid electricity', 10)}; sense:see in darkness =60` },
    'Djinni': { 'Elemental Resistance': genie('electricity'), 'Elemental Movement': 'speed:fly =60' }, 'Efreeti': { 'Elemental Resistance': genie('fire'), 'Elemental Movement': 'speed +30' },
    'Marid': { 'Elemental Resistance': genie('cold'), 'Elemental Movement': 'speed:swim =60' }, 'Shaitan': { 'Elemental Resistance': genie('acid'), 'Elemental Movement': 'speed:burrow =30' },
    'Draconic': {
      'Dragon Resistances': fxAll(n => !dragonEnergy() ? '' : physicalDragon() ? `resist:${dragonEnergy()} damage =${n >= 9 ? 5 : 2}` : resistUp(dragonEnergy())(n), stepped({ 3: 'ac natural +1', 9: 'ac natural +2', 15: 'ac natural +4' })), 'Wings': n => `speed:fly =${n >= 15 && levelsIn('Dragon Disciple', C.level) >= 9 ? 90 : 60}`,
      'Power of Wyrms': () => `${immunes('paralysis, sleep' + (dragonEnergy() ? ', ' + dragonEnergy() + (physicalDragon() ? ' damage' : '') : ''))}; sense:blindsense =60` },
    'Dreamspun': { 'Combat Precognition': n => `init insight +${1 + Math.floor((n - 3) / 4)}` },
    'Ectoplasm': { 'Ectoplasmic Body': `${immunes('critical hits, sneak attacks')}; dr =5 vs slashing` },
    'Elemental': { 'Elemental Resistance': n => elementNow() ? genie(elementNow()[0])(n) : '', 'Elemental Movement': () => elementNow() ? elementNow()[1] : '', 'Elemental Body': () => immunes('critical hits, sneak attacks' + (elementNow() ? ', ' + elementNow()[0] : '')) },
    'Fey': { 'Soul of the Fey': 'immune:poison =1; dr =10 vs cold iron' },
    'Ghoul': { 'Leathery Skin': fxAll(resistUp('cold'), stepped({ 3: 'ac natural +1', 9: 'ac natural +2', 15: 'ac natural +4' })), 'Earth Crawler': 'speed:burrow =30', 'Ghoulish Aspect': `${immunes('cold, nonlethal damage, paralysis, sleep')}; dr =5 vs —` },
    'Hidden Tarot': { 'See It Coming': n => sorcPick('luckSave') ? `${{ Fortitude: 'fort', Reflex: 'ref', Will: 'will' }[sorcPick('luckSave')]} luck +${Math.min(5, 1 + Math.floor((n - 3) / 4))}` : '', 'Kin to the Old Tales': `dr =10 vs cold iron; ${immunes('curses, paralysis, sleep')}` },
    'Imperious': { 'Immortal Legend': immunes('death effects, energy drain') },
    'Impossible': { 'Relativity': () => `speed:climb =${landNow()}`, 'Living Paradox': immunes('disease, poison') },
    'Infernal': { 'Infernal Resistances': fxAll(resistUp('fire'), savesUp('poison')), 'On Dark Wings': 'speed:fly =60', 'Power of the Pit': `${immunes('fire, poison')}; ${resists('acid cold', 10)}; sense:see in darkness =60` },
    'Kobold Sorcerer': { 'Trap Sense': n => (v => `skill:Perception +${Math.min(5, v + 1)} when noticing traps; ref +${v} vs traps; ac dodge +${v} vs traps`)(Math.min(5, 1 + Math.floor((n - 3) / 4))), 'Earth Glide': () => `speed:burrow =${landNow()}`, 'Nimble Walker': 'ref racial +5; skill:Acrobatics racial +5 when moving through a threatened area or a creature' },
    'Maestro': { 'Grand Maestro': immunes('sonic, language-dependent spells') },
    'Martyred': { 'Eternal Martyr': immunes('death effects') },
    'Naga': { 'Naga Resistances': savesUp('mind-affecting effects and poison'), 'Power of the Naga': immunes('charm, mind reading, poison') },
    'Nanite': { 'Living Swarm': `${immunes('bleed, disease, poison')}; dr =5 vs —` },
    'Oni': { 'Hedonistic Master': n => `sr =${n + 6}` },
    'Orc': { '': () => seesDark() ? 'sense:darkvision +30' : 'sense:darkvision =60', 'Fearless': stepped({ 3: 'saves +4 vs fear; ac natural +1', 9: 'immune:fear =1; ac natural +2' }), 'Strength of the Beast': inherentUp('Str'), 'Warlord Reborn': 'immune:fire =1; dr =5 vs —' },
    'Pestilence': { 'Accustomed to Awfulness': stepped({ 3: 'immune:sickened =1; saves +4 vs nausea and disease', 9: `${immunes('sickened, nauseated')}; saves +4 vs nausea and disease` }), 'Shroud of Vermin': stepped({ 9: 'ac natural +1 stacks', 11: 'ac natural +2 stacks', 17: 'ac natural +3 stacks' }) },
    'Phoenix': { 'Vermilion Wings': 'speed:fly =60' },
    'Possessed': { 'Sight Unseen': fxAll(() => darkvision(30), stepped({ 9: 'sense:lifesense =30' })), 'Dual Spirit': immunes('mind-affecting effects') },
    'Protean': { 'Protean Resistances': fxAll(resistUp('acid'), savesUp('polymorph, petrification and transmutation')), 'Avatar of Chaos': immunes('acid, petrification, polymorph') },
    'Psychic': { 'Mental Resistance': savesUp('mind-affecting effects') },
    'Rakshasa': { 'Outsider': 'dr =10 vs piercing' },
    'Salamander': { 'Reforged Flesh': 'immune:fire =1; dr =10 vs adamantine and magic' },
    'Scorpion': { 'Sandwalker': 'speed:burrow =30; sense:tremorsense =60' },
    'Serpentine': { 'Snakeskin': n => (v => `ac natural +${v}; saves racial +${v + 1} vs poison; skill:Escape Artist +${v + 1}`)(n >= 17 ? 3 : n >= 13 ? 2 : 1), 'Scaled Soul': immunes('poison, paralysis') },
    'Shadow': { 'Nighteye': n => darkvision(n >= 9 ? 60 : 30) },
    'Shapechanger': { 'Superior Transformation': immunes('polymorph (unless willing)'), 'Amorphous Anatomy': `${immunes('critical hits, sneak attacks')}; sense:blindsight =60; dr =5 vs —` },
    'Solar': { 'Sunsight': () => 'immune:dazzled =1; ' + (seesLow() ? 'saves +4 vs blindness' : 'sense:low-light vision =0'), 'Friend of Fire': stepped({ 3: resists('fire', 10), 9: resists('fire', 20), 20: immunes('fire') }) },
    'Starsoul': { 'Voidwalker': `sense:low-light vision =0; ${resists('cold fire', 5)}`, 'Starborn': `${immunes('cold, blindness')}; sense:see in darkness =0` },
    'Stormborn': { 'Stormchild': fxAll(resists('electricity sonic', 5), stepped({ 9: 'sense:blindsense (through fog, mist, weather) =60' })), 'Storm Lord': `${immunes('deafness, stunning, wind effects')}; sense:blindsight (through fog, mist, weather) =120` },
    'Undead': { "Death's Gift": stepped({ 3: resists('cold', 5) + '; resist:nonlethal damage =5', 9: resists('cold', 10) + '; resist:nonlethal damage =10' }), 'One of Us': `${immunes('cold, nonlethal damage, paralysis, sleep')}; dr =5 vs —; saves morale +4 vs spells of the undead` },
    'Unicorn': { 'Pure of Mind': stepped({ 3: 'saves +2 vs charm; saves +4 vs evil spells', 9: 'saves +4 vs charm; saves +6 vs evil spells' }), 'Blessing': immunes('poison, charm, evil spells and weapons') },
    'Verdant': { 'Photosynthesis': savesUp('poison and sleep', 'racial'), 'Shepherd of the Trees': `ac natural +4; ${immunes('paralysis, poison, polymorph, sleep, stunning')}; sense:tremorsense =30` },
  },
  wildblooded: {
    'Sage': { '': skillsFx('Knowledge (arcana), Spellcraft', '+2') }, 'Empyreal': { '': skillsFx('Heal, Knowledge (religion)', '+2') },
    'Pit-Touched': { 'Tough as Hell': inherentUp('Con') },
  },
  school: {
    'Abjuration': { 'Resistance': n => !wizPick('energy') ? '' : n >= 20 ? immunes(lc(wizPick('energy'))) : resists(lc(wizPick('energy')), n >= 11 ? 10 : 5) },
    'Aether (Elemental School)': { 'Aether Supremacy': n => `skill:Sleight of Hand enhancement +${plusEvery(2, 5)(n)}`, 'Receptive Vibrations': n => `skill:Perception +${halfLevel(n)} when avoiding surprise` },
    'Air (Elemental School)': { 'Air Supremacy': n => `skill:Fly enhancement +${plusEvery(2, 5)(n)}` },
    'Deception': { 'Deceptive Flourish': n => skillsFx('Bluff, Disguise', `enhancement +${plusEvery(2, 5, 6)(n)}`) },
    'Divination': { 'Forewarned': n => `init +${halfLevel(n)}` },
    'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder': { 'Planar Knowledge': 'skill:Knowledge (planes) +3' },
    'Earth (Elemental School)': { 'Earth Supremacy': n => `cmd enhancement +${plusEvery(2, 5)(n)} vs bull rush, drag, overrun, reposition and trip (standing on the ground); attack insight +1 when you and your melee foe touch the ground; damage insight +1 when you and your melee foe touch the ground` },
    'Enchantment': { 'Enchanting Smile': n => skillsFx('Bluff, Diplomacy, Intimidate', `enhancement +${plusEvery(2, 5, 6)(n)}`) },
    'Fire (Elemental School)': { 'Fire Supremacy': stepped({ 1: resists('fire', 5), 10: resists('fire', 10), 20: immunes('fire') }) },
    'Transmutation': { 'Physical Enhancement': n => pickedFor('Wizard', 'ability', n).map(a => `${a} enhancement +${plusEvery(1, 5, 5)(n)}`).join('; ') },
    'Void (Elemental School)': { 'Void Awareness': n => `saves insight +${plusEvery(2, 5)(n)} vs spells and spell-like abilities` },
    'Water (Elemental School)': { 'Water Supremacy': n => `skill:Swim enhancement +${plusEvery(2, 5)(n)}${n >= 10 ? `; speed:swim =${landNow()}` : ''}` },
    'Wood (Elemental School)': { 'Flexible Enhancement': n => pickedFor('Wizard', 'ability', n).map(a => `${a} enhancement +${plusEvery(1, 5, 5)(n)}`).join('; ') },
  },
};
const undeadFeat = () => C.channel === 'negative' ? 'Command Undead' : 'Turn Undead';
const isMetaOrCraft = { txt: 'metamagic or item creation feat', ok: f => (f.ft || []).some(t => /metamagic|item creation/i.test(t)) };
const POWER_FEATS = [
  ['domain', 'Darkness', '', 1, 'Blind-Fight'], ['domain', 'Rune', '', 1, 'Scribe Scroll'], ['domain', 'Nobility', 'Leadership', 8, 'Leadership'], ['domain', 'Hidden Tragedy Goddess', 'Romance Beyond Death', 1, undeadFeat],
  ['domain', 'Legend', '', 1, 'Marked for Glory'], ['domain', 'Wolf', '', 1, 'Improved Trip'],
  ['bloodline', 'Salamander', 'Forge and Fire', 3, 'Craft Magic Arms and Armor'], ['bloodline', 'Impossible', 'Spontaneous Generation', 3, 'Craft Wondrous Item'],
  ['school', 'Counterspell', 'Counterspell Mastery', 6, 'Improved Counterspell'], ['school', 'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder', 'Imp Familiar', 7, 'Improved Familiar'],
  ['school', 'Necromancy', 'Power over Undead', 1, () => wizPick('undead') || null], ['school', 'Hidden Capital City: Hidden Arcane Academy Crafter', 'Metacharge', 3, isMetaOrCraft],
];

/* ----- which powers an option has ----- */
const optBare = n => String(n).replace(/ (Domain|Subdomain|Bloodline|School)$/, '');
const plainName = s => lc(s).replace('venemous', 'venomous').replace(/[’‘]/g, "'").replace(/s\b/g, '');
/** The parent's power is one this option's text replaces ("...replaces the calming touch power of the Community domain"). */
const replacedIn = text => { const said = plainName(text.split(/(?<=\.)\s|\n/).filter(s => /replac/i.test(s)).join(' ')); return name => said.includes(plainName(name)); };
const introLost = (rec, parent) => /base speed increase/.test(rec.text) && /^Travel/.test(parent.n);
/** The powers of an option at every level: its parent's that it keeps, then its own. [{ n, kind, lvl, text, uses, opt }], opt = the option it comes from. */
function optionPowers(rec, parent, M) {
  const own = powersIn(rec.text, M).map(p => ({ ...p, opt: rec })); if (!parent) return own;
  const all = optionPowers(parent, null, M), gone = replacedIn(rec.text); let kept = all.filter(p => !gone(p.n));
  // the book spells the name of the replaced power differently: the one of the same tier goes
  if (kept.length === all.length && / Subdomain$/.test(rec.n) && !introLost(rec, parent)) kept = all.filter(p => !own.some(o => o.lvl > 1 === p.lvl > 1));
  // a focused school's power without a level of its own comes when the power it replaces would have ("In Accordance with the Prophecy": 8th)
  const lost = all.filter(p => !kept.includes(p)); if (/ School$/.test(rec.n) && lost.length === own.length) own.forEach((o, i) => { o.lvl = Math.max(o.lvl, lost[i].lvl); });
  return [...kept, ...own].sort((a, b) => a.lvl - b.lvl);
}
const parentRec = (kind, rec) => !rec.parent ? null : kind === 'domain' ? domainRec(rec.parent) : (D.options[kind] || []).find(x => x.n === rec.parent) || null;
/** Every domain, bloodline and school held, with the powers it gives at that class level: [{ cls, n, kind, opts, powers }]. */
function grantedPowers() {
  const out = [], add = (cls, n, kind, rec) => { const par = parentRec(kind, rec); out.push({ cls, n, kind, opts: par && !introLost(rec, par) ? [par, rec] : [rec], powers: optionPowers(rec, par, null).filter(p => p.lvl <= n) }); };
  for (const [cls] of heldClasses()) {
    const n = cls === 'Sorcerer' ? bloodLevel(levelsIn(cls) + gearLevels('bloodline')) : levelsIn(cls);
    if (cls === 'Sorcerer') { const lines = bloodlines(); if (lines.length) out.push({ cls, n, kind: 'bloodline', opts: arcanaLost() ? [] : [...(wildRec() && /^(Sage|Empyreal|Sylvan)$/.test(wildRec().n) ? [] : lines.map(b => b.rec)), wildRec()].filter(Boolean), powers: bloodPowers(n, null) }); }
    else if (cls === 'Dragon Disciple') { if (!levelsIn('Sorcerer') && !levelsIn('Bloodrager')) { const r = optFind('bloodline', 'Draconic Bloodline'); out.push({ cls, n, kind: 'bloodline', opts: [], powers: optionPowers(r, null, null).filter(p => powerReached(p, n)) }); } } // the powers of the draconic bloodline, by its own level
    else if (cls === 'Wizard') { const sc = schoolPowersGone() ? null : optFind('school', C.school); if (sc) add(cls, n, 'school', sc); }
    else for (const d of cls === 'Cleric' || cls === 'Druid' ? domainsOf(cls) : pickedFor(cls, 'domain').map(domainRec).filter(Boolean)) add(cls, n, 'domain', d);
  }
  return out;
}
const fxKind = (g, rec) => g.kind === 'bloodline' && D.options.wildblooded.includes(rec) ? 'wildblooded' : g.kind;
/** [{ fx or feat, src }] of what the character's powers always do. */
function grantedRows(pick) {
  const out = [];
  for (const g of grantedPowers()) {
    for (const rec of g.opts) out.push(...pick(fxKind(g, rec), optBare(rec.n), '', g, rec));
    for (const p of g.powers) out.push(...pick(fxKind(g, p.opt), optBare(p.opt.n), p.n, g, p.opt));
  }
  return out;
}
/** Their effects: collectEffects (30-calc.js) adds them. An inherent bonus counts only above the tomes' (they don't stack). */
function grantedEffects() {
  const out = grantedRows((kind, opt, name, g) => {
    const rows = (POWER_FX[kind] || {})[opt] || {}, key = Object.keys(rows).find(k => plainName(k) === plainName(name)); if (key === undefined) return [];
    const fx = rows[key]; return parseEffects(typeof fx === 'function' ? fx(g.n) : fx, `${opt.replace(/ \(Elemental School\)/, '')} ${{ domain: 'domain', wildblooded: 'bloodline' }[kind] || kind}${key ? ': ' + lc(key) : ''}`);
  });
  for (const e of out) if (e.type === 'inherent' && ABIL.includes(e.t)) e.v = Math.max(0, e.v - inherentBonus(e.t));
  return out;
}
/** Their bonus feats, as slots for featSlots(). */
function grantedFeatSlots() {
  return grantedRows((kind, opt, name, g) => POWER_FEATS.filter(r => r[0] === kind && r[1] === opt && plainName(r[2]) === plainName(name) && g.n >= r[3]).map(r => {
    const f = typeof r[4] === 'function' ? r[4]() : r[4], slot = { key: 'gp' + lc(opt).replace(/\W+/g, '').slice(0, 12) + r[3], lvl: charLevelOf(g.cls, r[3]), why: `${opt} ${kind}${r[2] ? ': ' + lc(r[2]) : ''}` };
    return f && f.ok ? { ...slot, allow: f } : { ...slot, fixed: f || undefined, allow: f ? undefined : ALLOW.list(['Command Undead', 'Turn Undead'], 'Command Undead or Turn Undead') };
  }));
}
