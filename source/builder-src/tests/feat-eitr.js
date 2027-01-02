// EitR feats check (v0.14): free feats granted, removed/free feats flagged in slots, prerequisites through EitR's tree.
// Usage: node feat-eitr.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1100 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const r = await page.evaluate(() => {
    const out = {};
    C = blankFor('Warpriest'); C.level = 7; ensureLevels(); C.pointBuy.Str = 16; C.pointBuy.Dex = 14;
    C.feats.c1 = 'Furious Focus'; C.feats.c3 = 'Power Attack'; C.feats.c5 = 'Improved Trip'; PREFS.gemFeats = false; tab = 'feats'; render();
    const st = () => featSlots().filter(s => C.feats[s.key] || s.fixed).map(s => { const n = C.feats[s.key] || s.fixed; const ck = checkFeat(n, s.lvl, s); return `${s.key}:${n}=${ck.bad.length ? 'BAD ' + ck.bad.join('; ') : 'ok'}`; });
    out.off = st();
    C.eitr = true; render(); out.on = st();
    out.pool = { deft: featPool().some(f => f.n === 'Deft Maneuvers'), trip: featPool().some(f => f.n === 'Improved Trip'), n: featPool().length, paizo: D.feats.length };
    C.feats.c5 = 'Deft Maneuvers'; C.feats.c7 = 'Greater Trip'; render(); out.greaterTrip = st().filter(x => /c5|c7/.test(x));
    out.free = (document.querySelector('#view .eitrfree') || {}).textContent || '';
    return out;
  });
  const same = (what, got, want) => ok(what, JSON.stringify(got) === JSON.stringify(want), got);
  same('switched off: the Core Rulebook prerequisites', r.off, ['c1:Furious Focus=BAD Power Attack; BAB +1 (have +0)', 'c3:Power Attack=ok', 'c5:Improved Trip=BAD Int 13 (have 10); Combat Expertise', 'wpF:Weapon Focus=ok']);
  same('switched on: free feats granted, free and removed ones flagged in a slot', r.on, ['c1:Furious Focus=BAD Power Attack; BAB +1 (have +0)', 'c3:Power Attack=BAD Free under The Elephant in the Room: you already have it, so this slot can take another feat',
    'c5:Improved Trip=BAD Removed by The Elephant in the Room: Deft Maneuvers covers it', 'wpF:Weapon Focus=ok', 'eitrpowerattack:Power Attack=ok', 'eitrdeadlyaim:Deadly Aim=ok', 'eitrcombatexpertise:Combat Expertise=ok', 'eitrweaponfinesse:Weapon Finesse=ok']);
  ok('its own feats can be picked, the ones it removes cannot', r.pool.deft && !r.pool.trip && r.pool.n > 3000 && r.pool.n < r.pool.paizo, r.pool);
  same('Greater Trip follows from Deft Maneuvers, only the base attack is short', r.greaterTrip, ['c5:Deft Maneuvers=ok', 'c7:Greater Trip=BAD BAB +6 (have +5)']);
  ok('the free feats are told on the Feats tab', /4 free feats from The Elephant in the Room/.test(r.free), r.free);
  ok('no page errors', !errors.length, errors); console.log(`feat-eitr: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
