/* ---------- a familiar's own numbers ----------
   familiarCalc(R) turns the printed creature (D.familiars) into the character's familiar. What a familiar changes: half the
   master's hit points, the master's base attack bonus with the better of Strength and Dexterity, the better base saves and skill
   ranks, more natural armor, Intelligence. On top: its archetypes (75-familiar-archetypes.js), what the master's class, feats and
   race add (75-familiar-gifts.js), gear marked for it and other effects. What isn't changed stays exactly as printed.
   famBody() is the part that depends on size and scores, so that a mauler's battle form uses the same sums. */
const FAM_CLASS_SKILLS = ['Acrobatics', 'Climb', 'Fly', 'Perception', 'Stealth', 'Swim'];
/** What a familiar can do by the master's level: [level, text, except for improved familiars?]. */
const FAM_SPECIAL = [[1, 'Improved evasion'], [1, 'Share spells'], [1, 'Empathic link (1 mile)'], [3, 'Deliver touch spells'], [5, 'Speak with master'], [7, 'Speak with animals of its kind', true], [11, 'Spell resistance'], [13, 'Scry on familiar']];
const FAM_SKILL_SIZE = { Stealth: { Fine: 16, Diminutive: 12, Tiny: 8, Small: 4 }, Fly: { Fine: 8, Diminutive: 6, Tiny: 4, Small: 2 } };
const FAM_REACH = { Fine: 0, Diminutive: 0, Tiny: 0 };
const sizeAt = s => SIZE_ORDER.indexOf(s), famSmall = s => sizeAt(s) <= 2; // Tiny and smaller: Dexterity for maneuvers, no reach

