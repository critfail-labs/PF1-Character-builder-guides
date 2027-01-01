/* ---------- may the character enter this prestige class? ----------
   Taking a prestige class is always possible; prestigeEntry() says what is missing, at the character level before the first
   level in it. The Class tab, the Level up panel, the step list and Rulings show the answer.

   D.classes[c].req (build_data.py) has the plain requirements as numbers and lists. What it keeps as sentences ("Special: ...")
   is said again in ENTRY_ROWS, reviewed by hand, in the small language of ENTRY_WORDS: "bab 5", "ranks 5 Bluff",
   "feature mutagen", "speak Infernal"; " | " stands between alternatives. A sentence without a row is a question for the GM.
   Every answer is [true | false | null, text]. As in 35-prereq-checks.js, false means certainly missing: when in doubt, null. */

/** class => the part of its requirements => what that part asks for. An empty list: the numbers in req say it all. The key
    `feats` or `skills` takes the place of req's own list; `more` adds what req lacks; "ask: ..." is for the player and the GM to say. */
const ENTRY_ROWS = {
  'Agent of the Grave': { Spells: ['spell Animate Dead'] },
  'Arcane Trickster': { Spells: ['cast arcane 2', 'spell Mage Hand'], Special: ['sneak 2'] },
  'Hidden Arcane Lord of Hidden Wizard Nation': { Special: ['feature arcane school', 'ask: a school power usable 3 + Intelligence modifier times per day'], more: ['spell Arcane Sight', 'ask: at least two spells from every school in your spellbook'] },
  'Argent Dramaturge': { Spells: ['cast any 2', 'ask: a 2nd-level spell that is language-dependent or sonic'] },
  'Hidden Consortium Agent': { Special: ['prof whip', 'feature trap sense | spell Detect Secret Doors'] },
  'Balanced Scale of the Hidden Coin God': { Spellcasting: ['cast divine 3'] },
  'Battle Herald': { Special: ['feature challenge', 'feature inspire courage'] },
  'Hidden Halfling Railroad Tiller': { Feats: ['kind 2 teamwork'], Special: ['sneak 2 | level 4 Vigilante'] },
  'Blackfire Adept': { Spells: ['spell Summon Monster III'], Special: ['speak Abyssal', 'speak Infernal'] },
  'Brewkeeper': { skills: ['ranks 5 Craft (alchemy)/Profession (brewer)'], Spells: [] },
  'Brightness Seeker': { skills: ['ranks 4 Perception', 'ranks 4 Survival', 'ranks 4 Knowledge (nature)', 'ranks 4 Knowledge (religion)', 'ranks 8 Knowledge (nature)/Knowledge (religion)'] },
  'Brother of the Seal': { Special: ['feature flurry of blows'] },
  'Champion of the Hidden Perfection God': { skills: ['ranks 5 Knowledge (religion)', 'total 5 Linguistics/Knowledge, not Knowledge (religion)'], Special: ['feature smite evil', 'feature still mind'] },
  'Cyphermage': { Languages: ['speaks 2 Hidden Sin Empire/Hidden Frontier/Hidden Plateau Clans/Aklo/Draconic/Giant'], Spells: ['cast arcane 1'] },
  'Hidden Poisoners Guild Poisoner': { Special: ['feature poison use', 'ask: 1,000 gp of poisons crafted and donated to the guild'] },
  'Daivrat': { Languages: ['speak Aquan/Auran/Ignan/Terran'] },
  'Hidden Sun Goddess Anchorite': { skills: ['ranks 5 Knowledge (nature)/Knowledge (religion)'] },
  'Hidden Sun Goddess Dissident': { Spells: ['cast divine 1', 'spell Daylight'] },
  'Demoniac': { Language: ['speak Abyssal'], Spells: ['cast any 1', 'ask: two enchantment spells of different levels'] },
  'Diabolist': { Language: ['speak Infernal'], Spells: ['cast any 1', 'ask: two conjuration spells of different levels'] },
  'Divine Scion': { Spells: ['cast divine 1'] },
  'Dragon Disciple': { Languages: ['speak Draconic'], Spellcasting: ['spontaneous arcane', 'draconic'] },
  'Eldritch Knight': { 'Weapon Proficiency': ['prof martial weapons'] },
  'Enchanting Courtesan': { Feats: ['feat Spell Focus (divination) | feat Spell Focus (enchantment)'], Spells: ['cast any 2', 'ask: two divination and two enchantment spells, one of each 2nd level or higher'] },
  'Envoy of Balance': { align: 'true neutral', feats: ['feat Augment Summoning | feat Improved Counterspell | feat Versatile Channeler'] },
  'Esoteric Knight': { Special: ['feature kinetic blast | cast psychic 1'] },
  'Evangelist': { Special: ['bab 5 | ranks 5 any, not Knowledge (religion) | cast any 3'] },
  'Feysworn': { Languages: ['speak Aklo/First Speech/Sylvan'] },
  'Genie Binder': { align: 'any nongood', feats: ['feat Persuasive', 'feat Spell Focus (conjuration)'], Special: ['spell Planar Ally | spell Planar Binding | spell Summon Monster VI'] },
  'Hidden Golden Legionnaire': { 'Armor Proficiency': ['prof heavy armor'] },
  'Hidden Tarot Reader': { more: ['cast any 3', 'ask: at least three divination spells'] },
  'Hidden Order Knight': { 'Armor Proficiency': ['prof heavy armor'] },
  'Hidden Order Knight Signifer': { 'Armor Proficiency': ['prof medium armor'], Feats: ['feat Arcane Armor Training | feat Warrior Priest'] },
  'Holy Vindicator': { Special: ['feature channel energy'], Feats: ['feat Alignment Channel | feat Elemental Channel'] },
  "Inheritor's Crusader": { Special: ['prof longsword', 'feature channel positive energy'] },
  'Justicar': { skills: ['ranks 4 Diplomacy', 'ranks 8 Knowledge (local)', 'total 6 Craft/Knowledge (arcana)/Knowledge (engineering)/Knowledge (history)/Knowledge (nobility)/Knowledge (religion)/Profession'], Feats: ['ask: Investigator or Negotiator (feats of an older edition)', 'prof light crossbow | prof hand crossbow | prof heavy crossbow'] },
  'Knight of Hidden Watch': { 'Armor Proficiency': ['prof heavy armor', 'prof shield'], 'Weapon Proficiency': ['prof longsword'] },
  'Hidden Lantern Bearer': { skills: ['ranks 5 Knowledge (dungeoneering)', 'ranks 2 Knowledge (nature)', 'ranks 5 Survival', 'prof longbow', 'ask: proficiency with a martial melee weapon'] },
  'Hidden Lion Spy': { Skills: [], Special: ['feature inspire competence', 'sneak 2', 'ask: servant of Hidden Old Empire or of the Sovereign Court'] },
  'Living Monolith': { Languages: ['speak Ancient Hidden Pharaoh Land', 'speak Sphinx'] },
  'Loremaster': { skills: ['ranks 7 ×2 Knowledge'], Feats: ['kind 3 metamagic/item creation', 'feat Skill Focus (Knowledge)'], Spells: ['cast any 3', 'ask: seven divination spells, one of 3rd level or higher'] },
  'Hidden Jungle Academy Arcanist': { Spells: ['prepares arcane 3'] },
  'Mammoth Rider': { Special: ['feature animal companion', 'ask: a companion with 6 Hit Dice or more'] },
  'Master Chymist': { Spells: ['cast extracts 3'], Special: ['feature mutagen', 'picked feral mutagen/infuse mutagen'] },
  'Mystery Cultist': { Language: ['speak Celestial'], Special: ['ask: spiritually awakened by the presence of a celestial being: rescued from the brink of death by a good outsider of CR 5 or higher, or given a helpful spell by one of CR 10 or higher'], more: ['ask: worships an empyreal lord'] },
  'Nature Warden': { Special: ['feature animal companion', 'feature favored terrain', 'feature wild empathy'] },
  'Noble Scion': { Feats: ['feat Noble Scion | feat Skill Focus'] },
  'MathFinder Field Agent': { skills: ['ranks 5 Knowledge', 'ranks 1 Linguistics', 'ranks 1 Perception'], Special: ['ask: an active member of the MathFinder Society who owns a wayfinder'] },
  'MathFinder Savant': { feats: ['feat Magical Aptitude', 'kind 1 item creation'], Special: ['cast any 2'] },
  'Pit Fighter': { skills: ['ranks 5 Intimidate', 'ranks 3 Perform (act)/Perform (comedy)/Perform (dance)'], Special: ['racial orc ferocity | feature rage'] },
  'Proctor': { Spells: ['cast any 1', 'ask: two abjuration spells of different levels'] },
  'Hidden Purity Legion Enforcer': { Special: ['no divine spells'] },
  'Rage Prophet': { Special: ["feature oracle's curse", 'picked moment of clarity'] },
  'Riftwarden': { Special: ['speak Abyssal', 'speak Infernal'], Spells: ['spell Magic Circle against Evil'] },
  'Hidden Name 90 Emissary': { Special: ['feature familiar | feature spirit animal'] },
  'Runeguard': { Language: ['speak Hidden Sin Empire'] },
  'Sacred Sentinel': { Special: ['prof light armor', 'prof medium armor', 'prof heavy armor', 'prof shield'] },
  'Sanguine Angel': { 'Armor Proficiency': ['prof heavy armor'], Language: ['speak Infernal'] },
  'Sentinel': { Special: ['bab 5'] },
  'Shackles Pirate': { 'Base Attack': ['bab 3'], Special: ['sneak 2'] },
  'Shieldmarshal': { Special: ['feature grit', 'ask: proficiency with two firearms'] },
  'Skyseeker': { Special: ['feature favored enemy', 'ask: giant, goblin or orc as a favored enemy'], Traits: ['race dwarf | trait Adopted'] },
  'Soul Warden': { Spells: ['spell Command Undead | spell Consecrate'] },
  'Souldrinker': { Language: ['speak Abyssal/Infernal'], Spells: ['cast any 1', 'ask: two necromancy spells of different levels'] },
  'Sphere Singer': { Special: ['prof starknife'] },
  'Spherewalker': { Skills: ['ranks 5 ×2 Climb/Knowledge (geography)/Knowledge (nature)/Knowledge (religion)/Perform/Ride/Survival/Swim'], Feats: ['prof starknife', 'feat Great Fortitude | feat Iron Will | feat Lightning Reflexes', 'feat Acrobatic | feat Athletic | feat Endurance | feat Run | feat Self-Sufficient'] },
  'Stalwart Defender': { Special: ['prof light armor', 'prof medium armor'] },
  'Student of Perfection': { Skills: ['ranks 5 Acrobatics/Climb/Escape Artist/Stealth/Swim', 'ranks 5 Craft/Knowledge/Perception/Perform/Sense Motive'] },
  'Student of War': { Proficiency: ['prof martial weapons | ask: proficiency with two martial weapons'], skills: ['ranks 4 ×2 Knowledge'] },
  'Tattooed Mystic': { Special: ['speak Hidden Sin Empire'] },
  'Technomancer': { Special: ['cast arcane 3'] },
  'Hidden Elixir Land Alchemist': { Special: ['cast arcane 2 | cast extracts 2'] },
  'Veiled Illusionist': { Spells: ['cast any 2', 'ask: three illusion spells, one of 2nd level or higher'] },
  'Hidden Twilight City Devil': { feats: ['feat Weapon Finesse', 'feat Alertness | feat Athletic | feat Deceitful | feat Deft Hands | feat Magical Aptitude | feat Persuasive | feat Stealthy'], skills: ['ranks 5 Knowledge (local)', 'ranks 5 ×3 Acrobatics/Bluff/Climb/Disable Device/Knowledge (history)/Knowledge (nobility)/Sense Motive/Sleight of Hand/Stealth/Use Magic Device'] },
  'Winter Witch': { Spells: ['cast any 3', 'ask: three cold spells, one of 3rd level or higher'] },
};
const EXTRACTS = ['Alchemist', 'Investigator'], EITHER = ' or ';
const entryNames = s => s.split('/').map(x => x.trim());
/** Ranks in every skill a name stands for: "Knowledge" for all of its kind, "any" for all skills. */
function entrySkills(names, but = '') {
  const all = allSkillNames().filter(n => lc(n) !== lc(but));
  return names.flatMap(n => n === 'any' ? all : all.filter(x => lc(x) === lc(n) || lc(x).startsWith(lc(n) + ' (')));
}
/** Is a spell of that name written on the Spells tab? */
const spellWritten = n => [C.spells, C.prepared, C.spells2, C.prepared2, C.spells3, C.prepared3].some(l => Object.values(l || {}).flat().some(x => x && lc(spellParts(x).base).startsWith(lc(n))));
const entryCasts = (X, fits, lv) => X.casters.some(c => fits(c) && spellTop(c) >= lv);
const spellRank = n => n > 1 ? `${nth(n)}-level ` : '';
/** The words of ENTRY_ROWS: [what a row looks like, (match, X) => [true | false | null, text]]. X is prereqCtx() (30-calc.js). */
const ENTRY_WORDS = [
  [/^ask: (.+)$/, m => [null, cap(m[1])]],
  [/^bab (\d+)$/, (m, X) => [X.bab >= +m[1], `Base attack bonus +${m[1]} (you have +${X.bab})`]],
  [/^level (\d+) (.+)$/, (m, X) => [levelsIn(m[2], X.at) >= +m[1], `${m[2]} level ${m[1]}`]],
  [/^ranks (\d+)(?: ×(\d))? ([^,]+)(?:, not (.+))?$/, (m, X) => {
    const names = entryNames(m[3]), many = +m[2] || 1, have = entrySkills(names, m[4]).map(n => Math.min(X.at, ranksIn(n))).sort((a, b) => b - a), one = many === 1 && names.length === 1 && names[0] !== 'any';
    const what = names[0] === 'any' ? `any skill but ${m[4]}` : many > 1 ? `${NUMBER_NAMES[many]} of ${names.join(', ')}`.replace(/of Knowledge$/, 'Knowledge skills') : names.join(EITHER);
    return [have.filter(v => v >= +m[1]).length >= many, `${what}: ${m[1]} ranks` + (many > 1 ? ' each' : ` (${one ? 'you have' : 'your best is'} ${have[0] || 0})`)]; }],
  [/^total (\d+) ([^,]+)(?:, not (.+))?$/, (m, X) => { const have = [...new Set(entrySkills(entryNames(m[2]), m[3]))].reduce((t, n) => t + Math.min(X.at, ranksIn(n)), 0); return [have >= +m[1], `${m[1]} ranks in all in ${entryNames(m[2]).join(', ')} (you have ${have})`]; }],
  [/^kind (\d) (.+)$/, (m, X) => { const kinds = entryNames(m[2]), have = chosenFeats(X.at).filter(f => ((findFeat(f.n) || {}).ft || []).some(t => kinds.some(k => lc(t).includes(k)))).length; return [have >= +m[1], `${cap(NUMBER_NAMES[m[1]])} ${kinds.join(EITHER)} feat${+m[1] > 1 ? 's' : ''} (you have ${have})`]; }],
  [/^feat (.+)$/, (m, X) => { // "Skill Focus (Knowledge)": for any Knowledge skill
    const round = s => s.replace(/\[/g, '(').replace(/\]/g, ')'), want = lc(m[1]), prior = X.prior.map(round), inner = /\)$/.test(want); // "Skill Focus (Knowledge [arcana])"
    const held = X.hasF(m[1]) || prior.includes(want) || (inner && prior.some(p => p.startsWith(want.slice(0, -1) + ' ('))), bare = inner && prior.includes(want.replace(/\s*\(.*\)$/, '')); // bare: taken, the choice still open
    if (held || bare) return [held || null, `Feat: ${m[1]}`]; return entryRemoved(m[1], X) || [false, `Feat: ${m[1]}`]; }],
  [/^sneak (\d)$/, (m, X) => { const have = sneakAt(X.at); return [have >= +m[1] || (sneakDice(X.at, collectEffects()).total >= +m[1] ? null : false), `Sneak attack +${m[1]}d6 (you have ${have ? `+${have}d6` : 'none'})`]; }],
  [/^feature (.+)$/, (m, X) => [featureHeld(m[1], X.at), `Class feature: ${m[1]}`]],
  [/^picked (.+)$/, m => [entryNames(m[1]).some(n => pickedWords().includes(n)), cap(entryNames(m[1]).join(EITHER))]],
  [/^racial (.+)$/, m => [hasRacialTrait(m[1]), `Racial trait: ${m[1]}`]],
  [/^race (.+)$/, m => [isOfRace(m[1]), `Race: ${m[1]}`]],
  [/^trait (.+)$/, m => [C.traits.some(t => lc(t.n) === lc(m[1])), `Trait: ${m[1]}`]],
  [/^prof martial weapons$/, (m, X) => [entryProf(X).martial || (entryProf(X).unsure ? null : false), 'Proficient with all martial weapons']],
  [/^prof ((?:light|medium|heavy) armor|shield)$/, (m, X) => [entryProf(X).armor.has(m[1]), `Proficient with ${m[1] === 'shield' ? 'shields' : m[1]}`]],
  [/^prof (.+)$/, (m, X) => { const w = weaponOf(m[1]).w; return [w ? weaponProf(w, '', entryProf(X)) : null, `Proficient with the ${m[1]}`]; }],
  [/^speak (.+)$/, m => [entryNames(m[1]).some(n => hasLang(languagesKnown(), n)), `Speaks ${entryNames(m[1]).join(EITHER)}`]],
  [/^speaks (\d) (.+)$/, m => [entryNames(m[2]).filter(n => hasLang(languagesKnown(), n)).length >= +m[1] || null, `Speaks ${NUMBER_NAMES[m[1]]} of ${entryNames(m[2]).join(', ')} or the like`]],
  [/^cast extracts (\d)$/, (m, X) => [entryCasts(X, c => EXTRACTS.includes(c.cls), +m[1]), `Creates ${spellRank(+m[1])}extracts`]],
  [/^cast (any|arcane|divine|psychic) (\d)$/, (m, X) => { const casts = lv => entryCasts(X, c => m[1] === 'any' || c.kind === m[1], lv), held = casts(+m[2]), trick = !held && X.hasF(RAISING_TRICK) && casts(m[2] - 1);
    return [held || (trick ? null : false), `Casts ${spellRank(+m[2])}${m[1] === 'any' ? '' : m[1] + ' '}spells${trick ? `, with a lower one raised by ${RAISING_TRICK}` : ''}`]; }],
  [/^prepares arcane (\d)$/, (m, X) => [entryCasts(X, c => c.kind === 'arcane' && (!c.SB.spont || c.cls === 'Arcanist'), +m[1]), `Prepares ${spellRank(+m[1])}arcane spells`]],
  [/^spontaneous arcane$/, (m, X) => [entryCasts(X, c => c.kind === 'arcane' && !!c.SB.spont && c.cls !== 'Arcanist', 1), 'Casts arcane spells without preparation']],
  [/^draconic$/, (m, X) => [!levelsIn('Sorcerer', X.at) || (bloodlines().length ? /draconic/i.test([C.bloodline, sorcPick('second'), ...bloodlines().map(b => (b.rec || {}).n)].join(' ')) : null), 'A sorcerer\'s bloodline has to be draconic']],
  [/^no divine spells$/, (m, X) => [!entryCasts(X, c => c.kind === 'divine', 0), 'Casts no divine spells']],
  [/^spell (.+)$/, (m, X) => [spellWritten(m[1]) || (X.casters.some(c => spellTop(c) >= 0) || hasSpellLike() ? null : false), `Casts ${m[1]}`]],
];
/** A feat The Elephant in the Room takes out of the game: the one that took it over counts instead; without one, being proficient with the weapon, else the GM decides. */
function entryRemoved(name, X) {
  const [, bare, inner] = /^(.+?)(?: \((.+)\))?$/.exec(name), now = eitrOn() ? D.eitr.removed[bare] : undefined; if (now === undefined) return null;
  if (now) return [X.hasF(now), `Feat: ${now} (in place of ${bare}, The Elephant in the Room)`];
  const w = inner && weaponOf(inner).w; return [w && weaponProf(w, '', entryProf(X)) || null, `Feat: ${name}, which The Elephant in the Room removes`];
}
const RAISING_TRICK = 'Equipment Trick (sunrod)'; // lets a spell count as one level higher; whether that is enough to enter a class early has no official answer
const NUMBER_NAMES = { 1: 'one', 2: 'two', 3: 'three' };
const entryProf = X => X.prof || (X.prof = profHeld(profSources(X.at))); // with the classes held before this one: a Hidden Order Knight's own armor doesn't count
/** One row of requirements. Of alternatives, one is enough. */
function entryRow(row, X) {
  const alts = row.split(' | ').map(r => { for (const [re, test] of ENTRY_WORDS) { const m = re.exec(r); if (m) return test(m, X); } return [null, r]; });
  const kind = /^[^:]+: /.exec(alts[0][1]); // "Feat: Iron Will or Run": the kind is said once
  return [either(alts.map(a => a[0])), alts.map((a, i) => i && kind && a[1].startsWith(kind[0]) ? a[1].slice(kind[0].length) : a[1]).join(EITHER)];
}
/** What a prestige class asks of alignment and faith. Only its first sentence counts: "Good. Most are neutral good..." */
function entryAlign(text) {
  const t = lc(text).split(/\.\s/)[0].replace(/\s*\(.*?\)/g, '').replace(/^any (non\w+) and (non\w+)$/, '$1 and $2'), label = cap(text.split(/\.\s/)[0]) + (C.alignment ? ` (you are ${C.alignment})` : ' (choose an alignment on the Start tab)');
  if (/within one step/.test(t)) return [clauseHeld("alignment must be within one step of your deity's", {}), label];
  if (/deity/.test(t)) return [clauseHeld('same alignment as patron deity', {}), label];
  return [!C.alignment ? null : eachOf(t.split(' and ').map(x => x === 'true neutral' ? C.alignment === 'N' : alignFits(x))), `Alignment: ${label}`];
}
function entryDeity(text) {
  const t = text.split(/\.\s/)[0], one = /^(?:must (?:worship|be a worshiper of) )?(?:the )?(hidden .+)$/i.exec(t);
  if (/^cannot worship/i.test(t)) return [!C.deity, t];
  return [one ? worships('the ' + one[1]) ?? worships(one[1]) : C.deity ? true : null, (one ? `Worships the ${one[1]}` : t) + (C.deity ? '' : ' (choose a deity)')];
}
const BOOK_NOTE = /\s*\((?:see page \d+|[^()]*\d|ISWG|APG|UC|UM)\)$/;
/** A feat as req writes it, as a row: "Weapon Focus (longbow or shortbow)", "Skill Focus (any one Knowledge skill)". */
function entryFeat(text) {
  const n = text.replace(/†/g, '').replace(BOOK_NOTE, '').replace(/\[(.+?)\]/g, '($1)').trim(), m = /^(.+?) \((.+)\)$/.exec(n); if (!m) return `feat ${n}`;
  if (/deity/.test(m[2])) return `feat ${m[1]}`;
  if (/^any\b/.test(m[2])) return /Knowledge/.test(m[2]) ? `feat ${m[1]} (Knowledge)` : `feat ${m[1]}`;
  return m[2].split(' or ').map(x => `feat ${m[1]} (${x})`).join(' | ');
}
/** The same for its skills: "Knowledge (arcana or religion)", "Perform (any)", "Open Lock" of the older rules. */
function entrySkill(name, n) {
  const m = /^(\w+) \(([^()]+)\)$/.exec(name), alts = m && /^any/.test(m[2]) ? [m[1]] : m ? m[2].split(' or ').map(x => `${m[1]} (${x})`) : name.split(' or ');
  const now = alts.map(x => OLD_SKILLS[x] ?? x).filter(Boolean); return now.length ? `ranks ${n} ${now.join('/')}` : '';
}
/** What entering class cls asks for, against the character as it was at level `before`: { ok, bad, check }, lists of texts. */
function prestigeEntry(cls, before) {
  const q = CLS(cls).req || {}, own = ENTRY_ROWS[cls] || {}, res = { ok: [], bad: [], check: [] }, X = prereqCtx({ n: cls, ft: [], req: {} }, 'class: ' + cls, before);
  const add = ([r, text]) => (r === true ? res.ok : r === false ? res.bad : res.check).push(text), rows = list => { for (const r of list) if (r) add(entryRow(r, X)); };
  if (q.align || own.align) add(entryAlign(own.align || q.align));
  if (q.deity) add(entryDeity(q.deity));
  if (q.race) add([/^any non/i.test(q.race) ? null : isOfRace(q.race), `Race: ${q.race}`]);
  if (q.bab) rows([`bab ${q.bab}`]);
  rows(own.feats || (q.feats || []).map(entryFeat));
  rows(own.skills || Object.entries(q.skills || {}).map(([n, v]) => entrySkill(n, v)));
  for (const [kind, lv] of Object.entries(q.casts || {})) rows([`cast ${kind} ${lv}`]);
  for (const line of q.text || []) { const [, part, text] = /^([^:]+): ([^]*)$/.exec(line) || [null, '', line];
    if (own[part]) rows(own[part]); else if (part !== 'Skills' || !own.skills) add([null, text]); }
  rows(own.more || []);
  return res;
}
/** The prestige classes held, each with the level it began at and what entering it lacked: [{ cls, lvl, ok, bad, check }]. */
const prestigeEntries = () => framed('prestige-entries', () => {
  const out = [];
  for (const s of SIDES()) for (let l = 1; l <= C.level; l++) { const [cls, n] = classLevelAt(l, s); if (n === 1 && CLS(cls).kind === 'prestige') out.push({ cls, lvl: l, side: s, ...prestigeEntry(cls, l - 1) }); }
  return out;
});
/** The languages the prestige classes held ask for that aren't among those known; of alternatives, the first. */
const entryLanguages = (spoken = languagesKnown()) => heldClasses().flatMap(([c]) => Object.values(ENTRY_ROWS[c] || {}).flat()).flatMap(row => {
  const m = /^speaks?(?: (\d))? (.+)$/.exec(row); if (!m) return [];
  const names = entryNames(m[2]), known = names.filter(n => hasLang(spoken, n)).length;
  return names.filter(n => !hasLang(spoken, n)).slice(0, Math.max(0, (+m[1] || 1) - known)); });
