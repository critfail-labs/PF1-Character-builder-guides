// Share panel and short codes (85-share.js, 85-share-code.js). Usage: node share.js "<page.html>" [folder with character files] [screenshot dir]
// Codes there and back for a Gambit character with a profile, every class and any files given; codes that must stay readable; damaged,
// cut and mixed-up codes; the panel and the paste box with real clicks; a phone-size window.
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
// Made by the first version of the format. Never change them: they stand for the codes in people's chats.
const KEPT = JSON.parse(fs.readFileSync(path.join(__dirname, 'share-codes.json'), 'utf8'));
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 950 }, acceptDownloads: true, permissions: ['clipboard-read', 'clipboard-write'] }), page = await ctx.newPage(), [, , file, saves, shots] = process.argv;
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(file)); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = [], ok = (n, c, more = '') => { out.push(!!c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : typeof more === 'string' ? more : JSON.stringify(more)); }, ev = (f, a) => page.evaluate(f, a), shot = async n => { if (shots) await page.screenshot({ path: path.join(shots, n + '.png') }); };
  await ev(() => {
    hideStartBar();
    // two saves say the same: the same fields, the same numbers and tabs. Keys in any order; what a code leaves out on purpose is put aside
    window.sorted = x => Array.isArray(x) ? x.map(sorted) : x && typeof x === 'object' ? Object.fromEntries(Object.keys(x).sort().map(k => [k, sorted(x[k])])) : x;
    window.numbers = c => { C = c; ensureLevels(); render(); HB.forEach(hbState); const j = JSON.parse(exportText()); for (const k of ['exported', 'builder', 'art', 'artW', 'artH', 'token']) delete j[k]; return JSON.stringify(sorted(j)); };
    window.thereAndBack = j => { j = structuredClone(j); delete j.computed; // as openCharJson does
      const t0 = performance.now(), codes = shareCode(j), t1 = performance.now(), got = shareFind(codes.join('\n')), ms = Math.max(t1 - t0, performance.now() - t1), a = numbers(fromSaved(structuredClone(j))), b = numbers(fromSaved(got.j));
      let at = 0; if (a !== b) while (a[at] === b[at]) at++; return { same: a === b, diff: a === b ? '' : a.slice(at - 60, at + 60) + ' <> ' + b.slice(at - 60, at + 60), sizes: codes.map(c => c.length), n: codes.length, lost: got.lost, ms }; };
  });

  // ----- the Gambit character with a profile -----
  const gambit = await ev(() => { C = blankFor('Druid'); Object.assign(C, { level: 7, gambit: true, eitr: true, name: 'Test *Hero*' }); profileChoose('fallow'); C.name = 'Test *Hero*'; C.backstory = 'Zoë — ★ "quoted"\nCHAR1-1/1-00000000-abc. </script>'; render(); HB.forEach(hbState); // as after a look at the Homebrew tab
    const j = JSON.parse(exportText()), powers = j.powers.length, r = thereAndBack(j); return { ...r, powers, back: C.powers.length, text: exportText().length, head: shareCode(j)[0].split('\n')[0] }; });
  ok('a character with a profile comes back the same', gambit.same && gambit.powers === gambit.back && gambit.powers > 3 && !gambit.lost.length, gambit); ok('in one message', gambit.n === 1 && gambit.sizes[0] < 1000 && gambit.text > 12000, gambit.sizes); ok('its name has no marks that Discord reads', gambit.head.startsWith('**Test Hero**'), gambit.head);
  const own = await ev(() => { C = blankFor('Druid'); Object.assign(C, { level: 7, gambit: true }); profileChoose('fallow'); render(); const first = C.powers[0]; first.text = 'My own words'; powerDrop(C.powers[1].id); render(); const j = JSON.parse(exportText()); return { ...thereAndBack(j), t: C.powers.find(p => p.id === first.id).text, n2: C.powers.length, was: j.powers.length }; });
  ok('a changed power keeps its words, one taken off stays off', own.same && own.t === 'My own words' && own.n2 === own.was, own);
  ok('a power this builder has not is named', await ev(() => { C = blankFor('Druid'); C.gambit = true; profileChoose('fallow'); render(); const j = JSON.parse(exportText()), codes = shareCode(j), p = profileOf(), gone = p.powers.pop(); try { const got = shareFind(codes[0]); return got.lost.length === 1 && got.lost[0] === gone.id.replace(/-/g, ' '); } finally { p.powers.push(gone); } }));
  ok('a used homebrew item comes along', await ev(() => { C = blankFor('Fighter'); C.gambit = true; render(); const it = HB[0]; hbToggle(it.id, true); C.homebrew[it.id].enh = '2'; render(); const r = thereAndBack(JSON.parse(exportText())); return r.same && C.homebrew[it.id].on && C.homebrew[it.id].enh === '2'; }));

  // ----- every class, sample builds, files -----
  const all = await ev(() => { const bad = []; let n = 0, max = 0, slow = 0, two = 0; for (const cls of CLASSES) { C = D.guides[cls] && D.guides[cls].length ? loadTemplate(cls, 0, 0) : blankFor(cls); render(); const r = thereAndBack(JSON.parse(exportText())); n++; two += r.n > 1; max = Math.max(max, r.sizes.reduce((a, b) => a + b)); slow = Math.max(slow, r.ms); if (!r.same || r.n > 2) bad.push([cls, r.n, r.diff]); } return { bad, n, max, slow, two }; });
  ok(`${all.n} classes there and back, nearly all in one message (${all.two} in two: guide builds with long notes)`, all.n > 40 && all.two < 5 && !all.bad.length, all.bad.slice(0, 3)); console.log(`classes: longest message ${all.max}, in two: ${all.two}, slowest ${Math.round(all.slow)} ms`);
  if (saves) { const sizes = [], bad = [], two = []; for (const f of fs.readdirSync(saves).filter(f => f.endsWith('.json'))) { const j = JSON.parse(fs.readFileSync(path.join(saves, f), 'utf8')); if (j.schema !== 'pf1-builder/1') continue; const r = await ev(j => thereAndBack(j), j); if (!r.same) bad.push([f, r.diff]); if (r.n > 1) two.push([f, r.n]); sizes.push(r.sizes.reduce((a, b) => a + b)); }
    sizes.sort((a, b) => a - b); ok(`${sizes.length} files there and back`, !bad.length, bad.slice(0, 4)); console.log(`files: median ${sizes[sizes.length >> 1]}, longest ${sizes.at(-1)}, in more than one message: ${two.length}`, JSON.stringify(two)); }
  const old = await ev(() => { const j = JSON.parse(JSON.stringify(blankFor('Rogue'))); for (const k of ['skin', 'souls', 'hero', 'powers', 'profile', 'languages', 'thirdParty', 'r20', 'lead']) delete j[k]; j.rev = 13; j.skills = { Stealth: 3 }; return thereAndBack(j); }); ok('a save of an old version', old.same, old.diff);

  // ----- long ones: parts -----
  const long = await ev(() => { C = blankFor('Bard'); C.name = 'Long Tale'; let x = 7; C.backstory = Array.from({ length: 1200 }, () => { x = x * 48271 % 2147483647; return x.toString(36); }).join(' '); C.art = 'data:image/png;base64,' + 'A'.repeat(90000); render(); const j = JSON.parse(exportText()), codes = shareCode(j), r = thereAndBack(j), part = shareFind(codes[1]);
    const mixed = shareFind([...codes].reverse().join('\nCritical Fail Labs — Today at 5:45 PM\n')); return { ...r, part, mixed: mixed.j.backstory === j.backstory, art: !!mixed.j.art }; });
  ok('a long story takes several messages', long.same && long.n > 2 && long.sizes.every(s => s <= 2000), long.sizes); ok('one part says which are missing', long.part.of === long.n && long.part.missing.length === long.n - 1 && !long.part.missing.includes(2), long.part); ok('parts in any order, with chat lines between', long.mixed); ok('without the picture', !long.art);
  ok('never over 2,000 characters, whatever the length', await ev(() => { for (let n = 0; n < 60; n++) { C = blankFor('Bard'); C.name = 'N'.repeat(70); let x = n + 3; C.backstory = Array.from({ length: 140 + n * 6 }, () => { x = x * 48271 % 2147483647; return x.toString(36); }).join(''); if (shareCode(C).some(c => c.length > 2000)) return false; if (n > 8 && n % 5) n += 4; } return true; }));

  // ----- codes that must stay readable, and broken ones -----
  for (const k of KEPT) { const got = await ev(k => { const g = shareFind(k.code); C = fromSaved(g.j); ensureLevels(); render(); const j = JSON.parse(exportText()), c = j.computed; return [j.name, j.cls, j.level, j.gear.map(x => x.item).join('|'), Object.values(j.feats).join('|')].join(';'); }, k); ok('kept code: ' + k.name, got === k.is, got); }
  ok('the frozen data is untouched', await ev(() => shareCheck(JSON.stringify(SHARE_BASE) + SHARE_PRIME)) === KEPT[0].frozen, await ev(() => shareCheck(JSON.stringify(SHARE_BASE) + SHARE_PRIME)));
  const broken = await ev(code => { const says = t => { try { const r = shareFind(t); return r === null ? 'none' : r.missing ? 'missing' : 'read'; } catch (e) { return e.message; } }, at = code.indexOf('-', code.indexOf('CHAR1-') + 12) + 40;
    return [says(code.slice(0, at) + (code[at] === 'A' ? 'B' : 'A') + code.slice(at + 1)), says(code.slice(0, at) + code.slice(at + 9)), says(code.replace('CHAR1-', 'CHAR2-')), says('hello CHAR1'), says('CHAR1-1/999-00000000-AAAA.'), says('CHAR1-1/1-00000000-////////.'), says(code.replace(/(.{50})/g, '$1\n'))]; }, KEPT[0].code.replace(/\n/g, ' '));
  ok('one wrong letter, a gap', /damaged/.test(broken[0]) && /damaged/.test(broken[1]), broken); ok('a newer format says so', /newer builder/.test(broken[2]), broken[2]); ok('no code, too many parts, nonsense', broken[3] === 'none' && /damaged/.test(broken[4]) && /damaged/.test(broken[5]), broken); ok('broken into lines it still reads', broken[6] === 'read', broken[6]);

  // ----- the panel and the paste box -----
  await ev(() => { C = blankFor('Paladin'); C.name = 'Vessel'; C.level = 9; tab = 'start'; render(); });
  await page.click('#moreMenu summary'); await page.click('#bShare'); await page.waitForSelector('#shareCode [data-share="copy"]'); await shot('share'); ok('the panel says how long it is', /\d+ of 2,000 characters/.test(await page.textContent('#shareCode')));
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#rule [data-share="file"]')]); ok('the file is the normal character file', dl.suggestedFilename() === 'Vessel.json' && JSON.parse(fs.readFileSync(await dl.path(), 'utf8')).schema === 'pf1-builder/1');
  await page.click('#shareCode [data-share="copy"]'); await page.waitForFunction(() => /Copied/.test(document.querySelector('#shareCode [data-share="copy"]').textContent)); const code = await ev(() => navigator.clipboard.readText()); ok('copied', /^\*\*Vessel\*\* \(.*Paladin.*\)/.test(code) && code.length <= 2000, code.slice(0, 80));
  const blank = () => ev(() => { document.getElementById('rule').classList.remove('on'); C = blankFor('Bard'); C.name = 'Other'; render(); return openPanel(); }), isName = n => page.waitForFunction(n => C.name === n, n, { timeout: 4000 }).then(() => true, () => false);
  await blank(); await page.waitForSelector('#pasteBox'); await shot('paste'); await page.click('#pasteBox'); await page.keyboard.press('Control+V'); ok('Ctrl+V in the box opens it', await isName('Vessel')); ok('Undo has the one before', await page.waitForSelector('#bUndo', { state: 'visible', timeout: 4000 }).then(() => true, () => false));
  await blank(); await page.click('#rule [data-share="paste"]'); ok('and so does the Paste button', await isName('Vessel'));
  await blank(); await ev(() => { document.getElementById('rule').classList.remove('on'); document.activeElement.blur(); }); await page.keyboard.press('Control+V'); ok('pasted anywhere on the page', await isName('Vessel'));
  const say = async t => { await blank(); await page.waitForSelector('#pasteBox'); await page.fill('#pasteBox', t); return page.textContent('#pasteSay'); };
  ok('a cut code', /end of the code is missing/.test(await say(code.slice(0, -10)))); ok('any other text', /no character/.test(await say('hello there'))); const full = await ev(() => { C.name = 'Full Text'; render(); return exportText(); });
  ok('a cut file text', /Discord cuts long texts/.test(await say(full.slice(0, 2000)))); await say(full); ok('the whole file text opens', await isName('Full Text'));
  await ev(() => { let x = 7; C.name = 'Two Parts'; C.backstory = Array.from({ length: 300 }, () => { x = x * 48271 % 2147483647; return x.toString(36); }).join(' '); }); const parts = await ev(() => shareCode(JSON.parse(exportText()))); ok('part 1 asks for the next', parts.length > 1 && /paste part 2/.test(await say(parts[0]))); await page.fill('#pasteBox', parts.join('\n')); ok('all parts open', await isName('Two Parts'));
  await blank(); await page.setInputFiles('#rule [data-act-file="open"]', { name: 'message.txt', mimeType: 'text/plain', buffer: Buffer.from(code) }); ok('a code in a text file (Discord makes one of a long paste)', await isName('Vessel'));
  await blank(); await page.setInputFiles('#rule [data-act-file="open"]', { name: 'x.json', mimeType: 'application/json', buffer: Buffer.from(full) }); ok('a file as before', await isName('Full Text'));
  await ev(() => saveChar && (savedNote('x'), 0)); ok('Share after Save', await page.isVisible('#rule [data-share="open"]'));
  for (const width of [1400, 412, 360]) { await page.setViewportSize({ width, height: 860 }); await ev(() => sharePanel()); await page.waitForSelector('#shareCode [data-share="copy"]'); ok('the panel fits ' + width, await ev(() => document.documentElement.scrollWidth <= innerWidth + 1)); }
  ok('no page errors', !errors.length, errors.join('\n')); console.log(`${out.filter(Boolean).length}/${out.length}`); await browser.close(); process.exit(out.every(Boolean) ? 0 : 1);
})().catch(e => { console.error(e); process.exit(1); });
