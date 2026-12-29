// Homebrew item checks (headless Chrome via Playwright). Usage: node homebrew.js "<page.html>"
// Turns on each Gambit homebrew item at several levels and choices; checks the attack rows (name | attack | damage | critical),
// the lines the card reads out, and that no tab breaks.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, typeof got === 'string' ? got : JSON.stringify(got)); } };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const res = []; const fails = [];
    const run = (label, cls, L, hb) => {
      C = blankFor(cls); C.level = L; C.gambit = true; C.homebrew = hb; ensureLevels();
      for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { fails.push(`${label} ${k}: ${e.message}`); } }
      tab = 'gear'; render();
      const rows = R.attacks.filter(x => x.a.homebrew).map(x => `${x.label} | ${x.its.map(v => typeof v === 'number' ? sgn(v) : v).join('/')} | ${x.dmg} | ${x.crit}${x.prof === false ? ' | NOT PROF' : ''}`);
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
  /** For each character: its attack rows, the numbers its card has to read out, and how many open rulings of the item are listed. */
  const WANT = {
    'cleric 1 hammer': { rulings: 11, reads: ['10 ft', 'Max 1.', 'all 1: 1d8'], rows: [
      'Light Cult Hammer (as a large Earth Breaker) | +0 | 3d6 bludgeoning | x3',
    ] },
    'cleric 5 hammer terra, charge 3': { rulings: 11, reads: ['20 ft', 'Max 5.', 'all 3: 3d8'], rows: [
      'Light Cult Hammer (as a large Earth Breaker) | +3 | 3d6 bludgeoning +1 | x3',
      'Light aura (adjacent creatures, once per round) | auto | 1d6 divine | —',
      'Lightwave (standard action, 30 ft. line) | auto | 1d6 divine | —',
    ] },
    'cleric 8 hammer cannon=light (wave both)': { rulings: 11, reads: ['45 ft', 'Max 8.', 'all 8: 8d8', '+4 attack and damage'], rows: [
      'Light Cult Hammer (as a large Earth Breaker) | +6/+1 | 3d6 bludgeoning +2 | x3',
      'Light aura (adjacent creatures, once per round) | auto | 1d6 divine | —',
      'Lightwave (standard action, 30 ft. line) | auto | 1d6 divine | —',
      'Light cannon (spend all 8 charge; 60 ft., 20 ft. radius) | auto | 8d8 divine | —',
    ] },
    'fighter 12 hammer rocket+wrath charge 6': { rulings: 11, reads: ['35 ft', 'Max 12.', 'all 6: 6d8', '+3 attack and damage', '4d6 now'], rows: [
      'Light Cult Hammer (as a large Earth Breaker) | +13/+8/+3 | 3d6 bludgeoning +4 | x3',
      'Light aura (adjacent creatures, once per round) | auto | 4d6 divine | —',
      'Lightwave (standard action, 30 ft. line) | auto | 1d6 divine | —',
      'Drenghal Rocket hammer (6 charge) | +13 | 3d6 bludgeoning + 6d6 divine +4 | x3',
    ] },
    'oracle 12 hammer dawn charge 2': { rulings: 11, reads: ['15 ft', 'Max 12.', 'all 2: 2d8', '+1 attack and damage. Not', 'off now', '(4 for all)'], rows: [
      'Light Cult Hammer (as a large Earth Breaker) | +9/+4 | 3d6 bludgeoning +3 | x3',
      'Lightwave (standard action, 30 ft. line) | auto | 1d6 divine | —',
      'Drenghal Rocket hammer (2 charge) | +9 | 3d6 bludgeoning + 2d6 divine +3 | x3',
    ] },
    'fighter 6 shotgun +1': { rulings: 4, reads: ['Move action.'], rows: [
      'Shotgun Hammer | +7/+2 | 2d6 +1 | x3',
      'Shotgun Hammer, loaded (+1d8 shotgun) | +7/+2 | 2d6 + 1d8 +1 | x3',
    ] },
    'rogue 12 midnight chimera': { rulings: 9, reads: [], rows: [
      'Claw ×2 (Claws of the Three) | +9 | 1d4 +1 | x2',
      'Lunge (standard action, 30 ft. line) | +9 | 2d4 +1 | x2',
      'Rake (foot claws, on a successful trip) | +9 | 1d4 force +1 | x2',
      'Wing ×2 | +4 | 1d4 | x2',
      'Shadow feathers (30 ft.) | auto | 1d4 force +1 | —',
    ] },
    'rogue 12 midnight starvation': { rulings: 9, reads: [], rows: [
      'Midnight Gun, base (blade or gun form) | +10/+5 | 1d4 slashing +1 | x2',
    ] },
  };
  for (const r of out.res.filter(r => r.label !== 'gambit off')) { const w = WANT[r.label]; ok(r.label + ': attack rows', JSON.stringify(r.rows) === JSON.stringify(w.rows), r.rows); const read = r.reads.join(' '), lost = w.reads.filter(x => !read.includes(x)); ok(r.label + ': the card reads out its numbers', !lost.length, [lost, r.reads]); ok(r.label + ': its open rulings', r.rulings === w.rulings, r.rulings); }
  const off = out.res.find(r => r.label === 'gambit off'); ok('without the Gambit switch: no attack, no card', !off.rows.length && off.card === false, off);
  ok('every tab draws', !out.fails.length, out.fails);
  ok('no page errors', !errors.length, errors); console.log(`homebrew: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
