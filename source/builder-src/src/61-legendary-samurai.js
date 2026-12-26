/* ---------- legendary samurai (THIRD-PARTY: Legendary Games, 2018) ----------
   The class record, archetypes, techniques, kiai arts and feats are in third-party/legendary-samurai.json; this module has
   the rules that need code. The rest of the class is rows in the shared tables, all found by its name: proficiency
   (13-prof-archetypes.js), spells (14-casting-archetypes.js), AC (32-class-bonuses.js), bonus feats (33-archetype-bonuses.js),
   unarmed damage (33-class-attacks.js), mount (36-archetype-bonds.js), eidolon (75-pet-calc.js), kits, tactics, quick picks.
   Its "alternate class features" are archetypes named "Alternate feature: ...", so replacing and conflicts work as usual. */
const LS = 'Legendary Samurai';
const lsAlt = n => hasArch('Alternate feature: ' + n);
/** The ability its features use: Charisma, or what Scholarly Samurai or Wizened Samurai puts in its place. */
const lsAbil = () => featsStored('Scholarly Samurai').length ? 'Int' : featsStored('Wizened Samurai').length ? 'Wis' : 'Cha';
/** What a favored class bonus of the class adds up to, and the class level that completed each whole step. */
const lsFcb = re => { const p = fcbPicks().find(x => x.cls === LS && re.test(x.text)); return p ? Math.floor((fcbTotal(p.text, p.n) || { v: 0 }).v) : 0; };
const lsFcbLevels = (re, each) => { const p = fcbPicks().find(x => x.cls === LS && re.test(x.text)); return p ? p.levels.filter((l, i) => (i + 1) % each === 0).map(l => levelsIn(LS, l)) : []; };
const lsEvery = (first, each) => n => everyLevel(first, each, n);

/* ----- the lists its picks come from ----- */
// Warrior's grace: the vigilante social talents the class text names
const LS_SOCIAL = "Celebrity Discount, Celebrity Perks, Feign Innocence, Friend of a Friend, Gauge Talent, Gist of It, Gossip Collector, Instant Recognition, Keep 'Em Talking, Loyal Aid, Safe House, Social Grace, Show Off, Triumphant Return, Well-Known Expert".split(', ');
const LS_NO_TEXT = 'Allowed by the class text. Its own rules are not in the reference files: look up this vigilante social talent before you use it.';
const lsSocial = () => LS_SOCIAL.map(n => (COPT.get('vigilante-talents') || []).find(r => r.social && coptKey(r.n) === lc(n)) || { n, text: LS_NO_TEXT });
const lsRogueTalents = () => (D.options['talent:Rogue'] || []).filter(r => lsAlt('Sneak Attack') || !/sneak attack/i.test(r.text || ''));
const lsIsCut = n => /\bCut\b/.test(n);
// archetypes whose text says "cannot learn cut techniques"
const LS_NO_CUTS = ['Gunblade Duelist', 'Oni Warrior', 'Yumi Sniper'];
const lsTechniqueFits = r => (!r.arch || hasArch(r.arch)) && !(lsIsCut(r.n) && LS_NO_CUTS.some(hasArch));
const lsSlashers = () => D.equipment.filter(e => isMelee(e, 'One-Handed') && /\bS\b/.test(e.type || ''));
const lsWeapons = () => D.equipment.filter(e => /^weapons-/.test(e.g || '') && e.cat && !/ammun/i.test(e.cat));
const lsPicks = id => Object.entries(((C.choices || {})[LS] || {})[id] || {}).filter(([, v]) => v).map(([k, v]) => ({ k: parseInt(k, 10), v }));
/** Utility wild talents of the element picked; those tied to one blast are out, since the class gives no blasts. */
const lsWildFits = r => { const el = (lsPicks('element')[0] || {}).v; return /utility/.test(r.ty || '') && !/^basic /i.test(r.n) && (!r.bl || /^any\b/.test(r.bl)) && (!el || r.el.includes('universal') || r.el.includes(lc(el))); };
const LS_CANTRIPS = { Ranger: ['cleric', 'oracle'], Bloodrager: ['wizard', 'sorcerer'] };
const lsCantrips = () => { const lists = LS_CANTRIPS[(lsPicks('magic')[0] || {}).v] || []; return D.spells.filter(s => lists.some(l => (s.lv || {})[l] === 0)); };
const lsMindSkills = () => lsAbil() === 'Cha' ? [] : D.skills.filter(s => s.a === lsAbil()).map(s => ({ n: s.n, text: `+2 on ${s.n}.`, fx: `skill:${s.n} untyped +2` }));

