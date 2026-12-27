// Weapon and armor descriptions (68-item-text.js): every base item, special ability, kit item and sample build item has
// its text, names are read back into the right parts, and the links on the Gear tab open it.
// Usage: node item-text.js "<page.html>" [folder for screenshots]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
let pass = 0; const bad = [];
const ok = (name, cond, info) => { if (cond) pass++; else { bad.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info).slice(0, 600)); } };
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { hideStartBar(); window.textOf = n => { const d = document.createElement('div'); d.innerHTML = itemHtml(n).replace(/<\/td><td>/g, ': </td><td>').replace(/<\/tr>/g, '\n</tr>'); return d.textContent; };
    window.NOTEXT = /Not in (the )?reference|isn't bundled/; });
  const text = n => page.evaluate(n => textOf(n), n);
  const has = async (n, ...res) => { const t = await text(n); for (const re of res) ok(`${n}: ${re}`, re.test(t), t); };
  const hasNot = async (n, re) => { const t = await text(n); ok(`${n}: not ${re}`, !re.test(t), t); };

  // 1. what one description says
  await has('+1 reliable pistol', /Attack bonus: \+1\n/, /1d8\+1 \(Medium\)/, /Misfire: 1 \(5 ft\.\)/, /reduces the misfire value of the affected firearm by 1/, /basic single-shot pistol/, /Price: 9,300 gp/);
  await has('+5 moderate fortification Large full plate', /Armor bonus: \+14/, /Armor check penalty: -5/, /50% for moderate fortification/, /Made for a Large creature/);
  await has('+1 brawling mithral chain shirt', /Maximum Dex bonus: \+6/, /Arcane spell failure: 10%/, /unarmed attack and damage rolls/, /Half weight/);
  await has('+2 ghost touch longsword', /Ghost Touch \+1 bonus/, /incorporeal/); await has('+2 ghost touch chain shirt', /Ghost Touch \+3 bonus/); // two abilities of one name
  await has('+3 greatsword', /cold iron or silver/); await has('+5 greatsword', /cold iron, silver, adamantine or alignment/); await hasNot('+2 greatsword', /needs/);
  await has('+1 flaming burst longsword', /what Flaming Burst builds on/); await has('+1 greater lucky musket', /what Lucky, Greater builds on/);
  await has('+1 agile rapier (off hand)', /Weapon Finesse can apply/); await has('Masterwork heavy steel shield', /check penalty is 1 less/, /Price: 170 gp/);
  await has('+1 frobbing dagger', /Not in the reference files: frobbing/); await has('+4 elven chain', /Yours has a \+4 enhancement bonus/);
  await has('Belt of physical might +2 (Dex, Con)', /./); await hasNot('Belt of physical might +2 (Dex, Con)', /Not in reference/); await has('Wand of cure light wounds (50 charges)', /Holds this spell/, /positive energy/);
  await has('Pistol', /Misfire 1/); await has('Backpack (common)', /pack/i); await hasNot('Flame Tongue', /the base item/);

  // 2. everything
  const all = await page.evaluate(() => {
    const out = { abil: [], base: [], items: [], kits: [], builds: [] }, seen = new Set();
    for (const [m, b] of [['weapon', 'longsword'], ['weapon', 'pistol'], ['armor', 'full plate'], ['shield', 'heavy steel shield']]) for (const it of abilitiesOf(m)) {
      if (armsProse(it.text).length < 40) out.abil.push('no text: ' + it.n);
      for (const w of abilitySpellings(it.n)) { const A = readArms(`+1 ${w} ${b}`); if (!A || A.left || A.abil.length !== 1 || A.abil[0].n !== it.n) out.abil.push(`${w} ${b}`); } }
    for (const e of D.equipment) if (/^(weapons-(?!mod)|armor-(light|medium|heavy|shield))/.test(e.g)) { const A = readArms('+1 ' + e.n); if (!A || A.e.n !== e.n || A.left) out.base.push(e.n); }
    for (const x of [...D.items, ...D.equipment]) if (NOTEXT.test(textOf(x.n))) out.items.push(x.n);
    const parts = x => x && JSON.stringify([x.mode, x.e.n, x.enh, x.mat, x.abil.map(a => a.n)]);
    for (const cls of Object.keys(CLASS_KITS)) { C = blankFor(cls); for (const lv of KIT_TIERS) for (const k of classKits(cls, lv)) for (const l of k.lines) {
      if (l.bad || l.spell || seen.has(l.name)) continue; seen.add(l.name); if (NOTEXT.test(textOf(l.arms ? l.name : l.rec.n))) out.kits.push(l.name);
      if (l.row.made) { const A = readArms(l.name); if (parts(A) !== parts(recipeArms(l.row.made)) || armsPrice(A) !== l.gp / l.qty) out.kits.push('read wrongly: ' + l.name); } } }
    const arms = /^\+\d|\b(masterwork|mithral|adamantine)\b/i; for (const cls of CLASSES) for (const [gi, g0] of (D.guides[cls] || []).entries()) (fullGuide(g0).builds || []).forEach((b, i) => { if (b.summary_only) return; C = loadTemplate(cls, gi, i);
      for (const n of [...C.gear.map(g => g.item), ...C.attacks.map(a => a.weapon)]) if (n && arms.test(n) && !seen.has(n)) { seen.add(n); if (NOTEXT.test(textOf(n))) out.builds.push(n); } });
    return out; });
  for (const [k, l] of Object.entries(all)) ok('every one has text: ' + k, !l.length, l);

  // 3. the links
  await page.evaluate(() => { C = blankFor('Gunslinger'); C.level = 8; ensureLevels(); tab = 'gear'; const k = classKits('Gunslinger', 8).find(k => k.lines.some(l => /reliable/.test(l.name))); Object.assign(KT, { open: true, group: 'class', tier: 8 }); KT.show.add(k.id); kitBuy(k);
    C.gear.push({ item: '+2 holy longsword', market: 0, how: 'bought', effects: '', note: '' }, { item: 'gizmo', market: 0, how: 'bought', effects: '', note: '' }); render(); showGear(C.gear.find(g => g.item === '+1 reliable pistol')); render(); });
  const panel = () => page.evaluate(() => document.getElementById('rule').textContent);
  await page.click('#kitCard a:text-is("+1 reliable pistol")'); ok('kit link', /reduces the misfire value/.test(await panel()), await panel());
  if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], 'item-text.png') });
  await page.click('#view a[data-item="+1 reliable pistol"]:text-is("What it does")'); ok('gear row link', /reduces the misfire value/.test(await panel()));
  await page.evaluate(() => { showGear(C.gear.find(g => g.item === '+2 holy longsword')); render(); });
  await page.click('#view a[data-item="+2 holy longsword"]'); ok('typed item link', /2d6 points of damage against all creatures of evil/.test(await panel()), await panel());
  ok('typed item: price and mark', await page.evaluate(() => /reference price 32,315 gp/.test(document.getElementById('view').textContent) && (document.getElementById('gearList').textContent.match(/not in the reference files/g) || []).length === 1));
  await page.evaluate(() => { Object.assign(MK, { mode: 'weapon', base: 'Longsword', enh: 1, abil: ['Ghost Touch'] }); render(); });
  ok('item maker: weapon price of Ghost Touch', await page.evaluate(() => mkQuote().total === 8315), await page.evaluate(() => mkQuote()));
  await page.click('#mkCard .chip a'); ok('item maker link: the weapon ability', /ghost touch weapon deals damage/i.test(await panel()), await panel());
  await page.setViewportSize({ width: 390, height: 844 }); await page.evaluate(() => { showRule(itemHtml('+1 reliable pistol')); });
  ok('phone: no sideways scroll', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1 && document.getElementById('rule').getBoundingClientRect().right <= innerWidth));
  if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], 'item-text-phone.png') });
  ok('no page errors', !errors.length, errors);
  console.log(`item text: ${pass} of ${pass + bad.length} checks pass`); await browser.close(); process.exit(bad.length ? 1 : 0);
})();
