/* ---------- the colours of the rune stones ----------
   The page carries the pictures of the purple stones only (stone-art/pack.py). A stone of another colour is painted from the purple one the first time
   it is shown, about 5 ms each: every pixel goes through the formula of its colour (STONE_TINTS). gemBare() and gemSocket() (71-feat-stones.js) say with
   stoneNeeds() which pictures the tab is about to show; they are ready a moment later, and stay until the page is closed. */
const SP = { css: '', done: new Set(), wanted: new Set(), source: new Map(), sheet: null };
/** cls: 'g4-melee', 'g3' (no rune), 'gF-ranged'... Purple and empty ones are in the page's own CSS. */
function stoneNeeds(cls) {
  if (cls[1] === '5' || cls[1] === 'E' || SP.done.has(cls)) return;
  SP.done.add(cls); if (!SP.wanted.size) setTimeout(stonePaint); SP.wanted.add(cls);
}
/** The pixels of a purple stone. */
function stoneSource(name) {
  if (!SP.source.has(name)) SP.source.set(name, (async () => {
    SP.css ||= document.getElementById('gemCss').textContent; const at = SP.css.indexOf(`.gemf i.${name}{background-image:url(`), from = SP.css.indexOf('(', at) + 1, img = new Image();
    img.src = SP.css.slice(from, SP.css.indexOf(')', from)); await img.decode();
    const c = document.createElement('canvas'); c.width = img.naturalWidth; c.height = img.naturalHeight; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0); return g.getImageData(0, 0, c.width, c.height);
  })());
  return SP.source.get(name);
}
/** A copy of the picture in another colour. k: 3 x 20 numbers; the order of the terms is that of terms() in pack.py. */
function tint(from, k) {
  const out = new ImageData(from.width, from.height), a = from.data, b = out.data, t = new Float64Array(20); t[0] = 1;
  for (let i = 0; i < a.length; i += 4) {
    if (!(b[i + 3] = a[i + 3])) continue; const R = a[i] / 255, G = a[i + 1] / 255, B = a[i + 2] / 255;
    t[1] = R; t[2] = G; t[3] = B; t[4] = R * R; t[5] = G * G; t[6] = B * B; t[7] = R * G; t[8] = R * B; t[9] = G * B;
    t[10] = R * t[4]; t[11] = G * t[5]; t[12] = B * t[6]; t[13] = G * t[4]; t[14] = B * t[4]; t[15] = R * t[5]; t[16] = B * t[5]; t[17] = R * t[6]; t[18] = G * t[6]; t[19] = B * t[7];
    for (let c = 0; c < 3; c++) { let v = 0; for (let j = 0, n = c * 20; j < 20; j++) v += k[n + j] * t[j]; b[i + c] = v; }
  }
  return out;
}
async function stonePaint() {
  const names = [...SP.wanted]; SP.wanted.clear(); if (!SP.sheet) { const st = document.createElement('style'); document.head.append(st); SP.sheet = st.sheet; }
  await Promise.all(names.map(async cls => {
    try {
      const px = tint(await stoneSource(cls.replace(/^g./, 'g5')), STONE_TINTS[cls[1]]), c = document.createElement('canvas');
      c.width = px.width; c.height = px.height; c.getContext('2d').putImageData(px, 0, 0);
      SP.sheet.insertRule(`.gemf i.${cls}{background-image:url(${c.toDataURL()})}`); // not toBlob(): the browser puts that off for up to a second
    } catch (e) { SP.done.delete(cls); console.warn('A stone could not be painted:', cls, e); } // it is tried again the next time it is shown
  }));
}
