/* ---------- languages ----------
   How many languages a character knows, where each comes from, and which ones may be picked.
   What comes by itself (race, druid, "you gain Draconic as a bonus language") is never stored. C.languages holds only the
   picks, a list of names; languagesNow() deals them out over the places the rules give:
     { src, from, human, any, opt, note }   from: the names allowed; any: every language but the secret ones; human: any regional
                                            human tongue; opt: a place that may stay empty (a human's own ethnic language)
   Sources: the race's Languages trait and the alternate traits that change it (read from their text), Intelligence, ranks in
   Linguistics, classes and archetypes (CLASS_LANGUAGES, ARCH_LANGUAGES), class options, feats and traits (langGrants() reads
   their text). A wrong count is nearly always one of those texts: tests/languages.js lists what is read from each.
   LANGUAGES has the languages of the rulebooks' open content. Names of nations of the publisher's own world are not in it: a
   race's or trait's text brings its own, and any other name can be typed. The view: 73-languages-view.js. */
const SIGN_LANGUAGE = 'Sign Language', SECRET_LANGUAGE = 'Druidic';
const LANGUAGES = new Map(Object.entries({
  // the list of the Linguistics skill (Core Rulebook)
  Common: 'humans and the core races', Abyssal: 'demons and other chaotic evil outsiders', Aklo: 'derros, otherworldly monsters, evil fey', Aquan: 'aquatic and water-based creatures', Auran: 'flying and air-based creatures', Celestial: 'angels and other good outsiders',
  Draconic: 'dragons, reptilian humanoids', Druidic: 'druids only (secret)', Dwarven: 'dwarves', Elven: 'elves, half-elves', Giant: 'giants, cyclopes, ettins, ogres, trolls', Gnoll: 'gnolls', Gnome: 'gnomes', Goblin: 'goblins, bugbears, hobgoblins', Halfling: 'halflings',
  Ignan: 'fire-based creatures', Infernal: 'devils and other lawful evil outsiders', Orc: 'orcs, half-orcs', Sylvan: 'centaurs, fey, plant creatures, unicorns', Terran: 'earth-based creatures', Undercommon: 'drow, duergar, morlocks, svirfneblin',
  [SIGN_LANGUAGE]: 'hand signs, silent',
  // languages of the races and monsters of the rulebooks (Advanced Race Guide, Bestiary 1 to 6)
  Aboleth: 'aboleths, gillmen', Adlet: 'adlets', Boggard: 'boggards', Catfolk: 'catfolk', 'Dark Folk': 'dark creepers and stalkers', 'D’ziriak': 'd’ziriaks', 'Elder Thing': 'elder things', 'Flail Snail': 'flail snails', Garuda: 'garudas', Girtablilu: 'girtablilus',
  Grioth: 'grioths', Grippli: 'gripplis', Kasatha: 'kasathas', Kech: 'kechs', 'Mi-Go': 'mi-go', Munavri: 'munavris', Nagaji: 'nagaji', Protean: 'proteans', Reptoid: 'reptoids', Rougarou: 'rougarous', Samsaran: 'samsarans', Sasquatch: 'sasquatches',
  Shae: 'shaes', Sphinx: 'sphinxes', Strix: 'strix', Tanuki: 'tanukis', Tengu: 'tengus', Thriae: 'thriae', Treant: 'treants', Vanaran: 'vanaras', Vegepygmy: 'vegepygmies', Vishkanya: 'vishkanyas', Wayang: 'wayangs', Yaddithian: 'yaddithians', Yithian: 'yithians',
}));
const langKey = n => lc(n).replace(/’/g, "'").trim();
const LANGUAGE_KEYS = new Map([...LANGUAGES.keys()].map(n => [langKey(n), n]));
/** The builder's spelling of a language; a name it doesn't know stays as typed. */
const langName = n => LANGUAGE_KEYS.get(langKey(n)) || String(n).trim();
const uniqueLangs = l => { const seen = new Set(); return l.map(langName).filter(n => n && !seen.has(langKey(n)) && seen.add(langKey(n))); };
const hasLang = (l, n) => l.some(x => langKey(x) === langKey(n));

