// Favored class (v0.35): follows the main class unless another one was picked. Uses the real buttons and lists.
// Usage: node favored-class.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, got); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const go = t => page.evaluate(t => { tab = t; render(); }, t);
  const shown = () => page.evaluate(() => { const s = document.querySelector('[data-p="favored"]'); return s.options[s.selectedIndex].text; });
  const fcb = () => page.evaluate(() => fcbCount('hp', C.level) + fcbCount('skill', C.level));
  const is = async (what, want, count) => { const s = await shown(), f = await fcb(); ok(what, s === want && f === count, `${s}, bonus on ${f} levels`); };
  // the way it was found: first opening, the class button, level 6, the Class tab
  await go('start'); await page.click('#view [data-act="cls"][data-cls="Gunslinger"]'); await page.evaluate(() => { C.level = 6; });
  await go('class'); await is('first opening, then Gunslinger 6', 'Main class (Gunslinger)', 6);
  ok('no note', !await page.$('#favNone')); if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '.png' });
  // a class picked on purpose stays, and is pointed out while it has no levels
  await page.selectOption('[data-p="favored"]', 'Wizard'); await is('picked Wizard', 'Wizard', 0); ok('note', !!await page.$('#favNone'));
  await page.evaluate(() => { switchClass('Fighter'); render(); }); await is('kept when the main class changes', 'Wizard', 0);
  await page.focus('[data-p="classLevels.1"]'); await page.selectOption('[data-p="classLevels.1"]', 'Wizard'); await is('counts on its level', 'Wizard', 1); ok('note gone', !await page.$('#favNone'));
  await page.evaluate(() => { switchClass('Wizard'); render(); }); await is('main class becomes the picked one', 'Main class (Wizard)', 6);
  await page.selectOption('[data-p="favored"]', 'Rogue'); await page.click('[data-act="favMain"]'); await is('button', 'Main class (Wizard)', 6);
  // every sample build: never its own main class, and the favored class is unchanged by a save and reopen
  const own = await page.evaluate(() => { const out = []; for (const cls of CLASSES) (D.guides[cls] || []).forEach((g, gi) => (fullGuide(g).builds || []).forEach((b, i) => { const c = loadTemplate(cls, gi, i); if (c.favored === c.cls || fromSaved(JSON.parse(JSON.stringify(c))).favored !== c.favored) out.push(b.name); })); return out; });
  ok('sample builds', !own.length, own.join(', '));
  // racial options: without house rules only the character's own races'
  const start = (cls, race, lvl, o = {}) => page.evaluate(([cls, race, lvl, o]) => { C = blankFor(cls); C.race.mode = 'standard'; C.race.std = race; C.level = lvl; Object.assign(C, o); ensureLevels(); for (let l = 1; l <= lvl; l++) C.fcb[l] = 'hp'; FCB_LIST.open = false; tab = 'class'; render(); }, [cls, race, lvl, o]);
  const key = (cls, race) => `[data-act="fcb"][data-k="race:${cls}:${race}"]`;
  await start('Gunslinger', 'Half-Elf', 6);
  ok('own races only', await page.evaluate(() => { const r = [...document.querySelectorAll('[data-act="fcb"]')].map(b => b.dataset.k.split(':')[2].split('#')[0]); return r.length && r.every(x => ['Half-Elf', 'Elf', 'Human'].includes(x)) && !document.getElementById('fcbAll'); }));
  // Gambit: any race, one click
  await start('Gunslinger', 'Human', 6, { gambit: true }); await page.click('#fcbAll summary');
  const far = await page.evaluate(() => { const o = fcbOptions('Gunslinger').find(o => !o.own && fcbTotal(o.text, 6) && /1\/4/.test(o.text)); return { race: o.race, text: o.text }; });
  await page.fill('#fcbq', far.race); ok('filter', await page.evaluate(r => [...document.querySelectorAll('#fcbTable tr')].filter(t => !t.hidden).every(t => t.dataset.q.includes(r.toLowerCase())), far.race));
  await page.click('#fcbTable ' + key('Gunslinger', far.race));
  ok('one click: every level', await page.evaluate(() => fcbPicks().length === 1 && fcbPicks()[0].n === 6 && fcbCount('hp', 6) === 0));
  ok('list stays open', await page.evaluate(() => document.getElementById('fcbAll').open)); ok('button shows it', await page.$eval(key('Gunslinger', far.race), b => b.textContent) === '✓ Used');
  if (process.argv[3]) await (await page.$('#fcbAll')).evaluateHandle(e => e.closest('.card')).then(h => h.asElement().screenshot({ path: process.argv[3] + '-list.png' }));
  ok('on the sheet', await page.evaluate(t => { setSheet(true); const has = document.body.innerText.includes(t) || [...document.querySelectorAll('.fcbLine')].some(x => x.textContent.includes(t)); if (!has) return false; return document.querySelector('.fcbLine').textContent.includes('6 × 1/4 = 1'); }, far.text));
  if (process.argv[3]) await (await page.$('.fcbLine')).evaluateHandle(e => e.parentElement).then(h => h.asElement().screenshot({ path: process.argv[3] + '-sheet.png' }));
  ok('in the exports', await page.evaluate(t => r20Features().some(f => /^Favored Class Bonus/.test(f.name) && f.desc.includes(t) && /^Source: .* favored class bonus \(/.test(f.desc)), far.text)); await page.evaluate(() => setSheet(false));
  await page.selectOption('[data-p="fcb.2"]', 'skill'); ok('one level changed', await page.evaluate(() => fcbPicks()[0].n === 5 && fcbCount('skill', 6) === 1));
  await page.evaluate(() => levelUp()); ok('level up goes on with it', await page.evaluate(() => fcbPicks()[0].n === 6)); await page.evaluate(() => { LU.open = false; document.getElementById('rule').classList.remove('on'); render(); });
  ok('survives save and open', await page.evaluate(() => { const a = JSON.stringify(fcbPicks()); C = fromSaved(JSON.parse(exportText())); render(); return JSON.stringify(fcbPicks()) === a; }));
  await page.evaluate(() => { C.gambit = false; render(); }); ok('flagged without the house rule', await page.evaluate(() => openItems(R).some(o => o.id === 'fcbrace') && /CHECK/.test(document.querySelector('[data-p="fcb.1"]').selectedOptions[0].text)));
  await page.evaluate(() => { C.gambit = true; render(); }); await page.click(key('Gunslinger', far.race)); ok('second click takes it off', await page.evaluate(() => !fcbPicks().length && fcbCount('hp', 7) === 6));
  await page.click(key('Gunslinger', far.race)); await page.evaluate(() => { switchClass('Bard'); render(); }); ok('gone with the class', await page.evaluate(() => !fcbPicks().length && fcbCount('hp', 7) === 7));
  await page.selectOption('[data-p="fcb.1"]', 'other'); await page.fill('[data-p="fcbOther"]', 'My own bonus'); await page.dispatchEvent('[data-p="fcbOther"]', 'change'); ok('typed one on the sheet', await page.evaluate(() => fcbSheet().join().includes('My own bonus')));
  // numbers the builder adds by itself
  const num = (text, n) => page.evaluate(([t, n]) => { const x = fcbTotal(t, n); return [fcbEffect(t, n), x && x.v].join('|'); }, [text, n]);
  for (const [text, n, want] of [['Add +1 to the bard’s total number of bardic performance rounds per day.', 6, 'perf +6|6'], ['Add a +1/2 bonus on Climb checks.', 5, 'skill:Climb +2|2'], ['Add a +1/2 bonus on Climb checks.', 1, '|0'], ['Add a +1/2 bonus on Intimidate checks and Ride checks.', 4, 'skill:Intimidate +2; skill:Ride +2|2'],
    ['Gain a +1/4 bonus on Disguise, Knowledge (local), and Perception checks.', 4, 'skill:Disguise +1; skill:Knowledge (local) +1; skill:Perception +1|1'], ['Add a +1/2 bonus on Acrobatics checks to jump and a +1/2 bonus on Sense Motive checks.', 4, '|'], ['Add +1/2 on Intimidate, Knowledge, and Sense Motive checks made against outsiders.', 4, '|2'],
    ['Add 1 foot to the brawler’s base speed. In combat, this has an effect only for every five increases in the brawler’s base speed.', 9, 'speed +5|9'], ['Add +1/3 on critical hit confirmation rolls made with firearms (maximum bonus of +5). This bonus does not stack with Critical Focus.', 20, '|5'],
    ['Add DR 1/evil to the summoner’s eidolon.', 6, '|'], ['Gain 1/6 of a new slayer talent.', 6, '|1'], ['Add +1 on Craft (alchemy) checks to craft poison and +1/3 on the DCs of poisons the alchemist creates.', 6, '|']]) { const got = await num(text, n); ok('amount: ' + text, got === want, got); }
  // what the reader makes of every option in the reference data, for a look (--show)
  const read = await page.evaluate(() => { const out = []; for (const r of D.races) for (const f of r.fcb || []) { const e = fcbEffect(f[1], 20); if (e) out.push(e + ' <= ' + f[1]); } return [...new Set(out)]; });
  ok('options with numbers', read.length > 5); if (process.argv.includes('--show')) console.log(read.join('\n'));
  ok('every option can be picked and found again', await page.evaluate(() => D.races.every(r => (r.fcb || []).every(f => { const l = fcbOptionsOf(r, f[0]); return l.length && l.every(o => (fcbOption(o.key) || {}).text === o.text); }))));
  ok('performance rounds counted', await page.evaluate(() => { C = blankFor('Bard'); C.gambit = true; C.level = 6; render(); const a = R.perf.total, o = fcbOptions('Bard').find(o => fcbEffect(o.text, 6) === 'perf +6'); toggleFcb(o.key); render(); return R.perf.total === a + 6; }));
  ok('the core races have the options printed with the class', await page.evaluate(() => [['Human', 'Bard', /^Add one spell known/], ['Human', 'Oracle', /^Add one spell known/], ['Half-Orc', 'Barbarian', /rage rounds/], ['Elf', 'Cavalier', /hit point/], ['Dwarf', 'Fighter', /CMD/], ['Kitsune', 'Wizard', /Magical Tail/]]
    .every(([race, cls, re]) => { C = blankFor(cls); C.race.mode = 'standard'; C.race.std = race; return fcbOptions(cls).some(o => o.own && o.race === race && re.test(o.text)); })));
  ok('no option twice', await page.evaluate(() => Object.keys(D.classes).every(cls => D.races.every(r => { const l = fcbFor(r, cls).map(f => fcbWords(f[1])); return new Set(l).size === l.length; }))));
  ok('base speed and maneuver defense counted', await page.evaluate(() => fcbEffect("Add +1 to the monk's base speed. In combat this option has no effect unless...", 11) === 'speed +10' && fcbEffect("Add +1 to the fighter's CMD when resisting a bull rush or trip.", 6) === 'cmd +6 vs bull rush or trip'));
  ok('extra spells known', await page.evaluate(() => { C = blankFor('Sorcerer'); C.race.mode = 'standard'; C.race.std = 'Gillman'; C.level = 6; render(); const o = fcbOptions('Sorcerer').find(o => /^Add one spell known/.test(o.text)); toggleFcb(o.key); const n = R.known[1].base; C.spells = { 1: Array(n + 2).fill('Shield') }; tab = 'spells'; render(); return R.casterCalc[0].known[1].extra === 2 && R.casterCalc[0].fcbKnown.of === 6 && /6 extra spells known, 2 used/.test(document.getElementById('view').textContent); }));
  ok('unchained uses the original options', await page.evaluate(() => { C = blankFor('Rogue (Unchained)'); C.gambit = true; return fcbOptions('Rogue (Unchained)').length > 20; }));
  await start('Gunslinger', 'Human', 6, { gambit: true }); await page.setViewportSize({ width: 390, height: 844 }); ok('phone: page not wider', await page.evaluate(() => { FCB_LIST.open = true; render(); return document.documentElement.scrollWidth <= innerWidth + 1; }));
  // Gambit with gestalt: a bonus at every level, whichever class it is a level of; one without the other: main class only
  const gst = o => page.evaluate(o => { C = Object.assign(blankFor('Fighter'), { level: 10, gestalt: true, cls2: 'Wizard', classLevels2: Array(20).fill('Wizard') }, o); for (let l = 5; l < 20; l++) C.classLevels[l] = 'Rogue (Unchained)'; for (let l = 1; l <= 20; l++) C.fcb[l] = 'hp'; ensureLevels(); tab = 'class'; render(); return fcbCount('hp', 10); }, o);
  ok('gestalt alone: main class levels', await gst({}) === 5); ok('Gambit gestalt: every level', await gst({ gambit: true }) === 10);
  ok('says so', !!await page.$('#favEvery') && !await page.$('#favNone')); ok('a list at every level', (await page.evaluate(() => new Set([...document.querySelectorAll('#view [data-p^="fcb."]')].map(e => e.dataset.p)).size)) === 10);
  ok('both sides\' options', await page.evaluate(() => { const l = favoredAt(3).flatMap(fcbOptions).map(o => o.cls); return l.includes('Fighter') && l.includes('Wizard'); }));
  if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-gestalt.png' });
  ok('prestige levels too', await page.evaluate(() => { C.classLevels = [...Array(5).fill('Fighter'), ...Array(15).fill('Duelist')]; C.classLevels2 = [...Array(5).fill('Wizard'), ...Array(15).fill('Eldritch Knight')]; render(); return fcbCount('hp', 10); }) === 10);
  ok('one bonus a level in the hit points', await page.evaluate(() => { const a = R.hp.house; C.fcb[8] = 'skill'; render(); return a - R.hp.house; }) === 1);
  ok('gestalt is not flagged as against the Gambit rules', await page.evaluate(() => !gambitIssues(R).some(o => /gestalt/i.test(o.title))));
  ok('Gambit without gestalt: main class levels', await gst({ gambit: true, gestalt: false }) === 5);
  // older saves
  const old = o => page.evaluate(o => { const c = Object.assign(blankFor('Gunslinger'), { rev: 33 }, o); return fromSaved(JSON.parse(JSON.stringify(c))).favored; }, o);
  const lv = (...x) => [...x, ...Array(20 - x.length).fill('Gunslinger')];
  for (const [what, o, want] of [['leftover Bard goes', { favored: 'Bard' }, ''], ['Bard with levels stays', { favored: 'Bard', classLevels: lv('Bard') }, 'Bard'], ['planned Bard levels stay', { favored: 'Bard', classLevels: [...lv().slice(0, 15), ...Array(5).fill('Bard')] }, 'Bard'],
    ['Bard on the gestalt side stays', { favored: 'Bard', gestalt: true, cls2: 'Bard', classLevels2: Array(20).fill('Bard') }, 'Bard'], ['another class stays', { favored: 'Wizard' }, 'Wizard'], ['own class', { favored: 'Gunslinger' }, ''], ['picked in v0.35 stays', { favored: 'Bard', rev: 35 }, 'Bard']]) {
    const got = await old(o); ok('older save: ' + what, got === want, got); }
  ok('no page errors', !errors.length, errors.join(' | '));
  console.log(`favored class: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})();