/** The technique a followed build path takes with this pick: the nth one named on that level's line. The technique in
    "Iaijutsu Expert (Nightmare Slash)" is one the character has already. */
function lsPlannedTechnique(part, s) {
  const fp = focusPath(), line = ((fp && fp.bp && fp.bp.levels) || []).find(l => +l.lvl === s.k); if (!line) return null;
  const recs = COPT.get('legendary-samurai-techniques') || [], named = namesInOrder(line.text.replace(/Iaijutsu Expert \([^)]*\)/g, ''), recs.map(r => planName(r.n)));
  const rec = recs.find(r => planName(r.n) === named[(+String(s.key).split('_')[1] || 1) - 1]);
  return rec && !lsPicks('tech').some(p => planName(p.v) === planName(rec.n)) ? rec.n : null;
}

/* The rows of the class choices card (fields: 66-class-choices.js) */
const LS_CHOICES = [
  { id: 'tech', repl: 'iaijutsu technique', grp: 'legendary-samurai-techniques', fit: lsTechniqueFits, plan: lsPlannedTechnique, exact: true, label: 'Iaijutsu technique',
    at: () => [...lsEvery(1, 4)(20).filter(k => k <= 17), ...featsStored('Extra Iaijutsu Technique').map(f => Math.max(1, levelsIn(LS, f.lvl))), ...lsFcbLevels(/iaijutsu technique/, 6)] },
  { id: 'grace', repl: "warrior's grace", label: "Warrior's grace: social talent", at: () => [...lsEvery(2, 4)(18), ...lsFcbLevels(/social talent/, 5)], given: k => ['Renown', ...(k >= 8 ? ['Great Renown'] : []), ...(k >= 14 ? ['Incredible Renown'] : [])],
    from: () => [...lsSocial(), ...(hasArch('Ronin') ? lsRogueTalents() : [])], info: () => hasArch('Ronin') ? 'A ronin may take a rogue talent here instead.' : '' },
  { id: 'mind', at: 1, hide: () => lsAbil() === 'Cha', from: lsMindSkills, label: 'Scholarly or Wizened Samurai: skill (+2)' },
  { id: 'rogue', arch: 'Alternate feature: Rogue Talents', at: lsEvery(2, 4), from: lsRogueTalents, label: 'Rogue talent' },
  { id: 'aspect', arch: 'Alternate feature: Shifter Aspects', at: lsEvery(2, 4), grp: 'shifter-aspects', label: 'Shifter aspect', info: () => 'Lasts until you end it.' },
  { id: 'element', arch: 'Alternate feature: Elemental Focus', at: 3, grp: 'kineticist-elements', fit: isElement, label: 'Elemental focus' },
  { id: 'wild', arch: 'Alternate feature: Elemental Focus', at: lsEvery(3, 4), grp: 'kineticist-talents', fit: lsWildFits, label: 'Utility wild talent', info: () => 'Pay its burn with spirit.' },
  { id: 'magic', arch: 'Alternate feature: Spellcasting', at: 3, opts: [['Ranger', 'Orisons (cleric), then ranger spells'], ['Bloodrager', 'Cantrips (wizard), then bloodrager spells']], label: 'Spellcasting: kind of magic' },
  { id: 'cantrip', arch: 'Alternate feature: Spellcasting', at: 3, num: 3, hide: () => !lsPicks('magic').length, under: { id: 'magic' }, from: lsCantrips, label: 'Orison or cantrip', info: () => 'At will.' },
  { id: 'fe', arch: 'Alternate feature: Favored Enemy', at: [1, 5, 10, 15, 20], from: () => (CLS('Ranger').enemies || []).map(n => ({ n })), label: 'Favored enemy' },
  { id: 'feInc', arch: 'Alternate feature: Favored Enemy', at: [5, 10, 15, 20], optional: true, from: s => lsPicks('fe').filter(p => !s || p.k <= s.k).map(p => ({ n: p.v })), label: 'Favored enemy: +2 more against', info: (R, n, v) => v ? '' : 'Blank: your first favored enemy.' },
  { id: 'weapon', arch: 'Alternate feature: Weapon Training', at: 1, from: lsSlashers, label: 'Weapon training: weapon', info: () => 'Weapon Focus at 1st level, Weapon Specialization at 2nd, more attack and damage from 5th.' },
  { id: 'exotic', arch: 'Alternate feature: Weapon Proficiencies', at: 1, num: 3, from: () => D.equipment.filter(e => e.g === 'weapons-exotic' && e.cat && !/ammun/i.test(e.cat)), label: 'Exotic weapon proficiency' },
  { id: 'blade', arch: 'Soul Blade', at: 1, from: lsWeapons, label: 'Spirit weapon', info: (R, n) => `Counts as masterwork${n >= 3 ? `; +${lsSoulBlade(n).enh} enhancement while it stores 1 spirit (counted on the Attacks table)` : ''}.` },
  { id: 'rage', arch: 'Oni Warrior', at: 1, grp: 'barbarian-rage-powers', label: 'Rage power' },
];

