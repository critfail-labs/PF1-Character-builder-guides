/* ---------- extra powers: what a character got at the table ----------
   A power from a ritual, the GM or the story, written by the player in a form (74-custom-powers-view.js) and kept with the
   character, so it needs no homebrew pack and no new builder version:
     C.powers = [{ id, n, text, uses, plus, cost, on, bonuses: [{ t, v, type, when }] }]
       uses     uses per day, '' = no limit; plus: '' or what is added to them: an ability ("Cha"), "level" or "half"
       cost     hero points one use costs, 0 = none
       on       'always', or 'switch': the bonuses count only while it is switched on (a buff, 38-buffs.js)
       bonuses  numbers it changes; t: a target of 20-effects.js (POWER_TARGETS), when: only then ("vs poison"), '' = always
   Where it shows up: as an ability on the sheet and in the exports (powerRows, from hbAbilityRows), with its uses per day in the
   list of daily uses (powerResourceRows, from extraResources) and with its cost among the hero point uses (powerHeroUses, from soulUses). One with neither stands in the Spell-Like list as well (powerFreeRows, from soulLikes).

   A powers file holds what is custom to one character or to several, for players to load (74-custom-powers-view.js):
     { schema: 'pf1-powers/1', characters: [{ name, gambit, powers: [power], entries: [homebrew pack entry], picks: { entry id: what
       was picked } }] }
   entries and picks bring the homebrew the character uses (soul kind, boons, items), so choosing a character brings everything.

   Files and saves come from other people: cleanPower() lets only the fields above through, each as plain text or a number. */
const POWERS_SCHEMA = 'pf1-powers/1', POWER_TYPE = 'Extra power';
/** What a bonus can go on: [group, [[target, name, what the amount is: '' = a bonus, 'set' = the value itself]]]. */
const POWER_TARGETS = [
  ['Attack and defense', [['attack', 'attack rolls'], ['attack:melee', 'melee attack rolls'], ['attack:ranged', 'ranged attack rolls'], ['damage', 'weapon damage'], ['ac', 'AC'], ['cmb', 'CMB'], ['cmd', 'CMD'], ['init', 'initiative'], ['hp', 'hit points']]],
  ['Saves', [['saves', 'all saves'], ['fort', 'Fortitude'], ['ref', 'Reflex'], ['will', 'Will']]],
  ['Ability scores', ABIL.map(a => [a, Object.keys(ABIL_FULL).find(k => ABIL_FULL[k] === a).replace(/^./, c => c.toUpperCase())])],
  ['Movement (feet)', [['speed', 'speed'], ['speed:fly', 'fly speed', 'set'], ['speed:swim', 'swim speed', 'set'], ['speed:climb', 'climb speed', 'set'], ['speed:burrow', 'burrow speed', 'set']]],
  ['Magic', [['cl', 'caster level'], ['concentration', 'concentration']]],
  ['Defenses and senses', [['dr', 'damage reduction', 'set'], ['sr', 'spell resistance', 'set'], ...['acid', 'cold', 'electricity', 'fire', 'sonic'].map(x => ['resist:' + x, x + ' resistance', 'set']), ['sense:darkvision', 'darkvision (feet)', 'set']]],
];
const POWER_TARGET = new Map(POWER_TARGETS.flatMap(([, l]) => l).map(x => [x[0], x])), powerSets = t => (POWER_TARGET.get(t) || [])[2] === 'set';
const POWER_PLUS = [['', 'nothing'], ...ABIL.map(a => [a, a + ' modifier']), ['half', 'half your level'], ['level', 'your level']];
const powerId = () => 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

