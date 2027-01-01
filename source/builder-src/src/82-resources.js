/* ---------- per-day resources ----------
   resourcesOf(R) lists everything the character counts during a day: rage rounds, ki, lay on hands, smite evil, bombs,
   domain and bloodline powers, once-a-day feats and racial abilities. One list feeds the boxes on the sheet, Play and the
   one-page summary (resourceBoxes) and the Roll20 and Foundry exports, so all of them show the same numbers.
   A row: { key, n (name), day (false: a new day doesn't refill it), left (what is held of such a pool), own (it has a tracker of its own, so no boxes), text (rules text of a power), v (how many), unit ('times', 'rounds', 'minutes', 'hours', 'points', 'doses', 'feet'), cls, src, note }.
   key is where the used boxes are saved (C.used[key]); keep keys stable, or an open save forgets what was used.

   Where the numbers come from, in this order:
   1. a class module's own resources(R, n) hook, for what it already calculates; f names the class features a row stands for
   2. POOL_RULES below, for a pool the text doesn't give in one sentence
   3. the feature's, option's, feat's or trait's own rules text (usesIn, 81-uses-text.js)
   and then what raises a pool: feats (FEAT_MORE), magic items (GEAR_USES, 36-gear-levels.js), archetypes (ARCH_MORE), favored class bonuses (FCB_MORE). */