/* ----- numbers ----- */
const LS_SPIRIT_BLADE = [[0, 9, 6, 3], [1, 10, 7, 5], [2, 12, 8, 8], [2, 13, 9, 10], [3, 14, 10, 12], [3, 15, 11, 14], [4, 16, 12, 16], [4, 17, 13, 18], [5, 18, 14, 22], [5, 19, 15, 24]]; // every two levels: enhancement, Int, Wis and Cha, ego
const lsSoulBlade = n => { const [enh, int, wis, ego] = LS_SPIRIT_BLADE[Math.min(9, Math.floor((n - 1) / 2))]; return { enh, int, wis, ego, strike: Math.min(5, 1 + Math.floor((n - 1) / 4)) }; };
/** Favored enemies with their bonus: [{ v, bonus }]. */
function lsEnemies(n) {
  const fe = lsPicks('fe').filter(p => p.k <= n), inc = lsPicks('feInc'), first = (fe[0] || {}).v;
  const to = [5, 10, 15, 20].filter(k => k <= n).map(k => (inc.find(p => p.k === k) || {}).v || first);
  return fe.map(p => ({ v: p.v, bonus: 2 + 2 * to.filter(v => v === p.v).length }));
}
/** Every number of the class at class level n; 0 or null = it doesn't have that feature. */
function legendarySamurai(M, n) {
  const abil = lsAbil(), m = M[abil], pos = Math.max(1, m), has = (f, at) => n >= at && !replacedBy(f), ronin = hasArch('Ronin');
  const bannerUp = Math.floor((n - 4) / 5) + lsFcb(/banner/), challenge = has('challenge', 1) && !ronin;
  return {
    n, abil, m, spirit: pos, start: n >= 12 ? 3 : n >= 3 ? 2 : 1, dc: 10 + Math.floor(n / 2) + m,
    strike: has('iaijutsu strike', 1), tech: has('iaijutsu technique', 1), kiai: has('kiai arts', 3), resolve: has('resolve', 2),
    challenge: challenge ? (hasArch('Yojimbo') ? Math.max(1, Math.floor(n / 2)) : n) + lsFcb(/challenge/) : 0,
    banner: has('banner', 4) ? { fear: 2 + bannerUp, charge: 1 + bannerUp } : null, block: has('sheathe block', 4) ? Math.floor(n / 4) + 1 : 0,
    vital: has('advanced blade', 6) ? (n >= 16 ? 4 : n >= 11 ? 3 : 2) : 0,
    confirm: Math.min(5, lsFcb(/critical hit confirmation/)),
    studied: lsAlt('Studied Target') ? 1 + Math.floor(n / 5) : 0, training: lsAlt('Weapon Training') && n >= 5 ? 1 + Math.floor((n - 5) / 4) : 0, enemies: lsAlt('Favored Enemy') ? lsEnemies(n) : [],
    sneak: lsAlt('Sneak Attack') ? 1 + Math.floor((n - 1) / 4) : 0, perform: lsAlt('Bardic Performance') && n >= 2 ? Math.max(0, 4 + m + 2 * (n - 1)) : 0,
    rage: hasArch('Oni Warrior') ? Math.max(0, rageRounds(n, M)) : 0, guard: hasArch('Yojimbo') && n >= 4 ? { temp: n + m, dr: n >= 9 ? Math.floor(n / 2) : 0 } : null,
    blade: hasArch('Soul Blade') ? lsSoulBlade(n) : null,
  };
}
/** The kiai arts it has at class level n. A steed lord's mount takes the place of every "Duty's Call". */
const lsKiaiArts = n => n < 3 || replacedBy('kiai arts') ? [] : (COPT.get('legendary-samurai-kiai-arts') || []).filter(r => r.min <= n && !replacedBy(r.n));

