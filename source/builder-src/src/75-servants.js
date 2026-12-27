/* ---------- servants: creatures a class feature raises or calls, with numbers of their own ----------
   Corpse companion   Undead Lord cleric; Undead Master wizard (arcane bond "Corpse companion"); Alchemical Zombie discovery of an
                      alchemist: a skeleton or zombie made from a body of CORPSES by the templates of the Bestiary
   Shadow             shadowdancer from 3rd level: the Bestiary's shadow with half its master's hit points, attack bonus and base saves
   Fiendish servant   antipaladin from 5th level: a creature of the Summon Monster tables, stronger at 11th and 15th
   Creature as cohort a creature with a cohort level (77-cohort-kinds.js: Leadership and the like, or Monstrous Companion), key "Cohort"
   servantsHeld() lists who has which. Results join R.pets under the class (the zombie: "Alchemist (zombie)") in the shape petBlock gives,
   so the sheet, the exports and the breakdowns need nothing of their own. The player's part is C.pet[key]:
   { name, body, variant, fight, unholy, creature, effects }. Tables: 75-servants-data.js (tools/servants.py). */
const SERVANT_WORD = { corpse: 'corpse companion', shadow: 'shadow', fiend: 'fiendish servant', beast: 'cohort' };
/** Everything of this kind the character has: [{ key (in C.pet and R.pets), cls, n: its class level, kind, limit: Hit Dice, only }]. */
function servantsHeld() {
  const out = [];
  for (const [cls, n] of heldClasses()) {
    if (cls === 'Cleric' && hasArch('Undead Lord')) out.push({ key: cls, cls, n, kind: 'corpse', limit: n });
    if (cls === 'Wizard' && hasArch('Undead Master') && /corpse/i.test(C.arcaneBond || '')) out.push({ key: cls, cls, n, kind: 'corpse', limit: n });
    if (cls === 'Alchemist' && n >= 8 && pickedFor(cls, 'disc', n).some(d => /^alchemical zombie/i.test(d))) out.push({ key: 'Alchemist (zombie)', cls, n, kind: 'corpse', limit: 2 * n, only: 'zombie' });
    if (cls === 'Shadowdancer' && n >= 3 && !replacedBy('summon shadow')) out.push({ key: cls, cls, n, kind: 'shadow' });
    if (cls === 'Antipaladin' && n >= 5 && /servant/i.test(pickedFor(cls, 'boon', n)[0] || '')) out.push({ key: cls, cls, n, kind: 'fiend' });
  }
  if (!C.cohort && petSet('Cohort').creature && leadSource()) out.push({ key: 'Cohort', cls: '', n: C.level, kind: 'beast' });
  return out;
}
const SERVANT_CALC = { corpse: (...a) => corpseCalc(...a), shadow: (...a) => shadowCalc(...a), fiend: (...a) => fiendCalc(...a), beast: (...a) => beastCalc(...a) };
const servantsCalc = R => Object.fromEntries(servantsHeld().map(s => [s.key, SERVANT_CALC[s.kind](R, s)]));

