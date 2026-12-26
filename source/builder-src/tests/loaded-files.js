// Files from other people can't bring markup or code into the page (headless Chrome via Playwright).
// Usage: node loaded-files.js "<page.html>" [--part=1/2]
// Puts markup in every text, number and name a save can hold, one field of the character at a time, opens it like a player does
// and draws every tab, the sheet, Play and the one-page summary: the markup must show as text. The same for a homebrew pack and a
// powers file, and the formulas of a pack are only ever worked out, never run.
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
const [part, parts] = (/--part=(\d+)\/(\d+)/.exec(process.argv.join(' ')) || [0, 1, 1]).slice(1).map(Number);
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const res = await page.evaluate(({ part, parts }) => {
    const out = [], ok = (n, c, more = '') => out.push([c ? 'ok  ' : 'FAIL', n, more]), errs = {}, found = {};
    window.__ran = 0; const BAD = `x"'><i data-bad="1"></i><img src=x onerror="window.__ran=1">`;
    const hits = where => { const L = [...document.querySelectorAll('[data-bad]')]; if (L.length) { const p = L[0].parentElement; (found[where[0]] = found[where[0]] || new Set()).add(where[1] + ': ' + (p.closest('[id],[class]') || p).outerHTML.slice(0, 160)); L.forEach(x => x.remove()); } };
    const draw = key => { PREFS.mode = 'build'; const T = [...TABS_NOW().map(t => t[0]), 'play', 'sheet', 'onepage'];
      for (const t of T) { try { document.getElementById('view').innerHTML = ''; if (t === 'play') PREFS.mode = 'play'; else if (t === 'sheet') setSheet(true); else if (t === 'onepage') { if (typeof onePageHtml === 'function') { const d = document.createElement('div'); d.innerHTML = onePageHtml(R); document.getElementById('view').append(d); } } else { PREFS.mode = 'build'; tab = t; } if (t !== 'onepage') render(); } catch (e) { errs[key + ' ' + t] = String(e).slice(0, 90); } hits([key, t]); }
      PREFS.mode = 'build'; if (SHEET.open) setSheet(false); };
    const poison = (v, deep = 0) => typeof v === 'string' ? (v || 'a') + BAD : typeof v === 'number' ? v + BAD : Array.isArray(v) ? (v.length ? v.map(x => poison(x, deep + 1)) : [BAD]) : v && typeof v === 'object' ? Object.fromEntries([...Object.entries(v).map(([k, x]) => [k, poison(x, deep + 1)]), ...(deep ? [] : [['k' + BAD, BAD]])]) : v;
    const make = [['Wizard', 7], ['Druid', 9], ['Fighter', 6]].map(([cls, level]) => { C = blankFor(cls); C.level = level; C.gambit = true; ensureLevels(); C.race.mode = 'standard';
      C.gear = [{ item: '+1 longsword', market: 2315, how: 'bought', effects: 'attack +1', note: 'n' }, { item: 'Cloak of Resistance +1', market: 1000, how: 'bought', effects: 'saves resistance +1' }]; C.attacks = [{ weapon: 'Longsword', abil: '', dmgAbil: '', enh: '1', hand: 'one' }];
      C.bonuses = [{ source: 's', amount: 1, target: 'AC', type: 'luck', desc: 'd', effect: '' }]; C.traits = [{ n: 'Reactionary', effect: 'init trait +2' }]; C.skills = { Stealth: 3, 'Craft (alchemy)': 2 }; C.feats = { 1: 'Dodge', 3: 'Toughness' }; C.spells = { 1: ['Magic Missile'] }; C.prepared = { 1: ['Magic Missile'] }; C.notes = 'x'; C.backstory = 'b'; C.used = { round: 1 };
      C.powers = [{ id: 'a1', n: 'P', text: 't', uses: 1, cost: 1, bonuses: [{ t: 'ac', v: 1, type: 'luck', when: 'vs x' }] }]; C.play.buffs = [{ n: 'My buff', fx: 'ac +1' }]; C.play.cond = ['Shaken']; C.play.quick = [{ kind: 'buff', n: 'Q', fx: 'ac +1' }]; hbToggle('soul-wild', true); C.hero = Object.assign(HERO_BLANK(), { pts: 2, active: [{ id: 'z', kind: 'k', n: 'N', t: 'T', dur: 'd', btns: [['end', 'E']] }] });
      render(); return JSON.stringify(C); });
    make.push(JSON.stringify(Object.assign(JSON.parse(make[1]), { race: Object.assign(JSON.parse(make[1]).race, { mode: 'custom', traits: [{ n: 'Darkvision', effect: 'sense:darkvision =60' }] }), mythic: { on: true, tier: 2, path: 'Champion', path2: '', abilities: { 1: 'x' }, feats: { 1: 'y' }, abil: {} } })));
    const jobs = make.flatMap(m => Object.keys(blank()).filter(k => !['schema', 'rev'].includes(k)).map(k => [m, k])).filter((_, i) => i % parts === part - 1);
    for (const [m, k] of jobs) { const j = JSON.parse(m); j[k] = poison(j[k] ?? 'a'); if (k === 'level') j.level = 5; try { openCharJson(j, 'x.json'); } catch (e) { errs[k + ' open'] = String(e).slice(0, 90); } hits([k, 'open']); draw(k); }
    for (const [k, s] of Object.entries(found)) ok('save field ' + k, false, [...s].slice(0, 3).join('\n        '));
    ok(`${jobs.length} poisoned saves drawn as text`, !Object.keys(found).length);
    if (part === 1) {
      for (const k of Object.keys(found)) delete found[k];
      C = fromSaved(JSON.parse(make[2])); render();
      const e = (type, more) => Object.assign({ id: 'z' + type, type, n: type + BAD, summary: BAD, text: BAD, source: BAD, effects: 'ac +1; ' + BAD, parts: [{ n: BAD, text: BAD }], readouts: [{ n: BAD, v: BAD + '{lvl}' }], ask: BAD, cat: BAD, pre: BAD, applied: BAD, character: '' }, more);
      const pack = { schema: HB_SCHEMA, id: 'bad' + BAD, pack: BAD, version: BAD, source: BAD, types: { ['t' + BAD]: { n: BAD, one: true, dest: BAD, about: BAD } }, entries: ['soul-kind', 'boon', 'feat', 'trait', 'spell', 'ability', 't' + BAD].map(t => e(t)).concat(e('item', { features: [{ lvl: 1, n: BAD, text: BAD }], price: BAD })) };
      hbTakePack(pack, 'bad' + BAD); hits(['pack', 'open']); for (const x of [...HBP.entries]) if (x.pack.pack === BAD) { hbToggle(x.id, true); hbShowText(x.id); hits(['pack', 'text']); } draw('pack');
      importFile(new File([JSON.stringify({ schema: 'pf1-powers/1', characters: [{ name: BAD, powers: [{ id: BAD, n: BAD, text: BAD, uses: BAD, plus: BAD, bonuses: [{ t: BAD, v: BAD, type: BAD, when: BAD }] }], entries: pack.entries, picks: { zboon: { on: true, ask: BAD }, ['q' + BAD]: { on: true } } }] })], 'p.json'));
      ok('a pack', !found.pack, [...(found.pack || [])].slice(0, 6).join('\n        '));
      // formulas
      const V = { lvl: 7, cl: 5 }, is = (f, want) => { let got; try { got = hbExpr(f, V); } catch (x) { got = 'refused'; } ok('formula ' + f, got === want, `got ${got}`); };
      is('floor(lvl / 2) + 1', 4); is('lvl >= 5 && cl < 6 ? "a" : "b"', 'a'); is('-lvl + 2 * 3', -1); is('max(1, 2, lvl) % 4', 3); is('1 - 2 - 3', -4); is('8 / 4 / 2', 1); is('nothing + 1', 1); is('!lvl ? 1 : lvl > 9 ? 2 : 3', 3); is('"d" + (4 + 2 * 1)', 'd6'); is('lvl == 7 || cl', true); is('constructor', 0);
      is('"\\"+"+(window.__ran=2)+"+"\\"', '\\+(window.__ran=2)+\\'); // a quote after a backslash used to let the rest run
      for (const f of ['alert(1)', 'constructor("x")', 'lvl.constructor', 'lvl = 3', '(1', '1 2', '']) is(f, 'refused');
    }
    return { out, errs };
  }, { part, parts });
  if (part === 1) { await page.waitForTimeout(500); const more = await page.evaluate(() => { const n = () => document.querySelectorAll('[data-bad]').length, a = n(); const b = document.querySelector('#rule [data-powa="take"]'); if (b) b.click(); render(); return [!!b, a + n(), JSON.stringify(C.powers)]; }); res.out.push([more[0] && !more[1] ? 'ok  ' : 'FAIL', 'a powers file', JSON.stringify(more).slice(0, 300)]); }
  await page.waitForTimeout(300); const ran = await page.evaluate(() => window.__ran); res.out.push([ran ? 'FAIL' : 'ok  ', 'nothing ran', String(ran)]);
  for (const o of res.out) console.log(...o); const n = res.out.filter(o => o[0] === 'FAIL').length; console.log(`${res.out.length - n} of ${res.out.length} ok; screens that refused a broken save: ${Object.keys(res.errs).length}`);
  if (process.argv.includes('--errors')) console.log(JSON.stringify(res.errs, null, 1)); await browser.close(); process.exit(n ? 1 : 0);
})();