/* ----- attacks ----- */
const LS_CANE = 'Sword cane pistol';
/** Whether an iaijutsu strike can be made with this weapon: one-handed slashing, unless an archetype or alternate feature says otherwise. */
function lsStrikes(w, base) {
  if (!w) return false; const t = w.type || '', melee = isMelee(w, 'Light', 'One-Handed', 'Two-Handed');
  if (hasArch('Gunblade Duelist') && sameWeapon(LS_CANE, base)) return true;
  if (hasArch('Oni Warrior') && melee && /\bB\b/.test(t)) return true;
  if (hasArch('Yumi Sniper') && (w.cat === 'Ranged' || W_IS.firearm(w))) return true;
  return lsAlt("Skirmisher's Strike") ? melee && /\b[SP]\b/.test(t) : isMelee(w, 'One-Handed') && /\bS\b/.test(t);
}
/** One "Iaijutsu strike" row for each weapon on the Attacks table that can make it (and a master striker's fists). */
function lsStrikeRows(L, own, M) {
  if (!L.strike) return [];
  const how = [L.challenge && `+${L.challenge} damage against the foe you challenge`, L.tech && `one technique (DC ${L.dc})${L.n >= 10 && !replacedBy('iaijutsu mastery') ? ', plus a cut with a slash' : ''}`, L.confirm && `+${L.confirm} to confirm criticals`,
    L.vital && `with Vital Strike roll the weapon's dice ${L.vital} times`, '1 spirit: roll the attack twice'].filter(Boolean).join('; ');
  const start = lsAlt("Skirmisher's Strike") ? 'Move 10 ft. first, then one attack' : 'One attack (standard action)', noted = `${start}: ${how}.`;
  const rows = C.attacks.filter(a => a.hand !== 'off').flatMap(a => {
    const name = a.weapon || a.name || '', { w, base, enh } = weaponOf(a.base || name); if (!lsStrikes(w, base)) return [];
    const cane = sameWeapon(LS_CANE, base), twoHands = isMelee(w, 'One-Handed') || cane ? !lsAlt("Samurai's Finesse") : a.hand === 'two' && !(w.cat === 'Two-Handed' && lsAlt("Samurai's Finesse"));
    const auto = autoAbils(a, cane ? weaponOf('Sword cane').w : w, cane ? 'Sword cane' : base, M); // a row left on "auto": Dexterity where a feat allows it
    return [Object.assign({}, a, { abil: a.abil || auto.abil, dmgAbil: a.dmgAbil || auto.dmgAbil, dmgCap: a.dmgAbil ? null : auto.cap, cls: LS, weapon: `Iaijutsu strike: ${name}`, base: cane ? 'Sword cane' : a.base || name, ownCrit: !!a.crit, single: true, hand: twoHands ? 'two' : 'one', note: noted }, cane ? { enh: a.enh || enh || '', dmg: '', crit: '', prof: true } : {})];
  });
  return own ? [...rows, Object.assign({}, own, { weapon: 'Iaijutsu strike: unarmed', single: true, hand: lsAlt("Samurai's Finesse") ? 'one' : 'two', note: noted })] : rows;
}

