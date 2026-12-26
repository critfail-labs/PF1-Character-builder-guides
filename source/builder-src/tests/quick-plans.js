// Quick build makes a plan as it is written (v0.46): weapons, shields, headbands, named gear, animals and packs, class picks.
// Usage: node quick-plans.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  /** Builds a plan the way Quick build does: "w.<our plan>" or "<guide>:<plan>". Returns what the checks below look at. */
  const make = (id, level) => page.evaluate(([id, level]) => {
    const w = id.startsWith('w.') && WORKSHOP.find(x => x.n === id.slice(2)), [file, name] = id.split(':'), g = fullGuide(w ? workshopGuide(w) : D.guide_list.find(x => x.guide.includes(` ${file} Guide`))), bp = w ? workshopPlan(w) : g.build_paths.find(x => x.name === name);
    C = Object.assign(blankFor('Bard'), { gambit: true, eitr: true, level }); QB.name = bp.name; const show = showRule; showRule = () => {}; qbBuildPlan(g, bp, PLAN_RACE); showRule = show; R = calc();
    return { gear: C.gear.map(x => x.item), hands: C.attacks.map(a => `${a.weapon}/${a.hand}`), rows: R.attacks ? R.attacks.length : 0, feats: chosenFeats().map(f => f.n), choices: C.choices, comp: C.comp.kind, pack: (C.comp.pack || []).map(p => p.kind), packed: (R.pack || []).length, bad: openItems(R).filter(o => o.bad && !/^Gambit: Summoner/.test(o.title)).map(o => o.title), left: +C.wealth - R.wealth.spent };
  }, [id, level]);
  const has = (b, re) => b.gear.some(x => re.test(x));
  const check = async (id, level, tests) => { const b = await make(id, level); ok(`${id} ${level}: no rule problem`, !b.bad.length, b.bad); ok(`${id} ${level}: within its money`, b.left >= 0, b.left); for (const [what, f] of Object.entries(tests)) ok(`${id} ${level}: ${what}`, f(b), JSON.stringify(b).slice(0, 600)); return b; };

  // shields: the one named, by words or feats; none for two-handed weapons
  await check('w.The Cat Was Right', 5, { 'light shield': b => has(b, /light steel shield/) });
  await check('w.The Hungry Grave', 8, { 'light shield': b => has(b, /light steel shield/) });
  await check('Antipaladin:The Knight of the Sepulcher', 8, { 'the heavy shield of its list': b => has(b, /heavy steel shield/) });
  await check('w.The Walking Chapel', 8, { 'tower shield': b => has(b, /tower shield/), 'full plate from its feat': b => has(b, /full plate/) });
  await check('w.The Drum of War', 8, { 'no shield': b => !has(b, /shield/), 'its critical feat fits the greatclub': b => b.feats.includes('Improved Critical (greatclub)') });
  await check('w.The Panoply Warrior, reworked', 8, { 'greatsword and buckler': b => has(b, /greatsword/) && has(b, /buckler/) });
  // named gear
  await check('w.The Comet Knife', 5, { 'Blinkback Belt': b => has(b, /Blinkback Belt/) });
  await check('w.Seventeen Syllables', 5, { 'flag': b => has(b, /Signal flag/) });
  await check('w.The Matador', 8, { 'capes, and no buckler on that arm': b => has(b, /capes/) && !has(b, /buckler/) });
  // natural attacks: no crossbow in the way
  await check('w.What Big Claws You Have', 8, { 'amulet, no crossbow': b => has(b, /Amulet of Mighty Fists/) && !has(b, /crossbow/i) });
  await check('w.The Synthesist, reworked', 12, { 'no armor under an eidolon': b => !has(b, /chain shirt/) });
  await check('w.The Corpse\'s Confidant', 8, { 'the headband its plan names': b => has(b, /Alluring Charisma/) && !has(b, /Inspired Wisdom/) });
  // named gear: a better one takes the place of the one named before, a pair stays a pair, a phantom shares its master's slots
  const named = (n, g, level) => page.evaluate(([n, g]) => { PLAN_PICKS.workshop[n] = { g }; }, [n, g]).then(() => make('w.' + n, level)), few = (b, re) => b.gear.filter(x => re.test(x)).length;
  ok('one greatsword', few(await named('The Red Pendulum', { 5: '+1 greatsword', 8: '+2 greatsword', 12: '+3 greatsword' }, 12), /greatsword/) === 1);
  ok('two short swords', few(await named('The Matched Pair', { 8: '+1 wakizashi; +1 wakizashi', 12: '+2 wakizashi; +2 wakizashi' }, 12), /wakizashi/) === 2);
  ok('one amulet for spiritualist and phantom', few(await named('The Corpse\'s Confidant', { 8: 'Amulet of Natural Armor +1' }, 8), /^Amulet/) === 1);
  // "A Wolf or the bond to companions": the first one named
  const bonds = await page.evaluate(() => { const g = fullGuide(D.guide_list.find(x => /^Ranger Guide/.test(x.title))); return ['The Two-Handed Slayer', 'The Two-Weapon Hunter', 'The Archer'].map(n => { const c = fromBuildPath(g, g.build_paths.find(b => b.name === n)); return c.hbond + ' ' + c.comp.kind; }); });
  ok('a ranger gets the first bond its plan names', bonds.every(x => x === 'companion Wolf'), bonds.join());
  // animals: planned ones and packs
  await check('w.Release the Hounds', 8, { 'a pack': b => b.pack.length > 0 && b.packed === b.pack.length });
  await check('w.Too Many Dogs', 8, { 'four wolves': b => b.pack.length === 3 && b.comp === 'Wolf' && b.pack.every(k => k === 'Wolf') });
  await check('w.The Parliament of Ravens', 5, { 'a bird': b => /^Bird/.test(b.comp) });
  await check('Oracle:The Wild Herald', 8, { 'a horse': b => b.comp === 'Horse' });
  // class picks
  await check('w.Forty Pockets', 8, { 'headband of Intelligence': b => has(b, /Vast Intelligence/) });
  await check('w.The Storyteller, reworked', 8, { 'a spirit': b => !!b.choices.Medium.spirit });
  ok('a storyteller has no spirit bonus', await page.evaluate(() => replacedBy('spirit bonus') && !/spirit bonus/i.test(JSON.stringify(R.sources || {}))));
  // faults found while the plans' picks went to 20th level
  await check('Paladin:The Undead Scourge', 8, { 'a greatsword for Furious Focus': b => has(b, /greatsword/) && !has(b, /shield/) });
  await check('Paladin:The Hidden Perfection God Paladin', 8, { 'bare hands': b => !has(b, /sword/) && has(b, /Mighty Fists/) && b.rows > 0 });
  await check('Hidden Revolution Executioner:Masked executioner', 12, { 'a greataxe and its feats': b => has(b, /greataxe/) && b.feats.includes('Weapon Focus (greataxe)') });
  await check('Warpriest:The Battle Chaplain', 8, { 'one weapon': b => has(b, /falchion/) && b.feats.includes('Weapon Focus (falchion)') });
  await check('Warpriest:The Feral Champion', 8, { 'claws': b => !has(b, /cestus/) && b.rows > 0 });
  await check('w.The Thunder-Cast Javelin', 16, { 'Greater Weapon Specialization': b => b.feats.includes('Greater Weapon Specialization (javelin)') });
  await check('Ranger:The Archer', 20, { 'Point-Blank Master as a style feat': b => b.feats.includes('Point-Blank Master') });
  const hexes = await make('Cleric:The Divine Scourge', 20); ok('a divine scourge has five hexes', Object.values(hexes.choices.Cleric.hex).join() === 'Misfortune,Evil Eye,Agony,Slumber,Retribution', JSON.stringify(hexes.choices));
  const revs = {}; for (const l of [8, 20]) revs[l] = (await make('Oracle:The Time Warden', l)).choices.Oracle; ok('a dual-cursed oracle\'s revelations come in one row, the same at every level', !revs[20].revDual && revs[8].rev[5] === 'Fortune' && Object.entries(revs[8].rev).every(([k, v]) => revs[20].rev[k] === v), JSON.stringify(revs));
  ok('Expanded Arcana adds its spell', await page.evaluate(() => { const K = R.casterCalc[0]; return K.expanded.length === 2 && K.expanded.every(x => !x.left) && C.spells[7].length === K.known[7].base + 1; }));
  const old = await page.evaluate(() => { const c = JSON.parse(JSON.stringify(C)); c.rev = 45; c.choices.Oracle.revDual = { 5: 'Fortune', 13: 'Rewind Time' }; delete c.choices.Oracle.rev[5]; delete c.choices.Oracle.rev[13]; C = fromSaved(c); return JSON.stringify([C.choices.Oracle.rev[5], C.choices.Oracle.rev[13], C.choices.Oracle.revDual]); });
  ok('an older dual-cursed oracle keeps both', old === '["Fortune","Rewind Time",null]', old);
  await check('w.The Tiger in the Handbag', 12, { 'no teamwork feats for a courtly hunter': b => !b.feats.some(f => /^(Lookout|Outflank)$/.test(f)) }); ok('hunters know summon nature\'s ally', await page.evaluate(() => (R.casterCalc[0].archKnown[4] || []).join() === "Summon Nature's Ally IV"));
  await check('Antipaladin:The Knight of the Sepulcher', 8, { 'a wand that heals it': b => has(b, /Wand of Inflict Light/) && !has(b, /Wand of Cure/) });
  await check('w.The Heckler', 8, { 'ranks for Versatile Comedy': () => true }); ok('Perform (comedy) counts for Bluff', await page.evaluate(() => C.skills['Perform (comedy)'] === 8 && R.vpSub.Bluff.v === R.skill['Perform (comedy)'].total));
  // the same plan twice, with another character in between: a kit is kept by everything the plan changes in it
  const first = (await make('w.The Frost Whip', 5)).gear.join(); await make('w.The Ringmaster', 5); const again = (await make('w.The Frost Whip', 5)).gear.join();
  ok('kits don\'t mix', first === again && !/chain shirt/.test(again), again);
  // the companion tab shows every animal of a pack, on a phone too
  await make('w.Too Many Dogs', 8); await page.evaluate(() => { tab = 'bond'; render(); }); if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-pack.png', fullPage: true });
  await page.setViewportSize({ width: 390, height: 844 }); await page.evaluate(() => render()); ok('all four wolves shown', await page.evaluate(() => document.querySelectorAll('[data-pack], .packcard').length >= 3 || (document.body.textContent.match(/Wolf/g) || []).length >= 4)); ok('fits a phone', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), await page.evaluate(() => document.documentElement.scrollWidth));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-pack-phone.png', fullPage: true });
  ok('no page errors', !errors.length, errors);
  console.log(`quick-plans: ${n - bad}/${n}`); await browser.close(); process.exit(bad ? 1 : 0);
})();
