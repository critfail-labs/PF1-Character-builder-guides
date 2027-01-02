// Character profiles of the Gambit table (headless Chrome via Playwright). Usage: node character-profiles.js "<page.html>" [screenshot dir]
// The menu under the Gambit switch, what a profile gives (powers, homebrew of its own, picks), saved characters that get what a newer
// builder adds, changes and take-backs, new builds for the same character, and where a power without uses per day shows up.
// The profiles used here are made up; the ones in the page are only opened.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), shots = process.argv[3], errors = [];
  page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const ready = () => page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button') && PSTYLE.counted).then(() => require('./open-folds.js')(page));
  await page.goto('file://' + path.resolve(process.argv[2])); await ready();
  const out = [], ok = (n, c, more = '') => { out.push(!!c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : more); }, ev = (f, a) => page.evaluate(f, a), shot = async n => { if (shots) await page.screenshot({ path: path.join(shots, n + '.png') }); };
  const start = more => ev(more => { hideStartBar(); C = blankFor('Paladin'); Object.assign(C, { level: 6 }, more); ensureLevels(); PREFS.mode = 'build'; tab = 'start'; render(); }, more || {});
  const names = () => ev(() => C.powers.map(p => p.n).join()), rule = () => page.waitForTimeout(50).then(() => page.textContent('#rule'));

  // ----- the profiles in the page -----
  const real = await ev(() => profileList().map(p => p.id));
  if (real.length) {
    ok('ids are fine and used once', new Set(real).size === real.length && await ev(() => profileList().every(p => safeId(p.id) && p.name && [...p.powers, ...p.entries].every(x => safeId(x.id)) && p.powers.every(x => { const c = cleanPower(x); return c && c.id === x.id && c.bonuses.length === (x.bonuses || []).length; }))));
    await start(); ok('without Gambit: no menu', !await page.locator('#profilePick').count()); await page.click('#campaign [data-p="gambit"]');
    ok('with Gambit: one line for each', await page.locator('#profilePick option').count() === real.length + 1);
    for (const id of real) { await start({ gambit: true }); await page.selectOption('#profilePick', id); ok(id + ' has all of it', await ev(() => C.name === profileOf().name && profileItems(profileOf()).every(x => x.has()) && profileItems(profileOf()).length === profileOf().powers.length + profileIds(profileOf()).length)); if (!await ev(() => C.powers.length)) continue; await shot('start-' + id);
      ok(id + ': every power is under Spell-Like on Roll20, once', await ev(() => { const l = Object.entries(r20OfficialAttrs(R)).filter(([k]) => /^repeating_spell-like_.*_spellname$/.test(k)).map(([, v]) => v); return C.powers.every(p => l.filter(n => n.startsWith(r20Clean(p.n))).length === 1); }));
      await ev(() => { tab = 'soulkind'; render(); }); await shot('soulkind-' + id); await ev(() => setSheet(true)); await page.locator('#sheet .abuses').scrollIntoViewIfNeeded(); await shot('sheet-' + id); await ev(() => setSheet(false)); }
  }

  // ----- made-up profiles -----
  const put = list => ev(list => { const el = document.getElementById('homebrew'), j = JSON.parse(el.textContent); j.characters = { schema: PROFILES_SCHEMA, characters: list }; el.textContent = JSON.stringify(j); hbRefresh(); }, list);
  const veil = { id: 'a-veil', n: 'Ember Veil', text: 'Fire bends.', at: 1, bonuses: [{ t: 'ac', v: 2, type: 'luck' }] }, boon = { id: 'a-tides', type: 'boon', n: 'Boon of Tides', text: 'Wet.', effects: 'init +3' };
  const A = { id: 'ann', name: 'Ann', powers: [veil], entries: [boon], picks: { 'soul-fire': { on: true } }, removed: [] }, B = { id: 'bo', name: 'Bo', powers: [], entries: [], picks: {}, removed: [] };
  await put([A, B]); await start({ gambit: true }); const ac = await ev(() => R.ac.total), init = await ev(() => R.init.total);
  ok("Ann's boon is hidden from others", await ev(() => !hbVisible().some(e => e.id === 'a-tides')));
  await page.selectOption('#profilePick', 'ann');
  ok('power, boon and soul kind', await ev(() => [R.ac.total, R.init.total, soulHeld().id, C.name].join()) === `${ac + 2},${init + 3},soul-fire,Ann`, await ev(() => [R.ac.total, R.init.total, C.name].join()));
  ok('says what came', /New:.*Ember Veil.*Boon of Tides/.test(await rule())); ok('the focus stays on the menu', await ev(() => document.activeElement.id === 'profilePick'));
  await page.selectOption('#profilePick', 'bo'); ok('another one: all of it goes', await ev(() => [C.powers.length, R.init.total, !!soulHeld(), C.name].join()) === `0,${init},false,Bo`);
  await page.click('#bUndo'); ok('undo', await names() === 'Ember Veil' && await ev(() => C.profile.id) === 'ann');

  // ----- a saved character and a newer builder -----
  await ev(() => { powerSave({ id: 'own', n: 'My own', text: 'x' }); powerSave({ id: 'typed', n: 'dawn step ', text: 'typed by hand', uses: 2 }); C.used['cp:typed'] = 1; hbToggle('a-tides', false); render(); }); const saved = await ev(() => exportText());
  await put([{ ...A, powers: [{ ...veil, at: 2, bonuses: [{ t: 'ac', v: 3, type: 'luck' }] }, { id: 'a-dawn', n: 'Dawn Step', text: 'Up.', uses: 3, at: 1 }] }, B]);
  await start({ gambit: true }); await ev(j => openCharJson(JSON.parse(j), 'Ann.json'), saved);
  ok('opened: the new power is there, their own stays, one typed by hand makes room', (await names()).split(',').sort().join() === 'Dawn Step,Ember Veil,My own', await names());
  ok('its uses of today stay', await ev(() => C.used['cp:a-dawn']) === 1); ok('the changed one follows', await ev(() => R.ac.total) === ac + 3); ok('what the player took off stays off', await ev(() => R.init.total) === init);
  { const t = await rule(); ok('says new and changed', /New: Dawn Step/.test(t) && /Changed: Ember Veil/.test(t), t); } await shot('news'); ok('one note at a time', await page.locator('#rule .profnews').count() === 1);
  ok('and offers to put it back', /Taken off: Boon of Tides/.test(await page.textContent('.profile'))); await page.click('[data-prof="back"]'); ok('put back', await ev(() => R.init.total) === init + 3);
  const again = await ev(() => { const was = JSON.stringify(C); render(); render(); return was === JSON.stringify(C); }); ok('nothing happens twice', again);
  await ev(() => save()); // the character this browser kept, opened at start: an older page doesn't undo what a newer one gave
  const newer = await ev(() => exportText()); await put([A, B]); await ev(j => openCharJson(JSON.parse(j), 'x'), newer); ok('an older builder leaves the newer things', await ev(() => C.powers.length === 3 && R.ac.total) === ac + 3);
  await put([{ ...A, powers: [], removed: ['a-veil'] }, B]); await ev(() => render()); ok('taken back by the GM: gone', !/Ember/.test(await names()) && /No longer yours: Ember Veil/.test(await rule()));
  await put([B]); await ev(() => render()); ok('a profile this builder lacks: nothing is lost', await ev(() => C.profile.id === 'ann' && C.powers.length) === 2 && /doesn't have/.test(await page.textContent('.profile')));

  // ----- the start of the page with a kept character, with something new since -----
  if (real.length) { const some = await ev(() => { const el = JSON.parse(document.getElementById('homebrew').textContent); return el; }) && await (async () => { await page.reload(); await ready(); return ev(() => (profileList().find(p => p.powers.length) || {}).id); })();
    if (some) { await start({ gambit: true, name: 'Kept', profile: { id: some, got: {} } }); await ev(() => { C.powers = []; C.profile.got = {}; localStorage.setItem(STORE, JSON.stringify(C)); SAVING = false; }); await page.reload(); await ready(); ok('kept by the browser: up to date at the start', await ev(id => C.name === 'Kept' && C.profile.id === id && C.powers.length === profileOf().powers.length, some)); } }

  // ----- new builds and classes for the same character -----
  await put([A, B]); await start({ gambit: true, name: 'Ann' }); ok('a character of that name is asked', /Use Ann's profile/.test(await page.textContent('.profile'))); await page.click('[data-prof="take"]');
  const has = () => ev(() => C.powers.some(p => p.id === 'a-veil') && hbPicked().some(e => e.id === 'a-tides'));
  await ev(() => { switchClass('Bard'); render(); }); ok('class changed: still there', await has());
  await page.click('[data-act="new"]'); ok('new blank: there again', await has());
  await ev(() => { document.querySelector('#classBuilds [data-act="tpl"], #classBuilds [data-act="path"]').click(); }); ok('a build from a guide: there again', await has());
  ok('a sheet read from Roll20 is somebody else', await ev(() => { const c = keepHouseRules(blankFor('Bard'), C); return c.profile === null; }));
  await page.click('#campaign [data-p="gambit"]'); ok('Gambit off: no menu, nothing lost', !await page.locator('.profile').count() && await ev(() => C.powers.length) === 1); await page.click('#campaign [data-p="gambit"]'); ok('and on again', await has());

  // ----- every extra power in the Spell-Like lists -----
  const like = await ev(() => { powerSave({ id: 'p1', n: 'Plain', text: 'No limit.' }); powerSave({ id: 'p2', n: 'Daily', uses: 2 }); powerSave({ id: 'p3', n: 'Paid', cost: 1 }); render(); const A = r20OfficialAttrs(R); return Object.keys(A).filter(k => /^repeating_spell-like_.*_spellname$/.test(k)).map(k => `${A[k]}|${A[k.replace('spellname', 'spelldisplay')]}|${A[k.replace('spellname', 'spelldesc')]}`); });
  for (const [n, how] of [['Ember Veil', 'always on'], ['Plain', 'no daily limit'], ['Daily', 'Uses: 2/day'], ['Paid', '1 hero point']]) { const l = like.filter(x => x.startsWith(n)); ok(`${n}: once under Spell-Like on Roll20`, l.length === 1 && l[0].includes(how), JSON.stringify(like)); }
  ok('and on the sheet', await ev(() => { const h = sheetPage1(R); return ['Ember Veil', 'Plain', 'Daily', 'Paid'].every(n => h.includes(n)); }));

  // ----- saves from strangers, phone -----
  ok('a strange profile field is cleaned', await ev(() => { const j = JSON.parse(exportText()); j.profile = { id: '"><img>', got: 1 }; const a = fromSaved(j).profile; j.profile = { id: 'ann', got: { 'p:x': 'y', '<b>': 1, 'h:__proto__': 2 }, more: 1 }; const b = fromSaved(j).profile; delete j.profile; return a === null && JSON.stringify(b) === '{"id":"ann","got":{"p:x":1}}' && fromSaved(j).profile === null; }));
  await page.setViewportSize({ width: 390, height: 800 }); await ev(() => { tab = 'start'; render(); document.querySelector('.profile').scrollIntoView(); }); ok('fits a phone', await ev(() => document.documentElement.scrollWidth <= 391)); await shot('phone');
  ok('no page errors', !errors.length, errors.join('\n')); const bad = out.filter(c => !c).length; console.log(`${out.length - bad} of ${out.length} ok`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message.slice(0, 600)); process.exit(1); });
