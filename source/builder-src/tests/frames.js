// The per-calculation notebook (inFrame and framed in src/00-core.js): every answer that is given a second time is compared with a
// fresh one, on characters of every class, on every tab, with the sheet open, in Play and in the exports. Any difference means
// something changed the character, or a kept answer, in the middle of a calculation.
// Usage: node frames.js <page.html>
const path = require('path'); const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.addInitScript(() => { window.asked = 0; window.wrong = {}; const text = x => JSON.stringify(x, (k, v) => v instanceof Set || v instanceof Map ? [...v] : v);
    window.MF1_FRAME_CHECK = (key, kept, fresh) => { asked++; if (text(kept) !== text(fresh)) wrong[typeof key === 'string' ? key : 'resources'] = [text(kept), text(fresh)].map(t => String(t).slice(0, 200)); }; });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForSelector('#tabs button', { state: 'attached' });
  const out = await page.evaluate(() => {
    const makes = [...CLASSES.filter((c, i) => i % 4 === 0).map(c => [c, () => { const x = blankFor(c); x.level = 12; return x; }]), ['gestalt', () => Object.assign(blankFor('Fighter'), { gestalt: true, cls2: 'Wizard', level: 9, eitr: true, gambit: true })],
      ...D.guide_list.filter((g, i) => i % 9 === 0).flatMap(g => (fullGuide(g).build_paths || []).slice(0, 1).map(bp => [g.title, () => Object.assign(fromBuildPath(g, bp), { level: 15 })]))];
    const failed = []; setSheet(true);
    for (const [name, make] of makes) try { C = make(); ensureLevels(); for (const [t] of TABS_NOW()) { tab = t; render(); } r20Expect(); foundryActorDoc(R); setMode('play'); setMode('build'); } catch (e) { failed.push(name + ': ' + e.message); }
    return { asked, wrong, failed, n: makes.length };
  });
  const bad = Object.entries(out.wrong); for (const [k, v] of bad) console.log('FAIL', k, '\n  kept ', v[0], '\n  fresh', v[1]); for (const f of [...out.failed, ...errors]) console.log('FAIL', f);
  const fine = !bad.length && !out.failed.length && !errors.length && out.asked > 10000; console.log(`${out.n} characters, ${out.asked} kept answers compared, ${bad.length} wrong${fine ? '' : ' FAILED'}`);
  await browser.close(); process.exit(fine ? 0 : 1);
})();
