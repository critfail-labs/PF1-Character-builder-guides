// The rank graph of listed builds (53-build-ranks.js): every listed build has its button and draws its own numbers, opens and
// closes with mouse and keyboard, stays open when the page is drawn again, fits a phone, and stands out in every theme.
// Usage: node build-ranks.js "<page.html>" [screenshot prefix] [ranks-by-level.csv of the list cut]
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = [], [file, shot, csv] = process.argv.slice(2);
  const open = async o => { const p = await browser.newPage(o); p.on('pageerror', e => errors.push(String(e))); await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted); await require('./open-folds.js')(p); await p.evaluate(() => { hideStartBar(); C = blankFor('Slayer'); C.level = 8; tab = 'start'; PSTYLE.open = 'guns'; render(); }); return p; };
  const page = await open({ viewport: { width: 1500, height: 1000 } });
  // the data: five ranks from 0 to 100 for every build on every list
  const all = await page.evaluate(() => [...PLAY_STYLES.flatMap(s => styleBuilds(s.id).map(b => [s.n, b.n, b.ranks])), ...Object.keys(CLASS_BUILDS).flatMap(c => classPlans(c).map(b => [c + ' (class)', b.n, b.ranks]))]);
  ok('there are builds', all.length > 1000, all.length); const odd = all.filter(([, , r]) => !r || r.length !== 5 || r.some(x => !(x >= 0 && x <= 100))); ok('ranks at every level', !odd.length, JSON.stringify(odd.slice(0, 3)));
  if (csv) { // simple CSV: a name may stand in quotes
    const want = new Set(fs.readFileSync(csv, 'utf8').trim().split('\n').slice(1).map(l => { const c = [...l.trim().matchAll(/(?:^|,)(?:"((?:[^"]|"")*)"|([^,]*))/g)].map(m => (m[1] ?? m[2]).replace(/""/g, '"')); return c[0] + '|' + c[1] + '|' + c.slice(4).join(); })); // two builds of a list can share a name
    const off = all.filter(([l, b, r]) => !want.has(l + '|' + b + '|' + r.join())); ok('same as the list cut', !off.length, `${off.length}: ${JSON.stringify(off.slice(0, 3))}`); }
  // every list: a button in every row, and each opens a graph with the numbers of its own build
  const drawn = await page.evaluate(() => { const out = []; const look = (label, builds, sel) => { const rows = [...document.querySelectorAll(sel)]; if (rows.length !== builds.length) out.push(`${label}: ${rows.length} buttons, ${builds.length} builds`);
      for (const b of rows) { b.click(); const td = b.closest('tr'), name = td.querySelector('b').textContent, own = builds.find(x => x.n === name && x.ranks.join() === [...td.querySelectorAll('.rg-val')].map(x => x.textContent).join()); if (!own || td.querySelectorAll('circle').length !== 5) out.push(`${label}: ${name}`); b.click(); if (td.querySelector('.rankgraph')) out.push(`${label}: ${name} doesn't close`); } };
    C.thirdParty = true; // the lists hold builds of the legendary samurai
    for (const s of PLAY_STYLES) { PSTYLE.open = s.id; render(); look(s.n, styleBuilds(s.id), '#styleTable .rankbtn'); }
    for (const c of Object.keys(CLASS_BUILDS)) { C = blankFor(c); render(); look(c, classPlans(c), '#tplTable .rankbtn'); }
    C = blankFor('Samurai'); C.gestalt = true; render(); look('gestalt', gestaltPlans('Samurai'), '#gestaltBuilds .rankbtn'); if ([...document.querySelectorAll('.rankbtn')].some(b => b.closest('td') !== b.closest('tr').lastElementChild)) out.push('a graph button stands in the text');
    C = blankFor('Slayer'); PSTYLE.open = 'guns'; render(); return out; }); ok('every graph shows its build', !drawn.length, drawn.slice(0, 5).join(' | '));
  // by hand: click, keyboard, drawn again, several at once
  const count = () => page.$$eval('.rankgraph', l => l.length), first = '#styleTable .rankbtn';
  ok('closed at first', await count() === 0); const was = await page.evaluate(() => JSON.stringify(C)); await page.click(first); ok('a click opens it', await count() === 1 && await page.getAttribute(first, 'aria-expanded') === 'true'); ok('the character stays', await page.evaluate(() => JSON.stringify(C)) === was);
  await page.evaluate(() => render()); ok('stays open when drawn again', await count() === 1); await page.click('#tplTable .rankbtn'); ok('two open', await count() === 2); if (shot) { await (await page.$('#playStyles')).screenshot({ path: shot + '-style.png' }); await (await page.$('#tplTable')).screenshot({ path: shot + '-class.png' }); }
  await page.focus(first); await page.keyboard.press('Enter'); ok('keyboard closes it', await count() === 1 && await page.evaluate(() => document.activeElement.classList.contains('rankbtn')));
  // heights: 100 above 50 above 0; a build without ranks has no button; the words fit the line
  const unit = await page.evaluate(() => { const d = document.createElement('div'); d.innerHTML = rankGraph([0, 50, 100, 50, 0], '<b>x'); const c = [...d.querySelectorAll('circle')].map(x => +x.getAttribute('cy')); return { up: c[0] > c[1] && c[1] > c[2] && c[1] === c[3], safe: !d.querySelector('b b'), none: rankBtn('k', undefined, 'x') + rankBtn('k', [1], 'x'), words: [[50, 50, 60, 55, 50], [10, 20, 40, 70, 80], [90, 80, 40, 30, 20], [84, 12, 80, 64, 60]].map(r => rankTrend(r).split(/[ :]/).slice(0, 3).join(' ')).join('|') }; });
  ok('higher is better', unit.up); ok('names are escaped', unit.safe); ok('no ranks, no button', unit.none === ''); ok('words', unit.words === 'Holds about the|A late bloomer|An early bloomer|Best at level', unit.words);
  // the line stands out from the card in every theme (3 to 1)
  for (const [k, v] of await page.evaluate(() => { const lum = c => { const [r, g, b] = c.match(/[\d.]+/g).slice(0, 3).map(x => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; }; const was = document.documentElement.dataset.theme;
    const out = THEMES.map(([k]) => { document.documentElement.dataset.theme = k; const a = lum(getComputedStyle(document.querySelector('.rankgraph polyline')).stroke), b = lum(getComputedStyle(document.querySelector('#playStyles')).backgroundColor); return [k, (Math.max(a, b) + .05) / (Math.min(a, b) + .05)]; }); document.documentElement.dataset.theme = was; return out; })) ok('contrast in ' + k, v >= 3, v.toFixed(2));
  // a phone: the graph is on the screen as a whole, and the button is big enough for a finger
  const phone = await open({ viewport: { width: 400, height: 860 }, isMobile: true, hasTouch: true });
  for (const sel of ['#styleTable', '#tplTable']) { await phone.tap(sel + ' .rankbtn'); const g = await phone.evaluate(sel => { const r = document.querySelector(sel + ' .rankgraph').getBoundingClientRect(), b = document.querySelector(sel + ' .rankbtn').getBoundingClientRect(); return { l: r.left, r: r.right, w: r.width, page: document.documentElement.scrollWidth, bw: b.width, bh: b.height }; }, sel);
    ok('phone ' + sel, g.l >= 0 && g.r <= 400 && g.w >= 200 && g.page <= 402 && g.bh >= 28 && g.bw >= 36, JSON.stringify(g)); if (shot) { await (await phone.$(sel + ' .rankgraph')).scrollIntoViewIfNeeded(); await phone.screenshot({ path: `${shot}-phone-${sel.slice(1)}.png` }); } }
  ok('no page errors', !errors.length, errors.slice(0, 3).join(' | '));
  console.log(`build-ranks: ${n - bad} of ${n} passed`); await browser.close(); process.exit(bad ? 1 : 0);
})();
