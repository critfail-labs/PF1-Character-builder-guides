// Sigils of the Gambit (headless Chrome via Playwright). Usage: node sigils.js "<page.html>" [screenshot dir]
// Cloak, belts and headbands on top of other items; sigils on weapons and armor: adding, moving, swapping, taking off, gold, attacks; Gambit off changes nothing.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), errors = [], res = [];
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }); page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const ok = (name, cond, more = '') => res.push([cond ? 'ok  ' : 'FAIL', name, cond ? '' : more]);
  res.push(...await page.evaluate(() => {
    const out = [], ok = (n, c, more = '') => out.push([c ? 'ok  ' : 'FAIL', n, c ? '' : typeof more === 'string' ? more : JSON.stringify(more)]);
    window.wear = (item, o) => { const g = { item: '', market: 0, how: 'bought', effects: '', note: '' }; C.gear.push(g); renameGear(g, item); return Object.assign(g, o); };
    window.fresh = (gambit = true) => { C = blankFor('Fighter'); C.level = 9; C.gambit = gambit; ensureLevels(); KT.open = false; SLV.pin = ''; tab = 'gear'; render(); };
    const cell = k => slotFill().cells.find(c => c.k === k), num = () => { R = calc(); return { fort: R.save.fort.total, str: R.abil.Str.total, ac: R.ac.total, paid: R.wealth.paid, market: R.wealth.market }; }, atk = i => R.attacks[i].its[0] + ' ' + R.attacks[i].dmg, hit = w => C.attacks.push({ weapon: w, ...rowAbils(), hand: 'one', enh: '' });
    // on top of worn items
    fresh(); const a = num(); wear('Cloak of Elvenkind'); wear('Cloak of Resistance +2'); render(); const b = num();
    ok('both count, one slot, not red', b.fort === a.fort + 2 && cell('shoulders').has.length === 2 && !slotOver(cell('shoulders')) && !document.querySelector('.slotcell.over'));
    ok('it says what it is on', sigilHost(C.gear[1]) === 'Cloak of Elvenkind' && /Elvenkind \+ sigil/.test(document.querySelector('[data-slot=shoulders]').innerText), document.querySelector('[data-slot=shoulders]').innerText);
    ok('the slot is full', slotTakes(cell('shoulders')) === ''); const x = wear('Cloak of Resistance +1'); ok('two sigils in a slot are marked', slotOver(cell('shoulders'))); C.gear.splice(C.gear.indexOf(x), 1);
    wear('Cloak of the Bat'); ok('two cloaks are marked', slotOver(cell('shoulders'))); C.gear.pop();
    wear('Belt of Giant Strength +2'); ok('a belt sigil alone leaves room for a belt', slotTakes(cell('belt')) === 'item' && !/Giant Strength/.test(slotOffers('belt', 'item')) && /Giant Strength/.test(slotOffers('belt', 'sigil')) && !/Monkey/.test(slotOffers('belt', 'sigil')));
    wear('Monkey Belt'); ok('and takes it', !slotOver(cell('belt'))); ok('every grade is known', ['Belt of Incredible Dexterity +4', 'Belt of Mighty Constitution +6', 'Belt of Physical Might +2 (Str, Con)', 'Belt of Physical Perfection +2', 'Headband of Alluring Charisma +2', 'Headband of Inspired Wisdom +2', 'Headband of Vast Intelligence +2', 'Headband of Mental Prowess +2 (Int, Wis)', 'Headband of Mental Superiority +6'].every(item => isSigil({ item })) && !isSigil({ item: 'Cloak of the Bat' }));
    ok('a sigil put away does not count', (() => { C.gear[1].off = true; const n = num().fort; delete C.gear[1].off; return n === a.fort; })());
    num(); { const z = gearChanges().items; ok('the breakdown names both', z.some(o => /Resistance/.test(o.x.n) && o.diff.some(d => d.k === 'save.fort' && d.d === 2)) && z.some(o => /Elvenkind/.test(o.x.n)), z.map(o => [o.x.n, o.diff.map(d => [d.k, d.d])])); }
    sigilOnSlot(C.gear[0], 'Cloak of Resistance +4'); ok('another grade in its place', num().fort === a.fort + 4 && C.gear.filter(isSigil).length === 2 && C.gear[1].market === 16000, C.gear); sigilOnSlot(C.gear[0], ''); ok('none, with an Undo', num().fort === a.fort && !!GL.gone); GL.gone = null;
    // Gambit off: as before
    fresh(false); wear('Cloak of Elvenkind'); wear('Cloak of Resistance +2'); const l = wear('+1 keen longsword'); render(); ok('without the Gambit nothing changes', slotOver(cell('shoulders')) && !isSigil(C.gear[1]) && wornSlot(C.gear[1]) === 'shoulders' && slotTakes(cell('shoulders')) === '' && sigilMenu(l, 2) === ''); C.gambit = true; ok('the same row with it', !slotOver(cell('shoulders')));
    // weapons
    fresh(); const L = wear('+1 keen longsword', { market: 8315 }), S1 = wear('Masterwork scimitar', { market: 315 }), P = wear('Dagger'), M = wear('Masterwork light mace'), W = wear('Masterwork leather'); hit('+1 keen longsword'); hit('Masterwork scimitar'); render(); let n = num();
    ok('prices to start with', L.market === 8315 && S1.market === 315, [L.market, S1.market]); ok('only what fits: not masterwork, wrong kind, keen on a mace', /not masterwork/.test(sigilTargets(L, sigilSet(L)).match(/<option[^>]*>[^<]*Dagger[^<]*/i)[0]) && /disabled/.test(sigilTargets(L, sigilSet(L)).match(/<option[^>]*>[^<]*mace[^<]*/i)[0]) && !/leather/i.test(sigilTargets(L, sigilSet(L))), sigilTargets(L, sigilSet(L)));
    moveSigils(L, S1); let m = num(); ok('moved: names', L.item === 'masterwork longsword' && S1.item === '+1 keen scimitar', [L.item, S1.item]); ok('the gold stays', m.paid === n.paid && m.market === n.market, [n, m]); ok('the attacks follow', C.attacks[0].weapon === L.item && C.attacks[1].weapon === S1.item && R.attacks[1].dmg.endsWith('+2') && /15-20/.test(R.attacks[1].crit), [C.attacks, R.attacks[1].dmg, R.attacks[1].crit]);
    moveSigils(S1, null); const loose = C.gear[C.gear.length - 1]; m = num(); ok('taken off', loose.item === 'Weapon sigils (+1 keen)' && loose.market === 8000 && loose.how === 'bought' && m.paid === n.paid && gearGroup(loose) === 'magic', loose);
    setSigils(L, { mode: 'weapon', enh: 2, abil: [] }); ok('+2 on the other', L.item === '+2 longsword' && L.market === 8315, L); n = num(); moveSigils(loose, L); m = num(); ok('loose ones swap', L.item === '+1 keen longsword' && /^Weapon sigils \(\+2\)$/.test(C.gear[C.gear.length - 1].item) && n.paid === m.paid, C.gear); moveSigils(C.gear[C.gear.length - 1], S1); ok('put on, the loose row is gone', S1.item === '+2 scimitar' && !C.gear.some(looseSigils)); n = num(); moveSigils(L, S1); m = num(); ok('two weapons swap', S1.item === '+1 keen scimitar' && L.item === '+2 longsword' && n.paid === m.paid && n.market === m.market);
    // how it was paid
    fresh(); const F = wear('+2 longsword', { how: 'found' }), B = wear('Masterwork battleaxe'); n = num(); moveSigils(F, B); m = num(); ok('found sigils stay free', m.paid === n.paid && B.item === '+2 battleaxe' && F.how === 'found', [n, m, B]); moveSigils(B, F); m = num(); ok('and back; a row without a price passes none on', m.paid === n.paid && m.market === n.market, [n, m]);
    fresh(); MK.mode = 'weapon'; Object.assign(MK, { base: 'Longsword', enh: 1, mw: true, abil: ['Flaming'], mat: '', editing: null }); mkAdd(true); const K = C.gear[0]; K.how = 'crafted'; const K2 = wear('Masterwork dagger'); n = num(); moveSigils(K, K2); m = num(); ok('crafted for half stays half', Math.abs(m.paid - n.paid) < 0.01 && K.made.enh === 0 && !K.made.abil.length, [n, m, C.gear]); moveSigils(K2, K); ok('back in the recipe', K.made.enh === 1 && K.made.abil[0] === 'Flaming' && Math.abs(num().paid - n.paid) < 0.01, [K, num(), n]);
    // armor
    fresh(); const H = wear('+2 breastplate'), J = wear('Masterwork leather', { off: true }), ac = num().ac; moveSigils(H, J); ok('armor: the AC goes down by 2', num().ac === ac - 2 && H.effects === gearEffectGuess('masterwork breastplate') && J.effects === gearEffectGuess('+2 leather'), [ac, num().ac, H, J]);
    const Y = wear('+1 breastplate', { effects: 'AC armor +9; maxdex =4' }); setSigils(Y, { mode: 'armor', enh: 3, abil: [] }); ok('typed effects keep, with the plus', Y.effects === 'AC armor +11; maxdex =4', Y.effects);
    fresh(); const V = wear('+1 heavy steel shield', { market: 1170 }), I = wear('+1 cold iron longsword', { market: 4330 }); moveSigils(V, null); ok('shield sigils keep their price', C.gear[2].item === 'Shield sigils (+1)' && C.gear[2].market === 1000 && V.market === 170, C.gear);
    moveSigils(I, null); ok('cold iron is still masterwork without them', I.item === 'masterwork cold iron longsword' && sigilReady(sigilArms(I)), I);
    // odd names
    fresh(); const Q = wear('+1 composite longbow (+2 Str)'), was = Q.market; setSigils(Q, { mode: 'weapon', enh: 2, abil: [] }); ok('the rest of the name stays', /^\+2 composite longbow \(\+2 str\)$/i.test(Q.item) && Q.market === was + 6000, Q);
    const D2 = wear('+1 dagger ×2'); D2.market = 2 * 2302; setSigils(D2, { mode: 'weapon', enh: 2, abil: [] }); ok('two of them', D2.item === '+2 dagger ×2' && D2.market === 2 * 8302, D2);
    // a shield's sigils have their price; special materials stay masterwork when theirs come off
    const same = (label, got, want) => ok(label, JSON.stringify(got) === JSON.stringify(want), got);
    const back = (item, market = 0) => { fresh(); const g = wear(item, { market }), was = num().paid; moveSigils(g, null); return [g.item, C.gear[C.gear.length - 1].market, num().paid === was]; };
    same('sigils of a shield', back('+1 heavy steel shield', 1170), ['masterwork heavy steel shield', 1000, true]);
    same('off a cold iron sword', back('+2 cold iron longsword')[0], 'masterwork cold iron longsword');
    same('off darkwood', /masterwork|darkwood/.test(back('+1 darkwood longbow')[0]), true);
    const N = wear(D.items.find(x => x.kind === 'artifact' && x.gp == null && /^(weapons|armor)/.test(x.g)&& gearKind({ item: x.n, effects: '' }) !== 'pack')?.n || 'Axe of the Dwarvish Lords'); ok('an artifact takes none', !sigilSet(N) && !/data-sig=/.test(sigilMenu(N, 0)), [N, sigilMenu(N, 0)]); ok('a potion has no menu', sigilMenu(wear('Potion of Fly'), 0) === '');
    fresh(); wear('Cloak of Elvenkind', { market: 2500 }); ok('quick fill still adds the resistance cloak', missingBasics().some(x => /^Cloak of Resistance/.test(x.n)));
    fresh(); wear('Cloak of Elvenkind'); wear('Longsword'); hit('Longsword'); render(); return out;
  }));
  // by hand
  const open = re => page.locator('.invname', { hasText: re }).first().click();
  await open(/Cloak of Elvenkind/); await page.locator('[data-sig=slot]').selectOption('Cloak of Resistance +3'); ok('one choice puts a sigil on the cloak', await page.evaluate(() => C.gear.some(g => g.item === 'Cloak of Resistance +3' && g.market === 9000) && GL.open.item === 'Cloak of Elvenkind'));
  if (process.argv[3]) await page.locator('#gearList').screenshot({ path: path.join(process.argv[3], 'sigil-cloak.png') });
  await open(/Longsword/); await page.locator('button[data-sig=mw]').click(); ok('made masterwork', await page.evaluate(() => C.gear[1].item === 'masterwork longsword' && C.gear[1].market === 315 && C.attacks[0].weapon === 'masterwork longsword'), JSON.stringify(await page.evaluate(() => [C.gear, C.attacks])));
  await page.locator('[data-sig=enh]').selectOption('1'); await page.locator('[data-sig=add]').fill('Keen'); await page.locator('[data-sig=add]').press('Enter'); ok('+1 and keen', await page.evaluate(() => C.gear[1].item === '+1 keen longsword' && C.gear[1].market === 8315), JSON.stringify(await page.evaluate(() => C.gear)));
  await page.locator('[data-sig=add]').fill('Nonsense'); await page.locator('[data-sig=add]').press('Enter'); ok('an unknown ability is said', /isn't a weapon ability/.test(await page.locator('[data-sigbad]').innerText()));
  if (process.argv[3]) await page.locator('.inv.open').screenshot({ path: path.join(process.argv[3], 'sigil-weapon.png') });
  await page.locator('[data-sig=move]').selectOption('off'); ok('taken off by hand', await page.evaluate(() => C.gear.some(g => g.item === 'Weapon sigils (+1 keen)')) && await page.locator('.invname', { hasText: 'Weapon sigils' }).count() === 1);
  await open(/Weapon sigils/); await page.locator('[data-sig=move]').selectOption({ index: 1 }); ok('and on again', await page.evaluate(() => C.gear.length === 3 && C.gear[1].item === '+1 keen longsword'), JSON.stringify(await page.evaluate(() => C.gear)));
  await page.locator('[data-sig=drop]').click(); ok('an ability removed', await page.evaluate(() => C.gear[1].item === '+1 longsword' && C.gear[1].market === 2315));
  await page.setViewportSize({ width: 390, height: 800 }); ok('fits a phone', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1)); if (process.argv[3]) await page.locator('.inv.open').screenshot({ path: path.join(process.argv[3], 'sigil-phone.png') });
  ok('no errors on the page', !errors.length, errors.join(' | ')); await browser.close();
  for (const r of res) if (r[0] === 'FAIL' || process.env.ALL) console.log(r.join(' ')); console.log(`${res.filter(r => r[0] !== 'FAIL').length} of ${res.length} checks pass`); process.exit(res.some(r => r[0] === 'FAIL') ? 1 : 0);
})();
