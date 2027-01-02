// Roll20 export check: builds the Roll20 text for many characters and checks it against what the Community sheet
// sheet's Hero Lab importer (HLImport.js in Roll20/roll20-character-sheets) reads, and against the builder's numbers.
// Usage: node roll20.js "<page.html>"
// Exit code 1 when a file is wrong or the page has an error.
// Cases: every class blank at levels 1 and 12, every sample build from the guides, multiclass and gestalt pairs.
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');

// What the sheet's importer (HLImport.js, importCharacter) needs, written out as checks: sections it reads without
// checking, the shapes it indexes into, and the names it matches. Returns a list of problems.
const SECTIONS = ['attributes', 'saves', 'classes', 'spellclasses', 'spellsknown', 'spellbook', 'spellsmemorized', 'penalties', 'armorclass', 'defenses', 'melee', 'ranged',
  'trackedresources', 'magicitems', 'gear', 'attack', 'otherspecials', 'movement', 'defensive', 'feats', 'traits', 'spelllike', 'xp', 'health', 'initiative', 'size', 'skills',
  'senses', 'damagereduction', 'resistances', 'immunities', 'weaknesses', 'languages', 'types', 'subtypes', 'deity', 'race', 'alignment', 'personal', 'challengerating',
  'xpaward', 'maneuvers', 'favoredclasses', 'money', 'encumbrance', 'factions'];
const arr = x => x === undefined ? [] : Array.isArray(x) ? x : [x];
const clean = n => String(n).replace(/\(([^\)]*)\)/g, '').replace('(', '').replace(')', '').trim();
function checkDoc(doc) {
  const p = [], ch = doc?.document?.public?.character; if (!ch) return ['no document.public.character'];
  for (const s of SECTIONS) if (!ch[s] || typeof ch[s] !== 'object') p.push('missing section ' + s);
  if (p.length) return p;
  const at = ch.attributes.attribute; if (!Array.isArray(at) || at.map(a => a._name.slice(0, 3)).join() !== 'Str,Dex,Con,Int,Wis,Cha') p.push('attributes not Str..Cha');
  if (!Array.isArray(ch.saves.save) || ch.saves.save.map(s => s._abbr).join() !== 'Fort,Ref,Will') p.push('saves not Fort/Ref/Will list');
  if (typeof ch.saves.allsaves?.situationalmodifiers?._text !== 'string') p.push('allsaves text');
  if (!/\d+d\d/.test(ch.health._hitdice)) p.push('hitdice ' + ch.health._hitdice);
  const cls = arr(ch.classes.class), keys = cls.map(c => clean(c._name));
  if (cls.reduce((t, c) => t + +c._level, 0) < +ch.classes._level) p.push('class levels short of total');
  const dice = ch.health._hitdice.split(';').pop().trim().split(/[+-]/).map(d => d.split('d')).filter(d => d.length === 2);
  if (dice.reduce((t, d) => t + +d[0], 0) !== +ch.classes._level) p.push('hit dice count ' + ch.health._hitdice + ' vs level ' + ch.classes._level);
  const scs = arr(ch.spellclasses.spellclass).map(s => clean(s._name));
  for (const s of scs) { const k = keys.find(k => k.toLowerCase().includes(s.toLowerCase())); if (!k) p.push('spell class without class ' + s); else if (k !== s) p.push(`spell class ${s} found as ${k}`); }
  for (const s of arr(ch.spellsknown.spell)) {
    if (!scs.includes(s._class)) { p.push('spell class name ' + s._class + ' for ' + s._name); break; }
    for (const f of ['_componenttext', '_duration', '_save', '_casttime', '_resist', '_range', '_area', '_effect', '_target', '_schooltext', '_subschooltext', '_descriptortext']) if (typeof s[f] !== 'string') { p.push(`spell ${s._name} ${f}`); break; }
  }
  for (const s of arr(ch.spellclasses.spellclass)) for (const l of arr(s.spelllevel)) if (isNaN(parseInt(l._maxcasts)) || isNaN(parseInt(l._level))) p.push('spelllevel numbers ' + s._name);
  for (const pe of ch.penalties.penalty) if (typeof pe._value !== 'string') p.push('penalty value');
  if (!Array.isArray(ch.trackedresources.trackedresource)) p.push('trackedresource not a list');
  const specials = [...arr(ch.attack.special), ...arr(ch.defenses.special), ...arr(ch.otherspecials.special), ...arr(ch.movement.special), ...arr(ch.defensive.special)];
  const cn = specials.map(s => s._name.replace(/ x[0-9]+$/, '').replace(/\(([^\)]*)\)/g, '').trim());
  const dup = cn.filter((n, i) => cn.indexOf(n) !== i); if (dup.length) p.push('special names clash: ' + [...new Set(dup)].slice(0, 3).join(', '));
  for (const it of arr(ch.gear.item)) { if (!it.weight || !it.cost || isNaN(parseInt(it._quantity))) { p.push('item shape ' + it._name); break; } }
  for (const w of [...arr(ch.melee.weapon), ...arr(ch.ranged.weapon)]) { if (w._crit !== undefined && w._crit.split('/').length > 1 && !/\d/.test(w._crit.split('/')[0])) p.push('crit ' + w._crit); }
  for (const sk of ch.skills.skill) { if (!/^[A-Z]{3}$/.test(sk._attrname) || !sk.situationalmodifiers) { p.push('skill shape ' + sk._name); break; }
    if (/Knowledge/.test(sk._name) && !/\(([^\)]*)\)/.test(sk._name)) p.push('knowledge without kind'); if (/Artistry|Lore/.test(sk._name) && !/\(/.test(sk._name)) p.push(sk._name + ' needs (kind)'); }
  for (const k of ['_meleeattack', '_rangedattack', '_baseattack']) if (typeof ch.attack[k] !== 'string') p.push('attack ' + k);
  for (const k of ['_racetext']) if (typeof ch.race[k] !== 'string' || !ch.race[k]) p.push('race text');
  if (!ch.personal.charheight || !ch.personal.charweight) p.push('personal height/weight');
  if (!arr(ch.types.type)[0]?._name) p.push('type');
  if (typeof ch.challengerating._text !== 'string') p.push('CR text');
  if (!ch.initiative.situationalmodifiers || !ch.initiative._attrname) p.push('initiative');
  return p;
}


