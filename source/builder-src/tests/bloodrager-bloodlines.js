// Bloodrager bloodline powers (39-bloodrager-bloodlines.js), a kineticist's defense and utility talents and the shaman's Battle spirit
// (39-hybrid-occult.js, 66-option-effects.js), v0.43: every bloodline's rows name a power of its text and can be read at every level;
// the numbers at the levels the texts give; what the archetypes move, swap or drop.
// Usage: node tests/bloodrager-bloodlines.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && typeof calc === 'function');
  const { fails, n } = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, arch, level, picks) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.gear = []; C.eitr = false; C.race.mode = 'standard'; C.race.std = 'Human'; C.archetypes = arch ? [arch] : []; C.choices = { [cls]: picks }; ensureLevels(); C.increases = {}; R = calc(); };
    const state = name => (classStates().find(s => s.n === name) || {}).t || '';
    const has = (t, src = '') => R.E.some(e => e.t === t && e.src.includes(src)), val = (t, src) => R.E.filter(e => e.t === t && e.src.includes(src)).reduce((s, e) => s + (e.v != null ? e.v : e.set), 0);
    const cond = re => condEffects(R.E).map(x => x.txt).filter(x => re.test(x)).join('; ');
    const claws = () => naturalSources().map(s => `${s.t} (${s.when})`).join('; ');
    const blood = (b, level, arch = '', more = {}) => mk('Bloodrager', arch, level, Object.assign({ bloodline: { 1: `${b} Bloodline` } }, more));
    const rage = (b, levels, re, more) => levels.map(l => { blood(b, l, '', more); return (state('Rage').match(re) || ['-']).join('/'); }).join();
    // the table fits the texts, and every effect can be read
    want('bloodlines in the table', COPT.get('bloodrager-bloodlines').filter(r => !RAGER_POWERS[ragerBare(r)]).map(r => r.n).join(), '');
    want('bloodlines with a text', Object.keys(RAGER_POWERS).filter(b => !optionNamed('bloodrager-bloodlines', `${b} Bloodline`)).join(), '');
    for (const r of COPT.get('bloodrager-bloodlines')) {
      const list = ragerPowerList(r); want(`${r.n}: number of powers`, list.length, r.n === 'Hag Bloodline' ? 5 : 6); // the text has no 8th-level power of the hag's
      for (const [at, name] of RAGER_POWERS[ragerBare(r)]) want(`${r.n}: ${name} at ${at}`, list.some(p => p.at === at && samePower(p.n, name)), true);
      for (const l of [1, 4, 8, 12, 16, 20]) { blood(ragerBare(r), l, '', { dragon: { 1: 'Gold' }, element: { 1: 'Air' } }); want(`${r.n} ${l}: unreadable`, [...R.E, ...stateFx(classFxRows())].filter(e => e.t === '?').map(e => e.bad).join(), ''); }
    }
    // numbers while bloodraging
    want('destined AC', rage('Destined', [3, 4, 8, 20], /\+\d AC/), '-,+1 AC,+2 AC,+5 AC'); want('draconic resistance', rage('Draconic', [4, 8, 16], /resist fire \d+, \+\d AC/, { dragon: { 1: 'Gold' } }), 'resist fire 5, +1 AC,resist fire 10, +2 AC,resist fire 10, +4 AC');
    want('dragon wings', rage('Draconic', [11, 12, 16], /fly speed \d+/), '-,fly speed 60,fly speed 80'); want('abyssal strength', rage('Abyssal', [8, 12, 16, 20], /\+\d Str, -2 AC/), '-,+2 Str, -2 AC,+4 Str, -2 AC,+6 Str, -2 AC');
    want('black blood saves', rage('Black Blood', [8, 16], /\+\d saves vs ability drain/), '+2 saves vs ability drain,+4 saves vs ability drain'); want('kyton armor', rage('Kyton', [7, 8, 16], /\+\d AC/), '-,+4 AC,+8 AC');
    want('verdant bark', rage('Verdant', [4, 8, 12, 16, 20], /\+\d AC/), '+2 AC,+3 AC,+4 AC,+5 AC,+6 AC'); want('naga', rage('Naga', [8, 16, 20], /\+\d AC/), '+2 AC,+4 AC,+6 AC'); want('salamander', rage('Salamander', [1, 4, 8, 16], /-10 speed|\+\d AC/), '-10 speed,+1 AC,+2 AC,+3 AC');
    want('sphinx spell resistance', rage('Sphinx', [15, 16, 20], /SR \d+/), '-,SR 27,SR 31'); want('medusa perception', rage('Medusa', [4, 8], /\+\d Perception/), '+2 Perception,+4 Perception'); want('infernal poison', rage('Infernal', [4, 8], /\+\d saves vs poison/), '+2 saves vs poison,+4 saves vs poison');
    want('hag', rage('Hag', [11, 12, 16], /-2 Dex|\+\d Reflex vs spells/g), '-,-2 Dex,-2 Dex/+3 Reflex vs spells'); want('aquatic swim', rage('Aquatic', [4, 12], /swim speed \d+/), 'swim speed 30,swim speed 60'); want('shadow cold', rage('Shadow', [7, 8, 13, 18], /resist cold \d+|immune to cold/g), '-,resist cold 10,resist cold 20,resist cold 20/immune to cold');
    want('phoenix', rage('Phoenix', [4, 8], /resist fire \d+/), 'resist fire 5,resist fire 10'); want('elemental', rage('Elemental', [4, 8], /resist cold 10|swim speed 60/g, { element: { 1: 'Water' } }), 'resist cold 10,resist cold 10/swim speed 60');
    blood('Destined', 12); want('destined strike', state('Destined strike (one attack)'), '+6 attack (melee)'); blood('Kyton', 16); want('agony', state("Agony's embrace (after a critical hit on you)"), '+4 Str');
    // the powers of 20th level count all the time, the others don't
    blood('Celestial', 20); want('ascension', [has('immune:acid'), val('resist:fire', 'ascension'), has('speed:fly')].join(), 'true,10,false'); blood('Celestial', 19); want('before ascension', has('immune:acid'), false);
    blood('Aberrant', 20); want('aberrant damage reduction', R.E.filter(e => e.t === 'dr').reduce((s, e) => s + (e.v || 0) + (e.set || 0), 0), 6); blood('Undead', 20); want('undead damage reduction', val('dr', 'one foot'), 8);
    // what the class asks, and what archetypes make of the powers
    const asks = cls => choiceSlots(cls, C.level).map(s => s.sp.id); blood('Draconic', 4); want('asks for the dragon', asks('Bloodrager').includes('dragon'), true); blood('Fey', 4); want('no dragon to pick', asks('Bloodrager').includes('dragon'), false);
    const gold = { dragon: { 1: 'Gold' } };
    blood('Draconic', 7, 'Enlightened Bloodrager', gold); want('enlightened keeps the bloodline', asks('Bloodrager').includes('bloodline'), true); want('enlightened: nothing before 8th', claws() + /fire/.test(state('Rage')), 'false');
    blood('Draconic', 12, 'Enlightened Bloodrager', gold); want('enlightened at 12th', `${/claws/.test(claws())} ${/resist fire/.test(state('Rage'))} ${/fly/.test(state('Rage'))}`, 'true true false'); want('enlightened: no bloodline spells', Object.keys(choiceSpells('Bloodrager', 20)).length, 0);
    blood('Draconic', 9, "Prowler at World's End", gold); want('prowler at 9th', `${asks('Bloodrager').includes('bloodline')} ${/claws/.test(claws())} ${/resist fire/.test(state('Rage'))}`, 'true true true');
    blood('Destined', 8, 'Primalist', { primal: { 4: 'Reckless Abandon' } }); want('primalist', `${/luck|\+2 AC/.test(state('Rage'))} ${/\+3 attack/.test(state('Rage'))} ${!!state('Destined strike (one attack)')}`, 'false true true');
    blood('Destined', 8, '', { mutation: { 4: 'Blood Havoc' } }); want('mutation in place of a power', /\+2 AC/.test(state('Rage')), false);
    const cross = { bloodline2: { 1: 'Infernal Bloodline' }, dragon: { 1: 'White' }, power: { 1: 'Hellfire Strike (Infernal)', 4: 'Infernal Resistance (Infernal)', 8: 'Claws (Draconic)' }, spell: { 7: 'Shield' } };
    blood('Draconic', 4, 'Crossblooded Rager', cross); want('crossblooded at 4th', `${claws()}|${/resist fire 5/.test(state('Rage'))}${/resist cold/.test(state('Rage'))}`, '|truefalse'); want('crossblooded will', val('will', 'drawbacks'), -2);
    blood('Draconic', 8, 'Crossblooded Rager', cross); want('crossblooded: a lower power later', /claws/.test(claws()), true); want('crossblooded spells', JSON.stringify(choiceSpells('Bloodrager', 8)), '{"1":"Shield"}');
    blood('Draconic', 8, 'Id Rager'); want('id rager has no powers', claws() + ragerPowers('Bloodrager').length, '0');
    mk('Magus', 'Eldritch Scion', 12, { bloodline: { 1: 'Draconic Bloodline' }, dragon: { 1: 'Red' } }); want('eldritch scion', `${/resist fire 10, \+2 AC, fly speed 60/.test(state('Mystical focus'))} ${claws()}`, 'true 2 claws 1d8 +1d6 of your energy type (mystical focus)');
    mk('Magus', '', 12, { bloodline: { 1: 'Draconic Bloodline' } }); want('a plain magus has none', state('Mystical focus'), '');
    // kineticists
    const kin = (el, level, utility = {}, expanded = {}) => mk('Kineticist', '', level, { element: { 1: el }, expanded, utility });
    kin('Wood', 2); want('flesh of wood', val('ac', 'flesh of wood'), 1); want('flesh of wood with burn', state('Flesh of wood: 1 burn accepted for it'), '+2 AC'); want('no more burn at 2nd', state('Flesh of wood: 2 burn accepted for it'), '');
    kin('Void', 2); want('emptiness', `${val('resist:negative energy', 'emptiness')} ${cond(/emotion/)}`, '2 +1 Will vs emotion effects'); kin('Earth', 8); want('flesh of stone counts once', R.E.filter(e => e.t === 'dr').length, 1); want('stone with burn', state('Flesh of stone: 3 burn accepted for it'), 'DR +3');
    kin('Water', 10); want('shroud at most half more', [1, 2, 3, 5].map(k => !!state(`Shroud of water: ${k} burn accepted for it`)).join(), 'true,true,true,false'); kin('Fire', 8); want('no defense numbers for fire', classStates().some(s => /accepted/.test(s.n)), false);
    kin('Earth', 8, { 8: 'Expanded Defense' }, { 7: 'Water' }); want('expanded defense', val('ac', 'shroud of water'), 5); kin('Earth', 8, {}, { 7: 'Water' }); want('without the talent', val('ac', 'shroud of water'), 0);
    kin('Void', 8, { 2: 'Eyes of the Void', 8: 'Curse Breaker' }); want('void talents', `${val('sense:darkvision', 'eyes')} ${cond(/curses/)}`, '60 +4 saves vs curses and hexes'); kin('Wood', 8, { 6: 'Brachiation', 8: 'Herbal Antivenom' }); want('wood talents', `${cond(/forests/)}|${cond(/poison/)}`, '30 climb in forests|+5 saves vs poison');
    kin('Earth', 10, { 4: 'Earth Climb', 6: 'Tremorsense', 10: 'Earth Glide' }); want('earth talents', `${val('speed:burrow', 'glide')} ${has('sense:tremorsense (move action, touching earth)')} ${cond(/on earth and stone/)}`, '30 true 30 climb on earth and stone');
    kin('Water', 6, { 2: 'Cold Adaptation' }); want('cold adaptation', state('3 burn held'), 'resist cold 6'); kin('Earth', 6, { 2: 'Skilled Kineticist', 4: 'Skilled Kineticist, Greater' }); want('one more skill', choiceSlots('Kineticist', 6).filter(s => s.sp.id === 'kskill').length, 1);
    C.choices.Kineticist.kskill = { 4: 'Stealth' }; R = calc(); want('greater skilled kineticist', val('skill:Stealth', 'stealth'), 3);
    // shamans: a wandering spirit's stronger abilities come at 12th and 20th level, its manifestation never
    const sham = (level, spirit, wspirit) => mk('Shaman', '', level, { spirit: { 1: spirit }, wspirit: { 4: wspirit } });
    want('battle spirit', [1, 8, 16].map(l => { sham(l, 'Battle Spirit', ''); return state('Battle spirit'); }).join('; '), '+1 attack, +1 damage; +2 attack, +2 damage; +3 attack, +3 damage'); want('bane', [7, 8].map(l => { sham(l, 'Battle Spirit', ''); return !!state("Enemies' bane"); }).join(), 'false,true');
    want('wandering battle spirit', [3, 4, 11, 12].map(l => { sham(l, 'Lore Spirit', 'Battle Spirit'); return `${!!state('Battle spirit')}/${!!state("Enemies' bane")}`; }).join(), 'false/false,true/false,true/false,true/true');
    want('wandering stone spirit', [8, 11, 12].map(l => { sham(l, 'Lore Spirit', 'Stone Spirit'); return val('dr', 'stone'); }).join(), '0,0,3'); want('own stone spirit', [7, 8, 12].map(l => { sham(l, 'Stone Spirit', ''); return val('dr', 'stone'); }).join(), '0,2,3');
    sham(20, 'Lore Spirit', 'Wood Spirit'); want('no manifestation from a wandering spirit', val('ac', 'wood'), 0); sham(20, 'Wood Spirit', ''); want('manifestation', val('ac', 'wood'), 4);
    return { fails, n };
  });
  await browser.close(); fails.push(...errors.map(e => 'page error: ' + e));
  for (const f of fails) console.log('FAIL', f);
  console.log(`bloodrager-bloodlines: ${n} checks, ${fails.length} failures`); process.exit(fails.length ? 1 : 0);
})();
