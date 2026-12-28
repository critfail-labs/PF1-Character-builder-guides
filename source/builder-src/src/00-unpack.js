/* ---------- unpacking the page's texts (PPM) ----------
   textModel() reads back what pack_texts.js wrote: a text model that guesses each next letter from the letters before it (PPMd
   variant H by Dmitry Shkarin, public domain, with arrays instead of pointers). Rules texts become a fifth smaller than with LZMA,
   half of what a zip file makes of them, and it runs at once, without waiting for the browser.

   In short: a context is what followed the last letters; each of its states is one letter that did, how often, and the context to go
   on with. The model starts with the longest context it knows and falls back to a shorter one (up) when the letter is new there.
   It learns with every letter, in the same way while packing and unpacking, so both must run this same code: a change here means
   that every page has to be packed again.

   model.next(coder) gives the next letter, and `coder` settles which it is: textReader() from the packed bytes, and the writer of
   pack_texts.js from the text to pack. model.keep() remembers the model as it is and returns a function that brings that back:
   blocks of like texts all start from the model that has read their phrase book (unpackBytes in 00-core.js). */
// Any change to the model makes finished pages unreadable for splice.py: first get their data.json with the old source (splice.py --data).
function textModel() {
  const ORDER = 12, CONTEXTS = 1 << 20, STATES = 5 << 19, MOST = 124, SIZES = [1, 2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256]; // room for states comes in these sizes
  const up = new Int32Array(CONTEXTS), first = new Int32Array(CONTEXTS), count = new Uint16Array(CONTEXTS), sum = new Uint16Array(CONTEXTS); // contexts: shorter one, first state, how many, their total
  const letter = new Uint8Array(STATES), often = new Uint8Array(STATES), then = new Int32Array(STATES); // states; then: a context, or below 0 a place in `text` where one can be made from, or 0
  const text = new Uint8Array(1 << 21), free = new Int32Array(SIZES.length), once = new Uint16Array(128 * 64), newSum = new Uint16Array(401), newShift = new Uint8Array(401), newLeft = new Uint8Array(401);
  const contexts = [up, first, count, sum], states = [letter, often, then], tables = [free, once, newSum, newShift, newLeft];
  const sizeOf = new Uint8Array(258), fewOf = new Uint8Array(256), upOf = new Uint8Array(256).fill(6), seen = new Uint8Array(256), path = new Int32Array(ORDER + 1), left = new Int32Array(256), SURE = [25, 14, 9, 7, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 2, 2];
  let nContexts = 1, nStates = 1, nText = 0, fall = ORDER, run = -ORDER - 1, hit = 0, now, longest, at, sure = 0, high = 0;

  for (let n = 1, i = 0; n <= 256; n++) { if (n > SIZES[i]) i++; sizeOf[n] = i; }
  for (let i = 0, m = 0, k = 1; i < 256; i++) { fewOf[i] = m; if (i < 3) m++; else if (--k === 0) k = ++m - 2; }
  upOf[0] = 0; upOf[1] = 2; upOf.fill(4, 2, 11);
  now = longest = nContexts++; count[now] = 256; sum[now] = 257; first[now] = at = room(14); for (let i = 0; i < 256; i++) { letter[at + i] = i; often[at + i] = 1; }
  const START = [0x3CDD, 0x1F3F, 0x59BF, 0x48F3, 0x64A1, 0x5ABC, 0x6632, 0x6051]; for (let i = 0; i < 128 * 64; i++) once[i] = 16384 - (START[i & 7] / ((i >> 6) + 2) | 0);
  for (let i = 0; i < 400; i++) { newShift[i] = 3; newSum[i] = (5 * (i >> 4) + 10) << 3; newLeft[i] = 4; } newShift[400] = 7; newLeft[400] = 64;

  function room(size) { const s = free[size]; if (s) { free[size] = then[s]; return s; } nStates += SIZES[size]; return nStates - SIZES[size]; }
  function give(s, size) { then[s] = free[size]; free[size] = s; }
  function copy(from, to, n) { for (let i = 0; i < n; i++) { letter[to + i] = letter[from + i]; often[to + i] = often[from + i]; then[to + i] = then[from + i]; } }
  function swap(a, b) { const l = letter[a], o = often[a], t = then[a]; letter[a] = letter[b]; often[a] = often[b]; then[a] = then[b]; letter[b] = l; often[b] = o; then[b] = t; }

  /** The context that follows the letter just read, made now, and with it those of all shorter contexts that lack one. */
  function follow(skip) {
    let c = now, n = 0; const place = then[at], l = letter[at]; if (!skip) path[n++] = at;
    while (up[c]) { c = up[c]; let s = first[c]; while (letter[s] !== l) s++; if (then[s] !== place) { c = then[s]; if (!n) return c; break; } path[n++] = s; }
    const next = text[-place]; let s = first[c], o;
    if (count[c] === 1) o = often[s];
    else { while (letter[s] !== next) s++; const cf = often[s] - 1, s0 = sum[c] - count[c] - cf; o = 1 + (2 * cf <= s0 ? +(5 * cf > s0) : (2 * cf + 3 * s0 - 1) / (2 * s0) | 0); }
    do { const made = nContexts++; s = room(0); count[made] = 1; first[made] = s; letter[s] = next; often[s] = o; then[s] = place - 1; up[made] = c; then[path[--n]] = made; c = made; } while (n);
    return c;
  }
  /** Learns the letter just read (state `at` of context `now`): the longer contexts that didn't know it get it too. */
  function learn() {
    const l = letter[at], o = often[at]; let after = then[at];
    if (o < 31 && up[now]) {
      const c = up[now]; let s = first[c];
      if (count[c] === 1) { if (often[s] < 32) often[s]++; }
      else { if (letter[s] !== l) { do s++; while (letter[s] !== l); if (often[s] >= often[s - 1]) { swap(s, s - 1); s--; } } if (often[s] < MOST - 9) { often[s] += 2; sum[c] += 2; } }
    }
    if (fall === 0) { now = longest = follow(true); then[at] = now; return; }
    text[nText++] = l; let to = -nText;
    if (after) { if (after < 0) after = follow(false); if (--fall === 0) { to = after; if (longest !== now) nText--; } }
    else { then[at] = to; after = now; }
    const n = count[now], s0 = sum[now] - n - (o - 1);
    for (let c = longest; c !== now; c = up[c]) {
      const m = count[c], size = sizeOf[m]; let s = first[c], t;
      if (sizeOf[m + 1] !== size) { const b = room(size + 1); copy(s, b, m); give(s, size); first[c] = s = b; }
      if (m === 1) { often[s] = often[s] < 30 ? often[s] << 1 : MOST - 4; t = often[s] + sure + (n > 3); }
      else t = sum[c] + (2 * m < n) + 2 * (4 * m <= n && sum[c] <= 8 * m);
      let f = 2 * o * (t + 6); const all = s0 + t;
      if (f < 6 * all) { f = 1 + (f > all) + (f >= 4 * all); t += 3; } else { f = 4 + (f >= 9 * all) + (f >= 12 * all) + (f >= 15 * all); t += f; }
      sum[c] = t; s += m; letter[s] = l; often[s] = f; then[s] = to; count[c] = m + 1;
    }
    longest = now = after;
  }
  const go = () => { const c = then[at]; if (fall === 0 && c > 0) now = longest = c; else learn(); };
  /** Halves the numbers of a context when one gets too high, and lets go of letters that fall to 0. */
  function halve() {
    const n = count[now], more = +(fall !== 0); let f = first[now], s = at; for (; s !== f; s--) swap(s, s - 1);
    let rest = sum[now] - often[s], all = often[s] = (often[s] + 4 + more) >> 1;
    for (let i = n - 1; i; i--) { rest -= often[++s]; all += often[s] = (often[s] + more) >> 1; for (let k = s; k !== f && often[k] > often[k - 1]; k--) swap(k, k - 1); }
    if (often[s] === 0) {
      let gone = 0; do { gone++; s--; } while (often[s] === 0);
      const m = count[now] = n - gone, a = sizeOf[n], b = sizeOf[m]; rest += gone; if (a !== b) { const to = room(b); copy(f, to, m); give(f, a); first[now] = f = to; }
      if (m === 1) { let o = often[f]; do { o -= o >> 1; rest >>= 1; } while (rest > 1); often[f] = o; at = f; return; }
    }
    sum[now] = all + rest - (rest >> 1); at = f;
  }

  function next(coder) {
    let n = count[now], s = first[now];
    if (n === 1) { // one letter known here: that one again, or not
      high = letter[at] > 63 ? 8 : 0; const k = (often[s] - 1) * 64 + hit + upOf[count[up[now]] - 1] + high + (letter[s] > 63 ? 16 : 0) + (run < 0 ? 32 : 0), odds = once[k];
      if (coder.same(odds, s)) { once[k] = odds + 128 - (odds + 32 >> 7); at = s; if (often[s] < 128) often[s]++; hit = 1; run++; const l = letter[s]; go(); return l; }
      once[k] = odds - (odds + 32 >> 7); sure = SURE[once[k] >> 10]; seen.fill(0); seen[letter[s]] = 1; hit = 0;
    } else {
      const all = sum[now], where = coder.where(all, s, n, null), end = s + n; let to = often[s];
      if (where < to) { coder.take(0, to); at = s; const l = letter[s]; hit = +(2 * to > all); run += hit; sum[now] = all + 4; if ((often[s] = to + 4) > MOST) halve(); go(); return l; }
      hit = 0;
      while (++s < end) if ((to += often[s]) > where) {
        coder.take(to - often[s], often[s]); const l = letter[s]; often[s] += 4; sum[now] = all + 4;
        if (often[s] > often[s - 1]) { swap(s, s - 1); s--; } at = s; if (often[s] > MOST) halve(); go(); return l; }
      coder.take(to, all - to); high = letter[at] > 63 ? 8 : 0; seen.fill(0); for (s = end - n; s < end; s++) seen[letter[s]] = 1;
    }
    for (;;) { // a new letter here: on to a shorter context, without the letters it can't be
      const known = n; do { fall++; now = up[now]; n = count[now]; } while (n === known);
      const m = n - known; let total = 0, i = 0; for (s = first[now]; i < m; s++) if (!seen[letter[s]]) { total += often[s]; left[i++] = s; }
      let k = 400, fresh = 1; if (n !== 256) { k = fewOf[m - 1] * 16 + (m < count[up[now]] - n) + 2 * (sum[now] < 11 * n) + 4 * (known > m) + high; const r = newSum[k] >> newShift[k]; newSum[k] -= r; fresh = r || 1; }
      const where = coder.where(total + fresh, 0, m, left);
      if (where < total) {
        let to = 0; for (i = 0; (to += often[left[i]]) <= where; i++); s = left[i]; coder.take(to - often[s], often[s]);
        if (newShift[k] < 7 && --newLeft[k] === 0) { newSum[k] <<= 1; newLeft[k] = 3 << newShift[k]++; }
        at = s; const l = letter[s]; sum[now] += 4; if ((often[s] += 4) > MOST) halve(); run = -ORDER - 1; learn(); return l;
      }
      coder.take(total, fresh); newSum[k] += total + fresh; for (i = 0; i < m; i++) seen[letter[left[i]]] = 1;
    }
  }
  function keep() {
    const a = contexts.map(x => x.slice(0, nContexts)), b = states.map(x => x.slice(0, nStates)), c = tables.map(x => x.slice()), t = text.slice(0, nText), was = [nContexts, nStates, nText, fall, run, hit, now, longest, at, sure, high];
    return () => { contexts.forEach((x, i) => x.set(a[i])); states.forEach((x, i) => x.set(b[i])); tables.forEach((x, i) => x.set(c[i])); text.set(t); [nContexts, nStates, nText, fall, run, hit, now, longest, at, sure, high] = was; };
  }
  return { next, keep, letter, often, full: () => Math.max(nContexts / CONTEXTS, nStates / STATES, nText / text.length) };
}
/** The packed bytes as a coder for textModel(): a range decoder. where(all): the place that is written there, out of `all`. */
function textReader(bytes) {
  let pos = 0, range = 0xFFFFFFFF, code = 0; while (pos < 4) code = (code << 8 | bytes[pos++]) >>> 0;
  const more = () => { while (range < 0x1000000) { code = (code << 8 | bytes[pos++]) >>> 0; range = (range << 8) >>> 0; } };
  return {
    where: all => code / (range = range / all >>> 0) >>> 0, take: (from, n) => { code -= from * range; range *= n; more(); },
    same: odds => { const b = (range >>> 14) * odds, yes = code < b; if (yes) range = b; else { code -= b; range -= b; } more(); return yes; } };
}
/** Common words stand in a packed text as one byte (the first 64) or two, and 1 before one makes its first letter a capital.
    words: the list, one a line. Returns (next letter, size) => step; step(ms) works on for about that long and returns the text as
    UTF-8 bytes once it is whole. */
function wordReader(words) {
  const list = words ? words.split('\n').map(w => new TextEncoder().encode(w)) : [];
  return (next, size) => {
    const out = new Uint8Array(size); let o = 0;
    return ms => { const end = performance.now() + ms; for (let turn = 1; o < size; turn++) {
      if (!(turn & 1023) && performance.now() > end) return null;
      let l = next(), big = false; if (l === 1) { big = true; l = next(); }
      if (l < 128) { out[o++] = l; continue; }
      const w = list[l < 192 ? l - 128 : 64 + (l - 192) * 128 + next() - 128], from = o; for (let i = 0; i < w.length; i++) out[o++] = w[i];
      if (big) out[from] -= 32;
    } return out; };
  };
}
