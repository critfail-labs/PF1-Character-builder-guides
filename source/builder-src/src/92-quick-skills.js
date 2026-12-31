/* ---------- Skill ranks for a plan ----------
   Quick build spends every rank in this order:
     1. what the plan's prestige classes ask for, in time: Diabolist at 8th needs seven ranks each in three skills by 7th;
        then what its feats ask for
     2. the skills the plan names under sk (54-plan-picks.js)
     3. those the feats and tricks of all its 20 levels roll (Ride for a lancer, Bluff for one who feints) or raise (Skill
        Focus), those a class feature runs on, those the plan's words name, versatile performance
     4. useful class skills, then other useful skills
   The ranks are dealt level by level, so a character built at 8th has every rank it had at 5th. */
const QB_SKILL_ORDER = ['Perception', 'Stealth', 'Acrobatics', 'Sense Motive', 'Use Magic Device', 'Diplomacy', 'Spellcraft', 'Knowledge (arcana)', 'Knowledge (religion)',
  'Knowledge (nature)', 'Survival', 'Intimidate', 'Bluff', 'Heal', 'Climb', 'Swim', 'Disable Device', 'Knowledge (dungeoneering)', 'Knowledge (planes)', 'Knowledge (local)', 'Ride', 'Linguistics', 'Escape Artist', 'Sleight of Hand'];
