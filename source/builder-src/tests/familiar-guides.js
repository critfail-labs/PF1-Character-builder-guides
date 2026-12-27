// Familiar guides (75-familiar-guides.js + companion-guides/familiar-*). Usage: node familiar-guides.js "<page.html>" [screenshot prefix]
// Every ready build of every guide: offered only to those who may have it, loads legally at several levels, undoes, and says
// what to cast; every guide opens, names only what exists and fits small and big screens.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const LEVELS = [1, 5, 7, 12, 20], ALIGNMENTS = ['LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE'];
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [], shots = process.argv[3]; let n = 0, bad = 0;
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } }, ev = (f, a) => page.evaluate(f, a);
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const all = await ev(() => companionGuides().filter(g => g.kind === 'familiar').map(g => [g.key, g.builds])); ok('seven guides', all.length === 7, String(all.length));
  const start = (level, align, more = {}) => ev(([level, align, more]) => { hideStartBar(); C = blankFor('Wizard'); C.level = level; ensureLevels(); C.align = align; C.arcaneBond = 'Familiar: Toad'; if (level >= 5) C.feats = { ...C.feats, c5: 'Improved Familiar' }; Object.assign(C, more); tab = 'class'; render(); }, [level, align, more]);
  /** What a build does when it is used: the familiar it leaves and everything the builder has to say against it. */
  const use = (key, i) => ev(([key, i]) => {
    const g = companionGuides().find(x => x.key === key), b = g.builds[i], K = GUIDE_KINDS.familiar; if (!K.may(b)) return null;
    const was = JSON.stringify(C); K.put(K.make(b, K.level(R), K.state())); render(); const c = K.calc(R), F = familiarOf(), text = document.querySelector('#view').innerText;
    const out = { kind: F.kind, want: famRec(b.on).n, problem: familiarProblem(F) || '', arch: c.X.list.filter(x => x.why).map(x => x.n + ': ' + x.why), clash: c.X.clash, held: c.X.list.map(x => x.n), wantArch: b.arch || [], broken: /undefined|NaN|\[object/.test(text), evoOver: (R.familiar.evo || {}).over || 0 };
    C = JSON.parse(was); render(); return out;
  }, [key, i]);
  for (const [key, builds] of all) for (const [i, b] of builds.entries()) {
    const seen = new Set(); ok(`${key}: ${b.n}: the animal exists`, await ev(a => !!famRec(a), b.on));
    for (const level of LEVELS) for (const align of ALIGNMENTS) {
      await start(level, align); const g = await use(key, i); if (!g) continue; seen.add(level);
      ok(`${key}: ${b.n} at ${level} ${align}`, g.kind === g.want && !g.problem && !g.arch.length && !g.clash.length && !g.broken && !g.evoOver && g.held.join() === g.wantArch.join(), JSON.stringify(g));
    }
    ok(`${key}: ${b.n}: offered`, seen.has(20) && seen.has(7), [...seen].join());
  }
  for (const [key] of all) {
    const pick = '[data-compguide="familiar"]:has([data-bguide="' + key + '"])';
    await start(9, 'N'); await ev(k => { const e = document.querySelector('[data-guidepick="familiar"]'), o = e && [...e.options].find(o => o.value.endsWith(';' + k)); if (o) { e.value = o.value; e.dispatchEvent(new Event('change', { bubbles: true })); } }, key);
    ok(key + ': can be picked on the card', await page.locator(pick).count() === 1); if (!await page.locator(pick).count()) continue;
    if (shots) await page.locator(pick).screenshot({ path: `${shots}-${key.split('|')[1].replace(/\W+/g, '-')}-card.png` });
    const before = await ev(() => JSON.stringify([C.fam, C.arcaneBond])); await page.locator(`${pick} [data-compuse]`).first().click();
    ok(key + ': the button changes the familiar', await ev(b => JSON.stringify([C.fam, C.arcaneBond]) !== b, before)); await page.click('#bUndo'); ok(key + ': undo', await ev(b => JSON.stringify([C.fam, C.arcaneBond]) === b, before));
    await page.locator(`${pick} [data-bguide="${key}"]`).click(); const text = await page.innerText('#buildGuide');
    ok(key + ': nothing broken', !/undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\*\*/.test(text), (/.{30}(undefined|NaN|\[object|\{[a-z]+\d*\}|\[\[|\*\*).{20}/.exec(text) || [''])[0]); ok(key + ': label', /THIRD-PARTY/.test(text));
    ok(key + ': all 20 levels in the table', await page.locator('#buildGuide .bg-own tbody tr').count() === 20);
    for (const width of [390, 1280, 1920]) { await page.setViewportSize({ width, height: 900 }); ok(`${key}: fits at ${width}`, await ev(() => { const e = document.getElementById('buildGuide'); return e.scrollWidth <= e.clientWidth + 1; })); if (shots && width !== 1920) await page.locator('#buildGuide .bg').screenshot({ path: `${shots}-${key.split('|')[1].replace(/\W+/g, '-')}-${width}.png` }); }
    await page.keyboard.press('Escape'); await page.setViewportSize({ width: 1400, height: 1000 });
  }
  // no animal yet: the ready builds are there already, in every place where the animal is chosen
  for (const cls of ['Wizard', 'Witch', 'Shaman']) {
    await ev(cls => { hideStartBar(); C = blankFor(cls); C.level = 5; ensureLevels(); C.align = 'N'; if (cls === 'Wizard') C.arcaneBond = 'Familiar'; tab = 'class'; render(); }, cls);
    const before = await ev(() => { const F = familiarOf(); return F ? String(F.kind || '') : 'no familiar'; }), button = page.locator('[data-compguide="familiar"] [data-compuse]').first();
    ok(`${cls} without an animal: ready builds`, await button.count() === 1, before); if (!await button.count()) continue;
    await button.click(); ok(`${cls}: one click gives the familiar`, await ev(() => { const F = familiarOf(); return !!(F && F.rec && !R.familiar.none); }));
  }
  ok('page errors', !errors.length, errors.join(' | '));
  console.log(`familiar-guides: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
