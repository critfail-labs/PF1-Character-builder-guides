/* ---------- Story tab: backstory and character art ----------
   C.backstory  plain text (typed, pasted, or read from a .txt / .md / .docx / .html / .rtf file)
   C.art        the character's picture as a data URL (resized to at most ART_MAX px on the long side, so a save stays
                small: about 100-300 KB), or ''. C.artW / C.artH: its size after resizing, for the token crop.
   C.token      how the token is cut from the picture: { x, y } = the centre of the circle as a fraction of the picture,
                zoom (1 = the circle just fits the short side), ring (border width, % of the radius), color (border colour).
   C.token also holds style (a TOKEN_STYLES id), shine (metal shading) and label (name ribbon).
   The token is never stored as an image: every preview, the sheet and the PNG file (Make token) are drawn on a canvas
   by tokenDraw() from the picture and C.token, so they always match. The PNG also goes into the Roll20 file.
   Pictures come in by the file button, by dropping a file on the Story tab, or by pasting (Ctrl+V) on the tab. */
const ART_MAX = 1024, ART_BIG = 400000, TOKEN_PX = 512;
const storyName = (c = C) => charFileName(c).replace(/\.json$/, '');
const storyHas = (c = C) => !!(String(c.backstory || '').trim() || c.art);
/* Loading a guide build or a quick start keeps the backstory and picture (they belong to the character idea, not the
   build); New blank starts over without them. */
const STORY_KEYS = ['backstory', 'art', 'artW', 'artH', 'token'];
function keepStory(c, old) { keepProfile(c, old); /* and its profile, 58-character-profiles.js */ if (old && storyHas(old)) for (const k of STORY_KEYS) c[k] = old[k]; return c; }