/** Pools by class (every class with the feature when the key has no class) and feature: x => amount or { v, unit, note }; null: not a daily resource. x: { n, L, M, cls }. */
const half = n => Math.floor(n / 2), atLeast1 = v => Math.max(1, v);
/** A mutagen or cognatogen: one dose is ready at a time. */
const BREW_DOSE = { v: 1, unit: 'doses', note: 'brewing another takes 1 hour' };
const POOL_RULES = {
  'Magus|arcane pool': x => ({ v: atLeast1(half(x.n)) + x.M.Int, unit: 'points' }),
  'Psychic|phrenic pool': x => ({ v: half(x.n) + x.M[phrenicAbil()], unit: 'points' }),
  'Investigator|inspiration': x => ({ v: atLeast1(half(x.n) + x.M.Int), unit: 'points' }),
  'Arcanist|arcane reservoir': x => ({ v: 3 + x.n + (hasArch('Hidden Jungle Academy Initiate') ? levelsIn('Hidden Jungle Academy Arcanist') : 0), unit: 'points', note: `holds at most this many; each day starts with ${3 + half(x.n)}` }),
  'Occultist|mental focus': x => ({ v: x.n + x.M.Int, unit: 'points' }),
  'Kineticist|burn': x => hasArch('Psychokineticist') ? { v: Math.max(0, x.M.Wis), unit: 'points', note: 'the most burn you can accept in a day; each point is a -2 penalty on Will saves, Wisdom checks and Wisdom skills' }
    : hasArch('Dark Elementalist') ? { v: 3, unit: 'points', note: `you can't accept burn beyond 3 points; soul power takes a point away; each point deals ${x.L} nonlethal damage` }
    : { v: 3 + x.M.Con, unit: 'points', note: `the most burn you can accept in a day; each point deals ${x.L} nonlethal damage` },
  'Kineticist|internal buffer': x => ({ v: x.n >= 16 ? 3 : x.n >= 11 ? 2 : 1, unit: 'points', day: false, note: "kept until spent; a new day doesn't refill it" }),
  'Alchemist|mutagen': () => BREW_DOSE, 'Cavalier|tactician': x => ({ v: 1 + Math.floor((x.n + levelsIn('Battle Herald')) / 5), unit: 'times' }), // a battle herald's levels stack with it
  'Green Faith Acolyte|wild link': () => { const w = wildSource(); return w && w.cls === 'Green Faith Acolyte' ? { v: w.uses, unit: 'times', n: 'Wild shape' } : null; },
  'Battle Herald|inspiring command': x => ({ v: 4 + x.M.Cha + 2 * (x.n - 1), unit: 'rounds', n: 'Inspiring command' }),
  'Wizard|arcane bond': () => /familiar/i.test(S(C.arcaneBond)) || !/object/i.test(S(C.arcaneBond)) ? null : { v: 1, unit: 'times', n: 'Bonded object', note: 'cast one spell from your spellbook' },
  'Hunter|animal companion': () => null, 'Hunter|second animal focus': () => null, 'Medium|spirit mastery': () => ({ v: 2, unit: 'times', n: 'Spirit surge without influence' }),
  'Samurai|last stand': () => ({ v: 1, unit: 'times' }), 'Inquisitor|teamwork feat': x => ({ v: atLeast1(x.M.Wis), unit: 'times', n: 'Change teamwork feat' }), 'Hunter|teamwork feat': x => ({ v: atLeast1(x.M.Wis), unit: 'times', n: 'Change teamwork feat' }),
  'Monk|stunning fist': x => stunningUses(x.n), 'Monk (Unchained)|stunning fist': x => stunningUses(x.n), 'Shifter|shifter aspect': x => ({ v: 3 + x.n, unit: 'minutes', n: 'Minor form' }), 'Shifter|second aspect': () => null, 'Shifter|third aspect': () => null, 'Shifter|fourth aspect': () => null, 'Shifter|wild shape': x => ({ v: x.n + x.M.Wis, unit: 'hours' }),
};
const phrenicAbil = () => { if (hasArch('Formless Adept')) return 'Cha'; const d = optionNamed('psychic-disciplines', pickedFor('Psychic', 'discipline')[0]) || choicePicks().filter(p => p.cls === 'Psychic').map(p => p.rec).find(r => r && /Phrenic Pool Ability/.test(r.text)); return d && /Phrenic Pool Ability: *Charisma/i.test(d.text) ? 'Cha' : 'Wis'; };
/** Stunning Fist and Perfect Strike: once a day per monk level, and once per four other levels. */
const stunningUses = monk => ({ v: monk + Math.floor((C.level - monk) / 4), unit: 'times' });
/** A feature that states another one's uses anew: { feature: the one whose row goes }. */
const POOL_INSTEAD = {
  'dual bond': 'bonded manifestation', 'limited bomb': 'bomb', 'lesser flexibility': 'martial flexibility', 'sleeper hold': 'knockout', 'luminous font': 'channel energy', 'inspired panache': 'panache',
  wyrmshifter: 'wild shape', 'improved wyrmshifter': 'wyrmshifter', 'greater wyrmshifter': 'improved wyrmshifter', 'form of the wild': 'wild shape', 'plant shape': 'wild shape', 'summon monster i': "summon nature's ally",
};
/** Archetypes that use another ability for a pool: [archetype, ability in the class text, ability used, feature]. */
const POOL_ABIL = [
  ['Scaled Fist', 'Wis', 'Cha', /ki pool|stunning fist/], ['Water Dancer', 'Wis', 'Cha', /ki pool/], ['Buccaneer', 'Wis', 'Cha', /^grit/], ['Mysterious Stranger', 'Wis', 'Cha', /^grit/], ['Firebrand', 'Wis', 'Cha', /^grit/],
  ['Siege Gunner', 'Wis', 'Int', /^grit/], ['Reliquarian', 'Int', 'Wis', /mental focus/], ['Jinyiwei', 'Int', 'Wis', /^inspiration/],
];
/** Feats that add to a pool each time they're taken: [feat, feature keys, amount(M), a note instead of an amount]. */
const FEAT_MORE = [
  ['Extra Rage', /^(rage|bloodrage)$/, () => 6], ['Extra Performance', /^raging song$/, () => 6], ['Extra Lay On Hands', /^(lay on hand|touch of corruption)$/, () => 2], ['Extra Ki', /^ki pool$/, () => 2],
  ['Extra Bombs', /^bomb$/, () => 2], ['Extra Grit', /^grit$/, () => 2], ['Extra Panache', /^(inspired )?panache$/, () => 2], ['Extra Arcane Pool', /^(arcane|eldritch) pool$/, () => 2], ['Expanded Phrenic Pool', /^phrenic pool$/, () => 2], ['Extra Reservoir', /^arcane reservoir$/, () => 3],
  ['Extra Inspiration', /^inspiration$/, () => 3], ['Extra Mental Focus', /^mental focu$/, () => 2], ['Extra Mesmerist Tricks', /^mesmerist trick$/, () => 2], ['Extra Martial Flexibility', /^martial flexibility$/, () => 3],
  ['Extra Bane', /^bane$/, () => 3], ['Extended Bane', /^bane$/, M => Math.max(0, M.Wis)], ['Extra Summons', /^(summon monster i|summoning mastery)$/, () => 1], ['Practiced Tactician', /^tactician$/, () => 1], ['Extended Aspects', /^shifter aspect$/, M => M.Wis],
  ['Extra Channel', /^(lay on hand|touch of corruption|fervor)$/, 0, '4 more that can only be spent on channeling (Extra Channel)'],
];
/** Archetypes that change a pool without restating it: [archetype, feature key, n => amount]. */
const ARCH_MORE = [
  ['Preacher', /^determination$/, () => pickedFor('Inquisitor', 'determination').length], ['Hateful Rager', /^rage$/, n => -(n - 1)], ['Warrior of the Holy Light', /^lay on hand$/, everyFrom(4, 4)], ['Dread Vanguard', /^touch of corruption$/, everyFrom(4, 4)],
  ['Blighted Myrmidon', /^smite good$/, n => n >= 10 ? -1 : 0], ['Knight of the Sepulcher', /^smite good$/, n => n >= 10 ? -1 : 0], ['Watersinger', /^lore master$/, () => -1], ['Herald of the Horn', /^spell kenning$/, () => -1],
  ['Extemporaneous Channeler', /^mental focu$/, (n, M) => M.Int],
];
/** Archetypes with their own numbers, where the archetype's text only says what differs: [archetype, feature key, unit, x => amount, note]. */
const ARCH_POOL = [
  ['Butterfly Blade', "butterfly's kis", 'times', x => everyFrom(6, 6, 3)(x.n), 'the knockout class feature of a brawler two levels lower'],
  ['Eldritch Scrapper', 'martial flexibility', 'times', x => 3 + half(x.n)],
  ...[['Mutation Warrior', 'mutagen'], ['Mutagenic Mauler', 'mutagen'], ['Mindchemist', 'cognatogen']].map(([a, k]) => [a, k, BREW_DOSE.unit, () => BREW_DOSE.v, BREW_DOSE.note]),
  ['Mad Dog', 'rage', 'rounds', x => x.n >= 4 ? rageRounds(x.n - 3, x.M) : 0], ['Arcane Bomber', 'bomb', 'times', x => atLeast1(x.n + x.M.Int)],
  ['Viking', 'berserker', 'rounds', x => x.n >= 5 ? rageRounds(x.n, x.M) : 0], ['Wild Stalker', 'rage of the wild', 'rounds', x => x.n >= 4 ? rageRounds(x.n - 3, x.M) : 0], // rage as a barbarian; rageRounds: 79-tactics-data.js
  ['Hospitaler', 'smite evil', 'times', x => 1 + everyFrom(7, 6)(x.n)], ['Sacred Servant', 'smite evil', 'times', x => 1 + everyFrom(7, 6)(x.n)],
  ['Silver Champion', 'smite evil', 'times', x => 1 + everyFrom(7, 6)(x.n)], ...['Gray Paladin', 'Chosen One'].map(a => [a, 'smite evil', 'times', x => x.n < 2 ? 0 : 1 + everyFrom(4, 3)(x.n)]), ['Bladebound', 'arcane pool', 'points', x => atLeast1(Math.floor(x.n / 3)) + x.M.Int],
  ['Involutionist', 'calm spirit', 'times', () => 1], ['Overwhelming Soul', 'burn', 'points', () => 0], // accepts no burn
  ['Spellbreaker', 'teamwork feat', 'times', () => 0], ['Sworn of the Eldest', 'teamwork feat', 'times', () => 0], ['Courtly Hunter', 'teamwork feat', 'times', () => 0], // no bonus teamwork feats to change
  ['Hidden Name 94 Swashbuckler', 'charmed life', 'times', x => everyFrom(10, 4, 3)(x.n)], ['Inspired Blade', 'inspired panache', 'points', x => atLeast1(x.M.Cha) + atLeast1(x.M.Int)],
  ['Mastermind', 'a quiet word', 'times', x => 1 + everyFrom(3, 3)(x.n)], ['Storyteller', "storyteller's performance", 'rounds', x => x.n >= 2 ? 4 + x.M.Cha + 2 * (x.n - 1) : 0], // as a bard of the same level
  ['Watersinger', 'lifewater', 'times', () => 0], ['Tatterdemalion', 'moth-eaten', 'times', x => x.n], // costs a round of performance (its text counts lore master); once a day per level
  ['Fiendish Vessel', 'fiendish divination', 'times', x => x.n >= 13 ? 3 : 1], ['Fiendish Vessel', 'extra divination', 'times', () => 0], ['Triadic Priest', 'bonded ritual', 'times', x => x.n >= 8 ? 1 : 0], ['Possessed Oracle', 'two mind', 'times', x => x.n >= 7 ? 1 : 0],
  ['Hermit', "recluse's stride", 'times', x => x.n >= 10 ? 3 + x.M.Cha : 0], ['Witchguard', 'defend charge', 'times', x => 1 + everyFrom(4, 3)(x.n)],
  ['Mindblade', 'psychic pool', 'points', x => atLeast1(half(x.n)) + x.M.Int],
];
/** Favored class bonuses to a pool: [class, words of the option, feature key]. The amount is the option's own fraction. */
const FCB_MORE = [
  ['Alchemist', /number of bombs per day/, /^bomb$/], ['Barbarian', /rage rounds per day/, /^rage$/], ['Bloodrager', /rounds? of bloodrage|bloodrage rounds/, /^bloodrage$/], ['Brawler', /use martial flexibility/, /^martial flexibility$/],
  ['Gunslinger', /grit points/, /^grit$/], ['Hunter', /minutes per day.*animal focus/, /^animal focu$/], ['Inquisitor', /change her most recent teamwork feat/, /^teamwork feat$/], ['Inquisitor', /use the judgment/, /^judgment$/],
  ['Investigator', /inspiration pool/, /^inspiration$/], ['Kineticist', /total number of points of burn/, /^burn$/], ['Magus', /point to the magus.* arcane pool|to the magus.s arcane pool/, /^arcane pool$/], ['Arcanist', /points? (?:to|in) the arcanist.s (?:arcane )?reservoir/, /^arcane reservoir$/],
  ['Arcanist', /consume magic items/, /^consume magic item$/], ['Mesmerist', /number of mesmerist tricks/, /^mesmerist trick$/], ['Monk', /ki pool\.?$/, /^ki pool$/], ['Monk', /stunning attacks/, /^stunning fist$/], ['Occultist', /mental focus per day/, /^mental focu$/],
  ['Psychic', /phrenic pool/, /^phrenic pool$/], ['Shifter', /minor form each day/, /^shifter aspect$/], ['Skald', /raging song rounds/, /^raging song$/], ['Swashbuckler', /use charmed life/, /^charmed life$/], ['Swashbuckler', /panache pool/, /^panache$/],
  ['Warpriest', /can use blessings/, /^blessing$/, 'only for the blessings the option names'],
];
/** "Select one domain power granted at 1st level...": the bonus goes on the first power of that kind the class has. */
const FCB_POWER = /^(?:The \w+ )?(?:Select|Choose) one (?:domain power|bloodline power|arcane school power|revelation)[^.]*3 \+/;
const fcbShare = text => { const m = /(\d+)\/(\d+)/.exec(text); return m ? m[1] / m[2] : /one-third/.test(text) ? 1 / 3 : 1; };
/** Options whose text holds powers that come by themselves at their level, not choices: schools, bloodlines, domains, orders... */
const HOLDS_POWERS = /school|bloodline|domain|inquisition|order|discipline|psychic|edge/i;
/** Feats whose daily limit is a time to spend, or depends on a pick the builder doesn't ask for. */
const FEAT_NOT = /^(?:deific obedience|fiendish obedience|celestial obedience|noble scion|divine fighting technique)$/;

