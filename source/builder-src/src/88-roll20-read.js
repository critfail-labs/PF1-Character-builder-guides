/* ---------- Roll20: read a sheet into the builder ----------
   Used by the live link (89-roll20-link.js), for the "Roll20 official sheet" sheet the export writes (86-roll20-official.js).
   A sheet is a flat list of values. r20Parse() sorts them into plain fields and rows; r20Port() makes a character of them:
   - What the rules data knows (race, classes, scores, feats, traits, archetypes, class picks, spells, gear, weapons) is
     put where the builder keeps it, by name.
   - Whatever the builder can't place goes on the "extras" list. It is never dropped: it stays on the Roll20 sheet and is shown.
   - Where a total on the sheet (AC, a save, a skill...) isn't what the rules give, the difference becomes a miscellaneous
     bonus called FROM_R20, so the builder shows the same number and the player sees where the rest comes from.
   Nothing here writes to Roll20. */
const FROM_R20 = 'From the Roll20 sheet';
const R20_ROW = /^repeating_([^_]+)_(-.{19}|[^_]+)_(.+)$/; // Roll20's own row ids have 20 characters and may contain "_"
const R20_NAMEFIELD = sec => sec === 'attacks' ? 'atkname' : /^spell-/.test(sec) ? 'spellname' : 'name';
const r20Num = v => { const t = S(v).trim(); return /^[+-]?\d+(\.\d+)?$/.test(t) ? +t : null; };
/** A row's name without the uses the export writes behind it ("Rage (23 rounds/day)"), which change with the level, and without
    the kind of ability ("Evil Eye (Su)"), which one side may leave out. */
const r20RowName = n => S(n).replace(/\s*\(\d[^()]*(?:\/day|rounds?|minutes?|hours?|points?|doses?|times?)[^()]*\)\s*$/i, '').replace(/\*?\s*\((?:ex|su|sp|unchained)\)/gi, '').replace(/\*$/, '').replace(/\s+/g, ' ').trim();

/** { name: [current, max] } -> { f: the same without rows, rows: [{ id, sec, f: { field: [current, max] } }] } */
function r20Parse(values) {
  const f = {}, by = new Map();
  for (const [name, v] of Object.entries(values)) {
    const m = R20_ROW.exec(name); if (!m) { if (!name.startsWith('_reporder_')) f[name] = v; continue; }
    const k = m[1] + '|' + m[2]; if (!by.has(k)) by.set(k, { id: m[2], sec: m[1], f: {} }); by.get(k).f[m[3]] = v;
  }
  return { f, rows: [...by.values()] };
}
/** Rows with a key each: section, name and a count for rows of the same name. Rows without a name keep their id. */
function r20KeyRows(rows) {
  const seen = {}; for (const r of rows) { r.n = r20RowName((r.f[R20_NAMEFIELD(r.sec)] || [''])[0]); const k = r.sec + '|' + (lc(r.n) || '#' + r.id); seen[k] = (seen[k] || 0) + 1; r.key = k + '|' + seen[k]; } return rows;
}

/** How the export starts an item's notes: "Bought for 750 gp; +4 AC (armor); my own note", before v0.62 "Source: Bought, 750 gp; AC armor +4; ...". */
const GEAR_START = /^(?:Source: [^;]*|(?:(?:Bought|Crafted) for [\d,.]+ gp|Bought|Crafted|Found)(?:, custom item)?(?:, homebrew)?)(?:;\s*|$)/;
/** What an item does as the export wrote it there: { fx: as the builder counts it, rest: the notes without all that }. */
function r20NoteEffects(t, item, guess) {
  if (!GEAR_START.test(t)) return { fx: '', rest: t }; const parts = t.replace(GEAR_START, '').split('; '), said = parts.length ? gearSaid(parts[0]) : '';
  if (said || (guess && parts[0] === gearSays({ item, effects: guess }))) return { fx: said, rest: parts.slice(1).join('; ') };
  const own = r20RawEffects(parts); return { fx: own, rest: parts.join('; ').replace(guess && parts.join('; ').startsWith(guess) ? guess : own, '').replace(/^[;\s]+/, '') };
}
const r20RawEffects = parts => parts.filter(x => /^(AC|saves?|fort|ref|will|init|Str|Dex|Con|Int|Wis|Cha|skills?|skill:.+|speed|hp|cmb|cmd|attack|damage|maxdex|acp|asf|dr|sr|resist:.+|immune:.+)\b.*[+=]-?\d+/.test(x)).join('; ');
/** Roll20's sheet lowers AC, speed and skills of an overloaded character, and it weighs coins too. Says so, or ''. */
function r20LoadNote(v) {
  const load = lc(v('encumbrance')); if (!/^(medium|heavy|over)$/.test(load)) return '';
  const lb = r20Num(v('encumbrance_gear_weight')), coins = v('encumbrance_coins_flag') === '0' ? 0 : r20Num(v('encumbrance_coins_weight')) || 0;
  return `Roll20 counts this character as ${load === 'over' ? 'overloaded' : `carrying a ${load} load`}${lb ? ` (${lb} lb)` : ''}, which lowers AC, speed and some skills on the sheet. The builder doesn't count weight.${coins >= 1 ? ` ${coins} lb of it is coins: untick the box beside the coins' weight on the sheet's gear list and the numbers go back up, there and here.` : ''}`;
}