/* ----- corpse companion ----- */
const sizeRow = (...v) => size => v[Math.max(0, SIZE_ORDER.indexOf(size) - 2)]; // Tiny or smaller, Small ... Colossal
const CORPSE_KINDS = {
  skeleton: { n: 'Skeleton', bones: true, nat: sizeRow(0, 1, 2, 2, 3, 6, 10), more: () => 0, abil: { Dex: 2 }, dr: 'DR 5/bludgeoning', feats: ['Improved Initiative'] },
  zombie: { n: 'Zombie', nat: sizeRow(0, 1, 2, 3, 4, 7, 11), more: sizeRow(0, 1, 1, 2, 4, 6, 10), abil: { Str: 2, Dex: -2 }, dr: 'DR 5/slashing', feats: ['Toughness'] },
};
/** The kinds to choose from: [template, extra changes]. A variant's Hit Dice are at most half the level. */
const CORPSE_VARIANTS = {
  '': { of: 'skeleton', n: 'Skeleton' }, bloody: { of: 'skeleton', n: 'Bloody skeleton', half: true, cha: 14 }, burning: { of: 'skeleton', n: 'Burning skeleton', half: true, cha: 12 },
  both: { of: 'skeleton', n: 'Bloody burning skeleton', half: true, cha: 14 }, zombie: { of: 'zombie', n: 'Zombie' }, fast: { of: 'zombie', n: 'Fast zombie', half: true, dex: 4, noDr: true }, plague: { of: 'zombie', n: 'Plague zombie', half: true, noDr: true },
};
const corpseVariant = (s, S = petSet(s.key)) => { const v = CORPSE_VARIANTS[S.variant] ? S.variant : ''; return s.only && CORPSE_VARIANTS[v].of !== s.only ? s.only : v; };
const corpseLimit = (s, v) => CORPSE_VARIANTS[v].half && !s.only ? Math.max(1, Math.floor(s.limit / 2)) : s.limit;
/** A body as a record; its fields are explained in tools/servants.py. */
const corpseRec = b => b && { n: b[0], size: b[1], hd: b[2], Str: b[3], Dex: b[4], speed: b[5], natural: b[6], weapon: b[7], hands: b[8], bones: b[9], type: b[10], reach: b[11] };
const corpseOf = name => corpseRec(CORPSES.find(b => lc(b[0]) === lc(name)));
const corpseHD = (body, v) => { const T = CORPSE_KINDS[CORPSE_VARIANTS[v].of]; return body.hd + T.more(body.size); };
const corpseFits = (s, body, v) => corpseHD(body, v) <= corpseLimit(s, v) && (body.bones || CORPSE_VARIANTS[v].of === 'zombie');
const BONE_CLAW = sizeRow('1d2', '1d3', '1d4', '1d6', '1d8', '2d6', '2d8'), ZOMBIE_SLAM = sizeRow('1d3', '1d4', '1d6', '1d8', '2d6', '2d8', '4d6'); // the zombie's slam counts as one size larger
const diceAverage = d => { const m = /(\d+)d(\d+)/.exec(d || ''); return m ? m[1] * (+m[2] + 1) / 2 : 0; };
const TWO_HANDED = /great|falchion|spear|glaive|halberd|scythe|guisarme|ranseur|quarterstaff|bardiche|maul|chain|pitchfork|^lance/i, ONE_HAND_SPEAR = /shortspear/i;
/** The ways a corpse attacks: { weapon: its weapon, with what natural attacks don't need hands; natural: all of them }. */
function corpseAttacks(body, v) {
  const V = CORPSE_VARIANTS[v], zombie = V.of === 'zombie', reach = body.reach > 5 ? `reach ${body.reach} ft.` : '', fire = /burning|both/.test(v) ? 'plus 1d6 fire' : '', note = [fire, reach].filter(Boolean).join(', ');
  const natural = body.natural.map(([count, k, dice, secondary]) => ({ k, count, dice, secondary: !!secondary, note })), byHand = a => /^(claw|slam)s?$/.test(a.k) && a.count >= 2;
  if (body.hands && !zombie) { // a claw on each hand; a stat block with one claw or slam has something in the other hand
    const own = natural.find(a => /^(claw|slam)s?$/.test(a.k)), dice = BONE_CLAW(body.size), claws = { k: 'claws', count: 2, dice, note };
    if (!own) natural.push(claws); else if (/^slam/.test(own.k)) { if (own.count < 2) Object.assign(own, claws); } else { own.k = 'claws'; own.count = Math.max(2, own.count); if (diceAverage(dice) > diceAverage(own.dice)) own.dice = dice; }
  }
  if (zombie) for (let i = v === 'fast' ? 2 : 1; i--;) { const own = natural.find(a => /^slams?$/.test(a.k)); if (own && i === 0 && !(v === 'fast' && natural.length === 1)) { own.count++; own.dice = diceAverage(ZOMBIE_SLAM(body.size)) > diceAverage(own.dice) ? ZOMBIE_SLAM(body.size) : own.dice; } else if (own) own.count++; else natural.push({ k: 'slam', count: 1, dice: ZOMBIE_SLAM(body.size), note }); }
  const [name, dice, crit] = body.weapon || [], armed = body.weapon ? [{ k: name, count: 1, dice, weapon: true, two: TWO_HANDED.test(name) && !ONE_HAND_SPEAR.test(name), note: [crit && crit.replace('-', '–').replace(/x(\d)/, '×$1'), note].filter(Boolean).join(', ') }, ...natural.filter(a => !byHand(a) && !(zombie && /^slam/.test(a.k))).map(a => ({ ...a, secondary: true }))] : null;
  return { weapon: armed, natural };
}
/** Average damage of a creature's best way to attack in one round: every iterative attack, "or" as another way; one: a single attack (staggered). */
function servantAverage(c, ac) {
  let best = 0, now = 0; const each = a => (a.its || [a.atk]).reduce((t, atk) => t + fullAttackAverage([{ ...a, atk, or: false }], ac), 0), single = a => fullAttackAverage([{ ...a, or: false, n: a.n.replace(/^\d+ /, '') }], ac);
  if (c.staggered) return Math.max(0, ...c.attacks.map(single));
  for (const a of c.attacks) { if (a.or) now = 0; now += each(a); best = Math.max(best, now); }
  return best;
}
const usualFoe = level => bgIndex().foe[Math.max(1, Math.min(20, level))]; // [armor class, hit points] of the usual monster
function corpseCalc(R, s, S = petSet(s.key)) {
  const body = corpseOf(S.body), v = corpseVariant(s, S), V = CORPSE_VARIANTS[v], T = CORPSE_KINDS[V.of]; if (!body) return { cls: s.key, pet: SERVANT_WORD.corpse, none: true, variant: v };
  const hd = corpseHD(body, v), bab = Math.floor(hd * .75), ways = corpseAttacks(body, v), abil = { ...T.abil, ...(V.dex ? { Dex: V.dex - 2 } : {}) }, evil = +S.unholy || 0;
  const make = attacks => petBlock(R, s.key, s.n, { own: SERVANT_WORD.corpse, hd, bab, undead: true, size: body.size, incs: [], abil: { Str: body.Str, Dex: body.Dex, Con: null, Int: null, Wis: 10, Cha: V.cha || 10 }, parts: Object.entries(abil).filter(x => x[1]).map(([a, x]) => ({ a, src: `Template: ${V.n}`, v: x })),
    good: ['will'], feats: T.feats, freeSkills: [], perHD: 0, extraClassSkills: 0, classSkills: [], attacks, fx: evil ? [{ t: 'hp', type: 'untyped', v: evil * hd, src: evil > 1 ? 'Raised at an unholy altar in a desecrate' : 'Raised in a desecrate' }] : [] });
  const zombieSlow = v === 'zombie' || v === 'plague', all = Object.values(ways).filter(Boolean).map(a => { const c = make(a); c.staggered = zombieSlow; return c; }), foe = usualFoe(s.n)[0];
  const c = ways.weapon && S.fight === 'weapon' ? all[0] : S.fight === 'natural' ? all[all.length - 1] : all.reduce((a, b) => servantAverage(b, foe) > servantAverage(a, foe) ? b : a);
  const nat = T.nat(body.size), wings = /,? ?fly \d+ ft\. \((\w+)\)/.exec(body.speed), magic = wings && wings[1] === 'perfect';
  c.ac = c.armorClass(() => nat ? [{ src: `Natural armor (${T.n.toLowerCase()}, ${body.size})`, v: nat, type: 'natural' }] : []);
  c.speed = V.of === 'zombie' ? body.speed.replace(/(fly \d+ ft\. )\((\w+)\)/, (t, a, b) => b === 'perfect' ? t : `${a}(clumsy)`) : wings && !magic ? body.speed.replace(wings[0], '').replace(/^, /, '') || '0 ft.' : body.speed;
  if (v === 'fast') c.speed = c.speed.replace(/^\d+/, x => +x + 10);
  const fiery = /burning|both/.test(v), blood = /bloody|both/.test(v), half = Math.floor(hd / 2);
  c.dr = V.noDr ? '' : T.dr; c.drName = 'Damage reduction'; c.body = body; c.variant = v; c.limit = corpseLimit(s, v); c.armed = !!ways.weapon;
  c.special = ['Darkvision 60 ft.', 'Undead: immune to mind-affecting effects, poison, disease, sleep, paralysis, stunning, energy drain and what needs a Fortitude save (unless it works on objects)', 'Mindless', V.of === 'skeleton' && (fiery ? 'Immune to fire, vulnerable to cold' : 'Immune to cold'), zombieSlow && 'Staggered: one standard or move action a round (it may still charge)',
    blood && `Fast healing ${Math.max(1, half)}`, blood && 'Channel resistance +4', blood && 'Deathless: rises again after 1 hour unless positive energy, bless, hallow or holy water ends it', fiery && 'Fiery aura: 1d6 fire to creatures next to it, and to whoever strikes it with a natural weapon', fiery && `Fiery death: ${Math.max(1, half)}d6 fire, Reflex DC ${10 + half + c.M.Cha} half`,
    v === 'fast' && 'Quick strikes: one more slam on a full attack (counted)', v === 'plague' && `Zombie rot with every hit: Fortitude DC ${10 + half + c.M.Cha}, 1d2 Con a day; it bursts when it dies`].filter(Boolean);
  c.notes.push(...(hd > c.limit ? [`${body.n} makes a ${V.n.toLowerCase()} of ${hd} Hit Dice; ${s.cls} level ${s.n} allows ${c.limit}${V.half && !s.only ? ' (half your level for a variant)' : ''}.`] : []), ...(!body.bones && V.of === 'skeleton' ? [`${body.n} has no skeleton: make it a zombie.`] : []));
  c.lines = []; return c;
}
/** The best bodies at this level for a variant: [{ body, c, dmg }], the best damage with staying power first. Kept until something that matters changes. */
let CORPSE_BEST = { key: '' };
function corpseBest(R, s, count = 8) {
  const S = petSet(s.key), v = corpseVariant(s), key = JSON.stringify([s, v, S.unholy, S.effects, S.core]); if (CORPSE_BEST.key === key) return CORPSE_BEST.list;
  const foe = usualFoe(s.n)[0], list = CORPSES.map(corpseRec).filter(b => corpseFits(s, b, v) && corpseHD(b, v) >= Math.min(corpseLimit(s, v), 20) * .5).map(body => { const c = corpseCalc(R, s, { ...S, body: body.n, fight: '' }), dmg = servantAverage(c, foe); return { body, c, dmg, score: dmg * Math.sqrt(c.hp.total) }; });
  CORPSE_BEST = { key, list: list.sort((a, b) => b.score - a.score).slice(0, count) }; return CORPSE_BEST.list;
}

