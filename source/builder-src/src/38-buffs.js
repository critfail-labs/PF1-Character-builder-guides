/* ---------- buffs and debuffs: what the active ones do ----------
   C.play.buffs holds what is on now: [{ n, v?, pick?, fx? }]. n: the name in BUFFS (38-buffs-data.js), or any spell or text of
   the player's own; v and pick: what the player set (left out: the usual value); fx: effects of its own, which count instead of
   the table's. Like conditions, buffs live in TABLE (38-table-effects.js): tableCalc() works the whole character out again with
   them, and the character's own numbers never change, so ending a buff brings back exactly what was there.
   The screen part is 94-buffs.js, the values for a linked Roll20 sheet 86-roll20-buffs.js. */
const BUFF = new Map(BUFFS.map(([n, group, fx, t, more]) => [lc(n), { n, group, fx, t, bad: group === 'Harmful', ...more }]));
const buffRec = b => BUFF.get(lc(b.n)) || { n: b.n, group: '', fx: b.fx || '', t: '' };
const ownCasterLevel = () => Math.max(0, ...casterInfos().map(ci => ci.parts.reduce((t, p) => t + p.v, 0))) || C.level;
/** The number a buff asks for: { label, start }, or null. */
function buffAsk(rec) {
  const a = rec.ask; if (!a) return null;
  if (Array.isArray(a)) return { label: a[0], start: a[1] };
  const cls = /^lv:(.+)/.exec(a); return cls ? { label: cls[1] + ' level', start: levelsIn(cls[1]) || C.level } : { label: 'Caster level', start: ownCasterLevel() };
}
const buffPicks = rec => typeof rec.pick === 'function' ? rec.pick() : rec.pick || [];
/** An active buff with everything filled in: { b, rec, n, v, pick, fx (text) }. */
function buffNow(b) {
  const rec = buffRec(b), ask = buffAsk(rec), v = ask ? (b.v != null && b.v !== '' ? +b.v : ask.start) : 0, pick = rec.pick ? b.pick || buffPicks(rec)[0] : '';
  return { b, rec, n: rec.n, v, pick, fx: b.fx != null ? b.fx : typeof rec.fx === 'function' ? rec.fx(v, pick) : rec.fx };
}
const buffLabel = x => x.n + (x.pick && x.pick !== 'All of them' ? ` (${x.pick})` : '');
const buffsOn = () => (playState().buffs || []).map(buffNow);

/* ----- in the calculation (TABLE.buffs holds buffNow() rows) ----- */
const tableBuffs = () => (TABLE && TABLE.buffs) || [];
const buffFlag = k => tableBuffs().some(x => x.rec[k]);
/** Size steps from the active buffs: the largest up and the largest down; two that enlarge don't add up. */
function buffGrow() {
  const steps = tableBuffs().map(buffSteps); return Math.max(0, ...steps) + Math.min(0, ...steps);
}
function buffSteps({ rec, v, pick }) {
  const g = typeof rec.grow === 'function' ? rec.grow(v, pick) : rec.grow || 0;
  return typeof g === 'string' ? SIZE_ORDER.indexOf(g) - SIZE_ORDER.indexOf(sizeNameNow() || 'Medium') : g;
}
/** Effects of the active buffs (tableEffects). */
const buffEffects = () => tableBuffs().flatMap(x => { const k = buffSteps(x); return parseEffects([x.fx, k ? growFx(k) : ''].filter(Boolean).join('; '), buffLabel(x)); });
/** One attack row with the active buffs on it (finishRows). Haste counts once, however many things give it. */
function buffRow(x, R) {
  let y = x, quick = TABLE.opts.includes('Haste');
  for (const { rec, v, pick, n } of tableBuffs()) {
    const m = rec.row && rec.row(y, { v, pick, R }); if (m) y = rowWith(y, n + (m.tag || ''), m);
    if (!quick && (typeof rec.haste === 'function' ? rec.haste(pick) : rec.haste)) { quick = true; y = rowWith(y, n, optionRec('Haste').row(y, R) || null); }
  }
  return y;
}

/* ----- typing an effect of one's own ----- */
const TYPED_WORDS = { hit: 'attack', 'to hit': 'attack', attacks: 'attack', 'attack rolls': 'attack', 'armor class': 'ac', fortitude: 'fort', reflex: 'ref', 'all saves': 'saves', save: 'saves', 'saving throws': 'saves', initiative: 'init', 'hit points': 'hp', 'all skills': 'skills', 'skill checks': 'skills', 'weapon damage': 'damage', 'damage rolls': 'damage', 'land speed': 'speed', 'melee attack': 'attack:melee', 'melee attacks': 'attack:melee', 'ranged attack': 'attack:ranged', 'ranged attacks': 'attack:ranged', 'melee damage': 'damage:melee', 'ranged damage': 'damage:ranged' };
const TYPED_TARGETS = new Set(['attack', 'damage', 'ac', 'fort', 'ref', 'will', 'saves', 'init', 'hp', 'skills', 'cmb', 'cmd', 'speed', 'concentration', 'miss', 'sr', 'dr']);
/** "+2 morale to attack, -2 AC" or "attack morale +2" as effects ("attack morale +2; ac -2"); null when a part of it isn't one. */
function typedEffects(text) {
  const target = t => { t = lc(t).trim(); const w = TYPED_WORDS[t] || t; if (TYPED_TARGETS.has(w)) return w; const a = normTarget(cap(w)); if (ABIL.includes(a)) return a; const sk = allSkillNames().find(s => lc(s) === w.replace(/^skill:/, '')); return sk ? 'skill:' + sk : /^(resist|speed|sense|immune|attack|damage):/.test(w) ? w : null; };
  const out = [], types = BONUS_TYPES.join('|');
  for (const part of String(text || '').split(/[;,]/).map(p => p.trim().replace(/−/g, '-')).filter(Boolean)) {
    const front = new RegExp(`^([+-]\\s?\\d+)\\s+(?:(${types})\\s+)?(?:bonus\\s+|penalty\\s+)?(?:to\\s+|on\\s+)?(.+)$`, 'i').exec(part), back = new RegExp(`^(.+?)\\s+(?:(${types})\\s+)?([+-]\\s?\\d+)$`, 'i').exec(part), set = /^(.+?)\s*=\s*(\d+)$/.exec(part);
    const [t, type, v] = front ? [front[3], front[2], front[1]] : back ? [back[1], back[2], back[3]] : set ? [set[1], '', '=' + set[2]] : [];
    const w = t && (type == null || type === '') && set && /^(fly|swim|climb|burrow)$/i.test(t) ? 'speed:' + lc(t) : t && target(t); if (!w) return null; out.push([w, lc(type || ''), v.replace(/\s/g, '')].filter(Boolean).join(' '));
  }
  return out.length ? out.join('; ') : null;
}
