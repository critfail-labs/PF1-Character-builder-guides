// Every feat has stars (26-feat-ranks.js): the class guide's first, then the ranking's for the class, then the overall ones.
// Usage: node feat-ranks.js "<page.html>" [screenshot prefix]
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage({ viewport: { width: 1400, height: 1000 } }), shot = process.argv[3];
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } }, errors = []; page.on('pageerror', e => { if (!/has not been read yet/.test(e)) errors.push(String(e)); });
  const url = 'file://' + path.resolve(process.argv[2]), open = async to => { await page.goto(to); await page.waitForFunction(() => typeof C !== 'undefined' && C && !STARTING && document.querySelector('#tabs button')); };
  const ev = (f, a) => page.evaluate(f, a); await open(url);
  ok('the start reads none of it', await ev(() => !FR.feats));
  const make = (cls, more = {}) => ev(([cls, more]) => { C = Object.assign(blankFor(cls), { level: 9 }, more); PREFS.plain = false; ensureLevels(); PREFS.gemFeats = false; tab = 'feats'; render(); }, [cls, more]);
  await make('Fighter');
  let r = await ev(() => { const none = featPool().filter(f => !rating('feat', f.n)).map(f => f.n), guide = Object.keys(G.ratings).filter(k => k.startsWith('feat:')).length; return { none, guide, rated: featPool().length, sum: FR.feats.names.length, mythic: FR.mythic.names.length }; });
  ok('no feat without stars', !r.none.length && r.rated > 3000, r); ok('all in the ranking', r.sum > 3400 && r.mythic > 150, r);
  r = await ev(() => { const g = guideRating('feat', 'Power Attack'), a = rating('feat', 'Power Attack'), only = FR.feats.names.find(n => !guideRating('feat', n) && findFeat(n) && +FR.feats.cls.Fighter[FR.feats.at.get(lc(n))] > 0), i = FR.feats.at.get(lc(only)), o = rating('feat', only); return { guide: g.rating === a.rating && !!a.g && !a.place, only, stars: o.rating === +FR.feats.cls.Fighter[i], place: o.place === i + 1, title: sq(o) }; });
  ok('the class guide goes first', r.guide, r); ok('then the stars for the class', r.stars && r.place, r); ok('the stars say where they come from', /for fighter, number [\d,]+ of 3,\d+ feats overall/.test(r.title), r);
  ok('a feat with its choice in brackets', await ev(() => rating('feat', 'Skill Focus (Stealth)')?.rating > 0)); ok('a feat nobody knows has none', await ev(() => rating('feat', 'My own feat') === null));
  r = await ev(() => { const rows = featOptions(openFeatSlots()[0], '').rows.map(x => x.n), x = rows.map(n => rankInfo('feat', n)); return { rows: rows.slice(0, 8), falls: x.every((a, i) => !i || a.score >= x[i - 1].score), same: x.every((a, i) => !i || a.r.rating !== x[i - 1].r.rating || featPlace(rows[i])[1] > featPlace(rows[i - 1])[1]) }; });
  ok('best first, equals by place', r.falls && r.same, r);
  ok('a feat out of reach has one star and says so', await ev(() => { const r = rating('feat', 'Quicken Spell'); return r.rating === 1 && /can't normally/.test(r.note); }));
  await page.fill('#fbq', 'aoo'); await ev(() => { FB.mode = 'all'; FB.q = 'aoo'; render(); }); ok('the search finds keywords', await ev(() => document.querySelectorAll('#fbList tr').length > 5)); if (shot) await page.screenshot({ path: shot + '.png' }); await ev(() => { FB.q = ''; FB.mode = 'top'; render(); });
  await make('Wizard'); ok('another class, other stars', await ev(() => rating('feat', 'Quicken Spell').rating >= 4));
  await make('Fighter', { gestalt: true, cls2: 'Wizard' }); ok('gestalt: the better class counts', await ev(() => rating('feat', 'Quicken Spell').rating >= 4));
  await make('Commoner'); ok('an NPC class gets the overall stars', await ev(() => { const o = rating('feat', 'Toughness'); return o.rating === o.overall; }));
  await make('Fighter', { eitr: true }); r = await ev(() => ({ none: featPool().filter(f => !rating('feat', f.n)).map(f => f.n), only: rating('feat', 'Deft Maneuvers') })); ok('The Elephant in the Room: its own feats have stars', r.only && r.only.rating > 0 && r.none.length < 8, r);
  await make('Fighter', { mythic: { on: true, path: 'Champion', tier: 3 } }); await ev(() => { tab = 'mythic'; render(); });
  r = await ev(() => [...document.querySelectorAll('#myfeats option')].map(o => o.textContent.replace(/☆/g, '').length)); ok('mythic feats best first', r.length > 150 && r[0] === 5 && r.every((s, i) => !i || s <= r[i - 1]), r.slice(0, 10));
  ok('a companion keeps the guides\' stars', await ev(() => PICK.feat(() => { }).opts.filter(o => /^★/.test(o.label)).length < 1000));
  await make('Fighter'); r = await ev(() => { PREFS.plain = true; render(); const none = !rating('feat', 'Toughness') && !rating('feat', 'Power Attack') && !document.querySelector('#view .stars'); PREFS.plain = false; render(); return none; }); ok('plain mode has no stars', r);
  ok('nothing of it is kept for the next start', await ev(() => { keepStep(); return !('FEAT_RANKS' in KEPT.now) && !('FEAT_WORDS' in KEPT.now); }));
  await ev(() => save()); await open(url + '#feats'); await page.reload(); await page.waitForFunction(() => typeof C !== 'undefined' && C && !STARTING && document.readyState === 'complete'); await page.waitForTimeout(300);
  ok('a page that starts on the Feats tab', await ev(() => tab === 'feats' && document.querySelectorAll('#fbList .stars').length > 5)); r = await ev(() => { const t = performance.now(); for (let i = 0; i < 5; i++) fbRows(); return (performance.now() - t) / 5; }); ok('quick', r < 250, r);
  ok('no page errors', !errors.length, errors); console.log(`feat-ranks: ${n - bad} of ${n} checks pass; the list takes ${Math.round(r)} ms`); await browser.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('FAIL', e.message); process.exit(1); });