/* ----- a printed creature with changes: the shadow and the fiendish servant ----- */
/** rec: a record of SERVANT_STATS. o: { kind, adds: { ability: bonus }, nat, hp (instead of its own), bab, base (saves), gear: false } */
function printedCalc(R, s, rec, o) {
  const S = petSet(s.key), E = [...(o.gear !== false && (!R.comp || R.comp.none) ? companionGearFx() : []), ...parseEffects(S.effects, 'Other')], was = Object.fromEntries(ABIL.map((a, i) => [a, rec.ab[i]]));
  const abil = {}, M = {}, up = {}; for (const a of ABIL) { if (was[a] == null) { abil[a] = { total: null, parts: [] }; M[a] = up[a] = 0; continue; }
    const more = (o.adds || {})[a] || 0; abil[a] = stat([{ src: 'Bestiary', v: was[a] }, ...(more ? [{ src: o.from, v: more }] : [])], t => t === a, E); M[a] = mod(abil[a].total); up[a] = M[a] - mod(was[a]); }
  const undead = was.Con == null, bab = o.bab ?? rec.bab, dBab = bab - rec.bab, atkFx = stat([], t => t === 'attack', E).total, dmgFx = stat([], t => t === 'damage', E).total, finesse = was.Str == null || (/Weapon Finesse/.test(rec.ft) && was.Dex > was.Str);
  const changes = (list) => list.filter(p => p.v), body = undead ? 'Cha' : 'Con';
  const save = Object.fromEntries([['fort', body], ['ref', 'Dex'], ['will', 'Wis']].map(([k, a], i) => [k, stat([{ src: o.base ? 'Bestiary, without its base save' : 'Bestiary', v: rec.sv[i] - (o.base ? o.own[k] : 0) }, ...changes([{ src: a, v: up[a] }]), ...(o.base ? [{ src: 'Your base save', v: o.base[k] }] : [])], t => t === k || t === 'saves', E)]));
  const hpFx = E.filter(e => e.t === 'hp' && e.v != null).reduce((t, e) => t + e.v, 0), hpParts = [o.hp != null ? { src: 'Half your hit points', v: o.hp } : { src: 'Bestiary', v: rec.hp }, ...changes([{ src: `${body} ${sgn(up[body])} × ${rec.hd}`, v: o.hp != null ? 0 : up[body] * rec.hd }, { src: 'Other', v: hpFx }])], hp = hpParts.reduce((t, p) => t + p.v, 0);
  const best = Math.max(...rec.atk.map(a => a[2][0]));
  const attacks = rec.atk.map(([count, name, its, dice, plus, crit, rest, or]) => {
    const weapon = its.length > 1 || TWO_HANDED.test(name), str = mod(was.Str ?? 10), mult = !dice || plus == null ? 0 : str > 0 && plus >= Math.floor(str * 1.5) && plus > str ? 1.5 : its[0] <= best - 4 && str > 1 && plus < str ? .5 : 1, dStr = was.Str == null ? 0 : Math.floor(Math.max(0, M.Str) * mult) - Math.floor(Math.max(0, str) * mult);
    const flat = !plus && rec.ab[0] == null, d = plus + dStr + (flat ? 0 : dmgFx), add = dBab + (finesse && !weapon ? up.Dex : up.Str) + atkFx, all = its.map(x => x + add);
    return { n: count > 1 ? `${count} ${name}` : name, kind: attackKind(name), secondary: false, or: !!or, atk: all[0], ...(all.length > 1 ? { its: all } : {}), dmg: dice ? `${dice}${d ? ' ' + sgn(d) : ''}` : '', note: [crit.replace('-', '–').replace(/x(\d)/, '×$1'), rest].filter(Boolean).join(', ') };
  });
  const acFx = E.filter(e => e.t === 'ac' && e.v != null).map(e => ({ src: e.src, type: e.type, v: e.v })); stack(acFx); const on = acFx.filter(p => p.on !== false), sum = l => l.reduce((t, p) => t + p.v, 0), nat = o.nat || 0;
  const cha = undead && rec.ab[0] == null ? up.Cha : 0; // an incorporeal creature's deflection bonus is its Charisma
  const ac = { parts: [{ src: 'Bestiary', v: rec.ac[0] }, ...changes([{ src: 'Dex', v: up.Dex }, { src: 'Cha (incorporeal)', v: cha }, { src: o.from, v: nat }]), ...acFx], total: rec.ac[0] + up.Dex + cha + nat + sum(on), touch: rec.ac[1] + up.Dex + cha + sum(on.filter(p => !['armor', 'natural', 'shield'].includes(p.type))), ff: rec.ac[2] + cha + nat + sum(on.filter(p => p.type !== 'dodge')) };
  const skills = rec.sk.map(([n, v]) => { const a = (D.skills.find(x => x.n === n) || {}).a || 'Int', st = stat([{ src: 'Bestiary', v }, ...changes([{ src: a, v: up[a] || 0 }])], t => lc(t) === 'skill:' + lc(n), E); return { n, total: st.total, parts: st.parts }; });
  const cmbUp = SIZE_ORDER.indexOf(rec.sz) <= 2 || was.Str == null ? up.Dex : up.Str;
  return { cls: s.key, pet: o.kind, n: s.n, hd: rec.hd, bab, size: rec.sz, abil, M, hp: { total: hp, avg: hp, up: hp, parts: hpParts }, save, attacks, hit: attacks.length, skills, perHD: 0, ranks: 0, feats: rec.ft.split(/,\s*(?![^(]*\))/).filter(Boolean), ac, init: stat([{ src: 'Bestiary', v: rec.init }, ...changes([{ src: 'Dex', v: up.Dex }])], t => t === 'init', E),
    cmb: rec.cmb + dBab + cmbUp, cmd: rec.cmd + dBab + up.Str + up.Dex + sum(on.filter(raisesCmd)), notes: condEffects(E).map(e => `${e.src}: ${e.txt}`), incLv: [], lines: [], speed: rec.sp, rec,
    special: [rec.se, rec.sa && `special attacks: ${rec.sa}`, rec.sq, rec.dr && `DR ${rec.dr}`, rec.im && `immune to ${rec.im}`, rec.re && `resist ${rec.re}`, rec.wk && `weakness: ${rec.wk}`, rec.reach && `reach ${rec.reach}`].filter(Boolean) };
}
const servantStats = name => SERVANT_STATS.find(r => r.n === name) || null;
function shadowCalc(R, s) {
  const own = { fort: 1, ref: 1, will: 3 }, rec = servantStats('Shadow'), c = printedCalc(R, s, rec, { kind: SERVANT_WORD.shadow, from: '', hp: Math.floor(R.hp.main / 2), bab: R.bab, base: R.baseSave, own, gear: false });
  c.attacks[0].note = 'Strength damage, touch attack; also hurts incorporeal creatures';
  c.special = ['Darkvision 60 ft.', 'Incorporeal: half damage from magic weapons and most spells, none from the rest; moves through walls', 'Undead immunities', '+4 on Will saves to halve damage from channeled positive energy', 'Cannot be turned or commanded', 'A creature dies when the Strength damage reaches its Strength score'];
  c.notes.push('It has your alignment and cannot create spawn. If it is destroyed or dismissed: Fortitude DC 15 or one permanent negative level, and no new shadow for 30 days.'); return c;
}

