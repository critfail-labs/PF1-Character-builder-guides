/* ---------- Roll20 export: shared parts ----------
   The Roll20 button (87-roll20-ui.js) writes the character for one of two Roll20 character sheets:
   - Roll20's official sheet (the official sheet; 86-roll20-official.js): a VTT Enhancement Suite character file that
     the free browser add-on loads onto a character with its Overwrite button.
   - Community sheet (86-roll20-community.js): text pasted into that sheet's HeroLab Character Import box.
   This file holds what both use: text clean-up, class names, carrying capacity and the spell details read from the
   builder's spell records. */
const ABIL_NAMES = { Str: 'Strength', Dex: 'Dexterity', Con: 'Constitution', Int: 'Intelligence', Wis: 'Wisdom', Cha: 'Charisma' };
const ALIGN_NAMES = { LG: 'Lawful Good', NG: 'Neutral Good', CG: 'Chaotic Good', LN: 'Lawful Neutral', N: 'Neutral', CN: 'Chaotic Neutral', LE: 'Lawful Evil', NE: 'Neutral Evil', CE: 'Chaotic Evil' };
const S = v => String(v == null ? '' : v);
const sgnS = v => (+v >= 0 ? '+' : '') + (+v || 0);
const r20Text = t => S(t).replace(/^Source [^\n]*\n/, '').trim();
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
  const base = name.replace(/\s*\(.*\)$/, ''), sp = SPELL.get(lc(base)) || {}, t = S(sp.text);
  const line = re => { const m = re.exec(t); return m ? m[1].trim() : ''; };
  const sch = /School ([a-z]+)(?: \(([^)]+)\))?(?: \[([^\]]+)\])?/i.exec(t) || [];
  const saves = !!sp.save && !/^none/i.test(sp.save) && lvl > 0;
  const desc = r20Text(t).split(/\n\n+/).filter(b => !/^(School|Casting Time|Components|Range|Area|Targets?|Effect|Duration|Saving Throw)\b/.test(b)).join('\n\n').trim() || r20Text(t);
  return {
    name: name.replace(/\s*\(x\d+\)$/, ''), lvl, cl: K.cl, components: line(/\nComponents ([^\n]+)/), castTime: S(sp.ct), range: S(sp.rng), duration: S(sp.dur),
    area: line(/\nArea ([^\n]+)/), effect: line(/\nEffect ([^\n]+)/), target: line(/\nTargets? ([^\n]+)/),
    save: S(sp.save || 'none'), saves, dc: saves ? K.dcBase + lvl + (K.dcSchool[sp.sch] || 0) : null, sr: S(sp.sr || 'no'),
    school: r20Cap(sp.sch || sch[1] || ''), subschool: S(sch[2]), descriptor: S(sch[3]), levels: line(/; Level ([^\n]+)/), desc
  };
}
/** Every spell on every caster's list: [{ K, info }]. */
function r20AllSpells(R) {
  const out = [];
  for (const K of R.casterCalc) { const book = withCaster(K, () => spellBook());
    for (const [lv, names] of Object.entries(book)) for (const n of (names || []).filter(Boolean)) { const info = r20SpellInfo(n, +lv, K); info.src = spellSource(K, n, +lv); info.desc = srcLine(info.src, info.desc); out.push({ K, info }); } }
  return out;
}
/** Class features, class choices, archetypes, racial traits and homebrew abilities, one per cleaned name, each
    description starting with its Source line (83-sources.js): [{ name, desc, cls|null, src }].
    opts.mythic adds the mythic path abilities and general mythic features (the Roll20 sheets have no mythic section;
    the Foundry export writes its own mythic items). */
function r20Features(opts) {
  const out = [], seen = new Set();
  const add = (name, src, text, cls) => { const k = lc(r20Clean(name)); if (!k || seen.has(k)) return; seen.add(k); out.push({ name: S(name), desc: srcLine(src, text), cls: cls || null, src }); };
  for (const f of sheetFeatures()) if (!f.rep) add(r20Cap(f.n), classFeatureSource(f), '', f.cls);
  for (const p of choicePicks()) add(p.n, choiceSource(p), p.rec && p.rec.text ? r20Text(p.rec.text) : '', p.cls);
  for (const r of hbAbilityRows()) add(r.e.n, homebrewSource(r), r.line + (r.e.text ? '\n' + r20Text(r.e.text) : ''), null); // 56-homebrew-packs.js
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)) || {}, cls = a.cls || C.cls; add(an + ' archetype', archetypeSource(cls), r20Text(a.text), cls); }
  if (C.race.mode === 'custom') for (const t of C.race.traits) add(t.n, raceTraitSource('Racial trait from the race builder'), r20Text((RB.traits.get(lc(t.n.replace(/\s*\(.*\)$/, ''))) || {}).text), null);
  else {
    const r = RACE.get(lc(C.race.std)) || {}, rep = stdReplaced(), recs = raceTraitsOf(r.n);
    for (const t of (r.traits || []).filter(t => !rep.has(lc(t)))) add(t, raceTraitSource('Racial trait'), r20Text((recs.find(x => x.kind === 'standard' && lc(x.n) === lc(t)) || {}).text), null);
    for (const a of C.race.alts || []) add(a.n, raceTraitSource('Alternate racial trait (ASK YOUR GM)'), r20Text((recs.find(x => lc(x.n) === lc(a.n)) || {}).text), null);
  }
  const M = opts && opts.mythic ? mythicCalc() : null; // 99-mythic.js
  if (M) {
    for (const a of M.abilities) add(a.n, mythicSource('Mythic path ability', a.tier, a.path), r20Text((mythAbilRec(a.n) || {}).text), null);
    for (const n of M.features) { const g = MYTHIC_FEATURES.find(f => f[1] === n); add(n, mythicSource(g ? 'General mythic feature' : 'Mythic path feature', g ? g[0] : n === ((D.mythic_paths || {})[M.path] || {}).last ? 10 : 1, M.path), g ? g[2] : '', null); }
  }
  return out;
}
const r20FeatText = n => r20Text((findFeat(n) || {}).text) || S((C.featDesc || {})[n]);
const r20TraitText = t => srcLine(traitSource(t), r20Text((TRAIT.get(lc(t.n)) || {}).text) || S(t.effect));
/** Weapon attacks as plain numbers: name, attack bonuses, damage dice and bonus, crit range and multiplier. */
function r20Attacks(R) {
  return R.attacks.filter(x => x.label && x.its[0] !== 'auto').map(x => {
    const w = x.w || {}, d = /^(\d+d\d+)\s*([+-]\s*\d+)?(.*)$/.exec(S(x.dmg).trim()) || [];
    const cr = /(?:(\d+)-20)?\s*\/?\s*x(\d+)/.exec(S(x.crit)) || [];
    const rng = /(\d+)\s*ft/.exec(S(w.range));
    return { name: x.label, its: x.its, dmg: S(x.dmg), dice: d[1] || '', plus: d[2] ? parseInt(d[2].replace(/\s/g, '')) : 0, more: S(d[3]).trim(),
      critRange: cr[1] ? +cr[1] : 20, critMult: cr[2] ? +cr[2] : 2, crit: S(x.crit), type: S(w.type), range: rng ? +rng[1] : 0,
      ranged: /ranged/i.test(S(w.cat)) || !!rng, note: [x.a && x.a.note, x.prof === false ? 'not proficient' : ''].filter(Boolean).join('; ') };
  });
}
