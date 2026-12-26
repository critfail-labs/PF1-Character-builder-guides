/* ---------- effects mini-language ---------- */
/* "Cha enhancement +6; saves resistance +4; AC armor +4; maxdex =6; skill:Perform (oratory) racial +2". Endings:
     vs X / when X (also about, against, among, in, on or with X)
                     the bonus counts only then: "saves +2 vs poison", "skill:Stealth +4 when in forests". It gets the target
                     "cond:saves", which no total matches, and is listed under the saves on the sheet (condEffects).
                     For damage reduction it is what overcomes it: "dr =5 vs cold iron".
     stacks          adds to other bonuses of its type: "ac natural +1 stacks" (an increase of the natural armor you have)
     enhances        an enhancement to natural armor, as an amulet gives: "ac natural +2 enhances"
   Defenses and senses: "resist:fire =10", "immune:poison =1", "sr =21", "sense:darkvision =60", "sense:darkvision +30", "sense:scent =0". */
function normTarget(t) {
  t = t.trim(); const l = lc(t);
  for (const a of ABIL) if (l === lc(a)) return a;
  if (ABIL_FULL[l]) return ABIL_FULL[l];
  if (l.startsWith('skill:')) return 'skill:' + t.slice(6).trim();
  return l;
}
const SKILL_NAMES = new Set(D.skills.map(s => lc(s.n)));
function parseEffects(str, src) {
  const out = []; if (!str) return out;
  for (let part of String(str).split(/;|\n/)) {
    part = part.trim().replace(/−/g, '-'); if (!part) continue;
    const end = /^(.*[+=-]\s*\d+)\s+(?:(stacks|enhances)|(vs|when|about|against|among|in|on|with)\s+(.+))$/i.exec(part);
    if (end) { const e = parseEffects(end[1], src)[0]; if (/^(checks|rolls)$/.test(e.type || '') && e.t !== 'concentration') { e.t = `${Object.keys(ABIL_FULL).find(k => ABIL_FULL[k] === e.t) || e.t} ${e.type}`; e.type = 'untyped'; } // "caster level checks +2 vs spell resistance"
      out.push(e.bad ? { t: '?', bad: part, src } : end[2] ? { ...e, [end[2] === 'stacks' ? 'own' : 'enh']: true } : e.t === 'dr' ? { ...e, vs: end[4] } : { ...e, t: 'cond:' + e.t, cond: `${lc(end[3])} ${end[4]}` }); continue; }
    let m = /^(.+?)\s*=\s*(-?\d+)$/.exec(part);
    if (m) { out.push({ t: normTarget(m[1]), set: +m[2], src }); continue; }
    m = /^(.+?)\s*=\s*(\d+)\s*\+\s*level$/i.exec(part); // "sr =6+level"
    if (m) { out.push({ t: normTarget(m[1]), set: +m[2] + C.level, src }); continue; }
    m = /^(.+?)\s+(?:([a-z]+)\s+)?([+-]\d+)$/i.exec(part);
    // "skill:Sense Motive +2": the last word is part of the skill's name, not a bonus type
    if (m && m[2] && /^skill:/i.test(m[1]) && SKILL_NAMES.has(lc(m[1].slice(6) + ' ' + m[2]))) m = [m[0], m[1] + ' ' + m[2], '', m[3]];
    if (m) out.push({ t: normTarget(m[1]), type: lc(m[2] || 'untyped'), v: +m[3], src });
    else out.push({ t: '?', bad: part, src });
  }
  return out;
}
/** The bonuses that count only sometimes, ready to show: [{ txt: "+2 saves vs poison", src }]. The same bonus type for the same case shows its best. */
const COND_NAMES = { saves: 'saves', fort: 'Fortitude', ref: 'Reflex', will: 'Will', ac: 'AC', init: 'initiative', attack: 'attack', damage: 'damage', cmb: 'CMB', cmd: 'CMD', speed: 'speed' };
function condEffects(E) {
  const best = new Map();
  for (const e of E) {
    if (!e.cond || !(e.v || e.set)) continue; const t = e.t.slice(5), k = [t, e.type, e.cond, STACKING.has(e.type) || e.own ? e.src : ''].join('|'), v = e.v != null ? e.v : e.set;
    if (!best.has(k) || best.get(k).v < v) best.set(k, { v, src: e.src, txt: `${e.v != null ? sgn(v) : v} ${COND_NAMES[t] || t.replace(/^\w+:/, '')} ${e.cond}` });
  }
  return [...best.values()];
}
// Derive an effect string from rules text for simple, common wordings. Shown to the user and editable.
// asBefore42: as v0.41 and older read it, with "Fortitude saves against poison" counted on every Fortitude save (the save update in 10-model.js)
function deriveEffect(text, asBefore42) {
  if (!text) return '';
  const out = []; const t = text.replace(/\s+/g, ' ');
  const end = asBefore42 ? '' : '( saves| saving throws)?$', isSave = (w, x) => new RegExp('^' + w + end).test(x);
  const re = /\+(\d+) (\w+) bonus on (?:all )?([A-Za-z ()]+?)(?: checks| saving throws| saves)?[.,;]/g;
  for (const m of t.matchAll(re)) {
    const v = m[1], type = m[2], what = lc(m[3]);
    const pair = /^(\w+) and (\w+)$/.exec(what); // "concentration and initiative checks"
    if (pair && pair.every((w, i) => !i || ['concentration', 'initiative'].includes(w))) { for (const w of pair.slice(1)) out.push(`${w === 'initiative' ? 'init' : w} ${type} +${v}`); continue; }
    if (what === 'initiative') out.push(`init ${type} +${v}`);
    else if (what === 'concentration') out.push(`concentration ${type} +${v}`);
    else if (what === 'saving throws' || what === 'all saving throws' || what === 'all') out.push(`saves ${type} +${v}`);
    else if (isSave('fortitude', what)) out.push(`fort ${type} +${v}`);
    else if (isSave('reflex', what)) out.push(`ref ${type} +${v}`);
    else if (isSave('will', what)) out.push(`will ${type} +${v}`);
    else { const sk = D.skills.find(s => lc(s.n) === what); if (sk) out.push(`skill:${sk.n} ${type} +${v}`); }
  }
  // skill lists, and a skill whose sentence goes on: "+1 trait bonus on Bluff, Knowledge (local), and Sense Motive checks",
  // "+1 trait bonus on Stealth checks and Stealth is a class skill". Every name must be a skill; "or" (a choice) and
  // conditions ("checks to...", "checks in...") are left for the player.
  for (const m of t.matchAll(/\+(\d+) (\w+) bonus on (?:all )?([A-Z][A-Za-z ()',]*?) (?:skill )?checks(?=[.;]|,? and |, but )/g)) {
    if (/ or /.test(m[3])) continue;
    const items = m[3].split(/,\s*(?:and\s+)?|\s+and\s+/).map(x => x.trim()).filter(Boolean);
    const sks = items.map(x => D.skills.find(s => lc(s.n) === lc(x)));
    if (sks.every(Boolean)) for (const sk of sks) { const e = `skill:${sk.n} ${m[2]} +${m[1]}`; if (!out.includes(e)) out.push(e); }
  }
  // race builder movement: "+10 foot bonus to their base speed" (Fast, Quadruped; untyped, so picks stack),
  // "+10 foot bonus to their swim speed" (Powerful Swimmer), "a climb speed of 20 feet" (Climb, Swim, Burrow, Flight)
  const bs = /\+(\d+) foot bonus to their base speed/.exec(t); if (bs) out.push(`speed +${bs[1]}`);
  const ms = /\+(\d+) foot bonus to their (climb|swim|burrow|fly) speed/.exec(t); if (ms) out.push(`speed:${ms[2]} +${ms[1]}`);
  for (const m of t.matchAll(/\b(?:gain|have) an? (climb|swim|burrow|fly) speed of (\d+) feet/g)) out.push(`speed:${m[1]} =${m[2]}`);
  const na = /\+(\d+) natural armor bonus/.exec(t); if (na) out.push(`AC natural +${na[1]}`); // race builder: natural armor traits (they stack)
  return out.join('; ');
}

/* known feat effects (benefits checked against the feat text in the reference data) */
/** Everything a feat does to the numbers: what it always gives, then what it gives only sometimes (34-feat-sometimes.js). */
function featEffect(name, ranksOf) {
  const hb = hbFeatFx(name); if (hb != null) return hb; // a homebrew feat: its pack's effects
  return [featPlainEffect(name, ranksOf), featSometimes(name)].filter(Boolean).join('; ');
}
function featPlainEffect(name, ranksOf) {
  const own = featOwnEffect(name, ranksOf); if (own != null) return own; // feats whose text needs a reader (34-feat-rules.js)
  const b = lc(name.replace(/\s*\(.*\)$/, '')), p = featParam(name), rec = findFeat(name);
  if (rec && rec.fx && !(b === 'wilding senses' && hasFeat('Alertness'))) // plain bonuses read from the feat's text (build_data.py feat_fx)
    return rec.up ? rec.fx.split('; ').map(x => { const m = /^skill:(.+?)((?: [a-z]+)?) \+\d+$/.exec(x); return m && ranksOf(m[1]) >= 10 ? `skill:${m[1]}${m[2]} +${rec.up}` : x; }).join('; ') : rec.fx;
  switch (b) {
    case 'improved initiative': return 'init +4';
    case 'accomplished sneak attacker': return 'sneak +1';
    case 'iron will': return 'will +2';
    case 'lightning reflexes': return 'ref +2';
    case 'great fortitude': return 'fort +2';
    case 'dodge': return 'AC dodge +1';
    case 'shield focus': case 'greater shield focus': return shieldFocusEffect(); // 32-class-bonuses.js
    case 'extra performance': return 'perf +6';
    case 'spell focus': case 'greater spell focus': return p ? `spelldc:${lc(p)} +1` : '';
    // two skills the player names: "Scholar (arcana, history)", "Prodigy (Craft (alchemy), Perform (sing))"
    case 'scholar': case 'prodigy': { const said = lc(name.slice(b.length)), kinds = b === 'scholar' ? /^Knowledge/ : /^(Craft|Perform|Profession)/;
      return allSkillNames().filter(n => kinds.test(n) && /\(/.test(n) && said.includes(lc(/\((.*)\)/.exec(n)[1]))).slice(0, 2).map(n => `skill:${n} +${ranksOf(n) >= 10 ? 4 : 2}`).join('; '); }
    case 'skill focus': { if (!p) return ''; const sk = matchSkillName(p); return sk ? `skill:${sk} +${(ranksOf(sk) >= 10) ? 6 : 3}` : ''; }
  }
  return '';
}
function matchSkillName(p) { const l = lc(p); const all = allSkillNames(); return all.find(s => lc(s) === l) || D.skills.map(s => s.n).find(s => lc(s) === l) || null; }
