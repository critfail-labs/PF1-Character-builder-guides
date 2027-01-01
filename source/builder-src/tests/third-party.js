// The third-party switch in the campaign settings and the Street Magician behind it (v0.48). Usage: node tests/third-party.js <page> [screenshot prefix]. Exits 1 on any failure.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await require('./open-folds.js')(page);
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const SM = 'Street Magician', LSAM = 'Legendary Samurai', ids = () => openItems(R).map(o => o.id);
    const mk = (cls, level, archs = [], set) => { C = blankFor(cls); C.race.mode = 'standard'; C.race.std = 'Elf'; C.level = level; C.increases = {}; Object.assign(C.pointBuy, { Str: 10, Dex: 14, Con: 10, Int: 14, Wis: 10, Cha: 10 }); C.thirdParty = true; ensureLevels(C); C.archetypes = archs; if (set) set(); return R = calc(); }; // Int 16
    const archs = () => PICK.archetype(() => 0, 'rogue').opts.map(o => o.v), view = t => { tab = t; render(); return document.getElementById('view').innerHTML; };
    hideStartBar();

    // the switch: off by default; lists, buttons, search
    C = blankFor('Rogue'); want('off for a new character', C.thirdParty, false); R = calc();
    want('archetype hidden', archs().includes(SM), false); want('Official ones stay', archs().includes('Scout'), true); want('class button hidden', view('start').includes(`data-cls="${LSAM}"`), false);
    want('search', srSearch(SM).some(r => r.n === SM), false); want('level list', view('class').includes(LSAM), false); const items = () => { view('gear'); fillList('itemList'); return document.getElementById('itemList').innerHTML; }; want('materials hidden', /THIRD PARTY/.test(items()), false);
    want('play styles', PLAY_STYLES.some(s => styleBuilds(s.id).filter(styleFits(s.id)).some(b => /Legendary/.test(b.cls))), false);
    const without = featPool().length; C.eitr = true; want('Elephant in the Room needs no switch', featPool().filter(f => (f.tags || []).includes('third-party')).length > 50, true); C.eitr = false;
    C.thirdParty = true; want('feats', featPool().length - without, 6); want('archetype offered', archs().includes(SM), true); want('class button', view('start').includes(`data-cls="${LSAM}"`), true); want('search on', srSearch(SM).some(r => r.n === SM), true); want('materials', /THIRD PARTY/.test(items()), true);
    want('play styles on', PLAY_STYLES.some(s => styleBuilds(s.id).filter(styleFits(s.id)).some(b => /Legendary/.test(b.cls))), true); want('unchained rogue too', (C = blankFor('Rogue (Unchained)'), C.thirdParty = true, archs().includes(SM)), true);
    want('kept by a new character', keepHouseRules(blankFor('Bard'), C).thirdParty, true);
    // characters that use it already
    const old = cls => { const j = JSON.parse(JSON.stringify(blankFor(cls))); delete j.thirdParty; j.rev = 47; return j; };
    want('old samurai turns it on', fromSaved(old(LSAM)).thirdParty, true); want('old bard does not', fromSaved(old('Bard')).thirdParty, false);
    mk(LSAM, 12, [], () => { C.thirdParty = false; }); want('off with a samurai: its archetypes stay', PICK.archetype(() => 0).opts.length, 26); want('its choices too', choiceOptions(choiceSlots(LSAM, 12).find(s => s.sp.id === 'tech')).length > 3, true); want('told', openItems(R).some(o => /third-party material is off/.test(o.title)), true); want('its class button stays', view('start').includes(`data-cls="${LSAM}"`), true);
    C.thirdParty = true; want('credit once', ids().filter(x => /3pp/.test(x)).join(), '3pp:' + LSAM);

    // street magician: what it replaces, skills
    for (const cls of ['Rogue', 'Rogue (Unchained)']) {
      const slots = id => choiceSlots(cls, C.level).filter(s => s.sp.id === id), at = id => slots(id).map(s => s.k).join(), top = k => Math.max(...choiceOptions(slots('smMagic').find(s => s.k === k)).map(r => r.lvl));
      mk(cls, 20, [SM]); want(cls + ' gone', ['trapfinding', 'uncanny dodge', 'improved uncanny dodge'].map(f => replacedBy(f)), [SM, SM, SM]); want('sense', R.rogue.sense, 0); want('sneak attack stays', sneakDice(20, []).total, 10);
      want('class skills', ['Spellcraft', 'Knowledge (arcana)', 'Escape Artist', 'Knowledge (dungeoneering)', 'Stealth'].map(s => isClassSkill(s)), 'true,true,false,false,true'); want('ranks', classSkp(cls), 6);
      want('picks', at('smMagic'), '1,2,4,6,8,10,12,14,16,18,20'); want('spell levels', [1, 2, 4, 6, 8, 12, 16, 20].map(top), '0,0,1,1,2,3,4,5');
      for (let l = 1; l <= 20; l++) { mk(cls, l, [SM]); want(`pool ${l}`, (resourcesOf(R).find(r => r.key === 'smPool') || {}).v, Math.floor(l / 2) + 3); want(`picks ${l}`, slots('smMagic').length, l < 2 ? 1 : 1 + Math.floor(l / 2)); }
      // talents and the choices they open
      const pick = (id, k, v) => { const o = (C.choices[cls] = C.choices[cls] || {}); (o[id] = o[id] || {})[k] = v; };
      mk(cls, 10, [SM], () => { C.choices = {}; C.talents = { 2: 'Extra Magic', 4: 'Additional Magic', 6: 'Improved Magic', 8: 'Familiar', 10: 'Ambush Spell' }; C.fam.kind = 'Cat'; pick('smMagic', 1, 'Daze'); pick('smMagic', 4, 'Magic Missile'); pick('smMagic', 8, 'Scorching Ray'); pick('smMore', 4, 'Color Spray'); pick('smExtra', 2, 'Magic Missile'); pick('smMeta', 6, 'Empower Spell'); });
      const uses = k => { const r = resourcesOf(R).filter(r => r.n === k); return r.map(x => x.v + ' ' + x.note).join('|'); };
      want('uses with Extra Magic', uses('Magic Missile'), '4 caster level 10, DC 14'); want('uses', uses('Scorching Ray'), '2 caster level 10, DC 15'); want('additional', uses('Color Spray'), '2 caster level 10, DC 14'); want('cantrip', uses('Daze'), '2 caster level 10, DC 13');
      want('no count of the talents themselves', resourcesOf(R).filter(r => /Magic$|Ambush|Improved/.test(r.n)).map(r => r.n), ''); want('rows for talents', [at('smMore'), at('smExtra'), at('smMeta')], '4,2,6'); want('metamagic list', choiceOptions(slots('smMeta')[0]).some(r => r.n === 'Empower Spell') && !choiceOptions(slots('smMeta')[0]).some(r => r.n === 'Dodge'), true);
      want('familiar', [R.familiar && R.familiar.lv, R.familiar && R.familiar.kind], '6,Cat'); want('its own version of the talent', /without needing/.test(talentRec('Familiar', cls).text), true);
      want('credit', ids().includes('3pp:' + SM), true); want('nothing missing', ids().filter(x => /^(talent|copt|sm):?/.test(x)), ''); want('on the sheet', /Magic Missile/.test((setSheet(true), document.body.innerHTML)), true); setSheet(false);
      C.pointBuy.Int = 8; R = calc(); want('low Intelligence', openItems(R).some(o => o.id === 'sm:int' && /10 is too low for .*Scorching Ray/.test(o.title)), true); C.talents[2] = 'Bonded Object'; R = calc(); want('familiar and object', ids().includes('sm:bond'), true); want('object: one use a day', uses('Bonded Object').split(' ')[0], 1);
      C.archetypes = []; R = calc(); want('without the archetype', [resourcesOf(R).some(r => r.key === 'smPool'), choiceSlots(cls, 10).length], cls === 'Rogue' ? 'false,0' : 'false,' + choiceSlots(cls, 10).filter(s => !/^sm/.test(s.sp.id)).length);
      mk(cls, 12, [SM]); quickPicks(); R = calc(); want('Fill the open choices', slots('smMagic').every(s => choiceVal(s)), true); want('filled legally', ids().filter(x => /^(copt|sm|talent)/.test(x)), ''); want('the best level first', slots('smMagic').map(s => choiceRec(s.sp, choiceVal(s), s).lvl), '0,0,1,1,2,2,3'); want('no spell twice', new Set(slots('smMagic').map(choiceVal)).size, slots('smMagic').length);
      const again = fromSaved(JSON.parse(JSON.stringify(C))); want('saved', [again.archetypes, again.thirdParty, JSON.stringify(again.choices) === JSON.stringify(C.choices)], `${SM},true,true`);
    }
    want('conflict with Scout', archConflicts([SM, 'Scout']).some(c => c.hard.length), true); want('Knife Master too (trap sense)', archConflicts([SM, 'Sniper']).some(c => c.hard.length), true);
    return { n, fails };
  });
  const ok = (l, p) => { out.n++; if (!p) out.fails.push(l); };
  await page.evaluate(() => { C = blankFor('Rogue'); tab = 'start'; render(); }); await page.click('#campaign [data-p="thirdParty"]'); ok('a click on the switch', await page.evaluate(() => C.thirdParty === true));
  if (process.argv[3]) await (await page.$('#campaign')).screenshot({ path: process.argv[3] + '-start.png' });
  await page.evaluate(() => { C.pointBuy.Int = 16; C.level = 9; C.archetypes = ['Street Magician']; quickPicks(); tab = 'class'; render(); }); if (process.argv[3]) await page.screenshot({ path: process.argv[3] + '-class.png', fullPage: true });
  ok('no page errors: ' + errors.join(' | '), !errors.length);
  for (const f of out.fails) console.log('FAIL', f); console.log(`third-party: ${out.n - out.fails.length} of ${out.n} checks pass`); await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
