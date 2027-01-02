// Skinshaper druid: humanoid shapes by the book, and the Gambit house rule (her own body, untyped ability bonuses, tick boxes for alter
// self, one ability at a time from the 8th, 12th and 16th-level lists). Usage: node tests/skinshaper.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (level, gambit, shape, more = {}) => { C = blankFor('Druid'); C.level = level; C.gambit = gambit; C.archetypes = ['Skinshaper']; C.increases = {}; C.gear = []; Object.assign(C.pointBuy, { Str: 14, Dex: 12, Con: 12, Wis: 16 }); Object.assign(C.race, { mode: 'standard', std: 'Human', stdChoice: 'Wis', alts: [] }); C.wildForm = shape || ''; Object.assign(C, more); ensureLevels(); useClass('Druid'); R = calc(); const c = wildChoice(R); if (!c) return c; const X = gambit ? R : inForm(c.form); if (gambit) R = inForm(false); return { form: c.form, X }; }; // X: in the form (under the house rule the character as such, always on), R: without it
    const band = { gear: [{ item: 'Headband of inspired wisdom +4', effects: 'Wis enhancement +4' }] }, wis = o => o.X.abil.Wis.total;
    // uses, start level
    want('uses a day', [4, 6, 8, 18, 20].map(l => { mk(l, false, 'Elf'); return R.wildShape; }).join(), '1,2,3,8,at will'); want('nothing before 4th', mk(3, true), null); want('... and the card says so', /Skinshaping starts at 4th/.test(wildShapeCard(R)), true);
    const dmg = o => o.X.attacks.find(a => a.label === 'Unarmed strike').a.dmg;
    // by the book: shapes of other races
    let o = mk(4, false, 'Elf'); want('Medium: Str +2', [o.X.abil.Str.total, o.X.abil.Dex.total, wis(o) - R.abil.Wis.total].join(), '16,12,0'); want('unarmed as a 1st-level monk', dmg(o), '1d6'); want('unarmed at 11th: 8th-level monk', dmg(mk(11, false, 'Elf')), '1d10');
    o = mk(4, false, 'Goblin'); want('Small: Dex +2, size AC', [o.X.abil.Str.total, o.X.abil.Dex.total, o.X.ac.total].join(), '14,14,13'); want('swim at most 30', mk(4, false, 'Merfolk').form.mv.swim, 30); want('flying from 8th', [mk(7, false, 'Strix').form.mv.fly, mk(8, false, 'Strix').X.moves.filter(m => m.mode === 'fly').map(m => m.ft + m.man)].join(), ',60average');
    o = mk(10, false, 'Human'); want('no ability bonus in her own race\'s shape', wis(o) - R.abil.Wis.total, 0);
    want('8th: darkvision 90', mk(8, false, 'Drow').form.gives.includes('darkvision 90 ft.'), true); o = mk(8, false, 'Locathah'); want('swim and aquatic', o.form.mv.swim + ' ' + /amphibious/.test(o.form.gives.join()), '60 true');
    const memory = /defensive training|hatred|stability|weapon familiarity|languages/, count = f => f.gives.filter(g => memory.test(g)).length; want('dwarf at 12th: all five', [count(mk(12, false, 'Dwarf').form), count(mk(11, false, 'Dwarf').form)].join(), '5,0');
    want('svirfneblin: +2 dodge counts (Small, Dex 14)', mk(12, false, 'Svirfneblin').X.ac.total, 15);
    o = mk(16, false, 'Goblin'); want('goblin at 16th: Ride and Stealth', ['Ride', 'Stealth'].map(s => o.X.skill[s].total - R.skill[s].total).join(), '5,9');
    for (const s of skinShapes()) { const x = mk(20, false, s.n); want(s.n + ' is used', x.form.n, s.n); want(s.n + ' has numbers', Number.isFinite(x.X.ac.total) && Number.isFinite(x.X.hp.main), true); }
    want('no outsiders, fey, plants or Large folk', skinShapes().filter(s => /^(Aasimar|Tiefling|Adaro|Naiad|Ghoran|Trox|Oread)$/.test(s.n)).length, 0); want('ordinary humanoids are in', ['Changeling', 'Orc', 'Gnoll', 'Lizardfolk', 'Kitsune'].every(x => skinShapes().some(s => s.n === x)), true);
    // the type of the ability bonuses
    const skin = more => ({ skin: Object.assign(blank().skin, more) }), plain = wis(mk(10, false, 'Elf', skin({ abil: { 6: 'Str', 10: 'Str' } })));
    want('without gear: +4 either way', [wis(mk(10, false, 'Elf')) - plain, wis(mk(10, true)) - plain].join(), '4,4');
    want('headband +4: enhancement adds nothing, untyped adds 4', [wis(mk(10, false, 'Elf', band)) - plain, wis(mk(10, true, '', band)) - plain].join(), '4,8');
    want('steps at 6, 10, 14, 18', [4, 6, 10, 14, 18].map(l => { mk(l, true); return skinAbilities(l).length; }).join(), '0,1,2,3,4');
    // the Gambit: her own body
    const own = (level, choices = {}, more = {}) => mk(level, true, '', Object.assign(skin(choices), more));
    own(18, { abil: { 6: 'Str', 10: 'Str', 14: 'Str', 18: 'Dex' } }); want('at most +4 on one score', skinAbilities(18).map(x => x.a).join(), 'Str,Str,Wis,Dex'); want('no list of races', wildForms().length, 1);
    o = own(4); want('4th: everything ticked', o.form.gives.join() + ' ' + JSON.stringify(o.form.mv), 'darkvision 60 ft.,low-light vision,scent,Improved Unarmed Strike {"swim":30}'); want('Gambit: unarmed as a 1st-level monk', dmg(o), '1d6');
    want('4th: only what is ticked', own(4, { base: { dark: false, low: false, scent: true, swim: false } }).form.gives.join(), 'scent,Improved Unarmed Strike'); want('size: Small gives Dex', own(4, { size: 'Small' }).X.abil.Dex.total, 14);
    want('7th: no pick yet', own(7).form.mv.fly, undefined); o = own(8); want('8th: fly 60 (good)', o.X.moves.filter(m => m.mode === 'fly').map(m => m.ft + m.man).join(), '60good');
    o = own(8, { pick: { 8: 'aquatic' } }); want('another pick takes its place, the ticks stay', [o.form.mv.fly, o.form.mv.swim, o.form.gives.includes('aquatic subtype and amphibious'), o.form.gives.includes('scent')].join(), ',30,true,true'); want('darkvision 90 instead of 60', own(8, { pick: { 8: 'dark' } }).form.gives.filter(g => /dark/.test(g)).join(), 'darkvision 90 ft.');
    want('8th: the whole list', houseSteps(8)[0].options.length, 10); want('one from each list', own(12).form.gives.filter(g => /sneak|training|hatred|poison|stability|familiarity|languages/.test(g)).join(), 'sneak attack +2d6');
    o = own(16, { abil: { 6: 'Str', 10: 'Str', 14: 'Con' }, pick: { 16: 'Stealth' } }); want('16th: +4 on one skill', ['Stealth', 'Perception'].map(s => o.X.skill[s].total - R.skill[s].total).join(), '4,0');
    want('an unknown pick falls back', own(12, { pick: { 12: 'x' } }).form.gives.includes('sneak attack +2d6'), true);
    o = own(4, {}, { race: Object.assign(blank().race, { mode: 'standard', std: 'Merfolk', alts: [] }) }); want('her own race stays: natural armor, speeds', [o.X.ac.total - R.ac.total, o.X.speed.total, o.X.moves.find(m => m.mode === 'swim').ft].join(), '0,5,50');
    // her own size stays: a Tiny character (custom race, as the greater shade) is Tiny at once, and may choose Small or Medium
    const tiny = (level, choices = {}) => own(level, choices, { race: Object.assign(blank().race, { mode: 'custom', size: 'Tiny' }) }), line = x => [x.form.size, ...['Str', 'Dex'].map(a => x.X.abil[a].total - R.abil[a].total), x.X.ac.total - R.ac.total, x.X.skill.Stealth.total - R.skill.Stealth.total].join();
    o = tiny(7); want('Tiny stays Tiny, nothing but the picks changes', line(o), 'Tiny,0,0,0,0'); want('CMB and CMD too', [o.X.cmb.total - R.cmb.total, o.X.cmd.total - R.cmd.total].join(), '0,0'); want('unarmed: 4th-level monk, Tiny', dmg(o), '1d4'); want('unarmed: 9th-level monk, Tiny', dmg(tiny(12)), '1d6');
    want('Medium when chosen', line(tiny(7, { size: 'Medium' })).split(',')[0], 'Medium'); want('Small when chosen', tiny(7, { size: 'Small' }).form.size, 'Small'); want('a size that is not on offer falls back to her own', tiny(7, { size: 'Huge' }).form.size, 'Tiny');
    tiny(7); tab = 'bond'; render(); want('the size list', [...document.querySelectorAll('[data-p="skin.size"] option')].map(x => x.textContent).join(' | '), 'Tiny (your own size) | Small (Dex +2) | Medium (Str +2)'); own(7); want('a Medium race has two sizes', Object.keys(houseSizes()).sort().join(), 'Medium,Small');
    // always on under the house rule: the character's own numbers, at the table, on the sheet and in every export; only the switch in Play takes the form away
    const two = { abil: { 6: 'Wis', 10: 'Wis' }, size: 'Small', pick: { 8: 'climb' } }, nums = X => [X.abil.Dex.total, X.abil.Wis.total, X.ac.total, X.hp.main, X.save.will.total, X.skill.Stealth.total].join(); own(10, two, band); const off = nums(R); R = calc(); const on = nums(R), bare = R;
    want('counted in calc()', [on === off, nums(inForm(wildChoice(R).form)) === on, R.abil.Wis.total - inForm(false).abil.Wis.total, sizeNameNow()].join(), 'false,true,4,Small'); want('one unarmed row, one size', [R.attacks.filter(a => /unarmed/i.test(a.label)).length, R.ac.parts.filter(p => /size/i.test(p.type + p.src) && p.on !== false).length].join(), '1,1');
    want('senses', sheetSenses(R.E).join(), 'Darkvision 60 ft.,Low-light vision,Scent'); want('bonus spells follow', [1, 2, 3, 4].map(s => R.spd[s].bonus - inForm(false).spd[s].bonus).some(x => x > 0), true);
    want('the switch is off to begin with and on offer', playState().opts.length + ',' + optionsHeld().some(o => o.n === SKIN_OUT), '0,true'); want('Play has the form', nums(tableCalc(R)), on); tableOption(SKIN_OUT, true); const T = tableCalc(R); want('out of it in Play', nums(T) + T.sizeName, off + 'Medium');
    want('the sheet follows the switch', atTable(() => /not active/.test(wildSheetCard(window.R || R)) || /not active/.test(sheetHtml(R))), true); want('the character keeps the form', nums(calc()), on); tableOption(SKIN_OUT, false); want('and back', nums(tableCalc(R)), on);
    playState().cond = ['Shaken']; want('a condition on top of the form', tableCalc(R).save.will.total, bare.save.will.total - 2); playState().cond = [];
    const A = r20OfficialAttrs(R), texts = Object.values(A).map(String); want('Roll20 numbers', [A.dexterity, A.wisdom, A.size, A.hp_max ?? A.HP_max ?? R.hp.main].join(), [R.abil.Dex.total, R.abil.Wis.total, 'small', R.hp.main].join()); want('Roll20: one short line, no second set of attacks', texts.filter(t => t.includes('Small, darkvision 60 ft., low-light vision, scent, Improved Unarmed Strike, swim 30 ft., climb 60 ft.; +2 Dex, +4 Wis')).length + ',' + texts.filter(t => /^Skinshaping: /.test(t)).length, '1,0');
    want('Foundry has the size', JSON.stringify(foundryActorDoc(R)).includes('"size":"sm"'), true); want('no uses to count', resourcesOf(R).some(r => /skinshap/i.test(r.n) && r.v > 0), false);
    const saved = JSON.stringify(C); C = readSaved(saved); useClass(C.cls, C.guide); R = calc(); want('a saved character has it at once', nums(R), on); mk(10, false, 'Elf'); want('without the house rule nothing is always on', [formNow() === null, resourcesOf(R).some(r => /skinshap/i.test(r.n) && r.v > 0), optionsHeld().some(o => o.n === SKIN_OUT)].join(), 'true,true,false');
    C = readSaved(saved); C.archetypes = []; useClass('Druid'); R = calc(); want('a plain Gambit druid: nothing always on', formNow(), null); C = blankFor('Druid'); C.gambit = true; C.archetypes = ['Skinshaper']; C.level = 3; ensureLevels(); useClass('Druid'); want('not before 4th', formNow(), null);
    { const c = readSaved(saved); own(4); const mine = nums(calc()); want('comparing with another character', nums(calcFor(c)) === on && nums(calc()) === mine, true); }
    // the page: card, sheet, picks kept in a save, other druids untouched
    own(16); tab = 'bond'; render(); const card = () => document.querySelector('#wildCard'), change = (p, v) => { const e = document.querySelector(`[data-p="${p}"]`); if (e.type === 'checkbox') e.checked = v; else e.value = v; e.dispatchEvent(new Event('change', { bubbles: true })); };
    want('card title', card().querySelector('h2').textContent.trim().startsWith('Skinshaping '), true); want('the house rule is named', !!card().querySelector('.p-house'), true); want('rule text', /any Small or Medium humanoid/.test(card().textContent), true); want('no form box', !!card().querySelector('[data-p="wildForm"]'), false);
    change('skin.pick.12', 'stability'); want('picking works', C.skin.pick[12], 'stability'); change('skin.abil.6', 'Str'); want('ability pick works', C.skin.abil[6], 'Str'); change('skin.base.scent', false); want('unticking works', wildChoice(R).form.gives.includes('scent'), false); change('skin.size', 'Small'); want('size works', wildChoice(R).form.size, 'Small');
    want('all stays in a save', JSON.stringify(fromSaved(JSON.parse(JSON.stringify(C))).skin) === JSON.stringify(C.skin), true); want('sheet block', /Skinshaping/.test(wildSheetCard(R)), true);
    const old = JSON.parse(JSON.stringify(C)); delete old.skin; want('an older save opens', JSON.stringify(fromSaved(old).skin), JSON.stringify(blank().skin));
    C.gambit = false; render(); want('no house rule without Gambit', !!card().querySelector('.p-house') || /Untyped/.test(card().textContent) || !/Humanoid shapes/.test(card().textContent), false);
    C.archetypes = []; render(); want('a plain druid keeps wild shape', /Wild shape:/.test(card().textContent) && !document.querySelector('#skinAbil'), true);
    want('nothing leaks out of a form', FORM, null);
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`${out.n - out.fails.length}/${out.n} checks pass`); await browser.close(); process.exit(out.fails.length || errors.length ? 1 : 0);
})();
