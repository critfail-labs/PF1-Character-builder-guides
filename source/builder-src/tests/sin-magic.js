// Sin magic (62-sin-magic.js), traits that help certain spells or channel energy (73-trait-spells.js), and finding an option by the name
// the book gives it (rulesName, 19-renamed.js). Usage: node tests/sin-magic.js <page.html>   Exits 1 on a failure.
const path = require('path'), { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), errors = [];
  page.on('pageerror', e => errors.push(String(e))); await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && !STARTING && document.querySelector('#tabs button'));
  const res = await page.evaluate(() => {
    const out = [], ok = (name, good, got) => out.push([name, !!good, good ? '' : JSON.stringify(got) || '']), text = t => { tab = t; render(); return document.getElementById('view').textContent; };
    const wiz = (school, lv = 5, arch = ['Hidden Sin Empire Specialist']) => { C = blankFor('Wizard'); C.level = lv; C.pointBuy.Int = 18; C.race = Object.assign(C.race, { mode: 'standard', std: 'Elf' }); C.archetypes = arch; C.school = school ? school + ' School' : ''; ensureLevels(); render(); return R.casterCalc[0]; }, open = id => openItems(R).some(o => o.id.startsWith(id));
    // the seven sins as the book prints them (Hidden Middle Sea Magic pg. 17, Rise of the Hidden Sin-Wizards pg. 417-418)
    const BOOK = { Abjuration: 'Evocation,Necromancy', Necromancy: 'Abjuration,Enchantment', Transmutation: 'Enchantment,Illusion', Enchantment: 'Necromancy,Transmutation', Illusion: 'Conjuration,Transmutation', Conjuration: 'Evocation,Illusion', Evocation: 'Abjuration,Conjuration' };
    const archText = D.archetypes.find(a => a.n === 'Hidden Sin Empire Specialist').text;
    for (const [school, two] of Object.entries(BOOK)) {
      const K = wiz(school); ok(`${school}: prohibited ${two}`, oppSchools().sort().join() === two, oppSchools());
      ok(`${school}: two slots at every level but cantrips`, [1, 2, 3].every(s => K.spd[s].dom === 2) && !K.spd[0].dom, K.spd);
      ok(`${school}: as in the archetype's text`, new RegExp(`\\(${school}\\): [^\\n]*Prohibited Schools: ${two.replace(',', ', ')}\\.`, 'i').test(archText));
      for (const sp of D.spells.filter(s => s.lv && s.lv.wizard > 0).slice(0, 700)) { const no = two.split(',').some(x => x.toLowerCase() === sp.sch); if (!!spellBarred(sp, 'Wizard') !== no) { ok(`${school}: ${sp.n}`, false, sp.sch); break; } } }
    const plain = wiz('Evocation', 5, []); C.opp = ['Necromancy', 'Illusion']; render(); ok('an ordinary specialist keeps one slot', R.casterCalc[0].spd[1].dom === 1 && plain.spd[3].dom === 1); ok('and may choose', oppSchools().join() === 'Necromancy,Illusion', oppSchools()); ok('and may prepare them', !spellBarred(spellNamed('Chill Touch'), 'Wizard'));
    const base = R.casterCalc[0].spd[1].total; ok('one more slot than an ordinary specialist', wiz('Evocation').spd[1].total === base + 1);
    // a character saved with other opposition schools
    wiz('Evocation'); C.opp = ['Necromancy', 'Illusion']; C = fromSaved(JSON.parse(JSON.stringify(C))); render(); ok('older pick gives way', oppSchools().join() === 'Abjuration,Conjuration', oppSchools()); ok('no open choice', !open('opp') && !open('sin'));
    ok('card names them', /Prohibited schools Abjuration, Conjuration/.test(text('class')) && /Wrath magic/.test(text('class'))); ok('spells tab', /two extra slots per spell level/.test(text('spells')));
    // prepared spells: a prohibited one, then the pair
    C.prepared = { 1: ['Shield', 'Magic Missile'] }; ok('a prohibited spell is marked', /prohibited school/.test(text('spells'))); ok('and on the Rulings tab', openItems(R).some(o => /of a prohibited school/.test(o.title)));
    const max = R.casterCalc[0].spd[1].total, fill = (own, n) => { C.prepared = { 1: [...own, ...Array(n).fill('Sleep')] }; render(); return open('sin-pair'); };
    ok('extra slots without a pair', fill([], max)); ok('with a pair', !fill(['Magic Missile', 'Magic Missile'], max - 2)); ok('two different ones are no pair', fill(['Magic Missile', 'Burning Hands'], max - 2)); ok('ordinary slots only', !fill([], max - 2)); ok('a metamagic tag is the same spell', !fill(['Magic Missile (toppling)', 'Magic Missile'], max - 2));
    ok('sheet', /Opposition: Abjuration, Conjuration/.test(sheetHtml(R)) && /slot: \+2 each level/.test(sheetHtml(R)));
    // quick fill makes the pair and leaves prohibited spells out
    for (const s of Object.keys(BOOK)) { const K0 = wiz(s, 9); C.prepared = {}; quickSpells(); render(); const l = Object.values(C.prepared).flat(); ok(`quick fill ${s}`, l.length > 10 && l.every(n => !spellBarred(spellNamed(n), 'Wizard')) && !open('sin-pair') && !open('spellalign'), C.prepared); }
    // schools that are none of the seven
    wiz('Divination'); ok('divination is no sin', open('sin-school') && R.casterCalc[0].spd[1].dom === 1); wiz(''); ok('no school yet', !open('sin') && !R.casterCalc[0].spd[1].dom);
    // New Hidden Sin Empire Magic
    wiz('Evocation'); const slot = featSlots().find(s => !s.fixed).key; C.feats[slot] = 'New Hidden Sin Empire Magic'; render(); ok('its requirement is known', checkFeat('New Hidden Sin Empire Magic', 5).ok.length === 1 && !checkFeat('New Hidden Sin Empire Magic', 5).check.length, checkFeat('New Hidden Sin Empire Magic', 5)); ok('until chosen, the fixed two', oppSchools().join() === 'Abjuration,Conjuration');
    C.opp = ['Abjuration', 'Necromancy']; render(); ok('one of the two chosen', oppSchools().join() === 'Abjuration,Necromancy' && !spellBarred(spellNamed('Mage Armor'), 'Wizard') && !!spellBarred(spellNamed('Chill Touch'), 'Wizard')); C.opp = ['Illusion', 'Necromancy']; render(); ok('not both', oppSchools().join() === 'Abjuration,Conjuration' && open('sin-opp'));
    C.archetypes = []; ok('and without the archetype it is refused', checkFeat('New Hidden Sin Empire Magic', 5).bad.length === 1);
    // gestalt: only the wizard's spells are held back
    wiz('Evocation'); C.gestalt = true; C.cls2 = 'Cleric'; ensureLevels(); render(); ok('gestalt: two slots for the wizard only', R.casterCalc.find(k => k.ci.cls === 'Wizard').spd[1].dom === 2 && !spellBarred(spellNamed('Cure Light Wounds'), 'Cleric') && !!spellBarred(spellNamed('Shield'), 'Wizard'));
    ok('Foundry and Roll20 files', !!foundryActorDoc(R));

    // traits
    const take = (cls, n, lv = 5) => { C = blankFor(cls); C.level = lv; C.pointBuy = { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 16, Cha: 16 }; ensureLevels(); C.traits = []; render(); const was = { dc: R.cleric && R.cleric.dc, K: R.casterCalc[0] }; takeTrait(n); render(); return was; }, info = n => r20SpellInfo(n, 1, R.casterCalc[0]);
    let was = take('Cleric', 'Student of Faith'); ok('Student of Faith: channel DC +1', R.cleric.dc === was.dc + 1, [was.dc, R.cleric.dc]); ok('cure spells +1 caster level', info('Cure Light Wounds').cl === 6 && info('Bless').cl === 5 && R.casterCalc[0].cl === 5); ok('nothing to choose', !traitIssues(0).some(x => /Choose/.test(x.msg))); ok('said on the tab', /cure spells: caster level \+1 · channel energy save DC \+1/.test(text('traits')));
    takeTrait('Sacred Conduit'); render(); ok('two trait bonuses don\'t add up', R.cleric.dc === was.dc + 1); C.feats[featSlots().find(s => !s.fixed).key] = 'Improved Channel'; render(); ok('Improved Channel +2 does', R.cleric.dc === was.dc + 3, R.cleric.dc);
    take('Warpriest', 'Student of Faith', 6); ok('warpriest: channel DC, not the blessings\'', R.warpriest.chanDc === R.warpriest.dc + 1);
    take('Bard', 'Eager Performer'); ok('Eager Performer asks for its spell', traitIssues(0).some(x => /Choose the spell/.test(x.msg))); const dc0 = info('Charm Person').dc; C.traits[0].spell = 'charm person'; render(); ok('its save DC +1', info('Charm Person').dc === dc0 + 1 && info('Hideous Laughter').dc === dc0 && info('Charm Person').cl === 5); C.traits[0].spell = 'Grease'; render(); ok('only enchantment', traitIssues(0).some(x => /isn't an enchantment/.test(x.msg)));
    take('Sorcerer', 'Outlander'); ok('Outlander: a benefit is chosen', traitIssues(0).some(x => /benefit/.test(x.msg))); chooseTraitOption(0, 'Lore Seeker'); Object.assign(C.traits[0], { spell: 'Magic Missile', spell2: 'Burning Hands', spell3: 'Sleep' }); render(); ok('Lore Seeker: DC and caster level', info('Burning Hands').cl === 6 && info('Burning Hands').dc === R.casterCalc[0].dcBase + 2 && info('Color Spray').dc === R.casterCalc[0].dcBase + 1 && !traitIssues(0).some(x => /Choose/.test(x.msg)), info('Burning Hands').cl);
    C.gestalt = true; C.cls2 = 'Cleric'; ensureLevels(); render(); ok('only arcane spells', !Object.keys(R.casterCalc.find(k => k.ci.cls === 'Cleric').clSpell).length); chooseTraitOption(0, 'Exile'); render(); ok('Exile: initiative, no spells', C.traits[0].effect === 'init trait +2' && !C.traits[0].spell && !Object.keys(R.casterCalc[0].clSpell).length);
    take('Cleric', 'Outlander'); chooseTraitOption(0, 'Missionary'); C.traits[0].spell = 'Bless'; render(); ok('Missionary: divine spells', info('Bless').cl === 6 && R.skill['Knowledge (religion)'].cs);
    // finding an option by the book's name: the page holds no god's name, so these are put together here
    const god = 'Hidden Monster Mother', mark = findFeat(god + "'s Mark"); ok('a feat by the name in the book', mark && / Mark$/.test(mark.n) && findFeat(god + '’s Mark') === mark); ok('search', srSearch(god + "'s mark").some(r => r.kind === 'Feat' && r.n === mark.n) && srSearch(god).some(r => r.n === mark.n)); ok('feat box', featOptions(featSlots()[0], foQuery(god + "'s Mark").q).rows[0].n === mark.n); ok('what it gives', /Intimidate \+2 when/.test(featEffect(mark.n, () => 0)));
    ok('other words stay', rulesName('Power Attack') === 'Power Attack' && rulesName('fi') === 'fi'); TB.q = '';
    return out; });
  ok2('no page errors', !errors.length, errors.join(' | ')); await browser.close(); const bad = res.filter(r => !r[1]); console.log(`sin-magic: ${res.length - bad.length} of ${res.length} right`); for (const [n, , g] of bad) console.log('FAIL', n, g.slice(0, 400)); process.exit(bad.length ? 1 : 0);
  function ok2(n, g, i) { res.push([n, g, i]); }
})();
