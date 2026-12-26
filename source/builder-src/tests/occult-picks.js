// Shaman spirits, psychic disciplines and amplifications, arcanist exploits and other occult picks whose text gives numbers
// (66-option-effects.js, 39-hybrid-occult.js), v0.43: the numbers at the levels the texts give, and every effect can be read.
// Usage: node tests/occult-picks.js <page>. Prints FAIL lines and exits 1 on any failure.
const path = require('path');
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage(), errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && typeof calc === 'function');
  const { fails, n } = await page.evaluate(() => {
    const fails = []; let n = 0;
    const want = (label, got, exp) => { n++; if (String(got) !== String(exp)) fails.push(`${label}: got ${got}, want ${exp}`); };
    const mk = (cls, level, picks) => { C = blankFor(cls); C.level = level; C.classLevels = {}; C.gear = []; C.eitr = false; C.race.mode = 'standard'; C.race.std = 'Human'; Object.assign(C.pointBuy, { Str: 10, Dex: 10, Con: 10, Int: 10, Wis: 14, Cha: 16 }); C.choices = { [cls]: picks }; ensureLevels(); C.increases = {}; R = calc(); };
    const state = name => (classStates().find(s => s.n === name) || {}).t || '';
    const val = (t, src) => R.E.filter(e => e.t === t && e.src.includes(src)).reduce((s, e) => Math.max(s, e.v != null ? e.v : e.set), 0), cond = re => condEffects(R.E).map(x => x.txt).filter(x => re.test(x)).join('; ');
    const unread = label => want(`${label}: unreadable`, [...R.E, ...stateFx(classFxRows())].filter(e => e.t === '?').map(e => e.bad).join(), '');
    // shaman: own spirit at 8th, 16th and 20th; wandering at 12th and 20th, no manifestation
    const own = (spirit, levels, t) => levels.map(l => { mk('Shaman', l, { spirit: { 1: `${spirit} Spirit` } }); return val(t, lc(spirit)); }).join(), wander = (spirit, levels, t) => levels.map(l => { mk('Shaman', l, { spirit: { 1: 'Nature Spirit' }, wspirit: { 4: `${spirit} Spirit` } }); return val(t, lc(spirit)); }).join();
    for (const r of COPT.get('shaman-spirits')) for (const l of [4, 12, 20]) { mk('Shaman', l, { spirit: { 1: r.n } }); unread(`${r.n} ${l}`); }
    want('flame', own('Flame', [7, 8, 20], 'resist:fire'), '0,10,30'); want('wandering flame', wander('Flame', [8, 12, 20], 'resist:fire'), '0,10,10'); want('frost', own('Frost', [8, 19, 20], 'immune:cold'), '0,0,1'); want('wind', own('Wind', [8, 20], 'resist:electricity'), '10,30');
    want('heavens darkvision', own('Heavens', [7, 8], 'sense:darkvision'), '0,60'); want('mammoth', own('Mammoth', [7, 8, 14, 20], 'Str'), '0,2,4,6'); want('wandering mammoth', wander('Mammoth', [11, 12, 18], 'Str'), '0,2,4'); want('stone', own('Stone', [8, 12, 20], 'dr'), '2,3,5'); want('stone and acid', own('Stone', [19, 20], 'resist:acid'), '0,30');
    want('lore', own('Lore', [15, 16], 'skill:Linguistics'), '0,10'); want('wandering lore', wander('Lore', [16, 20], 'skill:Linguistics'), '0,10'); want('bones', own('Bones', [8, 12], 'dr'), '3,4'); want('wandering bones', wander('Bones', [8, 12], 'dr'), '0,4');
    want('ancestors will (human, Cha 18)', own('Ancestors', [19, 20], 'will'), '0,4'); want('wandering tribe has no saves', wander('Tribe', [20], 'saves'), '0'); want('dark tapestry', own('Dark Tapestry', [19, 20], 'dr'), '0,5'); mk('Shaman', 1, { spirit: { 1: 'Lore Spirit' } }); want('monstrous insight', state('Monstrous insight (one creature)'), '+2 attack, +2 AC');
    // psychic
    const psy = (disc, levels, f) => levels.map(l => { mk('Psychic', l, { disc: { 1: disc } }); return f(); }).join();
    for (const r of COPT.get('psychic-disciplines')) for (const l of [1, 5, 13, 20]) { mk('Psychic', l, { disc: { 1: r.n } }); unread(`${r.n} ${l}`); }
    want('faith', psy('Faith', [4, 5, 10, 20], () => val('saves', 'faith')), '0,2,3,5'); want('bleaching', psy('Bleaching', [4, 5], () => cond(/charm/)), ',+4 saves vs charm, emotion and fear effects'); want('haunted', psy('Haunted', [4, 5], () => cond(/haunts/).slice(0, 2)), ',+4');
    want('sorrow is capped by the level', psy('Sorrow', [1, 2, 3], () => cond(/mind-affecting/).slice(0, 2)), '+1,+2,+3'); want('ferocity', psy('Ferocity', [1, 11], () => val('sense:blindsense', 'ferocity')), '0,30'); want('dying ferocity', psy('Ferocity', [4, 5], () => state('Ferocity (0 hit points or fewer)')), ',+4 Str, +4 Dex, +2 Fortitude');
    want('abomination', psy('Abomination', [12, 13], () => val('sr', 'abomination')), '0,21'); want('dark half', psy('Abomination', [13], () => /DR 5.*SR 29/.test(state('Dark half'))), 'true'); want('hidden name 90', psy('Hidden Name 90', [1, 5, 20], () => state('Metamorphosis: Dex')), '+1 Dex,+2 Dex,+5 Dex');
    want('shadow', psy('Shadow', [5, 13], () => cond(/concealment/).slice(0, 2) + val('skill:Stealth', 'shadow')), '+20,+26'); want('pure body', psy('Self-Perfection', [12, 13], () => val('immune:poison', 'self-perfection')), '0,1'); want('tranquility', psy('Tranquility', [12, 13], () => val('immune:fear', 'tranquility')), '0,1');
    want('superiority', psy('Superiority', [1, 10], () => state('Self-assurance (one roll)').split(',')[0]), '+1 attack,+5 attack'); want('psychedelia', psy('Psychedelia', [1], () => state('Psychedelic cognatogen: Wis')), '+4 Wis, -2 Dex, +2 AC');
    // arcanist, psychic amplifications, investigator, unchained monk
    const named = (grp, x) => COPT.get(grp).find(r => coptKey(r.n) === lc(x)).n;
    const arc = (x, levels, s) => levels.map(l => { mk('Arcanist', l, { exploit: { 1: named('arcanist-exploits', x) } }); unread(x); return state(s); }).join();
    want('energy shield', arc('Energy Shield', [4, 5, 20], 'Energy shield'), 'resist one energy 10,resist one energy 15,resist one energy 30'); want('wooden flesh', arc('Wooden Flesh', [1], 'Wooden flesh'), '+2 AC, DR 4/slashing'); want('armored mask', arc('Armored Mask', [1, 18], 'Armored mask: shield of faith'), '+2 AC,+5 AC');
    mk('Psychic', 3, { amp: { 1: named('psychic-phrenic-amplifications', 'Defensive Prognostication') } }); want('prognostication', state('Defensive prognostication: 2 points'), '+4 AC'); mk('Investigator', 9, { talent: { 3: named('investigator-talents', 'Just a Face in the Crowd') } }); want('face in the crowd', cond(/Disguise/), '+4 Disguise when in a crowd of 10 or more');
    for (const [cls, id, grp] of [['Arcanist', 'exploit', 'arcanist-exploits'], ['Psychic', 'amp', 'psychic-phrenic-amplifications'], ['Kineticist', 'utility', 'kineticist-talents'], ['Investigator', 'talent', 'investigator-talents']])
      for (const x of Object.keys(OPTION_RULES[grp])) want(`${cls}: ${x} is an option`, (COPT.get(grp) || []).some(r => coptKey(r.n) === coptKey(x)), true);
    for (const x of Object.keys(OPTION_RULES['monk-unchained-ki-powers'])) want(`ki power ${x}`, COPT.get('monk-unchained-ki-powers').some(r => r.n === x && r.fx), true);
    // archetypes that take one step of a feature that grows ("trap sense +3"), and danger sense taken by what replaces trap sense
    const grown = (cls, arch, levels, re) => levels.map(l => { mk(cls, l, {}); C.archetypes = arch ? [arch] : []; R = calc(); return (/\d+/.exec(cond(re)) || [0])[0] + (R.E.some(e => e.t === 'immune:poison') ? 'i' : ''); }).join();
    for (const [cls, arch, levels, re, exp] of [['Alchemist', '', [2, 5, 8, 10], /poison/, '2,4,6,0i'], ['Alchemist', 'Chirurgeon', [2, 5, 8, 10], /poison/, '2,2,6,6'], ['Alchemist', 'Preservationist', [2, 5, 8, 10], /poison/, '2,2,2,2'],
      ['Alchemist', 'Clone Master', [2, 5, 8, 10], /poison/, '2,4,4,4'], ['Alchemist', 'Wasteland Blightbreaker', [2, 5, 8, 10], /poison/, '0,4,4,0i'], ['Alchemist', 'Trap Breaker', [2, 5, 8, 10], /poison/, '0,0,0,0'],
      ['Barbarian', 'Hateful Rager', [6, 9, 12], /Reflex vs traps/, '2,2,4'], ['Barbarian (Unchained)', 'Hateful Rager', [6, 9, 12], /Reflex vs traps/, '2,2,4'], ['Barbarian', 'Feral Gnasher', [15, 18], /Reflex vs traps/, '0,6'],
      ['Rogue', 'Skulking Slayer', [3, 12, 15], /Reflex vs traps/, '0,0,5'], ['Rogue', 'Filcher', [18], /Reflex vs traps/, '0'], ['Rogue (Unchained)', '', [3, 18], /Reflex vs traps/, '1,6'], ['Rogue (Unchained)', 'Acrobat', [3, 18], /Reflex vs traps/, '0,0'],
      ['Investigator', 'Hallucinist', [3, 6], /Reflex vs traps/, '0,2']]) want(`${cls} ${arch} ${levels}`, grown(cls, arch, levels, re), exp);
    const lost = (cls, arch, row) => { mk(cls, 20, {}); C.archetypes = [arch]; return Array.from({ length: 20 }, (_, i) => i + 1).filter(k => new RegExp(row, 'i').test(progRow(cls, k)[5]) && takenAt(cls, row, k)).join(); };
    want('aeromancer exploits', lost('Arcanist', 'Aeromancer', 'arcanist exploit'), '1,5,11'); want('mantis ki powers', lost('Monk (Unchained)', 'Monk of the Mantis', 'ki power'), '6,10,12');
    const bard = l => { mk('Bard', l, {}); C.archetypes = ['Demagogue']; R = calc(); return R.courage; }; want('demagogue courage', [bard(1), bard(5)].join(), '0,2');
    const nimble = l => { mk('Gunslinger', l, {}); C.archetypes = ['Gunner Squire']; R = calc(); return R.E.filter(e => /nimble/.test(e.src || '')).reduce((t, e) => t + e.v, 0); }; want('gunner squire nimble', [nimble(2), nimble(6)].join(), '0,2');
    // a feature whose name begins like another one ("spirit magic", "spirit") goes alone, and one level of a repeated feature too
    const gone = (cls, arch) => { mk(cls, 20, {}); C.archetypes = [arch]; const out = []; for (let k = 1; k <= 20; k++) for (const x of String(progRow(cls, k)[5]).split(/,\s*/)) if (replacedBy(x) || takenAt(cls, x, k)) out.push(`${k} ${x.toLowerCase()}`); return out; };
    const slots = (cls, arch, id) => { mk(cls, 20, {}); C.archetypes = [arch]; return choiceSlots(cls, 20).filter(s => s.sp.id === id).map(s => s.k).join(); };
    for (const [cls, arch, feature] of [['Shaman', 'Possessed Shaman', '1 spirit'], ['Shaman', 'Visionary', '1 spirit'], ['Shaman', 'Name-Keeper', '1 spirit'], ['Medium', 'Spirit Dancer', '1 spirit'], ['Medium', 'Storyteller', '1 spirit'], ['Spiritualist', 'Ward Spiritualist', '1 phantom'],
      ['Oracle', 'Psychic Searcher', '1 mystery'], ['Shifter', 'Rageshaper', '2 track'], ['Samurai', 'Sword Saint', '20 last stand'], ['Shaman', 'Possessed Shaman', '14 wandering hex (2 hexes)'], ['Skald', 'Hidden Orc Hold War Drummer', '2 versatile performance'], ['Brawler', 'Hinyasi', '5 bonus combat feat']])
      want(`${arch} keeps ${feature}`, gone(cls, arch).includes(feature), false);
    want('possessed shaman loses', gone('Shaman', 'Possessed Shaman').join(), '1 spirit magic,2 hex,6 wandering hex'); want('wandering hexes', [slots('Shaman', 'Possessed Shaman', 'whex'), slots('Shaman', 'Visionary', 'whex')].join(' '), '14 14');
    want('war drummer performances', slots('Skald', 'Hidden Orc Hold War Drummer', 'vp'), '2,12,17');
    mk('Psychic', 20, { disc: { 1: 'Lore' } }); C.archetypes = ['Psychic Duelist']; want('psychic duelist spells', Object.keys(choiceSpells('Psychic', 20)).join(), '1,3,4,5,6,7,8,9');
    for (const [arch, cls, feature] of [['Beastmorph', 'alchemist', 'poison immunity'], ['Royal Alchemist', 'alchemist', 'poison use'], ['Blood Arcanist', 'arcanist', 'magical supremacy'], ['Sharptooth', 'barbarian', 'uncanny dodge'], ['Arcane Healer', 'bard', 'lore master'], ['Dervish Dancer', 'bard', 'frightening tune'], ['Musketeer', 'cavalier', 'mount'], ['Urban Druid', 'druid', 'woodland stride'], ['World Walker', 'druid', 'venom immunity'], ['Hidden Frontier Free-Style Fighter', 'fighter', 'weapon training'], ['Thronewarden', 'gunslinger', 'bleeding wound'], ['Planar Rifter', 'gunslinger', "death's shot"], ['Exorcist', 'inquisitor', 'true judgment'], ['Monk of the Healing Hand', 'monk', 'diamond body'], ['Sentinel', 'ranger', "hunter's bond"], ['Jungle Lord', 'ranger', 'camouflage']])
      want(`${arch} gives up ${feature}`, gone(cap(cls), arch).some(x => x.includes(feature)), true);
    want('musketeer has no mount', slots('Cavalier', 'Musketeer', 'mount') + slots('Cavalier', 'Beast Rider', 'mount'), '1');
    return { fails, n };
  });
  await browser.close(); fails.push(...errors.map(e => 'page error: ' + e));
  for (const f of fails) console.log('FAIL', f);
  console.log(`occult-picks: ${n} checks, ${fails.length} failures`); process.exit(fails.length ? 1 : 0);
})();
