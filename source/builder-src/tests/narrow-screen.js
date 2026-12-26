// Every build tab on a phone (400 pixels wide): nothing cut off at the side, no text squeezed into a narrow column; and the
// feat slots' search lists and labels (v0.45). Usage: node tests/narrow-screen.js <page>.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 400, height: 860 }, isMobile: true, hasTouch: true }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const v = document.getElementById('view'), begin = x => (x.innerText || '').slice(0, 40).replace(/\s+/g, ' '); hideStartBar();
    const make = { sniper: () => loadReady(readyBuild('Quiet Contract'), 20) };
    for (const cls of ['Druid', 'Summoner', 'Fighter', 'Cleric', 'Kineticist', 'Rogue (Unchained)']) make[cls] = () => { C = blankFor(cls); C.level = 12; ensureLevels(); render(); quickPicks(); quickTraits(); quickSpells(); C.gear.push({ item: 'Cloak of Resistance +1', qty: 1, effects: 'saves resistance +1', how: 'bought' }); };
    for (const [who, go] of Object.entries(make)) { go(); render(); for (const [t] of TABS_NOW()) { tab = t; render();
      want(`${who}, ${t}: page no wider than the screen`, document.documentElement.scrollWidth <= innerWidth + 2, true);
      want(`${who}, ${t}: cut off`, [...v.querySelectorAll('table:not(.slide),.card')].filter(x => x.offsetParent && x.scrollWidth > x.clientWidth + 3 && getComputedStyle(x).overflowX !== 'visible').slice(0, 3).map(x => `${x.className} ${x.scrollWidth}/${x.clientWidth} ${begin(x)}`).join(' | '), '');
      want(`${who}, ${t}: squeezed`, [...v.querySelectorAll('td,li,p')].filter(x => x.offsetParent && x.innerText.length > 40 && x.offsetWidth < 110 && x.offsetHeight > 120 && !x.closest('.slide')).slice(0, 3).map(x => `${x.offsetWidth} px ${begin(x)}`).join(' | '), ''); } }

    /* the search list of a feat slot that takes only certain feats */
    make.sniper(); tab = 'feats'; render();
    const offered = key => featOptions(slotByKey(key), '', 999).rows.map(r => r.n);
    const style = featSlots().find(s => /ranger combat style/.test(s.why)); want('the slayer talent has its feat', C.feats[style.key], 'Rapid Shot');
    const list = offered(style.key); want('archery style at 3rd level', list.includes('Rapid Shot') && list.includes('Point-Blank Shot') && !list.includes('Far Shot') && !list.some(x => /Manyshot|Greater Trip|Improved Initiative|Iron Will/.test(x)), true);
    want('no feat slot is empty', featSlots().filter(s => !s.fixed && s.bonus == null && !C.feats[s.key]).map(s => s.why).join(), '');
    C = blankFor('Fighter'); C.level = 4; ensureLevels(); render(); const f = featSlots().find(s => /^Fighter 4/.test(s.why)), fl = offered(f.key); want('fighter: combat feats of its level', fl.length > 60 && fl.every(x => findFeat(x).ft.includes('Combat') && !checkFeat(x, f.lvl, f).bad.length), true);

    /* labels: only what The Elephant in the Room changes carries its name */
    C.eitr = true; render(); want('a plain feat', tagPills(findFeat('Toughness')).includes('p-3p'), false); want('a changed one', /ELEPHANT/.test(tagPills(featPool().find(x => x.status === 'altered'))), true); want('another publisher', /THIRD-PARTY/.test(tagPills(D.archetypes.find(a => (a.tags || []).includes('third-party')))), true);
    return { n, fails };
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`narrow-screen: ${out.n} checks; ${out.fails.length + errors.length} failures`); await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