/** What the class card and the sheet list: [[label, value, details]]. */
function lsFacts(L) {
  const ab = L.abil; return [
    ['Spirit', `up to ${L.spirit}`, `+${L.start} when you roll initiative${L.challenge ? ', and 1 more that only pays for a challenge' : ''}; +1 a round for damage with an iaijutsu strike, +1 a round when a foe damages you. Lost after 1 minute out of combat. Maximum: ${ab} modifier.`],
    L.challenge && ['Challenge', `+${L.challenge} damage`, `1 spirit, swift action, on melee attacks against one foe. −2 AC against everyone else.${hasArch('Yojimbo') ? ` An ally within 60 ft. gets +${Math.max(0, L.m)} dodge AC against that foe.` : ''}`],
    L.tech && ['Technique DC', L.dc, `10 + half your level + ${ab}. One technique on each iaijutsu strike.${hasFeat('Iaijutsu Expert') ? ' Iaijutsu Expert: +2 for the technique you chose, +1 for the others.' : ''}`],
    L.resolve && ['Resolve', '1 spirit', [!hasArch('Ronin') && `standard action: end fatigued, shaken or sickened${L.n >= 8 ? ', exhausted, frightened, nauseated or staggered' : ''}`, 'immediate: roll a Fortitude or Will save twice', !hasArch('Steed Lord') && 'immediate: stay up below 0 hit points', L.n >= 9 && 'immediate: turn a confirmed critical into a normal hit', L.n >= 17 && 'all your spirit (2 or more): survive a killing blow at −1'].filter(Boolean).join('; ') + '.'],
    L.banner && ['Banner', `+${L.banner.fear} / +${L.banner.charge}`, `allies within 60 ft.: saves against fear / attack rolls on a charge${L.n >= 10 ? '. Also +2 on saves against charm and compulsion' : ''}.`],
    L.block && ['Sheathe block', `+${L.block} AC`, 'shield bonus against melee attacks after an iaijutsu strike, with a free hand, until your next turn (not counted in your AC).'],
    L.n >= 5 && !replacedBy('dragon defense') && ['Dragon defense', '', 'free action: the next attack targets your touch AC and you take −10 on Reflex saves, but the next damage gives 2 spirit and an Intimidate check to demoralize the attacker.'],
    L.studied && ['Studied target', `+${L.studied}`, `move action${L.n >= 7 ? ' or swift action' : ''}: attack, damage and skill checks against ${L.studied} foe${L.studied > 1 ? 's' : ''} at a time, and +${L.studied} to your technique DC.`],
    L.enemies.length && ['Favored enemies', L.enemies.map(e => `${esc(e.v)} +${e.bonus}`).join(', '), 'attack, damage, Bluff, Knowledge, Perception, Sense Motive and Survival.'],
    L.perform && ['Bardic performance', `${L.perform} rounds/day`, 'as a bard of your level, without inspire courage, inspire greatness, inspire heroics and deadly performance.'],
    L.rage && ['Rage', `${L.rage} rounds/day`, `as a barbarian of your level.${L.n >= 6 ? ` While raging: gore 1d8${L.n >= 11 ? ` (18–20), resistance ${L.n} to one energy` : ''}, and with an iaijutsu strike ${L.n >= 16 ? 'two extra gores (swift action)' : 'an extra gore (free action)'} at −2.` : ''}${L.n >= 4 ? ' Bludgeoning melee weapons can threaten on 19–20 with a ×2 multiplier.' : ''}`],
    L.guard && ["Guardian's toughness", `${L.guard.temp} temporary hp`, `with each bonded challenge${L.guard.dr ? `, and DR ${L.guard.dr}/adamantine while it lasts` : ''}.`],
    L.blade && ['Spirit weapon', `Int ${L.blade.int}, Wis and Cha ${L.blade.wis}, ego ${L.blade.ego}`, `1 spirit, free action: +${L.blade.strike} attack and damage with it for 1 minute.${L.n >= 3 ? ` Stores ${L.n >= 11 ? 2 : 1} spirit for 24 hours (+${L.blade.enh} enhancement while it does).` : ''}`],
    hasArch('Samurai Spherelord') && ['Spell points', Math.max(0, L.n + Math.max(1, L.m)), 'low caster (Spheres of Power).'],
    L.n >= 20 && !replacedBy('last stand') && ['Last stand', '1 spirit', 'move action: minimum damage from everything for a round; 1 more spirit extends it.'],
  ].filter(Boolean);
}

