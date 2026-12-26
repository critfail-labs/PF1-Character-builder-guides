// Natural attacks from race, feats, traits, class options, bloodlines and archetypes (v0.43, 33-natural-attacks.js): every entry
// of the tables names something that exists and can be read, and sample characters get the numbers worked out by hand.
// Usage: node tests/natural-attacks.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    // the tables
    const readable = (label, t) => want(`${label}: "${t}" can be read`, t.split(' | ').flatMap(x => x.split('; ')).every(x => NATURAL_ATTACK.test(x)), true);
    const texts = t => typeof t === 'function' ? Array.from({ length: 20 }, (_, i) => { try { return t(i + 1, 'Barbarian'); } catch (e) { return `broken: ${e.message}`; } }).filter(Boolean) : [t];
    C = blankFor('Fighter'); ensureLevels();
    for (const [k, x] of Object.entries(NATURAL_RACE)) { const [race, trait] = k.split('|'); want(`${k} exists`, raceTraitsOf(race).some(t => natKey(t.n) === natKey(trait)), true); readable(k, Array.isArray(x) ? x[0] : x); }
    for (const [k, x] of Object.entries(NATURAL_FEATS)) { want(`${k} exists`, D.feats.some(f => f.n === k), true); readable(k, x.t || x); }
    for (const [k, x] of Object.entries(NATURAL_TRAITS)) { want(`${k} exists`, D.traits.some(f => f.n === k), true); readable(k, x.t || x); }
    const archOnly = D.archetypes.map(a => a.text).join('\n').replace(/’/g, "'"), optionNames = new Set(D.class_opts.map(o => natKey(o.n))), inText = D.class_opts.filter(o => o.grp === 'oracle-mysteries').map(o => o.text).join('\n').replace(/’/g, "'");
    for (const [k, [t]] of Object.entries(NATURAL_OPTIONS)) { want(`${k} exists`, optionNames.has(natKey(k)) || archOnly.includes(k) || inText.includes(k), true); for (const x of texts(t)) readable(k, x); }
    for (const [cls, arch, , t] of NATURAL_CLASS) { want(`${cls} ${arch} exists`, !!D.classes[cls] && (!arch || D.archetypes.some(a => a.n === arch)), true); for (const x of texts(t)) readable(arch, x); }
    for (const [k, t] of Object.entries(BLOOD_POWERS)) { const [line, power] = k.split('|'); want(`${k} exists`, D.options.bloodline.some(b => b.n.startsWith(line) && b.text.replace(/’/g, "'").includes(power)), true); for (const x of texts(t)) readable(k, x); }
    // characters: Str 16, Dex 10
    const mk = (cls, level, o = {}) => { C = blankFor(cls); C.level = level; C.gear = []; C.eitr = false; C.increases = {}; C.race.mode = 'standard'; C.race.std = 'Dwarf'; Object.assign(C.pointBuy, { Str: 16, Dex: 10, Int: 14 }); const { race, alt, choices, feats, ...rest } = o;
      if (race) C.race.std = race; if (alt) C.race.alts = [{ n: alt, effect: '' }]; if (choices) C.choices = { [cls]: choices }; Object.assign(C, rest); ensureLevels(); C.increases = {}; if (feats) C.feats = Object.assign({}, C.feats, feats); R = calc(); return R; };
    const rows = () => R.attacks.filter(a => a.a.cls === 'Natural').map(a => `${a.label} ${a.its.map(sgn).join('/')} ${a.dmg}${a.crit === 'x2' ? '' : ' ' + a.crit}`).join('; ');
    const is = (label, exp, ...a) => { mk(...a); want(label, rows(), exp); };
    is('a dwarf has none', '', 'Fighter', 1);
    is('sahuagin: bite and claws', `Bite +${1 + mk('Fighter', 1, { race: 'Sahuagin' }).mod.Str} 1d4 ${sgn(R.mod.Str)}; Claws (2) +${1 + R.mod.Str}/+${1 + R.mod.Str} 1d4 ${sgn(R.mod.Str)}`, 'Fighter', 1, { race: 'Sahuagin' });
    is('barbarian: totem claws, bite, horns', 'Claws (2) (rage) +15/+15 1d8 +3 x3; Bite (rage) +10 1d4 +1; Gore (rage) +15 1d8 +3', 'Barbarian', 12, { choices: { rage: { 2: 'Beast Totem, Lesser (Su)', 4: 'Animal Fury (Ex)', 6: 'Fiend Totem, Lesser (Su)', 8: 'Beast Totem (Su)', 10: 'Beast Totem, Greater (Su)' } } });
    is('unchained animal fury is primary, alone 1½ Str', 'Bite (rage) +11 1d4 +4', 'Barbarian (Unchained)', 8, { choices: { rage: { 2: 'Animal Fury (Ex) (Unchained)' } } });
    is('feral mutagen', 'Claws (2) (mutagen) +9/+9 1d6 +3; Bite (mutagen) +9 1d8 +3', 'Alchemist', 8, { choices: { disc: { 2: 'Feral mutagen' } } });
    is('draconic sorcerer 7', 'Claws (2) +6/+6 1d6 +3', 'Sorcerer', 7, { bloodline: 'Draconic Bloodline' });
    is('dragon disciple: the bite too, 1½ Str', 'Claws (2) +10/+10 1d6 +5; Bite (dragon claws) +10 1d6 +7', 'Sorcerer', 9, { bloodline: 'Draconic Bloodline', classLevels: [...Array(5).fill('Sorcerer'), ...Array(4).fill('Dragon Disciple')] });
    want('blood of dragons: bloodline powers of sorcerer level 9', R.sorc.powers.map(p => p.lvl).join(), '1,3,9'); want('... its natural armor +2', R.E.some(e => e.t === 'ac' && e.type === 'natural' && e.v === 2 && /Draconic/.test(e.src)), true);
    mk('Bard', 9, { classLevels: [...Array(5).fill('Bard'), ...Array(4).fill('Dragon Disciple')] }); want('a bard dragon disciple has draconic powers by its own level', rows() + R.E.filter(e => /^Draconic/.test(e.src)).map(e => e.t + (e.v || e.set)).join(), 'Claws (2) +11/+11 1d4 +5; Bite (dragon claws) +11 1d6 +7ac1');
    mk('Sorcerer', 4, { bloodline: 'Draconic Bloodline', classLevels: ['Sorcerer', ...Array(3).fill('Dragon Disciple')] });
    want('dragon disciple 3 has the breath weapon early', R.sorc.powers.map(p => p.n).join(), 'Claws,Dragon Resistances,Breath Weapon'); want('... and its daily use', hookAll('resources', (f, n) => f(R, n)).flat().some(r => /Breath/.test(r.n) && r.v === 1), true);
    mk('Sorcerer', 15, { bloodline: 'Draconic Bloodline', classLevels: [...Array(5).fill('Sorcerer'), ...Array(10).fill('Dragon Disciple')] });
    want('wings 90 ft., blindsense 60 ft., two dragon forms', [R.moves.map(m => m.mode + m.ft).join(), R.E.find(e => e.t === 'sense:blindsense').set, wildForms().map(f => f.n).join()].join('|'), 'fly90|60|Medium dragon,Large dragon');
    is('abyssal bloodrager 8', 'Claws (2) (rage) +11/+11 1d8 +3', 'Bloodrager', 8, { choices: { bloodline: { 1: 'Abyssal Bloodline' } } });
    is('witch: hair uses Int', 'Hair (prehensile hair) +1 1d3 +1', 'Witch', 8, { choices: { hex: { 1: 'Prehensile Hair (Su)' } } });
    is('tiefling: one or the other', 'Bite +4 1d6 +4; Claws (2) +4/+4 1d4 +3', 'Fighter', 1, { race: 'Tiefling', alt: 'Maw or Claw' });
    is('a goblin\'s bite is printed for a goblin', `Bite ${sgn(2 + mk('Fighter', 1, { race: 'Goblin' }).mod.Str)} 1d4 ${sgn(Math.floor(R.mod.Str * 1.5))}`, 'Fighter', 1, { race: 'Goblin', alt: 'Hard Head, Big Teeth' });
    mk('Barbarian', 4, { choices: { rage: { 2: 'Beast Totem, Lesser (Su)' } } }); const was = R.attacks.find(a => /^Claws/.test(a.label)).its[0]; TABLE = { cond: [], opts: ['Rage'], neg: 0 }; const raging = calc().attacks.find(a => /^Claws/.test(a.label)).its[0]; TABLE = null; want('raging: +2 to hit from Str', raging - was, 2);
    C.attacks.push({ weapon: 'Claw', base: 'Claw', hand: 'nat1', abil: 'Str', dmgAbil: 'Str', dmg: '1d6', enh: 0, mods: [] }); R = calc(); want('claws typed by hand are not doubled', rows(), '');
    mk('Shifter', 4, { race: 'Changeling' }); want('a shifter\'s claws take the place of the race\'s', R.attacks.filter(a => /claw/i.test(a.label)).length, 1);
    mk('Druid', 8, { race: 'Tengu' }); C.wildForm = 'Tiger'; want('gone in wild shape', inForm(wildChoice(R).form).attacks.some(a => a.a.cls === 'Natural'), false);
    C = blankFor('Fighter'); C.level = 1; C.race.mode = 'custom'; C.race.size = 'Large'; C.race.traits = [{ n: 'Bite', param: '', effect: '' }, { n: 'Claws', param: '', effect: '' }, { n: 'Natural Attack', param: 'gore', effect: '' }]; ensureLevels(); R = calc();
    want('custom Large race', R.attacks.filter(a => a.a.cls === 'Natural').map(a => `${a.label} ${a.dice}`).join('; '), 'Bite 1d4; Claws (2) 1d6; Gore 1d8');
    return { fails, n };
  });
  out.fails.push(...errors.map(e => 'page error: ' + e)); for (const f of out.fails) console.log('FAIL ' + f);
  console.log(`${out.n} checks; ${out.fails.length} failures`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
