// Choices that belong to another choice (66-nested-choices.js): each stands right below its own, indented, on the class
// choices card, the sheet and the level-up panel; no row is lost or doubled.
// Usage: node tests/nested-choices.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const { fails, n } = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, picks, archs = [], more = {}) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.gear = []; C.archetypes = archs; C.choices = { [cls]: picks }; Object.assign(C, more); ensureLevels(); R = calc(); };
    /** "id@level" of every row, ">" before one that belongs to the row above. */
    const rows = (cls, re = /./) => nestSlots(choiceSlots(cls, levelsIn(cls))).map(r => '>'.repeat(r.depth) + r.s.sp.id + '@' + r.s.key).filter(x => re.test(x)).join(' ');
    const card = cls => { const d = document.createElement('div'); d.innerHTML = choiceCard(cls, levelsIn(cls), R); return d; };
    mk('Slayer', 8, { talent: { 2: 'Ranger Combat Style', 4: 'Rogue Talent', 6: 'Ranger Combat Style', 8: 'Rogue Talent' }, style: { 2: 'Archery' } });
    want('slayer', rows('Slayer'), 'talent@2 >style@2 talent@4 >rtalent@4 talent@6 talent@8 >rtalent@8');
    let d = card('Slayer'); want('indented rows', d.querySelectorAll('tr.subpick').length, 3); want('the later talent names the style', /Ranger combat style: Archery \(chosen at level 2\)/.test(d.querySelectorAll('tr')[5].textContent), true);
    const p = choicePicks(); want('sheet order', p.slice(0, 2).map(x => x.n + x.depth), 'Ranger Combat Style0,Archery1');
    mk('Druid', 8, { talent: { 4: 'Rogue Talent', 6: 'Rogue Talent' } }, ['Nature Fang']); want('nature fang', rows('Druid', /talent/), 'talent@4 >rtalent@4 talent@6 >rtalent@6 talent@8');
    mk('Kineticist', 7, { element: { 1: 'Fire' }, expanded: { 7: 'Water' } }); want('kineticist', rows('Kineticist', /element|blast|expanded/), 'element@1 expanded@7 >blast2@7'.replace('element@1', choiceSlots('Kineticist', 7).some(s => s.sp.id === 'blast') ? 'element@1 >blast@1' : 'element@1'));
    mk('Medium', 1, { spirit: { 1: 'Archmage' } }); want('medium', rows('Medium', /spirit|taboo/), 'spirit@1 >taboo@1 >spiritSpell@1');
    mk('MathFinder Field Agent', 5, { training: { 2: 'Skill Specialization' } }); want('field agent', /training@2 >trainSkill@2/.test(rows('MathFinder Field Agent')) || !choiceSlots('MathFinder Field Agent', 5).some(s => s.sp.id === 'trainSkill'), true);
    mk('Bloodrager', 4, { bloodline: { 1: COPT.get('bloodrager-bloodlines').find(r => /^Draconic/.test(r.n)).n } }); want('bloodrager', rows('Bloodrager', /bloodline@|dragon/), 'bloodline@1 >dragon@1');
    mk('Sorcerer', 3, {}, [], { bloodline: D.options.bloodline.find(b => /^Draconic/.test(b.n)).n }); want('sorcerer', /from Draconic/.test(card('Sorcerer').querySelector('tr.subpick').textContent), true);
    // every class with every option that opens another pick, and every archetype: no row lost or doubled, each below its own
    const whole = label => { for (const [cls, k] of pickClasses()) { const all = choiceSlots(cls, k), out = nestSlots(all); want(`${label} ${cls}: rows`, `${out.length} ${new Set(out.map(r => r.s)).size}`, `${all.length} ${all.length}`);
      out.forEach((r, i) => { const up = parentSlot(r.s, all); if (up) { const j = out.findIndex(x => x.s === up); want(`${label} ${cls} ${r.s.path}`, j < i && out[j].depth === r.depth - 1 && out.slice(j + 1, i).every(x => x.depth >= r.depth), true); } }); } };
    for (const [cls, id, option] of SUB_PICKS) { mk(cls, 20, {}); const s = choiceSlots(cls, 20).filter(x => x.sp.id === id); if (!s.length) continue; mk(cls, 20, { [id]: Object.fromEntries(s.map(x => [x.key, option])) }); whole(option); want(`${cls} ${option} opens a row`, nestSlots(choiceSlots(cls, 20)).some(r => r.depth), true); }
    for (const a of D.archetypes) { const cls = Object.keys(D.classes).find(c => lc(c) === lc(a.cls)); if (!cls || !CLASS_CHOICES[cls]) continue; mk(cls, 20, {}, [a.n]); whole(a.n); }
    // the level-up panel
    mk('Slayer', 2, { talent: { 2: 'Ranger Combat Style' } }); LU.lvl = 2; want('level up', /↳ Ranger combat style \(from Ranger Combat Style\)/.test(luHtml(R).replace(/<[^>]+>/g, '')), true);
    return { fails, n };
  });
  for (const f of fails.slice(0, 40)) console.log('FAIL', f); for (const e of errors) console.log('ERROR', e);
  console.log(`${n - fails.length}/${n} checks passed`); await browser.close(); process.exit(fails.length || errors.length ? 1 : 0);
})();
