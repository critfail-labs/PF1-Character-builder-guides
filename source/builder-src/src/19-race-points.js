/* ---------- a standard race opened up in race points ----------
   "Enable race points" on the Race tab. The character keeps the standard race (feats, favored class bonuses, race traits and
   archetypes still see a halfling); C.race.points holds only what was changed:
     on, limit, power       switched on; race points to spend; power level (which race builder traits can be bought)
     drop: [trait]          standard traits taken away. stdReplaced() lists them, so they stop counting everywhere
     traits: [{ n, param, effect }]  race builder traits bought, like a custom race's C.race.traits: builtTraits()
     type, subtype, size, speed, abilQ, abilMods, abilPick, lang, special   racial qualities; '' keeps the race's own: raceQ()
     own: { trait: RP }     the player's price for a trait without a listed one
   Turned on and unchanged, nothing on the character differs. Prices: 19-race-points-data.js. The view: 72-race-view.js. */
const pointsOn = () => C.race.mode === 'standard' && !!(C.race.points && C.race.points.on);
const customRace = () => C.race.mode === 'custom';
const newRacePoints = limit => ({ on: true, limit: Math.max(0, Math.round(+limit)) || 25, power: 'monstrous', drop: [], traits: [], type: '', subtype: '', size: '', speed: '', abilQ: '', abilMods: { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 }, lang: '', special: '', own: {} });
/** Race points from a file, with every part of the right kind; null without any. */
function cleanRacePoints(p) {
  if (!p || typeof p !== 'object' || Array.isArray(p)) return null; const out = newRacePoints(p.limit), text = v => typeof v === 'string' || typeof v === 'number' ? String(v) : '';
  out.on = !!p.on; if (TIER_OK[p.power]) out.power = p.power;
  for (const k of ['type', 'subtype', 'size', 'speed', 'abilQ', 'lang', 'special']) out[k] = text(p[k]);
  if (Array.isArray(p.drop)) out.drop = p.drop.filter(n => typeof n === 'string');
  if (Array.isArray(p.traits)) out.traits = p.traits.filter(t => t && typeof t.n === 'string').map(t => ({ n: t.n, param: text(t.param), effect: text(t.effect), ...(t.lvl !== undefined && { lvl: t.lvl === '' || isNaN(+t.lvl) ? '' : +t.lvl }) }));
  for (const a of ABIL) out.abilMods[a] = +(p.abilMods || {})[a] || 0;
  if (p.abilPick && Array.isArray(p.abilPick.s)) out.abilPick = { q: text(p.abilPick.q), grp: p.abilPick.grp === 'M' ? 'M' : 'P', s: p.abilPick.s.map(text) };
  for (const [n, v] of Object.entries(p.own || {})) if (v !== '' && !isNaN(+v)) out.own[n] = +v;
  return out;
}
/** Changes the standard race. Race points stay on with the same limit, but what was changed belonged to the old race. */
function changeStdRace(more) { const p = C.race.points; Object.assign(C.race, { alts: [], picks: {} }, more); C.race.points = p && p.on ? newRacePoints(p.limit) : null; }

/** What the race builder part of the Race tab edits: the custom race, or the changes to the standard one; and its path in C. */
const raceForm = () => pointsOn() ? C.race.points : C.race;
const raceFormPath = () => pointsOn() ? 'race.points' : 'race';
const raceLimit = () => +(pointsOn() ? C.race.points.limit : C.race.rpLimit) || 25;
/** The race builder traits in force. */
const builtTraits = () => customRace() ? C.race.traits || [] : pointsOn() ? C.race.points.traits : [];
/** A racial quality chosen in the race builder (type, subtype, size, speed, abilQ...); '' when the standard race's own stands. */
const raceQ = k => customRace() ? C.race[k] : pointsOn() ? C.race.points[k] || '' : '';
/** Land speed by the Base Speed Quality; 0 when the standard race's own stands. */
const builtLand = () => customRace() || raceQ('speed') ? (raceQ('speed') === 'Slow Speed' ? 20 : 30) : 0;
const raceSizeName = () => raceQ('size') || (RACE.get(lc(C.race.std)) || {}).size || 'Medium';

