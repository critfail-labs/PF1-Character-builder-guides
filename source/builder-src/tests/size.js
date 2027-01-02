// Size categories from Fine to Colossal: armor, dice, maneuvers, skills, space and reach, loads, weights and prices, spells that
// change the size, polymorph, and the exports. Numbers are the Core Rulebook's tables 6-5, 6-8, 7-4, 8-4 and 9-1 and its FAQ.
// Usage: node tests/size.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const gear = (...l) => C.gear.push(...l.map(item => ({ item, market: 0, how: 'bought', effects: gearEffectGuess(item, ''), note: '' })));
    const weapon = (w, more) => C.attacks.push({ weapon: w, hand: 'one', enh: '', abil: '', dmgAbil: '', atk: '', dmgBonus: '', ...more });
    /** A custom race of that size, Str 14 and Dex 14 after everything the size does. */
    const mk = (cls, level, size, arch = []) => { C = blankFor(cls); C.level = level; C.eitr = false; C.gear = []; C.attacks = []; Object.assign(C.race, { mode: 'custom', name: 'Test', type: 'Humanoid', size, traits: [] }); C.archetypes = arch; ensureLevels(); C.increases = {};
      const m = { Tiny: [2, -2], Small: [2, -2], Large: [-2, 2] }[size] || [0, 0]; Object.assign(C.pointBuy, { Str: 14 + m[0], Dex: 14 + m[1], Con: 12 }); C.race.abilMods = {}; R = calc(); if (R.abil.Str.total !== 14) { C.pointBuy.Str += 14 - R.abil.Str.total; C.pointBuy.Dex += 14 - R.abil.Dex.total; } return go(); };
    const go = () => R = calc();
    const buffs = (...l) => { playState().buffs = l.map(x => typeof x === 'string' ? { n: x } : x); go(); return tableCalc(R); };
    const opt = (...l) => { playState().opts = l; go(); return tableCalc(R); };
    const armor = X => X.ac.parts.filter(p => p.type === 'armor' && p.on !== false).reduce((t, p) => t + p.v, 0);

    // ---- damage dice: the FAQ's chart and the tables
    for (const [d, s, t, l, h] of [['1d4', '1d3', '1d2', '1d6', '1d8'], ['1d6', '1d4', '1d3', '1d8', '2d6'], ['1d8', '1d6', '1d4', '2d6', '3d6'], ['1d10', '1d8', '1d6', '2d8', '3d8'], ['1d12', '1d10', '1d8', '3d6', '4d6'], ['2d4', '1d6', '1d4', '2d6', '3d6'], ['2d6', '1d10', '1d8', '3d6', '4d6'], ['1d3', '1d2', '1', '1d4', '1d6'], ['2d10', '2d8', '2d6', '4d8', '6d8']])
      want(`dice ${d}`, ['Small', 'Tiny', 'Large', 'Huge'].map(x => sizeDice(d, 'Medium', x)).join(), [s, t, l, h].join());
    want('10d6 counts as 8d8', sizeDice('10d6', 'Medium', 'Large'), '12d8'); want('both ends of a double weapon', sizeDice('1d6/1d6', 'Medium', 'Large'), '1d8/1d8'); want('no dice stay', sizeDice('—', 'Medium', 'Large'), '—');
    want('a Small 1d8 is a Medium 1d10', sizeDice('1d8', 'Small', 'Medium'), '1d10');
    // table 6-5, Medium weapon damage to Tiny and Large, for every weapon of the lists that has both printed sizes
    const T65 = { '1d2': ['1', '1d3'], '1d3': ['1', '1d4'], '1d4': ['1d2', '1d6'], '1d6': ['1d3', '1d8'], '1d8': ['1d4', '2d6'], '1d10': ['1d6', '2d8'], '1d12': ['1d8', '3d6'], '2d4': ['1d4', '2d6'], '2d6': ['1d8', '3d6'] };
    for (const w of D.equipment.filter(e => /^weapons-(simple|martial|exotic)$/.test(e.g) && /\(small\).*\(medium\)/.test(e.dmg || ''))) { const x = T65[weaponDice(w, 'Medium')], s = weaponDice(w, 'Small'); if (x && s === sizeDice(weaponDice(w, 'Medium'), 'Medium', 'Small') && x[0] !== '1') want(`table 6-5 ${w.n}`, [weaponDice(w, 'Tiny'), weaponDice(w, 'Large')].join(), x.join()); }
    for (const [size, d] of [['Tiny', '1d4'], ['Small', '1d6'], ['Medium', '1d8'], ['Large', '2d6']]) { mk('Fighter', 1, size); weapon('Longsword'); want(`longsword ${size}`, go().attacks[0].dice, d); }

    // ---- attack, AC, maneuvers, skills, space and reach
    for (const [size, hit, man, stealth, fly, load, space, reach, climb] of [['Tiny', 2, -2, 8, 4, 87, 2.5, 0, 'Dex'], ['Small', 1, -1, 4, 2, 131, 5, 5, 'Str'], ['Medium', 0, 0, 0, 0, 175, 5, 5, 'Str'], ['Large', -1, 1, -4, -2, 350, 10, 5, 'Str']]) {
      mk('Fighter', 4, size); weapon('Longsword'); go(); want(`${size} numbers`, [R.ac.total, R.touch.total, R.ff.total, R.attacks[0].its[0], R.cmb.total, R.cmd.total].join(), [12 + hit, 12 + hit, 10 + hit, 4 + 2 + hit, 4 + 2 + man, 10 + 4 + 2 + 2 + man].join());
      want(`${size} skills`, [R.skill.Stealth.total, R.skill.Fly.total, R.skill.Climb.a, R.skill.Swim.a].join(), [2 + stealth, 2 + fly, climb, climb].join());
      want(`${size} load`, heavyLoadNow(R), load); want(`${size} space and reach`, [R.space, R.reach].join(), [space, reach].join()); }
    mk('Fighter', 1, 'Large'); C.race.traits = [{ n: 'Reach', effect: '' }]; want('Large with the Reach trait', go().reach, 10);
    mk('Fighter', 1, 'Tiny'); C.pointBuy.Str += 10; want('Tiny: Dexterity even when Strength is better', go().skill.Climb.a + R.mod.Str, 'Dex7'); C.skillAbil = { Climb: 'Wis' }; want('the player\'s own pick wins', go().skill.Climb.a, 'Wis'); want('CMB with Dexterity', R.cmb.parts.some(p => /^Dex/.test(p.src)), true);
    gear('Muleback cords'); const withCords = heavyLoadNow(go()); C.gear[0].off = true; want('muleback cords', withCords === r20HeavyLoad(R.abil.Str.total + 8, 'Tiny') && heavyLoadNow(go()) < withCords, true);

    // ---- armor for Tiny creatures
    for (const [item, medium, tiny] of [['Breastplate', 6, 3], ['+1 Breastplate', 7, 4], ['Padded', 1, 0], ['+2 Studded leather', 5, 3], ['Full plate', 9, 4], ['Mithral full plate', 9, 4], ['Celestial Armor', 9, 6], ['Elven Chain', 6, 3], ['Bracers of Armor +4', 4, 4]]) {
      mk('Fighter', 5, 'Medium'); gear(item); want(`${item}, Medium`, armor(go()), medium); mk('Fighter', 5, 'Tiny'); gear(item); want(`${item}, Tiny`, armor(go()), tiny); }
    mk('Fighter', 5, 'Tiny'); gear('+1 Breastplate', '+1 Heavy steel shield'); go(); want('a shield stays whole', R.ac.total, 10 + 2 + 2 + 4 + 3); want('the breakdown says why', R.ac.parts.some(p => /^6 halved/.test(p.say || '')), true); const limits = [R.maxdex, R.acp, R.asf].join(); mk('Fighter', 5, 'Medium'); gear('+1 Breastplate', '+1 Heavy steel shield'); go(); want('maximum Dexterity, check penalty and spell failure don\'t change', limits, [R.maxdex, R.acp, R.asf].join()); mk('Fighter', 5, 'Tiny'); gear('+1 Breastplate', '+1 Heavy steel shield'); go();
    want('the list says so', /halved for your size/.test(gearTags(C.gear[0])) + ' ' + /halved/.test(gearTags(C.gear[1])), 'true false'); want('the switch', /data-p="fullArmor"/.test(gearEditor(C.gear[0], 0, R)) + ' ' + /data-p="fullArmor"/.test(gearEditor(C.gear[1], 1, R)), 'true false');
    C.fullArmor = true; want('a game with the full bonus', armor(go()), 7); want('the switch stays', /data-p="fullArmor"/.test(gearEditor(C.gear[0], 0, R)), true); delete C.fullArmor;
    C.gear[0].effects = 'AC armor +5'; want('a bonus typed in by hand stays', armor(go()), 5);
    mk('Fighter', 5, 'Small'); gear('+1 Breastplate'); want('Small armor is whole, also under Reduce Person', [armor(go()), armor(buffs('Reduce Person'))].join(), '7,7');

    // ---- weight and price
    const w1 = (item, size) => { mk('Fighter', 1, size); gear(item); return gearWeight(C.gear[0]); }, gp1 = (item, size) => { mk('Fighter', 1, size); return priceOf(findItem(item)); };
    for (const [item, ...lb] of [['Full plate', 5, 25, 50, 100], ['Longsword', 2, 2, 4, 8], ['Bedroll', 1.25, 1.25, 5, 5], ['Rope, silk (50 ft.)', 5, 5, 5, 5]]) if (findItem(item)) want(`weight ${item}`, ['Tiny', 'Small', 'Medium', 'Large'].map(s => w1(item, s)).join(), lb.join());
    want('price of full plate', ['Tiny', 'Small', 'Medium', 'Large'].map(s => gp1('Full plate', s)).join(), '750,1500,1500,3000'); want('price of a longsword', ['Tiny', 'Small', 'Medium', 'Large'].map(s => gp1('Longsword', s)).join(), '15,15,15,30'); want('a magic item costs the same', gp1('Cloak of Resistance +1', 'Large'), 1000);

    // ---- growing and shrinking for a while
    mk('Fighter', 4, 'Medium'); weapon('Greatsword', { hand: 'two' }); gear('Breastplate'); go(); const was = R; let X = buffs('Enlarge Person');
    want('Enlarge Person', [X.abil.Str.total, X.abil.Dex.total, X.ac.total - was.ac.total, X.cmb.total - was.cmb.total, X.cmd.total - was.cmd.total, X.attacks[0].dice, X.space, X.reach, X.skill.Stealth.total - was.skill.Stealth.total].join(), '16,12,-2,2,1,3d6,10,10,-5');
    X = buffs('Reduce Person'); want('Reduce Person', [X.abil.Str.total, X.abil.Dex.total, X.cmb.total - was.cmb.total, X.attacks[0].dice, X.skill.Stealth.total - was.skill.Stealth.total].join(), '12,16,-2,1d10,5');
    X = buffs('Enlarge Person', 'Righteous Might'); want('two that enlarge don\'t add up', [X.sizeName, X.attacks[0].dice, X.cmb.parts.filter(p => p.type === 'growth' && p.on !== false).length].join(), 'Large,3d6,1');
    X = buffs('Enlarge Person', 'Reduce Person'); want('one of each cancels', [X.sizeName, X.attacks[0].dice, X.ac.total - was.ac.total].join(), 'Medium,2d6,0');
    mk('Fighter', 4, 'Small'); weapon('Longsword'); X = buffs('Reduce Person'); want('a Small character shrinks to Tiny', [X.sizeName, X.attacks[0].dice, X.skill.Climb.a, X.reach, X.cmb.parts.some(p => /^Dex \(Tiny/.test(p.src))].join(), 'Tiny,1d4,Dex,0,true');
    mk('Fighter', 4, 'Medium'); weapon('Longbow'); weapon('Longsword'); X = buffs('Gravity Bow', 'Lead Blades'); want('one size larger dice', X.attacks.map(a => a.dice).join(), '2d6,2d6');
    mk('Kineticist', 16, 'Medium'); weapon('Longsword'); C.choices = { Kineticist: { utility: { 16: 'Kinetic Form' } } }; if (classStates().some(s => s.n === 'Kinetic form: Huge' && s.has())) { X = opt('Kinetic form: Huge'); want('kinetic form: the body, not the sword', [X.sizeName, X.attacks.find(a => a.label === 'Longsword').dice, X.space].join(), 'Huge,1d8,15'); }

    // ---- polymorph
    mk('Wizard', 9, 'Medium'); X = buffs('Enlarge Person', { n: 'Beast Shape I', pick: 'Small' }); want('no other size spell while polymorphed', [X.sizeName, X.abil.Str.total, X.abil.Dex.total].join(), 'Small,14,16'); const all = buffsOn(); want('and it says so', buffIdle(all[0], all) + buffIdle(all[1], all), 'no effect while Beast Shape I lasts');
    X = buffs({ n: 'Alter Self', pick: 'Medium' }, { n: 'Beast Shape II', pick: 'Large' }); want('the last polymorph counts', [X.sizeName, X.abil.Str.total].join(), 'Large,18');
    mk('Wizard', 9, 'Tiny'); X = buffs({ n: 'Alter Self', pick: 'Medium' }); want('a Tiny caster counts as Small first', [X.sizeName, X.abil.Str.total, X.abil.Dex.total].join(), 'Medium,20,12');
    mk('Druid', 8, 'Tiny'); go(); let F = inForm(wildForm(wildSource(), wildForms().find(f => f.rec && f.rec.size === 'Large' && f.rec.k === 'animal' && f.n === 'Lion'))); want('wild shape of a Tiny druid', [F.abil.Str.total, F.abil.Dex.total, F.space, F.reach].join(), '22,10,10,5');
    mk('Druid', 8, 'Medium'); F = inForm(wildForm(wildSource(), wildForms().find(f => f.n === 'Lion'))); want('of a Medium one', [F.abil.Str.total, F.abil.Dex.total].join(), '18,12'); F = inForm(wildForm(wildSource(), wildForms().find(f => f.n === 'Gorilla'))); want('a gorilla is tall', F.reach, 10);

    // ---- natural attacks
    for (const [size, d] of [['Tiny', '1d4'], ['Small', '1d6'], ['Medium', '1d8'], ['Large', '2d6']]) { mk('Monk', 8, size); C.level = 8; const col = go().attacks.find(a => a.label === 'Unarmed strike'); if (size === 'Medium') want('monk 8', col.dice, '1d10'); else want(`monk 8 ${size}`, col.dice, { Tiny: '1d6', Small: '1d8', Large: '2d8' }[size]); }
    for (const [size, d] of [['Tiny', '1d3'], ['Small', '1d4'], ['Medium', '1d6'], ['Large', '1d8']]) { mk('Shifter', 7, size); want(`shifter claws ${size}`, go().attacks.find(a => a.label === 'Claws (2)').dice, d); }

    // ---- weapons made for another size
    mk('Fighter', 7, 'Medium'); weapon('Large greatsword', { hand: 'two' }); go(); want('Large greatsword', [R.attacks[0].dice, R.attacks[0].its[0]].join(), '3d6,7'); C.attacks[0].atk = -4; go(); want('a penalty typed in counts alone', R.attacks[0].its[0], 5);
    mk('Fighter', 7, 'Medium', ['Titan Fighter']); weapon('Large greatsword', { hand: 'two' }); want('titan fighter 7', go().attacks[0].its[0], 7 + 2 - 2); mk('Barbarian', 9, 'Medium', ['Titan Mauler']); weapon('Large greatsword', { hand: 'two' }); weapon('Large longsword'); go(); want('titan mauler 9', R.attacks.map(a => a.its[0]).join(), '8,11');
    mk('Fighter', 1, 'Small'); weapon('Small longsword'); want('its own size named', go().attacks[0].its[0] + R.attacks[0].dice, '41d6');

    // ---- exports
    mk('Fighter', 5, 'Tiny'); gear('+1 Breastplate', 'Padded'); C.gear[1].off = true; weapon('Longsword'); go();
    want('bonus of armor worn and carried', [gearAcBonus(C.gear[0]), gearAcBonus(C.gear[1])].join(), '4,0');
const F2 = foundryActorDoc(R), F2armor = F2.items.filter(i => i.system.armor).map(i => i.system.armor.value).join(); want('Foundry: armor, size, stature, Climb', [F2armor, F2.system.traits.size, F2.system.traits.stature, F2.system.skills.clm.ability].join(), '4,0,tiny,tall,dex');
    const acs = [...JSON.stringify(r20OfficialDoc(R, null)).matchAll(/_ac_bonus"[^}]*?"current":"?(\d+)/g)].map(m => m[1]); want('Roll20 official sheet: armor', acs.join(), '4,0'); want('Roll20 community sheet: armor', r20CommunityDoc(R) && [...JSON.stringify(r20CommunityDoc(R)).matchAll(/"_ac":"(\d+)","_equipped"/g)].map(m => m[1]).join(), '4,0');
    mk('Fighter', 1, 'Large'); want('Foundry: a race born Large is long', foundryActorDoc(R).system.traits.stature, 'long');
    // ---- companions and familiars
    C.gear = [{ item: '+1 Leather', market: 0, how: 'bought', effects: gearEffectGuess('+1 Leather', ''), forComp: true }]; want('+1 leather barding: +2 on a Tiny creature, +3 on a dog', ['Tiny', 'Small'].map(s => companionGearFx(s).find(e => e.t === 'ac').v).join(), '2,3');
    return { n, fails };
  });
  // the sheet and the Gear tab on a phone
  await page.setViewportSize({ width: 360, height: 740 });
  const wide = await page.evaluate(() => { C = blankFor('Fighter'); Object.assign(C.race, { mode: 'custom', size: 'Tiny', type: 'Humanoid' }); C.gear.push({ item: '+1 Breastplate', market: 1250, how: 'bought', effects: gearEffectGuess('+1 Breastplate', '') }); ensureLevels(); tab = 'gear'; GL.open = C.gear[0]; render();
    const gear = document.documentElement.scrollWidth, label = !!document.querySelector('[data-p="fullArmor"]'); setSheet(true); render(); const line = [...document.querySelectorAll('.sline')].map(x => x.textContent).find(t => /Reach/.test(t)); const sheet = document.documentElement.scrollWidth; setSheet(false); return { gear, sheet, label, line }; });
  out.n += 3; if (wide.gear > 360 || wide.sheet > 360) out.fails.push(`too wide for a phone: ${JSON.stringify(wide)}`); if (!wide.label) out.fails.push('no switch in the gear menu'); if (!/Space 2½ ft \| Reach 0 ft/.test(wide.line || '')) out.fails.push('sheet line: ' + wide.line);
  for (const e of errors) out.fails.push('page error ' + e);
  for (const f of out.fails) console.log('FAIL', f); console.log(`${out.n} checks; ${out.fails.length} failures`);
  await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
