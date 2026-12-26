// Background skills: one box for ranks, paid from the background ranks first (rankUse, 30-calc.js); saves up to v0.47 that
// kept them apart; Quick build, level-up panel, sheet, exports, phone width.
// Usage: node tests/background-skills.js "<page.html>" [screenshot dir]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } }), errors = []; page.on('pageerror', e => errors.push(String(e)));
  let n = 0; const fails = [], want = (what, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${what}: got ${got}, want ${exp}`); };
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));

  // typed on the page, as a player does. A fighter 5 with Int 10: 10 normal ranks, 10 background ranks
  await page.evaluate(() => { hideStartBar(); C = blankFor('Fighter'); C.level = 5; C.opt = { bg: true }; C.skillList = ['Craft (weapons)', 'Profession (soldier)']; tab = 'skills'; render(); });
  const type = async (skill, v) => { const box = page.locator(`#view [data-p="skills.${skill}"]`); await box.fill(String(v)); await box.press('Tab'); };
  const head = () => page.evaluate(() => [R.ranksUsed, R.ranksAvail.total, R.bgUsed, R.ranksAvail.bg].join());
  want('nothing spent', await head(), '0,10,0,10');
  await type('Craft (weapons)', 5); want('a background skill takes background ranks', await head(), '0,10,5,10');
  want('the heading says so', /Skill ranks: 0 \/ 10 · Background: 5 \/ 10/.test(await page.locator('#view h2').first().innerText()), true);
  await type('Climb', 5); want('another skill takes normal ones', await head(), '5,10,5,10');
  await type('Handle Animal', 5); await type('Profession (soldier)', 3); want('what goes over is paid with normal ranks', await head(), '8,10,10,10');
  want('totals don\'t change by who pays', await page.evaluate(() => [R.skill['Craft (weapons)'].r, R.skill['Profession (soldier)'].r].join()), '5,3');
  await type('Swim', 5); want('too many', await page.evaluate(() => [R.ranksUsed, ranksLeftText(R)].join()), '13,3 too many');
  want('one box per skill', await page.evaluate(() => document.querySelectorAll('#view [data-p^="bgRanks"]').length), 0);
  await type('Swim', 2); want('all spent', await page.evaluate(() => [ranksLeftText(R), VIEWS.skills(R).includes('10 / 10')].join()), ',true');
  if (process.argv[3]) await page.screenshot({ path: path.join(process.argv[3], 'background-skills.png') });

  const out = await page.evaluate(() => {
    const got = [], add = (what, a, b) => got.push([what, a, b]), used = () => [R.ranksUsed, R.bgUsed].join();
    // the rule off: every rank is a normal one
    C.opt = {}; render(); add('rule off', used(), '20,0'); add('rule off: no word of it', /background/i.test(document.querySelector('#view .card:has([data-p^="skills."])').innerText), false);
    // a save of v0.47, ranks in both boxes
    const old = (more = {}) => Object.assign(JSON.parse(JSON.stringify(blankFor('Bard'))), { rev: 47, level: 5, skills: { Perception: 5, 'Perform (sing)': 2 }, bgRanks: { 'Perform (sing)': 3, Linguistics: 5, 'Craft (books)': '' } }, more);
    const ranks = () => ['Perception', 'Perform (sing)', 'Linguistics'].map(k => R.skill[k].r).join();
    openCharJson(old({ gambit: true }), ''); add('old save: same ranks', ranks(), '5,5,5'); add('old save: who pays', used(), '5,10'); add('old save: in one place', JSON.stringify([C.skills, C.bgRanks]), JSON.stringify([{ Perception: 5, 'Perform (sing)': 5, Linguistics: 5, 'Craft (books)': 0 }, {}]));
    const again = JSON.parse(JSON.stringify(C)); openCharJson(again, ''); add('saved and opened again', [ranks(), used()].join(), '5,5,5,5,10');
    openCharJson(old(), ''); add('old save, rule off: they still don\'t count', [ranks(), used()].join(), '5,2,0,7,0'); C.opt = { bg: true }; render(); add('...until it is switched on', [ranks(), used()].join(), '5,5,5,5,10');
    // the sheet, the ranks breakdown, the step list, the level-up panel, Roll20
    setSheet(true); render(); add('sheet', document.getElementById('sheet').innerText.includes(`5 of ${R.ranksAvail.total} skill ranks and 10 of 10 background ranks used`), true); setSheet(false);
    C.skills = {}; render();
    add('step list counts both kinds', stepTodos(R, openItems(R)).skills[0].t, `Spend skill ranks (${R.ranksAvail.total} left, ${R.ranksAvail.bg} background left)`);
    add('level-up panel', luHtml(R).includes(`and 2 background this level · ${R.ranksAvail.total} left, ${R.ranksAvail.bg} background left`), true);
    // Quick build: every rank of both kinds spent, none over the level, nothing less than without the rule
    for (const [cls, bg] of [['Fighter', 1], ['Bard', 1], ['Rogue (Unchained)', 1], ['Wizard', 1], ['Cleric', 1], ['Fighter', 0]]) for (const level of [1, 4, 11, 20]) {
      const make = on => { C = blankFor(cls); C.level = level; C.opt = { bg: !!on }; ensureLevels(); qbSpendSkills('', true); R = calc(); return Object.assign({}, C.skills); };
      const plain = make(0), full = make(bg), who = `${cls} ${level}${bg ? '' : ', rule off'}`;
      add(`${who}: all spent`, ranksLeftText(R), ''); add(`${who}: none over the level`, Object.entries(full).filter(([, v]) => v > level).join(), ''); add(`${who}: no skill lower than without the rule`, Object.entries(plain).filter(([k, v]) => !(full[k] >= v)).join(), '');
    }
    // ranks already typed stay, the rest is filled in
    C = blankFor('Bard'); C.level = 6; C.opt = { bg: true }; C.skills = { 'Craft (books)': 6, Swim: 2 }; ensureLevels(); qbSpendSkills(''); R = calc(); add('filling up keeps what was typed', [C.skills['Craft (books)'], C.skills.Swim >= 2, ranksLeftText(R)].join(), '6,true,');
    return got;
  });
  for (const [w, a, b] of out) want(w, a, b);

  await page.setViewportSize({ width: 400, height: 860 }); await page.evaluate(() => { C = blankFor('Bard'); C.level = 5; C.gambit = true; C.skills = { Perception: 5, 'Perform (sing)': 5 }; tab = 'skills'; render(); window.scrollTo(0, 0); });
  want('phone: page no wider than the screen', await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 2), true);
  if (process.argv[3]) { await page.locator('#view h2').first().scrollIntoViewIfNeeded(); await page.locator('#view .card:has([data-p^="skills."])').first().evaluate(e => e.scrollIntoView()); await page.screenshot({ path: path.join(process.argv[3], 'background-skills-phone.png') }); }
  for (const f of fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`background-skills: ${n} checks; ${fails.length + errors.length} failures`); await browser.close(); process.exit(fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
