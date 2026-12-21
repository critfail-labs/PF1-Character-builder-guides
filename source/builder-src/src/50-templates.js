/* ---------- template from a guide build ---------- */
const GEAR_FX = [
  [/^headband of alluring charisma \+(\d)/i, m => `Cha enhancement +${m[1]}`],
  [/^headband of vast intelligence \+(\d)/i, m => `Int enhancement +${m[1]}`],
  [/^headband of inspired wisdom \+(\d)/i, m => `Wis enhancement +${m[1]}`],
  [/^belt of physical might \+(\d) \((\w+), (\w+)\)/i, m => `${m[2]} enhancement +${m[1]}; ${m[3]} enhancement +${m[1]}`],
  [/^belt of incredible dexterity \+(\d)/i, m => `Dex enhancement +${m[1]}`],
  [/^belt of mighty constitution \+(\d)/i, m => `Con enhancement +${m[1]}`],
  [/^belt of giant strength \+(\d)/i, m => `Str enhancement +${m[1]}`],
  [/^cloak of resistance \+(\d)/i, m => `saves resistance +${m[1]}`],
  [/^amulet of natural armor \+(\d)/i, m => `AC natural +${m[1]}`],
  [/^ring of protection \+(\d)/i, m => `AC deflection +${m[1]}`],
  [/^dusty rose prism ioun stone/i, () => 'AC insight +1'],
  [/^orange prism ioun stone/i, () => 'cl insight +1'],
  [/^pale green prism ioun stone/i, () => 'attack competence +1; saves competence +1; skills competence +1'],
  [/^bracers of armor \+(\d)/i, m => `AC armor +${m[1]}`],
  [/^boots of striding and springing/i, () => 'speed enhancement +10'],
  [/^masterwork thieves'? tools/i, () => 'skill:Disable Device circumstance +2'],
  [/^eyes of the eagle/i, () => 'skill:Perception competence +5'],
  [/^cloak of elvenkind/i, () => 'skill:Stealth competence +5'],
  [/^belt of physical perfection \+(\d)/i, m => `Str enhancement +${m[1]}; Dex enhancement +${m[1]}; Con enhancement +${m[1]}`],
  [/^headband of mental prowess \+(\d) \((\w+), (\w+)\)/i, m => `${m[2]} enhancement +${m[1]}; ${m[3]} enhancement +${m[1]}`],
];
function gearEffectGuess(item, note) {
  for (const [re, f] of GEAR_FX) { const m = re.exec(item); if (m) return f(m); }
  const ar = armorEffect(item); if (ar) return ar;
  return '';
}
// "+2 leather armor", "Studded leather", "+1 heavy wooden shield": base numbers from the equipment table plus enhancement
function armorEffect(item) {
  const m = /^(?:\+(\d)\s+)?(.+?)$/.exec(String(item).trim()); if (!m) return '';
  const enh = +(m[1] || 0); const base = m[2].replace(/\s*\(.*\)$/, '').replace(/\b(Fine|Diminutive|Tiny|Small|Medium|Large|Huge)\s+/g, '');
  // "+1 brawling mithral chain shirt": drop leading words (special abilities, materials) until an armor or shield matches
  const words = base.split(/\s+/); const cands = [];
  for (let i = 0; i < words.length; i++) { const b = words.slice(i).join(' '); cands.push(b, b.replace(/ armor$/i, '')); }
  let e = null; for (const c of cands) { e = EQUIP.get(lc(c)); if (e && /^armor|^shield/.test(e.g || '')) break; e = null; }
  if (!e) return '';
  const isShield = /shield/.test(e.g); const ac = +String(e.ac).replace('+', '') || 0;
  const mith = /mithral/i.test(base), dark = /darkwood/i.test(base); // special materials (Core Rulebook)
  const out = [`AC ${isShield ? 'shield' : 'armor'} +${ac + enh}`];
  if (!isShield && e.maxdex && e.maxdex !== '—') out.push('maxdex =' + (+String(e.maxdex).replace('+', '') + (mith ? 2 : 0)));
  const mw = enh > 0 || /\b(masterwork|mithral|adamantine|darkwood|dragonhide)\b/i.test(base); // masterwork armor: check penalty 1 less
  const acp = Math.min(0, (+e.acp || 0) + (mw ? 1 : 0) + (mith ? 3 : 0) + (dark ? 2 : 0)); if (acp) out.push('acp =' + acp);
  const asf = Math.max(0, (parseInt(e.asf) || 0) - (mith ? 10 : 0)); if (asf) out.push('asf =' + asf);
  return out.join('; ');
}
function normSpellName(n) {
  const base = String(n).replace(/\s*\((quickened|extended|persistent|heightened|[a-z ]+)\)\s*$/i, '');
  const tag = String(n).slice(base.length);
  let sp = SPELL.get(lc(base));
  if (!sp) { const m = /^(lesser|greater|mass|communal|improved) (.+)$/i.exec(base); if (m) sp = SPELL.get(lc(m[2] + ', ' + m[1])); }
  return sp ? sp.n + tag : base.replace(/\b\w/g, ch => ch.toUpperCase()) + tag;
}
function fromGuideBuild(b, cls, gi) {
  cls = cls || 'Bard'; useClass(cls, gi);
  const c = blankFor(cls); c.guide = +gi || 0;
  c.name = b.name; c.level = b.level || 12; c.alignment = b.alignment || ''; c.standard = b.standard || c.standard;
  const pb = /(\d+)-point/.exec(c.standard || ''); if (pb) c.pbBudget = +pb[1]; else if (/vessa/i.test(c.standard)) c.pbBudget = 25;
  if (b.point_buy) c.pointBuy = Object.assign({}, b.point_buy);
  c.increases = Object.assign({}, c.increases, b.ability_increases || {});
  c.inherent = Object.assign({}, b.inherent_bonuses || {});
  // class levels: from levels[].class when given, else expand classes [[name, n], ...] in order
  const lvCls = (b.levels || []).map(x => x.class).filter(Boolean);
  if (lvCls.length >= c.level) c.classLevels = lvCls.slice(0, c.level).map(x => D.classes[x] ? x : cls);
  else if (Array.isArray(b.classes)) { c.classLevels = []; for (const [n, k] of b.classes) for (let i = 0; i < k; i++) c.classLevels.push(D.classes[n] ? n : cls); }
  const fav = /^([A-Z][\w ()]*?):/.exec(b.favored_class_bonus || ''); if (fav) { const f = c.classLevels.includes(fav[1]) ? fav[1] : c.classLevels.find(x => x.startsWith(fav[1])); if (f) c.favored = f; }
  c.template = { cls, guide: G.guide, guideTitle: G.title + ' v' + G.version, build: b.name, page: b.page, summaryOnly: !!b.summary_only };
  for (let l = 1; l <= 20; l++) c.fcb[l] = /skill/i.test(b.favored_class_bonus || '') ? 'skill' : 'hp';
  // race
  const r = c.race; r.traits = [];
  if (b.race && b.race.custom) {
    r.mode = 'custom'; r.name = b.race.name; r.power = b.race.power || 'monstrous'; r.rpLimit = b.race.rp || 25;
    for (const t of b.race.traits || []) {
      const cat = lc(t.category), ch = t.choice;
      if (cat === 'type') { const ty = RB.types.find(x => ch.startsWith(x.n)); r.type = ty ? ty.n : ch; const st = /\((.*)\)/.exec(ch); r.subtype = st ? st[1] : ''; }
      else if (cat === 'size') r.size = ch;
      else if (cat === 'base speed') r.speed = /slow/i.test(ch) ? 'Slow Speed' : 'Normal Speed';
      else if (cat === 'ability score modifiers') {
        r.abilQ = ch.replace(/\s*\(.*$/, ''); r.abilMods = { Str: 0, Dex: 0, Con: 0, Int: 0, Wis: 0, Cha: 0 };
        for (const seg of String(t.effect || '').replace(/[−–]/g, '-').split(';')) { const m = /([+-]\d+)\s+(.+)/.exec(seg.trim()); if (!m) continue; for (const a of m[2].split(/,\s*|\s+and\s+/)) if (ABIL.includes(a.trim())) r.abilMods[a.trim()] = +m[1]; }
      }
      else if (cat === 'languages') r.lang = ch;
      else {
        let n = ch.replace(/\s*\((second|third|fourth) time\)/i, ''); let param = '';
        if (!RB.traits.get(lc(n))) { const pm = /^(.+?)\s*\((.*)\)$/.exec(n); if (pm && RB.traits.get(lc(pm[1]))) { n = pm[1]; if (!/^(standard|advanced|monstrous)$/i.test(pm[2])) param = pm[2]; } }
        const def = RB.traits.get(lc(n)); if (def) n = def.n;
        const effect = n === 'Skill Bonus' && param ? `skill:${param} racial +2` : def ? deriveEffect(def.text) : '';
        r.traits.push({ n, param, effect, note: t.effect || '' });
      }
    }
  } else if (b.race) {
    r.mode = 'standard'; r.name = b.race.name; r.std = (D.races.find(x => lc(x.n) === lc(b.race.name)) || { n: b.race.name }).n;
    const m = /\+2 (Str|Dex|Con|Int|Wis|Cha)/.exec(b.race.racial || ''); if (m) r.stdChoice = m[1];
    const am = b.race.ability_modifier; if (am && typeof am === 'object') { const k = Object.keys(am).find(a => am[a] === 2); if (k) r.stdChoice = k; }
  }
  c.traits = (b.traits || []).map(n => { const t = TRAIT.get(lc(n)); return { n: t ? t.n : n, effect: t ? deriveEffect(t.text) : '' }; });
  c.archetypes = [].concat((b.bard && b.bard.archetype) || b.archetype || b.archetypes || []).filter(Boolean);
  c.vp = Object.assign({}, (b.bard || {}).versatile_performances || {});
  // class choices that create feat slots must be in place before feats are assigned
  const rl = (cn, L) => { let k = 0; for (let l = 1; l <= L; l++) if ((c.classLevels[l - 1] || cls) === cn) k++; return k; };
  const rogueCls = ['Rogue (Unchained)', 'Rogue'].find(x => c.classLevels.includes(x)) || 'Rogue (Unchained)';
  for (const [L, t] of Object.entries(b.rogue_talents || {})) c.talents[rl(rogueCls, +L) || +L] = t;
  for (const [L, w] of Object.entries(b.finesse_training || {})) if (+L > 1) c.finesse[rl(rogueCls, +L) || +L] = w;
  for (const [L, sk] of Object.entries(b.rogues_edge || {})) c.edge[rl(rogueCls, +L) || +L] = sk;
  if (b.wizard) { const sch = /^(\w+)/.exec(b.wizard.school || ''); const rec = sch && (D.options.school || []).find(x => x.n.startsWith(sch[1])); c.school = rec ? rec.n : (b.wizard.school || ''); c.opp = (b.wizard.opposition || []).slice(0, 2); c.arcaneBond = b.wizard.arcane_bond || ''; }
  c.headband = (b.headband_skills || []).slice(0, 3);
  for (const cn of new Set(c.classLevels)) { const r = rulesFor(cn); if (r.template) r.template(b, c); } // class choices (blessings, maneuver training...)
  // feats: use the guide's slot labels where given (character / race / class bonus), else character slots first
  const raceSlotFree = () => !c.feats.race && raceFeaturesOf(c).bonusFeat > 0;
  const classSlots = withChar(c, () => featSlots().filter(x => x.key && !/^c\d|^race|^b\d/.test(x.key)));
  const takeClassSlot = (n, lvl) => { const sl = classSlots.find(x => x.lvl === lvl && !x.used && (!x.fixed || lc(x.fixed) === lc(n))) || classSlots.find(x => !x.used && x.fixed && lc(x.fixed) === lc(n)); if (!sl) return false; sl.used = true; if (!sl.fixed) c.feats[sl.key] = n; return true; };
  for (const lv of b.levels || []) {
    const names = lv.feat_slots ? Object.keys(lv.feat_slots) : (lv.feats || []);
    for (const n of names) {
      // a feat a racial trait or archetype grants (Quick Reactions: Improved Initiative) fills its granted slot
      const granted = classSlots.find(x => !x.used && x.fixed && lc(x.fixed) === lc(n)); if (granted) { granted.used = true; continue; }
      const slot = (lv.feat_slots || {})[n] || '';
      const key = 'c' + lv.lvl;
      if (/^race/i.test(slot) && raceSlotFree()) c.feats.race = n;
      else if ((/^(character|\d+(st|nd|rd|th) level)/i.test(slot) || !slot) && lv.lvl % 2 === 1 && !c.feats[key]) c.feats[key] = n;
      else if (slot && !/^(character|race|\d+(st|nd|rd|th) level)/i.test(slot) && takeClassSlot(n, lv.lvl)) { /* class bonus slot */ }
      else if (!slot && takeClassSlot(n, lv.lvl)) { /* unlabelled feat at a level with a class bonus slot (wizard 5, fighter 2...) */ }
      else if (raceSlotFree() && lv.lvl === 1) c.feats.race = n;
      else c.bonusFeats.push({ n, lvl: lv.lvl, why: slot || 'Bonus feat' });
    }
  }
  c.skills = Object.assign({}, b.skills || {});
  for (const [k, v] of Object.entries(b.spells_known || {})) c.spells[k] = v.map(normSpellName);
  for (const [k, v] of Object.entries(b.spells_prepared || {})) c.prepared[k] = v.map(normSpellName);
  // A prepared mage armor with no armor worn: the guide's AC usually assumes it is cast. Added as a switchable bonus.
  if (Object.values(c.prepared).flat().some(n => /^mage armor$/i.test(n)) && !c.gear.some(g => /AC armor/.test(g.effects || '')) && !(b.gear || []).some(g => /armor|shirt|breastplate|mail|plate/i.test(g.item) && !/natural armor/i.test(g.item))) c.bonuses.push({ source: 'Mage armor (spell, while active)', effect: 'AC armor +4' });
  // nature bond
  const nb = b.nature_bond;
  if (nb) {
    if (/domain/i.test(nb.choice)) { c.bond = 'domain'; const d = D.domains.find(x => [nb.domain, nb.domain + ' Domain', String(nb.domain).replace(/ Domain$/, '')].some(y => lc(y) === lc(x.n))); c.domain = d ? d.n : nb.domain; }
    else { c.bond = 'companion'; const cp = b.companion || {}; const k = COMP.get(lc(nb.type || '')) || COMP.get(lc(cp.creature || '')); c.comp = { kind: k ? k.n : '', name: nb.companion || cp.name || '', incs: {}, feats: (cp.feats || []).filter(f => !/\(bonus\)/i.test(f)), skills: '', tricks: '', effects: '' }; for (const l of [4, 9, 14, 20]) c.comp.incs[l] = 'Str'; }
  }
  c.gear = (b.gear || []).map(g => { const forComp = !!g.for || /\(for (the )?\w+\)/i.test(g.item); const item = g.item.replace(/\s*\(for (the )?\w+\)/i, ''); return { item: (g.qty > 1 ? item + ' ×' + g.qty : item), market: g.market, paid: g.paid, how: g.how === 'crafted' ? (g.paid === g.market / 2 ? 'crafted' : 'custom') : g.how === 'found' ? 'found' : (g.paid !== g.market ? 'custom' : 'bought'), effects: gearEffectGuess(item, g.note), note: (g.note || '') + (g.for ? ' For ' + g.for + '.' : ''), forComp }; });
  // attacks: weapons in the gear list; a second weapon marked "off hand" makes a two-weapon pair
  const weapons = (b.gear || []).map(g => g.item).filter(n => { const w = weaponOf(n).w; return w && w.dmg; });
  const finesse = (b.levels || []).some(l => (l.feats || []).includes('Weapon Finesse')) || (b.finesse_training || {})[1] === 'Weapon Finesse';
  const twf = weapons.some(n => /off hand/i.test(n));
  c.attacks = weapons.map((n, i) => { const w = weaponOf(n).w; const light = /light/i.test(w.cat || '') || /rapier|whip/i.test(w.n); return { weapon: n, abil: finesse && light ? 'Dex' : 'Str', dmgAbil: 'Str', enh: '', hand: twf ? (/off hand/i.test(n) ? 'off' : (i === 0 ? 'main' : 'one')) : 'one' }; });
  c.rulings = (b.rulings || []).map(s => { const m = /^(RAW|RULE|FAQ|HOUSE RULE|ASK YOUR GM|GM RULING[^:]*):\s*(.*)$/.exec(s); return m ? { label: m[1] === 'RULE' ? 'RAW' : m[1], text: m[2], date: '', from: 'guide' } : { label: 'ASK YOUR GM', text: s, date: '', from: 'guide' }; });
  if (b.eitr) c.rulings.push({ label: 'THIRD-PARTY', text: typeof b.eitr === 'string' ? b.eitr : Object.entries(b.eitr).map(([k, v]) => k + ': ' + v).join(' '), date: '', from: 'guide' });
  const gt = b.gear_totals || {};
  c.wealth = gt.budget || (gt.paid != null && gt.unspent != null ? gt.paid + gt.unspent : gt.paid != null && gt.left != null ? gt.paid + gt.left : '') || (c.level === 12 ? 108000 : '');
  const sm = Object.assign({}, b.summary || {});
  if (sm.hp != null && sm.hp_house_rule == null) sm.hp_house_rule = sm.hp;
  c.expected = Object.assign(sm, { spells_per_day: b.spells_per_day, gear_totals: b.gear_totals });
  if (b.companion) { c.expected.comp_hp = b.companion.hp; c.expected.comp_ac = b.companion.ac; }
  const role = Object.entries(G.ratings).find(([k, v]) => k.startsWith('role:') && /sample build/i.test(v.note || ''));
  c.summary = b.thirty_second || b.summary_text || (role ? role[1].note : '');
  c.tactics = b.tactics || (CLASS_RULES[cls] || {}).tactics || '';
  return c;
}
/* Quick start from a guide build path (summary-level builds: race, scores, archetype, feats by level as text).
   Names are matched against the reference data; anything that doesn't match is left for the player. */
/* Feats named in a build-path level entry: "Cleric 3: Power Attack", "style: Rapid Shot", "Improved Trip (B)",
   "Spell Focus (conj.)", "Combat Reflexes (human: Weapon Focus)", "bloodline feat: Empower Spell or Extend Spell".
   A bracketed word is kept only when it reads like the feat's choice (a weapon, school or skill), not a note. */
const NOT_FEAT = /\b(talents?|tricks?|powers?|hex|hexes|deeds?|arcanas?|revelations?|discover(?:y|ies)|exploits?|mercy|cruelty|infusions?|stunts?|rage power|ki power|order|bloodline power)\b/i;
function pathFeats(frag) {
  let s = String(frag).trim().replace(/^[A-Z][A-Za-z' -]*? \d+(?:st|nd|rd|th)?:\s*/, '').replace(/^(?:style|bonus feat|bloodline feat|combat feat|feat|human|race|racial)\s*:\s*/i, '').replace(/\.$/, '');
  // where the feat came from, written around it: "(B) Rapid Shot", "Weapon Focus (katana) (human)", "Weapon Focus (wakizashi) (bonus: weapon training trick)"
  if (/\((?:free: )?(?:the )?(?:eidolon|companion|animal companion|familiar|mount|phantom|cohort)'?s? (?:feat|bonus feat)\)$/i.test(s)) return []; // the eidolon's or companion's own feat, not the character's
  s = s.replace(/^\((?:B|bonus)\)\s*/i, ''); for (let k = 0; k < 2; k++) s = s.replace(/^(.+?)\s*\((?:B|bonus(?:[:;,][^)]*)?|human|race|racial|bonus feat)\)$/i, '$1');
  const exact = FEAT.get(lc(s)); if (exact) return [exact.n];
  if (!findFeat(s.replace(/\s*\(.*$/, '')) && / or /.test(s)) s = s.split(/ or /)[0].trim(); // first of two choices
  const m = /^(.+?)\s*\(([^)]*)\)$/.exec(s);
  if (m && NOT_FEAT.test(m[2])) return []; // "Quick Study (talent)": a class talent, trick or power that shares a feat's name
  const f = findFeat(m ? m[1] : s); if (!f) return [];
  let p = m ? m[2].trim() : ''; const out = [];
  const extra = /^(?:human|race|racial)\s*:\s*(.+)$/i.exec(p); if (extra) { out.push(...pathFeats(extra[1])); p = ''; }
  const school = p && SCHOOLS.find(x => lc(x).startsWith(lc(p).replace(/\.$/, '')) && p.length >= 4); if (school) p = lc(school);
  const keep = p && /^[A-Za-z][A-Za-z '\-]{1,30}$/.test(p) && !/ or |\b(race|racial|bonus|human|feat|class|level|style|b)\b/i.test(p);
  return [keep ? `${f.n} (${p})` : f.n, ...out];
}
/* The class taken at each character level. bp.classes only gives totals ([["Fighter", 17], ["Chevalier", 3]]), so when
   the level lines name the class ("Fighter 6: Vital Strike", "Chevalier 1: ...") they set the order: each line is an
   anchor, a gap between two lines of the same class with matching class levels is that class, any other gap is the
   class of the line before, and the totals must still match (otherwise the plain totals order is used). */
function pathClassOrder(bp, gcls) {
  const plain = []; const tot = {};
  for (const x of bp.classes || [[gcls, 20]]) { const n = D.classes[x[0]] ? x[0] : gcls; tot[n] = (tot[n] || 0) + x[1]; for (let i = 0; i < x[1]; i++) plain.push(n); }
  if (Object.keys(tot).length < 2) return plain;
  const names = Object.keys(tot).sort((a, b) => b.length - a.length);
  const anchors = [];
  for (const lv of bp.levels || []) { const t = String(lv.text); const n = names.find(c => new RegExp('^' + c.replace(/[()]/g, '\\$&') + ' (\\d+)\\b', 'i').test(t));
    if (n && lv.lvl >= 1 && lv.lvl <= 20) anchors.push({ l: lv.lvl, c: n, k: +new RegExp('^' + n.replace(/[()]/g, '\\$&') + ' (\\d+)', 'i').exec(t)[1] }); }
  if (anchors.length < 2) return plain;
  anchors.sort((a, b) => a.l - b.l);
  const seq = Array(20).fill(null); for (const a of anchors) seq[a.l - 1] = a.c;
  for (let i = 0; i < anchors.length; i++) { const a = anchors[i], b = anchors[i + 1];
    const end = b ? b.l - 1 : 20; for (let l = a.l + 1; l <= end; l++) if (!seq[l - 1]) seq[l - 1] = b && b.c === a.c && b.k - a.k === b.l - a.l ? a.c : (b && b.c !== a.c && b.k - 1 >= b.l - l ? b.c : a.c); }
  for (let l = anchors[0].l - 1; l >= 1; l--) seq[l - 1] = anchors[0].c;
  // fix the tail so the totals match: classes still owed fill from the end
  const cnt = {}; for (const c of seq) cnt[c] = (cnt[c] || 0) + 1;
  const ok = Object.keys(tot).every(c => cnt[c] === tot[c]) && Object.keys(cnt).every(c => tot[c]);
  return ok ? seq : plain;
}
function fromBuildPath(g, bp) {
  fullGuide(g); bp = g.build_paths.find(x => x.n === bp.n && x.name === bp.name) || bp; // the full path, not its index entry
  // main class: the guide's base class, or for a prestige guide the first base class of the path
  const isBase = x => D.classes[x] && D.classes[x].pick; const gcls = (g.classes || []).find(isBase);
  const seq = pathClassOrder(bp, gcls);
  const cls = seq.includes(gcls) ? gcls : seq.find(isBase) || seq[0]; const gi = Math.max(0, (D.guides[cls] || []).indexOf(g)); useClass(cls, gi);
  const c = blankFor(cls); c.guide = gi; c.level = (C && C.level) || 12; c.name = bp.name;
  c.classLevels = seq.slice(0, 20); while (c.classLevels.length < 20) c.classLevels.push(cls);
  for (let l = 1; l <= 20; l++) c.fcb[l] = 'hp';
  c.template = { cls, guide: g.guide, guideTitle: g.title + ' v' + g.version, build: 'Build path ' + bp.n + ': ' + bp.name, path: bp.n, page: bp.page, skeleton: true };
  const part = re => (bp.build || []).filter(x => new RegExp(re, 'i').test(x.what)).map(x => x.text).join(' ');
  part.levels = (bp.levels || []).map(l => l.text).join('; ');
  // race: the first standard race named
  const rt = part('^race'); const race = namesIn(rt, D.races.map(r => r.n))[0];
  if (race) { const r = c.race; r.mode = 'standard'; r.std = race; r.name = race; const m = /\+2 (Str|Dex|Con|Int|Wis|Cha)/.exec(rt); r.stdChoice = m ? m[1] : keyAbil(cls); }
  // scores: "Str 20 (18 + 2)" is bought 18. Otherwise the numbers are either bought or final; take the reading that fits the budget
  const st = part('^scores|^abilit'); const fin = {}, paren = {};
  for (const m of st.matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) (\d+)(?: \((\d+) \+ \d+\))?/g)) { fin[m[1]] = +m[2]; if (m[3]) paren[m[1]] = +m[3]; }
  if (Object.keys(fin).length === 6) {
    const rm = withChar(c, raceMods); const cost = pb => ABIL.reduce((t, a) => t + (D.pb_costs[pb[a]] ?? 99), 0);
    const A = {}, Bv = {}; for (const a of ABIL) { A[a] = paren[a] || fin[a]; Bv[a] = paren[a] || fin[a] - rm[a]; }
    const fits = pb => cost(pb) <= c.pbBudget; const pick = /before racial/i.test(st) ? A : [A, Bv].filter(fits).sort((x, y) => cost(y) - cost(x))[0] || A;
    c.pointBuy = pick;
    const inc = /increase[s]?[^.]*?\b(Str|Dex|Con|Int|Wis|Cha)\b/i.exec(st); if (inc) for (const l of [4, 8, 12, 16, 20]) c.increases[l] = inc[1];
    // a race with a +2 of your choice: the score written "Dex 19 (17 + 2)" is where it went
    const plus = Object.keys(paren).filter(a => fin[a] - paren[a] === 2);
    if (plus.length === 1 && c.race.mode === 'standard' && withChar(c, raceMods)[plus[0]] !== 2) { const was = c.race.stdChoice; c.race.stdChoice = plus[0]; if (withChar(c, raceMods)[plus[0]] !== 2) c.race.stdChoice = was; }
  }
  // ability increases written on the level lines ("uncanny dodge; Dex +1") win over the Scores line
  for (const lv of bp.levels || []) { const m = /\b(Str|Dex|Con|Int|Wis|Cha) \+1\b/.exec(String(lv.text)); if (m && lv.lvl % 4 === 0) c.increases[lv.lvl] = m[1]; }
  // archetypes named before the first ":" or "." of the archetype entry
  const at = part('^archetype').split(/[:.;(]| or | instead/)[0];
  if (!/^\s*(none|no archetype|core)/i.test(at)) c.archetypes = namesIn(at, D.archetypes.filter(a => a.cls === archKey(cls)).map(a => a.n));
  c.traits = namesIn(part('^traits'), D.traits.map(t => t.n)).slice(0, 3).map(n => { const t = TRAIT.get(lc(n)); return { n: t.n, effect: deriveEffect(t.text || '') }; });
  for (const cn of new Set(c.classLevels)) { const r = rulesFor(cn); if (r.fromPath) r.fromPath(bp, c, part); }
  choicesFromPath(c, [part.levels, ...(bp.build || []).map(x => x.text), bp.pitch || ''].join(' '));
  // feats by level (a level line can go on after the feat: "Fighter 6: Vital Strike (bonus). BAB +6"): class bonus slots that accept the feat first, then character slots, then the race slot
  const slots = withChar(Object.assign(c, { level: 20 }), featSlots); c.level = (C && C.level) || 12;
  const taken = new Set();
  for (const lv of bp.levels || []) for (const frag of String(lv.text).split(/[;,]|\.\s+(?=[A-Z])/)) for (const name of pathFeats(frag)) {
    const f = findFeat(name); if (!f || taken.has(lc(name))) continue; taken.add(lc(name));
    const fixed = slots.find(s => s.fixed && lc(s.fixed.replace(/\s*\(.*\)$/, '')) === lc(f.n) && !s.used); if (fixed) { fixed.used = true; continue; }
    const free = s => !s.used && !s.fixed && s.lvl === lv.lvl;
    const sl = slots.find(s => free(s) && s.allow && s.allow.ok(f) && !/^c\d|^race/.test(s.key)) || slots.find(s => free(s) && /^c\d/.test(s.key)) || slots.find(s => free(s) && /^race/.test(s.key)) || slots.find(s => free(s) && !s.allow && !/^c\d|^race/.test(s.key));
    if (sl) { sl.used = true; c.feats[sl.key] = name; } else c.bonusFeats.push({ n: name, lvl: lv.lvl, why: 'From the build path' });
  }
  fillWeaponChoice(c, part.levels + ' ' + part('^weapon|^gear|^equip'));
  // skill ranks the chosen feats ask for (one rank per level, so the prerequisite is met when the feat is taken)
  const skillNames = withChar(c, allSkillNames);
  for (const n of [...Object.values(c.feats), ...c.bonusFeats.map(b => b.n)]) for (const sk of Object.keys((findFeat(n) || {}).req?.skills || {})) {
    const first = sk.replace(/\(([^)]*?) or [^)]*\)/, '($1)').split(/ or /)[0].trim();
    let exact = skillNames.find(x => lc(x) === lc(first));
    if (!exact && /^(Perform|Craft|Profession) \([a-z ]+\)$/i.test(first)) { exact = first; if (!c.skillList.includes(first)) c.skillList.push(first); } // a sub-skill not listed yet
    if (exact) c.skills[exact] = Math.max(+c.skills[exact] || 0, c.level);
  }
  c.summary = bp.pitch || ''; c.tactics = bp.round || '';
  c.notes = [bp.online ? 'Online: ' + bp.online : '', (bp.items || []).length ? 'Items: ' + bp.items.map(i => i.item + (i.why ? ' (' + i.why + ')' : '')).join('; ') : '', (bp.weak_points || []).length ? 'Weak points: ' + bp.weak_points.join(' ') : ''].filter(Boolean).join('\n');
  if (bp.eitr) c.rulings.push({ label: 'THIRD-PARTY', text: 'The Elephant in the Room: ' + bp.eitr, date: '', from: 'guide' });
  for (const n of bp.ask_your_gm || []) { const a = (g.ask_your_gm || []).find(x => x.n === n); if (a) c.rulings.push({ label: 'ASK YOUR GM', text: a.title + ': ' + a.text, date: '', from: 'guide' }); }
  return c;
}
/* A path that lists a bare "Weapon Focus" (or Weapon Specialization, Improved Critical...) gets the weapon filled in:
   the one a later feat names ("Fencing Grace" needs Weapon Focus (rapier), "Dervish Dance" a scimitar),
   else the one weapon the path text names. Left bare when that is unclear. */
const WEAPON_CHOICE = /^(weapon focus|greater weapon focus|weapon specialization|greater weapon specialization|improved critical|weapon mastery)$/i;
function fillWeaponChoice(c, text) {
  const names = () => [...Object.values(c.feats), ...c.bonusFeats.map(b => b.n)];
  const bare = names().filter(n => WEAPON_CHOICE.test(n)); if (!bare.length) return;
  let w = null;
  for (const n of names()) { const q = (findFeat(n) || {}).req || {};
    const wf = (q.feats || []).map(x => /^weapon focus \(([^)]+)\)$/i.exec(x)).find(m => m && !/same|selected|chosen/i.test(m[1]));
    w = w || (wf && wf[1]) || ((q.prof || []).find(x => WEAPON_NAMES().some(d => lc(d) === lc(x))) || null); }
  if (!w) { const hit = [...new Set(namesIn(text, WEAPON_NAMES().filter(x => x.length > 3)).map(lc))]; if (hit.length === 1) w = hit[0]; }
  if (!w) return; w = lc(w);
  for (const [k, n] of Object.entries(c.feats)) if (WEAPON_CHOICE.test(n)) c.feats[k] = `${n} (${w})`;
  for (const b of c.bonusFeats) if (WEAPON_CHOICE.test(b.n)) b.n = `${b.n} (${w})`;
}
function withChar(c, f) { const keep = C; C = c; try { ensureLevels(c); return f(); } finally { C = keep; } }
function raceFeaturesOf(c) { return withChar(c, raceFeatures); }
function loadTemplate(cls, gi, i) {
  const g = fullGuide((D.guides[cls] || [])[gi]); const b = g && g.builds && g.builds[i];
  return b ? fromGuideBuild(b, cls, gi) : blankFor(cls);
}
// Change class on the current character: keep race, abilities, feats, skills and gear; clear class-only picks.
function switchClass(cls) {
  if (!D.classes[cls] || cls === C.cls) return;
  const fresh = blankFor(cls); const oldCast = keyAbil(C.cls); const oldCls = C.cls;
  const keep = ['race', 'pointBuy', 'pbBudget', 'pbMin', 'pbMax', 'inherent', 'name', 'player', 'level', 'alignment', 'standard', 'gambit', 'eitr', 'hide35', 'hpView', 'feats', 'bonusFeats', 'featFx', 'featDesc', 'featPrices', 'traits', 'skills', 'bgRanks', 'skillList', 'gear', 'attacks', 'bonuses', 'rulings', 'wealth', 'summary', 'tactics', 'notes', 'backstory', 'art', 'artW', 'artH', 'token', 'hpRolls', 'fcb', 'fcbOther', 'increases', 'headband', 'homebrew', 'classLevels', 'favored', 'focus', ...GESTALT_KEYS,
    // gestalt: the other side's class choices stay (a class module reads its fields only while that class is held)
    ...(gestaltOn() ? CLASS_PICKS.filter(k => !['spells', 'prepared', 'extraKnown'].includes(k)) : [])];
  for (const k of Object.keys(fresh)) if (!keep.includes(k)) C[k] = fresh[k]; // class-only picks back to blank
  Object.assign(C, { cls, guide: 0, template: null, expected: null, used: {} });
  if (C.focus && C.focus.guide) C.focus = null; // a build path of the old class's guide
  for (const l of [4, 8, 12, 16, 20]) if (C.increases[l] === oldCast) C.increases[l] = keyAbil(cls);
  C.classLevels = (C.classLevels || []).map(x => x === oldCls ? cls : x);
  if (C.cls2 === cls) { C.gestalt = false; } // the same class can't be on both sides
  dropStaleArchetypes();
}
// Archetypes of classes the character no longer has would still strike out features: drop them.
function dropStaleArchetypes() {
  ensureLevels(); const held = archClasses(20);
  C.archetypes = (C.archetypes || []).filter(n => { const a = ARCH.get(lc(n)); return !a || archFits(a, held); });
}
/* Loading a sample build or quick-starting a build path replaces the character. With gestalt on, the new
   character keeps the gestalt second side: its class, levels, spells and class choices (where the new build
   leaves that choice blank). */
function keepGestalt(c, old) {
  if (!old || !gestaltOn(old) || old.cls2 === c.cls) return c;
  for (const k of GESTALT_KEYS) c[k] = JSON.parse(JSON.stringify(old[k]));
  const blankC = blank();
  for (const k of CLASS_PICKS) if (!['spells', 'prepared', 'extraKnown'].includes(k) && JSON.stringify(c[k]) === JSON.stringify(blankC[k]) && old[k] !== undefined) c[k] = JSON.parse(JSON.stringify(old[k]));
  const keepC = C; C = c; try { ensureLevels(c); const heldA = new Set(sideClasses(1, 20).map(([x]) => archKey(x)));
    c.archetypes = [...c.archetypes, ...(old.archetypes || []).filter(n => { const a = ARCH.get(lc(n)); return a && heldA.has(a.cls) && !c.archetypes.includes(n); })]; } finally { C = keepC; }
  return c;
}
