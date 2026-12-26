// Rodger and The Ninth Face, the Disguise builds, and the rules it leans on (v0.47): seance boon, Fate's Favored, flag of convenience, No Name, tool kits, archetypes of two classes.
// Usage: node tests/disguise.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (what, got, exp) => { n++; if (JSON.stringify(got) !== JSON.stringify(exp)) fails.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(exp)}`); };
    const make = (levels, more) => { C = blankFor(levels[0]); C.eitr = false; C.level = levels.length; C.classLevels = [...levels, ...Array(20 - levels.length).fill(levels[0])]; Object.assign(C.pointBuy, { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 10, Cha: 10 }); C.increases = {}; C.race.mode = 'standard'; C.race.std = 'Human'; C.race.stdChoice = 'Str'; ensureLevels(); if (more) more(C); return R = calc(); };
    const dis = (s = 'Disguise') => R.skill[s].total, item = i => ({ item: i, market: 0, how: 'bought', effects: gearEffectGuess(i, '') }), some = () => condEffects(R.E).map(c => c.txt).join(' | ');
    // the rules one by one
    make(['Fighter', 'Low Templar']); want('flag of convenience', [dis(), dis('Bluff'), /Linguistics when creating forgeries/.test(some())], [2, 2, true]);
    make(['Medium'], c => { c.choices = { Medium: { spirit: { 1: 'Trickster' }, boon: { 1: 'Heal' } } }; c.skills.Heal = 1; }); want('seance boon: +1 and a class skill, with the spirit bonus', [dis('Heal'), dis()], [6, 1]);
    make(['Medium'], c => { c.choices = { Medium: { spirit: { 1: 'Marshal' }, boon: { 1: 'Heal' } } }; }); want('no boon from another spirit', dis('Heal'), 0);
    const lucky = t => make(['Fighter'], c => { c.gear = [item('Stone of Good Luck (Luckstone)')]; c.traits = t ? [{ n: "Fate's Favored", effect: '' }] : []; }); lucky(false); const was = [dis(), R.save.will.total]; lucky(true); want("Fate's Favored", [was, dis(), R.save.will.total], [[1, 1], 2, 2]);
    make(['Fighter'], c => { c.gear = [item('Cloak of Resistance +1')]; c.traits = [{ n: "Fate's Favored", effect: '' }]; }); want("Fate's Favored: luck only", R.save.will.total, 1);
    for (const [kit, s] of [['Disguise kit', 'Disguise'], ["Healer's kit", 'Heal']]) { make(['Fighter'], c => { c.gear = [item(kit)]; }); want(kit, dis(s), 2); }
    make(['Fighter'], c => { c.bonusFeats = [{ n: 'No Name', lvl: 1 }]; }); want('No Name: +10 only for a point of grit', [dis(), dis('Bluff'), /\+10 Disguise when hiding who you are/.test(some())], [0, 2, true]);
    const bad = cls => { make([cls, cls, cls, cls], c => { c.skills.Bluff = 4; }); return checkFeat('No Name', 4).bad; }; want('panache counts as grit', [bad('Swashbuckler'), bad('Gunslinger'), bad('Fighter').length], [[], [], 1]);
    want('archetypes of two classes', [archConflicts(['Kitsune Trickster', 'Conspirator']), archConflicts(['Kitsune Trickster', 'Master of Disguise']).length], [[], 1]);
    // the build
    const show = showRule; showRule = () => {}; const planned = (name, level) => { const w = WORKSHOP.find(x => x.n === name); C = Object.assign(blankFor('Bard'), { gambit: false, eitr: true, level }); QB.name = name; qbBuildPlan(fullGuide(workshopGuide(w)), workshopPlan(w), PLAN_RACE + w.race); R = calc(); return w; };
    for (const [name, rows] of [['Rodger', [[1, 15], [5, 31], [8, 36], [12, 55], [16, 65], [20, 79]]], ['The Ninth Face', [[5, 31], [8, 38], [12, 59], [16, 72], [20, 89]]]]) {
      let w; for (const [l, d] of rows) { w = planned(name, l); want(`${name} ${l}: Disguise`, dis(), d); want(`${name} ${l}: no rule problem, within the money`, [openItems(R).filter(o => o.bad).map(o => o.title), C.wealth >= R.wealth.spent], [[], true]); }
      want(`${name}: every planned feat`, Object.values(w.f).filter(f => !chosenFeats().some(x => x.n === f)), []);
    }
    // with the scores and items of the comment he comes from: 75 on the sheet, 94 with cognatogen (2), No Name (10), assisting gloves (2) and the ring (5)
    planned('Rodger', 20); C.pointBuy = { Str: 8, Dex: 12, Con: 10, Int: 14, Wis: 13, Cha: 15 }; for (const k in C.increases) C.increases[k] = 'Cha'; C.gear = C.gear.filter(g => !/^(Tome|Manual)/.test(g.item)); C.inherent = {}; R = calc(); want('the comment\'s own numbers', dis(), 75);
    const st = classStates().find(s => /^Cognatogen/i.test(s.n || s.name || s[0]) && /Cha/.test(JSON.stringify(s))); n++; if (!st) fails.push('no Cognatogen switch for Charisma');
    showRule = show; return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('PAGE ERROR', e);
  console.log(`disguise: ${out.n - out.fails.length}/${out.n}`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
