// Quick build leaves nothing open that it can fill, "Fill the rest for me", the level-up panel, hit point methods, class
// switching and fast redraws (92-quick-fill.js, 92-level-up.js, 30-calc.js, 50-templates.js).
// Usage: node quick-fill.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1300, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    let pass = 0; const bad = [], ok = (n, c, info) => { if (c) pass++; else bad.push(n + (info === undefined ? '' : ': ' + JSON.stringify(info).slice(0, 200))); };
    const build = (cls, level, race = '', more = {}) => { C = blankFor(cls); Object.assign(QB, { cls, level, race, path: '', align: '', skills: true, picks: true, kit: true, eitr: false }, more); qbBuild(); };
    const open = () => Object.entries(stepTodos(R, openItems(R))).flatMap(([k, l]) => k === 'rulings' || k === 'start' ? [] : l.filter(x => !x.done).map(x => `${k}: ${x.t}`));
    // ----- every class, one level each, races in turn: nothing illegal, nothing left open but gold -----
    const base = CLASSES.filter(c => CLS(c).kind !== 'prestige'), races = ['', 'Human', 'Halfling', 'Dwarf', 'Elf'];
    base.forEach((cls, i) => { const level = [1, 5, 9, 14, 20][i % 5]; build(cls, level, races[i % races.length]); const id = `${cls} ${level} ${QB.race || 'plan'}`;
      ok(id + ' legal', !openItems(R).some(o => o.bad), openItems(R).filter(o => o.bad).map(o => o.title)); const left = open().filter(t => !/Spend wealth|Slashing Grace/.test(t)); ok(id + ' complete', !left.length, left);
      ok(id + ' in budget', R.wealth.left >= 0, R.wealth.left); });
    // ----- a character without a plan gets scores and a race -----
    build('Warrior', 3); ok('scores bought', C.pointBuy.Str >= 16 && C.race.std === 'Human', C.pointBuy);
    build('Adept', 7); ok('casting score high enough', R.abil.Wis.total >= 10 + R.maxSpell, R.abil.Wis.total);
    // ----- the fill buttons -----
    build('Wizard', 7, 'Elf'); C.spells = {}; C.prepared = {}; C.traits = []; delete C.feats.c3; for (const k of Object.keys(C.skills)) C.skills[k] = 0;
    for (const t of ['skills', 'feats', 'traits', 'spells']) { tab = t; render(); const b = document.querySelector('[data-act="fillTab"]'); ok('fill button on ' + t, !!b); if (b) b.click(); render(); ok(t + ' filled', !open().some(x => x.startsWith(t + ':')), open()); }
    // ----- an alchemist's bomb isn't the siege engine ammunition of that name -----
    build('Alchemist', 7, 'Human'); { const b = R.attacks.find(x => /bomb/i.test(x.label || x.a.weapon)); ok('bombs are proficient', b && !b.parts.some(p => p.src === 'Not proficient'), b && b.parts); }
    // ----- the class tab opens for every rogue talent that gives a feat -----
    for (const t of ['Combat Trick', 'Finesse Rogue', 'Weapon Training']) { build('Rogue', 6, 'Human'); C.cls = 'Rogue'; C.classLevels = Array(6).fill('Rogue'); C.talents = { 2: t }; tab = 'class'; let e = ''; try { render(); } catch (x) { e = String(x); } ok('class tab with ' + t, !e, e); } tab = 'start';
    // ----- hit points -----
    build('Fighter', 6, 'Human'); const avg = R.hp.main; C.hpView = 'raw'; render(); ok('average rounded down', R.hp.main < avg, [avg, R.hp.main]); C.hpView = 'max'; render(); const max = R.hp.main; ok('maximum', max > avg);
    C.hpView = 'both'; C.hpRolls = { 2: 1, 3: 1, 4: 1, 5: 1, 6: 1 }; render(); ok('typed rolls count', R.hp.main < avg && R.hp.how === 'rolled', [avg, R.hp.main]); setSheet(true); ok('rolls on the sheet', document.getElementById('sheet').innerText.includes(String(R.hp.main))); setSheet(false);
    ok('rolls in the file', JSON.parse(exportText()).computed.hp === R.hp.main);
    // ----- switching class keeps what isn't the class's -----
    C.mythic = Object.assign(C.mythic || {}, { on: true, tier: 3, path: 'Champion' }); C.skillAbil = { Bluff: 'Int' }; switchClass('Wizard'); ok('switch keeps mythic', C.mythic.on && C.mythic.tier === 3); ok('switch keeps skill abilities', (C.skillAbil || {}).Bluff === 'Int');
    // ----- spells the score is too low for -----
    build('Wizard', 9, 'Human'); C.pointBuy.Int = 10; C.gear = []; C.inherent = {}; C.traits = []; C.race.stdChoice = 'Str'; render(); ok('warns: casting score too low', openItems(R).some(o => /^castscore:/.test(o.id)), openItems(R).map(o => o.id));
    // ----- redraws stay fast -----
    const slow = []; for (const [cls, level] of [['Vigilante', 20], ['Cavalier', 12], ['Slayer', 12], ['Investigator', 12], ['Shaman', 15]]) { build(cls, level, 'Human'); calc(); const t = performance.now(); for (let i = 0; i < 10; i++) calc(); const ms = (performance.now() - t) / 10; if (ms > 45) slow.push(`${cls} ${level}: ${ms.toFixed(0)} ms`); } ok('a calculation takes under 45 ms', !slow.length, slow);
    build('Fighter', 4, 'Human'); return { pass, bad };
  });
  let pass = res.pass; const bad = res.bad, ok = (n, c, i) => { if (c) pass++; else bad.push(n + ': ' + JSON.stringify(i).slice(0, 200)); };
  // ----- the level-up panel -----
  const panel = () => page.evaluate(() => document.getElementById('rule').classList.contains('on') && !!document.querySelector('#rule #luPanel') ? document.querySelector('#luPanel').innerText : '');
  await page.evaluate(() => document.getElementById('rule').classList.remove('on'));
  await page.click('#bLevelUp'); let t = await panel(); ok('panel opens at the new level', /5/.test(t) && await page.evaluate(() => C.level === 5), t);
  await page.selectOption('#luPanel [data-p="classLevels.4"]', 'Rogue'); t = await panel(); ok('multiclass features', /sneak attack/i.test(t), t);
  await page.click('#luPanel [data-lu="close"]'); await page.evaluate(() => render()); ok('stays closed', !(await panel()), '');
  await page.evaluate(() => { C.gestalt = true; C.cls2 = 'Wizard'; ensureLevels(); render(); }); await page.click('#bLevelUp'); t = await panel(); ok('gestalt shows both classes', /Fighter/.test(t) && /Wizard/.test(t), t);
  ok('no page errors', !errors.length, errors);
  for (const b of bad) console.log('FAIL', b);
  console.log(`quick-fill: ${pass}/${pass + bad.length}`); await browser.close(); process.exit(bad.length ? 1 : 0);
})();