/** A creature as cohort: the levels it lacks up to the cohort's level are fighter levels (d10 Hit Dice, full attack bonus, good Fortitude). */
function beastCalc(R, s) {
  const rec = servantStats(petSet(s.key).creature), L = leadCalc(R); if (!rec || !rec.co) return { cls: s.key, pet: SERVANT_WORD.beast, none: true };
  const k = Math.max(0, L.max - rec.co), con = mod(rec.ab[2] ?? 10), up = { fort: k ? 2 + Math.floor(k / 2) : 0, ref: Math.floor(k / 3), will: Math.floor(k / 3) };
  const c = printedCalc(R, s, { ...rec, hd: rec.hd + k, hp: rec.hp + Math.floor(5.5 * k) + con * k, sv: ['fort', 'ref', 'will'].map((x, i) => rec.sv[i] + up[x]) }, { kind: SERVANT_WORD.beast, from: '', bab: rec.bab + k });
  c.levels = k; if (k) c.notes.push(`Counts as cohort level ${rec.co}; with ${k} fighter level${k > 1 ? 's' : ''} to reach ${L.max}. Hit points, attack bonus and saves are counted; its fighter feats are yours to pick (type what they add under Other effects).`);
  if (rec.co > L.max) c.notes.push(`${rec.n} counts as cohort level ${rec.co}; yours goes up to ${L.max}.`);
  if (L.by.beast) c.special.push(...[[1, compLevel() ? 'link, share spells' : ''], [3, 'evasion'], [6, 'devotion']].filter(([l, t]) => t && k >= l).map(x => x[1]));
  return c;
}

