/* ---------- feats that can be taken more than once ----------
   What a feat's own rules text says about taking it again is read in one place, featAgain(); every list, warning and total asks here.
   The text says it in many ways, under "Special" or in the benefit: "multiple times", "more than once", "twice", "up to three times",
   "a second time", "once at 1st level, and again at 5th", "Each time you take this feat". To add a wording, add it here and to tests/feat-repeats.js. */
const REPEAT_TIMES = { twice: 2, 'a second time': 2, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 };
const FEAT_AGAIN = new Map(); // feat record -> what readFeatAgain() found
/** The text of the feat itself, without the mythic feat and the combat trick printed under it. */
const ownFeatText = f => String(f.text || '').split(/\n(?:Mythic|Combat Trick)\b/)[0];
/** { max: how often it may be taken (1 = once, Infinity = no limit), stacks: every copy counts in the numbers, same: the same choice may be taken again }.
    Feats without a record or text (custom ones) are left as the player entered them. */
function featAgain(name) {
  const f = findFeat(name); if (!f || !f.text) return { max: Infinity, stacks: true, same: true };
  // The Elephant in the Room's version of a feat may leave the line out (Extra Rogue Talent): then the original feat's line holds
  const read = againOf(f), first = read.max === 1 && FEAT.get(lc(f.n)); return first && first !== f && first.text ? againOf(first) : read;
}
/** What readFeatAgain() found in a feat's text, read once. featAgain() still asks for the text every time, so that it is kept for the next start (noting in 00-blocks.js). */
const againOf = f => { if (!FEAT_AGAIN.has(f)) FEAT_AGAIN.set(f, readFeatAgain(f)); return FEAT_AGAIN.get(f); };
function readFeatAgain(f) {
  const t = ownFeatText(f), own = f.n.replace(/\s*\(.*\)$/, '').replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/['’]/g, "['’]");
  const taking = `(?:(?<!\\bha(?:ve|s) )(?:gain|take|select|choose)s? (?:(?:this|the) feat|it|(?:the )?${own}(?: feat)?)|(?:feat|evolution) (?:can|may) (?:only )?be (?:gained|taken|selected|chosen))`;
  const m = new RegExp(`\\b${taking}\\b(?:(?!\\buses?\\b)[^.;]){0,60}?\\b(multiple times|more than once|once for every|and again (?:at|when)|twice|a second time|(two|three|four|five|six|seven|eight|nine|ten)( additional)? times)\\b`, 'i').exec(t);
  if (!m && !/\beach time you (?:take|select|gain) this feat\b/i.test(t)) return { max: 1, stacks: false, same: false };
  const stacks = /effects stack|benefits stack|increases by another|taken once at 1st level, and again/i.test(t);
  const times = m && REPEAT_TIMES[lc(m[2] || m[1])] || Infinity; // "up to two additional times" is three in all
  return { max: m && m[3] ? times + 1 : times, stacks,
    // more uses, or picks that may be alike (two spells, twice): nothing says that the choice must be another one
    same: stacks || /^Expanded (?:Arcana|Preparation)$/i.test(f.n) || /additional (?:time|times|use|uses|daily use)\b|more times per day/i.test(t) && !/different|another|\bnew\b/i.test(m ? t.slice(m.index) : t) };
}
const featStacks = n => featAgain(n).stacks;
/** May this feat be taken again just as it is named here (with the same choice, when it names one)? */
const featRepeats = n => { const a = featAgain(n); return a.max > 1 && (a.same || !featParam(n)); };
/** The chosen feats that count in the numbers: a copy counts again only when the effects stack, and never more often than the feat may be taken. */
function countedFeats() {
  const seen = new Map();
  return chosenFeats().filter(f => { const k = lc(f.n), n = seen.get(k) || 0, a = featAgain(f.n); if (n && (!a.stacks || n >= a.max)) return false; seen.set(k, n + 1); return true; });
}
const copiesBy = (list, key) => { const by = new Map(); for (const f of list) { const k = key(f.n); by.set(k, [...(by.get(k) || []), f]); } return [...by.values()]; };
/** Copies the rules don't allow: [{ n, copies, why }]. Either the same feat with the same choice again, or more copies than the feat allows. */
function repeatedFeats() {
  const all = chosenFeats(), out = [], some = l => l.some(f => !f.slot.fixed);
  for (const l of copiesBy(all, lc)) if (l.length > 1 && !featRepeats(l[0].n) && some(l)) out.push({ n: l[0].n, copies: l, why: `It counts once: this feat can't be taken again${featAgain(l[0].n).max > 1 ? ' for the same choice' : ''}` });
  for (const l of copiesBy(all, baseName)) { const { max } = featAgain(l[0].n); if (max > 1 && l.length > max && some(l)) out.push({ n: findFeat(l[0].n).n, copies: l, why: `This feat can be taken ${max === 2 ? 'twice' : max + ' times'} at most` }); }
  return out;
}
/** Feats the character has, for the feat lists: name -> { times, again: it can be taken once more, choice: a copy names a choice }. skip = key of a slot to leave out. */
function heldFeats(skip) {
  return new Map(copiesBy(chosenFeats().filter(f => f.slot.key !== skip), baseName).map(l => [baseName(l[0].n), { times: l.length, again: featAgain(l[0].n).max > l.length, choice: l.some(f => featParam(f.n)) }]));
}
/** "you have it" for a feat list: once for a feat that is done, with the number of copies for one that can be taken again. */
const heldFeatText = h => !h ? '' : !h.again ? 'you have it' : `you have it${h.times > 1 ? ` ${h.times} times` : ''}, can be taken again`;