/** Rules text up to the next feature's own heading, so "life link" doesn't count the summon monster printed after it. */
function ownText(text) { const t = S(text), m = /\n[A-Z][^\n:.(]{2,50} \((?:Ex|Su|Sp|Ps)[^)\n]*\):/.exec(t.slice(3)); return m ? t.slice(0, m.index + 3) : t; }
/** A pool in points, for a feature named after one: "a number of points in ... equal to 1/2 her level + her Charisma modifier". */
const POOL_NAME = /\bpool\b|^(?:grit|panache)$|reservoir|\bfocu/;
function poolIn(text, x) {
  const m = /(?:number of (?:\w+ ){0,2}points|\bpool)\b[^.]{0,80}? equal to (?=(.{3,160}))/i.exec(useClean(text)), v = m ? useSum(m[1], x) : null;
  return v > 0 ? { v, unit: 'points' } : null;
}
const powerSource = (cls, p) => `Level ${charLevelOf(cls, p.lvl) || p.lvl} · ${cls} level ${p.lvl} power${p.opt ? ' of ' + p.opt.n : ''}`;
const resourceName = n => cap(S(n).replace(/\s*\(?\b\d+\/day\)?/, '').replace(/\s+[+-]?\d+(?:d\d+)?\b.*$/, '').replace(/\s*\((?:minor|major|magic|Ex|Su|Sp)[^)]*\)/ig, '').replace(/^(Summon monster) I$/i, '$1').trim());
/** Rows for the powers of a domain, bloodline or school (powersIn), as a class module has them. */
const powerResources = (ps, x) => ps.map(p => [p, usesIn(p.text, Object.assign({ at: p.lvl }, x))]).filter(([, u]) => u).map(([p, u]) => ({ key: 'pw:' + p.n, n: p.n, v: u.v, unit: u.unit, cls: x.cls, lvl: p.lvl, power: true, text: p.text, src: powerSource(x.cls, p) }));
/** The powers an option holds, up to class level n. A shaman spirit gives its ability at 1st, the greater one at 8th, the true one at 16th. */
function heldPowers(rec, M, n) {
  const text = S(rec.text), sp = [...text.matchAll(/(?:^|\n)(Greater |True )?Spirit Ability:/g)];
  if (sp.length) return sp.flatMap((m, i) => { const at = /Greater/.test(m[1]) ? 8 : /True/.test(m[1]) ? 16 : 1; return n < at ? [] : powersIn(text.slice(m.index + m[0].length, (sp[i + 1] || {}).index), M).slice(0, 1).map(p => Object.assign(p, { lvl: at })); });
  return rec.parent && domainRec(rec.n) === rec ? domainPowers(rec, M, n) : powersIn(text, M).filter(p => p.lvl <= n); // a subdomain has its parent's other power (34-granted-powers.js)
}

