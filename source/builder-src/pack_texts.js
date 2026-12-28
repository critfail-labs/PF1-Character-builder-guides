/* Packs texts for the page, and unpacks them again. Used by pack_lib.py; the model and the reader are the page's own (src/00-unpack.js).

     node pack_texts.js pack|unpack < in > out

   in: one line of JSON { words, sizes }, then the blocks one after the other. words: the common words (choose_words in pack_lib.py),
   one a line, or ''. sizes: the bytes of each block here; to unpack, [bytes, bytes unpacked]. The first block is the phrase book: the
   others start from the model that has read it (0 bytes: no book). out: { sizes } in one line, then the blocks. */
const fs = require('fs'), path = require('path');
const { textModel, textReader, wordReader } = new Function(fs.readFileSync(path.join(__dirname, 'src', '00-unpack.js'), 'utf8') + ';return { textModel, textReader, wordReader };')();

/** The coder that packs: it knows the letter to come (want) and writes where the model has it. */
function textWriter(model) {
  const out = [], { letter, often } = model; let low = 0, range = 0xFFFFFFFF, want = 0, last = -1, full = 0;
  const shift = () => { // a byte is written when no carry can change it any more
    if (low < 0xFF000000 || low > 0xFFFFFFFF) { const carry = +(low > 0xFFFFFFFF); if (last >= 0) out.push(last + carry & 255); for (; full; full--) out.push(255 + carry & 255); last = Math.floor(low / 0x1000000) & 255; } else full++;
    low = (low % 0x1000000) * 256; };
  const more = () => { while (range < 0x1000000) { range = (range << 8) >>> 0; shift(); } };
  return {
    want: l => { want = l; }, take: (from, n) => { low += from * range; range *= n; more(); },
    where: (all, s, n, list) => { range = range / all >>> 0; let to = 0; for (let i = 0; i < n; i++) { const k = list ? list[i] : s + i; if (letter[k] === want) break; to += often[k]; } return to; },
    same: (odds, s) => { const b = (range >>> 14) * odds, yes = letter[s] === want; if (yes) range = b; else { low += b; range -= b; } more(); return yes; },
    end: () => { for (let i = 0; i < 5; i++) shift(); while (out.length && !out[out.length - 1]) out.pop(); return Buffer.from(out); } }; // reading past the end gives 0 again
}
/** Text to letters for the model: the other direction of wordReader(). */
function wordWriter(words) {
  const code = new Map((words ? words.split('\n') : []).map((w, i) => [w, i < 64 ? [128 + i] : [192 + (i - 64 >> 7), 128 + (i - 64 & 127)]]));
  return text => { const out = []; let at = 0; const plain = to => { for (; at < to; at++) { const c = text.charCodeAt(at); if (c < 2 || c > 127) throw new Error('No word for the character ' + text[at]); out.push(c); } };
    for (const m of text.matchAll(/[A-Za-z]+|[^\x00-\x7f]/gu)) {
      const w = m[0], big = /^[A-Z][a-z]+$/.test(w), c = code.get(big ? w[0].toLowerCase() + w.slice(1) : w); if (!c) continue;
      plain(m.index); if (big) out.push(1); out.push(...c); at = m.index + w.length; }
    plain(text.length); return out; };
}

const input = fs.readFileSync(0), line = input.indexOf(10), { words, sizes } = JSON.parse(input.subarray(0, line)), packing = process.argv[2] === 'pack';
const model = textModel(), start = model.keep(), read = wordReader(words), write = wordWriter(words); let pos = line + 1, bring = start;
const blocks = sizes.map(s => { const n = packing ? s : s[0]; pos += n; return [input.subarray(pos - n, pos), packing ? s : s[1]]; });
const unpack = (z, size) => { const coder = textReader(z), raw = read(() => model.next(coder), size)(Infinity); if (model.full() > 0.9) throw new Error('A block is too big for the model (src/00-unpack.js)'); return raw; };
const pack = raw => { const coder = textWriter(model); for (const l of write(raw.toString('utf8'))) { coder.want(l); model.next(coder); } return coder.end(); };
const out = blocks.map(([b, size], i) => {
  if (!size) return Buffer.alloc(0);
  bring(); const made = packing ? pack(b) : unpack(b, size); if (i === 0) bring = model.keep();
  if (packing) { const keep = i ? bring : start; keep(); if (Buffer.compare(Buffer.from(unpack(made, size)), b)) throw new Error('A block does not come back as it was'); }
  return made; });
fs.writeSync(1, JSON.stringify({ sizes: out.map(b => b.length) }) + '\n'); const all = Buffer.concat(out); for (let i = 0; i < all.length;) { try { i += fs.writeSync(1, all, i); } catch (e) { if (e.code !== 'EAGAIN') throw e; } }