/* ----- the race's own breakdown ----- */
const SIZE_TRAIT = /^(Small|Medium|Large)$/, SPEED_TRAIT = /^(Normal Speed|Slow Speed|Slow and Steady|Slow|Speed)$/, OWN_ABIL_TRAIT = /ability score|^[+–-]\d+ (str|dex|con|int|wis|cha)|^Sexual Dimorphism/i;
const OUTSIDER = /^(Native )?Outsider$/;
const ownTraitName = n => String(n).replace(/:$/, ''); // some races' trait lists end their names with a colon
/** "2 Skill Bonus (Climb) + 1 Fearless" -> [{ rp, n, param }] */
const rpEntries = s => String(s).split(' + ').map(x => { const m = /^(-?\d+) (.+?)(?: \((.*)\))?$/.exec(x); return { rp: +m[1], n: m[2] === '-' ? '' : m[2], param: m[3] || '' }; });
const OWN_RACE = new Map();
/** The race as race points: { total: the printed one or null, quals: { type, size, speed, abil, lang: { rp, label, traits } }, rows: [{ n, rp, as }], rest }.
    rp is null without a listed price. */
function ownRace(name) {
  if (OWN_RACE.has(name)) return OWN_RACE.get(name);
  const s = RACE.get(lc(name)), rec = RACE_RP[name] || RACE_RP_MATCHED[name] || { t: {} }; if (!s) return { total: null, quals: {}, rows: [] };
  const recs = raceTraitsOf(s.n).filter(t => t.kind === 'standard'), names = recs.length ? recs.map(t => t.n) : (s.traits || []).map(ownTraitName);
  const std = [...new Set([...names, ...(s.traits || []).map(ownTraitName)])].filter(n => !/^\d+–\d+: /.test(n)); // not the lines of a table to roll on (ganzi oddities)
  const typeRec = RB.types.find(t => std.some(n => lc(n) === lc(t.n))) || (std.some(n => OUTSIDER.test(n)) && RB.types.find(t => /^Outsider/.test(t.n))) || RB.types.find(t => t.n === 'Humanoid');
  const kin = std.find(n => /^(Goblinoid|Reptilian)$/.test(n)), isType = n => lc(n) === lc(typeRec.n) || OUTSIDER.test(n) || n === kin || n === s.n || (rec.typeTraits || []).includes(n);
  const priced = n => rec.t[n], ab = typeof s.abil === 'object' && s.abil && !s.choice ? s.abil : null;
  const quality = ab ? RB.abilQ.filter(q => abilQSolve(q.n, ab)).sort((a, b) => a.rp - b.rp)[0] : s.abil === 'any+2' ? RB.abilQ.find(q => q.n === 'Human Heritage') : null;
  const lang = (recs.find(t => t.n === 'Languages') || {}).text || '', langRec = RB.langs.find(l => l.n === (/choose any languages?\b/.test(lang) ? 'Linguist' : 'Standard'));
  const size = RB.sizes.find(x => x.n === s.size), speed = RB.speeds.find(x => x.n === (s.speed === 30 ? 'Normal Speed' : s.speed === 20 ? 'Slow Speed' : ''));
  const q = (own, rp, label, traits) => ({ rp: own ? own[0] : rp, label: own ? own[1] : label, traits });
  const abilText = ab ? Object.entries(ab).map(([a, v]) => a + ' ' + sgn(v)).join(', ') : s.abil === 'any+2' ? '+2 to one score' : s.abil === 'picks' ? '+2 to two scores' : 'its own';
  const quals = {
    type: q(rec.type, typeRec.rp, typeRec.n === 'Humanoid' ? `Humanoid (${lc(kin || (rec.typeTraits || []).find(n => RACE.has(lc(n))) || s.n)})` : typeRec.n, std.filter(isType)),
    size: q(null, size ? size.rp : null, s.size, std.filter(n => SIZE_TRAIT.test(n))),
    speed: q(null, speed ? speed.rp : null, `${s.speed} ft.`, std.filter(n => SPEED_TRAIT.test(n))),
    abil: q(rec.abil && [rec.abil[0], `${rec.abil[1]} (${abilText})`], quality ? quality.rp : null, quality ? `${quality.n} (${abilText})` : abilText, std.filter(n => OWN_ABIL_TRAIT.test(n))),
    lang: q(rec.lang, lang && langRec ? langRec.rp : null, lang && langRec ? langRec.n : 'its own', std.filter(n => n === 'Languages')),
  };
  quals.type.name = typeRec.n;
  const inQuality = new Set(Object.values(quals).flatMap(x => x.traits));
  const rows = std.filter(n => !inQuality.has(n) || (priced(n) && !isType(n)) || (SPEED_TRAIT.test(n) && movesToo(recs.find(t => t.n === n)))).map(n => { const named = /\((-?\d+) RP\)$/.exec(n);
    const as = priced(n) ? rpEntries(priced(n)) : []; return { n, as: as.filter(x => x.n), rp: priced(n) ? as.reduce((t, x) => t + x.rp, 0) : named ? +named[1] : null }; });
  const out = { total: rec.total ?? null, quals, rows, rest: rec.rest || null }; OWN_RACE.set(name, out); return out;
}
/** Does a speed trait also give a fly, swim or climb speed? Those have a price of their own. */
const movesToo = t => !!(t && t.mv && Object.entries(t.mv).some(([k, v]) => k !== 'land' && typeof v === 'number'));

