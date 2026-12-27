/* ---------- unpacking the page's texts (LZMA) ----------
   unlzma(src, size): the bytes behind a packed block (pack_lib.py, lzma_raw), size bytes long. The format is LZMA with lc 4, lp 0,
   pb 0, without a header or an end mark: about a fifth smaller than the DEFLATE used before v0.52, for blocks of any size, and
   it runs at once, without waiting for the browser. DecompressionStream can't do that, so it only unpacks what the start needs.
   Every "x = ...; p = P[x]; ..." line reads one bit with the odds kept at P[x]. It is written out each time on purpose: a function
   call per bit takes twice as long, and this loop runs over megabytes. Places in P: 0 literal or match, 12 repeated match, 24 to 60
   which repeat, 72 distance slot, 328 and 344 low distance bits, 460 and 980 lengths (new, repeated), 1500 literals. */
function unlzma(src, size) {
  const out = new Uint8Array(size), P = new Uint16Array(1500 + (768 << 4)).fill(1024);
  let range = 0xFFFFFFFF, code = 0, pos = 1, o = 0, st = 0, r0 = 0, r1 = 0, r2 = 0, r3 = 0, x = 0, p = 0, h = 0, b = 0;
  while (pos < 5) code = ((code << 8) | src[pos++]) >>> 0;
  while (o < size) {
    x = st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
    if (!b) {
      const at = 1500 + 768 * (o ? out[o - 1] >> 4 : 0); let m = 1;
      if (st >= 7) { let like = out[o - r0 - 1]; do { const t = (like >> 7) & 1; like = (like << 1) & 255; x = at + ((1 + t) << 8) + m; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } m = (m << 1) | b; if (t !== b) break; } while (m < 256); }
      while (m < 256) { x = at + m; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } m = (m << 1) | b; }
      out[o++] = m; st = st < 4 ? 0 : st < 10 ? st - 3 : st - 6; continue;
    }
    let len = 460, rep = 1;
    x = 12 + st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
    if (b) {
      x = 24 + st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
      if (!b) {
        x = 60 + st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
        if (!b) { st = st < 7 ? 9 : 11; out[o] = out[o - r0 - 1]; o++; continue; }
      } else {
        let d = r1;
        x = 36 + st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
        if (b) {
          x = 48 + st; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
          if (b) { d = r3; r3 = r2; } else d = r2;
          r2 = r1;
        }
        r1 = r0; r0 = d;
      }
      len = 980; st = st < 7 ? 8 : 11;
    } else { rep = 0; r3 = r2; r2 = r1; r1 = r0; st = st < 7 ? 7 : 10; }
    let n = 2, at = len + 2, end = 8, m = 1;
    x = len; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
    if (b) {
      x = len + 1; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; }
      if (b) { n = 18; at = len + 258; end = 256; } else { n = 10; at = len + 130; }
    }
    while (m < end) { x = at + m; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } m = (m << 1) | b; }
    n += m - end;
    if (!rep) {
      at = 72 + (n < 5 ? n - 2 : 3) * 64; m = 1;
      while (m < 64) { x = at + m; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } m = (m << 1) | b; }
      r0 = m - 64;
      if (r0 >= 4) {
        const slot = r0; let k = (slot >> 1) - 1, v = 0, s = 0; r0 = (2 | (slot & 1)) << k; at = 344 + r0 - slot;
        if (slot >= 14) {
          for (k -= 4; k > 0; k--) { range >>>= 1; if (code >= range) { code -= range; v = v * 2 + 1; } else v *= 2; if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } }
          r0 += v * 16; at = 328; k = 4;
        }
        for (m = 1; s < k; s++) { x = at + m; p = P[x]; h = (range >>> 11) * p; if (code < h) { range = h; P[x] = p + ((2048 - p) >>> 5); b = 0; } else { range -= h; code -= h; P[x] = p - (p >>> 5); b = 1; } if (range < 16777216) { range = (range << 8) >>> 0; code = ((code << 8) | src[pos++]) >>> 0; } m = (m << 1) | b; r0 += b << s; }
      }
    }
    let f = o - r0 - 1; for (n = Math.min(o + n, size); o < n;) out[o++] = out[f++];
  }
  return out;
}