/** Skills of the older rules that a prestige class still names, by today's name. */
const OLD_SKILLS = { 'Open Lock': 'Disable Device', 'Gather Information': 'Diplomacy', Spot: 'Perception', Listen: 'Perception', 'Move Silently': 'Stealth', Hide: 'Stealth', 'Use Rope': '' };
/** Feats and tricks that roll a skill: without its ranks they fail. */
const ROLLED_SKILLS = [
  [/\b(?:Mounted (?:Combat|Archery|Shield|Skirmisher|Onslaught)|Ride-By Attack|Spirited Charge|Undersized Mount|Eidolon Mount|Trick Riding)\b/i, 'Ride'],
  [/\b(?:Hide in Plain Sight|Hellcat Stealth|Go Unnoticed|edge: Stealth|(?:Expert|Master) Sniper)\b/i, 'Stealth'],
  [/\b(?:(?:Improved|Greater|Cunning|Two-Weapon|Disengaging) Feint|Wave Strike|Misdirection Tactics)\b/i, 'Bluff'],
  [/\b(?:Intimidating Prowess|Dazzling Display|Disheartening Display|Dreadful Carnage|Cornugon Smash|Antagonize|Intimidating Glare|Shatter Defenses|Hurtful|Enforcer|Shadows of Fear|Intimidating Glance)\b/i, 'Intimidate'],
];
/** Feats that ask for a skill now and then. */
const FEAT_SKILLS = [
  [/\b(?:Craft (?:Wondrous Item|Magic Arms and Armor|Wand|Rod|Staff|Construct)|Scribe Scroll|Forge Ring|(?:Improved )?Counterspell)\b/i, 'Spellcraft'],
  [/\bPragmatic Activator\b/, 'Use Magic Device'],
];
/** Skill names written in a text, an instrument's or a trade's too ("Perform (string instruments)", "Profession (herbalist)"). */
function skillsWritten(text) {
  const t = S(text).replace(/\((string|wind|keyboard|percussion) instruments?\)/gi, '($1)'), kinds = [...t.matchAll(/\b(Perform|Craft|Profession) \(([a-z][a-z ]+)\)/g)].map(m => m[0]);
  return [...new Set([...allSkillNames().filter(n => new RegExp('\\b' + n.replace(/[()]/g, '\\$&') + '(?![a-z])', 'i').test(t)), ...kinds])];
}
const isTrapfinding = e => /trapfinding/i.test(e.src);
/** The same in the order they are written: the plan's own list puts the most wanted first. */
const skillsInOrder = text => { const at = n => lc(text).indexOf(lc(n)); return skillsWritten(text).sort((a, b) => at(a) - at(b)); };
/** Skills a class feature runs on: brewing, performing, handling and riding its animal, disarming traps. */
function qbFeatureSkills(finds = true) { // finds: false when even the finished character has no trapfinding, to save reading every effect again
  const held = heldClasses(), comp = hookAll('companionLevel', (h, n) => h(n)).some(l => l > 0), ride = held.some(([c, n]) => choiceComp(c, n) === 'mount');
  const brews = held.some(([c]) => /^(Alchemist|Investigator)$/.test(c)) && !replacedBy('alchemy');
  return [...new Set(optionStandIns().map(x => x[0])), ...(brews ? ['Craft (alchemy)'] : []), ...(ride ? ['Ride'] : []), ...(comp ? ['Handle Animal'] : []), ...(finds && collectEffects().some(isTrapfinding) ? ['Disable Device'] : [])];
}
/** The Perform skills chosen for versatile performance by the character's level. */
const versatilePicks = () => [...Object.entries(C.vp || {}).filter(([k]) => +k <= levelsIn('Bard')).map(x => x[1]), ...pickedFor('Skald', 'vp', levelsIn('Skald'))].filter(Boolean);
/** Those a plan trains; a performer without any keeps one Perform skill anyway, a bard's first pick to come. */
function performSkills(written) {
  const picked = versatilePicks(); if (picked.length) return [...new Set(picked)];
  const said = written.filter(n => n.startsWith('Perform')); return ['Bard', 'Skald'].some(c => levelsIn(c)) ? [said[0] || (C.vp || {})[2] || 'Perform (oratory)'] : [];
}
/** The skills versatile performance already covers with a Perform skill: ranks there are wasted. */
const performedSkills = sings => versatilePicks().filter(p => sings.includes(p)).flatMap(vpSkills);
/** Which of two skills stands earlier among those wanted. */
const firstWanted = (wanted, a, b) => { const at = n => { const i = wanted.indexOf(n); return i < 0 ? wanted.length : i; }; return at(a) - at(b); };
/** One requirement ("Perform (act) or Perform (dance)", "Knowledge (any two)") as skills: those the plan names anyway, or the first. */
function skillsAsked(text, wanted) {
  text = text.replace(ANY_PERFORM, 'Perform'); const two = /\(any two\)/.test(text), kind = /^(\w+)/.exec(text)[1], names = allSkillNames().filter(n => n.startsWith(kind + ' ('));
  const inner = /^\w+ \(([^)]+)\)$/.exec(text), listed = / or /.test(text) ? (inner ? inner[1].split(' or ').map(x => `${kind} (${x})`) : text.split(' or ')) : [];
  const from = listed.length ? listed : /\(any/.test(text) || text === kind && /^(Perform|Knowledge|Craft|Profession)$/.test(kind) ? names : [text], cs = classSkillList();
  const best = [...from].sort((a, b) => firstWanted(wanted, a, b) || inClassSkills(cs, b) - inClassSkills(cs, a));
  return best.slice(0, two ? 2 : 1).map(n => OLD_SKILLS[n] ?? n).filter(Boolean);
}
/** A row of ENTRY_ROWS (35-prestige-entry.js) as skills to train: "ranks 4 ×2 Knowledge" two of them, "total 5 Linguistics/Knowledge" all in one. */
function entrySkillPicks(row, wanted) {
  const m = /^(ranks|total) (\d+)(?: ×(\d))? ([^,]+)(?:, not (.+))?$/.exec(row); if (!m) return [];
  const cs = classSkillList(), names = entryNames(m[4]), from = [...new Set(entrySkills(names, m[5]))], missing = names.filter(n => /^(Perform|Craft|Profession) \(/.test(n) && !from.includes(n)); // not on the list until someone adds it
  return [...from, ...missing].sort((a, b) => firstWanted(wanted, a, b) || inClassSkills(cs, b) - inClassSkills(cs, a)).slice(0, +m[3] || 1).map(n => ({ n, v: +m[2] }));
}
/** What the prestige classes of all 20 planned levels ask for: [{ n, v, by }], v ranks in place by character level "by". */
function entryRanks(wanted) {
  const out = [], done = new Set(), path = followedPath(), lines = (path && path.levels || []).map(x => x.text).filter(t => /\d ranks?\b/.test(t)).flatMap(t => t.split(/\. |; /)).filter(t => /\d ranks?\b/.test(t));
  wanted = [...skillsWritten(lines.join('; ')), ...wanted]; // "5 ranks each in Knowledge (religion) and Knowledge (history)" on a level line of the plan
  for (const side of SIDES()) (side ? C.classLevels2 : C.classLevels).forEach((c, i) => {
    if (!i || done.has(c) || !D.classes[c] || CLS(c).kind !== 'prestige') return; done.add(c); const need = (n, v) => { const had = out.find(x => x.n === n); if (had) had.v = Math.max(had.v, v); else out.push({ n, v, by: i }); };
    const own = (ENTRY_ROWS[c] || {}).skills; if (own) { for (const x of own.flatMap(row => entrySkillPicks(row, wanted))) need(x.n, x.v); return; }
    const q = D.classes[c].req || {}, either = (q.text || []).map(t => /^Skills: (\D+) (\d+) ranks or \D+ \d+ ranks$/.exec(t)).find(Boolean);
    for (const [sk, v] of either ? [[either[1], +either[2]]] : Object.entries(q.skills || {})) for (const n of skillsAsked(sk, wanted)) need(n, v);
  });
  const L = languagesNow(), rest = [...new Set(entryLanguages(L.auto.map(a => a.n)))]; // a language no other place takes: a rank in Linguistics
  const open = L.slots.filter(s => !s.opt && s.src !== 'Linguistics' && (!s.n || hasLang(rest, s.n)));
  for (const n of rest.slice()) { const k = open.findIndex(s => langFits(s, n)); if (k >= 0) { open.splice(k, 1); rest.splice(rest.indexOf(n), 1); } }
  if (rest.length) { const by = Math.min(...SIDES().map(s => (s ? C.classLevels2 : C.classLevels).findIndex(c => (CLS(c) || {}).kind === 'prestige')).filter(i => i >= 0)), had = out.find(x => x.n === 'Linguistics'); if (had) had.v = Math.max(had.v, rest.length); else out.push({ n: 'Linguistics', v: rest.length, by }); }
  return out;
}
/** The ranks the feats of all 20 planned levels ask for, by the feat's level: [{ n, v, by }]. */
const featRanks = wanted => [...chosenFeats(), ...Object.entries(C.feats).filter(([k, n]) => n && +k.slice(1) > C.level && /^c\d+$/.test(k)).map(([k, n]) => ({ n, lvl: +k.slice(1) }))].flatMap(f => Object.entries(((findFeat(f.n) || {}).req || {}).skills || {}).flatMap(([sk, v]) => skillsAsked(sk, wanted).slice(0, 1).map(n => ({ n, v: Math.min(v, f.lvl), by: f.lvl }))));
/** Skill ranks held by character level l. */
function ranksUpTo(l, E) { // E: collectEffects(), when the caller has it
  if (l < 1) return 0; const int = mod(abilAtLevel('Int', l)); let v = fcbCount('skill', l) + extraRanks(l, E); for (let k = 1; k <= l; k++) v += Math.max(1, skpAt(k) + int); return v;
}
/** The favored class bonus goes to skill ranks at as many early levels as a prestige class's requirements take. */
function ranksForEntry(entry) {
  for (const by of new Set(entry.map(x => x.by))) for (let l = by, short = entry.filter(x => x.by <= by).reduce((t, x) => t + x.v, 0) - ranksUpTo(by); l > 0 && short > 0; l--) if (C.fcb[l] === 'hp' && favoredAt(l).length) { C.fcb[l] = 'skill'; short--; }
}
/** What the character would say at an earlier level: class skills, picks and features of that level only. */
function atSkillLevel(l, fn) { const was = C.level; C.level = l; try { return fn(); } finally { C.level = was; } }
/** The skills in the order a character of the current level trains them. words: { told, said, finds }, see qbSpendSkills(). */
function skillOrder({ told, said, finds }) {
  const path = followedPath(), picks = Object.values(planPicks().o || {}), all = [...chosenFeats().map(f => f.n), ...plannedFeats(), ...picks].join('; ');
  const plan = path && path.levels ? [...path.levels.map(x => x.text), ...picks].join('; ') : all; // all 20 levels, so that the order stays the same while the character grows; a feat that only fills a slot comes later
  const by = (list, feats) => list.filter(([re]) => re.test(feats)).map(x => x[1]), focus = [...(plan + '; ' + all).matchAll(/Skill Focus \(((?:[^()]|\([^)]*\))+)\)/g)].map(m => m[1].replace('[', '(').replace(']', ')'));
  const rolled = [...by(ROLLED_SKILLS, plan), ...focus, ...plannedPicks("Rogue's edge")];
  const sings = performSkills([...told, ...said]), taken = new Set([...told, ...said]);
  const worth = sings.filter((p, i) => { const fresh = vpSkills(p).filter(n => !taken.has(n)); fresh.forEach(n => taken.add(n)); return !i || fresh.length; }); // one whose skills all have ranks already adds nothing
  const named = [...new Set([...told, ...rolled, ...qbFeatureSkills(finds), ...said, ...by([...ROLLED_SKILLS, ...FEAT_SKILLS], all), ...worth])].filter(n => n && !/^(Perform|Craft|Profession)$/.test(n));
  const idle = new Set([...performedSkills(worth), ...(proficientWith('heavy armor', hasFeat) === true ? ['Stealth'] : [])]), cs = classSkillList(), names = allSkillNames();
  const rest = [...new Set([...QB_SKILL_ORDER, ...names])].filter(n => names.includes(n) && !named.includes(n)), useful = n => inClassSkills(cs, n) && !idle.has(n);
  return { named, order: [...named, ...rest.filter(useful), ...rest.filter(n => !useful(n) && !/^(Craft|Profession|Perform)/.test(n))] }; // every class skill full: the others
}
/** Spends the ranks left and returns how many. planText: the plan's words. anew: a character being built, whose ranks are
    dealt from nothing; without it the ranks on the page stay as they are. */
