// Forge / Foundry VTT export check: builds the Foundry MF1 actor file (src/98-foundry.js) for many characters and checks
// its shape against what the MF1 system (11.x template.json and data models) accepts, and that Foundry's own rules
// (fvTotals) give the builder's numbers.
// Usage: node foundry.js "<page.html>" [out dir]   (out dir: writes a few sample files to try in Foundry)
// Cases: every class blank at levels 1 and 12, every sample build from the guides, multiclass and gestalt pairs,
// a mythic character (Mythic tab, or a stand-in R.mythic when the page has no Mythic tab yet) and homebrew picks.
// Exits 1 on a failure.
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');

const ITEM_TYPES = new Set(['weapon', 'equipment', 'consumable', 'loot', 'class', 'spell', 'feat', 'buff', 'attack', 'race', 'implant', 'container']);
const BONUS = new Set(['untyped', 'untypedPerm', 'base', 'enh', 'dodge', 'haste', 'inherent', 'deflection', 'morale', 'luck', 'sacred', 'insight', 'resist', 'profane', 'trait', 'racial', 'size', 'competence', 'circumstance', 'alchemical']);
const SKILLS = 'acr apr art blf clm crf dip dev dis esc fly han hea int kar kdu ken kge khi klo kna kno kpl kre lin lor per prf pro rid sen slt spl ste sur swm umd'.split(' ');
const TARGETS = new Set(['mhp', 'str', 'dex', 'con', 'int', 'wis', 'cha', 'ac', 'aac', 'sac', 'nac', 'tac', 'ffac', 'bab', 'attack', 'damage', 'allSavingThrows', 'fort', 'ref', 'will', 'skills',
  'landSpeed', 'cmb', 'cmd', 'init', 'concentration', 'cl', 'dc']);
const targetOk = t => TARGETS.has(t) || /^dc\.school\.(abj|con|div|enc|evo|ill|nec|trs|uni)$/.test(t) || new RegExp(`^skill\\.~?(${SKILLS.join('|')})(\\.[a-z0-9]+)?$`).test(t);
const SUBTYPES = { feat: ['feat', 'classFeat', 'trait', 'racial', 'misc', 'template'], class: ['base', 'prestige', 'npc', 'racial', 'mythic'], equipment: ['armor', 'shield', 'wondrous', 'clothing', 'other'],
  attack: ['weapon', 'natural', 'ability', 'racialAbility', 'item', 'misc'], consumable: ['potion', 'poison', 'drug', 'scroll', 'wand', 'rod', 'staff', 'misc'], weapon: ['simple', 'martial', 'exotic', 'misc'], loot: ['gear', 'misc'] };