/* ----- reading files ----- */
/** A picture file -> { url, w, h }, resized to ART_MAX and re-encoded (WebP, else JPEG; PNG kept when it has see-through parts and WebP isn't available). */
async function artFromFile(file) {
  const src = URL.createObjectURL(file);
  try {
    const img = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('This file is not a picture the browser can open.')); i.src = src; });
    const enc = max => { const s = Math.min(1, max / Math.max(img.naturalWidth, img.naturalHeight)); const w = Math.max(1, Math.round(img.naturalWidth * s)), h = Math.max(1, Math.round(img.naturalHeight * s));
      const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d'); g.drawImage(img, 0, 0, w, h);
      let url = cv.toDataURL('image/webp', 0.85);
      if (!url.startsWith('data:image/webp')) { const px = g.getImageData(0, 0, w, h).data; let clear = false; for (let i = 3; i < px.length; i += 4) if (px[i] < 250) { clear = true; break; }
        url = clear ? cv.toDataURL('image/png') : cv.toDataURL('image/jpeg', 0.85); }
      return { url, w, h }; };
    let a = enc(ART_MAX); if (a.url.length > ART_BIG) a = enc(768); if (a.url.length > ART_BIG) a = enc(512);
    return a;
  } finally { URL.revokeObjectURL(src); }
}
/** A backstory file -> plain text. Word (.docx) is read from its document.xml; web pages and RTF lose their formatting. */
async function storyTextFromFile(file) {
  const n = lc(file.name || '');
  if (/\.docx$/.test(n)) return docxText(new Uint8Array(await file.arrayBuffer()));
  if (/\.(doc|pdf|odt|pages)$/.test(n)) throw new Error('The builder can read Word .docx, text and web page files. In Word or Google Docs, use Save as / Download as .docx or .txt, or copy the text and paste it into the box.');
  const t = await file.text();
  if (/\.html?$/.test(n) || /^\s*<(!doctype|html)/i.test(t)) { const d = new DOMParser().parseFromString(t, 'text/html'); d.querySelectorAll('script,style').forEach(x => x.remove());
    d.querySelectorAll('br').forEach(x => x.replaceWith('\n')); d.querySelectorAll('p,div,h1,h2,h3,h4,li,tr').forEach(x => x.append('\n'));
    return tidyStory(d.body ? d.body.textContent : ''); }
  if (/\.rtf$/.test(n) || /^\{\\rtf/.test(t)) return tidyStory(rtfText(t));
  return tidyStory(t);
}
const tidyStory = t => String(t).replace(/\r\n?/g, '\n').replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
// RTF: the text with control words and groups such as the font table removed. Plain wording only; tables and pictures are dropped.
function rtfText(t) {
  t = t.replace(/\{\\\*[^{}]*(\{[^{}]*\}[^{}]*)*\}/g, '').replace(/\{\\(fonttbl|colortbl|stylesheet|info|pict)[\s\S]*?\}\s*\}/g, '');
  return t.replace(/\\par[d]?\b ?/g, '\n').replace(/\\line\b ?/g, '\n').replace(/\\tab\b ?/g, '\t').replace(/\\'([0-9a-f]{2})/gi, (_, h) => String.fromCharCode(parseInt(h, 16)))
    .replace(/\\u(-?\d+)\??/g, (_, d) => String.fromCharCode((+d + 65536) % 65536)).replace(/\\[a-z]+-?\d* ?/gi, '').replace(/\\([{}\\])/g, '$1').replace(/[{}]/g, '');
}
/* .docx is a zip: find word/document.xml in the central directory, inflate it (DecompressionStream, built into the
   browser), and turn paragraphs, tabs and line breaks into text. */
async function docxText(b) {
  const v = new DataView(b.buffer, b.byteOffset, b.byteLength); let e = b.length - 22;
  while (e >= 0 && v.getUint32(e, true) !== 0x06054b50) e--;
  if (e < 0) throw new Error('This .docx file looks damaged.');
  let p = v.getUint32(e + 16, true); const n = v.getUint16(e + 10, true);
  for (let i = 0; i < n; i++) {
    const meth = v.getUint16(p + 10, true), size = v.getUint32(p + 20, true), nl = v.getUint16(p + 28, true), xl = v.getUint16(p + 30, true), cl = v.getUint16(p + 32, true), off = v.getUint32(p + 42, true);
    const name = new TextDecoder().decode(b.subarray(p + 46, p + 46 + nl));
    if (name === 'word/document.xml') {
      const start = off + 30 + v.getUint16(off + 26, true) + v.getUint16(off + 28, true), raw = b.subarray(start, start + size);
      const xml = meth === 0 ? new TextDecoder().decode(raw) : await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();
      const d = new DOMParser().parseFromString(xml, 'application/xml'), W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main';
      const paras = [...d.getElementsByTagNameNS(W, 'p')].map(pp => { let s = ''; const walk = x => { for (const k of x.childNodes) { if (k.namespaceURI === W && k.localName === 't') s += k.textContent; else if (k.namespaceURI === W && k.localName === 'tab') s += '\t'; else if (k.namespaceURI === W && (k.localName === 'br' || k.localName === 'cr')) s += '\n'; else if (k.namespaceURI === W && k.localName === 'p') continue; else if (k.childNodes && k.childNodes.length) walk(k); } }; walk(pp); return s; });
      return tidyStory(paras.join('\n\n'));
    }
    p += 46 + nl + xl + cl;
  }
  throw new Error('No text found in this .docx file.');
}

/* ----- token: drawn on a canvas (previews, sheet, PNG file) ----- */
/* Border styles. pad = room kept outside the ring for parts that stick out (teeth, spikes), as a share of the radius.
   shape 'hex' makes a hexagon token. band(g, k) replaces the plain band; draw(g, k) paints over it; k = { cx, R: outer radius, r: inner radius, w: band width, m: middle
   radius, col, light, dark, fill(paint) }. Adding a style is one entry here. */
const TOKEN_STYLES = [
  { id: 'plain', n: 'Plain ring' },
  { id: 'double', n: 'Double ring', draw: (g, k) => { g.lineWidth = Math.max(1, k.w * 0.18); g.strokeStyle = k.dark; circ(g, k, k.m); g.stroke(); } },
  { id: 'beaded', n: 'Beads', draw: (g, k) => { const n = Math.max(12, Math.round(2 * Math.PI * k.m / (k.w * 0.95))); for (let i = 0; i < n; i++) { const [x, y] = polar(k, k.m, i / n); dot(g, x, y, k.w * 0.4, k.light, k.dark); } } },
  { id: 'studded', n: 'Studded metal', shine: true, draw: (g, k) => { for (let i = 0; i < 12; i++) { const [x, y] = polar(k, k.m, i / 12); dot(g, x, y, k.w * 0.24, '#f4f0e6', '#0009'); } } },
  { id: 'rope', n: 'Rope', draw: (g, k) => { const n = Math.round(2 * Math.PI * k.m / (k.w * 0.55)); g.lineWidth = Math.max(1, k.w * 0.16); g.lineCap = 'round';
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, a2 = a + 0.6 * k.w / k.m; g.strokeStyle = i % 2 ? k.dark : k.light; g.beginPath(); g.moveTo(k.cx + Math.cos(a) * (k.r + 1), k.cx + Math.sin(a) * (k.r + 1)); g.lineTo(k.cx + Math.cos(a2) * (k.R - 1), k.cx + Math.sin(a2) * (k.R - 1)); g.stroke(); } } },
  { id: 'dial', n: 'Dial ticks', draw: (g, k) => { g.strokeStyle = k.dark; for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, long = i % 5 === 0; g.lineWidth = Math.max(1, k.w * (long ? 0.14 : 0.07)); g.beginPath(); g.moveTo(k.cx + Math.cos(a) * (k.R - k.w * 0.1), k.cx + Math.sin(a) * (k.R - k.w * 0.1)); g.lineTo(k.cx + Math.cos(a) * (k.R - k.w * (long ? 0.85 : 0.5)), k.cx + Math.sin(a) * (k.R - k.w * (long ? 0.85 : 0.5))); g.stroke(); } } },
  { id: 'dashed', n: 'Banded', draw: (g, k) => { g.lineWidth = k.w; g.strokeStyle = k.dark; for (let i = 0; i < 16; i += 2) { g.beginPath(); g.arc(k.cx, k.cx, k.m, i / 16 * Math.PI * 2, (i + 1) / 16 * Math.PI * 2); g.stroke(); } } },
  { id: 'scallop', n: 'Scalloped', pad: 0.07, band: (g, k) => { const n = 18, b = k.R * 0.07; g.beginPath(); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, [x, y] = [k.cx + Math.cos(a + Math.PI / n) * k.R, k.cx + Math.sin(a + Math.PI / n) * k.R]; g.moveTo(x + b * 1.3, y); g.arc(x, y, b * 1.3, 0, Math.PI * 2); } k.fill(); ring(g, k); } },
  { id: 'gear', n: 'Gear', pad: 0.1, band: (g, k) => { const n = 20, o = k.R + k.R * 0.1, path = new Path2D(); for (let i = 0; i < n * 4; i++) { const a = i / (n * 4) * Math.PI * 2, rr = (i % 4 === 1 || i % 4 === 2) ? o : k.R; path[i ? 'lineTo' : 'moveTo'](k.cx + Math.cos(a) * rr, k.cx + Math.sin(a) * rr); } path.closePath(); path.moveTo(k.cx + k.r, k.cx); path.arc(k.cx, k.cx, k.r, 0, Math.PI * 2, true); k.fill(path); } },
  { id: 'spikes', n: 'Thorns', pad: 0.14, band: (g, k) => { const n = 16, o = k.R + k.R * 0.14, path = new Path2D(); for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, rr = i % 2 ? k.R - k.w * 0.2 : o; path[i ? 'lineTo' : 'moveTo'](k.cx + Math.cos(a) * rr, k.cx + Math.sin(a) * rr); } path.closePath(); path.moveTo(k.cx + k.r, k.cx); path.arc(k.cx, k.cx, k.r, 0, Math.PI * 2, true); k.fill(path); } },
  { id: 'laurel', n: 'Laurel', draw: (g, k) => { const n = 22; for (let s = 0; s < 2; s++) for (let i = 0; i < n; i++) { if (i === 0 || i === n - 1) continue; const a = Math.PI / 2 + (s ? 1 : -1) * (i / n) * Math.PI, x = k.cx + Math.cos(a) * k.m, y = k.cx + Math.sin(a) * k.m;
    for (const side of [-1, 1]) { g.save(); g.translate(x, y); g.rotate(a + Math.PI / 2 + side * 0.7 * (s ? -1 : 1)); g.beginPath(); g.ellipse(0, 0, k.w * 0.55, k.w * 0.2, 0, 0, Math.PI * 2); g.fillStyle = k.light; g.fill(); g.lineWidth = 1; g.strokeStyle = k.dark; g.stroke(); g.restore(); } } } },
  { id: 'stars', n: 'Stars', draw: (g, k) => { for (let i = 0; i < 12; i++) { const [x, y] = polar(k, k.m, i / 12); star(g, x, y, k.w * 0.38, i % 3 ? k.light : '#fff6cc'); } } },
  { id: 'gems', n: 'Gems', shine: true, draw: (g, k) => { const [cr, cg, cb] = hexRgb(k.col), gem = cr > cg * 1.5 && cr > cb * 1.5 ? '#2e86c1' : '#c0392b';
    for (let i = 0; i < 4; i++) { const [x, y] = polar(k, k.m, i / 4 - 0.25), s = k.w * 0.62; g.beginPath(); g.moveTo(x, y - s); g.lineTo(x + s * 0.7, y); g.lineTo(x, y + s); g.lineTo(x - s * 0.7, y); g.closePath(); g.fillStyle = gem; g.fill(); g.lineWidth = Math.max(1, k.w * 0.08); g.strokeStyle = '#0008'; g.stroke(); dot(g, x - s * 0.18, y - s * 0.3, s * 0.15, '#fffc', null); } } },
  { id: 'arcane', n: 'Arcane runes', draw: (g, k) => { g.strokeStyle = k.light; g.lineWidth = Math.max(1, k.w * 0.09); g.lineCap = 'round'; const n = 24;
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, h = k.w * 0.3, seed = (i * 7919) % 5; g.save(); g.translate(k.cx + Math.cos(a) * k.m, k.cx + Math.sin(a) * k.m); g.rotate(a + Math.PI / 2); g.beginPath();
      g.moveTo(0, -h); g.lineTo(0, h); if (seed & 1) { g.moveTo(0, -h); g.lineTo(h * 0.6, -h * 0.3); } if (seed & 2) { g.moveTo(-h * 0.6, h * 0.2); g.lineTo(0, -h * 0.2); } if (seed === 4) { g.moveTo(-h * 0.5, h); g.lineTo(h * 0.5, h); } g.stroke(); g.restore(); }
    g.lineWidth = Math.max(1, k.w * 0.06); circ(g, k, k.R - k.w * 0.12); g.stroke(); circ(g, k, k.r + k.w * 0.12); g.stroke(); } },
  { id: 'bevel', n: 'Bevelled metal', shine: true, draw: (g, k) => { const hi = g.createLinearGradient(0, 0, 2 * k.cx, 2 * k.cx); hi.addColorStop(0, '#fffc'); hi.addColorStop(1, '#0008'); const lo = g.createLinearGradient(0, 0, 2 * k.cx, 2 * k.cx); lo.addColorStop(0, '#0008'); lo.addColorStop(1, '#fffa');
    g.lineWidth = Math.max(1, k.w * 0.22); g.strokeStyle = hi; circ(g, k, k.R - k.w * 0.12); g.stroke(); g.strokeStyle = lo; circ(g, k, k.r + k.w * 0.12); g.stroke(); } },
  { id: 'wood', n: 'Wood', draw: (g, k) => { g.lineWidth = Math.max(1, k.w * 0.06); for (let i = 0; i < 9; i++) { g.strokeStyle = i % 2 ? k.dark + '99' : k.light + '66'; const rr = k.r + k.w * (0.1 + 0.8 * i / 8), a0 = rnd(i) * 6.28; g.beginPath(); g.arc(k.cx, k.cx, rr, a0, a0 + 2 + rnd(i + 9) * 3.5); g.stroke(); }
    for (let i = 0; i < 6; i++) { const [x, y] = polar(k, k.r + k.w * (0.3 + 0.4 * rnd(i + 20)), rnd(i + 30)); g.beginPath(); g.ellipse(x, y, k.w * 0.22, k.w * 0.12, rnd(i) * 3, 0, 6.29); g.strokeStyle = k.dark; g.stroke(); } } },
  { id: 'stone', n: 'Stone blocks', draw: (g, k) => { const n = 14; for (let i = 0; i < n; i++) { g.beginPath(); g.arc(k.cx, k.cx, k.R, i / n * 6.283, (i + 1) / n * 6.283); g.arc(k.cx, k.cx, k.r, (i + 1) / n * 6.283, i / n * 6.283, true); g.closePath(); g.fillStyle = i % 2 ? '#ffffff22' : '#00000022'; g.fill(); g.lineWidth = Math.max(1, k.w * 0.1); g.strokeStyle = k.dark; g.stroke(); }
    for (let i = 0; i < 18; i++) { const [x, y] = polar(k, k.r + k.w * (0.2 + 0.6 * rnd(i + 3)), rnd(i + 7)); dot(g, x, y, Math.max(0.6, k.w * 0.05), k.dark + '88', null); } } },
  { id: 'vines', n: 'Vines', draw: (g, k) => { g.strokeStyle = k.light; g.lineWidth = Math.max(1, k.w * 0.14); g.beginPath(); for (let i = 0; i <= 360; i++) { const a = i / 360 * 6.283, rr = k.m + Math.sin(a * 14) * k.w * 0.28; g[i ? 'lineTo' : 'moveTo'](k.cx + Math.cos(a) * rr, k.cx + Math.sin(a) * rr); } g.stroke();
    for (let i = 0; i < 28; i++) { const a = (i + 0.25) / 28 * 6.283, rr = k.m + (i % 2 ? -1 : 1) * k.w * 0.22; g.save(); g.translate(k.cx + Math.cos(a) * rr, k.cx + Math.sin(a) * rr); g.rotate(a + (i % 2 ? 2.2 : 0.9)); g.beginPath(); g.ellipse(0, 0, k.w * 0.3, k.w * 0.13, 0, 0, 6.29); g.fillStyle = k.light; g.fill(); g.lineWidth = 1; g.strokeStyle = k.dark; g.stroke(); g.restore(); } } },
  { id: 'twist', n: 'Celtic twist', draw: (g, k) => { for (const [ph, col] of [[0, k.dark], [Math.PI, k.light]]) { g.strokeStyle = col; g.lineWidth = Math.max(1, k.w * 0.22); g.beginPath(); for (let i = 0; i <= 720; i++) { const a = i / 720 * 6.283, rr = k.m + Math.sin(a * 18 + ph) * k.w * 0.25; g[i ? 'lineTo' : 'moveTo'](k.cx + Math.cos(a) * rr, k.cx + Math.sin(a) * rr); } g.stroke(); } } },
  { id: 'flames', n: 'Flames', pad: 0.13, band: (g, k) => { const n = 22, o = k.R * 0.13, p = new Path2D(); for (let i = 0; i < n; i++) { const a0 = i / n * 6.283, a1 = (i + 1) / n * 6.283, am = (a0 + a1) / 2, tip = k.R + o * (0.55 + 0.45 * rnd(i)), at = am + 0.08;
      const P = (a, r) => [k.cx + Math.cos(a) * r, k.cx + Math.sin(a) * r]; if (!i) p.moveTo(...P(a0, k.R - 1)); p.quadraticCurveTo(...P(a0 + (a1 - a0) * 0.2, k.R + o * 0.5), ...P(at, tip)); p.quadraticCurveTo(...P(a1 - (a1 - a0) * 0.3, k.R + o * 0.2), ...P(a1, k.R - 1)); }
    p.closePath(); p.moveTo(k.cx + k.r, k.cx); p.arc(k.cx, k.cx, k.r, 0, Math.PI * 2, true); const gr = g.createRadialGradient(k.cx, k.cx, k.r, k.cx, k.cx, k.R + o); gr.addColorStop(0, k.dark); gr.addColorStop(0.45, k.col); gr.addColorStop(1, '#ffe28a'); g.fillStyle = gr; g.fill(p, 'evenodd'); } },
  { id: 'hex', n: 'Hexagon', shape: 'hex' },
];
const TOKEN_COLORS = [['#b8860b', 'Gold'], ['#a8acb4', 'Silver'], ['#8c5a2b', 'Bronze'], ['#4a4f57', 'Iron'], ['#7a1f1f', 'Red'], ['#2f5d8a', 'Blue'], ['#2e6b3a', 'Green'], ['#5a3e8a', 'Purple'], ['#1d1d1d', 'Black'], ['#eeeeee', 'White']];
const tokenOf = c => Object.assign({ x: 0.5, y: 0.35, zoom: 1, ring: 12, color: '#b8860b', style: 'plain', shine: true, label: false }, (c || C).token || {});
const tokStyle = id => TOKEN_STYLES.find(s => s.id === id) || TOKEN_STYLES[0];
const hexRgb = h => { const m = /^#?([0-9a-f]{6})$/i.exec(h || '') ; const n = m ? parseInt(m[1], 16) : 0x888888; return [n >> 16, (n >> 8) & 255, n & 255]; };
const shade = (h, f) => '#' + hexRgb(h).map(v => Math.round(f > 0 ? v + (255 - v) * f : v * (1 + f)).toString(16).padStart(2, '0')).join('');
const circ = (g, k, r) => { g.beginPath(); g.arc(k.cx, k.cx, r, 0, Math.PI * 2); };
const rnd = i => { const x = Math.sin(i * 12.9898 + 4.1) * 43758.5453; return x - Math.floor(x); }; // the same "random" numbers every time
/** The token's outline at radius r: a circle, or a flat-topped hexagon for shape 'hex'. */
function tokOutline(shape, cx, r, p = new Path2D(), ccw = false) {
  if (shape !== 'hex') { p.moveTo(cx + r, cx); p.arc(cx, cx, r, 0, Math.PI * 2, ccw); return p; }
  for (let i = 0; i <= 6; i++) { const a = (ccw ? -i : i) * Math.PI / 3; p[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * r, cx + Math.sin(a) * r); } p.closePath(); return p;
}
const polar = (k, r, t) => [k.cx + Math.cos(t * Math.PI * 2) * r, k.cx + Math.sin(t * Math.PI * 2) * r];
function dot(g, x, y, r, f, s) { g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fillStyle = f; g.fill(); if (s) { g.lineWidth = Math.max(1, r * 0.25); g.strokeStyle = s; g.stroke(); } }
function star(g, x, y, r, f) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.closePath(); g.fillStyle = f; g.fill(); }
function ring(g, k) { const p = tokOutline(k.shape, k.cx, k.R); tokOutline(k.shape, k.cx, k.r, p, true); k.fill(p); }
/** Where the picture sits in a circle d wide: [width, height, left, top] in px (centre x, y of the picture, zoom). */
function tokenFit(d, tk, w, h) {
  const s = d / Math.min(w, h) * Math.max(1, +tk.zoom || 1), W = w * s, H = h * s;
  const cx = Math.min(1 - d / 2 / W, Math.max(d / 2 / W, +tk.x)), cy = Math.min(1 - d / 2 / H, Math.max(d / 2 / H, +tk.y));
  return [W, H, d / 2 - cx * W, d / 2 - cy * H];
}
/** Draws the token d px square onto g (picture in a circle, border style, optional name ribbon). */
function tokenDraw(g, d, img, c = C, styleId) {
  const tk = tokenOf(c), st = tokStyle(styleId || tk.style), cx = d / 2, R = cx * (1 - (st.pad || 0)) - 1;
  const w = Math.max(st.band || st.draw ? R * 0.06 : 0, R * (+tk.ring || 0) / 100), r = R - w;
  g.clearRect(0, 0, d, d);
  const [W, H, L, T] = tokenFit(2 * R, tk, c.artW || img.naturalWidth, c.artH || img.naturalHeight);
  g.save(); g.clip(tokOutline(st.shape, cx, R - 0.5)); g.drawImage(img, cx - R + L, cx - R + T, W, H); g.restore();
  if (w <= 0) return;
  const col = tk.color, shine = tk.shine || st.shine;
  const paint = () => { if (!shine) return col; const gr = g.createLinearGradient(0, 0, d, d); gr.addColorStop(0, shade(col, 0.55)); gr.addColorStop(0.45, col); gr.addColorStop(0.55, shade(col, -0.25)); gr.addColorStop(1, shade(col, 0.25)); return gr; };
  const k = { cx, R, r, w, m: (R + r) / 2, col, shape: st.shape, light: shade(col, 0.45), dark: shade(col, -0.55), fill: p => { g.fillStyle = paint(); if (p) g.fill(p, 'evenodd'); else g.fill('evenodd'); } };
  if (st.band) st.band(g, k); else ring(g, k);
  if (st.draw) { g.save(); st.draw(g, k); g.restore(); }
  g.lineWidth = Math.max(1, d / 256); g.strokeStyle = '#0007'; g.stroke(tokOutline(st.shape, cx, r));
  if (tk.label && c.name) { // name ribbon across the bottom
    const bw = d * 0.78, bh = d * 0.15, by = cx + R * 0.58, txt = String(c.name).replace(/:.*$/, '').trim();
    g.beginPath(); g.moveTo(cx - bw / 2 - bh * 0.35, by + bh / 2); g.lineTo(cx - bw / 2, by); g.lineTo(cx + bw / 2, by); g.lineTo(cx + bw / 2 + bh * 0.35, by + bh / 2); g.lineTo(cx + bw / 2, by + bh); g.lineTo(cx - bw / 2, by + bh); g.closePath();
    g.fillStyle = paint(); g.fill(); g.lineWidth = Math.max(1, d / 200); g.strokeStyle = k.dark; g.stroke();
    const lum = hexRgb(col).reduce((s, v, i) => s + v * [0.3, 0.59, 0.11][i], 0); let fs = bh * 0.62;
    g.font = `bold ${fs}px Georgia,serif`; while (g.measureText(txt).width > bw * 0.92 && fs > 6) { fs -= 1; g.font = `bold ${fs}px Georgia,serif`; }
    g.fillStyle = lum > 150 ? '#1a1a1a' : '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, cx, by + bh / 2 + 1);
  }
}
/* The picture as an Image, decoded once and reused until C.art changes. */
const ARTIMG = { src: '', img: null, wait: null };
function artImage(c = C) {
  if (!c.art) return Promise.resolve(null);
  if (ARTIMG.src === c.art && ARTIMG.img) return Promise.resolve(ARTIMG.img);
  if (ARTIMG.src !== c.art || !ARTIMG.wait) { ARTIMG.src = c.art; ARTIMG.img = null; ARTIMG.wait = new Promise(ok => { const i = new Image(); i.onload = () => { if (ARTIMG.src === i.src) ARTIMG.img = i; ok(i); }; i.onerror = () => ok(null); i.src = c.art; }); }
  return ARTIMG.wait;
}
/** A token canvas for a page: drawn by paintTokens() after each render. */
const tokenTag = (d, cls = '', more = '') => `<canvas class="tok ${cls}" data-tokpaint="${d}" style="width:${d}px;height:${d}px" ${more}></canvas>`;
function paintTokens(root = document) {
  const list = [...root.querySelectorAll('canvas[data-tokpaint]')]; if (!list.length || !C.art) return;
  const go = img => { if (!img) return; const dpr = Math.min(3, window.devicePixelRatio || 1);
    for (const cv of list) { const d = +cv.dataset.tokpaint, px = Math.round(d * dpr); if (cv.width !== px) { cv.width = cv.height = px; } const g = cv.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.scale(px / d, px / d); tokenDraw(g, d, img, C, cv.dataset.style); } };
  if (ARTIMG.img && ARTIMG.src === C.art) go(ARTIMG.img); else artImage().then(go);
}
/** The token as a PNG data URL (TOKEN_PX square, see-through outside the circle). */
async function tokenPng(c = C) {
  const img = await artImage(c); if (!img) return '';
  const cv = document.createElement('canvas'); cv.width = cv.height = TOKEN_PX; tokenDraw(cv.getContext('2d'), TOKEN_PX, img, c);
  return cv.toDataURL('image/png');
}
/** Writes a data URL as a file in the characters folder when one is linked, else downloads it. Returns where it went. */
async function storyWriteOut(file, dataUrl) {
  const blob = await (await fetch(dataUrl)).blob(), dir = await slotDir(false);
  if (dir) { try { const h = await dir.getFileHandle(file, { create: true }); const w = await h.createWritable(); await w.write(blob); await w.close(); return `Saved <b>${esc(file)}</b> in your characters folder (${esc(dir.name)}).`; } catch (e) { } }
  downloadFile(file, blob);
  return `Downloaded <b>${esc(file)}</b> (look in your Downloads folder).`;
}
const artExt = u => (/^data:image\/(\w+)/.exec(u || '') || [, 'png'])[1].replace('jpeg', 'jpg');

