/* ---------- Roll20 export: shared parts ----------
   The Roll20 button (87-roll20-ui.js) writes the character for one of two Roll20 character sheets:
   - "Roll20 official sheet" (the official sheet; 86-roll20-official.js): a VTT Enhancement Suite character file that
     the free browser add-on loads onto a character with its Overwrite button.
   - "Community sheet" (86-roll20-community.js): text pasted into that sheet's HeroLab Character Import box.
   This file holds what both use: text clean-up, class names, carrying capacity and the spell details read from the
   builder's spell records. */
const ABIL_NAMES = { Str: 'Strength', Dex: 'Dexterity', Con: 'Constitution', Int: 'Intelligence', Wis: 'Wisdom', Cha: 'Charisma' };
const ALIGN_NAMES = { LG: 'Lawful Good', NG: 'Neutral Good', CG: 'Chaotic Good', LN: 'Lawful Neutral', N: 'Neutral', CN: 'Chaotic Neutral', LE: 'Lawful Evil', NE: 'Neutral Evil', CE: 'Chaotic Evil' };
const S = v => String(v == null ? '' : v);
const sgnS = v => (+v >= 0 ? '+' : '') + (+v || 0);
/** Rules text for a sheet: without the lines on top that name its books, its category and its older editions. */
const BOOK_LINE = /^(?:\[[^\]\n]*REPRINTED[^\]\n]*\]|3\.5 note:[^\n]*|Source:? [^\n]*\bpg\. ?\d[^\n]*|Source [^\n]*|Category [A-Z][\w ]*(?: \([^)\n]*\))?)(?:\n+|$)/;
const r20Text = t => { let s = S(t).trim(), was; do { was = s; s = s.replace(BOOK_LINE, '').trim(); } while (s !== was); return s; };
/** The same without the parts for rules the character doesn't use: combat stamina (MathFinder Unchained) and mythic versions. */
const SIDE_RULES = [[/\n+Combat Trick \(from the Combat Stamina feat\)\n[\s\S]*?(?=\n\nMythic [^\n]+\n+Source |$)/, () => hasFeat('Combat Stamina')], [/\n+Mythic [^\n]+\n+Source Mythic Adventures[\s\S]*$/, () => mythicTier() > 0]];
const r20OwnText = t => SIDE_RULES.reduce((s, [re, used]) => used() ? s : s.replace(re, ''), r20Text(t)).trim();
const r20Cap = s => S(s).charAt(0).toUpperCase() + S(s).slice(1);
// Roll20 sheets match classes by name with "(...)" removed: "Rogue (Unchained)" -> "Unchained Rogue".
const r20ClassName = c => S(c).replace(/^(.*?)\s*\(Unchained\)$/i, 'Unchained $1').replace(/\s*\([^)]*\)/g, '').trim();
const r20Clean = n => S(n).replace(/ x[0-9]+$/, '').replace(/\(([^\)]*)\)/g, '').trim();

/** Heavy load for a Strength score (Core Rulebook table 7-4), times the size multiplier for bipeds. */
function r20HeavyLoad(str, size) {
  const T = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 115, 130, 150, 175, 200, 230, 260, 300, 350, 400, 460, 520, 600, 700, 800, 920, 1040, 1200, 1400];
  const base = s => s <= 0 ? 0 : s < 30 ? T[s] : base(s - 10) * 4;
  const mult = { Fine: 1 / 8, Diminutive: 1 / 4, Tiny: 1 / 2, Small: 3 / 4, Medium: 1, Large: 2, Huge: 4, Gargantuan: 8, Colossal: 16 }[size] || 1;
  return Math.floor(base(str) * mult);
}

