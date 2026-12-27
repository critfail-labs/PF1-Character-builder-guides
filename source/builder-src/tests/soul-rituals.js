// Ritual paths and soul jars (headless Chrome via Playwright). Usage: node soul-rituals.js "<page.html>" [screenshot dir]
// Prices, the card with real clicks and keys, jars taken away and back, the sheet and Play, saving, broken and older saves, class change.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1100 } }), shots = process.argv[3];
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = [], ok = (n, c, more = '') => { out.push(c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : more); }, ev = (f, a) => page.evaluate(f, a);
  const is = (n, got, want) => ok(n, JSON.stringify(got) === JSON.stringify(want), `got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`);
  const shot = async n => { if (shots) await (await page.$('.rituals')).screenshot({ path: path.join(shots, n + '.png') }); };
  const slot = (j, i) => `[data-ritsel="slot"][data-i="${j}"][data-n="${i}"]`, sq = (i, n) => `[data-rit="level"][data-i="${i}"][data-n="${n}"]`, jars = n => `[data-rit="jars"][data-n="${n}"]`, text = i => page.locator('.ritout').nth(i).innerText();

  await ev(() => { hideStartBar(); C = blankFor('Paladin'); C.name = 'Vessa'; C.level = 6; ensureLevels(); PREFS.mode = 'build'; tab = 'homebrew'; render(); });
  ok('Gambit off: nothing', await ev(() => ritualCard() === '' && sheetRituals() === ''));
  await ev(() => { C.gambit = true; hbToggle('soul-wild', true); tab = 'soulkind'; render(); });
  is('prices of the ten rituals', await ev(() => Array.from({ length: 10 }, (_, i) => ritualNext({ kind: 'soul-fire', level: i }).cost)), [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
  is('every third is major', await ev(() => Array.from({ length: 10 }, (_, i) => i + 1).filter(n => ritualNext({ kind: '', level: n - 1 }).major)), [3, 6, 9]);
  ok('the starting soul is named', /Starting soul: Wild soul/.test(await page.innerText('.rituals'))); is('one jar of four to start', await page.locator('.souljar select').count(), 4);
  is('all thirteen kinds, another kind and empty in a slot', await page.locator(slot(0, 0) + ' option').count(), 15);

  // ----- keyboard: more than one letter -----
  await page.focus('[data-ritsel="path"][data-i="0"]'); await page.keyboard.type('fi'); is('path 1 typed', await ev(() => C.souls.paths[0].kind), 'soul-fire');
  ok('not twice the same path', await ev(() => document.querySelector('[data-ritsel="path"][data-i="1"] option[value="soul-fire"]').disabled));
  ok('first ritual', /ritual 1 costs 3 souls, at least 2 Fire, the last one of any kind/.test(await text(0)) && /Still to find: 3 souls, 2 of them Fire/.test(await text(0)), await text(0));
  await page.focus(slot(0, 0)); for (const t of ['fi', 'lif', 'fi']) { await page.keyboard.type(t); await page.keyboard.press('Tab'); }
  is('three slots by keyboard', await ev(() => C.souls.slots[0]), ['soul-fire', 'soul-life', 'soul-fire', '']); ok('enough for the first', /Enough souls stored/.test(await text(0)), await text(0));
  is('focus on the fourth slot', await ev(() => document.activeElement.dataset.n), '3');
  ok('saved without a render', await ev(() => Object.values(localStorage).some(v => v.includes('"soul-life"'))));

  // ----- squares -----
  await page.click(sq(0, 2)); is('level 2', await ev(() => C.souls.paths[0].level), 2); ok('focus stays on the square', await ev(() => document.activeElement.dataset.n === '2'));
  ok('the third is major, 5 souls, more than a jar', /ritual 3 MAJOR costs 5 souls, best with all 5 Fire/.test(await text(0)) && /5 souls take 2 jars/.test(await text(0)), await text(0));
  await page.click(sq(0, 2)); is('again: back to 1', await ev(() => C.souls.paths[0].level), 1); await page.click(sq(0, 2));
  await page.click(jars(3)); is('three jars, twelve slots', [await ev(() => C.souls.jars), await page.locator('.souljar select').count()], [3, 12]);
  await page.selectOption(slot(1, 0), 'soul-venom'); await page.selectOption(slot(2, 0), 'other');
  ok('enough, not all Fire', /Enough souls stored, but only 2 Fire: 3 more/.test(await text(0)), await text(0));
  await page.selectOption('[data-ritsel="path"][data-i="1"]', 'soul-venom'); ok('path 2 has its own price', /ritual 1 costs 3 souls/.test(await text(1)) && /Still to find: 1 Venom soul/.test(await text(1)), await text(1)); await shot('card');
  await page.click(jars(1)); ok('one jar: the others are kept but do not count', await ev(() => soulsStored().length === 3 && soulsAside() === 2) && /2 souls in jars you took away are kept/.test(await page.innerText('.rituals')));
  await page.click(jars(1)); is('never less than one', await ev(() => C.souls.jars), 1); await page.click(jars(5)); is('back again, five at most', [await ev(() => soulsStored().length), await page.locator('.souljar').count(), await page.locator('[data-rit="jars"]').count()], [5, 5, 5]);
  await page.click('[data-rit="empty"][data-i="0"]'); is('emptied', await ev(() => soulsStored()), ['soul-venom', 'other']);
  await page.click(sq(1, 10)); ok('ten: done', /All 10 rituals done/.test(await text(1)));

  // ----- sheet, Play -----
  await ev(() => setSheet(true)); const sheet = await page.innerText('#sheet'); ok('on the sheet', /Fire path: level 2 of 10; next: ritual 3 \(major\), 5 souls/.test(sheet) && /5 soul jars: 1 Another kind, 1 Venom \(2 of 20 slots\)/.test(sheet), (/Fire path[^]*?slots\)/.exec(sheet) || [''])[0]);
  await ev(() => { setSheet(false); PREFS.mode = 'play'; render(); }); await page.selectOption('#view ' + slot(0, 1), 'soul-clay'); is('a soul put in while playing', await ev(() => C.souls.slots[0][1]), 'soul-clay');

  // ----- saves -----
  ok('save and open', await ev(() => JSON.stringify(fromSaved(JSON.parse(JSON.stringify(C))).souls) === JSON.stringify(C.souls)));
  is('an older save starts with one jar', await ev(() => { const j = JSON.parse(JSON.stringify(C)); delete j.souls; const s = fromSaved(j).souls; return [s.jars, s.paths.length, s.slots.flat().length]; }), [1, 2, 20]);
  is('a broken one is cleaned', await ev(() => { const s = cleanSouls({ paths: [{ kind: '"><img src=x>', level: 99 }, null, 4], jars: 'x', slots: [['soul-fire', {}, 5, '<b>'], 7] }); return [s.paths, s.jars, s.slots[0], s.slots.length]; }), [[{ kind: '', level: 10 }, { kind: '', level: 0 }], 1, ['soul-fire', '', '', ''], 5]);
  ok('a kind this page lacks stays', await ev(() => { PREFS.mode = 'build'; tab = 'soulkind'; C.souls.slots[0][3] = 'soul-new'; render(); const el = document.querySelector('[data-ritsel="slot"][data-i="0"][data-n="3"]'); return el.value === 'soul-new' && el.selectedOptions[0].textContent === 'Unknown kind'; }));
  ok('a class change keeps them', await ev(() => { const was = JSON.stringify(C.souls); switchClass('Bard'); return JSON.stringify(C.souls) === was; }));
  await page.setViewportSize({ width: 380, height: 800 }); await ev(() => render()); ok('fits on a phone', await ev(() => { const c = document.querySelector('.rituals'); return c.scrollWidth <= c.clientWidth + 1 && document.documentElement.scrollWidth <= innerWidth + 1; })); await shot('phone');
  ok('clear the tab', await ev(() => { document.querySelector('[data-act="clearTab"]').click(); return C.souls.jars === 1 && !soulsStored().length && !C.souls.paths[0].kind; }));
  ok('no page errors', !errors.length, errors.join('\n')); console.log(`${out.filter(Boolean).length}/${out.length} checks passed`); await browser.close(); process.exit(out.every(Boolean) ? 0 : 1);
})();