CLASS_RULES[LS] = {
  key: 'Str',
  effects(n) { return lsAlt('Sneak Attack') ? [{ t: 'sneak', v: 1 + Math.floor((n - 1) / 4), src: `${LS}: sneak attack` }] : []; },
  calc(R, M, n) { R.legendary = legendarySamurai(M, n); },
  featSlots(n) {
    const out = [], give = (k, feat, why) => { if (n >= k) out.push({ key: 'ls' + lc(why).replace(/\W/g, '') + k, lvl: charLevelOf(LS, k), why: `${LS} ${k}: ${why}`, fixed: feat }); };
    if (!replacedBy('sheath control')) give(1, 'Quick Draw', 'sheath control');
    if (!replacedBy('advanced blade')) [[6, 'Vital Strike'], [11, 'Improved Vital Strike'], [16, 'Greater Vital Strike']].forEach(([k, f]) => give(k, f, 'advanced blade'));
    if (lsAlt('Weapon Training')) { const w = (lsPicks('weapon')[0] || {}).v, on = w ? ` (${w})` : ''; give(1, 'Weapon Focus' + on, 'weapon training'); give(2, 'Weapon Specialization' + on, 'weapon training'); }
    if (lsAlt('Bonus Feats')) for (const k of hasArch('Steed Lord') ? [3, 11, 19] : lsEvery(3, 4)(n)) if (n >= k) out.push({ key: 'lsfb' + k, lvl: charLevelOf(LS, k), why: `${LS} ${k}: bonus feat`, allow: ALLOW.combat, qual: { fighter: k } });
    return out;
  },
  attacks(R, M, n) {
    const own = hasArch('Master Striker') ? Object.assign(unarmedRow(LS, M), { note: 'Damage of a monk of your level.' }) : null;
    return [...(own && !monkLevels() ? [own] : []), ...lsStrikeRows(legendarySamurai(M, n), own, M)];
  },
  attackMods(base, w, a, n) {
    const picked = id => { const p = lsPicks(id)[0]; return p && sameWeapon(p.v, base); }, out = [];
    if (n >= 5 && lsAlt('Weapon Training') && picked('weapon')) { const v = 1 + Math.floor((n - 5) / 4); out.push({ src: 'Weapon training', atk: v, dmg: v }); }
    if (n >= 4 && hasArch('Master Striker') && sameWeapon('unarmed strike', base)) out.push({ src: 'Bare knuckle', crit: true });
    if (hasArch('Soul Blade') && picked('blade')) { // an enhancement bonus the weapon already has isn't added to
      const enh = lsSoulBlade(n).enh, has = +a.enh || weaponOf(a.weapon || a.name).enh || 0; if (enh > has) out.push({ src: 'Spirit store (enhancement)', atk: enh - has, dmg: enh - has }); else if (!enh && !has && !/masterwork/i.test(a.weapon || '')) out.push({ src: 'Spirit weapon (masterwork)', atk: 1 });
    }
    return out;
  },
  classCard(R, n) {
    const L = R.legendary, arts = lsKiaiArts(n);
    return `<div class="card"><h2>${LS} <span class="pill p-3p">THIRD-PARTY</span> <span class="small mut">level ${n}, features use ${L.abil}</span></h2>
      <table>${lsFacts(L).map(([k, v, t]) => `<tr><td><b>${k}</b></td><td>${v}</td><td class="small">${t}</td></tr>`).join('')}</table>
      ${arts.length ? `<h3>Kiai arts you have</h3><p class="small">You get all of these at the level shown; nothing to choose.</p><p class="small">${arts.map(r => `<a class="rl" data-copt="${esc(r.grp + '|' + r.n)}">${esc(r.n)}</a> (${r.min})`).join(' · ')}</p>` : ''}
      <p class="hint">The book's alternate class features (sneak attack, weapon training, spells and more) are in the archetype list above, named "Alternate feature: …".</p></div>`;
  },
  sheetBoxes(R) {
    const L = R.legendary; return statBox('', 'Spirit', L.spirit, null, `+${L.start} at initiative`) + (L.challenge ? statBox('', 'Challenge', '+' + L.challenge, null, 'melee damage') : '') + (L.studied ? statBox('', 'Studied target', '+' + L.studied, null) : '') + (L.tech ? statBox('', 'Technique DC', L.dc, null) : '')
      + (L.banner ? statBox('', 'Banner', '+' + L.banner.fear, null, `fear saves; +${L.banner.charge} charge`) : '') + (L.block ? statBox('', 'Sheathe block', '+' + L.block, null, 'AC after a strike') : '');
  },
  sheetNotes(R, n) {
    const arts = lsKiaiArts(n); return `<p class="small">${lsFacts(R.legendary).filter(f => !['Technique DC', 'Banner', 'Sheathe block'].includes(f[0])).map(([k, v, t]) => `<b>${k}</b>${v === '' ? '' : ` ${v}`}: ${t}`).join('<br>')}${arts.length ? `<br><b>Kiai arts</b>: ${arts.map(r => esc(r.n)).join(', ')}.` : ''}</p>`;
  },
  resources(R) {
    const L = R.legendary, row = (n, key, v, unit, f) => ({ key, n, v: v || 0, unit, f, full: true });
    return [row('Spirit', 'ls:spirit', L.spirit, 'points', 'spirit'), row('Rage', 'ls:rage', L.rage, 'rounds', 'rage'), row('Bardic performance', 'ls:perform', L.perform, 'rounds', 'bardic performance')];
  },
  featureNote(name, n) {
    const L = R.legendary; if (!L) return '';
    return { spirit: `up to ${L.spirit}`, challenge: L.challenge ? `+${L.challenge} damage` : '', 'iaijutsu technique': `DC ${L.dc}`, banner: L.banner ? `+${L.banner.fear}` : '', 'sheathe block': `+${L.block} AC` }[name.replace(/techniques$/, 'technique')] || '';
  },
  open(R, O, n) {
    if (n >= 12 && !replacedBy("warrior's grace")) O.push({ id: 'ls:grace', label: 'ASK YOUR GM', title: "Warrior's grace: the book gives two sets of levels", body: 'The rules text says 2nd level and every four levels after (2, 6, 10, 14, 18), which is what the builder uses. The class table shows it at 2, 6, 12, 18 and 20.' });
    if (hasArch('Ronin') && !replacedBy('challenge')) O.push({ id: 'ls:ronin', label: 'CHECK', title: 'A ronin cannot issue a challenge', body: 'Swap it on the Class tab for something that replaces challenge, such as "Alternate feature: Weapon Training" or Favored Enemy. It costs you nothing.' });
    for (const [on, n2, rules] of [[hasArch('Samurai Spherelord'), 'Samurai Spherelord', 'Spheres of Power'], [lsAlt('Combat Training'), 'Combat Training', 'Spheres of Might']])
      if (on) O.push({ id: 'ls:' + n2, label: 'THIRD-PARTY', title: `${n2} uses ${rules}`, body: `${rules} is another third-party book, and its talents aren't in the builder. Write the ones you pick under your notes.` });
    if (hasArch('Ancestral Inheritor')) { const bad = evoRows(LS).filter(r => r.n && PET_ATTACKS[evoKey(r.n)]).map(r => r.n); if (bad.length) O.push({ id: 'ls:evo', label: 'CHECK', bad: true, title: `Spiritual guardian: ${bad.join(', ')}`, body: 'It cannot take an evolution that gives a natural attack. Remove it on the Class tab.' }); }
  },
};
