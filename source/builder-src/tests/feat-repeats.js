// Feats that can be taken more than once (34-feat-repeats.js): what the text allows, no warning on allowed copies, a warning on the
// others, both feat lists, the extra picks and the numbers. Usage: node tests/feat-repeats.js <page>
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  let n = 0; const fails = [], is = (what, got, exp) => { n++; if (JSON.stringify(got) !== JSON.stringify(exp)) fails.push(`${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(exp)}`); };
  await page.evaluate(() => { hideStartBar(); PREFS.gemFeats = false; window.mk = (cls, level, feats, bonus = []) => { C = blankFor(cls); C.level = level; C.eitr = false; ensureLevels(); C.feats = feats; C.bonusFeats = bonus.map(n => ({ n, lvl: 1 })); tab = 'feats'; render(); };
    window.warned = () => [...new Set(openItems(R).filter(o => /^dup:/.test(o.id)).map(o => o.id.slice(4)))]; });

  // how often, for each way the texts say it
  const max = { Toughness: 1, 'Combat Reflexes': 1, 'Greater Beast Hunter': 1, 'Extra Channel': 1, 'Bookish Rogue': 1, 'Extra Rogue Talent': '∞', 'Weapon Focus': '∞', 'Skill Focus': '∞', 'Extra Grit': '∞', 'Sacred Geometry': '∞', 'Spell Mastery': '∞',
    'Climbing Vine': '∞', 'Extra Focus Power': '∞', 'Extra Evolution': '∞', 'Manifold Stare': '∞', 'Ancestral Enmity': 2, 'Channeling Variance': 2, 'Masked Renown': 2, 'Wasp Familiar': 2, 'Extra Stamina': 3, 'Extra Crystalline Dust': 3, 'Lay of the Land': 4, 'Extra Shadow Jump': 4, 'Magical Tail': 8 };
  is('how often', await page.evaluate(l => Object.fromEntries(l.map(x => [x, featAgain(x).max === Infinity ? '∞' : featAgain(x).max])), Object.keys(max)), max);
  is('the same under Elephant in the Room', await page.evaluate(() => { const was = D.feats.filter(f => featAgain(f.n).max > 1); C.eitr = true; const lost = was.filter(f => featAgain(f.n).max === 1).map(f => f.n); C.eitr = false; return lost; }), []);

  // every repeatable feat, twice: no warning, and the second copy meets what the first one does
  is('no feat that repeats is warned about', await page.evaluate(() => { const bad = []; for (const f of D.feats) { if (featAgain(f.n).max === 1) continue; C = blankFor('Fighter'); C.level = 9; C.eitr = false; ensureLevels(); C.feats = { c1: f.n }; const slot = featSlots().find(s => s.key === 'c3'), one = checkFeat(f.n, 3, slot).bad.length; C.feats.c3 = f.n;
    if (repeatedFeats().length || checkFeat(f.n, 3, slot).bad.length > one) bad.push(f.n); } return bad; }), []);
  const warn = (what, cls, feats, exp, bonus) => page.evaluate(([c, f, b]) => { mk(c, 9, f, b); return warned(); }, [cls, feats, bonus]).then(got => is(what, got, exp));
  await warn('Extra Rogue Talent three times', 'Rogue', { c1: 'Extra Rogue Talent', c3: 'Extra Rogue Talent', c5: 'Extra Rogue Talent' }, []);
  is('and with Elephant in the Room', await page.evaluate(() => { mk('Rogue', 9, { c1: 'Extra Rogue Talent', c3: 'Extra Rogue Talent' }); C.eitr = true; render(); return warned(); }), []);
  is('gestalt, opened from a save', await page.evaluate(() => { mk('Rogue', 9, { c1: 'Extra Rogue Talent', c3: 'Extra Rogue Talent', c5: 'Extra Rage', c7: 'Extra Rage' }); C.gestalt = true; C.cls2 = 'Barbarian'; C.classLevels2 = Array(20).fill('Barbarian'); C = fromSaved(JSON.parse(JSON.stringify(C))); ensureLevels(); render(); return [C.gestalt, levelsIn('Barbarian'), warned()]; }), [true, 9, []]);
  await warn('Weapon Focus, two weapons', 'Fighter', { c1: 'Weapon Focus (longsword)', c3: 'Weapon Focus (longbow)' }, []);
  await warn('Weapon Focus, one weapon twice', 'Fighter', { c1: 'Weapon Focus (longsword)', c3: 'Weapon Focus (longsword)' }, ['Weapon Focus (longsword)']);
  await warn('Toughness twice', 'Fighter', { c1: 'Toughness', c3: 'Toughness' }, ['Toughness']);
  await warn('Extra Stamina three times', 'Fighter', { c1: 'Extra Stamina', c3: 'Extra Stamina', c5: 'Extra Stamina' }, []);
  await warn('and a fourth', 'Fighter', { c1: 'Extra Stamina', c3: 'Extra Stamina', c5: 'Extra Stamina', c7: 'Extra Stamina' }, ['Extra Stamina']);
  await warn('a bonus feat counts too', 'Fighter', { c1: 'Toughness' }, ['Toughness'], ['Toughness']);
  await warn('a custom feat is left alone', 'Fighter', { c1: 'Deck Hand', c3: 'Deck Hand' }, []);
  is('what each copy gives', await page.evaluate(() => { mk('Rogue', 9, { c1: 'Toughness', c5: 'Extra Rogue Talent', c7: 'Extra Rogue Talent' }); const talents = rogueTalentSlots('Rogue', 9).filter(s => s.feat).length; mk('Fighter', 9, { c1: 'Ancestral Enmity', c3: 'Ancestral Enmity', c5: 'Toughness', c7: 'Toughness' }); return [talents, countedFeats().map(f => f.n).sort()]; }), [2, ['Ancestral Enmity', 'Ancestral Enmity', 'Toughness']]);

  // the list under a feat box
  const typed = async (key, text) => { await page.fill(`tr[data-fbox="${key}"] [data-fo-box]`, text); return page.evaluate(() => document.querySelector('#featOpts .fo').textContent); };
  await page.evaluate(() => mk('Rogue', 9, { c1: 'Extra Rogue Talent', c3: 'Weapon Focus (rapier)', c5: 'Toughness' }));
  let t = await typed('c7', 'weapon focus'); is('Weapon Focus can be taken again', [/you have it, can be taken again/.test(t), /qualify/.test(t)], [true, true]);
  t = await typed('c7', 'extra rogue talent'); is('so can Extra Rogue Talent', /can be taken again/.test(t), true); t = await typed('c7', 'toughness'); is('Toughness cannot', [/you have it/.test(t), /again/.test(t)], [true, false]);
  await page.keyboard.press('Escape');

  // the ranked list below: a feat that repeats keeps its button
  const row = async q => { await page.evaluate(q => { FB.mode = 'all'; FB.q = q; FB.slot = 'c7'; render(); }, q); return page.evaluate(q => { const b = document.querySelector(`[data-act="putFeat"][data-n="${q}"]`); return b ? b.textContent : ''; }, q); };
  is('buttons', [await row('Extra Rogue Talent'), await row('Weapon Focus'), await row('Toughness'), await row('Dodge')], ['Take again', 'Take again', '', 'Take']);
  await row('Extra Rogue Talent'); await page.click('[data-act="putFeat"][data-n="Extra Rogue Talent"]'); is('the click takes it again', await page.evaluate(() => [C.feats.c7, warned()]), ['Extra Rogue Talent', []]);

  for (const f of fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`feat-repeats: ${n} checks; ${fails.length + errors.length} failures`); await browser.close(); process.exit(fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
