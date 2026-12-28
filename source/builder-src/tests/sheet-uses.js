// "Abilities to use" on the sheet and in Play (src/82-abilities-view.js): every counted thing once, with its boxes and what it
// does, for every class; ticking, New day, opening a text, hero points, what prints, and that it fits a phone.
// Usage: node tests/sheet-uses.js <page> [screenshot prefix]. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } }), errors = [], shots = process.argv[3]; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  let n = 0; const ok = (label, c, more = '') => { n++; if (!c) errors.push(label + ' ' + more); }, ev = (f, a) => page.evaluate(f, a);

  // ----- every class at 12th level: each counted row once, with its boxes and a text; nothing twice among the class features -----
  const bad = await ev(() => { hideStartBar(); const out = [], div = document.createElement('div');
    for (const cls of CLASSES) { C = blankFor(cls); C.level = 12; ensureLevels(); try { quickPicks(); } catch (e) { out.push(cls + ' ' + e.message); } R = calc(); div.innerHTML = sheetPage1(R);
      const rows = resourcesOf(R).filter(r => !r.own), html = [...div.querySelectorAll('.abu')], names = [...div.querySelectorAll('.sab td:first-child > b')].map(b => lc(b.textContent));
      for (const r of rows) { const boxes = [...div.querySelectorAll('.box')].filter(b => b.dataset.box === r.key), row = r.unit === 'feet' ? html.find(x => x.querySelector('.abn b').textContent === r.n) : boxes[0] && boxes[0].closest('.abu');
        if (r.unit !== 'feet' && boxes.length !== r.v) out.push(`${cls} ${r.n}: ${boxes.length} boxes`); if (!row) { out.push(`${cls} ${r.n}: no row`); continue; }
        if (row.querySelector('.abw').textContent.trim().length < 20) out.push(`${cls} ${r.n}: says nothing`); if (names.includes(lc(r.n))) out.push(`${cls} ${r.n}: twice`); }
      if (/undefined|NaN|\[object/.test(div.textContent)) out.push(cls + ' undefined'); }
    return out; });
  ok('every class', !bad.length, bad.join(' | '));

  // ----- one character by hand -----
  await ev(() => { C = blankFor('Paladin'); C.level = 10; C.gambit = true; ensureLevels(); C.gear = [{ item: 'Boots of Speed', market: 12000, how: 'bought', effects: '', worn: true }];
    C.powers = cleanPowers([{ id: 'long', n: 'Long Ritual', text: 'Ritual power (fire)\n\nas a swift action you glow. ' + 'It goes on and on. '.repeat(20) + 'The last word.' }, { id: 'day', n: 'Dawn Step', text: 'Up you go.', uses: 2 }, { id: 'pay', n: 'Paid Boon', text: 'It costs.', cost: 1 }]); hbToggle('soul-wild', true); render(); setSheet(true); });
  const groups = () => ev(() => { const o = {}; let g; for (const e of document.querySelectorAll('#sheet .abuses > *')) if (e.matches('.abband')) o[g = e.querySelector('b').textContent] = []; else if (e.matches('.abu')) o[g].push(e.querySelector('.abn b').textContent); return o; });
  const G = await groups(); ok('groups', JSON.stringify(G) === JSON.stringify({ 'Every day': ['Smite evil', 'Lay on hands', 'Divine bond', 'Dawn Step'], 'From your gear, every day': ['Boots of Speed'], 'Any time': ['Long Ritual'], 'Hero points': ['Wild Friend', 'Feral', 'Paid Boon'] }), JSON.stringify(G));
  const row = name => page.locator('#sheet .abu', { has: page.locator(`.abn b:text-is("${name}")`) }), text = name => row(name).innerText();
  ok('kind and action', /Ritual power \(fire\) · swift action/.test(await text('Long Ritual')) && !/The last word/.test(await text('Long Ritual')), await text('Long Ritual'));
  ok('two actions named: none is claimed', !/action/.test(await row('Lay on hands').locator('.abfrom').innerText()));
  await row('Smite evil').locator('.box').nth(1).click(); ok('ticked: two gone', /2 of 4 left/.test(await text('Smite evil')), await text('Smite evil')); await row('Dawn Step').locator('.box').nth(1).click(); ok('all gone: dimmed', /0 of 2 left/.test(await text('Dawn Step')) && await row('Dawn Step').evaluate(e => e.classList.contains('spent')));
  await row('Long Ritual').locator('summary').click(); ok('opens in place', /The last word/.test(await text('Long Ritual'))); await row('Smite evil').locator('.box').nth(2).click(); ok('and stays open when the sheet is drawn again', /The last word/.test(await text('Long Ritual')) && /1 of 4 left/.test(await text('Smite evil')));
  if (shots) await page.screenshot({ path: shots + '-pc.png' });
  await row('Long Ritual').locator('summary').click(); await page.click('#sheet [data-act="rest"]'); ok('New day', /4 a day/.test(await text('Smite evil')) && /2 a day/.test(await text('Dawn Step')) && await ev(() => !Object.keys(C.used).length));
  await ev(() => { heroSet(2); render(); }); await row('Paid Boon').locator('[data-hero="use"]').click(); ok('a hero point is spent from its row', await ev(() => heroHeld()) === 1);
  // ----- the same ability from a racial trait and an extra power: one row, on the sheet and in the exports -----
  const same = await ev(() => { const was = C, [, text] = (C = blankFor('Druid'), C.gambit = true, C.level = 7, C.race.mode = 'standard', C.race.std = 'Greater Shade', C.race.points = Object.assign(newRacePoints(25), { traits: [{ n: 'Occult Focus', param: '', effect: '' }] }), ensureLevels(), racialTexts().find(([n]) => n === 'Occult Focus')), names = () => { R = calc(); return resourcesOf(R).filter(r => /occult|meditation/i.test(r.n)).map(r => r.key).join(); }, out = [names()];
    C.powers = cleanPowers([{ id: 'other', n: 'Another meditation', text: 'Sit down and think about the sea for a while.', uses: 1 }]); out.push(names()); C.powers = cleanPowers([{ id: 'med', n: 'Occult Focus (boon): meditation', text: 'Boon\n\n' + text, uses: 1 }]); out.push(names());
    out.push(Object.entries(r20OfficialAttrs(R)).filter(([k, v]) => /^repeating_spell-like_.*_spellname$/.test(k) && /occult/i.test(v)).length); C = was; render(); return out; });
  ok('the same text twice: one box', JSON.stringify(same) === JSON.stringify(['ra:occult focus', 'ra:occult focus,cp:other', 'cp:med', 1]), JSON.stringify(same));
  // ----- on paper: extra powers in full, no buttons -----
  await page.emulateMedia({ media: 'print' }); const print = await page.locator('#sheet .abuses').evaluate(e => ({ full: e.querySelector('.abprint .powtext').getBoundingClientRect().height, brief: [...e.querySelectorAll('.abprint summary')].some(x => x.getBoundingClientRect().height), btn: [...e.querySelectorAll('.btn')].some(b => b.getBoundingClientRect().height) }));
  ok('print', print.full > 20 && !print.brief && !print.btn, JSON.stringify(print)); await page.emulateMedia({ media: null });
  // ----- phone, sheet and Play -----
  await page.setViewportSize({ width: 390, height: 800 }); const fits = () => ev(() => [...document.querySelectorAll('.abuses *')].filter(e => e.getClientRects().length && e.getBoundingClientRect().right > innerWidth + 1).length);
  ok('phone: the sheet block fits', await fits() === 0); if (shots) await page.screenshot({ path: shots + '-phone.png' });
  await ev(() => { setSheet(false); setMode('play'); }); ok('phone: Play fits', await fits() === 0);
  const play = await ev(() => [...document.querySelectorAll('#view .abu .abn b')].map(b => b.textContent).join()); ok('Play has them once', play === 'Smite evil,Lay on hands,Divine bond,Dawn Step,Boots of Speed,Long Ritual', play);
  for (const e of errors) console.log('FAIL', e); console.log(`${n} checks, ${errors.length} failed`); await browser.close(); process.exit(errors.length ? 1 : 0);
})();
