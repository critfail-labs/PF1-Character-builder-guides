/* ---------- reading plain bonuses out of rules text ----------
   readBonuses(text) finds what a trait, drawback or racial trait always adds: "You gain a +1 bonus on Acrobatics checks,
   and...", "a -2 penalty on Bluff and Disguise checks", "a +2 trait bonus on initiative checks and a +1 trait bonus on
   Reflex saves". Returns effect strings (20-effects.js). A bonus with a condition ("against poison", "in forests", "checks
   to...") ends in it ("saves +2 vs poison"): the sheet lists it and no total has it. A choice ("or", "choose") or a limited
   use ("once per day") is left to the player.
   FX_BY_NAME holds the texts no reader gets right; an entry wins over the reader ('' = nothing always on). */
const FX_BY_NAME = {
  // traits and drawbacks
  'unabashed gall': '', 'empty heart, full heart': '', 'shared ancestors': '', 'experimental escapee': '', 'shadow dealer': '', 'left behind': '', 'extremely fashionable': '',
  'fixer of odds': 'skill:Profession (gambling) trait +1', 'hidden sultanate princess': 'skill:Diplomacy trait +1; skill:Intimidate trait +1',
  'theoretical magician': () => C && heldClasses().some(([c]) => D.classes[c].cast) ? 'skill:Spellcraft trait +2' : 'skill:Spellcraft trait +3',
  'exiled scholar': 'skill:Knowledge (arcana) trait +1; skill:Knowledge (religion) trait +1',
  'hidden name 298 highlander': 'skill:Stealth trait +1',
  'arcane malignancies': '', 'half-forgotten secrets': '', 'aspect of the quah': '', 'merchant': '', 'hidden elixir land merchant': '', 'loner': '', 'reverent wielder': '', 'close allies': '',
  'dragon armor': '', 'hidden name 90 adherent': '', 'fury of the red': '', 'genie blood': '', 'poisoned blade resistance': '', 'foxclaw scout': '', 'amoral mercenary': '',
};
const READ_SAVES = { fortitude: 'fort', reflex: 'ref', will: 'will', 'saving throws': 'saves', saves: 'saves', initiative: 'init', concentration: 'concentration', cmb: 'cmb', 'combat maneuver bonus': 'cmb', cmd: 'cmd', ac: 'AC', 'armor class': 'AC', 'combat maneuver defense': 'cmd', knowledge: 'skill:Knowledge', craft: 'skill:Craft', perform: 'skill:Perform', profession: 'skill:Profession' };
/** One target of a bonus ("Perform (sing)", "initiative checks", "Fortitude") as an effect target, or ''. */
function readTarget(x) {
  const t = lc(x).replace(/^(all|any|your|her|his|their|both)\s+/, '').replace(/^(?:all\s+)?(?:of\s+)?(?:your\s+)?/, '').replace(/\s+(skill checks|skills?|checks?|rolls?|saving throws|saves)$/, m => /^(saving throws|saves)$/.test(lc(x).trim()) ? m : '').trim();
  if (READ_SAVES[t]) return READ_SAVES[t];
  const sk = D.skills.find(s => lc(s.n) === t); if (sk) return 'skill:' + sk.n;
  const kind = /^(craft|perform|profession) \([a-z' -]+\)$/.exec(t); return kind ? 'skill:' + r20Cap(t) : '';
}
// a limited use or a choice: the player's to add
const READ_LIMIT = /\b(once|twice|times?|rounds?) (per|a|each) (day|week|combat|encounter)|\bchoose\b|\b(your|their) choice\b|\bfor (the next )?(\d|one|1d)[\w ]*(minute|round|hour)|\bis expended\b|\bafter\b|\bfor example\b|\buntil\b|\bif you (already )?have\b/i;
const READ_ITEM_END = 'when|while|against|versus|vs|to|in|made|that|with|regarding|related|relating|for|attempted|due|whenever|if|as|because|dealing|involving|during|within|at|from|toward|concerning|but|of|outside|following|using|pertaining|on|near';
/** What an always-on bonus may be followed by: the end, another bonus, a class skill, a reason. Anything else is a condition. */
const READ_FREE = /^\s*(?:$|[.;!)]|,?\s*(?:and|but|plus)\b(?! (?:when|while|if)\b)|,\s*(?:which|though|as well|because|or a|increasing|due|thanks|rather)|due to|because of|,\s*(?!when|while|if|against|to\b))/;
/** The words after (or in front of) a bonus as the condition the effects language writes: "vs poison", "when in forests"; '' = can't tell. */
function readCondition(words) {
  let t = words.trim().replace(/^,\s*/, '').replace(/ \((?:see page|this bonus|with the exception)[^)]*\)?/g, '').split(/ because | due to | thanks to |,? and (?=(?:once|twice|whenever|when) )|,? and (?:on|to CMD|recover|alters|add|the DC|never) |, (?:as well as )?on |, and (?=[A-Z])|,? and (?=[A-Z][\w ()]*checks\b)|, \d (?:free|additional)/)[0].split(/[;.!]|,? and (?=(?:they|he|she|it|you|their|his|her|can|gain|gains|have|has|are|is|get|gets|receive|receives|take|takes|never|do|treat)\b|[+-]\d|a [+-]\d)|, (?=(?:which|but|though|or a [+-]|they|you|he|she)\b)/)[0].trim();
  if (t.length > 110) t = t.slice(0, 110).replace(/[,\s]+\S*$/, '…');
  const m = /^(against|versus|vs\.?|when|while|whenever|if|(?:made |attempted )?to|made|attempted|in|at|on|during|within|near|with|for|involving|related to|relating to|regarding|concerning|(?:that )?pertain(?:s|ing)? to|dealing with|outside)\s+(.+)$/i.exec(t);
  if (!m || /[+=]\s*\d|\bor a\b|^(them|these effects|such|each|any case|the chosen|that maneuver|creatures (of this type|with that subtype))\b/.test(m[2]) || READ_LIMIT.test(t)) return '';
  const w = lc(m[1]), rest = m[2].replace(/\bthese characters\b/g, 'you'); if (/^(against|versus|vs)/.test(w) || /^(made|attempted)$/.test(w) && /^against /.test(rest)) return 'vs ' + rest.replace(/^against /, '');
  return 'when ' + (/^(when|while|whenever|if)$/.test(w) ? rest : /\bto$/.test(w) && !/ed to|ing to/.test(w) || /^(made|attempted) to$/.test(w) ? 'used to ' + rest : /pertain/.test(w) ? 'pertaining to ' + rest : /^(with|for)$/.test(w) ? 'used ' + w + ' ' + rest : `${w} ${rest}`);
}
/** The text without its Source, Category and requirement lines; a race builder trait is "Prerequisites: ...; Benefit: ..." on one line. */
const rulesOnly = text => String(text || '').replace(/^[^\n]*?\b(?:Benefit|Weakness): /gm, '').replace(/^(Source|Category|Requirement\(s\)|Prerequisites?)\b[^\n]*$/gm, '');
/** Every bonus the text gives, as effect strings; those that count only sometimes end in their condition. */
function readBonuses(text) {
  const out = [], t = rulesOnly(text).replace(/\s+/g, ' ').replace(/[–−]/g, '-');
  const add = (tg, type, v, cond) => out.push(`${tg} ${type ? type + ' ' : ''}${v}${cond ? ' ' + cond : ''}`);
  for (const s of t.split(/(?<=[.;!])\s+/)) {
    if (/^This bonus|\bthis bonus (increases|improves|becomes)/i.test(s)) continue;
    for (const m of s.matchAll(/([+-]\d+) (?:(\w+) )?saving throw bonus against /g)) { const c = readCondition('against ' + s.slice(m.index + m[0].length)); if (c && !READ_LIMIT.test(s.slice(0, m.index))) add('saves', lc(m[2] || ''), m[1], c); }
    for (const m of s.matchAll(/([+-]\d+) (?:(\w+) )?(bonus|penalty) (?:on|to) /g)) {
      const before = s.slice(0, m.index), own = before.split(/,\s*(?:and|but)\s+/).pop(); // each part of the sentence keeps its own condition; a leading one covers them all
      if (READ_LIMIT.test(before)) continue;
      const lead = [own, before].map(x => /^(?:in addition, )?((?:when|while|whenever|if|as long as|during|against|in|at|on)\b[^,]*),/i.exec(x)).find(Boolean), open = /\b(when|while|whenever|if|as long as)\b/i.test(before) && !lead;
      if (open) continue; const front = lead && !/^in (addition|fact|return|time)$/i.test(lead[1]) ? lead[1].replace(/^as long as/i, 'when') : '';
      const rest = s.slice(m.index + m[0].length); let i = 0, joined = 0; const got = [], raw = [];
      for (;;) { // items, each with the words that may join it to the next
        const hit = new RegExp(`^((?:all |your |both )*[A-Za-z][A-Za-z' -]*?(?: \\([a-z' -]+\\))?(?: (?:skill checks|skills?|checks?|rolls?|saves|saving throws))?)(?=\\s*(?:,|\\band\\b|\\bor\\b|[.;!]|$|\\b(?:${READ_ITEM_END})\\b))`).exec(rest.slice(i));
        if (!hit) { i = joined; break; }
        const tg = readTarget(hit[1]); if (!tg && !/^[A-Za-z' -]+ (checks|rolls)$/.test(hit[1])) { i = joined; break; } // not a number the builder has ("and it is a class skill"): read what came before it
        got.push(tg); raw.push(hit[1]); i += hit[0].length; joined = i;
        const join = /^(\s*,\s*and\s+|\s*,\s*|\s+and\s+)(?=(?:all |your |their )*[A-Z(]|initiative|concentration|saving|attack|damage|weapon damage|combat maneuver|on saving)(?:on )?/.exec(rest.slice(i)); if (!join) break; i += join[0].length;
      }
      if (!got.length) continue;
      const after = rest.slice(i); if (/^\s*or\b/.test(after)) continue;
      const cond = READ_FREE.test(after) ? front && readCondition(front) : front ? '' : readCondition(after);
      if (cond === '' && (front || !READ_FREE.test(after))) continue;
      const type = m[3] === 'penalty' ? '' : lc(m[2] || ''), v = m[3] === 'penalty' ? '-' + m[1].slice(1) : m[1];
      const alone = k => k < got.length - 1 && got[k] && / checks$/.test(raw[k]) && (/^\s*(made )?to\b/.test(after) || /^(saves|fort|ref|will)$/.test(got[got.length - 1]) && /^skill:/.test(got[k])); // "on Climb checks and Acrobatics checks to move along ledges": only the last one has the condition
      got.forEach((g, k) => { if (alone(k)) add(g, type, v, ''); else if (g || cond) add(g || READ_ROLLS[lc(raw[k]).replace(/^(all|any|opposed) /, '')] || lc(raw[k]).replace(/^(all|any) (?=\w+ )/, ''), type, v, cond); }); // "caster level checks to overcome...": no total has it, so only with its condition
    }
  }
  return [...new Set(out)];
}
const READ_ROLLS = { 'attack rolls': 'attack', 'weapon attack rolls': 'attack', 'damage rolls': 'damage', 'weapon damage rolls': 'damage', 'combat maneuver checks': 'cmb' };
/* Resistances, spell resistance, immunities, damage reduction and a natural gift for a school, always on. */
const READ_ENERGY = 'acid|cold|electricity|fire|sonic', READ_ENERGY_LIST = `((?:${READ_ENERGY})(?:(?:, and |, | and )(?:${READ_ENERGY}))*)`;
function readDefenses(text) {
  const out = [], t = rulesOnly(text).replace(/\s+/g, ' ');
  for (const s of t.split(/(?<=[.;!])\s+/)) {
    const dc = /\b(?:add|adds|adding) \+?(\d)\b|\bincreases? (?:[^.]*? )?by (\d)\b/i.exec(s), school = dc && new RegExp(`\\b(${SCHOOLS.join('|')})\\b`, 'i').exec(s); // "Gnomes add 1 to the DCs of... illusion spells that they cast"
    if (school && /\bDCs?\b/.test(s) && !/descriptor|subschool|\(shadow\)|against humanoids|curse/i.test(s)) out.push(`spelldc:${lc(school[1])} +${dc[1] || dc[2]}`);
    if (/\b(when|while|if|whenever|once per|chosen|choose|choice|instead of|replaces?|modif(y|ies)|except|suppress|normally|usually|lack|lose)\b/i.test(s)) continue;
    for (const m of s.matchAll(new RegExp(`${READ_ENERGY_LIST} resistance (\\d+)`, 'gi'))) for (const e of m[1].match(new RegExp(READ_ENERGY, 'gi'))) out.push(`resist:${lc(e)} =${m[2]}`);
    for (const m of s.matchAll(new RegExp(`(?:resistance to|resist|and) ((?:${READ_ENERGY}) \\d+(?:(?:, and |, | and )(?:${READ_ENERGY}) \\d+)*)`, 'gi'))) for (const x of m[1].matchAll(new RegExp(`(${READ_ENERGY}) (\\d+)`, 'gi'))) out.push(`resist:${lc(x[1])} =${x[2]}`);
    const sr = /spell resistance equal to (\d+) \+ (?:his|her|their|its|the) [a-z]*'?s? ?(?:character level|total number of class levels|class levels|level)(?! against)/i.exec(s); if (sr && !/spell resistance against/i.test(s)) out.push(`sr =${sr[1]}+level`);
    const im = /\b(?:is|are) immune to (?!the effects|its own|their own|all abilities)([a-z ,'-]+?)(?: and (?:gain|get|have|take|receive|do|are|suffer|can)\b|[.;(]|$)/i.exec(s); if (im && !/against|from|that|spells? cast/i.test(im[1])) for (const x of im[1].split(/,\s*(?:and\s+)?|\s+and\s+/)) { const y = x.trim().replace(/^(all|any|magic(?:al)?)\s+(?=\w)/i, m => /magic/i.test(m) ? 'magic ' : '').replace(/ effects?$/i, ''); if (y && y.length < 32) out.push(`immune:${lc(y)} =1`); }
  }
  return [...new Set(out)];
}
/** Plain bonuses (from build_data.py or deriveEffect) and what readBonuses finds, each once; one that turns out to have a condition keeps it. */
function joinReadings(plain, read) {
  const key = x => { const e = parseEffects(x, '')[0]; return e.cond ? '' : lc(e.t); }, bare = x => lc(x.replace(/ (?:vs|when) .*$/, '')), some = read.filter(x => / (?:vs|when) /.test(x)).map(bare), always = read.filter(x => !/ (?:vs|when) /.test(x)).map(lc);
  const keep = String(plain || '').split('; ').filter(x => x && !(some.includes(lc(x)) && !always.includes(lc(x)))), have = keep.map(key);
  return [...keep, ...read.filter(x => !key(x) || !have.includes(key(x)))].join('; ');
}
/** The effect of a racial trait: what build_data.py read (fx) or the reader finds, and its defenses. Rows in RACE_FX win. */
const RACE_FX_READ = new WeakMap(); // record -> { read, full: with its row (21-trait-rows.js) }
function raceTraitFx(r, before43) {
  if (!r) return ''; const seen = RACE_FX_READ.get(r); if (seen) return before43 ? seen.read : seen.full;
  const text = String(r.text || '').replace(/’/g, "'"), own = RACE_FX[`${r.race || 'custom'}|${noApos(r.n)}`] ?? RACE_FX['*|' + noApos(r.n)]; let fx = own;
  if (fx == null) fx = /^Variant /.test(r.n) ? '' : joinReadings(r.fx ?? deriveEffect(text), [...readBonuses(text), ...readDefenses(text)]);
  // size and movement of a printed race are read elsewhere (19-race-body.js)
  if (own == null && r.race) fx = /^(Tiny|Small|Medium|Large)$/.test(r.n) ? r.fx || '' : fx.split('; ').filter(x => !/^speed:/.test(x)).join('; ');
  const got = { read: fx, full: withRow(fx, RACE_ROWS[`${r.race || 'custom'}|${noApos(r.n)}`] ?? RACE_ROWS['*|' + noApos(r.n)]) };
  RACE_FX_READ.set(r, got); return before43 ? got.read : got.full;
}
const RACE_FX = { // by "Race|Trait" ("*|Trait": every race, "custom|Trait": the race builder)
  'Halfling|Luckbringer': '', 'Kobold|Dragon-Scaled': '', 'Sahuagin|Stoic Defender': '', // a token for someone else, a colour to choose, once a day
  // sentences the reader can't follow
  '*|Hidden Underworld Guide': 'init +2 when underground; saves +2 vs traps and hazards when underground', '*|Behind the Veil': 'skill:Bluff +2 when benefiting from concealment or cover; skill:Sleight of Hand +2 when benefiting from concealment or cover',
  '*|Sky Sentinel': 'attack racial +1 vs flying creatures; AC dodge +2 vs flying creatures; skill:Perception +2 vs flying creatures', '*|Wyrmscourged': 'attack +1 vs the abilities of dragons; AC dodge +2 vs the abilities of dragons; saves +2 vs the abilities of dragons; skill:Knowledge (arcana) racial +2 when used to identify dragons',
  'Gnome|Fairy Catcher': 'skill:Perception racial +2 vs fey; skill:Sense Motive racial +2 vs fey; skill:Survival racial +2 vs fey; saves racial +2 vs the abilities of fey; caster level checks +2 when used to overcome the spell resistance of fey',
  'Human|Heart of the Snows': 'fort racial +2 vs the effects of cold climates; saves racial +2 when used to avoid slipping and falling; cmd racial +2 vs trip', 'Human|One of the Multitude': ['Bluff', 'Diplomacy', 'Disguise', 'Sleight of Hand', 'Stealth'].map(k => `skill:${k} racial +1 when within 10 feet of at least two other humanoids`).join('; '),
  'Halfling|Human Shadow': 'skill:Sleight of Hand racial +2 when within 30 feet of a human; skill:Stealth racial +2 when within 30 feet of a human', 'Wyvaran|Evasive Maneuvers': 'AC dodge +2 vs siege weapons; ref dodge +2 vs siege weapons',
  'Orang-Pendak|Simian Empathy': 'skill:Handle Animal racial +4 when dealing with apes and monkeys', 'Sahuagin|Blood Frenzy': '',
  'Android|Constructed (Ex)': 'immune:disease =1; immune:sleep =1; immune:fatigue =1; immune:exhaustion =1', 'Oread|Granite Skin': 'AC natural +1', 'Human|Giant Ancestry': 'cmb +1; cmd +1; skill:Stealth -2',
  'Orc|Dayrunner': 'attack:ranged -2', 'Ifrit|Forge-Hardened': 'skill:Craft (armor) racial +2; skill:Craft (weapons) racial +2', 'Dwarf|Desert Delver': 'resist:cold =1; resist:fire =1',
  'Being of Ib|Amorphous': 'immune:precision damage =1; immune:critical hits =1', 'Halfling|Unlucky Halfling': 'saves -1',
};
/** The effect of a trait, drawback or racial trait: its own row above, else what the reader finds. */
function readEffect(rec, body, before43) {
  const own = FX_BY_NAME[lc(rec.n)], read = own == null ? joinReadings(deriveEffect(body), readBonuses(body)) : typeof own === 'function' ? own() : own;
  return before43 ? read : withRow(read, TRAIT_ROWS[lc(noApos(rec.n))]); // 21-trait-rows.js
}