/** Where the export says a row came from: { lvl, cls, n, text, old, general } of "Source: Level 3, Slayer 2: ranger combat style",
    or null when it names no level. old: written before v0.62, "Level 3 · Slayer level 2: ranger combat style". general: a feat of every odd level. */
function r20Source(t) {
  const line = (/^Source: ([^\n]*)/.exec(S(t)) || [])[1]; if (!line) return null; const m = /^(Level (\d+) · (.*))$/.exec(line);
  if (!m) { const lv = /^Level (\d+)\b,? ?/.exec(line), x = /^(.+?) (\d+)(?=$|[:, (])/.exec(lv ? line.slice(lv[0].length) : line), cls = x ? r20ClassOf(x[1]) : null;
    return lv || cls ? { text: line.trim(), lvl: lv ? +lv[1] : +x[2], cls, n: cls ? +x[2] : 0, old: false, general: /^Level \d+ feat$/.test(line.trim()) } : null; }
  const c = /^(.+?) level (\d+)\b/.exec(m[3]); return { text: m[1].trim(), lvl: +m[2], cls: c ? r20ClassOf(c[1].replace(/^.* archetype, /, '')) : null, n: c ? +c[2] : 0, old: true, general: /^General feat/.test(m[3]) };
}
/** The class of each level. left: { class: levels }; at: what is known, { level: [class, class level] }; first: the
    order to prefer (a character the builder has). Returns { order, sure }, or null when what is known doesn't fit. */
function r20ClassOrder(left, at, first = []) {
  const total = Object.values(left).reduce((a, b) => a + b, 0), order = [], had = {}; let sure = true;
  for (let l = 1; l <= total; l++) {
    const open = Object.keys(left).filter(c => (had[c] || 0) < left[c]); let c = at[l] && at[l][0];
    if (!c) { // the class that has to come now to reach its next known level in time; else what is left
      const need = open.map(c => { const next = Object.entries(at).filter(([k, x]) => +k > l && x[0] === c).map(([k, x]) => [+k, x[1] - 1 - (had[c] || 0)]).sort((a, b) => a[0] - b[0])[0]; return { c, by: next && next[1] > 0 ? next[0] : Infinity, free: left[c] - (had[c] || 0) - Object.values(at).filter(x => x[0] === c).filter(x => x[1] > (had[c] || 0)).length }; });
      const due = need.filter(x => x.by < Infinity).sort((a, b) => a.by - b.by), free = need.filter(x => x.by === Infinity && x.free > 0), can = [...due, ...free];
      c = can.some(x => x.c === first[l - 1]) ? first[l - 1] : (can[0] || {}).c; if (can.length > 1 && c !== first[l - 1]) sure = false;
    }
    if (!c || !open.includes(c)) return null; had[c] = (had[c] || 0) + 1; if (at[l] && at[l][1] !== had[c]) return null; order.push(c);
  }
  return { order, sure };
}

const r20ClassOf = n => { const k = lc(S(n).replace(/\s+\d+$/, '')); return Object.keys(D.classes).find(c => lc(c) === k || lc(r20ClassName(c)) === k) || null; };
const r20SkillKeys = once(() => new Map(D.skills.map(s => [lc(s.n).replace(/[()]/g, '').trim().replace(/\s+/g, '_'), s.n])));
const R20_GROUPS = { skillperform: 'Perform', skillcraft: 'Craft', skillprofession: 'Profession', skillknowledge: 'Knowledge' };

/* ----- one row at a time (also used while linked, for rows added on Roll20) -----
   Each returns true when the builder now has it. x: { v(field) } */
const R20_TAKE = {
  feats(n, v) {
    if (chosenFeats().some(f => lc(r20RowName(f.n)) === lc(n))) return true;
    const rec = findFeat(n), open = featSlots().filter(s => s.bonus == null && !s.fixed && !C.feats[s.key]);
    const from = r20Source(v('description')), told = from && (open.find(s => featSource({ lvl: s.lvl, slot: s }) === from.text) || open.find(s => s.lvl === from.lvl && /^c\d+$/.test(s.key) && from.general)
      || (from.old && open.find(s => { if (s.lvl !== from.lvl) return false; if (/· Racial trait/.test('· ' + from.text.split(' · ')[1])) return /^r(ace|f)/.test(s.key); const at = r20Source('Source: ' + featSource({ lvl: s.lvl, slot: s })); return !!from.cls && !!at && at.cls === from.cls && at.n === from.n; })));
    const s = told || (rec ? open.find(s => (!s.allow || s.allow.ok(rec)) && !checkFeat(n, s.lvl, s).bad.length) || open.find(s => !s.allow) : open.find(s => !s.allow));
    if (s) C.feats[s.key] = n; else C.bonusFeats.push({ n, lvl: C.level, why: FROM_R20 });
    if (!rec) C.featDesc = Object.assign({}, C.featDesc, { [n]: r20Text(v('description') || v('benefits')) });
    return true;
  },
  gear(n, v) {
    if (!n) return false; const it = findItem(n), qty = Math.max(1, r20Num(v('quantity')) || 1), cost = parseFloat(S(v('cost')).replace(/[^\d.]/g, '')), guess = gearEffectGuess(n, ''), inside = HOLDS_LINE.exec(S(v('notes'))), said = r20NoteEffects(S(v('notes')).replace(HOLDS_LINE, ''), n, guess), fx = guess || said.fx; // 56-homebrew-gear.js
    C.gear.push({ item: n, ...(inside ? { holds: inside[1].trim() } : {}), market: Number.isFinite(cost) ? cost * qty : it && it.gp != null ? priceOf(it) * qty : 0, how: 'bought', effects: fx,
      note: [qty > 1 ? `${qty} of them` : '', said.rest, S(v('special'))].filter(Boolean).join('; ') }); return true;
  },
  acitems(n, v) {
    if (!n) return false; const have = C.gear.find(g => lc(g.item) === lc(n)); if (have && r20Num(v('equipped')) === 0) have.off = true; if (have && have.effects) return true;
    const it = findItem(n), num = k => r20Num(v(k)) || 0, sh = /shield/i.test(v('type'));
    const fx = gearEffectGuess(n, '') || [num('ac_bonus') ? `AC ${sh ? 'shield' : 'armor'} +${num('ac_bonus')}` : '', num('natural_bonus') ? `AC natural +${num('natural_bonus')}` : '', num('deflection_bonus') ? `AC deflection +${num('deflection_bonus')}` : '',
      num('dodge_bonus') ? `AC dodge +${num('dodge_bonus')}` : '', r20Num(v('max_dex_bonus')) != null && S(v('max_dex_bonus')) !== '' && num('max_dex_bonus') < 20 ? `maxdex =${num('max_dex_bonus')}` : '', num('check_penalty') ? `acp =-${Math.abs(num('check_penalty'))}` : '', num('spell_failure') ? `asf =${num('spell_failure')}` : ''].filter(Boolean).join('; ');
    if (have) { have.effects = fx; return true; } // on the gear list already, only what it does was missing
    C.gear.push({ item: n, market: it && it.gp != null ? priceOf(it) : 0, how: 'bought', effects: fx, note: '', ...(v('equipped') === '0' ? { off: true } : {}) }); return true;
  },
  attacks(n, v) {
    if (!n || /: /.test(n)) return false; // "Wolf: bite" is a companion's
    const known = weaponOf(n).w, dice = S(v('dmgbase')).trim();
    if (!known && !/^\d+d\d+/.test(dice)) return false;
    const attr = lc(v('dmgattr')), dmgA = ABIL.find(a => attr.startsWith(r20Abil(a))), half = /_half/.test(attr) ? 0.5 : /oneandahalf/.test(attr) ? 1.5 : 1;
    const plus = (r20Num(v('dmgmod')) || 0) + (dmgA ? Math.floor(R.mod[dmgA] * half) : 0);
    const cr = r20Num(v('atkcritrange')) || 20, row = { weapon: n, ...rowAbils(), enh: '' };
    if (!known) Object.assign(row, { dmg: dice, crit: `${cr < 20 ? cr + '-20/' : ''}x${r20Num(v('dmgcritmulti')) || 2}` });
    C.attacks.push(row); R = calc();
    // the attack bonus as the sheet has it: BAB + ability + the rest
    const type = lc(v('atktype2')), a = ABIL.find(x => type.startsWith(r20Abil(x))), want = R.bab + (a ? R.mod[a] : 0) + (r20Num(v('atkmod')) || 0);
    const mine = R.attacks.find(x => x.a && (x.a === row || x.a.row === row)); if (mine && Number.isFinite(mine.its[0]) && mine.its[0] !== want && Math.abs(mine.its[0] - want) <= 20) row.atk = want - mine.its[0];
    const dmg = mine ? mine.dmgParts.reduce((t, p) => t + p.v, 0) : plus; if (/^\d+d\d+/.test(dice) && dmg !== plus && Math.abs(plus - dmg) <= 30) row.dmgBonus = plus - dmg;
    return true;
  },
  abilities(n, v) {
    const type = S(v('type')), t = TRAIT.get(lc(n));
    if (/^trait/i.test(type) || (t && !/racial/i.test(type))) { if (t) { takeTrait(n); return true; } }
    const arch = /^(.+) archetype$/i.exec(n); if (arch && ARCH.get(lc(arch[1]))) { const a = ARCH.get(lc(arch[1])).n; if (!C.archetypes.some(x => lc(x) === lc(a))) C.archetypes.push(a); return true; }
    if (/racial/i.test(type)) {
      const std = raceTraitsOf(C.race.std).find(x => x.kind === 'alternate' && lc(x.n) === lc(n));
      if (customRace() || (pointsOn() && !std)) { const d = RB.traits.get(lc(n)); if (d) { const k = builtCount(d.n) + 1; raceForm().traits.push(Object.assign({ n: d.n, param: '', effect: rbPickEffect(d, k) }, repeatRule(d.n).spell ? { lvl: '' } : {})); return true; } }
      else if (std) { C.race.alts = [...(C.race.alts || []), { n: std.n, effect: altEffect(std) }]; return true; }
    }
    return r20TakePick(n, v('description'));
  },
};
/** A class pick (rage power, hex, bloodline, domain, school...) in the first free place that offers it. */
function r20TakePick(n, text = '') {
  const from = r20Source(text), here = (list, cls) => from && from.cls === cls ? [...list].sort((a, b) => (b.k === from.n) - (a.k === from.n)) : list; // the place it came from first
  const sch = /^Arcane school: (.+?)(?: School)?(?:, opposed to (.+))?$/i.exec(n); // the export's own line for a wizard's school
  if (sch && !C.school && levelsTaken('Wizard') && optFind('school', sch[1])) { C.school = optFind('school', sch[1]).n; if (sch[2]) C.opp = sch[2].split(/, | and /).map(r20Cap); return true; }
  const named = /^(Arcane bond|Focus weapon): (.+)$/i.exec(n); // the export puts these picks behind the feature's name
  if (named && /bond/i.test(named[1]) && levelsTaken('Wizard') && !C.arcaneBond) { C.arcaneBond = r20Cap(named[2]); return true; }
  if (named && /weapon/i.test(named[1]) && levelsTaken('Warpriest') && !C.focusWeapon) { C.focusWeapon = named[2]; return true; }
  const key = x => coptKey(x).replace(/\*$/, ''), k = key(n), bare = n.replace(/ (domain|bloodline|school)$/i, '');
  for (const [cls, lv] of heldClasses()) {
    for (const s of here(choiceSlots(cls, levelsIn(cls)), cls)) { if (choiceVal(s)) { if (key(choiceVal(s)) === k) return true; continue; } const o = choiceOptions(s).find(r => key(r.n) === k); if (o) { set(s.path, o.n); return true; } }
    const talent = /^Rogue/.test(cls) && (talentRec(n, cls) || talentRec(n + '*', cls)); if (talent) { const s = here(rogueTalentSlots(cls, lv), cls).find(s => !(C.talents || {})[s.key]); if (s) { (C.talents = C.talents || {})[s.key] = talent.n; return true; } }
    if (cls === 'Wizard' && !C.school && optFind('school', bare)) { C.school = optFind('school', bare).n; return true; }
    if (cls === 'Sorcerer' && !C.bloodline && optFind('bloodline', bare)) { C.bloodline = optFind('bloodline', bare).n; return true; }
    if (/^(Cleric|Druid)$/.test(cls) && / domain$/i.test(n) && (optFind('domain', bare) || domainRec(bare))) { const d = (optFind('domain', bare) || domainRec(bare)).n; if (!(C.domains || []).includes(d)) C.domains = [...(C.domains || []).filter(Boolean), d]; return true; }
  }
  return false;
}
/** A spell row: into the list of the caster it names. */
function r20TakeSpell(row, n, v) {
  const lv = +row.sec.slice(6), list = R.casterCalc.slice(0, 2), K = list[(r20Num(v('spellcaster')) || 1) - 1] || list[0]; if (!n || !K || !Number.isInteger(lv)) return false;
  if (isDaySpell(n)) { C.daySpell = spellParts(n).base; return true; } // 69-occult-focus.js
  const field = K.SB.spont ? K.store.spells : K.store.prepared, book = C[field] = C[field] || {}, name = spellNamed(n) ? normSpellName(n) : n;
  fillSlot(book[lv] = book[lv] || [], name); return true;
}

/* ----- totals ----- */
/** What a total on the sheet is called there, the bonus target the builder has for it, and the builder's number now. */
const R20_TOTALS = {
  ...Object.fromEntries(Object.entries({ strength: 'Str', dexterity: 'Dex', constitution: 'Con', intelligence: 'Int', wisdom: 'Wis', charisma: 'Cha' }).map(([k, a]) => [k, [a, R => R.abil[a].total, ABIL_FULL[k], 1]])),
  hp: ['hp', R => R.hp.main, 'Hit points', 0, 1], ac: ['AC', R => R.ac.total, 'AC'], fortitude: ['fort', R => R.save.fort.total, 'Fortitude'], reflex: ['ref', R => R.save.ref.total, 'Reflex'], will: ['will', R => R.save.will.total, 'Will'],
  initiative: ['init', R => R.init.total, 'Initiative'], cmb_mod: ['cmb', R => R.cmb.total, 'CMB'], cmd_mod: ['cmd', R => R.cmd.total, 'CMD'], speed: ['speed', R => R.speed.total, 'Speed'],
};
/** Puts the difference between a sheet total and the builder's on a bonus row of its own (one per target; it goes when it reaches 0). */
function r20SetBonus(target, diff) {
  const i = C.bonuses.findIndex(b => b.source === FROM_R20 && b.target === target), now = (i >= 0 ? +C.bonuses[i].amount || 0 : 0) + diff;
  if (i >= 0) C.bonuses.splice(i, 1);
  if (now) C.bonuses.push({ source: FROM_R20, amount: now, target, type: 'untyped', desc: 'The sheet had this much more or less than the rules give. Remove it once you know why.', effect: '' });
}
/** Makes the builder's totals the sheet's. want: { sheet field: number }. Returns [{ what, sheet, rules }]. */
function r20MatchTotals(want, skills) {
  const out = [], one = (what, target, sheet, mine) => { if (sheet == null || !Number.isFinite(mine) || sheet === mine) return; out.push({ what, sheet, rules: mine }); r20SetBonus(target, sheet - mine); R = calc(); };
  for (const first of [1, 0]) for (const [k, [target, f, label, score]] of Object.entries(R20_TOTALS)) if (!!score === !!first && k in want) one(score ? ABIL_NAMES[target] : label, target, want[k], f(R));
  for (const [n, v] of Object.entries(skills || {})) if (R.skill[n]) one(n, 'skill:' + n, v, R.skill[n].total);
  return out;
}

/** Takes out of C the gear, feats and spells that were on the sheet (sent) and no longer are (rows). Returns their names. */
function r20TakeOff(sent, rows) {
  const now = new Set(rows.map(r => r.key)), off = [];
  for (const r of r20KeyRows(r20Parse(sent).rows)) { if (now.has(r.key) || !r.n) continue; const is = n => lc(r20RowName(n)) === lc(r.n); let hit = false;
    if (r.sec === 'gear') { const i = C.gear.findIndex(g => is(g.item)); if (i >= 0) { C.gear.splice(i, 1); hit = true; } }
    else if (r.sec === 'feats') { const k = Object.keys(C.feats).find(k => C.feats[k] && is(C.feats[k]) && featSlots().some(s => s.key === k)), i = C.bonusFeats.findIndex(b => is(b.n)); if (k) { delete C.feats[k]; hit = true; } else if (i >= 0) { C.bonusFeats.splice(i, 1); hit = true; } }
    else if (isDaySpell(r.n)) { if (spellParts(r.n).base === C.daySpell) { C.daySpell = ''; hit = true; } }
    else if (/^spell-\d$/.test(r.sec)) { const lv = r.sec.slice(6), K = R.casterCalc.slice(0, 2)[(r20Num((r.f.spellcaster || [''])[0]) || 1) - 1] || R.casterCalc[0], l = K && ((K.SB.spont ? C[K.store.spells] : C[K.store.prepared]) || {})[lv], i = l ? l.findIndex(n => n && is(n)) : -1; if (i >= 0) { if (K.SB.spont) l.splice(i, 1); else { l[i] = ''; trimSlots(l); } hit = true; } } // the other prepared slots keep their places
    if (hit) off.push(r.n); }
  return off;
}

/* ----- the whole sheet ----- */
/** Skills on a parsed sheet: [{ n (builder name), ranks, total }]. */
function r20SheetSkills(P) {
  const out = [], v = k => (P.f[k] || [''])[0];
  for (const [key, n] of r20SkillKeys.get()) if (P.f[key] || P.f[key + '_ranks']) if (!/^(perform|craft|profession)$/.test(key)) out.push({ n, ranks: r20Num(v(key + '_ranks')) || 0, total: r20Num(v(key)) });
  for (const g of ['perform', 'craft', 'profession']) if (r20Num(v(g + '_ranks')) || v(g + '_name')) out.push({ n: `${r20Cap(g)} (${lc(v(g + '_name')) || 'any'})`, ranks: r20Num(v(g + '_ranks')) || 0, total: r20Num(v(g)) });
  for (const r of P.rows) { if (!/^skill/.test(r.sec) || !r.n) continue; const val = k => (r.f[k] || [''])[0], n = R20_GROUPS[r.sec] ? `${R20_GROUPS[r.sec]} (${r.sec === 'skillknowledge' ? lc(r.n) : r.n})` : r.n;
    out.push({ n: [...allSkillNames(), ...D.skills.map(s => s.n)].find(x => lc(x) === lc(n)) || n, ranks: r20Num(val('ranks')) || 0, total: r20Num(val('skill')), row: r }); }
  return out;
}
/** Makes a character from a sheet's values. base: a builder character that is the same one (its picks are kept and only
    what differs is brought over), or null for a new one. sent: the sheet's values when base was put on it, so that what a
    player took off there since is taken off base too. Sets C and R; the caller keeps the old C.
    Returns { matched, differs: [...], extras: [{ sec, n, type, text }], notes: [...] }. */
function r20Port(values, base, sent) {
  const P = r20Parse(values); r20KeyRows(P.rows); const v = k => S((P.f[k] || [''])[0]).trim(), notes = [], extras = [];
  // class and level
  let cl = [1, 2, 3].map(i => ({ n: v(`class${i}_name`), lv: r20Num(v(`class${i}_level`)) || 0 })).filter(c => c.n && c.lv); // the sheet has room for three
  const text = v('class').split(' / ').map(t => /^(.+) (\d+)$/.exec(t)).filter(Boolean).map(m => ({ n: m[1], lv: +m[2] })); if (text.length > 3 && text.reduce((t, c) => t + c.lv, 0) === r20Num(v('level'))) cl = text;
  const known = cl.filter(c => r20ClassOf(c.n));
  for (const c of cl) if (!r20ClassOf(c.n)) notes.push(`The builder doesn't have the class "${c.n}". Its levels are left out here and stay on the sheet.`);
  const list = known.flatMap(c => Array(c.lv).fill(r20ClassOf(c.n))), level = Math.min(20, Math.max(1, r20Num(v('level')) || list.length || 1));
  const same = base && JSON.stringify(withChar(base, () => heldClasses().slice(0, cl.length > 3 ? 20 : 3).map(([c, n]) => c + n).sort())) === JSON.stringify(known.map(c => r20ClassOf(c.n) + c.lv).sort());
  if (base) { C = fromSaved(JSON.parse(JSON.stringify(base))); if (sent) { ensureLevels(); R = calc(); const off = r20TakeOff(sent, P.rows); if (off.length) notes.push(`Taken off on Roll20 since, so off here too: ${off.join(', ')}.`); } }
  else {
    C = keepHouseRules(blankFor(list[0] && CLASSES.includes(list[0]) ? list[0] : CLASSES.find(c => list.includes(c)) || C.cls), C); C.level = level; C.increases = { 4: '', 8: '', 12: '', 16: '', 20: '' }; C.player = v('player');
    if (!known.length) notes.push('No class with levels was found on the sheet. Set it on the Class tab.');
  }
  if (known.length && !same) {
    C.level = level; const a = known[0], b = known[1];
    if (known.length === 2 && a.lv === level && b.lv === level) { Object.assign(C, { gestalt: true, cls: r20ClassOf(a.n), cls2: r20ClassOf(b.n), classLevels: Array(20).fill(r20ClassOf(a.n)), classLevels2: Array(20).fill(r20ClassOf(b.n)) }); notes.push('Two classes with every level: read as gestalt.'); }
    else {
      const total = {}, at = {}; for (const c of list) total[c] = (total[c] || 0) + 1;
      for (const r of P.rows) { const s = ['feats', 'abilities'].includes(r.sec) && r20Source((r.f.description || [''])[0]); if (s && s.cls && s.n && total[s.cls]) at[s.lvl] = [s.cls, s.n]; }
      const o = r20ClassOrder(total, at, base ? base.classLevels : []) || r20ClassOrder(total, {}, base ? base.classLevels : []); C.classLevels = [...o.order, ...(base ? base.classLevels.slice(o.order.length) : []), ...Array(20).fill(o.order[0])].slice(0, 20);
      if (!o.sure) notes.push('The sheet doesn\'t say in which order all class levels were taken. Check it on the Class tab.'); }
    if (list.length < level && !C.gestalt) notes.push(`The classes on the sheet add up to ${list.length} levels, but it says level ${level}. Check the Class tab.`);
    for (let l = 1; l <= C.level; l++) if (!C.fcb[l]) C.fcb[l] = 'hp';
  }
  ensureLevels();
  if (r20LoadNote(v)) notes.push(r20LoadNote(v));
  // who
  for (const [k, f] of [['character_name', 'name'], ['player', 'player'], ['deity', 'deity']]) if (v(k)) C[f] = v(k);
  const al = Object.keys(ALIGN_NAMES).find(k => lc(ALIGN_NAMES[k]) === lc(v('alignment')) || lc(k) === lc(v('alignment'))); if (al) C.alignment = al;
  for (const k of ['age', 'gender', 'height', 'weight']) if (v(k)) C.looks = Object.assign({}, C.looks, { [k]: v(k) });
  const race = v('race'), std = RACE.get(lc(race)), mods = Object.fromEntries(ABIL.map(a => [a, r20Num(v(r20Abil(a) + '_race')) || 0]));
  if (race && !(base && lc(raceNameOf()) === lc(race))) {
    if (std) Object.assign(C.race, { mode: 'standard', std: std.n, name: std.n, alts: [], picks: {}, stdChoice: ABIL.find(a => mods[a] === 2) || keyAbil(C.cls) });
    else Object.assign(C.race, { mode: 'custom', name: race, abilMods: mods, traits: [], size: Object.keys(SIZES).find(s => lc(s) === lc(v('size'))) || 'Medium' });
  }
  // the sheet's base score has more in it than the point buy (r20ScoreBase): only what differs from the builder's own goes there
  const baseOf = a => r20Num(v(r20Abil(a) + '_base')), addBuy = (a, n) => { if (n) C.pointBuy[a] = (+C.pointBuy[a] || 10) + n; };
  if (base) { R = calc(); for (const a of ABIL) if (baseOf(a) != null && !R.abil[a].none) addBuy(a, baseOf(a) - r20ScoreBase(R, a).base); }
  else for (const a of ABIL) if (baseOf(a) != null) C.pointBuy[a] = baseOf(a);
  R = calc();
  // rows, by name: what the builder already gives is matched, the rest is put in place or listed
  const rowsOf = sec => P.rows.filter(r => r.sec === sec), left = () => { const m = new Map(); for (const r of r20Expect().rows) { const k = r.sec + '|' + lc(r.n); m.set(k, (m.get(k) || 0) + 1); } return m; };
  const val = r => k => S((r.f[k] || [''])[0]); let matched = 0;
  const extra = r => extras.push({ sec: r.sec, id: r.id, n: r.n || '(no name)', type: val(r)('type'), text: r20Text(val(r)('description') || val(r)('notes') || val(r)('spelldesc')).slice(0, 4000) });
  // what one row brings (a school's powers, a feat slot) can be another row, so go round until nothing new is placed
  const run = (secs, take) => { const rows = secs.flatMap(rowsOf), placed = new Set(), tried = new Set(); let open = rows, more = true;
    while (more) { more = false; const have = left(); open = []; for (const r of rows) { const k = r.sec + '|' + lc(r.n), c = have.get(k) || 0; if (r.n && c > 0) { have.set(k, c - 1); continue; } if (placed.has(r)) continue;
      if (take && r.n && !tried.has(r)) { tried.add(r); if (take(r, val(r))) { placed.add(r); more = true; R = calc(); continue; } } open.push(r); } }
    matched += rows.length - open.length; open.forEach(extra); };
  const abil = rowsOf('abilities').filter(r => / archetype$/i.test(r.n)); for (const r of abil) R20_TAKE.abilities(r.n, val(r)); R = calc(); // archetypes first: they change what the class gives
  run(['gear'], (r, x) => R20_TAKE.gear(r.n, x)); run(['acitems'], (r, x) => R20_TAKE.acitems(r.n, x));
  for (const s of r20SheetSkills(P)) { if (s.ranks !== Math.min(ranksIn(s.n), C.level)) { C.skills[s.n] = Math.max(0, s.ranks - (bgOn() ? +C.bgRanks[s.n] || 0 : 0)); if (!C.skills[s.n]) delete C.skills[s.n]; } if (/^(Perform|Craft|Profession) \(/.test(s.n) && !allSkillNames().includes(s.n)) C.skillList.push(s.n); } R = calc();
  run(['abilities'], (r, x) => R20_TAKE.abilities(r.n, x)); // class picks before feats: they can bring feat slots
  if (C.race.mode === 'custom' && !base) { for (const a of ABIL) C.race.abilMods[a] = mods[a] - 2 * C.race.traits.filter(t => t.n === 'Advanced ' + ABIL_NAMES[a]).length; R = calc(); } // the sheet's race column has these already
  P.rows.sort((a, b) => !!r20Source((b.f.description || [''])[0]) - !!r20Source((a.f.description || [''])[0])); // rows that say where they belong first
  run(['feats'], (r, x) => R20_TAKE.feats(r.n, x));
  run([0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => 'spell-' + n), (r, x) => r20TakeSpell(r, r.n, x));
  run(['attacks'], (r, x) => R20_TAKE.attacks(r.n, x)); run(['spell-like']);
  for (const r of P.rows) if (!['gear', 'acitems', 'abilities', 'feats', 'attacks', 'spell-like'].includes(r.sec) && !/^spell-\d$|^skill/.test(r.sec)) extra(r); // buffs, metamagic, NPC attacks
  if (known.length && !base && rowsOf('feats').some(r => r.n && !r20Source(val(r)('description')))) notes.push('The sheet doesn\'t say at which level every feat was taken. Those are in the first places they fit.');
  // money
  const coins = ['pp', 'gp', 'sp', 'cp'].reduce((t, c, i) => t + (r20Num(v('money_' + c)) || 0) * [10, 1, 0.1, 0.01][i], 0); R = calc(); if (Math.floor(coins) !== Math.floor(R.wealth.left)) C.wealth = Math.round((R.wealth.spent + coins) * 100) / 100;
  R = calc();
  // the sheet's base score has the level increases, age and any tome in it; the builder counts those apart
  if (!base) { const top = ABIL.reduce((a, b) => C.pointBuy[b] > C.pointBuy[a] ? b : a), ups = [4, 8, 12, 16, 20].filter(l => l <= C.level);
    if (ups.length && C.pointBuy[top] - ups.length >= 10) { for (const l of ups) C.increases[l] = top; C.pointBuy[top] -= ups.length; notes.push(`The sheet doesn't say where the level increases went. They are counted on ${ABIL_NAMES[top]}, its highest score.`); }
    R = calc(); for (const a of ABIL) { if (baseOf(a) == null || R.abil[a].none) continue; // a sheet filled in by hand can have a tome in the bonus column, so never more than the total is off by
      const more = r20ScoreBase(R, a).base - baseOf(a), off = R.abil[a].total - (r20Num(v(r20Abil(a))) ?? R.abil[a].total); if (more * off > 0) addBuy(a, -Math.sign(more) * Math.min(Math.abs(more), Math.abs(off))); }
    R = calc(); }
  // totals, then hit points now
  const hpMax = P.f.hp && r20Num(P.f.hp[1]); const want = Object.fromEntries(Object.keys(R20_TOTALS).filter(k => P.f[k] && k !== 'hp').map(k => [k, r20Num(v(k))])); if (hpMax > 0) want.hp = hpMax;
  if (!cl.length && !(want.ac > 0)) for (const k of Object.keys(want)) delete want[k]; // an empty sheet
  // an armor, shield, natural, deflection or dodge bonus the builder has no source for (mage armor...) keeps its type
  const differs = []; if (want.ac > 0) { const X = r20Expect().f; for (const [k, t] of [['ac_armor', 'armor'], ['ac_shield', 'shield'], ['ac_natural', 'natural'], ['ac_deflection', 'deflection'], ['ac_dodge', 'dodge']]) { const s = r20Num(v(k)) || 0, m = r20Num((X[k] || [''])[0]) || 0; if (s > 0 && !m) { C.bonuses.push({ source: `${FROM_R20} (${t})`, amount: s, target: 'AC', type: t, desc: `The sheet had this ${t} bonus to AC; the builder has no item or feature for it.`, effect: '' }); differs.push({ what: `AC, ${t} bonus`, sheet: s, rules: 0 }); } } R = calc(); }
  differs.push(...r20MatchTotals(want, Object.fromEntries(r20SheetSkills(P).filter(s => s.total != null).map(s => [s.n, s.total]))));
  const pl = playState(), hp = r20Num(v('hp')); if (hp != null && hpMax > 0) pl.hp = hp === R.hp.main ? null : hp; pl.temp = r20Num(v('hp_temp')) || 0; pl.nonlethal = r20Num(v('nonlethaldmg')) || 0;
  const rs = r20UseKeys(R); for (const r of rowsOf('spell-like')) { const u = rs.get(lc(r.n)), used = r20Num(val(r)('perday')); if (u && used != null) { if (used > 0) C.used[u] = used; else delete C.used[u]; } }
  if (v('languages')) takeLanguages(v('languages')); // last: race, scores and ranks say which are known anyway
  R = calc();
  return { matched, differs, extras, notes, rows: P.rows.length };
}
/** Spell-Like rows by name -> the key the builder counts the uses under (82-resources.js). */
const r20UseKeys = R => new Map(resourcesOf(R).map(r => [lc(r20RowName(r20LimitedRow(r, '', '').spellname)), r.key]));

/** What the sheet should say for the character now, hit points and used abilities included: { f, rows: [{ key, sec, n, f }] }. */
const r20Expect = () => inFrame(() => {
  const A = r20OfficialAttrs(R), P = playState(), out = {};
  A.hp = P.hp == null ? R.hp.main : P.hp; A.hp_base = A.hp; // Roll20 works hp out from hp_base again, so a wounded character would be healed there
  A.hp_temp = +P.temp || 0; A.nonlethaldmg = +P.nonlethal || 0;
  for (const a of r20Attribs(A)) out[a.name] = [a.current, a.max];
  const X = r20Parse(out), keys = r20UseKeys(R); r20KeyRows(X.rows);
  for (const r of X.rows) if (r.sec === 'spell-like') { const u = keys.get(lc(r.n)); if (u) r.f.perday[0] = S(+C.used[u] || 0); }
  for (const k of ['version', 'l1mancer_status', 'mancer_confirm_flag', 'initialize_character_flag', 'npc', 'xp']) delete X.f[k];
  return { f: X.f, rows: X.rows.map(({ key, sec, n, f }) => ({ key, sec, n, f })) };
});