// ---- Roll20 official sheet (official sheet) file: VTTES shape, sheet fields, and the sheet's own formulas (RECALC) ----
const ALIGNS = ['lawful good', 'neutral good', 'chaotic good', 'lawful neutral', 'neutral', 'chaotic neutral', 'lawful evil', 'neutral evil', 'chaotic evil'];
const SIZES = ['fine', 'diminutive', 'tiny', 'small', 'medium', 'large', 'huge', 'gargantuan', 'colossal'];
const ABILS = ['strength', 'dexterity', 'constitution', 'intelligence', 'wisdom', 'charisma'];
function checkOfficial(doc, want, c) {
  const p = [];
  if (doc.schema_version !== 3 || doc.type !== 'character' || !doc.character) return ['not a VTTES v3 character file'];
  const ch = doc.character; if (!ch.name) p.push('no name');
  const V = {}, ids = new Set();
  for (const a of ch.attribs) {
    if (['name', 'current', 'max', 'id'].some(k => typeof a[k] !== 'string')) { p.push('attrib not all strings: ' + a.name); continue; }
    if (a.name in V) p.push('duplicate attrib ' + a.name);
    if (ids.has(a.id)) p.push('duplicate id ' + a.id); ids.add(a.id);
    if (/_max$/.test(a.name)) p.push('max written as its own attribute: ' + a.name);
    V[a.name] = a; }
  const g = k => V[k] ? V[k].current : undefined, n = k => parseInt(g(k)) || 0;
  if (g('version') !== '1.303') p.push('version ' + g('version'));
  if (g('l1mancer_status') !== 'completed') p.push('level-1 wizard would start');
  if (!ALIGNS.includes(g('alignment'))) p.push('alignment ' + g('alignment'));
  if (!SIZES.includes(g('size'))) p.push('size ' + g('size'));
  if (V.hp.max !== String(want.HP_max) || n('hp') !== want.HP_max) p.push(`hp ${g('hp')}/${V.hp.max} builder ${want.HP_max}`);
  // the sheet's formulas from its inputs must give the builder's numbers
  const eq = (what, got, exp) => { if (got !== exp) p.push(`${what} sheet ${got} builder ${exp}`); };
  const mod = s => Math.floor((s - 10) / 2);
  for (const a of ABILS) { const t = n(a + '_base') + n(a + '_race') + n(a + '_bonus'); eq(a, t, n(a)); eq(a + '_mod', mod(t), n(a + '_mod')); }
  eq('STR', n('strength'), want.STR); eq('DEX', n('dexterity'), want.DEX); eq('CHA', n('charisma'), want.CHA);
  for (const [s, w] of [['fortitude', 'Fort'], ['reflex', 'Ref'], ['will', 'Will']]) {
    if (!ABILS.includes(g(s + '_ability'))) p.push(s + ' ability ' + g(s + '_ability'));
    eq(s + '_ability_mod', n(s + '_ability_mod'), n(g(s + '_ability') + '_mod'));
    eq(s, n(s + '_base') + n(s + '_ability_mod') + n(s + '_misc') + n(s + '_bonus'), want[w]); eq(s + ' total', n(s), want[w]); }
  const size = n('ac_size'), abil = n('ac_ability_mod'), armor = Math.max(n('ac_armor'), n('ac_armor_bonus')), shield = Math.max(n('ac_shield'), n('ac_shield_bonus')),
    nat = Math.max(n('ac_natural_items'), n('ac_natural_bonus')), defl = Math.max(n('ac_deflection_items'), n('ac_deflection_bonus')), dodge = n('ac_dodge_items') + n('ac_dodge_bonus'), misc = n('ac_misc'), bon = n('ac_bonus');
  eq('AC', 10 + bon + abil + armor + shield + size + nat + defl + misc + dodge, want.AC);
  eq('touch', 10 + bon + abil + size + defl + misc + dodge + n('ac_touch_items'), want.Touch);
  eq('flat-footed', 10 + bon + Math.min(abil, 0) + armor + shield + size + nat + defl + misc + n('ac_flatfooted_items'), want['Flat-Footed']);
  eq('ac totals', [n('ac'), n('ac_touch'), n('ac_flatfooted')].join('/'), [want.AC, want.Touch, want['Flat-Footed']].join('/'));
  eq('bab', n('bab'), want.bab); eq('class1 bab', n('class1_bab'), want.bab);
  eq('cmb', n('bab') + n('cmb_size') + n('cmb_ability_mod') + n('cmb_misc') + n('cmb_bonus'), want.cmb); eq('cmb total', n('cmb_mod'), want.cmb);
  eq('cmd', 10 + n('bab') + n('strength_mod') + Math.max(abil, 0) + n('cmb_size') + dodge + defl + n('cmd_misc'), want.cmd); eq('cmd total', n('cmd_mod'), want.cmd);
  eq('init', n('dexterity_mod') + n('initiative_misc') + n('initiative_bonus'), want.init); eq('init total', n('initiative'), want.init);
  eq('level', n('level'), want.level);
  const acp = n('skill_check_penalty');
  const skill = pre => (n(pre + 'classkill') && n(pre + 'ranks') ? 3 : 0) + n(pre + 'ranks') + (/^(strength|dexterity)$/.test(g(pre + 'ability')) && g(pre + 'armor_penalty') !== '0' ? acp : 0)
    + n(g(pre + 'ability') + '_mod') + n(pre + 'misc') + n(pre + 'bonus');
  eq('perception', skill('perception_'), want.Perception); eq('perception total', n('perception'), want.Perception);
  for (const k of Object.keys(V)) { const m = /^(\w+)_ranks$/.exec(k); if (m && !/^(class\d|skills)/.test(m[1]) && V[m[1]]) eq(m[1], skill(m[1] + '_'), n(m[1])); }
  // repeating rows
  const rows = sec => new Set(Object.keys(V).filter(k => k.startsWith(`repeating_${sec}_`)).map(k => k.split('_')[2]));
  const rowsAll = pre => new Set(Object.keys(V).filter(k => k.startsWith(pre)).map(k => k.replace(/_[^_]+$/, '')));
  eq('feat rows', rows('feats').size, c.feats);
  eq('gear rows', rows('gear').size, c.gear);
  let sp = 0; for (let l = 0; l <= 9; l++) sp += rows('spell-' + l).size;
  if (c.classes <= 3 && c.casters <= 2) eq('spell rows', sp, c.spells);
  for (const k of Object.keys(V)) {
    if (/^repeating_attacks_.*_atktype$/.test(k) && !['melee', 'ranged', 'cmb', 'bab', 'bab_max', 'fob', '0'].includes(g(k))) p.push('atktype ' + g(k));
    if (/^repeating_acitems_.*_type$/.test(k) && !['light', 'medium', 'heavy', 'shield', 'misc'].includes(g(k))) p.push('armor type ' + g(k));
    if (/^repeating_feats_.*_type$/.test(k) && !['general', 'combat', 'misc'].includes(g(k))) p.push('feat type ' + g(k));
    if (/_ability$/.test(k) && g(k) && !ABILS.includes(g(k)) && !/^caster/.test(k) || /^caster\d_ability$/.test(k) && !ABILS.includes(g(k))) p.push(k + ' ' + g(k));
    if (k.startsWith('repeating_') && !/^repeating_[^_]+_-[a-z0-9-]+_[^_].*$/.test(k)) p.push('bad row attribute ' + k); }
  // attacks: the sheet's own sum (calc_attacks) must give the builder's bonuses and damage; an ability is named where one counts
  const atk = [...rows('attacks')].map(id => f => g(`repeating_attacks_${id}_${f}`)), steps = []; for (let x = want.bab; !steps.length || x > 0; x -= 5) steps.push(x);
  const am = k => k === '0' || k === undefined ? 0 : n(k + '_mod');
  c.attacks.forEach((w, i) => { const r = atk[i]; if (!r) { p.push('no attack row ' + w.name); return; }
    if (r('atkname') !== w.name) p.push(`attack ${i + 1} is ${r('atkname')}, not ${w.name}`);
    const its = (r('atktype') === 'bab_max' ? [want.bab] : steps).map(b => b + am(r('atktype2')) + parseInt(r('atkmod')));
    if (its.join('/') !== w.its.join('/') && !String(r('notes')).includes('Attack bonuses: ' + w.its.map(v => (v < 0 ? '' : '+') + v).join('/'))) p.push(`${w.name} attack sheet ${its.join('/')} builder ${w.its.join('/')}`);
    eq(w.name + ' first attack', its[0], w.its[0]); eq(w.name + ' damage', am(r('dmgattr')) + parseInt(r('dmgmod')), w.plus);
    if (!ABILS.includes(r('atktype2'))) p.push(`${w.name} has no attack ability`);
    if (r('dmgattr') !== '0' && !ABILS.includes(r('dmgattr').replace(/_(half|oneandahalf)$/, ''))) p.push(`${w.name} damage ability ${r('dmgattr')}`); });
  // order: row ids sort the way Roll20's own order attribute lists them, and the rows stand in the promised order
  const inOrder = sec => { const o = (g(`_reporder_repeating_${sec}`) || '').split(',').filter(Boolean); if (o.join() !== [...rows(sec)].sort().join() || o.some(id => id.length !== 20)) p.push('row order of ' + sec); return o; };
  for (const sec of new Set(Object.keys(V).map(k => (/^repeating_([^_]+)_/.exec(k) || [])[1]).filter(Boolean))) inOrder(sec);
  const abil9 = inOrder('abilities').map(id => ({ n: g(`repeating_abilities_${id}_name`), t: g(`repeating_abilities_${id}_type`), l: +(/^Source: (?:Level \d+, )?(?!Level|Racial|Homebrew|Mythic)[A-Z][A-Za-z() -]*? (\d+)(?=$|[\n:, (])/.exec(g(`repeating_abilities_${id}_description`)) || [, 0])[1] }));
  const place = x => /^Racial/.test(x.t) ? 0 : x.t === 'Trait' ? 1 : c.held.includes(x.t) ? 2 + c.held.indexOf(x.t) : 50;
  abil9.forEach((x, i) => { const y = abil9[i - 1]; if (!y) return; if (place(y) > place(x)) p.push(`${x.n} stands after ${y.n}`);
    else if (place(x) === place(y) && place(x) > 1 && place(x) < 50 && x.l && y.l > x.l) p.push(`${x.n} (level ${x.l}) stands after ${y.n} (level ${y.l})`); });
  const fl = inOrder('feats').map(id => +(/^Source: (?:Level )?(?:[A-Z][A-Za-z() -]*? )?(\d+)/.exec(g(`repeating_feats_${id}_description`)) || [, 0])[1]).filter(Boolean); if (fl.some((v, i) => v < fl[i - 1])) p.push('feats not by level');
  // uses per day: each one is under Spell-Like with its number, and that tab shows
  const like = inOrder('spell-like').map(id => f => (V[`repeating_spell-like_${id}_${f}`] || {}));
  eq('uses per day', like.map(r => +r('perday').max).sort().join(), [...c.daily].sort().join());
  for (const r of like) if (!r('spellname').current || r('timesperday').current !== 'per-day' || r('perday_qty').current !== r('perday').max || !r('spelldesc').current) p.push('spell-like row ' + r('spellname').current);
  if (like.length && (g('caster_flag') !== '1' || g('caster1_flag') !== '1')) p.push('Spells tab hidden');
  if (c.conc != null) { eq('concentration', n('caster1_level') + n('caster1_ability_mod') + n('caster1_concentration_misc') + n('caster1_concentration_bonus'), c.conc); }
  return p;
}

(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2]));
  await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const cases = await page.evaluate(() => {
    const out = [];
    const take = label => { tab = 'start'; render(); const K = R.casterCalc[0];
      out.push({ label, text: JSON.stringify(r20CommunityDoc(R)), off: JSON.stringify(r20OfficialDoc(R, null)), want: { AC: R.ac.total, Touch: R.touch.total, 'Flat-Footed': R.ff.total, HP_max: C.hpView === 'raw' ? R.hp.raw : R.hp.house,
        Fort: R.save.fort.total, Ref: R.save.ref.total, Will: R.save.will.total, bab: R.bab, cmb: R.cmb.total, cmd: R.cmd.total, init: R.init.total, level: C.level,
        STR: R.abil.Str.total, DEX: R.abil.Dex.total, CHA: R.abil.Cha.total, Perception: R.skill.Perception.total },
        feats: exportFeats().length, traits: C.traits.length, spells: R.casterCalc.reduce((t, K) => t + Object.values(bookWithBonus(K)).flat().filter(Boolean).length, 0),
        attacks: r20Attacks(R).map(a => ({ name: a.name, its: a.its, plus: a.plus })), gear: C.gear.filter(g => !g.forComp).length, held: heldClasses().map(([c]) => r20ClassName(c)), daily: resourcesOf(R).filter(r => r.day !== false).map(r => r.v), classes: heldClasses().length, casters: R.casterCalc.length, conc: K ? K.conc.total : null }); };
    for (const cls of CLASSES) for (const L of [1, 12]) { C = blankFor(cls); C.level = L; ensureLevels(); take(`${cls} ${L}`); }
    for (const cls of CLASSES) for (const [gi, g0] of (D.guides[cls] || []).entries()) { const g = fullGuide(g0); if ((g.classes || [])[0] !== cls) continue;
      (g.builds || []).forEach((b, i) => { if (b.summary_only) return; try { C = loadTemplate(cls, gi, i); take(`build ${b.name}`); } catch (e) { out.push({ label: `build ${b.name}`, err: e.message }); } }); }
    for (const [a, b] of [['Wizard', 'Rogue (Unchained)'], ['Fighter', 'Cleric'], ['Bard', 'Sorcerer'], ['Ranger', 'Druid'], ['Monk (Unchained)', 'Wizard']]) {
      C = blankFor(a); C.level = 12; C.classLevels = [...Array(6).fill(a), ...Array(14).fill(b)]; ensureLevels(); take(`multiclass ${a}/${b}`);
      C = blankFor(a); C.level = 12; C.gestalt = true; C.cls2 = b; ensureLevels(); take(`gestalt ${a}//${b}`); }
    // background skills on (Artistry and Lore without a kind) and a pack of the same animal
    C = blankFor('Bard'); C.level = 12; C.opt = { bg: true }; ensureLevels(); if (!allSkillNames().includes('Lore')) throw new Error('background skills are not on'); take('background skills');
    C = blankFor('Druid'); C.archetypes = ['Pack Lord']; C.level = 12; ensureLevels(); C.comp = { kind: 'Wolf', name: '', incs: {}, feats: [], arch: [], levels: 4, pack: [1, 2].map(() => ({ kind: 'Wolf', name: '', levels: 4, incs: {}, feats: [], arch: [] })) }; take('pack of wolves'); if (creatureBlocks(R).filter(b => b.title === 'Animal companion: Wolf').length < 2) throw new Error('no pack');
    // street magician (v0.48): its magic, the uses of each and the magic pool go along
    for (const cls of ['Rogue', 'Rogue (Unchained)']) { C = blankFor(cls); C.thirdParty = true; C.pointBuy.Int = 16; C.archetypes = ['Street Magician']; C.level = 12; ensureLevels(); quickPicks(); take('street magician ' + cls); const t = out[out.length - 1];
      for (const n of ['Street Magician', ...choiceSlots(cls, 12).filter(s => s.sp.id === 'smMagic').map(choiceVal), resourcesOf(R).find(r => r.key === 'smPool').n]) for (const k of ['text', 'off']) if (!t[k].toLowerCase().includes(n.toLowerCase())) throw new Error(`street magician: ${n} is not in the ${k === 'off' ? 'Roll20' : 'community'} file`); }
    // racial favored class bonuses that change a number (v0.35)
    for (const cls of ['Barbarian', 'Bard', 'Brawler', 'Inquisitor', 'Ranger', 'Rogue', 'Cavalier', 'Vigilante', 'Gunslinger', 'Monk', 'Investigator', 'Druid']) { C = blankFor(cls); C.level = 12; C.gambit = true; ensureLevels(); const o = fcbOptions(cls).find(o => fcbEffect(o.text, 12)) || fcbOptions(cls)[0]; toggleFcb(o.key); C.gambit = false; take(`favored class bonus ${cls}: ${o.race}`); }
    return out;
  });
  let bad = 0, offBad = 0; const sizes = [], offSizes = [];
  for (const c of cases) {
    if (c.err) { bad++; console.log('BUILD ERROR', c.label, c.err); continue; }
    sizes.push(c.text.length); const doc = JSON.parse(c.text), ch = doc.document.public.character;
    const probs = checkDoc(doc);
    const num = v => parseInt(v);
    const got = { AC: ch.armorclass._ac, Touch: ch.armorclass._touch, 'Flat-Footed': ch.armorclass._flatfooted, HP_max: ch.health._hitpoints, Fort: ch.saves.save[0]._save, Ref: ch.saves.save[1]._save,
      Will: ch.saves.save[2]._save, bab: ch.attack._baseattack, cmb: ch.maneuvers._total, cmd: ch.maneuvers._cmd, init: ch.initiative._total, level: ch.classes._level,
      STR: ch.attributes.attribute[0].attrvalue._modified, DEX: ch.attributes.attribute[1].attrvalue._modified, CHA: ch.attributes.attribute[5].attrvalue._modified,
      Perception: (ch.skills.skill.find(s => s._name === 'Perception') || {})._value };
    for (const [k, v] of Object.entries(c.want)) if (num(got[k]) !== +v) probs.push(`${k} file ${got[k]} builder ${v}`);
    if (arr(ch.feats.feat).length !== c.feats) probs.push(`feats ${arr(ch.feats.feat).length} of ${c.feats}`);
    if (arr(ch.traits.trait).length !== c.traits) probs.push(`traits ${arr(ch.traits.trait).length} of ${c.traits}`);
    if (arr(ch.spellsknown.spell).length !== c.spells) probs.push(`spells ${arr(ch.spellsknown.spell).length} of ${c.spells}`);
    if (arr(ch.gear.item).length !== c.gear) probs.push(`items ${arr(ch.gear.item).length} of ${c.gear}`);
    if (arr(ch.classes.class).length !== c.classes) probs.push(`classes ${arr(ch.classes.class).length} of ${c.classes}`);
    const op = checkOfficial(JSON.parse(c.off), c.want, c); offSizes.push(c.off.length);
    if (op.length) { offBad++; console.log(c.label + ' [official]: ' + op.slice(0, 8).join('; ')); }
    if (probs.length) { bad++; console.log(c.label + ': ' + probs.join('; ')); }
  }
  console.log(`${cases.length} characters, ${cases.length - bad} import cleanly and match; largest text ${Math.max(...sizes)} chars; page errors ${errors.length}`, errors.slice(0, 3));
  console.log(`Roll20 official sheet files: ${cases.length - offBad} of ${cases.length} check out; largest ${Math.max(...offSizes)} chars`);
  await browser.close(); process.exit(bad || offBad || errors.length || !cases.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
