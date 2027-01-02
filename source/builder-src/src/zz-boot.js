/* ---------- start-up ----------
   Runs last (file name sorts after every numbered file), so every module, view and panel is defined before the first
   render: the saved character (or the sample bard) opens, then the sheet and the opening bar if they were open. */
document.getElementById('ncls').textContent = CLASSES.length;
if (tab === 'sheet') { tab = 'start'; SHEET.open = true; } // old links to the Sheet tab open the sheet
const LAST = openKept(); // 86-safe-start.js: a character that can't be opened is set aside, never lost
if (SHEET.open) setSheet(true);
if (LAST) showStartBar(LAST);
heldShow();
document.body.classList.toggle('plain', plainMode()); // Plain mode hides the guide-builds menu item (70-views.js)
STARTING = KEPT.on = false;
storageCheck(); // 00-storage.js: an empty storage may be a mistake of the browser
lkBoot(); // the live link to a Roll20 sheet (89-roll20-link.js)
// 00-blocks.js: so the first click on something finds its book ready. What a new character reads at once comes even before the numbers beside the play styles
readAhead(['book-gear', 'book-classes', 'book-feats', 'book-guides'], undefined, true); readAhead(['book-rest', 'book-spells', 'book-builds', 'FEAT_RANKS']);