/* Asked several times per drawing, for the same R: kept for the frame (00-core.js). Each caller gets rows of its own. */
function resourcesOf(R) { return framed(R, () => resourcesNow(R)).map(r => Object.assign({}, r)); }
function resourcesNow(R) {
  const rows = [], L = C.level, seen = new Set(), taken = new Set();
  const xOf = (cls, n) => ({ n, L, cls, M: modsFor(cls, R.mod) });
  const push = r => { if (!r || !(r.v > 0) || seen.has(r.key)) return; seen.add(r.key); rows.push(r); };
  // 1. what a class module calculates
  for (const row of hookAll('resources', (f, n, c) => (f(R, n) || []).map(r => Object.assign({ cls: c }, r))).flat()) { for (const k of [row.f, featKey(row.n)]) if (k) taken.add(row.cls + '|' + k); push(row); }
  // 2. class and archetype features
  const list = sheetFeatures().filter(f => !f.rep), texts = new Set();
  for (const f of list) {
    const k = featKey(f.n), id = f.cls + '|' + k; if (taken.has(id) || (/^(summon monster|gate$)/.test(k) && k !== 'summon monster i' && archKey(f.cls) === 'summoner')) continue; // one pool for every summon monster
    if (f.cls === SOUL_CLASS) continue; // borrowedUses (57-soul-orthodoxy.js)
    const x = Object.assign(xOf(f.cls, featureLevel(f.cls, k, L)), { at: f.n0 }), swap = POOL_ABIL.find(([a, , , re]) => hasArch(a) && re.test(k)); if (swap) x.M = Object.assign({}, x.M, { [swap[1]]: x.M[swap[2]] });
    const own = ARCH_POOL.find(([a, key]) => key === k && hasArch(a)), rule = POOL_RULES[id], read = t => { const o = ownText(t); if (!o || texts.has(f.cls + o)) return null; texts.add(f.cls + o); const u = usesIn(o, x) || (POOL_NAME.test(k) ? poolIn(o, x) : null); return u && u.unit === 'times' && /^(grit|panache)$|\bpool$/.test(k) ? Object.assign(u, { unit: 'points' }) : u; };
    const u = own ? { v: own[3](x), unit: own[2], note: own[4] } : (f.arch && read(archFeatureText(f.arch, f.archName || f.n))) || (f.arch && !f.archName ? null : rule ? rule(x) : read(featureText(f.cls, f.n)));
    if (u) push(Object.assign({ key: 'ft:' + id, n: resourceName(f.n), cls: f.cls, f: k, src: classFeatureSource(f) }, u));
  }
  const instead = new Set(rows.map(r => POOL_INSTEAD[r.f]).filter(Boolean)); if (instead.size) rows.splice(0, rows.length, ...rows.filter(r => !instead.has(r.f)));
  rows.splice(0, rows.length, ...sharePools(rows));
  // 3. class choices: the powers a bloodline, school or order holds, or the pick itself (counted: the class module has them already)
  for (const p of choicePicks()) { if (!p.rec || !p.rec.text || p.held || p.counted) continue; const n = featureLevel(p.cls, featKey(p.label), L), x = xOf(p.cls, n);
    if (/^mysteries|mystery/i.test(p.label)) continue; // its revelations are picks of their own
    const ps = HOLDS_POWERS.test(p.grp + ' ' + p.label) || /Spirit Ability:/.test(p.rec.text) ? heldPowers(p.rec, x.M, n) : [];
    if (ps.length) { powerResources(ps, x).forEach(r => push(Object.assign(r, { src: choiceSource(p) }))); continue; }
    const u = /^(mutagen|cognatogen)$/.test(featKey(p.n)) ? BREW_DOSE : usesIn(ownText(p.rec.text), Object.assign(x, { at: p.k })); if (u && !rows.some(r => r.cls === p.cls && r.f === featKey(p.label) && r.v === u.v)) /* the feature's row counts it: divine bond */ push(Object.assign({ key: 'pw:' + p.n, n: p.n.replace(/\s*\((Ex|Su|Sp)\)/, ''), cls: p.cls, f: featKey(p.n), src: choiceSource(p) }, u)); }
  // 4. feats and traits
  for (const f of new Map(chosenFeats().map(f => [lc(f.n), f])).values()) { const k = lc(f.n.replace(/\s*\(.*\)$/, '')); if (FEAT_NOT.test(k)) continue;
    const rec = findFeat(f.n) || {}, monk = /^(stunning fist|perfect strike)$/.test(k) ? Math.max(borrowedMonk(), ['Monk', 'Monk (Unchained)'].reduce((t, c) => t + levelsIn(c, L), 0)) : 0;
    if (rows.some(r => r.f === featKey(k))) continue; // the class feature is listed
    const u = monk ? stunningUses(monk) : usesIn(ownText(rec.text), { n: L, L, M: R.mod, at: 1 }); if (u) push(Object.assign({ key: 'fe:' + k, n: f.n, f: featKey(k), src: 'Feat', cls: monk && !borrowedMonk() ? 'Monk' : null }, u)); }
  for (const t of C.traits || []) { const u = usesIn((TRAIT.get(lc(t.n)) || {}).text, { n: L, L, M: R.mod, at: 1 }); if (u) push(Object.assign({ key: 'tr:' + lc(t.n), n: t.n, src: 'Trait' }, u)); }
  for (const [n, text] of racialTexts()) { if (powerSays(text)) continue; const u = usesIn(text, { n: L, L, M: R.mod, at: 1 }); if (u) push(Object.assign({ key: 'ra:' + lc(n), n: n.replace(/\s*\(.*\)$/, ''), src: 'Racial trait' }, u)); }
  raisePools(rows, R);
  for (const r of itemUses(R)) push(r); // 82-item-uses.js
  for (const r of extraResources(R)) push(r); // hero points, mythic power (99-mythic.js)
  return rows;
}
/** What two classes both count. Ki: the levels of all of them make one pool, with one ability modifier, the better one (ninja: "ninja levels stack
    with the levels of that class to determine the total number of ki points in the combined pool, but only one ability score modifier is added").
    Any other class feature two sides of a gestalt character share goes at the faster side's rate; changing a teamwork feat is each class's own. */
