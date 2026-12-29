// Prestige classes: taking one is always possible, and the builder says what is missing (35-prestige-entry.js).
// Usage: node tests/prestige-entry.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); let n = 0, bad = 0; const errors = [];
  const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const page = await browser.newPage({ viewport: { width: 1500, height: 900 } }); page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const ev = (f, a) => page.evaluate(f, a);
  await ev(() => { hideStartBar(); window.at = (cls, base, lvl, more = {}) => { C = Object.assign(blankFor(base), more); C.level = lvl; ensureLevels(); C.classLevels[lvl - 1] = cls; tab = 'class'; render(); }; });

  // every one of them can be taken, and says so to somebody without anything
  const all = await ev(() => Object.keys(D.classes).filter(c => CLS(c).kind === 'prestige').map(cls => { at(cls, 'Commoner', 2); const E = prestigeEntries()[0] || { bad: [] };
    return { cls, held: levelsIn(cls) === 1, bad: E.bad.length, shown: !!document.querySelector('#view .entrybad'), rulings: openItems(R).some(o => o.id === 'prestige:' + cls && o.bad), todo: stepTodos(R, []).class.some(t => t.t.startsWith(cls + ':') && !t.done) }; }));
  ok('all prestige classes are there', all.length === 119, all.length); const wrong = all.filter(x => !x.held || !x.bad || !x.shown || !x.rulings || !x.todo); ok('each stays selected and is marked on the Class tab, in the steps and in Rulings', !wrong.length, wrong.slice(0, 5));
  // the table of requirements: no word it doesn't know, no name that isn't in the data
  const odd = await ev(() => { const out = [], names = new Set(Object.keys(D.classes)); for (const [cls, own] of Object.entries(ENTRY_ROWS)) { if (!names.has(cls)) { out.push(cls); continue; }
    for (const row of Object.values(own).flat()) for (const r of [].concat(row).join(' | ').split(' | ')) { if (r === own.align) continue; if (!ENTRY_WORDS.some(([re]) => re.test(r))) out.push(cls + ': ' + r); const f = /^feat ([^(]+)/.exec(r); if (f && !findFeat(f[1].trim())) out.push(cls + ': no feat ' + f[1]); } }
    return out; });
  ok('the reviewed requirements can all be read', !odd.filter(x => !/^\w[^:]*: (true neutral|any nongood)$/.test(x)).length, odd);

  // base attack, feats and skills are answered, not left as a question; what is missing is in plain sight
  await ev(() => at('Duelist', 'Fighter', 3)); let t = await page.textContent('#view .entrybad');
  ok('base attack, feats and skills by name', ['Base attack bonus +6', 'Dodge', 'Mobility', 'Weapon Finesse', 'Acrobatics', 'Perform'].every(x => t.includes(x)), t); ok('without opening anything', await page.isVisible('#view .entrybad li'));
  // the same class once everything is there
  const duel = await ev(() => { at('Duelist', 'Fighter', 7, { pointBuy: { Str: 12, Dex: 16, Con: 12, Int: 13, Wis: 10, Cha: 10 } }); Object.assign(C.feats, { c1: 'Dodge', c5: 'Mobility', c3: 'Weapon Finesse' }); C.skillList = ['Perform (dance)']; Object.assign(C.skills, { Acrobatics: 2, 'Perform (dance)': 2 }); render(); return prestigeEntries()[0]; });
  ok('a fighter with the feats and ranks qualifies', !duel.bad.length && duel.ok.length >= 5, duel); ok('and nothing is marked', await ev(() => !document.querySelector('#view .entrybad') && !openItems(R).some(o => /^prestige:/.test(o.id))));
  ok('what is gained later does not count', (await ev(() => { delete C.feats.c3; C.feats.c7 = 'Weapon Finesse'; render(); return prestigeEntries()[0].bad; })).some(x => /Weapon Finesse/.test(x)));
  // ways a feat or a language can be written
  const words = await ev(() => { at('Loremaster', 'Wizard', 8); C.feats.c1 = 'Skill Focus (Knowledge [arcana])'; render(); const X = prereqCtx({ n: 'x', ft: [], req: {} }, 'x', 7); return ['feat Skill Focus (Knowledge)', 'feat Skill Focus (Knowledge (arcana))', 'feat Skill Focus (Perform)', 'cast arcane 4', 'prepares arcane 4', 'spontaneous arcane', 'bab 4 | bab 3'].map(r => entryRow(r, X)[0]); });
  ok('feats with a choice, casting, alternatives', JSON.stringify(words) === '[true,true,false,true,true,false,true]', words);
  const room = await ev(() => { at('Duelist', 'Fighter', 7); C.eitr = true; C.feats.c1 = 'Dodge'; render(); const X = prereqCtx({ n: 'x', ft: [], req: {} }, 'x', 6), l = ['feat Mobility', 'feat Power Attack', 'feat Improved Trip', 'feat Exotic Weapon Proficiency (bastard sword)', 'feat Run'].map(r => entryRow(r, X)); C.eitr = false; render(); return l; });
  ok('The Elephant in the Room: what took a removed feat over counts, a feat without successor is a question', JSON.stringify(room.map(x => x[0])) === '[true,true,false,null,false]' && /Deft Maneuvers/.test(room[2][1]), room);
  ok('an arcanist prepares its spells', await ev(() => { at('Hidden Jungle Academy Arcanist', 'Arcanist', 8, {}); return prestigeEntries()[0].ok.some(x => /Prepares 3rd/.test(x)); }));
  // Quick build brings what the class of its plan asks for: feats written before "5 ranks in ...", languages, the god, the alignment
  const built = await ev(() => ['Gray Corsair', 'Feysworn', 'Umbral Court Agent', 'Darechaser', 'Exalted', 'Runeguard', 'Green Faith Acolyte'].map(cls => { const g = fullGuide(D.guide_list.find(x => x.title.startsWith(cls + ' '))), bp = g.build_paths[0], base = pathClass(bp, 'Fighter');
    C = blankFor(base); C.level = 12; Object.assign(QB, { cls: base, race: '', level: 12, path: '', align: '', eitr: null, skills: true, picks: true, kit: false }); qbBuildFrom({ g, bp }, base); return [cls, ...prestigeEntries().flatMap(E => E.bad)]; }).filter(x => x.length > 1));
  ok('plans of prestige guides qualify', !built.length, built);
  ok('no page errors', !errors.length, errors); console.log(`prestige-entry: ${n - bad} of ${n} checks pass`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