/* ----- fiendish servant ----- */
const fiendLevel = n => Math.min(9, 3 + Math.floor((n - 5) / 2)); // the summoning spell it copies
const fiendList = () => hasArch('Blighted Myrmidon') ? 'sna' : 'sm';
/** Whether the archetype lets this creature serve: by its alignment subtypes, or as a fiendish animal. */
function fiendFits(rec) {
  if (fiendList() === 'sna') return !!rec.sna; if (!rec.sm) return false;
  if (hasArch('Insinuator')) return /^outsider/.test(rec.ty); if (rec.tpl) return true;
  return /\bevil\b/.test(rec.ty) && (hasArch('Tyrant') ? /\blawful\b/ : /\bchaotic\b/).test(rec.ty);
}
const fiendChoices = n => { const L = fiendLevel(n), k = fiendList(); return SERVANT_STATS.filter(r => fiendFits(r) && r[k] <= L).sort((a, b) => b[k] - a[k] || a.n.localeCompare(b.n)); };
function fiendCalc(R, s, S = petSet(s.key)) {
  const rec = servantStats(S.creature); if (!rec) return { cls: s.key, pet: SERVANT_WORD.fiend, none: true };
  const adv = s.n >= 11, L = fiendLevel(s.n), k = fiendList(), int = rec.ab[3];
  const c = printedCalc(R, s, rec, { kind: SERVANT_WORD.fiend, from: 'Advanced (11th level)', nat: adv ? 2 : 0, adds: adv ? { Str: 4, Dex: 4, Con: 4, Int: int > 2 ? 4 : 0, Wis: 4, Cha: 4 } : {} });
  if (rec.tpl && k === 'sm') { const r = rec.hd >= 11 ? 15 : rec.hd >= 5 ? 10 : 5, dr = rec.hd >= 11 ? 10 : rec.hd >= 5 ? 5 : 0; c.special.push(`Fiendish: darkvision 60 ft., resist cold and fire ${r}${dr ? `, DR ${dr}/good` : ''}`, `Smite good once a day: ${sgn(Math.max(0, c.M.Cha))} on attacks, +${rec.hd} damage`); }
  const sr = Math.max(rec.sr || 0, s.n >= 15 ? s.n + 11 : 0); if (sr) c.special.push(`Spell resistance ${sr}`);
  if (adv && (rec.sa || '')) c.special.push('Save DCs of its own abilities +2 (advanced)');
  if (!fiendFits(rec) || rec[k] > L) c.notes.push(`${rec.n} is ${rec[k] ? `on the ${ordinal(rec[k])}-level list; your list is the ${ordinal(L)}` : 'not on your list'}${fiendFits(rec) ? '' : ', or its alignment does not fit'}.`);
  c.notes.push(`Call it as a full-round action, ${1 + Math.floor((s.n - 5) / 4)} time${s.n >= 9 ? 's' : ''} a day; it stays until it dies or you send it away. If it dies: 30 days or until you gain a level without it, with −1 on attack and damage rolls.`); return c;
}

