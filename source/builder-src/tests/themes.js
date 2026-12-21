// Themes, theme files and the theme maker (headless Chrome via Playwright). Usage: node themes.js "<page.html>" [screenshot dir]
// Checks the built-in themes, the header menu, loading a theme file (and refusing unsafe values), the boot script
// applying a custom theme before the page draws, the homebrew folder's theme files, making/editing/removing a theme,
// readability checks, and that the character sheet stays paper.
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const shots = process.argv[3]; if (shots) fs.mkdirSync(shots, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 950 } }); const page = await ctx.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const url = 'file://' + path.resolve(process.argv[2]);
  const ready = async () => { await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); await page.evaluate(() => { document.getElementById('startBar').hidden = true; }); };
  await page.goto(url); await ready();
  const out = []; const ok = (name, cond, more = '') => out.push([cond ? 'ok  ' : 'FAIL', name, more]);
  await page.evaluate(() => { localStorage.removeItem(TH_LS); localStorage.removeItem(TH_CSS_LS); document.getElementById('startBar').hidden = true; thRefresh(); setTheme('tavern'); });

  let r = await page.evaluate(() => {
    const o = {};
    o.builtins = THEMES.length; o.menu = [...document.querySelectorAll('#themeSel option')].map(x => x.value);
    o.cards = {}; for (const [k] of THEMES) { setTheme(k); o.cards[k] = getComputedStyle(document.querySelector('.card') || document.body).backgroundColor; }
    setTheme('tavern'); return o;
  });
  ok('9 built-in themes', r.builtins === 9);
  ok('menu: built-ins + "More themes"', r.menu.length === 10 && r.menu[9] === '__more', r.menu.join());
  ok('every built-in theme looks different', new Set(Object.values(r.cards)).size === 9, JSON.stringify(r.cards));

  // theme file: load, unsafe values refused, applied
  r = await page.evaluate(() => {
    const j = { schema: 'pf1-theme/1', id: 'Blood Moon!', name: 'Blood Moon', by: 'Tester', base: 'night',
      colors: { page: '#200808', card: '#2a1012', '--acc': '#e04a1c', text: '#fbeee6', header: 'linear-gradient(180deg,#0b0404,#1c0a0b)',
        pageImage: 'url(https://example.com/x.png)', link: 'red;} body{display:none', bogus: '#fff', muted: '<script>' } };
    const took = thTakeFile(j, 'Blood Moon theme.json');
    const t = TH.byKey.get('c:blood-moon'), h = document.documentElement;
    return { took, t: t && { id: t.id, colors: t.colors, base: t.base }, theme: h.dataset.theme, custom: h.dataset.custom,
      card: getComputedStyle(document.querySelector('.card')).backgroundColor, acc: getComputedStyle(h).getPropertyValue('--acc').trim(),
      css: document.getElementById('themeCustom').textContent, panel: document.getElementById('rule').textContent,
      menu: [...document.querySelectorAll('#themeSel optgroup option')].map(x => x.value), sel: document.getElementById('themeSel').value, pref: PREFS.theme };
  });
  ok('theme file taken', r.took && r.t && r.t.id === 'blood-moon', JSON.stringify(r.t));
  ok('applied over its base', r.theme === 'night' && r.custom === 'c:blood-moon' && r.card === 'rgb(42, 16, 18)' && r.acc === '#e04a1c', `${r.theme} ${r.custom} ${r.card} ${r.acc}`);
  ok('unsafe and unknown values left out', !('pageImage' in r.t.colors) && !('link' in r.t.colors) && !('muted' in r.t.colors) && !/url\(|display:none|script/.test(r.css));
  ok('panel says what was left out', /Left out/.test(r.panel) && /pageImage/.test(r.panel) && /bogus/.test(r.panel));
  ok('in the menu under Your themes, selected, remembered', r.menu.includes('c:blood-moon') && r.sel === 'c:blood-moon' && r.pref === 'c:blood-moon');
  ok('not a theme file: passed on', await page.evaluate(() => thTakeFile({ schema: 'pf1-homebrew/1' }, 'x.json') === false));

  // reload: boot script applies the custom theme before the app runs
  await page.goto(url); await ready();
  r = await page.evaluate(() => ({ pre: window.__preTheme, theme: document.documentElement.dataset.theme, custom: document.documentElement.dataset.custom, card: getComputedStyle(document.querySelector('.card')).backgroundColor }));
  ok('custom theme still on after reload', r.theme === 'night' && r.custom === 'c:blood-moon' && r.card === 'rgb(42, 16, 18)', JSON.stringify(r));
  const pre = await (async () => { const p2 = await ctx.newPage(); let v = null;
    await p2.route('**/*', rt => rt.continue()); await p2.addInitScript(() => { document.addEventListener('readystatechange', () => { if (document.readyState === 'interactive' && !window.__seen) { window.__seen = { custom: document.documentElement.dataset.custom, css: !!document.getElementById('themeCustom') }; } }); });
    await p2.goto(url); await p2.waitForFunction(() => window.__seen); v = await p2.evaluate(() => window.__seen); await p2.close(); return v; })();
  ok('boot script: custom CSS before the app starts', pre && pre.custom === 'c:blood-moon' && pre.css, JSON.stringify(pre));

  // T cycles through all themes including the custom one
  r = await page.evaluate(() => { setTheme('frost'); document.body.dispatchEvent(new KeyboardEvent('keydown', { key: 't', bubbles: true })); return thCurrent(); });
  ok('T after the last built-in goes to Your themes', r === 'c:blood-moon', r);

  // homebrew folder theme files
  r = await page.evaluate(() => {
    thFromFolder([{ name: 'themes/Moss.json', text: JSON.stringify({ schema: 'pf1-theme/1', name: 'Moss', base: 'forest', colors: { accent: '#335522' } }) },
      { name: 'Gambit - soul kinds.json', text: '{"schema":"pf1-homebrew/1","entries":[]}' }]);
    const a = TH.byKey.get('c:moss'); thFromFolder([]); const b = TH.byKey.get('c:moss');
    return { a: a && a.from, b: !!b };
  });
  ok('folder theme file loads, and goes when the file goes', r.a === 'folder' && !r.b, JSON.stringify(r));

  // theme maker: quick start, edit, contrast, save, file
  await page.evaluate(() => { setTheme('tavern'); themePanel(); });
  if (shots) await page.screenshot({ path: path.join(shots, 'Themes panel.png') });
  await page.click('[data-act="thMake"]');
  r = await page.evaluate(() => ({ maker: !!document.querySelector('#rule .thmaker'), custom: document.documentElement.dataset.custom, pref: PREFS.theme }));
  ok('maker opens with a live preview, not remembered', r.maker && r.custom === 'c:__draft' && r.pref === 'tavern', JSON.stringify(r));
  await page.evaluate(() => {
    const set = (sel, v) => { const el = document.querySelector(sel); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); };
    set('[data-thq="0"]', '#0c2233'); set('[data-thq="1"]', '#f4f8fb'); set('[data-thq="2"]', '#c2185b');
  });
  await page.click('[data-act="thmDerive"]');
  r = await page.evaluate(() => {
    const c = TMK.d.colors; const pairs = TH_PAIRS.map(([f, b, m]) => [f, b, thContrast(thHex(c[f]), thHex(c[b])), m]);
    return { acc: getComputedStyle(document.documentElement).getPropertyValue('--acc').trim(), card: getComputedStyle(document.querySelector('.card')).backgroundColor, pairs, checks: document.getElementById('thChecks').textContent };
  });
  ok('Fill in the rest: preview shows the three colours', r.acc === '#c2185b' && r.card === 'rgb(244, 248, 251)', `${r.acc} ${r.card}`);
  ok('Fill in the rest: everything readable', r.pairs.every(p => p[2] >= p[3]) && /easy to read/.test(r.checks), JSON.stringify(r.pairs.filter(p => p[2] < p[3])));
  for (const [q, cards] of [['#000000', '#1a1a1a'], ['#ffffff', '#ffffff'], ['#553311', '#ffcc00']]) {
    const bad = await page.evaluate(([a, b]) => { const c = thDerive(a, b, '#ffcc00'); return TH_PAIRS.filter(([f, g, m]) => thContrast(thHex(c[f]), thHex(c[g])) < m).map(p => p.join('/')); }, [q, cards]);
    ok(`derive readable for ${q}/${cards}`, !bad.length, bad.join());
  }
  r = await page.evaluate(() => {
    const set = (sel, v) => { const el = document.querySelector(sel); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); };
    set('[data-thv="text"]', '#eeeeee'); const warn = document.getElementById('thChecks').textContent;
    set('[data-thv="text"]', 'url(x)'); const refused = document.querySelector('[data-thv="text"]').classList.contains('thbad') && TMK.d.colors.text === '#eeeeee';
    set('[data-thv="text"]', '#1a1a1a'); set('[data-thm="name"]', 'Rose Harbor');
    return { warn, refused };
  });
  ok('hard-to-read warning', /Hard to read/.test(r.warn) && /Text on cards/.test(r.warn), r.warn);
  ok('unsafe typed value refused in the maker', r.refused);
  if (shots) await page.screenshot({ path: path.join(shots, 'Theme maker.png') });
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="thmSaveFile"]')]);
  const file = JSON.parse(fs.readFileSync(await dl.path(), 'utf8'));
  r = await page.evaluate(() => ({ pref: PREFS.theme, t: TH.byKey.get('c:rose-harbor'), maker: !!document.querySelector('#rule .thmaker'), draft: TH.byKey.has('c:__draft') }));
  ok('saved, switched on, maker closed, draft gone', r.pref === 'c:rose-harbor' && r.t && !r.maker && !r.draft, JSON.stringify({ pref: r.pref, draft: r.draft }));
  ok('downloaded theme file', dl.suggestedFilename() === 'Rose Harbor theme.json' && file.schema === 'pf1-theme/1' && file.id === 'rose-harbor' && file.colors.accent === '#c2185b' && file.colors.text === '#1a1a1a', dl.suggestedFilename());
  ok('downloaded file loads back the same', await page.evaluate(f => { const r = thParse(f, 'x'); return JSON.stringify(r.theme.colors) === JSON.stringify(TH.byKey.get('c:rose-harbor').colors) && !r.refused.length; }, file));

  // a second new theme with the same name gets its own id; edit keeps the id; cancel reverts
  r = await page.evaluate(() => {
    themeMaker('c:rose-harbor', true); TMK.d.name = 'Rose Harbor'; thMakerSave(false); const second = PREFS.theme;
    themeMaker('c:rose-harbor', false); const el = document.querySelector('[data-thc="accent"]'); el.value = '#00aa00'; el.dispatchEvent(new Event('input', { bubbles: true }));
    const during = getComputedStyle(document.documentElement).getPropertyValue('--acc').trim(); thMakerSave(false);
    const after = TH.byKey.get('c:rose-harbor').colors.accent;
    themeMaker('c:rose-harbor', false); const el2 = document.querySelector('[data-thc="accent"]'); el2.value = '#0000ff'; el2.dispatchEvent(new Event('input', { bubbles: true }));
    document.querySelector('[data-act="thmCancel"]').click();
    return { second, during, after, cancelled: getComputedStyle(document.documentElement).getPropertyValue('--acc').trim(), cur: thCurrent() };
  });
  ok('same name: new id', r.second === 'c:rose-harbor-2', r.second);
  ok('edit keeps the id and previews', r.during === '#00aa00' && r.after === '#00aa00');
  ok('cancel goes back', r.cancelled === '#00aa00' && r.cur === 'c:rose-harbor', JSON.stringify(r));
  r = await page.evaluate(() => { themeMaker('tavern', true); showRule('<p>a rule opened over the maker</p>'); document.querySelector('[data-close-rule]').click(); return { cur: thCurrent(), draft: TH.byKey.has('c:__draft') }; });
  ok('maker left by another panel: closing it drops the preview', r.cur === 'c:rose-harbor' && !r.draft, JSON.stringify(r));

  // start from: switching the starting theme fills from it
  r = await page.evaluate(() => { themeMaker('tavern', true); const s = document.querySelector('[data-thm="from"]'); s.value = 'frost'; s.dispatchEvent(new Event('change', { bubbles: true })); const v = TMK.d.colors.card, b = TMK.d.base; document.querySelector('[data-act="thmCancel"]').click(); return { v, b }; });
  ok('Start from fills from that theme', r.b === 'frost' && /#fbfdff/i.test(r.v), JSON.stringify(r));

  // built-in "copy" file, remove
  r = await page.evaluate(() => { const f = thFileOf(TH.byKey.get('dungeon')); return { id: f.id, n: Object.keys(f.colors).length, base: f.base }; });
  ok('built-in theme as a file: full colours', r.id === 'dungeon-copy' && r.base === 'dungeon' && r.n >= 40, JSON.stringify(r));
  r = await page.evaluate(() => { thRemove('rose-harbor'); setTheme('c:rose-harbor-2'); thRemove('rose-harbor-2'); return { cur: thCurrent(), has: TH.byKey.has('c:rose-harbor-2'), menu: document.getElementById('themeSel').value }; });
  ok('removing the theme in use goes back to Tavern', r.cur === 'tavern' && !r.has && r.menu === 'tavern', JSON.stringify(r));

  // header menu: "More themes" opens the panel and keeps the theme
  r = await page.evaluate(() => { const s = document.getElementById('themeSel'); s.value = '__more'; s.dispatchEvent(new Event('change')); return { panel: !!document.querySelector('#rule.on .thlist'), v: s.value }; });
  ok('menu "More themes" opens the panel', r.panel && r.v === 'tavern', JSON.stringify(r));

  // dropped theme file goes through importFile
  r = await page.evaluate(() => new Promise(res => { importFile(new File([JSON.stringify({ schema: 'pf1-theme/1', name: 'Dropped', colors: { card: '#123456' } })], 'Dropped theme.json')); setTimeout(() => res({ cur: thCurrent(), C: C.name }), 300); }));
  ok('dropped theme file is added, character untouched', r.cur === 'c:dropped', JSON.stringify(r));

  // sheet stays paper
  r = await page.evaluate(() => { setTheme('infernal'); setSheet(true); const bg = getComputedStyle(document.querySelector('#sheet .pg')).backgroundColor; setSheet(false); return bg; });
  ok('character sheet stays paper', /255, 255, 255|rgb\(2[45]\d, 2[45]\d, 2[345]\d\)/.test(r), r);
  if (shots) { for (const k of ['forest', 'dungeon', 'infernal', 'frost']) { await page.evaluate(k => { setTheme(k); document.getElementById('rule').classList.remove('on'); tab = 'feats'; render(); }, k); await page.screenshot({ path: path.join(shots, `Theme ${k}.png`) }); } }
  await page.evaluate(() => { localStorage.removeItem(TH_LS); localStorage.removeItem(TH_CSS_LS); PREFS.theme = 'tavern'; savePrefs(); });
  ok('no page errors', !errors.length, errors.join(' | '));
  for (const [s, n, m] of out) console.log(s, n, m ? '— ' + String(m).slice(0, 300) : '');
  const fails = out.filter(o => o[0] === 'FAIL').length; console.log(`${out.length - fails}/${out.length} checks passed`);
  await browser.close(); process.exit(fails ? 1 : 0);
})();
