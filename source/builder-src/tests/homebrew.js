// Homebrew item checks (headless Chrome via Playwright). Usage: node homebrew.js "<page.html>"
// Turns on each Gambit homebrew item at several levels and choices; prints the attack rows, card readouts and any errors.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const res = []; const fails = [];
    const run = (label, cls, L, hb) => {
      C = blankFor(cls); C.level = L; C.gambit = true; C.homebrew = hb; ensureLevels();
      for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { fails.push(`${label} ${k}: ${e.message}`); } }
      tab = 'gear'; render();
      const rows = R.attacks.filter(x => x.a.homebrew).map(x => `${x.label} | ${x.its.map(v => typeof v === 'number' ? sgn(v) : v).join('/')} | ${x.dmg} | ${x.crit}${x.prof === false ? ' | NOT PROF' : ''} | ${x.a.note || ''}`);
      const card = [...document.querySelectorAll('#view .card')].find(c => /Homebrew items/.test(c.textContent));
      const reads = card ? [...card.querySelectorAll('table.bd')].slice(0, 1).flatMap(t => [...t.querySelectorAll('tr')].map(r => r.textContent.trim())).filter(s => !/^\d/.test(s)) : [];
      res.push({ label, rows, reads, rulings: openItems(R).filter(o => o.id.startsWith('hb:')).length });
    };
    run('cleric 1 hammer', 'Cleric', 1, { 'light-cult-hammer': { on: true } });
    run('cleric 5 hammer terra, charge 3', 'Cleric', 5, { 'light-cult-hammer': { on: true, prof: true, charge: 3 } });
    run('cleric 8 hammer cannon=light (wave both)', 'Cleric', 8, { 'light-cult-hammer': { on: true, prof: true, pick: { wave: 'drenghal', cannon: 'light' } } });
    run('fighter 12 hammer rocket+wrath charge 6', 'Fighter', 12, { 'light-cult-hammer': { on: true, pick: { cannon: 'drenghal', ult: 'wrath' }, charge: 6 } });
    run('oracle 12 hammer dawn charge 2', 'Oracle', 12, { 'light-cult-hammer': { on: true, prof: true, pick: { cannon: 'drenghal', ult: 'dawn' }, charge: 2 } });
    run('fighter 6 shotgun +1', 'Fighter', 6, { 'shotgun-hammer': { on: true, enh: '1' } });
    run('rogue 12 midnight chimera', 'Rogue', 12, { 'midnight-gun-wild-kind': { on: true, style: 'chimera' } });
    run('rogue 12 midnight starvation', 'Rogue', 12, { 'midnight-gun-wild-kind': { on: true, style: 'starvation' } });
    C = blankFor('Cleric'); C.gambit = false; C.homebrew = { 'light-cult-hammer': { on: true } }; tab = 'gear'; render();
    res.push({ label: 'gambit off', rows: R.attacks.filter(x => x.a.homebrew).map(x => x.label), card: /Homebrew items/.test(document.getElementById('view').textContent) });
    return { res, fails };
  });
  for (const r of out.res) { console.log('== ' + r.label + (r.rulings != null ? ` (${r.rulings} rulings)` : '') + (r.card != null ? ` card shown: ${r.card}` : '')); for (const x of r.rows) console.log('  ' + x); for (const x of r.reads || []) console.log('  > ' + x); }
  console.log('tab fails', out.fails.length, out.fails.slice(0, 5)); console.log('errors', errors.length, errors.slice(0, 5));
  await browser.close();
})();
