/* ---------- third-party material (Start tab, Campaign settings) ----------
   Classes, archetypes, feats and special materials of other publishers, under the Open Game License. Their records carry the
   tag "third-party" (third_party.py), and D.third_party credits the books. They are offered only while C.thirdParty is on.
   The Elephant in the Room has a switch of its own and doesn't need this one.
   What it does:
     - lists leave the material out while the switch is off. They ask techFits() (17-technology.js), which asks bookFits();
     - class lists and buttons ask classOffered();
     - what is on the character already stays, and so does the rest of the same book: a legendary samurai still gets its own
       archetypes and choices. The Rulings tab says so, and credits each book in use (thirdPartyIssues). */
const isThirdParty = rec => !!rec && (rec.tags || []).includes('third-party');
const THIRD_CLASSES = Object.keys(D.classes).filter(c => isThirdParty(D.classes[c]));
/** The books of other publishers a character c uses a class or an archetype of: [{ book (D.third_party), n (its name), kind }]. */
function thirdPartyUsed(c) {
  const books = D.third_party || [], held = new Set([c.cls, ...(c.classLevels || []).slice(0, c.level || 20), ...(c.gestalt ? [c.cls2, ...(c.classLevels2 || []).slice(0, c.level || 20)] : [])]);
  return [...THIRD_CLASSES.filter(n => held.has(n)).map(n => ({ n, kind: 'class', src: D.classes[n].src })),
    ...(c.archetypes || []).map(n => (ARCH.all.get(lc(n)) || [])[0]).filter(isThirdParty).map(a => ({ n: a.n, kind: 'archetype', src: a.src }))]
    .map(x => Object.assign(x, { book: books.find(b => b.src === x.src) })).filter(x => x.book);
}
/** For saves made before the switch: does the character use any of it? */
const usesThirdParty = c => thirdPartyUsed(c).length > 0;
/** Changes whenever the lists can change because of the switch or of what the character holds. */
const thirdPartyKey = () => !C ? '' : C.thirdParty ? '3' : thirdPartyUsed(C).map(x => x.src).join('+');
/** Does the campaign have the book of this rules record? A race of the Gambit house rules: 22-gambit-races.js. */
const bookFits = rec => rec && rec.gambit ? gambitFits(rec) : !isThirdParty(rec) || C.thirdParty || FEAT_E.get(lc(rec.n)) === rec || thirdPartyUsed(C).some(x => x.src === rec.src);
const classOffered = c => bookFits(D.classes[c]);
/** Under the switch: what it adds. */
const thirdPartyHint = () => `Adds what other publishers wrote: ${(D.third_party || []).map(b => `${esc([...b.classes, ...D.archetypes.filter(a => a.src === b.src && !b.classes.length).map(a => `${a.n} (${a.cls} archetype)`)].join(', '))} by ${esc(b.publisher)}`).join('; ')}; and special materials for weapons and armor. Off by default. Ask your GM first.`;

/** The Rulings tab: a credit for each class and archetype in use, and a reminder when the campaign leaves them out. */
function thirdPartyIssues() {
  return thirdPartyUsed(C).map(({ n, kind, book: b }) => ({ id: '3pp:' + n, label: 'THIRD-PARTY', title: `${n} is a third-party ${kind}${C.thirdParty ? '' : ', and third-party material is off'}`,
    body: `Published by ${esc(b.publisher)}, not official. Ask your GM before you use it. ${C.thirdParty ? '' : 'The switch is under Campaign settings on the Start tab. '}Rules text: <a href="${esc(b.url)}" target="_blank" rel="noopener">d20pfsrd</a>. ${esc(b.section15.replace(/\.$/, ''))}. Used under the Open Game License 1.0a.` }));
}
