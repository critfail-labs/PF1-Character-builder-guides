// Faults the build guide writers found (v0.48): entry into prestige classes, ranks and feats that stay the same while the
// character gains levels, uses a day, archetype rules, headbands, eidolon points, school powers.
// Usage: node build-faults.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 } });
  let n = 0, bad = 0; const ok = (what, pass, got = '') => { n++; if (!pass) { bad++; console.log('FAIL', what, JSON.stringify(got)); } };
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  /** Makes a build with Quick build, a listed one or one that is on no list any more ("plan" or "plan|class"); more: an expression on the made character. */
  const make = (name, level, more = '0') => page.evaluate(([name, level, more]) => {
    const off = { off: WORKSHOP.map(w => ({ from: 'workshop', n: w.n, cls: w.cls })).concat(D.guide_list.flatMap(g => (g.build_paths || []).map(p => ({ from: g.guide, n: p.name, cls: (g.classes || [])[0] })))) };
    for (const lists of [PLAY_STYLE_BUILDS, CLASS_BUILDS, off]) for (const [key, list] of Object.entries(lists)) for (const x of list) {
      const from = x.from || x[0], m = x.n ? x : x[4] || {}, [want, cls] = name.split('|'); if ((x.n || x[1]) !== want || cls && (x.cls || key) !== cls) continue;
      const s = styleSource(from, want), g = fullGuide(s.g), bp = from === 'workshop' ? s.bp : g.build_paths.find(q => q.name === want), style = PLAY_STYLES.find(z => z.id === key) || {}, show = showRule; showRule = () => {};
      C = Object.assign(blankFor('Bard'), { gambit: true, eitr: true, level }); qbBuildPlan(g, bp, PLAN_RACE + (m.race ?? s.race ?? style.race ?? '')); showRule = show; R = calc();
      return { bad: openItems(R).filter(o => o.bad && !/^Gambit: Summoner/.test(o.title)).map(o => o.title), feats: featSlots().filter(f => !f.fixed).map(f => ({ lvl: f.lvl, n: lc((f.bonus != null ? C.bonusFeats[f.bonus].n : C.feats[f.key]) || '') })),
        ranks: { ...C.skills }, gear: C.gear.map(g => g.item), more: eval(more) };
    } return null; }, [name, level, more]);
  const feat = (b, re) => (b.feats.find(f => re.test(f.n)) || { lvl: 99 }).lvl;

  // prestige classes: the ranks and feats their entry asks for
  for (const name of ['Hellbound priest', 'Velvet spy', 'Warlord captain']) for (const level of [8, 12]) { const b = await make(name, level); ok(`${name} ${level}: may enter its prestige class`, b && !b.bad.length, b && b.bad); }
  ok('Hellbound priest has Fiendish Obedience before it enters', feat(await make('Hellbound priest', 8), /fiendish obedience/) < 8);

  // the same character at 5th and at 20th level: no feat of an early slot changes, no rank is lost
  for (const name of ['The Headsman', 'The Night Falcon', 'The Off Switch', 'The Trip Hunter', 'The Spelleater', 'The Floor Artillery', 'Velvet spy']) {
    const all = []; for (const level of [5, 8, 12, 20]) all.push(await make(name, level)); const last = all[3], has = f => last.feats.some(x => x.n === f.n);
    for (const [i, b] of all.slice(0, 3).entries()) { const gone = b.feats.filter(f => f.n && !has(f)).map(f => f.n), less = Object.keys(b.ranks).filter(k => b.ranks[k] > last.ranks[k]);
      ok(`${name}: the feats of level ${[5, 8, 12][i]} are still there at 20`, !gone.length, gone); ok(`${name}: the ranks of level ${[5, 8, 12][i]} are still there at 20`, !less.length, less); } }

  // a feat comes after the one it builds on
  const meta = await make('The Arcane Metamagician', 20); ok('Spell Focus (conjuration) before its Greater one', feat(meta, /^spell focus \(conj/) < feat(meta, /^greater spell focus \(conj/), meta.feats);
  const head = await make('The Headsman', 12); ok('Dazzling Display before Shatter Defenses', feat(head, /dazzling/) < feat(head, /shatter/) && feat(head, /shatter/) < 99, head.feats);
  // a bonus feat slot with a short list isn't left empty while a feat of that list sits in a free slot
  const eater = await make('The Spelleater', 20); ok('no empty feat slot', eater.feats.every(f => f.n), eater.feats);

  // uses a day and numbers
  const rage = (await make('The Mad Dog', 12, "resourcesOf(R).find(x => x.n === 'Rage').v")).more; ok('Mad Dog: rage counts three levels lower', rage === 23, rage);
  const captain = await make('Warlord captain', 12); ok('the headband of 8th level is still there at 12th', captain.gear.some(g => /Alluring Charisma|Mental Prowess/.test(g)), captain.gear);
  const seer = async level => (await make('As I Predicted', level, "grantedPowers().flatMap(g => g.powers.map(p => p.n))")).more;
  ok('In Accordance with the Prophecy comes at 8th', !(await seer(5)).includes('In Accordance with the Prophecy') && (await seer(8)).includes('In Accordance with the Prophecy'));
  // a haramaki takes a suit's place only where it raises the AC
  const suit = await make('The Beastmorph', 16, "(() => { const now = R.ac.total, g = C.gear.find(x => x.made && x.made.mode === 'armor' && !x.forComp), other = Object.assign({}, g.made, { base: /haramaki/i.test(g.item) ? 'Chain shirt' : 'Haramaki', mat: /haramaki/i.test(g.item) ? 'Mithral' : '' }), Q = armsQuote(other); Object.assign(g, { item: Q.name, effects: Q.effects || '', made: Object.assign(other, { full: Q.mundane }) }); R = calc(); return [now, R.ac.total, Q.name]; })()");
  ok('the better suit is worn at 16', suit.more[0] >= suit.more[1] - 1, suit.more);
  // eidolon: a point for each Extra Evolution, the protean's own grab, nothing left over
  const pet = await make('The Protean Grappler, reworked', 8, "(c => ({ pool: evoPool(c, 8), base: EVO[petLike(c)].pool[7], spent: evoSpent(c), feats: chosenFeats().filter(f => /^Extra Evolution/.test(f.n)).length, grab: petEvos(c, 8, petForm(c)).filter(e => e.k === 'grab').map(e => e.c) }))('Summoner (Unchained)')");
  ok('each Extra Evolution gives one point', pet.more.feats === 2 && pet.more.pool === pet.more.base + 2, pet.more); ok('all evolution points are spent', pet.more.spent === pet.more.pool, pet.more); ok('a protean grabs with its bite', pet.more.grab.includes('bite'), pet.more);

  // skills a build lives on stay full: a lancer's Ride, a fearmonger's Intimidate, what the plan names under sk, and nothing given up for a feat of 20th level
  for (const [name, skill] of [['Mind the Doorframe', 'Ride'], ['The Mounted Knight', 'Ride'], ['The Cellar Chapel', 'Intimidate'], ['The Lucky Sermon', 'Perform (oratory)'], ['Paid in Advance', 'Stealth'], ['The Door in the Map', 'Stealth']])
    for (const level of [5, 12]) { const b = await make(name, level); ok(`${name} ${level}: ${skill} is full`, b && +b.ranks[skill] === level, b && b.ranks); }
  // picks the rules allow: a slayer's second style feat at 6th, one domain for a divine scourge, a mixologist without mutagen
  const fencer = await make('The Fencer|Slayer', 5); ok('a slayer has one style feat at 5th', fencer.feats.filter(f => /disengaging feint|greater feint/.test(f.n)).length === 1, fencer.feats);
  const lancer = await make('The Mounted Lancer (Order of the Lion)', 12); ok('the lancer has a magic lance', lancer.gear.some(g => /^\+\d.* lance/i.test(g)), lancer.gear);
  const mixer = await make('The Mixologist', 12, 'JSON.stringify(C.choices)'); ok('no mutagen for a mixologist', !/mutagen/i.test(mixer.more), mixer.more);

  ok('no page errors', !errors.length, errors);
  console.log(`build-faults: ${n - bad}/${n}`); await browser.close(); process.exit(bad ? 1 : 0);
})();
