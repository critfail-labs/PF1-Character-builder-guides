// Prepared spells slot by slot (src/69-spell-slots.js, 69-metamagic.js, 70-slots-view.js): one spell a slot, moving and swapping, metamagic with its slot
// level, casting the spell itself on the sheet and in Play, pearls, rods, spontaneous casting, domain and school slots, older saves, the phone.
// Usage: node tests/spell-slots.js <page> [screenshot prefix]. Prints FAIL lines and exits 1 on any failure.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), shots = process.argv[3], errors = [], fails = []; let n = 0;
  page.setDefaultTimeout(8000); page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const is = (label, a, b) => { n++; if (JSON.stringify(a) !== JSON.stringify(b)) fails.push(`${label}: ${JSON.stringify(a)} instead of ${JSON.stringify(b)}`); }, ok = (label, c, more = '') => { n++; if (!c) fails.push(`${label} ${more}`); };
  const ev = (f, a) => page.evaluate(f, a), list = s => ev(s => C.prepared[s] || [], s), used = () => ev(() => C.used);
  const make = (cls, level, more, mode = 'build') => ev(([cls, level, more, mode]) => { hideStartBar(); setSheet(false); C = blankFor(cls); C.level = level; for (const a of ['Wis', 'Int', 'Cha']) C.pointBuy[a] = 18; C.race.mode = 'standard'; C.race.std = 'Human'; C.race.stdChoice = keyAbil(cls); ensureLevels(); Object.assign(C, more); PREFS.mode = mode; document.body.classList.toggle('playing', mode === 'play'); tab = 'spells'; slotSaid(''); SLOT_UI.meta = ''; render(); }, [cls, level, more, mode]);
  const click = (what, key, more = '') => page.locator(`#view [data-spslot="${what}"][data-k="${key}"]${more}`).first().click();
  const META = { c1: 'Extend Spell', c3: 'Quicken Spell', c5: 'Heighten Spell', c7: 'Empower Spell' }, item = (...l) => l.map(i => ({ item: i, market: 1000, how: 'bought', effects: '' }));

  // ----- planning -----
  await make('Druid', 9, { feats: META, prepared: { 1: ['Entangle', 'Longstrider'], 2: ['Barkskin'], 3: ['Plant Growth'] } });
  is('a line for each slot', await page.locator('#view [data-sk^="sp1#"]').count(), await ev(() => R.spd[1].total));
  await click('again', 'sp1#0'); is('+1 prepares it once more', await list(1), ['Entangle', 'Longstrider', 'Entangle']);
  await click('clear', 'sp1#0'); is('× leaves the slot open', await list(1), ['', 'Longstrider', 'Entangle']);
  await click('aim', 'sp1#3'); await page.keyboard.type('Faerie Fire'); await page.keyboard.press('Enter'); is('the chosen open slot takes the next spell', await list(1), ['', 'Longstrider', 'Entangle', 'Faerie Fire']);
  await page.fill('#pk-sp1', 'Goodberry'); await page.press('#pk-sp1', 'Enter'); is('else the first open one', (await list(1))[0], 'Goodberry');
  await page.fill('#pk-sp2', 'extended entangle'); await page.press('#pk-sp2', 'Enter'); is('typed with its metamagic', await list(2), ['Barkskin', 'Entangle (extended)']);
  await page.fill('#pk-sp2', 'quickened entangle'); await page.press('#pk-sp2', 'Enter'); ok('too high for the level: says so', /5th-level slot/.test(await page.innerText('#pkp-sp2')), await page.innerText('#pkp-sp2')); is('and is not taken', (await list(2)).length, 2); await page.fill('#pk-sp2', '');
  // dragging, and the keys
  const drag = async (a, b) => { const h = page.locator(`[data-sdrag="${a}"]`); await h.scrollIntoViewIfNeeded(); const A = await h.boundingBox(); await page.mouse.move(A.x + 5, A.y + 8); await page.mouse.down(); await page.mouse.move(A.x + 30, A.y + 20); const B = await page.locator(`[data-sk="${b}"]`).boundingBox(); await page.mouse.move(B.x + 60, B.y + 8, { steps: 4 }); await page.mouse.up(); };
  await drag('sp1#0', 'sp1#1'); is('dragged: the two swap', (await list(1)).slice(0, 2), ['Longstrider', 'Goodberry']);
  await drag('sp1#1', 'sp2#2'); is('a lower spell in a higher slot', [(await list(1))[1], (await list(2))[2]], ['', 'Goodberry']);
  await drag('sp2#0', 'sp1#1'); is('a higher spell does not fit a lower slot', [(await list(1))[1], (await list(2))[0]], ['', 'Barkskin']); ok('and it says why', /Barkskin needs a 2nd-level slot/.test(await page.innerText('#view .slots + .bad')));
  await page.focus('[data-sdrag="sp1#0"]'); await page.keyboard.press('ArrowDown'); is('arrow key', (await list(1)).slice(0, 2), ['', 'Longstrider']); is('keeps the handle', await ev(() => document.activeElement.dataset.sdrag), 'sp1#1');
  // metamagic
  await make('Druid', 9, { feats: META, prepared: { 1: ['Entangle', 'Entangle'], 2: ['Barkskin'] } });
  await click('meta', 'sp1#0'); await page.click('[data-slotmeta][data-m="extended"]'); is('Extend: moves a level up', [await list(1), await list(2)], [['', 'Entangle'], ['Barkskin', 'Entangle (extended)']]);
  ok('says where it went', /moved here from 1st level/.test(await page.innerText('#view'))); await page.click('[data-slotmeta][data-m="extended"]'); is('taken off: back down', [await list(1), await list(2)], [['Entangle', 'Entangle'], ['Barkskin']]);
  await page.selectOption('[data-slotheight]', '2'); is('Heighten', await list(3), ['Entangle (heightened +2)']); is('its save DC goes up', await ev(() => slotDc(R.casterCalc[0], 'Entangle (heightened +2)', 3) - R.dcBase), 3); is('Extend leaves the DC', await ev(() => slotDc(R.casterCalc[0], 'Entangle (extended)', 2) - R.dcBase), 1);
  await ev(() => { C.prepared = { 1: ['Entangle'], 2: Array(R.spd[2].total).fill('Barkskin') }; render(); }); await ev(() => { SLOT_UI.meta = 'sp1#0'; render(); }); await page.click('[data-slotmeta][data-m="extended"]');
  ok('no room: asks which one goes', /2nd-level slots are full/.test(await page.innerText('.metafull'))); await page.click('.metafull [data-i="1"]'); is('and puts it there', [await list(1), (await list(2)).slice(0, 2)], [[], ['Barkskin', 'Entangle (extended)']]);
  is('two at once', await ev(() => slotNeed(R.casterCalc[0], 'Entangle (extended, empowered)').need), 4); ok('Extend on an instantaneous spell', /instantaneous/.test(await ev(() => metaMisfit(META_WORD.get('extended'), SPELL.get('fireball')))));
  is('Magical Lineage', await ev(() => { C.traits = [{ n: 'Magical Lineage', spell: 'Entangle', effect: '' }]; R = calc(); const o = ['Entangle (extended, empowered)', 'Entangle', 'Barkskin (extended)'].map(n => slotNeed(R.casterCalc[0], n).need); C.traits = []; return o; }), [3, 1, 3]);
  is('Spell Perfection', await ev(() => { C.feats.c9 = 'Spell Perfection (Entangle)'; R = calc(); return ['Entangle (quickened)', 'Entangle (quickened, extended)'].map(n => slotNeed(R.casterCalc[0], n).need); }), [1, 2]);
  is('the table agrees with the feats', await ev(() => { const W = { a: 1, one: 1, two: 2, three: 3, four: 4, five: 5 }; return D.feats.filter(f => (f.ft || []).includes('Metamagic')).filter(f => { const m = METAMAGIC.find(m => m.feat === f.n); if (!m) return !/^(Stylized)/.test(f.n); const t = String(f.text).replace(/\s+/g, ' '), x = /(\w+) (?:spell )?levels? higher/.exec(t); return x && f.n !== 'Heighten Spell' && (W[x[1]] || +x[1]) !== m.up; }).map(f => f.n); }), []);

  // ----- at the table -----
  const P = { feats: META, prepared: { 1: ['Entangle', 'Longstrider', 'Entangle'], 2: ['Barkskin'] }, gear: item('Pearl of Power (1st)', 'Pearl of Power (two spells)', 'Rod of Metamagic, Extend (lesser)') };
  await make('Druid', 9, P, 'play'); await click('cast', 'sp1#1'); is('casting marks that spell', await used(), { 'sp1#1': 1 }); ok('the log names it', await ev(() => PLAY.log[0].label) === 'Cast Longstrider');
  ok('struck out, still there', await page.locator('#view .suse.spent', { hasText: 'Longstrider' }).count() === 1); await page.screenshot({ path: (shots || '/tmp/slots') + '-play.png', fullPage: true });
  await click('recall', 'sp1#1', '[data-p="it:pearl of power (1st)"]'); is('the pearl brings it back', await used(), { 'it:pearl of power (1st)': 1 });
  await ev(() => { C.used = {}; render(); }); await click('cast', 'sp1#0'); await click('cast', 'sp1#1'); await click('cast', 'sp2#0'); await click('recall', 'sp2#0', '[data-p="it:pearl of power (two spells)"]');
  is('pearl for two: one more of another level', await ev(() => recallers(R).find(p => p.two).slots.map(x => x.key)), ['sp1#0', 'sp1#1']); await click('recall', 'sp1#1', '[data-p="it:pearl of power (two spells)"]'); is('then it is used up', [await ev(() => recallers(R).find(p => p.two).slots.length), Object.keys(await used()).sort()], [0, ['it:pearl of power (two spells)', 'sp1#0']]);
  await ev(() => { C.used = {}; render(); }); await page.selectOption('#view [data-slotmore="sp1#0"]', { label: "Summon Nature's Ally I" }); is('lost for another spell', (await used())['sp1#0~'], "Summon Nature's Ally I"); is('a pearl does not bring that back', await ev(() => recallers(R)[0].slots.length), 0);
  await page.selectOption('#view [data-slotmore="sp1#1"]', 'rod:it:rod of metamagic, extend (lesser)'); is('with a rod: its use too', (await used())['it:rod of metamagic, extend (lesser)'], 1); await click('cast', 'sp1#1'); is('given back with it', +(await used())['it:rod of metamagic, extend (lesser)'] || 0, 0);
  await page.click('#view [data-act="rest"]'); is('New day', await used(), {});
  await ev(() => { PREFS.mode = 'build'; document.body.classList.remove('playing'); setSheet(true); }); await page.click('#sheet [data-spslot="cast"][data-k="sp1#2"]'); is('on the sheet too', await used(), { 'sp1#2': 1 }); if (shots) await page.locator('#sheet .spl').nth(1).screenshot({ path: shots + '-sheet.png' });
  await ev(() => { const a = { s: 1, i: 2 }, b = { s: 1, i: 1 }; moveSlot(R.casterCalc[0], a, b); }); is('the mark moves with the spell', await used(), { 'sp1#1': 1 });

  // ----- other casters, older saves -----
  is('an older count becomes marks', await ev(() => { C = fromSaved(Object.assign(blankFor('Druid'), { level: 5, rev: 61, prepared: { 1: ['Entangle', 'Longstrider'] }, used: { sp1: 2, ws: 1 } })); ensureLevels(); render(); return [C.used, C.prepared[1]]; }), [{ ws: 1, 'sp1#0': 1, 'sp1#1': 1 }, ['Entangle', 'Longstrider']]);
  await make('Cleric', 5, { domains: ['Sun', 'Fire'], prepared: { 1: ['Bless'] }, channel: 'positive' }); ok('a domain slot to choose for', await page.locator('[data-slotown="sp1#d0"] option').count() === 2); await page.selectOption('[data-slotown="sp1#d0"]', { index: 1 }); ok('kept', await ev(() => slotsOf(R.casterCalc[0], 1).pop().n === C.ownSlots['sp1#d0'] && !!C.ownSlots['sp1#d0']));
  is('a cleric loses it for a cure', await ev(() => loseFor(R.casterCalc[0], 2).map(x => x.n)), ['Cure Moderate Wounds', 'Cure Light Wounds']);
  await make('Wizard', 5, { school: 'Evocation School', prepared: { 1: ['Shield', 'Magic Missile', 'Sleep'] } }); is('the school slot is the one with such a spell', await ev(() => slotsOf(R.casterCalc[0], 1).findIndex(x => x.school)), 1);
  await make('Sorcerer', 6, { spells: { 1: ['Shield', 'Sleep'] } }, 'play'); ok('spontaneous: a pool, as before', await page.locator('#view [data-box="sp1"]').count() > 3 && !await page.locator('#view [data-spslot="cast"]').count());
  is('every prepared class draws and fills', await ev(() => { const bad = []; for (const cls of CLASSES) for (const lv of [1, 7, 20]) { C = blankFor(cls); C.level = lv; C.pointBuy.Wis = C.pointBuy.Int = C.pointBuy.Cha = 18; ensureLevels(); try { R = calc(); quickSpells(); R = calc(); for (const K of preparedCasters(R)) for (const s of slotLevels(K)) { const l = slotsOf(K, s); if (scoreAllows(K, s) && l.some(x => x.i >= 0 && (x.over || !x.n))) bad.push(`${cls} ${lv}: level ${s}`); } tab = 'spells'; const t = VIEWS.spells(R) + sheetPage3(R) + VIEWS.play(R) + onePageHtml(R); if (/undefined|NaN|\[object/.test(t.replace(/<[^>]*>/g, ' '))) bad.push(cls + ' undefined'); } catch (e) { bad.push(cls + lv + ' ' + e.message); } } return bad; }), []);

  // ----- the phone -----
  await page.setViewportSize({ width: 360, height: 740 }); await make('Druid', 9, { ...P, prepared: { 1: ['Entangle', "Aspect of the Falcon"], 3: ['Thorny Entanglement'] } }); await ev(() => { SLOT_UI.meta = 'sp1#0'; render(); }); is('no sideways scrolling', await ev(() => document.documentElement.scrollWidth <= 360), true); if (shots) await page.locator('#view .splevels').screenshot({ path: shots + '-phone.png' });
  await make('Druid', 9, P, 'play'); is('nor in Play', await ev(() => document.documentElement.scrollWidth <= 360), true); if (shots) await page.locator('#view .pluses').screenshot({ path: shots + '-phone-play.png' });

  ok('no errors', !errors.length, errors.slice(0, 3).join(' | ')); fails.forEach(f => console.log('FAIL', f)); console.log(`spell-slots: ${n - fails.length}/${n}`); await browser.close(); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message.slice(0, 600)); process.exit(1); });