/** Everything a sheet needs about one spell on a caster's list: names, the rule lines, DC and the description. */
function r20SpellInfo(name, lvl, K) {
  const { sp = {} } = spellParts(name), t = S(sp.text);
  const line = re => { const m = re.exec(t); return m ? m[1].trim() : ''; };
  const sch = /School ([a-z]+)(?: \(([^)]+)\))?(?: \[([^\]]+)\])?/i.exec(t) || [];
  const saves = !!sp.save && !/^none/i.test(sp.save) && lvl > 0;
  const desc = r20OwnText(t).split(/\n\n+/).filter(b => !/^(School|Casting Time|Components|Range|Area|Targets?|Effect|Duration|Saving Throw)\b/.test(b)).join('\n\n').trim() || r20OwnText(t);
  return {
    name: name.replace(/\s*\(x\d+\)$/, ''), lvl, cl: K.cl + spellClMore(K, sp), clMore: spellClMore(K, sp), dcMore: K.dcSchool[lc(sp.n)] || 0, components: line(/\nComponents ([^\n]+)/), castTime: S(sp.ct), range: S(sp.rng), duration: S(sp.dur),
    area: line(/\nArea ([^\n]+)/), effect: line(/\nEffect ([^\n]+)/), target: line(/\nTargets? ([^\n]+)/),
    save: S(sp.save || 'none'), saves, dc: saves ? slotDc(K, name, lvl) : null, sr: S(sp.sr || 'no'),
    school: r20Cap(sp.sch || sch[1] || ''), subschool: S(sch[2]), descriptor: S(sch[3]), levels: line(/; Level ([^\n]+)/), desc
  };
}
/** Every spell on every caster's list, by spell level and then by name: [{ K, info }]. */
function r20AllSpells(R) {
  const out = [];
  for (const K of R.casterCalc) { const book = bookWithBonus(K);
    for (const [lv, names] of Object.entries(book)) for (const n of (names || []).filter(Boolean).sort((a, b) => a.localeCompare(b))) { const info = r20SpellInfo(n, +lv, K); info.src = spellSource(K, n, +lv); info.desc = srcLine(info.src, info.desc); out.push({ K, info }); } }
  return out;
}
/** Class features, class choices, archetypes, racial traits and homebrew abilities, one per cleaned name, each
    description starting with its Source line (83-sources.js): [{ name, desc, cls|null, src, kind }], kind 'race', 'class',
    'homebrew', 'mythic' or 'general', in the order of r20InOrder.
    opts.mythic adds the mythic path abilities and general mythic features (the Roll20 sheets have no mythic section;
    the Foundry export writes its own mythic items). opts.uses (exportUses, 85-vtt-extras.js) puts what can be done only so often
    a day on its entry (uses: its row, and a first line in desc); limited powers with no entry yet get one. */
