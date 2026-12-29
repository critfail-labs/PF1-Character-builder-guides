// Named magic armor, shields and weapons as sigils of the Gambit (headless Chrome via Playwright). Usage: node named-sigils.js "<page.html>" [screenshot dir]
// Every one off its item and on again; what it changes on another item; menu, attacks, wealth, texts and exports.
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
    window.hit = (weapon, o) => { C.attacks.push(Object.assign({ weapon, ...rowAbils(), enh: '', hand: 'one', natural: '', atk: 0, dmgBonus: 0, dmg: '', crit: '' }, o)); };
    const num = () => { R = calc(); return R; };
    /** The named item's sigil moved onto another item, on a fresh character. */
    const put = (named, on) => { fresh(); const a = wear(named), b = wear(on), no = sigilProblem(b, sigilSet(a)); if (no) return { no }; const was = C.gear.reduce((t, g) => t + g.market, 0); moveSigils(a, b); return Object.assign(b, { from: a, same: Math.abs(C.gear.reduce((t, g) => t + g.market, 0) - was) < 0.02 }); };
    const fx = (named, on) => { const g = put(named, on); return g.no || g.effects; };

    // the tables
    const gone = [...NAMED_BASE.keys(), ...Object.keys(NAMED_WEAPON)].filter(n => !ITEM.get(lc(n)) || !namedArms(ITEM.get(lc(n)))); ok('every item in the tables is in the rules data and can be read', !gone.length, gone);
    ok('several hundred of each kind', ['weapon', 'armor', 'shield'].every((m, i) => [...namedLabels().values()].filter(x => namedArms(x).mode === m).length > [350, 140, 50][i])); ok('no artifacts, no ammunition', ![...namedLabels().values()].some(x => x.kind || /\b(bullet|bolt|cartridge)\b|\barrow$/i.test(x.n)));
    // each one off and on again
    const bad = []; fresh();
    for (const rec of namedLabels().values()) {
      const N = namedArms(rec), iron = N.mat === 'Cold iron' ? 2000 : 0; C.gear = []; const g = wear(rec.n), before = JSON.stringify(g); moveSigils(g, null); const l = C.gear[1];
      if (gearName(l) !== namedLabel(rec) + ' sigil' || Math.abs(g.market + l.market + iron - rec.gp) > 0.02 || !sigilReady(sigilArms(g)) || g.effects !== (N.mode === 'weapon' ? '' : gearEffectGuess(g.item, '')) || /sigil/.test(g.item)) bad.push([rec.n, g, l]);
      moveSigils(l, g); if (C.gear.length !== 1 || N.mode !== 'weapon' && JSON.stringify(g) !== before || Math.abs(g.market - rec.gp) > 0.02 || g.effects !== JSON.parse(before).effects || namedOn(g.item) !== (N.mode === 'weapon' ? rec : null)) bad.push([rec.n, 'back', g]);
    }
    ok('off and on again: the same name, price and effects', !bad.length, bad.slice(0, 5));

    // armor
    const p = put('Celestial Armor', 'Masterwork full plate'); ok('full plate becomes medium', armorTypeOf(p) === 'medium' && armorTypeOf(p, true) === 'medium' && p.item === '+3 full plate (Celestial Armor sigil)', p); ok('with +6 max Dex, 2 less penalty, 15% less failure', p.effects === 'AC armor +12; maxdex =7; acp =-3; asf =20', p.effects);
    ok('the gold stays', p.same && p.from.item === 'masterwork chainmail', p); ok('the character feels it', armorWorn() === 'medium' && num().speed.total >= 20, armorWorn()); ok('mithral on top: light, but made medium', (m => armorTypeOf(m) === 'light' && armorTypeOf(m, true) === 'medium')(put('Celestial Armor', 'Mithral full plate')));
    ok('light stays light', armorTypeOf(put('Celestial Armor', 'Masterwork chain shirt')) === 'light'); ok('Catskin takes the Dex limit away', !/maxdex/.test(fx('Catskin Leather', 'Masterwork full plate'))); ok('other powers come along', /Escape Artist competence \+15/.test(fx("Wizard's Mail", 'Masterwork leather')));
    ok('abilities in the name too', (g => /^\+\d .*full plate \(/.test(g.item) && sigilSet(g).abil.length > 0)(put([...namedLabels().values()].find(x => namedArms(x).mode === 'armor' && namedArms(x).abil.length).n, 'Masterwork full plate'))); ok('a shield', fx('Celestial Shield', 'Masterwork heavy wooden shield') === 'AC shield +4', fx('Celestial Shield', 'Masterwork heavy wooden shield'));
    ok('armor with brackets in its name', /AC armor \+/.test(gearEffectGuess('Lamellar (steel)', '')) && armorTypeOf({ item: 'Lamellar (steel)', effects: '' }) === 'medium'); ok('no metal in a name counts as metal armor', (put('Celestial Plate Armor', 'Masterwork hide'), C.gear.shift(), !metalArmor().length), metalArmor());
    { fresh(); wear('Celestial Armor'); wear('Masterwork full plate'); C.gear[0].effects += '; init +1'; moveSigils(C.gear[0], null); ok('typed effects stay on the item', C.gear[0].effects === gearEffectGuess('masterwork chainmail', '') + '; init +1', C.gear[0].effects); }
    { fresh(); const m = wear('Mithral Shirt'), a = wear('+2 leather'); moveSigils(a, m); ok('a Mithral Shirt is plain masterwork', m.item === '+2 mithral chain shirt', m); }
    { fresh(); C.class = 'Paladin'; const a = wear('Armor of the Pious'), b = wear('Masterwork full plate'); moveSigils(a, b); ok('class items know the sigil', wearing('Armor of the Pious') && namedOn(b.item).n === 'Armor of the Pious', b); }

    // weapons
    const row = (named, on) => { const g = put(named, on); if (g.no) return g; hit(g.item); return num().attacks[0]; };
    const ft = row('Flame Tongue', 'Masterwork greatsword'); ok('Flame Tongue on a greatsword', C.gear[1].item === '+1 flaming burst greatsword (Flame Tongue sigil)' && /^2d6/.test(ft.dmg) && ft.extras.some(l => /Flaming Burst/.test(l)), [C.gear, ft]);
    const reach = (named, on) => { const x = row(named, on); return x.no || x.extras.find(l => /[Rr]each/.test(l)) || ''; };
    ok('reach 5 to 10', /Reach 10 ft\. instead of 5/.test(reach('Spine Flail', 'Masterwork greatsword')), reach('Spine Flail', 'Masterwork greatsword')); ok('10 to 15', /Reach 15 ft\. instead of 10/.test(reach('Spine Flail', 'Masterwork longspear'))); ok('15 to 20', /Reach 20 ft\. instead of 15/.test(reach('Spine Flail', 'Masterwork whip'))); ok('for a round: on top of its own', /reach 15 ft\./.test(reach('Hooked Massacre', 'Masterwork glaive')));
    ok('the damage type', row('Spine Flail', 'Masterwork longspear').w.type === 'S' && weaponOf('longspear').w.type === 'P'); ok('range on top of its own', attackRange(row('Fang of Erebus', 'Masterwork dagger')).ft === 20 && attackRange(row('Dwarven Thrower', 'Masterwork greatsword')).ft === 30);
    ok('a die larger', /^3d6/.test(row('Frostkiss Whip', 'Masterwork greatsword').dmg)); { put('Mournful Razor', 'Masterwork longsword'); const w = weaponOf(C.gear[1].item); ok('light, for Weapon Finesse', finesseFits(w.w, w.base) && !finesseFits(weaponOf('longsword').w, 'longsword')); }
    ok('what does not fit says why', /only goes on/.test(put([...namedLabels().values()].find(x => namedArms(x).abil.includes('Keen')).n, 'Masterwork light mace').no || '')); ok('nothing on a plain one', sigilProblem(wear('Longsword'), { mode: 'weapon', enh: 1, abil: [], named: '' }) === 'not masterwork');
    { fresh(); wear('Flame Tongue'); wear('Masterwork greatsword'); hit('Flame Tongue'); moveSigils(C.gear[0], C.gear[1]); ok('the attack row is a masterwork longsword now', C.attacks[0].weapon === 'masterwork longsword', C.attacks); }
    { fresh(); const a = wear('Flame Tongue'), b = wear('+2 keen rapier', { market: 18320 }); moveSigils(a, b); ok('swap with plain sigils', a.item === '+2 keen longsword' && /^\+1 flaming burst rapier \(Flame Tongue sigil\)$/.test(b.item), [a, b]); moveSigils(a, b); ok('and back', /^\+1 flaming burst longsword \(Flame Tongue sigil\)$/.test(a.item) && b.item === '+2 keen rapier' && Math.abs(b.market - 18320) < 0.02, [a, b]); }
    { fresh(); const g = wear('+2 flaming burst longsword (Flame Tongue sigil)'), s = sigilSet(g); ok('a higher plus is read', s.enh === 2 && s.named === 'Flame Tongue', s); moveSigils(g, null); const l = C.gear[1]; ok('and kept when it comes off', l.item === 'Flame Tongue sigil (+2 flaming burst)' && looseSigils(l).enh === 2, l); }
    { fresh(); MK.mode = 'weapon'; Object.assign(MK, { base: 'Greatsword', enh: 0, mw: true, abil: [], mat: '', editing: null }); mkAdd(true); const a = wear('Flame Tongue'); moveSigils(a, C.gear[0]); ok('on an item from the item maker', !C.gear[0].made && namedOn(C.gear[0].item), C.gear[0]); }

    // texts, uses, saves, exports, the Gambit off
    put('Dagger of Venom', 'Masterwork short sword'); C.gear.shift(); const name = C.gear[0].item, html = itemHtml(name); ok('the panel has the text of both', /as a sigil/.test(html) && /poison/i.test(html) && /Short sword/i.test(html)); ok('its daily power stays', itemUses(num()).some(u => u.item === name), itemUses(R)); moveSigils(C.gear[0], null); ok('not while it is loose', !itemUses(num()).some(u => /sigil/.test(u.item)));
    ok('loose: known, a magic item, no effect', itemKnown('Dagger of Venom sigil') && gearGroup(C.gear[1]) === 'magic' && !C.gear[1].effects, C.gear[1]);
    put('Celestial Armor', 'Masterwork full plate'); const save = JSON.stringify(C), ac = num().ac.total; C = fromSaved(JSON.parse(save)); ensureLevels(); ok('saved and opened: the same', num().ac.total === ac && C.gear[1].item === p.item); C.gambit = false; ok('the numbers stay without the Gambit', num().ac.total === ac && armorWorn() === 'medium' && gearEffectGuess(p.item, '') === p.effects && !sigilMenu(C.gear[1], 1));
    ok('the weight is that of the armor', gearWeight(C.gear[1]) === 50); { const t = gearChanges(); ok('the breakdown of magic items works', t.items.some(o => /Celestial/.test(o.x.n)), t.items); }
    fresh(); wear('Masterwork greatsword', { market: 350 }); wear('Celestial Armor'); hit('Masterwork greatsword'); render(); return out;
  }));
  // by hand
  const open = re => page.locator('.invname', { hasText: re }).first().click(), gear = () => page.evaluate(() => C.gear.map(g => g.item + ' ' + g.market));
  await open(/greatsword/); await page.locator('[data-sig=add]').click(); ok('the list has named sigils with a price', await page.evaluate(() => [...document.querySelectorAll('#sigilList-weapon option')].some(o => o.value === 'Flame Tongue' && /sigil, [\d,]+ gp/.test(o.textContent))));
  await page.locator('[data-sig=add]').fill('flame tongue'); await page.locator('[data-sig=add]').press('Enter'); ok('one entry puts it on', (await gear())[0].startsWith('+1 flaming burst greatsword (Flame Tongue sigil) 20') && await page.evaluate(() => /Flame Tongue/.test(C.attacks[0].weapon)), JSON.stringify(await gear()));
  ok('its plus can only go up, its own abilities stay', await page.evaluate(() => document.querySelector('[data-sig=enh] option[value="0"]').disabled && !document.querySelector('[data-sig=drop]')));
  if (process.argv[3]) await page.locator('.inv.open').screenshot({ path: path.join(process.argv[3], 'named-sigil.png') });
  await page.locator('[data-sig=add]').fill('Spine Flail'); await page.locator('[data-sig=add]').press('Enter'); ok('the next one takes its place, the first is loose', /^\+2 greatsword \(Spine Flail sigil\)/.test((await gear())[0]) && (await gear())[2].startsWith('Flame Tongue sigil '), JSON.stringify(await gear()));
  await open(/^Flame Tongue sigil/); await page.locator('[data-sig=move]').selectOption({ index: 1 }); ok('swapped back by hand', /Flame Tongue sigil\)/.test((await gear())[0]) && /^Spine Flail sigil/.test((await gear())[2]), JSON.stringify(await gear()));
  await open(/Celestial Armor/); await page.locator('[data-sig=move]').selectOption('off'); ok('Celestial Armor taken off', (await gear())[1].startsWith('masterwork chainmail') && (await gear()).some(n => n.startsWith('Celestial Armor sigil')), JSON.stringify(await gear()));
  await page.setViewportSize({ width: 390, height: 800 }); ok('fits a phone', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  for (const t of await page.evaluate(() => [...document.querySelectorAll('#tabs button')].map(b => b.dataset.tab).filter(Boolean))) await page.evaluate(t => { tab = t; render(); }, t);
  ok('no errors on the page', !errors.length, errors.join(' | ')); await browser.close();
  for (const r of res) if (r[0] === 'FAIL' || process.env.ALL) console.log(r.join(' ')); console.log(`${res.filter(r => r[0] !== 'FAIL').length} of ${res.length} checks pass`); process.exit(res.some(r => r[0] === 'FAIL') ? 1 : 0);
})();