function checkDoc(doc) {
  const p = [];
  if (doc.type !== 'character' || !doc.name || !doc.system || !Array.isArray(doc.items)) return ['not a character actor'];
  if (doc._stats?.systemId !== 'pf1') p.push('systemId');
  const sys = doc.system, ids = new Set();
  for (const a of ['str', 'dex', 'con', 'int', 'wis', 'cha']) if (!Number.isInteger(sys.abilities[a]?.value)) p.push('ability ' + a);
  for (const k of SKILLS) if (!sys.skills[k] || !Number.isInteger(sys.skills[k].rank) || !['str', 'dex', 'con', 'int', 'wis', 'cha'].includes(sys.skills[k].ability)) p.push('skill ' + k);
  for (const k of Object.keys(sys.skills)) if (!SKILLS.includes(k)) p.push('unknown skill ' + k);
  if (!['fine', 'dim', 'tiny', 'sm', 'med', 'lg', 'huge', 'grg', 'col'].includes(sys.traits.size)) p.push('size ' + sys.traits.size);
  if (!['lg', 'ng', 'cg', 'ln', 'tn', 'cn', 'le', 'ne', 'ce'].includes(sys.details.alignment)) p.push('alignment');
  const tags = new Set();
  for (const it of doc.items) {
    if (!/^[A-Za-z0-9]{16}$/.test(it._id) || ids.has(it._id)) p.push('item id ' + it._id); ids.add(it._id);
    if (!ITEM_TYPES.has(it.type)) p.push('item type ' + it.type);
    if (!it.name) p.push('item without name');
    const s = it.system; if (!s || typeof s !== 'object') { p.push('no system ' + it.name); continue; }
    if (SUBTYPES[it.type] && !SUBTYPES[it.type].includes(s.subType)) p.push(`${it.type} subType ${s.subType} (${it.name})`);
    for (const c of s.changes || []) {
      if (!targetOk(c.target)) p.push(`change target ${c.target} (${it.name})`);
      if (!BONUS.has(c.type)) p.push(`change type ${c.type} (${it.name})`);
      if (!/^[A-Za-z0-9]{8}$/.test(c._id) || typeof c.formula !== 'string' || !['add', 'set'].includes(c.operator)) p.push('change shape ' + it.name);
    }
    if (it.type === 'class') { tags.add(s.tag);
      if (!['high', 'med', 'low', 'custom'].includes(s.bab)) p.push('bab ' + s.bab);
      for (const v of ['fort', 'ref', 'will']) if (!['high', 'low', 'custom'].includes(s.savingThrows[v]?.value)) p.push(`save ${v} ${s.name}`);
      if (!Number.isInteger(s.level) || s.level < 1 || !Number.isInteger(s.hp) || !s.tag) p.push('class fields ' + it.name); }
    for (const a of s.actions || []) { if (!/^[A-Za-z0-9]{16}$/.test(a._id)) p.push('action id ' + it.name);
      for (const d of a.damage?.parts || []) if (typeof d.formula !== 'string' || !Array.isArray(d.types)) p.push('damage part ' + it.name);
      if (a.attackBonus && !/^-?\d+$/.test(a.attackBonus)) p.push('attack bonus ' + a.attackBonus); }
    if (it.type === 'spell') { if (!['primary', 'secondary', 'tertiary'].includes(s.spellbook)) p.push('spellbook ' + it.name); if (!Number.isInteger(s.level)) p.push('spell level ' + it.name);
      if (!['abj', 'con', 'div', 'enc', 'evo', 'ill', 'nec', 'trs', 'uni', ''].includes(s.school)) p.push('school ' + s.school); }
    if (it.type === 'equipment' && ['armor', 'shield'].includes(s.subType) && !Number.isInteger(s.armor?.value)) p.push('armor value ' + it.name);
  }
  for (const [k, b] of Object.entries(sys.attributes.spells.spellbooks || {})) {
    if (!tags.has(b.class)) p.push(`spellbook ${k} class ${b.class} has no class item`);
    if (!['high', 'med', 'low'].includes(b.casterType) || !['prepared', 'spontaneous', 'hybrid'].includes(b.spellPreparationMode)) p.push('spellbook ' + k);
  }
  if (JSON.stringify(doc).includes('data:image')) p.push('picture inside the file');
  return p;
}

