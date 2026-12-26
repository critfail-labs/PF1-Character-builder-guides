// ---------- Roll20 export: the button, the panel and the file ----------
// Two Roll20 character sheets are supported (the panel remembers the last one in PREFS.r20sheet):
//   official  - Roll20's "Roll20 official sheet" sheet. Writes "<name> (Roll20).json", a VTTES-format character file that
//               the MF1 Roll20 Helper extension (or VTT Enhancement Suite's Overwrite) loads (r20OfficialDoc).
//   community - the "Community sheet" sheet. Writes "<name> (Roll20).txt" + clipboard for its HeroLab import box
//               (r20CommunityDoc in 86-roll20-community.js).
// A backup of the player's Roll20 character (from the helper or VTTES; picked in the panel, or dropped on the page)
// becomes the base of the official file, so macros, buffs and attributes the builder doesn't know about are kept.

const R20_SHEETS = {
  official: { name: 'Roll20 official sheet', ext: '.json', type: 'application/json' },
  community: { name: 'Community sheet', ext: '.txt', type: 'text/plain' }
};
// The MF1 Roll20 Helper (a small Chrome/Edge extension, folder "Roll20 Helper" next to the builder) loads the
// official-sheet file onto a character on today's Roll20; VTT Enhancement Suite no longer starts there (Jumpgate).
const R20_HELPER_README = 'Roll20 Helper/READ ME FIRST.txt';
const R20 = { text: '', base: null, baseFile: '' };
const r20Sheet = () => R20_SHEETS[PREFS.r20sheet] ? PREFS.r20sheet : 'official';
const roll20FileName = (c, sheet) => charFileName(c).replace(/\.json$/, '') + ' (Roll20)' + R20_SHEETS[sheet].ext;

/** Writes text into the characters folder when it's linked, else downloads it. Returns a sentence saying where. */
async function r20WriteOut(file, text, type) {
  const dir = await slotDir(false);
  if (dir) { try { const h = await dir.getFileHandle(file, { create: true }); const w = await h.createWritable(); await w.write(text); await w.close(); return `Saved <b>${esc(file)}</b> in your characters folder (${esc(dir.name)}).`; } catch (e) { } }
  downloadFile(file, text, type);
  return `Downloaded <b>${esc(file)}</b> (look in your Downloads folder).`;
}

const r20SheetSwitch = sheet => `<p class="small">Sheet: <b>${R20_SHEETS[sheet].name}</b> · <a href="#" data-act="r20sheet" data-sheet="${sheet === 'official' ? 'community' : 'official'}">my game uses ${R20_SHEETS[sheet === 'official' ? 'community' : 'official'].name} instead</a></p>`;

/** Why this page can't send straight to Roll20, and what to switch on. The helper marks the page when it can run here
    (bridge-builder.js); a browser runs it on a file on this computer only with "Allow access to file URLs" on. */
