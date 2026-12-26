// Extra powers a player adds to a character (headless Chrome via Playwright). Usage: node custom-powers.js "<page.html>" [screenshot dir]
// The form with real clicks and typing, where a power shows and counts (sheet, Play, Roll20, Foundry, buffs), hero points, saving and
// opening, older saves, and a powers file for several players from making it to picking a character.
const path = require('path'), fs = require('fs'), os = require('os');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 }, acceptDownloads: true }), shots = process.argv[3], tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'cp-'));
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = [], ok = (n, c, more = '') => { out.push(c); if (!c || process.env.V) console.log(c ? 'ok  ' : 'FAIL', n, c ? '' : more); }, ev = (f, a) => page.evaluate(f, a), shot = async n => { if (shots) await page.screenshot({ path: path.join(shots, n + '.png') }); };
  const start = (name, more = {}) => ev(({ name, more }) => { hideStartBar(); C = blankFor('Paladin'); Object.assign(C, { name, level: 6, gambit: true }, more); C.pointBuy.Cha = 14; ensureLevels(); PREFS.mode = 'build'; PLAY.log = []; tab = 'soulkind'; render(); }, { name, more });
  const fill = (k, v, i) => page.fill(`.powform [data-pow="${k}"]${i == null ? '' : `[data-i="${i}"]`}`, String(v)), pick = (k, v, i) => page.selectOption(`.powform [data-pow="${k}"]${i == null ? '' : `[data-i="${i}"]`}`, v), act = a => page.click(`[data-powa="${a}"]`);
  await start('Vessa');
  const ac0 = await ev(() => R.ac.total), will0 = await ev(() => R.save.will.total);

  // ----- the form -----
  await act('new'); ok('the name has the focus', await ev(() => document.activeElement.dataset.pow === 'n'));
  await act('save'); ok('no name: it says so', /name first/.test(await page.textContent('#powMsg')));
  await page.keyboard.type('Ember Veil'); await fill('text', 'Fire bends around you.\nRitual of the Third Lantern.'); await fill('uses', 1); await pick('plus', 'Cha');
  await act('more'); await fill('v', 2, 0); await pick('t', 'ac', 0); await pick('type', 'luck', 0);
  await act('more'); await pick('t', 'resist:fire', 1); await fill('v', 10, 1); await shot('form'); await act('save');
  ok('saved with the character', await ev(() => C.powers.length === 1 && C.powers[0].uses === 1 && !('isNew' in C.powers[0]) && powerFx(C.powers[0]) === 'ac luck +2; resist:fire =10'), await ev(() => JSON.stringify(C.powers)));
  ok('AC follows', await ev(() => R.ac.total) === ac0 + 2); ok('uses: 1 + Charisma', await ev(() => resourcesOf(R).find(r => r.n === 'Ember Veil').v === 1 + R.mod.Cha && R.mod.Cha > 0));
  await act('new'); await fill('n', 'Second Dawn'); await fill('text', 'You get up again.'); await fill('cost', 1); await fill('uses', 2); await page.keyboard.press('Enter');
  await act('new'); await fill('n', 'War Trance'); await act('more'); await fill('v', 3, 0); await pick('t', 'will', 0); await fill('when', 'vs fear', 0); await act('more'); await fill('v', 2, 1); await pick('t', 'Str', 1); await page.check('.powform [data-pow="on"]'); await act('save');
  ok('three powers, listed', await page.locator('.powers .hbrow').count() === 3); await shot('tab');
  ok('a switched power counts nothing yet', await ev(() => R.save.will.total) === will0);
  // edit
  await page.click('.powers .hbrow:has-text("Ember Veil") [data-powa="edit"]'); ok('the form has the power', await page.inputValue('.powform [data-pow="n"]') === 'Ember Veil' && await page.inputValue('.powform [data-pow="t"][data-i="1"]') === 'resist:fire');
  await fill('v', 3, 0); await act('cancel'); ok('cancel changes nothing', await ev(() => R.ac.total) === ac0 + 2);
  await page.click('.powers .hbrow:has-text("Ember Veil") [data-powa="edit"]'); await fill('v', 3, 0); await act('save'); ok('a change counts', await ev(() => R.ac.total) === ac0 + 3 && await ev(() => C.powers.length) === 3);
  ok('no spend button on the SoulKind tab for it', await page.locator('.powers [data-hero]').count() === 0);

  // ----- sheet, Play -----
  await ev(() => setSheet(true)); const sheet = await page.textContent('#sheet');
  ok('on the sheet, once in full', ((await page.textContent('#sheet .spow')).match(/Ritual of the Third Lantern/g) || []).length === 1 && /Extra powers/.test(sheet)); await page.locator('#sheet :text("Extra powers")').first().scrollIntoViewIfNeeded(); await shot('sheet');
  const have = await ev(() => heroHeld());
  await page.click('#sheet .spow .huse:has-text("Second Dawn") [data-hero="use"]'); ok('used on the sheet: a hero point and one of today', await ev(() => [heroHeld(), C.used['cp:' + C.powers[1].id]].join()) === `${have - 1},1`);
  await ev(() => { heroSet(3); C.hero.round = 0; C.used['cp:' + C.powers[1].id] = 2; render(); }); await page.click('#sheet .spow .huse:has-text("Second Dawn") [data-hero="use"]'); ok('none left today: nothing is spent', await ev(() => heroHeld()) === 3);
  await ev(() => { setSheet(false); PREFS.mode = 'play'; render(); }); await shot('play'); const play = await page.textContent('#view');
  ok('all three in Play', ['Ember Veil', 'Second Dawn', 'War Trance'].every(n => play.includes(n)));
  await page.click('#view [data-powa="turn"]'); ok('switched on: Strength follows', await ev(() => PLAY_R.abil.Str.total - R.abil.Str.total) === 2 && await ev(() => condEffects(PLAY_R.E).some(c => /\+3 Will vs fear/.test(c.txt))));
  await page.click('#view [data-powa="turn"]'); ok('and off again', await ev(() => PLAY_R.abil.Str.total === R.abil.Str.total && !playState().buffs.length));
  ok('the buff search finds it', await ev(() => bfSearch('war tr')[0].n === 'War Trance'));
  await ev(() => { C.used['cp:' + C.powers[0].id] = 1; PREFS.mode = 'build'; render(); });

  // ----- exports, save and open -----
  const x = await ev(() => { const A = r20OfficialAttrs(R), names = s => Object.entries(A).filter(([k]) => new RegExp(`^repeating_${s}_.*(spellname|_name)$`).test(k)).map(([, v]) => v), like = names('spell-like'), ab = names('abilities'), rows = r20Expect().rows.filter(r => r.sec === 'spell-like');
    return { like, ab: ab.filter(n => /Ember|Dawn|Trance/.test(n)), used: rows.filter(r => /Ember/.test(r.n)).map(r => r.f.perday[0]), foundry: foundryActorDoc(R).items.filter(i => i.name === 'Ember Veil').map(i => JSON.stringify(i.system.uses || {})) }; });
  ok("in Roll20's Spell-Like list, once each", x.like.filter(n => /Ember Veil/.test(n)).length === 1 && x.like.filter(n => /Second Dawn/.test(n)).length === 1, JSON.stringify(x)); ok("among Roll20's abilities, once each", x.ab.length === 3, JSON.stringify(x.ab)); ok('the counter goes along', x.used[0] === '1', JSON.stringify(x.used));
  ok('one Foundry entry with its uses', x.foundry.length === 1 && /"(max|maxFormula|value)"/.test(x.foundry[0]), JSON.stringify(x.foundry)); const rt = await ev(() => { const was = JSON.stringify(C.powers), ac = R.ac.total; openCharJson(JSON.parse(exportText()), 'v.json'); return was === JSON.stringify(C.powers) && ac === R.ac.total; }); ok('saved and opened: the same', rt);
  ok('an older save opens without any', await ev(() => { const j = JSON.parse(exportText()); delete j.powers; j.rev = 40; const c = fromSaved(j); return Array.isArray(c.powers) && !c.powers.length; }));
  await ev(() => { tab = 'homebrew'; render(); }); ok('on the Homebrew tab too', await page.locator('.powers .hbrow').count() === 3); await shot('homebrew');
  await page.click('.powers .hbrow:has-text("War Trance") [data-powa="drop"]'); ok('removed', await ev(() => C.powers.length) === 2); await page.click('#bUndo'); ok('undo brings it back', await ev(() => C.powers.length) === 3);

  // ----- a file for the table: the open character, a saved one with homebrew of its own, a third -----
  await ev(() => { const pack = { schema: HB_SCHEMA, id: 'tb', pack: 'Table', entries: [{ id: 'boon-of-tides', type: 'boon', n: 'Boon of Tides', text: 'Wet.', effects: 'init +3' }] }; hbTakePack(pack, 'tb.json'); });
  await start('Brannoc'); const brannoc = await ev(() => { hbToggle('soul-fire', true); hbToggle('boon-of-tides', true); powerSave({ n: 'Ash Step', text: 'Move.', uses: 3 }); render(); return exportText(); }); fs.writeFileSync(path.join(tmp, 'Brannoc.json'), brannoc);
  await ev(j => openCharJson(JSON.parse(j), 'v'), await ev(() => { const c = blankFor('Bard'); c.name = 'Vessa'; c.powers = [{ id: 'one', n: 'Ember Veil', uses: 2 }]; return JSON.stringify(c); }));
  await ev(() => { C.gambit = true; tab = 'soulkind'; render(); }); await act('make'); await page.setInputFiles('[data-act-file="powersMake"]', path.join(tmp, 'Brannoc.json')); await page.waitForSelector('#rule :text("Brannoc")'); await shot('make');
  const [dl] = await Promise.all([page.waitForEvent('download'), act('write')]), file = path.join(tmp, dl.suggestedFilename()); await dl.saveAs(file); const j = JSON.parse(fs.readFileSync(file, 'utf8'));
  ok('both are in the file', j.characters.map(c => c.name).join() === 'Vessa,Brannoc' && j.characters[1].entries.length === 1 && Object.keys(j.characters[1].picks).length === 2, JSON.stringify(j).slice(0, 300));
  // a player on another computer
  await ev(() => { localStorage.removeItem(HB_LS); hbRefresh(); }); await start('Brannoc', { gambit: false }); await ev(() => { powerSave({ id: 'mine', n: 'My own', text: 'x' }); tab = 'homebrew'; render(); });
  const init = await ev(() => R.init.total); await page.setInputFiles('[data-act-file="powers"]', file); await page.waitForSelector('#rule [data-powa="take"]'); ok('their own character comes first', /^Brannoc/.test(await page.textContent('#rule [data-powa="take"]'))); await shot('pick');
  await act('take'); await shot('taken'); ok('powers, soul kind and boon are there, their own power stays', await ev(() => [C.powers.map(p => p.n).join(), C.gambit, soulHeld() && soulHeld().id, R.init.total].join('|')) === `My own,Ash Step|true|soul-fire|${init + 3}`, await ev(() => [C.powers.map(p => p.n).join(), C.gambit, soulHeld() && soulHeld().id, R.init.total].join('|')));
  await ev(() => { tab = 'homebrew'; render(); }); await page.setInputFiles('[data-act-file="powers"]', file); await page.waitForSelector('#rule [data-powa="take"]'); await act('take'); ok('loaded twice: nothing doubles', await ev(() => C.powers.length === 2 && HBP.entries.filter(e => e.id === 'boon-of-tides').length === 1));
  fs.writeFileSync(path.join(tmp, 'no.json'), '{"schema":"x"}'); await ev(() => { tab = 'homebrew'; render(); }); await page.setInputFiles('[data-act-file="powers"]', path.join(tmp, 'no.json')); await page.waitForSelector('#rule :text("Could not load")'); ok('another file: it says so', true);

  // ----- phone width, no Gambit -----
  await start('Pip', { gambit: false }); await page.setViewportSize({ width: 390, height: 800 }); await ev(() => { tab = 'homebrew'; render(); }); await act('new'); await act('more'); ok('fits a phone', await ev(() => document.documentElement.scrollWidth <= 391), await ev(() => document.documentElement.scrollWidth)); await shot('phone');
  ok('no page errors', !errors.length, errors.join('\n')); const bad = out.filter(c => !c).length; console.log(`${out.length - bad} of ${out.length} ok`); fs.rmSync(tmp, { recursive: true }); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message.slice(0, 600)); process.exit(1); });
