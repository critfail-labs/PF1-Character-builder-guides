// The plans of the guides, built by Quick build: the suggested ones can fight from level 1 and stay within their gold, and the
// plans of prestige guides qualify for their class. Feats of all plans at 20: run.js.
// Usage: node tests/guide-plans.js <page> [--part=1/4]   (--part: every n-th case, so n copies side by side share the work)
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
/** Prestige plans that don't qualify the way they are written, and what is missing: a feat or ranks the plan never mentions. */
const PLAN_OFF = { 'Shadowdancer': /Mobility/, 'Hidden Mantis Order Assassin': /sawtooth sab/i, 'Student of War': /Dodge/, 'Champion of the Hidden Perfection God': /Linguistics|Knowledge/ };
(async () => {
  const [part, parts] = (process.argv.find(a => a.startsWith('--part=')) || '--part=1/1').slice(7).split('/').map(Number);
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const page = await browser.newPage({ viewport: { width: 1500, height: 900 } }); page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(([part, parts]) => { hideStartBar(); let i = 0; const mine = () => i++ % parts === part - 1, res = { early: [], prestige: [] };
    const build = (p, cls, level, kit, race = '') => { C = blankFor(cls); C.level = level; Object.assign(QB, { cls, race, level, path: p.key || '', align: '', eitr: null, skills: true, picks: true, kit }); qbBuildFrom(p, cls); };
    for (const cls of CLASSES) for (const p of qbPlans(cls).filter(p => !p.ready)) for (const L of [1, 3]) { if (!mine()) continue; const name = `${cls}, ${p.bp.name}, level ${L}`;
      try { build(p, cls, L, true, p.mix ? PLAN_RACE + p.race : ''); res.early.push([name, R.attacks.length, Math.round(R.wealth.left), stepTodos(R, []).gear.some(t => /no attack/.test(t.t))]); } catch (e) { res.early.push([name, 0, 0, e.message]); } }
    for (const g0 of D.guide_list) { const g = fullGuide(g0); for (const bp of g.build_paths || []) { const cls = pathClass(bp, (g.classes || [])[0] || 'Fighter'); if (!(bp.multiclass || []).length && !(g.classes || []).some(c => (CLS(c) || {}).kind === 'prestige')) continue; if (!mine()) continue;
      try { build({ g, bp }, cls, 20, false); if (!C.classLevels.some(c => (CLS(c) || {}).kind === 'prestige')) continue; res.prestige.push([bp.name, prestigeEntries().flatMap(E => E.bad.map(b => `${E.cls}: ${b}`))]); } catch (e) { res.prestige.push([bp.name, ['ERROR ' + e.message]]); } } }
    return res; }, [part, parts]);
  for (const [name, rows, left, todo] of out.early) ok(name + ': an attack, and the gold is enough', rows > 0 && left >= 0 && todo === false, [rows, left, todo]);
  for (const [name, miss] of out.prestige) { const odd = miss.filter(m => { const k = PLAN_OFF[m.split(':')[0]]; return !k || !k.test(m); }); ok(name + ': qualifies', !odd.length, miss); if (miss.length && !odd.length) console.log('reviewed:', name, miss.join('; ')); }
  ok('there are plans to check', out.early.length > 100 / parts && out.prestige.length > 20 / parts, [out.early.length, out.prestige.length]); ok('no page errors', !errors.length, errors);
  console.log(`guide-plans: ${n - bad} of ${n} checks pass (${out.early.length} starts, ${out.prestige.length} prestige plans)`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