/* ----- what a text says ----- */
/** The names in a piece of rules text: its words with a capital letter. */
const langNames = s => uniqueLangs(String(s || '').replace(/Half ling/g, 'Halfling').match(/[A-Z][\w’'-]+(?: [A-Z][\w’'-]+)*/g) || []);
const HUMAN_TONGUE = /ethnic|host societ|any (?:regional )?human/i;
/** A race's Languages text: { fixed: [names], start: [places to choose at the start], bonus: { from, any, human } }. */
function readRaceLanguages(text) {
  const t = String(text || '').replace(/\s+/g, ' '), own = /language, (\w+), is\b/.exec(t);
  const said = (/(?:speaking|speaks?|knowing) (?=[A-Z]|either|one\b)([^.]*)/.exec(t) || [])[1] || '', cut = said.split(/, (?:but|and they can)\b/)[0];
  const choice = /\b(?:either|one of the following:?|one elemental language \() ?([^)]*)/.exec(cut), before = (choice ? cut.slice(0, choice.index) : cut).replace(/\([^)]*\)/g, '');
  const start = []; if (choice) start.push({ from: langNames(choice[1]) }); if (HUMAN_TONGUE.test(before)) start.push({ human: true, opt: true, note: 'your people\'s own language, if it isn\'t Common' });
  const at = t.search(/high intelligence/i), rest = at < 0 ? '' : t.slice(at), any = !rest || /\bany languages?\b/.test(rest), list = (/\b(?:choose|select|languages from|from)\b([^.]*)/.exec(rest) || [])[1] || '';
  return { fixed: own ? [own[1]] : langNames(before), start, bonus: { any, human: /any (?:regional )?human/i.test(list), from: any ? [] : uniqueLangs([...langNames(list), ...(choice && /those languages/.test(list) ? langNames(choice[1]) : [])]) } };
}
/** What an alternate racial trait changes about the race's languages L (from readRaceLanguages, changed in place). */
function alterRaceLanguages(L, text) {
  const t = String(text || '').replace(/\s+/g, ' '), only = /(?:begin play speaking|They speak) only ([A-Z]\w+)/.exec(t), all = /(?:begin play speaking|They speak) (?=[A-Z])/.exec(t), start = /ability to speak ([^.]*?),? and any one other language/.exec(t); let m;
  if (only) Object.assign(L, { fixed: [only[1]], start: [] });
  else if (all) { const own = L.bonus, x = readRaceLanguages(t.slice(all.index)); Object.assign(L, x, /high intelligence/i.test(t) ? {} : { bonus: own }); }
  else if (start) { L.fixed = langNames(start[1]); L.start = [{ any: true }]; }
  if (/do not gain any bonus languages from possessing/.test(t)) L.noInt = true;
  if (/one language per 2 ranks/.test(t)) L.per = 0.5;
  if (/only start with that language/.test(t)) Object.assign(L, { fixed: [], start: [{ human: true, note: 'your ethnicity\'s own language' }], bonus: { from: langNames((/from among ([^.]*)/.exec(t) || [])[1]) } });
  if ((m = /select bonus languages from only ([^.]*?)(?: if they|\.)/.exec(t))) L.bonus = { from: langNames(m[1]) };
  if ((m = /replaces the (\w+) language|lose (\w+) as a starting language/.exec(t))) L.fixed = L.fixed.filter(n => n !== (m[1] || m[2]));
  if ((m = /can’t take (\w+) as a bonus/.exec(t))) L.bonus.from = (L.bonus.from || []).filter(n => n !== m[1]);
  if (/not automatically gain (?:their|his|her) associated/.test(t)) { const lost = [...L.fixed.filter(n => n !== 'Common'), ...L.start.flatMap(s => s.from || [])]; L.fixed = L.fixed.filter(n => n === 'Common'); L.start = []; L.bonus.from = uniqueLangs([...(L.bonus.from || []), ...lost]); }
  if ((m = /bonus languages offered to (\w+)/.exec(t))) { const o = raceLanguageText(cap(m[1])); if (o) L.bonus = readRaceLanguages(o).bonus; }
  if ((m = /may choose (\w+) as a bonus language/.exec(t)) && !L.bonus.any) L.bonus.from = uniqueLangs([...L.bonus.from, m[1]]);
  if (/without additional languages/.test(t)) Object.assign(L, { fixed: [], start: [] });
  if (/that race’s languages/.test(t)) L.start.push({ any: true, opt: true, note: 'the languages of the race that raised you' }, { any: true, opt: true, note: 'a second one, if that race has two' });
}
const TWO_PER_RANK = /two languages (?:each|every|rather)|one additional language every time/;
const raceLanguageText = race => (raceTraitsOf(race).find(t => t.kind === 'standard' && t.n === 'Languages') || {}).text || '';
const RACE_LANG_LIKE = { 'Drow Noble': 'Drow' }; // races whose own text names no languages
/** The languages of the character's race: readRaceLanguages() with the alternate traits, plus per (languages a rank in Linguistics gives), src and guess (nothing printed). */
function raceLanguages() {
  const chosen = raceQ('lang'), text = customRace() ? '' : raceLanguageText(C.race.std) || raceLanguageText(RACE_LANG_LIKE[C.race.std] || ''), src = customRace() ? C.race.name || 'Custom race' : C.race.std;
  let L = readRaceLanguages(text); if (!text) L = { fixed: ['Common'], start: [], bonus: { any: true }, guess: !customRace() };
  if (chosen) { const own = L.fixed.filter(n => n !== 'Common'), racial = customRace() ? [{ any: true, opt: true, note: 'your race\'s own language, if it has one' }] : [], alone = chosen === 'Xenophobic';
    L = { fixed: [...(alone ? [] : ['Common']), ...own], start: alone ? racial.map(s => ({ ...s, opt: false })) : racial, bonus: { any: true }, note: chosen === 'Linguist' ? '' : `the race's own list of up to ${alone ? 'four' : 'seven'} languages: agree on it with your GM` }; }
  else if (pointsOn() && text && !stdTraitsHeld().some(t => t.n === 'Languages') && !altTraitsHeld().some(a => altReplaces(a.n).some(n => lc(n) === 'languages'))) L = { fixed: [], start: [], bonus: L.bonus }; // taken away with race points
  const held = [...stdTraitsHeld().filter(t => t.n !== 'Languages'), ...altTraitsHeld()]; if (!customRace()) for (const t of altTraitsHeld()) alterRaceLanguages(L, t.text);
  L.per = L.per || (held.some(t => TWO_PER_RANK.test(t.text || '')) || builtTraits().some(t => TWO_PER_RANK.test((RB.traits.get(lc(t.n)) || {}).text || '')) ? 2 : 1); L.src = src; return L;
}
const LANG_COUNT = { a: 1, one: 1, two: 2, three: 3, four: 4 };
const LANG_READ = new Map(); // text => what it gives
/** What a feat, a trait or a class option gives: { auto: [names], slots: [places], list: [names Intelligence may also buy] }. picked: the choice in the name's brackets. */
function langGrants(text, picked = '') {
  const id = picked + '|' + text; if (LANG_READ.has(id)) return LANG_READ.get(id);
  const out = { auto: [], slots: [], list: [] }, t = String(text || '').replace(/,\s*\n\s*/g, ', ').replace(/[ \t]+/g, ' ');
  if (/language|tongue/i.test(t)) for (const raw of t.split(/(?<=\.)\s|\n/)) {
    if (!/languages?\b|tongue\b/i.test(raw) || /familiar|poppet|raven|^If you already|again at a later|language-dependent|–5 penalty/i.test(raw)) continue;
    // "Hidden Crown City: Gain Infernal...", "Scion of Magic: You gain...": only for that choice; without a known one it stays open
    const part = /^((?!Benefit)[A-Z][^:.]{2,40}): (?=You gain|Gain)/.exec(raw), s = part ? raw.slice(part[0].length) : raw; let opt = false;
    if (part) { if (picked && !lc(part[1]).includes(lc(picked)) && !lc(picked).includes(lc(part[1].replace(/^Scion of /, '')))) continue; opt = !picked; }
    const give = (names, how) => { const l = langNames(names); if (!l.length) return; if (l.length === 1 && !opt) out.auto.push(l[0]); else out.slots.push({ from: l, ...(opt && { opt, note: `only with ${part[1]}` }), ...how }); };
    let m;
    if ((m = /(?:may choose|options? [^:]*?include) ([A-Z][^.]*?)(?: as one of your bonus languages|\.|$)/.exec(s))) out.list.push(...langNames(m[1]));
    else if (/include the other three elemental/.test(s)) out.list.push('Aquan', 'Auran', 'Ignan', 'Terran');
    else if ((m = /(?:one of the following|chosen from the following|bonus language:)(?:[^:.]*:)? ([A-Z][^.]*)/i.exec(s))) give(m[1]);
    else if (/one of (?:the|that character’s) languages/.test(s)) out.slots.push({ any: true });
    else if ((m = /\bgains? ([A-Z][^.]*?) as an? (?:bonus |additional )?language/i.exec(s))) give(m[1]);
    else if ((m = /\b(?:know|gain|add) (?:the )?([A-Z][\w’'-]+(?: or [A-Z]\w+)?)(?: (?:language|tongue))?(?: \(this does not count| to your list)/.exec(s))) give(m[1]);
    else if (/racial or ethnic languages of both/.test(s)) out.slots.push({ any: true, opt: true, note: 'one parent\'s language' }, { any: true, opt: true, note: 'the other parent\'s language' });
    else if (/gain the racial language of the race/.test(s)) out.slots.push({ any: true, opt: true, note: 'the language of that race' });
    else if ((m = /\b(one|two|three|four) (?:additional |extra |bonus )+languages?/i.exec(s))) for (let i = 0; i < LANG_COUNT[lc(m[1])]; i++) out.slots.push(/your list of racial languages/.test(s) ? { racial: true } : { any: true });
  }
  LANG_READ.set(id, out); return out;
}

/* ----- classes ----- */
const OUTER_TONGUES = ['Abyssal', 'Celestial', 'Infernal'], ELEMENT_TONGUES = ['Aquan', 'Auran', 'Ignan', 'Terran'];
/** class => auto (known from level 1), list (what Intelligence may also buy), at (class levels that give any one language) */
const CLASS_LANGUAGES = {
  Cleric: { list: OUTER_TONGUES }, Warpriest: { list: OUTER_TONGUES }, Druid: { auto: [SECRET_LANGUAGE], list: ['Sylvan'] }, Shifter: { auto: [SECRET_LANGUAGE], list: ['Sylvan', 'Aklo'] }, Wizard: { list: ['Draconic'] },
  Loremaster: { at: [4, 8] }, Evangelist: { at: [4] }, 'Living Monolith': { auto: ['Terran'] },
};
/** archetype => the same, only (the class's own list and secret language are gone), slots */
const ARCH_LANGUAGES = {
  'Dragon Herald': { auto: ['Draconic'] }, 'Speaker of the Palatine Eye': { auto: ['Celestial'] }, 'Crashing Wave': { only: true, list: ['Aquan'] }, 'Defender of the True World': { list: ['Aklo', 'Sylvan', 'Undercommon'] },
  'Feral Child': { only: true }, Feyspeaker: { auto: ['Sylvan'] }, 'Goliath Druid': { list: ['Giant'] }, 'Kraken Caller': { only: true, auto: [SECRET_LANGUAGE], list: ['Aquan'] }, 'Tempest Tamer': { only: true, auto: [SECRET_LANGUAGE], list: ['Aquan', 'Auran'] },
  'Hidden Law Monitor Arbiter': { auto: ['Hidden Law Monitor'] }, 'Jungle Lord': { list: ['Sylvan'] }, 'Sylvan Trickster': { auto: ['Sylvan'] }, 'Elementalist Shifter': { list: ELEMENT_TONGUES }, 'Hidden Ancient Imperium Magistrate': { only: true, list: ELEMENT_TONGUES }, Shadowcaster: { auto: ['Shadowtongue'] },
  'Elementalist Oracle': { slots: () => [{ from: ELEMENT_TONGUES }] },
  Wanderer: { slots: n => [1, 4, 8, 12, 16, 20].filter(k => k <= n).map(() => ({ any: true, opt: true, note: 'or a weapon proficiency instead' })) },
};
const TONGUES_CURSE = ['Abyssal', 'Aklo', 'Aquan', 'Auran', 'Celestial', 'Ignan', 'Infernal', 'Terran'];
/** Everything classes give: [{ src, auto, slots, list }]. */
function classLanguages() {
  const out = [], archs = C.archetypes.map(n => ARCH.get(lc(n))).filter(a => a && ARCH_LANGUAGES[a.n]);
  for (const [cls, n] of heldClasses()) { const mine = archs.filter(a => a.cls === archKey(cls) || a.cls === lc(cls)), r = CLASS_LANGUAGES[cls] || CLASS_LANGUAGES[classRoot(cls)];
    if (r && !mine.some(a => ARCH_LANGUAGES[a.n].only)) out.push({ src: cls, auto: r.auto || [], list: r.list || [], slots: (r.at || []).filter(k => k <= n).map(() => ({ any: true })) });
    for (const a of mine) { const x = ARCH_LANGUAGES[a.n]; out.push({ src: a.n, auto: x.auto || [], list: x.list || [], slots: x.slots ? x.slots(n) : [] }); } }
  for (const p of choicePicks()) { const n = String(p.n || '').replace(/ \((?:Ex|Su|Sp)\)$/, '');
    if (/^Guileful Polyglot/i.test(n)) out.push({ src: n, auto: [], list: [], slots: Array.from({ length: ranksIn('Linguistics') ? 4 : 2 }, () => ({ any: true })) });
    else if (p.cls === 'Oracle' && /^Tongues\b/i.test(n)) out.push({ src: 'Tongues curse', auto: [], list: [], slots: [{ from: TONGUES_CURSE }, ...(levelsIn('Oracle') >= 5 ? [{ from: TONGUES_CURSE }] : [])] });
    else if (/^Green Tongue/i.test(n) && p.rec) out.push({ src: n, ...langGrants(p.rec.text) }); }
  return out;
}
/** Intelligence bonus languages: { own (the score without items, which is what counts), item (what an item adds) }. */
function intLanguages() {
  const score = abilAtLevel('Int', C.level), item = Math.max(0, ...C.gear.filter(g => !g.off && !g.forComp).map(g => parseEffects(g.effects).filter(e => e.t === 'Int' && e.type === 'enhancement').reduce((t, e) => Math.max(t, e.v || 0), 0)));
  const own = Math.max(0, mod(score)); return { own, item: Math.max(0, mod(score + item)) - own };
}

/* ----- all together ----- */
/** May language n take place s? */
function langFits(s, n) {
  if (langKey(n) === langKey(SECRET_LANGUAGE)) return !!s.secret || hasLang(s.from || [], n);
  return !!s.any || hasLang(s.from || [], n) || (!!s.human && !LANGUAGES.has(langName(n))) || (!!s.free && langName(n) === SIGN_LANGUAGE);
}
const languagePicks = () => uniqueLangs((Array.isArray(C.languages) ? C.languages : []).filter(n => typeof n === 'string' && n.trim()));
/** The character's languages: { auto: [{ n, src }], slots: [{ ..., n (the pick in it) }], extra: [picks without a place], dup (picks known anyway),
    known (all names), total (how many the rules give), open (places still to fill), race }. */
function languagesNow() {
  const race = raceLanguages(), auto = [], slots = [], list = [];
  const take = (src, g) => { for (const n of g.auto) if (!auto.some(a => langKey(a.n) === langKey(n))) auto.push({ n: langName(n), src }); for (const s of g.slots) slots.push({ ...s, src }); list.push(...g.list); };
  take(race.src, { auto: race.fixed, slots: race.start, list: [] }); for (const g of classLanguages()) take(g.src, g);
  const seen = new Set(); for (const f of chosenFeats()) { const r = findFeat(f.n); if (!r || seen.has(lc(f.n))) continue; seen.add(lc(f.n)); take(f.n, langGrants(r.text, lc(r.n) === lc(f.n) ? '' : (/\(([^)]*)\)\s*$/.exec(f.n) || [])[1])); }
  for (const t of C.traits || []) { const r = TRAIT.get(lc(t.n)); if (r) take(t.n, langGrants(r.text, typeof t.pick === 'string' ? t.pick : '')); }
  const ranks = Math.min(C.level, ranksIn('Linguistics')), I = race.noInt ? { own: 0, item: 0 } : intLanguages(), secret = ranks >= 10 && hasFeat('Druidic Decoder');
  const bonus = { any: !!race.bonus.any, human: !!race.bonus.human, from: uniqueLangs([...(race.bonus.from || []), ...list]), free: true, secret };
  for (const s of slots) if (s.racial) Object.assign(s, bonus);
  // Intelligence buys from the race's list only: a kobold with four languages on it can't get a fifth this way
  const last = bonus.any || bonus.human ? Infinity : bonus.from.filter(n => !auto.some(a => langKey(a.n) === langKey(n))).length, over = { any: true, opt: true, note: 'your list has no more languages, so this is up to your GM' };
  for (let i = 0; i < I.own + I.item; i++) slots.push({ ...(i < last ? { ...bonus, ...(i >= I.own && { note: 'the item\'s maker decides which one' }) } : over), src: i < I.own ? 'Intelligence' : 'Intelligence item' });
  for (let i = 0; i < Math.floor(ranks * race.per); i++) slots.push({ any: true, secret, src: 'Linguistics' });
  // deal the picks out: every place tries to get one, those that must be filled first, the ones with the fewest languages before the free ones
  const all = languagePicks(), dup = all.filter(n => auto.some(a => langKey(a.n) === langKey(n))), picks = all.filter(n => !dup.includes(n)), of = new Map(), width = s => s.any ? 999 : (s.from || []).length + (s.human ? 50 : 0);
  const place = (s, tried) => { for (const n of picks) { if (tried.has(n) || !langFits(s, n)) continue; tried.add(n); if (!of.has(n) || place(of.get(n), tried)) { of.set(n, s); return true; } } return false; };
  for (const s of [...slots].sort((a, b) => !!a.opt - !!b.opt || width(a) - width(b))) place(s, new Set());
  for (const [n, s] of of) s.n = n;
  for (const s of slots) if (!s.n && s.free && !s.any && !s.human && s.from.every(n => hasLang(all, n) || auto.some(a => langKey(a.n) === langKey(n)))) Object.assign(s, over); // other places took the last ones of the list
  const must = slots.filter(s => !s.opt);
  return { auto, slots, dup, extra: picks.filter(n => !of.has(n)), known: uniqueLangs([...auto.map(a => a.n), ...picks]), total: auto.length + must.length + slots.filter(s => s.opt && s.n).length, open: must.filter(s => !s.n).length, race, ranks };
}
/** The names for the sheet and the exports. */
const languagesKnown = () => languagesNow().known;
/** Every name to offer: the open list, and what this character's race and traits name. */
const languageChoices = L => uniqueLangs([...LANGUAGES.keys(), ...L.slots.flatMap(s => s.from || [])]).filter(n => !hasLang(L.known, n) && (langKey(n) !== langKey(SECRET_LANGUAGE) || L.slots.some(s => s.secret)));
const LANGUAGE_ORDER = ['Common', 'Draconic', 'Undercommon', 'Elven', 'Dwarven', 'Goblin', 'Giant', 'Infernal', 'Abyssal', 'Celestial', 'Sylvan', 'Aklo', 'Orc', 'Gnome', 'Halfling', 'Aquan', 'Auran', 'Terran', 'Ignan', 'Gnoll'];
/** Fills the open places, first with what a prestige class asks for, then with the most widely spoken languages; returns those added. */
function fillLanguages() {
  const added = []; for (let i = 0; i < 60; i++) { const L = languagesNow(), s = L.slots.find(s => !s.opt && !s.n); if (!s) break;
    const n = uniqueLangs([...entryLanguages(), ...LANGUAGE_ORDER, ...(s.from || []), ...LANGUAGES.keys()]).find(n => n !== SIGN_LANGUAGE && !hasLang(L.known, n) && langFits(s, n)); if (!n) break; // the rest is for the player: a regional language to type
    C.languages = [...languagePicks(), n]; added.push(n); }
  return added;
}
/** Languages read from a sheet: what the character doesn't know anyway becomes a pick. */
function takeLanguages(text) { const auto = languagesNow().auto.map(a => a.n); C.languages = uniqueLangs(String(text || '').split(/[,;\n]/).map(s => s.trim()).filter(n => n && n.length <= 60)).filter(n => !hasLang(auto, n)); }
