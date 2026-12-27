/* ---------- short code: packing a text very small ----------
   packSmall(text) -> bytes, unpackSmall(bytes) -> text, for the short code of a character (85-share.js). A character is a few
   kilobytes that look much like every other character, so the packer first reads SHARE_PRIME (names and a few characters,
   85-share-data.js) and only then the text: it already knows what usually comes next. That makes it a third of what DEFLATE gives.

   How: the text is written bit by bit with an arithmetic coder. SharePredictor says how likely a 1 is, from what followed the last
   0 to 6 letters, the last word and the last long repeat, weighed by how well each did so far. Packing and unpacking run the
   same predictor, so both must come to exactly the same numbers in every browser: only + - * /, no
   Math.exp or Math.log, whose last digits differ between browsers.

   Changing anything here or in 85-share-data.js makes all codes in people's chats unreadable. Then it has to be a new format:
   keep this one for reading and raise SHARE_FORMAT (85-share.js). tests/share.js holds codes that must stay readable. */
const SHARE_MAX = 300000; // longest text a code may hold, so that a made-up code can't keep the browser busy

/** 1 / (1 + e^-x), and its opposite as a table over 4096 steps. Made with plain arithmetic, see above. */
const shareSquash = x => { let y = 1 - Math.max(-12, Math.min(12, x)) / 4096; for (let i = 0; i < 12; i++) y *= y; return 1 / (1 + y); };
const shareStretch = () => shareStretch.t || (shareStretch.t = Float32Array.from({ length: 4096 }, (_, i) => {
  const want = (i + .5) / 4096; let lo = -9, hi = 9; for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; if (shareSquash(m) < want) lo = m; else hi = m; } return lo; }));
const shareHash = (a, b) => { let h = Math.imul(a + 1, 0x9E3779B1) ^ Math.imul(b + 0x1234567, 0x85EBCA6B); h ^= h >>> 15; h = Math.imul(h, 0x2C1B3C6D); return h ^ h >>> 13; };

class SharePredictor {
  constructor() {
    this.stretch = shareStretch();
    this.odds = new Float32Array(9 << 18).fill(.5); this.seen = new Uint8Array(9 << 18); // nine kinds of context, 2^18 places each
    this.weights = new Float32Array(17 * 19).fill(.18); // one set for every length of the current repeat
    this.context = new Int32Array(9); this.place = new Int32Array(9); this.input = new Float32Array(19);
    this.last = new Int32Array(7); this.word = 0; this.wordBefore = 0; this.key = 0; this.bits = 1; // bits: a 1, then the bits of this byte so far
    this.past = []; this.at = new Map(); this.repeat = 0; this.from = 0; // the last long repeat: how long, and what came after it
    this.newByte();
  }
  newByte() {
    let h = 0; this.context[0] = shareHash(0, 77); for (let i = 1; i < 7; i++) { h = shareHash(h, this.last[i - 1]); this.context[i] = shareHash(h, i + 77); }
    this.context[7] = shareHash(this.word, this.wordBefore); this.context[8] = shareHash(this.word, this.key);
  }
  /** How likely the next bit is a 1. */
  guess() {
    const { stretch, odds, seen, context, place, input, weights } = this; let sum = 0; this.set = (this.repeat ? Math.min(this.repeat, 15) + 1 : 0) * 19;
    for (let i = 0; i < 9; i++) {
      const j = place[i] = (i << 18) + (shareHash(context[i], this.bits) & 0x3FFFF), n = seen[j], p = odds[j];
      input[2 * i] = n ? stretch[Math.floor(p * 4096)] : 0; input[2 * i + 1] = n ? (p - .5) * (n > 3 ? 4 : n) : 0;
    }
    input[18] = 0;
    if (this.repeat) { const next = this.past[this.from] | 256, left = Math.clz32(this.bits) - 23; // bits of this byte still to come
      if (next >> left === this.bits) input[18] = (next >> (left - 1) & 1 ? 1 : -1) * Math.min(this.repeat, 24) / 4; else this.repeat = 0; }
    for (let i = 0; i < 19; i++) sum += weights[this.set + i] * input[i];
    return this.p = Math.max(1 / 4096, Math.min(4095 / 4096, shareSquash(sum)));
  }
  /** What the bit was. */
  learn(bit) {
    const { odds, seen, place, input, weights } = this, off = (bit - this.p) * .02;
    for (let i = 0; i < 19; i++) weights[this.set + i] += off * input[i];
    for (let i = 0; i < 9; i++) { const j = place[i], n = seen[j]; odds[j] = Math.max(.0003, Math.min(.9997, odds[j] + (bit - odds[j]) / (n + 1.5))); if (n < 30) seen[j] = n + 1; }
    this.bits = this.bits * 2 + bit; if (this.bits < 256) return;
    const c = this.bits & 255, { past, last } = this; this.bits = 1; last.copyWithin(1, 0, 6); last[0] = c; past.push(c);
    if (c >= 48 && c <= 57 || c >= 65 && c <= 90 || c >= 97 && c <= 122 || c > 127) this.word = shareHash(this.word, c);
    else { if (this.word) this.wordBefore = this.word; if (c === 34 || c === 58) this.key = this.wordBefore; this.word = 0; }
    if (this.repeat) { this.from++; this.repeat++; }
    const four = shareHash(shareHash(last[0], last[1]), shareHash(last[2], last[3])), was = this.at.get(four);
    if (!this.repeat && was !== undefined) { this.from = was; this.repeat = 1; while (this.repeat < 32 && past[was - 1 - this.repeat] === past[past.length - 1 - this.repeat]) this.repeat++; }
    this.at.set(four, past.length); this.newByte();
  }
  read(bytes) { for (const c of bytes) for (let i = 7; i >= 0; i--) { this.guess(); this.learn(c >> i & 1); } return this; }
}
const sharePrimed = () => new SharePredictor().read(new TextEncoder().encode(SHARE_PRIME));

