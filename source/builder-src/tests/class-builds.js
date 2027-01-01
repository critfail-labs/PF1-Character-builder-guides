// Class builds (v0.45): the suggested builds of a class on the Start tab and in Quick build, and corrected guide plans.
// Usage: node class-builds.js "<page.html>" [screenshot prefix] [slice i/n of the "every build" check]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted); await require('./open-folds.js')(page);
  const shot = process.argv[3], [part, parts] = (process.argv[4] || '0/1').split('/').map(Number);
  if (part === 0) {
    // the data: every listed build is found, both halves are there, no build twice
    for (const d of await page.evaluate(() => Object.keys(CLASS_BUILDS).map(c => ({ c, known: CLASSES.includes(c), listed: CLASS_BUILDS[c].map(b => b.n), found: classPlans(c).map(b => b.n), mixes: ['strong', 'fun'].map(m => CLASS_BUILDS[c].filter(b => b.mix === m).length) })))) {
      ok(d.c + ' is a class', d.known); ok(d.c + ' all found', d.listed.length === d.found.length, d.listed.filter(x => !d.found.includes(x)).join(', ')); ok(d.c + ' once each', new Set(d.listed).size === d.listed.length);
      ok(d.c + ' strong and fun', d.mixes.every(Boolean) && Math.abs(d.mixes[0] - d.mixes[1]) <= 2, d.mixes.join('/')); }
    const twice = await page.evaluate(() => WORKSHOP.map(w => w.n).filter((n, i, all) => all.indexOf(n) !== i)); ok('every tested build has its own name', !twice.length, twice.join(', '));
    // corrected plans: every correction finds its plan, and every sentence it replaces was there
    const unfit = await page.evaluate(() => Object.entries(PLAN_FIXES).flatMap(([file, plans]) => { const g = fullGuide(D.guide_list.find(x => x.guide === file)); return Object.entries(plans).flatMap(([n, f]) => { const bp = g && g.build_paths.find(p => p.name === n); if (!bp) return [file + ' | ' + n];
      const all = [bp.pitch, bp.round, bp.online, bp.eitr, ...(bp.weak_points || []), ...bp.build.map(x => x.text), ...(bp.items || []).map(x => x.why)].join('\n'); return [...(f.say || []).filter(([, now]) => now && !all.includes(now)).map(([was]) => n + ': ' + was), ...Object.entries(f.levels || {}).filter(([l, t]) => !bp.levels.some(x => x.lvl === +l && x.text === t)).map(([l]) => n + ' L' + l)]; }); }));
    ok('corrections fit', !unfit.length, unfit.join(' | '));
    // the Start tab: only the class builds of the guide's plans; everything with the tick
    const names = () => page.$$eval('#tplTable tr[data-q] b', l => l.map(b => b.textContent));
    await page.evaluate(() => { C = blankFor('Barbarian'); C.level = 5; C.name = 'Old one'; TPL_ALL = false; tab = 'start'; render(); });
    const list = await names(); ok('class builds listed', (await page.evaluate(() => classPlans('Barbarian').map(p => p.n))).every(x => list.includes(x))); ok('left out', !(await page.evaluate(list => { const kept = classPlans('Barbarian').map(p => p.n), g = D.guide_list.find(x => /Barbarian/.test(x.guide)); return g.build_paths.map(p => p.name).filter(n => !kept.includes(n) && list.includes(n)); }, list)).length);
    if (shot) await (await page.$('#tplTable')).screenshot({ path: shot + '-start.png' });
    ok('the unchained class shares the list', await page.evaluate(() => classList('Barbarian (Unchained)') === CLASS_BUILDS.Barbarian));
    await page.click('#tplTable [data-act="classBuild"]'); ok('one click builds it', await page.evaluate(() => C.level === 5 && C.gear.length > 3 && C.race.mode === 'custom' && !!followedPath())); await page.click('#bUndo'); ok('undo', await page.evaluate(() => C.name) === 'Old one');
    await page.click('[data-act="tplAll"]'); ok('every plan', (await names()).includes('The Two-Handed Raider')); await page.click('[data-act="tplAll"]');
    // a plan that is no longer suggested: a saved character keeps it
    ok('old save keeps its plan', await page.evaluate(() => { const g = D.guide_list.find(x => /Barbarian/.test(x.guide)); C = fromBuildPath(fullGuide(g), g.build_paths.find(p => p.name === 'The Two-Handed Raider')); C = JSON.parse(JSON.stringify(C)); render(); return (followedPath() || {}).name; }) === 'The Two-Handed Raider');
    // Quick build: two groups, a class build comes with its race, a guide's plan that isn't suggested still builds
    await page.evaluate(() => { C = blankFor('Fighter'); render(); }); await page.click('#bQuick'); const groups = await page.$$eval('[data-qb="path"] optgroup', l => l.map(o => o.label)); ok('two groups', groups.includes('Strongest') && groups.includes('Fun and unusual'), groups.join()); if (shot) await page.screenshot({ path: shot + '-quick.png' });
    await page.selectOption('[data-qb="path"]', { index: 2 }); await page.click('[data-qb="go"]'); ok('from Quick build', await page.evaluate(() => C.cls === 'Fighter' && C.race.mode === 'custom' && !!followedPath()));
    ok('plain mode', await page.evaluate(() => { const was = PREFS.plain; PREFS.plain = true; const h = !qbPlans('Fighter').length; PREFS.plain = was; return h; }));
  }
  // every class build at levels 1, 5, 8, 12 and 20: nothing wrong, within wealth
  const res = await page.evaluate(([part, parts]) => { const out = []; let i = 0; render = () => { R = calc(); }; showRule = () => { };
    for (const cls of Object.keys(CLASS_BUILDS)) for (const p of classPlans(cls)) { if (i++ % parts !== part) continue;
      for (const l of [1, 5, 8, 12, 20]) { C = blankFor(cls); C.level = l; C.gambit = C.eitr = true; try { classBuildAct({ dataset: { cls, n: p.n } }); R = calc(); out.push([`${cls} | ${p.n} ${l}`, openItems(R).filter(o => o.bad && !/^gambit:/.test(o.id)).map(o => o.title).join(' | '), R.wealth.left]); } catch (e) { out.push([`${cls} | ${p.n} ${l}`, String(e), 0]); } } }
    return out; }, [part, parts]);
  for (const [what, wrong, left] of res) { ok(what + ': nothing wrong', !wrong, wrong); ok(what + ': within wealth', left >= 0, left); }
  ok('no page errors', !errors.length, errors.slice(0, 3).join(' | '));
  console.log(`class-builds: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
