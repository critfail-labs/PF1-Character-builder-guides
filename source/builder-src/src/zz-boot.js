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
lkBoot(); // the live link to a Roll20 sheet (89-roll20-link.js)