/* The coder keeps the range [lo, hi]; every bit takes its share of it, and leading bytes that no longer change are written out. */
const shareSplit = (lo, hi, p) => lo + Math.floor((hi - lo) * Math.floor(p * 65536) / 65536);
function packSmall(text) {
  const bytes = new TextEncoder().encode(text), n = bytes.length, out = [n >> 16, n >> 8 & 255, n & 255], m = sharePrimed(); let lo = 0, hi = 0xFFFFFFFF;
  if (n > SHARE_MAX) throw new Error('This character is too long for a short code.');
  for (const c of bytes) for (let i = 7; i >= 0; i--) {
    const bit = c >> i & 1, mid = shareSplit(lo, hi, m.guess()); if (bit) hi = mid; else lo = mid + 1; m.learn(bit);
    while ((lo ^ hi) >>> 24 === 0) { out.push(hi >>> 24); lo = lo << 8 >>> 0; hi = (hi << 8 | 255) >>> 0; }
  }
  out.push(hi >>> 24, hi >>> 16 & 255, hi >>> 8 & 255, hi & 255); return Uint8Array.from(out);
}
function unpackSmall(bytes) {
  const n = bytes[0] << 16 | bytes[1] << 8 | bytes[2], out = new Uint8Array(n > SHARE_MAX ? 0 : n), m = sharePrimed(); let lo = 0, hi = 0xFFFFFFFF, x = 0, at = 3;
  if (!(n <= SHARE_MAX)) throw new Error('This short code is damaged.');
  const next = () => { x = (x << 8 | (bytes[at++] || 0)) >>> 0; }; for (let i = 0; i < 4; i++) next();
  for (let k = 0; k < n; k++) { let c = 0; for (let i = 0; i < 8; i++) {
    const mid = shareSplit(lo, hi, m.guess()), bit = x <= mid ? 1 : 0; if (bit) hi = mid; else lo = mid + 1; m.learn(bit); c = c << 1 | bit;
    while ((lo ^ hi) >>> 24 === 0) { lo = lo << 8 >>> 0; hi = (hi << 8 | 255) >>> 0; next(); }
  } out[k] = c; }
  return new TextDecoder().decode(out);
}
