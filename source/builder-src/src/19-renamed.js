/* ---------- options with a new name ----------
   No god of the setting is named in the builder, so about 180 options that held such a name have another one (unnamed.py).
   D.renamed = { fingerprint of the old name: new name }. renameOptions(c) puts the new names into a character saved before:
   in every text and key that is an option's name, or holds one ("+1 ...", "...: Dex"). What the player wrote stays as it is. */
/** The fingerprint of a name; the same function as fingerprint() in deities.py. */
const godKey = name => { let h = 0x811c9dc5; for (const ch of lc(String(name).trim())) h = Math.imul(h ^ ch.codePointAt(0), 0x01000193); return (h >>> 0).toString(16); };
const PLAYER_TEXT = ['name', 'player', 'backstory', 'notes', 'summary', 'tactics', 'looks', 'art', 'token'];
const RENAMED_WORDS = 9; // the longest old name has this many words
function renameText(s) {
  if (!s || s.length > 400 || !/[A-Za-z]/.test(s)) return s;
  const whole = D.renamed[godKey(s)]; if (whole) return whole;
  const at = [...s.matchAll(/[^\s,;:]+/g)]; // the words and where they are
  for (let i = 0; i < at.length; i++) for (let n = Math.min(RENAMED_WORDS, at.length - i); n > 1; n--) {
    const last = at[i + n - 1], end = last.index + last[0].length, now = D.renamed[godKey(s.slice(at[i].index, end))];
    if (now) return s.slice(0, at[i].index) + now + renameText(s.slice(end));
  }
  return s;
}
/** What the player types to find something, in the page's words: an option's own name from the book, or the name of a god, gives the one
    used here. The searches of feats, traits and everything ask (the feat with a demon lord's name is found by it). */
function rulesName(q) {
  const s = String(q || '').replace(/’/g, "'").trim(); if (s.length < 3) return q; const whole = D.renamed[godKey(s)]; if (whole) return whole;
  const g = deityRec(s); return g && g.as && g.as.length && lc(g.n) !== lc(s) && !g.as.some(a => lc(a) === lc(s)) ? g.as[0] : q;
}
function renameOptions(c) {
  const walk = v => typeof v === 'string' ? renameText(v) : Array.isArray(v) ? v.map(walk) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [renameText(k), walk(x)])) : v;
  for (const k of Object.keys(c)) if (!PLAYER_TEXT.includes(k) && k !== 'deity') c[k] = walk(c[k]);
}