/** The damage of one attack: printed text with the dice grown and the bonus moved by what changed. */
function famDamage(text, steps, more) {
  const plain = String(text || '').replace(/^\(|\)$/g, ''), m = /^(\d+(?:d\d+)?)((?:[+-]\d+)?)(?![d\d])/.exec(plain); if (!m || !/d/.test(m[1]) || (!steps && !more)) return plain;
  let die = m[1]; for (let i = 0; i < steps; i++) die = DIE_UP[die] || die; const v = +(m[2] || 0) + more;
  return `${die}${v ? (v > 0 ? '+' : '') + v : ''}${plain.slice(m[0].length)}`;
}
/** Size, scores, armor class, attacks and maneuvers. o: { M (printed modifiers), total (scores now), size, E, adj (natural armor), G, feats, bab }. */
function famBody(r, o) {
  const { M, total, size, E, adj, G, feats, bab } = o, now = a => total[a] == null ? 0 : mod(total[a]), d = a => now(a) - M[a], grown = sizeAt(size) - sizeAt(r.size), dz = i => (SIZES[size] || [0, 0])[i] - (SIZES[r.size] || [0, 0])[i];
  const sum = ps => ps.reduce((t, p) => t + p.v, 0), fxOf = t => stat([], x => x === t, E).total, has = n => feats.some(f => lc(f.replace(/\s*\(.*\)$/, '')) === n);
  const acFx = E.filter(e => e.t === 'ac' && e.v != null).map(e => ({ src: e.src, type: e.type, v: e.v })); stack(acFx); const on = acFx.filter(p => p.on);
  const nat = [{ src: `Natural armor (master level ${o.lv})`, v: adj, type: 'natural', on: true }, ...G.nat.map(x => ({ ...x, type: 'natural', on: true }))], natural = sum(nat);
  const ac = { total: r.ac[0] + natural + d('Dex') + dz(0) + sum(on), parts: [{ src: `${r.st || r.n}, as printed`, v: r.ac[0], type: 'base', on: true }, ...nat, ...(d('Dex') ? [{ src: 'Dex change', v: d('Dex'), type: 'dex', on: true }] : []), ...(dz(0) ? [{ src: `Size: ${size}`, v: dz(0), type: 'size', on: true }] : []), ...acFx],
    touch: r.ac[1] + d('Dex') + dz(0) + sum(on.filter(p => !['armor', 'natural', 'shield'].includes(p.type))), ff: r.ac[2] + natural + dz(0) + Math.min(0, now('Dex')) - Math.min(0, M.Dex) + sum(on.filter(p => p.type !== 'dodge')) };
  // attacks: base attack bonus and the better of Str and Dex take the place of what the printed bonus was made with; Strength counts 1½ times for an only natural attack, half for a secondary one
  const finesse = /weapon finesse/i.test(r.feats), used = finesse ? Math.max(M.Dex, M.Str) : M.Str, better = Math.max(now('Str'), now('Dex')), hit = fxOf('attack'), dmgFx = fxOf('damage');
  const natural1 = n => /^(bite|claw|gore|slam|sting|talon|hoof|pincer|tail|tentacle|tendril|wing|blade|hook|kick|butt|touch)/.test(attackKind(n)), count = n => +(/^\d+/.exec(n) || [1])[0], all = [...r.atk.map(a => a[0]), ...G.attacks.map(a => a.n)];
  /** Strength in the damage of attack n, among the attacks of a body; heavy: attacks that count it 1½ times anyway. */
  const share = (names, heavy) => { const nat = names.filter(natural1), one = nat.reduce((t, n) => t + count(n), 0) === 1, kinds = new Set(nat.map(attackKind)); return (m, n) => m <= 0 ? m : Math.floor(m * (!natural1(n) ? 1 : one || heavy.includes(attackKind(n)) ? 1.5 : kinds.size > 1 && !PRIMARY_NATURAL.test(attackKind(n)) ? 0.5 : 1)); };
  const was = share(r.atk.map(a => a[0]), []), str = share(all, G.heavy), only = all.filter(natural1).reduce((t, n) => t + count(n), 0) === 1;
  const forKind = (f, n) => natural1(n) && feats.some(x => lc(x.replace(/\s*\(.*\)$/, '')) === f && (/^natural/i.test(featParam(x)) || (f === 'weapon focus' && C.eitr && !featParam(x)) || (featParam(x) ? attackKind(featParam(x)) === attackKind(n) : attackKind(n) === attackKind(all[0]))));
  const steps = n => Math.max(0, grown) + G.dice + (forKind('improved natural attack', n) ? 1 : 0) + (G.up.some(u => u && attackKind(u) === attackKind(n)) ? 1 : 0), plus = n => forKind('weapon focus', n) ? 1 : 0, hurt = n => dmgFx + (forKind('weapon specialization', n) ? 2 : 0);
  const attacks = [...r.atk.map(([n, v, dmg]) => ({ n, atk: v - r.bab + bab - used + better + hit + dz(0) + plus(n), dmg: famDamage(dmg, steps(n), str(now('Str'), n) - was(M.Str, n) + hurt(n)), note: '' })),
    ...G.attacks.map(a => { const sec = a.secondary && all.length > 1; return { n: a.n, secondary: sec, atk: bab + better + (SIZES[size] || [0])[0] + hit + plus(a.n) - (sec ? has('multiattack') ? 2 : 5 : 0), dmg: famDamage(a.die, steps(a.n), str(now('Str'), a.n) + hurt(a.n)), note: '' }; }),
    ...(r.rng || []).map(([n, v, dmg]) => ({ n, ranged: true, atk: v - r.bab + bab + d('Dex') + hit + dz(0), dmg: famDamage(dmg, 0, Math.min(0, now('Str')) - Math.min(0, M.Str)), note: 'ranged' }))];
  const man = (s, m) => famSmall(s) ? m('Dex') : m('Str'), cmdFx = acFx.filter(raisesCmd).reduce((t, p) => t + p.v, 0);
  return { size, ac, attacks, M: Object.fromEntries(ABIL.map(a => [a, now(a)])), touch: bab + better + (SIZES[size] || [0])[0] + hit, only,
    cmb: r.cmb - r.bab + bab - man(r.size, a => M[a]) + man(size, now) + dz(1) + fxOf('cmb'), cmd: r.cmd - r.bab + bab + d('Str') + d('Dex') + dz(1) + cmdFx + fxOf('cmd') };
}
/** Save DCs in a familiar's own abilities go by your level instead of its Hit Dice, when that is more (Familiars: "use the master's character level"). */
const famDC = (text, own, hd) => String(text || '').replace(/\bDC (\d+)/g, (_, n) => `DC ${+n + Math.floor(hd / 2) - Math.floor(own / 2)}`);
/** Power Attack for it: attack and damage, or null when it can't (no feat, no attack). The Elephant in the Room gives it to everyone with a base attack bonus. */
function famPower(c) {
  const best = c.attacks.find(a => !a.ranged && a.dmg); if (!best || c.bab < 1 || !(eitrOn() || c.featList.some(f => /^power attack\b/i.test(f)))) return null;
  const k = 1 + Math.floor(c.bab / 4); return { atk: -k, dmg: c.single ? 3 * k : 2 * k };
}
function familiarCalc(R) {
  const F = familiarOf(); if (!F) return null; const r = F.rec, S = C.fam || {}; if (!r) return Object.assign(F, { none: true });
  R_MOD = R.mod; const X = famArchCalc(F), G = famGifts(F); // 75-familiar-archetypes.js, 75-familiar-gifts.js
  const M = Object.fromEntries(ABIL.map((a, i) => [a, r.abil[i] == null ? 0 : mod(r.abil[i])])), step = Math.ceil(F.lv / 2), byArch = X.list.reduce((v, x) => x.rule.armor ? x.rule.armor(F.lv, v, x.v) : v, step), adj = G.armor ? G.armor(byArch) : byArch, int = Math.max(5 + step, r.abil[3] || 0), E = parseEffects(S.effects, 'Other');
  const featList = [...new Set([...String(r.feats || '').split(/,\s*/), ...X.feats, ...(X.self && !/alertness/i.test(r.feats) ? ['Alertness'] : []), ...G.feats.map(f => f[0])].filter(Boolean))];
  E.push(...G.fx); for (const [f, src] of G.feats) if (!String(r.feats).split(/,\s*/).some(x => lc(x) === lc(f))) E.push(...parseEffects(featPlainEffect(f, ranksIn), `${src}: ${f}`).filter(e => e.t !== 'hp'));
  for (const x of X.list) if (x.rule.fx) E.push(...parseEffects(x.rule.fx(F.lv, x.v, F), `Archetype: ${x.n}`));
  if (X.self === true && r.fx) E.push(...parseEffects(r.fx, 'Its own bonus, kept for itself')); if (X.self) E.push(...parseEffects('skill:Perception +2; skill:Sense Motive +2', 'Alertness'));
  if ((!R.comp || R.comp.none) && !Object.keys(R.pets || {}).length) E.push(...companionGearFx());
  // scores
  const printed = Object.fromEntries(ABIL.map((a, i) => [a, r.abil[i]])), setBy = Object.assign({}, ...X.list.map(x => x.rule.abil ? Object.fromEntries(Object.entries(x.rule.abil(F.lv, printed, 5 + step)).map(([a, v]) => [a, [v, x.n]])) : {}));
  const own = r.abil.map((v, i) => setBy[ABIL[i]] ? setBy[ABIL[i]][0] : i === 3 ? int : v), abil = Object.fromEntries(ABIL.map((a, i) => [a, own[i] == null ? { total: null, parts: [] } : stat([{ src: setBy[a] ? `Archetype: ${setBy[a][1]}` : a === 'Int' ? `Familiar of a ${ordinalOf(F.lv)}-level master` : r.st || r.n, v: own[i] }, ...G.abil.filter(x => x.a === a).map(({ src, v }) => ({ src, v }))], t => t === a, E)]));
  const total = Object.fromEntries(ABIL.map(a => [a, abil[a].total])), now = a => total[a] == null ? 0 : mod(total[a]), d = a => now(a) - M[a], IntM = now('Int');
  const half = Math.floor(R.hp.main / 2), hpBy = X.list.find(x => x.rule.hp && x.rule.hp(R, half, F.lv) !== half), hpBase = hpBy ? hpBy.rule.hp(R, half, F.lv) : half;
  const hp = stat([{ src: hpBy ? `Archetype: ${hpBy.n}` : `Half of your ${R.hp.main} hit points, rounded down`, v: hpBase }], t => t === 'hp', E);
  const body = { M, total, size: r.size, E, adj, G, feats: featList, bab: R.bab, lv: F.lv }, B = famBody(r, body);
  const save = Object.fromEntries([['fort', 'Con'], ['ref', 'Dex'], ['will', 'Wis']].map(([k, a], i) => { const mine = R.baseSave[k] > r.base[i], other = r.saves[i] - r.base[i];
    return [k, stat([{ src: mine ? 'Your base save' : 'Its own base save', v: mine ? R.baseSave[k] : r.base[i] }, { src: `${a} and feats`, v: other + d(a) }], t => t === k || t === 'saves', E)]; }));
  // skills
  const ranks = s => X.took[FA_RANKS] ? sageRanks(X, F, s) : Math.max(ranksIn(s), G.ranksOf[s] || 0);
  const names = [...new Set([...Object.keys(r.sk), ...allSkillNames().filter(s => (famIsClassSkill(X, s) && ranks(s)) || (X.took[FA_RANKS] && (/^Knowledge/.test(s) || ranks(s)))), ...E.filter(e => /^skill:/.test(e.t) && /^Archetype|^Its own|^Alertness|^Evolution/.test(e.src) && !/^skill:(Knowledge|Perform)$/.test(e.t)).map(e => e.t.slice(6)), ...FAM_CLASS_SKILLS.filter(s => ranksIn(s) && (s !== 'Fly' || /\bfly\b/.test(r.sp))), ...allSkillNames().filter(s => ranks(s) && /^(Sense Motive|Knowledge|Spellcraft|Survival|Use Magic Device|Bluff|Diplomacy|Intimidate|Linguistics|Appraise|Heal|Escape Artist|Sleight of Hand)/.test(s))])];
  const skills = names.map(s => { const a = (D.skills.find(x => lc(x.n) === lc(s)) || D.skills.find(x => lc(x.n) === lc(s.replace(/ \(.*$/, ''))) || {}).a || 'Int', [v, had] = r.sk[s] || [M[a] + ((FAM_SKILL_SIZE[s] || {})[r.size] || 0), 0], mine = Math.min(C.level, ranks(s)), best = Math.max(mine, had), cs = best && ((FAM_CLASS_SKILLS.includes(s) && !had) || (famIsClassSkill(X, s) && !FAM_CLASS_SKILLS.includes(s))) ? 3 : 0;
    const shift = a === 'Int' ? IntM - M.Int : d(a), st = stat([{ src: r.sk[s] ? `${r.st || r.n}, as printed` : a, v: v }, ...(best > had ? [{ src: X.took[FA_RANKS] || G.ranksOf[s] ? `Its own ranks (${mine}) in place of ${had}` : `Your ranks (${mine}) in place of its ${had}`, v: best - had }] : []), ...(cs ? [{ src: 'Class skill', v: 3 }] : []), ...(shift ? [{ src: `${a} change`, v: shift }] : [])], t => lc(t) === 'skill:' + lc(s) || (/^skill:(knowledge|perform)$/i.test(t) && lc(s).startsWith(lc(t).slice(6))), E);
    return { n: s, total: st.total, parts: st.parts }; });
  const special = FAM_SPECIAL.filter(([l, t, plain]) => l <= F.lv && !(plain && r.min) && !F.lacks.includes(t) && !X.lacks.some(f => t.startsWith(f))).map(([, t]) => t === 'Spell resistance' ? `Spell resistance ${F.lv + 5}` : t);
  special.push(...X.list.flatMap(x => x.rule.lines ? x.rule.lines(F.lv, x.v, F, now, a => total[a]).filter(([l]) => l <= F.lv).map(([, t]) => t) : []));
  const speed = G.speeds.reduce((s, f) => f(s), X.list.reduce((s, x) => x.rule.speed ? x.rule.speed(s, x.v, F.lv) : s, r.sp)), hd = Math.max(C.level, r.hd);
  const form = X.list.map(x => x.rule.form && x.rule.form(F.lv, F, total)).find(Boolean), c = Object.assign(F, { X, G, name: S.name || '', hd, abil, M: B.M, hp, ac: B.ac, save, attacks: B.attacks, single: B.only, touchAtk: B.touch, skills, special, bab: R.bab, speed, featList, feats: featList.join(', '), size: r.size, init: stat([{ src: `${r.st || r.n}, as printed`, v: r.init + d('Dex') }], t => t === 'init', E),
    cmb: B.cmb, cmd: B.cmd, type: G.type || (/^(animal|vermin)\b/.test(r.type) ? 'magical beast' : r.type), gift: F.weak || X.self === true || famChanges().some(x => x.gift && !x.gift(2)) ? '' : r.gift || '', giftFx: familiarGift(F), alert: familiarAlert(F), notes: [r.note && `${r.st}: ${r.note}`, ...famChanges().map(x => x.note)].filter(Boolean),
    from: G.lines, sa: G.noSpecials ? '' : famDC(r.sa, r.hd, hd), poison: G.noSpecials ? '' : famDC(r.psn, r.hd, hd), form: form ? Object.assign(form, famBody(r, { ...body, size: form.size, total: { ...total, ...form.total } })) : null });
  c.power = famPower(c); if (c.form) c.form.power = famPower({ ...c, attacks: c.form.attacks }); return c;
}
/** Ranks of a sage's own: two per master level, full in up to two skills it studies (C.fam.archPick.Sage), Knowledge (arcana) and (planes) until chosen. */
function sageRanks(X, F, s) {
  const x = X.list.find(y => y.n === 'Sage'), names = ((x && x.v) || 'Knowledge (arcana), Knowledge (planes)').split(/,\s*(?![^(]*\))/).map(n => lc(n.trim())).filter(Boolean).slice(0, 2);
  return names.includes(lc(s)) ? F.lv : 0;
}
