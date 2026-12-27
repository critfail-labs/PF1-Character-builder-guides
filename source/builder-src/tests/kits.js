// Gear kits check (67-kits.js, 67-kits-data.js): every kit priced and legal, then the card on the Gear tab.
// Usage: node kits.js "<page.html>" [folder for screenshots]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
let pass = 0; const bad = [];
const ok = (name, cond, info) => { if (cond) pass++; else { bad.push(name); console.log('FAIL', name, info === undefined ? '' : JSON.stringify(info)); } };
// Weapons and armor a kit may hold although the class alone isn't proficient: the blurb says what grants it.
const GRANTED = {
  'Arcanist: Blade adept': 'archetype', 'Inquisitor: Judge with a greatsword': 'deity or feat', 'Monk: Zen archer': 'archetype', 'Oracle: Battle oracle': 'mystery',
  'Occultist: Battle host': 'archetype', 'Magus: Strength blade': 'medium armor from level 7', 'Wizard: Eldritch knight': 'a martial class level',
};
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1300, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const shot = async n => { if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], n + '.png') }); };

  // 1. the data: every class, every theme, every level
  const D1 = await page.evaluate(granted => {
    const out = [], missing = Object.keys(D.classes).filter(c => !D.classes[c].reqs && !CLASS_KITS[c]); let n = 0;
    for (const [cls, themes] of Object.entries(CLASS_KITS)) {
      if (themes.length < (CLS(cls).npc ? 1 : 3) || themes.length > 6) out.push(`${cls}: ${themes.length} themes`);
      if (!themes.some(t => t.s === 5)) out.push(`${cls}: nothing with five stars`);
      const paths = (D.guides[cls] || []).flatMap(g => (g.build_paths || g.builds || []).map(b => b.n));
      const profs = lc((/Weapon and Armor Proficienc[^\n]*/.exec(D.classes[cls].text || '') || [''])[0]);
      for (const lv of KIT_TIERS) {
        C = blankFor(cls); C.level = lv; ensureLevels(); render(); const B = kitBudget(cls, lv);
        for (const k of classKits(cls, lv)) {
          n++; const id = `${cls} L${lv} ${k.n}`, say = x => out.push(id + ': ' + x);
          for (const l of k.lines) if (l.bad) say(`${l.name}: ${l.bad}`);
          if (!k.t || !(k.s >= 1 && k.s <= 5)) say('no blurb or stars');
          if (k.gp > B) say(`costs ${k.gp}, more than ${B}`);
          if (lv > 1 && k.gp < B * (CLS(cls).npc ? 0.5 : 0.7)) say(`uses only ${Math.round(100 * k.gp / B)}% of ${B}`);
          if (lv > 1) for (const l of k.lines) if (l.gp / l.qty > B / 2) say(`${l.name} is over half the money`);
          const slots = {}, seen = new Set(), shares = /Summoner|Spiritualist/.test(cls);
          for (const l of k.lines) {
            const s = l.rec && lc(l.rec.slot || ''); if (s && !/none|quality|armor|shield/.test(s) && !/saddle/i.test(l.name)) (slots[(l.comp && !shares ? 'companion ' : '') + s] = slots[(l.comp && !shares ? 'companion ' : '') + s] || []).push(l.name);
            const key = l.name + !!l.comp; if (seen.has(key) && l.weapon !== 'off') say('twice: ' + l.name); seen.add(key);
            if (cls !== 'Commoner' && !l.comp && l.rec && (l.weapon || l.arms) && !granted[`${cls.replace(/ \(Unchained\)/, '')}: ${k.n}`]) {
              const g = l.rec.g, kind = g === 'armor-shield' ? (/buckler/i.test(l.rec.n) ? 'buckler' : 'shield') : /^armor-/.test(g) ? g.slice(6) + ' armor' : l.rec.n;
              if (proficientWith(kind, () => false) !== true && !(l.weapon && (profs.includes(lc(l.rec.n).replace('composite ', '')) || (/firearm/.test(g) && /firearms/.test(profs))))) say('not proficient: ' + l.name);
            }
          }
          for (const [s, l] of Object.entries(slots)) if (l.length > (/ring$/.test(s) ? 2 : 1)) say(`same body slot (${s}): ${l.join(' + ')}`);
        }
      }
    }
    C = blankFor('Fighter'); render();
    const plainKits = [...generalKits(), ...standardKits()]; for (const k of plainKits) for (const l of k.lines) if (l.bad) out.push(`${k.n}: ${l.name}: ${l.bad}`);
    const m = generalKits().find(k => k.id === 'general:month');
    return { out, missing, n, general: plainKits.length, month: { gp: m.gp, wt: m.wt, pack: m.pack, food: m.lines.find(l => /rations/.test(l.name)).qty } };
  }, GRANTED);
  ok(`all ${D1.n} class kits legal and in budget`, !D1.out.length, D1.out); ok('every base class has kits', !D1.missing.length, D1.missing);
  ok('a month of food in the month kit', D1.month.food === 30 && D1.month.gp > 0 && D1.month.wt > 0 && D1.month.pack > 0, D1.month);

  // 2. the card
  const set = (cls, lv) => page.evaluate(([c, l]) => { C = blankFor(c); C.level = l; ensureLevels(); PREFS.plain = false; KT.open = null; KT.group = 'class'; KT.tier = 0; KT.show.clear(); KT.msg = ''; tab = 'gear'; render(); }, [cls, lv]);
  const state = () => page.evaluate(() => ({ gear: C.gear.map(g => g.item), kits: [...new Set(C.gear.map(g => g.kit).filter(Boolean))], attacks: C.attacks.map(a => a.weapon + '|' + a.hand), spent: Math.round(C.gear.reduce((t, g) => t + +g.market, 0)) }));
  await set('Fighter', 8); await shot('fighter-8');
  ok('opens by itself while the gear list is empty', await page.locator('#kitCard[open]').count() === 1);
  ok('the level button follows the character', await page.locator('#kitCard [data-kit=tier].on').innerText().then(t => /Level 8/.test(t)));
  const stars = await page.locator('#kitCard .kit .stars').evaluateAll(l => l.map(e => +e.getAttribute('aria-label')[0])); ok('best stars first', stars.length >= 3 && stars.every((s, i) => !i || s <= stars[i - 1]), stars);
  await page.locator('#kitCard [data-kit=show]').first().click(); ok('contents list items, cost and weight', await page.locator('.kitlist tr').count() > 5); await shot('contents');
  await page.locator('#kitCard [data-kit=add]').first().click(); const one = await state();
  ok('adding fills gear and one attack', one.kits.length === 1 && one.gear.length > 6 && one.attacks.length === 1, one); await shot('added');
  await page.locator('#kitCard [data-kit=add]').first().click(); const two = await state();
  ok('a second class kit replaces the first', two.kits.length === 1 && two.kits[0] !== one.kits[0] && two.attacks.length === 1, two);
  await page.locator('#bUndo').click(); ok('undo brings the first kit back', JSON.stringify(await state()) === JSON.stringify(one));
  await page.locator('#kitCard [data-kit=drop]').first().click(); const none = await state(); ok('remove takes it all off', !none.gear.length && !none.attacks.length, none);

  // owned items, better grades, standard and travel kits next to a class kit
  await page.evaluate(() => { C.gear = [{ item: 'Cloak of Resistance +5', market: 25000, how: 'bought', effects: '', note: '' }, { item: 'Ring of Protection +1', market: 2000, how: 'bought', effects: '', note: '' }]; KT.open = true; KT.group = 'standard'; KT.tier = 12; render(); });
  await page.locator('#kitCard [data-kit=add]').first().click(); const st = await state();
  ok('keeps the better cloak, replaces the weaker ring', st.gear.filter(g => /Cloak of Resistance/.test(g)).join() === 'Cloak of Resistance +5' && st.gear.filter(g => /Ring of Protection/.test(g)).join() === 'Ring of Protection +2', st.gear); await shot('standard');
  await page.evaluate(() => { KT.group = 'general'; render(); }); await page.locator('#kitCard [data-kit=add]').first().click();
  ok('a travel kit sits beside it', (await state()).kits.length === 2); await shot('general');
  const eff = await page.evaluate(() => { C = blankFor('Fighter'); C.level = 8; ensureLevels(); render(); const ac = R.ac.total ?? R.ac, sv = JSON.stringify(R.save); kitAdd(classKits('Fighter', 8)[0]); render(); return { ac, now: R.ac.total ?? R.ac, saves: sv !== JSON.stringify(R.save), arms: C.gear.filter(g => g.made).map(g => g.item + ' / ' + g.effects) }; });
  ok('the kit changes AC and saves', JSON.stringify(eff.ac) !== JSON.stringify(eff.now) && eff.saves, eff);
  const sp = await page.evaluate(() => { C = blankFor('Cleric'); C.level = 12; ensureLevels(); C.race.mode = 'standard'; C.race.std = 'Human'; render(); const bare = R.speed.total ?? R.speed; kitAdd(classKits('Cleric', 12).find(k => k.lines.some(l => /mithral/.test(l.name)))); render(); return { bare, now: R.speed.total ?? R.speed }; });
  ok('a mithral breastplate does not slow you', sp.bare === sp.now, sp);
  const wt = await page.evaluate(() => { C = blankFor('Fighter'); render(); kitAdd(generalKits().find(k => k.id === 'general:month')); return C.gear.reduce((t, g) => t + gearWeight(g), 0); }); ok('rows carry their weight', wt > 100, wt);

  // amounts: minus, typed number and plus on each item, before and after adding
  const month = () => page.evaluate(() => { const k = kitNow(generalKits().find(k => k.id === 'general:month')), q = n => (k.lines.find(l => l.name === n) || {}).qty, row = n => C.gear.find(g => gearName(g) === n) || {};
    return { gp: k.gp, pack: k.pack, food: q('Trail rations'), tent: q('Tent (small)'), row: row('Trail rations').item, cost: row('Trail rations').market, tentRow: !!row('Tent (small)').item, rows: C.gear.length, left: R.wealth.left }; });
  const step = (n, what) => page.locator(`#kitCard .kitstep [data-id="general:month"][aria-label="${what}: ${n}"]`);
  await set('Fighter', 8); await page.evaluate(() => { KT.group = 'general'; KT.show.add('general:month'); render(); }); const m0 = await month();
  await step('Trail rations', 'One more').click(); await step('Trail rations', 'One more').click(); const m1 = await month();
  ok('plus raises the amount, price and weight, not the gear list', m1.food === 32 && m1.gp === m0.gp + 1 && m1.pack === m0.pack + 2 && !m1.rows, [m0, m1]);
  await step('Trail rations', 'Amount').click(); await page.keyboard.type('10'); const m2 = await month(); ok('the price follows while typing', m2.food === 10 && m2.gp === m0.gp - 10, m2);
  await step('Tent (small)', 'One less').click(); const m3 = await month(); await shot('amounts');
  ok('a press straight after typing still counts; at 0 the item stays listed as left out', m3.tent === 0 && m3.gp === m2.gp - 10 && await page.locator('.kitout', { hasText: 'Tent (small)' }).innerText().then(t => /left out/.test(t)), m3);
  await step('Tent (small)', 'One less').click({ force: true }); ok('never below 0', (await month()).tent === 0);
  await page.locator('[data-kit=add][data-id="general:month"]').click(); const m4 = await month();
  ok('Add to gear buys the chosen amounts and spends that much', m4.row === 'Trail rations ×10' && m4.cost === 5 && !m4.tentRow && m4.rows === 27 && Math.abs(m0.left - m4.left - m3.gp) < 0.01 && m4.gp === m3.gp, m4);
  await step('Tent (small)', 'One more').click(); await step('Trail rations', 'One less').click(); const m5 = await month(); ok('plus and minus on an added kit change the gear list', m5.tentRow && m5.row === 'Trail rations ×9' && m5.cost === 4.5 && Math.abs(m4.left - m5.left - 9.5) < 0.01, m5);
  await page.locator('[data-kit=drop][data-id="general:month"]').click(); const m6 = await month(); ok('taking the kit off gives the gold back and keeps the amounts', !m6.rows && Math.abs(m6.left - m0.left) < 0.01 && m6.food === 9, m6);
  await page.locator('[data-kit=reset][data-id="general:month"]').click(); ok('Reset amounts', (await month()).gp === m0.gp);
  const zero = await page.evaluate(() => { const k = generalKits().find(k => k.id === 'general:month'); k.lines.forEach((l, i) => kitSetAmount(k, i, 0)); render(); const b = document.querySelector('[data-kit=add][data-id="general:month"]').disabled; C = blankFor('Fighter'); render(); return [b, kitNow(k).gp === k.gp]; });
  ok('nothing chosen: nothing to add; another character starts with the usual amounts', zero.every(Boolean), zero);
  const twin = await page.evaluate(() => { C = blankFor('Rogue'); C.level = 1; ensureLevels(); render(); const k = classKits('Rogue', 1).find(k => k.lines.some(l => l.weapon === 'off')), at = w => k.lines.findIndex(l => l.weapon === w), hands = () => C.attacks.map(a => a.hand).join(), out = []; kitAdd(k); out.push(hands()); kitSetAmount(k, at('main'), 0); out.push(hands(), kitAmounts(k)[at('off')]); kitSetAmount(k, at('main'), 1); out.push(hands()); return out; });
  ok('each of two equal weapons has its own amount and attack', twin.join('|') === 'main,off|off|1|off,main', twin);

  // classes: a second class, saving and loading
  const mc = await page.evaluate(() => { C = blankFor('Rogue'); C.level = 4; ensureLevels(); render(); kitAdd(classKits('Rogue', 4)[0]); render(); const s = JSON.stringify(C.gear), back = fromSaved(JSON.parse(JSON.stringify(C))); return { hands: C.attacks.map(a => a.hand), same: JSON.stringify(back.gear) === s }; });
  ok('two weapons give a main and an off hand', mc.hands.join() === 'main,off', mc); ok('a saved file keeps the kit', mc.same);

  // A composite bow is rated for the archer's Strength, also after an upgrade; the weak buy a plain one
  const bows = await page.evaluate(() => { const at = Str => { C = blankFor('Fighter'); C.level = 8; ensureLevels(); C.pointBuy.Str = Str; R = calc(); const l = kitRatedBow(kitArms('weapon', kitBowName('Composite longbow', false), 2)); return [l.name, (nextUpgrade(Object.assign({ how: 'bought' }, l.row)) || {}).item]; }; return [at(16), at(7)]; });
  ok('bows fit the archer\'s Strength', bows.join('|') === '+2 composite longbow (+4 Str),+3 composite longbow (+4 Str)|+2 longbow,+3 longbow', bows);

  // Plain mode, search, keyboard, phone width, themes, speed
  await set('Wizard', 1); await page.evaluate(() => { PREFS.plain = true; render(); });
  ok('Plain mode: supply lists only, no stars or advice', await page.evaluate(() => { const t = document.getElementById('kitCard'); return !t.querySelector('.stars') && !t.querySelector('.kit p') && kitGroups().length === 1 && kitIndex().every(k => k.group === 'general'); })); await shot('plain');
  await set('Wizard', 8); const sr = await page.evaluate(() => { const r = srSearch('one month').find(x => x.kind === 'Gear kit'); if (r) srOpen(r); return r && KT.group; }); ok('search finds a kit and opens its list', sr === 'general', sr);
  await set('Wizard', 8); await page.locator('#kitCard [data-kit=tier]').nth(1).focus(); await page.keyboard.press('Enter');
  ok('keyboard: focus stays on the button', await page.evaluate(() => document.activeElement.dataset.kit === 'tier' && KT.tier === 4));
  await page.setViewportSize({ width: 412, height: 915 }); await set('Fighter', 8); await page.locator('#kitCard [data-kit=show]').first().click();
  const wide = await page.evaluate(() => { const c = document.getElementById('kitCard').getBoundingClientRect(); return [...document.querySelectorAll('#kitCard *')].filter(e => e.getBoundingClientRect().right > c.right + 1).length; }); ok('fits a 412 px phone', !wide, wide);
  const touch = await browser.newPage({ viewport: { width: 360, height: 780 }, isMobile: true, hasTouch: true }); await touch.goto('file://' + path.resolve(process.argv[2])); await touch.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  await touch.evaluate(() => { C = blankFor('Fighter'); KT.open = true; KT.group = 'general'; KT.show.add('general:month'); tab = 'gear'; render(); });
  const more = touch.locator('#kitCard .kitstep [aria-label="One more: Bedroll"]'); await more.evaluate(e => e.scrollIntoView({ block: 'center' })); const y0 = await touch.evaluate(() => scrollY); for (let i = 0; i < 2; i++) { const b = await more.boundingBox(); await touch.touchscreen.tap(b.x + b.width / 2, b.y + b.height / 2); } const box = await more.boundingBox();
  const tq = await touch.evaluate(() => ({ n: kitNow(generalKits().find(k => k.id === 'general:month')).lines.find(l => l.name === 'Bedroll').qty, y: scrollY, w: document.documentElement.scrollWidth }));
  ok('by touch on a 360 px phone: taps count, the page stays put, buttons are finger size', tq.n === 3 && tq.y === y0 && tq.w <= 360 && box.width >= 44 && box.height >= 43.9, [tq, y0, box]);
  await touch.locator('[data-kit=add][data-id="general:month"]').click(); await more.evaluate(e => e.scrollIntoView({ block: 'center' })); const t0 = (await more.boundingBox()).y; await more.click(); const t1 = (await more.boundingBox()).y; await more.click(); const t2 = (await more.boundingBox()).y;
  ok('after "Add to gear" the first plus leaves the list where it is', Math.abs(t1 - t0) < 2 && Math.abs(t2 - t0) < 2, [t0, t1, t2]);
  if (process.argv[3]) await touch.screenshot({ path: path.join(process.argv[3], 'touch.png') }); await touch.close();
  const pageW = await page.evaluate(() => document.documentElement.scrollWidth); ok('the page is no wider than the phone', pageW <= 412, pageW);
  await page.evaluate(() => document.getElementById('kitCard').scrollIntoView()); await shot('phone');
  await page.setViewportSize({ width: 1300, height: 1000 });
  const ms = await page.evaluate(() => { C = blankFor('Fighter'); C.level = 8; ensureLevels(); KT.open = true; render(); const t = performance.now(); for (let i = 0; i < 10; i++) render(); return Math.round((performance.now() - t) / 10); }); console.log('gear tab redraw', ms, 'ms'); ok('redraw under 150 ms', ms < 150, ms);
  ok('no page errors', !errors.length, errors);
  console.log(`kits: ${pass}/${pass + bad.length} (${D1.n} class kits at ${4} levels, ${D1.general} others)`); await browser.close(); process.exit(bad.length ? 1 : 0);
})();
