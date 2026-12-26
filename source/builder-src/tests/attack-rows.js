// What feats and class states do to a row of the Attacks table, armor proficiency in mithral, and the Gambit check's view of
// the Elephant in the Room feats (v0.45). Usage: node tests/attack-rows.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, o = {}) => { C = blankFor(cls); C.level = level; C.gear = []; C.eitr = !!o.eitr; C.gambit = !!o.gambit; C.race.mode = 'standard'; C.race.std = o.race || 'Dwarf'; Object.assign(C.pointBuy, { Str: 16, Dex: 14, Int: 14 }); C.archetypes = o.arch || [];
      if (o.choices) C.choices = { [cls]: o.choices }; ensureLevels(); C.increases = {}; C.bonusFeats = (o.feats || []).map(n => ({ n, lvl: 1, note: 'test' }));
      C.attacks = (o.arms || []).map(([weapon, hand]) => ({ weapon, hand: hand || 'one', abil: '', dmgAbil: '', enh: '', atk: '', dmgBonus: '' })); C.gear = (o.gear || []).map(item => ({ item, qty: 1, effects: gearEffectGuess(item) })); render(); };
    const row = (name, on = []) => { C.play = Object.assign({}, C.play, { cond: [], opts: on }); const T = tableCalc(R); return T.attacks.find(x => x.label === name) || { its: [], dmg: 'no row', extras: [] }; };
    const has = (x, re) => (x.extras || []).some(t => re.test(t)), feat = (...ns) => ns;

    mk('Fighter', 6, { arms: [['Longbow']], feats: feat('Point-Blank Shot', 'Rapid Shot', 'Manyshot') });
    want('Manyshot is offered on a bow', has(row('Longbow', ['Manyshot']), /two arrows/), true); want('its line on the sheet', optionLines(R.attacks[0]).some(t => /^Manyshot/.test(t)), true);
    want('no empty "With Manyshot" line', optionLines(R.attacks[0]).some(t => /^With Manyshot/.test(t)), false);
    mk('Fighter', 6, { arms: [['Light crossbow']], feats: feat('Manyshot') }); want('not on a crossbow', has(row('Light crossbow', ['Manyshot']), /two arrows/), false);

    mk('Monk (Unchained)', 5, { feats: feat('Dragon Style', 'Power Attack') }); const S0 = R.mod.Str, half = Math.floor(S0 / 2);
    const fl = row('Flurry of blows'), pa = row('Flurry of blows', ['Power Attack']);
    want('Power Attack on a flurry: to hit', pa.its[0] - fl.its[0], -2); want('Power Attack on a flurry: damage', pa.dmgParts.reduce((t, p) => t + p.v, 0) - fl.dmgParts.reduce((t, p) => t + p.v, 0), 4);
    want('Dragon Style, first hit', has(row('Flurry of blows', ['Dragon Style']), new RegExp(`deals ${half} more`)), half > 0); want('Dragon Style, other hits', row('Flurry of blows', ['Dragon Style']).dmg, fl.dmg);
    mk('Monk (Unchained)', 9, { feats: feat('Dragon Style', 'Dragon Ferocity') }); want('Dragon Ferocity', row('Unarmed strike', ['Dragon Style']).dmgParts.reduce((t, p) => t + p.v, 0) - row('Unarmed strike').dmgParts.reduce((t, p) => t + p.v, 0), Math.floor(R.mod.Str / 2));

    mk('Inquisitor', 5, { arms: [['Longsword']] }); want('bane', row('Longsword', ['Bane']).dmg, `1d8 + 2d6 ${sgn(R.mod.Str + 2)}`); want('bane changes nothing when off', row('Longsword').dmg, `1d8 ${sgn(R.mod.Str)}`);
    mk('Inquisitor', 12, { arms: [['Longsword']] }); want('greater bane', row('Longsword', ['Bane']).dmg, `1d8 + 4d6 ${sgn(R.mod.Str + 2)}`);

    mk('Barbarian', 4, { arms: [['+1 furious greatsword', 'two']] }); const f0 = row('+1 furious greatsword'), f1 = row('+1 furious greatsword', ['Rage']);
    want('furious while raging: to hit', f1.its[0] - f0.its[0], 4); want('furious says so when not raging', has(f0, /^Furious/), true); want('and not twice', has(f1, /^Furious/), false);
    mk('Barbarian', 14, { arch: ['Titan Mauler'], arms: [['Greatsword', 'two']] }); want('a greatsword a size larger', row('Greatsword', ['Titanic rage']).dice, '3d6'); want('and as it is', row('Greatsword').dice, '2d6');
    mk('Fighter', 1, { arms: [['Greatsword', 'two']], race: 'Halfling' }); want('small greatsword', row('Greatsword').dice, '1d10');
    mk('Fighter', 1, { arms: [['Greatsword', 'two']] }); C.race.mode = 'custom'; C.race.size = 'Large'; render(); want('large greatsword', row('Greatsword').dice, '3d6');

    mk('Alchemist', 8, { choices: { disc: { 8: 'Fast bombs' } }, feats: feat('Point-Blank Shot', 'Rapid Shot', 'Deadly Aim') }); want('fast bombs', row('Bomb').its.length, 2); want('with Rapid Shot', row('Bomb', ['Rapid Shot']).its.length, 3);
    want('Point-Blank Shot on a bomb', row('Bomb', ['Point-Blank Shot']).its[0] - row('Bomb').its[0], 1); want('no Deadly Aim on a touch attack', row('Bomb', ['Deadly Aim']).its[0], row('Bomb').its[0]);
    mk('Alchemist', 8, { feats: feat('Rapid Shot') }); want('one bomb without the discovery', row('Bomb').its.length, 1); want('even with Rapid Shot', row('Bomb', ['Rapid Shot']).its.length, 1);

    mk('Swashbuckler', 5, { arms: [['Rapier'], ['Greatsword', 'two']] }); want('precise strike says what is not multiplied', has(row('Rapier', ['Precise strike']), /5 of this damage is precision/), true); want('not with a greatsword', row('Greatsword', ['Precise strike']).dmg, row('Greatsword').dmg);

    const warned = () => openItems(R).filter(o => o.id === 'armorprof').map(o => o.title).join();
    mk('Bard', 5, { gear: ['Mithral breastplate'] }); want('a bard in a mithral breastplate', warned(), 'Not proficient with medium armor'); want('which counts as light for the rest', armorWorn(), 'light');
    mk('Ranger', 5, { gear: ['Mithral full plate'] }); want('a ranger in mithral full plate', warned(), 'Not proficient with heavy armor');
    mk('Fighter', 5, { gear: ['Mithral full plate'] }); want('a fighter in it', warned(), ''); mk('Bard', 5, { gear: ['Mithral shirt'] }); want('a mithral shirt is light', warned(), ''); mk('Bard', 5, { gear: ['Elven chain'] }); want('elven chain is light', warned(), '');

    const third = () => openItems(R).filter(o => o.id === 'gambit:3pp').map(o => o.body).join();
    mk('Fighter', 7, { eitr: true, gambit: true, feats: feat('Point-Blank Shot', 'Precise Shot', 'Dodge', 'Shield Focus') }); want('Elephant in the Room feats are allowed', third(), '');
    const tp = [...CLASSES].find(c => (CLS(c).tags || []).includes('third-party')); mk(tp, 3, { eitr: true, gambit: true }); want('other third-party content is not', third().includes(tp), true);
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`attack-rows: ${out.n} checks; ${out.fails.length + errors.length} failures`); await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
