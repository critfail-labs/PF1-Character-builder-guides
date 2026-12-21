// Story tab check (v0.18): backstory from typing and files (.txt, .docx, .html, .rtf), picture upload and resize,
// token crop and PNG, saving and reopening, the sheet's page 5, the Roll20 files, Clear this tab, and that loading a
// guide build keeps the story. Usage: node story.js "<page.html>"   (exits 1 on a failure)
const path = require('path'), fs = require('fs'), os = require('os'), zlib = require('zlib');
const { chromium } = require(process.env.PW || '/opt/node22/lib/node_modules/playwright');

// A minimal .docx (a zip with word/document.xml, deflated) for the reader.
function zip(files) {
  const loc = [], cen = []; let off = 0;
  for (const [name, text] of files) {
    const raw = Buffer.from(text), data = zlib.deflateRawSync(raw), n = Buffer.from(name), crc = zlib.crc32(raw);
    const h = Buffer.alloc(30); h.writeUInt32LE(0x04034b50, 0); h.writeUInt16LE(20, 4); h.writeUInt16LE(8, 8); h.writeUInt32LE(crc, 14); h.writeUInt32LE(data.length, 18); h.writeUInt32LE(raw.length, 22); h.writeUInt16LE(n.length, 26);
    const c = Buffer.alloc(46); c.writeUInt32LE(0x02014b50, 0); c.writeUInt16LE(20, 4); c.writeUInt16LE(20, 6); c.writeUInt16LE(8, 10); c.writeUInt32LE(crc, 16); c.writeUInt32LE(data.length, 20); c.writeUInt32LE(raw.length, 24); c.writeUInt16LE(n.length, 28); c.writeUInt32LE(off, 42);
    loc.push(h, n, data); cen.push(c, n); off += 30 + n.length + data.length;
  }
  const cd = Buffer.concat(cen), e = Buffer.alloc(22); e.writeUInt32LE(0x06054b50, 0); e.writeUInt16LE(files.length, 8); e.writeUInt16LE(files.length, 10); e.writeUInt32LE(cd.length, 12); e.writeUInt32LE(off, 16);
  return Buffer.concat([...loc, cd, e]);
}
const W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"';
const docx = zip([['[Content_Types].xml', '<Types/>'], ['word/document.xml', `<?xml version="1.0"?><w:document ${W}><w:body><w:p><w:r><w:t>Born in Hidden Capital City</w:t></w:r><w:r><w:t xml:space="preserve"> to a smith.</w:t></w:r></w:p><w:p><w:r><w:t>Left at sixteen.</w:t><w:br/><w:t>Never looked back.</w:t></w:r></w:p></w:body></w:document>`]]);

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'story-'));
  const files = { docx: path.join(tmp, 'Backstory.docx'), txt: path.join(tmp, 'story.txt'), html: path.join(tmp, 'story.html'), rtf: path.join(tmp, 'story.rtf'), pdf: path.join(tmp, 'story.pdf') };
  fs.writeFileSync(files.docx, docx); fs.writeFileSync(files.txt, 'Line one.\r\n\r\n\r\n\r\nLine two.  \n'); fs.writeFileSync(files.pdf, '%PDF-1.4');
  fs.writeFileSync(files.html, '<!doctype html><html><head><style>p{}</style></head><body><h1>Vessa</h1><p>A bard<br>of note.</p><script>x()</script></body></html>');
  fs.writeFileSync(files.rtf, '{\\rtf1\\ansi{\\fonttbl{\\f0 Times;}}\\f0 Caf\\\'e9 owner.\\par Second line.}');
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1500, height: 1000 }, acceptDownloads: true });
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.resolve(process.argv[2])); await page.waitForFunction(() => typeof C !== 'undefined' && C && document.querySelector('#tabs button'));
  let bad = 0; const ok = (cond, what) => { console.log((cond ? 'ok   ' : 'FAIL ') + what); if (!cond) bad++; };

  await page.evaluate(() => { document.getElementById('startBar')?.setAttribute('hidden', ''); C = loadTemplate('Bard', 0, 0); tab = 'story'; render(); });
  ok(await page.evaluate(() => TABS_NOW().some(t => t[0] === 'story') && !!document.getElementById('storyText')), 'Story tab is listed and shows the backstory box');
  ok(await page.evaluate(() => !document.querySelector('.pg') || document.querySelectorAll('.pg').length === 4), 'no story: sheet stays 4 pages');

  // typing
  await page.fill('#storyText', 'First paragraph.\n\nSecond <b>paragraph</b>.'); await page.locator('#storyText').blur();
  ok(await page.evaluate(() => C.backstory === 'First paragraph.\n\nSecond <b>paragraph</b>.'), 'typed backstory is saved to the character');
  // files
  for (const [k, want] of [['txt', 'Line one.\n\nLine two.'], ['docx', 'Born in Hidden Capital City to a smith.\n\nLeft at sixteen.\nNever looked back.'], ['html', 'Vessa\nA bard\nof note.'], ['rtf', 'Café owner.\nSecond line.']]) {
    await page.setInputFiles('#storyFile', files[k]); await page.waitForTimeout(300);
    const got = await page.evaluate(() => C.backstory); ok(got === want, `${k} file read as backstory${got === want ? '' : ': got ' + JSON.stringify(got)}`);
  }
  await page.setInputFiles('#storyFile', files.pdf); await page.waitForTimeout(200);
  ok(await page.evaluate(() => /can read Word \.docx/.test(document.getElementById('rule').textContent)), '.pdf gives a plain explanation, not an error');
  await page.evaluate(() => { document.getElementById('bUndo').click(); });
  ok(await page.evaluate(() => C.backstory === 'Vessa\nA bard\nof note.'), 'Undo replace brings back the text a file replaced');

  // picture: a 3000x2000 PNG made in the page, given to the file input
  const png = await page.evaluate(() => { const c = document.createElement('canvas'); c.width = 3000; c.height = 2000; const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 3000, 2000); gr.addColorStop(0, '#c33'); gr.addColorStop(1, '#33c'); g.fillStyle = gr; g.fillRect(0, 0, 3000, 2000); g.fillStyle = '#fff'; g.fillRect(1400, 900, 200, 200); return c.toDataURL('image/png').split(',')[1]; });
  const artFile = path.join(tmp, 'Vessa art.png'); fs.writeFileSync(artFile, Buffer.from(png, 'base64'));
  await page.setInputFiles('#storyArt', artFile); await page.waitForFunction(() => !!C.art);
  const a = await page.evaluate(() => ({ len: C.art.length, w: C.artW, h: C.artH, type: C.art.slice(0, 15), max: ART_BIG }));
  ok(a.w === 1024 && a.h === 683 && a.len < a.max, `picture resized to 1024 x 683 and ${Math.round(a.len / 1024)} KB (${a.type})`);
  const noisy = await page.evaluate(async () => { const c = document.createElement('canvas'); c.width = 3000; c.height = 2000; const g = c.getContext('2d'); const d = g.createImageData(3000, 2000); for (let i = 0; i < d.data.length; i++) d.data[i] = i % 4 === 3 ? 255 : Math.random() * 256; g.putImageData(d, 0, 0);
    const b = await new Promise(r => c.toBlob(r, 'image/png')); const a = await artFromFile(new File([b], 'noise.png', { type: 'image/png' })); return { len: a.url.length, w: a.w }; });
  ok(noisy.len < 400000, `a hard-to-shrink picture still stays small (${Math.round(noisy.len / 1024)} KB at ${noisy.w} px)`);
  ok(await page.evaluate(() => { const cv = document.querySelector('#tokPrev'); return !!cv && cv.width > 0 && cv.getContext('2d').getImageData(cv.width / 2, cv.width / 2, 1, 1).data[3] === 255; }), 'token preview is drawn');
  ok(await page.evaluate(() => document.querySelectorAll('[data-act="tokStyle"] canvas').length === TOKEN_STYLES.length && TOKEN_STYLES.length >= 20), '20 or more border styles, each with a preview');
  // drag the picture inside the circle, then arrow keys, zoom and colour
  const box = await page.locator('#tokPrev').boundingBox();
  await page.mouse.move(box.x + 90, box.y + 90); await page.mouse.down(); await page.mouse.move(box.x + 140, box.y + 90, { steps: 5 }); await page.mouse.up();
  const x1 = await page.evaluate(() => tokenOf().x); ok(x1 < 0.5, `dragging right moves the view left (x ${x1.toFixed(3)})`);
  await page.focus('#tokPrev'); await page.keyboard.press('ArrowRight'); const x2 = await page.evaluate(() => tokenOf().x); ok(Math.abs(x2 - x1 - 0.01) < 0.002, 'arrow key nudges the crop');
  await page.evaluate(() => { for (let i = 0; i < 300; i++) document.getElementById('tokPrev').dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowLeft', bubbles: true })); });
  ok(await page.evaluate(() => { const [W] = tokenFit(180, tokenOf(), C.artW, C.artH); return Math.abs(tokenOf().x - 90 / W) < 1e-6; }), 'crop stops at the picture edge');
  await page.locator('#tokZoom').fill('2'); await page.locator('#tokZoom').dispatchEvent('change');
  await page.click('[data-act="tokColor"][data-c="#2f5d8a"]'); await page.uncheck('[data-p="token.shine"]');
  ok(await page.evaluate(() => +tokenOf().zoom === 2 && tokenOf().color === '#2f5d8a'), 'zoom and border colour are kept');
  const tp = await page.evaluate(async () => { const u = await tokenPng(); const i = new Image(); await new Promise(r => { i.onload = r; i.src = u; }); const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'); g.drawImage(i, 0, 0);
    return { w: i.naturalWidth, corner: g.getImageData(2, 2, 1, 1).data[3], ring: [...g.getImageData(256, 6, 1, 1).data].slice(0, 3), mid: g.getImageData(256, 256, 1, 1).data[3] }; });
  ok(tp.w === 512 && tp.corner === 0 && tp.mid === 255, 'token PNG is 512 px, see-through corners, solid middle');
  ok(Math.abs(tp.ring[0] - 0x2f) < 12 && Math.abs(tp.ring[2] - 0x8a) < 12, 'token PNG has the blue border');
  // every style and the name ribbon draw without errors and keep the corners see-through
  const styles = await page.evaluate(async () => { const out = []; const keep = C.token; for (const st of TOKEN_STYLES) { C.token = Object.assign(tokenOf(), { style: st.id, shine: true, label: true });
      const u = await tokenPng(); const i = new Image(); await new Promise(r => { i.onload = r; i.src = u; }); const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'); g.drawImage(i, 0, 0); out.push([st.id, g.getImageData(1, 1, 1, 1).data[3], u.length, [...g.getImageData(256, 200, 1, 1).data].join()]); } C.token = keep; return out; });
  ok(styles.every(([, a, n]) => a === 0 && n > 5000), `all ${styles.length} border styles (with name ribbon) make a token PNG`);
  ok(styles.every(s => s[3] === styles[0][3]), 'every style shows the picture in the middle: ' + styles.filter(s => s[3] !== styles[0][3]).map(s => s[0]).join(', '));
  await page.click('[data-act="tokStyle"][data-s="laurel"]'); ok(await page.evaluate(() => tokenOf().style === 'laurel' && document.querySelector('.tokst.on')?.dataset.s === 'laurel'), 'clicking a style picks it');
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('[data-act="tokSave"]')]);
  ok(/ token\.png$/.test(dl.suggestedFilename()), `Make token downloads "${dl.suggestedFilename()}" when no folder is linked`);

  // save and reopen; sheet; Roll20
  const re = await page.evaluate(() => { const j = JSON.parse(exportText()); const c = fromSaved(j); return c.art === C.art && c.backstory === C.backstory && JSON.stringify(c.token) === JSON.stringify(C.token); });
  ok(re, 'picture, backstory and token survive save and reopen');
  ok(await page.evaluate(() => { const c = fromSaved({ schema: 'pf1-builder/1', rev: 13, name: 'Old' }); return c.backstory === '' && c.art === '' && c.token === null; }), 'an older save opens with an empty story');
  await page.evaluate(() => setSheet(true));
  const sh = await page.evaluate(() => ({ n: document.querySelectorAll('.pg').length, foot: document.querySelectorAll('.pg')[4]?.querySelector('.pf')?.textContent, img: !!document.querySelector('.pg .sart img'), stok: !!document.querySelector('.pg .stok'), text: document.querySelector('.pg .sbs')?.textContent }));
  ok(sh.n === 5 && /page 5 of 5/.test(sh.foot) && sh.img && sh.stok && /Never|bard|Café/i.test(sh.text || ''), 'sheet gets page 5 with portrait, token, backstory; token by the name on page 1');
  await page.evaluate(() => setSheet(false));
  const r20 = await page.evaluate(async () => { const d = r20OfficialDoc(R, null); const withBase = r20OfficialDoc(R, { character: { bio: '<p>old</p>', avatar: 'https://files.d20.io/x.png', attribs: [] } });
    const cm = r20CommunityDoc(R); return { bio: d.character.bio, baseBio: withBase.character.bio, avatar: withBase.character.avatar, comm: JSON.stringify(cm).includes('Vessa\\nA bard'), art: (await storyAddArt({ character: {} })).character.pf1_art }; });
  ok(/^<h3>Backstory<\/h3><p>Vessa<br>A bard/.test(r20.bio), 'Roll20 bio starts with the backstory');
  ok(/Backstory/.test(r20.baseBio) && r20.avatar === 'https://files.d20.io/x.png', 'with a Roll20 backup: backstory replaces the old bio, picture stays');
  ok(r20.comm, 'Community sheet description has the backstory');
  ok(/^data:image\/png/.test(r20.art.token) && r20.art.portrait.startsWith('data:image') && / token\.png$/.test(r20.art.tokenFile), 'Roll20 file carries portrait and token for the helper');
  const r20file = await page.evaluate(async () => { const real = r20WriteOut; let got = ''; r20WriteOut = async (f, t) => { got = t; return ''; }; await roll20Export('official'); r20WriteOut = real; return JSON.parse(got).character.pf1_art ? 'yes' : 'no'; });
  ok(r20file === 'yes', 'the Roll20 button puts pf1_art in the file');

  // loading a guide build keeps the story; New blank and Clear this tab don't
  const keep = await page.evaluate(() => { const art = C.art; document.querySelector('[data-tab="start"]').click(); document.querySelector('[data-act="tpl"]').click(); const k = C.art === art && !!C.backstory; tab = 'story'; render(); document.querySelector('[data-act="clearTab"]').click(); const cl = !C.art && !C.backstory; document.getElementById('bUndo').click(); return { k, cl, back: C.art === art }; });
  ok(keep.k, 'loading a guide build keeps backstory and picture');
  ok(keep.cl && keep.back, 'Clear this tab clears the story, Undo brings it back');
  // a picture dropped on the Story tab becomes the art and does not open as a save file
  const drop = await page.evaluate(async b64 => { C.art = ''; render(); const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); const dt = new DataTransfer(); dt.items.add(new File([bin], 'drop.png', { type: 'image/png' }));
    document.getElementById('artDrop').dispatchEvent(new DragEvent('drop', { dataTransfer: dt, bubbles: true, cancelable: true })); for (let i = 0; i < 50 && !C.art; i++) await new Promise(r => setTimeout(r, 50)); return !!C.art && !/Couldn|not a/.test(document.getElementById('rule').textContent); }, png);
  ok(drop, 'dropping a picture on the Story tab sets the art');
  const paste = await page.evaluate(async b64 => { C.art = ''; render(); const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); const dt = new DataTransfer(); dt.items.add(new File([bin], 'p.png', { type: 'image/png' }));
    document.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true })); for (let i = 0; i < 50 && !C.art; i++) await new Promise(r => setTimeout(r, 50)); return !!C.art; }, png);
  ok(paste, 'pasting a picture on the Story tab sets the art');
  await page.evaluate(() => { tab = 'story'; render(); setSheet(true); }); await page.screenshot({ path: path.join(tmp, '..', 'story-tab.png') });

  ok(!errors.length, 'no page errors' + (errors.length ? ': ' + errors.join(' | ') : ''));
  await browser.close(); fs.rmSync(tmp, { recursive: true, force: true });
  console.log(bad ? `${bad} check(s) failed` : 'all story checks passed'); process.exit(bad ? 1 : 0);
})();
