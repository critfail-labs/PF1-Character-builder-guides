// Numbers and warnings a review found missing: check penalty of armor without proficiency, a bow in "two hands", overspent
// point buy, spells of another class, whole skill ranks, a character without a weapon. Usage: node tests/rule-warnings.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const page = await browser.newPage({ viewport: { width: 1500, height: 900 } }); page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const ev = (f, a) => page.evaluate(f, a);
  await ev(() => { hideStartBar(); window.wear = (...l) => { C.gear = l.map(item => ({ item, market: 0, how: 'bought', effects: gearEffectGuess(item) })); render(); return { atk: R.attacks[0].its[0], cmb: R.cmb.total, pen: R.acpAttack, issue: openItems(R).some(o => o.id === 'armorprof') }; };
    window.row = (weapon, hand, more) => Object.assign({ weapon, hand, abil: '', dmgAbil: '', enh: '' }, more); });

  // armor without proficiency
  const w = await ev(() => { C = blankFor('Wizard'); C.level = 2; C.pointBuy.Dex = 12; C.attacks = [row('Dagger', 'one', { abil: 'Dex' })]; tab = 'gear'; return { none: wear(), plate: wear('Full plate'), both: wear('Full plate', 'Heavy steel shield'), shield: wear('Heavy steel shield'), shirt: wear('Mithral shirt') }; });
  ok('a wizard with a dagger', w.none.atk === 2 && w.none.pen === 0, w.none); ok('in full plate: 6 less, on maneuvers too, and a ruling', w.plate.atk === -4 && w.plate.cmb === w.none.cmb - 6 && w.plate.issue, w.plate);
  ok('with a shield as well: both count', w.both.atk === -6, w.both); ok('the shield alone', w.shield.atk === 0, w.shield); ok('no penalty without a check penalty', w.shirt.atk === 2 && !w.shirt.issue, w.shirt);
  ok('the breakdown names it', await ev(() => { wear('Full plate'); return R.attacks[0].parts.some(p => p.v === -6 && /check penalty/.test(p.src)); }));
  const f = await ev(() => { C = blankFor('Fighter'); C.attacks = [row('Longsword', 'one')]; const a = wear().atk, b = wear('Full plate', 'Heavy steel shield'); C = blankFor('Cleric'); C.attacks = [row('Longsword', 'one')]; const c = wear().atk, d = wear('Full plate', 'Heavy steel shield'); C = blankFor('Barbarian'); C.attacks = [row('Longsword', 'one')]; return { a, b, c, d, tower: [wear().atk, wear('Chain shirt', 'Tower shield')] }; });
  ok('trained: nothing lost', f.a === f.b.atk && f.b.pen === 0, f); ok('a cleric knows the shield but not the plate: only the plate counts', f.d.atk === f.c - 6, f); ok('a barbarian with a tower shield: only the shield counts', f.tower[1].atk === f.tower[0] - 10, f.tower);

  // Foundry takes this penalty off by itself: the file must not take it off twice
  const fv = await ev(() => { const one = (...l) => { wear(...l); const doc = foundryActorDoc(R), a = doc.items.find(i => i.type === 'attack'), pen = fvUntrained(doc.items, doc.system.traits.armorProf); return [pen, +(a.system.actions[0].attackBonus || 0) + pen, fvTotals(doc).cmb - R.cmb.total]; };
    C = blankFor('Wizard'); C.level = 2; C.pointBuy.Dex = 12; C.attacks = [row('Dagger', 'one', { abil: 'Dex' })]; const o = [one(), one('Full plate'), one('Masterwork full plate')]; C.feats.c1 = 'Light Armor Proficiency'; o.push(one('Studded leather')); return o; });
  ok('the Foundry file: the penalty once', JSON.stringify(fv) === '[[0,0,0],[-6,-6,0],[-5,-5,0],[0,0,0]]', fv);

  // Strength on damage: 16 after race
  const dmg = (...a) => ev(a => { C = blankFor('Fighter'); C.pointBuy.Str = 14; C.attacks = [row(...a)]; render(); return R.attacks[0].dmg; }, a);
  ok('a composite longbow in two hands', await dmg('Composite longbow (+2 Str)', 'two') === '1d8 +2', await dmg('Composite longbow (+2 Str)', 'two')); ok('a javelin in two hands', await dmg('Javelin', 'two') === '1d6 +3'); ok('a greatsword', await dmg('Greatsword', 'two') === '2d6 +4'); ok('a longsword in two hands', await dmg('Longsword', 'two') === '1d8 +4');
  ok('a sling in the off hand', await dmg('Sling', 'off') === '1d4 +1');

  // point buy
  const pb = v => ev(v => { C = blankFor('Fighter'); ABIL.forEach((a, i) => { C.pointBuy[a] = v[i]; }); render(); return { spent: pbSpent(C.pointBuy), todo: stepTodos(R, []).abil, issue: (openItems(R).find(o => o.id === 'pointbuy') || {}).title || '' }; }, v);
  const over = await pb([18, 18, 18, 10, 10, 10]); ok('overspent: a mistake in Rulings and in the steps', over.spent === 51 && /51 of 25/.test(over.issue) && over.todo.some(t => !t.done && /26 over/.test(t.t)), over);
  const under = await pb([14, 10, 10, 10, 10, 10]); ok('unspent: only something left to do', !under.issue && under.todo.some(t => !t.done && /^Spend/.test(t.t)), under); const even = await pb([18, 14, 14, 8, 10, 10]); ok('spent to the point', even.spent === 25 && !even.issue && even.todo.every(t => t.done), even);
  ok('a score points cannot buy', /Dex/.test((await pb([10, 20, 10, 10, 10, 10])).issue));

  // spells of another class
  const sp = (cls, level, spells, more) => ev(([cls, level, spells, more]) => { C = Object.assign(blankFor(cls), more); C.level = level; C.pointBuy.Int = C.pointBuy.Wis = C.pointBuy.Cha = 18; ensureLevels(); tab = 'spells'; R = calc(); const K = R.casterCalc[0]; C[K.SB.spont ? K.store.spells : K.store.prepared] = spells; render();
    const o = openItems(R).find(x => x.id.startsWith('offlist:')); return { why: offListSpells(R.casterCalc[0]), label: o && o.label, chips: [...document.querySelectorAll('#view :is(.chip,.slotrow) .bad')].map(x => x.textContent), todo: stepTodos(R, []).spells.some(t => /not a spell/.test(t.t)) }; }, [cls, level, spells, more || {}]);
  const cure = await sp('Wizard', 6, { 3: ['Cure Serious Wounds', 'Fireball'] }); ok('a cure on a wizard: marked, in Rulings and in the steps', cure.why.length === 1 && cure.why[0][0] === 'Cure Serious Wounds' && cure.label === 'CHECK' && cure.chips.length === 1 && cure.todo, cure);
  ok('a cleric may', !(await sp('Cleric', 6, { 3: ['Cure Serious Wounds'] })).why.length); ok('a spell in too low a row', /3rd-level/.test(((await sp('Wizard', 6, { 1: ['Fireball'] })).why[0] || [])[1])); ok('a metamagic spell in a higher row', !(await sp('Wizard', 10, { 5: ['Fireball (empowered)'], 3: ['Magic Missile'] })).why.length);
  ok('a domain spell of the cleric', !(await sp('Cleric', 6, { 3: ['Fireball'] }, { domains: ['Fire', 'Sun'] })).why.length); ok('the same without the domain', (await sp('Cleric', 6, { 3: ['Fireball'] }, { domains: ['Good', 'Sun'] })).why.length === 1);
  ok('an archetype that adds to the list', !(await sp('Druid', 4, { 1: ['Enlarge Person'] }, { archetypes: ['Goliath Druid'] })).why.length); ok('a spell the builder does not know is left alone', !(await sp('Wizard', 6, { 3: ['Aunt May\'s Soup'] })).why.length);
  const dreamed = await sp('Cleric', 9, { 3: ['Fireball'] }, { feats: { c1: 'Dreamed Secrets' } }); ok('a feat that may allow it makes it a question', dreamed.label === 'ASK YOUR GM', dreamed);

  // skill ranks
  await ev(() => { C = blankFor('Rogue'); C.level = 5; ensureLevels(); tab = 'skills'; render(); }); const box = page.locator('[data-p="skills.Acrobatics"]'), type = async v => { await box.fill(v); await box.press('Tab'); return [await box.inputValue(), await ev(() => ranksIn('Acrobatics'))].join('|'); };
  ok('-3 ranks', await type('-3') === '0|0', await box.inputValue()); ok('2.5 ranks', await type('2.5') === '2|2'); ok('4 ranks', await type('4') === '4|4'); ok('emptied', await type('') === '|0');
  ok('an older save with odd ranks', await ev(() => { const c = fromSaved(Object.assign(JSON.parse(JSON.stringify(C)), { skills: { Climb: -3, Swim: 2.5, Bluff: 4, Heal: '' } })); return JSON.stringify(c.skills) === '{"Climb":0,"Swim":2,"Bluff":4,"Heal":""}'; }));

  // no weapon
  const arms = await ev(() => { const todo = () => stepTodos(R, []).gear.some(t => /no attack/.test(t.t)); C = blankFor('Fighter'); render(); const a = todo(); C.attacks = [row('Club', 'one')]; render(); const b = todo(); C = blankFor('Monk'); render(); const c = todo(); C = blankFor('Wizard'); render(); return [a, b, c, todo()]; });
  ok('no attack: something to do for a fighter, not for a monk or a wizard', JSON.stringify(arms) === '[true,false,false,false]', arms);
  const gun = await ev(() => { C = blankFor('Gunslinger'); render(); const k = classKits('Gunslinger', 1)[0], l = k.lines.find(x => x.weapon === 'main'); kitBuy(k); render(); return [l.name, l.gp, R.attacks[0] && R.attacks[0].label, C.gear.find(g => g.item === l.name).note, R.wealth.left >= 0]; });
  ok('the first gun of a gunslinger comes with the kit, free', gun[0] === 'Pistol' && gun[1] === 0 && gun[2] === 'Pistol' && /Battered/.test(gun[3]) && gun[4], gun);
  ok('no page errors', !errors.length, errors); console.log(`rule-warnings: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