/** For the class table and the Level up panel: what is missing stands open, the rest is folded. */
function prestigeCheck(cls, before) {
  const E = prestigeEntry(cls, before), line = (c, mark) => t => `<div class="${c}">${mark} ${esc(t)}</div>`, n = E.check.length;
  return `<div class="entry small">${E.bad.length ? `<div class="bad entrybad" role="status"><b>✗ You don't qualify for this class yet.</b> Missing:<ul>${E.bad.map(t => `<li>${esc(t)}</li>`).join('')}</ul></div>` : ''}
    ${E.ok.length + n ? `<details><summary>${E.bad.length ? 'Other requirements' : n ? `Requirements: ${n} to check yourself` : '✓ Requirements met'}</summary>${E.ok.map(line('ok', '✓')).join('')}${E.check.map(line('warn', '?')).join('')}</details>` : ''}</div>`;
}
/** The same in Rulings. */
const prestigeIssues = () => prestigeEntries().flatMap(E => [
  E.bad.length && { id: 'prestige:' + E.cls, label: 'CHECK', bad: true, title: `${E.cls} (level ${E.lvl}): you don't qualify`, body: `Missing at level ${E.lvl - 1}: ${E.bad.map(esc).join('; ')}. You can keep the class if your GM allows it.` },
  E.check.length && { id: 'prestigechk:' + E.cls, label: 'ASK YOUR GM', title: `${E.cls}: requirements the builder can't check`, body: E.check.map(esc).join('; ') },
].filter(Boolean));