/* ----- the tab ----- */
VIEWS.story = () => {
  const tk = tokenOf(), words = (String(C.backstory || '').match(/\S+/g) || []).length;
  const art = C.art ? `<div class="artbox"><img src="${esc(C.art)}" alt="Character art"></div>
    <div class="row"><label class="btn">Change picture…<input type="file" id="storyArt" accept="image/*" hidden></label><button class="btn" data-act="artSave">Save the picture as a file</button><button class="btn" data-act="artDel">Remove picture</button></div>`
    : `<div class="artbox empty" id="artDrop"><p><b>Drop a picture here</b>, paste one (Ctrl+V), or</p><label class="btn pri">Choose a picture…<input type="file" id="storyArt" accept="image/*" hidden></label><p class="small mut">JPG, PNG, WebP or GIF. It's shrunk to ${ART_MAX} px and saved inside the character file.</p></div>`;
  const tok = C.art ? `<div class="card"><h2>Token</h2>
   <div class="tokrow">${tokenTag(200, 'big', 'id="tokPrev" tabindex="0" title="Drag to move the picture inside the circle (or use the arrow keys)" aria-label="Token preview: drag or use the arrow keys to move the picture"')}
    <div class="tokctl"><label>Zoom <input type="range" data-p="token.zoom" min="1" max="4" step="0.05" value="${tk.zoom}" id="tokZoom"></label>
     <label>Border width <input type="range" data-p="token.ring" min="0" max="20" step="1" value="${tk.ring}" id="tokRing"></label>
     <div class="row tokcols">${TOKEN_COLORS.map(([v, n]) => `<button class="sw ${v === tk.color ? 'on' : ''}" data-act="tokColor" data-c="${v}" style="background:${v}" title="${n}" aria-label="${n} border"></button>`).join('')}<label title="Any colour"><input type="color" data-p="token.color" value="${tk.color}" aria-label="Any border colour"></label></div>
     <label class="small"><input type="checkbox" data-p="token.shine" ${tk.shine ? 'checked' : ''}> Metal shine</label> <label class="small"><input type="checkbox" data-p="token.label" ${tk.label ? 'checked' : ''}> Name ribbon</label>
     <div class="row"><button class="btn pri" data-act="tokSave">Make token</button><button class="btn" data-act="tokReset">Reset</button></div></div></div>
   <h3>Border</h3><div class="tokstyles" role="listbox" aria-label="Border style">${TOKEN_STYLES.map(st => `<button class="tokst ${st.id === tk.style ? 'on' : ''}" data-act="tokStyle" data-s="${st.id}" role="option" aria-selected="${st.id === tk.style}" title="${esc(st.n)}">${tokenTag(64, '', `data-style="${st.id}"`)}<span>${esc(st.n)}</span></button>`).join('')}</div>
   <p class="hint">Drag the picture in the big circle to move it, or click it and use the arrow keys (Shift for bigger steps). Make token saves "${esc(storyName())} token.png" (see-through corners, ${TOKEN_PX} px), ready for Roll20 or any virtual tabletop. The Roll20 file carries the picture and the token too.</p></div>` : '';
  return `<div class="cols"><div>
  <div class="card"><h2>Backstory</h2>
   <textarea data-p="backstory" id="storyText" class="story" placeholder="Where they're from, what they want, who they've lost… Type or paste it here, or upload a file.">${esc(C.backstory || '')}</textarea>
   <div class="row"><label class="btn">Upload a file…<input type="file" id="storyFile" accept=".txt,.md,.docx,.rtf,.html,.htm,text/plain" hidden></label><span class="small mut">${words ? words.toLocaleString() + ' words · ' : ''}Word (.docx), text, RTF or web page. From Google Docs: File › Download › .docx.</span></div>
   <p class="hint">Saved with the character. It goes on the last page of the sheet and into the Roll20 Bio &amp; Info tab.</p></div>
  </div><div>
  <div class="card"><h2>Character art</h2>${art}</div>
  ${tok}
  </div></div>`;
};

