// The Class & levels tab names abilities and opens their whole rules text in place: no text there is cut off, for every
// class, archetype pick, bloodline, domain, school... (v0.45). Usage: node tests/ability-folds.js <page>.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const view = () => document.getElementById('view'); hideStartBar();
    // text on the tab that ends in "…" outside fields, pickers and buttons
    const cut = () => { const out = [], w = document.createTreeWalker(view(), NodeFilter.SHOW_TEXT); for (let t = w.nextNode(); t; t = w.nextNode()) if (/\w[ .,]?…\s*$/.test(t.data) && t.data.length > 40 && !t.parentElement.closest('select,button,datalist,option,label')) out.push(t.data.slice(-60)); return out; };
    const check = label => { want(`${label}: shortened`, cut().slice(0, 3).join(' | '), ''); want(`${label}: opens onto text`, [...view().querySelectorAll('.abil')].filter(d => d.querySelector('.abiltext').textContent.trim().length < 15).map(d => d.dataset.abil).join(', '), ''); };
    let folds = 0; const links = new Set();
    for (const cls of Object.keys(D.classes)) { C = blankFor(cls); C.level = 20; ensureLevels(); tab = 'class'; render(); try { quickPicks(); } catch (e) { fails.push(cls + ' ' + e.message); } render(); check(cls); folds += view().querySelectorAll('.abil').length; view().querySelectorAll('[data-cfeat]').forEach(a => links.add(a.dataset.cfeat)); }
    want('there are plenty', folds > 250 && links.size > 400, true);
    want('level table: every link has its text', [...links].filter(k => featureText(...k.split('|')).length < 10).join(', '), '');
    const mk = (cls, set) => { C = blankFor(cls); C.level = 20; ensureLevels(); Object.assign(C, set); tab = 'class'; render(); check(`${cls} ${JSON.stringify(set).slice(0, 60)}`); return view(); };
    for (const s of D.options.school) mk('Wizard', { school: s.n }); for (const b of D.options.bloodline) mk('Sorcerer', { bloodline: b.n });
    const doms = D.domains.filter(x => x.grp === 'cleric-domains'); for (let i = 0; i < doms.length; i += 2) mk('Cleric', { domains: doms.slice(i, i + 2).map(d => d.n) });

    /* one of them, by hand */
    mk('Wizard', { school: 'Divination School', level: 10 }); const f = () => view().querySelector('.abil[data-abil="diviner\'s fortune"]');
    want('closed at first', f().open, false); want('with its uses', /\d+\/day/.test(f().querySelector('summary').textContent), true); want('name and facts only', f().querySelector('summary').textContent.length < 50, true); want('whole text', /1\/2 your wizard level/.test(f().textContent), true);
    f().querySelector('summary').click(); want('a tap opens it', f().open, true);
    return new Promise(r => setTimeout(() => { render(); want('and it stays open when the page is drawn again', f().open, true); f().querySelector('summary').click(); want('another closes it', f().open, false);
      view().querySelector('[data-cfeat]').click(); want('a class feature opens', document.getElementById('rule').textContent.length > 60, true); r({ n, fails, folds, links: links.size }); }, 50));
  });
  for (const f of out.fails) console.log('FAIL', f); for (const e of errors) console.log('FAIL page error', e);
  console.log(`ability-folds: ${out.n} checks (${out.folds} abilities, ${out.links} class features); ${out.fails.length + errors.length} failures`); await browser.close(); process.exit(out.fails.length + errors.length ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