function qbSpendSkills(planText, anew = false) {
  const text = S(planText), told = skillsInOrder(planPicks().sk), said = skillsWritten(text);
  const sings = performSkills([...told, ...said]), entry = entryRanks([...told, ...said, ...sings]);
  if (anew) ranksForEntry(entry); entry.push(...featRanks([...told, ...said, ...sings, ...entry.map(x => x.n)]));
  const E = collectEffects(), words = { told, said, finds: E.some(isTrapfinding) };
  for (const n of [...skillOrder(words).named, ...entry.map(x => x.n)]) if (!allSkillNames().includes(n) && /^(Perform|Craft|Profession) \(/.test(n)) C.skillList.push(n); // Craft (alchemy) isn't on the list until someone adds it
  if (anew) C.skills = {}; const A = calc().ranksAvail.total; let spent = 0;
  // ranks left at the level being dealt: background skills may use both kinds, the others only normal ones. The same sum
  // as rankUse() (30-calc.js), kept as a running count because every skill of every level asks for it
  const have = rankUse(Infinity), left = { normal: 0, bg: 0 }; // have: all ranks in background skills, all in the others
  const recount = (pool, bg) => { const paid = Math.min(have.bg, bg); left.bg = bg - paid; left.normal = Math.max(0, pool - have.normal - (have.bg - paid)); };
  for (let l = anew ? 1 : C.level; l <= C.level; l++) {
    const pool = l === C.level ? A : Math.min(A, ranksUpTo(l, E)), bg = bgPool(l); recount(pool, bg);
    const give = (n, upTo) => { const was = +C.skills[n] || 0, inBg = isBgSkill(n), add = Math.min(upTo - was, left.normal + (inBg ? left.bg : 0)); if (add > 0) { C.skills[n] = was + add; spent += add; have[inBg ? 'bg' : 'normal'] += add; recount(pool, bg); } };
    for (const x of entry) if (l <= x.by || C.level > x.by) give(x.n, Math.min(x.v, l));
    const names = new Set(allSkillNames()), worn = new Set(itemSkills()); // ranks in a skill the headband has are wasted
    for (const n of atSkillLevel(l, () => skillOrder(words)).order) { if (!left.normal && !left.bg) break; if (names.has(n) && !worn.has(n)) give(n, l); }
  }
  if (skillItem()) fillItemSkills(skillOrder(words).order);
  fillLanguages(); // 19-languages.js
  return spent;
}
