// Release checks for the character builder (headless Chrome via Playwright).
// Usage: node run.js "<page.html>" [--quick] [--part=1/4]
// --part=i/n runs every n-th case, so n copies side by side cover everything in a fraction of the time (add up their counts).
// Prints: load time and errors; every class blank at levels 1, 4, 12, 20 with every tab rendered and the sheet open;
// full sample builds vs the guide's numbers; build paths loaded at 20, and the ones with a feat whose requirements aren't
// met (class choices, that may give it, are still open there) once more through Quick build, where every feat has to stand.
// Exit code 1 when anything is wrong that isn't in the list of reviewed exceptions below.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
/** Sample builds whose numbers differ from their guide, with exactly this difference. The builder is right in both: the guide's
    block leaves out the +1 competence bonus of the pale green prism ioun stone on initiative and combat maneuvers. */
const GUIDE_OFF = { 'Nix Vantal at 20th level': 'init +20 vs 19', 'Brannoc Ironvow at 20th level': 'init +8 vs 7, cmb +31 vs 30' };
(async () => {
  const file = path.resolve(process.argv[2]); const quick = process.argv.includes('--quick');
  const [part, parts] = ((process.argv.find(a => a.startsWith('--part=')) || '--part=1/1').slice(7)).split('/').map(Number);
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const t0 = Date.now(); await page.goto('file://' + file); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  console.log('load', ((Date.now() - t0) / 1000).toFixed(2), 's; errors', errors.length, errors.slice(0, 3));
  const res = await page.evaluate(async ({ quick, part, parts }) => {
    let cases = 0; const mine = () => cases++ % parts === part - 1;
    const out = { tabFails: [], builds: [], paths: { total: 0, clean: 0, still: [], err: [] }, ms: 0 };
    const t = performance.now();
    const levels = quick ? [1, 12] : [1, 4, 12, 20];
    setSheet(true); // the sheet is drawn on every render while open, so every case below also checks it
    for (const cls of CLASSES) for (const L of levels) { if (!mine()) continue;
      C = blankFor(cls); C.level = L; ensureLevels();
      for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { out.tabFails.push(`${cls} ${L} ${k}: ${e.message}`); } }
    }
    // gestalt: every class paired with a full caster, a martial, a divine caster and a skill class
    for (const a of CLASSES) for (const b of ['Wizard', 'Fighter', 'Cleric', 'Rogue (Unchained)']) { if (a === b) continue;
      for (const L of quick ? [12] : [1, 12, 20]) { if (!mine()) continue; C = blankFor(a); C.level = L; C.gestalt = true; C.cls2 = b; ensureLevels();
        for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { out.tabFails.push(`gestalt ${a}//${b} ${L} ${k}: ${e.message}`); } } } }
    // multiclass: every class taken after levels of a full caster and of a skill class (choices, second caster, sheet)
    for (const a of CLASSES) for (const b of ['Wizard', 'Rogue (Unchained)']) { if (a === b || CLS(a).kind === 'prestige' || !mine()) continue;
      C = blankFor(b); C.level = 12; C.classLevels = [...Array(6).fill(b), ...Array(14).fill(a)]; ensureLevels();
      for (const [k] of TABS_NOW()) { try { tab = k; render(); } catch (e) { out.tabFails.push(`multiclass ${b}/${a} ${k}: ${e.message}`); } } }
    // full sample builds
    const KEYS = { hp_raw: R => R.hp.raw, ac: R => R.ac.total, touch: R => R.touch.total, flat_footed: R => R.ff.total, init: R => sgn(R.init.total), fort: R => sgn(R.save.fort.total), ref: R => sgn(R.save.ref.total), will: R => sgn(R.save.will.total), cmb: R => sgn(R.cmb.total), cmd: R => R.cmd.total };
    const same = (a, b) => String(a).replace(/^\+/, '') === String(b).replace(/^\+/, '');
    for (const cls of CLASSES) for (const [gi, g0] of (D.guides[cls] || []).entries()) { const g = fullGuide(g0); if (!(g.classes || [])[0] || g.classes[0] !== cls) continue;
      (g.builds || []).forEach((b, i) => { if (b.summary_only || !mine()) return; try { C = loadTemplate(cls, gi, i); tab = 'start'; render(); const bad = [];
        for (const [k, f] of Object.entries(KEYS)) if (C.expected && C.expected[k] !== undefined && !same(C.expected[k], f(R)) && !(k === 'hp_raw' && same(C.expected[k], R.hp.avg))) bad.push(`${k} ${f(R)} vs ${C.expected[k]}`);
        out.builds.push(`${b.name}: ${bad.length ? bad.join(', ') : 'match'}`); } catch (e) { out.builds.push(`${b.name}: ERROR ${e.message}`); } }); }
    // build paths
    for (const g0 of D.guide_list) { const g = fullGuide(g0); for (const bp of g.build_paths || []) { if (!mine()) continue; out.paths.total++;
      try { C = fromBuildPath(g, bp); C.level = 20; ensureLevels(); tab = 'feats'; render(); const sh = document.querySelector('#sheet .pg'); if (!sh) throw new Error('sheet not drawn'); const unmet = () => openItems(R).filter(o => o.bad && /^feat:/.test(o.id)).map(o => o.title.replace(/<[^>]*>/g, '')); if (!unmet().length) { out.paths.clean++; continue; }
        const cls = pathClass(bp, (g.classes || [])[0] || 'Fighter'); C = blankFor(cls); C.level = 20; Object.assign(QB, { cls, race: '', level: 20, path: '', align: '', eitr: null, skills: true, picks: true, kit: false }); qbBuildFrom({ g, bp }, cls);
        if (unmet().length) out.paths.still.push([bp.name, unmet().join('; '), g.title]); } catch (e) { out.paths.err.push(`${g.title} ${bp.name}: ${e.message}`); } } }
    out.ms = Math.round(performance.now() - t);
    return out;
  }, { quick, part, parts });
  console.log('tab render failures', res.tabFails.length, res.tabFails.slice(0, 10));
  const off = res.builds.filter(b => !/: match$/.test(b)), known = b => { const k = Object.keys(GUIDE_OFF).find(k => b.startsWith(k)); return k && b.endsWith(': ' + GUIDE_OFF[k]); }, fixed = Object.keys(GUIDE_OFF).filter(k => res.builds.some(b => b.startsWith(k) && / match$/.test(b)));
  console.log('full builds', res.builds.length, 'differing from their guide', off.length); for (const b of off) console.log(known(b) ? '   reviewed:' : '   FAIL', b); for (const k of fixed) console.log('   FAIL', k, 'matches now: take it out of GUIDE_OFF');
  console.log('build paths', res.paths.total, 'clean as written', res.paths.clean, 'a feat not allowed after Quick build', res.paths.still.length, 'errors', res.paths.err.length); for (const x of res.paths.still) console.log('   FAIL', x.join(' | ')); for (const x of res.paths.err) console.log('   FAIL', x);
  console.log('page errors during run', errors.length, errors.slice(0, 5));
  console.log('run took', res.ms, 'ms');
  await browser.close();
  const wrong = res.tabFails.length + off.filter(b => !known(b)).length + fixed.length + res.paths.still.length + res.paths.err.length + errors.length; console.log(wrong ? `FAIL: ${wrong} problems` : 'all good'); process.exit(wrong ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