function r20Features(opts) {
  const out = [], seen = new Set();
  const U = opts && opts.uses;
  const add = (kind, name, src, text, cls, of) => { const k = lc(r20Clean(name)); if (!k || seen.has(k)) return; seen.add(k); const uses = of && of.v ? of : U && of ? U.take(of.kind, of.n, cls) : null;
    out.push(Object.assign({ name: S(name), desc: srcLine(src, [uses && usesLine(uses), text].filter(Boolean).join('\n')), cls: cls || null, src, kind }, uses ? { uses } : {})); };
  for (const f of sheetFeatures()) if (!f.rep) add('class', r20Cap(featureTitle(f)), classFeatureSource(f), alwaysOnText(f) || (f.arch ? r20Text(archFeatureText(f.arch, f.archName || f.n)) : featureText(f.cls, f.n)), f.cls, { kind: 'class', n: f.n }); // 84-feature-text.js
  for (const p of choicePicks()) add('class', p.n, choiceSource(p), p.rec && p.rec.text ? r20Text(p.rec.text) : '', p.cls, { kind: 'class', n: p.n });
  for (const r of hbAbilityRows()) add('homebrew', r.e.n, homebrewSource(r), homebrewText(r), null, r.e.type === 'power' ? { kind: 'power', n: r.e.n } : null); // 56-homebrew-packs.js
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)) || {}, cls = r20HeldName(a.cls || C.cls); add('class', an + ' archetype', archetypeSource(cls), archetypeRest(an), cls); }
  const picked = n => racePickText(n) ? `Chosen: ${racePickText(n)}\n` : ''; // 19-race-picks.js
  const rp = raceTraitPoints();
  const addBuilt = () => { for (const { t, n } of builtNamed()) add('race', n, raceTraitSource(['Racial trait', rp(n)].filter(Boolean).join(', ')), picked(t.n) + r20Text((RB.traits.get(lc(t.n.replace(/\s*\(.*\)$/, ''))) || {}).text), null, { kind: 'race', n: t.n }); };
  if (customRace()) addBuilt();
  else {
    const r = RACE.get(lc(C.race.std)) || {}, rep = stdReplaced(), recs = raceTraitsOf(r.n);
    for (const t of (r.traits || []).filter(t => !rep.has(lc(t)))) add('race', t, raceTraitSource('Racial trait'), picked(t) + r20Text((recs.find(x => x.kind === 'standard' && lc(x.n) === lc(t)) || {}).text), null, { kind: 'race', n: t });
    for (const a of C.race.alts || []) add('race', a.n, raceTraitSource('Alternate racial trait'), picked(a.n) + r20Text((recs.find(x => lc(x.n) === lc(a.n)) || {}).text), null, { kind: 'race', n: a.n });
    addBuilt(); for (const [k, v] of pointsQualities()) add('race', `${k}: ${v}`, raceTraitSource('Racial trait'), '', null);
  }
  for (const f of fcbExport()) add(f.cls ? 'class' : 'general', f.n, f.src, f.text, f.cls); // 34-favored-class.js
  const M = opts && opts.mythic ? mythicCalc() : null; // 99-mythic.js
  if (M) {
    for (const a of M.abilities) add('mythic', a.n, mythicSource('Mythic path ability', a.tier, a.path), r20Text((mythAbilRec(a.n) || {}).text), null);
    for (const n of M.features) { const g = MYTHIC_FEATURES.find(f => f[1] === n); add('mythic', n, mythicSource(g ? 'General mythic feature' : 'Mythic path feature', g ? g[0] : n === ((D.mythic_paths || {})[M.path] || {}).last ? 10 : 1, M.path), g ? g[2] : '', null); }
  }
  // limited powers that aren't an entry yet: domain and bloodline powers, hero points...
  if (U) for (const r of U.left()) if (!/^(fe|tr):/.test(r.key) && !(r.key === 'mythic' && !opts.mythic)) add(r.cls ? 'class' : r.key.startsWith('ra:') ? 'race' : r.key === 'mythic' ? 'mythic' : 'general', seen.has(lc(r20Clean(r.n))) && r.cls ? `${r.n}, ${r.cls}` : r.n, r.src || (r.house ? 'House rule' : r.cls ? r20ClassName(r.cls) : ''), S(r.text), r.cls, r);
  if (U) add('general', 'Weapon and armor proficiencies', '', profText().map(([l, t]) => `${l}: ${t}`).join('\n'), null); // 77-proficiency-view.js
  if (customRace() || pointsOn()) for (const f of out) if (f.kind === 'race' && rp(f.name)) f.rp = rp(f.name);
  return r20InOrder(out);
}
/** The text of a homebrew ability (a row of hbAbilityRows): its line, then the whole text. A line that only is the start of the text, cut off, is left out. */
function homebrewText(r) {
  const text = r20Text(r.e.text), flat = s => S(s).replace(/\s+/g, ' ').trim(), cut = /^([^…]{20,})…\s*/.exec(flat(r.line));
  const line = text && cut && flat(r.e.text).startsWith(cut[1].trim()) ? flat(r.line).slice(cut[0].length) : text && flat(text).startsWith(flat(r.line)) ? '' : r.line;
  return [line, text].filter(Boolean).join('\n');
}
/** Skinshaping that is always on (37-skinshaper.js): one line with what the form gives; the rules for changing shape don't apply. '' for every other feature. */
function alwaysOnText(f) { const w = f.arch && /^skinshaping\b/i.test(f.n) ? wildChoice(R) : null; return w && w.form.own ? `Constant. ${skinLine(w.form)}.` : ''; }
/** An archetype's text without the features that have an entry of their own, so nothing stands on the sheet twice. */
function archetypeRest(an) {
  let t = r20Text((ARCH.get(lc(an)) || {}).text); const own = sheetFeatures().filter(f => f.arch && !f.rep && lc(f.arch) === lc(an)).map(f => r20Text(archFeatureText(f.arch, f.archName || f.n))).filter(x => x.length > 20);
  for (const x of own.sort((a, b) => b.length - a.length)) t = t.replace(x, '');
  return t.replace(/\n{3,}/g, '\n\n').trim();
}
/** A class by the name the character holds it under: the archetype data writes some in lower case. */
const r20HeldName = cls => (heldClasses().find(([c]) => lc(c) === lc(cls)) || [cls])[0];
/** The order of the features on every sheet: racial traits, each class (archetypes first, then by class level, entries without
    a level last), homebrew, mythic, general. Entries of the same place keep the order they came in. */
function r20InOrder(list) {
  const KINDS = ['race', 'class', 'homebrew', 'mythic', 'general'], classes = heldClasses().map(([c]) => c);
  const place = f => { const i = classes.indexOf(f.cls), at = r20Source('Source: ' + f.src);
    return [KINDS.indexOf(f.kind), f.kind !== 'class' ? 0 : i < 0 ? classes.length : i, f.kind !== 'class' ? 0 : / archetype$/.test(f.name) ? 0 : at ? at.n || at.lvl : 99]; };
  return list.map(f => [place(f), f]).sort(([a], [b]) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]).map(([, f]) => f);
}
/** What a race builder trait costs, by its name: "4 RP", "3 RP, taken 2 times"; '' without a known cost (a standard race's traits have none). */
function raceTraitPoints() {
  const by = new Map(), key = n => lc(r20Clean(n));
  { const list = builtNamed(), cost = raceTraitCost(list.map(x => x.t), ownAs());
    list.forEach(({ t, n }, i) => { if (!RB.traits.has(lc(t.n)) && (t.rp == null || t.rp === '')) return; const x = by.get(key(n)) || { rp: 0, n: 0 }; x.rp += cost[i]; x.n++; by.set(key(n), x); }); }
  return n => { const x = by.get(key(n)); return x ? `${x.rp} RP${x.n > 1 ? `, taken ${x.n} times` : ''}` : ''; };
}
const r20FeatText = n => r20OwnText((findFeat(n) || {}).text) || S((C.featDesc || {})[n]);
const r20TraitText = (t, uses) => srcLine(traitSource(t), (uses ? usesLine(uses) + '\n' : '') + r20Text((TRAIT.get(lc(t.n)) || {}).text) || S(t.effect));
/* ----- what an item does, in a player's words -----
   C.gear keeps it as the builder counts it ("skill:Perception competence +5"); a sheet gets "+5 Perception (competence)".
   gearSaid reads that back (88-roll20-read.js). What couldn't be read back stays as the builder has it. */