/* ----- reading: only what a power can hold, as plain values ----- */
const plainText = (x, max) => (typeof x === 'string' || typeof x === 'number' ? String(x) : '').replace(/[\u0000-\u0008\u000b-\u001f]/g, '').trim().slice(0, max);
const plainInt = (x, lo, hi) => Math.max(lo, Math.min(hi, Math.trunc(+x) || 0));
const safeId = x => typeof x === 'string' && /^[A-Za-z0-9][\w-]{0,59}$/.test(x) && !(x in {}) ? x : '';
function cleanPower(p) {
  if (!p || typeof p !== 'object' || !plainText(p.n, 120)) return null;
  const known = t => POWER_TARGET.has(t) || /^skill:[\w '(),-]{2,60}$/.test(t), uses = p.uses === '' || p.uses == null ? '' : plainInt(p.uses, 0, 999);
  return { id: safeId(p.id) || powerId(), n: plainText(p.n, 120), text: plainText(p.text, 20000), uses, plus: POWER_PLUS.some(([k]) => k === p.plus) ? p.plus : '', cost: plainInt(p.cost, 0, 9), on: p.on === 'switch' ? 'switch' : 'always',
    bonuses: (Array.isArray(p.bonuses) ? p.bonuses : []).slice(0, 40).filter(b => b && known(b.t) && plainInt(b.v, -999, 999)).map(b => ({ t: b.t, v: plainInt(b.v, -999, 999), type: BONUS_TYPES.includes(b.type) ? b.type : 'untyped', when: plainText(b.when, 80).replace(/[;\n]/g, ',') })) };
}
/** A list of powers from a save or a file; two with one id get different ones. */
function cleanPowers(list) {
  const seen = new Set(); return (Array.isArray(list) ? list : []).slice(0, 200).map(cleanPower).filter(Boolean).map(p => { if (seen.has(p.id)) p.id = powerId(); seen.add(p.id); return p; });
}

/* ----- what a power does ----- */
const powersHeld = () => C.powers || [];
/** One bonus in the effect language: "saves luck +2 vs poison", "resist:fire =10". */
const bonusFx = b => (powerSets(b.t) ? `${b.t} =${Math.abs(b.v)}` : `${b.t}${b.type === 'untyped' ? '' : ' ' + b.type} ${b.v < 0 ? '-' : '+'}${Math.abs(b.v)}`) + (b.when ? (/^(vs|when|about|against|among|in|on|with) /i.test(b.when) ? ' ' : ' when ') + b.when : '');
const powerFx = p => p.bonuses.map(bonusFx).join('; ');
const powerEffects = () => powersHeld().filter(p => p.on === 'always' && p.bonuses.length).flatMap(p => parseEffects(powerFx(p), p.n).filter(e => !e.bad));
const powerDaily = p => p.uses !== '' || !!p.plus;
/** Uses per day now. */
const powerUsesNow = (p, M) => Math.max(0, (+p.uses || 0) + (!p.plus ? 0 : p.plus === 'level' ? C.level : p.plus === 'half' ? Math.floor(C.level / 2) : M[p.plus] || 0));
const powerKey = p => 'cp:' + p.id, POWER_SOURCE = 'HOMEBREW: written on this character (ritual, GM or story)';
/** "3/day, 1 hero point": how often and for what. */
const powerLimits = (p, M) => [powerDaily(p) ? `${powerUsesNow(p, M)}/day` : '', p.cost ? `${p.cost} hero point${p.cost > 1 ? 's' : ''}` : ''].filter(Boolean).join(', ');
const powerBonusText = p => p.bonuses.length ? `${bfFxText(powerFx(p))}${p.on === 'switch' ? ' while it is on' : ''}` : '';

/** Rows for hbAbilityRows() (56-homebrew-packs.js): the sheet's abilities, the one-page summary, Roll20 and Foundry. */
const powerRows = () => powersHeld().map(p => ({ e: { id: p.id, n: p.n, type: 'power', text: p.text, pack: { pack: 'written on this character' } }, type: POWER_TYPE,
  line: [p.cost ? `Costs ${p.cost} hero point${p.cost > 1 ? 's' : ''}.` : '', powerBonusText(p) ? cap(powerBonusText(p)) + '.' : '', briefText(p.text, 140)].filter(Boolean).join(' ') }));
/** Rows for extraResources() (99-mythic.js): boxes on the sheet and in Play, the counter in Roll20's Spell-Like list. */
const powerResourceRows = R => powersHeld().filter(powerDaily).map(p => ({ key: powerKey(p), n: p.n, v: powerUsesNow(p, R.mod), unit: 'times', src: POWER_SOURCE, text: p.text, note: [p.cost ? `${p.cost} hero point${p.cost > 1 ? 's' : ''} each` : '', daySpellNote(p, R)].filter(Boolean).join('; ') }));
/** The ones paid with hero points, for soulUses() (57-soul-kinds.js). One with uses per day as well ticks one off. */
const powerHeroUses = () => powersHeld().filter(p => p.cost).map(p => ({ id: powerKey(p), n: p.n, t: p.text || powerBonusText(p) || p.n, src: POWER_SOURCE, cost: p.cost, daily: powerDaily(p),
  go: ({ R }) => {
    if (powerDaily(p)) { const used = +(C.used[powerKey(p)] || 0), max = powerUsesNow(p, R.mod); if (used >= max) return { no: `${p.n}: all ${max} uses of today are gone.` }; C.used[powerKey(p)] = used + 1; }
    if (powerSwitch(p)) powerTurn(p, true); return p.text || 'done.'; } }));

/** The ones without uses per day or a cost, active or passive, for soulLikes() (57-soul-kinds.js). */
const powerFreeRows = () => powersHeld().filter(p => !p.cost && !powerDaily(p)).map(p => ({ n: p.n, t: [p.text, powerBonusText(p) && cap(powerBonusText(p)) + '.'].filter(Boolean).join('\n') || p.n, src: POWER_SOURCE, how: p.on === 'always' && p.bonuses.length ? 'always on' : p.on === 'switch' ? 'at will' : 'no daily limit' }));

/* ----- switched on and off, as a buff (38-buffs.js) ----- */
const powerSwitch = p => p.on === 'switch' && p.bonuses.length > 0;
const powerBuff = p => ({ kind: 'buff', n: p.n, fx: powerFx(p) });
const powerIsOn = p => bfIsOn(powerBuff(p));
function powerTurn(p, on) { if (on) return bfAdd(powerBuff(p)); const i = bfActive().findIndex(x => bfKey(x) === bfKey(powerBuff(p))); if (i >= 0) bfEnd(i); }
/** For the search of buffs (94-buffs.js). */
const powerBuffRows = () => powersHeld().filter(powerSwitch).map(p => ({ kind: 'buff', n: p.n, l: lc(p.n), words: 'extra power ritual', group: 'Your extra powers', t: briefText(p.text, 140), fx: powerFx(p) }));

/* ----- changing the list ----- */
function powerSave(p) {
  const x = cleanPower(p); if (!x) return null; C.powers = powersHeld(); const i = C.powers.findIndex(o => o.id === x.id), was = C.powers[i], on = was && powerSwitch(was) && powerIsOn(was);
  if (on) powerTurn(was, false);
  if (i < 0) C.powers.push(x); else C.powers[i] = x;
  if (on && powerSwitch(x)) powerTurn(x, true); return x;
}
function powerDrop(id) {
  const p = powersHeld().find(x => x.id === id); if (!p) return; if (powerSwitch(p)) powerTurn(p, false);
  C.powers = C.powers.filter(x => x !== p); delete C.used[powerKey(p)]; const P = playState(); P.quick = P.quick.filter(x => bfKey(x) !== bfKey(powerBuff(p)));
}

/* ----- powers files ----- */
/** What is custom to the character open now (withChar for another one). */
function powersRecord() {
  const on = HBP.entries.filter(e => hbAvailE(e) && hbIsOn(e)), own = on.filter(e => e.pack.from !== 'built in');
  return { name: C.name || 'Unnamed', gambit: !!C.gambit, powers: cleanPowers(powersHeld()),
    entries: own.map(({ pack, character, ...e }) => Object.assign(e, e.requires || pack.requires ? { requires: e.requires || pack.requires } : {}, pack.types && pack.types[e.type] ? { typeDef: pack.types[e.type] } : {})),
    picks: Object.fromEntries(on.map(e => [e.id, e.type === 'trait' ? { on: true } : C.homebrew[e.id]])) };
}
/** A powers file's characters, only with what they can hold; throws when it isn't one. */
function readPowersFile(j) {
  if (!j || j.schema !== POWERS_SCHEMA || !Array.isArray(j.characters)) throw new Error('This is not a powers file from the builder.');
  const list = j.characters.slice(0, 100).filter(c => c && typeof c === 'object').map(c => ({ name: plainText(c.name, 80) || 'Unnamed', gambit: c.gambit === true, powers: cleanPowers(c.powers),
    entries: (Array.isArray(c.entries) ? c.entries : []).filter(e => e && typeof e === 'object' && safeId(e.id) && plainText(e.n, 200)),
    picks: Object.fromEntries(Object.entries(c.picks && typeof c.picks === 'object' ? c.picks : {}).filter(([k, v]) => safeId(k) && v && typeof v === 'object' && !Array.isArray(v))) }));
  if (!list.length) throw new Error('There is no character in this file.'); return list;
}
/** Puts a character's record on the open character: powers with the same id are replaced, all others stay. Returns what happened. */
function takePowers(rec) {
  let added = 0, updated = 0; const lost = [];
  for (const p of rec.powers) { if (powersHeld().some(x => x.id === p.id)) updated++; else added++; powerSave(p); }
  if (rec.gambit) C.gambit = true;
  if (rec.entries.length) { // the homebrew it uses becomes a pack of this browser, as if its file had been added
    const types = {}, entries = rec.entries.map(({ typeDef, ...e }) => { if (typeDef && !HB_TYPES[e.type]) types[e.type] = typeDef; return e; }), name = `Homebrew of ${rec.name}`;
    const st = hbStore(), file = name.replace(/[\\/:*?"<>|]+/g, '-') + '.json'; st.files = st.files.filter(f => f.name !== file).concat({ name: file, text: JSON.stringify({ schema: HB_SCHEMA, id: 'of-' + hbSlug(rec.name), pack: name, source: 'From a powers file', types, entries }) }); hbStoreSet(st);
    hbRefresh();
  }
  hbSync(); let picked = 0;
  for (const [id, pick] of Object.entries(rec.picks)) { const e = HBP.byId.get(id); if (!e) { lost.push(id); continue; } hbToggle(id, true); if (e.type !== 'trait') C.homebrew[id] = Object.assign({}, C.homebrew[id], pick, { on: true }); picked++; }
  return { added, updated, picked, lost };
}
