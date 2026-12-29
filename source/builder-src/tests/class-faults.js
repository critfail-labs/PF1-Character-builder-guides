// Class and archetype abilities found missing or miscounted while the builder's characters were played on a virtual table:
// daily uses, bonuses, attack rows, companions' lines, and choices that must survive saving.
// Usage: node class-faults.js "<page.html>"
const path = require('path');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }), page = await browser.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C);
  const { n, bad } = await page.evaluate(() => {
    let n = 0; const bad = [], is = (what, got, want) => { n++; const [g, w] = [got, want].map(x => JSON.stringify(x)); if (g !== w) bad.push(`${what}: ${g}, expected ${w}`); };
    const SCORES = { Str: 16, Dex: 16, Con: 16, Int: 16, Wis: 16, Cha: 16 }, levels = (...l) => l.flatMap(([cls, k]) => Array(k).fill(cls));
    const mk = (l, more = {}) => { C = blankFor(l[0]); Object.assign(C, { level: l.length, classLevels: l, eitr: false, gear: [], traits: [], archetypes: [], pointBuy: { ...SCORES } }, more); Object.assign(C.race, { mode: 'standard', std: 'Human', alts: [] }); ensureLevels(); C.increases = {}; R = calc(); };
    const again = change => { Object.assign(C, change); R = calc(); }, reload = () => { C = fromSaved(JSON.parse(JSON.stringify(C))); R = calc(); };
    const uses = name => (resourcesOf(R).find(r => lc(r.n) === lc(name)) || {}).v, says = re => condEffects(R.E).map(x => x.txt).filter(t => re.test(t));
    const arms = (...l) => l.map(weapon => ({ weapon, hand: 'one', abil: '', dmgAbil: '' })), rows = () => R.attacks.map(a => `${a.label} ${a.its[0]} ${a.dmg}`);

    // daily uses
    is('shadow call at 4, 6, 8, 9, 10', [4, 6, 8, 9, 10].map(k => { mk(levels(['Rogue', 5], ['Shadowdancer', k])); return uses('Shadow call'); }), [1, 2, 3, 3, 4]);
    mk(levels(['Druid', 5], ['Green Faith Acolyte', 7])); is('wild link: more uses and a higher level for wild shape', [uses('Wild shape'), wildSource().uses], [3, 3]);
    mk(levels(['Ranger', 7], ['Green Faith Acolyte', 7])); is('no wild shape before three levels of the link', wildSource(), null); mk(levels(['Ranger', 7], ['Green Faith Acolyte', 10])); is('wild shape from the link alone', uses('Wild shape'), 2);
    mk(levels(['Paladin', 5], ['Sacred Sentinel', 7]), { choices: { Paladin: { bond: { 5: 'Weapon' } } } }); is('renewed bonds: smite evil and divine bond', [uses('Smite evil'), uses('Divine bond')], [3, 2]);
    mk(levels(['Cavalier', 5], ['Sacred Sentinel', 7])); is('renewed bonds: challenge', uses('Challenge'), 3); mk(levels(['Warpriest', 5], ['Sacred Sentinel', 7])); is('renewed bonds: blessings', uses('Blessings'), 7);
    const both = v => { mk(levels(['Paladin', 5], ['Cavalier', 4], ['Sacred Sentinel', 7]), { choices: { 'Sacred Sentinel': { renewed: { 2: v } } } }); return [uses('Smite evil'), uses('Challenge')]; };
    is('renewed bonds go to one class', [both('Cavalier'), both('Paladin')], [[2, 3], [3, 2]]);
    mk(levels(['Sorcerer', 20]), { archetypes: ['Crossblooded'], bloodline: 'Draconic Bloodline', choices: { Sorcerer: { second: { 1: 'Elemental Bloodline' }, power: { 1: 'Claws (Draconic)', 3: 'Dragon Resistances (Draconic)', 9: 'Elemental Blast (Elemental)' } } } });
    is('crossblooded: only the powers picked', resourcesOf(R).map(r => r.n), ['Claws', 'Elemental Blast']);

    // armor class
    const armored = item => { mk(levels(['Psychic', 7], ['Esoteric Knight', 5]), { gear: [{ item, qty: 1, effects: gearEffectGuess(item) }] }); const was = R.ac.total; again({ choices: { 'Esoteric Knight': { psychic: { 2: 'Eldritch Armor' } } } }); return R.ac.total - was; };
    is('eldritch armor raises plain, +1 and +5 armor by', ['Breastplate', '+1 breastplate', '+5 breastplate'].map(armored), [4, 3, 0]);
    mk(levels(['Brawler', 10]), { archetypes: ['Strong-Side Boxer'] }); const free = R.ac.total; again({ attacks: [{ weapon: 'Greatsword', hand: 'two' }] }); is('shield-hand: +3 while the off hand is free', [free - R.ac.total, says(/off hand/).length], [3, 1]);
    mk(levels(['Magus', 14]), { archetypes: ['Staff Magus'], attacks: [{ weapon: '+2 quarterstaff', hand: 'two' }] }); const staff = R.ac.total; again({ attacks: [...arms('Dagger'), ...C.attacks] }); is('quarterstaff defense: +5 with a +2 staff', [staff - R.ac.total, says(/quarterstaff/).length], [5, 1]);

    // attack rows
    const vig = more => { mk(levels(['Vigilante', 10]), { pointBuy: { ...SCORES, Str: 12, Dex: 18 }, choices: { Vigilante: { vig: { 2: 'Lethal Grace', ...more } } }, attacks: arms('Rapier', 'Unarmed strike', 'Longbow', 'Agile rapier') }); return rows(); };
    is('lethal grace: half the level with finesse, not at range or with Dexterity to damage', vig({}), ['Rapier 11 1d6 +6', 'Unarmed strike 11 1d3 +6', 'Longbow 11 1d8', 'Agile rapier 11 1d6 +4']); is('fist of the avenger', vig({ 4: 'Fist of the Avenger' })[1], 'Unarmed strike 11 1d3 +11');
    for (const cls of ['Barbarian', 'Barbarian (Unchained)']) { mk(levels([cls, 12]), { pointBuy: { ...SCORES, Str: 20 }, attacks: arms('Javelin', 'Longbow') }); const was = R.attacks.map(a => a.its[0]); again({ choices: { [cls]: { rage: { 2: 'Savage Hurl' } } } }); is(`${cls}: savage hurl on thrown weapons only`, R.attacks.map((a, i) => a.its[0] - was[i]), [2, 0]); }
    mk(levels(['Slayer', 15]), { archetypes: ['Butterfly Blade'], attacks: arms('Butterfly sword') }); is("butterfly's kiss", [rows()[0], uses("Butterfly’s Kiss")], ['Butterfly sword 21 2d6 +3', 2]);
    is('deadly rhythm at 3, 7, 11, 15, 19', [3, 7, 11, 15, 19].map(k => { mk(levels(['Skald', k]), { archetypes: ['Hidden Orc Hold War Drummer'], attacks: arms('Greatclub', 'Longsword') }); return R.attacks.map(a => (a.dmgParts.find(p => /deadly rhythm/.test(p.src)) || { v: 0 }).v).join(); }), ['1,0', '2,0', '3,0', '4,0', '5,0']);

    // choices: offered, counted, saved
    const picked = (what, cls, k, id, picks, more, count, want) => { mk(levels([cls, k]), { ...more, choices: { [cls]: { ...(more.choices || {})[cls], [id]: picks } } }); is(`${what}: offered at`, choiceSlots(cls, k).filter(s => s.sp.id === id).map(s => +s.key), Object.keys(picks).map(Number));
      is(`${what}: on the lists`, choiceSlots(cls, k).filter(s => s.sp.id === id).map(s => choiceOptions(s).some(o => o.n === picks[s.key])), Object.keys(picks).map(() => true)); is(what, count(), want); reload(); is(`${what}: saved`, [C.choices[cls][id], count()], [picks, want]); };
    picked('maneuver mastery', 'Magus', 16, 'mastered', { 3: 'Trip', 6: 'Grapple' }, { choices: { Magus: { arcana: { 3: 'Maneuver Mastery', 6: 'Maneuver Mastery' } } } }, () => says(/CMB/), ['+4 CMB when using trip', '+4 CMB when using grapple']);
    for (const cls of ['Barbarian', 'Barbarian (Unchained)']) picked(`${cls}: pit fighter`, cls, 6, 'pit', { 3: 'Grapple (CMB)', 6: 'Grapple (CMD)' }, { archetypes: ['Brutal Pugilist'] }, () => says(/CM[BD]/), ['+2 CMB when using grapple', '+2 CMD vs grapple']);
    picked('metakinetic master', 'Kineticist', 20, 'metakinetic', { 19: 'Empower' }, {}, () => choicePicks().filter(p => /Metakinetic/.test(p.label)).map(p => p.n), ['Empower']);
    mk(levels(['Psychic', 20])); const will = R.save.will.total; picked('remade self', 'Psychic', 20, 'remade', { 20: 'Heroism' }, {}, () => R.save.will.total - will, 2);

    // mounts
    const lines = () => R.comp.G.lines.map(l => l.join(' ')).join('\n'), bite = () => R.comp.attacks[0].atk, steed = (k, arch) => { mk(levels(['Legendary Samurai', k]), { archetypes: arch ? ['Steed Lord'] : [], comp: { kind: 'Horse' } }); return R.comp ? bite() : NaN; };
    is('noble steed grows', steed(17, true) > steed(7, true) && steed(7, true) > steed(3, true), true); steed(17, true); is('measured gait and rider’s bond', [/Measured gait/.test(lines()), /Rider's bond/.test(lines())], [true, true]);
    mk(levels(['Fighter', 5], ['Asavir', 10]), { comp: { kind: 'Horse' } }); is('the five blessings', ['Shaitan', 'Djinni', 'Marid', 'Efreeti', 'Janni'].filter(x => !lines().includes(`${x}'s blessing`)), []);
    return { n, bad };
  });
  const all = [...bad, ...errors]; all.forEach(x => console.log('FAIL', x)); console.log(`class faults: ${n - bad.length} of ${n} checks right`);
  await browser.close(); process.exit(all.length ? 1 : 0);
})();
