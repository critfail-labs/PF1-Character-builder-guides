// Proficiencies (13-proficiency.js, 77-proficiency-view.js): what the sheet and the one-page summary list, who gives it,
// and that the list agrees with the attack rows for every class.
// Usage: node proficiencies.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await page.evaluate(() => { hideStartBar();
    window.mk = (cls, level, set = {}) => { C = blankFor(cls); C.level = level; C.gambit = C.eitr = false; C.tech = {}; const { feat, race, ...rest } = set; Object.assign(C, rest); if (race) Object.assign(C.race, race);
      render(); if (feat) { C.feats[featSlots().find(s => !s.fixed && s.bonus == null).key] = feat; render(); } };
    window.lines = (cls, level, set) => { mk(cls, level, set); return Object.fromEntries(profText().map(([k, t]) => [k, t])); };
    window.toHit = (cls, weapon, set) => { mk(cls, 5, Object.assign({ attacks: [{ weapon, hand: 'one', abil: 'Dex', dmgAbil: 'none' }] }, set)); return R.attacks[0].prof; }; });
  const is = async (what, cls, level, set, want) => { const got = await page.evaluate(([c, l, s]) => lines(c, l, s), [cls, level, set]); for (const [k, v] of Object.entries(want)) ok(`${what}: ${k}`, v instanceof RegExp ? v.test(got[k]) : got[k].toLowerCase() === v.toLowerCase(), got[k]); };

  // classes
  const human = { race: { mode: 'standard', std: 'Human' } };
  await is('fighter', 'Fighter', 1, human, { Weapons: 'all simple and martial weapons', Armor: 'light, medium, heavy', Shields: 'shields, tower shields' });
  await is('wizard', 'Wizard', 1, human, { Weapons: 'club, dagger, heavy crossbow, light crossbow, quarterstaff', Armor: 'none', Shields: 'none' });
  await is('bard', 'Bard', 1, human, { Weapons: /^All simple weapons, .*longsword.*rapier.*whip/, Armor: 'light', Shields: 'All except tower shields' });
  await is('druid', 'Druid', 1, human, { Weapons: /scimitar/, Armor: 'light, medium; no metal armor or shields (Druid)' });
  await is('swashbuckler', 'Swashbuckler', 1, human, { Shields: 'bucklers only' });
  await is('gunslinger', 'Gunslinger', 1, human, { Weapons: 'all simple and martial weapons, all firearms' });
  await is('cleric', 'Cleric', 1, { ...human, deity: 'Hidden Valor Goddess' }, { Weapons: 'all simple weapons, your deity\'s favored weapon (longsword)' });
  await is('magus 6', 'Magus', 6, human, { Armor: 'light' }); await is('magus 7', 'Magus', 7, human, { Armor: 'light, medium' }); await is('magus 13', 'Magus', 13, human, { Armor: 'light, medium, heavy' });
  await is('kensai', 'Magus', 13, { ...human, archetypes: ['Kensai'] }, { Weapons: /a weapon of your choice/, Armor: 'none' });
  await is('pistolero', 'Gunslinger', 1, { ...human, archetypes: ['Pistolero'] }, { Weapons: 'all simple and martial weapons, one-handed firearms' });
  // race, traits, feats
  await is('elf wizard', 'Wizard', 1, { race: { mode: 'standard', std: 'Elf' } }, { Weapons: /longsword.*rapier/ });
  await is('elf fighter', 'Fighter', 1, { race: { mode: 'standard', std: 'Elf' } }, { Weapons: 'all simple and martial weapons, any weapon with "elven" in its name' });
  await is('swordtrained', 'Wizard', 1, { race: { mode: 'custom', name: 'Test', traits: [{ n: 'Swordtrained', param: '' }] } }, { Weapons: /elven curve blade/ });
  await is('weapon familiarity', 'Wizard', 1, { race: { mode: 'custom', name: 'Test', traits: [{ n: 'Weapon Familiarity', param: 'greataxe, longbow' }] } }, { Weapons: /greataxe, longbow$/ });
  await is('hidden frontier tattoo', 'Wizard', 1, { ...human, traits: [{ n: 'Hidden Frontier Tattoo' }] }, { Weapons: /bladed scarf, starknife$/ });
  await is('heirloom weapon', 'Wizard', 1, { ...human, traits: [{ n: 'Heirloom Weapon' }] }, { Weapons: /quarterstaff$/ });
  await is('exotic feat', 'Fighter', 1, { ...human, feat: 'Exotic Weapon Proficiency (falcata)' }, { Weapons: 'all simple and martial weapons, falcata' });
  await is('armor feat', 'Wizard', 1, { ...human, feat: 'Armor Proficiency, Light' }, { Armor: 'light' });
  await is('shield feat', 'Wizard', 1, { ...human, feat: 'Shield Proficiency' }, { Shields: 'All except tower shields' });
  await is('firearm training', 'Rogue', 2, { ...human, talents: { 2: 'Firearm Training' } }, { Weapons: /all firearms/ });
  // guns: Gambit gives them to everyone; the technology level makes them simple or martial weapons
  const all = await page.evaluate(() => CLASSES.map(c => [c, toHit(c, 'pistol', { gambit: true }), /all firearms/i.test(profText()[0][1])]).filter(x => x[1] !== true || !x[2])); ok('Gambit: every class, no penalty with a pistol', !all.length, all);
  ok('no Gambit: a wizard is not proficient with a pistol', await page.evaluate(() => toHit('Wizard', 'pistol')) === false);
  await is('no Gambit', 'Bard', 1, human, { Weapons: /^(?!.*firearm)/ });
  await is('guns everywhere', 'Bard', 1, { ...human, tech: { guns: 'every' } }, { Weapons: /firearms/ }); await is('commonplace guns', 'Bard', 1, { ...human, tech: { guns: 'common' } }, { Weapons: /^(?!.*firearm)/ });
  await is('commonplace guns', 'Fighter', 1, { ...human, tech: { guns: 'common' } }, { Weapons: 'all simple and martial weapons, firearms' });
  // the list and the attack rows say the same: every plain weapon a class can use is covered by an entry, and the other way round
  const differ = await page.evaluate(() => { const out = []; for (const c of CLASSES) { mk(c, 1); const H = profHeld(), names = new Set(weaponLines(profSources(), H).map(x => x.t)), groups = H.monk || H.groups.size || H.fits.length || H.words.size || names.has('all firearms');
    for (const w of D.equipment.filter(e => /^weapons-(simple|martial|exotic)$/.test(e.g || ''))) { const can = weaponProf(w, 'one', H) === true, k = weaponKey(w.n), said = names.has(k) || names.has(k.replace(/^composite /, '')) || (w.prof === 'Simple' && (H.simple || H.martial)) || (w.prof === 'Martial' && H.martial);
      if (said && !can || can && !said && !groups && !/unarmed/i.test(w.n)) out.push(c + ': ' + w.n); } } return out; });
  ok('list agrees with the attack rows', !differ.length, differ.slice(0, 10));
  const empty = await page.evaluate(() => CLASSES.filter(c => { if (c === 'Commoner') return false; mk(c, 1); return !profLines().weapons.length; })); ok('every class has weapons listed', !empty.length, empty);
  // on the page
  await page.evaluate(() => { mk('Bard', 5, { gambit: true }); setSheet(true); });
  ok('on the sheet', await page.evaluate(() => { const s = document.querySelector('#sheet .sprof'); return !!s && /all firearms/.test(s.textContent) && /HOUSE RULE/.test(s.textContent) && [...s.querySelectorAll('[data-tip]')].some(x => /Gambit/.test(x.dataset.tip)); }));
  if (process.argv[3]) { await page.locator('#sheet .sprof').scrollIntoViewIfNeeded(); await page.screenshot({ path: process.argv[3] + '-sheet.png' }); }
  ok('fits its boxes', await page.evaluate(() => [...document.querySelectorAll('#sheet .sprof .sv')].every(x => x.scrollWidth <= x.clientWidth + 1)));
  await page.setViewportSize({ width: 390, height: 844 }); ok('phone: fits', await page.evaluate(() => [...document.querySelectorAll('#sheet .sprof .sv')].every(x => x.scrollWidth <= x.clientWidth + 1) && document.documentElement.scrollWidth <= innerWidth + 1));
  if (process.argv[3]) { await page.locator('#sheet .sprof').scrollIntoViewIfNeeded(); await page.screenshot({ path: process.argv[3] + '-phone.png' }); }
  await page.setViewportSize({ width: 1500, height: 1000 }); await page.evaluate(() => onePageShow());
  ok('on the one-page summary', await page.evaluate(() => /Weapons: .*all firearms.*Armor: Light.*Shields: All except tower shields/.test(document.getElementById('onePage').textContent)));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-onepage.png' });
  ok('no page errors', !errors.length, errors.join(' | '));
  console.log(`proficiencies: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})();
