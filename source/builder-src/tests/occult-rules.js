// Rules of the occult classes and the shaman that decide what may be picked (v0.46): kineticist talents and prerequisites, masterful
// tricks, major amplifications, spells known by implement school or amnesia, spells an archetype or prestige class adds, Extra Hex, unsworn shaman.
// Usage: node tests/occult-rules.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && typeof calc === 'function');
  const { fails, n } = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, arch, picks, classLevels) => { C = blankFor(cls); C.level = level; if (classLevels) C.classLevels = classLevels; C.archetypes = [].concat(arch || []); C.gear = []; C.eitr = false; C.race.mode = 'standard'; C.race.std = 'Human'; Object.assign(C.pointBuy, { Str: 10, Dex: 14, Con: 18, Int: 18, Wis: 16, Cha: 16 }); C.choices = { [cls]: picks || {} }; R = calc(); };
    const slot = (cls, id, key) => choiceSlots(cls, 20).find(s => s.sp.id === id && (key ? s.key === key : s.feat)), may = (cls, id, key, name) => { const s = slot(cls, id, key); return !!s && choiceOptions(s).some(r => coptKey(r.n) === lc(name)); };
    const keys = (cls, id) => choiceSlots(cls, levelsIn(cls)).filter(s => s.sp.id === id).map(s => s.key).join(), has = (name, k) => kinHas(k).includes(name);
    // kineticist: an element chosen again gives a talent of that element, a new one doesn't
    mk('Kineticist', 16, '', { element: { 1: 'Fire' }, expanded: { 7: 'Fire', 15: 'Air' } });
    want('element again at 7', [!!slot('Kineticist', 'utility', '7'), !!slot('Kineticist', 'utility', '15')], 'true,false'); want('a fire infusion there', may('Kineticist', 'utility', '7', 'Eruption'), true); want('no universal talent there', may('Kineticist', 'utility', '7', 'Kinetic Form'), false);
    mk('Kineticist', 16, '', { element: { 1: 'Fire' }, expanded: { 7: 'Air' } }); want('air not twice', [may('Kineticist', 'expanded', '15', 'Air'), may('Kineticist', 'expanded', '15', 'Fire')], 'false,true');
    // Extra Wild Talent: two talent levels under the best one
    mk('Kineticist', 11, '', { element: { 1: 'Fire' } }); C.feats = { 9: 'Extra Wild Talent' }; const x = slot('Kineticist', 'utility'); want('extra talent levels', Math.max(...choiceOptions(x).map(r => r.min || 1)) <= 5 && choiceOptions(x).some(r => /infusion/.test(r.ty)), true);
    // defense talents, and what an archetype gives, count for prerequisites
    mk('Kineticist', 10, '', { element: { 1: 'Aether' }, expanded: { 7: 'Water' } }); want('force ward from 2nd', [has('Force Ward', 1), has('Force Ward', 2), has('Shroud of Water', 10)], 'false,true,false');
    C.choices.Kineticist.utility = { 8: 'Expanded Defense' }; want('expanded defense', has('Shroud of Water', 10), true); want('force barrier', optionReady(wildTalents().find(r => r.n === 'Force Barrier'), kinHas(10), wildTalents()), true);
    mk('Kineticist', 10, 'Kinetic Chirurgeon', { element: { 1: 'Water' } }); want('chirurgeon', [has('Kinetic Healer', 1), may('Kineticist', 'utility', '2', 'Kinetic Healer')], 'true,false');
    mk('Kineticist', 10, 'Elemental Ascetic', { element: { 1: 'Water' } }); want('ascetic', [has('Kinetic Fist', 1), has('Shroud of Water', 10), may('Kineticist', 'infusion', '1', 'Kinetic Fist'), may('Kineticist', 'utility', '4', 'Expanded Defense')], 'true,false,false,false');
    mk('Kineticist', 10, 'Kinetic Knight', { element: { 1: 'Earth' } }); want('kinetic knight', ['Kinetic Blade', 'Blade Rush', 'Whip Hurricane'].map(t => has(t, 10)), 'true,true,false');
    mk('Kineticist', 9, '', { element: { 1: 'Wood' }, blast: { 1: 'Positive Blast' }, utility: { 2: 'Wood Healer' } }); want('wood healer counts', optionReady(wildTalents().find(r => r.n === 'Healing Burst'), kinHas(9), wildTalents()), true);
    mk('Kineticist', 9, '', { element: { 1: 'Void' }, blast: { 1: 'Negative Blast' } }); want('vampiric infusion fits negative blast', talentFits('infusion')(wildTalents().find(r => r.n === 'Vampiric Infusion'), { k: 9, sp: {} }), true);
    want('diadem', [planDiadem({ x: { 12: ["Kineticist's Diadem (lesser)"] } })].map(d => findItem(d.x[12][0]).n), 'Esoteric Diadem (Lesser)'); C.choices.Kineticist.element[1] = 'Fire'; want('fire diadem stays', planDiadem({ x: { 12: ["Kineticist's Diadem (lesser)"] } }), null);
    for (const [, , , grp, name] of GIVEN_OPTIONS) want(`${typeof name === 'function' ? name() : name} is an option`, !!optionNamed(grp, typeof name === 'function' ? name() : name), true);
    // mesmerist and psychic: options that wait for a level
    mk('Mesmerist', 12); want('masterful trick', [may('Mesmerist', 'trick', '10', 'Vision of Blood'), may('Mesmerist', 'trick', '12', 'Vision of Blood')], 'false,true');
    mk('Psychic', 12); C.feats = { 11: 'Extra Amplification' }; want('major amplification', [may('Psychic', 'amp', '7', 'Dual Amplification'), may('Psychic', 'amp', '11', 'Dual Amplification'), choiceOptions(slot('Psychic', 'amp')).some(r => IS_MAJOR.test(r.text || ''))], 'false,true,false');
    mk('Mesmerist', 10, 'Vox'); want('vox', [castingOf('Mesmerist').added['sonic scream'], castingOf('Mesmerist').added.shout], '2,4');
    mk('Mesmerist', 12, '', {}, Array(7).fill('Mesmerist').concat(Array(10).fill('Veiled Illusionist'), Array(3).fill('Mesmerist'))); C.choices['Veiled Illusionist'] = { archSpell: { 1: 'Color Spray', 3: 'Shadow Conjuration', 9: 'Weird' } }; R = calc();
    want('veiled illusionist', [keys('Veiled Illusionist', 'archSpell'), castingOf('Mesmerist').added['shadow conjuration'], castingOf('Mesmerist').added.weird === undefined], '1,2,3,4,5,4,true');
    // spells known
    const base = () => Object.values(R.known).map(k => k.base).join(); mk('Psychic', 11, 'Amnesiac'); want('amnesiac', base(), '9,5,5,4,2,1'); mk('Psychic', 5, 'Amnesiac'); want('amnesiac 5', base(), '6,2,1');
    for (const [arch, exp] of [['', '2,3,4,5,6,7'], ['Tome Eater', '2,3,3,4,5,6'], ['Battle Host', '1,2,2,3,4,5'], ['Necroccultist', '1,2,3,4,4,5'], ['Planar Harmonizer', '1,2,3,4,4,5'], ['Secret Broker', '1,2,3,4,5,6'], ['Reliquarian', '1,2,3,4,5,6'], ["Sha'ir", '2,2,4,4,6,6']]) want(`schools ${arch}`, [1, 2, 6, 10, 14, 18].map(l => { mk('Occultist', l, arch); return R.known[1].base; }), exp);
    const four = { 1: 'Necromancy Implements', '1_2': 'Illusion Implements', 2: 'Illusion Implements', 6: 'Evocation Implements' }; mk('Occultist', 6, '', { impl: { ...four, 6: 'Trappings of the Warrior' } }); want('a panoply teaches no spells', R.known[1].base, 3);
    mk('Occultist', 6, '', { impl: four }); C.spells = { 1: ['Color Spray', 'Disguise Self', 'Silent Image', 'Chill Touch'] }; R = calc(); want('one spell a school', openItems(R).filter(i => /^school:/.test(i.id)).map(i => /Silent Image/.test(i.title)), 'true');
    C.spells = {}; R = calc(); quickSpells(); R = calc(); want('quick spells keep to the schools', [C.spells[1].length, openItems(R).filter(i => /^school:/.test(i.id)).length], '4,0');
    // shaman
    mk('Shaman', 6, '', { spirit: { 1: 'Bones Spirit' } }); C.feats = { 3: 'Extra Hex' }; want('extra hex', [may('Shaman', 'hex', '', 'Bone Lock'), may('Shaman', 'hex', '', 'Evil Eye'), may('Shaman', 'hex', '4', 'Evil Eye')], 'true,false,true');
    mk('Witch', 6); C.feats = { 3: 'Extra Hex' }; want('a witch has the whole list', may('Witch', 'hex', '', 'Evil Eye'), true);
    mk('Shaman', 20, 'Unsworn Shaman', { wspirit: { 2: 'Flame Spirit', 6: 'Battle Spirit' } }); want('unsworn picks', ['hex', 'wspirit', 'animal', 'whex', 'spirit'].map(id => keys('Shaman', id)).join('|'), '1,4,8,12,16,20|2,6|1||'); want('spirit magic of both', slotSpells(R.casterCalc[0]).map(s => s[0].n), 'Flame (wandering),Battle (wandering)');
    want('minor spirits', [may('Shaman', 'hex', '1', 'Slumber'), may('Shaman', 'hex', '1', 'Ice Tomb'), may('Shaman', 'hex', '4', 'Flame Curse'), may('Shaman', 'hex', '1', 'Flame Curse')], 'true,false,true,false');
    const flame = l => { mk('Shaman', l, 'Unsworn Shaman', { wspirit: { 2: 'Flame Spirit' } }); return R.E.some(e => e.t === 'resist:fire'); }; want('greater spirit at 10th', [flame(9), flame(10)], 'false,true'); mk('Shaman', 1, 'Unsworn Shaman'); want('spirit magic from 2nd', !!R.domainSlots, false); mk('Shaman', 2, 'Unsworn Shaman'); want('spirit magic at 2nd', R.spd[1].dom, 1);
    // kineticists who use a mental score
    const blast = (arch, abil) => { mk('Kineticist', 8, arch, { element: { 1: 'Fire' } }); Object.assign(C.pointBuy, { Con: 10, Int: 10, Wis: 10, [abil]: 18 }); R = calc(); const m = kineticBlastRows(R.mod)[0].mods[0]; return [m.src, m.dmg, resourcesOf(R).find(r => r.n === 'Burn').v].join(' '); };
    want('blast and burn by archetype', [['', 'Con'], ['Psychokineticist', 'Wis'], ['Dark Elementalist', 'Int']].map(([a, b]) => blast(a, b)), '½ Con 2 7,½ Wis 2 4,½ Int 2 3');
    return { fails, n };
  });
  await browser.close(); for (const f of [...fails, ...errors]) console.log('FAIL ' + f);
  console.log(`${n} checks, ${fails.length + errors.length} failed`); process.exit(fails.length + errors.length ? 1 : 0);
})();