const FX_SAID = /^([+-]\d+) (.+?)(?: \(([a-z ]+)\))?$/;
function gearSaid(text) {
  const out = S(text).split(', ').map(p => { const m = FX_SAID.exec(p.trim()); if (!m) return null; const n = m[2], k = Object.keys(COND_NAMES).find(k => lc(COND_NAMES[k]) === lc(n)); // 20-effects.js
    const t = ABIL.includes(n) ? n : k === 'ac' ? 'AC' : k || (SKILL_NAMES.has(lc(n)) || /^(Perform|Craft|Profession|Lore|Artistry) \(/.test(n) ? 'skill:' + n : ''); return t && `${t}${m[3] ? ' ' + m[3] : ''} ${m[1]}`; });
  return out.length && out.every(Boolean) ? out.join('; ') : '';
}
const fxKey = s => parseEffects(s).map(e => [lc(e.t), e.type || 'untyped', e.v, e.set, e.cond, e.own, e.enh, e.bad].join('|')).sort().join(';');
function gearSays(g) {
  const fx = S(g.effects).trim(); if (!fx) return ''; const said = bfFxText(fx.split(/;\s*/).filter(p => !/^(maxdex|acp|asf)\b/.test(p)).join('; ')); // 94-buffs.js; armor has its own row for those
  return said && (gearEffectGuess(g.item, '') === fx || fxKey(gearSaid(said)) === fxKey(fx)) ? said : fx;
}
/** The bonuses to one save ("Fortitude") that count only sometimes, for the note beside it. DF: exportDefenses (85-vtt-extras.js). */
const r20SaveNote = (DF, w) => DF.saves.filter(c => new RegExp(`\\d (saves|${w})\\b`).test(c.txt)).map(c => c.txt).join('; ');
/** "1d8+5", "19-20/x2" as numbers: damage dice, bonus, what comes after, crit range and multiplier. */
function attackNumbers(dmg, crit) {
  const d = /^(\d+d\d+)\s*([+-]\s*\d+)?(.*)$/.exec(S(dmg).trim()) || [], cr = /(?:(\d+)-20)?\s*\/?\s*x(\d+)/.exec(S(crit)) || [];
  return { dice: d[1] || '', plus: d[2] ? parseInt(d[2].replace(/\s/g, '')) : 0, more: S(d[3]).trim(), critRange: cr[1] ? +cr[1] : 20, critMult: cr[2] ? +cr[2] : 2 };
}
/** The ability in an attack row's damage: the row's own, or the one a class feature adds to a gun or crossbow ("gun training (Dex)"); '' for none. */
function r20DmgAbility(x) {
  if (x.dmgAbil !== 'none' && x.dmgParts[0].v) return x.dmgAbil;
  for (const p of x.dmgParts.slice(1)) { const m = /(?:^|\()(Str|Dex|Con|Int|Wis|Cha)(?= [+-]?\d|\)|$)/.exec(p.src); if (m && p.v) return m[1]; }
  return '';
}
/** Weapon attacks as plain numbers: name, attack bonuses, damage dice and bonus, crit range and multiplier. */
function r20Attacks(R) {
  return R.attacks.filter(x => x.label && x.its[0] !== 'auto').map(x => {
    const w = x.w || {};
    const reach = attackRange(x);
    return { name: x.label, its: x.its, dmg: S(x.dmg), ...attackNumbers(x.dmg, x.crit), crit: S(x.crit), type: S(w.type), range: reach.ft,
      ranged: reach.ranged, abil: x.abil, dmgAbil: r20DmgAbility(x), dmgTimes: x.mult, note: [x.a && x.a.note, x.prof === false ? 'not proficient' : '', ...optionLines(x)].filter(Boolean).join('; ') };
  });
}
