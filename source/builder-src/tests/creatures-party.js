// Random odd characters with as many creatures as fit (companion, familiar, eidolon, phantom, drake, servant, cohort), each with a ready
// build of its guides and a few odd changes (weird-maker.js). Through every tab, the sheet, Play, the exports, a short code, levels 1 to 20
// and Roll20, and each opened again in a new page, where the creatures must have the same numbers.
// Usage: node tests/creatures-party.js "<page.html>" [--count=12] [--from=1] [--part=1/4]
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const opt = (k, d) => (process.argv.find(a => a.startsWith(`--${k}=`)) || `=${d}`).split('=')[1];
const url = 'file://' + path.resolve(process.argv[2]), [part, parts] = opt('part', '1/1').split('/').map(Number), from = +opt('from', 1), count = +opt('count', 12);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
  const fails = [], info = new Map(); let errors = [], made = 0, creatures = 0; page.on('pageerror', e => errors.push(String(e.stack || e).slice(0, 400)));
  await page.goto(url); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(fs.readFileSync(path.join(__dirname, 'weird-maker.js'), 'utf8'));
  const look = 'JSON.stringify([C.name, localStorage.getItem("pf1-builder-held") || "", R.hp.main, R.ac.total, ...[R.comp, ...Object.values(R.pets || {}), R.familiar].filter(c => c && !c.none).map(c => [c.hp, c.attacks, c.feats])])';
  for (let i = from + part - 1; i < from + count; i += parts) {
    errors = []; const r = await page.evaluate(i => WEIRD.run(i, 'creatures'), i); made++; creatures += r.creatures;
    for (const l of r.log) if (/^INFO/.test(l.kind)) { const k = /ready build/.test(l.kind) ? `${l.kind} ${l.msg}` : l.kind; info.set(k, (info.get(k) || 0) + 1); } else fails.push(`${r.id}\n     ${l.kind}: ${l.msg}`);
    const ctx = await browser.newContext(), again = await ctx.newPage(); again.on('pageerror', e => errors.push('opened again: ' + String(e.stack || e).slice(0, 400)));
    await again.addInitScript(c => localStorage.setItem('pf1-builder-v2', c), r.C); await again.goto(url); await again.waitForFunction(() => document.getElementById('view').innerHTML).catch(() => {});
    const here = await page.evaluate(([c, look]) => { const kept = C; C = readSaved(c); useClass(C.cls, C.guide); R = calc(); R = calc(); const x = eval(look); C = kept; R = calc(); return x; }, [r.C, look]);
    const there = await again.evaluate(look => eval(look), look).catch(e => String(e)); if (here !== there) { let k = 0; while (here[k] === there[k]) k++; fails.push(`${r.id}\n     opened again: ${there.slice(Math.max(0, k - 80), k + 60)} instead of ${here.slice(Math.max(0, k - 20), k + 60)}`); }
    await ctx.close(); for (const e of errors) fails.push(`${r.id}\n     PAGE: ${e}`);
  }
  for (const f of fails.slice(0, 60)) console.log('FAIL', f); if (info.size) console.log([...info].sort().map(([k, v]) => `${k}: ${v}`).join(', '));
  console.log(`creatures-party: ${made} random characters with ${creatures} creatures, ${fails.length} failed`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