/* ----- what was changed ----- */
const PTS = 'race points';
const QUALITY_KEYS = { type: 'type', size: 'size', speed: 'speed', abil: 'abilQ', lang: 'lang' };
/** The standard traits race points take away, for stdReplaced(): dropped ones, and those a chosen quality takes the place of. */
function pointsReplaced(out) {
  const p = C.race.points, own = ownRace(C.race.std), gone = new Set(p.drop), rows = new Set(own.rows.map(r => r.n));
  for (const [k, f] of Object.entries(QUALITY_KEYS)) if (p[f]) for (const n of own.quals[k].traits) if (!rows.has(n)) gone.add(n);
  for (const n of gone) { out.set(lc(n), PTS); out.set(lc(n) + ':', PTS); }
}
/** The race's own trait rows as they stand: held, dropped, or swapped for an alternate trait (`by`); rp is what they cost now. */
function ownRows() {
  const p = C.race.points, by = new Map(); for (const a of C.race.alts || []) for (const x of altReplaces(a.n)) by.set(lc(x), a.n);
  const free = p.type ? new Set((typeInfo(p.type) || {}).senses.map(lc)) : null; // another type: the senses it brings are free, the old type's no longer
  return ownRace(C.race.std).rows.map(r => { let rp = r.rp;
    if (rp != null && free) for (const x of r.as) { const d = RB.traits.get(lc(x.n)); if (!d || d.cat !== 'Senses') continue; if (free.has(lc(x.n))) rp -= x.rp; else if (!x.rp) rp += d.rp; }
    if (rp == null && p.own[r.n] !== undefined && p.own[r.n] !== '') rp = +p.own[r.n] || 0;
    return { ...r, rp, listed: r.rp != null, by: by.get(lc(r.n)) || '', off: p.drop.includes(r.n) }; });
}
const altReplaces = n => ((altRec(C.race.std, n) || {}).repl || []).flatMap(r => r.split('; '));
/** An alternate trait swaps for the traits it replaces and keeps their points: the books give alternates no price of their own. */
function altPoints(n) { const mine = ownRows().filter(r => r.by === n); return { rp: mine.some(r => r.rp == null) ? null : mine.reduce((t, r) => t + r.rp, 0), for: altReplaces(n) }; }
/** The race builder traits the race's own held traits amount to: they count for limits and for the price of taking one again. */
const ownAs = () => pointsOn() ? ownRows().filter(r => !r.off && !r.by).flatMap(r => r.as) : [];
/** How often a race builder trait is taken, the race's own included. */
const builtCount = n => [...ownAs(), ...raceForm().traits].filter(t => lc(t.n) === lc(n)).length;

