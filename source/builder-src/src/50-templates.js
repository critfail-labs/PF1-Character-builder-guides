/* ---------- template from a guide build ---------- */
// Items sold in several grades, by name. Every other item's plain bonuses come from its text (build_data.py: "fx", and "arm" for named armor).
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
  [/^bracers of armor \+(\d)/i, m => `AC armor +${m[1]}`],
  [/^boots of striding and springing/i, () => 'speed enhancement +10; skill:Acrobatics competence +5 when jumping'],
  [/^ring of resistance \+(\d)/i, m => `saves resistance +${m[1]}`],
  [/^swordlord's cloak \(\+(\d)/i, m => `saves resistance +${m[1]}`],
  [/^ring of the godless \+(\d)/i, m => `saves luck +${m[1]} vs divine spells`],
  [/^amulet of bullet protection \+(\d)/i, m => `AC luck +${m[1]} vs firearm attacks that target touch AC`],
  [/^fetish of natural armor \+(\d)/i, m => `AC natural +${m[1]}`],
  [/^gloves of improvised might \+(\d)/i, m => `attack enhancement +${m[1]} when using an improvised weapon; damage enhancement +${m[1]} when using an improvised weapon`],
  [/^masterwork thieves'? tools/i, () => 'skill:Disable Device circumstance +2'],
  [/^disguise kit$/i, () => 'skill:Disguise circumstance +2'],
  [/^healer'?s kit$/i, () => 'skill:Heal circumstance +2'],
  [/^climber'?s kit$/i, () => 'skill:Climb circumstance +2'],
  [/^alchemist'?s lab$/i, () => 'skill:Craft (alchemy) circumstance +2'],
  [/^belt of physical perfection \+(\d)/i, m => `Str enhancement +${m[1]}; Dex enhancement +${m[1]}; Con enhancement +${m[1]}`],
  [/^headband of mental superiority \+(\d)/i, m => ['Int', 'Wis', 'Cha'].map(a => `${a} enhancement +${m[1]}`).join('; ')],
  [/^headband of mental prowess \+(\d) \((\w+), (\w+)\)/i, m => `${m[2]} enhancement +${m[1]}; ${m[3]} enhancement +${m[1]}`],
];
/** The effects an item gives: what build_data.py read from its text (rec.fx) or its armor numbers, then GEAR_ROWS
    (36-gear-rows.js) and the abilities in an armor's name (36-armor-abilities.js). An item with a choice (36-gear-options.js)
    starts with the one that suits c, the character; c = null: without it. before43: as v0.42 filled it in, for older saves. */
function gearEffectGuess(item, note, c = C, before43 = false) {
  item = oneName(item); if (namedOn(item)) return namedEffects(item); // 56-sigils-named.js
  for (const [re, f] of GEAR_FX) { const m = re.exec(item); if (m) return f(m); }
  const start = c && gearOptionStart(item, c); if (start) return start.fx;
  const rec = findItem(item) || {}, named = armorOfItem(item), row = before43 && SPECIAL_GEAR_ROWS[rec.n] ? '' : GEAR_ROWS[rec.n] ?? GEAR_ROWS[(rec.tierOf || rec).n] ?? '', suit = named ? namedArmorEffect(named) : /^armor-and/.test(rec.g || '') && !rec.arm ? '' : armorEffect(item);
  if (row.startsWith('=')) return row.slice(1);
  return [suit, rec.fx, row, suit && armorAbilities(named ? named.b : item)].filter(Boolean).join('; ');
}
/** What v0.41 filled in for an item (the save update in 10-model.js): armor numbers and build_data.py's reading only. */
function gearBefore42(item) {
  if (/^boots of striding and springing/i.test(item)) return 'speed enhancement +10'; if (/^(ring of (resistance|the godless)|amulet of bullet|fetish of nat|gloves of impro)/i.test(item)) return '';
  for (const [re, f] of GEAR_FX) { const m = re.exec(item); if (m) return f(m); }
  const rec = findItem(item) || {}, named = armorOfItem(item), suit = /\b(shadow|slick|energy resistance), (improved|greater)\b/i.test(item) ? '' : named ? namedArmorEffect(named) : /^armor-and/.test(rec.g || '') && !rec.arm ? '' : armorEffect(item);
  return [suit.replace(/; dr =\d vs —/, ''), rec.fx].filter(Boolean).join('; ');
}
/* A magic armor with a name of its own: rec.arm = { b: "+3 chainmail", and the limits its text sets: maxdex, acp, asf, cat }.
   armorOfItem also knows "+2 elven chain": the named armor with a higher enhancement bonus. */
function armorOfItem(item) {
  if (SIGIL_TAIL.test(item)) return sigilArmor(item);
  const m = /^\+(\d)\s+(.+)$/.exec(String(item).trim()), own = ITEM.get(lc(item)) || findItem(item); if (own && own.arm) return own.arm;
  const base = m && ITEM.get(lc(m[2])); return base && base.arm ? Object.assign({}, base.arm, { b: `+${m[1]} ` + base.arm.b.replace(/^\+\d /, '') }) : null;
}
function namedArmorEffect(arm) {
  const lim = arm => k => { const m = new RegExp(k + ' =-?(\\d+)').exec(arm); return m ? +m[1] : null; }, base = armorEffect(arm.b), was = lim(base);
  const v = k => arm[k] != null ? arm[k] : was(k), out = [base.split('; ')[0]];
  if (v('maxdex') != null && v('maxdex') < 99) out.push('maxdex =' + v('maxdex')); if (v('acp')) out.push('acp =-' + v('acp')); if (v('asf')) out.push('asf =' + v('asf'));
  return out.join('; ');
}
// Armor and shield records by the names people write: "Leather" also as "leather armor", "Heavy steel" as "heavy steel shield",
// "War-shield, dwarven (Armor, Shield)" as "dwarven war-shield"
const ARMOR_RECS = (() => { const m = new Map();
  for (const e of D.equipment) { if (!/^armor-(light|medium|heavy|shield)$|^shield/.test(e.g || '')) continue;
    const n = lc(e.n).replace(/\s*\(armor.*\)$/, ''), sw = n.split(', ').reverse().join(' ');
    for (const k of [n, sw]) for (const x of [k, k + (/shield/.test(e.g) ? ' shield' : ' armor')]) if (!m.has(x)) m.set(x, e); }
  return m; })();
const armorRec = n => ARMOR_RECS.get(lc(n));
// "+2 leather armor", "Studded leather", "+1 heavy wooden shield": base numbers from the equipment table plus enhancement
function armorEffect(item) {
  const m = /^(?:\+(\d)\s+)?(.+?)$/.exec(String(item).trim().replace(/\b(shadow|slick|energy resistance), (improved|greater)\b/gi, '$2 $1')); if (!m) return '';
  const enh = +(m[1] || 0), all = /\(/.test(m[2]) ? m[2].split(/\s+/) : [], full = all.map((x, i) => armorRec(all.slice(i).join(' '))).find(Boolean); // "Lamellar (steel)": the bracket is part of its name
  const base = m[2].replace(/\s*\(.*\)$/, '').replace(/\b(Fine|Diminutive|Tiny|Small|Medium|Large|Huge)\s+/g, '');
  // The name itself, or its first part ("Studded leather, masterwork"); then "+1 brawling mithral chain shirt" by dropping
  // leading words (special abilities, materials). Not when the whole name is another item ("Eel hide") or the armor word
  // comes after a comma ("Holy symbol, wooden").
  const main = base.split(', ')[0], words = main.split(/\s+/), own = EQUIP.get(lc(base));
  let e = full || armorRec(base) || (own && !/^armor|^shield/.test(own.g || '') ? null : armorRec(main));
  if (!own && !e) for (let i = 1; i < words.length && !e; i++) e = armorRec(words.slice(i).join(' '));
  if (!e) return '';
  const isShield = /shield/.test(e.g); const ac = +String(e.ac).replace('+', '') || 0;
  const mith = /mithral/i.test(base), dark = /darkwood/i.test(base); // special materials (Core Rulebook)
  const out = [`AC ${isShield ? 'shield' : 'armor'} +${ac + enh}`];
  if (e.maxdex && e.maxdex !== '—') out.push('maxdex =' + (+String(e.maxdex).replace('+', '') + (mith ? 2 : 0)));
  const mw = enh > 0 || /\b(masterwork|mwk|mithral|adamantine|darkwood|dragonhide)\b/i.test(base); // masterwork armor: check penalty 1 less
  // mithral's 3 and darkwood's 2 include the masterwork point
  const acp = Math.min(0, (+e.acp || 0) + (mith ? 3 : dark ? 2 : mw ? 1 : 0)); if (acp) out.push('acp =' + acp);
  const asf = Math.max(0, (parseInt(e.asf) || 0) - (mith ? 10 : 0)); if (asf) out.push('asf =' + asf);
  const dr = { light: 1, medium: 2, heavy: 3 }[e.g.replace('armor-', '')]; if (dr && /\badamantine\b/i.test(base)) out.push(`dr =${dr} vs —`); // Core Rulebook, special materials
  return out.join('; ');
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
  const fav = /^([A-Z][\w ()]*?):/.exec(b.favored_class_bonus || ''); if (fav) { const f = c.classLevels.includes(fav[1]) ? fav[1] : c.classLevels.find(x => x.startsWith(fav[1])); if (f && f !== c.cls) c.favored = f; } // '' = the main class, whichever it becomes
  c.template = { cls, guide: G.guide, guideTitle: G.title + ' v' + G.version, build: b.name, page: b.page, summaryOnly: !!b.summary_only };
  for (let l = 1; l <= 20; l++) c.fcb[l] = /skill/i.test(b.favored_class_bonus || '') ? 'skill' : 'hp';
  // race
  const r = c.race; r.traits = []; r.points = null;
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
        const effect = n === 'Skill Bonus' && param ? `skill:${param} racial +2` : def ? rbPickEffect(def, 1) : '';
        r.traits.push({ n, param, effect, note: t.effect || '' });
      }
    }
  } else if (b.race) {
    r.mode = 'standard'; r.name = b.race.name; r.std = (D.races.find(x => lc(x.n) === lc(b.race.name)) || { n: b.race.name }).n;
    const m = /\+2 (Str|Dex|Con|Int|Wis|Cha)/.exec(b.race.racial || ''); if (m) r.stdChoice = m[1];
    const am = b.race.ability_modifier; if (am && typeof am === 'object') { const k = Object.keys(am).find(a => am[a] === 2); if (k) r.stdChoice = k; }
  }
  c.traits = (b.traits || []).map(n => { const t = TRAIT.get(lc(n)); return { n: t ? t.n : n, effect: t ? traitFx(t, '') : '' }; });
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
  for (const [k, v] of Object.entries(b.spells_prepared || {})) c[(D.classes[cls] || {}).spont && !b.spells_known ? 'spells' : 'prepared'][k] = v.map(normSpellName);
  // A prepared mage armor with no armor worn: the guide's AC usually assumes it is cast. Added as a switchable bonus.
  if (Object.values(c.prepared).flat().some(n => /^mage armor$/i.test(n)) && !c.gear.some(g => /AC armor/.test(g.effects || '')) && !(b.gear || []).some(g => /armor|shirt|breastplate|mail|plate/i.test(g.item) && !/natural armor/i.test(g.item))) c.bonuses.push({ source: 'Mage armor (spell, while active)', effect: 'AC armor +4' });
  // nature bond
  const nb = b.nature_bond;
  if (nb) {
    if (/domain/i.test(nb.choice)) { c.bond = 'domain'; const d = D.domains.find(x => [nb.domain, nb.domain + ' Domain', String(nb.domain).replace(/ Domain$/, '')].some(y => lc(y) === lc(x.n))); c.domain = d ? d.n : nb.domain; }
    else { c.bond = 'companion'; const cp = b.companion || {}; const k = COMP.get(lc(nb.type || '')) || COMP.get(lc(cp.creature || '')); c.comp = { kind: k ? k.n : '', name: nb.companion || cp.name || '', incs: {}, feats: (cp.feats || []).filter(f => !/\(bonus\)/i.test(f)), skills: '', tricks: '', effects: '' }; for (const l of [4, 9, 14, 20]) c.comp.incs[l] = 'Str'; }
  }
  c.gear = (b.gear || []).map(g => { const forComp = !!g.for || /\(for (the )?\w+\)/i.test(g.item); const item = g.item.replace(/\s*\(for (the )?\w+\)/i, ''); return { item: (g.qty > 1 ? item + ' ×' + g.qty : item), market: g.market, paid: g.paid, how: g.how === 'crafted' ? (g.paid === g.market / 2 ? 'crafted' : 'custom') : g.how === 'found' ? 'found' : (g.paid !== g.market ? 'custom' : 'bought'), effects: gearEffectGuess(item, g.note, c), note: (g.note || '') + (g.for ? ' For ' + g.for + '.' : ''), forComp }; });
  // attacks: weapons in the gear list; a second weapon marked "off hand" makes a two-weapon pair
  const weapons = (b.gear || []).map(g => g.item).filter(n => { const w = weaponOf(n).w; return w && w.dmg; });
  const twf = weapons.some(n => /off hand/i.test(n));
  c.attacks = weapons.map((n, i) => { return { weapon: n, ...rowAbils(), enh: '', hand: twf ? (/off hand/i.test(n) ? 'off' : (i === 0 ? 'main' : 'one')) : 'one' }; });
  c.rulings = (b.rulings || []).map(s => { const m = /^(RAW|RULE|FAQ|HOUSE RULE|ASK YOUR GM|GM RULING[^:]*):\s*(.*)$/.exec(s); return m ? { label: m[1] === 'RULE' ? 'RAW' : m[1], text: m[2], date: '', from: 'guide' } : { label: 'ASK YOUR GM', text: s, date: '', from: 'guide' }; });
  if (b.eitr) c.rulings.push({ label: 'THIRD-PARTY', text: typeof b.eitr === 'string' ? b.eitr : Object.entries(b.eitr).map(([k, v]) => k + ': ' + v).join(' '), date: '', from: 'guide' });
  const gt = b.gear_totals || {};
  c.wealth = gt.budget || (gt.paid != null && gt.unspent != null ? gt.paid + gt.unspent : gt.paid != null && gt.left != null ? gt.paid + gt.left : '') || (c.level === 12 ? 108000 : '');
  const sm = Object.assign({}, b.summary || {});
  if (sm.hp != null && sm.hp_house_rule == null) sm.hp_house_rule = sm.hp;
  c.expected = Object.assign(sm, { spells_per_day: b.spells_per_day, gear_totals: b.gear_totals });
  if (b.companion) { c.expected.comp_hp = b.companion.hp; c.expected.comp_ac = b.companion.ac; }
  return c;
}
/* Quick start from a guide build path (summary-level builds: race, scores, archetype, feats by level as text).
   Names are matched against the reference data; anything that doesn't match is left for the player. */
/* Feats named in a build-path level entry: "Cleric 3: Power Attack", "style: Rapid Shot", "Improved Trip (B)",
   "Spell Focus (conj.)", "Combat Reflexes (human: Weapon Focus)", "bloodline feat: Empower Spell or Extend Spell".
   A bracketed word is kept only when it reads like the feat's choice (a weapon, school or skill), not a note. */
const NOT_FEAT = /\b(talents?|tricks?|powers?|hex|hexes|deeds?|arcanas?|revelations?|discover(?:y|ies)|exploits?|mercy|cruelty|infusions?|stunts?|rage power|ki power|order|bloodline power)\b/i;
// "strike true" on a level line is the class feature, "Strike True" the feat: plans write feats with capitals. A feature that opens a line
// ("Perfect strike") has one capital; then the name must be one no class or archetype uses.
const FEATURE_NAMES = once(() => new Set([...CLASS_FEATURES.get(), ...(D.class_opts || []).map(r => featureKey(r.n)), ...D.archetypes.flatMap(a => [...S(a.text).matchAll(/([A-Z][\w' -]{3,40}) \((?:Ex|Su|Sp)\)/g)].map(m => featureKey(m[1])))]));
function isFeatureName(said, feat) {
  const caps = t => t.replace(/\b(?:a|an|the|of|on|in|to|with|by|and|for|from)\b/gi, x => lc(x));
  if (lc(said) !== lc(feat) || caps(said) === caps(feat)) return false;
  return /^[a-z]/.test(said) || FEATURE_NAMES.get().has(featureKey(said));
}
function pathFeats(frag) {
  let s = String(frag).trim().replace(/^[A-Za-z][A-Za-z' -]*?(?: \([A-Za-z ]+\))? \d+(?:st|nd|rd|th)?:\s*/, '').replace(/^(?:(?:bonus )?teamwork|style|bonus feat|bloodline feat|combat feat|feat|human|race|racial)\s*:\s*/i, '').replace(/\.$/, '');
  // where the feat came from, written around it: "(B) Rapid Shot", "Weapon Focus (katana) (human)", "Weapon Focus (wakizashi) (bonus: weapon training trick)"
  if (/\((?:free: )?(?:the )?(?:eidolon|companion|animal companion|familiar|mount|phantom|cohort)'?s? (?:feat|bonus feat)\)$/i.test(s)) return []; // the eidolon's or companion's own feat, not the character's
  s = s.replace(/(\(bonus\)) from .+$/i, '$1').replace(/^\((?:B|bonus)\)\s*/i, ''); for (let k = 0; k < 2; k++) s = s.replace(/^(.+?)\s*\((?:B|bonus(?:[:;,][^)]*)?|human|race|racial|bonus feat)\)$/i, '$1');
  s = s.replace(/\(([A-Z]\w+) \(([^()]+)\)\)$/, '($1 [$2])'); // "Skill Focus (Knowledge (arcana))"
  const exact = FEAT.get(lc(s)); if (exact) return isFeatureName(s, exact.n) ? [] : [exact.n];
  if (!findFeat(s.replace(/\s*\(.*$/, '')) && / or /.test(s)) s = s.split(/ or /)[0].trim(); // first of two choices
  const both = s.split(/ and /); if (both.length > 1 && !findFeat(s.replace(/\s*\(.*$/, '')) && both.every(x => findFeat(x.replace(/\s*\(.*$/, '')))) return both.flatMap(pathFeats); // "Stunning Fist and Dodge (bonus)"
  const m = /^(.+?)\s*\(([^)]*)\)$/.exec(s);
  if (m && !/^Knowledge \[/.test(m[2]) && NOT_FEAT.test(m[2])) return []; // "Quick Study (talent)": a class talent, trick or power that shares a feat's name
  const f = findFeat(m ? m[1] : s); if (!f || isFeatureName(m ? m[1] : s, f.n)) return [];
  let p = m ? m[2].trim() : ''; const out = [];
  const extra = /^(?:human|race|racial)\s*:\s*(.+)$/i.exec(p); if (extra) { out.push(...pathFeats(extra[1])); p = ''; }
  const school = p && SCHOOLS.find(x => lc(x).startsWith(lc(p).replace(/\.$/, '')) && p.length >= 4); if (school) p = lc(school);
  const keep = p && /^[A-Za-z][A-Za-z '\-]{1,30}(?: \[[A-Za-z '\-]+\])?$/.test(p) && !/ or |\b(race|racial|bonus|human|feat|class|level|style|b)\b/i.test(p);
  return [keep ? `${f.n} (${p})` : f.n, ...out];
}
/* The class taken at each character level. bp.classes only gives totals ([["Fighter", 17], ["Chevalier", 3]]), so when
   the level lines name the class ("Fighter 6: Vital Strike", "Chevalier 1: ...") they set the order: each line is an
   anchor, and the levels between two lines are filled from the class levels they give. The totals must still match and a
   base class must come first; otherwise the plain order is used (base classes by their totals, then prestige classes). */
function pathClassOrder(bp, gcls) {
  let plain = []; const tot = {}; const prestige = c => CLS(c).kind === 'prestige';
  for (const x of bp.classes || [[gcls, 20]]) { const n = D.classes[x[0]] ? x[0] : gcls; tot[n] = (tot[n] || 0) + x[1]; for (let i = 0; i < x[1]; i++) plain.push(n); }
  if (Object.keys(tot).length < 2) return plain;
  plain = [...plain.filter(c => !prestige(c)), ...plain.filter(prestige)]; // a prestige class needs base class levels first
  const base = plain[0];
  // a line may shorten the name: "Crusader 1" is Inheritor's Crusader, "Balanced scale 1" is Balanced Scale of the Hidden Coin God
  const initials = c => c.replace(/[^A-Z]/g, ''); // "EK 1" is Eldritch Knight 1
  const names = Object.keys(tot), words = t => ' ' + lc(t).replace(/[()]/g, '') + ' ';
  const classCalled = t => { const hits = names.filter(c => words(c).includes(words(t))); return names.find(c => lc(c) === lc(t) || t.length > 1 && initials(c) === t) || (hits.length === 1 ? hits[0] : null); };
  const anchors = [];
  for (const lv of bp.levels || []) for (const m of String(lv.text).matchAll(/(?:^|; |back to )([a-z][a-z' ()]*?) (\d+)\b/gi)) {
    const c = classCalled(m[1]); if (c && lv.lvl >= 1 && lv.lvl <= 20) { anchors.push({ l: lv.lvl, c, k: +m[2] }); break; } }
  if (anchors.length < 2) return plain;
  anchors.sort((a, b) => a.l - b.l);
  const seq = [], had = {}, left = Object.assign({}, tot), take = c => { seq.push(c); had[c] = (had[c] || 0) + 1; left[c]--; };
  // level by level up to each anchor: the anchor's class fills the levels right before it that it still needs to reach its
  // class level; before those comes the class of the line above (the base class before the first line)
  let cur = base;
  for (const a of anchors) { if (seq.length >= a.l) continue;
    while (seq.length < a.l - 1) { const room = a.l - 1 - seq.length, need = a.k - 1 - (had[a.c] || 0); take(need >= room || !(left[cur] > 0) ? a.c : cur); }
    take(a.c); cur = a.c; }
  // after the last line: its class until its total is used up, then the classes still owed (base class first)
  while (seq.length < 20) take(left[cur] > 0 ? cur : plain.find(c => left[c] > 0) || cur);
  const cnt = {}; for (const c of seq) cnt[c] = (cnt[c] || 0) + 1;
  const ok = Object.keys(tot).every(c => cnt[c] === tot[c]) && Object.keys(cnt).every(c => tot[c]);
  return ok && !prestige(seq[0]) ? seq : plain;
}
/* House rules belong to the table, not to the plan: a new plan, preset or blank character keeps them. */
const keepHouseRules = (c, old) => { if (old) { for (const k of ['gambit', 'eitr', 'thirdParty']) if (old[k]) c[k] = true; for (const k of ['hide35', 'hpView']) if (old[k] != null) c[k] = old[k]; c.tech = Object.assign({}, old.tech); c.opt = Object.assign({}, old.opt); } return c; };
/** Starts over with a blank character of a class, at the same table (Undo brings the old one back). */
function newCharacter(cls) { confirmReplace(); C = keepProfile(keepHouseRules(blankFor(cls), C), C); tab = 'start'; }
function fromBuildPath(g, bp) {
  fullGuide(g); bp = g.build_paths.find(x => x.n === bp.n && x.name === bp.name) || bp; // the full path, not its index entry
  // main class: the guide's base class, or for a prestige guide the first base class of the path
  const isBase = x => D.classes[x] && D.classes[x].pick; const gcls = (g.classes || []).find(isBase);
  const seq = pathClassOrder(bp, gcls);
  const cls = seq.includes(gcls) ? gcls : seq.find(isBase) || seq[0]; const gi = Math.max(0, (D.guides[cls] || []).indexOf(g)); useClass(cls, gi);
  const c = keepHouseRules(blankFor(cls), C), eitr = c.eitr; c.eitr = false; // the plan is laid out as written; eitrRefit (71-feat-refit.js) then fits it to the house rules
  c.guide = gi; c.level = (C && C.level) || 12; c.name = bp.name; c.wealth = usualWealth(cls, c.level);
  c.classLevels = seq.slice(0, 20); while (c.classLevels.length < 20) c.classLevels.push(cls);
  if (bp.classes2) { const two = pathClassOrder({ classes: bp.classes2 }, bp.classes2[0][0]); Object.assign(c, { gestalt: true, cls2: two.find(isBase) || two[0], classLevels2: two.slice(0, 20) }); } // 53-gestalt.js
  for (let l = 1; l <= 20; l++) c.fcb[l] = 'hp';
  c.template = { cls, guide: g.guide, guideTitle: g.title + ' v' + g.version, build: 'Build path ' + bp.n + ': ' + bp.name, path: bp.n, page: bp.page, skeleton: true };
  const part = re => (bp.build || []).filter(x => new RegExp(re, 'i').test(x.what)).map(x => x.text).join(' ');
  part.levels = (bp.levels || []).map(l => l.text).join('; ');
  // race: the first standard race named
  // or the human when a prestige class has to be entered with the human's bonus feat: "Fetchling or Human", "Dodge (human)"
  const rt = part('^race'), races = namesIn(rt, D.races.map(r => r.n)); const race = plannedClasses(c).some(n => CLS(n).kind === 'prestige') && /\(human\)/i.test(part.levels) && races.includes('Human') ? 'Human' : races[0];
  if (race) { const r = c.race; r.mode = 'standard'; r.std = race; r.name = race; const m = /\+2 (Str|Dex|Con|Int|Wis|Cha)/.exec(rt); r.stdChoice = m ? m[1] : keyAbil(cls); }
  // scores: "Str 20 (18 + 2)" is bought 18. Otherwise the numbers are either bought or final; take the reading that fits the budget
  const st = part('^scores|^abilit'); const fin = {}, paren = {};
  for (const m of st.matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) (\d+)(?: \((\d+) \+ \d+\))?/g)) { if (m[1] in fin) continue; fin[m[1]] = +m[2]; if (m[3]) paren[m[1]] = +m[3]; } // the first number: "Int 13 or more" may follow
  const bought = /\((\d+(?:, \d+){5})(?: \+ \d+ \w+)*\)/.exec(st); if (bought) bought[1].split(', ').forEach((v, i) => { paren[ABIL[i]] = +v; }); // "Cha 17 (8, 16, 12, 12, 10, 17 + 2 Dex)": all six as bought, in order
  if (Object.keys(fin).length === 6) {
    const rm = withChar(c, raceMods); const cost = pb => ABIL.reduce((t, a) => t + (D.pb_costs[pb[a]] ?? 99), 0);
    const A = {}, Bv = {}; for (const a of ABIL) { A[a] = paren[a] || fin[a]; Bv[a] = paren[a] || fin[a] - rm[a]; }
    const fits = pb => cost(pb) <= c.pbBudget; const pick = /before racial/i.test(st) ? A : [A, Bv].filter(fits).sort((x, y) => cost(y) - cost(x))[0] || A;
    c.pointBuy = pick;
    // increases: to the score the entry names, else to the highest one (the class's own score when it is among the highest)
    const inc = /increase[s]?[^.]*?\b(Str|Dex|Con|Int|Wis|Cha)\b/i.exec(st), top = Math.max(...ABIL.map(a => fin[a])), best = inc ? inc[1] : fin[keyAbil(cls)] === top ? keyAbil(cls) : ABIL.find(a => fin[a] === top);
    for (const l of [4, 8, 12, 16, 20]) c.increases[l] = best;
    for (const m of st.matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) at (4|8|12|16|20)th\b/g)) c.increases[m[2]] = m[1];
    // a race with a +2 of your choice: the score written "Dex 19 (17 + 2)" is where it went
    const plus = Object.keys(paren).filter(a => fin[a] - paren[a] === 2);
    if (plus.length === 1 && c.race.mode === 'standard' && withChar(c, raceMods)[plus[0]] !== 2) { const was = c.race.stdChoice; c.race.stdChoice = plus[0]; if (withChar(c, raceMods)[plus[0]] !== 2) c.race.stdChoice = was; }
  }
  // ability increases written on the level lines ("uncanny dodge; Dex +1") win over the Scores line
  for (const lv of bp.levels || []) { const m = /\b(Str|Dex|Con|Int|Wis|Cha) \+1\b/.exec(String(lv.text)); if (m && lv.lvl % 4 === 0) c.increases[lv.lvl] = m[1]; }
  // archetypes named before the first ":" or "." of the archetype entry; an alternate class feature is one too, and has a colon in its name
  // the Classes and Specialization entries may name one too: "Swashbuckler (Inspired Blade) 6 / Duelist 10", "Stalker, with the Wildsoul archetype"
  const inClasses = [...part('^class|^specialization').matchAll(/\(([A-Z][\w' -]+)\) \d|with the ([A-Z][\w' -]+) archetype/g)].map(m => m[1] || m[2]).join(', ');
  const written = part('^archetype|^alternate feature'), at = written.replace(/ \([^)]*\)/g, '').split(/(?<!\bAlternate feature):|[.;(]| or | instead/)[0];
  const heldKeys = new Set(plannedClasses(c).map(archKey)); // a second class's archetype too: fighter 5 / slayer (Sniper)
  if (!/^\s*(none|no archetype|core)/i.test(at)) c.archetypes = [...namesIn(at, D.archetypes.filter(a => heldKeys.has(a.cls)).map(a => a.n)),
    ...D.archetypes.filter(a => heldKeys.has(a.cls) && / \(/.test(a.n) && written.startsWith(a.n)).map(a => a.n)]; // "Wild Caller (ARG)": the book is part of the name
  c.archetypes = [...new Set([...(c.archetypes || []), ...namesIn(inClasses, D.archetypes.filter(a => heldKeys.has(a.cls)).map(a => a.n))])];
  c.traits = namesIn(part('^traits'), D.traits.map(t => t.n)).slice(0, 3).map(n => { const t = TRAIT.get(lc(n)), said = t.pick && part('^traits').split(n)[1], skill = said && (/^ \(([^)]+)\)/.exec(said) || [])[1]; return { n: t.n, effect: traitFx(t, ''), ...(skill && allSkillNames().some(x => lc(x) === lc(skill)) ? { [PICK_FIELDS[0]]: allSkillNames().find(x => lc(x) === lc(skill)) } : {}) }; }); // "Clever Wordplay (Diplomacy)"
  for (const cn of new Set(plannedClasses(c))) { const r = rulesFor(cn); if (r.fromPath) r.fromPath(bp, c, part); }
  choicesFromPath(c, [part.levels, ...(bp.build || []).map(x => x.text), bp.pitch || ''].join(' '));
  // feats by level (a level line can go on after the feat: "Fighter 6: Vital Strike (bonus). BAB +6"): class bonus slots that accept the feat first, then character slots, then the race slot
  const slots = withChar(Object.assign(c, { level: 20 }), featSlots); c.level = (C && C.level) || 12;
  const taken = new Map(); // feat -> the level line it stands on: one that can be taken again (Extra Hex) counts again on a later line
  for (const lv of bp.levels || []) for (const frag of String(lv.text).split(/[;,]|\.\s+(?=[A-Z0-9])/)) for (const name of pathFeats(frag)) {
    const f = findFeat(name); if (!f || taken.has(lc(name)) && (taken.get(lc(name)) === lv.lvl || !/^(Extra|Expanded|Evolved) /.test(f.n) || !featRepeats(f.n))) continue; taken.set(lc(name), lv.lvl);
    if (withChar(c, () => featGivenBy(f.n, lv.lvl))) continue; // the plan mentions a feat the class gives (skald Scribe Scroll)
    const fixed = slots.find(s => s.fixed && lc(s.fixed.replace(/\s*\(.*\)$/, '')) === lc(f.n) && !s.used); if (fixed) { fixed.used = true; continue; }
    const free = s => !s.used && !s.fixed && s.lvl === lv.lvl;
    const sl = slots.find(s => free(s) && s.allow && s.allow.ok(f) && !/^c\d|^race/.test(s.key)) || slots.find(s => free(s) && /^c\d/.test(s.key)) || slots.find(s => free(s) && /^race/.test(s.key)) || slots.find(s => free(s) && !s.allow && !/^c\d|^race/.test(s.key));
    if (sl) { sl.used = true; c.feats[sl.key] = name; } else c.bonusFeats.push({ n: name, lvl: lv.lvl, why: FROM_PLAN });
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
  c.notes = [bp.online ? 'Online: ' + bp.online : '', (bp.items || []).length ? 'Items: ' + bp.items.map(i => i.item + (i.why ? ' (' + i.why + ')' : '')).join('; ') : '', (bp.weak_points || []).length ? 'Weak points: ' + bp.weak_points.join(' ') : ''].filter(Boolean).join('\n');
  if (bp.eitr) c.rulings.push({ label: 'THIRD-PARTY', text: 'The Elephant in the Room: ' + bp.eitr, date: '', from: 'guide' });
  for (const n of bp.ask_your_gm || []) { const a = (g.ask_your_gm || []).find(x => x.n === n); if (a) c.rulings.push({ label: 'ASK YOUR GM', text: a.title + ': ' + a.text, date: '', from: 'guide' }); }
  c.eitr = eitr; return c;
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
function withChar(c, f) { const keep = C, was = FRAME; C = c; FRAME = null; try { ensureLevels(c); return f(); } finally { C = keep; FRAME = was; } }
function raceFeaturesOf(c) { return withChar(c, raceFeatures); }
function loadTemplate(cls, gi, i) {
  const g = fullGuide((D.guides[cls] || [])[gi]); const b = g && g.builds && g.builds[i];
  return b ? fromGuideBuild(b, cls, gi) : blankFor(cls);
}
// Change class on the current character: keep race, abilities, feats, skills and gear; clear class-only picks.
function switchClass(cls) {
  if (!D.classes[cls] || cls === C.cls) return;
  const fresh = blankFor(cls); const oldCast = keyAbil(C.cls); const oldCls = C.cls;
  const budget = wealthIsUsual(oldCls, C.level) ? usualWealth(cls, C.level) : C.wealth;
  const keep = ['race', 'pointBuy', 'pbBudget', 'pbMin', 'pbMax', 'inherent', 'name', 'player', 'level', 'alignment', 'standard', 'gambit', 'eitr', 'thirdParty', 'hide35', 'tech', 'opt', 'vmc', 'abp', 'looks', 'hpView', 'feats', 'bonusFeats', 'featFx', 'featDesc', 'featPrices', 'traits', 'skills', 'bgRanks', 'skillList', 'gear', 'attacks', 'bonuses', 'rulings', 'wealth', 'summary', 'tactics', 'notes', 'backstory', 'art', 'artW', 'artH', 'token', 'hpRolls', 'fcb', 'fcbOther', 'increases', 'headband', 'languages', 'homebrew', 'classLevels', 'favored', 'focus', 'mythic', 'skillAbil', 'lead', 'cohort', 'powers', 'profile', 'souls', ...GESTALT_KEYS,
    // gestalt: the other side's class choices stay (a class module reads its fields only while that class is held)
    ...(gestaltOn() ? CLASS_PICKS.filter(k => !['spells', 'prepared', 'extraKnown'].includes(k)) : [])];
  for (const k of Object.keys(fresh)) if (!keep.includes(k)) C[k] = fresh[k]; // class-only picks back to blank
  Object.assign(C, { cls, wealth: budget, guide: 0, template: null, expected: null, used: {} });
  dropFcbOf(oldCls);
  if (C.favored === oldCls || C.favored === cls) C.favored = ''; // the favored class follows the main class; another class picked on purpose stays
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
