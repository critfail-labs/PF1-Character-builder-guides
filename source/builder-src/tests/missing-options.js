// names-ok: this file types the printed names of gods on purpose, to check that they are recognised and never shown
// Character options added in v0.42 that no earlier version had: familiar archetypes, NPC classes, bardic masterpieces, vows,
// oaths and the other small option lists, variant multiclassing and the other optional rules, drake companions.
// Usage: node tests/missing-options.js <page>. Prints FAIL lines and exits 1 on any failure.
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
    const make = (cls, level, more = {}) => { C = blankFor(cls); C.level = level; ensureLevels(); C.eitr = false; Object.assign(C, more); C = fromSaved(JSON.parse(JSON.stringify(C))); ensureLevels(); R = calc(); return R; };
    const part = (label, f) => { try { f(); } catch (e) { fails.push(`${label}: ${e.stack.split('\n').slice(0, 3).join(' | ')}`); } };

    part('familiar archetypes', () => {
      const fam = (level, arch, more = {}, cls = 'Wizard', kind = 'Cat') => make(cls, level, { ...(cls === 'Wizard' ? { arcaneBond: 'Familiar: ' + kind } : { choices: { [cls]: { familiar: { 1: kind } } } }), ...more, fam: { arch: [].concat(arch), ...(more.fam || {}) } }).familiar;
      const sk = (c, s) => (c.skills.find(x => x.n === s) || {}).total, has = (c, re) => c.special.some(t => re.test(t));
      want('all 22 have rules', Object.keys(FAM_ARCH_RULES).filter(a => FAM_ARCHETYPE.get(lc(a))).length + '/' + D.fam_archetypes.length, '22/22');
      for (const a in FAM_ARCH_RULES) for (const lv of [1, 5, 11, 20]) { const c = fam(lv, a); if (!c || !Number.isFinite(c.hp.total) || !Number.isFinite(c.ac.total) || c.special.some(t => /undefined|NaN/.test(t))) fails.push(`${a} at ${lv}: bad numbers ${c && c.special.find(t => /undefined|NaN/.test(t))}`); n++; familiarCard(); }
      let c = fam(7, 'Mauler'); want('mauler Int', c.abil.Int.total, 6); want('mauler Str', c.abil.Str.total, 3 + 3); want('mauler loses speech', has(c, /^Speak with master/), false);
      c = fam(10, 'Sage'); want('sage Int', c.abil.Int.total, 15);
      const hp = fam(12, []).hp.total; c = fam(12, 'Figment'); want('figment hp', c.hp.total, Math.floor(R.hp.main / 4)); c = fam(12, 'Protector'); want('protector hp', c.hp.total, R.hp.main); want('usual hp', hp, Math.floor(R.hp.main / 2));
      const raven = fam(5, [], {}, 'Wizard', 'Raven\\*'), dip = sk(raven, 'Diplomacy'); c = fam(5, 'Ambassador', {}, 'Wizard', 'Raven\\*'); want('ambassador Diplomacy goes up', sk(c, 'Diplomacy') > (dip ?? -9), true);
      fam(5, []); const perc = R.skill.Perception.total; fam(5, 'Mauler'); want('mauler keeps Alertness', R.skill.Perception.total, perc); fam(5, 'Protector'); want('protector: no Alertness', R.skill.Perception.total, perc - 2);
      fam(5, []); const st = R.skill.Stealth.total; fam(5, 'Egotist'); want('egotist: no kind bonus for the master', R.skill.Stealth.total, st - 3);
      c = fam(5, ['Mauler', 'Protector']); want('two that change the same thing', c.X.clash.length > 0, true); c = fam(5, 'School Familiar', { school: 'Evocation' }); want('school familiar', c.X.list[0].why + has(c, /evocation/), 'true');
      c = fam(10, 'Patron Familiars', { choices: { Witch: { familiar: { 1: 'Cat' }, patron: { 1: 'Agility' } } } }, 'Witch'); want('patron familiar: agility', c.X.list[0].why + '|' + c.speed, '|50 ft.');
    });
    part('NPC classes', () => {
      want('five of them', ['Adept', 'Aristocrat', 'Commoner', 'Expert', 'Warrior'].every(c => CLS(c) && CLS(c).npc), true);
      let r = make('Warrior', 6); want('warrior BAB and saves', [r.bab, r.save.fort.total, r.save.will.total].map(x => x && x.total != null ? x.total : x).join(), '6,5,2'); want('warrior proficiencies', [weaponProf(EQUIP.get('longsword')), armorHeld().has('heavy armor')].join(), 'true,true');
      make('Commoner', 3, { choices: { Commoner: { weapon: { 1: 'Sickle' } } } }); want('commoner: only the chosen weapon', [weaponProf(EQUIP.get('sickle')), weaponProf(EQUIP.get('dagger'))].join(), 'true,false');
      make('Expert', 3, { choices: { Expert: { skill: { 1: 'Use Magic Device', '1_2': 'Stealth' } } } }); want('expert: ten picks', choiceSlots('Expert', 3).length, 10); want('expert class skills', [...classSkillsOf('Expert', 3)].sort().join(), 'Stealth,Use Magic Device'); want('expert: simple weapons', weaponProf(EQUIP.get('dagger')), true);
      r = make('Adept', 8, { fam: { kind: 'Cat' } }); want('adept casts', [castingOf('Adept').cast, castingOf('Adept').list, r.casterCalc[0].maxSpell].join(), 'Wis,adept,3'); want('adept familiar', r.familiar && r.familiar.rec.n, 'Cat'); want('adept spell list', D.spells.filter(s => s.lv.adept != null).length > 60, true);
    });
    part('paladin oaths', () => {
      const oaths = D.archetypes.filter(a => a.oath); want('fifteen', oaths.length, 15);
      for (const o of oaths) { make('Paladin', 20, { archetypes: [o.n] }); const SB = castingOf('Paladin'); want(o.n + ': a spell at each level', Object.values(SB.added || {}).sort().join(), '1,2,3,4'); }
      make('Paladin', 12, { archetypes: ['Oath against Undeath'] }); want('undeath takes', [replacedBy('Aura of resolve'), !!takenAt('Paladin', 'mercy', 3), !!takenAt('Paladin', 'mercy', 6)].join(), 'Oath against Undeath,true,false');
      want('two oaths that clash', archConflicts(['Oath against Corruption', 'Oath against Savagery']).length > 0, true); want('two that fit', archConflicts(['Oath of Chastity', 'Oath of Vengeance']).filter(x => x.hard && x.hard.length).length, 0);
      const base = make('Paladin', 5).save.will.total - R.mod.Cha; const ch = make('Paladin', 5, { archetypes: ['Oath of Chastity'] }); want('chastity: Will but no divine grace on Fortitude', [ch.save.will.total - ch.mod.Cha, replacedBy('divine grace')].join(), [base, 'Oath of Chastity'].join());
      make('Paladin', 5, { archetypes: ["Oath of the People's Council"] }); want('council class skills', [classSkillsOf('Paladin', 5).has('Linguistics'), classSkillsOf('Paladin', 5).has('Ride')].join(), 'true,false');
    });
    part('vows', () => {
      const plain = make('Monk', 6), v = make('Monk', 6, { choices: { Monk: { vow: { 1: 'Chains', '1_2': 'Truth' } } } });
      want('chains', [v.ac.total - plain.ac.total, v.speed.total - plain.speed.total].join(), '-1,-10'); want('ki', vowKiTotal('Monk', 6), 3); want('still mind', replacedBy('Still mind'), 'Monk vows'); want('one more row', choiceSlots('Monk', 6).filter(s => s.sp.id === 'vow').length, 3);
      make('Monk', 6, { archetypes: ['Qinggong Monk'], choices: { Monk: { qiHighJump: { 5: 'Barkskin' } } } }); want('ki power for high jump', [replacedBy('High jump'), replacedBy('Slow fall 20 ft.')].join(), 'Qinggong ki power: Barkskin,'); want('ki powers read', QINGGONG().length > 50 && QINGGONG().every(p => p.min >= 4), true);
    });
    part('masterpieces', () => {
      const all = [...masterpieces('Bard'), ...masterpieces('Skald')]; want('every one has a Perform, ranks and price', all.filter(r => !r.kinds.length || !r.ranks || !r.costLevel || r.kinds.some(k => !/^Perform \(/.test(performName(k)) || !Object.values(PERFORM_TYPES).includes(performName(k)))).map(r => r.n).join(), '');
      const b = make('Bard', 7), k2 = b.casterCalc[0].known[2].base; const p = make('Bard', 7, { choices: { Bard: { piece: { 1: 'The Cat-Step (Dance)' } } } }); want('costs a spell known', p.casterCalc[0].known[2].base, k2 - 1);
      const f = make('Bard', 7, { choices: { Bard: { piece: { 1: 'The Cat-Step (Dance)' }, piecePay: { 1: 'c5' } } } }); want('or a feat', [f.casterCalc[0].known[2].base, featSlots().find(s => s.key === 'c5').fixed].join(), `${k2},Bardic Masterpiece: The Cat-Step`);
      const a = make('Bard', 7, { vp: { 2: 'Perform (dance)', 6: 'Perform (sing)' }, choices: { Bard: { advanced: { 6: 'Expanded Versatility' }, advancedSkill: { 6: 'Perform (dance): Bluff' } } }, skills: { 'Perform (dance)': 7 } }); want('expanded versatility', (a.vpSub.Bluff || {}).perf, 'Perform (dance)'); want('no second skill', a.vpSub['Sense Motive'] == null, true);
      make('Bard', 7, { vp: { 2: 'Perform (dance)' }, choices: { Bard: { advanced: { 6: 'Martial Performance' }, advancedWeapon: { 6: 'Longspear' } } } }); want('martial performance weapons', choiceOptions(choiceSlots('Bard', 7).find(s => s.sp.id === 'advancedWeapon')).length > 10, true);
    });
    part('swaps', () => {
      make('Gunslinger', 8); const n0 = featSlots().length; make('Gunslinger', 8, { choices: { Gunslinger: { dare: { 4: 'Out for Blood' }, renowned: { 1: 'Thundering Shot' }, renownedFor: { 1: 'Deadeye' } } } }); want('a dare costs a bonus feat', featSlots().length, n0 - 1);
      want('renowned deed', [replacedBy("gunslinger's dodge"), replacedBy('deadeye'), replacedBy('quick clear')].join(), 'Thundering Shot,Thundering Shot,'); want('the other deed: choices', choiceOptions(choiceSlots('Gunslinger', 8).find(s => s.sp.id === 'renownedFor')).map(r => r.n).join(), 'Deadeye,Quick clear');
      make('Swashbuckler', 11, { choices: { Swashbuckler: { renowned: { 1: 'Vengeful Heart', 11: 'Vengeful Soul' } } } }); want('vengeful soul', [replacedBy('subtle blade'), replacedBy('derring-do')].join(), 'Vengeful Soul,Vengeful Heart');
      make('Cavalier', 5, { choices: { Cavalier: { standard: { 5: 'Knave Standard' } } } }); want('standard', replacedBy('Banner'), 'Knave Standard');
      make('Ranger', 9, { archetypes: ['Trapper'] }); want('trapper picks', choiceSlots('Ranger', 9).filter(s => s.sp.id === 'trap').map(s => s.k).join(), '5,7,9'); make('Ranger', 9, { archetypes: ['Skirmisher'] }); want('skirmisher picks', choiceSlots('Ranger', 9).filter(s => s.sp.id === 'trick').length + ' of ' + (HUNTER_TRICKS().length > 15), '3 of true');
      const g = make('Gunslinger', 9, { archetypes: ['Commando'], choices: { Gunslinger: { trap: { 5: 'Fire Trap' } } } }); want('commando gives up gun training', !!takenAt('Gunslinger', 'gun training 1', 5), true);
      make('Oracle', 5, { archetypes: ['Dual-Cursed Oracle'], choices: { Oracle: { mystery: { 1: 'Battle' } } } }); want('dual-cursed', choiceSlots('Oracle', 5).filter(s => s.sp.id === 'curse2' || (s.sp.id === 'rev' && s.k === 5)).length + ' ' + revelations().slice(-2).map(r => r.n).join(), '2 Misfortune,Fortune');
      make('Fighter', 10, { classLevels: [...Array(5).fill('Fighter'), ...Array(5).fill('Hidden Order Knight'), ...Array(10).fill('Fighter')], choices: { 'Hidden Order Knight': { order: { 1: 'Order of the Rack' } } } }); want('first discipline is the order\'s', choiceOptions(choiceSlots('Hidden Order Knight', 5).find(s => s.sp.id === 'discipline')).map(r => r.n).join(), 'Censor (Su; Order of the Rack)');
      make('Druid', 5, { bond: 'herbalism' }); want('herbalism: no companion, no domain', [compLevel(), domainsOf('Druid').length].join(), '0,0'); want('herbalism card', /Free herbal concoctions/.test(VIEWS.bond(R)), true);
    });
    part('items', () => { const it = n => findItem(n); want('artifact', it('Aegis').kind, 'artifact'); want('cursed', it('Amulet of Inescapable Location').kind, 'cursed'); want('necrograft price', it('Necrograft Arm').gp, 12000); for (const n of ['Rowboat', 'Ballista', 'Wagon', 'Horse, heavy']) want(n, !!(EQUIP.get(lc(n)) || D.equipment.find(e => lc(e.n).startsWith(lc(n).split(',')[0]))), true); want('engines are not hand weapons', D.equipment.some(e => e.g === 'weapons-siege'), false); });
    part('optional rules', () => {
      const cl = (...x) => x.flatMap(([c, n]) => Array(n).fill(c));
      let r = make('Fighter', 20, { classLevels: cl(['Fighter', 11], ['Rogue', 9]), opt: { frac: true } }); want('fractional BAB, the book example', r.bab, 17);
      r = make('Barbarian', 2, { classLevels: cl(['Barbarian', 1], ['Fighter', 19]), opt: { frac: true } }); want('good save +2 only once', [r.baseSave.fort, r.baseSave.ref, r.baseSave.will].join(), '3,0,0');
      for (const c of CLASSES) for (const lv of [1, 4, 7, 13, 20]) { make(c, lv); const a = baseAt(); C.opt = { frac: true }; const b = baseAt(); want(`fractional, single class ${c} ${lv}`, [b.bab, b.fort, b.ref, b.will].join(), [a.bab, a.fort, a.ref, a.will].join()); }
      const plain = make('Fighter', 14, { attacks: [{ weapon: 'Longsword', hand: 'one', abil: 'Str' }], pointBuy: { Str: 16, Dex: 12, Con: 14, Int: 8, Wis: 10, Cha: 8 } }), before = [plain.ac.total, plain.touch.total, plain.save.fort.total, plain.abil.Str.total, plain.abil.Wis.total];
      const atk = plain.attacks[0].its[0]; r = make('Fighter', 14, { attacks: [{ weapon: 'Longsword', hand: 'one', abil: 'Str' }], pointBuy: { Str: 16, Dex: 12, Con: 14, Int: 8, Wis: 10, Cha: 8 }, opt: { abp: true } });
      want('ABP at 14: AC, touch, Fort, Str, Wis', [r.ac.total, r.touch.total, r.save.fort.total, r.abil.Str.total, r.abil.Wis.total].map((v, i) => v - before[i]).join(), '7,2,6,4,4'); want('ABP attack', r.attacks[0].its[0] - atk, 3 + 2);
      C.looks = { age: '40', height: '6 ft.', weight: '180 lbs.', gender: 'x' }; want('age and height on the sheet', /6 ft\./.test(sheetHtml(calc())), true);
      want('ABP halves wealth', usualWealth('Fighter', 10), 31000);
      r = make('Wizard', 5, { opt: { bg: true }, bgRanks: { 'Craft (alchemy)': 5 } }); want('background ranks count', [r.ranksAvail.bg, r.skill['Craft (alchemy)'].r].join(), '10,5');
      const y = make('Wizard', 5), o = make('Wizard', 5, { race: Object.assign({}, C.race, { mode: 'standard', std: 'Human' }), looks: { age: '53' } }), hum = make('Wizard', 5, { race: Object.assign({}, C.race, { mode: 'standard', std: 'Human' }) });
      want('old human by years', ABIL.map(a => o.abil[a].total - hum.abil[a].total).join(), '-3,-3,-3,2,2,2'); C.looks = {}; rollLooks(); want('rolled looks', /^\d+ ft\. \d+ in\.$/.test(C.looks.height) && +C.looks.age >= 17, true);
      r = make('Fighter', 6, { opt: { stamina: true, wounds: true, vigor: true } }); want('stamina', staminaPool(r), r.bab + r.mod.Con); want('four numbers', optionalNumbers(r).length, 4); want('off: none', (C.opt = {}, optionalNumbers(calc()).length), 0);
      C.opt = { bg: true }; C.looks = { age: '40' }; const old = C; C = keepHouseRules(blankFor('Bard'), old); want('a new character keeps the table rules', [C.opt.bg, C.looks.age].join(), 'true,');
    });
    part('variant multiclassing', () => {
      const vmc = (second, level, picks = {}, cls = 'Fighter', more = {}) => make(cls, level, { opt: { vmc: true }, vmc: second, choices: { [VMC]: picks }, ...more });
      want('all 19 classes', Object.keys(D.vmc).length + '/' + Object.values(D.vmc).filter(x => x.length >= 5).length, '19/19'); want('each has rules', Object.keys(D.vmc).filter(c => !VMC_RULES[c]).join(), '');
      for (const c of Object.keys(D.vmc)) for (const lv of [1, 3, 7, 11, 15, 19, 20]) { const main = c === 'Fighter' ? 'Bard' : 'Fighter', r = vmc(c, lv, {}, main); // every list has something to pick, nothing breaks
        for (const s of choiceSlots(VMC, lv)) if (!['deity'].includes(s.sp.field) && s.sp.id !== 'rev' && !choiceRecs(s.sp, s).length) fails.push(`${c} ${lv}: empty list ${s.sp.id}`);
        const h = VIEWS.class(r) + sheetHtml(r) + JSON.stringify(r20Features()); n++; if (/undefined|NaN|\[object/.test(h.replace(/<option[^>]*>/g, ''))) fails.push(`${c} ${lv}: ${h.match(/.{50}(undefined|NaN|\[object).{30}/)?.[0]}`); }
      let r = vmc('Rogue', 19); want('feats lost', featSlots().filter(s => /^c\d/.test(s.key)).map(s => s.lvl).join(), '1,5,9,13,17'); want('sneak attack', r.sneak.total, 4); want('evasion counts as a feature', hasFeature('evasion', 19), true); want('not at 10', hasFeature('evasion', 10), false);
      r = make('Fighter', 19, { vmc: 'Rogue' }); want('off: nothing', [featSlots().filter(s => /^c\d/.test(s.key)).length, r.sneak.total].join(), '10,0');
      vmc('Rogue', 5, {}, 'Rogue'); want('not your own class', vmcClass(), '');
      const b0 = make('Bard', 19, { attacks: [{ weapon: 'Longsword', hand: 'one', abil: 'Str' }] }).attacks[0].its[0]; r = vmc('Fighter', 19, { group: { 11: 'Blades, Heavy' } }, 'Bard', { attacks: [{ weapon: 'Longsword', hand: 'one', abil: 'Str' }] }); want('weapon training', r.attacks[0].its[0] - b0, 2);
      vmc('Druid', 7, {}, 'Fighter', { comp: Object.assign({}, blank().comp, { kind: 'Wolf' }) }); want('companion at level - 4', compLevel(), 3); C.level = 11; ensureLevels(); want('then full level', compLevel(), 11); C.level = 15; ensureLevels(); want('wild shape', [wildSource().uses, wildForms().every(f => /Small|Medium/.test(f.rec.size))].join(), '2,true');
      r = vmc('Wizard', 6, {}, 'Fighter', { fam: { kind: 'Cat' } }); want('familiar at character level', r.familiar && r.familiar.lv, 6); r = vmc('Witch', 6, {}, 'Fighter', { fam: { kind: 'Cat' } }); want('witch familiar', !!r.familiar, true);
      vmc('Sorcerer', 11, { bloodline: { 1: 'Draconic Bloodline' } }); want('blood feat list', (featSlots().find(s => s.key === 'vmcs11').allow.names || []).length > 5, true);
      vmc('Oracle', 19, { mystery: { 1: 'Battle' } }); want('battle revelations', choiceSlots(VMC, 19).filter(s => s.sp.id === 'rev').map(s => choiceOptions(s).length).join(), '6,7,8');
      r = vmc('Monk', 15); want('monk: feat, AC', [hasFeat('Improved Unarmed Strike'), r.ac.parts.some(p => p.v === 3 && /variant/.test(p.src))].join(), 'true,true'); vmc('Cavalier', 19); want('two teamwork feats', featSlots().filter(s => /tactician/.test(s.why)).length, 2);
      r = vmc('Barbarian', 15); want('DR', r.E.filter(e => e.t === 'dr').reduce((t, e) => t + e.v, 0), 3); r = vmc('Bard', 11, { vp: { 11: 'Perform (oratory)' } }, 'Fighter', { skills: { 'Perform (oratory)': 11 } }); want('versatile performance', !!r.vpSub.Diplomacy, true);
    });
    part('drake companions', () => {
      const drake = (arch, level, picks = {}, more = {}) => { const cls = DRAKE_ARCH[arch].cls; return make(cls, level, { archetypes: [arch], choices: { [cls]: picks }, ...more }).pets[cls]; };
      for (const a in DRAKE_ARCH) for (const lv of [1, 4, 5, 9, 13, 20]) for (const [t] of DRAKE_TYPES) { const c = drake(a, lv, { drakeType: { [DRAKE_ARCH[a].from]: t } }), cls = DRAKE_ARCH[a].cls, h = VIEWS.class(R = calc()) + sheetHtml(R);
        want(`${a} ${lv}: a drake or none`, !!(c && !c.none), lv >= DRAKE_ARCH[a].from); want(`${a} ${lv}: no animal companion`, compLevel(), 0); n++; if (/undefined|NaN|\[object/.test(h.replace(/<option[^>]*>/g, ''))) fails.push(`${a} ${lv} ${t}: ${h.match(/.{60}(undefined|NaN|\[object).{30}/)?.[0]}`); }
      let c = drake('Drakerider', 1, { drakeType: { 1: 'Air' } }); want('starting drake', [c.size, c.hd, c.bab, c.save.fort.total, c.save.ref.total, c.ac.total, c.speed, c.hp.total, c.perHD, petFeatSlots('Cavalier', 1)].join(), 'Tiny,1,1,2,5,15,20 ft.,6,3,1'); want('tail is secondary', c.attacks.map(a => a.atk).join(), '2,-3');
      c = drake('Drakerider', 20, { drakeType: { 1: 'Air' }, drakePower: { 3: 'Scent', 7: 'Flight', 11: 'Flight, Improved', 15: 'Flight, Greater', 19: 'Intellect' } }); want('grown drake', [c.size, c.hd, c.abil.Str.total, c.abil.Dex.total, c.abil.Con.total, c.abil.Int.total, c.ac.total, c.speed].join(), 'Huge,15,24,9,19,8,' + (10 - 1 - 2 + 12 + 8) + ',30 ft., fly 80 ft. (good)');
      const slot = (cls, k) => choiceSlots(cls, 20).find(s => s.sp.id === 'drakePower' && s.k === k), fits = (cls, k) => choiceOptions(slot(cls, k)).map(r => r.n); want('needs flight first', [fits('Cavalier', 11).includes('Flight, Greater'), fits('Cavalier', 15).includes('Flight, Greater'), fits('Cavalier', 7).includes('Swim, Improved')].join(), 'false,true,false');
      c = drake('Drake Warden', 20, { drakeType: { 4: 'Fire' }, drakePower: { 6: 'Scent', 10: 'Energy Bite' } }); want('warden: level - 3, one size, two powers', [c.n, c.size, choiceSlots('Ranger', 20).filter(s => s.sp.id === 'drakePower').map(s => s.k).join('/')].join(), '17,Small,6/10'); want('breath of a fire drake', c.special.some(t => /Breath weapon 1\/day: 4d6 fire/.test(t)), true);
      make('Cavalier', 11, { archetypes: ['Drakerider'] }); quickPicks(); const q = calc().pets.Cavalier; want('Quick build fills it in', [!q.none, choiceTodo('Cavalier', 11).every(x => x.done), q.feats.length].join(), 'true,true,5');
    });
    part('deities', () => {
      const god = (align, ...dom) => { const d = D.deities.filter(d => d.align === align && dom.every(x => d.dom.includes(x))); return d.length ? d[0].n : `no ${align} god of ${dom}`; }; // the core deities come first
      const SUN = god('NG', 'Healing', 'Sun'), WAR = god('CN', 'Strength', 'War'), CITY = god('LN', 'Nobility', 'Travel');
      want('core and others', D.deities.length >= 447, true); want('every domain and subdomain exists', D.deities.flatMap(d => [...d.dom, ...[...d.sub, ...(d.more || [])].map(s => s + ' Subdomain')]).filter(x => !domainRec(x)).join(), ''); want('every weapon exists', D.deities.filter(d => d.weapon && !/unarmed| or |^(hammer|bow|stone dagger|repeating crossbow)$/.test(d.weapon) && !D.equipment.some(w => /^weapons-/.test(w.g) && weaponKey(w.n) === weaponKey(d.weapon))).map(d => d.weapon).join(), '');
      want('an entry reads', CITY, 'LN god: Earth, Law, Nobility, Protection, Travel (light crossbow)');
      want('entries hold nothing else', [...new Set(D.deities.flatMap(d => Object.keys(d)))].sort().join(), 'align,as,dom,key,more,n,sub,text,weapon'); want('each entry is only alignment, domains and weapon', D.deities.filter(d => d.n !== `${d.align} god: ${d.dom.join(', ')}${d.weapon ? ` (${d.weapon})` : ''}`).length, 0);
      const w = n => weaponProf(EQUIP.get(n)); make('Cleric', 3, { deity: SUN }); want('favored weapon', [w('scimitar'), w('greatsword')].join(), 'true,false'); make('Cleric', 3, { deity: 'Someone Else' }); want('unknown deity: can not tell', String(w('scimitar')), 'null'); make('Fighter', 3, { deity: SUN }); want('only from a class that gives it', w('scimitar') === true && !C.classLevels.includes('Fighter'), false);
      const ids = (cls, more) => { const r = make(cls, 3, more); return openItems(r).map(o => o.id).filter(x => /^deity/.test(x)).join(); };
      want('fits', ids('Cleric', { deity: SUN, alignment: 'NG', domains: ['Fire', 'Restoration Subdomain'] }), ''); want('domain not granted', ids('Cleric', { deity: SUN, alignment: 'N', domains: ['Fire', 'War'] }), 'deitydom:Cleric:War'); want('two steps away', ids('Cleric', { deity: SUN, alignment: 'LN', domains: ['Fire', 'Sun'] }), 'deityalign:Cleric');
      want('warpriest', ids('Warpriest', { deity: WAR, alignment: 'CN', blessings: ['War', 'Healing'] }), 'deitydom:Warpriest:Healing'); want('inquisition is always fine', ids('Inquisitor', { deity: WAR, alignment: 'CN', choices: { Inquisitor: { domain: { 1: 'Anger Inquisition' } } } }), '');
      for (const c of ['Cleric', 'Warpriest', 'Inquisitor', 'Paladin']) if (c !== 'Paladin' || CLASS_CHOICES.Paladin.some(s => s.id === 'deity')) want(c + ' card says what the deity grants', /Favored weapon/.test(VIEWS.class(make(c, 3, { deity: WAR }))), true);
      // names: recognised from an older character or a rule's text, never shown for it
      const old = n => fromSaved({ rev: 41, cls: 'Cleric', classLevels: Array(20).fill('Cleric'), deity: n }).deity;
      want('an older character opens without the name', [old('Hidden Sun Goddess'), old('hidden battle god '), old('Hidden Coin God')].join('|'), [SUN, WAR, CITY].join('|')); want('a name the builder does not know stays', [old('Someone Else'), old('')].join('|'), 'Someone Else|'); want('a name typed now stays', fromSaved({ rev: 42, deity: 'Hidden Sun Goddess' }).deity, 'Hidden Sun Goddess');
      make('Cleric', 3, { deity: SUN }); want('feat requirements', [worships('hidden sun goddess'), worships('hidden forge god'), worships('one of the eldest')].join(), 'true,false,'); want('trait requirements', [worshipsOneOf('[Halfling] Hidden Sun Goddess'), worshipsOneOf('Hidden Name 143, Hidden Battle God, Hidden Forge God, Hidden Name 146')].join(), 'true,false'); make('Cleric', 3, { deity: 'Hidden Sun Goddess' }); want('and by a typed name', [worships('hidden sun goddess'), worships('hidden forge god')].join(), 'true,false');
      // godFor(domains, alignment)
      want('godFor', [godFor(['Healing', 'Sun'], 'NG'), godFor(['Restoration Subdomain', 'Sun Domain'], 'CG'), godFor(['Nobility', 'Travel'], 'LN')].join('|'), [SUN, SUN, CITY].join('|')); want('godFor: none', [godFor(['Sun', 'Undead'], 'LG'), godFor(['Healing', 'Sun'], 'LE')].join('|'), '|');
      want('godFor keeps to one step', ['LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE'].filter(a => alignSteps(a, deityRec(godFor([], a)).align) !== 0).join(), ''); want('godFor without an alignment', deityRec(godFor(['War'], '')).dom.includes('War'), true);
    });
    part('obediences', () => {
      const serve = (cls, level, deity, feat, more) => make(cls, level, { deity: (deityRec(deity) || { n: deity }).n, feats: { c1: feat }, ...more }), named = r => obedienceFeatures().map(f => f.n).join('|');
      for (const d of D.deities) if (d.text) { const o = obedienceOf(d); n++; if (!o.rite || o.lists.some(l => l.boons.length !== 3 || !OBEY_FEATS.includes(l.feat))) fails.push('obedience of ' + d.n + ': three boons in each list'); }
      const plain = make('Fighter', 11).init.total; let r = serve('Fighter', 11, 'Hidden Entropy Fey', 'Fey Obedience'); want('initiative from the obedience', r.init.total - plain, 2); want('no boon before 12 Hit Dice', obedienceFeatures().length, 1);
      r = serve('Fighter', 11, 'Hidden Entropy Fey', 'Fey Obedience', { boons: { off: true } }); want('not performed today', r.init.total, plain);
      serve('Fighter', 16, 'Hidden Coin God', 'Deific Obedience', { alignment: 'LN' }); want('two exalted boons', named(), 'Obedience to your god|Ordered Mien (Sp)|Diplomatic Immunity (Ex)');
      serve('Fighter', 16, 'Hidden Coin God', 'Deific Obedience', { boons: { kind: 'Sentinel (Deific Obedience)' } }); want('picked boons', named(), 'Obedience to your god|Lawful Bulwark (Sp)|Unflagging Ally (Sp)');
      const levels = Array.from({ length: 20 }, (_, i) => i > 6 ? 'Evangelist' : 'Cleric');
      r = make('Cleric', 13, { classLevels: levels, deity: deityRec('Hidden Star Goddess').n, feats: { c1: 'Deific Obedience' } }); want('the prestige class gives two early', [levelsTaken('Evangelist'), obedienceHeld().list.kind, obedienceHeld().count].join(), '6,Evangelist,2');
      r = serve('Fighter', 12, 'Hidden Battle Oni', 'Fiendish Obedience', { alignment: 'LE' }); want('CMD from the obedience', r.cmd.parts ? r.cmd.parts.some(p => p.v === 4 && /Obedience/.test(p.src)) : /Obedience/.test(JSON.stringify(r.E.filter(e => e.t === 'cmd'))), true);
      want('a lesser fiend\'s boon counts per day', resourcesOf(r).filter(x => /endurance/i.test(x.n)).map(x => x.v).join(), '2');
      want('card and sheet', [/Obedience to your god/.test(VIEWS.feats(r)), /Obedience to your god/.test(sheetSpecial(r))].join(), 'true,true'); make('Fighter', 12); want('nothing without the feat', obedienceFeatures().length + obedienceCard().length, 0);
      serve('Fighter', 20, 'Hidden Beauty Goddess', 'Deific Obedience', { alignment: 'NG' }); want('sacred for the good', /sacred or profane/.test(obedienceFeatures().map(f => f.text).join()), false);
      const bad = [], base = make('Fighter', 20, { alignment: 'LN' }); for (const d of D.deities.filter(d => d.text)) for (const l of obedienceOf(d).lists) { const q = serve('Fighter', 20, d.n, l.feat, { boons: { kind: boonListName(l) } }); if (/undefined|NaN|\[object/.test(obedienceCard()) || !(q.ac.total >= base.ac.total - 4 && q.ac.total <= base.ac.total + 10)) bad.push(d.n); n++; } want('every list draws and counts', bad.join(), '');
    });
    part('gods without names', () => {
      const seven = make('Fighter', 12, { deity: deityRec('Hidden Still Rakshasa').n, alignment: 'LE', feats: { c1: 'Fiendish Obedience' } }), first = obedienceFeatures().map(f => f.text).join(); want('gods that read the same are one entry, with every obedience', [deityRec('Hidden Smoke Rakshasa') === deityRec('Hidden Blasphemy Rakshasa'), obedienceOf().rites.length, /Obedience <select/.test(obedienceCard())].join(), 'true,14,true');
      C.boons = { rite: '9' }; want('another of them', obedienceFeatures().map(f => f.text).join() !== first && obedienceFeatures().length === 2, true);
      const all = D.deities.map(d => d.text || '').join(' '); want('no name in the obediences', ['Hidden Sun Goddess', 'Hidden Star Goddess', 'Hidden Hell Prince', 'Hidden Ale God', 'Hidden Entropy Fey', 'Hidden Greed Lord', 'Hidden Wind Lord', 'Hidden Forge God'].filter(x => all.includes(x)).join(), ''); want('boons end where they should', /Divine Fighting Technique/.test(all), false);
      const h = JSON.stringify(D.deities.map(d => d.n)); want('nor in the list', /Hidden Coin God|Hidden Fate Goddess|Hidden Vengeance Angel|Eldest|Demon/.test(h), false);
    });
    part('technology', () => {
      const tech = [...D.equipment, ...D.items].filter(e => (e.tags || []).includes('technology')), wear = (cls, level, items, more) => make(cls, level, { gear: items.map(x => Object.assign({ item: x, qty: 1, effects: gearEffectGuess(x) }, more)) });
      want('the Technology Guide is in', tech.length >= 260, true); const ids = r => openItems(r).map(o => o.id).filter(x => /^implant/.test(x)).join();
      want('every record has a price, a group and a text', tech.filter(e => !e.g || !e.text && e.t == null && !e.lazy).length, 0);
      const bad = []; for (const e of tech) { const r = wear('Fighter', 10, [e.n]), g = gearEffectGuess(e.n); if (!r.ac.total || /NaN|undefined/.test(JSON.stringify([r.ac.total, r.save.will.total, g]))) bad.push(e.n); n++; } want('every item can be worn', bad.join(), '');
      const plain = make('Fighter', 10); let r = wear('Fighter', 10, ['Cyberfiber Muscles (Mark I)']); want('cyberfiber muscles', r.abil.Str.total - plain.abil.Str.total, 2);
      const will = plain.save.will.total, con = plain.abil.Con.total; let heavy = implantTotal(); want('implantation counts', heavy > 0 && heavy <= con, true); want('within the limit', ids(r) + (r.save.will.total - will), '0');
      r = wear('Fighter', 10, ['Cyberfiber Muscles (Mark I)'], { qty: 30 }); want('over the limit: -4 on saves', [r.save.will.total - will, /implants/.test(ids(r))].join(), '-4,true');
      const arms = D.items.filter(e => e.slot === 'cybertech arm').map(e => e.n), brain = D.items.filter(e => e.slot === 'cybertech brain').map(e => e.n); want('two arms', /implantslot:arm/.test(ids(wear('Fighter', 10, arms.slice(0, 2)))), false); want('one brain', /implantslot:brain/.test(ids(wear('Fighter', 10, brain.slice(0, 2)))), true); want('unless one is meshed', /implantslot:brain/.test(ids(wear('Fighter', 10, [...brain.slice(0, 2), 'Implant Mesh']))), false);
      const hw = D.equipment.find(e => e.g === 'weapons-heavy' && !/ammun/i.test(e.cat || '')); want('a heavy weapon needs its own feat', [weaponProf((make('Fighter', 10), hw)), weaponProf((make('Fighter', 10, { feats: { c1: 'Exotic Weapon Proficiency (heavy weaponry)' } }), hw))].join(), 'false,true');
      const chip = gearOptions('Skillchip (Mark III)'); want('a skillchip asks for its skill', chip && chip.length === D.skills.length && /\+6/.test(chip[0].fx), true);
      want('needs the high setting', tech.filter(e => !(techTags().get(e) || []).includes('high')).map(e => e.n).slice(0, 5).join(), '');
    });
    part('anointings and psi-tech', () => {
      const names = (cls, id, k) => choiceOptions(choiceSlots(cls, C.level).filter(s => s.sp.id === id && s.k >= k)[0]).map(r => r.n.replace(/ \(.*/, ''));
      const psy = (l, amp) => make('Psychic', l, { base: { Str: 10, Dex: 10, Con: 10, Int: 18, Wis: 10, Cha: 10 }, choices: { Psychic: { amp } } });
      let r = psy(12, {}); const cmb = r.cmb.total ?? r.cmb, cmd = r.cmd.total ?? r.cmd, first = choiceSlots('Psychic', 12).find(s => s.sp.id === 'amp').key;
      want('psi-tech stands with the amplifications', [names('Psychic', 'amp', 11).includes('Laser Blast'), names('Psychic', 'amp', 1).includes('Laser Blast'), names('Psychic', 'amp', 1).includes('Techsmith')], 'true,false,true');
      const M = r.mod.Int; r = psy(12, { [first]: 'Kinetic Enhancement' }); want('kinetic enhancement', [(r.cmb.total ?? r.cmb) - cmb, (r.cmd.total ?? r.cmd) - cmd, M > 0], [M, M, true]);
      r = psy(12, { [first]: 'Mind Over Augmentation' }); want('mind over augmentation', implantLimit(r).v, r.abil.Int.total + 4); r = psy(12, { [first]: 'Radiation Resistance' }); want('radiation resistance', R.E.some(e => /radiation/.test(JSON.stringify(e))), true);
      make('Alchemist', 10); want('anointings for an alchemist', [names('Alchemist', 'disc', 2).includes('Mercurial Oil'), names('Alchemist', 'disc', 2).includes('Essence Booster'), names('Alchemist', 'disc', 8).includes('Essence Booster')], 'true,false,true');
      make('Witch', 10, { choices: { Witch: { patron: { 1: 'Transformation' } } } }); want('and a transformation witch', [names('Witch', 'hex', 10).includes('Mercurial Oil'), names('Witch', 'hex', 2).includes('Mercurial Oil')], 'true,false'); make('Witch', 10); want('no other witch', names('Witch', 'hex', 10).includes('Mercurial Oil'), false);
      make('Wizard', 10, { school: 'Transmutation' }); want('a transmuter', choiceSlots('Wizard', 10).filter(s => s.sp.id === 'anoint').length, 2); make('Wizard', 10, { school: 'Evocation' }); want('no evoker', choiceSlots('Wizard', 10).filter(s => s.sp.id === 'anoint').length, 0);
      make('Cleric', 10, { choices: { Cleric: { domain: { 1: 'Artifice' } } }, domains: ['Artifice', ''] }); want('an artifice cleric', choiceSlots('Cleric', 10).filter(s => s.sp.id === 'anoint').length, 1);
    });
    part('options that named a god', () => {
      const every = new Set(); (function walk(v, k) { if (typeof v === 'string') { if (k === 'n') every.add(v); } else if (Array.isArray(v)) v.forEach(x => walk(x, k)); else if (v && typeof v === 'object') for (const [q, x] of Object.entries(v)) { every.add(q); walk(x, q); } })(Object.assign({}, D, { renamed: null }), '');
      want('every new name is an option', Object.values(D.renamed).filter(n => !every.has(n)).join('; '), ''); want('no name is left', Object.values(D.renamed).filter(n => D.renamed[godKey(n)]).join(), '');
      const old = fromSaved({ rev: 42, cls: 'Paladin', level: 12, classLevels: [...Array(6).fill('Paladin'), ...Array(14).fill('Champion of Hidden Perfection God')], deity: 'Hidden Perfection God', archetypes: ['Hidden Name 884 Enforcer'], feats: { c1: "Hidden Hunt God's Blessing", c3: 'Power Attack' }, traits: [{ n: 'Chosen of Hidden Valor Goddess', effect: '' }], choices: { 'Champion of Hidden Perfection God': { x: { 1: 'Faithful (Hidden Forge God)' } } },
        gear: [{ item: 'Ring of Hidden Forge God', qty: 1, effects: '' }, { item: "+1 Hidden Star Goddess's star", qty: 1, effects: '' }, { item: 'Rope, silk', qty: 1, effects: '' }], backstory: 'Raised by the church of Hidden Forge God.', name: 'Hidden Hell Prince' });
      const t = JSON.stringify(Object.assign({}, old, { backstory: '', name: '', deity: '' })); want('an older character holds no old name', /Hidden Perfection God|Hidden Hunt God|Hidden Forge God|Iomed|Hidden Star Goddess/.test(t), false); want('what the player wrote stays', old.name + old.backstory, 'AsmodeusRaised by the church of Hidden Forge God.');
      C = old; ensureLevels(); const r = calc(); want('and keeps its class, archetype, feat, trait and gear', [levelsTaken(C.classLevels[7]) > 0 && !!D.classes[C.classLevels[7]], !!D.archetypes.find(a => a.n === C.archetypes[0]), hasFeat(C.feats.c1) && !!D.feats.find(f => f.n === C.feats.c1), !!TRAIT.get(lc(C.traits[0].n)), !!findItem(C.gear[0].item), !!findItem(C.gear[1].item.replace(/^\+1 /, '')), C.gear[2].item, r.ac.total > 9].join(), 'true,true,true,true,true,true,Rope, silk,true');
      want('requirements', [worships(lc(deityRec('Hidden Forge God').as[0])), worshipsOneOf('the ' + deityRec('Hidden Perfection God').as[0])].join(), 'false,true');
    });
    part('every new card draws', () => { for (const [cls, a] of [['Bard'], ['Skald'], ['Monk', 'Qinggong Monk'], ['Expert'], ['Commoner'], ['Adept'], ['Gunslinger', 'Commando'], ['Swashbuckler'], ['Cavalier'], ['Samurai'], ['Hunter', 'Patient Ambusher'], ['Magus', 'Spell Trapper'], ['Druid', 'Survivor'], ['Oracle', 'Dual-Cursed Oracle'], ['Ranger', 'Skirmisher'], ['Ranger', 'Trapper']]) { make(cls, 20, a ? { archetypes: [a] } : {}); for (const s of choiceSlots(cls, 20)) { const o = choiceOptions(s)[0]; if (o && s.sp.optional && !s.sp.field) ((C.choices[cls] = C.choices[cls] || {})[s.sp.id] = C.choices[cls][s.sp.id] || {})[s.key] = o.n; } R = calc(); const h = choiceCard(cls, 20, R); n++; if (/undefined|NaN/.test(h.replace(/data-p="[^"]*"/g, ''))) fails.push(`${cls} ${a || ''}: ${/.{60}(undefined|NaN).{30}/.exec(h)}`); } });
    return { fails, n };
  });
  for (const e of errors) out.fails.push('page error: ' + e);
  for (const f of out.fails) console.log('FAIL', f);
  console.log(`${out.n - out.fails.length}/${out.n} checks pass`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