/** rpTotal() (30-calc.js) for a standard race in points. A part without a listed price has null and is counted in `open`. */
function pointsTotal() {
  const p = C.race.points, own = ownRace(C.race.std), Q = own.quals, parts = [];
  const pick = (name, k, list) => { const f = QUALITY_KEYS[k], x = p[f] && list.find(t => t.n === p[f]); parts.push(x ? [`${name}: ${x.n}`, x.rp] : [`${name}: ${Q[k].label}`, Q[k].rp]); };
  pick('Type', 'type', RB.types); pick('Size', 'size', RB.sizes); pick('Speed', 'speed', RB.speeds); pick('Ability modifiers', 'abil', RB.abilQ); pick('Languages', 'lang', RB.langs);
  const sub = RB.subs.find(x => x.n === p.special); if (sub) parts.push(['Subtype: ' + sub.n, sub.rp]);
  for (const r of ownRows()) if (!r.off && !r.by) parts.push([r.n, r.rp, { own: r.n }]);
  for (const a of C.race.alts || []) parts.push([a.n, altPoints(a.n).rp, { alt: a.n }]);
  if (own.rest) parts.push([own.rest[1], own.rest[0], { rest: true }]);
  const costs = raceTraitCost(p.traits, ownAs()); p.traits.forEach((t, i) => parts.push([t.n + (t.param ? ` (${t.param})` : ''), costs[i], { bought: true }]));
  return { tot: parts.reduce((t, x) => t + (x[1] || 0), 0), parts, open: parts.filter(x => x[1] == null).length };
}
const rpText = v => v == null ? 'no listed price' : `${v} RP`;
/** "23 RP", with a note when a trait has no listed price. */
const rpTotalText = t => `${t.tot} RP${t.open ? ` + ${t.open} without a listed price` : ''}`;
/** Has anything been changed? */
const pointsChanged = () => { const p = C.race.points; return !!p && !!(p.drop.length || p.traits.length || p.special || p.subtype || Object.values(QUALITY_KEYS).some(k => p[k])); };
/** The changed qualities in words, for the sheet and the exports: [["Base speed", "Normal Speed (30 ft.)"]]. */
function pointsQualities() {
  if (!pointsOn()) return []; const p = C.race.points;
  return [p.type && ['Type', p.type + (p.subtype ? ` (${p.subtype})` : '')], !p.type && p.subtype && ['Subtype', p.subtype], p.special && ['Special subtype', p.special], p.size && ['Size', p.size], p.speed && ['Base speed', `${p.speed} (${builtLand()} ft.)`],
    p.abilQ && ['Ability modifiers', `${p.abilQ} (${ABIL.filter(a => +p.abilMods[a]).map(a => `${a} ${sgn(+p.abilMods[a])}`).join(', ')})`], p.lang && ['Languages', p.lang]].filter(Boolean);
}
/** The bought traits by the name lists use: a name the race already has gets a mark, since the exports keep one of each name. */
const builtNamed = () => { const own = new Set(pointsOn() ? [...stdTraitsHeld(), ...altTraitsHeld()].map(t => lc(t.n)) : []); return builtTraits().map(t => ({ t, n: own.has(lc(t.n)) ? `${t.n}, bought` : t.n })); };
