// Familiars (v0.32, CB89): the animal's numbers and its master's bonus worked out by hand from the Core Rulebook, where a
// familiar comes from (classes, archetypes, class choices, feats), the checks on improved familiars, quick building, saves.
// Usage: node tests/familiar.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const make = (cls, level, more = {}) => { C = blankFor(cls); C.level = level; ensureLevels(); C.eitr = false; Object.assign(C, more); C = fromSaved(JSON.parse(JSON.stringify(C))); ensureLevels(); R = calc(); return R.familiar; };
    const saves = c => ['fort', 'ref', 'will'].map(s => c.save[s].total).join(' '), atk = c => c.attacks.map(a => `${a.n} ${a.atk} ${a.dmg}`).join(', '), sk = (c, s) => (c.skills.find(x => x.n === s) || {}).total, src = s => s.parts.filter(p => /^Familiar/.test(p.src)).map(p => p.v).join(' ');
    const W = 'Wizard', cat = { arcaneBond: 'Familiar: Cat' }, scribe = () => featSlots().filter(s => s.fixed === 'Scribe Scroll').length, bonus = () => featSlots().filter(s => /bonus feat/.test(s.why)).map(s => s.key).join(' ');
    let c;

    c = make(W, 5, { ...cat, skills: { Stealth: 5 } }); want('cat: hit points', c.hp.total, Math.floor(R.hp.main / 2)); want('cat: AC', `${c.ac.total} ${c.ac.touch} ${c.ac.ff}`, '17 14 15'); want('cat: saves', saves(c), '1 4 5'); want('cat: attacks', atk(c), '2 claws 6 1d2-4, bite 6 1d3-4');
    want('cat: your ranks', sk(c, 'Stealth'), 22); want('cat: Int', c.abil.Int.total, 8); want('cat: specials', c.special.length, 5); want('cat: type', c.type, 'magical beast');
    want('master: Stealth', src(R.skill.Stealth), 3); want('master: Alertness', src(R.skill.Perception) + src(R.skill['Sense Motive']), '22');
    const near = R.skill.Stealth.total; make(W, 5, { ...cat, skills: { Stealth: 5 }, fam: { where: 'mile' } }); want('within a mile', src(R.skill.Stealth) + '/' + src(R.skill.Perception), '3/'); make(W, 5, { ...cat, skills: { Stealth: 5 }, fam: { where: 'away' } }); want('away', R.skill.Stealth.total, near - 3);
    make(W, 10, { ...cat, skills: { Perception: 10 } }); want('Alertness with 10 ranks', src(R.skill.Perception), 4); make(W, 10, { ...cat, feats: { c1: 'Alertness' } }); want('Alertness only once', src(R.skill.Perception), '');
    for (const [kind, get, v] of [['Rat', () => src(R.save.fort), 2], ['Weasel', () => src(R.save.ref), 2], ['Hedgehog', () => src(R.save.will), 2], ['Compsognathus dinosaur', () => src(R.init), 4], ['Turtle', () => src(R.ac), 1], ['Raven\\*', () => src(R.skill.Appraise), 3], ['Bat', () => src(R.skill.Fly), 3], ['Viper', () => src(R.skill.Bluff), 3], ['Hawk', () => familiarGift(R.familiar), '']]) { make(W, 1, { arcaneBond: 'Familiar: ' + kind }); want('gift of a ' + kind, get(), v); }
    const hp0 = (make(W, 3, { arcaneBond: 'Bonded object: amulet' }), want('a bonded item is no familiar', R.familiar, null), R.hp.main); c = make(W, 3, { arcaneBond: 'toad familiar' }); want('toad: +3 hit points', R.hp.main - hp0, 3); want('toad: half of them', c.hp.total, Math.floor((hp0 + 3) / 2)); want('toad has no attack', c.attacks.length, 0);
    c = make(W, 12, cat); want('spell resistance', c.special.includes('Spell resistance 17'), true); want('level 12: Int and armor', c.abil.Int.total + ' ' + c.ac.total, '11 20');
    c = make(W, 3, { arcaneBond: 'Familiar: Compsognathus dinosaur' }); want('Dex instead of Str to hit', atk(c), 'bite 5 1d3-1 plus poison');
    c = make(W, 5, { ...cat, fam: { name: 'Soot', effects: 'AC armor +4; saves +1; Dex +2' } }); want('other effects', c.name + ' ' + c.ac.total + ' ' + saves(c), 'Soot 22 2 6 6');

    // where it comes from
    c = make('Witch', 7, { choices: { Witch: { familiar: { 1: 'Raven\\*' } } } }); want('witch', c.rec.n + ' ' + c.lv, 'Raven 7'); make('Witch', 7, { archetypes: ['Bonded Witch'], choices: { Witch: { familiar: { 1: 'Cat' } } } }); want('bonded witch has none', R.familiar, null);
    c = make('Shaman', 4, { choices: { Shaman: { animal: { 1: 'Fox' } } } }); want('shaman', c.rec.n + ' ' + c.lv, 'Fox 4'); make('Shaman', 4, { archetypes: ['Speaker for the Past'], choices: { Shaman: { animal: { 1: 'Fox' } } } }); want('speaker for the past has none', R.familiar, null);
    c = make(W, 9, { ...cat, classLevels: [...Array(5).fill(W), ...Array(4).fill('Witch'), ...Array(11).fill(W)] }); want('levels stack', c.lv, 9);
    c = make('Magus', 6, { choices: { Magus: { arcana: { 3: 'Familiar' } } }, fam: { kind: 'Cat' } }); want('magus arcana', c.rec.n + ' ' + c.lv, 'Cat 6'); make('Magus', 6); want('a magus without it', R.familiar, null);
    for (const a in FAM_ARCH) { const f = FAM_ARCH[a]; make(f.cls, 1); want(a + ' is an archetype of ' + f.cls, !!ARCH.get(lc(a)) && ARCH.get(lc(a)).cls === lc(f.cls), true); c = make(f.cls, 8, { archetypes: [a], fam: { kind: 'Cat' } }); want(a + ' gives a familiar', !!c, true); if ((f.at || 1) > 1) { make(f.cls, f.at - 1, { archetypes: [a], fam: { kind: 'Cat' } }); want(a + ' not before level ' + f.at, R.familiar, null); }
      for (const k of [].concat(famOnly(f, 8) || [])) want(a + ': ' + k, !!famRec(k), true); }
    for (const a of FAM_BOND.concat(Object.keys(FAM_CHANGE))) want(a + ' exists', !!ARCH.get(lc(a)), true); for (const p in FAM_PRESTIGE) want(p, !!D.classes[p] && FAM_PRESTIGE[p].every(k => famRec(k)), true);
    make('Druid', 4, { archetypes: ['Blight Druid'] }); want('blight druid may do without', R.familiar, null); c = make('Gunslinger', 8, { archetypes: ['Buccaneer'], fam: { kind: 'Monkey' } }); want('buccaneer: half level', c.lv + ' ' + c.special.includes('Deliver touch spells'), '4 false');
    c = make('Fighter', 6, { feats: { c1: 'Iron Will', c3: 'Familiar Bond' }, fam: { kind: 'Cat' } }); want('Familiar Bond', c.lv + ' ' + src(R.skill.Stealth) + ' ' + c.special.length, '6  3'); make('Fighter', 6, { feats: { c1: 'Iron Will', c3: 'Familiar Bond', c5: 'Improved Familiar Bond' }, fam: { kind: 'Cat' } }); want('Improved Familiar Bond', src(R.skill.Stealth), 3);
    c = make(W, 5, { ...cat, archetypes: ['Clocksmith'] }); want('clocksmith: half the bonus', src(R.skill.Stealth), 1); make('Witch', 5, { archetypes: ['Gingerbread Witch'], choices: { Witch: { familiar: { 1: 'Cat' } } } }); want('gingerbread: no bonus', src(R.skill.Stealth) + '/' + src(R.skill.Perception), '/2'); make('Witch', 5, { archetypes: ['Venom Siphoner'], choices: { Witch: { familiar: { 1: 'Cat' } } } }); want('venom siphoner: no Alertness', src(R.skill.Perception), '');

    // improved familiars
    const imp = { arcaneBond: 'Familiar: Imp (Devil)', feats: { c7: 'Improved Familiar' }, alignment: 'LE' }; c = make(W, 7, imp); want('imp', familiarProblem(c) + '|' + c.abil.Int.total + ' ' + c.special.length + ' ' + c.type.slice(0, 8), '|13 5 outsider');
    want('imp without the feat', /needs the Improved Familiar feat/.test(familiarProblem(make(W, 7, { ...imp, feats: {} }))), true); want('imp too early', /7th level/.test(familiarProblem(make(W, 5, { ...imp, feats: { c5: 'Improved Familiar' } }))), true); want('imp for a good wizard', /alignment/.test(familiarProblem(make(W, 7, { ...imp, alignment: 'NG' }))), true); want('imp one step away', familiarProblem(make(W, 7, { ...imp, alignment: 'LN' })), '');

    // familiar adept: no Scribe Scroll, no bonus feats at 5th and 10th, one more opposition school
    make(W, 15, { archetypes: ['Familiar Adept'], school: 'Universalist School' }); want('familiar adept: Scribe Scroll', scribe(), 0); want('... bonus feats', bonus(), 'wz15'); want('... opposition schools', oppositionCount(), 1); want('... has a familiar to choose', R.familiar.none, true); want('... step', familiarTodo(W).map(t => t.done).join(), 'false');
    make(W, 15, { school: 'Evocation School' }); want('wizard: Scribe Scroll', scribe(), 1); want('... bonus feats', bonus(), 'wz5 wz10 wz15'); want('... opposition schools', oppositionCount(), 2); make(W, 5, { archetypes: ['Spirit Binder'] }); want('spirit binder: Scribe Scroll', scribe(), 0);
    const kept = (a, cls, k) => { C = blankFor(cls); C.archetypes = [a]; C.level = 20; return levelsWithFeature(cls, 20, k).join(' '); }; want('silver champion: mercies', kept('Silver Champion', 'Paladin', /mercy/i), '3 9 15'); want('summit sentinel: favored terrain', kept('Summit Sentinel', 'Ranger', /favored terrain/i), '3');

    // quick building and the page
    make(W, 5, { archetypes: ['Familiar Adept'] }); quickPicks(); R = calc(); want('quick picks choose the animal', !!(R.familiar && R.familiar.rec), true); make('Rogue', 1, { archetypes: ['Carnivalist'] }); quickPicks(); want('... for a carnivalist', !!famRec(C.fam.kind), true); make(W, 5, { arcaneBond: 'Bonded object: ring' }); quickPicks(); want('... a bond stays', C.arcaneBond, 'Bonded object: ring');
    want('every animal has numbers', D.familiars.filter(r => r.abil.length !== 6 || r.ac.length !== 3 || !r.sp || r.base.some(b => b < 0 || b > 10)).map(r => r.n).join(), ''); for (const r of D.familiars) { c = make(W, 9, { arcaneBond: 'Familiar: ' + r.n, feats: { c9: 'Improved Familiar' } }); if (!c || c.rec !== r || /NaN|undefined/.test(familiarCard(W, R) + familiarSheetCard(R))) want('card of ' + r.n, 'broken', 'fine'); }
    make(W, 5, { ...cat, fam: { name: '<b>Soot</b>' } }); want('a name is text', /<b>Soot/.test(familiarCard(W, R) + familiarSheetCard(R)), false); make('Fighter', 5); want('no familiar, no card', familiarCard('Fighter', R) + familiarSheetCard(R), '');
    want('an old save', (C = fromSaved({ rev: 25, cls: W, arcaneBond: 'Familiar: Cat', level: 3 }), ensureLevels(), calc().familiar.rec.n), 'Cat');
    C = blankFor(W); Object.assign(C, cat, { level: 5 }); ensureLevels(); render(); return { fails, n };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('PAGE ERROR', e);
  console.log(`familiar.js: ${out.n - out.fails.length} of ${out.n} checks pass`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
