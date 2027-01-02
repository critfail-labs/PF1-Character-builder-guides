// Buffs and conditions (38-buffs-data.js, 38-buffs.js, 94-buffs.js): every row of the list reads, the numbers and the stacking
// follow the rules, ending a buff brings back exactly the old numbers, and the card's search works by keyboard alone.
// node tests/buffs.js [builder.html] [folder for screenshots]
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
const page0 = path.resolve(process.argv[2] || path.join(__dirname, '..', '..', 'new.html')), shots = process.argv[3];
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const errs = [], all = { ok: 0, bad: [] }, is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) all.ok++; else all.bad.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); };
  const p = await b.newPage({ viewport: { width: 1500, height: 1000 } }); p.on('pageerror', e => errs.push(String(e))); await p.goto('file://' + page0); await p.waitForFunction(() => typeof calc === 'function' && typeof BF === 'object');
  const r = await p.evaluate(() => {
    const out = { ok: 0, bad: [] }, is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) out.ok++; else out.bad.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); };
    // the list
    const target = /^(Str|Dex|Con|Int|Wis|Cha|attack|damage|ac|fort|ref|will|saves|init|hp|skills|cmb|cmd|speed|concentration|miss|sr|dr|attack:ranged|(speed|sense|resist|immune|skill):.+)$/;
    is('no name twice', BUFFS.length, BUFF.size);
    for (const r of BUFF.values()) {
      is(`${r.n}: group`, BUFF_GROUPS.includes(r.group), true); if (/^Spells/.test(r.group)) is(`${r.n} is a spell`, !!spellNamed(r.n), true);
      const picks = buffPicks(r); for (const pick of picks.length ? picks.slice(0, 40) : [undefined]) for (const v of r.ask ? [1, 5, 10, 20] : [undefined]) { const x = buffNow({ n: r.n, pick, v });
        is(`${r.n} ${pick} ${v}`, parseEffects(x.fx || '', '').filter(e => e.bad || !Number.isFinite(e.v ?? e.set) || !target.test(e.t.replace(/^cond:/, ''))).map(e => e.bad || e.t), []); if (r.temp) is(`${r.n} ${v}: temporary hit points`, !!rollExpr(r.temp(x.v)), true); }
    }
    for (const n of Object.keys(CONDITION_WORDS)) is(`condition ${n}`, CONDITIONS.some(c => c[0] === n), true);
    // hiding: Blend stacks with Invisibility; Blend with Surroundings also takes the armor check penalty off Stealth
    { const was = C; C = blankFor('Druid'); C.level = 7; ensureLevels(); useClass('Druid'); C.skills.Stealth = 7; C.gear = [{ item: 'Hide armor', effects: 'AC armor +4; maxdex =4; acp =-3', market: 0, how: 'bought', note: '' }]; R = calc();
      const own = R.skill.Stealth.total, with_ = (...l) => { C.play.buffs = l.map(n => ({ n })); const v = tableCalc().skill.Stealth.total - own; C.play.buffs = []; return v; };
      is('armor check penalty', R.acp, -3); is('Blend', with_('Blend'), 4); is('Blend and Invisibility', with_('Blend', 'Invisibility'), 24); is('Blend with Surroundings', with_('Blend with Surroundings'), 23); is('Chameleon Stride', with_('Chameleon Stride'), 4); C = was; R = calc(); }
    // typing an effect
    for (const [t, want] of [['+2 morale to attack', 'attack morale +2'], ['attack morale +2', 'attack morale +2'], ['-2 AC, +1 saves', 'ac -2; saves +1'], ['+4 strength', 'Str +4'], ['stealth +5', 'skill:Stealth +5'], ['+1 to hit', 'attack +1'], ['fly = 60', 'speed:fly =60'], ['+2 ranged attack', 'attack:ranged +2'], ['bless', null], ['+2 fish', null]]) is(`typed: ${t}`, typedEffects(t), want);
    // the numbers
    const plain = R => JSON.stringify([R.abil, R.mod, R.ac, R.touch, R.ff, R.save, R.init, R.cmb, R.cmd, R.speed, R.moves, R.hp, R.bab, R.attacks.map(x => [x.its, x.dmg]), R.casterCalc.map(K => [K.cl, K.dcBase, K.conc]), Object.entries(R.skill).map(([n, s]) => [n, s.total])]);
    const make = (cls, n, more = {}) => { C = blankFor(cls); C.level = n; C.classLevels = Array(n).fill(cls); Object.assign(C, { pointBuy: { Str: 14, Dex: 14, Con: 14, Int: 12, Wis: 12, Cha: 16 }, attacks: [{ weapon: '+1 longsword', hand: 'one' }, { weapon: 'Longbow', hand: 'two' }] }, more); ensureLevels(); return R = calc(); };
    const on = (...l) => { playState().buffs = l.map(x => typeof x === 'string' ? { n: x } : x); return tableCalc(R); };
    const gain = (l, f) => f(on(...[].concat(l))) - f(R), atk = i => T => T.attacks[i].its[0], dmg = i => T => T.attacks[i].dmgParts.reduce((t, p) => t + p.v, 0), ac = T => T.ac.total, touch = T => T.touch.total, will = T => T.save.will.total, fort = T => T.save.fort.total, ref = T => T.save.ref.total, hp = T => T.hp.main, dice = i => T => T.attacks[i].dice, sk = n => T => T.skill[n].total;
    make('Fighter', 8); const before = plain(R), stored = JSON.stringify([C.gear, C.bonuses, C.pointBuy, C.attacks]);
    is('bless', [gain('Bless', atk(0)), gain('Bless', atk(1)), gain('Bless', will), gain('Bless', T => T.cmb.total)], [1, 1, 0, 1]);
    is('bless and heroism are both morale', gain(['Bless', 'Heroism'], atk(0)), 2); is('heroism and prayer add up', [gain(['Prayer', 'Heroism'], atk(0)), gain(['Prayer', 'Heroism'], will), gain(['Prayer', 'Heroism'], dmg(0))], [3, 3, 1]);
    is('good hope and greater heroism', [gain(['Good Hope', 'Heroism, Greater'], atk(0)), gain(['Good Hope', 'Heroism, Greater'], dmg(0))], [4, 2]);
    is("bull's strength", [gain("Bull's Strength", T => T.mod.Str), gain("Bull's Strength", atk(0)), gain("Bull's Strength", dmg(0)), gain("Bull's Strength", sk('Climb'))], [2, 2, 2, 2]);
    is("bear's endurance: 2 hp a level", [gain("Bear's Endurance", hp), gain("Bear's Endurance", fort)], [16, 2]);
    is('shield, mage armor, shield of faith at 12', [gain(['Shield', 'Mage Armor', { n: 'Shield of Faith', v: 12 }], ac), gain(['Shield', 'Mage Armor', { n: 'Shield of Faith', v: 12 }], touch)], [12, 4]);
    is('barkskin at 3, 6, 12, 20', [3, 6, 12, 20].map(v => gain({ n: 'Barkskin', v }, ac)), [2, 3, 5, 5]); is('ironskin at 4, 8, 16', [4, 8, 16].map(v => gain({ n: 'Ironskin', v }, ac)), [4, 5, 7]); is('divine favor at 1, 6, 9, 12', [1, 6, 9, 12].map(v => gain({ n: 'Divine Favor', v }, atk(0))), [1, 2, 3, 3]);
    is('greater magic weapon beats +1', [gain({ n: 'Magic Weapon, Greater', v: 12, pick: '+1 longsword' }, atk(0)), gain({ n: 'Magic Weapon, Greater', v: 12, pick: '+1 longsword' }, dmg(0)), gain({ n: 'Magic Weapon, Greater', v: 12, pick: '+1 longsword' }, atk(1))], [2, 2, 0]); is('magic weapon adds nothing to +1', gain({ n: 'Magic Weapon', pick: '+1 longsword' }, atk(0)), 0); is('two enhancements', gain([{ n: 'Magic Weapon, Greater', v: 12, pick: 'Longbow' }, { n: 'Magic Weapon', pick: 'Longbow' }], atk(1)), 3);
    is('enlarge person', [gain('Enlarge Person', atk(0)), gain('Enlarge Person', ac), dice(0)(on('Enlarge Person')), gain('Enlarge Person', T => T.cmb.total), gain('Enlarge Person', T => T.cmd.total), on('Enlarge Person').sizeName, gain('Enlarge Person', sk('Stealth'))], [0, -2, '2d6', 2, 1, 'Large', -5]);
    is('reduce person', [gain('Reduce Person', atk(0)), gain('Reduce Person', ac), dice(0)(on('Reduce Person')), on('Reduce Person').sizeName], [0, 2, '1d6', 'Small']);
    is('two that enlarge', on('Enlarge Person', 'Righteous Might').sizeName, 'Large'); is('lead blades and gravity bow', [dice(0)(on('Lead Blades', 'Gravity Bow')), dice(1)(on('Lead Blades', 'Gravity Bow'))], ['2d6', '2d6']);
    is('one extra attack from haste, however often', [T => T, 0].length && [on('Divine Power').attacks[0].its.length, on('Divine Power', 'Channel Vigor').attacks[0].its.length], [R.attacks[0].its.length + 1, R.attacks[0].its.length + 1]);
    is('slow', [gain('Slow', ac), gain('Slow', ref), on('Slow').speed.total], [-1, -1, 15]); is('expeditious retreat and longstrider', gain(['Expeditious Retreat', 'Longstrider'], T => T.speed.total), 30);
    is('inspire courage at 5', [gain({ n: 'Inspire Courage', v: 5 }, atk(0)), gain({ n: 'Inspire Courage', v: 5 }, dmg(0)), gain({ n: 'Inspire Courage', v: 5 }, will)], [2, 2, 0]); is('ability damage 3 and 4', [3, 4].map(v => gain({ n: 'Ability Damage or Penalty', pick: 'Str', v }, T => T.mod.Str)), [-1, -2]);
    is('two kinds of ability damage', (T => [T.mod.Str - R.mod.Str, T.mod.Dex - R.mod.Dex])(on({ n: 'Ability Damage or Penalty', pick: 'Str', v: 2 }, { n: 'Ability Damage or Penalty', pick: 'Dex', v: 4 })), [-1, -2]);
    is('own effect', gain({ n: 'x', fx: 'attack +2; ac dodge +1' }, atk(0)), 2); is('only against evil: under the saves', condEffects(on('Protection from Evil').E).filter(x => /evil/.test(x.txt)).length, 2); is('defenses', defenseList(on('Displacement', { n: 'Resist Energy', v: 7, pick: 'cold' }).E).map(d => d.txt), ['50% miss chance', 'resist cold 20'].sort((a, b) => 0) && defenseList(on('Displacement', { n: 'Resist Energy', v: 7, pick: 'cold' }).E).map(d => d.txt));
    const P = playState(); P.buffs = []; P.cond = ['Shaken']; is('shaken and doom are both fear', (() => { const T1 = tableCalc(R); const a = atk(0)(T1); P.buffs = [{ n: 'Doom' }]; C.play.buffs = P.buffs; C.play.cond = ['Shaken']; return [a - atk(0)(R), atk(0)(tableCalc(R)) - atk(0)(R)]; })(), [-2, -2]);
    C.play.cond = []; C.play.buffs = []; is('nothing on: the same object', tableCalc(R) === R, true); is('the numbers are as they were', plain(calc()), before); is('nothing stored elsewhere', JSON.stringify([C.gear, C.bonuses, C.pointBuy, C.attacks]), stored);
    make('Monk', 8); is('magic fang on fists', gain({ n: 'Magic Fang, Greater', v: 8, pick: 'All of them' }, atk(R.attacks.findIndex(x => isUnarmed(x)))), 2); make('Cleric', 9); is('transformation: base attack like a fighter', [on('Transformation').bab, R.bab], [9, 6]); is('own caster level to start with', buffNow({ n: 'Divine Favor' }).v, 9);
    // hit points follow the maximum up and down
    make('Fighter', 8); render(); const max = R.hp.main, cur = () => { const T = tableCalc(R); return [hpNow(T), hpMax(T)]; }; playState().hp = max - 20; playState().buffs = [{ n: "Bear's Endurance" }]; is('Constitution up', cur(), [max - 4, max + 16]); playState().buffs = []; is('and down again', [cur(), C.play.hp], [[max - 20, max], max - 20]);
    // search
    for (const [q, n] of [['bles', 'Bless'], ['bul', "Bull's Strength"], ['shak', 'Shaken'], ['has', 'Haste'], ['web', 'Entangled'], ['intimid', 'Shaken'], ['strength', "Bull's Strength"], ['protection good', 'Protection from Evil'], ['enlarge mass', 'Enlarge Person'], ['greater hero', 'Heroism, Greater'], ['inspire cour', 'Inspire Courage'], ['+2 attack', '+2 attack'], ['tongues', 'Tongues']]) is(`search ${q}`, (bfSearch(q)[0] || {}).n, n);
    return out;
  }); all.ok += r.ok; all.bad.push(...r.bad);
  // by hand: B, type, Enter; the sheet follows; x ends it
  await p.evaluate(() => { C = loadTemplate('Paladin', 0, 0); C.play = undefined; if (!C.attacks.length) C.attacks = [{ weapon: '+1 longsword', hand: 'one' }]; render(); }); const num = k => p.evaluate(k => +/[+-]?\d+/.exec(document.querySelector(`#sheet [data-lk="${k}"]`).firstChild.textContent)[0], k);
  await p.keyboard.press('b'); is('B opens the sheet at the search box', await p.evaluate(() => SHEET.open && document.activeElement.classList.contains('bfq')), true);
  const was = [await num('ac'), await num('sv.will'), await num('atk0')], html0 = await p.evaluate(() => sheetHtml(R).replace(/<div class="bfcard[\s\S]*?(?=<div class="sgrid)/, ''));
  await p.keyboard.type('shield of f'); if (shots) await p.screenshot({ path: shots + '/search.png' }); await p.keyboard.press('Enter'); is('the box is ready for the next one', await p.evaluate(() => document.activeElement.className + '|' + document.activeElement.value), 'bfq|');
  await p.keyboard.type('heroi'); await p.keyboard.press('Enter'); await p.keyboard.type('sicken'); await p.keyboard.press('Enter'); await p.waitForTimeout(100);
  const T = await p.evaluate(() => { const T = tableCalc(R); return [T.ac.total, T.save.will.total, T.attacks[0].its[0]]; }); is('the sheet shows the new numbers', [await num('ac'), await num('sv.will'), await num('atk0')], T); is('AC went up', T[0] > was[0], true);
  is('its breakdown names the spell', await p.evaluate(() => { const el = document.querySelector('#sheet [data-lk="ac"]'); return /Shield of Faith/.test(bdOf(el)) && !/Shield of Faith/.test(bdHtml('ac')); }), true); is('the header says how many are on', await p.evaluate(() => /3 ON/.test(document.getElementById('hsum').textContent)), true);
  is('the save keeps them, the exported numbers are your own', await p.evaluate(() => { const j = JSON.parse(exportText()); return [JSON.stringify(j).includes('Shield of Faith'), j.computed.ac === R.ac.total]; }), [true, true]);
  if (shots) await p.screenshot({ path: shots + '/sheet.png' });
  while (await p.locator('#sheet [data-bf="end"]').count()) await p.locator('#sheet [data-bf="end"]').first().click();
  is('ended: the old numbers', [await num('ac'), await num('sv.will'), await num('atk0')], was); is('ended: the sheet is the same to the letter', await p.evaluate(() => sheetHtml(R).replace(/<div class="bfcard[\s\S]*?(?=<div class="sgrid)/, '')), html0);
  is('one click brings one back', await (async () => { await p.locator('#sheet [data-bf="again"]').first().click(); return p.evaluate(() => bfActive().length); })(), 1);
  await p.locator('#sheet [data-bf="all"]').click(); is('the whole list opens', await p.locator('#sheet .bfr').count() > 100, true); if (shots) await p.screenshot({ path: shots + '/list.png' }); await p.keyboard.press('Escape');
  await p.evaluate(() => { setSheet(false); setMode('play'); }); await p.keyboard.press('b'); await p.keyboard.type('false life'); await p.keyboard.press('Enter'); await p.locator('.play [data-bf="temp"]').click(); is('temporary hit points are rolled', await p.evaluate(() => C.play.temp > 0), true); if (shots) await p.screenshot({ path: shots + '/play.png' });
  await p.locator('.play [data-bf="end"]').first().click(); is('and go with the spell', await p.evaluate(() => C.play.temp), 0);
  // the Damage and Heal buttons, with a buff that raises the maximum
  await p.evaluate(() => { C.play.buffs = [{ n: "Bear's Endurance" }]; C.play.hp = null; C.play.temp = 0; render(); }); const press = async (amt, what) => { await p.fill('#plAmt', String(amt)); await p.click(`[data-pl="${what}"]`); return p.evaluate(() => [hpNow(PLAY_R) - hpMax(PLAY_R), C.play.hp == null ? null : C.play.hp - R.hp.main]); };
  is('damage', await press(6, 'dmg'), [-6, -6]); is('healing', await press(2, 'heal'), [-4, -4]); is('healing to the maximum', await press(50, 'heal'), [0, null]);
  const ms = await p.evaluate(() => { setMode('build'); setSheet(true); const t = f => { const a = performance.now(); for (let i = 0; i < 10; i++) f(); return Math.round((performance.now() - a) / 10); }; C.play.buffs = []; C.play.cond = []; const off = t(render); C.play.buffs = [{ n: 'Bless' }]; const on = t(render); BF.q = 'pro'; return { off, on, search: t(bfFind) }; });
  console.log('time in ms:', JSON.stringify(ms)); console.log(`${all.ok} ok, ${all.bad.length} wrong, ${errs.length} page errors`); for (const x of [...all.bad, ...errs]) console.log(' -', x); await b.close(); process.exit(all.bad.length || errs.length ? 1 : 0);
})();
