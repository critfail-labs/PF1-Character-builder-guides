// Unusual characters. 1: faults the stress test for v0.49 found, each with the number or list the rules give. 2: random odd characters
// (weird-maker.js) through every tab, the sheet, Play, the exports, saving, levels 1 to 20 and Roll20, each opened again in a new page.
// Usage: node tests/weird.js "<page.html>" [--count=8] [--from=1] [--part=1/4]   (parts side by side; more: another --from, a bigger --count)
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const opt = (k, d) => (process.argv.find(a => a.startsWith(`--${k}=`)) || `=${d}`).split('=')[1];
const url = 'file://' + path.resolve(process.argv[2]), [part, parts] = opt('part', '1/1').split('/').map(Number), from = +opt('from', 1), count = +opt('count', 8);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } }); let errors = [], n = 0; page.on('pageerror', e => errors.push(String(e.stack || e).slice(0, 400)));
  const fails = [], want = (what, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${what}: got ${got}, want ${exp}`); };
  await page.goto(url); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));

  if (part === 1) for (const [what, got, exp] of await page.evaluate(() => {
    const out = [], add = (what, got, exp) => out.push([what, String(got), String(exp)]);
    /** classes [[name, levels]], scores Str to Cha, more: changes before the numbers are worked out. */
    const make = (classes, scores, more) => {
      C = blankFor(classes[0][0]); C.level = classes.reduce((t, [, k]) => t + k, 0); C.classLevels = classes.flatMap(([c, k]) => Array(k).fill(c)); Object.assign(C.race, { mode: 'standard', std: 'Dwarf', name: 'Dwarf' });
      C.increases = {}; C.fcb = {}; C.alignment = 'N'; ABIL.forEach((a, i) => { C.pointBuy[a] = (scores || [10, 10, 10, 10, 10, 10])[i]; }); if (more) more(); ensureLevels(); useClass(C.cls, C.guide); return R = calc();
    };
    const flagged = () => openItems(R).filter(o => o.bad).map(o => o.id), uses = re => resourcesOf(R).some(r => re.test(r.n));

    // archetypes: what goes and what stays
    for (const a of ['Blood Alchemist', 'Ectochymist', 'Gun Chemist', 'Herbalist', 'Mnemostiller', 'Promethean Alchemist', 'Metamorph', 'Vivisectionist']) { make([['Alchemist', 5]], null, () => { C.archetypes = [a]; }); add(`${a}: no bombs`, uses(/^bomb/i), false); }
    make([['Alchemist', 5]]); add('a plain alchemist has bombs', uses(/^bomb/i), true);
    const loses = (cls, a, f) => { make([[cls, 20]], null, () => { C.archetypes = [a]; }); return !!replacedBy(f); };
    for (const [cls, a, f, gone] of [['Mesmerist', 'Cult Master', 'touch treatment', true], ['Mesmerist', 'Spirit Walker', 'touch treatment', true], ['Druid', 'Treesinger', 'nature bond', true], ['Magus', 'Eldritch Scion', 'spellstrike', false], ['Oracle', 'Seeker', 'mystery', false]]) add(`${a}: ${f} gone`, loses(cls, a, f), gone);
    const clash = (a, b) => archConflicts([a, b]).some(c => c.hard.length); add('two archetypes without bombs', clash('Vivisectionist', 'Gun Chemist'), true);

    // every option can be picked
    const names = D.feats.map(f => lc(f.n)); add('feats of one name', names.filter((x, i) => names.indexOf(x) !== i), ''); add('the plain name is the usual one', [findFeat('Strangler').src === findFeat('Strangler (Monster Codex)').src, /Improved Grapple/.test(findFeat('Strangler').pre), findFeat('Inner Light (Ultimate Wilderness)').pre.includes('ghoran')], 'false,true,true');
    const empty = []; make([['Fighter', 1]]); tab = 'race';
    for (const r of D.races) for (const t of raceTraitsOf(r.n).filter(t => t.kind === 'alternate')) { Object.assign(C.race, { std: r.n, name: r.n, stdChoice: r.choice ? Object.keys(r.choice)[0] : 'Str', alts: [{ n: t.n, effect: altEffect(t) }], picks: {} }); R = calc();
      for (const { n, sp } of racePicks()) if (sp.n && !racePickOptions(sp).length) empty.push(`${r.n}: ${n}`); }
    for (const t of D.traits) if (t.pick && !skillPickOptions(t.pick).length) empty.push(t.n); add('racial and character traits with an empty list', empty, '');

    // one version of a class, and an alignment it allows
    make([['Rogue', 2], ['Ninja', 1]]); add('rogue and ninja', flagged().includes('versions:Rogue+Ninja'), true); make([['Rogue', 2], ['Slayer', 1]]); add('rogue and slayer', flagged().some(x => /^versions/.test(x)), false);
    make([['Summoner', 3]], null, () => { C.gestalt = true; C.cls2 = 'Summoner (Unchained)'; C.classLevels2 = Array(3).fill(C.cls2); }); add('both summoners as gestalt', flagged().some(x => /^versions/.test(x)), true);
    make([['Rogue (Unchained)', 3]], null, () => { C.cls = 'Rogue'; C.level = 5; }); add('later levels stay the version there is', C.classLevels.slice(0, 5).every(c => c === 'Rogue (Unchained)'), true);
    const align = (cls, al, a) => { make([[cls, 1]], null, () => { C.alignment = al; if (a) C.archetypes = [a]; }); return flagged().some(x => /^classalign/.test(x)); };
    add('alignments: LG barbarian, CG monk, CG martial artist, NG gray paladin, NG paladin, N druid', [align('Barbarian', 'LG'), align('Monk', 'CG'), align('Monk', 'CG', 'Martial Artist'), align('Paladin', 'NG', 'Gray Paladin'), align('Paladin', 'NG'), align('Druid', 'N')], 'true,true,false,false,true,false');
    add('archetypes with an alignment exist', Object.entries(ARCH_ALIGN).flatMap(([c, l]) => Object.keys(l).filter(n => !D.archetypes.some(a => a.n === n && lc(a.cls) === lc(c)))), '');

    // numbers worked out by hand
    make([['Wizard', 5]], [10, 10, 7, 18, 10, 10], () => { C.race.std = C.race.name = 'Goblin'; C.looks = { step: 'venerable' }; }); add('venerable goblin: 1 hit point a level, scores', [R.hp.raw, R.hp.house, R.hp.main, ...ABIL.map(a => R.abil[a].total)], '5,5,5,2,8,1,21,13,11');
    make([['Fighter', 3]], [10, 10, 1, 10, 10, 10], () => { C.race.std = C.race.name = 'Human'; C.race.stdChoice = 'Str'; }); add('Con 1: 10 - 5, then 5 - 5 is still 1 (6 - 5 rounded up)', [R.hp.raw, R.hp.house], '7,7');
    make([['Monk', 4]], [14, 14, 10, 10, 16, 18], () => { C.gestalt = true; C.cls2 = 'Paladin'; C.classLevels2 = Array(4).fill('Paladin'); C.alignment = 'LG'; }); add('monk // paladin: AC, saves, attack', [R.ac.total, R.save.fort.total, R.save.ref.total, R.save.will.total, R.bab], '17,8,9,11,4');
    make([['Rogue', 3], ['Slayer', 3], ['Alchemist', 5]], null, () => { C.archetypes = ['Vivisectionist']; }); add('sneak attack of three classes', R.sneak.total, 6);
    make([['Fighter', 1], ['Wizard', 1], ['Cleric', 1], ['Rogue', 1], ['Druid', 1]], [10, 10, 10, 14, 14, 10]); add('five classes', [R.baseSave.fort, R.baseSave.ref, R.baseSave.will, R.bab, ...R.casterCalc.map(k => k.ci.cls + k.cl)], '6,2,6,1,Wizard1,Cleric1,Druid1');
    make([['Paladin', 4]], [14, 10, 10, 10, 10, 18], () => { C.race = Object.assign(blank().race, { mode: 'custom', type: 'Undead', name: 'Bones', abilMods: {} }); }); add('undead paladin: Charisma for hit points and Fortitude', [R.hp.raw, R.save.fort.total], '41,12');
    make([['Sorcerer', 2], ['Bloodrager', 3], ['Dragon Disciple', 4]], [14, 10, 14, 10, 10, 16]); add('dragon disciple raises one class, +4 Str by 4th', [...R.casterCalc.map(k => k.ci.cls + k.cl), R.abil.Str.total], 'Sorcerer5,Bloodrager0,18');

    // Roll20: a second look at the sheet changes nothing, whatever is in the base score
    make([['Fighter', 8]], [14, 14, 14, 10, 10, 10], () => { C.looks = { step: 'old' }; C.inherent = { Str: 2 }; C.increases = { 4: 'Str', 8: 'Con' }; Object.assign(C.mythic, { on: true, tier: 2, path: 'Champion', abil: { 2: 'Dex' } }); C.gear = [{ item: 'Hard light shield', market: 6400, how: 'bought', effects: '', note: '' }]; });
    const attrs = r20OfficialAttrs(R), sheet = Object.fromEntries(r20Attribs(attrs).map(a => [a.name, [a.current, a.max]])), was = JSON.parse(JSON.stringify(C)), scores = () => ABIL.map(a => [C.pointBuy[a], R.abil[a].total].join('/')).join(), before = scores();
    add('Roll20: no broken number', Object.entries(attrs).filter(([, v]) => Number.isNaN(v)).map(([k]) => k), ''); const rep = r20Port(sheet, was, sheet); add('Roll20: age, tomes and mythic stay counted once', [scores(), rep.differs.length].join(' '), before + ' 0');
    r20Port(sheet, null); add('Roll20: a new character from it has the same scores', ABIL.map(a => R.abil[a].total), before.split(',').map(x => x.split('/')[1]));
    return out;
  })) want(what, got, exp);

  // random characters: this part takes its share
  await page.evaluate(fs.readFileSync(path.join(__dirname, 'weird-maker.js'), 'utf8')); const info = new Map(); let made = 0;
  for (let i = from + part - 1; i < from + count; i += parts) {
    errors = []; const r = await page.evaluate(i => WEIRD.run(i), i); made++;
    for (const l of r.log) if (/^INFO/.test(l.kind)) info.set(l.kind, (info.get(l.kind) || 0) + 1); else fails.push(`${r.id}\n     ${l.kind}: ${l.msg}`);
    // in a new page, as after closing the browser: no numbers from before are there to lean on
    const ctx = await browser.newContext(), again = await ctx.newPage(); again.on('pageerror', e => errors.push('opened again: ' + String(e.stack || e).slice(0, 400)));
    await again.addInitScript(c => localStorage.setItem('pf1-builder-v2', c), r.C); await again.goto(url); await again.waitForFunction(() => document.getElementById('view').innerHTML).catch(() => {});
    const look = () => [C.name, localStorage.getItem('pf1-builder-held') || '', R.hp.main, R.ac.total, R.save.will.total, document.querySelectorAll('#tabs button').length > 5].join();
    const here = await page.evaluate(([c, look]) => { const kept = C; C = readSaved(c); useClass(C.cls, C.guide); R = calc(); R = calc(); const x = eval(look)(); C = kept; R = calc(); return x; }, [r.C, `(${look})`]);
    want(`${r.id}\n     opened again`, await again.evaluate(look).catch(e => String(e)), here); await ctx.close(); for (const e of errors) fails.push(`${r.id}\n     PAGE: ${e}`);
  }
  for (const f of fails) console.log('FAIL', f); if (info.size) console.log([...info].map(([k, v]) => `${k}: ${v}`).join(', '));
  console.log(`weird: ${n} checks, ${made} random characters, ${fails.length} failed`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