/* ----- events ----- */
async function takeArt(file) {
  if (!file || !/^image\//.test(file.type || '') && !/\.(png|jpe?g|webp|gif|bmp|avif)$/i.test(file.name || '')) return false;
  try { const a = await artFromFile(file); if (C.art) confirmReplace(); C.art = a.url; C.artW = a.w; C.artH = a.h; C.token = Object.assign(tokenOf(), { x: 0.5, y: a.h > a.w * 1.15 ? 0.35 : 0.5, zoom: 1 }); render(); }
  catch (e) { showRule(`<h3>Couldn't use that picture</h3><p>${esc(e.message)}</p>`); }
  return true;
}
async function takeStoryFile(file) {
  try { const t = await storyTextFromFile(file); if (!t) throw new Error('That file has no text in it.');
    const had = !!String(C.backstory || '').trim(); if (had) confirmReplace(); C.backstory = t; render();
    showRule(`<h3>Backstory added</h3><p>Read ${(t.match(/\S+/g) || []).length.toLocaleString()} words from <b>${esc(file.name)}</b>.</p>${had ? '<p class="small">It replaced the text that was there. <b>Undo replace</b> in the top bar brings that back.</p>' : ''}`); }
  catch (e) { showRule(`<h3>Couldn't read that file</h3><p>${esc(e.message)}</p>`); }
}
const isStoryText = f => /\.(txt|md|docx|rtf|html?|doc|pdf|odt|pages)$/i.test(f.name || '');
document.addEventListener('change', e => {
  if (e.target.id === 'storyArt') takeArt(e.target.files[0]);
  else if (e.target.id === 'storyFile' && e.target.files[0]) takeStoryFile(e.target.files[0]);
});
// While the Story tab is open, a picture or a text file dropped anywhere on the page goes to the story (not to Open).
document.addEventListener('dragover', e => { if (tab === 'story' && [...(e.dataTransfer?.types || [])].includes('Files')) { e.preventDefault(); document.getElementById('artDrop')?.classList.add('over'); } });
document.addEventListener('dragleave', e => { if (e.target.id === 'artDrop') e.target.classList.remove('over'); });
document.addEventListener('drop', e => {
  const f = e.dataTransfer?.files?.[0]; if (tab !== 'story' || !f) return;
  if (/^image\//.test(f.type) || isStoryText(f)) { e.preventDefault(); e.stopPropagation(); if (/^image\//.test(f.type)) takeArt(f); else takeStoryFile(f); }
});
document.addEventListener('paste', e => {
  if (tab !== 'story') return; const f = [...(e.clipboardData?.files || [])].find(x => /^image\//.test(x.type));
  if (f) { e.preventDefault(); takeArt(f); }
});
document.addEventListener('click', async e => {
  const t = e.target.closest('[data-act]'); if (!t) return; const a = t.dataset.act;
  if (a === 'artDel') { confirmReplace(); C.art = ''; C.artW = C.artH = 0; render(); showRule('<h3>Picture removed</h3><p class="small"><b>Undo replace</b> in the top bar brings it back.</p>'); }
  else if (a === 'artSave') showRule(`<h3>Picture saved</h3><p>${await storyWriteOut(storyName() + ' portrait.' + artExt(C.art), C.art)}</p>`);
  else if (a === 'tokSave') { const u = await tokenPng(); showRule(`<h3>Token made</h3><p><img src="${u}" alt="" width="128" height="128"></p><p>${await storyWriteOut(storyName() + ' token.png', u)}</p>`); }
  else if (a === 'tokColor') { C.token = Object.assign(tokenOf(), { color: t.dataset.c }); render(); }
  else if (a === 'tokStyle') { C.token = Object.assign(tokenOf(), { style: t.dataset.s }); render(); document.querySelector(`[data-act="tokStyle"][data-s="${t.dataset.s}"]`)?.focus(); }
  else if (a === 'tokReset') { C.token = Object.assign(tokenOf(), { x: 0.5, y: C.artH > C.artW * 1.15 ? 0.35 : 0.5, zoom: 1, ring: 12 }); render(); }

});
// Zoom and border sliders redraw the preview while they move (the change event then saves and re-renders).
document.addEventListener('input', e => {
  if (e.target.id !== 'tokZoom' && e.target.id !== 'tokRing') return;
  C.token = Object.assign(tokenOf(), { [e.target.id === 'tokZoom' ? 'zoom' : 'ring']: +e.target.value });
  paintTokens(document.querySelector('.tokrow') || document);
});
// Moving the picture inside the circle: drag with the pointer, or arrow keys on the focused preview.
const TOKD = { on: false };
document.addEventListener('pointerdown', e => { if (e.target.id !== 'tokPrev') return; e.preventDefault(); e.target.setPointerCapture(e.pointerId); Object.assign(TOKD, { on: true, x: e.clientX, y: e.clientY, tk: tokenOf() }); });
document.addEventListener('pointermove', e => {
  if (!TOKD.on) return; const d = 200, [W, H] = tokenFit(d, TOKD.tk, C.artW || 1, C.artH || 1);
  C.token = Object.assign({}, TOKD.tk, { x: TOKD.tk.x - (e.clientX - TOKD.x) / W, y: TOKD.tk.y - (e.clientY - TOKD.y) / H });
  const [, , L, T] = tokenFit(d, C.token, C.artW || 1, C.artH || 1); // keep the circle inside the picture
  C.token.x = (d / 2 - L) / W; C.token.y = (d / 2 - T) / H;
  paintTokens(document.querySelector('.tokrow') || document);
});
document.addEventListener('pointerup', () => { if (TOKD.on) { TOKD.on = false; render(); document.getElementById('tokPrev')?.focus(); } });
document.addEventListener('keydown', e => {
  if (e.target.id !== 'tokPrev' || !/^Arrow/.test(e.key)) return; e.preventDefault();
  const st = e.shiftKey ? 0.05 : 0.01, tk = tokenOf(), dx = { ArrowLeft: -st, ArrowRight: st }[e.key] || 0, dy = { ArrowUp: -st, ArrowDown: st }[e.key] || 0;
  C.token = Object.assign(tk, { x: tk.x + dx, y: tk.y + dy }); const [W, H, L, T] = tokenFit(200, C.token, C.artW || 1, C.artH || 1); C.token.x = (100 - L) / W; C.token.y = (100 - T) / H;
  render(); document.getElementById('tokPrev')?.focus();
});

/* ----- Roll20 ----- */
/** Adds character.pf1_art (portrait and token as data URLs) to an official-sheet Roll20 file when the character has a
    picture. The MF1 Roll20 Helper (v0.3+) gives them to Roll20's own picture box, so Roll20 uploads them; VTTES and
    older helpers ignore the field. Used by the file (roll20Export) and the direct send (r2sRun). */
async function storyAddArt(doc) {
  if (!C.art || !doc || !doc.character) return doc;
  const base = storyName();
  doc.character.pf1_art = { portrait: C.art, token: await tokenPng(), portraitFile: base + ' portrait.' + artExt(C.art), tokenFile: base + ' token.png' };
  return doc;
}
/** After a direct send: what happened to the picture and token (r.art from the helper), with the drag-it-yourself
    steps and the two files saved when Roll20 didn't take them. Returns HTML ('' without a picture). */
async function storyArtNote(r) {
  if (!C.art) return '';
  const a = r && r.art;
  if (a && a.portrait && a.token) return '<p class="small ok">Picture and token added to the Roll20 character. If the token looks wrong on the map, set it again in Roll20 under Edit › Default Token.</p>';
  const base = storyName(), w1 = await storyWriteOut(base + ' portrait.' + artExt(C.art), C.art), w2 = await storyWriteOut(base + ' token.png', await tokenPng());
  return `<div class="issue"><b>Picture and token:</b> ${a ? esc(a.reason || 'Roll20 did not take them.') : 'your Roll20 Helper is older than v0.3, so they were not sent.'} One step by hand:
    <ol class="small"><li>In Roll20, open the character and click <b>Edit</b> (top right of its window).</li><li>Drag <b>${esc(base)} portrait.${artExt(C.art)}</b> onto the picture box.</li>
    <li>For the token: drag <b>${esc(base)} token.png</b> onto the map, double-click it, pick this character under <b>Represents character</b>, then in the character's Edit window click <b>Use selected token</b>.</li></ol>
    <p class="small">${w1} ${w2}</p></div>`;
}