(async () => {
  const out = process.argv[3];
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2]));
  await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const cases = await page.evaluate(() => {
    const out = [];
    const take = (label, tweak) => { tab = 'start'; render(); if (tweak) tweak(R);
      try { const doc = foundryActorDoc(R), adj = doc.items.find(i => i.name === 'Builder adjustments');
        const T = fvTotals(doc), W = fvWant(R), miss = [];
        for (const k of ['bab', 'fort', 'ref', 'will', 'ac', 'touch', 'ff', 'cmb', 'cmd', 'init', 'hp']) if (T[k] !== W[k]) miss.push(`${k} foundry ${T[k]} builder ${W[k]}`);
        for (const [a, v] of Object.entries(W.abil)) if (T.abil[a] !== v) miss.push(`${a} ${T.abil[a]} vs ${v}`);
        for (const [k, v] of Object.entries(W.skill)) if (T.skill[k] !== v) miss.push(`skill ${k} ${T.skill[k]} vs ${v}`);
        const cls = doc.items.filter(i => i.type === 'class' && i.system.subType !== 'mythic');
        out.push({ label, doc: JSON.stringify(doc), miss, adj: adj ? adj.system.changes.map(c => c.flavor.replace(/^Builder: /, '') + ' ' + c.formula) : [],
          want: { feats: chosenFeats().length, traits: C.traits.length, classes: heldClasses().length, gear: C.gear.filter(g => !g.forComp).length, attacks: R.attacks.filter(x => x.label && x.its[0] !== 'auto').length,
            spells: R.casterCalc.slice(0, 2).reduce((t, K) => t + Object.values(bookWithBonus(K)).flat().filter(Boolean).length, 0), level: C.level, gestalt: gestaltOn(), mythic: R.mythic ? R.mythic.tier : 0,
            hb: hbAbilityRows().length + hbOn().length, babFromClasses: cls.reduce((t, i) => t + (i.system.bab === 'custom' ? +i.system.babFormula : ({ high: n => n, med: n => Math.floor(n * .75), low: n => Math.floor(n / 2) })[i.system.bab](i.system.level)), 0), bab: R.bab } });
      } catch (e) { out.push({ label, err: e.stack }); } };
    for (const cls of CLASSES) for (const L of [1, 12]) { C = blankFor(cls); C.level = L; ensureLevels(); take(`${cls} ${L}`); }
    for (const cls of CLASSES) for (const [gi, g0] of (D.guides[cls] || []).entries()) { const g = fullGuide(g0); if ((g.classes || [])[0] !== cls) continue;
      (g.builds || []).forEach((b, i) => { if (b.summary_only) return; try { C = loadTemplate(cls, gi, i); take(`build ${b.name}`); } catch (e) { out.push({ label: `build ${b.name}`, err: e.message }); } }); }
    for (const [a, b] of [['Wizard', 'Rogue (Unchained)'], ['Fighter', 'Cleric'], ['Bard', 'Sorcerer'], ['Ranger', 'Druid'], ['Monk (Unchained)', 'Wizard'], ['Paladin', 'Oracle']]) {
      C = blankFor(a); C.level = 12; C.classLevels = [...Array(6).fill(a), ...Array(14).fill(b)]; ensureLevels(); take(`multiclass ${a}/${b}`);
      C = blankFor(a); C.level = 12; C.gestalt = true; C.cls2 = b; ensureLevels(); take(`gestalt ${a}//${b}`); }
    // mythic: the Mythic tab's C.mythic when this page has it, else a stand-in R.mythic in the shape calc gives
    const myth = R => { if (R.mythic) return; R.hp.raw += 15; R.hp.house += 15; R.mythic = { tier: 3, path: 'Champion', hp: 15, power: 9, surge: '1d6', init: 3, feats: ['Power Attack (Mythic)'], abilities: [{ n: 'Fleet Charge', tier: 1, path: 'Champion' }], features: ['Hard to Kill', 'Mythic Power', 'Surge'] }; };
    C = blankFor('Fighter'); C.level = 9; C.mythic = { on: true, tier: 3, path: 'Champion', abilities: { 1: 'Fleet Charge' }, feats: { 1: 'Power Attack (Mythic)', 3: '' }, abil: { 2: 'Str' } }; ensureLevels(); take('mythic Fighter 9 / Champion 3', myth);
    C = blankFor('Cleric'); C.level = 10; C.gestalt = true; C.cls2 = 'Sorcerer'; C.mythic = { on: true, tier: 4, path: 'Hierophant', abilities: {}, feats: {}, abil: {} }; ensureLevels();
    take('gestalt + mythic Cleric//Sorcerer 10 / Hierophant 4', R => { if (!R.mythic) { R.hp.raw += 16; R.hp.house += 16; } if (!R.mythic) R.mythic = { tier: 4, path: 'Hierophant', hp: 16, power: 11, surge: '1d8', feats: [], abilities: [], features: [] }; });
    // homebrew: Gambit soul kind and items
    C = blankFor('Fighter'); C.level = 6; C.gambit = true; ensureLevels(); hbSync();
    const soul = hbVisible().find(e => e.type === 'soul-kind'); if (soul) hbToggle(soul.id, true);
    for (const it of HB.slice(0, 2)) hbState(it).on = true;
    take('homebrew Fighter 6 (Gambit soul kind + items)');
    // street magician (v0.48): its magic and the magic pool go along
    for (const cls of ['Rogue', 'Rogue (Unchained)']) { C = blankFor(cls); C.thirdParty = true; C.pointBuy.Int = 16; C.archetypes = ['Street Magician']; C.level = 12; ensureLevels(); quickPicks(); take('street magician ' + cls); const t = out[out.length - 1];
      for (const n of ['Street Magician', 'Magic pool', ...choiceSlots(cls, 12).filter(s => s.sp.id === 'smMagic').map(choiceVal)]) if (!t.err && !t.doc.toLowerCase().includes(n.toLowerCase())) t.miss.push(n + ' is not in the file'); }
    // racial favored class bonuses that change a number (v0.35)
    for (const cls of ['Barbarian', 'Bard', 'Brawler', 'Inquisitor', 'Ranger', 'Rogue', 'Cavalier', 'Vigilante', 'Gunslinger', 'Monk', 'Investigator', 'Druid']) { C = blankFor(cls); C.level = 12; C.gambit = true; ensureLevels(); const o = fcbOptions(cls).find(o => fcbEffect(o.text, 12)) || fcbOptions(cls)[0]; toggleFcb(o.key); take(`favored class bonus ${cls}: ${o.race}`); }
    return out;
  });
  let bad = 0, adjN = 0; const sizes = [], adjCount = {};
  for (const c of cases) {
    if (c.err) { bad++; console.log('BUILD ERROR', c.label, c.err.split('\n').slice(0, 3).join(' | ')); continue; }
    sizes.push(c.doc.length); const doc = JSON.parse(c.doc), w = c.want, probs = checkDoc(doc);
    const n = t => doc.items.filter(i => i.type === t);
    const feats = n('feat').filter(i => i.system.subType === 'feat').length, traits = n('feat').filter(i => i.system.subType === 'trait').length;
    if (feats < w.feats) probs.push(`feats ${feats} of ${w.feats}`);
    if (traits !== w.traits) probs.push(`traits ${traits} of ${w.traits}`);
    if (n('class').filter(i => i.system.subType !== 'mythic').length !== w.classes) probs.push('classes');
    if (n('spell').length !== w.spells) probs.push(`spells ${n('spell').length} of ${w.spells}`);
    if (n('attack').length !== w.attacks) probs.push(`attacks ${n('attack').length} of ${w.attacks}`);
    const gearN = n('weapon').length + n('equipment').filter(i => !(i.system.tags || []).includes('homebrew')).length + n('consumable').length + n('loot').length;
    if (gearN !== w.gear) probs.push(`gear ${gearN} of ${w.gear}`);
    if (w.babFromClasses !== w.bab) probs.push(`class items give BAB ${w.babFromClasses}, builder ${w.bab}`);
    if (w.mythic) { const m = n('class').find(i => i.system.subType === 'mythic'); if (!m || m.system.level !== w.mythic) probs.push('mythic path class'); if (!doc.items.some(i => i.name === 'Mythic Power')) probs.push('mythic power'); }
    if (/homebrew/.test(c.label) && !doc.items.some(i => (i.system.tags || []).includes('homebrew'))) probs.push('no homebrew items');
    probs.push(...c.miss);
    if (c.adj.length && process.env.FV_VERBOSE) console.log("  adj", c.label, c.adj.join(", "));
    if (c.adj.length) { adjN++; for (const a of c.adj) { const k = a.replace(/ -?\d+$/, '').replace(/^skill .*/, 'skill'); adjCount[k] = (adjCount[k] || 0) + 1; } }
    if (probs.length) { bad++; console.log(c.label + ': ' + probs.slice(0, 10).join('; ')); }
    if (out && /^(build|gestalt|mythic|homebrew)/.test(c.label)) { fs.mkdirSync(out, { recursive: true }); const f = path.join(out, c.label.replace(/[^\w]+/g, ' ').trim() + ' (Foundry).json'); if (!fs.existsSync(f) || /gestalt|mythic|homebrew/.test(c.label)) fs.writeFileSync(f, JSON.stringify(doc, null, 1)); }
  }
  console.log(`${cases.length} characters, ${cases.length - bad} check out; largest file ${Math.max(...sizes)} chars; page errors ${errors.length}`, errors.slice(0, 3));
  console.log(`${adjN} need Builder adjustments:`, JSON.stringify(adjCount));
  await browser.close();
  process.exit(bad || errors.length ? 1 : 0);
})();
