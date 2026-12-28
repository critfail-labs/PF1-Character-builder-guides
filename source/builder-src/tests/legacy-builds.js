// Legacy builds (v0.47): builds that left the lists stay behind a button, labelled, and still build.
// Usage: node legacy-builds.js "<page.html>" [screenshot prefix] [slice i/n of the "every legacy build" check]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted);
  const shot = process.argv[3], [part, parts] = (process.argv[4] || '0/1').split('/').map(Number);
  if (part === 0) {
    // the data: every build is found, once, and on no list of the same class or style; no plan of a class guide is lost
    for (const d of await page.evaluate(() => [...Object.keys(LEGACY_CLASS_BUILDS).map(c => ({ k: c, want: LEGACY_CLASS_BUILDS[c].map(b => b.n), got: legacyPlans(c).map(b => b.n), on: CLASS_BUILDS[c].map(b => b.from + b.n), off: LEGACY_CLASS_BUILDS[c].map(b => b.from + b.n) })),
      ...Object.keys(LEGACY_STYLE_BUILDS).map(s => ({ k: s, want: LEGACY_STYLE_BUILDS[s].map(b => b[1]), got: styleBuilds(s, true).map(b => b.n), on: PLAY_STYLE_BUILDS[s].map(b => b[0] + b[1]), off: LEGACY_STYLE_BUILDS[s].map(b => b[0] + b[1]) }))])) {
      ok(d.k + ' all found', d.want.length === d.got.length, d.want.filter(x => !d.got.includes(x)).join(', ')); ok(d.k + ' once', new Set(d.off).size === d.off.length); ok(d.k + ' not listed too', !d.off.some(x => d.on.includes(x))); }
    const lost = await page.evaluate(() => D.guide_list.filter(g => g.kind !== 'prestige').flatMap(g => (g.classes || []).filter(c => CLASS_BUILDS[c]).flatMap(c => g.build_paths.filter(p => ![...CLASS_BUILDS[c], ...(LEGACY_CLASS_BUILDS[c] || [])].some(b => b.n === p.name && b.from === g.guide)).map(p => c + ': ' + p.name))));
    ok('every plan of a class guide is listed or legacy', !lost.length, lost.join(', '));
    // the button of the class list
    const start = () => page.evaluate(() => { C = blankFor('Fighter'); C.level = 5; C.name = 'Old one'; TPL_ALL = LEGACY_ON = false; PSTYLE.open = ''; tab = 'start'; render(); });
    const names = t => page.$$eval(t + ' tr td:nth-child(2) b:first-child', l => l.map(b => b.textContent)), count = await page.evaluate(() => LEGACY_CLASS_BUILDS.Fighter.length);
    await start(); const before = await names('#tplTable'), button = '#classBuilds [data-act="legacy"]'; ok('hidden at first', !before.includes('The Two-Handed Bruiser')); ok('says how many', (await page.textContent(button)).includes(`Show ${count} legacy builds`));
    await page.click(button); const after = await names('#tplTable'); ok('shown', after.length === before.length + count && after.includes('The Two-Handed Bruiser')); ok('labelled', (await page.$$('#tplTable .chip')).length === count); ok('focus stays', await page.evaluate(() => document.activeElement.dataset.act === 'legacy' && !!document.activeElement.closest('#classBuilds')));
    if (shot) await (await page.$('#classBuilds')).screenshot({ path: shot + '-class.png' });
    await page.click('#tplTable [data-act="classBuild"][data-n="The Two-Handed Bruiser"]'); ok('one click builds it', await page.evaluate(() => C.level === 5 && C.gear.length > 3 && !!followedPath())); await page.click('#bUndo'); ok('undo', await page.evaluate(() => C.name) === 'Old one');
    await page.click(button); ok('hidden again', (await names('#tplTable')).length === before.length);
    ok('versions of a class share them', await page.evaluate(() => legacyPlans('Barbarian (Unchained)').length === legacyPlans('Barbarian').length && legacyPlans('Barbarian').length > 0));
    // the button of the play style list
    await start(); await page.click('#playStyles [data-act="style"][data-s="tank"]'); const tanks = (await names('#styleTable')).length, old = await page.evaluate(() => LEGACY_STYLE_BUILDS.tank.length);
    await page.keyboard.press('Tab'); await page.click('#playStyles [data-act="legacy"]'); ok('style: shown', (await names('#styleTable')).length === tanks + old); if (shot) await (await page.$('#playStyles')).screenshot({ path: shot + '-style.png' });
    const want = await page.evaluate(() => styleBuilds('tank', true)[0].n); await page.click('#styleTable [data-legacy="1"][data-i="0"]'); ok('style: builds the legacy one', await page.evaluate(want => JSON.stringify(C.template || {}).includes(want) || JSON.stringify(C.path || '').includes(want), want), want);
    ok('a note is shown', await page.evaluate(() => { const c = Object.keys(LEGACY_CLASS_BUILDS).find(c => LEGACY_CLASS_BUILDS[c].some(b => b.note)), b = LEGACY_CLASS_BUILDS[c].find(b => b.note); C = blankFor(c); render(); return document.getElementById('tplTable').textContent.includes(b.note); }));
  }
  // every legacy build builds, within its wealth, with a hit in it or spells
  const list = await page.evaluate(() => [...Object.keys(LEGACY_CLASS_BUILDS).flatMap(c => legacyPlans(c).map(p => ['classBuild', { cls: c, n: p.n }, p.n])), ...Object.keys(LEGACY_STYLE_BUILDS).flatMap(s => styleBuilds(s, true).map((b, i) => ['styleBuild', { s, i, legacy: 1 }, `${b.n} (${s})`]))]);
  for (let i = part; i < list.length; i += parts) { const [act, data, name] = list[i];
    for (const L of [5, 20]) { const r = await page.evaluate(([act, data, L]) => { C = blankFor('Bard'); C.level = L; try { act === 'classBuild' ? classBuildAct({ dataset: data }) : playStyleAct(act, { dataset: data }); return { lv: C.level, left: R.wealth.left, can: R.attacks.length + (R.casterCalc || []).length }; } catch (e) { return { err: String(e) }; } }, [act, data, L]);
      ok(`builds: ${name} ${L}`, !r.err && r.lv === L && r.left >= 0 && r.can > 0, JSON.stringify(r)); } }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`legacy-builds: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
