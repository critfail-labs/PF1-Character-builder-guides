// Builds that were suggested once and are on no list any more (v0.58, before that "Legacy builds"): nothing on the Start tab offers
// them, but a character made from one opens with its plan, keeps its numbers and can go up a level. off-list-builds.json names them by where
// their plan stands, { guide file or "workshop": [plan] }: a plan or workshop row may not be deleted while it is in there.
// Usage: node off-list-builds.js "<page.html>"
const path = require('path'), gone = require('./off-list-builds.json');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted); await require('./open-folds.js')(page);
  // the Start tab: no button, no label, in the class list, in a play style and in the search
  const left = () => page.evaluate(() => /\blegacy\b/i.test(document.getElementById('classBuilds').textContent + document.getElementById('playStyles').textContent));
  await page.evaluate(() => { C = blankFor('Fighter'); C.level = 5; setStyleClass(false); tab = 'start'; render(); }); ok('class list: nothing left', !await left());
  await page.click('#playStyles [data-act="style"][data-s="tank"]'); ok('play style: nothing left', !await left());
  const all = Object.entries(gone).flatMap(([from, names]) => names.map(name => [from, name]));
  const listed = await page.evaluate(all => { const on = new Set([...Object.values(CLASS_BUILDS).flat().map(b => `${b.from}|${b.n}`), ...Object.values(PLAY_STYLE_BUILDS).flat().map(b => `${b[0]}|${b[1]}`)]); return all.filter(x => on.has(x.join('|'))).map(x => x[1]); }, all); ok('on no list', !listed.length, listed.join(', '));
  // a character that was made from each of them
  await page.evaluate(() => { showRule = () => {}; });
  for (const [from, name] of all) {
    const r = await page.evaluate(([from, name]) => { const s = styleSource(from, name); if (!s) return { err: 'its plan is gone' };
      try { const g = fullGuide(s.g); C = blankFor('Bard'); C.level = 5; qbBuildPlan(g, from === 'workshop' ? s.bp : g.build_paths.find(p => p.name === name), PLAN_RACE); const numbers = () => JSON.stringify([R.ac.total, R.hp, R.init.total, R.attacks, C.feats]), was = numbers();
        C = fromSaved(JSON.parse(JSON.stringify(C))); render(); const same = numbers() === was, plan = followedPath(); C.level = 6; render();
        return { same, plan: plan && plan.name, steps: ((plan || {}).levels || []).length, level: R && C.level }; } catch (e) { return { err: String(e) }; } }, [from, name]);
    ok(name, !r.err && r.same && r.plan === name && r.steps && r.level === 6, JSON.stringify(r)); }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`off-list-builds: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
