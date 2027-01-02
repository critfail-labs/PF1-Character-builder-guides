// The Occult Focus spell of the day (src/69-occult-focus.js; headless Chrome via Playwright). Usage: node occult-focus.js "<page.html>" [screenshot dir]
// Which spells fit and at which level, when the card is there, the free casting and the slots, and where the spell shows up: sheet, Play, exports, Roll20 and back.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), shots = process.argv[3], errors = [];
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted);
  const out = [], ok = (n, c, more = '') => { out.push(!!c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : more); }, is = (n, a, b) => ok(n, JSON.stringify(a) === JSON.stringify(b), `${JSON.stringify(a)} instead of ${JSON.stringify(b)}`);
  const ev = (f, a) => page.evaluate(f, a), shot = async (n, sel) => { if (shots) await page.locator(sel).first().screenshot({ path: path.join(shots, n + '.png') }); };
  const fallow = (cls = 'Druid', level = 7, more = {}) => ev(([cls, level, more]) => { hideStartBar(); C = blankFor(cls); C.gambit = true; C.level = level; C.pointBuy.Wis = 18; C.pointBuy.Cha = 18; ensureLevels(); profileChoose('fallow');
    C.race.mode = 'standard'; C.race.std = 'Greater Shade'; C.race.points = Object.assign(newRacePoints(25), { traits: [{ n: 'Occult Focus' }] }); Object.assign(C, more); PREFS.mode = 'build'; tab = 'spells'; render(); }, [cls, level, more]);
  const type = async (t, enter = true) => { await page.fill('#pk-daySpell', t); if (enter) await page.press('#pk-daySpell', 'Enter'); }, card = () => page.textContent('#daySpell'), box = key => page.locator(`#daySpell [data-box="${key}"]`);

  // ----- levels -----
  const lv = n => ev(n => fairSpellLevel(spellNamed(n)), n);
  for (const [n, l] of [['Suggestion', 3], ['Hold Person', 2], ['Cure Moderate Wounds', 2], ['Entangle', 1], ['Haste', 3], ['Shield', 1], ['Detect Magic', 0], ['Fire Trap', 3]]) is(n, await lv(n), l); // Suggestion: bard 2, wizard 3; Hold Person: cleric 2, wizard 3
  is('only on other lists: the level it has there', await ev(() => ['Instant Enemy', "Hunter's Howl", 'Litany of Sloth'].map(n => spellNamed(n)).filter(Boolean).map(s => fairSpellLevel(s) === Math.round(Object.entries(s.lv).reduce((t, [, v]) => t + v, 0) / Object.keys(s.lv).length))), [true, true, true]);
  ok('no spell is cheaper than every full caster gets it', await ev(() => daySpellList().every(s => { const f = FULL_CASTERS.flat().map(c => s.lv[c]).filter(v => v != null); return !f.length || fairSpellLevel(s) >= Math.min(...f); })));
  ok('many to pick from, of every list', await ev(() => { const l = daySpellList(); return l.length > 800 && ['wizard', 'cleric', 'paladin', 'bard', 'psychic'].every(c => l.some(s => s.lv[c] != null)) && l.every(s => [1, 2].includes(fairSpellLevel(s))); }));

  // ----- when it is there -----
  await fallow(); ok('trait and boon: the card', await page.locator('#daySpell').count() === 1); ok('an open step', await ev(() => STEP_TODO.spells(R).some(t => /Occult Focus/.test(t.t) && !t.done)));
  await ev(() => { C.race.points.traits = []; render(); }); is('without the trait: none', await page.locator('#daySpell').count(), 0);
  await fallow(); await ev(() => { C.powers = C.powers.filter(p => !DAY_POWER.test(p.n)); C.profile = null; render(); }); is('without the boon: none', await page.locator('#daySpell').count(), 0);
  await fallow(); await ev(() => { C.gambit = false; render(); }); is('without Gambit: none', await page.locator('#daySpell').count(), 0);

  // ----- picking -----
  await fallow(); await type('Suggestion'); ok('a bard-cheap spell is refused, with the reason', /counts as 3rd level.*bard 2/.test(await card()) && !await ev(() => C.daySpell), await card());
  await page.fill('#pk-daySpell', 'Magic Missile'); ok('preview', /1st level.*wizard 1/s.test(await page.textContent('#pkp-daySpell'))); await shot('pick', '#daySpell');
  await page.press('#pk-daySpell', 'Enter'); is('picked from the wizard list', await ev(() => daySpell().sp.n), 'Magic Missile'); ok('no complaint about the druid list', await ev(() => offListIssues(R).length === 0));
  await type('Hold Person'); ok('another replaces it, with its DC', /Hold Person.*2nd level/.test(await card()) && (await card()).includes('DC ' + await ev(() => R.casterCalc[0].dcBase + 2)), await card()); ok('step done', await ev(() => STEP_TODO.spells(R).some(t => /Occult Focus/.test(t.t) && t.done)));

  // ----- casting -----
  const free = await ev(() => powerKey(dayPower())); is('one free casting', await box(free).count(), 1); await box(free).click(); is('used', await ev(k => C.used[k], free), 1); await box(free).click(); is('given back', await ev(k => C.used[k], free), 0);
  is('slots of its level and higher only', await ev(() => [...document.querySelectorAll('#daySpell .daylabel')].map(e => e.textContent)), ['Free casting', 'Meditation', '2nd', '3rd', '4th']);
  const slot = k => page.locator(`#daySpell [data-spslot="day"][data-k^="${k}#"]`); // a prepared caster's slots, each with its spell (69-spell-slots.js)
  is('all slots of the level', await slot('sp2').count(), await ev(() => R.spd[2].total)); await slot('sp2').first().click(); is('a slot is spent on it', await ev(() => [C.used['sp2#0'], C.used['sp2#0~']]), [1, await ev(() => C.daySpell + DAY_TAG)]); await shot('card', '#daySpell');

  // ----- elsewhere -----
  is('prepared spells stay as they are', await ev(() => JSON.stringify(C.prepared).includes('Hold Person')), false);
  await ev(() => setSheet(true)); const splev = '#sheet .spl[data-lv="2"]'; ok('on the sheet, 2nd level', /Hold Person \(Occult Focus\)/.test(await page.textContent(splev))); is('no extra slot box there', await ev(() => { const n = R.spd[2].total; return document.querySelectorAll('#sheet .spl[data-lv="2"] .box').length === n; }), true);
  ok('the daily row names it', /today: Hold Person, 2nd level, DC/.test(await page.textContent('#sheet .abuses'))); await shot('sheet', splev); await ev(() => setSheet(false));
  await ev(() => { PREFS.mode = 'play'; render(); }); ok('in Play', /Hold Person \(Occult Focus\)/.test(await page.textContent('#view'))); await ev(() => { PREFS.mode = 'build'; render(); });
  ok('one-page summary', await ev(() => /Hold Person \(Occult Focus\)/.test(onePageHtml(R))));
  ok('Roll20: under 2nd level and with the daily uses', await ev(() => { const A = r20OfficialAttrs(R), v = Object.entries(A); return v.some(([k, x]) => /^repeating_spell-2_.*_spellname$/.test(k) && x === 'Hold Person (Occult Focus)') && v.some(([, x]) => /today: Hold Person/.test(x)); }));
  ok('Foundry', await ev(() => foundryActorDoc(R).items.some(i => i.type === 'spell' && i.name === 'Hold Person (Occult Focus)')));
  is('saved and opened again', await ev(() => fromSaved(JSON.parse(exportText())).daySpell), 'Hold Person'); is('an odd save', await ev(() => fromSaved(Object.assign(JSON.parse(exportText()), { daySpell: { x: 1 } })).daySpell), ''); is('an older save', await ev(() => { const j = JSON.parse(exportText()); delete j.daySpell; return fromSaved(j).daySpell; }), '');
  is('back from a Roll20 row: the pick, not a prepared spell', await ev(() => { const n = JSON.stringify(C.prepared); C.daySpell = ''; r20TakeSpell({ sec: 'spell-2' }, 'Hold Person (Occult Focus)', () => '1'); return [C.daySpell, n === JSON.stringify(C.prepared)]; }), ['Hold Person', true]);
  await ev(() => { C.prepared = { 1: ['Entangle'] }; render(); }); await type('Entangle'); is('a prepared one can be cast from other slots too', await ev(() => bookWithBonus(R.casterCalc[0])[1]), ['Entangle', 'Entangle (Occult Focus)']); is('the prepared list itself is unchanged', await ev(() => C.prepared[1]), ['Entangle']);
  await page.click('#daySpell [data-act="daySpellOff"]'); is('taken out', await ev(() => [C.daySpell, bookWithBonus(R.casterCalc[0])[1]]), ['', ['Entangle']]);

  // ----- other characters -----
  await fallow('Sorcerer', 5, { spells: { 1: ['Shield'] }, daySpell: 'Shield' }); is('a known spell stands there once', await ev(() => (bookWithBonus(R.casterCalc[0])[1] || []).filter(n => /^Shield/.test(n))), ['Shield']); await type('Bless'); ok('spontaneous caster', await ev(() => bookWithBonus(R.casterCalc[0])[1].includes('Bless (Occult Focus)')));
  await fallow('Druid', 1); await type('Hold Person'); ok('no slots of that level yet', /no 2nd level slots yet/.test(await card())); is('not in the book yet', await ev(() => bookWithBonus(R.casterCalc[0])[2] || null), null);
  await fallow('Fighter', 5); ok('no caster: the tab and the free casting', await page.locator('#tabs [data-tab="spells"]').count() === 1 && await box(free).count() === 0); await type('Bless'); ok('with a note', await box(free).count() === 1 && /no spell slots/.test(await card()));
  await ev(() => { C.gestalt = true; C.cls = 'Druid'; C.cls2 = 'Wizard'; C.classLevels = Array(20).fill('Druid'); C.classLevels2 = Array(20).fill('Wizard'); C.pointBuy.Int = 16; ensureLevels(); render(); }); ok('two casters: both kinds of slots', await slot('sp1').count() > 0 && await slot('sp1_1').count() > 0, await card());
  await ev(() => { clearTab('spells'); render(); }); is('clearing the tab clears it', await ev(() => C.daySpell), '');
  await fallow(); await type('Hold Person'); await page.setViewportSize({ width: 360, height: 740 }); await ev(() => render()); ok('fits a phone', await ev(() => document.querySelector('#daySpell').scrollWidth <= document.querySelector('#daySpell').clientWidth + 1 && document.documentElement.scrollWidth <= 361)); await shot('phone', '#daySpell');
  ok('no errors', !errors.length, errors.join('\n')); console.log(`${out.filter(Boolean).length} of ${out.length} checks passed`); await browser.close(); process.exit(out.every(Boolean) ? 0 : 1);
})();