const KI_LEVELS = [['Sacred Fist', n => n - 3], ['Shigenjo', n => n * 2 / 3]]; // archetypes whose pool isn't half the class level
function sharePools(rows) {
  const drop = new Set(), ki = rows.filter(r => r.f === 'ki pool');
  if (ki.length > 1) {
    const lv = r => (KI_LEVELS.find(([a]) => hasArch(a) && archClassOf(ARCH.get(lc(a))) === r.cls) || [0, n => n])[1](levelsIn(r.cls, C.level)), rest = r => r.v - Math.floor(lv(r) / 2);
    ki[0].v = Math.floor(sharedSum(ki.map(r => [r.cls, lv(r)])) / 2) + Math.max(...ki.map(rest)); ki[0].note = [ki[0].note, `one pool for ${ki.map(r => r.cls).join(' and ')}`].filter(Boolean).join('; ');
    ki[0].with = ki.map(r => r.cls); ki.slice(1).forEach(r => drop.add(r));
  }
  if (gestaltOn()) { const held = new Set(heldClasses().map(([c]) => c)), mine = rows.filter(r => r.f && held.has(r.cls) && !r.power && r.f !== 'ki pool' && r.f !== 'teamwork feat');
    for (const r of mine) { const same = mine.filter(o => o.f === r.f && o.unit === r.unit), kept = same.length > 1 ? fasterSide(same) : same; if (!kept.includes(r)) drop.add(r); } }
  return rows.filter(r => !drop.has(r));
}
/** Whether an extra power with uses per day has this very text (Fallow's Occult Focus boon is the racial trait and more): one ability, so one row, the power's. */
function powerSays(text) { const plain = t => lc(S(t)).replace(/\W+/g, ' ').trim(), t = plain(text); return t.length > 40 && powersHeld().some(p => powerDaily(p) && plain(p.text).includes(t)); }
/** The racial traits in use with their rules text: [[name, text]]. */
function racialTexts() {
  const built = builtNamed().map(({ t, n }) => [n, S((RB.traits.get(lc(t.n.replace(/\s*\(.*\)$/, ''))) || {}).text)]); if (customRace()) return built;
  const r = RACE.get(lc(C.race.std)) || {}, rep = stdReplaced(), recs = raceTraitsOf(r.n), text = n => S((recs.find(x => lc(x.n) === lc(n)) || {}).text);
  return [...(r.traits || []).filter(t => !rep.has(lc(t))), ...(C.race.alts || []).map(a => a.n)].map(n => [n, text(n)]).concat(built);
}
/** Feats, archetypes and favored class bonuses on top. A module's row marked full has them already. */
function raisePools(rows, R) {
  const feats = chosenFeats(), count = n => feats.filter(f => lc(f.n.replace(/ \((?:second|third|fourth|fifth|\d+)[^)]*\)$/i, '')) === lc(n)).length, on = (re, cls) => rows.filter(r => r.f && re.test(r.f) && !r.full && (!cls || (r.with || [r.cls]).some(c => archKey(c) === archKey(cls)))); // with: the classes that share a pool
  const add = (r, v) => { r.v = Math.max(0, r.v + v); }, say = (r, t) => { r.note = [r.note, t].filter(Boolean).join('; '); };
  for (const [feat, re, by, note] of FEAT_MORE) { const n = count(feat); if (n) for (const r of on(re).slice(0, 1)) if (note) say(r, note); else add(r, n * by(modsFor(r.cls, R.mod))); }
  for (const [item, re, by, note] of GEAR_USES) if (wearing(item)) for (const r of on(re).slice(0, 1)) { add(r, by); if (note) say(r, note); } // 36-gear-levels.js
  for (const [arch, re, by] of ARCH_MORE) if (hasArch(arch)) for (const r of on(re)) add(r, by(levelsIn(r.cls, C.level), R.mod));
  for (const cls of ['Monk', 'Monk (Unchained)']) { const v = levelsIn(cls) && vowKiTotal(cls, levelsIn(cls)); if (v) for (const r of on(/^ki pool$/, cls).slice(0, 1)) { add(r, v); say(r, `includes ${v} from your vows`); } } // 66-more-choices.js
  for (const r of rows) if (r.key === 'fe:godless healing') r.v = count(r.n); // once a day for each time it is taken
  const breath = levelsIn('Dragon Disciple') >= 3 && levelsIn('Sorcerer') && bloodLevel(levelsIn('Sorcerer')) >= 9 && rows.find(r => r.key === 'pw:Breath Weapon'); if (breath) add(breath, 1); // the disciple's own use beside the bloodline's
  for (const p of fcbPicks()) { const text = p.text.replace(/’/g, "'"), v = Math.floor(p.n * fcbShare(text) + 1e-9); if (!v) continue;
    const m = FCB_MORE.find(([c, re]) => archKey(c) === archKey(p.cls) && re.test(text));
    const r = m ? on(m[2], p.cls)[0] : FCB_POWER.test(text) ? rows.find(r => r.power && r.lvl === 1 && r.cls === p.cls) || (/revelation/.test(text) && rows.find(r => r.cls === p.cls && r.key.startsWith('pw:'))) : null;
    if (!r) continue; if (m && m[3]) say(r, `${v} more ${m[3]} (favored class bonus)`); else { add(r, v); if (!m) say(r, `includes ${v} from your favored class bonus`); } }
}

/* ----- showing them ----- */
const resourceCount = r => r.unit === 'times' ? `${r.v}` : r.v === 1 ? `1 ${r.unit.replace(/s$/, '')}` : `${r.v} ${r.unit}`;
/** The rows with boxes to tick; box(key, n) draws n boxes. Feet moved are written down instead. */
const resourceBoxes = (R, box) => resourcesOf(R).filter(r => !r.own).map(r => `<p class="small"><b>${esc(r.n)}</b>${r.house ? ' <span class="pill p-house">HOUSE RULE</span>' : ''} (${esc(resourceCount(r))}${r.note ? '; ' + esc(r.note) : ''})${r.unit === 'feet' ? ': used ______' : '<br>' + box(r.key, r.v)}</p>`).join('');
