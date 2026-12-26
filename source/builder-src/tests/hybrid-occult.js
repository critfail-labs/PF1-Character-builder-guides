// The smaller bonuses of hybrid, occult, shifter and vigilante archetypes (39-hybrid-occult.js, v0.43): numbers from the archetypes'
// text at the levels they grow; the feature each row names is in that text; and no archetype of any class has an effect the
// effects language can't read (such a bonus is lost without a word).
// Usage: node tests/hybrid-occult.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const open = async () => { const page = await browser.newPage(); page.on('pageerror', e => errors.push(String(e))); await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button')); return page; };
  const errors = [], pages = await Promise.all([open(), open(), open()]);
  const numbers = () => {
    const fails = []; let n = 0; const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, arch, level, picks) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.eitr = false; C.gear = []; Object.assign(C.pointBuy, { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 14, Cha: 16 }); Object.assign(C.race, { mode: 'standard', std: 'Dwarf' });
      C.archetypes = [arch]; if (picks) C.choices = { [cls]: picks }; ensureLevels(); C.increases = {}; R = calc(); };
    const state = name => (classStates().find(s => s.n === name) || {}).t;
    const plain = (t, src) => R.E.filter(e => e.t === t && e.src.startsWith(src)).reduce((s, e) => s + (e.v != null ? e.v : e.set), 0);
    const at = (cls, arch, levels, f) => levels.map(l => { mk(cls, arch, l); return f(); }).join();
    const cond = re => () => (condEffects(R.E).map(x => x.txt).find(x => re.test(x)) || '').split(' ')[0];
    // always on
    want('questioner', at('Investigator', 'Questioner', [1, 2, 5, 17, 20], () => plain('skill:Knowledge', 'Questioner')), '0,1,2,6,6'); want('storyteller', at('Medium', 'Storyteller', [1, 4, 20], () => plain('skill:Knowledge', 'Storyteller')), '1,2,6');
    want('uda hidden name 93 adds Charisma', at('Medium', 'Uda Hidden Name 93', [1, 2], () => plain('skill:Knowledge', 'Uda')), '0,2'); want('jinyiwei', at('Investigator', 'Jinyiwei', [1, 8], () => plain('skill:Sense Motive', 'Jinyiwei')), '1,4');
    want('scavenger', at('Investigator', 'Scavenger', [7], () => plain('skill:Craft (clockwork)', 'Scavenger') + ' ' + /alchemical items/.test(condEffects(R.E).map(x => x.txt).join())), '7 false'); want('courser speed', at('Swashbuckler', 'Courser', [1, 4], () => plain('speed', 'Courser')), '5,10');
    want('forgepriest', at('Warpriest', 'Forgepriest', [5, 6, 13], () => plain('resist:fire', 'Forgepriest')), '0,5,10'); want('flood flourisher', at('Hunter', 'Flood Flourisher', [5, 18], () => plain('speed:swim', 'Flood')), '20,40');
    // only sometimes
    want('investigator alchemy', at('Investigator', 'Profiler', [6], cond(/Craft \(alchemy\) when making/)), '+6'); want('roof runner', at('Hunter', 'Roof Runner', [2, 11], cond(/Acrobatics when jumping/)), '+1,+5');
    want('portal seeker', at('Investigator', 'Portal Seeker', [2, 5, 20], cond(/teleported/)), '+2,+3,+8'); want('profiler', at('Investigator', 'Profiler', [2, 5, 8, 20], cond(/vs divination/)), '+1,+2,+3,+3'); want('celestial insight', at('Investigator', 'Jinyiwei', [3, 6, 18], cond(/enchantment and illusion/)), '+1,+2,+6');
    want('fluent speaker', at('Investigator', 'Hidden Law Monitor Arbiter', [3, 18], cond(/Diplomacy among/)), '+1,+6'); want('cryptid scholar', at('Investigator', 'Cryptid Scholar', [2], cond(/Knowledge when identifying/)), '+3'); want('augur', at('Skald', 'Augur', [2], cond(/Knowledge when identifying/)), '+2');
    want('deadly rhythm', at('Skald', 'Hidden Orc Hold War Drummer', [3, 7, 11, 19], cond(/greatclub/)), '+1,+2,+3,+5'); want('back of the crowd', at('Skald', 'Urban Skald', [3, 9, 15], cond(/AC when beside/)), '+1,+2,+3'); want('esoteric rites', at('Shaman', 'True Silvered Throne', [8, 20], cond(/occult ritual/)), '+1,+4');
    want('trap sense', at('Occultist', 'Occult Historian', [3, 18], cond(/Reflex vs traps/)), '+1,+6'); want('riding siphon', at('Kineticist', 'Hidden Ash Plains Adept', [1, 4, 20], cond(/riding/)), '+1,+2,+6'); want('ki pool', at('Kineticist', 'Psammokinetic', [3, 9], cond(/ki point/)), '+2,+4');
    // while a switch is on
    const st = (cls, arch, level, name, exp, picks) => { mk(cls, arch, level, picks); want(`${arch} ${level}: ${name}`, state(name), exp); };
    st('Brawler', 'Turfer', 3, 'On your turf', '+2 initiative, +1 CMB, +1 CMD'); st('Brawler', 'Turfer', 10, 'On your turf', '+2 initiative, +1 CMB, +1 CMD, +20 speed'); st('Brawler', 'Hidden Viking Beast-Wrestler', 7, 'Against your best-known beasts', '+4 CMB, +4 CMD, +2 AC');
    st('Hunter', 'Chameleon Adept', 2, 'Near your companion', '+2 Diplomacy, +2 Intimidate'); st('Hunter', 'Chameleon Adept', 17, 'Near your companion', '+6 Diplomacy, +6 Intimidate'); st('Hunter', 'Treestrider', 7, 'Brachiation', 'climb speed 10 ft.'); st('Hunter', 'Treestrider', 8, 'Brachiation', 'climb speed 20 ft.');
    st('Hunter', 'Uprooter Scout', 11, 'In your terrain: the Abyss', '+4 initiative, +4 Knowledge (geography), +4 Perception, +4 Stealth, +4 Survival'); st('Investigator', 'Hallucinist', 3, 'Hallucinogen', '+4 Perception, -2 Dex, low-light vision'); st('Investigator', 'Hallucinist', 15, 'Hallucinogen', '+10 Perception, -2 Dex, low-light vision, see invisibility, darkvision +30 ft., blindsense 60 ft.');
    st('Skald', 'Court Poet', 8, 'Insightful contemplation', '+4 Int, +4 Cha, +3 Will, -1 AC'); st('Skald', 'Twilight Speaker', 6, 'Inspired devotion', '+2 attack, +2 saves'); st('Skald', 'Bold Schemer', 8, 'In the place you studied', ['Bluff', 'Disable Device', 'Disguise', 'Sleight of Hand', 'Stealth'].map(s => '+4 ' + s).join(', '));
    mk('Skald', 'Court Poet', 5); want('no inspired rage for a court poet', state('Rage'), undefined); mk('Skald', 'Twilight Speaker', 5); want('nor for a twilight speaker', state('Rage'), undefined);
    st('Slayer', 'Avalancher', 10, 'Falling strike', '+3 attack, +3 damage, +3 Stealth'); st('Kineticist', 'Blighted Defiler', 11, 'Stolen strength: Con', '+4 Str, +2 Con, +2 Dex'); st('Kineticist', 'Blighted Defiler', 6, 'Stolen strength: Dex', '+2 Str, +2 Dex'); st('Shaman', 'Crystal Tender', 12, 'Reciprocal resonance', 'DR 3/adamantine');
    st('Occultist', 'Psychodermist', 10, 'Residual hatred (most focus)', '+4 attack, +4 damage, ' + ['Bluff', 'Knowledge', 'Perception', 'Sense Motive', 'Survival'].map(s => '+4 ' + s).join(', ')); st('Spiritualist', 'Onmyoji', 6, 'Phantom in your mind', '+3 saves vs the magic of fey, outsiders and incorporeal undead');
    mk('Medium', 'Medium of the Master', 8, { spirit: { 1: 'Champion' } }); want('shared prowess', plain('ac', 'Medium of the Master'), 3);
    mk('Warpriest', 'Fist of the Hidden Five-Claw Order', 20); const bab = R.bab; TABLE = { cond: [], opts: [ASPECT_OF_LAW], neg: 0 }; want('aspect of law', `${bab} ${calc().bab}`, '15 20'); TABLE = null;
    // picked forms and mutations
    const form = (l, list, name, exp) => st('Shifter', 'Adaptive Shifter', l, name, exp, { form: Object.fromEntries(list.map((f, i) => [i ? 2 * i : 1, f])) });
    form(1, ['Adaptive Defense'], 'Adaptive Defense: Will', '+3 Will'); form(8, ['Durable Form'], 'Durable Form', 'DR 5/adamantine'); form(12, ['Durable Form'], 'Durable Form', 'DR 7/adamantine'); form(6, ['Sky Hunter Form'], 'Sky Hunter Form', 'fly speed 20 ft.'); form(6, ['Sky Hunter Form', 'Sky Hunter Form'], 'Sky Hunter Form', 'fly speed 40 ft.');
    form(6, ['Resistant Form'], 'Resistant Form', 'resist one energy 8'); form(6, ['Resistant Form', 'Resistant Form'], 'Resistant Form', 'resist one energy 16'); form(4, ['Sprinting Form'], 'Sprinting Form', '+20 speed'); mk('Shifter', 'Adaptive Shifter', 4, { form: { 1: 'Climbing Form' } }); want('a form is no part of the plain numbers', plain('speed:climb', 'Shifter'), 0);
    st('Psychic', 'Mutation Mind', 11, 'Physical mutation', '+4 Str, -2 Int, DR 2/—, +4 CMD, fly speed 60 ft.', { amp: { 3: 'Rubbery', 7: 'Slimy', 11: 'Wings' } });
    // every row names a feature its archetype has
    const mine = new Set(['Investigator', 'Hunter', 'Brawler', 'Skald', 'Slayer', 'Swashbuckler', 'Warpriest', 'Kineticist', 'Medium', 'Occultist', 'Shaman', 'Spiritualist', 'Vigilante']);
    for (const cls of mine) for (const [arch, feature] of CLASS_FX[cls]) { if (!arch || feature === 'stalker') continue; /* the class's own feature */ const a = D.archetypes.find(x => x.cls === lc(cls) && archKey(x.n) === archKey(arch)); n++; if (!a) fails.push(`no ${cls} archetype ${arch}`); else if (!lc(a.text).replace(/’/g, "'").includes(lc(feature).replace(/ \(.*/, ''))) fails.push(`${arch}: "${feature}" is not in its text`); }
    return { n, fails };
  };
  const unreadable = part => {
    const fails = []; let n = 0; const name = Object.fromEntries(Object.keys(D.classes).map(k => [lc(k), k]));
    D.archetypes.forEach((a, i) => { if (i % 2 !== part || !name[a.cls]) return; for (const level of [20, 5]) { C = blankFor(name[a.cls]); C.level = level; C.archetypes = [a.n]; ensureLevels(); R = calc(); n++;
      for (const e of [...R.E, ...classFxRows().flatMap(r => readFx(r, R.mod, R))]) if (e.t === '?') fails.push(`${a.cls} ${a.n} ${level}: can't read "${e.bad}"`); } });
    return { n, fails };
  };
  const out = await Promise.all([pages[0].evaluate(numbers), pages[1].evaluate(unreadable, 0), pages[2].evaluate(unreadable, 1)]);
  const n = out.reduce((s, o) => s + o.n, 0), fails = [...new Set(out.flatMap(o => o.fails)), ...errors.map(e => 'page error: ' + e)];
  for (const f of fails) console.log('FAIL ' + f);
  console.log(`${n} checks; ${fails.length} failures`); await browser.close(); process.exit(fails.length ? 1 : 0);
})();
