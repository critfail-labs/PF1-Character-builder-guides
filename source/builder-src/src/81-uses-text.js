/* ---------- uses per day read from rules text ----------
   usesIn(text, x) reads how often an ability can be used each day out of its own rules text, for class features,
   archetypes, prestige classes, class options, feats and racial traits (82-resources.js lists the result).
   x: { n: levels in the class that gives it, L: character level, M: ability modifiers, cls: the class's name }.
   Returns { v, unit } (unit: 'times', 'rounds', 'minutes', 'hours', 'points' or a counted thing such as 'arrows') or
   null when the text has no daily limit the builder can work out. It reads these wordings:
   - "a number of times per day equal to 3 + his Charisma modifier (minimum 1)", "for a number of rounds per day equal to
     her oracle level", with halves, thirds, "to a maximum of"
   - "1 minute per shaman level per day"
   - "once per day at 5th level, plus one additional time per day for every four levels beyond 5th"
   - "once per day. At 10th level ... twice per day; at 16th level ... three times per day"
   - "once per day. At 8th level and every four levels thereafter, ... one additional time per day"
   A limit on a target ("no creature more than once per day") is not a use, and is skipped. */
const USE_WORDS = { once: 1, one: 1, a: 1, an: 1, twice: 2, two: 2, thrice: 3, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
const useNum = w => /^\d+$/.test(w) ? +w : USE_WORDS[String(w).toLowerCase()] || 0;
const USE_UNIT = { round: 'rounds', minute: 'minutes', hour: 'hours', point: 'points' };
const useUnit = w => USE_UNIT[String(w || '').toLowerCase().replace(/s$/, '')] || 'times';
const USE_FULL = { strength: 'Str', cha: 'Cha', wis: 'Wis', int: 'Int', dexterity: 'Dex', constitution: 'Con', intelligence: 'Int', wisdom: 'Wis', charisma: 'Cha' };
const USE_DAY = '(?:per|a|each|every) day';
const USE_COUNT = '(once|twice|thrice|(?:one|two|three|four|five|six|seven|eight|nine|ten|\\d+) times?)';
// limits on a target or on something else, not on the ability
const USE_NOT = /\b(?:no (?:creature|one|single)|(?:creature|target|ally|opponent|foe|enemy|person|individual|character|subject|item|weapon|corpse|body|object)s?\b[^.;]{0,60}\b(?:can(?:not|['’]t| only| be)?|may|more than|only)\b[^.;]{0,60}|(?:same|each|a (?:given|single|particular)|any(?: one| given)?) (?:creature|target|opponent|foe|ally|person|individual)[^.;]{0,50})$/i;
/** "3 + 1/2 her cleric level + her Wisdom modifier (minimum 1)" -> number, or null when it has a part the builder can't read. */
function useSum(s, x) {
  let rest = s.replace(/^\s*(?:either )?/, ''), v = 0, any = false;
  const who = "(?:(?:his|her|their|its|your|the|a|an|total|effective|class|full|current|own|combined|[a-z'’]+['’]s?) )*", term = [
    [new RegExp(`^(\\d+)/(\\d+|\\u2044) ?(?:of )?${who}(?:[a-z'’() -]{0,40}? )??(?:levels?|Hit Dice)\\b`, 'i'), (m, l) => Math.floor(l * m[1] / m[2])],
    [new RegExp(`^(one-half|half|½|one-third|one-quarter|twice|double|three times) (?:of )?${who}(?:[a-z'’() -]{0,40}? )??(?:levels?|Hit Dice)\\b`, 'i'), (m, l) => ({ twice: 2 * l, double: 2 * l, 'three times': 3 * l, 'one-third': Math.floor(l / 3), 'one-quarter': Math.floor(l / 4) })[m[1].toLowerCase()] ?? Math.floor(l / 2)],
    [new RegExp(`^(1/2|half|one-half|twice|double|two times) ${who}(Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma|Cha|Wis|Int)(?: ability)?(?: score)?(?:['’]s)? (?:modifier|bonus|mod)`, 'i'), m => /half|\//i.test(m[1]) ? Math.floor(x.M[USE_FULL[m[2].toLowerCase()]] / 2) : 2 * x.M[USE_FULL[m[2].toLowerCase()]]],
    [new RegExp(`^${who}(Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma|Cha|Wis|Int)(?: ability)?(?: score)?(?:['’]s)? (?:modif ?ier|modi\\ufb01er|bonus|mod\\b)`, 'i'), m => x.M[USE_FULL[m[1].toLowerCase()]]],
    [new RegExp(`^(?:your )?(\\d+|one|two|three|four|five|six|seven|eight|nine|ten)\\b(?!/)`, 'i'), m => useNum(m[1])],
    [new RegExp(`^${who}(?:[a-z'’() -]{0,40}? )??(?:levels?|Hit Dice)\\b`, 'i'), (m, l) => l],
  ];
  for (let i = 0; i < 5; i++) {
    let hit = null; for (const [re, f] of term) { const m = re.exec(rest); if (m) { hit = [m, f(m, /character level|total level|total Hit Dice/i.test(m[0]) ? x.L : x.n)]; break; } }
    if (!hit) return any && i ? null : null;
    v += hit[1]; any = true; rest = rest.slice(hit[0][0].length);
    rest = rest.replace(/^ (?:\(if any\)|\(if positive\)|\((?:rounded (?:down|up))\)|gained|possessed)/i, '');
    const least = /^ \(minimum(?: of)? (\d+)\)(?=,? (?:\+|plus))/i.exec(rest); if (least) { v = Math.max(+least[1], v); rest = rest.slice(least[0].length); } // a minimum on one part of the sum
    const j = /^,?\s*(?:\+|plus(?: a number equal to| an additional number equal to)?|and(?! (?:the|she|he)\b))\s+(?!(?:can|may|is|a creature|these|at|one additional|(?:one|an) (?:additional|more)|1 additional|if|must|each|this)\b)/i.exec(rest); if (!j) break;
    rest = rest.slice(j[0].length);
  }
  const near = rest.slice(0, 90), min = /^[^.]{0,20}\(?(?:to a )?minimum(?: of)? (\d+|one|once|two|three)/i.exec(near), max = /^[^.]{0,45}(?:to a )?maximum(?: of)? (\d+|[a-z]+)/i.exec(near);
  if (min) v = Math.max(useNum(min[1]), v); if (max && useNum(max[1])) v = Math.min(useNum(max[1]), v);
  return Math.max(0, v);
}
/** Growth after the first uses: "At 8th level and every 4 levels thereafter ... an additional time", "twice per day at 10th level". */
function useGrowth(v, t, x) {
  const n = x.n, NUM = '(\\d+)(?:st|nd|rd|th)?', W = '(\\d+|one|two|three|four|five|six|seven|eight|nine|ten)';
  const cap = /(?:maximum of|total of|up to) (\w+)(?: total)?(?: uses| times)?(?: (?:per|a|each) day)?(?: at \d+\w\w level)?/i;
  let m, best = v;
  // "once per day, plus one time per six levels beyond 5th"; "once per day for every five fighter levels he possesses"
  if ((m = new RegExp(`^[^.]{0,80}?plus (?:once|one time|one use|once more|1 time) (?:per|for every) ${W} [^.]{0,25}?levels? (?:beyond|after|above) ${NUM}`, 'i').exec(t))) return v + Math.max(0, Math.floor((n - m[2]) / useNum(m[1])));
  if ((m = new RegExp(`^(?:(?!additional|plus)[^.]){0,45}? (?:for|per) (?:every )?${W} (?:[a-z]+ ){0,2}?levels\\b(?! (?:beyond|after|above|thereafter))`, 'i').exec(t))) return Math.max(1, v * Math.floor(n / useNum(m[1])));
  // "one additional time per day for every 5 rogue levels she possesses"
  if ((m = new RegExp(`(?:additional|more|extra) (?:times?|uses?)[^.]{0,20}? for every ${W} (?:[a-z]+ ){0,2}?levels?(?: (?:he|she|you|they) (?:has|have|possess(?:es)?|attains?))?(?=[.,;( ]|$)(?! (?:(?:attained|gained|possessed) )?(?:beyond|after|above|thereafter|past|(?:he|she|you) (?:has|have|possess(?:es)?|attains?) (?:beyond|after|above|past)))`, 'i').exec(t)) && !/ (?:beyond|above|past|after) \\d/.test(t.slice(m.index, m.index + m[0].length + 30))) return v + Math.floor(n / useNum(m[1]));
  // "plus one additional time per day at 9th, 12th, and 17th level"
  if ((m = /(?:additional|extra|another) (?:times?|uses?)[^.]{0,30}? at ((?:\d+\w\w(?: level)?(?:, and at |, and | and at | and again at | and |, )){1,6}\d+\w\w) level(?!,? and (?:at |for )?every)/i.exec(t)) || (m = /at ((?:\d+\w\w(?: level)?(?:, and | and again at | and at | and |, )){1,6}\d+\w\w) levels?,[^.]{0,90}?(?:additional|extra|another) (?:times?|uses?)/i.exec(t)))
    return v + m[1].match(/\d+/g).filter(k => n >= +k).length;
  const lid = (s, val) => { const c = cap.exec(s); return c && useNum(c[1]) > 1 ? Math.min(val, useNum(c[1])) : val; };
  // "once per day at 5th level, plus one additional time per day for every four levels beyond 5th"
  m = new RegExp(`(?:additional|more|extra|another) (?:times?|uses?|rounds?|minutes?)?[^.]{0,60}?(?:for |at )?(?:every|per) ${W}(?:[a-z -]{0,25})? levels?(?:[a-z' ]{0,30})? (?:beyond|after|above|past|thereafter)(?: ${NUM})?`, 'i').exec(t) ||
    new RegExp(`(?:additional|more|extra|another) (?:times?|uses?)[^.]{0,40}?(?:for |at )?every (\\w+?)(?:nd|rd|th)? level (?:beyond|after|above|past|thereafter)(?: ${NUM})?`, 'i').exec(t);
  if (m) {
    const more = /\btwo (?:additional|more|extra) (?:times?|uses?)/i.test(t.slice(Math.max(0, m.index - 8), m.index + 30)) ? 2 : 1;
    const step = useNum(m[1]) || { second: 2, third: 3, fourth: 4, fifth: 5, sixth: 6 }[m[1].toLowerCase()] || +m[1].replace(/\D/g, '') || 0;
    const plus = new RegExp(`(?:one|an|1) (?:additional|more|extra)[^.]{0,60}? at ${NUM} level,? and[^.]{0,30}(?:every|per)`, 'i').exec(t.slice(0, m.index + m[0].length)) || new RegExp(`at ${NUM} level,? (?:and )?(?:again )?(?:at |for )?every [^.]{0,60}(?:additional|more|extra|another)`, 'i').exec(t);
    const base = +m[2] || (plus ? 0 : x.at || 1); if (step) return lid(t.slice(m.index), v + (plus && (!m[2] || m[2] === plus[1]) ? (n >= +plus[1] ? 1 + Math.floor((n - plus[1]) / step) : 0) : more * Math.max(0, Math.floor((n - base) / step))));
  }
  // "At 8th level and every 4 levels thereafter, ... one additional time per day" / "At 6th level and 12th level ..."
  m = new RegExp(`at ${NUM} level,? (?:and |then )?(?:again )?(?:at |for )?(?:every|each) (?:${W} (?:[a-z]+ )?levels|(\\w+) level)(?: (?:thereafter|after(?: that)?|beyond that|beyond \\w+|afterwards?))?[^.]{0,140}?(?:additional|more|extra|another|increases? by|\\+)`, 'i').exec(t);
  if (m) { const step = useNum(m[2] || '') || { second: 2, third: 3, fourth: 4, fifth: 5, sixth: 6, other: 2, even: 2 }[(m[3] || '').toLowerCase()] || parseInt(m[3]) || 1; return lid(t.slice(m.index), v + (n >= +m[1] ? 1 + Math.floor((n - m[1]) / step) : 0)); }
  // "At 11th level ... twice per day. At 17th level ... three times per day"
  for (const s of t.split(/(?<=[.;])\s|, and (?=(?:at|three|four|twice))|(?<!\d(?:st|nd|rd|th))(?:, (?:and )?| and )(?=(?:twice|(?:two|three|four|five|six) times)\b)/i)) {
    const lv = [...s.matchAll(new RegExp(`(?:at|by|reaches|upon reaching|once (?:he|she) reaches) (?:her |his |your )?${NUM}(?: level|(?=,))`, 'ig'))].map(q => +q[1]); if (!lv.length) continue;
    const c = new RegExp(`\\b(twice|(?:two|three|four|five|six|seven|\\d+) times)\\b(?![^.;]{0,20}(?:damage|as much|the normal|normal|her|his))`, 'i').exec(s);
    if (c) { const k = useNum(c[1].split(' ')[0]); if (n >= lv[0] && k > best && k < 13) best = k; continue; }
    if (/\b(?:(?:an|one|1) (?:additional|extra|more) (?:time|use|daily use)|(?:additional|extra|another) (?:time|use)|again|one more)\b/i.test(s) && /day|time|use/i.test(s)) best = best + lv.filter(k => n >= k && (k > (x.at || 0) || /\bplus (?:one|an) additional/i.test(s))).length; // "plus one additional time per day at 11th level" counts for a pick of 15th too
  }
  return best;
}
/** Text cleaned for reading: printed line breaks and ligatures joined, the "Source" line dropped. */
const useClean = t => String(t || '').replace(/^Source[^\n]*\n/, '').replace(/ﬁ/g, 'fi').replace(/(modif) (ier)/g, '$1$2').replace(/½/g, '1/2').replace(/1⁄2/g, '1/2').replace(/\s*\n\s*/g, ' ').replace(/ {2,}/g, ' ');
function usesIn(text, x) {
  const t = useClean(text); let m;
  if (!/\bday\b|\/day/i.test(t)) return null;
  const found = [];
  const add = (at, v, unit, grow) => { if (v != null && v >= 0) found.push({ at, v: Math.max(0, Math.floor(grow ? useGrowth(v, t.slice(at), x) : v)), unit }); };
  // "a number of times per day equal to X", "a number of rounds equal to X each day", "for a number of points of damage..." is not one
  for (m of t.matchAll(new RegExp(`(?:number of|total of|uses?|times|rounds|minutes|points?) (?:[a-z' -]{0,40}?)?(?:(?:per|a|each) day|daily)(?:,)?(?: \\([^)]*\\))?(?: total)?(?: is| for| with this ability| with a total)? ?(?:equal to|equals?) (?=(.{3,220}))`, 'ig'))) {
    const say = /(?:use|do) (?:this|it)[^.]{0,30}$/i.test(t.slice(Math.max(0, m.index - 45), m.index + 2)); const u = [...m[0].matchAll(/\b(rounds?|minutes?|hours?|points?|times?|uses?)\b/ig)].pop(); if (!/spells|spell slots/i.test(m[0])) add(say ? -1 : m.index, useSum(m[1], x), useUnit(u && u[1])); }
  for (m of t.matchAll(/(?:each day|every day|per day|daily)[^.]{0,80}?(?:a number of|for a number of) (\w+)[^.]{0,30}? equal to (?=(.{3,220}))/ig)) if (!/spells/i.test(m[0])) add(m.index, useSum(m[2], x), useUnit(m[1]));
  for (m of t.matchAll(/a (?:total )?number of (\w+(?: \w+)?)(?: with (?:his|her) \w+)? equal to (?=([^.]{3,160}?)(?:each day|per day|a day|daily))/ig)) if (!/spells/i.test(m[0])) add(m.index, useSum(m[2], x), useUnit(m[1]));
  for (m of t.matchAll(/(?:rounds|minutes|hours) equal to (?=([^.]{3,100}?) (?:each day|per day|a day))/ig)) add(m.index, useSum(m[1], x), useUnit(m[0].split(' ')[0]));
  // "1 minute per shaman level per day", "10 minutes per day per druid level"
  if ((m = /(\d+|one) (rounds?|minutes?|hours?|times?) (?:(?:per|a|each) day )?(?:per|for (?:each|every)) (?:[a-z'’]+ ){0,4}?levels?(?: (?:he|she) (?:has|possesses|has attained))?(?: (?:per|each|a) day)?/i.exec(t)) && /day/i.test(m[0])) add(m.index, useNum(m[1]) * x.n, useUnit(m[2]));
  // "teleport up to 10 feet per cleric level per day", "energy absorption equal to 3 times your wizard level per day"
  if ((m = /(\d+) (?:feet|ft\.?) per (?:[a-z]+ ){0,3}level (?:per|each|a) day/i.exec(t))) add(m.index, m[1] * x.n, 'feet');
  if ((m = /amount of [a-z ]{3,30} equal to (?=([^.]{3,60}?) (?:per|each) day)/i.exec(t))) add(m.index, useSum(m[1], x), 'points');
  // "a total of three times per day"
  if ((m = new RegExp(`(?<!to )a total of (\\w+) times (?:per|each|a) day`, 'i').exec(t)) && useNum(m[1])) add(m.index, useNum(m[1]), 'times', true);
  // "up to 10 rounds per day", "for 1 minute per day"
  if ((m = /\b(\d+|one|two|three|five|ten) (rounds?|minutes?|hours?) (?:per|each|a) day\b(?! per| for (?:each|every))/i.exec(t))) add(m.index, useNum(m[1]), useUnit(m[2]), true);
  // "once per day", "up to three times each day", "3/day"
  for (m of t.matchAll(new RegExp(`(?:\\b${USE_COUNT} ${USE_DAY}\\b|\\b(\\d+)/day\\b)(?! (?:per|for each|against (?:each|any|a (?:given|single)))\\b(?! \\w+ levels?))`, 'ig'))) {
    const before = t.slice(Math.max(0, t.lastIndexOf('.', m.index) + 1), m.index); if (USE_NOT.test(before) || /(?:additional|no|not|never|cannot|can['’]t)[^.;,]{0,30}more than $|\brefresh\w*\b[^.;]{0,20}$|\b(?:lasts|deals?|damage|heals?|eat|sleep|pray|obedience)\b[^.;,]{0,30}$/i.test(before)) continue;
    if (/\b(?:total|maximum) of $|\bup to a \w+ of $/i.test(before)) continue;
    let c = m[1] ? useNum(m[1].split(' ')[0]) : +m[2]; const lv = /\bat (\d+)\w\w level[^.;]{0,120}$/i.exec(before), after = /^[^.;,]{0,12} at (\d+)\w\w level/i.exec(t.slice(m.index + m[0].length));
    if (c > 1 && ((lv && +lv[1] > Math.max(x.at || 1, x.n)) || (after && +after[1] > Math.max(x.at || 1, x.n)))) c = 1; // "At 10th level she can use this twice per day": once before that
    const later = new RegExp(`(?:use|do) (?:this|it|these)[^.]{0,40}? ${USE_COUNT} ${USE_DAY} at (\\d+)\\w\\w level,? (?:plus|and)`, 'i').exec(t.slice(m.index + m[0].length)); // the sentence that states the count wins over "Once per day, ..."
    if (later && +later[2] <= (x.at || 1)) { add(m.index + m[0].length + later.index, useNum(later[1].split(' ')[0]), 'times', true); break; }
    add(m.index, c, 'times', true); break; }
  if (!found.length) return null;
  const by = /(?:for )?(?:each|every)(?: additional)? \w*? ?level (?:after|beyond) (?:1|2)(?:st|nd)[^.]{0,80}? (\d+|one|two) (?:additional|more|extra) (?:rounds?|times?)/i.exec(t) || /for each level (?:thereafter|after)[^.]{0,60}? (\d+) additional rounds?/i.exec(t); // rage, performance
  if (by) for (const f of found) f.v += useNum(by[1]) * Math.max(0, x.n - (/(?:after|beyond) 2nd/i.test(by[0]) ? 2 : 1));
  const rise = /increases by (\d+|one) (?:rounds?|times?|uses?) (?:per|for (?:each|every)) [a-z' ]*level (?:thereafter|after)/i.exec(t); if (rise) for (const f of found) f.v += useNum(rise[1]) * Math.max(0, x.n - (x.at || 1));
  const also = /At (\d+)\w\w level,? and (?:at )?every (\w+) (?:[a-z]+ )?levels? thereafter,[^.]{0,60}gains? an? additional use (?:per day of|of [^.]{0,40}per day)/i.exec(t); if (also && x.n >= +also[1]) found[0].v += 1 + Math.floor((x.n - also[1]) / (useNum(also[2]) || 1));
  found.sort((a, b) => a.at - b.at); return found[0].v > 0 ? { v: found[0].v, unit: found[0].unit } : null;
}
