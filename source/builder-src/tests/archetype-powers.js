// Archetype powers that stand inside a longer entry (archetype_powers.py): performances, deeds, oath powers and the like are powers of their own.
// Every one has a level and its own text, comes at its level, and is cut the same way in the page as in the data; samples by hand
// from the books, with daily uses; lists the player picks from stay choices. Usage: node tests/archetype-powers.js <page> [screenshot dir]. Exits 1 on a failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }); const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  const out = await page.evaluate(() => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, arch) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.gear = []; C.archetypes = [arch]; ensureLevels(); useClass(cls); return R = calc(); };
    const powers = () => sheetFeatures().filter(f => !f.rep && f.arch).map(f => f.n), uses = name => (resourcesOf(R).find(r => r.n === name) || { v: 0 }).v;
    // every split power: a level, a text that starts with its name and holds no other power's heading, shown from its level on
    const split = D.archetypes.filter(a => a.split); want('archetypes with powers split off', split.length > 170, true); want('powers', split.reduce((t, a) => t + a.split.length, 0) > 480, true);
    for (const a of split) {
      const cls = Object.keys(D.classes).find(c => lc(c) === a.cls), level = Object.fromEntries(a.gives), spots = archSpots(a);
      for (const p of a.split) {
        const l = level[p], s = spots.find(x => x.n === p), text = s ? String(a.text).slice(s.at, s.end).trim() : ''; n++;
        if (!(l >= 1 && l <= 20)) { fails.push(`${a.n}, ${p}: no level`); continue; }
        if (!text.startsWith(p) || text.length < p.length + 30) fails.push(`${a.n}, ${p}: text "${text.slice(0, 60)}"`);
        const other = a.split.find(q => q !== p && text.split('\n').some(line => line.startsWith(q + ' (') || line.startsWith(q + ':'))); if (other) fails.push(`${a.n}, ${p}: its text holds ${other}`);
      }
      for (const l of new Set(a.split.flatMap(p => [level[p], level[p] - 1]).filter(Boolean))) { mk(cls, l, a.n); const now = powers().map(featKey), given = (a.gives || []).map(([x, k]) => k <= l && featKey(x));
        for (const p of a.split) { n++; if (level[p] <= l && !now.includes(featKey(p))) fails.push(`${a.n}, ${p}: missing at ${l}`); if (level[p] > l && now.includes(featKey(p)) && !given.includes(featKey(p))) fails.push(`${a.n}, ${p}: already there at ${l}`); } }
    }
    // by hand
    const has = (cls, l, arch, ...names) => { mk(cls, l, arch); return names.filter(x => powers().includes(x)).join(); };
    want('Celebrity 4', has('Bard', 4, 'Celebrity', 'Famous', 'Gather Crowd', 'Shining Star'), 'Famous'); want('Celebrity 8', has('Bard', 8, 'Celebrity', 'Famous', 'Gather Crowd', 'Shining Star'), 'Famous,Gather Crowd,Shining Star');
    want('its text is its own', archFeatureText('Celebrity', 'Gather Crowd').includes('Shining Star'), false);
    want('Bolt Ace 7', has('Gunslinger', 7, 'Bolt Ace', 'Sharp Shoot', 'Shooter’s Resolve', 'Distracting Shot', 'Vigilant Shooter'), 'Sharp Shoot,Shooter’s Resolve,Distracting Shot');
    want('Bladebound 9', has('Magus', 9, 'Bladebound', 'Energy Attunement', 'Teleport Blade', 'Transfer Arcana'), 'Energy Attunement,Teleport Blade'); want('no bare heading', has('Magus', 9, 'Bladebound', 'Black Blade Ability Descriptions'), '');
    want('Oath of Vengeance 11', has('Paladin', 11, 'Oath of Vengeance', 'Channel Wrath', 'Powerful Justice'), 'Channel Wrath,Powerful Justice'); want('an oath without its spells', /Oath Spells|Code of Conduct/.test(archFeatureText('Oath of Vengeance', 'Powerful Justice')), false);
    want('no colon in the book', has('Swashbuckler', 11, 'Noble Fencer', 'Unshakable Presence'), 'Unshakable Presence'); want('in the middle of a line', has('Oracle', 1, 'Elementalist Oracle', 'Elemental Linguist'), 'Elemental Linguist');
    want('next heading left out', /gains the following/.test(archFeatureText('Verdivant', 'Floatflower')), false);
    want('the class keeps its own text', (mk('Bard', 5, 'Celebrity'), featureOwnText(sheetFeatures().find(f => /^bardic performance/i.test(f.n)))).length > 400, true);
    // lists to pick from, effects of one power and a companion's powers are not the character's
    for (const [cls, arch, x] of [['Rogue', 'Swordmaster', 'Tiger Trance'], ['Vigilante', 'Warlock', 'Arcane Striker'], ['Hunter', 'Feykiller', 'Turtle'], ['Oracle', 'Dual-Cursed Oracle', 'Misfortune'], ['Alchemist', 'Promethean Alchemist', 'Improved Evasion'], ['Spiritualist', 'Geist Channeler', 'Malevolent Possession'], ['Vigilante', 'Wildsoul', 'Falconine'], ['Witch', 'Mirror Witch', 'Hit Points']])
      want(`${arch}: ${x} is no power of its own`, has(cls, 20, arch, x), '');
    // daily uses, by level
    for (const [cls, arch, x, at] of [['Paladin', 'Oath of Loyalty', 'Loyal Oath', { 1: 1, 4: 2, 7: 3, 19: 7 }], ['Oracle', 'Divine Numerologist', 'Calculate the Odds', { 1: 1, 7: 2, 15: 3 }], ['Witch', 'Tatterdemalion', 'Moth-Eaten', { 3: 0, 4: 4, 10: 10 }], ['Witch', 'Tatterdemalion', 'Unravel', { 15: 0, 16: 1, 20: 2 }],
      ['Cleric', 'Fiendish Vessel', 'Fiendish Divination', { 9: 1, 13: 3 }], ['Cleric', 'Fiendish Vessel', 'Extra Divination', { 13: 0 }], ['Cleric', 'Triadic Priest', 'Bonded Ritual', { 7: 0, 8: 1 }], ['Oracle', 'Possessed Oracle', 'Two Minds', { 6: 0, 7: 1 }], ['Oracle', 'Hermit', 'Fade from Memory', { 6: 0, 7: 7, 20: 20 }], ['Ranger', 'Witchguard', 'Defend Charge', { 3: 0, 4: 2, 7: 3 }], ['Bard', 'Watersinger', 'Lifewater', { 20: 0 }]])
      for (const l in at) { mk(cls, +l, arch); want(`${arch}: ${x} a day at ${l}`, uses(x), at[l]); }
    mk('Oracle', 9, 'Hermit'); want('Recluse’s Stride: no teleport before 10', uses('Recluse’s Stride'), 0); mk('Oracle', 10, 'Hermit'); want('... from 10 on', uses('Recluse’s Stride'), 3 + R.mod.Cha);
    // where they show: class table, sheet, level-up line, the archetype's own lines, exports
    mk('Bard', 8, 'Celebrity'); tab = 'class'; render(); want('Class tab', /Gather Crowd[\s\S]*Shining Star/.test(document.querySelector('#view').innerText), true); want('sheet', /Gather Crowd/.test(sheetSpecial(R)) && /Shining Star/.test(sheetSpecial(R)), true);
    return { fails, n };
  });
  if (process.argv[3]) { await page.evaluate(() => { C = blankFor('Bard'); C.level = 9; C.archetypes = ['Celebrity']; ensureLevels(); useClass('Bard'); R = calc(); tab = 'class'; render(); }); await page.waitForTimeout(300); await page.screenshot({ path: path.join(process.argv[3], 'class-tab.png') });
    await page.setContent(await page.evaluate(() => `<style>${[...document.styleSheets].flatMap(s => [...s.cssRules]).map(r => r.cssText).join('')}</style><div id="sheet" style="display:block;padding:20px;max-width:900px;background:#fff">${sheetSpecial(R)}</div>`)); await page.screenshot({ path: path.join(process.argv[3], 'sheet.png'), fullPage: true }); }
  errors.forEach(e => out.fails.push('page error ' + e)); out.fails.forEach(f => console.log('FAIL ' + f)); console.log(`${out.n - out.fails.length} of ${out.n} checks passed`);
  await browser.close(); process.exit(out.fails.length ? 1 : 0);
})();
