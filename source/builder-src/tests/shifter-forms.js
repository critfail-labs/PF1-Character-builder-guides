// The shapes of the shifter archetypes that replace or change wild shape (v0.43), numbers worked out by hand from the archetypes'
// text; the card and the Play screen's switches count the same; nothing leaks out of a form.
// Usage: node tests/shifter-forms.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    /** A dwarf (Str 16, Dex 14, Con 16, Wis 16) in hide armor with an amulet of mighty fists +1. */
    const mk = (arch, level, aspects = {}) => { C = blankFor('Shifter'); C.level = level; C.classLevels = {}; C.eitr = false; C.increases = {}; C.gear = [{ item: 'Hide armor', effects: 'AC armor +4; maxdex =4; acp =-3' }, { item: 'Amulet of mighty fists +1', effects: '' }];
      Object.assign(C.pointBuy, { Str: 16, Dex: 14, Con: 14, Wis: 14 }); Object.assign(C.race, { mode: 'standard', std: 'Dwarf' }); C.archetypes = [arch]; C.choices = { Shifter: { aspect: aspects } }; ensureLevels(); C.increases = {}; R = calc(); };
    const say = f => { C.wildForm = f; const c = wildChoice(R); if (c.form.n !== f) return `no ${f}`; const X = inForm(c.form);
      return `${formShownSize(c.form)} ${['Str', 'Dex', 'Con'].map(a => X.abil[a].total).join('/')}, AC ${X.ac.total} touch ${X.touch.total}, ${formSpeed(X)}, ${X.attacks.map(a => `${a.label} ${a.its.map(sgn).join('/')} ${a.dmg}`).join('; ')}`; };
    const tableCalc = opts => { TABLE = { cond: [], opts, neg: 0 }; try { return calc(); } finally { TABLE = null; } };
    const names = () => wildForms().map(f => f.n).join();

    mk('Fiendflesh Shifter', 1); want('fiend 1', say('Fiendish aspect'), 'Medium 16/14/16, AC 16 touch 12, 20 ft., Claws (2) +5/+5 1d4 +4; Gore +5 1d6 +4'); want('minutes a day', wildSource().uses, '4 minutes'); want('no gore without it', R.attacks.some(a => a.label === 'Gore'), false);
    mk('Fiendflesh Shifter', 14); want('fiend 14', names(), 'Fiendish aspect: daemon,Fiendish aspect: demon,Fiendish aspect: devil');
    want('demon: Str +4, bigger dice', say('Fiendish aspect: demon'), "Medium 20/14/16, AC 19 touch 12, 20 ft., fly 30 ft., Claws (2) +20/+20 2d8 +6; Shifter's fury (claw) +20/+15/+10 2d8 +6; Gore +20 1d8 +6");
    want('devil: Dex +4', say('Fiendish aspect: devil').slice(0, 33), 'Medium 16/18/16, AC 21 touch 14, '); want('daemon: Con +4', say('Fiendish aspect: daemon').slice(0, 15), 'Medium 16/14/20');
    want('resistance: 10, doubled in the aspect, once more for a demon', [['Fiendish aspect', 9], ['Fiendish aspect: demon', 9], ['Fiendish aspect: demon', 10], ['Fiendish aspect: demon', 16]].map(([f, l]) => { mk('Fiendflesh Shifter', l); return (/electricity =(\d+)/.exec(fiendResist('electricity', l)) || [])[1]; }).join(), '20,20,30,45');

    mk('Swarm Shifter', 4); want('swarm 4', say('Vermin form'), 'Large 18/12/16, AC 18 touch 12, 20 ft., Claws (2) +8/+8 1d6 +5; Swarmer +8 1d6 +1');
    mk('Swarm Shifter', 9); want('swarm flows', [...wildForms()].map(f => say(f.n).split(', ').filter(x => /climb|fly|burrow/.test(x)).join()).join(), 'climb 20 ft.,fly 20 ft.,burrow 20 ft.');
    want('swarmer dice', [4, 6, 7, 11, 15, 19, 20].map(l => { mk('Swarm Shifter', l); return R.attacks.find(a => a.label === 'Swarmer').dmg.split(' ')[0]; }).join(), '1d6,1d6,2d6,3d6,4d6,5d6,6d6');

    mk('Rageshaper', 2); want('rageshaper 2', say('Devastating form'), 'Large 20/14/20, AC 15 touch 9, 20 ft., Slams (2) +7/+7 1d6 +6');
    mk('Rageshaper', 10); want('two sizes from 10th', names(), 'Devastating form,Devastating form, two sizes larger'); mk('Rageshaper', 20); want('three from 20th', say('Devastating form, three sizes larger').slice(0, 36), 'Gargantuan 24/14/24, AC 12 touch 6, '.slice(0, 36));

    mk('Oozemorph', 6); want('ooze body: no gear', say('Ooze body'), 'Medium 16/14/16, AC 12 touch 12, 20 ft., climb 10 ft., Morphic weapons (3) +9/+9/+9 1d6 +3'); want('no animals before 8th', wildForms().length, 1);
    mk('Oozemorph', 8); want('up to three attacks with a tiger\'s kind of form', wildForms().filter(f => f.rec).every(f => { const a = wildForm(wildSource(), f).atk.filter(x => x.dice); return a.reduce((t, x) => t + x.count, 0) >= 3; }), true); want('Small and Medium', [...new Set(wildForms().filter(f => f.rec).map(f => f.rec.size))].sort().join(), 'Medium,Small');
    mk('Oozemorph', 15); want('Large animals and giants', wildForms().some(f => f.rec && f.rec.k === 'giant') && !wildForms().some(f => f.rec && f.rec.size === 'Huge'), true);
    want('weapons are left out of the ooze body', (C.attacks.push({ weapon: 'Club', base: 'Club', cls: 'Shifter', hand: 'one', abil: '', dmgAbil: '', enh: 0, mods: [] }), R = calc(), R.attacks.some(a => /Club/.test(a.label)) + ' ' + /Club/.test(say('Ooze body'))), 'true false');

    mk('Feyform Shifter', 4); want('fey 4', names(), 'Small fey,Medium fey'); want('Medium fey', say('Medium fey').slice(0, 33), 'Medium 18/14/18, AC 18 touch 14, '); want('Small fey', say('Small fey').slice(0, 32), 'Small 16/16/18, AC 20 touch 16, ');
    mk('Feyform Shifter', 10, { 9: 'Bear' }); want('aspects and fey', names(), 'Bear,Diminutive fey,Tiny fey,Small fey,Medium fey,Large fey,Huge fey');

    const el = { 1: 'Air', 5: 'Fire', 10: 'Water', 15: 'Earth' };
    mk('Elementalist Shifter', 4, el); want('one aspect at 4th', names(), 'Air'); want('Air 4', say('Air'), 'Medium 16/14/16, AC 15 touch 15, fly 60 ft. (average), Slam +8 1d6 +5'.replace('AC 15 touch 15', `AC ${10 + 2 + 3 + 1} touch ${10 + 2 + 3 + 1}`));
    mk('Elementalist Shifter', 15, el); want('all four', names(), 'Air,Fire,Water,Earth'); want('Earth 15', say('Earth').split(', ').slice(2, 5).join(', '), "20 ft., burrow 20 ft., Slam +19 2d6 +5; Shifter's fury (slam) +19/+14/+9 2d6 +4"); want('Fire: 50 ft.', say('Fire').split(', ')[2], '50 ft.');

    for (const [a, l] of [['Dragonblood Shifter', 5], ['Verdant Shifter', 4], ['Style Shifter', 5]]) { mk(a, l); want(`${a}: not yet`, /changes shape from \d+th level/.test(wildSource().none), true); }
    // a form and its switches count the same; nothing leaks; every form can be drawn
    for (const [a, l] of [['Fiendflesh Shifter', 14], ['Swarm Shifter', 14], ['Rageshaper', 20], ['Oozemorph', 9]]) {
      mk(a, l); const base = JSON.stringify([R.ac, R.abil, R.attacks.length]);
      for (const f of wildForms().filter(x => x.fixed)) { const form = wildForm(wildSource(), f), X = inForm(form), T = tableCalc(form.states);
        want(`${a} ${f.n}: the switches say the same`, [T.ac.total, T.abil.Str.total, T.cmb.total, T.attacks.map(x => x.dmg + x.its).join()].join(), [X.ac.total, X.abil.Str.total, X.cmb.total, X.attacks.map(x => x.dmg + x.its).join()].join());
        C.wildForm = f.n; want(`${a} ${f.n}: card`, new RegExp(`<h2>${f.n}`).test(wildShapeCard(R)) && wildSheetCard(R).includes(f.n), true); }
      want(`${a}: nothing leaks`, JSON.stringify([calc().ac, R.abil, R.attacks.length]) === base && FORM === null, true);
    }
    // other states that change size or numbers
    const other = (cls, level, arch, choices, on) => { C = blankFor(cls); C.level = level; C.eitr = false; C.gear = []; C.archetypes = [arch]; C.choices = choices; ensureLevels(); C.attacks = [{ weapon: 'Unarmed strike', base: 'Unarmed strike', cls, hand: 'one', abil: '', dmgAbil: '', dmg: '', enh: 0, mods: [] }];
      const was = calc(), now = on ? tableCalc(on) : was; return { was, now, d: k => k(now) - k(was) }; };
    let x = other('Vigilante', 12, 'Brute', {}, ['Vigilante identity']); want('Brute: full base attack bonus in the identity', [x.was.bab, x.now.bab, x.now.attacks[0].its.length].join(), '9,12,3'); want('Brute: Large', [x.d(r => r.ac.total), x.d(r => r.cmb.total), x.d(r => r.cmd.total), x.d(r => r.attacks[0].its[0])].join(), '-3,4,2,3');
    x = other('Barbarian', 14, 'Titan Mauler', {}, ['Titanic rage']); want('Titanic rage: CMB +1 for size, +1 for Str', x.d(r => r.cmb.total), 2);
    x = other('Medium', 13, 'Fiend Keeper', { Medium: { spirit: { 1: 'Champion' } } }, ['Dark communion: spirit power']); want('Fiend Keeper: spirit power', [x.d(r => r.save.fort.total), x.d(r => r.attacks[0].its[0]), x.d(r => r.cmd.total)].join(), '2,2,0');
    x = other('Skald', 8, 'Totemic Skald', { Skald: { totem: { 3: 'Bear' } } }, ['Song of the beast: Bear']); want('Totemic Skald: Con +4', x.d(r => r.abil.Con.total), 4);
    x = other('Vigilante', 12, 'Warlock', { Vigilante: { vig: { 2: 'Elemental Armor' }, elArmor: { 2: 'fire' } } }, ['Vigilante identity']); want('Warlock: elemental armor', x.now.E.some(e => e.t === 'resist:fire' && e.set === 10) || JSON.stringify(x.now.E.filter(e => /^resist/.test(e.t))), true);
    C = blankFor('Druid'); C.level = 8; C.archetypes = ['Season Keeper']; ensureLevels(); R = calc(); want('Season Keeper: plants at the full level, no elementals', [...new Set(wildForms().map(f => f.rec.k))].sort().join(), 'animal,plant');
    return { fails, n };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e)); for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