function r20NoHelper() {
  const ua = navigator.userAgent, name = decodeURIComponent(location.pathname.split('/').pop());
  if (/Android|iPhone|iPad/.test(ua)) return '';
  const say = t => `<div class="issue" id="r20NoHelper"><b>This page can't see the MF1 Roll20 Helper, so it made a file instead of sending straight to your sheet.</b> ${t}</div>`;
  if (/Firefox/.test(ua)) return say('The helper works in Chrome, Edge and Opera, not in Firefox.');
  if (location.protocol !== 'file:') return say('The helper only works with the builder opened as a file from your computer, not from a web address.');
  if (!/Character.*Builder.*\.html?$/.test(decodeURIComponent(location.pathname))) return say(`The helper knows the builder by its file name, which must contain "Character Builder". This one is called "${esc(name)}".`);
  const ext = (/OPR\//.test(ua) ? 'opera' : /Edg\//.test(ua) ? 'edge' : 'chrome') + '://extensions';
  return say(`<b>Just added, updated or switched on the helper?</b> Reload this page (F5) and click Roll20 again; your character stays. If that doesn't do it:<ol class="small"><li>Open <b>${ext}</b> in the address bar and find the <b>MF1 Builder Roll20 Helper</b> card. No card? The <a href="${R20_HELPER_README}" target="_blank" rel="noopener">Roll20 Helper</a> folder next to this page has the steps to add it (about a minute).</li>
    <li>The card must be switched on and say 0.2 or newer. Older? Replace the files in its folder with the ones next to this page and click the card's reload arrow.</li>
    <li>Click <b>Details</b> and turn on <b>Allow access to file URLs</b>. It is off until you turn it on.</li>
    <li>Reload this page and the Roll20 tab (F5), then click Roll20 again.</li></ol>`);
}

function r20OfficialSteps(where) {
  const file = esc(roll20FileName(C, 'official'));
  const base = R20.base ? `<p class="small">Built on your Roll20 backup <b>${esc(R20.baseFile)}</b>, so that sheet's macros, buffs and other extras stay.${R20.base.name && R20.base.name !== C.name ? ` <b>Careful:</b> that backup is for "${esc(R20.base.name)}", not "${esc(C.name || 'this character')}".` : ''} · <a href="#" data-act="r20nobase">don't use it</a></p>`
    : `<p class="small">Want to keep the macros and buffs already on that Roll20 sheet? Click <b>Back up</b> in the helper first, then <label class="btn">give me that backup…<input type="file" data-act-file="r20base" accept=".json,application/json" hidden></label> (or drop it on this page).</p>`;
  return `<h3>Roll20 file ready</h3><p>${where}</p>${r20HelperHere() ? '' : r20NoHelper()}${r20SheetSwitch('official')}
   <p><b>To load the file by hand:</b></p><ol class="small">
   <li>Open your Roll20 game and click <b>MF1 Helper</b> at the bottom left.</li>
   <li>Next to your character, click <b>Load builder file</b> and pick <b>${file}</b>. The helper saves a backup of the old sheet to Downloads first.</li>
   <li>Open the character sheet. On its <b>Configuration</b> tab, click <b>RECALC</b> so Roll20 redoes its own totals.</li></ol>
   ${base}
   <p class="small mut"><b>Heads-up:</b> loading replaces everything on that sheet, including things typed in by hand (the backup lets you undo it). Who controls the character stays. The picture and token stay too, unless the character has a picture on the Story tab: then the helper (v0.3 or newer) puts that picture and its token on. You need to be able to edit the character: your GM sets that under "Can Be Edited &amp; Controlled By". On older Roll20 games, the VTT Enhancement Suite add-on's Overwrite button reads the same file.</p>
   <p class="small mut">Filled in: abilities, HP, AC, saves, BAB, CMB/CMD, initiative, speed, skills, feats, traits, class features, racial traits, attacks, spells with spells per day, gear, armor and money, and the backstory (Bio &amp; Info tab) when the Story tab has one. Roll20 puts HP, BAB and saves on the first class row. Every feat, class feature, trait, racial trait, spell, mythic and homebrew pick and piece of gear starts with a <b>Source:</b> line (for example "Level 7 · Cavalier level 6: bonus feat"), so your GM can check each one against the books.</p>`;
}

function r20CommunitySteps(where, copied) {
  return `<h3>Roll20 file ready</h3><p>${where}${copied ? ' The text is also on your clipboard, ready to paste.' : ''}</p>${r20SheetSwitch('community')}
   <ol class="small"><li>In Roll20, open the character (a new blank one, or the same one to update it).</li>
   <li>Go to its <b>Settings</b> tab and open <b>HeroLab Character Import</b>.</li>
   <li>Paste into the box (Ctrl+V). ${copied ? '' : 'To copy, open the .txt file, press Ctrl+A, then Ctrl+C. '}Then click anywhere outside the box.</li>
   <li>Wait until the box empties. A big caster can take a minute or two.</li>
   <li>Weapons arrive in the Inventory: click <b>Create Atk</b> on each one to add it to the attack list.</li></ol>
   <p><button class="btn" data-act="r20copy">Copy the text again</button></p>
   <p class="small mut">Imported: abilities, HP, AC, saves, BAB, CMB/CMD, initiative, speed, skills, feats, traits, class features, racial traits, spells with spells per day, gear and gold. Roll20's sheet puts HP, saves and BAB on its first class row.</p>`;
}

/** The Roll20 button: makes the file for the remembered sheet, saves it, and shows the steps. */
async function roll20Export(sheet = r20Sheet()) {
  let text;
  try { const doc = sheet === 'official' ? r20OfficialDoc(R, R20.base ? { character: R20.base } : null) : r20CommunityDoc(R);
    if (sheet === 'official') await storyAddArt(doc); // picture + token for the Roll20 Helper (74-story.js)
    text = JSON.stringify(doc); }
  catch (e) { showRule(`<h3>Could not make the Roll20 file</h3><p>${esc(e.message)}</p>`); return; }
  R20.text = text;
  const where = await r20WriteOut(roll20FileName(C, sheet), text, R20_SHEETS[sheet].type);
  if (sheet === 'official') return showRule(r20OfficialSteps(where));
  let copied = false; try { await navigator.clipboard.writeText(text); copied = true; } catch (e) { }
  showRule(r20CommunitySteps(where, copied));
}

/** A VTTES export of a Roll20 character becomes the base of the official file. Returns true if j was one. */
function r20TakeExport(j, fileName) {
  const ch = r20VttesChar(j); if (!ch) return false;
  R20.base = ch; R20.baseFile = fileName || 'Roll20 export';
  PREFS.r20sheet = 'official'; savePrefs();
  roll20Export('official');
  return true;
}

// With the MF1 Roll20 Helper installed (v0.2+), the Roll20 button sends straight to a sheet picked in the open game
// (88-roll20-send.js); without it, or for the Community sheet, it makes the file as before.
const roll20Button = () => r20Sheet() === 'official' && r20HelperHere() ? r20SendStart() : roll20Export();
document.getElementById('bRoll20')?.addEventListener('click', roll20Button);
document.addEventListener('click', async e => {
  const t = e.target.closest('[data-act^="r20"]'); if (!t) return; e.preventDefault();
  const act = t.dataset.act;
  if (act === 'r20') return roll20Button();
  if (act === 'r20file') return roll20Export('official');
  if (act === 'r20sheet') { PREFS.r20sheet = t.dataset.sheet; savePrefs(); return roll20Button(); }
  if (act === 'r20nobase') { R20.base = null; R20.baseFile = ''; return roll20Export('official'); }
  if (act === 'r20copy') { try { await navigator.clipboard.writeText(R20.text || JSON.stringify(r20CommunityDoc(R))); t.textContent = 'Copied ✓'; } catch (err) { t.textContent = 'Copy failed: open the .txt file instead'; } }
});
document.addEventListener('change', e => {
  if (e.target.dataset?.actFile !== 'r20base') return;
  const f = e.target.files[0]; e.target.value = ''; if (!f) return;
  const rd = new FileReader();
  rd.onload = () => { try { if (!r20TakeExport(JSON.parse(rd.result), f.name)) throw new Error('That file is not a Roll20 character backup (from the MF1 Roll20 Helper or VTT Enhancement Suite).'); } catch (err) { showRule('<h3>Could not use that file</h3><p>' + esc(err.message) + '</p>'); } };
  rd.readAsText(f);
});
