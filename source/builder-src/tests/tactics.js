// The sheet's automatic summary and tactics (v0.39, 79-tactics.js): every guide build path at three levels, every archetype,
// then the boxes on the sheet through their real buttons, saves from older versions, Plain mode and the exports.
// Usage: node tactics.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, String(got).slice(0, 600)); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const sweep = await page.evaluate(() => {
    const bad = [], seen = new Set(); let count = 0;
    const look = label => { count++; let v; try { v = tacticsOf(R = calc()); } catch (e) { bad.push(label + ': ' + e.message); return; }
      const all = v.summary + '\n' + tacticsPlain(v); seen.add(all);
      if (/undefined|NaN|null|\[object|Infinity|-\d+ (times|points|rounds|minutes|a day)|\b0 times|\bas an? [aeiou]\w+ caster|\(\)|\.\.|  /.test(all)) bad.push(label + ': ' + all.match(/.{0,60}(undefined|NaN|null|\[object|Infinity|-\d+ (times|points|rounds|minutes|a day)|\b0 times|\(\)|\.\.|  ).{0,40}/)?.[0]);
      if (!v.parts.some(p => p.when === 'watch') || v.parts.length < 2) bad.push(label + ': only ' + v.parts.map(p => p.when));
      if (v.summary.length > 900) bad.push(label + ': long summary ' + v.summary.length); };
    for (const g0 of D.guide_list) { const g = fullGuide(g0); (g.build_paths || []).forEach(bp => { if (!(g.classes || []).length) return; let c; try { c = fromBuildPath(g, bp); } catch (e) { return; } for (const l of [1, 9, 20]) { C = c; C.level = l; ensureLevels(); useClass(C.cls, C.guide); look(`${g.title} / ${bp.name} ${l}`); } }); }
    const paths = count, different = seen.size;
    for (const cls of CLASSES) { C = blankFor(cls); for (const a of D.archetypes.filter(a => a.cls === archKey(cls))) { C.archetypes = [a.n]; look(cls + ' + ' + a.n); } }
    return { bad, paths, different, count };
  });
  ok('no broken text in ' + sweep.count, !sweep.bad.length, sweep.bad.length + ': ' + sweep.bad.slice(0, 8).join('\n'));
  ok('each character has its own text', sweep.different > sweep.paths * 0.95, sweep.different + ' of ' + sweep.paths);
  // follows the choices
  const has = (f, re) => page.evaluate(([f, re]) => { hideStartBar(); C = blankFor('Fighter'); C.guide = 0; eval(f); render(); return [new RegExp(re).test(summaryText(R) + '\n' + tacticsText(R)), summaryText(R) + '\n' + tacticsText(R)]; }, [f, re]);
  const want = async (what, f, re, yes = true) => { const [r, t] = await has(f, re); ok(what, r === yes, t); };
  await want('a bow makes an archer', `C.attacks=[{weapon:'Composite longbow',abil:'Dex',dmgAbil:'Str',enh:'',hand:'one'}]`, 'You are an archer.*Main attack: Composite longbow');
  await want('a greatsword a melee fighter', `C.attacks=[{weapon:'+1 greatsword',abil:'Str',dmgAbil:'Str',enh:'',hand:'two'}]`, 'two-handed melee fighter');
  await want('a feat adds its line', `C.feats={c1:'Combat Reflexes'}`, 'Combat Reflexes: \\d+ attacks');
  await want('and is gone without it', ``, 'Combat Reflexes', false);
  await want('Power Attack at +12', `C.feats={c1:'Power Attack'};C.attacks=[{weapon:'Greatsword',abil:'Str',dmgAbil:'Str',enh:'',hand:'two'}]`, 'Power Attack: -4 to hit for \\+12 damage');
  await want('spells with their DC', `C=blankFor('Wizard');C.prepared={3:['Slow','Haste']}`, 'Haste \\(an extra attack.*Slow \\(Will DC 1\\d');
  await want('names in plain order', `C=blankFor('Cleric');C.prepared={2:['Restoration, Lesser']}`, 'Healing: Lesser Restoration');
  await want('rage', `C=blankFor('Barbarian (Unchained)')`, 'Rage \\(free action, 26 rounds');
  await want('bard song', `C=blankFor('Bard')`, 'inspire courage \\(move action\\): \\+3');
  await want('an archetype takes a line away', `C=blankFor('Bard');C.archetypes=['Archaeologist']`, "inspire courage", false);
  await want('and puts its own there', `C=blankFor('Bard');C.archetypes=['Archaeologist']`, "archaeologist's luck");
  await want('multiclass: both classes', `C=blankFor('Fighter');C.classLevels=Array(20).fill('Rogue').fill('Fighter',0,4)`, 'sneak attack');
  await want('low saves are named', ``, 'Biggest worry: .*saves');
  // the sheet
  const box = k => page.evaluate(k => { const e = [...document.querySelectorAll('#sheet .tac')][k === 'summary' ? 0 : 1]; const t = e.querySelector('textarea'); return { own: !!t, text: t ? t.value : e.textContent, save: C[k] }; }, k);
  await page.evaluate(() => { C = loadTemplate('Bard', 0, 0); tab = 'start'; render(); setSheet(true); });
  let b = await box('tactics'); ok('automatic on the sheet, nothing saved', !b.own && b.save === '' && /inspire courage/.test(b.text), JSON.stringify(b));
  if (process.argv[3]) await (await page.$('#sheet .stac')).screenshot({ path: process.argv[3] + '-auto.png' });
  await page.evaluate(() => { switchClass('Barbarian'); render(); });
  b = await box('tactics'); ok('another class, another text', /Rage/.test(b.text) && !/inspire/.test(b.text), b.text);
  await page.click('#sheet [data-act="tacOwn"][data-k="tactics"]'); b = await box('tactics'); ok('Write my own starts from the automatic text', b.own && /Rage/.test(b.text), JSON.stringify(b));
  await page.fill('#sheet textarea[data-p="tactics"]', 'Hit it.\nThen run.'); await page.press('#sheet textarea[data-p="tactics"]', 'Tab');
  await page.evaluate(() => { switchClass('Wizard'); C.level = 5; render(); });
  b = await box('tactics'); ok('own text stays through every change', b.own && b.text === 'Hit it.\nThen run.', JSON.stringify(b));
  b = await box('summary'); ok('the other box still follows', !b.own && /Wizard 5/.test(b.text), b.text);
  const back = await page.evaluate(() => { const c = fromSaved(JSON.parse(JSON.stringify(C))); return [c.tactics, c.summary]; }); ok('own text is saved, automatic text is not', back[0] === 'Hit it.\nThen run.' && back[1] === '', JSON.stringify(back));
  await page.click('#sheet [data-act="tacAuto"][data-k="tactics"]'); b = await box('tactics'); ok('Back to the automatic text', !b.own && b.save === '', JSON.stringify(b));
  await page.click('#sheet [data-act="tacOwn"][data-k="summary"]'); await page.fill('#sheet textarea[data-p="summary"]', ''); await page.press('#sheet textarea[data-p="summary"]', 'Tab');
  b = await box('summary'); ok('an emptied box can still be typed in', b.own && b.text === '', JSON.stringify(b));
  // older saves
  const old = await page.evaluate(() => { const g = fullGuide(D.guides.Bard[0]), note = Object.entries(g.ratings).find(([k, v]) => k.startsWith('role:') && /sample build/i.test(v.note || ''))[1].note, bp = fullGuide(D.guides.Fighter[0]).build_paths[1];
    const go = (s, t, rev = 37) => { const c = fromSaved(Object.assign(JSON.parse(JSON.stringify(blankFor('Druid'))), { rev, summary: s, tactics: t })); return [c.summary, c.tactics]; };
    return [go(note, ''), go(bp.pitch, bp.round), go('My druid', 'Bite'), go(note + ' And more.', 'x')]; });
  ok("the sample bard's text goes", old[0].join() === ',', old[0]); ok("a build path's text goes", old[1].join() === ',', old[1]); ok('a written text stays', old[2].join() === 'My druid,Bite', old[2]); ok('an edited guide text stays', /And more/.test(old[3][0]), old[3]);
  // Plain mode, exports
  const ex = await page.evaluate(() => { C = loadTemplate('Bard', 0, 0); render(); const get = () => JSON.stringify(r20CommunityDoc(R)); const auto = get(); C.tactics = 'Sing loudly'; const own = get(); C.tactics = ''; PREFS.plain = true; render(); const plain = [get(), summaryText(R), tacticsText(R), document.querySelectorAll('#sheet .tac textarea').length]; PREFS.plain = false; render(); return { auto, own, plain }; });
  ok('export says who wrote it', /Tactics \(written by the builder/.test(ex.auto)); ok('own text exported as it is', /Tactics: Sing loudly/.test(ex.own));
  ok('Plain mode writes nothing', !/written by the builder/.test(ex.plain[0]) && !ex.plain[1] && !ex.plain[2] && ex.plain[3] === 2, ex.plain.slice(1).join('|'));
  ok('no page errors', !errors.length, errors.join('\n'));
  console.log(`${n - bad}/${n} tactics checks pass (${sweep.count} characters)`); await browser.close(); process.exit(bad ? 1 : 0);
})();