/* ----- the card on the Class tab ----- */
PET_LOOK[SERVANT_WORD.corpse] = { name: c => `${c.body.n} ${CORPSE_VARIANTS[c.variant].n.toLowerCase()}`, kind: c => CORPSE_VARIANTS[c.variant].n };
PET_LOOK[SERVANT_WORD.shadow] = { name: () => 'Shadow', kind: () => 'undead (incorporeal)' };
PET_LOOK[SERVANT_WORD.beast] = PET_LOOK[SERVANT_WORD.fiend] = { name: c => c.rec.n, kind: c => `${c.rec.al} ${c.rec.ty}` };
function servantCard(cls) { return servantsHeld().filter(s => s.cls === cls).map(s => servantBox(s, R.pets[s.key])).join(''); }
function servantBox(s, c) {
  if (!c) return ''; const S = `pet.${s.key}`, title = cap(SERVANT_WORD[s.kind]);
  let h = `<div class="card" data-servant="${esc(s.key)}"><h2>${title}${c.none ? '' : `: ${esc(petName(s.key, c))} <span class="small mut">${esc(petKind(c))}, ${esc(c.size)}, ${c.hd} Hit Dice</span>`}</h2>${s.kind !== 'beast' ? guideCards(s.kind, R) : ''}<div class="row"><label>Name ${inp(S + '.name')}</label>${SERVANT_PICKS[s.kind](s, S)}</div>`;
  if (!c.none) h += petNumbers(s.key, c);
  if (s.kind === 'corpse') h += `<details data-corpses="${esc(s.key)}"><summary class="small">Good bodies at this level</summary><div></div></details>`;
  return h + `<p class="small">Other effects ${inp(S + '.effects', 'text', 'style="width:300px" placeholder="e.g. AC armor +4; attack profane +1"')}${s.kind === 'shadow' ? '' : ` · ${R.comp && !R.comp.none ? `Gear marked "companion" goes to your animal companion; type this creature's items here.` : 'Gear marked "companion" on the Gear tab applies here.'}`}</p></div>`;
}
const SERVANT_PICKS = {
  shadow: () => '', beast: () => '',
  corpse(s, S) { const v = corpseVariant(s), id = `corpses-${CORPSE_VARIANTS[v].of}`;
    datalist(id, `${s.limit}|${v}`, () => CORPSES.map(corpseRec).filter(b => corpseFits(s, b, v)).map(b => `<option value="${esc(b.n)}" label="${esc(`${b.size}, ${corpseHD(b, v)} HD, Str ${b.Str}`)}"></option>`).join(''));
    const c = R.pets[s.key];
    return `<label>Made into ${sel(S + '.variant', Object.entries(CORPSE_VARIANTS).filter(([, V]) => !s.only || V.of === s.only).map(([k, V]) => [k === s.only ? '' : k, V.n]))}</label><label>From the body of <input list="${id}" data-p="${esc(S)}.body" value="${esc(petSet(s.key).body || '')}" placeholder="search a creature…" style="width:200px"></label>
      <span class="small mut">up to ${corpseLimit(s, v)} Hit Dice <span class="pill p-ask" title="Which bodies you can find is up to your GM.">ASK YOUR GM</span></span>${c.armed ? `<label>Attacks with ${sel(S + '.fight', [['', 'whatever is better'], ['weapon', 'its weapon'], ['natural', 'natural attacks']])}</label>` : ''}
      <label title="Undead made inside a desecrate spell have more hit points">Raised in ${sel(S + '.unholy', [['', 'an ordinary place'], ['1', 'a desecrate (+1 hp per HD)'], ['2', 'a desecrate with an altar (+2 hp per HD)']])}</label>`; },
  fiend(s, S) { const k = fiendList(), by = {}; for (const r of fiendChoices(s.n)) (by[r[k]] = by[r[k]] || []).push(r);
    const now = petSet(s.key).creature || ''; return `<label>Creature <select data-p="${esc(S)}.creature"><option value="">choose…</option>${Object.keys(by).sort((a, b) => b - a).map(l => `<optgroup label="${k === 'sm' ? 'Summon Monster' : "Summon Nature's Ally"} ${l}">${by[l].map(r => `<option value="${esc(r.n)}"${r.n === now ? ' selected' : ''}>${r.tpl && k === 'sm' ? 'Fiendish ' : ''}${esc(r.n)}</option>`).join('')}</optgroup>`).join('')}${now && !fiendChoices(s.n).some(r => r.n === now) ? `<option selected>${esc(now)}</option>` : ''}</select></label>`; },
};
/** The list of good bodies is worked out when it is opened. */
document.addEventListener('toggle', e => {
  const d = e.target; if (!d.open || !d.dataset || !d.dataset.corpses) return; const s = servantsHeld().find(x => x.key === d.dataset.corpses); if (!s) return;
  const foe = usualFoe(s.n)[0], now = petSet(s.key).body;
  d.lastElementChild.innerHTML = `<table class="cmp small"><tr><th>Body</th><th class="n">HD</th><th>Attacks</th><th class="n">Damage a round</th><th class="n">HP</th><th class="n">AC</th><th></th></tr>${corpseBest(R, s).map(x => `<tr><th>${esc(x.body.n)}<br><span class="mut">${esc(x.body.size)} ${esc(x.body.type)}</span></th><td class="n">${x.c.hd}</td><td>${compAttackText(x.c)}</td><td class="n">${x.dmg.toFixed(1)}</td><td class="n">${x.c.hp.total}</td><td class="n">${x.c.ac.total}</td><td>${lc(x.body.n) === lc(now) ? '<span class="ok">✓</span>' : `<button type="button" class="btn" data-corpse="${esc(x.body.n)}" data-of="${esc(s.key)}">Use</button>`}</td></tr>`).join('')}</table><p class="small mut">Damage: the average of a full attack against AC ${foe}, the usual monster of level ${s.n} (a staggered zombie: one attack). Sorted by damage and staying power together.</p>`;
}, true);
document.addEventListener('click', e => { const b = e.target.closest('[data-corpse]'); if (!b) return; const P = C.pet = C.pet || {}; (P[b.dataset.of] = P[b.dataset.of] || {}).body = b.dataset.corpse; render(); });
/** Steps still open: which body, which creature. */
const servantTodo = cls => servantsHeld().filter(s => s.cls === cls && s.kind !== 'shadow').map(s => { const f = s.kind === 'corpse' ? 'body' : 'creature'; return { tab: 'class', t: `${cls}: choose your ${SERVANT_WORD[s.kind]}`, done: !!petSet(s.key)[f], focus: `[data-p="${CSS.escape(`pet.${s.key}.${f}`)}"]` }; });
/** Quick build: the best body or the strongest creature of the highest list, unless one is chosen. */
function quickServants(put) {
  for (const s of servantsHeld()) { const S = petSet(s.key);
    if (s.kind === 'corpse' && !S.body) { const b = corpseBest(R, s, 1)[0]; if (b) put(`pet.${s.key}.body`, 'Corpse companion', b.body.n); }
    if (s.kind === 'fiend' && !S.creature) { const list = fiendChoices(s.n), foe = usualFoe(s.n)[0], was = (C.pet || {})[s.key], score = r => servantAverage(fiendCalc(R, s, { creature: r.n }), foe) * Math.sqrt(r.hp); const top = list.reduce((a, r) => !a || score(r) > score(a) ? r : a, null); if (top) put(`pet.${s.key}.creature`, 'Fiendish servant', top.n); } }
}
